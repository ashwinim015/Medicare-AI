"""Senior-friendly, medical blue and white CSS styling for MediCare AI."""

import streamlit as st


def inject_custom_css(large_text_mode: bool = False) -> None:
    """Inject responsive medical blue & white theme CSS into the Streamlit app."""
    base_font = "20px" if large_text_mode else "17px"
    card_title_size = "1.35rem" if large_text_mode else "1.18rem"
    hero_title_size = "2.35rem" if large_text_mode else "2.05rem"
    metric_value_size = "2.15rem" if large_text_mode else "1.85rem"
    button_font_size = "1.12rem" if large_text_mode else "1.02rem"

    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Kannada:wght@400;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        html, body, [class*="css"] {{
            font-family: 'Plus Jakarta Sans', 'Noto Sans Kannada', 'Segoe UI', sans-serif;
            font-size: {base_font};
            color: #0A2540;
        }}

        /* Main container spacing */
        .block-container {{
            padding-top: 1.5rem;
            padding-bottom: 3rem;
            max-width: 1200px;
        }}

        /* Sidebar styling */
        section[data-testid="stSidebar"] {{
            background: linear-gradient(180deg, #F8FBFF 0%, #EAF2FF 100%);
            border-right: 1px solid #CFE0F7;
        }}

        section[data-testid="stSidebar"] .stButton > button {{
            width: 100%;
            text-align: left;
            justify-content: flex-start;
            border-radius: 12px;
            padding: 0.72rem 0.95rem;
            font-size: {button_font_size};
            font-weight: 600;
            border: 1px solid #D6E4F7;
            background-color: #FFFFFF;
            color: #0A2540;
            transition: all 0.18s ease;
            margin-bottom: 0.35rem;
        }}

        section[data-testid="stSidebar"] .stButton > button:hover {{
            border-color: #0F52BA;
            background-color: #EFF6FF;
            color: #0F52BA;
            transform: translateX(2px);
        }}

        section[data-testid="stSidebar"] .stButton > button[kind="primary"] {{
            background: linear-gradient(135deg, #0F52BA 0%, #1D6FE8 100%);
            color: #FFFFFF;
            border: 1px solid #0F52BA;
            box-shadow: 0 4px 12px rgba(15, 82, 186, 0.22);
        }}

        /* Brand card in sidebar */
        .ms-brand-card {{
            background: linear-gradient(135deg, #0A3D8F 0%, #1565C0 100%);
            color: #FFFFFF;
            padding: 1.15rem 1.1rem;
            border-radius: 16px;
            margin-bottom: 1rem;
            box-shadow: 0 8px 20px rgba(10, 61, 143, 0.18);
        }}

        .ms-brand-title {{
            font-size: 1.45rem;
            font-weight: 700;
            margin: 0;
            letter-spacing: -0.01em;
            color: #FFFFFF;
        }}

        .ms-brand-sub {{
            font-size: 0.92rem;
            color: #DBEAFE;
            margin-top: 0.25rem;
            line-height: 1.4;
        }}

        /* Hero Banner */
        .ms-hero {{
            background: linear-gradient(135deg, #0A3D8F 0%, #1565C0 60%, #1E88E5 100%);
            color: #FFFFFF;
            padding: 1.85rem 2rem;
            border-radius: 20px;
            box-shadow: 0 12px 28px rgba(15, 82, 186, 0.18);
            margin-bottom: 1.25rem;
        }}

        .ms-hero-badge {{
            display: inline-block;
            background-color: rgba(255, 255, 255, 0.18);
            border: 1px solid rgba(255, 255, 255, 0.35);
            color: #FFFFFF;
            font-size: 0.85rem;
            font-weight: 700;
            padding: 0.3rem 0.8rem;
            border-radius: 999px;
            margin-bottom: 0.75rem;
            letter-spacing: 0.02em;
        }}

        .ms-hero h1 {{
            color: #FFFFFF;
            font-size: {hero_title_size};
            font-weight: 700;
            margin: 0 0 0.45rem 0;
            line-height: 1.25;
        }}

        .ms-hero p {{
            color: #E8F2FF;
            font-size: 1.05rem;
            margin: 0;
            line-height: 1.6;
            max-width: 820px;
        }}

        /* Disclaimer & Demo Banners */
        .ms-disclaimer {{
            background-color: #FFFBEB;
            border: 1.5px solid #F59E0B;
            border-left: 6px solid #D97706;
            border-radius: 14px;
            padding: 1rem 1.25rem;
            margin-bottom: 1.35rem;
            color: #78350F;
        }}

        .ms-disclaimer-title {{
            font-weight: 700;
            font-size: 1.02rem;
            margin-bottom: 0.25rem;
            color: #92400E;
        }}

        .ms-disclaimer-body {{
            font-size: 0.96rem;
            line-height: 1.55;
            margin: 0;
        }}

        /* Medical White Cards */
        .ms-card {{
            background-color: #FFFFFF;
            border: 1px solid #D5E5FA;
            border-radius: 18px;
            padding: 1.35rem 1.4rem;
            box-shadow: 0 6px 18px rgba(15, 82, 186, 0.06);
            margin-bottom: 1rem;
            height: 100%;
        }}

        .ms-card-accent {{
            border-top: 4px solid #0F52BA;
        }}

        .ms-card-title {{
            font-size: {card_title_size};
            font-weight: 700;
            color: #0A2540;
            margin: 0 0 0.4rem 0;
            line-height: 1.35;
        }}

        .ms-card-text {{
            font-size: 0.98rem;
            color: #3B5575;
            line-height: 1.58;
            margin: 0;
        }}

        /* Metric Cards */
        .ms-metric-card {{
            background-color: #FFFFFF;
            border: 1px solid #D5E5FA;
            border-left: 5px solid #0F52BA;
            border-radius: 16px;
            padding: 1.2rem 1.35rem;
            box-shadow: 0 6px 16px rgba(15, 82, 186, 0.06);
            margin-bottom: 0.8rem;
        }}

        .ms-metric-label {{
            font-size: 0.94rem;
            font-weight: 600;
            color: #3B5575;
            margin-bottom: 0.25rem;
        }}

        .ms-metric-value {{
            font-size: {metric_value_size};
            font-weight: 700;
            color: #0F52BA;
            line-height: 1.2;
            margin-bottom: 0.3rem;
        }}

        .ms-metric-caption {{
            font-size: 0.88rem;
            color: #516B8A;
            line-height: 1.45;
        }}

        /* Status & Demo Pills */
        .ms-pill {{
            display: inline-block;
            padding: 0.24rem 0.7rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.02em;
            margin-bottom: 0.55rem;
        }}

        .ms-pill-demo {{
            background-color: #FEF3C7;
            color: #92400E;
            border: 1px solid #FCD34D;
        }}

        .ms-pill-blue {{
            background-color: #E0EEFF;
            color: #0F52BA;
            border: 1px solid #BFDBFE;
        }}

        .ms-pill-success {{
            background-color: #D1FAE5;
            color: #065F46;
            border: 1px solid #6EE7B7;
        }}

        /* Section Headings */
        .ms-section-head {{
            margin-top: 1.1rem;
            margin-bottom: 0.8rem;
        }}

        .ms-section-head h2 {{
            font-size: 1.45rem;
            font-weight: 700;
            color: #0A2540;
            margin: 0 0 0.2rem 0;
        }}

        .ms-section-head p {{
            font-size: 0.98rem;
            color: #3B5575;
            margin: 0;
        }}

        /* Schedule Row Card */
        .ms-schedule-card {{
            background-color: #FFFFFF;
            border: 1px solid #D5E5FA;
            border-radius: 16px;
            padding: 1.15rem 1.3rem;
            margin-bottom: 0.75rem;
            box-shadow: 0 4px 12px rgba(15, 82, 186, 0.05);
        }}

        .ms-schedule-time {{
            font-size: 1.05rem;
            font-weight: 700;
            color: #0F52BA;
        }}

        .ms-schedule-med {{
            font-size: 1.15rem;
            font-weight: 700;
            color: #0A2540;
            margin-top: 0.15rem;
        }}

        .ms-schedule-note {{
            font-size: 0.95rem;
            color: #3B5575;
            margin-top: 0.2rem;
        }}

        /* Primary Content Buttons */
        .stButton > button {{
            border-radius: 12px;
            font-size: {button_font_size};
            font-weight: 600;
            padding: 0.65rem 1.15rem;
            min-height: 48px;
        }}

        /* File uploader box emphasis */
        div[data-testid="stFileUploader"] section {{
            background-color: #FFFFFF;
            border: 2px dashed #3B82F6;
            border-radius: 16px;
            padding: 1.25rem;
        }}

        /* Responsive adjustments */
        @media (max-width: 768px) {{
            .ms-hero {{
                padding: 1.35rem 1.25rem;
            }}
            .ms-hero h1 {{
                font-size: 1.65rem;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
