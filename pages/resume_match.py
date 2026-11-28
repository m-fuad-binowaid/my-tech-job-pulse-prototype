"""2.0 Match My Resume — Stateless Guest Resume Matching."""

from __future__ import annotations

import time
import streamlit as st

from data.mock_data import SAMPLE_RESUME_MATCHES, SAMPLE_RESUME_SKILLS, SKILLS_CATALOG
from ui.components import (
    job_match_breakdown_dialog,
    render_score_ring_html,
    render_skill_chips_html,
)


def _extract_skills_from_bytes(file_bytes: bytes, filename: str) -> list[str]:
    """Best-effort skill extraction from uploaded PDF/DOCX text; falls back to demo skills."""
    decoded = file_bytes.decode("utf-8", errors="ignore").lower()
    known = [item["skill"] for item in SKILLS_CATALOG] + [
        "Pandas",
        "Git",
        "REST APIs",
        "Communication",
        "Docker",
        "TypeScript",
        "AWS",
        "FastAPI",
    ]
    found = []
    for skill in known:
        token = skill.lower().split("/")[0].strip()
        if token in decoded and skill not in found:
            found.append(skill)
    return found if len(found) >= 3 else list(SAMPLE_RESUME_SKILLS)


def render_resume_match() -> None:
    """Render Step 1 (Upload) or Step 2 (Session Results) for Resume Matching."""
    if "resume_step" not in st.session_state:
        st.session_state["resume_step"] = "upload"
    if "resume_skills" not in st.session_state:
        st.session_state["resume_skills"] = list(SAMPLE_RESUME_SKILLS)
    if "resume_filename" not in st.session_state:
        st.session_state["resume_filename"] = "sample_resume_2026.pdf"

    # Step 1: Upload
    if st.session_state["resume_step"] == "upload":
        st.markdown(
            '<div class="workspace-kicker">GUEST WORKSPACE · STEP 1 OF 2</div>'
            '<div class="page-title">Match Your Resume to Live Tech Jobs</div>',
            unsafe_allow_html=True,
        )
        st.caption(
            "Upload your English resume to see ranked job matches, matched skills, and missing skills."
        )

        # Clean 2-step indicator
        s1, s2 = st.columns(2)
        s1.info("**1. Upload & NLP Extract** — Active Step")
        s2.container(border=True).markdown("**2. Review Skill Gaps & Matches** — Next")

        with st.container(border=True):
            uploaded_file = st.file_uploader(
                "Select Resume File (PDF or DOCX)",
                type=["pdf", "docx"],
                help="English text-based PDF or DOCX only. Scanned image PDFs are not supported (no OCR).",
            )
            st.caption(
                "English text-based PDF or DOCX only. Scanned image PDFs are not supported (no OCR)."
            )

            st.info(
                "**Privacy Guarantee (FR6.9 / FR6.10):** No account required. "
                "Your file is processed temporarily and deleted immediately after skill extraction."
            )

            b1, b2 = st.columns([1.2, 1.2])
            analyze_clicked = b1.button(
                "Analyze & Match Jobs",
                type="primary",
                width="stretch",
                disabled=uploaded_file is None,
                icon=":material/analytics:",
            )
            demo_clicked = b2.button(
                "Use Sample Resume (Demo)",
                width="stretch",
                icon=":material/description:",
            )

            if analyze_clicked and uploaded_file is not None:
                fname = uploaded_file.name
                raw = uploaded_file.getvalue()
                # Immediately discard uploaded file handle after extracting bytes (FR6.9)
                del uploaded_file
                progress = st.progress(0, text=f"Selected File: {fname} — Reading text...")
                time.sleep(0.2)
                progress.progress(45, text="Extracting and standardizing resume skills (ESCO/MASCO)...")
                extracted = _extract_skills_from_bytes(raw, fname)
                del raw
                time.sleep(0.25)
                progress.progress(100, text="Matching against active job advertisements...")
                time.sleep(0.15)
                st.session_state["resume_filename"] = fname
                st.session_state["resume_skills"] = extracted
                st.session_state["resume_step"] = "results"
                st.rerun()

            if demo_clicked:
                progress = st.progress(0, text="Selected File: sample_resume_2026.pdf")
                for pct, msg in [
                    (35, "Extracting skills from sample_resume_2026.pdf..."),
                    (70, "Standardizing skills and computing match scores..."),
                    (100, "Preparing session-only job recommendations..."),
                ]:
                    progress.progress(pct, text=msg)
                    time.sleep(0.18)
                st.session_state["resume_filename"] = "sample_resume_2026.pdf"
                st.session_state["resume_skills"] = list(SAMPLE_RESUME_SKILLS)
                st.session_state["resume_step"] = "results"
                st.rerun()

        return

    # Step 2: Results (Session Only)
    top_l, top_r = st.columns([5.5, 1.5], vertical_alignment="center")
    with top_l:
        st.markdown(
            '<div class="workspace-kicker">GUEST WORKSPACE · STEP 2 OF 2 (SESSION ONLY)</div>'
            '<div class="page-title">Recommended Jobs for Your Profile</div>',
            unsafe_allow_html=True,
        )
    with top_r:
        if st.button("Upload Another Resume", width="stretch", icon=":material/upload_file:"):
            st.session_state["resume_step"] = "upload"
            st.rerun()

    with st.container(border=True):
        d_l, d_r = st.columns([3.5, 2], vertical_alignment="center")
        skills = st.session_state["resume_skills"]
        d_l.markdown(f"**Detected Standardized Skills ({len(skills)}):**")
        d_r.caption(
            f"Original file (`{st.session_state['resume_filename']}`) deleted from server · Session active"
        )
        st.pills(
            "Detected Skills",
            options=skills,
            selection_mode="single",
            label_visibility="collapsed",
            key="detected_resume_pills",
        )

    for idx, job in enumerate(SAMPLE_RESUME_MATCHES):
        with st.container(border=True):
            c_ring, c_info, c_btn = st.columns([0.9, 4.6, 1.3], vertical_alignment="center")
            with c_ring:
                st.html(render_score_ring_html(job["score"]))
            with c_info:
                st.markdown(f"#### {job['job_title']}")
                st.caption(f"{job['company']} · {job['location']} · {job['platform']} · {job['masco']}")
                st.markdown(
                    render_skill_chips_html(job["matched_skills"], job["missing_skills"]),
                    unsafe_allow_html=True,
                )
            with c_btn:
                if st.button(
                    "View Breakdown",
                    key=f"btn_breakdown_{idx}",
                    width="stretch",
                    icon=":material/visibility:",
                ):
                    job_match_breakdown_dialog(job)
