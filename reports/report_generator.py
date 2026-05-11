# =========================================================
# File: reports/report_generator.py
# HireSense AI — FINAL ENTERPRISE REPORT GENERATOR
# =========================================================

from reportlab.platypus import (

    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib import colors

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.lib.pagesizes import letter

from reportlab.platypus.flowables import (
    HRFlowable
)

from reportlab.lib.enums import (
    TA_CENTER
)

from reportlab.lib.styles import (
    ParagraphStyle
)

from datetime import datetime

# =========================================================
# REPORT FUNCTION
# =========================================================

def generate_report(

    candidate_name,
    semantic_score,
    ai_score,
    final_score,
    evaluation,
    justifications,
    strengths,
    weaknesses,
    recommendation,
    skill_gaps,
    parsed_data,
    report_path
):

    # =====================================================
    # DOCUMENT
    # =====================================================

    doc = SimpleDocTemplate(

        report_path,

        pagesize=letter,

        rightMargin=35,
        leftMargin=35,
        topMargin=35,
        bottomMargin=30
    )

    styles = getSampleStyleSheet()

    elements = []

    # =====================================================
    # CUSTOM STYLES
    # =====================================================

    title_style = ParagraphStyle(

        "TitleStyle",

        parent=styles["Title"],

        fontSize=24,

        leading=30,

        alignment=TA_CENTER,

        textColor=colors.HexColor("#4f46e5")
    )

    heading_style = ParagraphStyle(

        "HeadingStyle",

        parent=styles["Heading2"],

        fontSize=16,

        leading=20,

        textColor=colors.HexColor("#0F172A"),

        spaceAfter=12
    )

    body_style = ParagraphStyle(

        "BodyStyle",

        parent=styles["BodyText"],

        fontSize=10,

        leading=16,

        textColor=colors.black
    )

    # =====================================================
    # SAFE DATA
    # =====================================================

    strengths = list(strengths)
    weaknesses = list(weaknesses)
    skill_gaps = list(skill_gaps)

    skills_data = parsed_data.get(
        "Skills",
        []
    )

    if not isinstance(skills_data, list):

        skills_data = [str(skills_data)]

    # =====================================================
    # TITLE
    # =====================================================

    title = Paragraph(

        """
        <b>HireSense AI</b><br/>
        Candidate Evaluation Report
        """,

        title_style
    )

    elements.append(title)

    elements.append(
        Spacer(1, 20)
    )

    # =====================================================
    # SUMMARY TABLE
    # =====================================================

    summary_table = Table([

        ["Candidate Name", str(candidate_name)],

        ["Final Recommendation", str(recommendation)],

        ["Final Score", f"{final_score}%"],

        ["Semantic Match", f"{semantic_score}%"],

        ["AI Score", f"{ai_score}%"],

        ["Generated On", datetime.now().strftime("%d %B %Y")]
    ],

    colWidths=[160, 310]
    )

    summary_table.setStyle(

        TableStyle([

            ("BACKGROUND", (0,0), (-1,-1), colors.HexColor("#EEF2FF")),

            ("TEXTCOLOR", (0,0), (-1,-1), colors.black),

            ("FONTNAME", (0,0), (0,-1), "Helvetica-Bold"),

            ("GRID", (0,0), (-1,-1), 1, colors.HexColor("#C7D2FE")),

            ("BOTTOMPADDING", (0,0), (-1,-1), 10),

            ("TOPPADDING", (0,0), (-1,-1), 10),

            ("VALIGN", (0,0), (-1,-1), "TOP")
        ])
    )

    elements.append(summary_table)

    elements.append(
        Spacer(1, 20)
    )

    # =====================================================
    # EXECUTIVE SUMMARY
    # =====================================================

    elements.append(
        Paragraph(
            "Executive Summary",
            heading_style
        )
    )

    summary_text = f"""

    Candidate <b>{candidate_name}</b> was evaluated
    using AI-powered semantic analysis,
    rubric-based scoring, and skill alignment
    techniques.

    The candidate achieved an overall score
    of <b>{final_score}%</b> and demonstrated
    a semantic similarity score of
    <b>{semantic_score}%</b> against the
    provided job description.

    Final AI recommendation:
    <b>{recommendation}</b>.
    """

    elements.append(
        Paragraph(
            summary_text,
            body_style
        )
    )

    elements.append(
        Spacer(1, 18)
    )

    elements.append(
        HRFlowable(
            width="100%",
            color=colors.HexColor("#CBD5E1")
        )
    )

    elements.append(
        Spacer(1, 18)
    )

    # =====================================================
    # PROFILE SECTION
    # =====================================================

    elements.append(
        Paragraph(
            "Candidate Profile",
            heading_style
        )
    )

    candidate_table = Table([

        ["Field", "Extracted Information"],

        [
            "Skills",

            Paragraph(
                ", ".join(
                    [str(x) for x in skills_data[:25]]
                ),
                body_style
            )
        ],

        [

            "Education",

            Paragraph(
                str(
                    parsed_data.get(
                        "Education",
                        "N/A"
                    )
                ),
                body_style
            )
        ],

        [

            "Projects",

            Paragraph(
                str(
                    parsed_data.get(
                        "Projects",
                        "N/A"
                    )
                ),
                body_style
            )
        ],

        [

            "Certifications",

            Paragraph(
                str(
                    parsed_data.get(
                        "Certifications",
                        "N/A"
                    )
                ),
                body_style
            )
        ],

        [

            "Experience",

            Paragraph(
                str(
                    parsed_data.get(
                        "Experience",
                        "N/A"
                    )
                ),
                body_style
            )
        ]
    ],

    colWidths=[130, 350]
    )

    candidate_table.setStyle(

        TableStyle([

            ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#4f46e5")),

            ("TEXTCOLOR", (0,0), (-1,0), colors.white),

            ("GRID", (0,0), (-1,-1), 1, colors.grey),

            ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),

            ("BOTTOMPADDING", (0,0), (-1,-1), 10),

            ("TOPPADDING", (0,0), (-1,-1), 10),

            ("VALIGN", (0,0), (-1,-1), "TOP")
        ])
    )

    elements.append(candidate_table)

    elements.append(
        Spacer(1, 20)
    )

    # =====================================================
    # RUBRIC TABLE
    # =====================================================

    elements.append(
        Paragraph(
            "Evaluation Breakdown",
            heading_style
        )
    )

    rubric_table = Table([

        [
            "Dimension",
            "Score",
            "Weight",
            "AI Justification"
        ],

        [

            "Skills Match",

            evaluation.get(
                "skills_match",
                0
            ),

            "30%",

            Paragraph(
                str(
                    justifications.get(
                        "skills_match",
                        "N/A"
                    )
                ),
                body_style
            )
        ],

        [

            "Experience Relevance",

            evaluation.get(
                "experience_relevance",
                0
            ),

            "25%",

            Paragraph(
                str(
                    justifications.get(
                        "experience_relevance",
                        "N/A"
                    )
                ),
                body_style
            )
        ],

        [

            "Education & Certifications",

            evaluation.get(
                "education_certs",
                0
            ),

            "15%",

            Paragraph(
                str(
                    justifications.get(
                        "education_certs",
                        "N/A"
                    )
                ),
                body_style
            )
        ],

        [

            "Project Portfolio",

            evaluation.get(
                "project_portfolio",
                0
            ),

            "20%",

            Paragraph(
                str(
                    justifications.get(
                        "project_portfolio",
                        "N/A"
                    )
                ),
                body_style
            )
        ],

        [

            "Communication Quality",

            evaluation.get(
                "communication_quality",
                0
            ),

            "10%",

            Paragraph(
                str(
                    justifications.get(
                        "communication_quality",
                        "N/A"
                    )
                ),
                body_style
            )
        ]
    ],

    colWidths=[110, 45, 45, 280]
    )

    rubric_table.setStyle(

        TableStyle([

            ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#6366f1")),

            ("TEXTCOLOR", (0,0), (-1,0), colors.white),

            ("GRID", (0,0), (-1,-1), 1, colors.grey),

            ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),

            ("BOTTOMPADDING", (0,0), (-1,-1), 8),

            ("TOPPADDING", (0,0), (-1,-1), 8),

            ("VALIGN", (0,0), (-1,-1), "TOP")
        ])
    )

    elements.append(rubric_table)

    elements.append(
        Spacer(1, 20)
    )

    # =====================================================
    # STRENGTHS
    # =====================================================

    elements.append(
        Paragraph(
            "Candidate Strengths",
            heading_style
        )
    )

    if strengths:

        for item in strengths:

            elements.append(

                Paragraph(
                    f"• {str(item)}",
                    body_style
                )
            )

    else:

        elements.append(

            Paragraph(
                "No major strengths identified.",
                body_style
            )
        )

    elements.append(
        Spacer(1, 14)
    )

    # =====================================================
    # WEAKNESSES
    # =====================================================

    elements.append(
        Paragraph(
            "Candidate Weaknesses",
            heading_style
        )
    )

    if weaknesses:

        for item in weaknesses:

            elements.append(

                Paragraph(
                    f"• {str(item)}",
                    body_style
                )
            )

    else:

        elements.append(

            Paragraph(
                "No major weaknesses identified.",
                body_style
            )
        )

    elements.append(
        Spacer(1, 14)
    )

    # =====================================================
    # SKILL GAPS
    # =====================================================

    elements.append(
        Paragraph(
            "Skill Gap Analysis",
            heading_style
        )
    )

    if skill_gaps:

        for item in skill_gaps:

            elements.append(

                Paragraph(
                    f"• Missing Skill: {str(item)}",
                    body_style
                )
            )

    else:

        elements.append(

            Paragraph(
                "No major skill gaps identified.",
                body_style
            )
        )

    elements.append(
        Spacer(1, 20)
    )

    # =====================================================
    # EXPLAINABLE AI
    # =====================================================

    elements.append(
        Paragraph(
            "Explainable AI Insights",
            heading_style
        )
    )

    explain_text = f"""

    The candidate achieved a semantic similarity
    score of <b>{semantic_score}%</b>, indicating
    strong alignment with the provided role.

    AI-based rubric scoring contributed significantly
    to the final ranking, particularly across
    technical skills, projects, education,
    and communication quality.

    Final AI Recommendation:
    <b>{recommendation}</b>.
    """

    elements.append(
        Paragraph(
            explain_text,
            body_style
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    # =====================================================
    # HR REVIEW
    # =====================================================

    elements.append(
        Paragraph(
            "Recruiter Review Section",
            heading_style
        )
    )

    review_table = Table([

        ["Recruiter Comments", "____________________________"],

        ["Final Decision", "____________________________"],

        ["Signature", "____________________________"]
    ],

    colWidths=[180, 290]
    )

    review_table.setStyle(

        TableStyle([

            ("GRID", (0,0), (-1,-1), 1, colors.grey),

            ("BOTTOMPADDING", (0,0), (-1,-1), 14),

            ("TOPPADDING", (0,0), (-1,-1), 14),

            ("FONTNAME", (0,0), (0,-1), "Helvetica-Bold"),

            ("VALIGN", (0,0), (-1,-1), "TOP")
        ])
    )

    elements.append(review_table)

    elements.append(
        Spacer(1, 25)
    )

    # =====================================================
    # DISCLAIMER
    # =====================================================

    disclaimer = Paragraph(

        """
        <font size=9 color=grey>
        This report was generated using AI-assisted
        recruitment intelligence systems.
        Final hiring decisions should always involve
        human recruiter review and validation.
        </font>
        """,

        body_style
    )

    elements.append(disclaimer)

    # =====================================================
    # BUILD PDF
    # =====================================================

    doc.build(elements)

    return report_path