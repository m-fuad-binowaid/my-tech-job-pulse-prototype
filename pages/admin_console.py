"""3.0 Admin Console — Lightweight Operations & Skill Review Panel."""

from __future__ import annotations

from datetime import datetime
import altair as alt
import pandas as pd
import streamlit as st

from data.mock_data import (
    COLLECTED_JOBS_SAMPLE,
    INITIAL_ADMIN_SOURCES,
    INITIAL_CANDIDATE_SKILLS,
    INITIAL_COLLECTION_LOGS,
)
from ui.components import collected_job_inspector_dialog


def _init_admin_state() -> None:
    if "admin_authenticated" not in st.session_state:
        st.session_state["admin_authenticated"] = False
    if "admin_sources" not in st.session_state:
        st.session_state["admin_sources"] = {
            k: dict(v) for k, v in INITIAL_ADMIN_SOURCES.items()
        }
    if "admin_logs" not in st.session_state:
        st.session_state["admin_logs"] = [dict(r) for r in INITIAL_COLLECTION_LOGS]
    if "candidate_queue" not in st.session_state:
        st.session_state["candidate_queue"] = [dict(c) for c in INITIAL_CANDIDATE_SKILLS]
    if "approved_skills" not in st.session_state:
        st.session_state["approved_skills"] = []


def _record_collection_run(platform: str, retry: bool = False) -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    sources = st.session_state["admin_sources"]
    if platform == "All Platforms":
        enabled_names = [k for k, v in sources.items() if v["enabled"]]
        if not enabled_names:
            st.toast("No data sources enabled!", icon="⚠️")
            return
        total = sum(sources[k]["ads"] for k in enabled_names)
        for k in enabled_names:
            sources[k]["last_run"] = now.split()[0]
            sources[k]["status"] = "Success"
            sources[k]["failed_tasks"] = 0
        st.session_state["admin_logs"].insert(
            0,
            {
                "Run Date": now,
                "Platform": "All Platforms",
                "Status": "Success",
                "Records": f"{total:,} unique",
                "Error Detail": "None (Manual trigger)",
            },
        )
    else:
        src = sources[platform]
        src["last_run"] = now.split()[0]
        src["status"] = "Success"
        src["failed_tasks"] = 0
        st.session_state["admin_logs"].insert(
            0,
            {
                "Run Date": now,
                "Platform": platform,
                "Status": "Success",
                "Records": f"{src['ads']:,} unique",
                "Error Detail": "Retry succeeded" if retry else "None (Manual trigger)",
            },
        )


