import streamlit as st
from app import get_answer

st.title("Viva Assistant")

question = st.text_input("Ask a question")


if st.button("Ask"):
    with st.spinner("Thinking..."):
        answer = get_answer(question)

    st.write(answer)

