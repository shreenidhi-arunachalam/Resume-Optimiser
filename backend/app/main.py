from fastapi import FastAPI, UploadFile, File

app = FastAPI()

@app.get("/") # returns message to check if API is running
def home():
    return{"message:" "Resume Optimizer API is running!"}

@app.post("/resume/upload")
# recieves resume file from user
# POST used to send data to create/update resource
async def upload_resume(file: UploadFile = File(...)):
    return{
        "filename": file.filename,
        "message": "Resume uploaded"
    }

#Uvicorn = web server
# uvicorn app.main:app --reload -> opens port 8000 on computer, waits for HTTP requests
# imports app = FASTAPI
# When it recieves GET, it asks API which it should run, since it finds app.get endpoint it runs home function
# get returns python dictionary with message 
# Uvicorn converts this into HTTP request, sends to browser



