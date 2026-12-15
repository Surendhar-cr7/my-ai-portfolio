"""Core logic for the Personal Expense Budget Advisor.

Design rule (assignment section 04): the LLM only assigns categories and writes
advice. Every count, total, share and budget gap is computed here with pandas.
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path

import pandas as pd

CATEGORIES = ["Food", "Travel", "Bills", "Shopping", "Health", "Other"]
REQUIRED_COLUMNS = ["date", "description", "amount", "payment_mode"]
PAYMENT_MODES = {"upi": "UPI", "card": "Card", "cash": "Cash"}
PROMPT_DIR = Path(__file__).resolve().parent / "prompts"
DEFAULT_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
BATCH_SIZE = 40
MAX_SUMMARY_WORDS = 120

_CANON = {c.lower(): c for c in CATEGORIES}
_UPI_RE = re.compile(r"\b[\w.\-]{2,}@[a-zA-Z]{2,}\b")
_LONG_DIGITS_RE = re.compile(r"\d{9,}")
_NUMBER_RE = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
_TIME_UNIT_RE = re.compile(r"(minute|hour|day|week|month|year|time)", re.IGNORECASE)


class AdvisorError(Exception):
    """A problem the UI can show to the user as a clear message."""


# --------------------------------------------------------------------------
# Prompts
# --------------------------------------------------------------------------
def load_prompt(name: str) -> str:
    path = PROMPT_DIR / f"{name}.txt"
    if not path.exists():
        raise AdvisorError(f"Prompt file not found: prompts/{name}.txt")
    return path.read_text(encoding="utf-8").strip()


# --------------------------------------------------------------------------
# Validation and cleaning (pandas only)
# --------------------------------------------------------------------------
def _norm_category(value):
    """Return (canonical category or None, was_unrecognised)."""
    if value is None or pd.isna(value):
        return None, False
    text = str(value).strip().lower()
    if text in ("", "nan"):
        return None, False
    if text in _CANON:
        return _CANON[text], False
    return None, True


def _line_list(index_values, limit=5) -> str:
    # +2: CSV line number = 0-based index + header row + 1
    lines = [str(int(i) + 2) for i in list(index_values)[:limit]]
    more = "" if len(index_values) <= limit else ", ..."
    return ", ".join(lines) + more


def validate_and_clean(raw: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Validate the uploaded CSV. Returns (clean dataframe, warnings)."""
    if raw is None or raw.shape[0] == 0:
        raise AdvisorError("The file is empty. Upload a CSV with at least one expense row.")

    df = raw.copy()
    df.columns = [str(c).strip().lower() for c in df.columns]
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise AdvisorError(
            f"Missing required column(s): {', '.join(missing)}. "
            "Expected columns: date, description, amount, payment_mode, category "
            "(category may be blank)."
        )
    if "category" not in df.columns:
        df["category"] = None
    df = df[REQUIRED_COLUMNS + ["category"]].dropna(how="all")
    if df.empty:
        raise AdvisorError("The file has no data rows.")

    warnings: list[str] = []

    # description
    df["description"] = df["description"].fillna("").astype(str).str.strip()
    blank_desc = df["description"] == ""
    if blank_desc.any():
        raise AdvisorError(
            f"Blank description on CSV line(s): {_line_list(df.index[blank_desc])}. "
            "Every row needs a merchant or note."
        )

    # privacy: no UPI IDs / account numbers
    sensitive = df["description"].apply(
        lambda s: bool(_UPI_RE.search(s) or _LONG_DIGITS_RE.search(s))
    )
    if sensitive.any():
        raise AdvisorError(
            f"Possible UPI ID or account number in description on CSV line(s): "
            f"{_line_list(df.index[sensitive])}. Remove them and upload again "
            "(account numbers and UPI IDs must not be in the CSV)."
        )

    # amount
    cleaned_amount = df["amount"].astype(str).str.replace(r"[₹,\s]", "", regex=True)
    amount = pd.to_numeric(cleaned_amount, errors="coerce")
    if amount.isna().any():
        raise AdvisorError(
            f"Non-numeric amount on CSV line(s): {_line_list(df.index[amount.isna()])}."
        )
    df["amount"] = amount.astype(float)

    # date
    dates = pd.to_datetime(df["date"].astype(str).str.strip(), format="%Y-%m-%d", errors="coerce")
    if dates.isna().any():
        raise AdvisorError(
            f"Date not in YYYY-MM-DD format on CSV line(s): {_line_list(df.index[dates.isna()])}."
        )
    df["date"] = dates.dt.strftime("%Y-%m-%d")

    # payment mode
    modes = df["payment_mode"].fillna("").astype(str).str.strip()
    df["payment_mode"] = [PAYMENT_MODES.get(m.lower(), m) for m in modes]
    odd = ~df["payment_mode"].isin(PAYMENT_MODES.values())
    if odd.any():
        warnings.append(
            f"{int(odd.sum())} row(s) have a payment_mode other than UPI / Card / Cash."
        )

    # category
    results = [_norm_category(v) for v in df["category"]]
    df["category"] = [r[0] for r in results]
    unknown = sum(r[1] for r in results)
    if unknown:
        warnings.append(
            f"{unknown} row(s) had a category outside Food/Travel/Bills/Shopping/Health/Other; "
            "they were treated as blank and will be re-categorised."
        )

    return df.reset_index(drop=True), warnings


