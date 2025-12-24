import streamlit as st
from resume_parser import extract_text_from_pdf
from text_cleaner import clean_text
from matcher import calculate_similarity

st.title("Smart Resume Screening System")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")
job_description = st.text_area("Paste Job Description")

if st.button("Match Resume"):
    if uploaded_file and job_description:
        resume_text = extract_text_from_pdf(uploaded_file)
        resume_text = clean_text(resume_text)
        jd_text = clean_text(job_description)

        score = calculate_similarity(resume_text, jd_text)
        st.success(f"Resume Match Score: {score}%")
    else:
        st.warning("Please upload resume and paste job description")
