"""1.0 Market Trends — Public Guest Dashboard."""

from __future__ import annotations

import altair as alt
import pandas as pd
import streamlit as st

from data.mock_data import (
    INDUSTRIES,
    LOCATIONS,
    LOCATION_SHARES,
    OCCUPATIONS,
    PERIOD_MULTIPLIERS,
    SKILL_TRENDS_WEEKLY,
    SKILLS_CATALOG,
)
from ui.components import (
    occupation_detail_dialog,
    scope_methodology_dialog,
    skill_cluster_dialog,
)


def _compute_filtered_data(
    occupation_filter: str,
    location_filter: str,
    industry_filter: str,
    period_filter: str,
) -> tuple[list[dict], pd.DataFrame]:
    if occupation_filter == "Test Empty State (0 results)":
        return [], pd.DataFrame()

    mult = PERIOD_MULTIPLIERS.get(period_filter, 1.0) * LOCATION_SHARES.get(location_filter, 1.0)
    if industry_filter != "All Industries":
        mult *= 0.42

    filtered_occ = []
    for occ in OCCUPATIONS:
        if occupation_filter != "All Digital & Tech" and occ["occupation"] != occupation_filter:
            continue
        if industry_filter != "All Industries" and industry_filter not in occ["industries"]:
            continue
        copy_occ = dict(occ)
        copy_occ["ads"] = max(1, int(round(occ["ads"] * mult)))
        filtered_occ.append(copy_occ)

    loc_mult = PERIOD_MULTIPLIERS.get(period_filter, 1.0)
    if occupation_filter != "All Digital & Tech":
        loc_mult *= 0.31
    if industry_filter != "All Industries":
        loc_mult *= 0.42

    loc_rows = []
    for loc in LOCATIONS:
        if location_filter != "All Malaysia" and loc["state"] != location_filter:
            continue
        row = dict(loc)
        row["ads"] = max(1, int(round(loc["ads"] * loc_mult)))
        loc_rows.append(row)

    return filtered_occ, pd.DataFrame(loc_rows)


