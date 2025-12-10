# utils/resume_reader.py
from PyPDF2 import PdfReader
from docx import Document

def read_pdf(file_path: str) -> str:
    text = []
    reader = PdfReader(file_path)
    for page in reader.pages:
        text.append(page.extract_text())
    return "\n".join(text)

def read_docx(file_path: str) -> str:
    doc = Document(file_path)
    text = [p.text for p in doc.paragraphs if p.text.strip()]
    return "\n".join(text)

def read_resume(file_path: str) -> str:
    if file_path.lower().endswith(".pdf"):
        return read_pdf(file_path)
    elif file_path.lower().endswith(".docx"):
        return read_docx(file_path)
    else:
        raise ValueError("Unsupported resume format. Use PDF or DOCX.")
