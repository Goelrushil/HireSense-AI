def identify_skill_gaps(
    required_skills,
    candidate_skills
):
    """
    Identify missing skills
    between JD and candidate profile.
    """

    required_skills = [
        skill.lower().strip()
        for skill in required_skills
    ]

    candidate_skills = [
        skill.lower().strip()
        for skill in candidate_skills
    ]

    missing_skills = []

    for skill in required_skills:

        if skill not in candidate_skills:

            missing_skills.append(skill)

    return missing_skills