# --------------------------------------------------------------------------
# Groq calls
# --------------------------------------------------------------------------
def _chat_json(client, model: str, system_prompt: str, user_content: str) -> dict:
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content},
            ],
            temperature=0,
            response_format={"type": "json_object"},
        )
    except Exception as exc:  # network, auth, rate limit, bad model name...
        raise AdvisorError(f"Groq API error: {exc}") from exc

    try:
        content = response.choices[0].message.content
    except (AttributeError, IndexError, TypeError) as exc:
        raise AdvisorError("The Groq API returned an empty response. Please try again.") from exc
    if not content or not content.strip():
        raise AdvisorError("The Groq API returned an empty response. Please try again.")
    try:
        return json.loads(content)
    except json.JSONDecodeError as exc:
        raise AdvisorError("The AI returned invalid JSON. Please try again.") from exc


def _parse_categories(data, batch: list[str], issues: list[str]) -> dict[str, str]:
    rows = data.get("categories") if isinstance(data, dict) else None
    if not isinstance(rows, list):
        raise AdvisorError("The AI returned an unexpected format for categories. Please try again.")
    if not rows:
        raise AdvisorError("The AI returned no categories. Please try again.")

    out: dict[str, str] = {}
    for row in rows:
        if not isinstance(row, dict):
            continue
        try:
            idx = int(row.get("id"))
        except (TypeError, ValueError):
            continue
        if not 0 <= idx < len(batch):
            continue
        cat = _CANON.get(str(row.get("category", "")).strip().lower())
        if cat is None:
            issues.append(f'AI gave an invalid category for "{batch[idx]}"; set to Other.')
            cat = "Other"
        out[batch[idx]] = cat
    for desc in batch:
        if desc not in out:
            issues.append(f'AI returned no category for "{desc}"; set to Other.')
            out[desc] = "Other"
    return out


def categorise_blanks(df: pd.DataFrame, client, model: str, system_prompt: str):
    """Fill blank categories with the LLM. Only unique descriptions of blank
    rows are sent (ids + text) - never amounts, dates or the whole CSV."""
    df = df.copy()
    df["category_source"] = ["provided" if c else "" for c in df["category"]]
    blank = df["category"].isna()
    issues: list[str] = []
    if not blank.any():
        return df, issues

    descriptions = list(dict.fromkeys(df.loc[blank, "description"]))
    mapping: dict[str, str] = {}
    for start in range(0, len(descriptions), BATCH_SIZE):
        batch = descriptions[start : start + BATCH_SIZE]
        items = [{"id": i, "description": d} for i, d in enumerate(batch)]
        data = _chat_json(client, model, system_prompt, json.dumps(items, ensure_ascii=False))
        mapping.update(_parse_categories(data, batch, issues))

    df.loc[blank, "category"] = df.loc[blank, "description"].map(lambda d: mapping.get(d, "Other"))
    df.loc[blank, "category_source"] = "AI"
    return df, issues


