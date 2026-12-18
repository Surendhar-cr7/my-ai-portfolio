<div align="center">

<!-- Animated Tech Header -->
<a href="https://surendhar-cr7.github.io/my-ai-portfolio/">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=32&pause=1200&color=F55036¢er=true&vCenter=true&width=700&lines=MY+AI+PORTFOLIO;Applied+Generative+AI+Engineering;Deterministic+Code+%2B+LLM+Guardrails" alt="Typing SVG" />
</a>

<p><b>Practical generative AI work: prompt refinement, debugging AI-written code, fact-checking AI outputs, and a deployed full-stack AI app.</b></p>

<!-- Primary Live Launch Buttons -->
<p>
  <a href="https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/">
    <img src="https://img.shields.io/badge/▶_LAUNCH_APP-Expense_Budget_Advisor-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Expense Budget Advisor live app">
  </a>
  <a href="https://my-ai-portfolio-adjepym3ewg2zoxsrpa26j.streamlit.app/">
    <img src="https://img.shields.io/badge/▶_LAUNCH_APP-Invoice_Extraction-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Invoice extraction live app">
  </a>
  <a href="https://surendhar-cr7.github.io/my-ai-portfolio/">
    <img src="https://img.shields.io/badge/🌐_PORTFOLIO-GitHub_Pages-0D1117?style=for-the-badge&logo=github&logoColor=white" alt="Portfolio site">
  </a>
</p>

<!-- Tech Stack & Key Metrics Strip -->
<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="pandas">
  <img src="https://img.shields.io/badge/Groq_API-openai%2Fgpt--oss--120b-F55036?style=flat-square" alt="Groq API">
  <img src="https://img.shields.io/badge/GitHub_Pages-222222?style=flat-square&logo=github&logoColor=white" alt="GitHub Pages">
  <img src="https://img.shields.io/badge/Unit_Tests-23%2F23_Passed-2EA043?style=flat-square" alt="23 Passed">
  <img src="https://img.shields.io/badge/Live_Eval-14%2F14_Passed-1F6FEB?style=flat-square" alt="14/14 Live Eval">
</p>

<p><sub>⚡ Apps run on Streamlit Community Cloud (free tier) — first cold start may take a few seconds to wake up.</sub></p>

</div>

---

## 01 · At a Glance

