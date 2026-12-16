# Sample input and output (live demo run)

Run date: 15 Dec 2026
App: https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/
Model: `openai/gpt-oss-120b` via Groq | Categorisation prompt: `categorise_v2`

Screenshots of this run are in this folder.

## Input
- File: `data/monthly_expenses.csv` (synthetic, November 2026)
- 63 rows loaded, **45 rows have a blank category** (the AI fills them), 2 rows are refunds
- Monthly budget entered in the app: Rs 500,000

First rows of the input (category blank = the AI fills it):

| date | description | amount | payment_mode | category |
|---|---|---|---|---|
| 2026-11-01 | House rent | 12000 | UPI | Bills |
| 2026-11-01 | Swiggy order | 342 | UPI | (blank) |
| 2026-11-02 | BigBasket groceries | 1480 | UPI | Food |
| 2026-11-02 | Uber ride to office | 215 | UPI | (blank) |
| 2026-11-03 | Zomato dinner | 468 | Card | (blank) |
| 2026-11-04 | Netflix subscription | 649 | Card | (blank) |
| 2026-11-05 | Amazon order | 1899 | Card | (blank) |
| 2026-11-05 | Apollo Pharmacy medicines | 540 | UPI | (blank) |

## Output

### Budget check (calculated by pandas)
- Total spend (net of refunds): **Rs 54,131.00**
- Monthly budget: Rs 500,000.00 | Remaining: Rs 445,869.00
- 10.8% of budget used, shown as "Within budget"

### Spend by category (pandas totals)
| Category | Total (Rs) | Transactions | Share % |
|---|---|---|---|
| Bills | 20,447 | 11 | 37.8 |
| Food | 13,304 | 23 | 24.6 |
| Shopping | 9,245 | 10 | 17.1 |
| Travel | 6,015 | 11 | 11.1 |
| Health | 4,170 | 6 | 7.7 |
| Other | 950 | 2 | 1.8 |

### AI categorisation (spot check on rows the AI filled)
| Description | AI category | Sensible? |
|---|---|---|
| Swiggy order | Food | Yes |
| Uber ride to office | Travel | Yes |
| Zomato dinner | Food | Yes |
| Netflix subscription | Bills | Yes |
| Amazon order | Shopping | Yes |
| Apollo Pharmacy medicines | Health | Yes |
| Myntra shirt | Shopping | Yes |
| Swiggy Instamart | Food | Yes |

The output sheet has a `category_source` column showing `provided` or `AI` for every row.

### AI budget advice
1. **Food** - Plan weekly meals and cook at home to reduce dining-out expenses.
2. **Shopping** - Set a monthly limit and wait 48 hours before impulse purchases.
3. **Travel** - Use public transport or car-pool for short trips to cut travel costs.

AI summary shown by the app: it says the user is within budget and has a surplus, and encourages more tracking.

### Next-month estimate (calculated by pandas, not the AI)
- Projected net spend for December 2026: Rs 55,935.37
- Average net spend per day: Rs 1,804.37 (30 days of data, 1-30 Nov)

### Search and filters
- With no filter, the search shows 63 matching transactions with net total Rs 54,131.00, the same as the budget check.

## My checks on this output
- The six category totals add up to Rs 54,131.00, the same as total spend.
- Rs 54,131.00 / 30 days = Rs 1,804.37, and x 31 days = Rs 55,935.37, so the forecast is consistent.
- The search total (Rs 54,131.00 for 63 rows) matches the budget check total.

## Problem found in this run
The AI summary called the Rs 500,000 budget an **"annual budget"**. The budget is monthly. The numbers in the sentence were right (they came from pandas), but the AI described them wrongly. The number guard checks figures, not wording, so it did not catch this.

Possible fix: tell the advice prompt explicitly that the budget is for one month, and re-run.
