\<div align="center">

# SUR​​ENDHAR B | AI ENGINEERING PORTFOLIO

### Building • Testing • Evaluating • Improving Generative AI

Practical Generative AI projects focused on prompt engineering, AI-assisted software development, hallucination evaluation, and real-world application development.

\<br>

\<a href="[https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/](https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/)">   \<img src="[https://img.shields.io/badge/🚀\_LIVE_APP-Expense_Budget_Advisor-FF4B4B?style=for-the-badge](https://img.shields.io/badge/🚀_LIVE_APP-Expense_Budget_Advisor-FF4B4B?style=for-the-badge)" alt="Expense Budget Advisor"> \</a> \<a href="[https://my-ai-portfolio-adjepym3ewg2zoxsrpa26j.streamlit.app/](https://my-ai-portfolio-adjepym3ewg2zoxsrpa26j.streamlit.app/)">   \<img src="[https://img.shields.io/badge/INVOICE_AI-Extraction_App-blue?style=for-the-badge](https://img.shields.io/badge/INVOICE_AI-Extraction_App-blue?style=for-the-badge)" alt="Invoice Extraction"> \</a> \<a href="[https://surendhar-cr7.github.io/my-ai-portfolio/](https://surendhar-cr7.github.io/my-ai-portfolio/)">   \<img src="[https://img.shields.io/badge/PORTFOLIO-GitHub_Pages-222222?style=for-the-badge&logo=github](https://img.shields.io/badge/PORTFOLIO-GitHub_Pages-222222?style=for-the-badge\&logo=github)" alt="Portfolio Website"> \</a>

\<br>\<br>

\<img src="[https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=flat-square\&logo=python\&logoColor=white)">
\<img src="[https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square\&logo=streamlit\&logoColor=white)">
\<img src="[https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white](https://img.shields.io/badge/Pandas-150458?style=flat-square\&logo=pandas\&logoColor=white)">
\<img src="[https://img.shields.io/badge/LLM-Groq_API-F55036?style=flat-square](https://img.shields.io/badge/LLM-Groq_API-F55036?style=flat-square)">
\<img src="[https://img.shields.io/badge/Testing-Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white](https://img.shields.io/badge/Testing-Pytest-0A9EDC?style=flat-square\&logo=pytest\&logoColor=white)">
\<img src="[https://img.shields.io/badge/Git-GitHub-181717?style=flat-square&logo=github](https://img.shields.io/badge/Git-GitHub-181717?style=flat-square\&logo=github)">

\<br>

**Student:** Surendhar B
**Program:** T.I.M.E. Generative AI Module
**Batch:** TI10

\</div>

---

# 01. Overview

Welcome to my Generative AI portfolio.

This repository documents my practical learning journey in Generative AI, including prompt refinement, AI-assisted coding, debugging, fact-checking, application development, and responsible AI usage.

Rather than simply generating content using AI, my approach focuses on:

- Understanding how AI-generated outputs work.
- Testing different prompts and comparing results.
- Identifying and correcting AI-generated coding errors.
- Evaluating factual accuracy and hallucinations.
- Building functional applications using Python and LLM APIs.
- Verifying outputs through testing and manual checks.

**My development principle: AI assists the process, but verification determines the result.**

---

# 02. Featured Project

## Personal Expense Budget Advisor

An AI-powered expense analysis application that categorises transactions, calculates spending patterns, monitors budgets, and provides practical saving suggestions.

**Problem Statement**

People often find it difficult to understand where their monthly money goes. This application transforms transaction data into meaningful financial summaries and understandable spending insights.

### Live Application

\<div align="center">

\<a href="[https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/](https://jsx8ahcxgnqvehw6wc6sk8.streamlit.app/)">

\<img src="[https://img.shields.io/badge/OPEN_LIVE_APPLICATION-Launch_Expense_Advisor-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/OPEN_LIVE_APPLICATION-Launch_Expense_Advisor-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)">

\</a>

\</div>

### Application Preview

\<p align="center">   \<img src="4-ai-mini-project/samples/1-preview\.png" width="90%" alt="Expense Budget Advisor dashboard"> \</p>

### Core Features

| Feature            | Description                                                       |
| ------------------ | ----------------------------------------------------------------- |
| CSV Processing     | Upload transaction data or use the sample dataset.                |
| AI Categorisation  | Automatically categorises transactions with blank categories.     |
| Budget Monitoring  | Calculates spending, remaining budget and budget utilisation.     |
| Spending Analysis  | Displays category-wise expenses using charts and tables.          |
| AI Recommendations | Generates practical saving suggestions.                           |
| Spending Forecast  | Provides a simple next-month run-rate estimate.                   |
| Expense Search     | Filters transactions by keyword, category, payment mode and date. |
| CSV Export         | Downloads the categorised transaction data.                       |

