from fastapi import APIRouter, UploadFile, File, Form

from app.services.pdf_service import extract_text_from_pdf

from app.services.embedding_service import semantic_similarity

from app.services.ats_service import ats_analysis

from app.services.llm_service import generate_resume_feedback

router = APIRouter()


@router.post("/analyze-resume/")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    resume_text = await extract_text_from_pdf(resume)

    semantic_score = semantic_similarity(
        resume_text,
        job_description
    )

    ats_result = ats_analysis(
        resume_text,
        job_description
    )

    skill_score = ats_result["skill_score"]

    experience_score = ats_result["experience_score"]

    final_score = (
        (0.4 * semantic_score)
        + (0.4 * skill_score)
        + (0.2 * experience_score)
    )

    llm_feedback = generate_resume_feedback(
    resume_text,
    ats_result["missing_skills"],
    final_score
)
    return {
        "resume_filename": resume.filename,

        "final_score": round(final_score, 2),

        "semantic_score": round(semantic_score, 2),

        "skill_score": skill_score,

        "experience_score": experience_score,

        "ats_analysis": ats_result,

        "llm_feedback": llm_feedback,

        "resume_preview": resume_text[:1000]
    }