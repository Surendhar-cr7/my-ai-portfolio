# 2. AI Coding

## Task given to the AI
I asked an AI to help write the Python code for my Personal Expense Budget Advisor (`advisor.py`), which calls the Groq API to categorise expenses and write budget advice.

## Code written by AI
File: `advisor.py` (a copy is in this folder; the project is in `../4-ai-mini-project/src/expense-budget-advisor/`).
The AI chose the model `llama-3.3-70b-versatile` as the default model in the code.

## The bug I found
- **What went wrong:** when I ran the app, the AI call failed with `404 model_not_found`. Nothing was categorised.
- **Cause:** the model name written by the AI was no longer available on Groq. Groq retires models from time to time, and the AI's code used a model name that had been retired.
- **How I found it:** When I clicked Categorise, the app showed a 404 model_not_found error. I read the error message, saw that the model name was not available, and changed it to a model that works on Groq.

## The fix
```python
# before (model name hard-coded and no longer available)
DEFAULT_MODEL = "llama-3.3-70b-versatile"

# after (working model, and it can be changed without editing the code)
DEFAULT_MODEL = "openai/gpt-oss-120b"   # read from the GROQ_MODEL environment variable if it is set
```

## Explanation
AI tools do not always know which model names are currently available, because model lists change after the AI was trained. The code was correct in structure, but the default model name was out of date. I fixed it by choosing a model that is currently available on Groq, and by making the model name a setting (`GROQ_MODEL`), so a future 404 can be fixed without changing the code.

## Re-test
After the change, I ran the app again with the sample CSV. Categorisation worked and the app showed totals, charts and advice (screenshots in `../4-ai-mini-project/samples/`).

## What I would do differently
Check the current model list before trusting a model name written by AI.