# --------------------------------------------------------------------------
# Totals and budget gap (pandas only - never the LLM)
# --------------------------------------------------------------------------
def category_totals(df: pd.DataFrame) -> pd.DataFrame:
    grouped = df.groupby("category")["amount"].agg(total="sum", transactions="count").reset_index()
    grouped["total"] = grouped["total"].round(2)
    grand = grouped["total"].sum()
    grouped["share_percent"] = (grouped["total"] / grand * 100).round(1) if grand > 0 else 0.0
    return grouped.sort_values("total", ascending=False).reset_index(drop=True)


def budget_summary(df: pd.DataFrame, budget: float) -> dict:
    """Net spend (refunds are negative amounts and reduce the total)."""
    total = round(float(df["amount"].sum()), 2)
    budget = round(float(budget), 2)
    gap = round(budget - total, 2)  # negative = over budget
    return {
        "total_spend": total,
        "budget": budget,
        "gap": gap,
        "over_budget": gap < 0,
        "percent_used": round(total / budget * 100, 1) if budget > 0 else None,
    }


def search_expenses(
    df: pd.DataFrame,
    query: str = "",
    categories: list[str] | None = None,
    payment_modes: list[str] | None = None,
    start_date=None,
    end_date=None,
) -> pd.DataFrame:
    """Filter expenses by a literal text query and optional facets."""
    mask = pd.Series(True, index=df.index)
    query = query.strip()
    if query:
        searchable_columns = [
            column for column in ("date", "description", "amount", "payment_mode", "category")
            if column in df.columns
        ]
        searchable = df[searchable_columns].astype(str)
        mask &= searchable.apply(
            lambda column: column.str.contains(query, case=False, na=False, regex=False)
        ).any(axis=1)

    if categories is not None:
        mask &= df["category"].isin(categories)
    if payment_modes is not None:
        mask &= df["payment_mode"].isin(payment_modes)
    if start_date is not None:
        mask &= pd.to_datetime(df["date"]) >= pd.Timestamp(start_date)
    if end_date is not None:
        mask &= pd.to_datetime(df["date"]) <= pd.Timestamp(end_date)
    return df.loc[mask].copy()


def forecast_next_month(df: pd.DataFrame) -> dict | None:
    """Project next month's net spend using the average across the date range.

    Returns None when fewer than seven calendar days are covered. This is a
    simple run-rate estimate, not a seasonal or guaranteed prediction.
    """
    if df.empty:
        return None

    dates = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
    if dates.isna().any():
        raise AdvisorError("Future analysis requires valid YYYY-MM-DD expense dates.")

    start_date = dates.min().normalize()
    end_date = dates.max().normalize()
    covered_days = (end_date - start_date).days + 1
    if covered_days < 7:
        return None

    target_month = end_date.to_period("M") + 1
    target_days = target_month.days_in_month
    daily_average = float(df["amount"].sum()) / covered_days
    scale = target_days / covered_days
    category_totals = (
        df.assign(category=df["category"].fillna("Other"))
        .groupby("category")["amount"]
        .sum()
        .mul(scale)
        .round(2)
        .rename("projected_total")
        .reset_index()
        .sort_values("projected_total", ascending=False)
        .reset_index(drop=True)
    )
    return {
        "target_month": target_month.strftime("%B %Y"),
        "target_start": target_month.start_time,
        "target_days": target_days,
        "covered_days": covered_days,
        "history_start": start_date,
        "history_end": end_date,
        "daily_average": round(daily_average, 2),
        "total": round(daily_average * target_days, 2),
        "category_totals": category_totals,
    }


