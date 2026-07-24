from __future__ import annotations

import streamlit as st

from ai.config import get_settings
from ai.gemini_client import GeminiQuestionService
from database.mongodb import MongoQuestionRepository
from utils.csv_logger import CsvAttemptLogger


@st.cache_resource(show_spinner=False)
def get_services() -> dict:
    settings = get_settings()
    repository = MongoQuestionRepository(settings=settings)
    if repository.is_configured():
        try:
            repository.ensure_indexes()
        except Exception:
            pass

    return {
        "settings": settings,
        "gemini": GeminiQuestionService(settings=settings),
        "repository": repository,
        "csv_logger": CsvAttemptLogger(settings.attempt_log),
    }


def apply_brand_styles() -> None:
    st.markdown(
        """
        <style>
            :root {
                --brand-ink: #153243;
                --brand-sand: #f7f2e8;
                --brand-clay: #d98f5f;
                --brand-teal: #2b7a78;
                --brand-gold: #d6b36a;
            }
            .stApp {
                background:
                    radial-gradient(circle at top left, rgba(214, 179, 106, 0.22), transparent 28%),
                    radial-gradient(circle at top right, rgba(43, 122, 120, 0.16), transparent 24%),
                    linear-gradient(180deg, #fffaf3 0%, #f8f1e4 100%);
                color: var(--brand-ink);
            }
            .hero-panel, .metric-panel {
                background: rgba(255, 255, 255, 0.82);
                border: 1px solid rgba(21, 50, 67, 0.08);
                border-radius: 22px;
                padding: 1.25rem 1.4rem;
                box-shadow: 0 20px 50px rgba(21, 50, 67, 0.08);
                backdrop-filter: blur(6px);
            }
            .hero-title {
                font-size: 2.3rem;
                font-weight: 700;
                letter-spacing: -0.03em;
                margin-bottom: 0.5rem;
            }
            .hero-subtitle {
                color: #38505f;
                font-size: 1.02rem;
                line-height: 1.6;
            }
            .topic-chip {
                display: inline-block;
                margin: 0.2rem 0.35rem 0.2rem 0;
                padding: 0.4rem 0.7rem;
                border-radius: 999px;
                background: rgba(217, 143, 95, 0.12);
                color: #8a4c20;
                font-size: 0.88rem;
                border: 1px solid rgba(217, 143, 95, 0.2);
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_status_strip(settings, gemini, repository) -> None:
    cols = st.columns(3)
    cols[0].metric("Gemini Model", settings.gemini_model)
    cols[1].metric("Gemini Ready", "Yes" if gemini.is_configured() else "No")
    cols[2].metric("Mongo Ready", "Yes" if repository.is_available() else "No")
