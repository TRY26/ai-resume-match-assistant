import os
from google import genai
from dotenv import load_dotenv

# Load environment variables for local development
load_dotenv()


def generate_resume_feedback(
    resume_text,
    missing_skills,
    match_score
):

    prompt = f"""
    You are an AI career assistant.

    Analyze this resume and provide:

    1. Resume strengths
    2. Missing skills
    3. Suggestions for improvement
    4. Recommended AI/backend projects
    5. Interview preparation advice

    Resume:
    {resume_text}

    Missing Skills:
    {missing_skills}

    Match Score:
    {match_score}
    """

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "Error: GEMINI_API_KEY environment variable is not set. Please configure it in your environment or a .env file."

    # List of models to try in case of high demand / quota limit errors
    models_to_try = ["gemini-3.5-flash", "gemini-2.5-flash", "gemini-1.5-flash"]
    
    last_error = None
    for model_name in models_to_try:
        try:
            # Initialize the GenAI Client with the api_key
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model=model_name,
                contents=prompt
            )
            return response.text
        except Exception as e:
            last_error = str(e)
            # Continue trying the next model
            continue
            
    return f"Error calling Gemini API: {last_error}"