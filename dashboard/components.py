"""Reusable Streamlit presentation components for Nassau Candy Analytics."""
from __future__ import annotations
import streamlit as st

NAVY = "#14213D"
TEAL = "#168AAD"
GREEN = "#2D6A4F"
GOLD = "#E9A23B"
ROSE = "#B54771"
SLATE = "#5B6573"

def metric_card(label: str, value: str, sub: str = "", accent: str = TEAL) -> None:
    """Render a consistent KPI card using safe, escaped Streamlit text."""
    import html
    st.markdown(
        f'<div class="metric-card" style="border-top:4px solid {accent};">'
        f'<div class="label">{html.escape(str(label))}</div>'
        f'<div class="value">{html.escape(str(value))}</div>'
        f'<div class="sub">{html.escape(str(sub))}</div></div>',
        unsafe_allow_html=True,
    )