@st.fragment
def render_market_trends() -> None:
    """Render the public Market Trends interactive workspace."""
    # Defaults for reset button
    filter_defaults = {
        "mt_occ": "All Digital & Tech",
        "mt_loc": "All Malaysia",
        "mt_ind": "All Industries",
        "mt_per": "Last 4 Weeks",
        "mt_skill_view": "Combined (Explicit + Implicit)",
    }
    for k, v in filter_defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

    # Header + More Popover
    h_col1, h_col2 = st.columns([6, 1.2], vertical_alignment="center")
    with h_col1:
        st.markdown(
            '<div class="workspace-kicker">GUEST WORKSPACE · PUBLIC ACCESS (NO LOGIN)</div>'
            '<div class="page-title">Malaysia Digital &amp; Tech Job Market</div>',
            unsafe_allow_html=True,
        )
    with h_col2:
        with st.popover("⋯ More", width="stretch"):
            st.caption("Dataset Actions & Reference")
            export_df = pd.DataFrame(OCCUPATIONS)[
                ["occupation", "masco_code", "ads", "salary_min", "salary_max"]
            ]
            st.download_button(
                "Export Filtered CSV (FR5.9)",
                data=export_df.to_csv(index=False).encode("utf-8"),
                file_name="my_tech_job_market_trends.csv",
                mime="text/csv",
                width="stretch",
                icon=":material/download:",
            )
            if st.button(
                "MASCO / ESCO Scope Note",
                width="stretch",
                icon=":material/menu_book:",
            ):
                scope_methodology_dialog()

    # Filter Bar
    with st.container(border=True):
        f1, f2, f3, f4, f5 = st.columns([1.4, 1.1, 1.1, 1.0, 1.4])
        occ_options = (
            ["All Digital & Tech"]
            + [o["occupation"] for o in OCCUPATIONS]
            + ["Test Empty State (0 results)"]
        )
        occ_filter = f1.selectbox("Occupation", occ_options, key="mt_occ")
        loc_filter = f2.selectbox(
            "Location",
            ["All Malaysia"] + [l["state"] for l in LOCATIONS],
            key="mt_loc",
        )
        ind_filter = f3.selectbox("Industry", INDUSTRIES, key="mt_ind")
        per_filter = f4.selectbox(
            "Period",
            list(PERIOD_MULTIPLIERS.keys()),
            key="mt_per",
        )
        skill_view = f5.selectbox(
            "Skill View",
            ["Combined (Explicit + Implicit)", "Explicit Only", "Implicit Only"],
            key="mt_skill_view",
        )

    filtered_occ, filtered_locs = _compute_filtered_data(
        occ_filter, loc_filter, ind_filter, per_filter
    )

    # Empty State (1.6)
    if not filtered_occ:
        k1, k2, k3 = st.columns(3)
        k1.metric("Unique Tech Job Ads", "0", "MYFutureJobs & JobStreet", border=True)
        k2.metric("Top Demanded Occupation", "No Match", "0% of unique postings", border=True)
        k3.metric("Fastest Rising Skill", "—", "Adjust filters to view trends", border=True)

        with st.container(border=True):
            st.markdown("### No matching job postings found")
            st.write(
                "Try broadening your occupation, location, industry, or time-period filter."
            )
            if st.button("Reset Filters", type="primary", icon=":material/restart_alt:"):
                for k, v in filter_defaults.items():
                    st.session_state[k] = v
                st.rerun()
        return

    # KPI Strip
    total_ads = sum(o["ads"] for o in filtered_occ)
    top_occ = max(filtered_occ, key=lambda x: x["ads"])
    top_share = round((top_occ["ads"] / max(total_ads, 1)) * 100)

    k1, k2, k3 = st.columns(3)
    k1.metric(
        "Unique Tech Job Ads",
        f"{total_ads:,}",
        "MYFutureJobs & JobStreet",
        border=True,
        chart_data=[int(total_ads * r) for r in (0.78, 0.85, 0.92, 1.0)],
        chart_type="area",
    )
    k2.metric(
        "Top Demanded Occupation",
        top_occ["occupation"],
        f"{top_share}% of unique postings",
        border=True,
    )
    k3.metric(
        "Fastest Rising Skill",
        "Python",
        "Increasing (+18%)",
        border=True,
        chart_data=[44, 50, 56, 62],
        chart_type="line",
    )

    # 5 Market Tabs
    tab_occ, tab_skills, tab_loc, tab_salary, tab_compare = st.tabs(
        ["Occupations", "Skills & Trends", "Locations", "Salary", "Compare"]
    )

    # Tab 1.1: Occupations
    with tab_occ:
        with st.container(border=True):
            st.subheader("Demand by Occupation — Bar Chart (MASCO 2020)")
            st.caption("Select a bar on the chart or click Inspect Details to open the Seniority Pie Chart & top skills.")

            occ_df = pd.DataFrame(filtered_occ)
            occ_select = alt.selection_point(name="occ_select", fields=["occupation"])
            occ_chart = (
                alt.Chart(occ_df)
                .mark_bar(cornerRadiusEnd=6, height=28)
                .encode(
                    x=alt.X("ads:Q", title="Unique Job Advertisements"),
                    y=alt.Y("occupation:N", sort="-x", title=None),
                    color=alt.condition(
                        occ_select, alt.value("#2563EB"), alt.value("#93C5FD")
                    ),
                    tooltip=["occupation", "masco_code", alt.Tooltip("ads:Q", title="Unique Ads")],
                )
                .add_params(occ_select)
                .properties(height=max(220, len(occ_df) * 52))
            )
            selection = st.altair_chart(
                occ_chart,
                width="stretch",
                on_select="rerun",
                selection_mode="occ_select",
                key="occ_bar_chart",
            )

            selected_points = (
                selection.get("selection", {}).get("occ_select", [])
                if isinstance(selection, dict)
                else []
            )
            current_sel = selected_points[0].get("occupation") if selected_points else None
            if current_sel != st.session_state.get("_last_chart_occ_sel"):
                st.session_state["_last_chart_occ_sel"] = current_sel
                if current_sel:
                    matched = next((o for o in filtered_occ if o["occupation"] == current_sel), None)
                    if matched:
                        occupation_detail_dialog(matched)

            st.markdown("**Quick Drill-Down (Seniority & Top Skills Modal)**")
            btn_cols = st.columns(min(len(filtered_occ), 5))
            for i, occ in enumerate(filtered_occ):
                with btn_cols[i % len(btn_cols)]:
                    if st.button(
                        f"{occ['occupation']}\n({occ['ads']} ads)",
                        key=f"btn_occ_modal_{occ['occupation']}",
                        width="stretch",
                    ):
                        occupation_detail_dialog(occ)

    # Tab 1.2: Skills & Trends
    with tab_skills:
        with st.container(border=True):
            st.subheader("Weekly Skill Demand Trend — Line Graph (Top 4 Skills)")
            st.caption("Focused on 4 representative trends (FR4.4) to avoid overlapping chart clutter.")

            trend_chart = (
                alt.Chart(SKILL_TRENDS_WEEKLY)
                .mark_line(point=True, strokeWidth=3)
                .encode(
                    x=alt.X("Week:N", sort=["Week 1", "Week 2", "Week 3", "Week 4"], title=None),
                    y=alt.Y("DemandPct:Q", title="Demand (% of Unique Ads)", scale=alt.Scale(domain=[0, 75])),
                    color=alt.Color(
                        "Skill:N",
                        scale=alt.Scale(
                            domain=["Python", "SQL", "Generative AI / LLM", "Legacy PHP"],
                            range=["#2563EB", "#64748B", "#7C3AED", "#DC2626"],
                        ),
                    ),
                    strokeDash=alt.StrokeDash(
                        "Trend:N",
                        scale=alt.Scale(
                            domain=["Increasing", "Stable", "Emerging", "Decreasing"],
                            range=[[1, 0], [5, 3], [2, 2], [8, 4]],
                        ),
                    ),
                    tooltip=["Week", "Skill", "Trend", alt.Tooltip("DemandPct:Q", title="Demand %")],
                )
                .properties(height=280)
            )
            st.altair_chart(trend_chart, width="stretch")

        with st.container(border=True):
            st.subheader("All Extracted Skills (Explicit vs Implicit Breakdown)")
            st.caption(f"Active Skill View: **{skill_view}** — Click any skill's Cluster button for co-occurring skills.")

            for item in SKILLS_CATALOG:
                if skill_view == "Explicit Only":
                    headline_pct = item["explicit_pct"]
                    sub_label = f"{item['explicit_pct']}% explicit"
                elif skill_view == "Implicit Only":
                    headline_pct = item["implicit_pct"]
                    sub_label = f"{item['implicit_pct']}% implicit"
                else:
                    headline_pct = item["combined_pct"]
                    sub_label = f"{item['explicit_pct']}% exp + {item['implicit_pct']}% imp"

                trend_cls = f"trend-{item['trend'].lower()}"
                with st.container(border=True):
                    c1, c2, c3 = st.columns([4, 1.3, 1.5], vertical_alignment="center")
                    c1.markdown(f"**{item['skill']}** · **{headline_pct}%** ({sub_label})")
                    c2.markdown(
                        f'<span class="trend-pill {trend_cls}">{item["trend"]}</span>',
                        unsafe_allow_html=True,
                    )
                    if c3.button(
                        "Co-occurrence & Cluster",
                        key=f"btn_skill_cluster_{item['skill']}",
                        width="stretch",
                    ):
                        skill_cluster_dialog(item)

    # Tab 1.3: Locations
    with tab_loc:
        with st.container(border=True):
            st.subheader("Geographical Distribution Across Malaysia")
            st.caption("Unique tech job postings by Malaysian state / tech hub (FR5.6).")

            loc_col1, loc_col2 = st.columns([1.2, 1.0])
            with loc_col1:
                loc_chart = (
                    alt.Chart(filtered_locs)
                    .mark_bar(cornerRadiusEnd=6, height=32)
                    .encode(
                        x=alt.X("ads:Q", title="Unique Tech Job Ads"),
                        y=alt.Y("state:N", sort="-x", title=None),
                        color=alt.value("#0D9488"),
                        tooltip=["state", "region_tag", alt.Tooltip("ads:Q", title="Unique Ads")],
                    )
                    .properties(height=240)
                )
                st.altair_chart(loc_chart, width="stretch")

                for _, row in filtered_locs.iterrows():
                    st.caption(f"**{row['state']}** ({row['region_tag']}): **{row['ads']:,} ads**")

            with loc_col2:
                map_df = filtered_locs.rename(columns={"lon": "longitude", "lat": "latitude"}).copy()
                map_df["size"] = map_df["ads"] * 120
                st.map(map_df, latitude="latitude", longitude="longitude", size="size", height=280)

    # Tab 1.4: Salary
    with tab_salary:
        with st.container(border=True):
            st.subheader("Annualised Salary Benchmarks (MYR)")
            st.caption("Displayed only where salary disclosures are sufficiently clear (FR4.9 / FR5.8).")

            st.markdown("**Salary Disclosure Coverage (42%)**")
            st.progress(0.42, text="42% disclosed clear MYR range · 58% not disclosed")

            sal_df = pd.DataFrame(filtered_occ)
            sal_chart = (
                alt.Chart(sal_df)
                .mark_bar(cornerRadius=4, height=22)
                .encode(
                    x=alt.X("salary_min:Q", title="Annualized Salary Range (MYR)"),
                    x2="salary_max:Q",
                    y=alt.Y("occupation:N", sort="-x", title=None),
                    color=alt.value("#4F46E5"),
                    tooltip=[
                        "occupation",
                        "masco_code",
                        alt.Tooltip("salary_min:Q", format=",", title="Min MYR"),
                        alt.Tooltip("salary_max:Q", format=",", title="Max MYR"),
                    ],
                )
                .properties(height=max(220, len(sal_df) * 48))
            )
            st.altair_chart(sal_chart, width="stretch")

            sal_table = sal_df[["occupation", "masco_code", "salary_min", "salary_max"]].copy()
            sal_table.columns = ["Occupation", "MASCO 2020", "Min Annual (MYR)", "Max Annual (MYR)"]
            st.dataframe(sal_table, width="stretch", hide_index=True)

    # Tab 1.5: Compare
    with tab_compare:
        with st.container(border=True):
            st.subheader("Compare Two Occupations Side by Side")
            st.caption("Select any two occupational categories to compare demand, salary, seniority, and core skills.")

            occ_names = [o["occupation"] for o in OCCUPATIONS]
            sel_col_a, sel_col_b = st.columns(2)
            occ_a_name = sel_col_a.selectbox("Occupation A", occ_names, index=0, key="cmp_a")
            occ_b_name = sel_col_b.selectbox(
                "Occupation B",
                occ_names,
                index=1 if len(occ_names) > 1 else 0,
                key="cmp_b",
            )

            occ_a = next(o for o in OCCUPATIONS if o["occupation"] == occ_a_name)
            occ_b = next(o for o in OCCUPATIONS if o["occupation"] == occ_b_name)

            col_a, col_b = st.columns(2)
            for col, label, occ in [(col_a, "A", occ_a), (col_b, "B", occ_b)]:
                with col:
                    with st.container(border=True):
                        st.markdown(f"### {label}: {occ['occupation']}")
                        st.caption("MASCO CODE & DEMAND")
                        st.markdown(f"**{occ['ads']:,} unique ads** (`{occ['masco_code']}`)")
                        st.caption("ANNUALIZED SALARY ESTIMATE")
                        st.markdown(f"**MYR {occ['salary_min']:,} – {occ['salary_max']:,}**")
                        st.caption("SENIORITY MIX")
                        st.markdown(
                            " · ".join(f"{k}: **{v}%**" for k, v in occ["seniority"].items())
                        )
                        st.caption("TOP STANDARDIZED SKILLS")
                        st.pills(
                            f"Skills {label}",
                            options=occ["top_skills"],
                            selection_mode="single",
                            label_visibility="collapsed",
                            key=f"cmp_skills_{label}_{occ['occupation']}",
                        )
