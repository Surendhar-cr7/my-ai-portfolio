"""Personal Expense Budget Advisor - Streamlit UI.

The LLM (Groq) only assigns categories and writes advice.
All totals, shares and the budget gap are computed with pandas (advisor.py).
"""
import hashlib
import io
import math
import os
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

import advisor as adv

load_dotenv()

MODEL = os.getenv("GROQ_MODEL", adv.DEFAULT_MODEL)
CATEGORISE_PROMPT = os.getenv("CATEGORISE_PROMPT", "categorise_v2")
SAMPLE_PATH = Path(__file__).resolve().parent / "data" / "monthly_expenses.csv"
DISCLAIMER = (
    "General budgeting tips only - this is not financial advice. "
    "Do not upload real personal data, account numbers or UPI IDs."
)

st.set_page_config(page_title="Personal Expense Budget Advisor", page_icon="💰", layout="wide")


def get_secret(name: str):
    """Read from st.secrets first (Streamlit Cloud), then the environment / .env."""
    try:
        value = st.secrets[name]
    except Exception:  # no secrets file, or key missing
        value = None
    return value or os.getenv(name)


def inr(value: float) -> str:
    sign = "-" if value < 0 else ""
    return f"{sign}₹{abs(value):,.2f}"


# --------------------------------------------------------------------------
# Header + sidebar
# --------------------------------------------------------------------------
st.title("💰 Personal Expense Budget Advisor")
st.caption("Upload a month of expenses, see where the money went, and get AI budgeting tips. " + DISCLAIMER)

with st.sidebar:
    st.header("Settings")
    budget_setting = get_secret("MONTHLY_BUDGET")
    try:
        default_budget = float(budget_setting) if budget_setting is not None else 30000.0
    except (TypeError, ValueError):
        st.error("MONTHLY_BUDGET must be a valid number of at least ₹1.")
        st.stop()
    if not math.isfinite(default_budget) or default_budget < 1:
        st.error("MONTHLY_BUDGET must be a valid number of at least ₹1.")
        st.stop()
    budget = st.number_input(
        "Monthly budget (₹)",
        min_value=1.0,
        value=default_budget,
        step=500.0,
        format="%.2f",
    )
    use_sample = st.checkbox("Use the sample CSV (data/monthly_expenses.csv)")
    st.divider()
    st.caption(f"Model: `{MODEL}`")
    st.caption(f"Categorisation prompt: `{CATEGORISE_PROMPT}`")
    st.caption("Totals and the budget gap are calculated with pandas, not by the AI.")

# --------------------------------------------------------------------------
# 1. Upload + validate + preview
# --------------------------------------------------------------------------
uploaded = st.file_uploader("Upload monthly_expenses.csv", type=["csv"])
if uploaded is not None:
    file_bytes = uploaded.getvalue()
elif use_sample:
    file_bytes = SAMPLE_PATH.read_bytes()
else:
    st.info("Upload a CSV with columns: date, description, amount, payment_mode, category "
            "(category may be blank) - or tick **Use the sample CSV** in the sidebar.")
    st.stop()

try:
    raw = pd.read_csv(io.BytesIO(file_bytes), dtype=str)
except pd.errors.EmptyDataError:
    st.error("The file is empty. Upload a CSV with a header row and at least one expense.")
    st.stop()
except (pd.errors.ParserError, UnicodeDecodeError):
    st.error("This file could not be read as a CSV. Check that it is a plain comma-separated file.")
    st.stop()

try:
    df, warnings = adv.validate_and_clean(raw)
except adv.AdvisorError as exc:
    st.error(str(exc))
    st.stop()

for message in warnings:
    st.warning(message)

st.subheader("1. Preview")
blank_count = int(df["category"].isna().sum())
st.caption(f"{len(df)} rows loaded. {blank_count} row(s) have a blank category - the AI will fill them.")
st.dataframe(df, width="stretch", hide_index=True)

# --------------------------------------------------------------------------
# 2. Categorise + advice
# --------------------------------------------------------------------------
signature = hashlib.sha256(file_bytes + MODEL.encode() + CATEGORISE_PROMPT.encode()).hexdigest()
if st.session_state.get("signature") != signature:
    st.session_state["signature"] = signature
    st.session_state.pop("result", None)

