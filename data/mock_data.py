"""Cohesive mock data layer for the MY Tech Job Pulse Streamlit prototype.

Aligned with Project Design.docx (FR1-FR7) and the Figma Low-Fi v2 wireframes.
"""

from __future__ import annotations

import pandas as pd

OCCUPATIONS = [
    {
        "occupation": "Software Development",
        "masco_code": "MASCO 2512",
        "ads": 440,
        "salary_min": 66000,
        "salary_max": 108000,
        "seniority": {"Mid-Level": 44, "Entry-Level": 34, "Senior": 16, "Intern": 6},
        "top_skills": ["Python", "TypeScript", "SQL", "Docker"],
        "industries": ["FinTech", "SaaS & Cloud", "E-Commerce"],
    },
    {
        "occupation": "Data Analytics & AI",
        "masco_code": "MASCO 2521 / 2511",
        "ads": 335,
        "salary_min": 60000,
        "salary_max": 102000,
        "seniority": {"Mid-Level": 41, "Entry-Level": 36, "Senior": 17, "Intern": 6},
        "top_skills": ["Python", "SQL", "Power BI", "Machine Learning"],
        "industries": ["FinTech", "Banking & Finance", "Telecom"],
    },
    {
        "occupation": "Cloud & Networking",
        "masco_code": "MASCO 2523",
        "ads": 245,
        "salary_min": 72000,
        "salary_max": 120000,
        "seniority": {"Mid-Level": 48, "Entry-Level": 22, "Senior": 26, "Intern": 4},
        "top_skills": ["AWS", "Docker", "Kubernetes", "Linux"],
        "industries": ["SaaS & Cloud", "Telecom", "Enterprise IT"],
    },
    {
        "occupation": "Cybersecurity",
        "masco_code": "MASCO 2529",
        "ads": 210,
        "salary_min": 70000,
        "salary_max": 115000,
        "seniority": {"Mid-Level": 45, "Entry-Level": 25, "Senior": 25, "Intern": 5},
        "top_skills": ["SIEM", "Network Security", "ISO 27001", "Python"],
        "industries": ["Banking & Finance", "Enterprise IT", "Government & GLC"],
    },
    {
        "occupation": "UI/UX & Business Analysis",
        "masco_code": "MASCO 2519",
        "ads": 190,
        "salary_min": 54000,
        "salary_max": 92000,
        "seniority": {"Mid-Level": 46, "Entry-Level": 32, "Senior": 14, "Intern": 8},
        "top_skills": ["Figma", "SQL", "User Research", "Agile / Scrum"],
        "industries": ["E-Commerce", "SaaS & Cloud", "FinTech"],
    },
]

LOCATIONS = [
    {"state": "Kuala Lumpur", "region_tag": "Federal Territory", "ads": 610, "lat": 3.1390, "lon": 101.6869},
    {"state": "Selangor", "region_tag": "Klang Valley Hub", "ads": 430, "lat": 3.0738, "lon": 101.5183},
    {"state": "Penang", "region_tag": "Northern Tech Corridor", "ads": 215, "lat": 5.4164, "lon": 100.3327},
    {"state": "Johor", "region_tag": "Southern Region", "ads": 165, "lat": 1.4927, "lon": 103.7414},
]

INDUSTRIES = [
    "All Industries",
    "FinTech",
    "SaaS & Cloud",
    "E-Commerce",
    "Banking & Finance",
    "Telecom",
    "Enterprise IT",
    "Government & GLC",
]

PERIOD_MULTIPLIERS = {
    "Last 4 Weeks": 1.0,
    "Last 8 Weeks": 1.85,
    "Last 12 Weeks": 2.65,
    "This Week": 0.27,
}

LOCATION_SHARES = {
    "All Malaysia": 1.0,
    "Kuala Lumpur": 610 / 1420,
    "Selangor": 430 / 1420,
    "Penang": 215 / 1420,
    "Johor": 165 / 1420,
}

