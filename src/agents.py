import re

from src.ingestion import extract_pdf_text
from src.llm_provider import get_llm


def _clean_text(text: str) -> str:
    """Basic cleanup to reduce noisy whitespace."""
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def _truncate_text(text: str, max_chars: int = 12000) -> str:
    """Keep only the first part of the paper for faster LLM processing."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars]


def _regex_extract_citations(text: str) -> list[str]:
    """Fast citation extraction using simple regex patterns."""
    patterns = [
        r"\([A-Z][A-Za-z\-]+,\s*\d{4}[a-z]?\)",  # (Smith, 2023)
        r"\[[0-9]+\]",                                 # [1]
        r"\([0-9]+\)",                                 # (1)
    ]

    citations = []
    for pattern in patterns:
        citations.extend(re.findall(pattern, text))

    seen = set()
    unique_citations = []
    for citation in citations:
        if citation not in seen:
            seen.add(citation)
            unique_citations.append(citation)

    return unique_citations[:20]


def _split_summary_and_gaps(response_text: str) -> tuple[str, str]:
    """Split combined model output into summary and gap sections."""
    if "Research Gaps:" in response_text:
        summary_part, gaps_part = response_text.split("Research Gaps:", 1)
        summary_part = summary_part.replace("Paper Summary:", "").strip()
        gaps_part = gaps_part.strip()
        return summary_part, gaps_part

    cleaned = response_text.replace("Paper Summary:", "").strip()
    return cleaned, cleaned


def run_research_assistant(pdf_path: str) -> dict:
    """
    Project 3: faster multi-role research assistant workflow.

    Strategy:
    1. Read PDF once
    2. Clean and truncate text
    3. Extract citations with regex
    4. Make one LLM call for summary + research gaps
    """

    paper_text = extract_pdf_text(pdf_path)
    paper_text = _clean_text(paper_text)
    short_text = _truncate_text(paper_text, max_chars=12000)

    citations = _regex_extract_citations(paper_text)

    llm = get_llm(temperature=0.2)

    prompt = f"""
You are a research assistant.

Based only on the research paper text below, provide the following in a clear format.

1. Paper Summary
- Write a concise summary in 5 to 7 sentences.

2. Research Gaps
- Identify 3 to 5 possible research gaps or future improvement areas.
- Keep them realistic and based on the paper content.

Return the answer in this exact format:

Paper Summary:
...

Research Gaps:
1. ...
2. ...
3. ...

Paper Text:
{short_text}
"""

    response = llm.invoke(prompt)
    response_text = getattr(response, "content", str(response))
    summary_text, gap_text = _split_summary_and_gaps(response_text)

    return {
        "paper_summarizer_agent": summary_text,
        "citation_extractor_agent": citations,
        "research_gap_finder_agent": gap_text,
        "combined_agent_output": response_text,
    }
