# resume_generator_api.py
import os
from dotenv import load_dotenv
from google import genai  # new Gemini client

load_dotenv()

# Load API key from .env
GENAI_API_KEY = os.getenv("GENAI_API_KEY")

# Initialize the client
client = genai.Client(api_key=GENAI_API_KEY)

def generate_tailored_resume_api(master_resume: str, job_description: str) -> str:
    """
    Generate a tailored resume using Gemini API (genai client).
    """
    prompt = f"""
You are a resume assistant.
Use the following MASTER RESUME and JOB DESCRIPTION to create a tailored resume
that highlights relevant skills, experiences, and projects.
Keep it professional, concise, and ATS-friendly.

MASTER RESUME:
{master_resume}

JOB DESCRIPTION:
{job_description}

TAILORED RESUME:
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",  # or another Gemini model you have access to
            contents=prompt,
        )
        # response.text contains the generated text
        return response.text

    except Exception as e:
        return f"Error generating resume: {e}"