SKILL_TRENDS_WEEKLY = pd.DataFrame(
    [
        {"Week": "Week 1", "Skill": "Python", "Trend": "Increasing", "DemandPct": 44},
        {"Week": "Week 2", "Skill": "Python", "Trend": "Increasing", "DemandPct": 50},
        {"Week": "Week 3", "Skill": "Python", "Trend": "Increasing", "DemandPct": 56},
        {"Week": "Week 4", "Skill": "Python", "Trend": "Increasing", "DemandPct": 62},
        {"Week": "Week 1", "Skill": "SQL", "Trend": "Stable", "DemandPct": 60},
        {"Week": "Week 2", "Skill": "SQL", "Trend": "Stable", "DemandPct": 62},
        {"Week": "Week 3", "Skill": "SQL", "Trend": "Stable", "DemandPct": 59},
        {"Week": "Week 4", "Skill": "SQL", "Trend": "Stable", "DemandPct": 61},
        {"Week": "Week 1", "Skill": "Generative AI / LLM", "Trend": "Emerging", "DemandPct": 11},
        {"Week": "Week 2", "Skill": "Generative AI / LLM", "Trend": "Emerging", "DemandPct": 16},
        {"Week": "Week 3", "Skill": "Generative AI / LLM", "Trend": "Emerging", "DemandPct": 20},
        {"Week": "Week 4", "Skill": "Generative AI / LLM", "Trend": "Emerging", "DemandPct": 25},
        {"Week": "Week 1", "Skill": "Legacy PHP", "Trend": "Decreasing", "DemandPct": 15},
        {"Week": "Week 2", "Skill": "Legacy PHP", "Trend": "Decreasing", "DemandPct": 13},
        {"Week": "Week 3", "Skill": "Legacy PHP", "Trend": "Decreasing", "DemandPct": 10},
        {"Week": "Week 4", "Skill": "Legacy PHP", "Trend": "Decreasing", "DemandPct": 8},
    ]
)

SKILLS_CATALOG = [
    {
        "skill": "Python",
        "combined_pct": 62,
        "explicit_pct": 48,
        "implicit_pct": 14,
        "trend": "Increasing",
        "cluster": "Cluster A: Data & Backend Engineering",
        "co_occurring": ["SQL", "Docker", "Pandas", "FastAPI"],
        "occupations": ["Software Development", "Data Analytics & AI", "Cybersecurity"],
    },
    {
        "skill": "SQL",
        "combined_pct": 61,
        "explicit_pct": 52,
        "implicit_pct": 9,
        "trend": "Stable",
        "cluster": "Cluster A: Data & Backend Engineering",
        "co_occurring": ["Python", "Power BI", "PostgreSQL", "ETL"],
        "occupations": ["Data Analytics & AI", "Software Development", "UI/UX & Business Analysis"],
    },
    {
        "skill": "Generative AI / LLM",
        "combined_pct": 25,
        "explicit_pct": 14,
        "implicit_pct": 11,
        "trend": "Emerging",
        "cluster": "Cluster B: Applied AI & Agentic Systems",
        "co_occurring": ["Python", "LangGraph", "RAG", "Vector DB"],
        "occupations": ["Data Analytics & AI", "Software Development"],
    },
    {
        "skill": "Docker",
        "combined_pct": 38,
        "explicit_pct": 29,
        "implicit_pct": 9,
        "trend": "Increasing",
        "cluster": "Cluster C: Cloud Native & DevOps",
        "co_occurring": ["Kubernetes", "AWS", "CI/CD", "Linux"],
        "occupations": ["Cloud & Networking", "Software Development"],
    },
    {
        "skill": "Power BI",
        "combined_pct": 31,
        "explicit_pct": 25,
        "implicit_pct": 6,
        "trend": "Stable",
        "cluster": "Cluster D: BI & Enterprise Reporting",
        "co_occurring": ["SQL", "Excel", "DAX", "Tableau"],
        "occupations": ["Data Analytics & AI", "UI/UX & Business Analysis"],
    },
    {
        "skill": "Legacy PHP",
        "combined_pct": 8,
        "explicit_pct": 7,
        "implicit_pct": 1,
        "trend": "Decreasing",
        "cluster": "Cluster E: Legacy Web Maintenance",
        "co_occurring": ["MySQL", "jQuery", "Apache"],
        "occupations": ["Software Development"],
    },
]

SAMPLE_RESUME_SKILLS = [
    "Python",
    "SQL",
    "Pandas",
    "Power BI",
    "Git",
    "REST APIs",
    "Communication",
]

