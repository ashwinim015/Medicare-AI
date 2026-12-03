"""Medicine Scanner UI view with image upload, camera capture, and demo preview."""

import html
from io import BytesIO
from typing import Optional

from PIL import Image, ImageOps
import streamlit as st

from frontend.components import (
    render_demo_disclaimer_banner,
    render_info_card,
    render_page_header,
    render_section_heading,
)
from frontend.demo_data import DEMO_SCAN_PREVIEW, generate_demo_medicine_image
from frontend.i18n import t


def _format_file_size(num_bytes: int) -> str:
    """Format byte size into a human-readable KB or MB string."""
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def _set_active_image(image_bytes: bytes, filename: str, signature: str) -> None:
    """Store a newly selected image in session state when the source changes."""
    if st.session_state.get("scanner_source_sig") != signature:
        st.session_state["scanner_source_sig"] = signature
        st.session_state["scanner_image_bytes"] = image_bytes
        st.session_state["scanner_image_name"] = filename
        st.session_state["scanner_rotation"] = 0
        st.session_state["scanner_preview_unlocked"] = False
        st.session_state["scan_preview_count"] = st.session_state.get("scan_preview_count", 0) + 1


def _clear_active_image() -> None:
    """Reset scanner image state."""
    for key in (
        "scanner_source_sig",
        "scanner_image_bytes",
        "scanner_image_name",
        "scanner_rotation",
        "scanner_preview_unlocked",
    ):
        st.session_state.pop(key, None)


def _load_pil_image(raw_bytes: bytes, rotation_deg: int) -> Optional[Image.Image]:
    """Open image bytes safely with EXIF orientation and optional rotation."""
    try:
        img = Image.open(BytesIO(raw_bytes))
        img = ImageOps.exif_transpose(img)
        if rotation_deg % 360 != 0:
            img = img.rotate(-rotation_deg, expand=True)
        return img
    except Exception:
        return None