### Feature Screenshots

\<table> \<tr> \<td width="50%"> \<b>Budget Analysis\</b>\<br> \<img src="4-ai-mini-project/samples/2-budget-and-categories.png" width="100%" alt="Budget analysis"> \</td> \<td width="50%"> \<b>AI Recommendations\</b>\<br> \<img src="4-ai-mini-project/samples/3-advice-and-forecast.png" width="100%" alt="AI recommendations"> \</td> \</tr> \<tr> \<td width="50%"> \<b>Expense Categorisation\</b>\<br> \<img src="4-ai-mini-project/samples/4-categorised-sheet.png" width="100%" alt="Categorised expenses"> \</td> \<td width="50%"> \<b>Expense Search\</b>\<br> \<img src="4-ai-mini-project/samples/5-search.png" width="100%" alt="Expense search"> \</td> \</tr> \</table>

### Technology Stack

- **Python:** Application logic and data processing.
- **Streamlit:** Interactive web application.
- **Pandas:** Data validation, categorisation and financial calculations.
- **Groq API:** Large Language Model integration.
- **LLM:** `openai/gpt-oss-120b`
- **Pytest:** Automated testing.

---

# 03. System Architecture

The application follows a hybrid AI and deterministic processing approach.

The LLM handles language-based categorisation and recommendations, while Python handles numerical calculations.

```mermaid
flowchart TD
    A["User Uploads CSV"] --> B["CSV Validation"]
    B --> C{"Valid Data?"}

    C -->|No| D["Display Validation Error"]
    C -->|Yes| E["Check Expense Categories"]

    E --> F{"Blank Categories?"}

    F -->|Yes| G["Groq LLM Categorisation"]
    F -->|No| H["Pandas Processing"]

    G --> H

    H --> I["Calculate Spending Metrics"]
    I --> J["Budget Analysis"]
    J --> K["AI Saving Recommendations"]

    K --> L["Streamlit Dashboard"]
    L --> M["Charts and Tables"]
    L --> N["CSV Export"]
```

### Processing Workflow

1. **Input:** The user uploads a monthly expense CSV file.
2. **Validation:** Pandas checks the uploaded transaction data.
3. **Categorisation:** The LLM processes transactions with blank categories.
4. **Calculation:** Pandas calculates totals, category shares and budget differences.
5. **Recommendation:** AI generates suggestions based on category-level spending information.
6. **Visualisation:** Streamlit displays the results through charts, metrics and tables.
7. **Export:** The user can download the categorised expense data.

---

# 04. Testing and Evaluation

Testing is an important part of this project.

I used offline logic tests and live AI categorisation tests to evaluate the application.

### Reported Test Results

| Test Category                 |    Result |
| ----------------------------- | --------: |
| Offline Logic Tests           | 23 passed |
| Live AI Tests – categorise_v1 |     14/14 |
| Live AI Tests – categorise_v2 |     14/14 |
| Sample Transactions           |        63 |
| Blank Categories              |        45 |
| Refund Transactions           |         2 |

### Sample Financial Evaluation

| Metric             |      Result |
| ------------------ | ----------: |
| Total Transactions |          63 |
| Net Spending       |     ₹54,131 |
| Monthly Budget     |     ₹30,000 |
| Budget Utilisation |      180.4% |
| Budget Status      | Over Budget |

*These are the previously recorded test results. They should be rerun against the current source code before being treated as the latest test results.*

### Prompt Comparison

Two categorisation prompts were evaluated:

- `categorise_v1`
- `categorise_v2`

Both achieved 14/14 on the existing test set.

The second prompt was retained as the default because it provides more explicit categorisation rules, not because it demonstrated a higher test score.

A larger and more challenging evaluation dataset is needed for a meaningful comparison.

---

# 05. Prompt Engineering

Prompt engineering was used to improve the consistency and structure of AI-generated outputs.

My approach included:

- Identifying weaknesses in initial prompts.
- Adding explicit instructions and constraints.
- Defining expected output formats.
- Testing prompts against multiple inputs.
- Comparing outputs and documenting observations.

The portfolio includes five prompt-engineering exercises.

**Explore:** `1-prompt-templates/prompts.md`

---

# 06. AI-Assisted Software Development

I used AI tools as development assistants while building an invoice data extraction application.

The development process included:

- Generating initial code.
- Understanding the generated implementation.
- Identifying errors.
- Debugging and modifying the code.
- Testing application behaviour.
- Documenting development problems and solutions.

AI-generated code was treated as a starting point rather than automatically accepted as correct.

