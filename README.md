# My AI Portfolio

> Practical generative AI work: prompt refinement, debugging AI-written code, fact-checking AI outputs, and a working AI app.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![Groq API](https://img.shields.io/badge/Groq_API-F55036)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222222?logo=github&logoColor=white)

**Student name:** Surendhar B  
**Course / Batch:** T.I.M.E. Generative AI Module — Batch TI10  
**GitHub username:** [@Surendhar-cr7](https://github.com/Surendhar-cr7)  
**Portfolio website:** [surendhar-cr7.github.io/my-ai-portfolio](https://surendhar-cr7.github.io/my-ai-portfolio/)  
**Live mini-project:** [Personal Expense Budget Advisor](https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/)
**Live invoice app:** [AI Invoice Data Extraction](https://my-ai-portfolio-adjepym3ewg2zoxsrpa26j.streamlit.app/)

### 🚀 [Try the live app: Personal Expense Budget Advisor](https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/)

*The app is hosted on a free plan, so the first load can take a few seconds to wake up.*

---

## About

This repository holds my individual coursework and mini-project for the T.I.M.E. Generative AI Module. It covers prompt testing, debugging AI-written Python code, checking AI-generated office drafts, and building a working expense tracker app.

**How I used AI:** I used AI tools (including Claude) as a helper, and I tested, debugged and verified the outputs myself.

---

## Featured Project: Personal Expense Budget Advisor

![Preview of uploaded expenses](4-ai-mini-project/samples/1-preview.png)

**The problem:** Many people don't know where their monthly money actually goes. This app turns a plain list of transactions into clear categories, totals and saving tips.

### How it works

1. **Upload:** The user uploads a CSV of monthly expenses, or uses the built-in sample file.
2. **Categorise:** The AI (`openai/gpt-oss-120b` through the Groq API, using prompt `categorise_v2`) fills only the blank categories. In the sample data, 45 of 63 rows had no category.
3. **Calculate:** `pandas` computes all totals, shares and the budget gap, so the AI never does the math.
4. **Advise:** The app gives saving tips based on the actual category totals.

### What the app shows

**Budget check and spending breakdown:** total spend (refunds netted), remaining budget, percentage used, and a category pie chart with a table.

![Budget check and spend by category](4-ai-mini-project/samples/2-budget-and-categories.png)

**AI budget advice and future spending estimate:** three practical tips, plus a simple run-rate projection for next month.

![AI advice and future spending estimate](4-ai-mini-project/samples/3-advice-and-forecast.png)

**Categorised expense sheet:** every row shows whether its category was `provided` in the CSV or filled in by the `AI`, with a CSV download.

![Categorised expense sheet](4-ai-mini-project/samples/4-categorised-sheet.png)

**Search your expenses:** search by keyword and filter by category, payment mode or date, with a live net total.

![Search expenses](4-ai-mini-project/samples/5-search.png)

### Responsible AI

- Math stays in `pandas`, not in the LLM, to avoid wrong numbers.
- Each row is labelled `provided` or `AI`, so the user can see what the AI decided.
- The advice is labelled as general budgeting tips, not financial advice.
- Users are told not to upload real personal data, account numbers or UPI IDs.
- The forecast states its assumption: it is a simple run-rate and ignores seasonality and planned expenses.

[Live app](https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/) · [Project folder with workflow, prompts, test results and re-test](4-ai-mini-project/) · [Sample input and output](4-ai-mini-project/samples/sample-input-output.md)

---

## What I Learned

| Skill | What I did |
| :--- | :--- |
| **Prompt Refinement** | Took basic prompts, added clear rules and output formats, and scored the results before and after. |
| **Debugging AI Code** | Spotted mistakes in AI-generated Python, like a retired Groq model throwing a `404` error, and fixed them. |
| **Fact-Checking AI Outputs** | Generated a summary, an email and a slide outline, then manually verified dates, numbers and wording. |
| **Building an AI App** | Combined Python, Streamlit, `pandas` and the Groq API into a usable expense categoriser. |
| **Testing & Responsible AI** | Ran multiple test inputs, logged failures honestly, and kept math inside `pandas`. |

**My main takeaway:** AI is fast at first drafts, but its output must always be checked, and calculations belong in code, not in the model.

---

## Explore the Work

| Section | What is inside |
| :--- | :--- |
| 📝 [1-prompt-templates](1-prompt-templates/prompts.md) | Five tasks comparing my original weak prompt, improved prompt, and checklist scores. |
| 🐛 [2-ai-coding](2-ai-coding/) | AI-assisted invoice data extraction app (Python, Streamlit), with development logs and test results. |
| 📋 [3-productivity](3-productivity/) | One AI-drafted summary, email and slide outline, with notes on what I checked in each. |
| 💰 [4-ai-mini-project](4-ai-mini-project/) | Problem statement, workflow, prompts, screenshots, test results, improvement re-test, and Responsible AI checks. |
| 🪞 [5-reflection](5-reflection.md) | What AI handled well, where it struggled, and what I would do differently next time. |

---

## Tools Used

Python · Streamlit · pandas · Groq API · GitHub Pages
improve this
