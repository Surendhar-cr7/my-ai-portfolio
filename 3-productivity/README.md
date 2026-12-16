
## 3. Productivity Samples

I used AI tools to create three productivity samples based on my Personal Expense Budget Advisor mini-project. Each output was manually checked against my project README, application screenshots, and test results.

### 3.1 AI-Generated Project Summary

**Source:** `../4-ai-mini-project/src/expense-budget-advisor/README.md`

**Summary:**

- Accepts monthly expense data through a CSV file and organises spending into categories.
- Uses `openai/gpt-oss-120b` through the Groq API to categorise uncategorised transactions and generate saving suggestions.
- Uses pandas for all numerical calculations, including category totals, net spending, budget gaps, and next-month estimates.
- Blocks sensitive information, such as UPI IDs and account numbers, before sending transaction data to the AI.
- Both prompt versions achieved **14/14 correct results** on the same test set. Adding tie-break rules did not improve the measured accuracy.

**Key Takeaway:**

AI handles categorisation and natural-language advice, while pandas handles all financial calculations.

**Manual Verification:**

- [x] Model name and technology match the project README.
- [x] Both prompt versions achieved 14/14 on the test set.
- [x] Privacy filtering rules match the implementation.
- [x] No unsupported external facts were added.
- [x] The prompt modification produced no measurable improvement.

---

### 3.2 AI-Generated Professional Email

**Purpose:** Share my GitHub portfolio with my trainer and request a convenient project demonstration slot.

**Subject:** Submission of AI Portfolio and Request for Demo Slot

Dear Sir/Madam,

I have completed my Generative AI individual deliverables for Batch TI10.

My GitHub portfolio, including the Personal Expense Budget Advisor mini-project, is available here:

**Portfolio:** [My GitHub Portfolio](https://github.com/Surendhar-cr7/my-ai-portfolio)

The portfolio includes my prompt templates, AI-assisted coding improvements, productivity samples, mini-project with test results, and project reflection.

Could you please let me know a convenient time slot this week for my project demonstration?

Thank you for your time and guidance.

Regards,  
Surendhar B

**Manual Verification:**

- [x] GitHub portfolio link opens the correct repository.
- [x] Name and batch details are accurate.
- [x] Email is under 120 words.
- [x] Every deliverable mentioned is included in the portfolio.
- [x] The email does not make unsupported claims.

---

### 3.3 AI-Generated Presentation Outline

**Topic:** 3-Minute Project Demonstration – Personal Expense Budget Advisor

#### Slide 1 – Problem

- People often find it difficult to understand where their monthly money goes.
- Bank statements show transaction details but do not always explain spending categories.
- Manually organising multiple transactions takes time.

#### Slide 2 – Solution

- AI categorises transactions with missing categories.
- AI generates practical saving suggestions.
- pandas calculates spending totals, budget differences, and estimates.

#### Slide 3 – Live Demonstration

- Sample dataset: 63 synthetic transactions.
- Transactions with blank categories: 45.
- Total net spending: ₹54,131.
- Category-wise spending displayed using a pie chart.
- Budget comparison with an over-budget warning.

#### Slide 4 – Testing and Results

- Offline testing: **23/23 tests passed.**
- Prompt Version 1: **14/14 correct.**
- Prompt Version 2: **14/14 correct.**
- Tested refunds, ambiguous descriptions, and meaningless transaction text.

#### Slide 5 – Responsible AI

- UPI IDs and account numbers are blocked before reaching the AI.
- AI-generated responses are validated.
- One wording mistake was identified: the AI described a monthly budget as an annual budget.
- The application provides budgeting suggestions, not financial advice.

#### Slide 6 – Future Improvements

- Add custom expense categories and individual category budgets.
- Introduce multi-month spending trends.
- Test with a larger and more challenging dataset.

**Manual Verification:**

- [x] Transaction count matches the project demonstration.
- [x] Blank category count matches the sample dataset.
- [x] Net spending matches the application screenshot.
- [x] Offline testing result matches the presentation.
- [x] Both prompt accuracy results match the README.
- [x] The presentation follows the intended six-slide sequence.

---

### 3.4 Overall Reflection

These three samples demonstrate how I used AI for summarising technical information, preparing professional communication, and organising a project presentation.

An important lesson from this activity was that AI-generated content should not be accepted without checking it against the actual project. I manually verified the technical details, numerical results, links, and claims before including these samples in my portfolio.

**My Approach:** Use AI to improve productivity, but take responsibility for verifying the final output.
