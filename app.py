from __future__ import annotations

import streamlit as st

from utils.helpers import PRACTICE_BLUEPRINTS
from utils.streamlit_support import apply_brand_styles, get_services, render_status_strip


st.set_page_config(
    page_title="Placement Prep AI",
    page_icon="🎯",
    layout="wide",
)

apply_brand_styles()
services = get_services()
settings = services["settings"]
gemini = services["gemini"]
repository = services["repository"]

st.markdown(
    """
    <div class="hero-panel">
        <div class="hero-title">Placement Prep AI</div>
        <div class="hero-subtitle">
            An adaptive Streamlit + Gemini preparation workspace for B.Tech students tackling
            GATE General Aptitude and campus placement exams. Generate original questions, track
            performance, and sharpen speed, accuracy, and reasoning with structured AI output.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

render_status_strip(settings, gemini, repository)

st.subheader("Launch Tracks")
link_cols = st.columns(5)
page_map = [
    ("Aptitude", "pages/aptitude.py"),
    ("Reasoning", "pages/reasoning.py"),
    ("Verbal", "pages/verbal.py"),
    ("Coding", "pages/coding.py"),
    ("Dashboard", "pages/dashboard.py"),
]
for column, (label, target) in zip(link_cols, page_map):
    column.page_link(target, label=label, use_container_width=True)

st.subheader("Platform Capabilities")
feature_cols = st.columns(3)
feature_cols[0].markdown(
    """
    <div class="metric-panel">
        <h4>Structured Generation</h4>
        <p>Gemini is constrained with JSON schema output so questions arrive in a predictable, app-safe format.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
feature_cols[1].markdown(
    """
    <div class="metric-panel">
        <h4>Adaptive Difficulty</h4>
        <p>Difficulty shifts upward after strong performance and eases back when accuracy drops below target.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
feature_cols[2].markdown(
    """
    <div class="metric-panel">
        <h4>Persistent Insights</h4>
        <p>Attempts can be stored in MongoDB and mirrored to local CSV logs for resilient practice analytics.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.subheader("Available Practice Modules")
for blueprint in PRACTICE_BLUEPRINTS.values():
    st.markdown(
        f"""
        <div class="metric-panel">
            <strong>{blueprint["title"]}</strong><br/>
            <span>{blueprint["summary"]}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
