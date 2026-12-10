import json

import networkx as nx
import streamlit as st

from utils.components import footer, header, methodology_warning

st.set_page_config(
    page_title="Tentang: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded",
)

header()
st.markdown('<div class="section-title">Tentang project dan keputusan metodologis</div>', unsafe_allow_html=True)
methodology_warning()

with open("data/candidate_facilities_osm.json", "r", encoding="utf-8") as f:
    facilities = json.load(f)
with open("data/sar_water_candidates_by_year.json", "r", encoding="utf-8") as f:
    sar = json.load(f)

@st.cache_resource
def graph_stats():
    G = nx.read_graphml("data/medan_graph.graphml")
    return G.number_of_nodes(), G.number_of_edges()

nodes, edges = graph_stats()

st.subheader("Apa yang project ini lakukan")
st.write(
    "MedanSafe adalah prototype geospatial routing yang menggunakan graph jalan OpenStreetMap dan sampel historis hasil workflow Sentinel-1. Versi ini sengaja membatasi klaim: outputnya adalah perbandingan objective routing, bukan prediksi banjir real-time dan bukan rekomendasi keselamatan tervalidasi."
)

c1, c2, c3 = st.columns(3)
with c1:
    st.metric("Node graph", f"{nodes:,}")
with c2:
    st.metric("Edge graph", f"{edges:,}")
with c3:
    st.metric("Fasilitas kandidat OSM", f"{len(facilities):,}")

st.subheader("Mengapa Random Forest tidak lagi dipakai di aplikasi")
st.write(
    "Workflow lama membentuk sebagian label non-banjir dari titik DEM dengan elevasi di atas 25 meter, lalu elevasi yang sama digunakan sebagai feature model. Desain tersebut membuat evaluasi model rentan menjadi circular dan tidak memadai untuk menafsirkan accuracy 100% sebagai kemampuan generalisasi. Karena ground truth eksternal yang memadai tidak tersedia di file project, versi perbaikan ini tidak mengganti masalah tersebut dengan klaim baru. Model dan node-risk lama dikeluarkan dari runtime."
)

st.subheader("Apa arti data SAR di versi ini")
st.write(
    "File SAR berisi 458 sampel kandidat yang terbagi pada lima tahun. Sampel diwarisi dari workflow lama yang menerapkan threshold terhadap Sentinel-1 GRD. Tanpa validasi eksternal, sampel itu diperlakukan sebagai kandidat air/flood-like SAR, bukan ground truth banjir."
)

for year, points in sar.items():
    st.write(f"- {year}: {len(points)} sampel kandidat")

st.subheader("Sumber teknis")
refs = [
    ("Sentinel-1 GRD, Google Earth Engine", "https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S1_GRD"),
    ("OpenStreetMap copyright dan ODbL", "https://www.openstreetmap.org/copyright"),
    ("OSMnx user reference", "https://osmnx.readthedocs.io/en/stable/user-reference.html"),
    ("NetworkX A* documentation", "https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.shortest_paths.astar.astar_path.html"),
    ("Nominatim Usage Policy", "https://operations.osmfoundation.org/policies/nominatim/"),
]
for label, url in refs:
    st.markdown(f"- [{label}]({url})")

st.subheader("Keterbatasan yang tetap ada")
st.markdown(
    """
- sampel SAR belum divalidasi terhadap ground truth eksternal;
- radius kedekatan dan α adalah parameter sensitivitas, bukan parameter keselamatan terkalibrasi;
- fasilitas tujuan belum diverifikasi sebagai shelter resmi;
- graph jalan merepresentasikan snapshot OpenStreetMap saat data diambil dan dapat berbeda dari kondisi lapangan terbaru;
- geocoding bergantung pada layanan publik Nominatim;
- tidak ada data banjir real-time, kedalaman air, kecepatan arus, penutupan jalan, kapasitas shelter, atau kondisi lalu lintas.
"""
)

st.caption("Dibuat oleh Bintang Hutagalung. Kontak publik repository sebaiknya menggunakan email/GitHub, bukan nomor pribadi.")
footer()
