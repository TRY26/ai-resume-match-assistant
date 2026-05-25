from pydantic import BaseModel


class ResumeResponse(BaseModel):
    resume_filename: str
    match_score: float
    ats_analysis: dict
    resume_preview: str