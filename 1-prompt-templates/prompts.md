# 1. Prompt Templates

Five best prompts. Each has the original weak prompt, the improved prompt and a measured result.

## How I measured
For each task I ran the weak prompt and the improved prompt in the same AI tool, then scored each answer against a 5-point checklist (1 point per item met).

**AI tool used:** ChatGPT, Claude, Gemini and Groq  
**Date:** December 17, 2026

---

## Prompt 1: Summarise an article

**Weak prompt**

    Summarise this article.

**Improved prompt**

    You are a study assistant. Summarise the article below for a college student in exactly 5 bullet points, each under 20 words. Then add one line starting "Key takeaway:". Use only information in the article. If something is not stated in the article, do not add it.

    ARTICLE:
    Personal budgeting fails for many beginners because daily small expenses like food delivery, ride-hailing, and recurring subscriptions go untracked until the end of the month. Categorising transactions into fixed needs, variable wants, and savings helps identify spending leaks early. Automating expense tracking with a simple spreadsheet or lightweight app reduces manual effort and highlights which category exceeds 30% of monthly income. Reviewing spending weekly instead of monthly makes it easier to adjust habits before overspending occurs.

**Checklist (1 point each):** exactly 5 bullets / each bullet under 20 words / has a "Key takeaway:" line / nothing added from outside the article / plain language

| | Weak | Improved |
| :--- | :--- | :--- |
| **Checklist score (out of 5)** | 2 / 5 | 5 / 5 |

**What changed and why:** role, audience, exact length, output format, and a rule against adding outside facts.

**Weak output:**

~~~~
Beginners often struggle with personal budgeting because small, everyday costs—like food delivery, ride-hailing, and subscriptions—pile up untracked. To fix this and catch overspending before it's too late, the article recommends three habits:

* Categorise transactions into fixed needs, variable wants, and savings to spot spending leaks early.
* Automate tracking using a simple spreadsheet or lightweight app to cut down on manual effort and flag categories exceeding 30% of your monthly income.
* Review spending weekly rather than monthly so you can adjust your habits in real time.
~~~~

**Improved output:**

~~~~
* Beginners fail at budgeting because small daily expenses go untracked until the month ends.
* Untracked costs often include food delivery, ride-hailing, and recurring subscriptions.
* Categorising transactions into fixed needs, variable wants, and savings identifies spending leaks early.
* Automating tracking with a spreadsheet or app reduces effort and flags categories exceeding 30% of income.
* Reviewing spending weekly instead of monthly helps adjust habits before overspending occurs.

Key takeaway: Track, categorise, and review small expenses weekly using automated tools to stop overspending before it happens.
~~~~

---

## Prompt 2: Categorise expenses

**Weak prompt**

    Categorise these expenses: Swiggy order, Uber ride, Netflix subscription, Apollo Pharmacy, Myntra shirt.

**Improved prompt**

    You are an expense categoriser. Assign each item to exactly one of: Food, Travel, Bills, Shopping, Health, Other.
    Rules: subscriptions are Bills; quick-commerce groceries are Food.
    Return only JSON like [{"item": "...", "category": "..."}] with no other text.

    Items: Swiggy order, Uber ride, Netflix subscription, Apollo Pharmacy, Myntra shirt

**Checklist (1 point each):** all 5 items categorised / only the allowed categories used / valid JSON / no extra text around the JSON / Netflix is Bills

| | Weak | Improved |
| :--- | :--- | :--- |
| **Checklist score (out of 5)** | 1 / 5 | 5 / 5 |

**What changed and why:** fixed category list, tie-break rules, strict output format.

**Weak output:**

~~~~
| Expense | Category |
|---|---|
| Swiggy order | Food & Dining |
| Uber ride | Transport |
| Netflix subscription | Entertainment |
| Apollo Pharmacy | Health |
| Myntra shirt | Shopping |

This assumes the Swiggy order was food; an Instamart order would usually go under Groceries.
~~~~

**Improved output:**

~~~~
[{"item": "Swiggy order", "category": "Food"}, {"item": "Uber ride", "category": "Travel"}, {"item": "Netflix subscription", "category": "Bills"}, {"item": "Apollo Pharmacy", "category": "Health"}, {"item": "Myntra shirt", "category": "Shopping"}]
~~~~

---

## Prompt 3: Email to my trainer

**Weak prompt**

    Write an email to my trainer about my project.

**Improved prompt**

    Write a polite, professional email from a student (Surendhar B) to the Generative AI trainer. Purpose: submit my GitHub portfolio link and ask for a demo slot this week. Keep it under 120 words. Include a subject line. Use the placeholder [GITHUB LINK] for the link. Do not invent any facts, dates or project details.

