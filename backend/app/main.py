from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{"message:" "Resume Optimizer API is running!"}

