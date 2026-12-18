<p align="center">
  <img src="assets/banner.svg" alt="Surendhar B: I build AI tools, then check what they tell me. A ledger shows expenses sorted into categories by an AI." width="100%">
</p>

<p align="center">
  <a href="https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/"><img src="https://img.shields.io/badge/Live_App-Expense_Budget_Advisor-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Expense Budget Advisor live app"></a>
  <a href="https://my-ai-portfolio-adjepym3ewg2zoxsrpa26j.streamlit.app/"><img src="https://img.shields.io/badge/Live_App-Invoice_Extraction-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Invoice extraction live app"></a>
  <a href="https://surendhar-cr7.github.io/my-ai-portfolio/"><img src="https://img.shields.io/badge/Portfolio_Site-GitHub_Pages-16202B?style=for-the-badge&logo=github&logoColor=white" alt="Portfolio site"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white" alt="pandas">
  <img src="https://img.shields.io/badge/Groq_API-F55036" alt="Groq API">
  <img src="https://img.shields.io/badge/Tests-23_passed-1B5F2E" alt="23 tests passed">
</p>

<p align="center">
  <a href="#the-expense-advisor">The app</a> &nbsp;|&nbsp;
  <a href="#who-does-what">Who does what</a> &nbsp;|&nbsp;
  <a href="#results">Results</a> &nbsp;|&nbsp;
  <a href="#responsible-ai">Responsible AI</a> &nbsp;|&nbsp;
  <a href="#what-i-learned">What I learned</a> &nbsp;|&nbsp;
  <a href="#the-coursework">Coursework</a> &nbsp;|&nbsp;
  <a href="#run-it-yourself">Run it yourself</a>
</p>

<p align="center"><sub>Both apps run on a free plan, so the first load can take a few seconds to wake up.</sub></p>

---