**Checklist (1 point each):** has a subject line / under 120 words / includes [GITHUB LINK] / asks for a demo slot / polite professional tone with no invented facts

| | Weak | Improved |
| :--- | :--- | :--- |
| **Checklist score (out of 5)** | 1 / 5 | 5 / 5 |

**What changed and why:** sender, receiver, purpose, length limit, and a no-invention rule.

**Weak output (shortened; this was the reply after I asked for text I could copy):**

~~~~
Below is the full email text you can copy and paste into your email client.
Just replace the bracketed placeholders with your own details.

Subject: Update on My Project – Progress, Challenges, and Next Steps

Hi [Trainer’s Name],

I hope you’re doing well. I wanted to share a brief update on the [Project Title/Topic] that I’ve been working on under your guidance, and to outline a few items where I could use your feedback.

[...]

Recent Achievements
Integrated the new API endpoint, reducing data retrieval time by ~35%.
Implemented responsive UI components that passed cross‑device testing.
Received positive preliminary feedback from the pilot users (see summary in the attached file).

[...]

Best regards,

[Your Full Name]
~~~~

**Improved output:**

~~~~
Subject: GitHub Portfolio Submission and Request for Demo Slot This Week
Dear [Trainer’s Name],
I hope you are well. Please find my portfolio at the following link: [GITHUB LINK].
I would greatly appreciate the opportunity to present a brief demo of my work sometime this week at your convenience. Could you let me know a suitable slot?
Thank you for your guidance and support.
Best regards,
Surendhar B
[Your Contact Information]
~~~~

---

## Prompt 4: Debug code

**Weak prompt**

    Fix my code.
    client.chat.completions.create(model="llama3-8b-8192", messages=messages)

**Improved prompt**

    You are a Python debugging assistant. My code uses the Groq API.

    1. Explain in under 100 words what is wrong and why.
    2. Show the fixed function, changing as little as possible. Use the model "openai/gpt-oss-120b", which works in my project. Do not suggest any other model.
    3. Give one test input with the expected output. The function should return only one of: Food, Travel, Bills, Shopping, Health, Other.

    CODE:
    def get_category(client, item):
        res = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[{"role": "user", "content": item}]
        )
        return res.choices[0].message.content

    PROBLEM:
    Expected: Returns a spending category string (e.g., "Food").
    Actual: Raises groq.NotFoundError: Error code: 404 - The model `llama3-8b-8192` has been decommissioned.

**Checklist (1 point each):** names the real cause / gives fixed code / the fix is minimal / includes a test input and expected output / explanation under 100 words

| | Weak | Improved |
| :--- | :--- | :--- |
| **Checklist score (out of 5)** | 0 / 5 | 5 / 5 |

**What changed and why:** gave the expected and actual behaviour and asked for a structured, minimal answer. My first improved prompt scored 4 / 5 because the AI suggested mixtral-8x7b-32768, which is also retired. I then named the working model and the allowed categories.

**Weak output (shortened to the code):**

~~~~
# -------------------------------------------------
# 1️⃣  Install the OpenAI (or compatible) client
# -------------------------------------------------
# pip install openai   # run once in your environment


# -------------------------------------------------
# 2️⃣  Import and initialise the client
# -------------------------------------------------
from openai import OpenAI

# If you are using the official OpenAI API:
client = OpenAI(api_key="YOUR_OPENAI_API_KEY")

# ── If you are hitting a self‑hosted / proxy endpoint (e.g., Ollama, Groq, etc.)
# client = OpenAI(
#     api_key="YOUR_API_KEY",               # can be any placeholder string
#     base_url="http://localhost:11434/v1"  # change to your server’s base URL
# )
# -------------------------------------------------


# -------------------------------------------------
# 3️⃣  Build the messages payload
# -------------------------------------------------
# The API expects a *list* of dicts, each with a "role" and "content".
# Example (feel free to replace with your own conversation):
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user",   "content": "Explain the difference between lists and tuples in Python."},
]

# -------------------------------------------------
# 4️⃣  Make the request
# -------------------------------------------------
try:
    response = client.chat.completions.create(
        model="llama3-8b-8192",   # keep the exact model name you want to use
        messages=messages,        # ← the list defined above
        temperature=0.7,          # optional – tweak creativity
        max_tokens=1024,          # optional – limit the response length
    )
except Exception as exc:
    # A helpful error message if something goes wrong
    raise RuntimeError(f"Chat completion request failed: {exc}")

