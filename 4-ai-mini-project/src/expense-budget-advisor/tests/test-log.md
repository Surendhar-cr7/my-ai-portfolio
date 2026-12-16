# Test log - Personal Expense Budget Advisor (AI-07)

## A. Offline logic tests (no API) - DONE
Command: `python -m pytest tests -v`
Result: **23 passed, 0 failed** (run on 2026-12-16).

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
| 21 | Search applies the text query and filters | PASS |
| 22 | Next-month estimate scales net and category totals | PASS |
| 23 | No estimate with fewer than seven days of data | PASS |

## B. AI categorisation tests (real Groq calls) - DONE
Run on 2026-12-16 with `openai/gpt-oss-120b`, using the same 14 inputs for both prompts:

```
python run_tests.py --prompt categorise_v1
python run_tests.py --prompt categorise_v2
```

### v1 (baseline prompt)
| # | Description | Amount | Expected | Also OK | Got | Pass | Exact | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | Swiggy order | 342 | Food | - | Food | PASS | yes | clear case |
| 2 | Uber ride to office | 215 | Travel | - | Travel | PASS | yes | clear case |
| 3 | Airtel mobile recharge | 399 | Bills | - | Bills | PASS | yes | clear case |
| 4 | Apollo Pharmacy medicines | 540 | Health | - | Health | PASS | yes | clear case |
| 5 | Myntra shirt | 1299 | Shopping | - | Shopping | PASS | yes | clear case |
| 6 | Electricity bill TNEB | 1320 | Bills | - | Bills | PASS | yes | clear case |
| 7 | Weekend trip - cab | 1850 | Travel | - | Travel | PASS | yes | clear case |
| 8 | PVR movie tickets | 700 | Other | - | Other | PASS | yes | entertainment |
| 9 | Myntra refund | -1299 | Shopping | - | Shopping | PASS | yes | EDGE: negative amount (refund) |
| 10 | Zomato refund | -120 | Food | - | Food | PASS | yes | EDGE: negative amount (refund) |
| 11 | Swiggy Instamart | 760 | Food | Shopping | Food | PASS | yes | EDGE: fits two categories |
| 12 | Amazon Prime renewal | 1499 | Bills | Shopping | Bills | PASS | yes | EDGE: fits two categories |
| 13 | Pharmacy - vitamins | 430 | Health | Shopping, Food | Health | PASS | yes | EDGE: fits two categories |
| 14 | xyzzy 123 misc | 50 | Other | - | Other | PASS | yes | EDGE: meaningless description |

**Pass (expected or acceptable): 14/14**  
**Exact match with the labelling convention: 14/14**

### v2 (after the ONE prompt change)
| # | Description | Amount | Expected | Also OK | Got | Pass | Exact | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | Swiggy order | 342 | Food | - | Food | PASS | yes | clear case |
| 2 | Uber ride to office | 215 | Travel | - | Travel | PASS | yes | clear case |
| 3 | Airtel mobile recharge | 399 | Bills | - | Bills | PASS | yes | clear case |
| 4 | Apollo Pharmacy medicines | 540 | Health | - | Health | PASS | yes | clear case |
| 5 | Myntra shirt | 1299 | Shopping | - | Shopping | PASS | yes | clear case |
| 6 | Electricity bill TNEB | 1320 | Bills | - | Bills | PASS | yes | clear case |
| 7 | Weekend trip - cab | 1850 | Travel | - | Travel | PASS | yes | clear case |
| 8 | PVR movie tickets | 700 | Other | - | Other | PASS | yes | entertainment |
| 9 | Myntra refund | -1299 | Shopping | - | Shopping | PASS | yes | EDGE: negative amount (refund) |
| 10 | Zomato refund | -120 | Food | - | Food | PASS | yes | EDGE: negative amount (refund) |
| 11 | Swiggy Instamart | 760 | Food | Shopping | Food | PASS | yes | EDGE: fits two categories |
| 12 | Amazon Prime renewal | 1499 | Bills | Shopping | Bills | PASS | yes | EDGE: fits two categories |
| 13 | Pharmacy - vitamins | 430 | Health | Shopping, Food | Health | PASS | yes | EDGE: fits two categories |
| 14 | xyzzy 123 misc | 50 | Other | - | Other | PASS | yes | EDGE: meaningless description |

**Pass (expected or acceptable): 14/14**  
**Exact match with the labelling convention: 14/14**

## C. Improvement and re-test
- **Single change:** v2 adds tie-break rules to the categorisation prompt (nothing else changed: same model, same inputs, temperature 0).
- **Result:** v1 14/14, v2 14/14 (pass and exact match). No rows changed, so v2 made no measurable difference on this test set.
- **Honest note:** the "Expected" column is my own labelling convention (for example subscriptions = Bills). v2 spells that convention out, so a v2 gain shows the prompt now matches the convention, not that the model became smarter. If v2 did not help, or made a row worse, say so here.

## D. End-to-end check on the deployed app
- [x] Sample CSV runs end-to-end on Streamlit Community Cloud
- [x] Over-budget warning appears when the budget is below total spend
- [x] Downloaded CSV has no blank categories
