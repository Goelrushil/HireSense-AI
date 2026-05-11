import json

from utils.gemini_service import generate_response


def parse_job_description(job_description: str):
    """
    Extract important hiring details
    from a job description.
    """

    prompt = f"""
    Read the following job description carefully and extract:

    - Job title
    - Required skills
    - Preferred skills
    - Experience required
    - Education requirements
    - Main responsibilities

    Return ONLY valid JSON.

    Job Description:
    {job_description}
    """

    response = generate_response(prompt)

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
            "error": f"Could not parse job description: {error}",
            "raw_response": response
        }