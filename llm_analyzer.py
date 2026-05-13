import os
from groq import Groq
from dotenv import load_dotenv

# Load .env file first
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def ask_about_code(code, question):
    """Answers a specific user question about a block of code."""
    prompt = f"""
    Code Context:
    ```python
    {code}
    ```
    
    User Question: {question}
    
    Please provide a detailed explanation answering the user's question based on the code above.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content