"""Reusable UI styling, SVG/HTML helpers, and Streamlit @st.dialog modals."""

from __future__ import annotations

import altair as alt
import pandas as pd
import streamlit as st


def inject_global_css() -> None:
    """Apply clean SaaS polish on top of Streamlit's native Light theme."""
    st.markdown(
        """
        <style>
        .block-container {
            max-width: 1240px;
            padding-top: 1.5rem;
            padding-bottom: 3rem;
        }
        .workspace-kicker {
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            color: #64748B;
            text-transform: uppercase;
            margin-bottom: 0.15rem;
        }
        .page-title {
            font-size: 1.85rem;
            font-weight: 800;
            color: #0F172A;
            margin: 0 0 0.35rem 0;
            line-height: 1.2;
        }
        .skill-chip {
            display: inline-block;
            padding: 0.22rem 0.65rem;
            margin: 0.15rem 0.25rem 0.15rem 0;
            border-radius: 999px;
            font-size: 0.8rem;
            font-weight: 600;
        }
        .chip-matched {
            background: #ECFDF5;
            color: #047857;
            border: 1px solid #A7F3D0;
        }
        .chip-missing {
            background: #FFF7ED;
            color: #C2410C;
            border: 1px dashed #FDBA74;
        }
        .chip-neutral {
            background: #EFF6FF;
            color: #1D4ED8;
            border: 1px solid #BFDBFE;
        }
        .trend-pill {
            display: inline-block;
            padding: 0.18rem 0.55rem;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 700;
        }
        .trend-increasing { background: #ECFDF5; color: #047857; }
        .trend-emerging { background: #EEF2FF; color: #4338CA; }
        .trend-stable { background: #F1F5F9; color: #334155; }
        .trend-decreasing { background: #FEF2F2; color: #B91C1C; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_score_ring_html(score: int) -> str:
    """Render an inline SVG circular progress ring for resume match score."""
    color = "#10B981" if score >= 80 else "#2563EB" if score >= 70 else "#F59E0B"
    radius = 28
    circumference = 2 * 3.14159 * radius
    offset = circumference * (1 - score / 100)
    return f"""
    <div style="display:flex;align-items:center;justify-content:center;padding:4px;">
      <svg width="74" height="74" viewBox="0 0 74 74">
        <circle cx="37" cy="37" r="{radius}" fill="none" stroke="#E2E8F0" stroke-width="6.5"/>
        <circle cx="37" cy="37" r="{radius}" fill="none" stroke="{color}" stroke-width="6.5"
                stroke-dasharray="{circumference:.1f}" stroke-dashoffset="{offset:.1f}"
                stroke-linecap="round" transform="rotate(-90 37 37)"/>
        <text x="37" y="42" text-anchor="middle" font-size="15" font-weight="800" fill="#0F172A"
              font-family="sans-serif">{score}%</text>
      </svg>
    </div>
    """


def render_skill_chips_html(matched: list[str], missing: list[str]) -> str:
    """Render matched (✓) and missing (+) skill pills."""
    parts = [f'<span class="skill-chip chip-matched">✓ {s}</span>' for s in matched]
    parts += [f'<span class="skill-chip chip-missing">+ {s}</span>' for s in missing]
    return "<div>" + "".join(parts) + "</div>"


@st.dialog("Occupation Detail — MASCO 2020", width="medium")
def occupation_detail_dialog(occ: dict) -> None:
    """Modal 4.1: Seniority donut chart and top standardized skills."""
    st.subheader(f"{occ['occupation']} ({occ['masco_code']})")
    st.caption(
        f"Unique Postings: **{occ['ads']:,}** · Annualized Salary Estimate: "
        f"**MYR {occ['salary_min']:,} – {occ['salary_max']:,}**"
    )

    seniority_df = pd.DataFrame(
        [{"Level": k, "Share": v} for k, v in occ["seniority"].items()]
    )
    donut = (
        alt.Chart(seniority_df)
        .mark_arc(innerRadius=48, outerRadius=82)
        .encode(
            theta=alt.Theta("Share:Q"),
            color=alt.Color(
                "Level:N",
                scale=alt.Scale(
                    domain=["Mid-Level", "Entry-Level", "Senior", "Intern"],
                    range=["#2563EB", "#10B981", "#6366F1", "#94A3B8"],
                ),
            ),
            tooltip=["Level", alt.Tooltip("Share:Q", format=".0f", title="Share (%)")],
        )
        .properties(height=220)
    )
    st.altair_chart(donut, width="stretch")

    st.markdown("**Top Standardized Skills**")
    st.pills(
        "Top Skills",
        options=occ["top_skills"],
        selection_mode="single",
        label_visibility="collapsed",
        key=f"modal_occ_skills_{occ['occupation']}",
    )


@st.dialog("Skill Co-occurrence & Topic Cluster", width="medium")
def skill_cluster_dialog(skill_info: dict) -> None:
    """Modal 4.4: Trend status, BERTopic cluster, and co-occurring skills."""
    st.subheader(skill_info["skill"])
    c1, c2 = st.columns(2)
    c1.metric("Combined Demand", f"{skill_info['combined_pct']}%", skill_info["trend"])
    c2.metric(
        "Explicit vs Implicit",
        f"{skill_info['explicit_pct']}% / {skill_info['implicit_pct']}%",
        "FR4.3 Breakdown",
    )
    st.info(f"**Topic Cluster (FR4.8):** {skill_info['cluster']}")
    st.markdown("**Frequently Co-occurring Skills (FR4.7)**")
    st.pills(
        "Co-occurring",
        options=skill_info["co_occurring"],
        selection_mode="single",
        label_visibility="collapsed",
        key=f"modal_co_{skill_info['skill']}",
    )


@st.dialog("Job Match Breakdown", width="medium")
def job_match_breakdown_dialog(job: dict) -> None:
    """Modal 4.2: Detailed skill gaps + separate education & experience comparison."""
    st.subheader(f"{job['job_title']} — {job['score']}% Match")
    st.caption(f"{job['company']} · {job['location']} · {job['platform']} · {job['masco']}")
    st.markdown(f"**Estimated Salary:** {job['salary_est']}")

    st.markdown(f"**Matched Skills ({len(job['matched_skills'])})**")
    st.markdown(render_skill_chips_html(job["matched_skills"], []), unsafe_allow_html=True)

    st.markdown(f"**Missing Skills / Upskilling Gaps ({len(job['missing_skills'])})**")
    st.markdown(render_skill_chips_html([], job["missing_skills"]), unsafe_allow_html=True)

    st.divider()
    st.markdown("**Separate Qualification Comparison (FR6.8)**")
    st.success(f"**Education:** {job['education_check']}")
    st.info(f"**Experience:** {job['experience_check']}")


@st.dialog("Scope & Classification Reference", width="medium")
def scope_methodology_dialog() -> None:
    """Modal 4.3: System scope, MASCO/ESCO mapping, and implicit confidence gating."""
    st.markdown(
        """
        This interactive Streamlit prototype implements the functional architecture defined in **Project Design.docx**:

        - **Data Sources (FR1.1):** English-language Malaysian digital & technology job advertisements from **MYFutureJobs** and **JobStreet Malaysia** (collected weekly).
        - **Occupational Classification (FR3.2):** **MASCO 2020** as primary classification standard with **ESCO** as supporting taxonomy.
        - **Skill Extraction (FR3.8–FR3.12):** Combines explicit skill extraction with semantic implicit skill inference gated by validated confidence thresholds (**Accept / Review / Reject**).
        - **Privacy Guarantee (FR6.9–FR6.10):** Public guest access requires no login; uploaded resumes are processed transiently and deleted immediately after skill extraction.
        """
    )


@st.dialog("Collected Job Inspector", width="medium")
def collected_job_inspector_dialog(job: dict) -> None:
    """Modal 4.5: Inspect deduplication, MASCO mapping, and version state."""
    st.subheader(job["original_title"])
    st.caption(f"{job['job_id']} · {job['company']} ({job['location']})")

    c1, c2 = st.columns(2)
    c1.markdown(f"**Standardized Category:**\n\n`{job['masco_category']}`")
    c1.markdown(f"**Observation Date:**\n\n`{job['observation_date']}`")
    c2.markdown(f"**Source Platform:**\n\n`{job['source']}`")
    c2.markdown(f"**Versioning State (FR2.6/FR2.7):**\n\n`{job['version_state']}`")

    st.markdown("**Extracted Standardized Skills**")
    st.pills(
        "Job Skills",
        options=job["skills_extracted"],
        selection_mode="single",
        label_visibility="collapsed",
        key=f"modal_inspect_{job['job_id']}",
    )
    st.info(f"**Deduplication / Versioning Note:** {job['notes']}")
