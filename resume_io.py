# resume_io.py

import PyPDF2
import streamlit as st

def extract_text_from_pdf(file):
    """Extract readable text from PDF using PyPDF2 with a warning if it fails."""
    reader = PyPDF2.PdfReader(file)
    text = ""

    for page in reader.pages:
        try:
            page_text = page.extract_text() or ""
            text += page_text + "\n"
        except Exception:
            continue

    # If almost no text, warn user that PDF might be image-based
    if len(text.strip()) < 40:
        st.warning(
            f"⚠ Could not extract text from **{file.name}**.\n"
            "This PDF may be image-based or scanned.\n"
            "➡ Please upload a text-based PDF or a .txt version of the resume."
        )

    return text

def extract_uploaded_resume(file):
    """Wrapper to extract text from uploaded .txt or .pdf resumes."""
    name = file.name.lower()
    if name.endswith(".txt"):
        return file.read().decode("utf-8", errors="ignore")
    else:
        return extract_text_from_pdf(file)
