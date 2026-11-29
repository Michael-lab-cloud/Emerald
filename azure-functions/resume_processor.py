from io import BytesIO
from pypdf import PdfReader
from docx import Document


def extract_resume_text(file_bytes, filename):
    filename = filename.lower()

    if filename.endswith(".pdf"):
        reader = PdfReader(BytesIO(file_bytes))

        return "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        ).strip()

    elif filename.endswith(".docx"):
        document = Document(BytesIO(file_bytes))

        return "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        ).strip()

    else:
        raise ValueError("Unsupported file format")