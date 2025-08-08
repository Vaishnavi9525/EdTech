import streamlit as st
import requests

st.title("🎓 EdTech Adaptive Learning")

user_input = st.text_area("Paste your learning content:")
if st.button("Summarize"):
    res = requests.post("http://127.0.0.1:8000/summarize", json={"text": user_input})
    st.subheader("Summary:")
    st.write(res.json()["summary"])