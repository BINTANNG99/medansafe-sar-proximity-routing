import streamlit as st

from utils.components import footer, header, methodology_warning

st.set_page_config(
    page_title="Cara Pakai: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded",
)

header()
st.markdown('<div class="section-title">Cara membaca hasil MedanSafe</div>', unsafe_allow_html=True)
methodology_warning()

st.subheader("1. Masukkan alamat")
st.write(
    "Alamat dikirim ke Nominatim untuk diubah menjadi koordinat. Hasil geocoding kemudian di-snap ke node jalan terdekat pada graph OpenStreetMap yang tersimpan di repository."
)

st.subheader("2. Pilih fasilitas kandidat")
st.write(
    "Daftar tujuan berasal dari kategori fasilitas OpenStreetMap yang dikumpulkan pada workflow awal. Lokasi tersebut diperlakukan sebagai kandidat tujuan untuk eksperimen routing, bukan sebagai shelter resmi atau fasilitas yang dipastikan aktif saat bencana."
)

st.subheader("3. Bandingkan baseline dan rute berbobot")
st.markdown(
    r"""
Baseline memakai biaya edge $c_e=d_e$. Rute berbobot memakai

$$
c_e=d_e(1+\alpha h_e),
$$

dengan $d_e$ panjang ruas jalan, $\alpha\ge 0$ kekuatan penalti yang dapat diubah pengguna, dan $h_e$ rata-rata indeks kedekatan historis kedua node ujung edge. Karena $\alpha$ adalah parameter eksperimen yang belum dikalibrasi terhadap outcome keselamatan, route berbobot tidak boleh disebut "rute teraman".
"""
)

st.subheader("4. Jangan salah membaca peta")
st.write(
    "Titik SAR yang ditampilkan adalah data historis. Aplikasi tidak menarik kondisi banjir saat ini. Peta HTML yang didownload menyimpan route dan marker, tetapi tile OpenStreetMap tetap memerlukan koneksi internet."
)

st.subheader("5. Google Maps")
st.write(
    "Tombol Google Maps hanya membuka lokasi fasilitas tujuan. Route A* MedanSafe tidak dikirim ke Google Maps agar aplikasi tidak memberi kesan bahwa navigasi Google mengikuti objective historis MedanSafe."
)

footer()