if st.button("Categorise & get advice", type="primary"):
    api_key = get_secret("GROQ_API_KEY")
    if not api_key:
        st.error("GROQ_API_KEY was not found. Add it to Streamlit Secrets, "
                 ".streamlit/secrets.toml, or a .env file (see .env.example).")
        st.stop()

    client = Groq(api_key=api_key, timeout=30.0, max_retries=2)
    try:
        with st.spinner("Categorising expenses..."):
            categorised, issues = adv.categorise_blanks(
                df, client, MODEL, adv.load_prompt(CATEGORISE_PROMPT)
            )
    except adv.AdvisorError as exc:
        st.error(f"Categorisation failed: {exc}")
        st.stop()

    totals = adv.category_totals(categorised)           # pandas
    summary = adv.budget_summary(categorised, budget)   # pandas

    advice, advice_error = None, None
    try:
        with st.spinner("Writing budget advice..."):
            advice = adv.get_advice(totals, summary, client, MODEL, adv.load_prompt("advice"))
    except adv.AdvisorError as exc:
        advice_error = str(exc)

    st.session_state["result"] = {
        "df": categorised,
        "issues": issues,
        "advice": advice,
        "advice_error": advice_error,
        "advice_budget": budget,
    }

result = st.session_state.get("result")
if not result:
    st.stop()

# --------------------------------------------------------------------------
# 3. Results (always recomputed with pandas from the categorised table)
# --------------------------------------------------------------------------
cat_df = result["df"]
totals = adv.category_totals(cat_df)
summary = adv.budget_summary(cat_df, budget)

st.subheader("2. Budget check")
c1, c2, c3 = st.columns(3)
c1.metric("Total spend (net of refunds)", inr(summary["total_spend"]))
c2.metric("Monthly budget", inr(summary["budget"]))
if summary["over_budget"]:
    c3.metric("Over budget by", inr(abs(summary["gap"])), delta=inr(summary["gap"]), delta_color="inverse")
    st.error(f"⚠️ Over budget: you spent {inr(abs(summary['gap']))} more than your budget.")
else:
    c3.metric("Remaining", inr(summary["gap"]))
    st.success(f"Within budget: {inr(summary['gap'])} left this month.")
if summary["percent_used"] is not None:
    st.progress(min(summary["percent_used"] / 100, 1.0), text=f"{summary['percent_used']}% of budget used")
if (cat_df["amount"] < 0).any():
    st.caption("Refunds (negative amounts) are netted against their category and the total.")

st.subheader("3. Where the money went")
left, right = st.columns([3, 2])
with left:
    positive = totals[totals["total"] > 0]
    if positive.empty:
        st.warning("No positive category spend to chart.")
    else:
        fig = px.pie(positive, names="category", values="total", hole=0.35, title="Spend by category")
        st.plotly_chart(fig, width="stretch")
with right:
    st.dataframe(
        totals.rename(columns={"category": "Category", "total": "Total (₹)",
                               "transactions": "Transactions", "share_percent": "Share %"}),
        width="stretch", hide_index=True,
    )

st.subheader("4. AI budget advice")
if result["issues"]:
    with st.expander(f"{len(result['issues'])} categorisation note(s)"):
        for note in result["issues"]:
            st.write("- " + note)
if result["advice_error"]:
    st.error(f"Advice could not be generated: {result['advice_error']} "
             "Your totals above are still correct - click the button to try again.")
elif result["advice"]:
    if result["advice_budget"] != budget:
        st.info("The budget changed after this advice was written. Click the button again to refresh it.")
    for i, opp in enumerate(result["advice"]["opportunities"], start=1):
        st.markdown(f"**{i}. {opp['category']}** - {opp['tip']}")
    st.info(result["advice"]["summary"])
    if result["advice"]["unverified_numbers"]:
        st.warning("The AI mentioned figure(s) that were not in the calculated data: "
                   + ", ".join(result["advice"]["unverified_numbers"])
                   + ". Rely on the tables above.")
st.caption(DISCLAIMER)

st.subheader("5. Future spending estimate")
forecast = adv.forecast_next_month(cat_df)
if forecast is None:
    st.info("Add at least seven calendar days of expenses to see a next-month estimate.")
