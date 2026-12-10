import streamlit as st
import osmnx as ox
import pickle
import json
from streamlit_folium import st_folium

st.set_page_config(
    page_title="Cari Evakuasi: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.components import header, footer
from utils.geocoding import geocode_address, is_within_medan
from utils.routing import (
    cari_rute, haversine_coord,
    astar_weighted, get_flooded_edges, find_safe_node,
    build_node_index
)
from utils.map_builder import build_route_map

header()

# CSS tambahan khusus halaman ini
st.markdown("""
<style>
.posko-card {
    background: #ffffff;
    border-radius: 14px;
    padding: 0.5rem 0.8rem;
    margin-bottom: 0.8rem;
    border-left: 6px solid #0288d1;
    border-top: 1.5px solid #cce5f6;
    border-right: 1.5px solid #cce5f6;
    border-bottom: 1.5px solid #cce5f6;
    box-shadow: 0 2px 8px rgba(1,87,155,0.07);
}
.posko-rank {
    font-family: 'Times New Roman', Times, serif !important;
    font-size: 1.8rem;
    font-weight: 900;
    color: #0288d1;
    margin-right: 1rem;
    min-width: 2.5rem;
}
.posko-name {
    font-family: 'Times New Roman', Times, serif !important;
    font-size: 1rem;
    font-weight: 800;
    color: #01579b;
}
.posko-dist {
    font-family: 'Times New Roman', Times, serif !important;
    font-size: 1rem;
    color: #546e7a;
    font-weight: 600;
    margin-top: 0.2rem;
}
.risk-high {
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
.risk-low {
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
.risk-medium {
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
</style>
""", unsafe_allow_html=True)


# ── Load data (semua di-cache, hanya load sekali) ───────────────────────────
@st.cache_resource
def load_graph():
    return ox.load_graphml("data/medan_graph.graphml")


@st.cache_resource
def load_model_data():
    with open("data/flood_susceptibility_rf.pkl", "rb") as f:
        rf_model = pickle.load(f)
    with open("data/node_risk.pkl", "rb") as f:
        node_risk = pickle.load(f)
    with open("data/evacuation_posts.json", "r") as f:
        all_posko = json.load(f)
    with open("data/sar_flood_coords.json", "r") as f:
        sar_all = json.load(f)
    return rf_model, node_risk, all_posko, sar_all


@st.cache_resource
def load_posko_nodes(_G, _all_posko):
    posko_nodes = {}
    for nama, (lat, lon) in _all_posko.items():
        node = ox.distance.nearest_nodes(_G, lon, lat)
        posko_nodes[nama] = node
    return posko_nodes


@st.cache_resource
def apply_risk_weights(_G, _node_risk):
    RISK_PENALTY = 2000
    for u, v, k, data in _G.edges(keys=True, data=True):
        risk_u = _node_risk.get(u, 0.0)
        risk_v = _node_risk.get(v, 0.0)
        avg    = (risk_u + risk_v) / 2
        orig   = data.get('length', 100)
        _G[u][v][k]['weighted_length'] = orig + (avg * RISK_PENALTY)
        _G[u][v][k]['risk_score']      = avg
    return _G


@st.cache_resource
def build_spatial_index(_G):
    """cKDTree dari seluruh node — dipanggil sekali, sangat mempercepat flooded edges."""
    return build_node_index(_G)


@st.cache_resource
def compute_flood_data(_sar_all, _G, _node_tree, _node_ids):
    """
    Hitung blocked_edges dan flooded_nodes sekali saja dari semua data SAR historis.
    Tidak perlu dihitung ulang setiap user klik — data SAR tidak berubah.
    """
    coords = []
    for year, points in _sar_all.items():
        coords.extend(points)
    from utils.routing import get_flooded_edges
    blocked_edges, flooded_nodes = get_flooded_edges(
        _G, coords,
        node_tree=_node_tree,
        node_ids=_node_ids
    )
    return blocked_edges, flooded_nodes, coords


with st.spinner("Sistem sedang dimuat, mohon tunggu sebentar..."):
    G                                    = load_graph()
    rf_model, node_risk, all_posko, sar_all = load_model_data()
    all_posko_nodes                      = load_posko_nodes(G, all_posko)
    G                                    = apply_risk_weights(G, node_risk)
    node_tree, node_ids                  = build_spatial_index(G)
    blocked_edges, flooded_nodes, flood_coords = compute_flood_data(
        sar_all, G, node_tree, node_ids
    )


# ── Instruksi ───────────────────────────────────────────────────────────────
st.markdown("""
<div style="background:#e3f2fd; border-radius:14px; padding:0.7rem 1rem;
     border:1.5px solid #90caf9; margin-bottom:0.8rem;">
    <div style="font-family:'Times New Roman',Times,serif; font-size:1.1rem;
                font-weight:800; color:#01579b; margin-bottom:0.5rem;">
        Cara Mencari Tempat Evakuasi
    </div>
    <ol style="font-family:'Times New Roman',Times,serif; font-size:1rem;
               color:#37474f; line-height:1.6; margin:0; padding-left:1.2rem;">
        <li>Ketik nama jalan atau kawasan tempat Anda berada saat ini</li>
        <li>Klik tombol biru <b>CARI TEMPAT EVAKUASI</b> di bawah ini</li>
        <li>Pilih tempat evakuasi dari daftar yang muncul, pilih yang terdekat</li>
    </ol>
</div>
""", unsafe_allow_html=True)


# ── Input alamat ────────────────────────────────────────────────────────────
st.markdown("""
<div style="font-family:'Times New Roman',Times,serif; font-size:1.1rem;
            font-weight:800; color:#01579b; margin-bottom:0.5rem; text-align:center;">
    Masukkan Lokasi Anda Sekarang
</div>
""", unsafe_allow_html=True)

alamat_input = st.text_input(
    label="Lokasi Anda",
    placeholder="Contoh: Jalan Gatot Subroto   |   Kampung Lalang   |   Medan Helvetia",
    label_visibility="collapsed"
)

cari = st.button("CARI TEMPAT EVAKUASI", type="primary")

st.divider()


# ── Proses pencarian ────────────────────────────────────────────────────────
if cari:
    if not alamat_input:
        st.markdown("""
        <div class="alert-warning">
            Silakan ketik nama jalan atau alamat Anda terlebih dahulu.
        </div>
        """, unsafe_allow_html=True)
    else:
        with st.spinner("Sedang mencari lokasi Anda..."):
            lat, lon, full_addr = geocode_address(alamat_input)

        if lat is None:
            st.markdown("""
            <div class="alert-danger">
                <b>Alamat tidak ditemukan.</b><br><br>
                Coba tips berikut:<br>
                &nbsp;&nbsp;- Gunakan nama jalan saja: <b>Jalan Gatot Subroto</b><br>
                &nbsp;&nbsp;- Coba nama kecamatan: <b>Medan Helvetia</b><br>
                &nbsp;&nbsp;- Hindari singkatan, tulis nama jalan lengkap<br>
                &nbsp;&nbsp;- Tambahkan kata "Medan" di akhir: <b>Kampung Lalang Medan</b>
            </div>
            """, unsafe_allow_html=True)
        elif not is_within_medan(lat, lon):
            st.markdown("""
            <div class="alert-danger">
                <b>Lokasi di luar wilayah Kota Medan.</b><br>
                MedanSafe hanya mencakup wilayah Kota Medan.
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="alert-success">
                <b>Lokasi ditemukan:</b> {full_addr[:100]}
            </div>
            """, unsafe_allow_html=True)

            start_node = ox.distance.nearest_nodes(G, lon, lat)
            risk_start = node_risk.get(start_node, 0.0)

            if risk_start >= 0.6:
                st.markdown("""
                <div class="risk-high">
                    ⚠️ <b>[PERINGATAN]</b> Lokasi Anda berada di zona RAWAN BANJIR TINGGI.
                    Segera menuju tempat evakuasi terdekat.
                </div>
                """, unsafe_allow_html=True)
            elif risk_start >= 0.3:
                st.markdown("""
                <div class="risk-medium">
                    ⚠️ <b>[PERHATIAN]</b> Lokasi Anda berada di zona yang cukup rawan banjir.
                    Pantau kondisi sekitar dan bersiaplah untuk evakuasi.
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="risk-low">
                    ✅ <b>[AMAN]</b> Lokasi Anda relatif aman dari banjir.
                    Tetap pantau kondisi sekitar.
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            with st.spinner("Menghitung rute ke tempat evakuasi terdekat..."):
                node_lat = G.nodes[start_node]['y']
                node_lon = G.nodes[start_node]['x']

                # Sorting posko by straight-line distance dulu
                posko_distances = []
                for nama, (plat, plon) in all_posko.items():
                    dist = haversine_coord(node_lat, node_lon, plat, plon)
                    posko_distances.append((dist, nama))
                posko_distances.sort()
                top_posko_list = posko_distances[:15]

                # Cari safe start (blocked_edges sudah di-cache)
                safe_start = find_safe_node(G, start_node, flooded_nodes, blocked_edges)

                hasil_list = []
                if safe_start:
                    for _, posko_nama in top_posko_list:
                        posko_node = all_posko_nodes[posko_nama]
                        path, dist = astar_weighted(G, safe_start, posko_node, blocked_edges)
                        if dist is not None:
                            hasil_list.append({
                                "posko"       : posko_nama,
                                "jarak_km"    : dist / 1000,
                                "path"        : path,
                                "posko_coords": all_posko[posko_nama]
                            })
                    hasil_list.sort(key=lambda x: x["jarak_km"])

            if not hasil_list:
                st.markdown("""
                <div class="alert-danger">
                    <b>Tidak ada rute evakuasi yang bisa ditemukan.</b><br>
                    Lokasi Anda kemungkinan terkepung banjir dari semua arah.
                    Segera hubungi BPBD Medan <b>(061) 7882200</b>
                    atau nomor darurat <b style="font-size:1.1rem;">112</b>.
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("---")
                st.markdown("""
                <div class="section-title">Tempat Evakuasi yang Bisa Anda Tuju</div>
                <p style="font-family:'Times New Roman',Times,serif; color:#546e7a;
                          font-size:1rem; margin-bottom:1rem; text-align:center;">
                    Diurutkan dari yang paling dekat. Pilih Nomor 1 jika jalan tidak tergenang.
                </p>
                """, unsafe_allow_html=True)

                for i, hasil in enumerate(hasil_list[:5]):
                    plat, plon = hasil["posko_coords"]
                    maps_url   = f"https://www.google.com/maps/dir/{lat},{lon}/{plat},{plon}"
                    estimasi   = int(hasil["jarak_km"] / 30 * 60)

                    st.markdown(f"""
                    <div class="posko-card">
                        <div style="display:flex; align-items:flex-start; gap:1rem;">
                            <div class="posko-rank">#{i + 1}</div>
                            <div>
                                <div class="posko-name">{hasil['posko']}</div>
                                <div class="posko-dist">
                                    Jarak: {hasil['jarak_km']:.2f} km
                                    &nbsp;|&nbsp;
                                    Estimasi berkendara: sekitar {estimasi} menit
                                </div>
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                    col_maps, col_dl = st.columns([1, 1])
                    with col_maps:
                        st.link_button(
                            "Buka di Google Maps",
                            maps_url,
                            use_container_width=True
                        )
                    with col_dl:
                        m_dl    = build_route_map(G, hasil, (lat, lon), node_risk, flood_coords)
                        dl_html = m_dl._repr_html_()
                        st.download_button(
                            label="Download Peta Offline",
                            data=dl_html,
                            file_name=f"evakuasi_{hasil['posko'][:20].replace(' ', '_')}.html",
                            mime="text/html",
                            use_container_width=True,
                            key=f"dl_{i}"
                        )

                # Peta rute terbaik
                st.markdown("---")
                st.markdown("""
                <div class="section-title">Peta Rute Evakuasi Terdekat</div>
                <p style="font-family:'Times New Roman',Times,serif; color:#546e7a;
                          font-size:1rem; margin-bottom:1rem; text-align:center;">
                    Garis biru = jalan yang disarankan.
                    Lingkaran merah/oranye = area rawan banjir.
                </p>
                """, unsafe_allow_html=True)
                m = build_route_map(G, hasil_list[0], (lat, lon), node_risk, flood_coords)
                st_folium(m, width=None, height=500, returned_objects=[])

footer()
