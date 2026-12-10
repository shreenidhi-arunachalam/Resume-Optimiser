
from fastapi import FastAPI, UploadFile, File, Form 
from fastapi.middleware.cors import CORSMiddleware 
import shutil
import os 
import tempfile
from fastapi import HTTPException
import os
import tempfile

from fastapi.responses import FileResponse
from starlette.background import BackgroundTask

from app.services.resumeRewriter import create_tailored_resume
from app.services.pdfManager import extract_text_from_pdf
from app.services.docManager import extract_text_from_docx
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


@app.get("/") 
def home(): 
    return {
        "message": "Resume Optimizer API is running!"
    }


@app.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...)):
    # ... means file is required
    
    temp_file = f"temp_{file.filename}"

   
    with open(temp_file, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    if file.filename.endswith(".pdf"):
        text = extract_text_from_pdf(temp_file)
    elif file.filename.endswith(".docx"):
        text = extract_text_from_docx(temp_file)
    else:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    resume = parse_resume_text(text)
  
    return resume

  
@app.post("/resume/analyze")

async def analyze_uploaded_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...) 
):

    if not job_description.strip():
            raise HTTPException(status_code=400, detail="Job description is empty.")
    
  
    temp_file = f"temp_{file.filename}"

  
    with open(temp_file, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

   
    if file.filename.endswith(".pdf"):
        resume_text = extract_text_from_pdf(temp_file)
    elif file.filename.endswith(".docx"):
        resume_text = extract_text_from_docx(temp_file)
    else:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    resume = parse_resume_text(resume_text)


    job = parse_job_description(job_description)
    
    
    result = analyze_resume(resume, job)

    return result


@app.post("/resume/rewrite")
async def rewrite_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description is empty."
        )

    filename = file.filename or ""
    extension = os.path.splitext(filename)[1].lower()

    if extension not in [".pdf", ".docx"]:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type."
        )

    # Temporarily save the uploaded resume
    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=extension
    ) as temp_file:

        shutil.copyfileobj(file.file, temp_file)
        input_path = temp_file.name

    output_path = None

    try:

        # Extract text from the uploaded resume
        if extension == ".pdf":
            resume_text = extract_text_from_pdf(input_path)

        else:
            resume_text = extract_text_from_docx(input_path)

        # Parse resume and job description
        resume = parse_resume_text(resume_text)
        job = parse_job_description(job_description)

        # Create the downloadable Word document
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".docx"
        ) as output_file:

            output_path = output_file.name

        create_tailored_resume(
            resume,
            job,
            output_path
        )

    finally:
        os.remove(input_path)

    return FileResponse(
        path=output_path,
        filename="tailored_resume.docx",
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        background=BackgroundTask(os.remove, output_path)
    )
