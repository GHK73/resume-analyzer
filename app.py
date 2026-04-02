import streamlit as st
from google import genai
from PyPDF2 import PdfReader
import os
from dotenv import load_dotenv

# ------------------ LOAD ENV ------------------
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("API key not found. Please check your .env file.")
    st.stop()

# ------------------ INIT CLIENT ------------------
client = genai.Client(api_key=api_key)

# ------------------ UI ------------------
st.set_page_config(page_title="AI Resume Analyzer", layout="centered")
st.title("AI Resume Analyzer 🚀")
st.caption("Streamlit + Gemini API")

uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

# ------------------ PDF TEXT EXTRACTION ------------------
def extract_text(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content
    return text

# ------------------ MAIN LOGIC ------------------
if uploaded_file:
    st.success("Resume uploaded successfully!")

    resume_text = extract_text(uploaded_file)

    if not resume_text.strip():
        st.error("Could not extract text from PDF. Try another file.")
        st.stop()

    if st.button("Analyze Resume"):
        with st.spinner("Analyzing your resume..."):

            prompt = f"""
            Analyze the following resume:

            {resume_text}

            Provide:
            1. Summary
            2. Key Skills
            3. Improvement Suggestions
            """

            try:
                response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt)

                st.subheader("📄 Analysis Result")
                st.markdown(response.text)

            except Exception as e:
                st.error(f"Error: {e}")