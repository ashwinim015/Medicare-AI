"""Modular scaffold views for Phase 2 MediCare AI screens."""

import html
import streamlit as st

from frontend.components import (
    render_demo_disclaimer_banner,
    render_page_header,
    render_section_heading,
)
from frontend.config import PAGE_MAP
from frontend.demo_data import PLANNED_PAGE_FEATURES
from frontend.i18n import t


def render_placeholder_page(page_id: str, lang: str) -> None:
    """Render a clean Phase 2 scaffold card for upcoming frontend pages."""
    spec = PAGE_MAP[page_id]
    page_title = f"{spec.icon} {t(spec.label_key, lang)}"

    render_page_header(
        title=page_title,
        subtitle=t("placeholder_notice", lang),
        badge_text=t("placeholder_badge", lang),
    )

    render_demo_disclaimer_banner(lang)

    render_section_heading(t("placeholder_planned_features", lang))

    feature_list = PLANNED_PAGE_FEATURES.get(page_id, {}).get(lang, [])
    bullets_html = "".join(
        f"<li style='margin-bottom: 0.55rem;'>{html.escape(item)}</li>"
        for item in feature_list
    )

    st.markdown(
        f"""
        <div class="ms-card ms-card-accent">
            <span class="ms-pill ms-pill-blue">{html.escape(t('status_next', lang))}</span>
            <div class="ms-card-title">{html.escape(page_title)}</div>
            <ul style="font-size: 1rem; color: #3B5575; padding-left: 1.35rem; margin: 0.6rem 0 0 0;">
                {bullets_html}
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2, gap="medium")
    with col1:
        if st.button(
            f"🏠 {t('placeholder_back_home', lang)}",
            key=f"ph_home_{page_id}",
            use_container_width=True,
            type="primary",
        ):
            st.session_state["current_page"] = "home"
            st.rerun()
    with col2:
        if st.button(
            f"📷 {t('placeholder_go_scanner', lang)}",
            key=f"ph_scan_{page_id}",
            use_container_width=True,
        ):
            st.session_state["current_page"] = "scanner"
            st.rerun()
