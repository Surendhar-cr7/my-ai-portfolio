"""Offline tests: no network, no API key. Run with:  python -m pytest tests -v"""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import advisor as adv  # noqa: E402

SAMPLE = Path(__file__).resolve().parents[1] / "data" / "monthly_expenses.csv"


class FakeClient:
    """Mimics groq.Groq().chat.completions.create and records what was sent."""

    def __init__(self, *replies, raises=None):
        self.replies = list(replies)
        self.raises = raises
        self.sent = []
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    def _create(self, **kwargs):
        self.sent.append(kwargs["messages"][-1]["content"])
        if self.raises:
            raise self.raises
        content = self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]
        if not isinstance(content, str):
            content = json.dumps(content)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=content))])


def make_df(rows):
    return pd.DataFrame(rows, columns=["date", "description", "amount", "payment_mode", "category"])


# ---------------- validation ----------------
def test_empty_file_rejected():
    with pytest.raises(adv.AdvisorError, match="empty"):
        adv.validate_and_clean(pd.DataFrame())


def test_missing_column_rejected():
    raw = pd.DataFrame({"date": ["2026-11-01"], "description": ["Tea"], "amount": ["10"]})
    with pytest.raises(adv.AdvisorError, match="payment_mode"):
        adv.validate_and_clean(raw)


def test_bad_amount_rejected():
    raw = make_df([["2026-11-01", "Tea", "abc", "Cash", None]])
    with pytest.raises(adv.AdvisorError, match="amount"):
        adv.validate_and_clean(raw)


def test_bad_date_rejected():
    raw = make_df([["01/11/2026", "Tea", "10", "Cash", None]])
    with pytest.raises(adv.AdvisorError, match="YYYY-MM-DD"):
        adv.validate_and_clean(raw)


@pytest.mark.parametrize("text", ["Paid ramesh@okaxis", "Transfer to a/c 123456789012"])
def test_upi_id_or_account_number_blocked(text):
    raw = make_df([["2026-11-01", text, "100", "UPI", None]])
    with pytest.raises(adv.AdvisorError, match="UPI ID or account number"):
        adv.validate_and_clean(raw)


def test_unknown_category_treated_as_blank():
    raw = make_df([["2026-11-01", "Tea", "10", "Cash", "Snacks"]])
    df, warnings = adv.validate_and_clean(raw)
    assert df["category"].isna().all() and warnings


def test_sample_csv_is_valid():
    df, _ = adv.validate_and_clean(pd.read_csv(SAMPLE, dtype=str))
    assert len(df) >= 60
    assert df["category"].isna().any()      # blanks for the AI to fill
    assert (df["amount"] < 0).any()         # refund edge case
    assert df["payment_mode"].isin(["UPI", "Card", "Cash"]).all()


# ---------------- pandas totals ----------------
def test_totals_refund_and_budget_gap():
    df = make_df([
        ["2026-11-01", "a", 100, "UPI", "Food"],
        ["2026-11-02", "b", 50, "UPI", "Food"],
        ["2026-11-03", "c", 200, "Card", "Shopping"],
        ["2026-11-04", "d refund", -50, "Card", "Shopping"],
    ])
    totals = adv.category_totals(df).set_index("category")
    assert totals.loc["Food", "total"] == 150
    assert totals.loc["Shopping", "total"] == 150
    summary = adv.budget_summary(df, 250)
    assert summary["total_spend"] == 300
    assert summary["gap"] == -50 and summary["over_budget"] is True
    assert adv.budget_summary(df, 400)["over_budget"] is False


def test_sample_totals_add_up():
    df, _ = adv.validate_and_clean(pd.read_csv(SAMPLE, dtype=str))
    filled = df.fillna({"category": "Other"})
    totals = adv.category_totals(filled)
    assert round(totals["total"].sum(), 2) == round(df["amount"].sum(), 2)


def test_search_expenses_applies_literal_query_and_filters():
    df = make_df([
        ["2026-11-01", "Cafe (downtown)", 100, "Card", "Food"],
        ["2026-11-02", "Cafe", 200, "Cash", "Food"],
        ["2026-11-03", "Bus", 50, "Cash", "Travel"],
    ])
    results = adv.search_expenses(
        df,
        query="Cafe (",
        categories=["Food"],
        payment_modes=["Card"],
        start_date="2026-11-01",
        end_date="2026-11-02",
    )
    assert results["description"].tolist() == ["Cafe (downtown)"]


def test_forecast_next_month_scales_net_and_category_totals():
    df = make_df([
        ["2026-11-01", "Groceries", 100, "UPI", "Food"],
        ["2026-11-07", "Refund", -10, "Card", "Food"],
        ["2026-11-07", "Bus", 20, "Cash", "Travel"],
    ])
    forecast = adv.forecast_next_month(df)
    assert forecast["target_month"] == "December 2026"
    assert forecast["covered_days"] == 7
    assert forecast["total"] == round(110 / 7 * 31, 2)
    projected = forecast["category_totals"].set_index("category")["projected_total"]
    assert projected["Food"] == round(90 / 7 * 31, 2)
    assert projected["Travel"] == round(20 / 7 * 31, 2)


