from pypdf import PdfReader
import re

SKILLS = [
    "python",
    "java",
    "react",
    "nodejs",
    "sql",
    "mongodb",
    "docker",
    "aws",
    "machine learning",
    "tensorflow",
    "fastapi"
]


def extract_text_from_pdf(pdf_path):
    reader = PdfReader(pdf_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text


def extract_email(text):
    pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

    match = re.search(pattern, text)

    return match.group() if match else None


def extract_phone(text):
    pattern = r'\+?\d[\d\s\-]{8,15}'

    match = re.search(pattern, text)

    return match.group() if match else None


def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)

    return found_skills