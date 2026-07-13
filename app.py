import streamlit as st

st.set_page_config(
    page_title="LinkedInAI",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 LinkedInAI")
st.subheader("AI Powered Career Development Platform")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Profile Builder", "✓")

with col2:
    st.metric("Resume Analyzer", "✓")

with col3:
    st.metric("Career Coach", "✓")

with col4:
    st.metric("Roadmap Generator", "✓")

st.markdown("---")

st.info("""
👈 Use the sidebar to access all AI tools.

💼 LinkedIn Profile Builder

📄 Resume Analyzer

🎯 Career Coach

🗺️ Roadmap Generator
""")