| Specification | Details |
| :--- | :--- |
| **Student / Developer** | **Surendhar B** ([@Surendhar-cr7](https://github.com/Surendhar-cr7)) |
| **Course / Batch** | T.I.M.E. Generative AI Module · **Batch TI10** |
| **Main Project** | Personal Expense Budget Advisor (mini-project `AI-07`) |
| **Stack** | Python · Streamlit · `pandas` · Groq API (`openai/gpt-oss-120b`) · GitHub Pages |
| **How I Used AI** | AI tools (including Claude) as a helper. I tested, debugged, and verified every output myself. |

### Navigation

<p align="center">
  <a href="#02--featured-project-personal-expense-budget-advisor"><b>Featured Project</b></a> ·
  <a href="#03--results--benchmarks"><b>Results</b></a> ·
  <a href="#04--how-it-works-architecture"><b>How It Works</b></a> ·
  <a href="#05--responsible-ai--guardrails"><b>Responsible AI</b></a> ·
  <a href="#06--what-i-learned"><b>What I Learned</b></a> ·
  <a href="#07--explore-the-work"><b>Explore the Work</b></a> ·
  <a href="#08--what-i-would-improve-next"><b>Next Steps</b></a>
</p>

---

## 02 · Featured Project: Personal Expense Budget Advisor

> **The Problem:** Many people don't know where their monthly money actually goes. This app turns a plain list of transactions into clear categories, deterministic totals, and practical saving tips.

<p align="center">
  <img src="4-ai-mini-project/samples/1-preview.png" alt="Preview of uploaded expenses" width="88%">
</p>

<p align="center">
  <a href="https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/"><b>↗ Try the live app</b></a>   |  
  <a href="4-ai-mini-project/"><b>📁 Project folder (workflow, prompts, tests)</b></a>   |  
  <a href="4-ai-mini-project/samples/sample-input-output.md"><b>📄 Sample input and output</b></a>
</p>

### What the App Shows

<table>
  <tr>
    <td width="50%" valign="top">
      <b>📊 Budget check and spending breakdown</b><br>
      <sub>Total spend (refunds netted), remaining budget, percentage used, and a category pie chart with a table.</sub><br><br>
      <img src="4-ai-mini-project/samples/2-budget-and-categories.png" alt="Budget check and spend by category">
    </td>
    <td width="50%" valign="top">
      <b>💡 AI advice and next-month estimate</b><br>
      <sub>Three practical tips, plus a simple run-rate projection for next month.</sub><br><br>
      <img src="4-ai-mini-project/samples/3-advice-and-forecast.png" alt="AI advice and future spending estimate">
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <b>🏷️ Categorised expense sheet</b><br>
      <sub>Every row shows whether its category was <code>provided</code> in the CSV or filled in by the <code>AI</code>, with a CSV download.</sub><br><br>
      <img src="4-ai-mini-project/samples/4-categorised-sheet.png" alt="Categorised expense sheet">
    </td>
    <td width="50%" valign="top">
      <b>🔍 Search your expenses</b><br>
      <sub>Search by keyword and filter by category, payment mode or date, with a live net total.</sub><br><br>
      <img src="4-ai-mini-project/samples/5-search.png" alt="Search expenses">
    </td>
  </tr>
</table>

---

## 03 · Results & Benchmarks

<table>
  <tr>
    <td align="center" width="25%">
      <h3>23 / 23</h3>
      <sub>Offline Logic Tests<br>(0 Failed · No API)</sub>
    </td>
    <td align="center" width="25%">
      <h3>14 / 14</h3>
      <sub>Live Categorisation<br>(<code>categorise_v1</code>)</sub>
    </td>
    <td align="center" width="25%">
      <h3>14 / 14</h3>
      <sub>Live Categorisation<br>(<code>categorise_v2</code>)</sub>
    </td>
    <td align="center" width="25%">
      <h3>180.4%</h3>
      <sub>Sample Budget Used<br>(₹54,131 / ₹30,000)</sub>
    </td>
  </tr>
</table>

| Check | Result |
| :--- | :--- |
| **Offline logic tests (no API)** | **23 passed, 0 failed** |
| **Live AI categorisation tests, prompt `categorise_v1`** | **14 / 14** |
| **Live AI categorisation tests, prompt `categorise_v2`** | **14 / 14** |
| **Sample data** | 63 rows, 45 with a blank category (filled by the AI), 2 refunds |
| **End-to-end on the sample** | Net spend ₹54,131 against a ₹30,000 budget shows **180.4% used** and the over-budget warning |

> **Honest Note:** `v2` did not score higher than `v1`, because both already passed all 14 test cases. `v2` stays as the default because it states the labelling rules explicitly, not because it was proven better. A larger, harder test set is the next step.

---

## 04 · How It Works (Architecture)

```mermaid
flowchart LR
    A[Upload CSV] --> B[Validate with pandas]
    B -->|invalid| X[Clear Error Message]
    B --> C{Blank categories?}
    C -->|yes| D[AI categorises blank rows only<br/>openai/gpt-oss-120b]
    C -->|no| E
    D --> E[pandas Engine<br/>totals · shares · budget gap]
    E --> F[AI writes advice<br/>category totals only]
    F --> G[Streamlit Dashboard<br/>metrics · charts · advice · download · search]

    style A fill:#1f2937,stroke:#60a5fa,color:#fff
    style B fill:#1f2937,stroke:#818cf8,color:#fff
    style X fill:#450a0a,stroke:#ef4444,color:#fff
    style D fill:#31102e,stroke:#f472b6,color:#fff
    style E fill:#052e16,stroke:#34d399,color:#fff
    style F fill:#31102e,stroke:#f472b6,color:#fff
    style G fill:#1e1b4b,stroke:#a78bfa,color:#fff
