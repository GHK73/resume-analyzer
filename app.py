import streamlit as st
from services.pdf_service import extract_text
from services.ai_service import analyze_resume 
from utils.prompt_builder import build_prompt
from components.ui_components import (
    show_header,
    show_upload,
    show_job_desc
)
import re

st.set_page_config(page_title="AI Resume Analyzer", layout="centered")

# ---------- PARSER ----------
def parse_response(text):
    sections = {
        "summary": "",
        "skills": "",
        "improvements": "",
        "score": ""
    }

    try:
        summary = text.split("Summary:")[1].split("Key Skills:")[0].strip()
        skills = text.split("Key Skills:")[1].split("Improvement Suggestions:")[0].strip()
        improvements = text.split("Improvement Suggestions:")[1].split("ATS Score:")[0].strip()
        score = text.split("ATS Score:")[1].strip()

        sections["summary"] = summary
        sections["skills"] = skills
        sections["improvements"] = improvements
        sections["score"] = score

    except:
        pass

    return sections


# ---------- UI ----------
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

            data = parse_response(result)

            # ---------- SUMMARY ----------
            st.subheader("📌 Summary")
            st.write(data["summary"])

            # ---------- SKILLS ----------
            st.subheader("🛠 Key Skills")
            skills_list = [s.strip() for s in data["skills"].split(",")]

            cols = st.columns(3)
            for i, skill in enumerate(skills_list):
                cols[i % 3].markdown(f"✅ {skill}")

            # ---------- IMPROVEMENTS ----------
            st.subheader("⚠️ Improvement Suggestions")
            st.write(data["improvements"])

            # ---------- ATS SCORE ----------
            match = re.search(r'(\d{1,3})', data["score"])

            if match:
                score = int(match.group(1))

                st.subheader("📊 ATS Score")

                col1, col2 = st.columns([3,1])

                with col1:
                    st.progress(score / 100)

                with col2:
                    st.metric("Score", f"{score}/100")