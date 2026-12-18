<div align="center">

# 🧠 MY AI PORTFOLIO

**Applied Generative AI Engineering · Prompt Optimization · LLM Guardrails · Full-Stack AI Apps**

<p>
  <a href="https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/"><img src="https://img.shields.io/badge/LIVE_DEMO-Expense_Budget_Advisor-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Expense Budget Advisor live app"></a>
  <a href="https://my-ai-portfolio-adjepym3ewg2zoxsrpa26j.streamlit.app/"><img src="https://img.shields.io/badge/LIVE_DEMO-Invoice_Extraction-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Invoice extraction live app"></a>
  <a href="https://surendhar-cr7.github.io/my-ai-portfolio/"><img src="https://img.shields.io/badge/PORTFOLIO-GitHub_Pages-0D1117?style=for-the-badge&logo=github&logoColor=white" alt="Portfolio site"></a>
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="pandas">
  <img src="https://img.shields.io/badge/Groq_API-openai%2Fgpt--oss--120b-F55036?style=flat-square" alt="Groq API">
  <img src="https://img.shields.io/badge/Tests-23%20Passed-2EA043?style=flat-square" alt="Tests Passing">
  <img src="https://img.shields.io/badge/Eval-14%2F14%20Live-1F6FEB?style=flat-square" alt="Live Eval 14/14">
</p>

<p><sub>⚡ Deployed on Streamlit Community Cloud (free tier) — initial cold start may take a few seconds.</sub></p>

</div>

---

## System Overview

| Field | Specification |
| :--- | :--- |
| **Engineer** | Surendhar B ([@Surendhar-cr7](https://github.com/Surendhar-cr7)) |
| **Program / Cohort** | T.I.M.E. Generative AI Module · Batch `TI10` |
| **Flagship Build** | Personal Expense Budget Advisor (`AI-07`) |
| **Core Stack** | Python · Streamlit · `pandas` · Groq API (`openai/gpt-oss-120b`) · GitHub Pages |
| **AI Workflow** | AI-assisted prototyping (including Claude) with manual testing, debugging, and verification on every output |

### Quick Jump
[Flagship App](#-flagship-project-personal-expense-budget-advisor) · [Benchmarks](#-benchmarks--verification) · [Architecture](#-system-architecture) · [Responsible AI](#-guardrails--responsible-ai) · [Competencies](#-engineering-takeaways) · [Modules](#-repository-modules) · [Roadmap](#-next-iterations)

---

## 🚀 Flagship Project: Personal Expense Budget Advisor

> **Problem Statement:** Raw transaction exports rarely explain *where* money actually leaks each month. This application converts plain CSV statements into structured categories, deterministic totals, and grounded saving tips—without letting an LLM touch the arithmetic.

<p align="center">
  <img src="4-ai-mini-project/samples/1-preview.png" alt="Preview of uploaded expenses" width="88%">
</p>

<p align="center">
  <a href="https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/"><b>↗ Launch Live App</b></a>  | 
  <a href="4-ai-mini-project/"><b>📁 Project Folder (Workflow, Prompts, Tests)</b></a>  | 
  <a href="4-ai-mini-project/samples/sample-input-output.md"><b>📄 Sample I/O Log</b></a>
</p>

### Interface Breakdown

<table>
  <tr>
    <td width="50%" valign="top">
      <b>01 · Budget Telemetry & Category Share</b><br>
      Net spend (refunds netted), remaining budget, burn percentage, pie chart, and category table.<br><br>
      <img src="4-ai-mini-project/samples/2-budget-and-categories.png" alt="Budget check and spend by category">
    </td>
    <td width="50%" valign="top">
      <b>02 · Grounded AI Advice & Run-Rate Forecast</b><br>
      Three actionable saving tips plus a simple next-month run-rate projection.<br><br>
      <img src="4-ai-mini-project/samples/3-advice-and-forecast.png" alt="AI advice and future spending estimate">
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b>03 · Audited Categorisation Sheet</b><br>
      Row-level provenance tagging (<code>provided</code> vs <code>AI</code>) with one-click CSV export.<br><br>
      <img src="4-ai-mini-project/samples/4-categorised-sheet.png" alt="Categorised expense sheet">
    </td>
    <td width="50%" valign="top">
      <b>04 · Multi-Filter Transaction Search</b><br>
      Keyword lookup and filtering by category, payment mode, or date with a live net total.<br><br>
      <img src="4-ai-mini-project/samples/5-search.png" alt="Search expenses">
    </td>
  </tr>
</table>

---

## 📊 Benchmarks & Verification

| Evaluation Suite | Scope | Result |
| :--- | :--- | :--- |
| **Offline Unit Tests** | Deterministic logic (no API calls) | `23 / 23` passed (`0` failed) |
| **Live Categorisation · `categorise_v1`** | Groq API prompt evaluation | `14 / 14` |
| **Live Categorisation · `categorise_v2`** | Groq API prompt evaluation (explicit rules) | `14 / 14` |
| **Sample Dataset** | Built-in test CSV | `63` rows (`45` blank AI-filled, `2` refunds) |
| **End-to-End Run** | ₹30,000 budget vs ₹54,131 net spend | `180.4%` used (over-budget warning triggered) |

> **Honest Note:** `categorise_v2` did not outscore `categorise_v1` because both already cleared all 14 cases. `v2` remains the default strictly because it states labelling rules explicitly—not because it is proven stronger. A larger, harder benchmark is next.

---

## ⚙️ System Architecture

```mermaid
flowchart LR
    A[CSV Upload] --> B[pandas Schema Validation]
    B -->|Invalid| X[Clear Error Message]
    B -->|Valid| C{Blank Categories?}
    C -->|Yes| D[Groq LLM: categorise_v2<br/>Blank Rows Only]
    C -->|No| E[pandas Deterministic Engine<br/>Totals · Shares · Budget Gap]
    D --> E
    E --> F[Groq LLM: Advice Generator<br/>Category Totals Only]
    F --> G[Streamlit Dashboard<br/>Metrics · Charts · Export · Search]