# --------------------------------------------------------------------------
# Advice
# --------------------------------------------------------------------------
def _parse_advice(data, valid_categories: set[str], truncate: bool) -> dict:
    if not isinstance(data, dict):
        raise AdvisorError("advice was not a JSON object")
    opps = data.get("opportunities")
    if not isinstance(opps, list) or not opps:
        raise AdvisorError("no 'opportunities' list was returned")

    clean, seen = [], set()
    for opp in opps:
        if not isinstance(opp, dict):
            continue
        cat = _CANON.get(str(opp.get("category", "")).strip().lower())
        tip = str(opp.get("tip", "")).strip()
        if cat is None or cat not in valid_categories or cat in seen or not tip:
            continue
        seen.add(cat)
        clean.append({"category": cat, "tip": tip})
    clean = clean[:3]
    if not clean:
        raise AdvisorError("no valid saving opportunities (categories must come from the totals)")

    summary = data.get("summary")
    if not isinstance(summary, str) or not summary.strip():
        raise AdvisorError("no 'summary' text was returned")
    words = summary.split()
    if len(words) > MAX_SUMMARY_WORDS:
        if not truncate:
            raise AdvisorError(f"summary has {len(words)} words; the maximum is {MAX_SUMMARY_WORDS}")
        summary = " ".join(words[:MAX_SUMMARY_WORDS]).rstrip(",;:") + "…"
    return {"opportunities": clean, "summary": summary.strip()}


def _collect_numbers(obj, out: list[float]) -> None:
    if isinstance(obj, bool):
        return
    if isinstance(obj, (int, float)):
        out.append(abs(float(obj)))
    elif isinstance(obj, dict):
        for v in obj.values():
            _collect_numbers(v, out)
    elif isinstance(obj, list):
        for v in obj:
            _collect_numbers(v, out)


def find_unverified_numbers(texts: list[str], payload: dict) -> list[str]:
    """Heuristic guard: numbers in the AI text that were not in the data we
    gave it. Small numbers (<= 10) are ignored (e.g. 'top 3')."""
    allowed: list[float] = []
    _collect_numbers(payload, allowed)
    found: list[str] = []
    for text in texts:
        for m in _NUMBER_RE.finditer(text):
            match = m.group(0)
            try:
                value = float(match.replace(",", ""))
            except ValueError:
                continue
            if value <= 10:
                continue
            # "48 hours", "30 days" etc. are advice, not money figures
            if _TIME_UNIT_RE.match(text[m.end():].lstrip()):
                continue
            if not any(abs(value - a) <= max(0.5, 0.005 * a) for a in allowed):
                if match not in found:
                    found.append(match)
    return found


def get_advice(totals: pd.DataFrame, summary: dict, client, model: str, system_prompt: str) -> dict:
    """Ask the LLM for the 3 biggest saving opportunities and a short summary.
    It receives only category totals + the budget numbers computed by pandas."""
    positive = totals[totals["total"] > 0]
    if positive.empty:
        raise AdvisorError("There is no positive category spend to analyse.")

    payload = {
        "budget_inr": summary["budget"],
        "total_spend_inr": summary["total_spend"],
        "budget_gap_inr": summary["gap"],
        "over_budget": summary["over_budget"],
        "category_totals": [
            {"category": r.category, "total_inr": r.total, "share_percent": r.share_percent}
            for r in positive.itertuples()
        ],
    }
    user_content = json.dumps(payload)
    valid = set(positive["category"])

    last_error: AdvisorError | None = None
    for attempt in range(2):
        data = _chat_json(client, model, system_prompt, user_content)
        try:
            advice = _parse_advice(data, valid, truncate=(attempt == 1))
        except AdvisorError as exc:
            last_error = exc
            user_content = (
                json.dumps(payload)
                + f"\n\nYour previous reply was rejected: {exc}. "
                "Reply again with JSON in exactly the required format."
            )
            continue
        texts = [advice["summary"]] + [o["tip"] for o in advice["opportunities"]]
        advice["unverified_numbers"] = find_unverified_numbers(texts, payload)
        return advice
    raise AdvisorError(f"The AI advice was invalid after a retry ({last_error}). Please try again.")
