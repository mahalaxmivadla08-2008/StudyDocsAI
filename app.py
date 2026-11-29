
import streamlit as st
import os
from pypdf import PdfReader

st.set_page_config(
    page_title="StudyDocs AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyDocs AI")
st.subheader("Technical Training Learning Assistant")

st.write(
    "Upload your study documents and get their text extracted "
    "to help you study more efficiently."
)

uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

if uploaded_file is not None:
    st.success("Document uploaded successfully!")

    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    st.subheader("Extracted Document Text")

    st.text_area(
        "Document content",
        text,
        height=400
    )

    st.info(f"Total pages: {len(reader.pages)}")

    st.download_button(
        label="Download extracted text",
        data=text,
        file_name="extracted_text.txt",
        mime="text/plain"
    )
