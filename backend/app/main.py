from fastapi import FastAPI, UploadFile, File

app = FastAPI()

@app.get("/")
def home():
    return{"message:" "Resume Optimizer API is running!"}

@app.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...)):
    return{
        "filename": file.filename,
        "message": "Resume uploaded"
    }