def render_admin_console() -> None:
    """Render Admin Sign In (3.1) or Authenticated Console (3.2-3.5)."""
    _init_admin_state()

    # 3.1 Admin Sign In
    if not st.session_state["admin_authenticated"]:
        st.markdown(
            '<div class="workspace-kicker">PROTECTED AREA · SINGLE ADMINISTRATOR ACCOUNT</div>'
            '<div class="page-title">Administrator Sign In</div>',
            unsafe_allow_html=True,
        )
        st.caption(
            "Sign in to monitor weekly scraping runs, review candidate skills, and inspect collected records."
        )

        _, center_col, _ = st.columns([1, 2, 1])
        with center_col:
            with st.container(border=True):
                username = st.text_input(
                    "Administrator Username *",
                    value="admin@techjobpulse.my",
                )
                password = st.text_input(
                    "Password *",
                    value="demo-admin-pass",
                    type="password",
                )
                c1, c2 = st.columns(2)
                if c1.button("Sign In to Console", type="primary", width="stretch"):
                    if username.strip() and password.strip():
                        st.session_state["admin_authenticated"] = True
                        st.rerun()
                    else:
                        st.error("Please enter valid administrator credentials.")
                if c2.button("Quick Demo Sign In", width="stretch"):
                    st.session_state["admin_authenticated"] = True
                    st.rerun()
        return

    # Authenticated Workspace Header
    top_l, top_r = st.columns([6, 1.1], vertical_alignment="center")
    with top_l:
        st.markdown(
            '<div class="workspace-kicker">ADMINISTRATOR WORKSPACE · AUTHENTICATED</div>'
            '<div class="page-title">System Operations &amp; Data Quality</div>',
            unsafe_allow_html=True,
        )
    with top_r:
        if st.button("Sign Out", width="stretch", icon=":material/logout:"):
            st.session_state["admin_authenticated"] = False
            st.rerun()

    pending_count = len(st.session_state["candidate_queue"])
    b1, b2, b3 = st.columns(3)
    b1.success("PostgreSQL: Connected (FR7.9)", icon=":material/database:")
    b2.info("Weekly Scheduler: Active (Sundays 02:00)", icon=":material/schedule:")
    if pending_count > 0:
        b3.warning(f"Pending Review Skills: {pending_count}", icon=":material/pending_actions:")
    else:
        b3.success("Pending Review Skills: 0 (All Clear)", icon=":material/check_circle:")

    tab_logs, tab_queue, tab_jobs = st.tabs(
        ["Collection & Logs", "Skill Review Queue", "Collected Jobs"]
    )

    # 3.2 Collection & Logs
    with tab_logs:
        with st.container(border=True):
            hdr_l, hdr_r = st.columns([4.5, 1.5], vertical_alignment="center")
            hdr_l.subheader("Configured Data Sources (FR1.2, FR1.3, FR7.7, FR7.8)")
            hdr_l.caption("Enable/disable sources, inspect source share, or trigger manual scraping.")
            if hdr_r.button(
                "Collect All Sources Now",
                type="primary",
                width="stretch",
                icon=":material/play_arrow:",
            ):
                _record_collection_run("All Platforms")
                st.toast("Manual collection completed for enabled platforms.", icon="✅")
                st.rerun()

            s_col1, s_col2, s_col3 = st.columns([1.4, 1.4, 1.1])
            sources = st.session_state["admin_sources"]

            for col, name in [(s_col1, "MYFutureJobs"), (s_col2, "JobStreet Malaysia")]:
                src = sources[name]
                with col:
                    with st.container(border=True):
                        t_l, t_r = st.columns([2, 1.2], vertical_alignment="center")
                        t_l.markdown(f"**{name}**")
                        new_enabled = t_r.toggle(
                            "Enabled",
                            value=src["enabled"],
                            key=f"toggle_src_{name}",
                        )
                        src["enabled"] = new_enabled

                        st.caption(
                            f"Last run: {src['last_run']} · {src['ads']:,} ads · "
                            f"Status: **{src['status']}**"
                            + (f" · {src['failed_tasks']} Failed Task" if src["failed_tasks"] else "")
                        )
                        btn_a, btn_b = st.columns(2)
                        if btn_a.button(
                            "Collect Now",
                            key=f"collect_now_{name}",
                            disabled=not src["enabled"],
                            width="stretch",
                        ):
                            _record_collection_run(name)
                            st.toast(f"Collected fresh jobs from {name}.", icon="✅")
                            st.rerun()
                        if src["failed_tasks"] > 0:
                            if btn_b.button(
                                "Retry Failed",
                                key=f"retry_fail_{name}",
                                width="stretch",
                            ):
                                _record_collection_run(name, retry=True)
                                st.toast(f"Retried failed pagination task for {name}.", icon="✅")
                                st.rerun()

            with s_col3:
                with st.container(border=True):
                    total_src_ads = sum(v["ads"] for v in sources.values())
                    st.markdown(f"**Source Share ({total_src_ads:,} Ads)**")
                    share_df = pd.DataFrame(
                        [{"Platform": k, "Ads": v["ads"]} for k, v in sources.items()]
                    )
                    donut = (
                        alt.Chart(share_df)
                        .mark_arc(innerRadius=28, outerRadius=50)
                        .encode(
                            theta="Ads:Q",
                            color=alt.Color(
                                "Platform:N",
                                scale=alt.Scale(range=["#2563EB", "#0D9488"]),
                                legend=alt.Legend(orient="bottom", title=None),
                            ),
                            tooltip=["Platform", "Ads"],
                        )
                        .properties(height=155)
                    )
                    st.altair_chart(donut, width="stretch")

        with st.container(border=True):
            st.subheader("Recent Collection & Error Logs (FR7.5)")
            logs_df = pd.DataFrame(st.session_state["admin_logs"])
            st.dataframe(logs_df, width="stretch", hide_index=True)

    # 3.3 & 3.5 Skill Review Queue
    with tab_queue:
        with st.container(border=True):
            st.subheader("Candidate Skills & Implicit Review Queue (FR3.13 / FR7.6)")
            st.caption("Action-first queue: approve terms into the standardized taxonomy or reject noise.")

            queue = st.session_state["candidate_queue"]
            if not queue:
                st.success(
                    "✓ **Queue Cleared** — All candidate skills for this batch have been reviewed."
                )
                if st.session_state["approved_skills"]:
                    st.caption(
                        "Approved in this session: "
                        + ", ".join(f"`{s}`" for s in st.session_state["approved_skills"])
                    )
                if st.button("Reset Demo Review Queue", icon=":material/refresh:"):
                    st.session_state["candidate_queue"] = [
                        dict(c) for c in INITIAL_CANDIDATE_SKILLS
                    ]
                    st.session_state["approved_skills"] = []
                    st.rerun()
            else:
                for item in list(queue):
                    with st.container(border=True):
                        c_info, c_app, c_rej = st.columns([4.8, 0.9, 0.9], vertical_alignment="center")
                        with c_info:
                            st.markdown(f"**{item['term']}**")
                            st.caption(
                                f"Confidence: **{item['confidence']:.2f} ({item['category']})** · "
                                f"{item['occurrences']} occurrences"
                            )
                            st.caption(f"Sample: {item['sample']}")
                        if c_app.button(
                            "Approve",
                            key=f"app_{item['id']}",
                            type="primary",
                            width="stretch",
                        ):
                            st.session_state["candidate_queue"] = [
                                q for q in queue if q["id"] != item["id"]
                            ]
                            st.session_state["approved_skills"].append(item["term"])
                            st.toast(f"Approved '{item['term']}' into standardized skill taxonomy.", icon="✅")
                            st.rerun()
                        if c_rej.button(
                            "Reject",
                            key=f"rej_{item['id']}",
                            width="stretch",
                        ):
                            st.session_state["candidate_queue"] = [
                                q for q in queue if q["id"] != item["id"]
                            ]
                            st.toast(f"Rejected '{item['term']}'.", icon="🗑️")
                            st.rerun()

    # 3.4 Collected Jobs
    with tab_jobs:
        with st.container(border=True):
            st.subheader("Collected Job Advertisements (FR7.4)")
            st.caption("Inspect deduplication, MASCO mapping, and version history.")

            jobs_table = pd.DataFrame(COLLECTED_JOBS_SAMPLE)[
                ["original_title", "masco_category", "source", "observation_date", "version_state"]
            ]
            jobs_table.columns = [
                "Original Title",
                "MASCO Category",
                "Source",
                "Observation Date",
                "Version State",
            ]
            st.dataframe(jobs_table, width="stretch", hide_index=True)

            st.markdown("**Inspect Specific Record (Modal 4.5)**")
            insp_cols = st.columns(len(COLLECTED_JOBS_SAMPLE))
            for idx, job in enumerate(COLLECTED_JOBS_SAMPLE):
                if insp_cols[idx].button(
                    f"Inspect: {job['original_title']}",
                    key=f"insp_job_{job['job_id']}",
                    width="stretch",
                ):
                    collected_job_inspector_dialog(job)
