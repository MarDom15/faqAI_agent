# streamlit_app.py
import streamlit as st
import asyncio
from app.hf_agent import answer_question
from app.lloggeer import log_interaction

st.set_page_config(page_title="AI FAQ Agent", page_icon="🤖", layout="centered")
st.title("🤖 AI FAQ Agent")
st.caption("Ask questions about your course FAQ")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask your question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer, context = answer_question(prompt)
            st.markdown(answer)
            log_interaction(prompt, answer, context=context)

    st.session_state.messages.append({"role": "assistant", "content": answer})
