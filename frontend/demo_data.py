"""Clearly labelled DEMO-ONLY sample data for MediCare AI frontend previews.

Important:
    All entries in this module are synthetic UI demonstration records.
    They do NOT represent verified patient prescriptions or clinical safety checks.
"""

from io import BytesIO
from typing import Dict, List

from PIL import Image, ImageDraw, ImageFont

DEMO_PROFILE: Dict[str, str] = {
    "name_en": "Lakshmi Narayana (Demo Profile)",
    "name_kn": "ಲಕ್ಷ್ಮಿ ನಾರಾಯಣ (ಡೆಮೊ ಪ್ರೊಫೈಲ್)",
    "caregiver_en": "Ananya (Daughter — Demo)",
    "caregiver_kn": "ಅನನ್ಯ (ಮಗಳು — ಡೆಮೊ)",
}

DEMO_TODAY_SCHEDULE: List[Dict[str, str]] = [
    {
        "id": "demo_morning",
        "slot_en": "Morning • 08:30 AM",
        "slot_kn": "ಬೆಳಗ್ಗೆ • 08:30 AM",
        "medicine_en": "Sample Tablet A — 500 mg (Demo Entry)",
        "medicine_kn": "ಮಾದರಿ ಮಾತ್ರೆ A — 500 mg (ಡೆಮೊ)",
        "instruction_en": "Demo timing label: After breakfast with warm water",
        "instruction_kn": "ಡೆಮೊ ಸಮಯ ಸೂಚನೆ: ಬೆಳಗಿನ ಉಪಹಾರದ ನಂತರ ಬೆಚ್ಚಗಿನ ನೀರಿನೊಂದಿಗೆ",
    },
    {
        "id": "demo_afternoon",
        "slot_en": "Afternoon • 01:30 PM",
        "slot_kn": "ಮಧ್ಯಾಹ್ನ • 01:30 PM",
        "medicine_en": "Sample Vitamin Supplement (Demo Entry)",
        "medicine_kn": "ಮಾದರಿ ವಿಟಮಿನ್ ಮಾತ್ರೆ (ಡೆಮೊ)",
        "instruction_en": "Demo timing label: After lunch",
        "instruction_kn": "ಡೆಮೊ ಸಮಯ ಸೂಚನೆ: ಮಧ್ಯಾಹ್ನದ ಊಟದ ನಂತರ",
    },
    {
        "id": "demo_night",
        "slot_en": "Night • 08:30 PM",
        "slot_kn": "ರಾತ್ರಿ • 08:30 PM",
        "medicine_en": "Sample Evening Syrup — 5 ml (Demo Entry)",
        "medicine_kn": "ಮಾದರಿ ಸಂಜೆ ಸಿರಪ್ — 5 ml (ಡೆಮೊ)",
        "instruction_en": "Demo timing label: Before sleep (Use measuring cap)",
        "instruction_kn": "ಡೆಮೊ ಸಮಯ ಸೂಚನೆ: ಮಲಗುವ ಮುನ್ನ (ಅಳತೆ ಮುಚ್ಚಳ ಬಳಸಿ)",
    },
]

