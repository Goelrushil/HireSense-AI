# =========================================================
# File: app.py
# HireSense AI — FINAL PREMIUM ENTERPRISE VERSION
# =========================================================

import os
import tempfile
import traceback

import pandas as pd
import plotly.express as px
import streamlit as st

from sentence_transformers import (
    SentenceTransformer,
    util
)

from utils.file_extractor import (
    extract_text_from_pdf
)

from agents.jd_parser import (
    parse_job_description
)

from agents.resume_parser import (
    parse_resume
)

from agents.scoring_agent import (
    evaluate_candidate
)

from utils.skill_gap import (
    identify_skill_gaps
)

from reports.report_generator import (
    generate_report
)

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(

    page_title="HireSense AI",

    page_icon="H",

    layout="wide",

    initial_sidebar_state="collapsed"
)

# =========================================================
# SESSION STATE
# =========================================================

if "results" not in st.session_state:
    st.session_state.results = []

if "override_logs" not in st.session_state:
    st.session_state.override_logs = []

if "jd_data" not in st.session_state:
    st.session_state.jd_data = {}

# =========================================================
# PREMIUM DARK UI
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html,
body,
[class*="css"] {

    font-family: 'Inter', sans-serif;
}

.stApp {

    background:
        radial-gradient(
            circle at top left,
            #111827,
            #0f172a 45%,
            #020617 100%
        );

    color: #f8fafc;
}

.block-container {

    padding-top: 2rem;

    padding-bottom: 2rem;

    max-width: 1550px;
}

.section-card {

    background:
        rgba(15,23,42,0.82);

    backdrop-filter: blur(18px);

    border-radius: 28px;

    padding: 2rem;

    margin-bottom: 1.8rem;

    border:
        1px solid rgba(255,255,255,0.06);

    box-shadow:
        0 12px 40px rgba(0,0,0,0.45);
}

h1,
h2,
h3 {

    color: white;

    font-weight: 700;
}

textarea,
input {

    background:
        rgba(15,23,42,0.95) !important;

    color:
        white !important;

    border-radius:
        18px !important;

    border:
        1px solid rgba(255,255,255,0.08) !important;
}

.stSelectbox div[data-baseweb="select"] {

    background:
        rgba(15,23,42,0.95) !important;

    border-radius:
        16px !important;
}

.stButton > button {

    width: 100%;

    background:
        linear-gradient(
            135deg,
            #6366f1,
            #4f46e5
        );

    color: white;

    border: none;

    border-radius: 18px;

    padding: 0.95rem;

    font-weight: 700;

    font-size: 16px;

    transition: all 0.25s ease;
}

.stButton > button:hover {

    transform:
        translateY(-2px);

    box-shadow:
        0 10px 30px rgba(99,102,241,0.35);
}

[data-testid="metric-container"] {

    background:
        rgba(15,23,42,0.96);

    border-radius: 22px;

    padding: 1rem;

    border:
        1px solid rgba(255,255,255,0.08);

    box-shadow:
        0 8px 20px rgba(0,0,0,0.25);
}

.stDataFrame {

    border-radius: 20px;

    overflow: hidden;
}

