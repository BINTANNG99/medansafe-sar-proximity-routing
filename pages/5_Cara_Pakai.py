import streamlit as st

st.set_page_config(
    page_title="Cara Pakai: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.components import header, footer

header()

st.markdown('<div class="section-title">Panduan Penggunaan MedanSafe</div>',
            unsafe_allow_html=True)

st.markdown("""
<div style="background:#ffffff; border-radius:14px; padding:0.6rem 1rem;
     border:1.5px solid #cce5f6; margin-bottom:0.8rem; box-shadow:0 2px 8px rgba(1,87,155,0.06);">
    <p style="font-size:1rem; color:#37474f; line-height:1.5; margin:0;">
        Panduan ini menjelaskan langkah demi langkah cara menggunakan MedanSafe.
        Bacalah sampai selesai agar Anda siap menggunakan website ini saat banjir terjadi.
        Lebih baik dipelajari sekarang sebelum kondisi darurat.
    </p>
</div>
""", unsafe_allow_html=True)


def buat_langkah(nomor, judul, deskripsi, warna_aksen="#0288d1"):
    st.markdown(f"""
    <div style="background:#ffffff; border-radius:14px; padding:0.7rem 1rem;
         border-left:6px solid {warna_aksen}; border-top:1.5px solid #e3f2fd;
         border-right:1.5px solid #e3f2fd; border-bottom:1.5px solid #e3f2fd;
         margin-bottom:1rem; box-shadow:0 2px 6px rgba(1,87,155,0.06);">
        <div style="font-size:0.8rem; font-weight:800; color:{warna_aksen};
                    text-transform:uppercase; letter-spacing:0.1em; margin-bottom:0.3rem;">
            {nomor}
        </div>
        <div style="font-size:1.15rem; font-weight:800; color:#01579b; margin-bottom:0.5rem;">
            {judul}
        </div>
        <div style="font-size:1rem; color:#37474f; line-height:1.5;">
            {deskripsi}
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── Cara mencari tempat evakuasi ────────────────────────────────────────────
st.markdown("""
<div style="border-left:6px solid #01579b; padding-left:1rem;
            margin-bottom:0.6rem; margin-top:0.5rem;">
    <div style="font-size:1.3rem; font-weight:900; color:#01579b;">
        Bagian 1: Cara Mencari Tempat Evakuasi
    </div>
</div>
""", unsafe_allow_html=True)

buat_langkah(
    "Langkah 1",
    "Buka Halaman Cari Evakuasi",
    "Klik menu <b>Cari Evakuasi</b> di panel sebelah kiri layar. "
    "Anda akan melihat halaman dengan kotak pencarian besar di atasnya."
)

buat_langkah(
    "Langkah 2",
    "Ketik Nama Jalan Tempat Anda Berada",
    "Klik kotak pencarian dan ketik nama jalan atau kawasan tempat Anda berada saat ini.<br><br>"
    "Contoh yang bisa Anda ketik:<br>"
    "&nbsp;&nbsp;- <b>Jalan Gatot Subroto</b><br>"
    "&nbsp;&nbsp;- <b>Kampung Lalang</b><br>"
    "&nbsp;&nbsp;- <b>Medan Helvetia</b><br>"
    "&nbsp;&nbsp;- <b>Jalan Sisingamangaraja</b><br>"
    "&nbsp;&nbsp;- <b>Perumahan Griya Riatur Indah</b><br><br>"
    "Tidak perlu mengetik alamat lengkap. Cukup nama jalan atau nama kawasan saja."
)

buat_langkah(
    "Langkah 3",
    "Klik Tombol CARI TEMPAT EVAKUASI",
    "Setelah mengetik nama jalan, klik tombol biru besar bertuliskan "
    "<b>CARI TEMPAT EVAKUASI</b>.<br><br>"
    "Tunggu beberapa detik, sistem sedang menghitung rute teraman dari lokasi Anda "
    "ke semua tempat evakuasi yang ada. Proses ini biasanya selesai dalam 5–10 detik."
)

buat_langkah(
    "Langkah 4",
    "Baca Status Risiko Lokasi Anda",
    "Setelah hasil muncul, perhatikan kotak berwarna di atas daftar tempat evakuasi:<br><br>"
    "&nbsp;&nbsp;- <b>[PERINGATAN] kotak merah</b>: lokasi Anda sangat rawan banjir, "
    "segera evakuasi<br>"
    "&nbsp;&nbsp;- <b>[PERHATIAN] kotak oranye</b>: lokasi Anda cukup rawan, bersiaplah<br>"
    "&nbsp;&nbsp;- <b>[AMAN] kotak hijau</b>: lokasi Anda relatif aman, tetap waspada"
)

buat_langkah(
    "Langkah 5",
    "Lihat Daftar Tempat Evakuasi",
    "Di bawah status risiko, muncul daftar tempat evakuasi terdekat, mulai dari "
    "Nomor 1 (paling dekat) hingga Nomor 5.<br><br>"
    "Setiap tempat evakuasi menampilkan:<br>"
    "&nbsp;&nbsp;- Nama tempat evakuasi<br>"
    "&nbsp;&nbsp;- Jarak dari lokasi Anda (dalam kilometer)<br>"
    "&nbsp;&nbsp;- Estimasi waktu perjalanan berkendara<br>"
    "&nbsp;&nbsp;- Dua tombol: Google Maps dan Download Peta Offline"
)

buat_langkah(
    "Langkah 6",
    "Pilih Cara Menuju Tempat Evakuasi",
    "Untuk setiap tempat evakuasi, Anda punya dua pilihan:<br><br>"
    "&nbsp;&nbsp;- <b>Tombol Buka di Google Maps</b>: klik ini untuk langsung membuka "
    "navigasi di Google Maps. HP Anda harus terhubung internet.<br><br>"
    "&nbsp;&nbsp;- <b>Tombol Download Peta Offline</b>: klik ini untuk menyimpan peta "
    "ke HP Anda. Peta ini bisa dibuka kapan saja, bahkan tanpa internet."
)

st.divider()

# ── Cara download peta offline ──────────────────────────────────────────────
st.markdown("""
<div style="border-left:6px solid #2e7d32; padding-left:1rem;
            margin-bottom:0.6rem; margin-top:0.5rem;">
    <div style="font-size:1.3rem; font-weight:900; color:#01579b;">
        Bagian 2: Cara Download dan Menggunakan Peta Offline
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background:#e8f5e9; border-radius:12px; padding:0.5rem 0.8rem;
     border:1.5px solid #a5d6a7; margin-bottom:1rem;">
    <p style="font-size:1rem; color:#1b5e20; font-weight:700; margin:0;">
        Kami sangat menyarankan Anda menyimpan peta evakuasi ke HP <b>sebelum banjir terjadi</b>.
        Saat banjir, sinyal internet sering terputus sehingga peta online tidak bisa dibuka.
    </p>
</div>
""", unsafe_allow_html=True)

buat_langkah(
    "Langkah 1",
    "Cari Rute Evakuasi dari Rumah Anda",
    "Buka halaman Cari Evakuasi dan cari rute dari alamat rumah Anda "
    "seperti yang dijelaskan di Bagian 1 di atas.",
    "#2e7d32"
)

buat_langkah(
    "Langkah 2",
    "Klik Tombol Download Peta Offline",
    "Di bawah nama tempat evakuasi, klik tombol bertuliskan "
    "<b>Download Peta Offline</b>. File peta dalam format HTML akan "
    "tersimpan otomatis ke HP atau komputer Anda.",
    "#2e7d32"
)

buat_langkah(
    "Langkah 3",
    "Simpan File di Tempat yang Mudah Ditemukan",
    "Cari file yang baru didownload, biasanya bernama "
    "<i>evakuasi_[nama_posko].html</i>. Pindahkan ke folder yang mudah Anda ingat, "
    "misalnya folder Dokumen atau langsung di layar utama HP.",
    "#2e7d32"
)

buat_langkah(
    "Langkah 4",
    "Cara Membuka Peta Saat Offline",
    "Saat banjir terjadi dan sinyal hilang:<br>"
    "&nbsp;&nbsp;1. Buka aplikasi File Manager di HP Anda<br>"
    "&nbsp;&nbsp;2. Cari file peta yang sudah disimpan<br>"
    "&nbsp;&nbsp;3. Ketuk file tersebut, pilih buka dengan browser (Chrome atau Firefox)<br>"
    "&nbsp;&nbsp;4. Peta akan tampil lengkap meski tanpa koneksi internet",
    "#2e7d32"
)

st.divider()

# ── Cara membaca warna dan simbol ───────────────────────────────────────────
st.markdown("""
<div style="border-left:6px solid #6a1b9a; padding-left:1rem;
            margin-bottom:0.6rem; margin-top:0.5rem;">
    <div style="font-size:1.3rem; font-weight:900; color:#01579b;">
        Bagian 3: Cara Membaca Warna dan Simbol di Peta
    </div>
</div>
""", unsafe_allow_html=True)

simbol_peta = [
    ("[TITIK BIRU] Ikon rumah berwarna biru",    "Lokasi Anda saat ini",
     "#e3f2fd", "#90caf9", "#01579b"),
    ("[TITIK HIJAU] Ikon salib berwarna hijau",   "Tempat evakuasi yang dituju",
     "#e8f5e9", "#a5d6a7", "#1b5e20"),
    ("[GARIS BIRU TEBAL] Garis biru di atas jalan", "Rute jalan yang disarankan untuk dilalui",
     "#e3f2fd", "#90caf9", "#01579b"),
    ("[LINGKARAN MERAH] Area berwarna merah",     "Zona sangat rawan banjir, hindari jika memungkinkan",
     "#ffebee", "#ef9a9a", "#b71c1c"),
    ("[LINGKARAN ORANYE] Area berwarna oranye",   "Zona cukup rawan banjir, berhati-hati",
     "#fff3e0", "#ffcc80", "#e65100"),
]

for simbol, arti, bg, border, teks in simbol_peta:
    st.markdown(f"""
    <div style="background:{bg}; border:1.5px solid {border}; border-radius:10px;
         padding:0.4rem 0.7rem; margin-bottom:0.6rem; display:flex;
         align-items:center; gap:1rem;">
        <div style="font-size:12pt; font-weight:800; color:{teks};
                    min-width:280px; line-height:1.5; text-align:justify;">{simbol}</div>
        <div style="font-size:12pt; color:#37474f; line-height:1.5; text-align:justify;">{arti}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div style="background:#e3f2fd; border-radius:12px; padding:0.5rem 0.8rem;
     border:1.5px solid #90caf9; margin-top:1rem;">
    <p style="font-size:0.95rem; font-weight:700; color:#01579b; margin:0 0 0.4rem 0;">
        Tips Menggunakan Peta di HP
    </p>
    <ul style="font-size:0.95rem; color:#37474f; line-height:1.5; margin:0; padding-left:1.2rem;">
        <li>Cubit layar dengan 2 jari untuk memperbesar area yang ingin dilihat</li>
        <li>Geser peta ke segala arah untuk melihat area lain di sekitar Anda</li>
        <li>Ketuk garis biru di peta untuk melihat nama jalan yang harus dilalui</li>
        <li>Putar HP ke posisi horizontal untuk tampilan peta yang lebih lebar</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.divider()

# ── Cara menggunakan Google Maps ────────────────────────────────────────────
st.markdown("""
<div style="border-left:6px solid #0288d1; padding-left:1rem;
            margin-bottom:0.6rem; margin-top:0.5rem;">
    <div style="font-size:1.3rem; font-weight:900; color:#01579b;">
        Bagian 4: Cara Menggunakan Google Maps dari Website Ini
    </div>
</div>
""", unsafe_allow_html=True)

buat_langkah(
    "Langkah 1",
    "Pastikan HP Terhubung Internet",
    "Google Maps membutuhkan koneksi internet untuk menampilkan peta dan navigasi. "
    "Pastikan WiFi atau data seluler aktif sebelum menekan tombol Google Maps.",
    "#0288d1"
)

buat_langkah(
    "Langkah 2",
    "Klik Tombol Buka di Google Maps",
    "Tombol ini akan membuka Google Maps langsung dengan rute dari lokasi Anda "
    "ke tempat evakuasi yang dipilih. Google Maps akan terbuka di tab browser baru "
    "atau langsung di aplikasi Google Maps di HP Anda.",
    "#0288d1"
)

buat_langkah(
    "Langkah 3",
    "Ikuti Navigasi Suara Google Maps",
    "Google Maps akan memandu Anda dengan suara. Ikuti instruksi yang diberikan. "
    "Jika ada jalan yang tergenang, putar balik dan pilih rute alternatif "
    "ketuk tombol Rute Lain di Google Maps.",
    "#0288d1"
)

st.divider()

# ── Tips penting ────────────────────────────────────────────────────────────
st.markdown("""
<div style="background:#fff8e1; border:2px solid #ffe082; border-radius:14px;
     padding:0.7rem 1rem; margin-top:0.5rem;">
    <div style="font-size:1.1rem; font-weight:800; color:#e65100; margin-bottom:0.8rem;">
        Tips Penting dari Kami
    </div>
    <ul style="font-size:1rem; color:#37474f; line-height:1.5; margin:0; padding-left:1.2rem;">
        <li>Simpan peta evakuasi ke HP Anda <b>sekarang</b>, sebelum banjir terjadi</li>
        <li>Beritahu anggota keluarga lain tentang lokasi tempat evakuasi terdekat</li>
        <li>Jika ragu atau butuh bantuan segera, hubungi <b>112</b>, gratis tanpa pulsa</li>
        <li>Selalu ikuti instruksi dari petugas BPBD dan Tim SAR di lapangan</li>
        <li>Jangan masuk ke air banjir yang mengalir deras, sangat berbahaya</li>
    </ul>
</div>
""", unsafe_allow_html=True)

footer()
