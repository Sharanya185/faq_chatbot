import streamlit as st
import ollama

def create_prompt(user_question):
    return f"""
You are a College FAQ Chatbot.

Rules:
1. Answer ONLY syllabus or course-related questions.
2. If question is not related, say:
   "Sorry, your question is not related to the course syllabus."
3. Keep answers simple and clear.
4. Do not hallucinate.

Syllabus:
- AI & ML basics
- Python programming
- Linear Algebra
- Statistics
- Supervised Learning
- Unsupervised Learning
- Neural Networks
- NLP basics

Question: {user_question}

Answer:
"""

def get_response(question):
    response = ollama.chat(
        model='llama3',
        messages=[
            {"role": "user", "content": create_prompt(question)}
        ]
    )
    return response['message']['content']

# UI
st.title("🎓 College FAQ Chatbot")
st.write("Ask questions related to your syllabus")

user_input = st.text_input("Enter your question:")

if st.button("Ask"):
    if user_input:
        answer = get_response(user_input)
        st.write(answer)
    else:
        st.warning("Please enter a question")