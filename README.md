<div align="center">

# Surendhar B

### AI & Python Developer

**Generative AI · Python · Prompt Engineering · Application Development**

<br>

<a href="https://surendhar-cr7.github.io/my-ai-portfolio/">
  <img src="https://img.shields.io/badge/VISIT_PORTFOLIO-2563EB?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio">
</a>
<a href="https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/">
  <img src="https://img.shields.io/badge/EXPENSE_ADVISOR-16A34A?style=for-the-badge&logo=streamlit&logoColor=white" alt="Expense Advisor">
</a>
<a href="https://github.com/Surendhar-cr7">
  <img src="https://img.shields.io/badge/GITHUB-181717?style=for-the-badge&logo=github" alt="GitHub">
</a>

<br><br>

<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit">
<img src="https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="Pandas">
<img src="https://img.shields.io/badge/Groq_API-F55036?style=flat-square" alt="Groq API">
<img src="https://img.shields.io/badge/GitHub_Pages-222222?style=flat-square&logo=github&logoColor=white" alt="GitHub Pages">

<br><br>

**T.I.M.E. Generative AI Module · Batch TI10**

</div>

---

## About Me

I'm **Surendhar B**, a developer focused on Python and practical Generative AI applications. Most of my work revolves around writing structured prompts, wiring LLMs into simple web interfaces, debugging generated code, and validating outputs with deterministic logic and tests.

| AI & Innovation | Development |
| :--- | :--- |
| Prompt Engineering | Python Programming |
| LLM Integration | Streamlit Applications |
| AI Output Validation | Pandas & Data Analysis |
| Responsible AI & Privacy Guardrails | Debugging & Automated Testing |

> AI speeds up development. Testing and human judgement make it reliable.

---

## Featured Projects

### 01. Personal Expense Budget Advisor

An interactive Streamlit app that turns monthly expense CSVs into categorised transactions, budget breakdowns, spend forecasts, and practical saving tips.

<div align="center">

<a href="https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/">
  <img src="4-ai-mini-project/samples/1-preview.png" width="90%" alt="Personal Expense Budget Advisor preview">
</a>

**Python · Streamlit · Pandas · Groq API**

<br>

<a href="https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/">
  <img src="https://img.shields.io/badge/OPEN_LIVE_APP-16A34A?style=for-the-badge&logo=streamlit" alt="Live Application">
</a>
<a href="4-ai-mini-project/">
  <img src="https://img.shields.io/badge/VIEW_SOURCE_CODE-2563EB?style=for-the-badge&logo=github" alt="Source Code">
</a>

</div>

#### Key Features

| Feature | Description |
| :--- | :--- |
| CSV Upload | Import monthly expense transactions |
| AI Categorisation | Fill in missing categories using the Groq API (`openai/gpt-oss-120b`) |
| Budget Analysis | Calculate total spend and remaining budget with Pandas |
| AI Recommendations | Generate practical saving suggestions based on spending patterns |
| Forecasting | Estimate end-of-month spending using a simple run-rate |
| Search & Filter | Filter transactions quickly by keyword or category |
| CSV Export | Download the categorised transaction sheet |

#### How It Works

```text
   CSV Upload
       │
       ▼
Data Validation
       │
       ▼
 Groq AI Model  ──▶ Categorises missing entries
       │
       ▼
 Pandas Engine  ──▶ Deterministic budget & run-rate maths
       │
       ▼
  AI Advisor    ──▶ Saving recommendations
       │
       ▼
Streamlit Dashboard (Charts · Search · Export)
