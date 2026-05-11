import os

import google.generativeai as genai

from dotenv import load_dotenv


load_dotenv()


GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY"
)


genai.configure(
    api_key=GEMINI_API_KEY
)


model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def generate_response(prompt):

    try:

        response = model.generate_content(
            prompt
        )

        return response.text

    except Exception as error:

        error_message = str(error)

        if "429" in error_message:

            return """
            {
                "quota_error": true,
                "message": "Gemini API quota exceeded. Please wait before retrying."
            }
            """

        return f"""
        {{
            "error": "{error_message}"
        }}
        """