import json

import osmnx as ox
import streamlit as st
from streamlit_folium import st_folium

from utils.components import footer, header, methodology_warning
from utils.geocoding import geocode_address, is_within_graph_bounds
from utils.map_builder import build_route_map
from utils.routing import (
    astar_route,
    build_node_spatial_index,
    historical_exposure_index,
    nearest_candidate_facilities,
)

st.set_page_config(
    page_title="Cari Rute Historis: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded",
)

header()
st.markdown('<div class="section-title">Eksplorasi rute ke fasilitas kandidat</div>', unsafe_allow_html=True)
methodology_warning()


@st.cache_resource
def load_graph():
    return ox.load_graphml("data/medan_graph.graphml")


@st.cache_data
def load_json_data():
    with open("data/candidate_facilities_osm.json", "r", encoding="utf-8") as f:
        facilities = json.load(f)
    with open("data/sar_water_candidates_by_year.json", "r", encoding="utf-8") as f:
        sar = json.load(f)
    return facilities, sar


@st.cache_resource
def load_spatial_index(_G):
    return build_node_spatial_index(_G)


@st.cache_data(show_spinner=False)
def cached_geocode(address):
    return geocode_address(address)


G = load_graph()
facilities, sar_by_year = load_json_data()
node_tree, node_ids, lat0 = load_spatial_index(G)

st.markdown(
    """
    <div class="info">
      <b>Apa yang dibandingkan?</b><br>
      Baseline memakai A* dengan biaya = panjang ruas jalan. Rute berbobot memakai biaya
      <i>panjang × (1 + α × indeks paparan historis)</i>. Keduanya menuju fasilitas kandidat yang sama,
      sehingga perbandingan tidak tercampur oleh perbedaan tujuan.
    </div>
    """,
    unsafe_allow_html=True,
)

address = st.text_input(
    "Lokasi di Kota Medan",
    placeholder="Contoh: Jalan Gatot Subroto, Medan",
)

with st.expander("Parameter eksperimen", expanded=False):
    radius_m = st.select_slider(
        "Radius kedekatan terhadap sampel SAR historis",
        options=[250, 500, 750],
        value=500,
        help="Parameter sensitivitas. Nilai ini bukan radius banjir dan belum divalidasi sebagai batas bahaya.",
    )
    alpha = st.slider(
        "Kekuatan penalti historis (α)",
        min_value=0.0,
        max_value=3.0,
        value=1.0,
        step=0.25,
        help="α=0 identik dengan baseline jarak. Nilai lebih besar memberi penalti lebih kuat pada node dengan paparan historis lebih sering.",
    )
    overlay_year = st.selectbox(
        "Tahun sampel SAR yang ditampilkan pada peta",
        options=sorted(sar_by_year.keys()),
        index=len(sar_by_year) - 1,
        help="Tahun ini hanya mengubah overlay titik pada peta. Indeks routing tetap memakai seluruh tahun yang tersedia.",
    )

if st.button("Cari lokasi", type="primary"):
    if not address.strip():
        st.warning("Masukkan alamat terlebih dahulu.")
    else:
        with st.spinner("Melakukan geocoding..."):
            lat, lon, full_address = cached_geocode(address.strip())
        if lat is None:
            st.session_state.pop("medansafe_location", None)
            st.error("Alamat tidak ditemukan oleh layanan geocoding.")
        elif not is_within_graph_bounds(lat, lon, G):
            st.session_state.pop("medansafe_location", None)
            st.error("Hasil geocoding berada di luar cakupan graph jalan yang digunakan project ini.")
        else:
            st.session_state["medansafe_location"] = (lat, lon, full_address)

if "medansafe_location" in st.session_state:
    lat, lon, full_address = st.session_state["medansafe_location"]
    st.success(f"Lokasi hasil geocoding: {full_address}")

    start_node = ox.distance.nearest_nodes(G, lon, lat)

    with st.spinner("Menghitung indeks paparan historis..."):
        node_exposure = historical_exposure_index(
            G,
            sar_by_year,
            radius_m=radius_m,
            node_tree=node_tree,
            node_ids=node_ids,
            lat0=lat0,
        )

    nearby = nearest_candidate_facilities(G, start_node, facilities, limit=12)
    names = [item["name"] for item in nearby]
    selected_name = st.selectbox(
        "Pilih fasilitas kandidat OSM sebagai tujuan",
        options=names,
        help="Daftar ini bukan daftar shelter resmi. Urutan awal berdasarkan jarak garis lurus dari node asal.",
    )
    selected = next(item for item in nearby if item["name"] == selected_name)
    target_lat, target_lon = selected["coords"]
    target_node = ox.distance.nearest_nodes(G, target_lon, target_lat)

    baseline = astar_route(
        G,
        start_node,
        target_node,
        node_exposure=node_exposure,
        penalty_strength=0.0,
    )
    weighted = astar_route(
        G,
        start_node,
        target_node,
        node_exposure=node_exposure,
        penalty_strength=alpha,
    )

    if baseline is None or weighted is None:
        st.error("Tidak ditemukan path pada graph jalan menuju fasilitas kandidat yang dipilih.")
    else:
        st.markdown('<div class="section-title">Perbandingan objective</div>', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.metric("Baseline jarak", f"{baseline['distance_m']/1000:.2f} km")
        with c2:
            st.metric("Rute berbobot", f"{weighted['distance_m']/1000:.2f} km")
        with c3:
            st.metric("Paparan rata-rata route", f"{weighted['mean_node_exposure']:.2f}")
        with c4:
            st.metric("Paparan maksimum route", f"{weighted['max_node_exposure']:.2f}")

        delta = weighted["distance_m"] - baseline["distance_m"]
        st.caption(
            f"Rute berbobot menambah {delta/1000:.2f} km terhadap baseline untuk tujuan yang sama. "
            f"Nilai ini hanya menggambarkan konsekuensi objective yang dipilih, bukan peningkatan keselamatan yang tervalidasi."
        )

        st.markdown(
            f"""
            <div class="warning">
              <b>Tujuan:</b> {selected_name}<br>
              Fasilitas ini berasal dari hasil ekstraksi OpenStreetMap dan <b>belum diverifikasi sebagai shelter/posko evakuasi resmi</b>.
            </div>
            """,
            unsafe_allow_html=True,
        )

        route_map = build_route_map(
            G,
            weighted,
            baseline,
            (lat, lon),
            selected_name,
            (target_lat, target_lon),
            node_exposure,
            sar_points=sar_by_year.get(overlay_year, []),
            sar_year=overlay_year,
        )
        st_folium(route_map, width=None, height=620, returned_objects=[])

        map_html = route_map.get_root().render()
        st.download_button(
            "Download peta HTML",
            data=map_html,
            file_name="medansafe_route_comparison.html",
            mime="text/html",
            help="HTML menyimpan route dan marker, tetapi tile peta dasar tetap memerlukan koneksi internet.",
        )

        google_location_url = (
            "https://www.google.com/maps/search/?api=1&query="
            f"{target_lat},{target_lon}"
        )
        st.link_button(
            "Buka lokasi tujuan di Google Maps",
            google_location_url,
            help="Hanya membuka lokasi tujuan. Google Maps tidak menerima atau mengikuti route A* dari MedanSafe.",
        )

        st.caption(
            "Catatan: indeks paparan historis dihitung dari kedekatan node terhadap sampel kandidat SAR per tahun. "
            "Indeks 1.0 berarti node berada dalam radius yang dipilih pada semua tahun yang tersedia; ini bukan probabilitas banjir."
        )

footer()
