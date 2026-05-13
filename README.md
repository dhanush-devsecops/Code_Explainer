# 🔍 AI Code Explainer

An intelligent, interactive code analysis tool powered by **Streamlit** and **Groq (Llama 3.3)**. This agent allows you to paste Python code and ask specific questions to receive detailed, AI-generated explanations, bug fixes, and security insights.

## 🚀 Features

* **Interactive Q&A**: Ask any question about your code, from "How does this work?" to "Is there a bug here?"
* **Deep Analysis**: leverages the `llama-3.3-70b-versatile` model for high-accuracy code reasoning.
* **Clean UI**: A modern web interface built with Streamlit for easy code entry and real-time responses.
* **Security Minded**: Automatically detects common vulnerabilities like SQL Injection in your snippets.

## 🛠️ Tech Stack

* **Frontend**: Streamlit
* **LLM Provider**: Groq Cloud API
* **Language**: Python 3.x

## 📦 Installation & Setup

1.  **Clone the Repository**:
    ```bash
    git clone [https://github.com/dhanush-devsecops/Code_Explainer.git](https://github.com/dhanush-devsecops/Code_Explainer.git)
    cd Code_Explainer
    ```

2.  **Install Dependencies**:
    ```bash
    pip install streamlit groq python-dotenv
    ```

3.  **Environment Configuration**:
    Create a `.env` file in the root directory and add your Groq API Key:
    ```env
    GROQ_API_KEY=your_actual_api_key_here
    ```

4.  **Run the Application**:
    ```bash
    streamlit run app.py
    ```

## 📂 Project Structure

* `app.py`: The main Streamlit application and UI logic.
* `code_agent.py`: The bridge between the UI and the AI analyzer.
* `llm_analyzer.py`: Handles the prompt engineering and Groq API communication.
* `.gitignore`: Ensures sensitive files like `.env` are not uploaded to GitHub.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

---
*Created by [Dhanush](https://github.com/dhanush-devsecops)*
