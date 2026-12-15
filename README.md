# My AI Portfolio

**Name:** Surendhar B  
**Course / Batch:** T.I.M.E. Generative AI Module — Batch TI10  
**GitHub:** [@Surendhar-cr7](https://github.com/Surendhar-cr7)  
**Portfolio Website:** [surendhar-cr7.github.io/my-ai-portfolio](https://surendhar-cr7.github.io/my-ai-portfolio/)  
**Live Mini-Project:** [Personal Expense Budget Advisor](https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/)  
**Contact:** [your email or LinkedIn link]

---

## About This Repository

This repository holds my individual coursework and mini-project for the T.I.M.E. Generative AI Module (Batch TI10). It covers prompt testing, debugging AI-written Python code, checking AI-generated office drafts, and building a working expense tracker app.

---

## How I Used AI

- **Tools:** [e.g. ChatGPT, Claude, Groq API]
- **What AI helped with:** [e.g. first drafts of code, prompt ideas, summaries and email drafts]
- **What I did myself:** Tested every output, fixed errors (like the retired Groq model `404` bug), verified dates and numbers, and wrote my own reflection.

---

## Skills Learned

- **Prompt Refinement:** Taking basic prompts, adding clear rules and output formats, and scoring the results before and after.
- **Debugging AI Code:** Spotting mistakes in AI-generated Python scripts—like a retired Groq model throwing a `404` error—and fixing them.
- **Fact-Checking AI Outputs:** Generating a summary, an email, and a slide outline, then manually verifying dates, numbers, and wording.
- **Building a Working AI App:** Combining Python, Streamlit, `pandas`, and the Groq API into a usable expense categoriser.
- **Testing & Responsible AI:** Running multiple test inputs, logging failures honestly, and keeping math inside `pandas` instead of letting the LLM guess numbers.

---

## Repository Contents

| Folder / File | What Is Inside |
| :--- | :--- |
| [1-prompt-templates](1-prompt-templates/prompts.md) | Five tasks comparing my original weak prompt, improved prompt, and checklist scores. |
| [2-ai-coding](2-ai-coding/) | AI-generated code, the retired model (`404`) bug I ran into, how I traced it, and the fix. |
| [3-productivity](3-productivity/) | One AI-drafted summary, email, and slide outline, along with notes on what I checked in each. |
| [4-ai-mini-project](4-ai-mini-project/) | **Personal Expense Budget Advisor**: problem statement, workflow, prompts, screenshots, test results, improvement re-test, and Responsible AI checks. |
| [5-reflection.md](5-reflection.md) | My notes on what AI handled well, where it struggled, and what I would do differently next time. |

---

## Mini-Project: Personal Expense Budget Advisor

**Live App:** [https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/](https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/)  
**Project Folder:** [4-ai-mini-project](4-ai-mini-project/)

![Expense Advisor screenshot](4-ai-mini-project/screenshot.png)

**Problem it solves:** [one line, e.g. many people don't know where their monthly money actually goes.]

> Note: the free Streamlit app may take about 30 seconds to wake up on your first visit.

### What It Does

- **Uploads Monthly Expenses:** Takes a CSV file of everyday spending transactions.
- **Categorises with Groq API:** Labels each expense into categories like Food, Travel, Bills, Shopping, or Health.
- **Calculates Totals with pandas:** Handles all sums, category shares, and breakdowns in `pandas` so there are no math errors.
- **Suggests Saving Tips:** Gives practical budget tips based on the user's actual category totals.
- **Includes Basic Guardrails:** Flags potential misclassifications and reminds users not to upload sensitive bank details.
- **Test result:** Tested [X] sample CSV files. [Y] had wrong categories at first, and I improved the prompt to fix them.

---

## Tools Used

Python • Streamlit • pandas • Groq API • GitHub Pages
