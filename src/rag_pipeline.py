try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
except ImportError:
    from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate

from src.config import get_settings
from src.embeddings import get_embedding_model
from src.ingestion import extract_pdf_text
from src.llm_provider import get_llm


RAG_QA_WITH_HISTORY_PROMPT = """
You are a helpful research paper question answering assistant.
Use only the retrieved paper context and the previous Q&A history when it helps clarify follow-up questions.
If the answer is not found in the provided context, say that the paper text provided does not clearly mention it.

Previous Q&A History:
{history}

Retrieved Context:
{context}

Current Question:
{question}

Answer:
"""


class ResearchPaperRAG:
    """Project 2: RAG + FAISS + LLM answer generation with optional chat history."""

    def __init__(self):
        settings = get_settings()
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.chunk_size,
            chunk_overlap=settings.chunk_overlap,
        )
        self.embedding_model = get_embedding_model()
        self.llm = get_llm(temperature=0.1)
        self.top_k = settings.top_k
        self.vectorstore = None

    def build_index(self, pdf_path: str):
        text = extract_pdf_text(pdf_path)
        chunks = self.text_splitter.split_text(text)
        if not chunks:
            raise ValueError("No text chunks could be created from the PDF.")
        self.vectorstore = FAISS.from_texts(chunks, self.embedding_model)
        return len(chunks)

    def _format_history(self, chat_history: list[dict] | None) -> str:
        if not chat_history:
            return "No previous Q&A yet."

        lines = []
        for idx, item in enumerate(chat_history, 1):
            question = item.get("question", "")
            answer = item.get("answer", "")
            lines.append(f"Q{idx}: {question}")
            lines.append(f"A{idx}: {answer}")
        return "\n".join(lines)

    def answer_question(self, question: str, chat_history: list[dict] | None = None) -> dict:
        if self.vectorstore is None:
            raise ValueError("Vector store is not built yet. Call build_index() first.")

        docs = self.vectorstore.similarity_search(question, k=self.top_k)
        context = "\n\n".join(doc.page_content for doc in docs)
        history_text = self._format_history(chat_history)

        prompt = PromptTemplate.from_template(RAG_QA_WITH_HISTORY_PROMPT)
        chain = prompt | self.llm
        response = chain.invoke({
            "history": history_text,
            "context": context,
            "question": question,
        })
        answer = getattr(response, "content", str(response))

        return {
            "answer": answer,
            "retrieved_context": context,
            "retrieved_chunks": [doc.page_content for doc in docs],
            "history_used": history_text,
        }
