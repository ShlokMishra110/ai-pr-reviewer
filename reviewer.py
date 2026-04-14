from langchain_community.llms import Ollama

llm = Ollama(model="llama3")


def review_code(code):
    prompt = f"""
You are a senior software engineer reviewing a pull request.

Analyze the code for:
- Bugs
- Bad practices
- Performance issues
- Code quality

Then provide:
1. Issues found
2. Suggestions
3. Improved code (if needed)
4. Code quality rating (out of 10)

Code:
{code}
"""

    return llm.invoke(prompt)