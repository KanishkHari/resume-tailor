# src/resume_tailor/parser.py
from pathlib import Path
from pypdf import PdfReader


def parse_resume(path: str) -> str:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Resume file not found: {path}")

    if p.suffix.lower() == ".pdf":
        reader = PdfReader(str(p))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    elif p.suffix.lower() in (".txt", ".md"):
        return p.read_text()
    else:
        raise ValueError(f"Unsupported resume format: {p.suffix}. Use .pdf, .txt, or .md")


def parse_job(path: str) -> str:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Job description file not found: {path}")
    return p.read_text()