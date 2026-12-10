import streamlit as st

st.set_page_config(
    page_title="FAQ: MedanSafe",
    page_icon="MS",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.components import header, footer

header()

st.markdown('<div class="section-title">Pertanyaan yang Sering Ditanyakan</div>',
            unsafe_allow_html=True)

st.markdown("""
<div style="background:#ffffff; border-radius:14px; padding:0.6rem 1rem;
     border:1.5px solid #cce5f6; margin-bottom:0.8rem; box-shadow:0 2px 8px rgba(1,87,155,0.06);">
    <p style="font-size:1rem; color:#37474f; line-height:1.5; margin:0; text-align:justify;">
        Berikut adalah pertanyaan-pertanyaan yang paling sering ditanyakan tentang MedanSafe.
        Jika pertanyaan Anda tidak ada di sini, silakan hubungi kami melalui kontak
        di halaman Tentang.
    </p>
</div>
""", unsafe_allow_html=True)

faq_list = [
    {
        "pertanyaan": "Apakah MedanSafe gratis untuk digunakan?",
        "jawaban": (
            "Ya, MedanSafe sepenuhnya gratis. Tidak ada biaya pendaftaran, "
            "tidak ada langganan berbayar, dan tidak ada iklan. Website ini dibuat "
            "sebagai layanan untuk warga Kota Medan dalam menghadapi bencana banjir. "
            "Anda bisa menggunakannya kapan saja, sebanyak yang Anda butuhkan, tanpa biaya apapun."
        ),
        "kategori": "umum",
    },
    {
        "pertanyaan": "Apakah data lokasi banjir dan tempat evakuasi di MedanSafe akurat?",
        "jawaban": (
            "Data yang kami gunakan bersumber dari rekaman satelit banjir Kota Medan tahun 2021 "
            "hingga 2025, data ketinggian tanah dari badan antariksa, dan daftar tempat "
            "evakuasi dari peta jalan resmi OpenStreetMap. Data ini seakurat yang bisa kami "
            "kumpulkan, namun kondisi banjir di lapangan bisa berubah dengan sangat cepat. "
            "Selalu percayakan keselamatan Anda pada instruksi petugas BPBD dan Tim SAR "
            "yang ada di lapangan."
        ),
        "kategori": "data",
    },
    {
        "pertanyaan": "Bagaimana jika alamat saya tidak ditemukan oleh sistem?",
        "jawaban": (
            "Coba tips berikut jika alamat Anda tidak ditemukan:<br>"
            "&nbsp;&nbsp;1. Gunakan nama jalan saja, tanpa nomor rumah. Contoh: <b>Jalan Gagak Hitam</b><br>"
            "&nbsp;&nbsp;2. Tambahkan kata Medan di akhir. Contoh: <b>Jalan Gatot Subroto Medan</b><br>"
            "&nbsp;&nbsp;3. Coba nama kecamatan atau kelurahan. Contoh: <b>Medan Sunggal</b><br>"
            "&nbsp;&nbsp;4. Hindari singkatan, tulis nama jalan secara lengkap<br>"
            "&nbsp;&nbsp;5. Periksa ejaan nama jalan<br><br>"
            "Jika masih tidak ditemukan, Anda tetap bisa menghubungi 112 untuk mendapat "
            "bantuan evakuasi dari petugas."
        ),
        "kategori": "teknis",
    },
    {
        "pertanyaan": "Apakah MedanSafe bisa dipakai tanpa koneksi internet?",
        "jawaban": (
            "Website MedanSafe membutuhkan internet untuk membuka dan mencari rute evakuasi. "
            "Namun, Anda bisa menyiapkan peta offline sebelum banjir datang:<br><br>"
            "Caranya: Cari rute evakuasi dari alamat rumah Anda, lalu klik tombol "
            "<b>Download Peta Offline</b>. File peta akan tersimpan di HP Anda dan "
            "bisa dibuka kapan saja menggunakan browser (Chrome atau Firefox) "
            "meski tanpa internet.<br><br>"
            "Kami sangat menyarankan Anda melakukan ini <b>sekarang</b>, sebelum banjir terjadi."
        ),
        "kategori": "teknis",
    },
    {
        "pertanyaan": "Apakah MedanSafe adalah website resmi pemerintah?",
        "jawaban": (
            "Tidak. MedanSafe adalah website yang dibuat oleh Bintang Hutagalung sebagai "
            "proyek penelitian independen untuk membantu warga Kota Medan. Website ini "
            "tidak berafiliasi dengan pemerintah Kota Medan, BPBD, atau instansi pemerintah "
            "manapun.<br><br>"
            "Untuk informasi dan instruksi resmi bencana banjir, selalu ikuti pengumuman "
            "dari BPBD Kota Medan dan pemerintah setempat. MedanSafe adalah alat bantu "
            "tambahan, bukan pengganti informasi resmi pemerintah."
        ),
        "kategori": "umum",
    },
    {
        "pertanyaan": "Mengapa ada jalan yang tidak bisa dilalui di peta?",
        "jawaban": (
            "Sistem kami secara otomatis menghindari jalan-jalan yang berada di zona "
            "banjir berdasarkan data historis. Artinya, jalan yang sering tergenang "
            "akan dilewati dan sistem akan mencari jalur alternatif yang lebih aman.<br><br>"
            "Ini memastikan rute yang ditampilkan seaman mungkin untuk dilalui saat "
            "banjir terjadi. Meski begitu, kondisi aktual di lapangan bisa berbeda, "
            "selalu periksa kondisi jalan secara langsung sebelum melaluinya."
        ),
        "kategori": "teknis",
    },
    {
        "pertanyaan": "Berapa lama waktu yang dibutuhkan untuk menghitung rute?",
        "jawaban": (
            "Proses pencarian rute biasanya selesai dalam waktu 5 hingga 15 detik, "
            "tergantung kecepatan internet Anda dan seberapa jauh lokasi Anda dari "
            "tempat evakuasi. Jika proses berlangsung lebih dari 30 detik, coba "
            "muat ulang halaman dan coba lagi."
        ),
        "kategori": "teknis",
    },
    {
        "pertanyaan": "Apakah tempat evakuasi yang ditampilkan selalu buka saat banjir?",
        "jawaban": (
            "Tempat evakuasi yang ditampilkan mencakup rumah sakit, klinik, sekolah, "
            "dan kantor kecamatan yang terdaftar di peta jalan resmi. Dalam kondisi "
            "bencana, sebagian besar tempat ini digunakan sebagai posko pengungsian.<br><br>"
            "Namun kami tidak bisa menjamin semua tempat selalu tersedia. Selalu "
            "konfirmasi dengan menghubungi BPBD Medan di <b>(061) 7882200</b> atau "
            "nomor darurat <b>112</b> untuk informasi posko yang aktif saat bencana berlangsung."
        ),
        "kategori": "data",
    },
    {
        "pertanyaan": "Siapa yang bisa dihubungi jika ada masalah atau pertanyaan tentang MedanSafe?",
        "jawaban": (
            "Anda bisa menghubungi pembuat MedanSafe melalui:<br>"
            "&nbsp;&nbsp;- Email: <b><EMAIL></b><br>"
            "&nbsp;&nbsp;- WhatsApp: <b>081299902313</b><br>"
            "Untuk pertanyaan tentang penanganan bencana banjir, silakan hubungi "
            "BPBD Kota Medan di <b>(061) 7882200</b> atau nomor darurat <b>112</b>."
        ),
        "kategori": "kontak",
    },
    {
        "pertanyaan": "Mengapa hasil pencarian berbeda setiap kali saya mencoba?",
        "jawaban": (
            "Hasil pencarian tidak berubah untuk alamat yang sama, selama data yang "
            "digunakan tidak diperbarui. Jika Anda mendapat hasil berbeda, kemungkinan "
            "ada perbedaan kecil dalam cara penulisan alamat yang menyebabkan sistem "
            "menemukan titik yang sedikit berbeda di peta. "
            "Coba tulis alamat dengan cara yang sama setiap kali untuk hasil yang konsisten."
        ),
        "kategori": "teknis",
    },
]

# Tampilkan semua FAQ menggunakan expander
for i, faq in enumerate(faq_list):
    with st.expander(f"  {faq['pertanyaan']}", expanded=False):
        st.markdown(f"""
        <div style="font-size:1rem; color:#37474f; line-height:1.5;
                    padding:0.5rem 0; text-align:justify;">
            {faq['jawaban']}
        </div>
        """, unsafe_allow_html=True)

st.divider()

# Pertanyaan tidak terjawab
st.markdown("""
<div style="background:#e3f2fd; border-radius:14px; padding:0.7rem 1rem;
     border:1.5px solid #90caf9;">
    <div style="font-size:1.1rem; font-weight:800; color:#01579b; margin-bottom:0.5rem; text-align:justify;">
        Pertanyaan Anda Tidak Ada di Sini?
    </div>
    <p style="font-size:1rem; color:#37474f; line-height:1.5; margin:0; text-align:justify;">
        Silakan hubungi kami langsung melalui email di
        <b><EMAIL></b>
        atau WhatsApp <b>081299902313</b>.
        Kami akan berusaha menjawab dalam 1–2 hari kerja.
    </p>
</div>
""", unsafe_allow_html=True)

footer()
