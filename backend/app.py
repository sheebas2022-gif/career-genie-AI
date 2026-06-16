from fastapi import FastAPI, UploadFile, File
import shutil

from backend.services.resume_parser import (
    extract_text_from_pdf,
    extract_email,
    extract_phone,
    extract_skills
)

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "CareerGenieAI Backend Running"
    }


@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    file_path = f"backend/uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text_from_pdf(file_path)

    return {
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text)
    }