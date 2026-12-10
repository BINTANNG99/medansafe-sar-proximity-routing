import streamlit as st

st.set_page_config(
    page_title="Hubungi Bantuan: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.components import header, footer

header()

st.markdown('<div class="section-title">Hubungi Bantuan: Nomor Darurat Resmi</div>',
            unsafe_allow_html=True)

st.markdown("""
<div style="background:#ffffff; border-radius:14px; padding:0.6rem 1rem;
     border:1.5px solid #cce5f6; margin-bottom:0.8rem; box-shadow:0 2px 8px rgba(1,87,155,0.06);">
    <p style="font-size:1rem; color:#37474f; line-height:1.5; margin:0;">
        Jika Anda atau orang di sekitar membutuhkan pertolongan segera saat banjir,
        hubungi nomor-nomor resmi berikut. Semua nomor di bawah ini adalah nomor resmi
        pemerintah yang dikumpulkan dari sumber terpercaya.
    </p>
</div>
""", unsafe_allow_html=True)

# ── Nomor darurat utama ─────────────────────────────────────────────────────
st.markdown("""
<div style="background: linear-gradient(135deg, #c62828, #b71c1c);
     border-radius: 18px; padding: 0.5rem 0.8rem; color: white;
     text-align: center; margin-bottom: 2rem;">
    <div style="font-size:1rem; font-weight:800; opacity:0.9;
                text-transform:uppercase; letter-spacing:0.1em; margin-bottom:0.5rem;">
        Nomor Darurat Utama: Kota Medan
    </div>
    <div style="font-size:6rem !important; font-weight:900; letter-spacing:0.2em; line-height:1;">
        112
    </div>
    <div style="font-size:1rem; opacity:0.9; margin-top:0.8rem; line-height:1.5;">
        Gratis, bisa dihubungi meski tanpa pulsa
        <br>
        Terhubung langsung ke BPBD, Pemadam Kebakaran, Polisi, dan Ambulans
        <br>
        Aktif 24 jam sehari, 7 hari seminggu
    </div>
</div>
""", unsafe_allow_html=True)

# ── Daftar nomor darurat ────────────────────────────────────────────────────
st.markdown("""
<div style="border-left:6px solid #01579b; padding-left:1rem; margin-bottom:0.6rem;">
    <div style="font-size:1.3rem; font-weight:900; color:#01579b;">
        Daftar Nomor Darurat Resmi
    </div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

kontak_kiri = [
    (
        "BPBD Kota Medan",
        "(061) 7882200",
        "WhatsApp: 081370800880",
        "Badan Penanggulangan Bencana Daerah Kota Medan. "
        "Hubungi untuk laporan banjir dan permintaan evakuasi warga.",
        "#ffebee", "#ef9a9a", "#b71c1c",
    ),
    (
        "Basarnas: Tim SAR",
        "115",
        "",
        "Tim Pencarian dan Pertolongan Nasional. Hubungi jika ada korban yang "
        "perlu diselamatkan atau terjebak banjir dan tidak bisa keluar sendiri.",
        "#ffebee", "#ef9a9a", "#b71c1c",
    ),
    (
        "Ambulans: Darurat Medis",
        "119",
        "",
        "Layanan medis darurat nasional. Hubungi jika ada yang membutuhkan "
        "pertolongan medis segera akibat banjir.",
        "#ffebee", "#ef9a9a", "#b71c1c",
    ),
    (
        "BPBD Provinsi Sumatera Utara",
        "(061) 846 8469",
        "Jl. Medan-Binjai KM 10.3, Medan",
        "Badan Penanggulangan Bencana Daerah Provinsi Sumatera Utara. "
        "Untuk koordinasi bencana skala provinsi.",
        "#fff3e0", "#ffcc80", "#e65100",
    ),
]

kontak_kanan = [
    (
        "Polrestabes Kota Medan",
        "(061) 452 0971",
        "Alternatif: (061) 452 0348",
        "Untuk bantuan keamanan, koordinasi evakuasi warga, dan penanganan "
        "situasi darurat yang melibatkan ketertiban.",
        "#fff3e0", "#ffcc80", "#e65100",
    ),
    (
        "Dinas Pemadam Kebakaran Medan",
        "113",
        "WhatsApp: 08116566113",
        "Dinas Pemadam Kebakaran dan Penyelamatan Kota Medan. "
        "Siap membantu evakuasi dan penyelamatan korban banjir.",
        "#fff3e0", "#ffcc80", "#e65100",
    ),
    (
        "RSUP H. Adam Malik",
        "(061) 415 8766",
        "Rumah sakit rujukan utama Kota Medan",
        "Rumah sakit pemerintah terbesar di Kota Medan. Untuk pasien yang "
        "membutuhkan penanganan medis segera setelah evakuasi.",
        "#e3f2fd", "#90caf9", "#01579b",
    ),
    (
        "BNPB: Badan Nasional",
        "117",
        "Badan Nasional Penanggulangan Bencana",
        "Untuk koordinasi bencana skala besar dan permintaan bantuan "
        "dari pemerintah pusat.",
        "#e3f2fd", "#90caf9", "#01579b",
    ),
]

with col1:
    for nama, nomor, keterangan, deskripsi, bg, border, teks in kontak_kiri:
        ket_html = f'<div style="font-size:12pt; color:#546e7a; margin-top:0.1rem; line-height:1.5; text-align:justify;">{keterangan}</div>' if keterangan else ""
        st.markdown(f"""
        <div style="background:#ffffff; border-radius:14px; padding:0.5rem 0.8rem;
             margin-bottom:1rem; border:1.5px solid #e0e0e0;
             border-left:6px solid {border};
             box-shadow:0 2px 8px rgba(0,0,0,0.06);">
            <div style="font-size:1.05rem; font-weight:800; color:#01579b;
                        margin-bottom:0.3rem;">
                {nama}
            </div>
            <div style="font-size:2.2rem; font-weight:900; color:{teks};
                        letter-spacing:0.05em; line-height:1.1;">
                {nomor}
            </div>
            {ket_html}
            <div style="font-size:0.95rem; color:#546e7a; margin-top:0.5rem;
                        line-height:1.5;">
                {deskripsi}
            </div>
        </div>
        """, unsafe_allow_html=True)

with col2:
    for nama, nomor, keterangan, deskripsi, bg, border, teks in kontak_kanan:
        ket_html = f'<div style="font-size:12pt; color:#546e7a; margin-top:0.1rem; line-height:1.5; text-align:justify;">{keterangan}</div>' if keterangan else ""
        st.markdown(f"""
        <div style="background:#ffffff; border-radius:14px; padding:0.5rem 0.8rem;
             margin-bottom:1rem; border:1.5px solid #e0e0e0;
             border-left:6px solid {border};
             box-shadow:0 2px 8px rgba(0,0,0,0.06);">
            <div style="font-size:1.05rem; font-weight:800; color:#01579b;
                        margin-bottom:0.3rem;">
                {nama}
            </div>
            <div style="font-size:2.2rem; font-weight:900; color:{teks};
                        letter-spacing:0.05em; line-height:1.1;">
                {nomor}
            </div>
            {ket_html}
            <div style="font-size:0.95rem; color:#546e7a; margin-top:0.5rem;
                        line-height:1.5;">
                {deskripsi}
            </div>
        </div>
        """, unsafe_allow_html=True)

st.divider()

# ── Tips menghubungi bantuan ────────────────────────────────────────────────
st.markdown("""
<div style="border-left:6px solid #0288d1; padding-left:1rem; margin-bottom:0.6rem;">
    <div style="font-size:1.3rem; font-weight:900; color:#01579b;">
        Tips Saat Menghubungi Bantuan
    </div>
</div>
""", unsafe_allow_html=True)

tips = [
    ("Sebutkan nama dan lokasi Anda dengan jelas",
     "Sebutkan nama jalan, nama kawasan atau kecamatan tempat Anda berada. "
     "Contoh: Saya di Jalan Gaharu, dekat pasar, Kecamatan Medan Area."),
    ("Sebutkan jumlah orang yang butuh bantuan",
     "Beritahu berapa orang yang bersama Anda dan apakah ada yang sakit, "
     "lansia, anak kecil, atau penyandang disabilitas."),
    ("Jelaskan kondisi sekitar Anda",
     "Beritahu kira-kira ketinggian air, apakah ada yang terluka, "
     "dan apakah Anda bisa berjalan keluar atau terjebak."),
    ("Tetap di dekat telepon setelah menghubungi",
     "Petugas mungkin akan menelepon balik untuk konfirmasi lokasi atau "
     "memberi instruksi tambahan. Jangan matikan HP Anda."),
    ("Tetap tenang dan ikuti instruksi petugas",
     "Petugas sudah terlatih menangani situasi bencana. "
     "Ikuti instruksi mereka dengan baik untuk keselamatan Anda."),
]

for judul_tip, deskripsi_tip in tips:
    st.markdown(f"""
    <div style="background:#ffffff; border-radius:12px; padding:0.5rem 0.8rem;
         border:1.5px solid #cce5f6; margin-bottom:0.7rem;
         box-shadow:0 1px 5px rgba(1,87,155,0.04);">
        <div style="font-size:1rem; font-weight:800; color:#01579b; margin-bottom:0.3rem;">
            {judul_tip}
        </div>
        <div style="font-size:0.97rem; color:#37474f; line-height:1.5;">
            {deskripsi_tip}
        </div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ── Catatan penting ─────────────────────────────────────────────────────────
st.markdown("""
<div style="background:#fff8e1; border-radius:12px; padding:0.5rem 0.8rem;
     border:1.5px solid #ffe082;">
    <div style="font-size:1rem; font-weight:800; color:#e65100; margin-bottom:0.4rem;">
        Catatan Penting
    </div>
    <p style="font-size:0.95rem; color:#37474f; line-height:1.5; margin:0;">
        Nomor-nomor di atas adalah nomor resmi pemerintah yang dikumpulkan dari sumber
        terpercaya per tahun 2026. Jika ada perubahan nomor, silakan cek langsung ke
        website resmi <b>bpbd.pemkomedan.go.id</b> atau hubungi nomor utama
        <b>112</b> yang tidak akan berubah.
    </p>
</div>
""", unsafe_allow_html=True)

footer()
