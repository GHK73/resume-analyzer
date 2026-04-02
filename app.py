import streamlit as st
from services.pdf_service import extract_text
from services.gemini_service import analyze_resume
from utils.prompt_builder import build_prompt
from components.ui_components import (
    show_header,
    show_upload,
    show_job_desc,
    show_result
)

st.set_page_config(page_title="AI Resume Analyzer", layout="centered")

# UI
show_header()

uploaded_file = show_upload()
job_desc = show_job_desc()

if uploaded_file:
    st.success("Resume uploaded successfully!")

    resume_text = extract_text(uploaded_file)

    if not resume_text.strip():
        st.error("Could not extract text from PDF.")
        st.stop()

    if st.button("Analyze Resume"):
        with st.spinner("Analyzing..."):
            prompt = build_prompt(resume_text, job_desc)
            result = analyze_resume(prompt)
            show_result(result)