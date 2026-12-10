import streamlit as st


def inject_global_css():
    st.markdown(
        """
        <style>
        html, body, [class*="css"], .stMarkdown, .stButton button,
        .stDownloadButton button, .stTextInput input, .stSelectbox,
        .stSlider, div[data-testid="stMetric"] {
            font-family: 'Times New Roman', Times, serif !important;
        }
        [data-testid="stSidebar"] { background:#01579b !important; }
        [data-testid="stSidebar"] * { color:white !important; font-family:'Times New Roman',Times,serif !important; }
        .header-bar { background:#01579b; color:white; padding:1.2rem 1.5rem; border-radius:0 0 14px 14px; margin-bottom:1.2rem; }
        .header-title { font-size:2rem; font-weight:900; }
        .header-sub { font-size:0.98rem; opacity:.88; margin-top:.2rem; }
        .section-title { font-size:1.55rem; font-weight:900; color:#01579b; margin:.4rem 0 1rem 0; }
        .card { background:white; border:1.5px solid #cce5f6; border-radius:12px; padding:1rem 1.2rem; margin-bottom:.9rem; }
        .warning { background:#fff8e1; border:1.5px solid #ffe082; border-radius:12px; padding:.8rem 1rem; color:#7a4300; margin-bottom:.9rem; }
        .danger { background:#ffebee; border:1.5px solid #ef9a9a; border-radius:12px; padding:.8rem 1rem; color:#8e0000; margin-bottom:.9rem; }
        .info { background:#e3f2fd; border:1.5px solid #90caf9; border-radius:12px; padding:.8rem 1rem; color:#0d4770; margin-bottom:.9rem; }
        .small { font-size:.92rem; }
        hr { border-color:#cce5f6 !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def header():
    inject_global_css()
    st.markdown(
        """
        <div class="header-bar">
          <div class="header-title">MedanSafe</div>
          <div class="header-sub">Prototype eksplorasi rute berbobot paparan historis SAR di Kota Medan</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def methodology_warning():
    st.markdown(
        """
        <div class="warning">
        <b>Batas penggunaan:</b> aplikasi ini adalah prototype analitis berbasis data historis.
        Ia tidak mengetahui kondisi banjir saat ini, tidak memverifikasi status fasilitas sebagai shelter resmi,
        dan tidak boleh digunakan sebagai pengganti instruksi petugas atau sistem tanggap darurat resmi.
        </div>
        """,
        unsafe_allow_html=True,
    )


def footer():
    st.divider()
    st.markdown(
        """
        <div class="card small" style="text-align:center;">
          <b>MedanSafe · Bintang Hutagalung · 2026</b><br>
          Map/data © OpenStreetMap contributors · ODbL 1.0<br>
          Untuk keadaan darurat, gunakan layanan resmi seperti 112 atau layanan terkait yang tercantum pada halaman Hubungi Bantuan.
        </div>
        """,
        unsafe_allow_html=True,
    )
