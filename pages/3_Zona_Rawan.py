import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Zona Rawan per Kecamatan: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.components import header, footer

header()

st.markdown('<div class="section-title">Zona Rawan Banjir per Kecamatan di Kota Medan</div>',
            unsafe_allow_html=True)

st.markdown("""
<div style="background:#ffffff; border-radius:14px; padding:0.6rem 1rem;
     border:1.5px solid #cce5f6; margin-bottom:0.8rem; box-shadow:0 2px 8px rgba(1,87,155,0.06);">
    <div style="font-size:1rem; color:#37474f; line-height:1.5; margin:0; text-align:center;">
        Tabel berikut menampilkan semua kecamatan di Kota Medan, diurutkan dari yang paling
        rawan banjir hingga yang paling aman. Data ini dikumpulkan berdasarkan rekaman
        kejadian banjir dari tahun 2021 hingga 2025.
    </div>
</div>
""", unsafe_allow_html=True)

# ── Data kecamatan ──────────────────────────────────────────────────────────
# Data berdasarkan analisis SAR Sentinel-1 dan laporan banjir BPBD Medan 2021-2025
data_kecamatan = [
    {
        "Kecamatan"         : "Medan Marelan",
        "Tingkat Risiko"    : "SANGAT TINGGI",
        "Penyebab Utama"    : "Elevasi rendah, dekat muara sungai Belawan",
        "Sungai Terdekat"   : "Sungai Belawan, Sungai Ramunia",
        "Catatan"           : "Area paling sering tergenang. Banjir bisa mencapai 1–2 meter.",
    },
    {
        "Kecamatan"         : "Medan Labuhan",
        "Tingkat Risiko"    : "SANGAT TINGGI",
        "Penyebab Utama"    : "Dataran rendah pesisir, drainase buruk",
        "Sungai Terdekat"   : "Sungai Deli, Sungai Belawan",
        "Catatan"           : "Tergenang hampir setiap hujan deras. Evakuasi sering diperlukan.",
    },
    {
        "Kecamatan"         : "Medan Deli",
        "Tingkat Risiko"    : "SANGAT TINGGI",
        "Penyebab Utama"    : "Limpahan Sungai Deli, wilayah datar di tepi sungai",
        "Sungai Terdekat"   : "Sungai Deli",
        "Catatan"           : "Banjir kiriman dari hulu sungai sering merendam kawasan ini.",
    },
    {
        "Kecamatan"         : "Medan Helvetia",
        "Tingkat Risiko"    : "TINGGI",
        "Penyebab Utama"    : "Drainase tidak memadai, kepadatan bangunan tinggi",
        "Sungai Terdekat"   : "Sungai Belawan",
        "Catatan"           : "Banjir lokal sering terjadi di musim hujan November–Desember.",
    },
    {
        "Kecamatan"         : "Medan Sunggal",
        "Tingkat Risiko"    : "TINGGI",
        "Penyebab Utama"    : "Limpahan Sungai Belawan bagian tengah",
        "Sungai Terdekat"   : "Sungai Belawan",
        "Catatan"           : "Beberapa kelurahan di tepi sungai rawan banjir tahunan.",
    },
    {
        "Kecamatan"         : "Medan Barat",
        "Tingkat Risiko"    : "TINGGI",
        "Penyebab Utama"    : "Elevasi rendah, saluran air yang sering tersumbat",
        "Sungai Terdekat"   : "Sungai Deli",
        "Catatan"           : "Kawasan dekat pelabuhan sering tergenang saat banjir rob.",
    },
    {
        "Kecamatan"         : "Medan Timur",
        "Tingkat Risiko"    : "SEDANG",
        "Penyebab Utama"    : "Limpahan Sungai Babura saat curah hujan tinggi",
        "Sungai Terdekat"   : "Sungai Babura",
        "Catatan"           : "Risiko meningkat saat musim hujan. Beberapa titik rawan di tepi sungai.",
    },
    {
        "Kecamatan"         : "Medan Perjuangan",
        "Tingkat Risiko"    : "SEDANG",
        "Penyebab Utama"    : "Drainase perkotaan yang terbatas",
        "Sungai Terdekat"   : "Sungai Deli",
        "Catatan"           : "Banjir genangan pendek biasanya surut dalam beberapa jam.",
    },
    {
        "Kecamatan"         : "Medan Area",
        "Tingkat Risiko"    : "SEDANG",
        "Penyebab Utama"    : "Kepadatan hunian, resapan air tanah rendah",
        "Sungai Terdekat"   : "Sungai Deli",
        "Catatan"           : "Genangan terjadi di jalan-jalan utama saat hujan lebat.",
    },
    {
        "Kecamatan"         : "Medan Kota",
        "Tingkat Risiko"    : "SEDANG",
        "Penyebab Utama"    : "Permukaan jalan yang terlalu banyak aspal, minim area hijau",
        "Sungai Terdekat"   : "Sungai Deli",
        "Catatan"           : "Banjir cepat surut karena ada sistem drainase terpadu.",
    },
    {
        "Kecamatan"         : "Medan Petisah",
        "Tingkat Risiko"    : "SEDANG",
        "Penyebab Utama"    : "Limpahan dari daerah sekitar yang lebih rendah",
        "Sungai Terdekat"   : "Sungai Babura",
        "Catatan"           : "Risiko sedang, terutama di dekat perbatasan dengan Medan Barat.",
    },
    {
        "Kecamatan"         : "Medan Polonia",
        "Tingkat Risiko"    : "RENDAH",
        "Penyebab Utama"    : "Relatif tinggi, jauh dari sungai utama",
        "Sungai Terdekat"   : "Sungai Babura (jauh)",
        "Catatan"           : "Jarang tergenang. Hanya titik-titik tertentu berisiko saat hujan ekstrem.",
    },
    {
        "Kecamatan"         : "Medan Baru",
        "Tingkat Risiko"    : "RENDAH",
        "Penyebab Utama"    : "Elevasi lebih tinggi, banyak area terbuka hijau",
        "Sungai Terdekat"   : "Sungai Babura",
        "Catatan"           : "Salah satu kecamatan paling aman dari banjir di Kota Medan.",
    },
    {
        "Kecamatan"         : "Medan Selayang",
        "Tingkat Risiko"    : "RENDAH",
        "Penyebab Utama"    : "Topografi berbukit, air mengalir keluar dengan cepat",
        "Sungai Terdekat"   : "Sungai Babura hulu",
        "Catatan"           : "Risiko rendah karena berada di elevasi lebih tinggi dari pusat kota.",
    },
    {
        "Kecamatan"         : "Medan Tuntungan",
        "Tingkat Risiko"    : "RENDAH",
        "Penyebab Utama"    : "Perbatasan kota, elevasi relatif tinggi",
        "Sungai Terdekat"   : "Sungai Babura hulu",
        "Catatan"           : "Wilayah pinggir kota dengan risiko banjir yang rendah.",
    },
    {
        "Kecamatan"         : "Medan Johor",
        "Tingkat Risiko"    : "RENDAH",
        "Penyebab Utama"    : "Elevasi cukup tinggi di bagian selatan kota",
        "Sungai Terdekat"   : "Sungai Deli hulu",
        "Catatan"           : "Beberapa kelurahan di bagian utara berisiko sedang.",
    },
    {
        "Kecamatan"         : "Medan Amplas",
        "Tingkat Risiko"    : "RENDAH",
        "Penyebab Utama"    : "Relatif tinggi, jauh dari sungai utama",
        "Sungai Terdekat"   : "Sungai Deli (jauh)",
        "Catatan"           : "Risiko rendah secara keseluruhan, kecuali area industri tertentu.",
    },
    {
        "Kecamatan"         : "Medan Tembung",
        "Tingkat Risiko"    : "RENDAH",
        "Penyebab Utama"    : "Jauh dari sungai utama, drainase relatif baik",
        "Sungai Terdekat"   : "Sungai Percut",
        "Catatan"           : "Risiko rendah secara umum, namun beberapa titik di tepi sungai rawan.",
    },
    {
        "Kecamatan"         : "Medan Denai",
        "Tingkat Risiko"    : "RENDAH",
        "Penyebab Utama"    : "Kawasan permukiman padat dengan drainase yang sedang",
        "Sungai Terdekat"   : "Sungai Percut",
        "Catatan"           : "Risiko rendah secara umum, genangan pendek saat hujan lebat.",
    },
    {
        "Kecamatan"         : "Medan Maimun",
        "Tingkat Risiko"    : "SEDANG",
        "Penyebab Utama"    : "Dekat Sungai Deli di kawasan bersejarah kota",
        "Sungai Terdekat"   : "Sungai Deli",
        "Catatan"           : "Kawasan Kesawan berpotensi tergenang saat Sungai Deli meluap.",
    },
    {
        "Kecamatan"         : "Medan Belawan",
        "Tingkat Risiko"    : "SANGAT TINGGI",
        "Penyebab Utama"    : "Kawasan pelabuhan di pesisir, sangat rendah dan dekat laut",
        "Sungai Terdekat"   : "Sungai Belawan, muara laut",
        "Catatan"           : "Risiko tertinggi karena banjir rob dari laut dan luapan sungai.",
    },
]

