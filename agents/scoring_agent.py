# =========================================================
# HireSense AI — FINAL ENTERPRISE SCORING ENGINE
# =========================================================

import re

# =========================================================
# HELPERS
# =========================================================

def safe_text(value):

    if isinstance(value, list):

        return " ".join(
            [str(v) for v in value]
        )

    return str(value)

# =========================================================
# MAIN SCORING FUNCTION
# =========================================================

def evaluate_candidate(
    jd_data,
    candidate_data
):

    required_skills = jd_data.get(
        "required_skills",
        []
    )

    # =====================================================
    # EXTRACT DATA
    # =====================================================

    skills = safe_text(
        candidate_data.get(
            "Skills",
            []
        )
    ).lower()

    experience = safe_text(
        candidate_data.get(
            "Experience",
            ""
        )
    ).lower()

    education = safe_text(
        candidate_data.get(
            "Education",
            ""
        )
    ).lower()

    projects = safe_text(
        candidate_data.get(
            "Projects",
            ""
        )
    ).lower()

    certifications = safe_text(
        candidate_data.get(
            "Certifications",
            ""
        )
    ).lower()

    raw_resume = safe_text(
        candidate_data
    )

    # =====================================================
    # SKILL NORMALIZATION
    # =====================================================

    normalized_skills = re.sub(
        r'[^a-zA-Z0-9 ]',
        ' ',
        skills
    )

    normalized_skills = normalized_skills.lower()

    # =====================================================
    # 1. SKILLS MATCH — 30%
    # =====================================================

    matched_skills = []

    for skill in required_skills:

        normalized_skill = (
            skill.lower().strip()
        )

        if normalized_skill in normalized_skills:

            matched_skills.append(skill)

    if required_skills:

        match_percent = (
            len(matched_skills)
            /
            len(required_skills)
        ) * 100

    else:

        match_percent = 0

    if match_percent < 20:

        skills_score = 3

    elif match_percent < 50:

        skills_score = 6

    elif match_percent < 75:

        skills_score = 8

    else:

        skills_score = 10

    skills_justification = (

        f"Matched {len(matched_skills)} "
        f"out of {len(required_skills)} "
        f"required skills."
    )

    # =====================================================
    # 2. EXPERIENCE RELEVANCE — 25%
    # =====================================================

    experience_keywords = [

        "intern",
        "engineer",
        "developer",
        "ai",
        "ml",
        "data",
        "python",
        "backend",
        "frontend",
        "machine learning"
    ]

    experience_hits = 0

    for keyword in experience_keywords:

        if keyword in experience:

            experience_hits += 1

    if experience_hits <= 1:

        experience_score = 3

    elif experience_hits <= 3:

        experience_score = 6

    else:

        experience_score = 9

    experience_justification = (

        "Experience demonstrates "
        "relevance to technical roles."
    )

    # =====================================================
    # 3. EDUCATION & CERTIFICATIONS — 15%
    # =====================================================

    education_hits = 0

    education_keywords = [

        "b.tech",
        "computer",
        "ai",
        "machine learning",
        "data science",
        "certification",
        "tensorflow",
        "aws",
        "python"
    ]

    combined_education = (
        education + " " + certifications
    )

    for keyword in education_keywords:

        if keyword in combined_education:

            education_hits += 1

    if education_hits <= 1:

        education_score = 4

    elif education_hits <= 4:

        education_score = 7

    else:

        education_score = 9

    education_justification = (

        "Relevant academic background "
        "and certifications detected."
    )

    # =====================================================
    # 4. PROJECT PORTFOLIO — 20%
    # =====================================================

    project_keywords = [

        "ai",
        "ml",
        "nlp",
        "chatbot",
        "tensorflow",
        "flask",
        "streamlit",
        "web",
        "deep learning",
        "llm"
    ]

    project_hits = 0

    for keyword in project_keywords:

        if keyword in projects:

            project_hits += 1

    if project_hits <= 1:

        project_score = 3

    elif project_hits <= 4:

        project_score = 7

    else:

        project_score = 9

    project_justification = (

        "Projects demonstrate practical "
        "technical implementation skills."
    )

    # =====================================================
    # 5. COMMUNICATION QUALITY — 10%
    # =====================================================

    word_count = len(
        raw_resume.split()
    )

    if word_count < 150:

        communication_score = 4

    elif word_count < 400:

        communication_score = 7

    else:

        communication_score = 9

    communication_justification = (

        "Resume structure and communication "
        "quality are strong."
    )

    # =====================================================
    # FINAL WEIGHTED SCORE
    # =====================================================

    final_score = round(

        (
            skills_score * 0.30
            +
            experience_score * 0.25
            +
            education_score * 0.15
            +
            project_score * 0.20
            +
            communication_score * 0.10
        ) * 10,

        2
    )

    final_score = max(
        0,
        min(100, final_score)
    )

    # =====================================================
    # FINAL RECOMMENDATION
    # =====================================================

    if final_score >= 80:

        recommendation = "Strong Hire"

    elif final_score >= 65:

        recommendation = "Hire"

    elif final_score >= 50:

        recommendation = "Hold"

    else:

        recommendation = "Reject"

    # =====================================================
    # STRENGTHS
    # =====================================================

    strengths = []

    if len(matched_skills) >= 5:

        strengths.append(
            "Strong technical alignment with job requirements."
        )

    if project_score >= 7:

        strengths.append(
            "Projects demonstrate practical implementation skills."
        )

    if education_score >= 7:

        strengths.append(
            "Relevant academic background and certifications identified."
        )

    if communication_score >= 7:

        strengths.append(
            "Resume structure and communication quality are strong."
        )

    # =====================================================
    # WEAKNESSES
    # =====================================================

    weaknesses = []

    if experience_score <= 4:

        weaknesses.append(
            "Limited relevant industry experience."
        )

    if len(matched_skills) < 3:

        weaknesses.append(
            "Several required technical skills are missing."
        )

    if project_score <= 4:

        weaknesses.append(
            "Project portfolio lacks strong technical depth."
        )

    if communication_score <= 4:

        weaknesses.append(
            "Resume content could be more detailed and structured."
        )

    # =====================================================
    # RETURN
    # =====================================================

    return {

        "overall_score":
            final_score,

        "evaluation": {

            "skills_match":
                skills_score,

            "experience_relevance":
                experience_score,

            "education_certs":
                education_score,

            "project_portfolio":
                project_score,

            "communication_quality":
                communication_score
        },

        "justifications": {

            "skills_match":
                skills_justification,

            "experience_relevance":
                experience_justification,

            "education_certs":
                education_justification,

            "project_portfolio":
                project_justification,

            "communication_quality":
                communication_justification
        },

        "strengths":
            strengths,

        "weaknesses":
            weaknesses,

        "final_recommendation":
            recommendation,

        "matched_skills":
            matched_skills
    }