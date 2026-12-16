# 💰 Personal Expense Budget Advisor

> Upload a month of expenses, see where the money went, and get practical AI budgeting tips. The AI categorises and advises; **every number is calculated with pandas**.

**T.I.M.E. Generative AI Placement Training - Mini-Project AI-07**
Streamlit · Groq API · Pandas · Plotly

| | |
|---|---|
| **Live app** | 👉 [https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/](https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/) |
| **Repository** | [github.com/Surendhar-cr7/github-template-kit---44130475-](https://github.com/Surendhar-cr7/github-template-kit---44130475-) |
| **Model** | `openai/gpt-oss-120b` via the Groq API |
| **Author** | Surendhar B |
| **Reg. No.** | 44130475 |

---

## Table of contents
1. [Problem and dataset source](#1-problem-and-dataset-source)
2. [Features](#2-features)
3. [AI workflow and prompts](#3-ai-workflow-and-prompts)
4. [Model used](#4-model-used)
5. [Test results](#5-test-results-pass--fail)
6. [Improvement and re-test](#6-improvement-and-re-test)
7. [Responsible AI checks](#7-responsible-ai-checks)
8. [Run locally](#8-run-locally)
9. [Deploy on Streamlit Community Cloud](#9-deploy-on-streamlit-community-cloud)
10. [Configuration](#10-configuration)
11. [Project structure](#11-project-structure)
12. [Limitations and future work](#12-limitations-and-future-work)

---

## 1. Problem and dataset source
Most people can't say where last month's money went. Bank and UPI statements list merchants but not categories, and a budget is only useful if spending is grouped sensibly and compared with a limit.

**This app** takes a month of expenses (some rows already categorised, some blank), fills the blanks with an LLM, shows spend by category against the user's budget, warns when the budget is exceeded, and gives short, practical saving tips.

**Dataset:** `data/monthly_expenses.csv`
- **Source:** synthetic, written for this project (no real people, merchants' accounts, UPI IDs or account numbers).
- **Size:** 63 rows covering November 2026. 45 rows have a blank `category`; 2 rows are refunds (negative amounts).
- **Net spend of the sample:** ₹54,131.00.

| Column | Description |
|---|---|
| `date` | Date, `YYYY-MM-DD` |
| `description` | Merchant or note, e.g. `Swiggy order` |
| `amount` | Amount in INR (negative = refund) |
| `payment_mode` | `UPI` / `Card` / `Cash` |
| `category` | May be blank; the AI fills it |

## 2. Features
- **CSV upload and preview** with `st.file_uploader` and `st.dataframe`.
- **Validation** with clear messages for an empty file, missing columns, non-numeric amounts, dates not in `YYYY-MM-DD`, and blank descriptions.
- **Privacy guard:** rows containing something that looks like a UPI ID or a long account number are rejected before anything is sent to the AI.
- **Monthly budget input** (`st.number_input`) compared with total spend, with a progress bar and an **over-budget warning**.
- **AI categorisation** of blank categories into Food, Travel, Bills, Shopping, Health, Other.
- **Pie chart** of spend by category and a table of category totals, shares and transaction counts.
- **AI advice:** the 3 biggest saving opportunities and a friendly summary of at most 120 words.
- **Download** of the categorised expense sheet (with a `category_source` column showing `provided` or `AI`).
- **Next-month estimate:** a simple run-rate projection computed with pandas (not the AI), with a chart.
- **Search and filters** by keyword, category, payment mode and date range, with downloadable results.
- **Error handling** for API failures, empty results and invalid AI output, all shown as clear UI messages.

## 3. AI workflow and prompts

```mermaid
flowchart TD
    A[Upload CSV] --> B[Validate with pandas]
    B -->|invalid| X[Clear error message]
    B --> C{Blank categories?}
    C -->|yes| D[Groq: categorise<br/>unique descriptions only]
    C -->|no| E
    D --> V[Validate AI JSON<br/>invalid category -> Other]
    V --> E[pandas: category totals,<br/>net spend, budget gap]
    E --> F[Groq: advice<br/>from category totals only]
    F --> G[Validate AI JSON<br/>120-word limit, number check]
    G --> H[UI: metrics, pie chart,<br/>advice, download, search]
```

### The critical AI rule
> Category totals and the budget gap must be calculated with pandas after categorisation. The AI only assigns categories and writes advice; it must not calculate or restate totals it was not given.

How this is enforced in code (`advisor.py`):
1. **Totals, shares, net spend, budget gap and the forecast** are computed by `category_totals`, `budget_summary` and `forecast_next_month` with pandas. The UI always displays these values.
2. **Categorisation prompt** receives only `{id, description}` for the *unique descriptions of rows with a blank category*. No amounts, dates, payment modes or full CSV.
3. **Advice prompt** receives only the pandas-computed budget numbers and category totals, and is told not to calculate anything or introduce new figures.
4. **Output checks:** AI replies must be JSON; categories outside the six allowed names become `Other` and are listed in the UI; the advice must name categories that exist in the totals; summaries over 120 words are retried once, then truncated.
5. **Number guard:** a heuristic flags any figure in the AI's text that was not in the data it was given, and the UI warns the user to rely on the tables.

### Prompts (`prompts/`)
| File | Purpose |
|---|---|
| `categorise_v1.txt` | Baseline categorisation prompt: six categories, strict JSON, no arithmetic |
| `categorise_v2.txt` | v1 plus tie-break rules for descriptions that could fit two categories (the one prompt change) |
| `advice.txt` | Three saving opportunities plus a ≤120-word summary, JSON output, no new numbers |

Settings: temperature `0`, JSON response mode, batches of up to 40 descriptions per call.

## 4. Model used
**`openai/gpt-oss-120b`** through the Groq API (set by `DEFAULT_MODEL` in `advisor.py`; override with `GROQ_MODEL`).

> Groq retires models from time to time. The first model I tried, `llama-3.3-70b-versatile`, returned `404 model_not_found` and had to be replaced. If you see a 404, check Groq's current model list and set `GROQ_MODEL`.

## 5. Test results (pass / fail)
Full details are in [View Test Log](4.mini-project/expense-budget-advisor/tests/test-log.md)

**A. Offline logic tests (no API):** `python -m pytest tests -v` → `PASTE RESULT, e.g. 23 passed`.
They cover validation errors, the UPI/account-number block, pandas totals, refund netting, budget gap, search and forecast, invalid AI JSON, API exceptions, and checks that only blank-category descriptions are sent to the AI.

**B. Live AI categorisation tests: 14 inputs, `openai/gpt-oss-120b`** (`python run_tests.py --prompt categorise_v1|v2`)

| # | Description | Amount | Expected | v1 | v2 | Note |
|---|---|---:|---|---|---|---|
| 1 | Swiggy order | 342 | Food | PASS | PASS | |
| 2 | Uber ride to office | 215 | Travel | PASS | PASS | |
| 3 | Airtel mobile recharge | 399 | Bills | PASS | PASS | |
| 4 | Apollo Pharmacy medicines | 540 | Health | PASS | PASS | |
| 5 | Myntra shirt | 1299 | Shopping | PASS | PASS | |
| 6 | Electricity bill TNEB | 1320 | Bills | PASS | PASS | |
| 7 | Weekend trip - cab | 1850 | Travel | PASS | PASS | |
| 8 | PVR movie tickets | 700 | Other | PASS | PASS | |
| 9 | Myntra refund | -1299 | Shopping | PASS | PASS | **Edge:** negative amount |
| 10 | Zomato refund | -120 | Food | PASS | PASS | **Edge:** negative amount |
| 11 | Swiggy Instamart | 760 | Food (or Shopping) | PASS | PASS | **Edge:** fits two categories |
| 12 | Amazon Prime renewal | 1499 | Bills (or Shopping) | PASS | PASS | **Edge:** fits two categories |
| 13 | Pharmacy - vitamins | 430 | Health (or Shopping/Food) | PASS | PASS | **Edge:** fits two categories |
| 14 | xyzzy 123 misc | 50 | Other | PASS | PASS | **Edge:** meaningless text |

**Score:** v1 = 14/14 pass, 14/14 exact. v2 = 14/14 pass, 14/14 exact.

**C. End-to-end on the sample CSV:** total spend ₹54,131.00 against a ₹30,000 budget shows 180.4% used and the over-budget warning. The total matches an independent pandas sum of the file.

## 6. Improvement and re-test
- **The one prompt change:** `categorise_v1` → `categorise_v2` adds tie-break rules (for example: quick-commerce groceries → Food, subscriptions → Bills, refunds → category of what was refunded).
- **Same conditions:** same model, same 14 inputs, temperature 0.
- **Result:** no measurable difference. Both prompts scored 14/14, so **the change did not help on this test set**.
- **Why, honestly:** the model already handled all 14 inputs, including both refunds and the three two-category cases, with the baseline prompt. A perfect score also does not prove accuracy on unseen expenses: the test set is small, and my v2 rules follow the same labelling convention as the "expected" column.
- **Decision:** v2 stays as the default because it states the labelling convention explicitly, not because it was shown to be better. A stronger evaluation would use more, and harder, descriptions.

## 7. Responsible AI checks
- ✅ **Advice is general, not financial advice.** Stated in the app header and under the advice, and in the prompt.
- ✅ **No account numbers or UPI IDs in the CSV.** The app rejects descriptions that look like them, so they never reach the AI.
- ✅ **No real personal or confidential data.** The sample is synthetic, and the app tells users not to upload real data.
- ✅ **The AI never calculates.** All totals and the budget gap come from pandas, and the number guard flags invented figures.
- ✅ **Data minimisation.** The AI sees only descriptions of blank rows, and category totals.
- ✅ **No secrets in the repo.** The key is read from Streamlit secrets or `.env`; `.env` is git-ignored and `.env.example` holds a placeholder.
- ✅ **Failures are visible, not silent.** Invalid AI output is replaced with `Other` and listed in the UI.

## 8. Run locally
**Windows (PowerShell):**
```powershell
git clone https://github.com/Surendhar-cr7/github-template-kit---44130475-.git
cd github-template-kit---44130475-
python -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser   # once
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env        # then put your own key in .env
streamlit run app.py
```
**macOS / Linux:**
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env               # then put your own key in .env
streamlit run app.py
```
Get a free key at [console.groq.com](https://console.groq.com). Then open the app, tick **Use the sample CSV** and click **Categorise & get advice**.

**Tests:**
```bash
pip install pytest
python -m pytest tests -v                      # offline, no key needed
python run_tests.py --prompt categorise_v1     # live AI tests (needs a key)
python run_tests.py --prompt categorise_v2
```

## 9. Deploy on Streamlit Community Cloud
1. Push the repo to GitHub (`.env`, `.venv` and `.streamlit/secrets.toml` are git-ignored).
2. On [share.streamlit.io](https://share.streamlit.io) create an app from the repo with main file `app.py`.
3. Open **App settings → Secrets** and add:
   ```toml
   GROQ_API_KEY = "your-key-here"
   ```
4. Open the live app, tick **Use the sample CSV**, and confirm it runs end to end.

The key lives only in the app's Secrets, never in the code.

## 10. Configuration
| Name | Where | Default | Purpose |
|---|---|---|---|
| `GROQ_API_KEY` | secrets or `.env` | none (required) | Groq authentication |
| `GROQ_MODEL` | `.env` / environment | `openai/gpt-oss-120b` | Model override |
| `CATEGORISE_PROMPT` | `.env` / environment | `categorise_v2` | Prompt file in `prompts/` to use |
| `MONTHLY_BUDGET` | secrets or `.env` | `30000` | Starting value of the budget box |

## 11. Project structure
```
expense-budget-advisor/
├── app.py                  Streamlit UI
├── advisor.py              validation, Groq calls, pandas totals, search, forecast
├── requirements.txt
├── data/
│   └── monthly_expenses.csv    synthetic sample (63 rows)
├── prompts/
│   ├── categorise_v1.txt
│   ├── categorise_v2.txt
│   └── advice.txt
├── tests/
│   └── test_logic.py       offline tests (fake AI client, no network)
├── run_tests.py            live categorisation tests, writes test-results-*.md
├── test-log.md             pass / fail log
├── .env.example            placeholders only, no secrets
├── .streamlit/secrets.toml.example
└── .gitignore
```

## 12. Limitations and future work
- The estimate for next month is a simple run rate. It ignores seasonality and one-off costs such as rent, so treat it as a rough guide.
- The live test set has only 14 inputs. A larger, harder set would be a better measure of categorisation accuracy.
- The number guard is a heuristic. It can miss a wrong figure or flag a harmless one, so the tables remain the source of truth.
- Categories are fixed at six. Custom categories and per-category budgets are natural next steps.
- Only one month is analysed at a time. Multi-month trends would need a different upload format.

---
*General budgeting information only. This is not financial advice.*
