"""Application configuration, page registry, and medical blue theme tokens."""

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class PageSpec:
    """Metadata describing a sidebar navigation page."""

    id: str
    icon: str
    label_key: str
    implemented: bool
    phase_label_key: str


APP_NAME = "MediCare AI"
APP_NAME_KN = "MediCare AI"

THEME_COLORS: Dict[str, str] = {
    "primary_blue": "#0F52BA",
    "deep_navy": "#0A2540",
    "accent_blue": "#1D6FE8",
    "soft_ice": "#EDF4FF",
    "page_bg": "#F4F8FF",
    "card_bg": "#FFFFFF",
    "border_blue": "#D5E5FA",
    "text_primary": "#0A2540",
    "text_secondary": "#3B5575",
    "warning_bg": "#FFFBEB",
    "warning_border": "#F59E0B",
    "warning_text": "#92400E",
    "info_bg": "#EFF6FF",
    "info_border": "#3B82F6",
    "info_text": "#1E40AF",
    "success_bg": "#ECFDF5",
    "success_border": "#10B981",
    "success_text": "#065F46",
}

PAGES: List[PageSpec] = [
    PageSpec(
        id="home",
        icon="🏠",
        label_key="nav_home",
        implemented=True,
        phase_label_key="status_ready",
    ),
    PageSpec(
        id="scanner",
        icon="📷",
        label_key="nav_scanner",
        implemented=True,
        phase_label_key="status_ready",
    ),
    PageSpec(
        id="details",
        icon="💊",
        label_key="nav_details",
        implemented=False,
        phase_label_key="status_next",
    ),
    PageSpec(
        id="safety",
        icon="🛡️",
        label_key="nav_safety",
        implemented=False,
        phase_label_key="status_next",
    ),
    PageSpec(
        id="voice",
        icon="🎙️",
        label_key="nav_voice",
        implemented=False,
        phase_label_key="status_next",
    ),
    PageSpec(
        id="reminders",
        icon="⏰",
        label_key="nav_reminders",
        implemented=False,
        phase_label_key="status_next",
    ),
    PageSpec(
        id="caregiver",
        icon="👨‍👩‍👧",
        label_key="nav_caregiver",
        implemented=False,
        phase_label_key="status_next",
    ),
]

PAGE_MAP: Dict[str, PageSpec] = {page.id: page for page in PAGES}