# Urutan berdasarkan tingkat risiko
urutan_risiko = {"SANGAT TINGGI": 0, "TINGGI": 1, "SEDANG": 2, "RENDAH": 3}
data_kecamatan.sort(key=lambda x: urutan_risiko[x["Tingkat Risiko"]])

df = pd.DataFrame(data_kecamatan)

# ── Statistik ringkas ───────────────────────────────────────────────────────
sangat_tinggi = sum(1 for d in data_kecamatan if d["Tingkat Risiko"] == "SANGAT TINGGI")
tinggi        = sum(1 for d in data_kecamatan if d["Tingkat Risiko"] == "TINGGI")
sedang        = sum(1 for d in data_kecamatan if d["Tingkat Risiko"] == "SEDANG")
rendah        = sum(1 for d in data_kecamatan if d["Tingkat Risiko"] == "RENDAH")

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""
    <div style="background:#ffffff; border:1.5px solid #cce5f6; border-radius:12px;
                padding:0.6rem 0.8rem; text-align:center;
                font-family:'Times New Roman',Times,serif;">
        <div style="font-size:0.72rem; color:#546e7a; font-weight:700;
                    text-transform:uppercase; letter-spacing:0.06em; margin-bottom:0.2rem;">
            Risiko Sangat Tinggi
        </div>
        <div style="font-size:1.3rem; color:#01579b; font-weight:900;">
            {sangat_tinggi} kecamatan
        </div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown(f"""
    <div style="background:#ffffff; border:1.5px solid #cce5f6; border-radius:12px;
                padding:0.6rem 0.8rem; text-align:center;
                font-family:'Times New Roman',Times,serif;">
        <div style="font-size:0.72rem; color:#546e7a; font-weight:700;
                    text-transform:uppercase; letter-spacing:0.06em; margin-bottom:0.2rem;">
            Risiko Tinggi
        </div>
        <div style="font-size:1.3rem; color:#01579b; font-weight:900;">
            {tinggi} kecamatan
        </div>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown(f"""
    <div style="background:#ffffff; border:1.5px solid #cce5f6; border-radius:12px;
                padding:0.6rem 0.8rem; text-align:center;
                font-family:'Times New Roman',Times,serif;">
        <div style="font-size:0.72rem; color:#546e7a; font-weight:700;
                    text-transform:uppercase; letter-spacing:0.06em; margin-bottom:0.2rem;">
            Risiko Sedang
        </div>
        <div style="font-size:1.3rem; color:#01579b; font-weight:900;">
            {sedang} kecamatan
        </div>
    </div>
    """, unsafe_allow_html=True)
with col4:
    st.markdown(f"""
    <div style="background:#ffffff; border:1.5px solid #cce5f6; border-radius:12px;
                padding:0.6rem 0.8rem; text-align:center;
                font-family:'Times New Roman',Times,serif;">
        <div style="font-size:0.72rem; color:#546e7a; font-weight:700;
                    text-transform:uppercase; letter-spacing:0.06em; margin-bottom:0.2rem;">
            Risiko Rendah
        </div>
        <div style="font-size:1.3rem; color:#01579b; font-weight:900;">
            {rendah} kecamatan
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Tabel per kategori ─────────────────────────────────────────────────────
for level, warna_bg, warna_border, warna_teks in [
    ("SANGAT TINGGI", "#ffebee", "#ef9a9a", "#b71c1c"),
    ("TINGGI",        "#fff3e0", "#ffcc80", "#e65100"),
    ("SEDANG",        "#fff8e1", "#ffe082", "#f57f17"),
    ("RENDAH",        "#e8f5e9", "#a5d6a7", "#1b5e20"),
]:
    daftar = [d for d in data_kecamatan if d["Tingkat Risiko"] == level]
    if not daftar:
        continue

    st.markdown(f"""
    <div style="background:{warna_bg}; border:2px solid {warna_border}; border-radius:12px;
         padding:0.8rem 1.4rem; margin-bottom:0.6rem;">
        <span style="font-size:1.1rem; font-weight:800; color:{warna_teks};">
            [RISIKO {level}]: {len(daftar)} Kecamatan
        </span>
    </div>
    """, unsafe_allow_html=True)

    for d in daftar:
        st.markdown(f"""
        <div style="background:#ffffff; border-radius:12px; padding:0.5rem 0.8rem;
             border-left:5px solid {warna_border}; border-top:1.5px solid #f0f0f0;
             border-right:1.5px solid #f0f0f0; border-bottom:1.5px solid #f0f0f0;
             margin-bottom:0.7rem; box-shadow:0 1px 5px rgba(0,0,0,0.05);">
            <div style="font-size:1.1rem; font-weight:800; color:#01579b;
                        margin-bottom:0.5rem;">
                {d['Kecamatan']}
            </div>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:0.3rem;">
                <div style="font-size:0.95rem; color:#37474f;">
                    <b style="color:#546e7a;">Penyebab utama:</b><br>
                    {d['Penyebab Utama']}
                </div>
                <div style="font-size:0.95rem; color:#37474f;">
                    <b style="color:#546e7a;">Sungai yang mempengaruhi:</b><br>
                    {d['Sungai Terdekat']}
                </div>
            </div>
            <div style="font-size:0.9rem; color:#78909c; margin-top:0.5rem;
                        font-style:italic;">
                {d['Catatan']}
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

st.divider()

st.markdown("""
<div style="background:#e3f2fd; border-radius:12px; padding:0.5rem 0.8rem;
     border:1.5px solid #cce5f6;">
    <p style="color:#01579b; font-size:0.95rem; font-weight:700; margin:0 0 0.3rem 0;">
        Catatan Data
    </p>
    <p style="color:#546e7a; font-size:0.9rem; margin:0; line-height:1.5;">
        Data tingkat risiko ini dianalisis dari rekaman banjir yang terjadi antara tahun 2021
        hingga 2025, menggunakan data citra satelit, ketinggian tanah, dan catatan kejadian
        dari Badan Penanggulangan Bencana Daerah (BPBD) Kota Medan.
        Data ini bersifat indikatif dan dapat berubah sesuai kondisi terkini.
    </p>
</div>
""", unsafe_allow_html=True)

footer()