hr {

    border:
        1px solid rgba(255,255,255,0.08);
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# MODEL
# =========================================================

@st.cache_resource
def load_model():

    return SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

model = load_model()

# =========================================================
# HEADER
# =========================================================

st.title("HireSense AI")

st.markdown(
    """
    Enterprise Recruitment Intelligence Platform
    """
)

st.warning(
    """
    AI-generated evaluations are intended to assist recruiters
    and should not be considered final hiring decisions.
    Human review is required before candidate selection.
    """
)

st.markdown("<br>", unsafe_allow_html=True)

# =========================================================
# JOB DESCRIPTION
# =========================================================

st.markdown(
    '<div class="section-card">',
    unsafe_allow_html=True
)

st.header("Job Description")

job_description = st.text_area(
    "Paste complete job description",
    height=220
)

st.markdown(
    "</div>",
    unsafe_allow_html=True
)

st.markdown("<br>", unsafe_allow_html=True)

# =========================================================
# FILE UPLOAD
# =========================================================

st.markdown(
    '<div class="section-card">',
    unsafe_allow_html=True
)

st.header("Resume Upload")

uploaded_files = st.file_uploader(

    "Upload Resume PDFs/DOCX",

    type=["pdf", "docx"],

    accept_multiple_files=True
)

st.markdown(
    "</div>",
    unsafe_allow_html=True
)

st.markdown("<br>", unsafe_allow_html=True)

# =========================================================
# PROCESS BUTTON
# =========================================================

process_clicked = st.button(
    "Evaluate Candidates"
)

# =========================================================
# PROCESSING
# =========================================================

if process_clicked:

    if not job_description:

        st.warning(
            "Please enter a Job Description."
        )

        st.stop()

    if not uploaded_files:

        st.warning(
            "Please upload resumes."
        )

        st.stop()

    jd_data = parse_job_description(
        job_description
    )

    st.session_state.jd_data = jd_data

    required_skills = jd_data.get(
        "required_skills",
        []
    )

    results = []

    progress = st.progress(0)

    with st.spinner("Processing resumes..."):

        for idx, uploaded_file in enumerate(uploaded_files):

            try:

                progress.progress(
                    (idx + 1) / len(uploaded_files)
                )

                file_extension = os.path.splitext(
                    uploaded_file.name
                )[1]

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=file_extension
                ) as tmp_file:

                    tmp_file.write(
                        uploaded_file.read()
                    )

                    temp_path = tmp_file.name

                # =====================================================
                # EXTRACT TEXT
                # =====================================================

                if uploaded_file.name.endswith(".pdf"):

                    resume_text = extract_text_from_pdf(
                        temp_path
                    )

                elif uploaded_file.name.endswith(".docx"):

                    from utils.file_extractor import (
                        extract_text_from_docx
                    )

                    resume_text = extract_text_from_docx(
                        temp_path
                    )

                else:

                    st.error(
                        "Unsupported file format."
                    )

                    continue

                resume_text = resume_text[:12000]

                if not resume_text.strip():

                    st.error(
                        f"Could not extract text from {uploaded_file.name}"
                    )

                    continue

                # =====================================================
                # PARSE RESUME
                # =====================================================

                candidate_data = parse_resume(
                    resume_text
                )

                candidate_name = candidate_data.get(
                    "Full Name"
                    )

                if not candidate_name:

                    candidate_name = os.path.splitext(
                        uploaded_file.name
                    )[0]

                candidate_name = str(
                    candidate_name
                ).strip()

                if candidate_name.lower() == "none":

                    candidate_name = os.path.splitext(
                        uploaded_file.name
                    )[0]

                raw_skills = candidate_data.get(
                    "Skills",
                    []
                )

                skills = []

                if isinstance(raw_skills, dict):

                    for value in raw_skills.values():

                        if isinstance(value, list):

                            for item in value:
                                skills.append(str(item))

                        else:
                            skills.append(str(value))

                elif isinstance(raw_skills, list):

                    for item in raw_skills:

                        if isinstance(item, list):

                            for sub_item in item:
                                skills.append(str(sub_item))

                        else:
                            skills.append(str(item))

                elif isinstance(raw_skills, str):

                    skills.append(raw_skills)

                # =====================================================
                # SEMANTIC MATCHING
                # =====================================================

                jd_text = f"""
                Job Description:
                {job_description}

                Required Skills:
                {' '.join(required_skills)}
                """

                candidate_text = f"""
                Skills:
                {' '.join(skills)}

                Experience:
                {candidate_data.get('Experience', '')}

                Projects:
                {candidate_data.get('Projects', '')}

                Education:
                {candidate_data.get('Education', '')}

                Certifications:
                {candidate_data.get('Certifications', '')}
                """

                jd_embedding = model.encode(
                    jd_text,
                    convert_to_tensor=True
                )

                candidate_embedding = model.encode(
                    candidate_text,
                    convert_to_tensor=True
                )

                semantic_similarity = float(

                    util.cos_sim(
                        jd_embedding,
                        candidate_embedding
                    )[0][0]
                )

                semantic_score = round(

                    max(
                        0,
                        min(
                            100,
                            (
                                (semantic_similarity + 1)
                                / 2
                            ) * 100
                        )
                    ),

                    2
                )

                # =====================================================
                # MATCH QUALITY
                # =====================================================

                if semantic_score >= 80:

                    match_quality = "Excellent Fit"

                elif semantic_score >= 65:

                    match_quality = "Strong Fit"

                elif semantic_score >= 50:

                    match_quality = "Moderate Fit"

                else:

                    match_quality = "Weak Fit"

                # =====================================================
                # AI EVALUATION
                # =====================================================

                ai_result = evaluate_candidate(
                    st.session_state.jd_data,
                    candidate_data
                )

                ai_score = ai_result.get(
                    "overall_score",
                    0
                )

                evaluation = ai_result.get(
                    "evaluation",
                    {}
                )

                strengths = ai_result.get(
                    "strengths",
                    []
                )

                weaknesses = ai_result.get(
                    "weaknesses",
                    []
                )

                recommendation = ai_result.get(
                    "final_recommendation",
                    "N/A"
                )

                matched_skills = ai_result.get(
                    "matched_skills",
                    []
                )

                # =====================================================
                # FALLBACK STRENGTHS
                # =====================================================

                if not strengths:

                    if semantic_score >= 75:

                        strengths.append(
                            "Strong alignment with job requirements."
                        )

                    if len(skills) >= 6:

                        strengths.append(
                            "Good technical skill diversity detected."
                        )

                    if candidate_data.get("Projects"):

                        strengths.append(
                            "Candidate has relevant project experience."
                        )

                # =====================================================
                # FALLBACK WEAKNESSES
                # =====================================================

                if not weaknesses:

                    if len(matched_skills) < 3:

                        weaknesses.append(
                            "Several required technical skills are missing."
                        )

                    if semantic_score < 60:

                        weaknesses.append(
                            "Moderate semantic alignment with the role."
                        )

                # =====================================================
                # FINAL SCORE
                # =====================================================

                final_score = round(

                    (
                        ai_score * 0.65
                        +
                        semantic_score * 0.35
                    ),

                    2
                )

                final_score = max(
                    0,
                    min(100, final_score)
                )

                # =====================================================
                # SKILL GAPS
                # =====================================================

                missing_skills = identify_skill_gaps(
                    required_skills,
                    skills
                )

                # =====================================================
                # REPORT
                # =====================================================

                os.makedirs(
                    "reports",
                    exist_ok=True
                )

                safe_name = "".join(
                    c if c.isalnum() else "_"
                    for c in candidate_name
                    )

                report_path = (
                    f"reports/{safe_name}_report.pdf"
                )

                try:

                    generate_report(

                        candidate_name,
                        semantic_score,
                        ai_score,
                        final_score,
                        evaluation,
                        ai_result.get(
                            "justifications",
                            {}
                        ),
                        strengths,
                        weaknesses,
                        recommendation,
                        missing_skills,
                        candidate_data,
                        report_path
                    )

                except Exception:

                    report_path = None

                # =====================================================
                # STORE RESULTS
                # =====================================================

                results.append({

                    "Candidate":
                        candidate_name,

                    "Semantic Match":
                        semantic_score,

                    "AI Score":
                        ai_score,

                    "Final Score":
                        final_score,

                    "Match Quality":
                        match_quality,

                    "Strengths":
                        strengths,

                    "Weaknesses":
                        weaknesses,

                    "Evaluation":
                        evaluation,

                    "Recommendation":
                        recommendation,

                    "Skill Gaps":
                        missing_skills,

                    "Matched Skills":
                        matched_skills,

                    "Skills":
                        skills,

                    "PDF":
                        report_path,

                    "Parsed Data":
                        candidate_data,

                    "Justifications":
                        ai_result.get(
                            "justifications",
                            {}
                        )
                })

            except Exception:

                st.error(
                    f"Failed processing {uploaded_file.name}"
                )

                st.code(
                    traceback.format_exc()
                )

    st.session_state.results = results

