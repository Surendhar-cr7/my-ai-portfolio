# My AI Portfolio

[![Portfolio Website](https://img.shields.io/badge/Portfolio_Website-Live-2ea44f?style=for-the-badge&logo=githubpages&logoColor=white)](https://surendhar-cr7.github.io/my-ai-portfolio/)
[![Mini-Project Demo](https://img.shields.io/badge/Live_Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://m34cvgcrzackpoy5mhextn.streamlit.app/)
[![GitHub Repository](https://img.shields.io/badge/GitHub-my--ai--portfolio-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Surendhar-cr7/my-ai-portfolio)

> End-to-end portfolio of prompt engineering experiments, AI-assisted debugging, verified productivity outputs, and a deployed **Personal Expense Budget Advisor** web application built during the **T.I.M.E. Generative AI Module (Batch TI10)**.

---

## Student Profile & Links

| Field | Details |
| :--- | :--- |
| **Student Name** | Surendhar B |
| **Course / Batch** | T.I.M.E. Generative AI Module — **Batch TI10** |
| **GitHub Username** | [@Surendhar-cr7](https://github.com/Surendhar-cr7) |
| **GitHub Repository** | [https://github.com/Surendhar-cr7/my-ai-portfolio](https://github.com/Surendhar-cr7/my-ai-portfolio) |
| **Portfolio Website** | [https://surendhar-cr7.github.io/my-ai-portfolio/](https://surendhar-cr7.github.io/my-ai-portfolio/) |
| **Live Mini-Project** | [https://m34cvgcrzackpoy5mhextn.streamlit.app/](https://m34cvgcrzackpoy5mhextn.streamlit.app/) |

---

## Core Skills Demonstrated

* **Iterative Prompt Engineering:** Transforming vague baseline prompts into structured, role- and constraint-driven prompts with measurable improvements in output quality.
* **AI-Assisted Coding & Root-Cause Debugging:** Generating functional Python scripts with AI, diagnosing API/runtime failures (resolving a retired model `404` error), and documenting fixes.
* **Human-in-the-Loop Productivity:** Creating summaries, business emails, and presentation outlines with explicit verification notes checking factual accuracy, tone, and numbers.
* **Full-Stack AI Application Development:** Building and deploying a working expense analysis app powered by **Python**, **Streamlit**, **pandas**, and the **Groq API**.
* **Empirical Testing & Responsible AI:** Multi-input testing with transparent pass/fail metrics, honest reporting of non-improvements, hallucination prevention, and data privacy checks.

---

## Repository Architecture

```text
my-ai-portfolio/
├── README.md                 # Portfolio overview, links, and project summary
├── 1-prompt-templates/       # 5 before-and-after prompt templates + measured results (prompts.md)
├── 2-ai-coding/              # AI-written code, retired model 404 bug diagnosis & fix
├── 3-productivity/           # Verified summary, email, and slide outline samples
├── 4-ai-mini-project/        # Personal Expense Budget Advisor app, screenshots, tests & Responsible AI
└── 5-reflection.md           # Full module reflection on strengths, failures & lessons
```

| Deliverable | Folder / File | Key Contents |
| :--- | :--- | :--- |
| **01. Prompt Templates** | [`1-prompt-templates/`](1-prompt-templates/prompts.md) | Five real-world tasks comparing the **original weak prompt**, **improved prompt**, and **measured result**. |
| **02. AI Coding & Fix** | [`2-ai-coding/`](2-ai-coding/) | AI-generated code alongside the exact **retired model (`404`) bug**, how it was discovered, and the verified fix. |
| **03. Productivity Samples** | [`3-productivity/`](3-productivity/) | AI-generated **summary**, **email**, and **slide outline**, each documented with what was manually verified. |
| **04. Individual Mini-Project** | [`4-ai-mini-project/`](4-ai-mini-project/) | **Personal Expense Budget Advisor**: problem statement, workflow, prompts, screenshots, multi-input test results, failure logs, improvement re-test, and Responsible AI checks. |
| **05. Module Reflection** | [`5-reflection.md`](5-reflection.md) | Detailed analysis of what AI did well, where it failed, key takeaways, and workflow changes going forward. |

---

## Featured Mini-Project: Personal Expense Budget Advisor

**Launch Live App:** [https://m34cvgcrzackpoy5mhextn.streamlit.app/](https://m34cvgcrzackpoy5mhextn.streamlit.app/)  
**Explore Code & Evidence:** [`4-ai-mini-project/`](4-ai-mini-project/)

### System Pipeline
```text
┌─────────────────────┐     ┌────────────────────────┐     ┌─────────────────────────┐     ┌────────────────────────┐
│  Monthly Expenses   │ ──▶ │  Groq API (LLM)        │ ──▶ │  pandas Data Engine     │ ──▶ │  Streamlit UI & Tips   │
│  (CSV / File Input) │     │  Transaction Labelling │     │  Exact Totals & Ratios  │     │  Insights + Guardrails │
└─────────────────────┘     └────────────────────────┘     └─────────────────────────┘     └────────────────────────┘
```

### Key Capabilities & Engineering Decisions
* **Automated Expense Categorisation:** Uses the **Groq API** to classify raw transaction descriptions into clean spending categories.
* **Hallucination-Free Math:** Delegates all numerical totals, percentages, and category breakdowns strictly to **pandas** rather than relying on LLM arithmetic.
* **Actionable Budget Insights:** Generates personalised saving recommendations grounded in the user's actual computed spending ratios.
* **Tested & Iterated:** Benchmarked across multiple test cases with documented pass/fail counts, edge-case failure explanations, and an iterative refinement verified through re-testing.
* **Responsible AI by Design:** Enforces privacy awareness on uploaded financial records, numerical cross-checks, and clear disclaimers against misclassified transactions.

---

## Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Groq API](https://img.shields.io/badge/Groq_API-F55036?style=flat-square)
![Markdown](https://img.shields.io/badge/Markdown-000000?style=flat-square&logo=markdown&logoColor=white)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222222?style=flat-square&logo=github&logoColor=white)
