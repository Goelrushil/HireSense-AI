import json

from utils.gemini_service import generate_response


def parse_resume(resume_text: str):
    """
    Extract structured candidate information
    from resume text.
    """

    prompt = f"""
    Read the resume carefully and extract:

    - Full Name
    - Skills
    - Education
    - Projects
    - Work Experience
    - Certifications

    Return ONLY valid JSON.

    Resume:
    {resume_text}
    """

    response = generate_response(prompt)
    if "quota_error" in response:

        return {

            "Full Name": "API Limit Reached",

            "Skills": [],

            "Education": [],

            "Projects": [],

            "Work Experience": [],

            "Certifications": []
        }

    try:
        cleaned_response = response.strip()

        # Remove markdown formatting if present
        if cleaned_response.startswith("```json"):
            cleaned_response = cleaned_response.replace("```json", "")
            cleaned_response = cleaned_response.replace("```", "")

        parsed_data = json.loads(cleaned_response)

        return parsed_data

    except Exception as error:
        return {
            "error": f"Could not parse resume: {error}",
            "raw_response": response
        }