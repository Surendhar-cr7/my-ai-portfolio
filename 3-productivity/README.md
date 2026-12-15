# 3. Productivity Samples

All three samples below were made with AI, using my own project (Personal Expense Budget Advisor) as the source. For each one, I list what I checked. A box marked [x] means I checked it myself against my README or my app screenshots.

---

## 3.1 AI-made summary

**Source:** README of my Personal Expense Budget Advisor project (`../4-ai-mini-project/src/expense-budget-advisor/README.md`)

**Summary:**
- The app takes a month of expenses as a CSV and shows where the money went.
- An AI (`openai/gpt-oss-120b` on Groq) fills blank categories and writes saving tips.
- All totals, the budget gap and the next-month estimate are calculated with pandas, never by the AI.
- Rows that look like UPI IDs or account numbers are rejected before anything is sent to the AI.
- Both prompt versions scored 14/14 on my test set, so my one prompt change made no measurable difference.

**Key takeaway:** The AI categorises and advises, but pandas does every calculation.

**What I verified:**
- [x] Every point matches my README (model name, 14/14 score, privacy rule).
- [x] No fact in the summary is missing from the README.
- [x] The summary does not say the prompt change improved results (it did not).

---

## 3.2 AI-made email

**Purpose:** Send my GitHub portfolio link to the trainer and ask for a demo slot.

**Subject:** Submission of AI portfolio and request for demo slot

Dear Sir/Madam,

I have completed my Generative AI individual deliverables. My GitHub portfolio, including my Personal Expense Budget Advisor mini-project, is here: https://github.com/Surendhar-cr7/my-ai-portfolio

The portfolio contains my prompt templates, AI coding fix, productivity samples, mini-project with test results, and my reflection.

Could you please let me know a convenient slot this week for my project demo?

Thank you for your time.

Regards,  
Surendhar B

**What I verified:**
- [x] Replaced [GITHUB LINK] with my real repository link before sending.
- [x] My name is correct and the email is under 120 words.
- [x] The email does not claim anything that is not in my portfolio.

---

## 3.3 AI-made slide outline

**Topic:** 3-minute demo of my Personal Expense Budget Advisor

1. **Problem**
   - People cannot say where last month's money went.
   - Statements list merchants, not categories.
2. **Solution**
   - AI fills blank categories and writes saving tips.
   - pandas calculates every total, never the AI.
3. **Demo**
   - Sample CSV: 63 rows, 45 with blank categories.
   - Net spend Rs 54,131.00, shown by category with a pie chart.
4. **Testing**
   - 14 live categorisation tests: 14/14 passed for both prompt versions.
   - Offline pytest checks: all pandas calculation & PII guardrail tests passed.
5. **Responsible AI**
   - UPI IDs and account numbers are blocked before reaching the AI.
   - One AI mistake found: it called a monthly budget "annual".
6. **Next steps**
   - Harder test set and per-category budgets.
   - Multi-month trends.

**What I verified:**
- [x] Every number (63 rows, 45 blank, Rs 54,131.00, 14/14) matches my app screenshots and README.
- [x] Replaced [ADD RESULT] with my real pytest result.
- [x] The slide order is Problem, Solution, Demo, Testing, Responsible AI, Next steps.
