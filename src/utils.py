from pathlib import Path


def validate_pdf_path(pdf_path: str) -> Path:
    path = Path(pdf_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")
    if path.suffix.lower() != ".pdf":
        raise ValueError("Input file must be a PDF.")
    return path


def shorten_text(text: str, max_chars: int = 18000) -> str:
    """Limit text length so prompts remain manageable for small models."""
    if len(text) <= max_chars:
        return text
    return text[:max_chars]
