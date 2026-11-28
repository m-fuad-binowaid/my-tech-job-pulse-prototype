# MY Tech Job Pulse — Streamlit Prototype

Interactive High-Fi prototype built with **Streamlit 1.58** following the architecture in `Project Design.docx` and the Figma Low-Fi v2 screens.

## Run Locally

```bash
cd "d:\Technical Exploration Notebook\streamlit-prototype"
streamlit run app.py
```

## Figma Screen → Modern Streamlit Mapping

| Figma Section | Streamlit Implementation |
|---|---|
| Top Navbar (`Market Trends`, `Match My Resume`, `Admin Console`) | `st.navigation(..., position="top")` + `st.Page` |
| `⋯ More` Popover (`1.7`) + CSV Export | `st.popover` + `st.download_button` |
| KPI Cards (`1.1`) | `st.metric(..., border=True, chart_data=...)` |
| 5 Market Sub-views (`1.1`–`1.5`) | `st.tabs` + `@st.fragment` |
| Interactive Charts (`1.1`–`1.4`) | `st.altair_chart(..., width="stretch")` + `st.map` |
| Modals (`4.1`–`4.5`) | `@st.dialog` |
| Resume Upload & Session Match (`2.1`–`2.3`) | `st.file_uploader` + `st.progress` + SVG progress ring + `st.session_state` |
| Admin Console (`3.1`–`3.5`) | `st.toggle`, `st.dataframe`, live `Approve/Reject` queue |
