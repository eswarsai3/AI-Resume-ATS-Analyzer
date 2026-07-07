import os
import json

from dotenv import load_dotenv
from google import genai
from prompts import ATS_PROMPT

# Load .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

MODEL = "gemini-2.5-flash"

client = genai.Client(api_key=API_KEY)


def analyze_resume(resume_text, job_description):

    prompt = f"""
{ATS_PROMPT}

Resume:
{resume_text}

Job Description:
{job_description}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    text = response.text.strip()

    # Remove markdown if Gemini returns it
    if text.startswith("```"):
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

    print("===== GEMINI RESPONSE =====")
    print(text)
    print("===========================")

    try:
        return json.loads(text)

    except json.JSONDecodeError:
        return {
            "ats_score": 0,
            "summary": "Gemini did not return valid JSON.",
            "matching_skills": [],
            "missing_skills": [],
            "suggestions": [text],
            "recommendation": "Needs Improvement"
        }