else:
    st.caption(
        f"Estimated from {forecast['covered_days']} calendar days of data "
        f"({forecast['history_start']:%d %b}–{forecast['history_end']:%d %b}). "
        "This simple run-rate projection assumes the observed period is representative; "
        "it does not account for seasonality or planned expenses."
    )
    forecast_total, forecast_daily = st.columns(2)
    forecast_total.metric(f"Projected net spend — {forecast['target_month']}", inr(forecast["total"]))
    forecast_daily.metric("Average net spend per day", inr(forecast["daily_average"]))

    daily_history = (
        cat_df.assign(date=pd.to_datetime(cat_df["date"]))
        .groupby("date")["amount"]
        .sum()
        .asfreq("D", fill_value=0)
        .rename("amount")
        .reset_index()
    )
    daily_history["series"] = "Observed daily net spend"
    future_dates = pd.date_range(forecast["target_start"], periods=forecast["target_days"], freq="D")
    daily_projection = pd.DataFrame({
        "date": future_dates,
        "amount": forecast["daily_average"],
        "series": "Projected daily run rate",
    })
    trend = pd.concat([daily_history, daily_projection], ignore_index=True)
    trend_fig = px.line(
        trend,
        x="date",
        y="amount",
        color="series",
        markers=True,
        title="Observed daily spend and next-month run-rate",
        labels={"date": "Date", "amount": "Net spend (₹)", "series": ""},
    )
    st.plotly_chart(trend_fig, width="stretch")
    with st.expander(f"Projected spend by category for {forecast['target_month']}"):
        st.dataframe(
            forecast["category_totals"].rename(
                columns={"category": "Category", "projected_total": "Projected total (₹)"}
            ),
            width="stretch",
            hide_index=True,
        )

st.subheader("6. Categorised expense sheet")
st.dataframe(cat_df, width="stretch", hide_index=True)
st.download_button(
    "Download categorised CSV",
    data=cat_df.to_csv(index=False).encode("utf-8"),
    file_name="categorised_expenses.csv",
    mime="text/csv",
)

# --------------------------------------------------------------------------
# 7. Search analysed expense data
# --------------------------------------------------------------------------
st.subheader("7. Search Your Expenses")

st.caption("Search by keyword and narrow results by category, payment mode, or date.")

search_query = st.text_input(
    "Search expenses",
    placeholder="Try Food, Swiggy, UPI, 500, or a date...",
    key="expense_search"
)

available_categories = sorted(cat_df["category"].dropna().unique().tolist())
available_modes = sorted(cat_df["payment_mode"].dropna().unique().tolist())
min_date = pd.to_datetime(cat_df["date"]).min().date()
max_date = pd.to_datetime(cat_df["date"]).max().date()
with st.expander("Filters", expanded=False):
    filter_categories = st.multiselect(
        "Categories",
        options=available_categories,
        default=available_categories,
        key="expense_search_categories",
    )
    filter_modes = st.multiselect(
        "Payment modes",
        options=available_modes,
        default=available_modes,
        key="expense_search_modes",
    )
    date_from, date_to = st.columns(2)
    search_start = date_from.date_input(
        "From",
        value=min_date,
        min_value=min_date,
        max_value=max_date,
        key="expense_search_start",
    )
    search_end = date_to.date_input(
        "To",
        value=max_date,
        min_value=min_date,
        max_value=max_date,
        key="expense_search_end",
    )

filtered_df = adv.search_expenses(
    cat_df,
    query=search_query,
    categories=filter_categories,
    payment_modes=filter_modes,
    start_date=search_start,
    end_date=search_end,
)
if search_start > search_end:
    st.warning("The start date must be on or before the end date.")
elif filtered_df.empty:
    st.warning("No matching expenses found. Try changing the search or filters.")
else:
    st.write(f"Showing **{len(filtered_df)}** matching transaction(s).")
    st.dataframe(filtered_df, width="stretch", hide_index=True)
    result_total, result_count = st.columns(2)
    result_total.metric("Net total of matching transactions", inr(filtered_df["amount"].sum()))
    result_count.metric("Matching transactions", len(filtered_df))
    st.download_button(
        "Download search results",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="filtered_expenses.csv",
        mime="text/csv",
    )
