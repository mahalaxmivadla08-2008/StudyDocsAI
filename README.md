# 📚 StudyDocs AI – Technical Training Learning Assistant

## Project Overview

StudyDocs AI is an AI-powered learning assistant that helps students understand study materials more effectively. Users can upload PDF documents, extract text, generate summaries, ask questions, create quizzes, and prepare revision notes using Google's Gemini AI.

## Features

- 📄 PDF document upload and text extraction
- 📥 Download extracted document text
- 🤖 AI-powered document summarization
- 💬 Ask questions about uploaded documents
- 📝 Automatic MCQ quiz generation
- 💡 Simple explanations of difficult topics
- 📒 Revision notes generation and download
- 🌙 Modern dark-themed dashboard
- 🧭 Sidebar navigation

## Technologies Used

- Python
- Streamlit
- PyPDF
- Google Gemini API
- Requests
- Python-dotenv

## Installation and Setup

1. Clone or download this repository.
2. Create a virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Create a `.env` file in the project directory.
5. Add your Gemini API key:

   `GEMINI_API_KEY=your_api_key_here`

6. Run the application:

   `python -m streamlit run app.py`

## Project Structure

- `app.py` – Main Streamlit application
- `requirements.txt` – Required Python packages
- `.env` – Local API key configuration (not committed)
- `.gitignore` – Files excluded from Git

## AI Integration

The application connects directly to the Google Gemini API using HTTP requests to generate summaries, answers, quizzes, explanations, and revision notes.

## Project Status

Core application features have been implemented and tested successfully.

## Purpose

Developed as part of the Bleep Education internship assignment, GEN-10: StudyDocs AI – Technical Training Learning Assistant.