SAMPLE_RESUME_MATCHES = [
    {
        "job_title": "Junior Data Analyst",
        "company": "FinTech MY Sdn Bhd",
        "location": "Kuala Lumpur",
        "platform": "JobStreet Malaysia",
        "masco": "MASCO 2521",
        "score": 86,
        "matched_skills": ["Python", "SQL", "Pandas", "Power BI", "Git"],
        "missing_skills": ["Airflow", "dbt"],
        "education_check": "Bachelor's in Computer Science / IT (Meets Required)",
        "experience_check": "0–2 years required (Matches Entry-Level Profile)",
        "salary_est": "MYR 4,200 – 5,800 / month",
    },
    {
        "job_title": "Backend Python Developer (Entry-Level)",
        "company": "CloudScale Asia",
        "location": "Selangor",
        "platform": "MYFutureJobs",
        "masco": "MASCO 2512",
        "score": 74,
        "matched_skills": ["Python", "SQL", "Git", "REST APIs"],
        "missing_skills": ["Docker", "PostgreSQL Tuning", "FastAPI"],
        "education_check": "Bachelor's in Software Engineering / CS (Meets Required)",
        "experience_check": "1–2 years required (Partial Match — 1 yr internship/project)",
        "salary_est": "MYR 4,500 – 6,200 / month",
    },
    {
        "job_title": "BI & Reporting Specialist",
        "company": "RetailPulse Malaysia",
        "location": "Penang",
        "platform": "JobStreet Malaysia",
        "masco": "MASCO 2519",
        "score": 68,
        "matched_skills": ["SQL", "Power BI", "Communication"],
        "missing_skills": ["Tableau", "DAX Modeling", "Azure Data Factory"],
        "education_check": "Degree in Data Analytics / Business IT (Meets Required)",
        "experience_check": "1–3 years required (Entry-Level Stretch)",
        "salary_est": "MYR 4,000 – 5,500 / month",
    },
]

INITIAL_ADMIN_SOURCES = {
    "MYFutureJobs": {
        "enabled": True,
        "last_run": "2026-11-15",
        "ads": 680,
        "status": "Success",
        "failed_tasks": 0,
    },
    "JobStreet Malaysia": {
        "enabled": True,
        "last_run": "2026-11-15",
        "ads": 740,
        "status": "Partial Warning",
        "failed_tasks": 1,
    },
}

INITIAL_COLLECTION_LOGS = [
    {
        "Run Date": "2026-11-15 02:00",
        "Platform": "MYFutureJobs",
        "Status": "Success",
        "Records": "680 unique",
        "Error Detail": "None",
    },
    {
        "Run Date": "2026-11-15 02:14",
        "Platform": "JobStreet Malaysia",
        "Status": "Partial Warning",
        "Records": "740 unique",
        "Error Detail": "Timeout on page 18 (Retry queued)",
    },
    {
        "Run Date": "2026-11-08 02:00",
        "Platform": "All Platforms",
        "Status": "Success",
        "Records": "1,390 unique",
        "Error Detail": "None",
    },
]

INITIAL_CANDIDATE_SKILLS = [
    {
        "id": "cand_langgraph",
        "term": "LangGraph",
        "confidence": 0.74,
        "category": "Review",
        "occurrences": 19,
        "sample": '"...building multi-agent workflows using LangGraph and Python..."',
    },
    {
        "id": "cand_duckdb",
        "term": "DuckDB",
        "confidence": 0.71,
        "category": "Review",
        "occurrences": 14,
        "sample": '"...local analytical queries powered by DuckDB and Parquet..."',
    },
    {
        "id": "cand_fastpaced",
        "term": "Fast-paced mindset",
        "confidence": 0.42,
        "category": "Reject Candidate",
        "occurrences": 88,
        "sample": '"...thrives in a fast-paced mindset across cross-functional teams..."',
    },
]

COLLECTED_JOBS_SAMPLE = [
    {
        "job_id": "JOB-2026-1042",
        "original_title": "Data Analyst (ICT)",
        "company": "FinTech MY Sdn Bhd",
        "location": "Kuala Lumpur",
        "masco_category": "2521 Database & Network",
        "source": "MYFutureJobs",
        "observation_date": "2026-11-15",
        "version_state": "Unique",
        "skills_extracted": ["Python", "SQL", "Power BI", "Git"],
        "salary": "MYR 5,000 – 6,500 / month",
        "notes": "First observation across configured platforms; no duplicate hash found.",
    },
    {
        "job_id": "JOB-2026-0988",
        "original_title": "Full Stack Engineer",
        "company": "CloudScale Asia",
        "location": "Selangor",
        "masco_category": "2512 Software Developers",
        "source": "JobStreet Malaysia",
        "observation_date": "2026-11-15",
        "version_state": "Minor History Kept",
        "skills_extracted": ["TypeScript", "React", "Python", "Docker"],
        "salary": "MYR 6,500 – 9,000 / month",
        "notes": "Minor wording update in benefits section (FR2.6); historical snapshot retained.",
    },
    {
        "job_id": "JOB-2026-0911",
        "original_title": "SOC Security Analyst",
        "company": "CyberShield MY",
        "location": "Penang",
        "masco_category": "2529 ICT Professionals",
        "source": "JobStreet Malaysia",
        "observation_date": "2026-11-15",
        "version_state": "Overwritten (Major Update)",
        "skills_extracted": ["SIEM", "Incident Response", "ISO 27001", "Python"],
        "salary": "Not Disclosed",
        "notes": "Significant shift in required certifications & seniority (FR2.7); record overwritten.",
    },
]
