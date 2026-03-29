from langchain_core.prompts import PromptTemplate
from src.ingestion import extract_pdf_text
from src.llm_provider import get_llm
from src.prompts import GAP_FINDER_PROMPT
from src.utils import shorten_text


def find_research_gaps(pdf_path: str) -> str:
    """Use the LLM to identify potential research gaps from the paper."""
    paper_text = extract_pdf_text(pdf_path)
    llm = get_llm(temperature=0.3)
    prompt = PromptTemplate.from_template(GAP_FINDER_PROMPT)
    chain = prompt | llm
    response = chain.invoke({"paper_text": shorten_text(paper_text)})
    return getattr(response, "content", str(response))