Generative AI coursework from the **T.I.M.E. Generative AI Module (Batch TI10)** by **Surendhar B** ([@Surendhar-cr7](https://github.com/Surendhar-cr7)): refined prompts, debugged AI-written code, fact-checked drafts, and a live expense advisor where the AI sorts and advises but every number comes from pandas.

I used AI tools, including Claude, as a helper. I tested, debugged and verified every output myself.

<table align="center">
  <tr>
    <td align="center" width="33%"><h3>23 of 23</h3>offline logic tests passed</td>
    <td align="center" width="33%"><h3>14 of 14</h3>live categorisation tests, both prompts</td>
    <td align="center" width="33%"><h3>45 of 63</h3>sample rows categorised by the AI</td>
  </tr>
</table>

---

## The expense advisor

**The problem:** Many people can't say where last month's money went. Bank and UPI statements list merchants but not categories. This app turns a plain list of transactions into clear categories, totals and saving tips.

<p align="center">
  <img src="4-ai-mini-project/samples/1-preview.png" alt="Preview of the uploaded expenses file in the app" width="85%">
</p>

<p align="center">
  <a href="https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/"><b>Try the live app</b></a> &nbsp;|&nbsp;
  <a href="4-ai-mini-project/">Project folder: workflow, prompts, tests</a> &nbsp;|&nbsp;
  <a href="4-ai-mini-project/samples/sample-input-output.md">Sample input and output</a>
</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <b>Budget check and spending breakdown</b><br>
      Total spend (refunds netted), remaining budget, percentage used, and a pie chart with a category table.<br><br>
      <img src="4-ai-mini-project/samples/2-budget-and-categories.png" alt="Budget check and spend by category">
    </td>
    <td width="50%" valign="top">
      <b>AI advice and next-month estimate</b><br>
      Three practical tips, plus a simple run-rate projection for next month.<br><br>
      <img src="4-ai-mini-project/samples/3-advice-and-forecast.png" alt="AI advice and future spending estimate">
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b>Categorised expense sheet</b><br>
      Every row shows whether its category was <code>provided</code> in the CSV or filled in by the <code>AI</code>, with a CSV download.<br><br>
      <img src="4-ai-mini-project/samples/4-categorised-sheet.png" alt="Categorised expense sheet">
    </td>
    <td width="50%" valign="top">
      <b>Search your expenses</b><br>
      Search by keyword and filter by category, payment mode or date, with a live net total.<br><br>
      <img src="4-ai-mini-project/samples/5-search.png" alt="Search expenses">
    </td>
  </tr>
</table>

---

## Who does what

<p align="center">
  <img src="assets/pipeline.svg" alt="Six steps: you upload a CSV; pandas validates the file; the AI categorises blank rows; pandas totals and compares to the budget; the AI writes three saving tips from category totals; Streamlit shows the results." width="100%">
</p>

Each row in the downloaded sheet is marked `provided` or `AI`, so you can always see what the model decided.

---

## Results

| Check | Result |
| :--- | :--- |
| Offline logic tests (no API) | **23 passed, 0 failed** |
| Live AI categorisation, prompt `categorise_v1` | **14 of 14 correct** |
| Live AI categorisation, prompt `categorise_v2` | **14 of 14 correct** |
| Sample data | 63 rows, 45 with a blank category (filled by the AI), 2 refunds |
| Sample month against a ₹5,00,000 budget | Net spend ₹54,131 is **10.8% used**, with ₹4,45,869 left |
| End-to-end test at a ₹30,000 budget | **180.4% used**, with the over-budget warning |

<p align="center">
  <img src="assets/budget-meter.svg" alt="Net spend of 54,131 rupees drawn on one scale against two budgets: 10.8 percent of a 5,00,000 rupee budget, and 180.4 percent of a 30,000 rupee budget." width="100%">
</p>

<p align="center">
  <img src="assets/test-log.png" alt="Screenshot of the test log page: 23 passed, 0 failed, run on 2026-12-16, with each offline test marked PASS." width="85%">
  <br>
  <sub>The offline test log: 23 passed, 0 failed, run on 2026-12-16.</sub>
</p>

> **Honest note:** prompt v2 did not score higher than v1, because both already passed all 14 test cases. v2 stays as the default because it states the labelling rules explicitly, not because it was shown to be better. A perfect score on 14 inputs also does not prove accuracy on expenses I have not seen, so a larger, harder test set is the next step.

<details>
<summary><b>See all 14 live test cases</b></summary>

<br>

| # | Description | Amount | Expected | v1 | v2 | Note |
| :-: | :--- | ---: | :--- | :-: | :-: | :--- |
| 1 | Swiggy order | 342 | Food | PASS | PASS | |
| 2 | Uber ride to office | 215 | Travel | PASS | PASS | |
| 3 | Airtel mobile recharge | 399 | Bills | PASS | PASS | |
| 4 | Apollo Pharmacy medicines | 540 | Health | PASS | PASS | |
| 5 | Myntra shirt | 1299 | Shopping | PASS | PASS | |
| 6 | Electricity bill TNEB | 1320 | Bills | PASS | PASS | |
| 7 | Weekend trip - cab | 1850 | Travel | PASS | PASS | |
| 8 | PVR movie tickets | 700 | Other | PASS | PASS | |
| 9 | Myntra refund | -1299 | Shopping | PASS | PASS | Edge: negative amount |
| 10 | Zomato refund | -120 | Food | PASS | PASS | Edge: negative amount |
| 11 | Swiggy Instamart | 760 | Food (or Shopping) | PASS | PASS | Edge: fits two categories |
| 12 | Amazon Prime renewal | 1499 | Bills (or Shopping) | PASS | PASS | Edge: fits two categories |
| 13 | Pharmacy - vitamins | 430 | Health (or Shopping/Food) | PASS | PASS | Edge: fits two categories |
| 14 | xyzzy 123 misc | 50 | Other | PASS | PASS | Edge: meaningless text |

Settings: temperature `0`, JSON response mode, model `openai/gpt-oss-120b` through the Groq API. [Read the full test log](https://surendhar-cr7.github.io/my-ai-portfolio/4-ai-mini-project/src/expense-budget-advisor/tests/test-log.html).

</details>

---

## Responsible AI

| Commitment | How it is done |
| :--- | :--- |
| **Math stays in code** | Totals, shares, the budget gap and the forecast come from pandas. The AI never calculates. |
| **Minimal data to the AI** | Categorisation sees only the descriptions of blank rows. Advice sees only category totals. |
| **Private data blocked** | Rows that look like a UPI ID or a long account number are rejected before anything is sent. The sample data is synthetic. |
| **Decisions you can see** | Every row is marked `provided` or `AI`. Invalid AI output becomes `Other` and is listed on screen. |
| **Number guard** | A check flags any figure in the AI's text that was not in the data it was given. |
| **Honest labels** | Advice is general budgeting information, not financial advice. The forecast is a simple run-rate and says so. |

---

## What I learned

| Skill | What I did |
| :--- | :--- |
| **Prompt refinement** | Took basic prompts, added clear rules and output formats, and scored the results before and after. |
| **Debugging AI code** | Built an invoice data extraction app with AI help, kept development logs, and fixed a retired Groq model returning a `404` in the expense app. |
| **Fact-checking AI outputs** | Generated a summary, an email and a slide outline, then manually verified dates, numbers and wording. |
| **Building an AI app** | Combined Python, Streamlit, pandas and the Groq API into a usable expense categoriser. |
| **Testing and Responsible AI** | Ran multiple test inputs, logged failures honestly, and kept math inside pandas. |

> **Main takeaway:** AI is fast at first drafts, but its output must always be checked, and calculations belong in code, not in the model.

---

## The coursework

| Folder | What is inside |
| :--- | :--- |
| 📝 [1-prompt-templates](1-prompt-templates/prompts.md) | Five tasks comparing my original weak prompt, my improved prompt, and checklist scores. |
| 🐛 [2-ai-coding](2-ai-coding/) | AI-assisted invoice data extraction app (Python, Streamlit), with development logs and test results. |
| 📋 [3-productivity](3-productivity/) | One AI-drafted summary, email and slide outline, with notes on what I checked in each. |
| 💰 [4-ai-mini-project](4-ai-mini-project/) | Problem statement, workflow, prompts, screenshots, test results, the re-test and the Responsible AI checks. |
| 🪞 [5-reflection](5-reflection.md) | What AI handled well, where it struggled, and what I would do differently next time. |

---

## Run it yourself

<details>
<summary><b>Windows (PowerShell) setup and tests</b></summary>

<br>

```powershell
git clone https://github.com/Surendhar-cr7/my-ai-portfolio.git
cd my-ai-portfolio\4-ai-mini-project\src\expense-budget-advisor   # the folder that contains app.py
python -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser   # once
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env        # then put your own Groq key in .env
streamlit run app.py
```

Get a free key at [console.groq.com](https://console.groq.com). Open the app, tick **Use the sample CSV** and click **Categorise & get advice**.

Run the offline tests, which need no key:

```powershell
pip install pytest
python -m pytest tests -v
```

The key is read from Streamlit secrets or `.env`. `.env` is git-ignored, so it never reaches GitHub.

</details>

---

## What I would improve next

- Build a larger, harder test set (30 or more tricky expenses) to see whether `categorise_v1` and `categorise_v2` actually differ.
- Add custom categories and per-category budgets.
- Support multi-month uploads for trend analysis.

---

<p align="center"><sub>Built by Surendhar B for the T.I.M.E. Generative AI Module. General budgeting information only, not financial advice.</sub></p>
