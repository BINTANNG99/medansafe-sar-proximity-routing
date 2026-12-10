import streamlit as st

from utils.components import footer, header

st.set_page_config(
    page_title="Hubungi Bantuan: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded",
)

header()
st.markdown('<div class="section-title">Layanan darurat resmi</div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="danger">
      Dalam keadaan nyata, gunakan layanan resmi dan ikuti petugas. MedanSafe tidak memantau kejadian dan tidak meneruskan laporan ke instansi mana pun.
    </div>
    """,
    unsafe_allow_html=True,
)

services = [
    (
        "112",
        "Call Center 112",
        "Layanan panggilan darurat terintegrasi. Komdigi menjelaskan bahwa penyelenggaraan dilakukan secara desentralisasi oleh pemerintah daerah dan dapat mengintegrasikan pemadam kebakaran, BPBD, kesehatan, polisi, dan instansi terkait.",
        "https://layanan112.komdigi.go.id/tentang",
    ),
    (
        "115",
        "Basarnas",
        "Kontak darurat pencarian dan pertolongan yang tercantum pada situs resmi Basarnas.",
        "https://basarnas.go.id/p/hubungi-kami",
    ),
    (
        "119",
        "PSC 119 Kementerian Kesehatan",
        "Layanan cepat tanggap darurat kesehatan.",
        "https://kemkes.go.id/id/layanan/psc-119",
    ),
    (
        "117",
        "Pusdalops BNPB",
        "Nomor yang tercantum pada halaman kontak resmi BNPB untuk Pusdalops.",
        "https://www.bnpb.go.id/kontak",
    ),
]

for number, name, desc, url in services:
    c1, c2 = st.columns([1, 4])
    with c1:
        st.markdown(f"<div style='font-size:2.5rem;font-weight:900;color:#c62828;text-align:center;'>{number}</div>", unsafe_allow_html=True)
    with c2:
        st.markdown(f"### {name}")
        st.write(desc)
        st.link_button(f"Sumber resmi {name}", url)
    st.divider()

st.caption("Nomor dan layanan dapat berubah. Tautan sumber resmi disediakan agar pembaca dapat memeriksa informasi terbaru.")

footer()
