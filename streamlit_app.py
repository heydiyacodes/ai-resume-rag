import streamlit as st

from app.services.parser import (
    extract_text_from_pdf,
    extract_text_from_docx
)

from app.services.chunker import (
    chunk_resume
)

st.set_page_config(page_title="AI Resume Analyzer")

st.title("AI Resume Analyzer + Job Matcher")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

job_description = st.text_area(
    "Paste Job Description"
)

if uploaded_file:

    file_type = uploaded_file.name.split(".")[-1]

    if file_type == "pdf":
        resume_text = extract_text_from_pdf(uploaded_file)

    elif file_type == "docx":
        resume_text = extract_text_from_docx(uploaded_file)

    else:
        st.error("Unsupported file type")
        st.stop()

    st.subheader("Extracted Resume Text")
    st.write(resume_text[:2000])

    chunks = chunk_resume(resume_text)

    st.subheader("Resume Chunks")

    for i, chunk in enumerate(chunks):
        st.write(f"### Chunk {i+1}")
        st.write(chunk)