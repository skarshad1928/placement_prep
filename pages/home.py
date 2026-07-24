from __future__ import annotations

import streamlit as st

from utils.streamlit_support import apply_brand_styles, get_services, render_status_strip


st.set_page_config(page_title="Placement Prep AI | Home", page_icon="🏠", layout="wide")
apply_brand_styles()
services = get_services()
settings = services["settings"]
gemini = services["gemini"]
repository = services["repository"]

st.markdown(
    """
    <div class="hero-panel">
        <div class="hero-title">Study Home</div>
        <div class="hero-subtitle">
            Build momentum with adaptive practice, company-aligned question generation,
            and feedback designed to improve both conceptual depth and solving speed.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
render_status_strip(settings, gemini, repository)

overview_cols = st.columns(2)
overview_cols[0].markdown(
    """
    <div class="metric-panel">
        <h4>How To Use</h4>
        <p>1. Open a practice page from the sidebar.</p>
        <p>2. Pick a topic, target exam pattern, and difficulty mode.</p>
        <p>3. Generate one question at a time, answer it, and review the shortcut and mistakes.</p>
        <p>4. Visit the dashboard to see accuracy and topic trends.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
overview_cols[1].markdown(
    """
    <div class="metric-panel">
        <h4>Adaptive Rules</h4>
        <p>Accuracy above 80% pushes the platform toward harder questions.</p>
        <p>Accuracy below 50% lowers the difficulty to rebuild confidence and consistency.</p>
        <p>Recent topics are fed back into the prompt so Gemini avoids stale repetition.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.info("Use the sidebar to enter Aptitude, Reasoning, Verbal, Coding, or Dashboard modules.")
