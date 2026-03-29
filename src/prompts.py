SUMMARIZER_PROMPT = """
You are a research paper analysis assistant.
Read the paper content and produce three sections:
1. Summary
2. Key Contributions
3. Limitations

Rules:
- Write clearly and concisely.
- Do not invent facts that are not in the paper.
- If a detail is missing, say that it is not clearly stated.
- Use bullet points for contributions and limitations.

Paper Content:
{paper_text}
"""

RAG_QA_PROMPT = """
You are a research paper question answering assistant.
Answer the question only from the provided context.
If the answer is not available in the context, say:
"The answer is not clearly available in the retrieved context."

Context:
{context}

Question:
{question}
"""

CITATION_AGENT_PROMPT = """
You are a citation extraction assistant.
Given the paper content and the regex-extracted citation candidates,
prepare a clean response with two sections:
1. In-text citation patterns found
2. Reference list items found

Paper content:
{paper_text}

Regex extracted candidates:
{citation_candidates}
"""

GAP_FINDER_PROMPT = """
You are a research gap finder assistant.
Read the paper text and identify:
1. Possible research gaps
2. Future work opportunities
3. Weaknesses or improvement areas

Be careful and grounded. Do not make exaggerated claims.

Paper Content:
{paper_text}
"""
