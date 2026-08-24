from pathlib import Path
from pypdf import PdfReader


def extract_text(file_path: str) -> str:
    path = Path(file_path)

    if path.suffix.lower() == ".pdf":
        return extract_pdf_text(path)

    elif path.suffix.lower() == ".txt":
        return extract_txt_text(path)

    else:
        raise ValueError("Only PDF and TXT files are supported.")


def extract_pdf_text(path: Path) -> str:
    reader = PdfReader(str(path))

    pages = []

    for page in reader.pages:
        text = page.extract_text()

        if text:
            pages.append(text)

    return "\n".join(pages)


def extract_txt_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")