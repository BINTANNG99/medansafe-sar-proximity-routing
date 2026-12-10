import streamlit as st

st.set_page_config(
    page_title="Tentang MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.components import header, footer

header()

st.markdown('<div class="section-title">Tentang MedanSafe</div>',
            unsafe_allow_html=True)

# ── Pembuat website ─────────────────────────────────────────────────────────
col_info, col_kontak = st.columns([2, 1])

with col_info:
    st.markdown("""
    <div style="background:#e3f2fd; border-radius:14px; padding:0.7rem 1rem;
         border:1.5px solid #90caf9; margin-bottom:0.8rem;">
        <div style="font-size:1.3rem; font-weight:900; color:#01579b; margin-bottom:0.3rem;">
            Dibuat oleh Bintang Hutagalung
        </div>
        <div style="font-size:1rem; color:#37474f; line-height:1.5;">
            Tahun Pembuatan: 2026
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="border-left:6px solid #0288d1; padding-left:1rem; margin-bottom:1rem;">
        <div style="font-size:1.2rem; font-weight:900; color:#01579b;">
            Latar Belakang dan Tujuan
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:#ffffff; border-radius:14px; padding:0.6rem 1rem;
         border:1.5px solid #cce5f6; margin-bottom:0.6rem;
         box-shadow:0 2px 6px rgba(1,87,155,0.05);">
        <p style="font-size:1rem; color:#37474f; line-height:1.5; margin:0;">
            Kota Medan adalah salah satu kota paling rawan banjir di Indonesia.
            Setiap tahun, ribuan warga harus mengungsi saat banjir besar melanda,
            terutama di wilayah Marelan, Labuhan, Deli, dan Helvetia.
        </p>
        <p style="font-size:1rem; color:#37474f; line-height:1.5; margin:1rem 0 0 0;">
            Masalah yang selalu berulang: warga tidak tahu jalan mana yang masih bisa
            dilalui dan ke mana harus pergi. Sinyal komunikasi sering terputus di area
            yang paling parah terdampak. Kondisi ini membuat proses evakuasi menjadi
            lambat dan membingungkan, terutama bagi lansia dan warga yang tidak terbiasa
            dengan teknologi.
        </p>
        <p style="font-size:1rem; color:#37474f; line-height:1.5; margin:1rem 0 0 0;">
            MedanSafe hadir untuk mengatasi masalah ini. Dengan menggunakan data
            citra satelit banjir dari tahun 2021 hingga 2025, sistem ini secara otomatis
            menghitung rute evakuasi teraman dari lokasi pengguna ke tempat pengungsian
            terdekat, menghindari jalan-jalan yang berpotensi tergenang.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="border-left:6px solid #0288d1; padding-left:1rem; margin-bottom:1rem;
                margin-top:0.8rem;">
        <div style="font-size:1.2rem; font-weight:900; color:#01579b;">
            Sumber Data yang Digunakan
        </div>
    </div>
    """, unsafe_allow_html=True)

    sumber_data = [
        ("Data Banjir Historis",
         "Rekaman 5 kejadian banjir besar di Kota Medan antara tahun 2021 hingga 2025. "
         "Data ini berasal dari citra satelit pengamatan bumi yang mendeteksi area "
         "yang tergenang air dari angkasa."),
        ("Data Ketinggian Tanah",
         "Informasi ketinggian tanah seluruh wilayah Kota Medan dengan resolusi 30 meter. "
         "Area yang lebih rendah dari permukaan laut atau daerah sekitarnya lebih "
         "rentan terhadap genangan banjir."),
        ("Data Curah Hujan",
         "Rekaman curah hujan bulanan dari satelit pemantau cuaca. Data ini digunakan "
         "untuk mengidentifikasi wilayah yang menerima curah hujan tinggi secara konsisten, "
         "yang berkontribusi pada risiko banjir."),
        ("Peta Jalan Kota Medan",
         "Jaringan jalan lengkap Kota Medan dari OpenStreetMap, peta digital yang "
         "dibuat dan diperbarui oleh komunitas secara terbuka. Data ini mencakup "
         "lebih dari 42.000 titik persimpangan dan 99.000 ruas jalan."),
        ("Daftar Tempat Evakuasi",
         "Lebih dari 500 lokasi yang bisa digunakan sebagai tempat pengungsian, "
         "termasuk rumah sakit, klinik, sekolah, dan kantor kecamatan, "
         "semuanya dari peta jalan resmi OpenStreetMap."),
    ]

    for judul_data, deskripsi_data in sumber_data:
        st.markdown(f"""
        <div style="background:#ffffff; border-radius:12px; padding:0.5rem 0.8rem;
             border:1.5px solid #cce5f6; margin-bottom:0.7rem;
             box-shadow:0 1px 4px rgba(1,87,155,0.04);">
            <div style="font-size:1rem; font-weight:800; color:#01579b; margin-bottom:0.3rem;">
                {judul_data}
            </div>
            <div style="font-size:0.97rem; color:#37474f; line-height:1.5;">
                {deskripsi_data}
            </div>
        </div>
        """, unsafe_allow_html=True)

with col_kontak:
    st.markdown("""
    <div style="background:#e3f2fd; border-radius:14px; padding:0.6rem 0.9rem;
         border:1.5px solid #90caf9; margin-bottom:0.6rem;">
        <div style="font-size:12pt; font-weight:900; color:#01579b; margin-bottom:0.5rem;">
            Hubungi Pembuat
        </div>
        <div style="font-size:0.97rem; color:#37474f; line-height:1.5;">
            <b>Email:</b><br>
            <EMAIL>
            <br><br>
            <b>WhatsApp:</b><br>
            081299902313
            <br><br>
            <b>GitHub:</b><br>
            BINTANNG99
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:#ffffff; border-radius:14px; padding:0.6rem 0.9rem;
         border:1.5px solid #cce5f6; margin-bottom:0.6rem;">
        <div style="font-size:12pt; font-weight:900; color:#01579b; margin-bottom:0.5rem;">
            Statistik Sistem
        </div>
    """, unsafe_allow_html=True)

    statistik = [
        ("42.678", "Titik persimpangan jalan"),
        ("99.736", "Ruas jalan yang dipetakan"),
        ("513+",   "Tempat evakuasi tersedia"),
        ("458",    "Titik banjir historis terdata"),
        ("5 tahun", "Rentang data banjir (2021–2025)"),
        ("46 km2",  "Perkiraan luas area banjir Nov 2025"),
    ]

    for nilai, label in statistik:
        st.markdown(f"""
        <div style="display:flex; justify-content:space-between; align-items:center;
             border-bottom:1px solid #e3f2fd; padding:0.5rem 0;">
            <span style="font-size:12pt; color:#546e7a;">{label}</span>
            <span style="font-size:12pt; font-weight:900; color:#0288d1;">{nilai}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

st.divider()

# ── Disclaimer ──────────────────────────────────────────────────────────────
st.markdown("""
<div style="border-left:6px solid #e65100; padding-left:1rem; margin-bottom:1rem;">
    <div style="font-size:1.2rem; font-weight:900; color:#01579b;">
        Batasan dan Disclaimer
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#fff8e1; border-radius:14px; padding:0.7rem 1rem;
     border:1.5px solid #ffe082;">
    <ul style="font-size:0.97rem; color:#37474f; line-height:1.5;
               margin:0; padding-left:1.2rem;">
        <li>
            MedanSafe adalah proyek penelitian independen dan <b>bukan website resmi pemerintah</b>.
        </li>
        <li>
            Rute evakuasi yang ditampilkan berdasarkan data historis dan mungkin berbeda
            dari kondisi banjir aktual di lapangan pada saat penggunaan.
        </li>
        <li>
            Selalu konfirmasi informasi evakuasi dengan petugas BPBD atau Tim SAR
            yang ada di lapangan, instruksi mereka lebih akurat dan terkini.
        </li>
        <li>
            Data tempat evakuasi bersumber dari peta jalan umum dan tidak menjamin
            semua lokasi aktif sebagai posko pengungsian saat bencana berlangsung.
        </li>
        <li>
            Website ini dibuat semaksimal mungkin untuk membantu warga, namun pembuat
            tidak bertanggung jawab atas keputusan yang diambil berdasarkan informasi
            di website ini. Keselamatan jiwa tetap menjadi tanggung jawab bersama.
        </li>
    </ul>
</div>
""", unsafe_allow_html=True)

footer()
