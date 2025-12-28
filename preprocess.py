import re
from PyPDF2 import PdfReader


def extract_text_from_pdf(pdf_file):
    text = ""
    reader = PdfReader(pdf_file)
    for page in reader.pages:
        text += page.extract_text() or ""
    return text


def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', ' ', text)   # keep spaces
    text = re.sub(r'\s+', ' ', text).strip()
    return text