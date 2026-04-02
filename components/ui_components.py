import streamlit as st


# ---------- HEADER ----------
def show_header():
    st.title("AI Resume Analyzer 🚀")
    st.caption("AI-powered resume insights")


# ---------- FILE UPLOAD ----------
def show_upload():
    file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"],
        help="Only PDF files allowed. Max size: 5MB"
    )

    if file:
        if file.type != "application/pdf":
            st.error("❌ Only PDF files are allowed.")
            return None

        if file.size > 5 * 1024 * 1024:
            st.error("❌ File size exceeds 5MB limit.")
            return None

    return file


# ---------- JOB DESCRIPTION ----------
def show_job_desc():
    job_desc = st.text_area(
        "Paste Job Description (Optional)",
        placeholder="Paste job description here...",
        max_chars=2000
    )

    if job_desc and len(job_desc) < 50:
        st.warning("⚠️ Job description is too short.")

    return job_desc


# ---------- CARD STYLE ----------
def show_card(title, content):
    st.markdown(f"""
        <div style="
            background-color:#f8f9fa;
            padding:15px;
            border-radius:10px;
            margin-bottom:15px;
            box-shadow:0px 2px 5px rgba(0,0,0,0.1);
        ">
            <h4>{title}</h4>
            <p>{content}</p>
        </div>
    """, unsafe_allow_html=True)


# ---------- SKILLS TAGS ----------
def show_skills(skills_text):
    skills = [s.strip() for s in skills_text.split(",")]

    st.subheader("🛠 Key Skills")

    cols = st.columns(3)

    for i, skill in enumerate(skills):
        cols[i % 3].markdown(
            f"<div style='background:#e3f2fd;padding:8px;border-radius:8px;margin:4px;text-align:center;'>{skill}</div>",
            unsafe_allow_html=True
        )


# ---------- IMPROVEMENTS ----------
def show_improvements(text):
    st.subheader("⚠️ Improvement Suggestions")
    st.markdown(text)


# ---------- SCORE ----------
def show_score(score):
    st.subheader("📊 ATS Score")

    col1, col2 = st.columns([3,1])

    with col1:
        st.progress(score / 100)

    with col2:
        st.metric("Score", f"{score}/100")