from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
import uuid

from fraud_analyzer import analyze_document
from report_generator import generate_report

app = FastAPI(title="ID Fraud Detection API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def root():
    return {"message": "ID Fraud Detection API is running"}


@app.post("/fraud-check")
async def fraud_check(file: UploadFile = File(...)):

    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, detail="Only JPEG or PNG images allowed")

    file_extension = file.filename.split(".")[-1]
    unique_filename = f"{uuid.uuid4()}.{file_extension}"

    file_path = os.path.join(UPLOAD_DIR, unique_filename)

    try:

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        analysis_result = analyze_document(file_path)

        if "error" in analysis_result:
            raise HTTPException(status_code=400, detail="Invalid image file")

        report = generate_report(analysis_result)

        return {
            "message": "Fraud analysis completed",
            "report": report
        }

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)