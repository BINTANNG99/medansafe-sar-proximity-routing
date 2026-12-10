import json

import osmnx as ox
import streamlit as st
from streamlit_folium import st_folium

from utils.components import footer, header, methodology_warning
from utils.map_builder import build_exposure_map
from utils.routing import build_node_spatial_index, historical_exposure_index

st.set_page_config(
    page_title="Paparan Historis SAR: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded",
)

header()
st.markdown('<div class="section-title">Peta indeks kedekatan historis SAR</div>', unsafe_allow_html=True)
methodology_warning()


@st.cache_resource
def load_graph():
    return ox.load_graphml("data/medan_graph.graphml")


@st.cache_data
def load_sar():
    with open("data/sar_water_candidates_by_year.json", "r", encoding="utf-8") as f:
        return json.load(f)


G = load_graph()
sar_by_year = load_sar()
node_tree, node_ids, lat0 = build_node_spatial_index(G)

radius_m = st.select_slider(
    "Radius kedekatan untuk menghitung indeks",
    options=[250, 500, 750],
    value=500,
)
year = st.selectbox("Overlay sampel SAR tahun", sorted(sar_by_year.keys()), index=len(sar_by_year)-1)

node_exposure = historical_exposure_index(
    G,
    sar_by_year,
    radius_m=radius_m,
    node_tree=node_tree,
    node_ids=node_ids,
    lat0=lat0,
)

scores = list(node_exposure.values())
nonzero = sum(score > 0 for score in scores)
all_years = sum(score == 1.0 for score in scores)

c1, c2, c3 = st.columns(3)
with c1:
    st.metric("Total node graph", f"{len(scores):,}")
with c2:
    st.metric("Node dengan indeks > 0", f"{nonzero:,}")
with c3:
    st.metric("Node dengan indeks = 1", f"{all_years:,}")

st.markdown(
    r"""
Indeks node didefinisikan sebagai

$$
h_i=\frac{1}{T}\sum_{t=1}^{T}\mathbf{1}\left[d(i,S_t)\le r\right],
$$

Dengan $T$ sebagai jumlah tahun yang tersedia, $S_t$ sebagai himpunan sampel kandidat SAR pada tahun $t$, dan $r$ sebagai radius yang dipilih. Nilai ini hanya mengukur **frekuensi kedekatan spasial terhadap sampel historis**. Ia bukan peluang banjir, kedalaman air, maupun hazard real-time.
"""
)

st.caption(
    f"Pada radius {radius_m} m, {nonzero/len(scores)*100:.2f}% node graph memiliki indeks di atas 0. "
    "Persentase ini adalah proporsi node jaringan jalan, bukan persentase luas wilayah."
)

m = build_exposure_map(
    G,
    node_exposure,
    sar_points=sar_by_year.get(year, []),
    sar_year=year,
)
st_folium(m, width=None, height=650, returned_objects=[])

st.markdown(
    """
    <div class="warning">
      Visual hanya menampilkan subset node secara deterministik agar peta tetap responsif. Titik biru adalah sampel kandidat yang diwarisi dari workflow Sentinel-1 lama; sampel tersebut belum divalidasi terhadap ground truth banjir eksternal.
    </div>
    """,
    unsafe_allow_html=True,
)

footer()
