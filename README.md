# My AI Portfolio

Practical generative AI coursework: prompt refinement, debugging AI-written code, fact-checking drafts, and building working Streamlit apps.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![Groq API](https://img.shields.io/badge/Groq_API-F55036)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222222?logo=github&logoColor=white)

| | |
| :--- | :--- |
| **Student** | Surendhar B |
| **Course / Batch** | T.I.M.E. Generative AI Module — Batch TI10 |
| **GitHub** | [@Surendhar-cr7](https://github.com/Surendhar-cr7) |
| **Portfolio site** | [surendhar-cr7.github.io/my-ai-portfolio](https://surendhar-cr7.github.io/my-ai-portfolio/) |
| **Live apps** | [Personal Expense Budget Advisor](https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/) · [AI Invoice Data Extraction](https://my-ai-portfolio-adjepym3ewg2zoxsrpa26j.streamlit.app/) |

> **Try the main app:** [Personal Expense Budget Advisor](https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/)  
> *Hosted on a free tier, so the first load can take a few seconds to wake up.*

---

## About

This repository collects my individual coursework and mini-project for the T.I.M.E. Generative AI Module—covering prompt testing, debugging AI-generated Python, verifying AI-drafted office documents, and deploying a working expense tracker.

**How I used AI:** I used AI tools (including Claude) as a drafting and coding helper, then tested, debugged, and verified every output myself.

---

## Featured Project: Personal Expense Budget Advisor

![Preview of uploaded expenses](4-ai-mini-project/samples/1-preview.png)

**Problem:** Many people don't see where their monthly money actually goes. This app turns a plain CSV of transactions into categorised spending, totals, and practical saving tips.

### How it works

1. **Upload:** Load a CSV of monthly expenses, or try the built-in sample file.
2. **Categorise:** The LLM (`openai/gpt-oss-120b` via the Groq API, prompt `categorise_v2`) fills only blank categories. In the sample data, 45 of 63 rows had no category.
3. **Calculate:** `pandas` computes all totals, shares, and the budget gap—the model never touches the math.
4. **Advise:** The app generates saving tips grounded in the calculated category totals.

### App Walkthrough

**Budget check and spending breakdown** — Net total spend (refunds netted), remaining budget, percentage used, and a category pie chart with summary table.

![Budget check and spend by category](4-ai-mini-project/samples/2-budget-and-categories.png)

**AI advice and forecast** — Three practical saving tips alongside a simple run-rate projection for next month.

![AI advice and future spending estimate](4-ai-mini-project/samples/3-advice-and-forecast.png)

**Categorised expense sheet** — Every row is tagged `provided` (from the CSV) or `AI` (model-assigned), with one-click CSV export.

![Categorised expense sheet](4-ai-mini-project/samples/4-categorised-sheet.png)

**Search and filter** — Filter transactions by keyword, category, payment mode, or date with a live net total.

![Search expenses](4-ai-mini-project/samples/5-search.png)

### Responsible AI & Guardrails

- **Deterministic math:** All totals and shares run in `pandas`, not in the LLM.
- **Transparent labels:** Each row marks whether the category was `provided` or assigned by `AI`.
- **Clear disclaimers:** Tips are framed as general budgeting suggestions, not financial advice.
- **Privacy reminders:** Users are warned not to upload real personal data, account numbers, or UPI IDs.
- **Forecast limits:** Projections state that they use a simple run-rate and ignore seasonality or planned expenses.

[Live app](https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/) · [Project folder (workflow, prompts, test logs & re-test)](4-ai-mini-project/) · [Sample input & output](4-ai-mini-project/samples/sample-input-output.md)

---

## Other Live App: AI Invoice Data Extraction

A Python and Streamlit app from the AI-assisted coding module that extracts structured billing data from invoices. Includes development logs and test results in [`2-ai-coding/`](2-ai-coding/).

[Live app](https://my-ai-portfolio-adjepym3ewg2zoxsrpa26j.streamlit.app/) · [Source code & logs](2-ai-coding/)

---

## What I Learned

| Skill | What I did |
| :--- | :--- |
| **Prompt Refinement** | Rewrote weak prompts with clearer rules and output formats, then scored before vs. after. |
| **Debugging AI Code** | Caught and fixed errors in AI-generated Python, such as a retired Groq model returning a `404`. |
| **Fact-Checking Outputs** | Generated a summary, email, and slide outline, then manually checked dates, numbers, and wording. |
| **Building an AI App** | Wired Python, Streamlit, `pandas`, and the Groq API into a deployed expense categoriser. |
| **Testing & Responsible AI** | Ran multiple test inputs, logged failures honestly, and kept calculations in `pandas`. |

**Main takeaway:** AI speeds up first drafts, but every output needs verification—and math belongs in code, not in the model.

---

## Explore the Work

| Section | Contents |
| :--- | :--- |
| [1-prompt-templates](1-prompt-templates/prompts.md) | Five tasks comparing weak vs. improved prompts with checklist scores. |
| [2-ai-coding](2-ai-coding/) | AI-assisted invoice extraction app (Python, Streamlit), dev logs, and test results. |
| [3-productivity](3-productivity/) | AI-drafted summary, email, and slide outline with verification notes. |
| [4-ai-mini-project](4-ai-mini-project/) | Problem statement, workflow, prompts, screenshots, test results, re-test, and Responsible AI checks. |
| [5-reflection](5-reflection.md) | What AI handled well, where it struggled, and what I'd change next time. |

---

## Tools Used

Python · Streamlit · pandas · Groq API · GitHub Pages
