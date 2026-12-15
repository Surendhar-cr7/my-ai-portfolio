# Test log - Personal Expense Budget Advisor (AI-07)

## A. Offline logic tests (no API) - DONE
Command: `python -m pytest tests -v`
Result: **20 passed, 0 failed** (run on 2026-12-14).

| # | What is tested | Result |
|---|---|---|
| 1 | Empty file is rejected with a clear message | PASS |
| 2 | Missing required column is rejected | PASS |
| 3 | Non-numeric amount is rejected | PASS |
| 4 | Date not in YYYY-MM-DD is rejected | PASS |
| 5 | UPI ID in description is blocked | PASS |
| 6 | Account number in description is blocked | PASS |
| 7 | Unknown category value is treated as blank | PASS |
| 8 | Sample CSV is valid: 63 rows, blanks present, refund present | PASS |
| 9 | Category totals, refund netting and budget gap (pandas) | PASS |
| 10 | Sample category totals add up to the overall total | PASS |
| 11 | Only blank-category descriptions are sent to the LLM (no amounts, no provided rows) | PASS |
| 12 | Invalid AI category becomes "Other" with a note | PASS |
| 13 | Missing AI id becomes "Other"; lower-case category is normalised | PASS |
| 14 | Invalid JSON from the AI raises a clear error | PASS |
| 15 | Wrong shape / empty AI result raises a clear error | PASS |
| 16 | API exception is wrapped in a clear error | PASS |
| 17 | Advice happy path; payload contains only totals + budget numbers | PASS |
| 18 | Invented numbers in AI advice are flagged | PASS |
| 19 | Summary over 120 words is retried, then truncated | PASS |
| 20 | Advice naming categories not in the totals is rejected | PASS |

## B. AI categorisation tests (real Groq calls) - TO RUN
These need your `GROQ_API_KEY`, so they have **not** been run yet. Do not fill in results by hand - run:

```
python run_tests.py --prompt categorise_v1
python run_tests.py --prompt categorise_v2
```

Each command writes `test-results-<prompt>.md` (14 inputs, including refunds and descriptions that fit two categories). Paste the two tables below.

### v1 (baseline prompt)
_paste test-results-categorise_v1.md here_

### v2 (after the ONE prompt change)
_paste test-results-categorise_v2.md here_

## C. Improvement and re-test
- **Single change:** v2 adds tie-break rules to the categorisation prompt (nothing else changed: same model, same inputs, temperature 0).
- **Result:** _fill in from the two tables: pass count v1 -> v2, exact-match count v1 -> v2, and which rows changed._
- **Honest note:** the "Expected" column is my own labelling convention (for example subscriptions = Bills). v2 spells that convention out, so a v2 gain shows the prompt now matches the convention, not that the model became smarter. If v2 did not help, or made a row worse, say so here.

## D. End-to-end check on the deployed app - TO DO
- [ ] Sample CSV runs end-to-end on Streamlit Community Cloud
- [ ] Over-budget warning appears when the budget is below total spend
- [ ] Downloaded CSV has no blank categories
