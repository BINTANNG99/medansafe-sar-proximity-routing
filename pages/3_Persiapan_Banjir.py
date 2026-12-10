import streamlit as st

from utils.components import footer, header

st.set_page_config(
    page_title="Persiapan Banjir: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded",
)

header()
st.markdown('<div class="section-title">Persiapan banjir: rujukan praktis</div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="info">
      Ringkasan di halaman ini mengikuti prinsip umum kesiapsiagaan dari <b>BNPB, Buku Saku Tanggap Tangkas Tangguh Menghadapi Bencana</b>. Untuk instruksi operasional, gunakan informasi terbaru dari pemerintah dan petugas di lapangan.
    </div>
    """,
    unsafe_allow_html=True,
)

sections = {
    "Sebelum banjir": [
        "Kenali ancaman banjir di lingkungan dan rute menuju lokasi yang ditetapkan pemerintah sebagai tempat evakuasi.",
        "Simpan dokumen penting dan kebutuhan dasar di tempat yang mudah dibawa serta terlindung dari air.",
        "Pantau informasi resmi cuaca dan kebencanaan, terutama ketika hujan lebat berlangsung atau ada peringatan.",
        "Pastikan anggota keluarga mengetahui cara menghubungi layanan darurat dan titik berkumpul keluarga.",
    ],
    "Saat banjir": [
        "Ikuti perintah evakuasi dari petugas dan jangan menunggu aplikasi ini untuk menentukan keputusan keselamatan.",
        "Hindari menerobos genangan atau arus yang tidak diketahui kedalaman dan kekuatannya.",
        "Matikan sumber listrik hanya jika dapat dilakukan dengan aman dan sesuai instruksi yang berlaku.",
        "Utamakan bantuan bagi anak, lansia, penyandang disabilitas, dan orang yang memerlukan pendampingan.",
    ],
    "Setelah banjir": [
        "Kembali hanya setelah ada informasi bahwa kondisi cukup aman dari otoritas setempat.",
        "Waspadai instalasi listrik, bangunan rusak, air tercemar, dan bahaya sekunder lain.",
        "Dokumentasikan kerusakan bila diperlukan untuk pelaporan dan ikuti arahan pemulihan dari pemerintah setempat.",
    ],
}

for title, items in sections.items():
    st.subheader(title)
    for item in items:
        st.markdown(f"- {item}")

st.link_button(
    "Buka Buku Saku BNPB",
    "https://www.bnpb.go.id/buku/buku-saku-tanggap-tangkas-tangguh-cetakan-kelima-2020",
)

footer()
