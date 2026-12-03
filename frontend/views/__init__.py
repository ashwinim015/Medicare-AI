"""Page view modules for MediCare AI."""

from frontend.views.home import render_home_page
from frontend.views.placeholders import render_placeholder_page
from frontend.views.scanner import render_scanner_page

__all__ = [
    "render_home_page",
    "render_scanner_page",
    "render_placeholder_page",
]
