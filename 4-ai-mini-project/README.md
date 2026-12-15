# 4. AI Mini-Project: Personal Expense Budget Advisor

**Author:** Surendhar B | **Reg. No.:** 44130475
**Course:** T.I.M.E. Generative AI Placement Training (Mini-Project AI-07)
**Live app:** https://m34cvgcrzackpoy5mhextn.streamlit.app/
**Code:** [`src/expense-budget-advisor/`](src/expense-budget-advisor/) (full project README: [`src/expense-budget-advisor/README.md`](src/expense-budget-advisor/README.md))
**Stack:** Python, Streamlit, Groq API (`openai/gpt-oss-120b`), pandas, Plotly

## Problem (one line)
People cannot say where last month's money went, because bank/UPI statements list merchants but not categories.

## Solution: what the AI does, step by step
1. User uploads a month of expenses as a CSV (some categories blank).
2. pandas validates the file (empty file, missing columns, bad amounts, bad dates) and blocks rows that look like UPI IDs or account numbers.
3. **AI step 1:** the model assigns a category (Food, Travel, Bills, Shopping, Health, Other) to the blank rows. It sees only the unique descriptions, never amounts or dates.
4. pandas calculates all totals, the budget gap and the next-month estimate. **The AI never does arithmetic.**
5. **AI step 2:** the model gets only the category totals and writes the 3 biggest saving opportunities and a summary of at most 120 words.
6. Checks run on the AI output (valid JSON, allowed categories, word limit, invented-number guard) and the app shows charts, advice and a downloadable sheet.

## Prompts used
Stored in [`src/expense-budget-advisor/prompts/`](src/expense-budget-advisor/prompts/):
- `categorise_v1.txt`: baseline categorisation prompt (6 categories, strict JSON, no arithmetic)
- `categorise_v2.txt`: v1 plus tie-break rules for descriptions that fit two categories
- `advice.txt`: three saving opportunities plus a short summary, JSON output, no new numbers

Settings: temperature 0, JSON response mode, batches of up to 40 descriptions.

## Working demo: sample input and output
Full write-up: [`samples/sample-input-output.md`](samples/sample-input-output.md). Screenshots of the live run are in the `samples` folder.

- **Input:** `data/monthly_expenses.csv` (synthetic, 63 rows, 45 with blank categories, 2 refunds)
- **Output:** total spend Rs 54,131.00; category totals Bills 20,447 / Food 13,304 / Shopping 9,245 / Travel 6,015 / Health 4,170 / Other 950; three saving tips; December estimate Rs 55,935.37
- The six category totals add up to the total spend, and the search total matches the budget total.
- With a Rs 30,000 budget the same data shows 180.4% used and the over-budget warning. In the screenshot run the budget was Rs 500,000, so it shows "Within budget".

## Testing
**Live categorisation tests (14 inputs):**
| Version | Passed | Failed |
|---|---|---|
| categorise_v1 | 14 | 0 |
| categorise_v2 | 14 | 0 |

Inputs covered normal merchants, two refunds (negative amounts), three descriptions that fit two categories, and one meaningless input (`xyzzy 123 misc`).

**Offline logic tests (no API):** `python -m pytest tests -v` -> <PASTE RESULT, e.g. 23 passed>

Details: `src/expense-budget-advisor/tests/` and `run_tests.py`.

### Failure observations
- The categorisation test set had no failed cases, so there are no wrong categories to explain.
- **AI wording error (found in the live demo):** the AI summary called the Rs 500,000 budget an "annual budget", but it is monthly. The figures were correct (they come from pandas), but the AI described them wrongly. The number guard checks figures, not wording, so it did not catch this. Possible fix: state in the advice prompt that the budget is for one month.
- One failure happened during development: the first model, `llama-3.3-70b-versatile`, returned `404 model_not_found` because Groq retired it. I switched to `openai/gpt-oss-120b` and made the model configurable with `GROQ_MODEL`.
- A perfect score on only 14 easy inputs does not prove the app is accurate on unseen expenses.

## Improvement
- **Change made:** `categorise_v1` -> `categorise_v2` (added tie-break rules, e.g. quick-commerce groceries -> Food, subscriptions -> Bills, refunds -> category of the refunded item).
- **Re-test:** same model, same 14 inputs, temperature 0.
- **Result:** no measurable difference (14/14 before and after). The change did not help on this test set. I kept v2 because it states the labelling rules explicitly, not because it was proven better.

## Responsible AI
| Risk | Check applied |
|---|---|
| Hallucinated numbers | AI never calculates; all totals come from pandas; a guard flags any figure in the AI text that was not in its input |
| Wrong wording in AI text | Seen in the demo ("annual budget"); tables remain the source of truth, and the advice is labelled general guidance |
| Invalid or off-list AI output | JSON validation; unknown categories become "Other" and are listed in the UI; summaries over 120 words are retried then truncated |
| Privacy | Rows that look like UPI IDs or account numbers are rejected before reaching the AI; the AI sees only descriptions of blank rows and category totals; the sample data is synthetic |
| Bad financial advice | Advice is labelled general information, not financial advice |
| Secrets | API key is read from Streamlit secrets or `.env`; `.env` is git-ignored |

## Run it
```
cd src/expense-budget-advisor
pip install -r requirements.txt
streamlit run app.py
```
Set `GROQ_API_KEY` first (free key at console.groq.com).
