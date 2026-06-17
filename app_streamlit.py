import streamlit as st
from chatbot_core import get_response

st.set_page_config(page_title="FAQ Chatbot", page_icon="🤖")

st.title("🤖 FAQ Chatbot")

user_input = st.text_input("Ask your question:")

if user_input:
    response = get_response(user_input)
    st.write("Bot 🤖:", response)