**Explore:** `2-ai-coding/`

**Live Application:** [Invoice Extraction App](https://my-ai-portfolio-adjepym3ewg2zoxsrpa26j.streamlit.app/)

---

# 07. Productivity and Fact-Checking

This section demonstrates how Generative AI can assist with everyday productivity tasks.

Three examples were created using the Expense Budget Advisor project as source material:

| Example                    | Verification                              |
| -------------------------- | ----------------------------------------- |
| AI-generated Summary       | Checked against project documentation     |
| AI-generated Email         | Reviewed for factual accuracy and wording |
| AI-generated Slide Outline | Checked against project information       |

The purpose was to understand how AI can improve productivity while maintaining human verification.

**Explore:** `3-productivity/`

---

# 08. Responsible AI and Reliability

Responsible AI practices were considered throughout the project.

| Area                 | Implementation                                                                        |
| -------------------- | ------------------------------------------------------------------------------------- |
| Numerical Accuracy   | Financial calculations are performed using Pandas.                                    |
| AI Transparency      | Transactions are identified as user-provided or AI-categorised.                       |
| Data Privacy         | Users are advised not to upload sensitive personal information.                       |
| Output Verification  | AI-generated results are checked against expected outputs.                            |
| Forecast Limitations | The forecast uses a simple run-rate assumption.                                       |
| Financial Advice     | Recommendations are general budgeting suggestions, not professional financial advice. |

### Important Limitations

- AI categorisation can produce incorrect labels.
- AI recommendations may not suit every user's financial situation.
- The forecast does not account for seasonality or planned expenses.
- Results depend on the quality of uploaded transaction data.
- API availability and rate limits may affect live application functionality.

---

# 09. Repository Structure

```text
my-ai-portfolio/
│
├── 1-prompt-templates/
│   └── prompts.md
│
├── 2-ai-coding/
│   ├── invoice-extraction/
│   └── development-logs/
│
├── 3-productivity/
│   └── samples/
│
├── 4-ai-mini-project/
│   ├── src/
│   ├── tests/
│   ├── prompts/
│   ├── samples/
│   ├── data/
│   └── README.md
│
├── 5-reflection.md
├── index.html
└── README.md
```

*This is a representative structure; adjust it to match the actual repository directories.*

---

# 10. Skills Developed

| Skill                 | Practical Application                         |
| --------------------- | --------------------------------------------- |
| Python Programming    | Application development and data processing   |
| Prompt Engineering    | Improving and evaluating LLM prompts          |
| API Integration       | Connecting applications to Groq               |
| Data Analysis         | Processing transaction data using Pandas      |
| Streamlit Development | Building interactive applications             |
| Debugging             | Identifying and correcting software issues    |
| Software Testing      | Writing and executing automated tests         |
| Responsible AI        | Understanding AI limitations and verification |

---

# 11. Future Development Roadmap

The following improvements are planned:

- [ ] Expand the categorisation benchmark to 30+ challenging transactions.
- [ ] Add custom expense categories.
- [ ] Implement per-category budget limits.
- [ ] Support multi-month expense analysis.
- [ ] Introduce persistent database storage.
- [ ] Improve error handling and API retry mechanisms.
- [ ] Add CI/CD using GitHub Actions.
- [ ] Improve application security and validation.
- [ ] Add more comprehensive automated tests.

---

# 12. Explore My Other Projects

I am also exploring AI reliability and tool evaluation.

| Project                                                                                          | Description                                   |
| ------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| [Expense Budget Advisor](https://github.com/Surendhar-cr7/github-template-kit---44130475-)       | AI-powered expense analysis and budgeting     |
| [GenAI Hallucination Tester](https://github.com/Surendhar-cr7/tool-comparison-and-hallucination) | LLM comparison and hallucination evaluation   |
| [My AI Portfolio](https://github.com/Surendhar-cr7/my-ai-portfolio)                              | Documentation of practical Generative AI work |

---

# 13. Learning Reflection

This portfolio helped me understand that building with Generative AI involves much more than writing prompts.

I learned how to integrate LLM APIs, develop applications, debug AI-assisted code, evaluate outputs and identify the limitations of AI-generated information.

One of my most important takeaways is that **AI can accelerate development, but testing, critical thinking and human verification remain essential.**

---

\<div align="center">

## Built with curiosity. Tested with logic. Improved through learning.

**Surendhar B**

T.I.M.E. Generative AI Module | Batch TI10

[GitHub Profile](https://github.com/Surendhar-cr7) · [Portfolio Website](https://surendhar-cr7.github.io/my-ai-portfolio/)

\<sub>Educational and demonstration projects. AI-generated outputs may require independent verification.\</sub>

\</div>
