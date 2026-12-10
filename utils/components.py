import streamlit as st


def header():
    st.markdown("""
    <style>
    /* ── Global font: Times New Roman untuk semua teks konten ── */
    html, body,
    [class*="css"],
    .stMarkdown,
    .stMarkdown p,
    .stMarkdown li,
    .stMarkdown div,
    .stTextInput input,
    .stButton button,
    .stDownloadButton button,
    .stLinkButton a,
    div[data-testid="stMetric"],
    div[data-testid="stExpander"],
    .stExpander p,
    .stExpander li {
        font-family: 'Times New Roman', Times, serif !important;
    }

    /* ── Background ── */
    html, body, [class*="css"] {
        background-color: #f0f8ff;
        color: #1a1a2e;
    }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background-color: #01579b !important;
        min-width: 15rem !important;
        max-width: 15rem !important;
        width: 15rem !important;
    }

    section[data-testid="stSidebar"] > div {
        min-width: 15rem !important;
        width: 15rem !important;
    }

    [data-testid="stSidebar"] * {
        color: #ffffff !important;
        font-family: 'Times New Roman', Times, serif !important;
        font-weight: 700 !important;
    }

    [data-testid="stSidebarNav"] a {
        padding: 0.6rem 1rem !important;
        border-radius: 10px !important;
        margin-bottom: 0.25rem !important;
        display: block !important;
        font-size: 1rem !important;
    }

    [data-testid="stSidebarNav"] a:hover {
        background-color: rgba(255,255,255,0.15) !important;
    }

    /* ── Header bar ── */
    .header-bar {
        background-color: #01579b;
        border-radius: 0 0 16px 16px;
        padding: 1.4rem 2rem;
        margin-bottom: 1.8rem;
        color: white;
    }

    .header-title {
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 2.2rem !important;
        font-weight: 900;
        color: #ffffff;
        line-height: 1.1;
        margin-bottom: 0.25rem;
        letter-spacing: -0.01em;
    }

    .header-sub {
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1rem !important;
        color: #b3d9f5;
        font-weight: 600;
        letter-spacing: 0.03em;
    }

    /* ── Cards ── */
    .card {
        background: #ffffff;
        border-radius: 14px;
        padding: 1.4rem 1.8rem;
        border: 1.5px solid #cce5f6;
        margin-bottom: 1.2rem;
        box-shadow: 0 2px 8px rgba(1,87,155,0.06);
    }

    .card-title {
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1.2rem !important;
        font-weight: 800;
        color: #01579b;
        margin-bottom: 0.5rem;
    }

    /* ── Section title ── */
    .section-title {
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1.6rem !important;
        font-weight: 900;
        color: #01579b;
        margin-bottom: 1rem;
        margin-top: 0.5rem;
        text-align: center;
    }

    /* ── Text input ── */
    .stTextInput > div > div > input {
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1.1rem !important;
        padding: 0.9rem 1.1rem !important;
        border-radius: 12px !important;
        border: 2px solid #90caf9 !important;
        background: #ffffff !important;
        color: #1a1a2e !important;
    }

    .stTextInput > div > div > input:focus {
        border-color: #01579b !important;
        box-shadow: 0 0 0 3px rgba(1,87,155,0.12) !important;
    }

    /* ── Buttons ── */
    .stButton > button {
        background-color: #01579b !important;
        color: white !important;
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1.1rem !important;
        font-weight: 800 !important;
        padding: 1rem 2rem !important;
        border-radius: 12px !important;
        border: none !important;
        width: 100% !important;
        text-transform: uppercase !important;
        letter-spacing: 0.04em !important;
        transition: background-color 0.2s ease !important;
    }

    .stButton > button:hover {
        background-color: #0277bd !important;
        transform: translateY(-1px) !important;
    }

    .stDownloadButton > button {
        background-color: #e8f5e9 !important;
        color: #1b5e20 !important;
        border: 2px solid #a5d6a7 !important;
        border-radius: 12px !important;
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1rem !important;
        font-weight: 700 !important;
        padding: 0.75rem !important;
        text-transform: uppercase !important;
    }

    .stLinkButton > a {
        background-color: #0288d1 !important;
        color: white !important;
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1rem !important;
        font-weight: 700 !important;
        padding: 0.75rem 1.2rem !important;
        border-radius: 12px !important;
        border: none !important;
        text-transform: uppercase !important;
    }

    /* ── Metric cards ── */
    div[data-testid="stMetric"] {
        background: #ffffff;
        border: 1.5px solid #cce5f6;
        border-radius: 12px;
        padding: 1rem;
        text-align: center !important;
    }

    div[data-testid="stMetric"] label {
        font-family: 'Times New Roman', Times, serif !important;
        color: #546e7a !important;
        font-size: 0.82rem !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.06em !important;
    }

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        font-family: 'Times New Roman', Times, serif !important;
        color: #01579b !important;
        font-weight: 900 !important;
        font-size: 1.8rem !important;
    }

    div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 0.85rem !important;
    }

    /* ── Divider ── */
    hr {
        border-color: #cce5f6 !important;
    }

    /* ── Alert boxes ── */
    .alert-danger {
        background: #ffebee;
        border: 2px solid #ef9a9a;
        border-radius: 12px;
        padding: 0.6rem 0.9rem;
        color: #b71c1c;
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1rem;
        font-weight: 700;
        margin-bottom: 0.6rem;
        line-height: 1.6;
    }

    .alert-warning {
        background: #fff8e1;
        border: 2px solid #ffe082;
        border-radius: 12px;
        padding: 0.6rem 0.9rem;
        color: #e65100;
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1rem;
        font-weight: 700;
        margin-bottom: 0.6rem;
        line-height: 1.6;
    }

    .alert-success {
        background: #e8f5e9;
        border: 2px solid #a5d6a7;
        border-radius: 12px;
        padding: 0.6rem 0.9rem;
        color: #1b5e20;
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1rem;
        font-weight: 700;
        margin-bottom: 0.6rem;
        line-height: 1.6;
    }

    /* ── Paragraf & list global ── */
    .stMarkdown p,
    .stMarkdown li {
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1rem !important;
        line-height: 1.6 !important;
        text-align: justify !important;
    }

    /* ── Expander ── */
    div[data-testid="stExpander"] summary,
    div[data-testid="stExpander"] p,
    div[data-testid="stExpander"] li {
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1rem !important;
    }

    /* ── Spinner text ── */
    div[data-testid="stSpinner"] p {
        font-family: 'Times New Roman', Times, serif !important;
        font-size: 1rem !important;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="header-bar">
        <div class="header-title">MedanSafe</div>
        <div class="header-sub">Sistem Navigasi Evakuasi Banjir Kota Medan</div>
    </div>
    """, unsafe_allow_html=True)


def footer():
    st.divider()
    st.markdown("""
    <div style="background:#e3f2fd; border-radius:12px; padding:1.2rem 1.8rem;
         text-align:center; border:1.5px solid #cce5f6; margin-top:1rem;">
        <div style="font-family:'Times New Roman',Times,serif; color:#01579b;
                    font-size:1rem; font-weight:700; margin:0; text-align:center;">
            MedanSafe &mdash; Dibuat oleh Bintang Hutagalung &nbsp;|&nbsp; 2026
        </div>
        <div style="font-family:'Times New Roman',Times,serif; color:#546e7a;
                    font-size:0.9rem; margin:0.4rem 0 0 0; text-align:center;">
            Untuk keadaan darurat, hubungi
            <b style="color:#c62828; font-size:1rem;">112</b>
            &nbsp;|&nbsp;
            <a href="mailto:<EMAIL>"
               style="color:#0288d1; text-decoration:none;">
               <EMAIL>
            </a>
        </div>
    </div>
    """, unsafe_allow_html=True)
