from PyPDF2 import PdfReader
from docx import Document
import re


def extract_text_from_pdf(file):
    pdf = PdfReader(file)

    text = ""

    for page in pdf.pages:
        extracted = page.extract_text()

        if extracted:
            text += extracted + "\n"

    return clean_text(text)


def extract_text_from_docx(file):
    doc = Document(file)

    text = "\n".join(
        [para.text for para in doc.paragraphs]
    )

    return clean_text(text)


def clean_text(text):
    """
    Clean extracted resume text.
    """

    # Remove excessive whitespace
    text = re.sub(r"\s+", " ", text)

    # Remove weird unicode chars
    text = text.encode("ascii", "ignore").decode()

    return text.strip()