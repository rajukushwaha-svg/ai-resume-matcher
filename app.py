import streamlit as st

from src.main import analyze_resumes
from src.parser import extract_text_from_pdf


st.set_page_config(page_title="AI Resume Screening System")
st.title("AI Resume Screening System")
st.write("Upload one or more PDF resumes and compare them against a job description.")

uploaded_files = st.file_uploader("Upload resumes", type=["pdf"], accept_multiple_files=True)
job_desc = st.text_area("Enter job description", height=220)

if st.button("Analyze"):
    if not job_desc.strip():
        st.warning("Please enter a job description before analyzing.")
    elif not uploaded_files:
        st.warning("Please upload at least one PDF resume.")
    else:
        resume_entries = []

        for uploaded_file in uploaded_files:
            extracted_text = extract_text_from_pdf(uploaded_file)
            resume_entries.append((uploaded_file.name, extracted_text))

        results, error = analyze_resumes(resume_entries, job_desc)

        if error:
            st.error(error)
        else:
            st.subheader("Match Results")
            for rank, (name, score) in enumerate(results, start=1):
                st.write(f"{rank}. {name} -> {score * 100:.2f}%")
