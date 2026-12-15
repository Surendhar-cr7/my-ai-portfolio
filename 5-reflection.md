# 5. Reflection

## What AI did well
- Categorised expenses accurately: on my 14 live test inputs, both prompt versions scored 14/14, including refunds (negative amounts) and descriptions that fit two categories.
- Wrote clear, practical saving tips from the category totals.
- Helped me structure the whole app: validation, the pandas calculations, the Streamlit screens, the tests and the README.
- Better prompts gave better answers when I gave a role, rules and an exact output format.

## Where AI failed
- The code it wrote used a model name (`llama-3.3-70b-versatile`) that Groq had retired, so the app returned `404 model_not_found`.
- In the live demo, the AI summary called my monthly budget an "annual budget". The numbers were right, but the wording was wrong, and my number-check guard did not catch it.
- My prompt change (v1 to v2) made no difference on my test set. The test set was small and easy, so it could not show whether v2 was better.

## What I learned
- AI output must be checked. A confident answer can still be wrong, outdated or worded wrongly.
- Let normal code (pandas) do the maths and let the AI do the language tasks. This stopped the AI from inventing numbers.
- A perfect test score on easy inputs does not prove a system is good. I need harder, more varied tests.
- Reporting an improvement that did not work is still useful evidence.
- Privacy needs checks in code, not just a warning. My app blocks UPI IDs and account numbers before anything reaches the AI.

## What I will do differently
- Check the current model list before trusting a model name from the AI.
- Build a bigger and harder test set before judging a prompt change.
- Add a check for wording mistakes (such as "annual" instead of "monthly"), not only for numbers.
- Keep a short test log from the start, instead of writing it at the end.
