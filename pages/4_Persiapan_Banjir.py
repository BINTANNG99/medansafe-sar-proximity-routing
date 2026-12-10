import streamlit as st

st.set_page_config(
    page_title="Persiapan Banjir: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.components import header, footer

header()

st.markdown('<div class="section-title">Persiapan Menghadapi Banjir</div>',
            unsafe_allow_html=True)

st.markdown("""
<div style="background:#ffffff; border-radius:14px; padding:0.6rem 1rem;
     border:1.5px solid #cce5f6; margin-bottom:0.8rem; box-shadow:0 2px 8px rgba(1,87,155,0.06);">
    <p style="font-size:1rem; color:#37474f; line-height:1.5; margin:0;">
        Banjir bisa datang kapan saja, terutama di musim hujan November hingga Januari.
        Persiapan yang baik sebelum banjir terjadi bisa menyelamatkan nyawa keluarga Anda.
        Baca panduan ini baik-baik dan siapkan semua yang disebutkan sejak sekarang.
    </p>
</div>
""", unsafe_allow_html=True)


def buat_kartu_judul(judul, warna_aksen="#0288d1"):
    st.markdown(f"""
    <div style="border-left:6px solid {warna_aksen}; padding-left:1rem;
                margin-bottom:1rem; margin-top:0.8rem;">
        <div style="font-size:1.4rem; font-weight:900; color:#01579b;">
            {judul}
        </div>
    </div>
    """, unsafe_allow_html=True)


def buat_item_checklist(teks, penting=False):
    warna = "#b71c1c" if penting else "#37474f"
    tandai = " [PENTING]" if penting else ""
    st.markdown(f"""
    <div style="background:#ffffff; border-radius:10px; padding:0.4rem 0.7rem;
         border:1.5px solid #e3f2fd; margin-bottom:0.5rem;
         display:flex; align-items:flex-start; gap:0.7rem;">
        <div style="font-size:1.1rem; color:#0288d1; font-weight:900;
                    margin-top:0.05rem; min-width:1.2rem;">[V]</div>
        <div style="font-size:1rem; color:{warna}; line-height:1.5;">
            {teks}<b style="color:#c62828;">{tandai}</b>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── Bagian 1: Tas siaga bencana ─────────────────────────────────────────────
buat_kartu_judul("1. Tas Siaga Bencana: Siapkan dari Sekarang", "#0288d1")

st.markdown("""
<div style="background:#e3f2fd; border-radius:12px; padding:0.5rem 0.8rem;
     border:1.5px solid #90caf9; margin-bottom:1rem;">
    <p style="font-size:1rem; color:#01579b; font-weight:700; margin:0;">
        Siapkan satu tas khusus berisi barang-barang di bawah ini.
        Simpan di tempat yang mudah dijangkau dan mudah dibawa saat harus keluar rumah cepat.
    </p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Kebutuhan Dasar**")
    buat_item_checklist("Air minum bersih, minimal 3 liter per orang untuk 3 hari", penting=True)
    buat_item_checklist("Makanan tahan lama: biskuit, mie instan, kornet")
    buat_item_checklist("Senter dan baterai cadangan")
    buat_item_checklist("Kotak P3K lengkap dengan obat-obatan rutin keluarga", penting=True)
    buat_item_checklist("Peluit untuk memberi tanda jika terjebak")
    buat_item_checklist("Pakaian ganti untuk 3 hari")
    buat_item_checklist("Selimut atau jas hujan")

with col2:
    st.markdown("**Komunikasi dan Navigasi**")
    buat_item_checklist("HP yang sudah terisi penuh dan power bank terisi penuh", penting=True)
    buat_item_checklist("Nomor telepon penting tersimpan di HP: 112, BPBD, keluarga")
    buat_item_checklist("Peta evakuasi yang sudah didownload dari MedanSafe", penting=True)
    buat_item_checklist("Uang tunai secukupnya, ATM mungkin tidak bisa diakses")
    buat_item_checklist("Radio kecil berbaterai untuk mendapat informasi darurat")
    buat_item_checklist("Kantong plastik besar untuk melindungi barang dari air")

# ── Bagian 2: Dokumen penting ───────────────────────────────────────────────
buat_kartu_judul("2. Dokumen Penting: Masukkan dalam Plastik Kedap Air", "#c62828")

st.markdown("""
<div style="background:#ffebee; border-radius:12px; padding:0.5rem 0.8rem;
     border:1.5px solid #ef9a9a; margin-bottom:1rem;">
    <p style="font-size:1rem; color:#b71c1c; font-weight:700; margin:0;">
        Dokumen yang basah atau rusak sangat sulit diganti. Masukkan semua dokumen penting
        ke dalam kantong plastik ziplock sebelum banjir datang.
    </p>
</div>
""", unsafe_allow_html=True)

col3, col4 = st.columns(2)

with col3:
    buat_item_checklist("Kartu Tanda Penduduk (KTP) seluruh anggota keluarga", penting=True)
    buat_item_checklist("Kartu Keluarga (KK)", penting=True)
    buat_item_checklist("Buku Nikah atau Akta Kelahiran")
    buat_item_checklist("Ijazah dan sertifikat penting")

with col4:
    buat_item_checklist("Buku tabungan dan kartu ATM")
    buat_item_checklist("BPJS Kesehatan / kartu asuransi")
    buat_item_checklist("Sertifikat tanah atau dokumen kepemilikan rumah")
    buat_item_checklist("Foto seluruh anggota keluarga (untuk keperluan pencarian jika terpisah)")

# ── Bagian 3: Keselamatan keluarga ──────────────────────────────────────────
buat_kartu_judul("3. Keselamatan Keluarga: Diskusikan Sebelum Banjir Terjadi", "#0288d1")

tips_keluarga = [
    ("Tentukan tempat berkumpul jika keluarga terpisah",
     "Pilih satu lokasi yang dikenal semua anggota keluarga, misalnya masjid kecamatan "
     "atau rumah saudara di daerah yang lebih aman."),
    ("Simpan nomor darurat di ingatan semua anggota keluarga",
     "Pastikan semua orang hafal nomor 112. Ajarkan anak-anak cara menelepon 112 "
     "dan apa yang harus mereka katakan."),
    ("Ketahui rute evakuasi dari rumah",
     "Cari tahu lebih dulu dengan MedanSafe, tempat evakuasi terdekat dari rumah Anda "
     "dan rute untuk menuju ke sana. Latih sekali jika memungkinkan."),
    ("Perhatikan anggota keluarga yang butuh bantuan khusus",
     "Lansia, anak kecil, orang sakit, dan penyandang disabilitas perlu perhatian lebih. "
     "Rencanakan siapa yang akan membantu mereka saat evakuasi."),
]

for judul_tip, deskripsi_tip in tips_keluarga:
    st.markdown(f"""
    <div style="background:#ffffff; border-radius:12px; padding:0.5rem 0.8rem;
         border:1.5px solid #cce5f6; margin-bottom:0.8rem;
         box-shadow:0 1px 5px rgba(1,87,155,0.05);">
        <div style="font-size:1rem; font-weight:800; color:#01579b; margin-bottom:0.3rem;">
            {judul_tip}
        </div>
        <div style="font-size:0.97rem; color:#37474f; line-height:1.5;">
            {deskripsi_tip}
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── Bagian 4: Saat air mulai naik ───────────────────────────────────────────
buat_kartu_judul("4. Yang Harus Dilakukan Saat Air Mulai Naik", "#e65100")

st.markdown("""
<div style="background:#fff8e1; border-radius:12px; padding:0.5rem 0.8rem;
     border:1.5px solid #ffe082; margin-bottom:1rem;">
    <p style="font-size:1rem; color:#e65100; font-weight:700; margin:0;">
        Jangan tunggu sampai air masuk rumah. Ambil tindakan segera ketika melihat
        tanda-tanda banjir di sekitar Anda.
    </p>
</div>
""", unsafe_allow_html=True)

langkah_saat_banjir = [
    "Matikan listrik di panel utama untuk mencegah korsleting, jangan sentuh panel jika sudah ada air",
    "Angkat barang-barang berharga dan dokumen penting ke lantai atas atau tempat yang lebih tinggi",
    "Isi bathtub, ember, dan botol dengan air bersih, air PDAM bisa terputus saat banjir",
    "Hubungi keluarga dan beritahu kondisi Anda sekarang",
    "Buka MedanSafe dan cari tempat evakuasi terdekat, atau buka peta offline yang sudah disimpan",
    "Ambil tas siaga bencana yang sudah Anda siapkan",
    "Jika air naik cepat dan tidak ada waktu, segera keluar rumah menuju tempat evakuasi",
    "Jangan coba menyeberangi air yang mengalir deras, tunggu bantuan atau cari jalan memutar",
]

for i, langkah in enumerate(langkah_saat_banjir, 1):
    st.markdown(f"""
    <div style="background:#ffffff; border-radius:10px; padding:0.4rem 0.7rem;
         border-left:5px solid #e65100; border-top:1.5px solid #ffe082;
         border-right:1.5px solid #ffe082; border-bottom:1.5px solid #ffe082;
         margin-bottom:0.6rem; display:flex; gap:0.8rem; align-items:flex-start;">
        <div style="font-size:1.1rem; font-weight:900; color:#e65100;
                    min-width:1.8rem;">{i}.</div>
        <div style="font-size:1rem; color:#37474f; line-height:1.5;">{langkah}</div>
    </div>
    """, unsafe_allow_html=True)

# ── Bagian 5: Setelah banjir surut ──────────────────────────────────────────
buat_kartu_judul("5. Yang Harus Dilakukan Setelah Banjir Surut", "#2e7d32")

langkah_setelah_banjir = [
    ("Jangan langsung masuk rumah",
     "Periksa dulu dari luar, apakah ada kerusakan struktur seperti dinding retak "
     "atau lantai amblas yang bisa membahayakan."),
    ("Jangan hidupkan listrik sebelum dicek teknisi",
     "Hubungi PLN atau teknisi listrik sebelum menyalakan kembali panel listrik rumah Anda."),
    ("Bersihkan lumpur dan kotoran dengan hati-hati",
     "Gunakan sarung tangan dan sepatu bot. Air banjir mengandung kuman berbahaya."),
    ("Buang makanan yang terkena air banjir",
     "Jangan konsumsi makanan, minuman, atau bahan masak yang sudah terkena air banjir."),
    ("Periksa kesehatan seluruh keluarga",
     "Cuci tangan sesering mungkin. Waspada demam, diare, atau gatal-gatal, segera ke puskesmas."),
    ("Laporkan kerusakan ke RT/RW atau BPBD",
     "Data kerusakan Anda penting untuk mendapat bantuan pemulihan dari pemerintah."),
]

for judul_pasca, deskripsi_pasca in langkah_setelah_banjir:
    st.markdown(f"""
    <div style="background:#ffffff; border-radius:12px; padding:0.5rem 0.8rem;
         border-left:5px solid #2e7d32; border-top:1.5px solid #c8e6c9;
         border-right:1.5px solid #c8e6c9; border-bottom:1.5px solid #c8e6c9;
         margin-bottom:0.7rem;">
        <div style="font-size:1rem; font-weight:800; color:#1b5e20; margin-bottom:0.3rem;">
            {judul_pasca}
        </div>
        <div style="font-size:0.97rem; color:#37474f; line-height:1.5;">
            {deskripsi_pasca}
        </div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ── Pengingat nomor darurat ─────────────────────────────────────────────────
st.markdown("""
<div style="background:#ffebee; border:2px solid #ef9a9a; border-radius:14px;
     padding:0.6rem 1rem; text-align:center; margin-top:0.5rem;">
    <div style="font-size:1rem; font-weight:800; color:#b71c1c;
                text-transform:uppercase; letter-spacing:0.08em; margin-bottom:0.4rem;">
        Nomor Darurat: Hubungi Jika Membutuhkan Bantuan
    </div>
    <div style="font-size:3.5rem !important; font-weight:900; color:#c62828;
                letter-spacing:0.15em;">
        112
    </div>
    <div style="font-size:0.95rem; color:#b71c1c; font-weight:700;">
        Gratis tanpa pulsa &nbsp;|&nbsp; 24 jam
    </div>
</div>
""", unsafe_allow_html=True)

footer()
