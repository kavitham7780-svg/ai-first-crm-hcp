from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "AI-First CRM HCP Backend is running"}