# HireSense AI

Enterprise AI Recruitment Intelligence Platform

---

# Project Overview

HireSense AI is an AI-powered recruitment intelligence platform designed to help HR teams efficiently evaluate and shortlist candidates using semantic matching, explainable AI scoring, and recruiter-assisted workflows.

The system compares resumes against job descriptions, generates ranked candidate lists, highlights skill gaps, and produces professional recruiter-ready PDF reports.

---

# Problem Statement

Traditional recruitment workflows involve manual resume screening which is:
- Time-consuming
- Inconsistent
- Difficult to scale
- Prone to human bias

HireSense AI automates the candidate evaluation pipeline while keeping recruiters in the decision-making loop.


---

# Key Features

## Job Description Parsing
- Extracts required skills
- Extracts experience requirements
- Extracts qualifications
- Understands role expectations

---

## Resume Parsing
Supports:
- PDF resumes
- DOCX resumes

Extracted Information:
- Skills
- Education
- Experience
- Projects
- Certifications

---

## Semantic Matching Engine
- Uses embedding-based semantic similarity
- Compares candidate profiles against job descriptions
- Generates AI-based matching scores

---

## AI Scoring Rubric

Candidates are evaluated across 5 weighted dimensions:

| Dimension | Weight |
|---|---|
| Skills Match | 30% |
| Experience Relevance | 25% |
| Education & Certifications | 15% |
| Project Portfolio | 20% |
| Communication Quality | 10% |

---

## Candidate Ranking
- Produces ranked shortlist
- Calculates weighted final scores
- Generates hiring recommendations

---

## Explainable AI
Provides transparent reasoning for:
- Semantic similarity
- Skill alignment
- Final recommendations
- Candidate strengths
- Candidate weaknesses

---

## Skill Gap Analysis
- Displays matched skills
- Displays missing skills
- Calculates skill match percentage

---

## Human-in-the-Loop HR Override
Recruiters can:
- Override recommendations
- Add recruiter notes
- Log hiring decisions

---

## Professional PDF Reports
Generates downloadable reports containing:
- Executive summary
- Evaluation breakdown
- Skill gap analysis
- Explainable AI insights
- Recruiter review section


---

---

# System Architecture

```text
Job Description
       ↓
JD Parser
       ↓
Resume Parser
       ↓
Semantic Matching Engine
       ↓
AI Scoring Agent
       ↓
Candidate Ranking
       ↓
PDF Report Generator
       ↓
HR Override System
```

---

# Candidate Evaluation Workflow

1. HR uploads Job Description
2. HR uploads candidate resumes
3. System parses JD requirements
4. System extracts candidate profile information
5. Embedding engine computes semantic similarity
6. AI scoring engine evaluates candidates
7. Candidates are ranked by weighted score
8. Explainable AI insights are generated
9. PDF reports are created
10. HR can override decisions manually

---

# Tech Stack

| Layer | Technology |
|---|---|
| Frontend/UI | Streamlit |
| Backend | Python |
| Embeddings | Sentence Transformers |
| NLP | HuggingFace Transformers |
| Data Processing | Pandas |
| Visualization | Plotly |
| PDF Generation | ReportLab |
| Resume Parsing | PyMuPDF, python-docx |
| Machine Learning | scikit-learn |

---

# Embedding Model Choice

The project uses:

```text
all-MiniLM-L6-v2
```

from Sentence Transformers.

### Why this model?
- Lightweight and fast
- Good semantic similarity performance
- Efficient for resume-to-job matching
- Suitable for real-time inference
- Lower resource usage compared to large LLMs

---

# Installation & Setup

## 1. Clone Repository

```bash
git clone <repository-url>
cd HireSense-AI
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run Application

```bash
streamlit run app.py
```

---

---

# Folder Structure

```text
HireSense-AI/
│
├── agents/
│   ├── __init__.py
│   ├── jd_parser.py
│   ├── resume_parser.py
│   └── scoring_agent.py
│
├── data/
│   └── sample_resume.pdf
│
├── embeddings/
│   ├── embedder.py
│   └── matcher.py
│
├── logs/
│
├── reports/
│   └── report_generator.py
│
├── utils/
│   ├── __init__.py
│   ├── file_extractor.py
│   ├── gemini_service.py
│   ├── hiring_pipeline.py
│   └── skill_gap.py
│
├── .env
├── .gitignore
├── app.py
├── README.md
└── requirements.txt
```

---

# Requirements

```txt
streamlit
pandas
plotly
sentence-transformers
torch
reportlab
pymupdf
python-docx
scikit-learn
```

---

# Future Enhancements

- LinkedIn profile integration
- Cloud deployment
- ATS integration
- Multi-agent AI workflows
- LLM-powered interview question generation
- Recruiter collaboration system
- Candidate chat assistant
- Bias detection modules
- Real-time analytics dashboard
- MLOps deployment pipeline

---

# Challenges Faced

- Resume parsing inconsistencies
- Skill normalization issues
- Semantic similarity calibration
- PDF formatting overflow handling
- Reliable scoring design
- Structured data extraction from resumes
- Human-readable explainable AI generation

---

# Learnings

- Building explainable AI systems
- Semantic embedding workflows
- Enterprise dashboard design
- Resume parsing pipelines
- AI-assisted recruitment systems
- Human-in-the-loop AI workflows
- PDF automation and report generation
- Scoring and ranking system design

---

---

# Security Mitigations & Responsible AI

HireSense AI incorporates multiple safeguards to improve reliability, privacy, and responsible AI usage during candidate evaluation workflows.

## Prompt Injection Mitigation
- User inputs are treated strictly as resume/job description data.
- The system does not execute uploaded content as code.
- Structured parsing is used to reduce manipulation attempts.
- Resume content is sanitized before AI processing.

---

## Hallucination Mitigation
- AI recommendations are supported using:
  - semantic similarity scores
  - rubric-based evaluation
  - extracted candidate information
- Explainable AI insights provide transparency into scoring decisions.
- Human recruiter review is mandatory before final hiring decisions.

---

## Human-in-the-Loop Review
- Recruiters can override AI-generated recommendations.
- HR override controls ensure that final decisions remain human-supervised.
- AI acts as a decision-support system rather than an autonomous hiring authority.

---

## Privacy & Data Protection
- Resume files are processed locally during runtime.
- No candidate data is permanently stored in external databases.
- Sensitive candidate information is not exposed publicly.
- Uploaded files are handled securely within the application workflow.

---

## File Handling Security
- Only PDF and DOCX resume formats are supported.
- Safe filename sanitization is implemented to prevent path/file handling issues.
- Unsupported or corrupted files are rejected gracefully.

---

## Scoring Reliability
- Weighted rubric-based scoring improves consistency.
- Semantic similarity contributes alongside structured evaluation metrics.
- Multiple evaluation dimensions reduce single-factor bias.

---

## Responsible AI Considerations
- The system is designed to assist recruiters, not replace them.
- AI recommendations should always be validated by human reviewers.
- Explainable AI insights improve transparency and recruiter trust.
- The platform encourages fair and structured candidate evaluation workflows.

# Conclusion

HireSense AI demonstrates how AI can streamline recruitment workflows using semantic understanding, explainable scoring, and recruiter-centric decision support systems.
The platform combines NLP, embeddings, explainable AI, and modern UI/UX principles to create a production-style AI recruitment intelligence solution.

---
## System Architecture

![System Architecture](assets/architecture.png)

# Author

Rushil Goel

B.Tech AI Student




