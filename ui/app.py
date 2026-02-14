import streamlit as st
import requests

st.title("AI Resume Screening System")

file = st.file_uploader("Upload Resume")
jd = st.text_area("Paste Job Description")

if st.button("Evaluate"):
    files = {"file": file}
    data = {"jd": jd}
    res = requests.post("http://localhost:8000/score", files=files, data=data)
    st.json(res.json())
