
from io import BytesIO
from pypdf import PdfReader
from docx import Document


def extract_resume_text(file):
    filename = file.filename.lower()

    if filename.endswith(".pdf"):
        reader = PdfReader(file.stream)
        text = ""

        for page in reader.pages:
            text += (page.extract_text() or "") + "\n"

        return text.strip()

    elif filename.endswith(".docx"):
        document = Document(BytesIO(file.read()))

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
        ]

        return "\n".join(paragraphs).strip()

    else:
        return "Unsupported file format."
