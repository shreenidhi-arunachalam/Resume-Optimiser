from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import shutil

from app.services.pdfManager import extract_text_from_pdf
from app.parsers.resumeParser import parse_resume_text
from app.parsers.jobParser import parse_job_description
from app.services.analysisEngine import analyze_resume

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/") # health check to see if it is running
def home():
    return {
        "message": "Resume Optimizer API is running!"
    }


@app.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...)):
    
    # saves uploaded PDF
    temp_file = f"temp_{file.filename}"

    with open(temp_file, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

     # reads pdf into plain text
    text = extract_text_from_pdf(temp_file)
     
    # parses text into Resume object
    resume = parse_resume_text(text)

   # returns as JSON
    return resume

@app.post("/resume/analyze")
async def analyze_uploaded_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    # Save uploaded resume temporarily
    temp_file = f"temp_{file.filename}"

    with open(temp_file, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract resume text
    resume_text = extract_text_from_pdf(temp_file)

    # Parse resume
    resume = parse_resume_text(resume_text)

    # Parse job description
    job = parse_job_description(job_description)

    # Analyse resume against job
    result = analyze_resume(resume, job)

    return result

# Uvicorn = web server
# uvicorn app.main:app --reload
#
# User uploads a PDF
# ↓
# FastAPI receives the UploadFile
# ↓
# Save PDF temporarily
# ↓
# pdfService extracts the text
# ↓
# resumeParser converts the text into a Resume object
# ↓
# FastAPI converts the Resume object into JSON
# ↓
# JSON is returned to the frontend