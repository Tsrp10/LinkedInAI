import streamlit as st

from utils.gemini_helper import generate_content

st.title("🎯 AI Career Coach")

current_skills = st.multiselect(
    "Select Your Skills",
    [
        "Python",
        "Java",
        "SQL",
        "Linux",
        "Networking",
        "Power BI",
        "Excel",
        "Machine Learning",
        "Git",
        "Docker",
        "AWS"
    ]
)

target_role = st.selectbox(
    "Target Role",
    [
        "Cyber Security Analyst",
        "Data Analyst",
        "AI Engineer",
        "Cloud Engineer",
        "SOC Analyst",
        "Machine Learning Engineer"
    ]
)

if st.button("Get Career Guidance"):

    prompt = f"""
You are an expert Career Coach.

Current Skills:
{current_skills}

Target Role:
{target_role}

Provide:

1. Skill Gap Analysis

2. Missing Skills

3. Recommended Certifications

4. Learning Resources

5. 3-Month Learning Plan

6. Career Tips
"""

    with st.spinner("Analyzing Career Path..."):
        result = generate_content(prompt)

    st.success("Career Guidance Generated")

    st.write(result)