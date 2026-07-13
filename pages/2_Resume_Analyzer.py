import streamlit as st

from utils.pdf_reader import extract_resume_text
from utils.gemini_helper import generate_content

st.title("📄 Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file:

    text = extract_resume_text(uploaded_file)

    st.success("Resume Uploaded Successfully")

    if st.button("Analyze Resume"):

        prompt = f"""
You are an ATS Resume Expert.

Analyze the following resume and provide:

1. ATS Score out of 100

2. Strengths

3. Weaknesses

4. Missing Skills

5. Recommended Certifications

6. Resume Improvement Suggestions

7. Suitable Job Roles

Resume:

{text}
"""

        with st.spinner("Analyzing Resume..."):

            result = generate_content(prompt)

        st.success("Analysis Completed")

        st.write(result)