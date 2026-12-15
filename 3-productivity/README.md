# 3. Productivity Samples

All three samples below were generated with AI using my **Personal Expense Budget Advisor** project as the source. Each section includes the checks I ran against my README and app screenshots (`[x]` = verified).

---

## 3.1 AI-made summary

**Source:** Project README (`../4-ai-mini-project/src/expense-budget-advisor/README.md`)

**Summary:**
- The app takes a monthly expenses CSV file and breaks down where the money went.
- An AI model (`openai/gpt-oss-120b` on Groq) fills in missing categories and writes saving tips.
- All totals, budget gaps, and next-month estimates are calculated using `pandas`, never by the AI.
- Rows containing UPI IDs or account numbers are blocked before any data is sent to the AI.
- Both prompt versions scored 14/14 on the test set, so the prompt edit made no measurable difference.

**Key takeaway:** The AI categorises transactions and gives tips, while `pandas` handles every number.

**What I verified:**
- [x] Every fact matches my README (model name, 14/14 test score, and privacy check).
- [x] No outside claims or features were added beyond what is in the README.
- [x] Accurately states that the prompt change did not improve the score.

---

## 3.2 AI-made email

**Purpose:** Submit my GitHub portfolio link to my trainer and request a demo slot.

**Subject:** Submission of Generative AI Portfolio and Demo Slot Request — Surendhar B

Dear Sir/Madam,

I have completed my Generative AI Module (Batch TI10) deliverables. You can review my GitHub repository and live portfolio website at the links below:

- **GitHub Repository:** https://github.com/Surendhar-cr7/my-ai-portfolio
- **Portfolio Website:** https://surendhar-cr7.github.io/my-ai-portfolio/

The portfolio includes my prompt templates, AI coding fix, productivity samples, the Personal Expense Budget Advisor mini-project with test results, and my reflection.

Could you please let me know a convenient slot this week for my project demo?

Thank you for your time.

Regards,  
Surendhar B

**What I verified:**
- [x] Both the GitHub repository URL and live portfolio URL work and point to my account.
- [x] Student name, batch (TI10), and word count (under 120 words) are accurate.
- [x] Every deliverable listed in the email exists in the repository.

---

## 3.3 AI-made slide outline

**Topic:** 3-minute demo of my Personal Expense Budget Advisor

1. **Problem**
   - People struggle to see where last month's money actually went.
   - Bank and UPI statements list merchant names rather than spending categories.
2. **Solution**
   - AI fills in blank categories and suggests practical saving tips.
   - `pandas` computes every total and percentage so the AI never guesses math.
3. **Demo**
   - Sample CSV: 63 rows total, 45 with blank categories.
   - Net spend of Rs 54,131.00 broken down by category with a pie chart.
4. **Testing**
   - 14 live categorisation tests: 14/14 passed across both prompt versions.
   - Offline `pytest` suite: all calculation and privacy-filter checks passed.
5. **Responsible AI**
   - UPI IDs and account numbers are filtered out before reaching the AI.
   - Caught an AI mistake during testing where it mislabelled a monthly budget as "annual".
6. **Next steps**
   - Add a harder edge-case test set and per-category budget limits.
   - Support multi-month spending comparisons.

**What I verified:**
- [x] All numbers (63 rows, 45 blank, Rs 54,131.00, 14/14) match my app screenshots and README.
- [x] Offline test bullet reflects my actual `pytest` results instead of a placeholder.
- [x] Slides follow the exact required sequence: Problem, Solution, Demo, Testing, Responsible AI, Next steps.
