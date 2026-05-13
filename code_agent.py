import os
from llm_analyzer import ask_about_code

class CodeAgent:
    def __init__(self, model="llama-3.3-70b-versatile"):
        self.model = model

    def get_explanation(self, code, question):
        """Passes the code and question to the LLM analyzer."""
        return ask_about_code(code, question)