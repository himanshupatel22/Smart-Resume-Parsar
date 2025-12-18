import streamlit as st
import pandas as pd
import json

from text_extractor import extract_text_from_pdf, extract_text_from_docx
from utils import clean_text
from resume_parser import parse_resume

st.set_page_config(page_title="Smart Resume Parser")

st.title("📄 Smart Resume Parser")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF / DOCX)",
    type=["pdf", "docx"]
)

if uploaded_file:
    if uploaded_file.name.endswith(".pdf"):
        text = extract_text_from_pdf(uploaded_file)
    else:
        text = extract_text_from_docx(uploaded_file)

    cleaned_text = clean_text(text)
    result = parse_resume(cleaned_text)

    st.subheader("🔍 Extracted Information")
    st.json(result)

    df = pd.DataFrame([result])

    st.download_button(
        "⬇️ Download JSON",
        data=json.dumps(result, indent=4),
        file_name="resume_output.json",
        mime="application/json"
    )

    st.download_button(
        "⬇️ Download CSV",
        data=df.to_csv(index=False),
        file_name="resume_output.csv",
        mime="text/csv"
    )