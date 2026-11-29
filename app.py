
import streamlit as st
from pypdf import PdfReader
from dotenv import load_dotenv
import requests
import os

load_dotenv()

st.set_page_config(
    page_title="StudyDocs AI",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
    .stApp {
        background: #0b1020;
        color: #e8ecff;
    }

    [data-testid="stHeader"] {
        background: rgba(11, 16, 32, 0.95);
    }

    h1, h2, h3 {
        color: #f1f3ff !important;
    }

    p, label, span {
        color: #cbd2ee;
    }

    .stButton > button {
        background: linear-gradient(90deg, #7048e8, #3977f6);
        color: white;
        border: 0;
        border-radius: 10px;
        font-weight: 600;
        padding: 10px 18px;
    }

    .stButton > button:hover {
        background: #875cf5;
        color: white;
        border: 1px solid #a78bfa;
    }

    .stTextInput input,
    .stTextArea textarea {
        background: #171f36;
        color: white;
        border: 1px solid #39466b;
        border-radius: 9px;
    }

    [data-testid="stFileUploader"] {
        background: #151d33;
        border: 1px dashed #8064ef;
        border-radius: 12px;
        padding: 15px;
    }

    [data-testid="stAlert"] {
        background: #171f36;
        border-radius: 10px;
    }

    hr {
        border-color: #303b5b;
    }
</style>
""", unsafe_allow_html=True)

st.title("📚 StudyDocs AI")
st.subheader("Technical Training Learning Assistant")

with st.sidebar:
    st.markdown("## 📚 StudyDocs AI")
    st.caption("YOUR AI LEARNING SPACE")

    st.divider()

    st.markdown("### 🧭 Navigation")

    st.markdown("""
    <a href="#ai-learning-assistant">🤖 AI Summary</a><br><br>
    <a href="#ask-questions-about-your-pdf">💬 Ask Questions</a><br><br>
    <a href="#generate-mcq-quiz">📝 MCQ Quiz</a><br><br>
    <a href="#explain-difficult-topics-simply">💡 Explain Simply</a><br><br>
    <a href="#generate-revision-notes">📒 Revision Notes</a>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("Upload a PDF to unlock your learning tools.")
    st.caption("Powered by Gemini AI")

st.markdown(
    """
    <div style="
        background: linear-gradient(110deg, #344fc4, #7589f5);
        padding: 25px;
        border-radius: 16px;
        color: white;
        margin-bottom: 22px;
    ">
        <h2 style="color:white; margin:0;">
            Your Personal AI Learning Assistant
        </h2>
        <p style="color:#edf0ff; margin-top:10px;">
            Upload study materials, understand difficult concepts,
            generate quizzes and prepare smarter.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
st.subheader("📖 Start Learning")

st.write(
    "Upload your study documents, extract text, "
    "and use AI to understand them better."
)

st.markdown("### ✨ Your Learning Tools")

features = [
    ("🤖", "AI Summary", "Get simple summaries of study documents."),
    ("💬", "Ask Questions", "Get answers from your uploaded PDF."),
    ("📝", "MCQ Quiz", "Generate practice questions automatically."),
    ("💡", "Explain Simply", "Understand difficult topics easily."),
    ("📒", "Revision Notes", "Create notes for quick revision.")
]

columns = st.columns(3)

for index, feature in enumerate(features):
    with columns[index % 3]:
        st.markdown(
            f"""
            <div style="
                background: linear-gradient(145deg, #192440, #202c4b);
                border: 1px solid #39466b;
                border-radius: 14px;
                padding: 20px;
                margin-bottom: 15px;
                min-height: 145px;
            ">
                <div style="font-size:30px;">{feature[0]}</div>
                <h4 style="color:#a78bfa;">{feature[1]}</h4>
                <p style="color:#cbd2ee;font-size:14px;">
                    {feature[2]}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

st.divider()

api_key = os.getenv("GEMINI_API_KEY")
url = (
    "https://generativelanguage.googleapis.com/"
    "v1beta/models/gemini-3.5-flash-lite:generateContent"
)
if not api_key:
    st.error("Gemini API key not found. Check your .env file.")
    st.stop()

uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("Document uploaded successfully!")

    reader = PdfReader(uploaded_file)
    document_text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            document_text += page_text + "\n"

    st.info(f"Total pages: {len(reader.pages)}")

    if not document_text.strip():
        st.warning("No readable text found in this PDF.")
        st.stop()

    st.subheader("📄 Extracted Document Text")

    st.text_area(
        "Document content",
        document_text,
        height=300
    )

    st.download_button(
        "Download Extracted Text",
        data=document_text,
        file_name="extracted_text.txt",
        mime="text/plain"
    )

    st.divider()

    st.subheader("🤖 AI Learning Assistant")

    if st.button("✨ Generate AI Summary"):

        with st.spinner("AI is summarizing your document..."):

            try:
                url = (
                    "https://generativelanguage.googleapis.com/"
                    "v1beta/models/gemini-3.5-flash-lite:generateContent"
                )

                prompt = (
                    "Summarize this study document in simple language. "
                    "Include important concepts, key points, "
                    "and a short conclusion:\n\n"
                    + document_text[:50000]
                )

                response = requests.post(
                    url,
                    params={"key": api_key},
                    json={
                        "contents": [
                            {
                                "parts": [
                                    {"text": prompt}
                                ]
                            }
                        ]
                    },
                    timeout=90
                )

                if response.ok:
                    result = response.json()
                    summary = (
                        result["candidates"][0]
                        ["content"]["parts"][0]["text"]
                    )
                    st.session_state["summary"] = summary
                else:
                    st.error(
                        f"Gemini API error ({response.status_code}). "
                        "Please check your API key and try again."
                    )

            except requests.exceptions.RequestException:
                st.error("Could not connect to Gemini. Check your internet connection.")

            except (KeyError, IndexError, ValueError):
                st.error("Gemini returned an unexpected response. Please try again.")

    if "summary" in st.session_state:
        st.markdown("### 📝 AI Generated Summary")
        st.write(st.session_state["summary"])

    st.divider()

    st.subheader("💬 Ask Questions About Your PDF")

    question = st.text_input(
        "Enter your question about the uploaded document:"
    )

    if st.button("🔍 Get Answer"):

        if question.strip():

            with st.spinner("Finding your answer..."):

                try:
                    prompt = (
                        "Answer the following question using only "
                        "the provided study document. If the answer "
                        "is not in the document, say so clearly.\n\n"
                        "DOCUMENT:\n"
                        + document_text[:50000]
                        + "\n\nQUESTION:\n"
                        + question
                    )

                    answer_response = requests.post(
                        url,
                        params={"key": api_key},
                        json={
                            "contents": [
                                {
                                    "parts": [
                                        {"text": prompt}
                                    ]
                                }
                            ]
                        },
                        timeout=90
                    )

                    if answer_response.ok:
                        answer_data = answer_response.json()
                        answer = (
                            answer_data["candidates"][0]
                            ["content"]["parts"][0]["text"]
                        )

                        st.markdown("### 📝 Answer")
                        st.write(answer)

                    else:
                        st.error(
                            f"Gemini API error: "
                            f"{answer_response.status_code}"
                        )

                except Exception as e:
                    st.error(f"Error: {e}")

        else:
            st.warning("Please enter a question first.")

    st.divider()

    st.subheader("📝 Generate MCQ Quiz")

    if st.button("🎯 Generate 5 MCQs"):

        with st.spinner("Creating quiz questions..."):

            try:
                quiz_prompt = (
                    "Create 5 multiple-choice questions based on "
                    "the following study document. Each question "
                    "must have 4 options (A, B, C, D). Give the "
                    "correct answer and a short explanation after "
                    "each question.\n\n"
                    + document_text[:50000]
                )

                quiz_response = requests.post(
                    url,
                    params={"key": api_key},
                    json={
                        "contents": [
                            {
                                "parts": [
                                    {"text": quiz_prompt}
                                ]
                            }
                        ]
                    },
                    timeout=90
                )

                if quiz_response.ok:
                    quiz_data = quiz_response.json()
                    quiz_text = (
                        quiz_data["candidates"][0]
                        ["content"]["parts"][0]["text"]
                    )

                    st.session_state["quiz"] = quiz_text

                else:
                    st.error(
                        f"Gemini API error: "
                        f"{quiz_response.status_code}"
                    )

            except Exception as e:
                st.error(f"Quiz generation error: {e}")

    if "quiz" in st.session_state:
        st.markdown("### 🎓 Your Practice Quiz")
        st.markdown(st.session_state["quiz"])

    st.divider()

    st.subheader("💡 Explain Difficult Topics Simply")

    topic = st.text_input(
        "Enter a topic you want explained:"
    )

    if st.button("✨ Explain Topic"):

        if topic.strip():

            with st.spinner("Preparing a simple explanation..."):

                try:
                    explain_prompt = (
                        "Explain the following topic in very simple "
                        "language for a beginner. Use a relatable "
                        "example, important points, and a short "
                        "summary. Base the explanation on the study "
                        "document where possible. If the topic is "
                        "not covered, clearly mention that.\n\n"
                        "TOPIC: " + topic +
                        "\n\nDOCUMENT:\n" + document_text[:50000]
                    )

                    explain_response = requests.post(
                        url,
                        params={"key": api_key},
                        json={
                            "contents": [
                                {
                                    "parts": [
                                        {"text": explain_prompt}
                                    ]
                                }
                            ]
                        },
                        timeout=90
                    )

                    if explain_response.ok:
                        explain_data = explain_response.json()
                        explanation = (
                            explain_data["candidates"][0]
                            ["content"]["parts"][0]["text"]
                        )

                        st.markdown("### 📘 Simple Explanation")
                        st.write(explanation)

                    else:
                        st.error(
                            f"Gemini API error: "
                            f"{explain_response.status_code}"
                        )

                except Exception as e:
                    st.error(f"Explanation error: {e}")

        else:
            st.warning("Please enter a topic first.")

    st.divider()

    st.subheader("📒 Generate Revision Notes")

    if st.button("📝 Create Revision Notes"):

        with st.spinner("Preparing your revision notes..."):

            try:
                notes_prompt = (
                    "Create well-organized revision notes from "
                    "the following study document. Include:\n"
                    "1. Topic-wise headings\n"
                    "2. Important definitions\n"
                    "3. Key concepts and points\n"
                    "4. Important examples\n"
                    "5. A quick revision summary\n\n"
                    "Use simple language and clear bullet points.\n\n"
                    + document_text[:50000]
                )

                notes_response = requests.post(
                    url,
                    params={"key": api_key},
                    json={
                        "contents": [
                            {
                                "parts": [
                                    {"text": notes_prompt}
                                ]
                            }
                        ]
                    },
                    timeout=90
                )

                if notes_response.ok:
                    notes_data = notes_response.json()
                    revision_notes = (
                        notes_data["candidates"][0]
                        ["content"]["parts"][0]["text"]
                    )

                    st.session_state["revision_notes"] = revision_notes

                else:
                    st.error(
                        f"Gemini API error: "
                        f"{notes_response.status_code}"
                    )

            except Exception as e:
                st.error(f"Notes generation error: {e}")

    if "revision_notes" in st.session_state:
        st.markdown("### 📖 Your Revision Notes")
        st.markdown(st.session_state["revision_notes"])

        st.download_button(
            "⬇️ Download Revision Notes",
            data=st.session_state["revision_notes"],
            file_name="revision_notes.txt",
            mime="text/plain"
        )




