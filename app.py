import streamlit as st
from code_agent import CodeAgent

def main():
    st.set_page_config(page_title="AI Code Explainer", layout="wide")
    st.title("🔍 AI Code Agent: Ask Anything")

    # Initialize the Agent
    agent = CodeAgent()

    # Layout: Two columns
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("1. Paste Your Code")
        code_input = st.text_area("Python Code:", height=400, placeholder="def example()...")

    with col2:
        st.subheader("2. Ask a Question")
        user_question = st.text_input("What do you want to know?", placeholder="e.g., How does the recursion work here?")
        
        if st.button("Explain to Me"):
            if code_input and user_question:
                with st.spinner("Analyzing code..."):
                    try:
                        answer = agent.get_explanation(code_input, user_question)
                        st.markdown("### AI Response")
                        st.info(answer)
                    except Exception as e:
                        st.error(f"Error: {e}")
            else:
                st.warning("Please provide both code and a question.")

if __name__ == "__main__":
    main()