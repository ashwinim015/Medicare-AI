"""Bilingual (English and Kannada) localization dictionary and lookup helper."""

from typing import Dict

SUPPORTED_LANGUAGES: Dict[str, str] = {
    "en": "English",
    "kn": "ಕನ್ನಡ (Kannada)",
}

TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "en": {
        # Brand & Sidebar
        "app_tagline": "Smart Vernacular Medication Assistant",
        "sidebar_lang_label": "Language / ಭಾಷೆ",
        "sidebar_senior_text": "Extra-Large Senior Text",
        "sidebar_senior_help": "Increases text and button sizes for easier reading.",
        "sidebar_nav_title": "Navigation",
        "sidebar_demo_badge": "FRONTEND DEMO MODE",
        "sidebar_footer_note": (
            "Demo UI only. Backend AI/OCR modules are separate. "
            "Never rely on demo cards for medical decisions."
        ),
        # Navigation Items
        "nav_home": "Home Dashboard",
        "nav_scanner": "Medicine Scanner",
        "nav_details": "Medicine Details",
        "nav_safety": "Safety Checker",
        "nav_voice": "Kannada Voice Assistant",
        "nav_reminders": "Medicine Reminders",
        "nav_caregiver": "Caregiver Dashboard",
        "status_ready": "Active",
        "status_next": "Phase 2",
        # Shared Disclaimers & Tags
        "demo_data_tag": "DEMO DATA ONLY",
        "disclaimer_title": "Medical & Demo Notice",
        "disclaimer_body": (
            "This interface displays clearly labelled sample demo data for frontend "
            "preview only. No automated medical safety verification or clinical diagnosis "
            "is performed here. Always confirm medicines and dosages with your doctor or pharmacist."
        ),
        # Home Dashboard
        "home_hero_badge": "MediCare AI • Smart Vernacular Medication Assistant",
        "home_greeting": "Welcome to MediCare AI — Namaskara, {name}",
        "home_hero_subtitle": (
            "Clear, large-print medication guidance in English and Kannada. "
            "Scan your medicine strip, review your demo daily schedule, or open voice assistance."
        ),
        "home_metric_doses_label": "Today's Demo Schedule",
        "home_metric_doses_caption": "Sample doses marked taken in this demo session",
        "home_metric_scans_label": "Scanner Previews",
        "home_metric_scans_caption": "Images previewed during this session",
        "home_metric_lang_label": "Active Language",
        "home_metric_lang_caption": "Switch anytime in the left sidebar",
        "home_quick_actions_title": "Quick Actions",
        "home_quick_actions_sub": "Tap any large card below to open the screen you need.",
        "qa_scan_title": "Scan Medicine",
        "qa_scan_desc": "Upload or capture a photo of your tablet strip or syrup bottle.",
        "qa_scan_btn": "Open Scanner",
        "qa_details_title": "Medicine Details",
        "qa_details_desc": "View simple plain-language explanations and usage notes (Phase 2).",
        "qa_details_btn": "Preview Module",
        "qa_voice_title": "Kannada Voice Help",
        "qa_voice_desc": "Listen and ask medication questions in natural Kannada (Phase 2).",
        "qa_voice_btn": "Preview Module",
        "qa_reminders_title": "Medicine Reminders",
        "qa_reminders_desc": "Review morning, afternoon, and night dose alerts (Phase 2).",
        "qa_reminders_btn": "Preview Module",
        "home_schedule_title": "Today's Medication Schedule (Demo Sample)",
        "home_schedule_sub": (
            "Sample UI list to demonstrate senior-friendly dosage cards. "
            "Tap a button to toggle demo completion."
        ),
        "schedule_mark_taken": "Mark Taken (Demo)",
        "schedule_taken_badge": "Marked Taken (Demo)",
        "schedule_pending_badge": "Scheduled (Demo)",
        "schedule_reset_btn": "Reset Demo Schedule",
        "home_support_title": "Vernacular & Family Support",
        "home_voice_card_title": "Kannada Audio Guidance",
        "home_voice_card_desc": (
            "Designed for senior citizens who prefer listening in Kannada rather than "
            "reading small printed leaflets."
        ),
        "home_caregiver_card_title": "Caregiver Peace of Mind",
        "home_caregiver_card_desc": (
            "Family members will be able to review demo adherence logs and reminder alerts "
            "from the Caregiver Dashboard."
        ),
        "home_caregiver_status": "Demo Profile Connected: {caregiver}",
        # Medicine Scanner Page
        "scanner_hero_badge": "Image Upload & Preview UI",
        "scanner_title": "Medicine Scanner",
        "scanner_subtitle": (
            "Upload a clear photo of a medicine strip, bottle, or prescription box "
            "to preview how MediCare AI prepares it for vernacular analysis."
        ),
        "scanner_tips_title": "How to Take a Clear Photo (3 Easy Steps)",
        "scanner_tip_1_title": "1. Place Flat",
        "scanner_tip_1_desc": "Lay the tablet strip or bottle on a steady, flat table.",
        "scanner_tip_2_title": "2. Bright Light",
        "scanner_tip_2_desc": "Use good room light and avoid harsh flash glare on foil.",
        "scanner_tip_3_title": "3. Show Name Clearly",
        "scanner_tip_3_desc": "Keep the printed medicine name facing up and readable.",
        "scanner_input_title": "Select or Upload Medicine Image",
        "scanner_tab_upload": "Upload Photo",
        "scanner_tab_camera": "Use Camera",
        "scanner_tab_sample": "Try Demo Strip",
        "scanner_upload_label": "Choose a medicine image (PNG, JPG, JPEG, WEBP)",
        "scanner_upload_help": "Large clear photos work best. Max file size follows Streamlit limits.",
        "scanner_camera_label": "Capture a photo using your device camera",
        "scanner_sample_desc": (
            "Do not have a medicine photo nearby? Load a safe, synthetic demo blister-pack "
            "image to test the Medicine Scanner UI immediately."
        ),
        "scanner_sample_btn": "Load Sample Demo Medicine Image",
        "scanner_preview_title": "Uploaded Image Preview",
        "scanner_no_image_title": "No image selected yet",
        "scanner_no_image_desc": (
            "Upload a photo above, use your camera, or click 'Load Sample Demo Medicine Image' "
            "to see the preview and UI flow."
        ),
        "scanner_rotate_btn": "Rotate 90° Right",
        "scanner_clear_btn": "Clear Image",
        "scanner_meta_name": "File Name",
        "scanner_meta_dims": "Dimensions",
        "scanner_meta_format": "Format",
        "scanner_meta_size": "File Size",
        "scanner_analysis_title": "OCR & Vernacular Preview Panel",
        "scanner_analysis_desc": (
            "When integrated with the backend team's OCR and AI modules, this panel will "
            "send the uploaded image for text extraction. Currently, only a clearly labelled "
            "UI demo preview is shown — no fake medical safety result is generated."
        ),
        "scanner_analyze_btn": "Preview Extraction UI (Demo Only)",
        "scanner_ready_hint": "Click the button above after loading an image to preview the output layout.",
        "scanner_demo_output_badge": "UI DEMO PREVIEW — NOT REAL OCR OR MEDICAL ADVICE",
        "scanner_field_medicine": "Sample Readout Label (Demo)",
        "scanner_field_form": "Dosage Form (Demo)",
        "scanner_field_timing": "Sample Display Hint (Demo)",
        "scanner_field_kn_note": "Kannada Explanation Preview (Demo)",
        "scanner_field_safety_status": "Safety Verification Status",
        "scanner_safety_unverified": (
            "Not Checked in Frontend Demo — Connect backend Safety Checker & consult a doctor/pharmacist."
        ),
        "scanner_next_steps_title": "Next Step in Full Flow",
        "scanner_next_steps_desc": (
            "In Phase 2, confirmed scan output will route directly to Medicine Details and "
            "the backend-connected Safety Checker."
        ),
        # Placeholder Pages
        "placeholder_badge": "Scheduled Frontend Module",
        "placeholder_notice": (
            "This page is part of the 7-screen MediCare AI navigation architecture and will be "
            "implemented in the next build phase. Home Dashboard and Medicine Scanner are live now."
        ),
        "placeholder_planned_features": "Planned Frontend Components",
        "placeholder_back_home": "Back to Home Dashboard",
        "placeholder_go_scanner": "Open Medicine Scanner",
    },
    "kn": {
        # Brand & Sidebar
        "app_tagline": "ಸ್ಮಾರ್ಟ್ ಕನ್ನಡ ಔಷಧ ಸಹಾಯಕ",
        "sidebar_lang_label": "ಭಾಷೆ / Language",
        "sidebar_senior_text": "ಹಿರಿಯರಿಗಾಗಿ ದೊಡ್ಡ ಅಕ್ಷರಗಳು",
        "sidebar_senior_help": "ಸುಲಭವಾಗಿ ಓದಲು ಅಕ್ಷರಗಳು ಮತ್ತು ಬಟನ್‌ಗಳನ್ನು ದೊಡ್ಡದಾಗಿಸುತ್ತದೆ.",
        "sidebar_nav_title": "ಮುಖ್ಯ ಮೆನು",
        "sidebar_demo_badge": "ಮುಂಭಾಗದ ಡೆಮೊ ಆವೃತ್ತಿ",
        "sidebar_footer_note": (
            "ಇದು ಕೇವಲ ಡೆಮೊ UI ಮಾತ್ರ. ಬ್ಯಾಕೆಂಡ್ AI/OCR ಭಾಗಗಳು ಪ್ರತ್ಯೇಕವಾಗಿವೆ. "
            "ವೈದ್ಯಕೀಯ ನಿರ್ಧಾರಗಳಿಗೆ ಡೆಮೊ ಕಾರ್ಡ್‌ಗಳನ್ನು ಅವಲಂಬಿಸಬೇಡಿ."
        ),
        # Navigation Items
        "nav_home": "ಮುಖಪುಟ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
        "nav_scanner": "ಔಷಧ ಸ್ಕ್ಯಾನರ್",
        "nav_details": "ಔಷಧದ ವಿವರಗಳು",
        "nav_safety": "ಸುರಕ್ಷತಾ ಪರಿಶೀಲನೆ",
        "nav_voice": "ಕನ್ನಡ ಧ್ವನಿ ಸಹಾಯಕ",
        "nav_reminders": "ಔಷಧ ಜ್ಞಾಪನೆಗಳು",
        "nav_caregiver": "ಆರೈಕೆದಾರರ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
        "status_ready": "ಸಕ್ರಿಯ",
        "status_next": "ಹಂತ 2",
        # Shared Disclaimers & Tags
        "demo_data_tag": "ಡೆಮೊ ಮಾಹಿತಿ ಮಾತ್ರ",
        "disclaimer_title": "ವೈದ್ಯಕೀಯ ಮತ್ತು ಡೆಮೊ ಸೂಚನೆ",
        "disclaimer_body": (
            "ಈ ಪರದೆಯಲ್ಲಿ ಕಾಣುವ ಮಾಹಿತಿಯು ಕೇವಲ UI ಪ್ರದರ್ಶನಕ್ಕಾಗಿ ಇರುವ ಮಾದರಿ (Demo) ಡೇಟಾ ಆಗಿದೆ. "
            "ಇಲ್ಲಿ ಯಾವುದೇ ನೈಜ ವೈದ್ಯಕೀಯ ಸುರಕ್ಷತಾ ಪರಿಶೀಲನೆ ಅಥವಾ ರೋಗನಿರ್ಣಯ ನಡೆಯುವುದಿಲ್ಲ. "
            "ಯಾವುದೇ ಔಷಧ ಸೇವಿಸುವ ಮೊದಲು ದಯವಿಟ್ಟು ನಿಮ್ಮ ವೈದ್ಯರು ಅಥವಾ ಔಷಧಶಾಸ್ತ್ರಜ್ಞರನ್ನು ಸಂಪರ್ಕಿಸಿ."
        ),
        # Home Dashboard
        "home_hero_badge": "MediCare AI • ಸ್ಮಾರ್ಟ್ ಕನ್ನಡ ಔಷಧ ಸಹಾಯಕ",
        "home_greeting": "MediCare AI ಗೆ ಸ್ವಾಗತ — ನಮಸ್ಕಾರ, {name}",
        "home_hero_subtitle": (
            "ಕನ್ನಡ ಮತ್ತು ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ ಸರಳ ಹಾಗೂ ದೊಡ್ಡ ಅಕ್ಷರಗಳ ಔಷಧ ಮಾರ್ಗದರ್ಶನ. "
            "ನಿಮ್ಮ ಔಷಧ ಪಟ್ಟಿಯನ್ನು ಸ್ಕ್ಯಾನ್ ಮಾಡಿ ಅಥವಾ ಇಂದಿನ ಡೆಮೊ ವೇಳಾಪಟ್ಟಿಯನ್ನು ನೋಡಿ."
        ),
        "home_metric_doses_label": "ಇಂದಿನ ಡೆಮೊ ವೇಳಾಪಟ್ಟಿ",
        "home_metric_doses_caption": "ಈ ಡೆಮೊ ಸೆಷನ್‌ನಲ್ಲಿ ಗುರುತಿಸಲಾದ ಮಾದರಿ ಡೋಸ್‌ಗಳು",
        "home_metric_scans_label": "ಸ್ಕ್ಯಾನರ್ ಪೂರ್ವವೀಕ್ಷಣೆ",
        "home_metric_scans_caption": "ಈ ಸೆಷನ್‌ನಲ್ಲಿ ವೀಕ್ಷಿಸಿದ ಔಷಧ ಚಿತ್ರಗಳು",
        "home_metric_lang_label": "ಆಯ್ಕೆ ಮಾಡಿದ ಭಾಷೆ",
        "home_metric_lang_caption": "ಎಡಭಾಗದ ಮೆನುವಿನಲ್ಲಿ ಯಾವಾಗ ಬೇಕಾದರೂ ಬದಲಾಯಿಸಿ",
        "home_quick_actions_title": "ತ್ವರಿತ ಆಯ್ಕೆಗಳು",
        "home_quick_actions_sub": "ಬೇಕಾದ ಪರದೆಯನ್ನು ತೆರೆಯಲು ಕೆಳಗಿನ ದೊಡ್ಡ ಕಾರ್ಡ್ ಅನ್ನು ಒತ್ತಿರಿ.",
        "qa_scan_title": "ಔಷಧ ಸ್ಕ್ಯಾನ್ ಮಾಡಿ",
        "qa_scan_desc": "ನಿಮ್ಮ ಮಾತ್ರೆ ಪಟ್ಟಿ ಅಥವಾ ಸಿರಪ್ ಬಾಟಲಿಯ ಫೋಟೋ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ.",
        "qa_scan_btn": "ಸ್ಕ್ಯಾನರ್ ತೆರೆಯಿರಿ",
        "qa_details_title": "ಔಷಧದ ವಿವರಗಳು",
        "qa_details_desc": "ಸರಳ ಭಾಷೆಯಲ್ಲಿ ಔಷಧದ ಮಾಹಿತಿ ಮತ್ತು ಬಳಕೆಯ ಸೂಚನೆಗಳು (ಹಂತ 2).",
        "qa_details_btn": "ವೀಕ್ಷಿಸಿ",
        "qa_voice_title": "ಕನ್ನಡ ಧ್ವನಿ ಸಹಾಯ",
        "qa_voice_desc": "ಕನ್ನಡದಲ್ಲಿ ಔಷಧದ ಬಗ್ಗೆ ಕೇಳಿ ಮತ್ತು ಧ್ವನಿ ಮಾರ್ಗದರ್ಶನ ಪಡೆಯಿರಿ (ಹಂತ 2).",
        "qa_voice_btn": "ವೀಕ್ಷಿಸಿ",
        "qa_reminders_title": "ಔಷಧ ಜ್ಞಾಪನೆಗಳು",
        "qa_reminders_desc": "ಬೆಳಗ್ಗೆ, ಮಧ್ಯಾಹ್ನ ಮತ್ತು ರಾತ್ರಿಯ ಔಷಧ ಸಮಯವನ್ನು ನೋಡಿ (ಹಂತ 2).",
        "qa_reminders_btn": "ವೀಕ್ಷಿಸಿ",
        "home_schedule_title": "ಇಂದಿನ ಔಷಧ ವೇಳಾಪಟ್ಟಿ (ಡೆಮೊ ಮಾದರಿ)",
        "home_schedule_sub": (
            "ಹಿರಿಯರಿಗೆ ಸುಲಭವಾಗಿ ಕಾಣುವಂತೆ ವಿನ್ಯಾಸಗೊಳಿಸಿದ ಮಾದರಿ ಪಟ್ಟಿ. "
            "ಡೆಮೊ ಸ್ಥಿತಿಯನ್ನು ಬದಲಾಯಿಸಲು ಬಟನ್ ಒತ್ತಿರಿ."
        ),
        "schedule_mark_taken": "ತೆಗೆದುಕೊಂಡೆ ಎಂದು ಗುರುತಿಸಿ (ಡೆಮೊ)",
        "schedule_taken_badge": "ತೆಗೆದುಕೊಳ್ಳಲಾಗಿದೆ (ಡೆಮೊ)",
        "schedule_pending_badge": "ನಿಗದಿತ ಸಮಯ (ಡೆಮೊ)",
        "schedule_reset_btn": "ಡೆಮೊ ವೇಳಾಪಟ್ಟಿ ಮರುಹೊಂದಿಸಿ",
        "home_support_title": "ಕನ್ನಡ ಮತ್ತು ಕುಟುಂಬದ ಬೆಂಬಲ",
        "home_voice_card_title": "ಕನ್ನಡ ಧ್ವನಿ ಮಾರ್ಗದರ್ಶನ",
        "home_voice_card_desc": (
            "ಸಣ್ಣ ಅಕ್ಷರಗಳನ್ನು ಓದಲು ಕಷ್ಟಪಡುವ ಹಿರಿಯ ನಾಗರಿಕರಿಗಾಗಿ ಕನ್ನಡ ಧ್ವನಿ ಸಹಾಯವನ್ನು "
            "ವಿನ್ಯಾಸಗೊಳಿಸಲಾಗಿದೆ."
        ),
        "home_caregiver_card_title": "ಆರೈಕೆದಾರರ ನೆಮ್ಮದಿ",
        "home_caregiver_card_desc": (
            "ಕುಟುಂಬದ ಸದಸ್ಯರು ಆರೈಕೆದಾರರ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ಮೂಲಕ ಡೆಮೊ ಔಷಧ ವೇಳಾಪಟ್ಟಿ ಮತ್ತು "
            "ಜ್ಞಾಪನೆಗಳನ್ನು ವೀಕ್ಷಿಸಬಹುದು."
        ),
        "home_caregiver_status": "ಡೆಮೊ ಪ್ರೊಫೈಲ್ ಸಂಪರ್ಕಿತವಾಗಿದೆ: {caregiver}",
        # Medicine Scanner Page
        "scanner_hero_badge": "ಚಿತ್ರ ಅಪ್‌ಲೋಡ್ ಮತ್ತು ಪೂರ್ವವೀಕ್ಷಣೆ",
        "scanner_title": "ಔಷಧ ಸ್ಕ್ಯಾನರ್",
        "scanner_subtitle": (
            "ಮಾತ್ರೆ ಪಟ್ಟಿ ಅಥವಾ ಔಷಧ ಬಾಟಲಿಯ ಸ್ಪಷ್ಟ ಫೋಟೋವನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ "
            "ಮುಂದಿನ ಹಂತದ ವಿಶ್ಲೇಷಣೆಗೆ ಸಿದ್ಧಪಡಿಸಿ."
        ),
        "scanner_tips_title": "ಸ್ಪಷ್ಟ ಫೋಟೋ ತೆಗೆಯಲು 3 ಸುಲಭ ಹಂತಗಳು",
        "scanner_tip_1_title": "1. ಸಮತಟ್ಟಾಗಿ ಇಡಿ",
        "scanner_tip_1_desc": "ಮಾತ್ರೆ ಪಟ್ಟಿ ಅಥವಾ ಬಾಟಲಿಯನ್ನು ಮೇಜಿನ ಮೇಲೆ ಸ್ಥಿರವಾಗಿ ಇರಿಸಿ.",
        "scanner_tip_2_title": "2. ಉತ್ತಮ ಬೆಳಕು",
        "scanner_tip_2_desc": "ಕೋಣೆಯ ಬೆಳಕು ಚೆನ್ನಾಗಿರಲಿ; ಹೊಳೆಯುವ ಫ್ಲ್ಯಾಶ್ ಪ್ರತಿಫಲನವನ್ನು ತಪ್ಪಿಸಿ.",
        "scanner_tip_3_title": "3. ಹೆಸರು ಸ್ಪಷ್ಟವಾಗಿರಲಿ",
        "scanner_tip_3_desc": "ಔಷಧದ ಹೆಸರು ಮೇಲ್ಮುಖವಾಗಿ ಓದಲು ಸ್ಪಷ್ಟವಾಗಿ ಕಾಣುವಂತೆ ಇಡಿ.",
        "scanner_input_title": "ಔಷಧದ ಚಿತ್ರವನ್ನು ಆಯ್ಕೆಮಾಡಿ ಅಥವಾ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ",
        "scanner_tab_upload": "ಫೋಟೋ ಅಪ್‌ಲೋಡ್",
        "scanner_tab_camera": "ಕ್ಯಾಮೆರಾ ಬಳಸಿ",
        "scanner_tab_sample": "ಡೆಮೊ ಚಿತ್ರ ಬಳಸಿ",
        "scanner_upload_label": "ಔಷಧದ ಚಿತ್ರವನ್ನು ಆಯ್ಕೆಮಾಡಿ (PNG, JPG, JPEG, WEBP)",
        "scanner_upload_help": "ಸ್ಪಷ್ಟ ಮತ್ತು ದೊಡ್ಡ ಚಿತ್ರಗಳು ಉತ್ತಮವಾಗಿರುತ್ತವೆ.",
        "scanner_camera_label": "ನಿಮ್ಮ ಸಾಧನದ ಕ್ಯಾಮೆರಾ ಮೂಲಕ ಫೋಟೋ ತೆಗೆಯಿರಿ",
        "scanner_sample_desc": (
            "ಈಗ ನಿಮ್ಮ ಬಳಿ ಔಷಧದ ಫೋಟೋ ಇಲ್ಲದಿದ್ದರೆ, ಸ್ಕ್ಯಾನರ್ ಪರದೆಯನ್ನು ಪರೀಕ್ಷಿಸಲು "
            "ಸುರಕ್ಷಿತ ಮಾದರಿ (Demo) ಚಿತ್ರವನ್ನು ಲೋಡ್ ಮಾಡಿ."
        ),
        "scanner_sample_btn": "ಮಾದರಿ ಡೆಮೊ ಔಷಧ ಚಿತ್ರ ಲೋಡ್ ಮಾಡಿ",
        "scanner_preview_title": "ಅಪ್‌ಲೋಡ್ ಮಾಡಿದ ಚಿತ್ರದ ಪೂರ್ವವೀಕ್ಷಣೆ",
        "scanner_no_image_title": "ಇನ್ನೂ ಯಾವುದೇ ಚಿತ್ರ ಆಯ್ಕೆಯಾಗಿಲ್ಲ",
        "scanner_no_image_desc": (
            "ಮೇಲಿನ ಆಯ್ಕೆಯ ಮೂಲಕ ಫೋಟೋ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ ಅಥವಾ 'ಮಾದರಿ ಡೆಮೊ ಔಷಧ ಚಿತ್ರ ಲೋಡ್ ಮಾಡಿ' "
            "ಬಟನ್ ಒತ್ತಿರಿ."
        ),
        "scanner_rotate_btn": "90° ಬಲಕ್ಕೆ ತಿರುಗಿಸಿ",
        "scanner_clear_btn": "ಚಿತ್ರ ತೆರವುಗೊಳಿಸಿ",
        "scanner_meta_name": "ಫೈಲ್ ಹೆಸರು",
        "scanner_meta_dims": "ಅಳತೆ (Resolution)",
        "scanner_meta_format": "ಸ್ವರೂಪ (Format)",
        "scanner_meta_size": "ಫೈಲ್ ಗಾತ್ರ",
        "scanner_analysis_title": "OCR ಮತ್ತು ಕನ್ನಡ ಮಾರ್ಗದರ್ಶನ ಪೂರ್ವವೀಕ್ಷಣೆ",
        "scanner_analysis_desc": (
            "ಬ್ಯಾಕೆಂಡ್ ತಂಡದ OCR ಮತ್ತು AI ಮಾಡ್ಯೂಲ್‌ಗಳೊಂದಿಗೆ ಜೋಡಿಸಿದಾಗ, ಈ ಭಾಗವು ಚಿತ್ರದಿಂದ "
            "ಮಾಹಿತಿಯನ್ನು ಪಡೆಯುತ್ತದೆ. ಪ್ರಸ್ತುತ ಇದು ಕೇವಲ ಡೆಮೊ ಪೂರ್ವವೀಕ್ಷಣೆಯನ್ನು ಮಾತ್ರ ತೋರಿಸುತ್ತದೆ — "
            "ಯಾವುದೇ ನಕಲಿ ಸುರಕ್ಷತಾ ಫಲಿತಾಂಶವನ್ನು ತೋರಿಸುವುದಿಲ್ಲ."
        ),
        "scanner_analyze_btn": "ಸ್ಕ್ಯಾನ್ ವಿನ್ಯಾಸವನ್ನು ವೀಕ್ಷಿಸಿ (ಡೆಮೊ ಮಾತ್ರ)",
        "scanner_ready_hint": "ಚಿತ್ರ ಲೋಡ್ ಮಾಡಿದ ನಂತರ ಮೇಲಿನ ಬಟನ್ ಒತ್ತಿರಿ.",
        "scanner_demo_output_badge": "UI ಡೆಮೊ ಪೂರ್ವವೀಕ್ಷಣೆ — ನೈಜ OCR ಅಥವಾ ವೈದ್ಯಕೀಯ ಸಲಹೆ ಅಲ್ಲ",
        "scanner_field_medicine": "ಮಾದರಿ ಓದುವಿಕೆ ಹೆಸರು (ಡೆಮೊ)",
        "scanner_field_form": "ಔಷಧದ ರೂಪ (ಡೆಮೊ)",
        "scanner_field_timing": "ಮಾದರಿ ಸಮಯ ಸೂಚನೆ (ಡೆಮೊ)",
        "scanner_field_kn_note": "ಕನ್ನಡ ವಿವರಣೆಯ ಪೂರ್ವವೀಕ್ಷಣೆ (ಡೆಮೊ)",
        "scanner_field_safety_status": "ಸುರಕ್ಷತಾ ಪರಿಶೀಲನೆ ಸ್ಥಿತಿ",
        "scanner_safety_unverified": (
            "ಮುಂಭಾಗದ ಡೆಮೊದಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ — ಬ್ಯಾಕೆಂಡ್ ಪರಿಶೀಲನೆ ಹಾಗೂ ವೈದ್ಯರ ಸಲಹೆ ಅಗತ್ಯವಿದೆ."
        ),
        "scanner_next_steps_title": "ಮುಂದಿನ ಹಂತ",
        "scanner_next_steps_desc": (
            "ಹಂತ 2 ರಲ್ಲಿ, ಸ್ಕ್ಯಾನ್ ಮಾಡಿದ ವಿವರಗಳು ಔಷಧದ ವಿವರಗಳು ಮತ್ತು ಸುರಕ್ಷತಾ ಪರಿಶೀಲನೆಗೆ "
            "ಸಂಪರ್ಕಗೊಳ್ಳಲಿವೆ."
        ),
        # Placeholder Pages
        "placeholder_badge": "ಮುಂದಿನ ಹಂತದ ಮಾಡ್ಯೂಲ್",
        "placeholder_notice": (
            "ಈ ಪುಟವು MediCare AI ನ 7-ಪುಟಗಳ ವಿನ್ಯಾಸದ ಭಾಗವಾಗಿದ್ದು ಮುಂದಿನ ಹಂತದಲ್ಲಿ "
            "ಸಂಪೂರ್ಣವಾಗಿ ನಿರ್ಮಿಸಲಾಗುವುದು. ಪ್ರಸ್ತುತ ಮುಖಪುಟ ಮತ್ತು ಔಷಧ ಸ್ಕ್ಯಾನರ್ ಸಕ್ರಿಯವಾಗಿವೆ."
        ),
        "placeholder_planned_features": "ಯೋಜಿತ ವೈಶಿಷ್ಟ್ಯಗಳು",
        "placeholder_back_home": "ಮುಖಪುಟಕ್ಕೆ ಹಿಂತಿರುಗಿ",
        "placeholder_go_scanner": "ಔಷಧ ಸ್ಕ್ಯಾನರ್ ತೆರೆಯಿರಿ",
    },
}


def t(key: str, lang: str = "en", **kwargs: str) -> str:
    """Return localized string for `key` in `lang`, falling back to English."""
    lang_dict = TRANSLATIONS.get(lang, TRANSLATIONS["en"])
    text = lang_dict.get(key, TRANSLATIONS["en"].get(key, key))
    if kwargs:
        return text.format(**kwargs)
    return text
