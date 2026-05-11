from agents.jd_parser import parse_job_description
from agents.resume_parser import parse_resume
from agents.scoring_agent import evaluate_candidate

from embeddings.matcher import calculate_similarity
from utils.skill_gap import (
    identify_skill_gaps
)

from utils.file_extractor import (
    extract_text_from_pdf,
    extract_text_from_docx
)


def process_candidate(
    job_description,
    resume_path
):
    """
    Complete hiring workflow for one candidate.
    """

    # Parse job description
    parsed_jd = parse_job_description(
        job_description
    )

    # Extract resume text
    if resume_path.endswith(".pdf"):
        resume_text = extract_text_from_pdf(
            resume_path
        )

    elif resume_path.endswith(".docx"):
        resume_text = extract_text_from_docx(
            resume_path
        )

    else:
        return {
            "error": "Unsupported file type"
        }

    # Parse resume
    parsed_resume = parse_resume(
        resume_text
    )
        # Skill gap analysis
    required_skills = parsed_jd.get(
        "required_skills",
        []
    )

    candidate_skills = parsed_resume.get(
        "Skills",
        []
    )

    missing_skills = identify_skill_gaps(
        required_skills,
        candidate_skills
    )

    # Semantic similarity score
    semantic_score = calculate_similarity(
        job_description,
        resume_text
    )

    # AI evaluation
    evaluation = evaluate_candidate(
        parsed_jd,
        parsed_resume
    )
    return {

    "semantic_match_score": semantic_score,

    "candidate_profile": parsed_resume,

    "evaluation": evaluation,

    "missing_skills": missing_skills
}