DEMO_SCAN_PREVIEW: Dict[str, Dict[str, str]] = {
    "en": {
        "medicine_label": "Sample Tablet Strip — Demo Readout (Not Real OCR)",
        "dosage_form": "Oral Tablet (Demo Placeholder)",
        "timing_hint": "Printed label preview: Check prescription for frequency",
        "kannada_note": (
            "ಡೆಮೊ ಕನ್ನಡ ಸೂಚನೆ: ಇದು ಕೇವಲ ಪರದೆಯ ವಿನ್ಯಾಸದ ಉದಾಹರಣೆಯಾಗಿದೆ. "
            "ನೈಜ ಔಷಧ ಮಾಹಿತಿಗಾಗಿ ಬ್ಯಾಕೆಂಡ್ OCR ಮತ್ತು ವೈದ್ಯರ ಸಲಹೆಯನ್ನು ಬಳಸಿ."
        ),
    },
    "kn": {
        "medicine_label": "ಮಾದರಿ ಮಾತ್ರೆ ಪಟ್ಟಿ — ಡೆಮೊ ಪ್ರದರ್ಶನ (ನೈಜ OCR ಅಲ್ಲ)",
        "dosage_form": "ನುಂಗುವ ಮಾತ್ರೆ (ಡೆಮೊ ಮಾದರಿ)",
        "timing_hint": "ಲೇಬಲ್ ಪೂರ್ವವೀಕ್ಷಣೆ: ಸೇವಿಸುವ ಪ್ರಮಾಣಕ್ಕಾಗಿ ವೈದ್ಯರ ಚೀಟಿಯನ್ನು ನೋಡಿ",
        "kannada_note": (
            "ಇದು ಕೇವಲ UI ವಿನ್ಯಾಸದ ಮಾದರಿಯಾಗಿದೆ. ಯಾವುದೇ ನೈಜ ವೈದ್ಯಕೀಯ ಅಥವಾ ಸುರಕ್ಷತಾ "
            "ನಿರ್ಧಾರವನ್ನು ಈ ಡೆಮೊ ಕಾರ್ಡ್ ತೋರಿಸುವುದಿಲ್ಲ."
        ),
    },
}

PLANNED_PAGE_FEATURES: Dict[str, Dict[str, List[str]]] = {
    "details": {
        "en": [
            "Large-print medicine overview card in English and Kannada",
            "Simple dosage timing & storage tips layout",
            "Read-aloud trigger button connected to Kannada voice module",
        ],
        "kn": [
            "ಇಂಗ್ಲಿಷ್ ಮತ್ತು ಕನ್ನಡದಲ್ಲಿ ದೊಡ್ಡ ಅಕ್ಷರಗಳ ಔಷಧ ಮಾಹಿತಿ ಕಾರ್ಡ್",
            "ಸರಳ ಡೋಸೇಜ್ ಸಮಯ ಮತ್ತು ಸಂಗ್ರಹಣೆ ಸೂಚನೆಗಳ ವಿನ್ಯಾಸ",
            "ಕನ್ನಡ ಧ್ವನಿ ಮಾಡ್ಯೂಲ್‌ಗೆ ಸಂಪರ್ಕಿಸುವ ಓದುವ ಬಟನ್",
        ],
    },
    "safety": {
        "en": [
            "Backend-connected interaction check input form (no fabricated safety verdicts)",
            "Allergy & existing-condition profile selector",
            "Clear pharmacist/doctor escalation banner",
        ],
        "kn": [
            "ಬ್ಯಾಕೆಂಡ್‌ಗೆ ಸಂಪರ್ಕಗೊಳ್ಳುವ ಔಷಧ ಪರಸ್ಪರ ಕ್ರಿಯೆ ಪರಿಶೀಲನೆ ಫಾರ್ಮ್",
            "ಅಲರ್ಜಿ ಮತ್ತು ಆರೋಗ್ಯ ಸ್ಥಿತಿ ಆಯ್ಕೆ ಕಾರ್ಡ್",
            "ವೈದ್ಯರು ಅಥವಾ ಔಷಧಶಾಸ್ತ್ರಜ್ಞರನ್ನು ಸಂಪರ್ಕಿಸುವ ಸ್ಪಷ್ಟ ಸೂಚನೆ",
        ],
    },
    "voice": {
        "en": [
            "Large Kannada microphone & audio playback UI",
            "Quick senior tap-to-ask sample prompt chips",
            "Bilingual transcript display card",
        ],
        "kn": [
            "ಹಿರಿಯರಿಗಾಗಿ ದೊಡ್ಡ ಕನ್ನಡ ಮೈಕ್ರೋಫೋನ್ ಮತ್ತು ಆಡಿಯೋ ಪ್ಲೇಯರ್ UI",
            "ಒಂದು ಸ್ಪರ್ಶದಲ್ಲಿ ಕೇಳಬಹುದಾದ ಮಾದರಿ ಪ್ರಶ್ನೆಗಳು",
            "ಕನ್ನಡ ಮತ್ತು ಇಂಗ್ಲಿಷ್ ಪಠ್ಯ ಪ್ರದರ್ಶನ ಕಾರ್ಡ್",
        ],
    },
    "reminders": {
        "en": [
            "Morning, Afternoon, Evening, and Night reminder cards",
            "Add/edit demo medication reminder form",
            "Senior-friendly high-contrast status indicators",
        ],
        "kn": [
            "ಬೆಳಗ್ಗೆ, ಮಧ್ಯಾಹ್ನ, ಸಂಜೆ ಮತ್ತು ರಾತ್ರಿಯ ಜ್ಞಾಪನೆ ಕಾರ್ಡ್‌ಗಳು",
            "ಹೊಸ ಡೆಮೊ ಔಷಧ ಜ್ಞಾಪನೆ ಸೇರಿಸುವ ಫಾರ್ಮ್",
            "ಹಿರಿಯರಿಗೆ ಸುಲಭವಾಗಿ ಕಾಣುವ ಸ್ಥಿತಿ ಸೂಚಕಗಳು",
        ],
    },
    "caregiver": {
        "en": [
            "Caregiver overview cards with demo adherence summary",
            "Recent scan & reminder timeline (demo records only)",
            "Caregiver contact & emergency info display",
        ],
        "kn": [
            "ಆರೈಕೆದಾರರಿಗಾಗಿ ಡೆಮೊ ಔಷಧ ಪಾಲನೆ ಸಾರಾಂಶ ಕಾರ್ಡ್‌ಗಳು",
            "ಇತ್ತೀಚಿನ ಸ್ಕ್ಯಾನ್ ಮತ್ತು ಜ್ಞಾಪನೆಗಳ ಪಟ್ಟಿ (ಡೆಮೊ ಮಾತ್ರ)",
            "ಆರೈಕೆದಾರರ ಸಂಪರ್ಕ ಮತ್ತು ತುರ್ತು ಮಾಹಿತಿ ಪ್ರದರ್ಶನ",
        ],
    },
}


