import streamlit as st

from analyzer import analyze_resume
from utils import extract_text_from_pdf

# ---------------------------
# Page Settings
# ---------------------------

st.set_page_config(
    page_title="AI Resume ATS Analyzer",
    page_icon="📄",
    layout="wide"
)

# ---------------------------
# Header
# ---------------------------

st.title("🤖 AI Resume ATS Analyzer")

st.write(
    "Upload your resume and compare it with a Job Description."
)

st.divider()

# ---------------------------
# Upload Resume
# ---------------------------

uploaded_resume = st.file_uploader(
    "📄 Upload Resume (PDF)",
    type=["pdf"]
)

# ---------------------------
# Job Description
# ---------------------------

job_description = st.text_area(
    "📝 Paste Job Description",
    height=250
)

# ---------------------------
# Analyze Button
# ---------------------------

if st.button("🚀 Analyze Resume"):

    if uploaded_resume is None:
        st.error("Please upload a resume.")
        st.stop()

    if job_description.strip() == "":
        st.error("Please paste the job description.")
        st.stop()

    with st.spinner("Analyzing Resume..."):

        resume_text = extract_text_from_pdf(uploaded_resume)

        result = analyze_resume(
            resume_text,
            job_description
        )
    # st.write("Result type:", type(result))
    # st.write(result)

    st.success("Analysis Completed!")

    st.divider()

    # ATS Score

    st.subheader("📊 ATS Score")

    st.progress(result["ats_score"] / 100)

    st.metric(
        label="Overall ATS Score",
        value=f"{result['ats_score']}%"
    )
    # Summary

    st.subheader("📄 Summary")

    with st.container():
        st.info(result["summary"])

    # Matching Skills

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("✅ Matching Skills")

        for skill in result["matching_skills"]:
            st.success(skill)

    with col2:

        st.subheader("❌ Missing Skills")

        for skill in result["missing_skills"]:
            st.error(skill)

    # Suggestions

    for i, suggestion in enumerate(result["suggestions"], start=1):
        st.markdown(f"**{i}.** {suggestion}")

    # Recommendation

    st.subheader("⭐ Recommendation")

    if result["recommendation"] == "Highly Recommended":
        st.success(result["recommendation"])

    elif result["recommendation"] == "Recommended":
        st.warning(result["recommendation"])

    else:
        st.error(result["recommendation"])