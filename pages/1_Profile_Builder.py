import streamlit as st

from utils.gemini_helper import generate_content
from utils.prompts import linkedin_prompt
from utils.scoring import calculate_score

st.markdown("""
<style>

div.stButton > button {
    height: 55px;
    font-size: 18px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

st.title("💼 LinkedIn Profile Builder")

# =========================
# Basic Information
# =========================

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Full Name")

with col2:
    status = st.selectbox(
        "Current Status",
        [
            "Student",
            "Fresher",
            "Professional"
        ]
    )

experience_level = st.selectbox(
    "Experience Level",
    [
        "No Experience",
        "0-1 Years",
        "1-3 Years",
        "3-5 Years",
        "5+ Years"
    ]
)

# =========================
# Education
# =========================

col1, col2 = st.columns(2)

with col1:
    degree = st.selectbox(
        "Education",
        [
            "10th Pass",
            "12th Pass",
            "Diploma",
            "ITI",
            "B.Tech",
            "BE",
            "BCA",
            "B.Sc",
            "B.Com",
            "BA",
            "BBA",
            "B.Pharm",
            "B.Arch",
            "LLB",
            "M.Tech",
            "MCA",
            "M.Sc",
            "MBA",
            "M.Com",
            "PhD",
            "Other"
        ]
    )

with col2:
    branch = st.selectbox(
        "Field / Specialization",
        [
            "Cyber Security",
            "Computer Science",
            "Information Technology",
            "Artificial Intelligence",
            "Data Science",
            "Electronics",
            "Electrical",
            "Mechanical",
            "Civil",
            "Chemical",
            "Biomedical",
            "Commerce",
            "Finance",
            "Accounting",
            "Marketing",
            "Human Resources",
            "Business Administration",
            "Law",
            "Pharmacy",
            "Architecture",
            "English",
            "Economics",
            "Psychology",
            "Mathematics",
            "Physics",
            "Chemistry",
            "Biology",
            "Other"
        ]
    )

# =========================
# Target Role
# =========================

target_role = st.selectbox(
    "Target Role",
    [
        "Cyber Security Analyst",
        "SOC Analyst",
        "Ethical Hacker",
        "Data Analyst",
        "Business Analyst",
        "AI Engineer",
        "Machine Learning Engineer",
        "Software Developer",
        "Web Developer",
        "Cloud Engineer",
        "DevOps Engineer",
        "Database Administrator",
        "Network Engineer",
        "System Administrator",
        "Digital Marketing Executive",
        "Content Writer",
        "HR Executive",
        "Recruiter",
        "Financial Analyst",
        "Accountant",
        "Sales Executive",
        "Operations Executive",
        "Teacher",
        "Professor",
        "Research Assistant",
        "Lawyer",
        "Architect",
        "Pharmacist",
        "Entrepreneur",
        "Other"
    ]
)

# =========================
# Skills
# =========================

skills = st.multiselect(
    "Select Skills",
    [
        "Python",
        "Java",
        "C++",
        "SQL",
        "Linux",
        "Networking",
        "Git",
        "Docker",
        "AWS",
        "Azure",
        "Power BI",
        "Tableau",
        "Excel",
        "Machine Learning",
        "Deep Learning",
        "TensorFlow",
        "Pandas",
        "NumPy",
        "Flask",
        "Django",
        "Communication",
        "Leadership",
        "Problem Solving",
        "Teamwork",
        "Public Speaking",
        "Accounting",
        "Finance",
        "Marketing",
        "Content Writing",
        "Recruitment",
        "Sales"
    ]
)

# =========================
# Projects
# =========================

with st.expander("📂 Projects"):

    projects = st.text_area(
        "Enter Your Projects",
        placeholder="AI Scholarship Eligibility Agent\nLinkedInAI Project"
    )

# =========================
# Certifications
# =========================

with st.expander("🏆 Certifications"):

    certifications = st.text_area(
        "Enter Certifications",
        placeholder="Google Cybersecurity\nAWS Cloud Practitioner"
    )

# =========================
# Generate Button
# =========================

if st.button(
    "🚀 Generate LinkedIn Profile",
    use_container_width=True
):

    if not name:
        st.warning("Please enter your name.")
        st.stop()

    user_data = f"""
Name: {name}

Status: {status}

Experience Level: {experience_level}

Education: {degree}

Field: {branch}

Target Role: {target_role}
If selectedd other, then let the user add their own field if not listed in the above options

Skills: {skills}
let the user add their own skills if not listed in the above options

Projects: {projects}

Certifications: {certifications}
"""

    score = calculate_score(
        skills,
        projects,
        certifications
    )

    prompt = linkedin_prompt(user_data)

    with st.spinner("🤖 AI is generating your profile..."):

        result = generate_content(prompt)

    st.success("Profile Generated Successfully")

    if score >= 80:
        st.success(f"Profile Score: {score}/100")
    elif score >= 60:
        st.warning(f"Profile Score: {score}/100")
    else:
        st.error(f"Profile Score: {score}/100")

    st.markdown("---")

    st.subheader("✨ Generated LinkedIn Profile")

    st.markdown(result)