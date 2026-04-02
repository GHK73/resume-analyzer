import streamlit as st

# ---------- HEADER ----------
def show_header():
    st.title("AI Resume Analyzer 🚀")
    st.caption("Streamlit + Gemini API")


# ---------- FILE UPLOAD ----------
def show_upload():
    file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"],
        help="Only PDF files allowed. Max size: 5MB"
    )

    # Constraint: file type + size
    if file:
        if file.type != "application/pdf":
            st.error("❌ Only PDF files are allowed.")
            return None

        if file.size > 5 * 1024 * 1024:  # 5MB limit
            st.error("❌ File size exceeds 5MB limit.")
            return None

    return file


# ---------- JOB DESCRIPTION ----------
def show_job_desc():
    job_desc = st.text_area(
        "Paste Job Description (Optional)",
        placeholder="Paste job description here...",
        max_chars=2000  # Constraint: limit size
    )

    if job_desc and len(job_desc) < 50:
        st.warning("⚠️ Job description is too short to analyze properly.")

    return job_desc


# ---------- RESULT ----------
def show_result(result):
    st.subheader("📄 Analysis Result")

    if not result:
        st.error("❌ No result generated.")
        return

    st.markdown(result)