# -------------------------------------------------
# 5️⃣  Extract and print the assistant’s reply
# -------------------------------------------------
assistant_reply = response.choices[0].message.content
print("\nAssistant:", assistant_reply)
~~~~

**Improved output:**

~~~~
1. What’s wrong (≤ 100 words)
The function calls the decommissioned model llama3-8b-8192; Groq returns a 404 Not Found, so the request fails before any text is generated. Because the wrong model is used, you never get a category string.

2. Fixed function (minimal change, using the required model)

def get_category(client, item):
    # Ask the model to return only one of the allowed categories
    system_msg = {
        "role": "system",
        "content": (
            "Classify the expense description into exactly one of the following categories: "
            "Food, Travel, Bills, Shopping, Health, Other. Respond with only the category name."
        ),
    }

    res = client.chat.completions.create(
        model="openai/gpt-oss-120b",            # ← changed model name only
        messages=[system_msg, {"role": "user", "content": item}],
    )
    # Strip whitespace/newlines just in case
    return res.choices[0].message.content.strip()

3. Test input & expected output

item = "Bought a train ticket from Berlin to Munich for €45."
print(get_category(client, item))
~~~~

**Follow-up (1):** the expected output was missing from my copy of the reply, so I asked: "What is the expected output for your test input?"

~~~~
The expected output for the test input

item = "Bought a train ticket from Berlin to Munich for €45."

is:

Travel
~~~~

## Prompt 5: Slide outline for my demo

**Weak prompt**

    Make slides about my project.

**Improved prompt**

    Create a 6-slide outline for a 3-minute demo of my Personal Expense Budget Advisor (Streamlit app that categorises expenses with an AI and calculates totals with pandas). Slides in this order: Problem, Solution, Demo, Testing, Responsible AI, Next steps. Each slide: a title and at most 2 bullets. Do not invent any numbers; write [ADD RESULT] where a number is needed.

**Checklist (1 point each):** exactly 6 slides / titles match the order given / at most 2 bullets per slide / includes a Testing slide / no invented numbers

| | Weak | Improved |
| :--- | :--- | :--- |
| **Checklist score (out of 5)** | 1 / 5 | 5 / 5 |

**What changed and why:** exact structure, length per slide, and no-invention rule.

**Weak output (slightly shortened):**

~~~~
I’m happy to help you put together a slide deck, but I’ll need a bit more information about your project so the slides are accurate and useful.
Could you let me know:

1. Project title / brief description – What is the project about?
2. Goal of the presentation – Is it a project overview, a technical deep‑dive, a pitch for funding, a demo for stakeholders, etc.?
3. Key sections you’d like to include
4. Number of slides – Roughly how many slides do you need?
5. Audience – Peers, professors, investors, clients, non‑technical executives?
6. Any specific data, figures, or visuals
7. Preferred style (optional)
~~~~

**Improved output:**

~~~~
Slide 1 – Problem
* Manual expense tracking is time‑consuming and error‑prone.
* Users cannot quickly see how spending is distributed across categories.

Slide 2 – Solution
* AI‑powered Streamlit app automatically categorises each expense entry.
* Pandas aggregates categorized data to show real‑time totals per category.

Slide 3 – Demo
* Upload a CSV / type transactions → instant AI categorisation.
* Dashboard displays category totals and visual summary.

Slide 4 – Testing
* Validation against a manually labelled test set shows high categorisation accuracy.
* Performance measured on [ADD RESULT] transactions per second.

Slide 5 – Responsible AI
* Prompt design limits biased or inappropriate category suggestions.
* Option for user‑override and feedback loop to continuously improve the model.

Slide 6 – Next Steps
* Integrate additional data sources (bank APIs, receipts).
* Deploy a lightweight fine‑tuned model to reduce latency and cost.
~~~~

Note: the app has no user override or feedback loop. The AI added this, so I did not use it.

---

## Summary

| Prompt | Weak score | Improved score |
| :--- | :--- | :--- |
| 1. Summary | 2 / 5 | 5 / 5 |
| 2. Categorise | 1 / 5 | 5 / 5 |
| 3. Email | 1 / 5 | 5 / 5 |
| 4. Debug | 0 / 5 | 5 / 5 |
| 5. Slide outline | 1 / 5 | 5 / 5 |

**One thing I noticed:** Weak prompts gave answers in the wrong format, asked for more details, or added things that were not true. Clear rules and formats fixed most of this, but the AI still has to be checked: my first improved reply for prompt 4 and the one for prompt 5 still had mistakes.
