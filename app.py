"""MY Tech Job Pulse — Streamlit High-Fi Prototype.

Implements the architecture designed in Project Design.docx and Figma Low-Fi v2
using modern Streamlit 1.58 primitives (st.navigation top bar, @st.dialog,
@st.fragment, st.popover, st.pills, and interactive Altair charts).
"""

from __future__ import annotations

import streamlit as st

from pages.admin_console import render_admin_console
from pages.market_trends import render_market_trends
from pages.resume_match import render_resume_match
from ui.components import inject_global_css

st.set_page_config(
    page_title="MY Tech Job Pulse — Malaysia Job Market Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_global_css()

market_page = st.Page(
    render_market_trends,
    title="Market Trends",
    icon=":material/monitoring:",
    url_path="market-trends",
    default=True,
)
resume_page = st.Page(
    render_resume_match,
    title="Match My Resume",
    icon=":material/description:",
    url_path="match-resume",
)
admin_page = st.Page(
    render_admin_console,
    title="Admin Console",
    icon=":material/admin_panel_settings:",
    url_path="admin-console",
)

current_page = st.navigation(
    [market_page, resume_page, admin_page],
    position="top",
)
current_page.run()
