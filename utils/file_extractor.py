import pdfplumber
from docx import Document


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text from PDF resume.
    """

    extracted_text = ""

    try:
        with pdfplumber.open(file_path) as pdf:

            for page in pdf.pages:
                text = page.extract_text()

                if text:
                    extracted_text += text + "\n"

        return extracted_text

    except Exception as error:
        return f"Error reading PDF: {error}"


def extract_text_from_docx(file_path: str) -> str:
    """
    Extract text from DOCX resume.
    """

    extracted_text = ""

    try:
        document = Document(file_path)

        for paragraph in document.paragraphs:
            extracted_text += paragraph.text + "\n"

        return extracted_text

    except Exception as error:
        return f"Error reading DOCX: {error}"