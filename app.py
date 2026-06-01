import streamlit as st
from src.self_corrector import self_correct

st.set_page_config(page_title="Hallucination Detector", layout="centered")

st.title("🔍 Hallucination Detection & Self-Correction")

query = st.text_area("Enter your question:")

if st.button("Submit"):
    if query.strip() == "":
        st.warning("Please enter a question.")
    else:
        answer, score = self_correct(query)

        st.subheader("✅ Final Answer")
        st.write(answer)

        st.metric("Hallucination Score", score)