def render_scanner_page(lang: str) -> None:
    """Render the Medicine Scanner page with upload, camera, and demo UI preview."""
    render_page_header(
        title=f"📷 {t('scanner_title', lang)}",
        subtitle=t("scanner_subtitle", lang),
        badge_text=t("scanner_hero_badge", lang),
    )

    render_demo_disclaimer_banner(lang)

    # 3-Step Visual Guidance for Seniors
    render_section_heading(t("scanner_tips_title", lang))
    tip_cols = st.columns(3, gap="medium")
    tips = [
        ("📋", "scanner_tip_1_title", "scanner_tip_1_desc"),
        ("💡", "scanner_tip_2_title", "scanner_tip_2_desc"),
        ("🔎", "scanner_tip_3_title", "scanner_tip_3_desc"),
    ]
    for col, (icon, title_k, desc_k) in zip(tip_cols, tips):
        with col:
            render_info_card(
                icon=icon,
                title=t(title_k, lang),
                body=t(desc_k, lang),
                pill_variant="blue",
            )

    # Image Acquisition Section
    render_section_heading(t("scanner_input_title", lang))
    tab_upload, tab_camera, tab_sample = st.tabs(
        [
            f"📁 {t('scanner_tab_upload', lang)}",
            f"📸 {t('scanner_tab_camera', lang)}",
            f"🧪 {t('scanner_tab_sample', lang)}",
        ]
    )

    with tab_upload:
        uploaded_file = st.file_uploader(
            t("scanner_upload_label", lang),
            type=["png", "jpg", "jpeg", "webp"],
            help=t("scanner_upload_help", lang),
            key="medicine_file_uploader",
        )
        if uploaded_file is not None:
            raw_bytes = uploaded_file.getvalue()
            sig = f"upload:{uploaded_file.name}:{len(raw_bytes)}"
            _set_active_image(raw_bytes, uploaded_file.name, sig)

    with tab_camera:
        camera_photo = st.camera_input(
            t("scanner_camera_label", lang),
            key="medicine_camera_input",
        )
        if camera_photo is not None:
            raw_bytes = camera_photo.getvalue()
            sig = f"camera:{camera_photo.name}:{len(raw_bytes)}"
            _set_active_image(raw_bytes, camera_photo.name, sig)

    with tab_sample:
        st.info(t("scanner_sample_desc", lang))
        if st.button(
            f"🧪 {t('scanner_sample_btn', lang)}",
            key="load_sample_strip_btn",
            type="primary",
        ):
            demo_bytes = generate_demo_medicine_image()
            _set_active_image(
                demo_bytes,
                "medicare_ai_demo_strip_sample.png",
                "sample:medicare_ai_demo_strip_sample.png",
            )
            st.rerun()

    st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)

    # Preview & OCR Integration Panel
    active_bytes = st.session_state.get("scanner_image_bytes")
    active_name = st.session_state.get("scanner_image_name", "medicine_image.png")
    rotation_deg = st.session_state.get("scanner_rotation", 0)

    preview_col, analysis_col = st.columns([1.15, 1], gap="large")

    with preview_col:
        render_section_heading(t("scanner_preview_title", lang))
        if not active_bytes:
            render_info_card(
                icon="🖼️",
                title=t("scanner_no_image_title", lang),
                body=t("scanner_no_image_desc", lang),
                pill_text=t("demo_data_tag", lang),
                pill_variant="demo",
            )
        else:
            pil_img = _load_pil_image(active_bytes, rotation_deg)
            if pil_img is None:
                st.error("Unable to read the selected image file. Please try PNG or JPG.")
            else:
                st.image(pil_img, use_container_width=True)

                width, height = pil_img.size
                img_format = pil_img.format or active_name.split(".")[-1].upper()
                file_size_str = _format_file_size(len(active_bytes))

                st.markdown(
                    f"""
                    <div class="ms-card">
                        <div class="ms-card-text">
                            <strong>{html.escape(t('scanner_meta_name', lang))}:</strong> {html.escape(active_name)}<br/>
                            <strong>{html.escape(t('scanner_meta_dims', lang))}:</strong> {width} × {height} px<br/>
                            <strong>{html.escape(t('scanner_meta_format', lang))}:</strong> {html.escape(str(img_format))}<br/>
                            <strong>{html.escape(t('scanner_meta_size', lang))}:</strong> {html.escape(file_size_str)}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                ctrl_col1, ctrl_col2 = st.columns(2, gap="small")
                with ctrl_col1:
                    if st.button(
                        f"↻ {t('scanner_rotate_btn', lang)}",
                        key="rotate_scanner_img",
                        use_container_width=True,
                    ):
                        st.session_state["scanner_rotation"] = (rotation_deg + 90) % 360
                        st.rerun()
                with ctrl_col2:
                    if st.button(
                        f"✕ {t('scanner_clear_btn', lang)}",
                        key="clear_scanner_img",
                        use_container_width=True,
                    ):
                        _clear_active_image()
                        st.rerun()

    with analysis_col:
        render_section_heading(t("scanner_analysis_title", lang))
        render_info_card(
            icon="🔗",
            title=t("scanner_analysis_title", lang),
            body=t("scanner_analysis_desc", lang),
            pill_text=t("demo_data_tag", lang),
            pill_variant="demo",
        )

        if active_bytes:
            if st.button(
                f"🔍 {t('scanner_analyze_btn', lang)}",
                key="preview_extraction_btn",
                type="primary",
                use_container_width=True,
            ):
                st.session_state["scanner_preview_unlocked"] = True

            if not st.session_state.get("scanner_preview_unlocked", False):
                st.caption(t("scanner_ready_hint", lang))
            else:
                sample = DEMO_SCAN_PREVIEW.get(lang, DEMO_SCAN_PREVIEW["en"])
                st.markdown(
                    f"""
                    <div class="ms-card ms-card-accent">
                        <span class="ms-pill ms-pill-demo">{html.escape(t('scanner_demo_output_badge', lang))}</span>
                        <div class="ms-card-text" style="line-height: 1.75;">
                            <strong>{html.escape(t('scanner_field_medicine', lang))}:</strong><br/>
                            {html.escape(sample['medicine_label'])}<br/><br/>
                            <strong>{html.escape(t('scanner_field_form', lang))}:</strong><br/>
                            {html.escape(sample['dosage_form'])}<br/><br/>
                            <strong>{html.escape(t('scanner_field_timing', lang))}:</strong><br/>
                            {html.escape(sample['timing_hint'])}<br/><br/>
                            <strong>{html.escape(t('scanner_field_kn_note', lang))}:</strong><br/>
                            {html.escape(sample['kannada_note'])}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                st.warning(
                    f"**{t('scanner_field_safety_status', lang)}:** {t('scanner_safety_unverified', lang)}"
                )

                render_info_card(
                    icon="➡️",
                    title=t("scanner_next_steps_title", lang),
                    body=t("scanner_next_steps_desc", lang),
                    pill_text=t("status_next", lang),
                    pill_variant="blue",
                )
