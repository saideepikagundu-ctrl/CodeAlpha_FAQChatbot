import streamlit as st
from faq_database import faqs

st.title("CodeAlpha FAQ Chatbot")

user_question = st.text_input("Ask a question:")

if user_question:
    found = False

    for question, answer in faqs.items():
        if user_question.lower() == question.lower():
            st.success(answer)
            found = True
            break

    if not found:
        st.warning("Sorry, I don't have an answer for that question.")