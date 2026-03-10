import streamlit as st
from rag.chatbot import load_chatbot

st.title("Asistente Fundación Bancolombia")

qa_chain = load_chatbot()

if "history" not in st.session_state:
    st.session_state.history = []

pregunta = st.text_input("Haz una pregunta sobre la fundación")

if pregunta:

    respuesta = qa_chain.run(pregunta)

    st.session_state.history.append((pregunta, respuesta))

for q, r in st.session_state.history:

    st.write("👤", q)
    st.write("🤖", r)