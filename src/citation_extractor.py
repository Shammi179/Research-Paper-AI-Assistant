import re
from langchain_core.prompts import PromptTemplate
from src.ingestion import extract_pdf_text
from src.llm_provider import get_llm
from src.prompts import CITATION_AGENT_PROMPT
from src.utils import shorten_text


INLINE_PATTERNS = [
    r"\([A-Z][A-Za-z\-]+,\s*\d{4}[a-z]?\)",
    r"\[[0-9]+\]",
    r"\([0-9]+\)",
]

REFERENCE_LINE_PATTERN = r"(?m)^(?:\[[0-9]+\]|[0-9]+\.|[A-Z][A-Za-z\-]+,).*?$"


def regex_extract_citations(text: str) -> dict:
    inline_citations = []
    for pattern in INLINE_PATTERNS:
        inline_citations.extend(re.findall(pattern, text))

    reference_lines = re.findall(REFERENCE_LINE_PATTERN, text)

    return {
        "inline_citations": sorted(set(inline_citations)),
        "reference_lines": sorted(set(reference_lines)),
    }


def extract_citations_with_llm(pdf_path: str) -> str:
    paper_text = extract_pdf_text(pdf_path)
    candidates = regex_extract_citations(paper_text)

    llm = get_llm(temperature=0.1)
    prompt = PromptTemplate.from_template(CITATION_AGENT_PROMPT)
    chain = prompt | llm
    response = chain.invoke(
        {
            "paper_text": shorten_text(paper_text),
            "citation_candidates": str(candidates),
        }
    )
    return getattr(response, "content", str(response))
