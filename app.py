"""Main Streamlit entry point for MediCare AI – Smart Vernacular Medication Assistant."""

import html
import streamlit as st

from frontend.config import APP_NAME, APP_NAME_KN, PAGE_MAP, PAGES
from frontend.i18n import SUPPORTED_LANGUAGES, t
from frontend.styles import inject_custom_css
from frontend.views import (
    render_home_page,
    render_placeholder_page,
    render_scanner_page,
)


def _init_session_state() -> None:
    """Initialize default session state values."""
    if "current_page" not in st.session_state or st.session_state["current_page"] not in PAGE_MAP:
        st.session_state["current_page"] = "home"
    if "language" not in st.session_state or st.session_state["language"] not in SUPPORTED_LANGUAGES:
        st.session_state["language"] = "en"
    if "senior_large_text" not in st.session_state:
        st.session_state["senior_large_text"] = False
    if "scan_preview_count" not in st.session_state:
        st.session_state["scan_preview_count"] = 0
    if "demo_taken_map" not in st.session_state:
        st.session_state["demo_taken_map"] = {}


def _render_sidebar() -> tuple[str, str, bool]:
    """Render sidebar brand card, language selector, accessibility toggle, and navigation."""
    with st.sidebar:
        current_lang = st.session_state["language"]
        brand_title = APP_NAME_KN if current_lang == "kn" else APP_NAME
        tagline = t("app_tagline", current_lang)

        st.markdown(
            f"""
            <div class="ms-brand-card">
                <div class="ms-brand-title">🩺 {html.escape(brand_title)}</div>
                <div class="ms-brand-sub">{html.escape(tagline)}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Language Selector (English / Kannada)
        lang_codes = list(SUPPORTED_LANGUAGES.keys())
        selected_lang = st.radio(
            t("sidebar_lang_label", current_lang),
            options=lang_codes,
            format_func=lambda code: SUPPORTED_LANGUAGES[code],
            index=lang_codes.index(current_lang),
            horizontal=True,
            key="lang_selector_radio",
        )
        if selected_lang != current_lang:
            st.session_state["language"] = selected_lang
            st.rerun()

        # Senior Citizen Extra-Large Text Accessibility Toggle
        large_text = st.toggle(
            t("sidebar_senior_text", selected_lang),
            value=st.session_state["senior_large_text"],
            help=t("sidebar_senior_help", selected_lang),
            key="senior_text_toggle",
        )
        st.session_state["senior_large_text"] = large_text

        st.markdown("---")
        st.markdown(f"**{t('sidebar_nav_title', selected_lang)}**")

        active_page = st.session_state["current_page"]
        for page in PAGES:
            is_active = page.id == active_page
            label = t(page.label_key, selected_lang)
            phase_badge = t(page.phase_label_key, selected_lang)
            button_text = (
                f"{page.icon}  {label}"
                if page.implemented
                else f"{page.icon}  {label} · ({phase_badge})"
            )
            if st.button(
                button_text,
                key=f"nav_btn_{page.id}",
                type="primary" if is_active else "secondary",
                use_container_width=True,
            ):
                if not is_active:
                    st.session_state["current_page"] = page.id
                    st.rerun()

        st.markdown("---")
        st.markdown(
            f"""
            <div style="background:#FFFFFF; border:1px solid #D5E5FA; border-radius:12px; padding:0.85rem;">
                <span class="ms-pill ms-pill-demo">{html.escape(t('sidebar_demo_badge', selected_lang))}</span>
                <p style="font-size:0.85rem; color:#3B5575; margin:0; line-height:1.45;">
                    {html.escape(t('sidebar_footer_note', selected_lang))}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    return st.session_state["current_page"], st.session_state["language"], st.session_state["senior_large_text"]


def main() -> None:
    """Configure and render the MediCare AI Streamlit frontend."""
    st.set_page_config(
        page_title="MediCare AI – Smart Vernacular Medication Assistant",
        page_icon="🩺",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    _init_session_state()
    current_page, lang, large_text_mode = _render_sidebar()
    inject_custom_css(large_text_mode=large_text_mode)

    if current_page == "home":
        render_home_page(lang)
    elif current_page == "scanner":
        render_scanner_page(lang)
    else:
        render_placeholder_page(current_page, lang)


if __name__ == "__main__":
    main()
