from services.resume_parser import *

pdf_path = "sample_resume.pdf"

text = extract_text_from_pdf(pdf_path)

print(text[:1000])

print("Email:", extract_email(text))
print("Phone:", extract_phone(text))