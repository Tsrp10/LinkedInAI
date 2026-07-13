import streamlit as st

from utils.gemini_helper import generate_content

st.title("🗺️ AI Roadmap Generator")

goal = st.text_input(
    "Enter Your Career Goal"
)

months = st.selectbox(
    "Roadmap Duration",
    [
        "3 Months",
        "6 Months",
        "12 Months"
    ]
)

if st.button("Generate Roadmap"):

    prompt = f"""
Create a detailed roadmap.

Goal:
{goal}

Duration:
{months}

Provide:

1. Month-wise Plan

2. Skills To Learn

3. Projects To Build

4. Certifications

5. Interview Preparation

6. Final Outcome

with all this also give direct link from where they can learn the skills, projects, and certifications. Provide only the links from trusted sources like Coursera, Udemy, LinkedIn Learning, edX, etc. Do not provide any other links and give it at the end of the roadmap.
"""

    with st.spinner("Generating Roadmap..."):
        result = generate_content(prompt)

    st.success("Roadmap Generated")

    st.write(result)