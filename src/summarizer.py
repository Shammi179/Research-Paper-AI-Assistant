from langchain_core.prompts import PromptTemplate
from src.ingestion import extract_pdf_text
from src.llm_provider import get_llm
from src.prompts import SUMMARIZER_PROMPT
from src.utils import shorten_text


def summarize_paper(pdf_path: str) -> str:
    """Project 1: LLM-based paper summarizer."""
    paper_text = extract_pdf_text(pdf_path)
    paper_text = shorten_text(paper_text)

    llm = get_llm(temperature=0.2)
    prompt = PromptTemplate.from_template(SUMMARIZER_PROMPT)
    chain = prompt | llm
    response = chain.invoke({"paper_text": paper_text})
    return getattr(response, "content", str(response))
