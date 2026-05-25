import re


COMMON_SKILLS = [
    "python",
    "sql",
    "fastapi",
    "machine learning",
    "deep learning",
    "docker",
    "mongodb",
    "aws",
    "pandas",
    "numpy",
    "scikit-learn",
    "api",
    "javascript",
    "react",
    "node.js",
    "tensorflow",
    "pytorch",
    "llm",
    "langchain"
]


def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in COMMON_SKILLS:
        if skill.lower() in text:
            found_skills.append(skill)

    return list(set(found_skills))


def calculate_skill_score(resume_skills, jd_skills):

    if len(jd_skills) == 0:
        return 0

    matched = list(
        set(resume_skills).intersection(set(jd_skills))
    )

    score = (len(matched) / len(jd_skills)) * 100

    return round(score, 2)


def calculate_experience_score(resume_text):

    experience_keywords = [
        "developed",
        "implemented",
        "designed",
        "architected",
        "deployed",
        "optimized",
        "engineered",
        "built"
    ]

    resume_text = resume_text.lower()

    score = 0

    for word in experience_keywords:
        if word in resume_text:
            score += 12

    return min(score, 100)


def ats_analysis(resume_text, job_description):

    resume_skills = extract_skills(resume_text)

    jd_skills = extract_skills(job_description)

    matched_skills = list(
        set(resume_skills).intersection(set(jd_skills))
    )

    missing_skills = list(
        set(jd_skills) - set(resume_skills)
    )

    skill_score = calculate_skill_score(
        resume_skills,
        jd_skills
    )

    experience_score = calculate_experience_score(
        resume_text
    )

    return {
        "resume_skills": resume_skills,
        "job_description_skills": jd_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_score": skill_score,
        "experience_score": experience_score
    }