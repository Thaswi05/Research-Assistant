import streamlit as st
import tempfile

from utils import load_pdf, split_text
from rag_pipeline import retrieve_docs, generate_answer, summarize_docs

# ---------- PAGE ----------
st.set_page_config(page_title="AI Research Assistant", layout="centered")

st.title("🚀 AI Research Paper Assistant")

# ---------- UPLOAD ----------
uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

if uploaded_file:
    st.success("PDF selected ✅")

    if st.button("Process PDF"):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            file_path = tmp.name

        docs = load_pdf(file_path)
        chunks = split_text(docs)

        st.session_state.docs = chunks
        st.session_state.db = chunks

        st.success("PDF processed successfully 🎉")

# ---------- SUMMARY ----------
if "docs" in st.session_state:
    st.markdown("---")
    st.subheader("📄 Summary")

    if st.button("Generate Summary"):
        summary = summarize_docs(st.session_state.docs)
        st.write(summary)

# ---------- QUESTION ----------
if "db" in st.session_state:
    st.markdown("---")
    st.subheader("❓ Ask Question")

    query = st.text_input("Type your question")

    if query:
        docs = retrieve_docs(st.session_state.db, query)
        answer = generate_answer(docs, query)

        if "No relevant" in answer:
            st.warning("Try a simpler question 🤔")
        else:
            st.success(answer)