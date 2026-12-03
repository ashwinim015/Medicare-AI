"""Reusable senior-friendly UI components for MediCare AI."""

import html
import streamlit as st

from frontend.i18n import t


def render_page_header(title: str, subtitle: str, badge_text: str = "") -> None:
    """Render a high-contrast medical blue hero header."""
    badge_html = (
        f'<div class="ms-hero-badge">{html.escape(badge_text)}</div>'
        if badge_text
        else ""
    )
    st.markdown(
        f"""
        <div class="ms-hero">
            {badge_html}
            <h1>{html.escape(title)}</h1>
            <p>{html.escape(subtitle)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_demo_disclaimer_banner(lang: str) -> None:
    """Render a prominent medical safety and demo-data boundary notice."""
    title = html.escape(t("disclaimer_title", lang))
    body = html.escape(t("disclaimer_body", lang))
    tag = html.escape(t("demo_data_tag", lang))
    st.markdown(
        f"""
        <div class="ms-disclaimer">
            <div class="ms-disclaimer-title">⚠️ {title} &nbsp;•&nbsp; {tag}</div>
            <p class="ms-disclaimer-body">{body}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metric_card(
    icon: str,
    label: str,
    value: str,
    caption: str,
    pill_text: str = "",
) -> None:
    """Render a white medical dashboard metric card with optional demo pill."""
    pill_html = (
        f'<span class="ms-pill ms-pill-demo">{html.escape(pill_text)}</span>'
        if pill_text
        else ""
    )
    st.markdown(
        f"""
        <div class="ms-metric-card">
            {pill_html}
            <div class="ms-metric-label">{html.escape(icon)} {html.escape(label)}</div>
            <div class="ms-metric-value">{html.escape(value)}</div>
            <div class="ms-metric-caption">{html.escape(caption)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_heading(title: str, subtitle: str = "") -> None:
    """Render a clean section title with optional supporting description."""
    sub_html = f"<p>{html.escape(subtitle)}</p>" if subtitle else ""
    st.markdown(
        f"""
        <div class="ms-section-head">
            <h2>{html.escape(title)}</h2>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_info_card(
    icon: str,
    title: str,
    body: str,
    pill_text: str = "",
    pill_variant: str = "blue",
) -> None:
    """Render a clean white card with blue top accent and high-contrast typography."""
    pill_cls = {
        "demo": "ms-pill-demo",
        "blue": "ms-pill-blue",
        "success": "ms-pill-success",
    }.get(pill_variant, "ms-pill-blue")

    pill_html = (
        f'<span class="ms-pill {pill_cls}">{html.escape(pill_text)}</span>'
        if pill_text
        else ""
    )
    st.markdown(
        f"""
        <div class="ms-card ms-card-accent">
            {pill_html}
            <div class="ms-card-title">{html.escape(icon)} {html.escape(title)}</div>
            <p class="ms-card-text">{html.escape(body)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
