import streamlit as st
import json

st.set_page_config(
    page_title="MedanSafe: Evakuasi Banjir Kota Medan",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.components import header, footer

header()

# ── Sambutan utama ──────────────────────────────────────────────────────────
st.markdown("""
<div style="
    background: linear-gradient(135deg, #01579b, #0288d1);
    border-radius: 18px;
    padding: 1.5rem 2rem 1.2rem 2rem;
    margin-bottom: 2rem;
    color: white;
">
    <div style="font-size:2.8rem !important; font-weight:900; line-height:1.1; margin-bottom:0.5rem;">
        Selamat Datang di MedanSafe
    </div>
    <div style="font-size:1.2rem; opacity:0.9; font-weight:600; margin-bottom:0.6rem;">
        Sistem Navigasi Evakuasi Banjir Kota Medan
    </div>
    <div style="font-size:1.05rem; opacity:0.85; line-height:1.5; max-width:700px; text-align:justify;">
        MedanSafe membantu Anda menemukan tempat evakuasi terdekat dan rute yang aman
        saat banjir melanda. Cukup ketik nama jalan Anda, sistem akan mencarikan
        tempat pengungsian terdekat secara otomatis.
    </div>
</div>
""", unsafe_allow_html=True)

# ── Statistik ringkas ───────────────────────────────────────────────────────
@st.cache_resource
def load_stats():
    with open("data/evacuation_posts.json", "r") as f:
        posko = json.load(f)
    return len(posko)

try:
    jumlah_posko = load_stats()
except Exception:
    jumlah_posko = 513

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Tempat Evakuasi Tersedia", f"{jumlah_posko:,}")
with col2:
    st.metric("Wilayah yang Dicakup", "Kota Medan")
with col3:
    st.metric("Data Banjir Historis", "2021 – 2025")

st.markdown("<br>", unsafe_allow_html=True)

# ── Tombol CTA utama ────────────────────────────────────────────────────────
st.markdown("""
<div style="
    background: #e3f2fd;
    border: 2px solid #90caf9;
    border-radius: 16px;
    padding: 0.5rem 0.8rem;
    text-align: center;
    margin-bottom: 0.5rem;
">
    <div style="font-size:1.15rem; color:#01579b; font-weight:700; margin-bottom:0.6rem;">
        Butuh evakuasi sekarang? Klik tombol di bawah ini.
    </div>
    <a href="/Cari_Evakuasi" target="_self" style="
        display: inline-block;
        background: #01579b;
        color: white;
        font-size: 1.1rem;
        font-weight: 800;
        font-family: 'Times New Roman', Times, serif;
        padding: 0.9rem 2.5rem;
        border-radius: 12px;
        text-decoration: none;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    ">
        MULAI CARI TEMPAT EVAKUASI
    </a>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.divider()

# ── 3 langkah cara pakai ───────────────────────────────────────────────────
st.markdown('<div class="section-title">Cara Pakai: 3 Langkah Mudah</div>', unsafe_allow_html=True)

langkah = [
    ("Langkah 1", "Ketik Nama Jalan Anda",
     "Masukkan nama jalan atau kawasan tempat Anda berada saat ini. "
     "Contoh: Jalan Gatot Subroto, Kampung Lalang, atau Medan Helvetia."),
    ("Langkah 2", "Klik Tombol Cari",
     "Klik tombol besar berwarna biru bertuliskan CARI TEMPAT EVAKUASI. "
     "Tunggu sebentar, sistem sedang menghitung rute teraman untuk Anda."),
    ("Langkah 3", "Pilih Tempat Evakuasi Terdekat",
     "Lihat daftar tempat evakuasi yang muncul. Pilih yang paling dekat dengan lokasi Anda. "
     "Anda bisa langsung buka Google Maps atau simpan peta untuk digunakan tanpa internet."),
]

for num, judul, deskripsi in langkah:
    st.markdown(f"""
    <div style="
        background: #ffffff;
        border-radius: 14px;
        padding: 0.7rem 1rem;
        border-left: 6px solid #0288d1;
        border-top: 1.5px solid #cce5f6;
        border-right: 1.5px solid #cce5f6;
        border-bottom: 1.5px solid #cce5f6;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(1,87,155,0.06);
    ">
        <div style="font-size:0.85rem; font-weight:800; color:#0288d1;
                    text-transform:uppercase; letter-spacing:0.08em; margin-bottom:0.3rem;">
            {num}
        </div>
        <div style="font-size:1.2rem; font-weight:800; color:#01579b; margin-bottom:0.4rem;">
            {judul}
        </div>
        <div style="font-size:1rem; color:#37474f; line-height:1.5;">
            {deskripsi}
        </div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ── Nomor darurat utama ─────────────────────────────────────────────────────
st.markdown("""
<div style="
    background: #ffebee;
    border: 2.5px solid #ef9a9a;
    border-radius: 18px;
    padding: 0.5rem 0.8rem;
    text-align: center;
    margin-top: 0.5rem;
">
    <div style="font-size:1rem; font-weight:800; color:#b71c1c;
                text-transform:uppercase; letter-spacing:0.1em; margin-bottom:0.5rem;">
        Nomor Darurat: Hubungi Sekarang Jika Butuh Bantuan
    </div>
    <div style="font-size:5rem !important; font-weight:900; color:#c62828;
                letter-spacing:0.15em; line-height:1;">
        112
    </div>
    <div style="font-size:1rem; color:#b71c1c; font-weight:700; margin-top:0.6rem; line-height:1.5;">
        Gratis, bisa dihubungi meski tanpa pulsa
        <br>
        Aktif 24 jam, langsung terhubung ke BPBD, Polisi, dan Ambulans
    </div>
</div>
""", unsafe_allow_html=True)

footer()
