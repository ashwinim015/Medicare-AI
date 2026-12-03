"""Home Dashboard view for MediCare AI."""

import html
import streamlit as st

from frontend.components import (
    render_demo_disclaimer_banner,
    render_info_card,
    render_metric_card,
    render_page_header,
    render_section_heading,
)
from frontend.demo_data import DEMO_PROFILE, DEMO_TODAY_SCHEDULE
from frontend.i18n import SUPPORTED_LANGUAGES, t


def _navigate_to(page_id: str) -> None:
    """Update active page in session state and trigger rerun."""
    st.session_state["current_page"] = page_id
    st.rerun()


def render_home_page(lang: str) -> None:
    """Render the senior-friendly Home Dashboard."""
    profile_name = DEMO_PROFILE["name_kn"] if lang == "kn" else DEMO_PROFILE["name_en"]
    caregiver_name = (
        DEMO_PROFILE["caregiver_kn"] if lang == "kn" else DEMO_PROFILE["caregiver_en"]
    )

    render_page_header(
        title=t("home_greeting", lang, name=profile_name),
        subtitle=t("home_hero_subtitle", lang),
        badge_text=t("home_hero_badge", lang),
    )

    render_demo_disclaimer_banner(lang)

    # Compute demo schedule completion from session state
    taken_map = st.session_state.setdefault("demo_taken_map", {})
    total_doses = len(DEMO_TODAY_SCHEDULE)
    taken_count = sum(1 for item in DEMO_TODAY_SCHEDULE if taken_map.get(item["id"], False))
    scan_count = st.session_state.get("scan_preview_count", 0)

    # Top Summary Metric Cards
    col1, col2, col3 = st.columns(3, gap="medium")
    with col1:
        render_metric_card(
            icon="💊",
            label=t("home_metric_doses_label", lang),
            value=f"{taken_count} / {total_doses}",
            caption=t("home_metric_doses_caption", lang),
            pill_text=t("demo_data_tag", lang),
        )
    with col2:
        render_metric_card(
            icon="📷",
            label=t("home_metric_scans_label", lang),
            value=str(scan_count),
            caption=t("home_metric_scans_caption", lang),
            pill_text=t("demo_data_tag", lang),
        )
    with col3:
        render_metric_card(
            icon="🌐",
            label=t("home_metric_lang_label", lang),
            value=SUPPORTED_LANGUAGES.get(lang, "English"),
            caption=t("home_metric_lang_caption", lang),
        )

    # Quick Actions (2x2 spacious senior-friendly cards)
    render_section_heading(
        t("home_quick_actions_title", lang),
        t("home_quick_actions_sub", lang),
    )

    quick_actions = [
        ("📷", "qa_scan_title", "qa_scan_desc", "qa_scan_btn", "scanner", "status_ready", "success"),
        ("💊", "qa_details_title", "qa_details_desc", "qa_details_btn", "details", "status_next", "blue"),
        ("🎙️", "qa_voice_title", "qa_voice_desc", "qa_voice_btn", "voice", "status_next", "blue"),
        ("⏰", "qa_reminders_title", "qa_reminders_desc", "qa_reminders_btn", "reminders", "status_next", "blue"),
    ]

    for row_start in (0, 2):
        row_cols = st.columns(2, gap="medium")
        for idx, col in enumerate(row_cols):
            icon, title_k, desc_k, btn_k, target_page, badge_k, pill_var = quick_actions[row_start + idx]
            with col:
                render_info_card(
                    icon=icon,
                    title=t(title_k, lang),
                    body=t(desc_k, lang),
                    pill_text=t(badge_k, lang),
                    pill_variant=pill_var,
                )
                btn_type = "primary" if target_page == "scanner" else "secondary"
                if st.button(
                    f"{icon} {t(btn_k, lang)}",
                    key=f"home_qa_{target_page}",
                    use_container_width=True,
                    type=btn_type,
                ):
                    _navigate_to(target_page)

    # Today's Medication Schedule (Interactive Demo Sample)
    render_section_heading(
        t("home_schedule_title", lang),
        t("home_schedule_sub", lang),
    )

    st.progress(taken_count / total_doses if total_doses else 0.0)

    for item in DEMO_TODAY_SCHEDULE:
        item_id = item["id"]
        is_taken = bool(taken_map.get(item_id, False))
        slot = item["slot_kn"] if lang == "kn" else item["slot_en"]
        med_name = item["medicine_kn"] if lang == "kn" else item["medicine_en"]
        instr = item["instruction_kn"] if lang == "kn" else item["instruction_en"]

        badge_text = (
            t("schedule_taken_badge", lang) if is_taken else t("schedule_pending_badge", lang)
        )
        badge_cls = "ms-pill-success" if is_taken else "ms-pill-demo"

        left_col, right_col = st.columns([3, 1.3], gap="medium", vertical_alignment="center")
        with left_col:
            st.markdown(
                f"""
                <div class="ms-schedule-card">
                    <span class="ms-pill {badge_cls}">{html.escape(badge_text)}</span>
                    <div class="ms-schedule-time">{html.escape(slot)}</div>
                    <div class="ms-schedule-med">{html.escape(med_name)}</div>
                    <div class="ms-schedule-note">{html.escape(instr)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with right_col:
            button_label = (
                f"✓ {t('schedule_taken_badge', lang)}"
                if is_taken
                else f"○ {t('schedule_mark_taken', lang)}"
            )
            if st.button(
                button_label,
                key=f"toggle_{item_id}",
                use_container_width=True,
                type="secondary" if is_taken else "primary",
            ):
                taken_map[item_id] = not is_taken
                st.rerun()

    if taken_count > 0:
        if st.button(f"↺ {t('schedule_reset_btn', lang)}", key="reset_demo_schedule"):
            st.session_state["demo_taken_map"] = {}
            st.rerun()

    # Vernacular & Family Support Strip
    render_section_heading(t("home_support_title", lang))
    sup_col1, sup_col2 = st.columns(2, gap="medium")
    with sup_col1:
        render_info_card(
            icon="🗣️",
            title=t("home_voice_card_title", lang),
            body=t("home_voice_card_desc", lang),
            pill_text=t("status_next", lang),
            pill_variant="blue",
        )
    with sup_col2:
        caregiver_body = (
            f"{t('home_caregiver_card_desc', lang)}\n\n"
            f"{t('home_caregiver_status', lang, caregiver=caregiver_name)}"
        )
        render_info_card(
            icon="👨‍👩‍👧",
            title=t("home_caregiver_card_title", lang),
            body=caregiver_body,
            pill_text=t("demo_data_tag", lang),
            pill_variant="demo",
        )
