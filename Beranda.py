import json

import streamlit as st

from utils.components import footer, header, methodology_warning

st.set_page_config(
    page_title="MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded",
)

header()

with open("data/candidate_facilities_osm.json", "r", encoding="utf-8") as f:
    facilities = json.load(f)
with open("data/sar_water_candidates_by_year.json", "r", encoding="utf-8") as f:
    sar_by_year = json.load(f)

sar_total = sum(len(points) for points in sar_by_year.values())

st.markdown(
    """
    <div class="card">
      <div style="font-size:1.45rem;font-weight:900;color:#01579b;margin-bottom:.45rem;">
        Eksperimen routing historis, bukan sistem evakuasi operasional
      </div>
      <div style="line-height:1.6;">
        MedanSafe membandingkan rute jalan berbasis jarak dengan rute yang diberi penalti
        ketika melewati node yang berulang kali berada dekat sampel kandidat air dari
        pemrosesan Sentinel-1 historis. Tujuannya adalah mengeksplorasi trade-off antara
        jarak dan paparan historis, bukan menentukan rute yang "aman" atau kondisi banjir real-time.
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

methodology_warning()

c1, c2, c3 = st.columns(3)
with c1:
    st.metric("Fasilitas kandidat OSM", f"{len(facilities):,}")
with c2:
    st.metric("Sampel kandidat SAR", f"{sar_total:,}")
with c3:
    st.metric("Tahun data SAR", f"{len(sar_by_year)}")

st.caption(
    "Fasilitas kandidat bukan daftar shelter resmi. Sampel SAR bukan observasi banjir tervalidasi dan tidak menunjukkan banjir aktif."
)

st.divider()
st.markdown('<div class="section-title">Alur penggunaan prototype</div>', unsafe_allow_html=True)

steps = [
    ("1", "Masukkan lokasi", "Alamat di-geocode menggunakan Nominatim dengan konteks Kota Medan."),
    ("2", "Pilih fasilitas kandidat", "Aplikasi menampilkan fasilitas OSM terdekat secara garis lurus sebagai pilihan tujuan; status shelter tidak diverifikasi."),
    ("3", "Bandingkan dua objective", "Baseline meminimalkan jarak. Rute berbobot menambah biaya berdasarkan indeks kedekatan historis SAR."),
    ("4", "Baca keterbatasan", "Gunakan hasil sebagai demonstrasi analitis. Untuk keadaan nyata, ikuti petugas dan informasi resmi."),
]

for num, title, text in steps:
    st.markdown(
        f"""
        <div class="card">
          <b style="color:#0288d1;">{num}. {title}</b><br>
          <span>{text}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

try:
    st.page_link("pages/1_Cari_Rute_Historis.py", label="Buka eksplorasi rute", icon="🗺️")
except Exception:
    st.markdown("[Buka eksplorasi rute](/Cari_Rute_Historis)")

st.divider()
st.markdown(
    """
    <div class="danger">
      <b>Keadaan darurat:</b> Call Center 112 merupakan layanan panggilan darurat terintegrasi.
      Nomor lain yang relevan tersedia pada halaman <b>Hubungi Bantuan</b>. Jangan mengandalkan MedanSafe untuk keputusan keselamatan saat banjir berlangsung.
    </div>
    """,
    unsafe_allow_html=True,
)

footer()
