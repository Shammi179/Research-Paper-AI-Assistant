import hashlib
import os
import tempfile

import streamlit as st

from src.config import get_settings
from src.summarizer import summarize_paper
from src.rag_pipeline import ResearchPaperRAG
from src.agents import run_research_assistant


st.set_page_config(page_title="Research Paper AI Assistant", layout="wide")

st.title("Research Paper AI Assistant")
st.write("LLM + RAG + Vector DB + Agentic AI")

settings = get_settings()
st.caption(f"Current LLM provider: {settings.llm_provider}")

st.info(
    "Default setup uses Ollama. Make sure Ollama is installed and the model is pulled, for example: ollama pull llama3.2"
)


def _save_uploaded_pdf(uploaded_file) -> tuple[str, str]:
    file_bytes = uploaded_file.getvalue()
    file_hash = hashlib.md5(file_bytes).hexdigest()

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(file_bytes)
        temp_pdf_path = tmp.name

    return temp_pdf_path, file_hash


def _initialize_project2_state(file_hash: str):
    if "qa_history" not in st.session_state:
        st.session_state.qa_history = []

    if "current_pdf_hash" not in st.session_state:
        st.session_state.current_pdf_hash = None

    if "rag" not in st.session_state:
        st.session_state.rag = None

    if "chunk_count" not in st.session_state:
        st.session_state.chunk_count = 0

    if st.session_state.current_pdf_hash != file_hash:
        st.session_state.qa_history = []
        st.session_state.rag = None
        st.session_state.chunk_count = 0
        st.session_state.current_pdf_hash = file_hash


uploaded_file = st.file_uploader("Upload a research paper PDF", type=["pdf"])

if uploaded_file is not None:
    temp_pdf_path, file_hash = _save_uploaded_pdf(uploaded_file)
    _initialize_project2_state(file_hash)

    tab1, tab2, tab3 = st.tabs(["Project 1: Summarizer", "Project 2: RAG QA", "Project 3: Research Agent"])

    with tab1:
        if st.button("Generate Summary"):
            with st.spinner("Running Project 1..."):
                result = summarize_paper(temp_pdf_path)
                st.subheader("Summary Output")
                st.write(result)

    with tab2:
        st.subheader("Research Paper Question Answering System")
        question = st.text_input("Ask a question about the paper", value="What is the methodology?", key="project2_question")

        col1, col2 = st.columns([1, 1])

        with col1:
            if st.button("Run QA"):
                with st.spinner("Preparing RAG and answering..."):
                    if st.session_state.rag is None:
                        rag = ResearchPaperRAG()
                        chunk_count = rag.build_index(temp_pdf_path)
                        st.session_state.rag = rag
                        st.session_state.chunk_count = chunk_count

                    result = st.session_state.rag.answer_question(
                        question,
                        chat_history=st.session_state.qa_history,
                    )

                    st.session_state.qa_history.append({
                        "question": question,
                        "answer": result["answer"],
                        "retrieved_context": result["retrieved_context"],
                    })

        with col2:
            if st.button("Clear QA History"):
                st.session_state.qa_history = []

        if st.session_state.chunk_count:
            st.caption(f"Chunks indexed for current PDF: {st.session_state.chunk_count}")

        if st.session_state.qa_history:
            st.subheader("Question Answer History")
            for i, item in enumerate(st.session_state.qa_history, 1):
                st.markdown(f"**Q{i}: {item['question']}**")
                st.write(item["answer"])
                with st.expander(f"Retrieved Context for Q{i}"):
                    st.write(item.get("retrieved_context", ""))
                st.markdown("---")

    with tab3:
        if st.button("Run Research Assistant Agent"):
            with st.spinner("Running Project 3..."):
                result = run_research_assistant(temp_pdf_path)
                st.subheader("Paper Summarizer Agent")
                st.write(result["paper_summarizer_agent"])
                st.subheader("Citation Extractor Agent")
                st.write(result["citation_extractor_agent"])
                st.subheader("Research Gap Finder Agent")
                st.write(result["research_gap_finder_agent"])

    try:
        os.unlink(temp_pdf_path)
    except Exception:
        pass
else:
    st.write("Upload a PDF to start.")
