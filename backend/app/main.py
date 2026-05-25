from fastapi import FastAPI
from app.routers.resume_router import router as resume_router

app = FastAPI(
    title="AI Resume Match Assistant",
    version="1.0.0"
)

app.include_router(resume_router)


@app.get("/")
def health_check():
    return {
        "status": "running",
        "message": "AI Resume Match Assistant API"
    }