def test_forecast_requires_seven_days_of_coverage():
    df = make_df([["2026-11-01", "Tea", 10, "Cash", "Food"]])
    assert adv.forecast_next_month(df) is None


# ---------------- categorisation (fake LLM) ----------------
def test_only_blank_descriptions_are_sent():
    df = make_df([
        ["2026-11-01", "Provided row", 10, "UPI", "Food"],
        ["2026-11-02", "Blank row", 20, "UPI", None],
    ])
    client = FakeClient({"categories": [{"id": 0, "category": "Travel"}]})
    out, issues = adv.categorise_blanks(df, client, "m", "p")
    assert "Provided row" not in client.sent[0]
    assert "amount" not in client.sent[0] and "20" not in client.sent[0]
    assert list(out["category"]) == ["Food", "Travel"]
    assert list(out["category_source"]) == ["provided", "AI"]
    assert issues == []


def test_invalid_category_becomes_other():
    df = make_df([["2026-11-01", "Mystery", 20, "UPI", None]])
    client = FakeClient({"categories": [{"id": 0, "category": "Entertainment"}]})
    out, issues = adv.categorise_blanks(df, client, "m", "p")
    assert out.loc[0, "category"] == "Other" and issues


def test_missing_id_becomes_other():
    df = make_df([
        ["2026-11-01", "One", 20, "UPI", None],
        ["2026-11-02", "Two", 30, "UPI", None],
    ])
    client = FakeClient({"categories": [{"id": 0, "category": "food"}]})  # lower-case is normalised
    out, issues = adv.categorise_blanks(df, client, "m", "p")
    assert list(out["category"]) == ["Food", "Other"] and len(issues) == 1


def test_invalid_json_raises():
    df = make_df([["2026-11-01", "Tea", 20, "UPI", None]])
    with pytest.raises(adv.AdvisorError, match="invalid JSON"):
        adv.categorise_blanks(df, FakeClient("not json at all"), "m", "p")


def test_wrong_shape_and_empty_results_raise():
    df = make_df([["2026-11-01", "Tea", 20, "UPI", None]])
    with pytest.raises(adv.AdvisorError):
        adv.categorise_blanks(df, FakeClient({"oops": 1}), "m", "p")
    with pytest.raises(adv.AdvisorError, match="no categories"):
        adv.categorise_blanks(df, FakeClient({"categories": []}), "m", "p")


def test_api_exception_is_wrapped():
    df = make_df([["2026-11-01", "Tea", 20, "UPI", None]])
    with pytest.raises(adv.AdvisorError, match="Groq API error"):
        adv.categorise_blanks(df, FakeClient({}, raises=RuntimeError("rate limited")), "m", "p")


# ---------------- advice (fake LLM) ----------------
def _totals_and_summary():
    df = make_df([
        ["2026-11-01", "a", 5000, "UPI", "Food"],
        ["2026-11-02", "b", 3000, "UPI", "Shopping"],
        ["2026-11-03", "c", 2000, "UPI", "Travel"],
    ])
    return adv.category_totals(df), adv.budget_summary(df, 8000)


GOOD = {
    "opportunities": [
        {"category": "Food", "tip": "Cook at home more often."},
        {"category": "Shopping", "tip": "Wait 48 hours before buying."},
        {"category": "Travel", "tip": "Use the metro."},
    ],
    "summary": "You are over budget. Food is your biggest category at 5000.",
}


def test_advice_happy_path_and_payload_has_no_rows():
    totals, summary = _totals_and_summary()
    client = FakeClient(GOOD)
    advice = adv.get_advice(totals, summary, client, "m", "p")
    assert len(advice["opportunities"]) == 3
    assert advice["unverified_numbers"] == []
    sent = json.loads(client.sent[0])
    assert set(sent) == {"budget_inr", "total_spend_inr", "budget_gap_inr", "over_budget", "category_totals"}


def test_advice_flags_numbers_the_ai_invented():
    totals, summary = _totals_and_summary()
    bad = dict(GOOD, summary="You could save 2750 by cutting Food.")
    advice = adv.get_advice(totals, summary, FakeClient(bad), "m", "p")
    assert "2750" in advice["unverified_numbers"]


def test_long_summary_is_retried_then_truncated():
    totals, summary = _totals_and_summary()
    long = dict(GOOD, summary=" ".join(["word"] * 200))
    advice = adv.get_advice(totals, summary, FakeClient(long), "m", "p")
    assert len(advice["summary"].split()) <= adv.MAX_SUMMARY_WORDS


def test_advice_rejects_categories_not_in_totals():
    totals, summary = _totals_and_summary()
    bad = {"opportunities": [{"category": "Health", "tip": "x"}], "summary": "ok"}
    with pytest.raises(adv.AdvisorError, match="invalid after a retry"):
        adv.get_advice(totals, summary, FakeClient(bad), "m", "p")
