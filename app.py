import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader

try:
    from docx import Document
except ModuleNotFoundError:
    Document = None

from config import APP_TITLE
from utils.intent_classifier import classify_intent
from utils.prompt import build_prompt
from utils.groq_client import generate_response

load_dotenv()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


def extract_text_from_upload(uploaded_file) -> str:
    file_name = uploaded_file.name.lower()
    try:
        if file_name.endswith(".txt") or file_name.endswith(".md"):
            return uploaded_file.getvalue().decode("utf-8", errors="ignore")

        if file_name.endswith(".pdf"):
            reader = PdfReader(uploaded_file)
            return "\n".join(page.extract_text() or "" for page in reader.pages)

        if file_name.endswith(".docx"):
            if Document is None:
                return ""
            doc = Document(uploaded_file)
            return "\n".join(paragraph.text for paragraph in doc.paragraphs if paragraph.text)
    except Exception:
        return ""

    return ""

st.set_page_config(page_title=APP_TITLE, page_icon="🤖", layout="wide")
st.title(APP_TITLE)

st.sidebar.header("Universal AI Assistant")
st.sidebar.markdown("- 🏠 Home\n- 💬 Chat\n- 📄 Upload Document\n- 📃 Resume Analyzer\n- 🎓 College Admission\n- 🩺 Healthcare\n- 📚 AI Tutor\n- ❓ FAQ\n- ⚙ Settings")

api_key = os.getenv("GROQ_API_KEY", "").strip()
if not api_key or api_key == "your_groq_api_key_here":
    st.sidebar.warning("Live Groq responses are disabled. Add a valid GROQ_API_KEY to your .env file to enable them.")

uploaded_file = st.sidebar.file_uploader(
    "Upload a resume, document, or image",
    type=["pdf", "docx", "txt", "md", "jpg", "jpeg", "png"],
    help="Supported files: PDF, DOCX, TXT, MD, JPG, JPEG, and PNG.",
)

if uploaded_file is not None:
    save_path = UPLOAD_DIR / uploaded_file.name
    with save_path.open("wb") as f:
        f.write(uploaded_file.getbuffer())
    st.sidebar.success(f"Uploaded: {uploaded_file.name}")
    st.session_state.uploaded_text = extract_text_from_upload(uploaded_file)

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Hello! I can help with FAQ, resume review, healthcare guidance, college admission, tutoring, and document Q&A. Upload a document to get started."}]
if "uploaded_text" not in st.session_state:
    st.session_state.uploaded_text = ""

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Type your message...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    intent = classify_intent(prompt)
    final_prompt = build_prompt(intent, prompt)

    if st.session_state.uploaded_text and intent == "document":
        final_prompt = f"{final_prompt}\n\nUploaded document content:\n{st.session_state.uploaded_text[:4000]}"

    response = generate_response(final_prompt)

    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)
