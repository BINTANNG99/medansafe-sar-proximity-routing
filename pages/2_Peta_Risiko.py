import streamlit as st
import osmnx as ox
import pickle
from streamlit_folium import st_folium

st.set_page_config(
    page_title="Peta Zona Rawan: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.components import header, footer
from utils.map_builder import build_risk_map

header()

st.markdown('<div class="section-title">Peta Zona Rawan Banjir Kota Medan</div>',
            unsafe_allow_html=True)

st.markdown("""
<div style="background:#ffffff; border-radius:14px; padding:0.6rem 1rem;
     border:1.5px solid #cce5f6; margin-bottom:0.8rem; box-shadow:0 2px 8px rgba(1,87,155,0.06);">
    <p style="font-size:1rem; color:#37474f; line-height:1.5; margin:0; text-align:justify;">
        Peta ini menampilkan tingkat kerawanan banjir di setiap bagian Kota Medan.
        Data dihasilkan dari analisis citra satelit banjir besar tahun 2021 hingga 2025,
        dikombinasikan dengan data ketinggian tanah dan curah hujan historis.
        Semakin gelap warna merahnya, semakin tinggi risiko banjir di area tersebut.
    </p>
</div>
""", unsafe_allow_html=True)

# ── Legenda ─────────────────────────────────────────────────────────────────
st.markdown("""
<div style="display:flex; gap:1rem; flex-wrap:wrap; margin-bottom:0.8rem; justify-content:center;">
    <div style="background:#ffebee; border:2px solid #ef9a9a; border-radius:10px;
                padding:0.6rem 1.2rem; font-weight:700; color:#b71c1c; font-size:0.95rem; text-align:center;">
        [MERAH] Risiko Tinggi: Skor di atas 0,7
    </div>
    <div style="background:#fff3e0; border:2px solid #ffcc80; border-radius:10px;
                padding:0.6rem 1.2rem; font-weight:700; color:#e65100; font-size:0.95rem; text-align:center;">
        [ORANYE] Risiko Sedang: Skor 0,3 hingga 0,7
    </div>
    <div style="background:#e8f5e9; border:2px solid #a5d6a7; border-radius:10px;
                padding:0.6rem 1.2rem; font-weight:700; color:#1b5e20; font-size:0.95rem; text-align:center;">
        [TIDAK BERWARNA] Risiko Rendah: Skor di bawah 0,3
    </div>
</div>
""", unsafe_allow_html=True)

# ── Load data ───────────────────────────────────────────────────────────────
@st.cache_resource
def load_data():
    G = ox.load_graphml("data/medan_graph.graphml")
    with open("data/node_risk.pkl", "rb") as f:
        node_risk = pickle.load(f)
    return G, node_risk

with st.spinner("Memuat peta risiko banjir, mohon tunggu..."):
    G, node_risk = load_data()

# ── Statistik ───────────────────────────────────────────────────────────────
scores  = list(node_risk.values())
rendah  = sum(1 for s in scores if s < 0.3)
sedang  = sum(1 for s in scores if 0.3 <= s < 0.7)
tinggi  = sum(1 for s in scores if s >= 0.7)
total   = len(scores)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Titik Jalan", f"{total:,}")
with col2:
    st.metric("Risiko Rendah", f"{rendah:,}", f"{rendah / total * 100:.1f}% wilayah")
with col3:
    st.metric("Risiko Sedang", f"{sedang:,}", f"{sedang / total * 100:.1f}% wilayah")
with col4:
    st.metric("Risiko Tinggi", f"{tinggi:,}", f"{tinggi / total * 100:.1f}% wilayah")

st.markdown("<br>", unsafe_allow_html=True)

# ── Peta ────────────────────────────────────────────────────────────────────
m = build_risk_map(G, node_risk)
st_folium(m, width=None, height=600, returned_objects=[])

st.divider()

# ── Penjelasan cara membaca peta ────────────────────────────────────────────
with st.expander("Cara membaca peta ini (klik untuk buka)"):
    st.markdown("""
    **Apa yang ditampilkan peta ini?**

    Peta menampilkan tingkat risiko banjir di setiap titik jaringan jalan Kota Medan.
    Risiko dihitung berdasarkan tiga faktor utama:

    - **Ketinggian tanah:** wilayah yang lebih rendah lebih mudah tergenang
    - **Jarak ke sungai terdekat:** semakin dekat sungai, semakin tinggi risiko
    - **Curah hujan historis:** berdasarkan data satelit 2021 hingga 2025

    **Warna pada peta:**
    - Merah tua: risiko sangat tinggi, sering tergenang banjir
    - Oranye: risiko sedang, kadang tergenang saat hujan deras
    - Tidak berwarna / transparan: risiko rendah, jarang tergenang

    **Tips membaca peta di HP:**
    - Cubit layar dengan 2 jari untuk memperbesar area yang ingin dilihat
    - Geser peta ke segala arah untuk melihat kecamatan yang berbeda
    - Perbesar peta untuk melihat risiko di jalan-jalan tertentu

    **Sumber data:**
    - Citra satelit banjir: 5 kejadian banjir besar tahun 2021, 2022, 2023, 2024, 2025
    - Data ketinggian tanah: SRTM resolusi 30 meter
    - Data curah hujan: GPM IMERG Bulanan
    - Jaringan jalan: OpenStreetMap
    """)

footer()
