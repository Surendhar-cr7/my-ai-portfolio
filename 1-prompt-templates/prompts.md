# 1. Prompt Templates

Five best prompts. Each has the original weak prompt, the improved prompt and a measured result.

## How I measured
For each task I ran the weak prompt and the improved prompt in the same AI tool, then scored each answer against a 5-point checklist (1 point per item met). I also counted how many re-prompts I needed before the answer was usable.

AI tool used: <Claude / ChatGPT / other>
Date: <date>

---

## Prompt 1: Summarise an article

**Weak prompt**
```
Summarise this article.
```

**Improved prompt**
```
You are a study assistant. Summarise the article below for a college student in exactly 5 bullet points, each under 20 words. Then add one line starting "Key takeaway:". Use only information in the article. If something is not stated in the article, do not add it.

ARTICLE:
<paste article>
```

**Checklist (1 point each):** exactly 5 bullets / each bullet under 20 words / has a "Key takeaway:" line / nothing added from outside the article / plain language

| | Weak | Improved |
|---|---|---|
| Checklist score (out of 5) | | |
| Re-prompts needed | | |

**What changed and why:** role, audience, exact length, output format, and a rule against adding outside facts.

---

## Prompt 2: Categorise expenses

**Weak prompt**
```
Categorise these expenses: Swiggy order, Uber ride, Netflix subscription, Apollo Pharmacy, Myntra shirt.
```

**Improved prompt**
```
You are an expense categoriser. Assign each item to exactly one of: Food, Travel, Bills, Shopping, Health, Other.
Rules: subscriptions are Bills; quick-commerce groceries are Food.
Return only JSON like [{"item": "...", "category": "..."}] with no other text.

Items: Swiggy order, Uber ride, Netflix subscription, Apollo Pharmacy, Myntra shirt
```

**Checklist:** all 5 items categorised / only the allowed categories used / valid JSON / no extra text around the JSON / Netflix is Bills

| | Weak | Improved |
|---|---|---|
| Checklist score (out of 5) | | |
| Re-prompts needed | | |

**What changed and why:** fixed category list, tie-break rules, strict output format.

---

## Prompt 3: Email to my trainer

**Weak prompt**
```
Write an email to my trainer about my project.
```

**Improved prompt**
```
Write a polite, professional email from a student (Surendhar B) to the Generative AI trainer. Purpose: submit my GitHub portfolio link and ask for a demo slot this week. Keep it under 120 words. Include a subject line. Use the placeholder [GITHUB LINK] for the link. Do not invent any facts, dates or project details.
```

**Checklist:** has a subject line / under 120 words / includes [GITHUB LINK] / asks for a demo slot / polite professional tone with no invented facts

| | Weak | Improved |
|---|---|---|
| Checklist score (out of 5) | | |
| Re-prompts needed | | |

**What changed and why:** sender, receiver, purpose, length limit, and a no-invention rule.

---

## Prompt 4: Debug code

**Weak prompt**
```
Fix my code.
<paste code>
```

**Improved prompt**
```
Here is a Python function and the problem I see (expected output vs actual output).
1. Explain in under 100 words what is wrong and why.
2. Show the fixed function, changing as little as possible.
3. Give one test input with the expected output.

CODE:
<paste code>
PROBLEM:
<expected vs actual>
```

**Checklist:** names the real cause / gives fixed code / the fix is minimal / includes a test input and expected output / explanation under 100 words

| | Weak | Improved |
|---|---|---|
| Checklist score (out of 5) | | |
| Re-prompts needed | | |

**What changed and why:** gave the expected vs actual behaviour and asked for a structured, minimal answer.

---

## Prompt 5: Slide outline for my demo

**Weak prompt**
```
Make slides about my project.
```

**Improved prompt**
```
Create a 6-slide outline for a 3-minute demo of my Personal Expense Budget Advisor (Streamlit app that categorises expenses with an AI and calculates totals with pandas). Slides in this order: Problem, Solution, Demo, Testing, Responsible AI, Next steps. Each slide: a title and at most 2 bullets. Do not invent any numbers; write [ADD RESULT] where a number is needed.
```

**Checklist:** exactly 6 slides / titles match the order given / at most 2 bullets per slide / includes a Testing slide / no invented numbers

| | Weak | Improved |
|---|---|---|
| Checklist score (out of 5) | | |
| Re-prompts needed | | |

**What changed and why:** exact structure, length per slide, and no-invention rule.

---

## Summary
| Prompt | Weak score | Improved score |
|---|---|---|
| 1. Summary | /5 | /5 |
| 2. Categorise | /5 | /5 |
| 3. Email | /5 | /5 |
| 4. Debug | /5 | /5 |
| 5. Slide outline | /5 | /5 |

**One thing I noticed:** <e.g. the improved prompt did not help for task X because...>
