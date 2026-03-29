from pathlib import Path
from pypdf import PdfReader
from src.utils import validate_pdf_path


def extract_pdf_text(pdf_path: str) -> str:
    """Read PDF and concatenate text from all pages."""
    path: Path = validate_pdf_path(pdf_path)
    reader = PdfReader(str(path))
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return "\n\n".join(pages).strip()