def generate_demo_medicine_image() -> bytes:
    """Create a synthetic demo medicine strip image in memory for UI testing."""
    width, height = 760, 440
    img = Image.new("RGB", (width, height), color=(240, 246, 255))
    draw = ImageDraw.Draw(img)

    # Outer foil card shape
    draw.rounded_rectangle(
        [(40, 35), (720, 405)],
        radius=28,
        fill=(255, 255, 255),
        outline=(15, 82, 186),
        width=4,
    )

    # Top blue strip header
    draw.rounded_rectangle(
        [(40, 35), (720, 120)],
        radius=24,
        fill=(15, 82, 186),
    )
    draw.rectangle([(40, 95), (720, 120)], fill=(15, 82, 186))

    font_large = ImageFont.load_default()
    draw.text((70, 62), "MEDICARE AI DEMO SAMPLE STRIP (UI TEST ONLY)", fill=(255, 255, 255), font=font_large)

    # Sample blister pockets
    for row_y in (165, 265):
        for col_x in range(95, 650, 115):
            draw.ellipse(
                [(col_x, row_y), (col_x + 68, row_y + 68)],
                fill=(227, 238, 255),
                outline=(59, 130, 246),
                width=3,
            )
            draw.ellipse(
                [(col_x + 14, row_y + 18), (col_x + 54, row_y + 50)],
                fill=(255, 255, 255),
                outline=(147, 197, 253),
                width=2,
            )

    # Bottom synthetic label
    draw.text(
        (70, 360),
        "SAMPLE TABLET A - 500 MG  |  SYNTHETIC DEMO IMAGE  |  NOT A REAL PRODUCT",
        fill=(10, 37, 64),
        font=font_large,
    )

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    return buffer.getvalue()
