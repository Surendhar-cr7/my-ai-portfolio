## 5. Reflection

### What AI Did Well
- **Accurate expense categorisation:** Both prompt versions achieved 14/14 on my 14 live test inputs. This included handling refunds (negative amounts) and descriptions that could fit into two different categories.
- **Useful saving suggestions:** AI generated clear and practical money-saving tips based on expense category totals.
- **Development support:** AI helped me structure the entire application, including input validation, pandas calculations, Streamlit screens, testing and README documentation.
- **Better prompt design:** I learned that assigning AI a clear role, providing specific rules and defining an exact output format leads to more consistent responses.

### Where AI Failed
- **Outdated model recommendation:** AI suggested a model (`llama-3.3-70b-versatile`) that Groq had retired, causing a `404 model_not_found` error.
- **Incorrect wording:** During the live demo, AI described my monthly budget as an "annual budget". The numerical values were correct, but the wording was misleading. My number-validation check could not detect this mistake.
- **No measurable prompt improvement:** Changing the prompt from v1 to v2 did not improve the results. Both scored 14/14 because my test dataset was too small and simple to identify meaningful differences.

### What I Learned
- AI-generated answers must be verified because confident responses can still be incorrect, outdated or misleading.
- Pandas should handle calculations, while AI should handle language-based tasks such as summaries and saving suggestions. This reduces the risk of incorrect calculations.
- A perfect test score does not guarantee reliability. Testing should include more complex, varied and realistic inputs.
- Even unsuccessful improvements provide useful evidence and help identify weaknesses in the testing process.
- Privacy must be enforced through code, not just warnings. My application blocks UPI IDs and bank account numbers before sending data to the AI.

### What I Will Do Differently
- Check the provider's latest model list before using an AI-recommended model.
- Build a larger and more challenging test dataset before evaluating prompt improvements.
- Add contextual validation checks to catch wording mistakes, such as describing a monthly budget as an annual budget.
- Maintain a test log throughout development to record changes, results and errors.
- Continue using traditional programming for calculations, validation and privacy protection, while using AI only where language generation adds value.

### Overall Reflection
This project taught me that AI is a useful development assistant, but it cannot replace human judgement, proper testing or reliable programming. Building a successful AI-powered application requires more than getting correct AI responses. It also requires validating outputs, protecting user data, testing different scenarios and ensuring that the application behaves reliably.