# =========================================================
# DISPLAY RESULTS
# =========================================================

if st.session_state.results:

    results_df = pd.DataFrame(
        st.session_state.results
    )

    if not results_df.empty:

        results_df = results_df.sort_values(
            by="Final Score",
            ascending=False
        )

        top_candidate = results_df.iloc[0]

        # =====================================================
        # RANKING TABLE
        # =====================================================

        st.markdown(
            '<div class="section-card">',
            unsafe_allow_html=True
        )

        st.header("Candidate Rankings")

        st.dataframe(

            results_df[
                [
                    "Candidate",
                    "Semantic Match",
                    "AI Score",
                    "Final Score"
                ]
            ],

            use_container_width=True,

            hide_index=True
        )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # =====================================================
        # ANALYTICS
        # =====================================================

        st.markdown(
            '<div class="section-card">',
            unsafe_allow_html=True
        )

        st.header("Candidate Analytics")

        fig = px.bar(

            results_df,

            x="Candidate",

            y="Final Score",

            text="Final Score",

            color="Final Score",

            color_continuous_scale="Blues"
        )

        fig.update_layout(

            plot_bgcolor="#0f172a",

            paper_bgcolor="#0f172a",

            font_color="white",

            margin=dict(
                l=20,
                r=20,
                t=40,
                b=20
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # =====================================================
        # TOP CANDIDATE
        # =====================================================

        st.markdown(
            '<div class="section-card">',
            unsafe_allow_html=True
        )

        st.markdown(f"""
        <div style='
        background: rgba(15,23,42,0.92);
        padding:30px;
        border-radius:28px;
        margin-bottom:25px;
        border:1px solid rgba(255,255,255,0.06);
        box-shadow:0 12px 35px rgba(0,0,0,0.4);
        '>

        <h1 style='
        color:white;
        margin:0;
        font-size:34px;
        font-weight:700;
        '>

        {top_candidate['Candidate']}

        </h1>

        <p style='
        color:#94a3b8;
        margin-top:10px;
        font-size:18px;
        '>

        Top Ranked Candidate

        </p>

        <p style='
        color:#6366f1;
        font-size:44px;
        font-weight:700;
        margin-top:18px;
        '>

        {top_candidate['Final Score']}%

        </p>

        </div>
        """, unsafe_allow_html=True)

        # =====================================================
        # METRICS
        # =====================================================

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Semantic Match",
                f"{top_candidate['Semantic Match']}%"
            )

        with col2:

            st.metric(
                "AI Score",
                f"{top_candidate['AI Score']}%"
            )

        with col3:

            st.metric(
                "Final Score",
                f"{top_candidate['Final Score']}%"
            )

        st.markdown("<br>", unsafe_allow_html=True)

        # =====================================================
        # AI CONFIDENCE
        # =====================================================

        st.subheader("AI Confidence")

        st.progress(
            top_candidate["Final Score"] / 100
        )

        st.write(
            f"Overall Hiring Confidence: {top_candidate['Final Score']}%"
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # =====================================================
        # STRUCTURED EXTRACTION
        # =====================================================

        st.subheader("Structured Resume Extraction")

        st.json(
            top_candidate["Parsed Data"]
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # =====================================================
        # EVALUATION TABLE
        # =====================================================

        st.subheader("Evaluation Breakdown")

        evaluation = top_candidate[
            "Evaluation"
        ]

        justifications = top_candidate[
            "Justifications"
        ]

        evaluation_df = pd.DataFrame({

            "Dimension": [

                "Skills Match",
                "Experience Relevance",
                "Education & Certifications",
                "Project Portfolio",
                "Communication Quality"
            ],

            "Score": [

                evaluation.get(
                    "skills_match",
                    0
                ),

                evaluation.get(
                    "experience_relevance",
                    0
                ),

                evaluation.get(
                    "education_certs",
                    0
                ),

                evaluation.get(
                    "project_portfolio",
                    0
                ),

                evaluation.get(
                    "communication_quality",
                    0
                )
            ],

            "Weight": [

                "30%",
                "25%",
                "15%",
                "20%",
                "10%"
            ],

            "Justification": [

                justifications.get(
                    "skills_match",
                    "N/A"
                ),

                justifications.get(
                    "experience_relevance",
                    "N/A"
                ),

                justifications.get(
                    "education_certs",
                    "N/A"
                ),

                justifications.get(
                    "project_portfolio",
                    "N/A"
                ),

                justifications.get(
                    "communication_quality",
                    "N/A"
                )
            ]
        })

        st.dataframe(

            evaluation_df,

            use_container_width=True,

            hide_index=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # =====================================================
        # SKILLS ANALYSIS
        # =====================================================

        st.subheader("Skills Alignment Analysis")

        col1, col2 = st.columns(2)

        with col1:

            st.success("Matched Skills")

            if top_candidate["Matched Skills"]:

                for skill in top_candidate[
                    "Matched Skills"
                ]:

                    st.write(f"• {skill}")

            else:

                st.write(
                    "No matched skills found."
                )

        with col2:

            st.error("Missing Skills")

            if top_candidate["Skill Gaps"]:

                for skill in top_candidate[
                    "Skill Gaps"
                ]:

                    st.write(f"• {skill}")

            else:

                st.write(
                    "No major skill gaps."
                )

        # =====================================================
        # SKILL MATCH %
        # =====================================================

        skill_match_percent = 0

        required_skills = st.session_state.jd_data.get(
            "required_skills",
            []
        )

        if len(required_skills) > 0:

            skill_match_percent = round(

                (
                    len(
                        top_candidate[
                            "Matched Skills"
                        ]
                    )
                    /
                    len(required_skills)
                ) * 100,

                2
            )

        st.progress(
            skill_match_percent / 100
        )

        st.write(
            f"Skill Match Percentage: {skill_match_percent}%"
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # =====================================================
        # STRENGTHS
        # =====================================================

        st.subheader("Candidate Strengths")

        if top_candidate["Strengths"]:

            for item in top_candidate[
                "Strengths"
            ]:

                st.success(item)

        else:

            st.info(
                "No major strengths identified."
            )

        st.markdown("<br>", unsafe_allow_html=True)

        # =====================================================
        # WEAKNESSES
        # =====================================================

        st.subheader("Candidate Weaknesses")

        if top_candidate["Weaknesses"]:

            for item in top_candidate[
                "Weaknesses"
            ]:

                st.warning(item)

        else:

            st.info(
                "No major weaknesses identified."
            )

        st.markdown("<br>", unsafe_allow_html=True)

        # =====================================================
        # EXPLAINABLE AI
        # =====================================================

        st.subheader("Explainable AI Insights")

        explanation_points = []

        if top_candidate["Semantic Match"] >= 80:

            explanation_points.append(
                "Candidate demonstrates extremely strong alignment with the job description."
            )

        elif top_candidate["Semantic Match"] >= 65:

            explanation_points.append(
                "Candidate demonstrates strong alignment with the role requirements."
            )

        else:

            explanation_points.append(
                "Candidate demonstrates moderate alignment with the role."
            )

        explanation_points.append(

            f"Matched {len(top_candidate['Matched Skills'])} required skills from the job description."
        )

        if len(top_candidate["Skill Gaps"]) > 0:

            explanation_points.append(

                f"{len(top_candidate['Skill Gaps'])} missing skills impacted the final ranking."
            )

        if top_candidate["Final Score"] >= 85:

            explanation_points.append(
                "Projects, skills, and education contributed positively to ranking."
            )

        for point in explanation_points:

            st.info(point)

        st.markdown("<br>", unsafe_allow_html=True)

        # =====================================================
        # FINAL RECOMMENDATION
        # =====================================================

        st.subheader("Final Recommendation")

        recommendation = top_candidate[
            "Recommendation"
        ]

        decision_color = "#ef4444"

        if recommendation == "Strong Hire":

            decision_color = "#6366f1"

        elif recommendation == "Hire":

            decision_color = "#3b82f6"

        elif recommendation == "Hold":

            decision_color = "#f59e0b"

        st.markdown(f"""
        <div style='
        background:{decision_color};
        padding:18px;
        border-radius:18px;
        text-align:center;
        font-size:22px;
        font-weight:700;
        color:white;
        margin-top:15px;
        '>

        {recommendation}

        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # =====================================================
        # DOWNLOAD REPORT
        # =====================================================

        if top_candidate["PDF"]:

            with open(
                top_candidate["PDF"],
                "rb"
            ) as pdf_file:

                st.download_button(

                    label="Download Candidate Report",

                    data=pdf_file,

                    file_name=f"{top_candidate['Candidate']}_report.pdf",

                    mime="application/pdf"
                )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )

# =========================================================
# HR OVERRIDE
# =========================================================

st.markdown("<br>", unsafe_allow_html=True)

st.markdown(
    '<div class="section-card">',
    unsafe_allow_html=True
)

st.header("HR Override Controls")

candidate_options = []

if "results_df" in locals():

    candidate_options = results_df[
        "Candidate"
    ].tolist()

selected_candidate = st.selectbox(
    "Select Candidate",
    candidate_options
)

recruiter_decision = st.selectbox(

    "Recruiter Decision",

    [
        "Strong Hire",
        "Hire",
        "Hold",
        "Reject"
    ]
)

recruiter_notes = st.text_area(
    "Recruiter Notes"
)

if st.button(
    "Apply HR Decision"
):

    override_entry = {

        "Candidate":
            selected_candidate,

        "Decision":
            recruiter_decision,

        "Notes":
            recruiter_notes
    }

    st.session_state.override_logs.append(
        override_entry
    )

    st.success(
        f"{recruiter_decision} applied successfully."
    )

st.markdown("<br>", unsafe_allow_html=True)

st.subheader("Recruiter Override History")

if st.session_state.override_logs:

    override_df = pd.DataFrame(
        st.session_state.override_logs
    )

    st.dataframe(

        override_df,

        use_container_width=True,

        hide_index=True
    )

else:

    st.info(
        "No override actions logged yet."
    )

st.markdown(
    "</div>",
    unsafe_allow_html=True
)