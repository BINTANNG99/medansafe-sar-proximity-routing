# DESIGN SPEC — MedanSafe
## Panduan Lengkap Desain dan Pengembangan Website

---

## Identitas Proyek

- Nama website: MedanSafe
- Tagline: Sistem Navigasi Evakuasi Banjir Kota Medan
- Pembuat: Bintang Hutagalung (bukan MINDBYTE)
- Tahun: 2026
- Kontak pembuat:
  - Email: <EMAIL>
  - WhatsApp: 081299902313
  - GitHub: BINTANNG99

---

## Tujuan Website

Website ini membantu warga Kota Medan — terutama lansia dan masyarakat umum yang tidak melek teknologi — untuk menemukan rute evakuasi tercepat dan tempat pengungsian terdekat saat banjir terjadi.

---

## Target Pengguna

- Warga Kota Medan semua usia, termasuk lansia dan orang tua
- Pengguna yang tidak terbiasa dengan teknologi (gaptek)
- Orang yang sedang panik dalam kondisi darurat banjir
- Desain harus bisa dimengerti tanpa penjelasan tambahan

---

## Prinsip Desain

### Warna

Gunakan palet warna rumah sakit — tenang, bersih, dan menenangkan:

- Warna utama: Biru muda (#0288d1, #039be5, #29b6f6)
- Warna sekunder: Putih (#ffffff), Abu muda (#f5f9ff), Biru sangat muda (#e3f2fd)
- Warna aksen: Biru tua (#01579b) untuk header dan elemen penting
- Background utama: Putih (#ffffff) atau biru sangat muda (#f0f8ff)
- Sidebar: Biru tua (#01579b) dengan teks putih

Warna peringatan dan darurat (HANYA untuk informasi bahaya, alert, zona rawan):
- Merah (#c62828, #e53935) untuk peringatan bahaya tinggi
- Oranye (#e65100, #ef6c00) untuk peringatan sedang
- Hitam (#1a1a1a) untuk teks peringatan penting
- JANGAN gunakan warna-warna ini untuk elemen dekoratif atau UI biasa

### Tipografi

- Font utama: Nunito (Google Fonts) — ramah, bulat, mudah dibaca
- Ukuran teks minimal 1rem (16px) untuk body text
- Ukuran teks input minimal 1.2rem agar mudah dibaca lansia
- Ukuran tombol minimal 1.2rem, font weight 800
- Heading halaman: 2rem ke atas, font weight 900

### Tombol

- Tombol utama (CTA): Biru tua (#01579b), teks putih, besar, rounded
- Tombol darurat/cari: Merah (#c62828) HANYA jika konteksnya darurat
- Tombol navigasi ke Google Maps: Biru (#0288d1)
- Tombol download: Hijau (#2e7d32)
- Semua tombol harus besar, padding minimal 1rem, border-radius minimal 12px
- Teks tombol huruf besar semua (uppercase) dan tebal

### Ikonografi

- JANGAN gunakan emoji sebagai dekorasi utama
- Gunakan teks deskriptif yang jelas sebagai pengganti emoji
- Jika perlu ikon, gunakan karakter Unicode sederhana atau teks dalam kotak berwarna
- Contoh yang dilarang: menggunakan "🚒" sebagai pengganti teks "Pemadam Kebakaran"
- Contoh yang diizinkan: label kotak berwarna "[DARURAT]" atau "[PEMADAM]"

### Layout

- Header tetap di atas setiap halaman: logo/nama website + tagline
- Footer tetap di bawah setiap halaman: nama pembuat, tahun, kontak
- Sidebar navigasi: daftar semua halaman dengan nama yang jelas
- Konten utama: lebar penuh, padding cukup, tidak sempit
- Kartu/card: background putih, border tipis biru muda, border-radius 14px, shadow ringan
- Jarak antar elemen cukup lega — jangan terlalu padat

### Bahasa

- Gunakan Bahasa Indonesia yang sederhana dan mudah dipahami
- Hindari istilah teknis: jangan tulis "algoritma", "SAR", "node", "ML", "AI"
- Gunakan kalimat pendek dan langsung
- Selalu sertakan contoh konkret untuk setiap instruksi
- Nada bahasa: hangat, ramah, tidak menggurui

---

## Struktur Halaman

### Beranda.py — Halaman Sambutan

Konten:
- Header besar dengan nama website dan tagline
- Penjelasan singkat apa fungsi website ini (2-3 kalimat, bahasa sederhana)
- Statistik ringkas: jumlah posko tersedia, area yang dicakup
- Tombol besar "Mulai Cari Tempat Evakuasi" yang mengarah ke halaman Cari Evakuasi
- Informasi singkat 3 langkah cara pakai (visual, mudah dipahami)
- Nomor darurat utama yang ditampilkan besar: 112

### pages/1_Cari_Evakuasi.py — Halaman Utama Pencarian

Konten:
- Instruksi singkat di atas kolom input
- Kolom input teks besar untuk alamat/nama jalan
- Tombol cari yang besar dan mencolok
- Setelah klik cari:
  - Tampilkan status risiko lokasi user (aman/sedang/rawan) dengan warna sesuai
  - Daftar 5 tempat evakuasi terdekat, urut dari terdekat
  - Setiap posko: nama, jarak, estimasi waktu, tombol Google Maps, tombol download peta
  - Peta interaktif rute terbaik di bawah daftar
- Jika alamat tidak ditemukan: pesan error yang jelas dengan saran perbaikan

### pages/2_Peta_Risiko.py — Peta Zona Rawan Banjir

Konten:
- Penjelasan singkat apa yang ditampilkan peta ini
- Peta interaktif seluruh Medan dengan warna risiko
- Legenda yang jelas dan besar
- Statistik: berapa persen wilayah Medan yang rawan

### pages/3_Zona_Rawan.py — Zona Rawan per Kecamatan

Konten:
- Tabel kecamatan di Medan urut dari paling rawan ke paling aman
- Kolom: nama kecamatan, tingkat risiko, penyebab utama banjir, sungai yang mempengaruhi
- Penjelasan singkat mengapa tiap zona rawan
- Catatan: data berdasarkan kejadian banjir 2021-2025

### pages/4_Persiapan_Banjir.py — Persiapan Sebelum Banjir

Konten:
- Checklist barang yang harus disiapkan sebelum banjir
- Dokumen penting yang harus diamankan
- Tips keselamatan keluarga
- Apa yang harus dilakukan saat air mulai naik
- Apa yang harus dilakukan setelah banjir surut

### pages/5_Cara_Pakai.py — Panduan Penggunaan

Konten:
- Cara mencari tempat evakuasi (langkah demi langkah dengan penjelasan detail)
- Cara membaca hasil pencarian
- Cara menggunakan Google Maps dari website ini
- Cara download dan menggunakan peta offline
- Cara membaca warna dan simbol di peta

### pages/6_FAQ.py — Pertanyaan yang Sering Ditanya

Konten:
- Apakah website ini gratis? Ya, sepenuhnya gratis
- Apakah datanya akurat? Penjelasan sumber data
- Bagaimana jika alamat saya tidak ditemukan? Tips solusi
- Apakah bisa dipakai tanpa internet? Penjelasan fitur offline
- Apakah website ini resmi pemerintah? Penjelasan status website
- Mengapa ada jalan yang diblokir di peta? Penjelasan zona banjir
- Siapa yang bisa dihubungi jika ada masalah?

### pages/7_Hubungi_Bantuan.py — Nomor Darurat

Konten:
- Nomor 112 ditampilkan sangat besar sebagai nomor utama
- Daftar nomor darurat resmi: BPBD Medan, Basarnas, Ambulans, Polisi, Damkar, RSUP Adam Malik, BPBD Sumut, BNPB
- Tips cara menghubungi bantuan yang efektif
- Catatan: semua nomor adalah nomor resmi pemerintah

### pages/8_Tentang.py — Tentang Website

Konten:
- Siapa pembuat: Bintang Hutagalung, 2026
- Tujuan pembuatan website
- Sumber data yang digunakan (bahasa awam, bukan teknis)
- Kontak pembuat
- Disclaimer dan batasan website

---

## Komponen Global (Ada di Semua Halaman)

### Header

```
[Logo/Nama: MedanSafe]  [Tagline: Sistem Evakuasi Banjir Kota Medan]
```

- Background biru tua (#01579b)
- Teks putih
- Tinggi cukup, tidak terlalu tipis
- Implementasi via st.markdown di awal setiap halaman
  atau via fungsi helper di utils/components.py

### Footer

```
MedanSafe — Dibuat oleh Bintang Hutagalung | Medan, 2026
Untuk keperluan darurat hubungi 112
```

- Background abu muda
- Teks abu tua
- Link ke halaman Hubungi Bantuan
- Implementasi via fungsi helper di utils/components.py

---

## File Struktur Proyek

```
medansafe/
├── Beranda.py                  <- entry point, halaman sambutan
├── pages/
│   ├── 1_Cari_Evakuasi.py
│   ├── 2_Peta_Risiko.py
│   ├── 3_Zona_Rawan.py
│   ├── 4_Persiapan_Banjir.py
│   ├── 5_Cara_Pakai.py
│   ├── 6_FAQ.py
│   ├── 7_Hubungi_Bantuan.py
│   └── 8_Tentang.py
├── utils/
│   ├── components.py           <- fungsi header() dan footer() global
│   ├── routing.py              <- fungsi A*, BFS, haversine
│   ├── geocoding.py            <- fungsi Nominatim
│   └── map_builder.py          <- fungsi build peta Folium
├── data/
│   ├── medan_graph.graphml
│   ├── flood_susceptibility_rf.pkl
│   ├── node_risk.pkl
│   ├── evacuation_posts.json
│   ├── sar_flood_coords.json
│   ├── dem_coords.json
│   └── gpm_coords.json
├── .streamlit/
│   └── config.toml             <- tema warna global
├── DESIGN_SPEC.md              <- file ini
├── requirements.txt
└── README.md
```

---

## Panduan untuk Claude Code

Saat menulis atau merevisi kode untuk proyek ini, selalu ikuti aturan berikut:

1. Setiap halaman WAJIB memanggil fungsi header() dan footer() dari utils/components.py
2. Warna yang digunakan harus sesuai palet di atas — biru muda untuk UI, merah hanya untuk peringatan
3. Tidak ada emoji sebagai elemen dekoratif — gunakan teks deskriptif
4. Ukuran font minimum 1rem untuk body, 1.2rem untuk input, 2rem untuk heading
5. Semua tombol harus besar, rounded, dan memiliki label yang jelas
6. Bahasa Indonesia sederhana — tidak ada istilah teknis ML/AI
7. Pembuat adalah Bintang Hutagalung, tahun 2026, bukan MINDBYTE
8. Setiap halaman harus memiliki st.set_page_config() di baris pertama
9. Cache semua data berat dengan @st.cache_resource
10. Selalu sertakan pesan error yang ramah dan saran solusi jika terjadi kesalahan

---

## Prompt untuk Claude Code Terminal

Gunakan prompt berikut saat membuka sesi Claude Code baru:

```
Saya sedang mengembangkan website Streamlit bernama MedanSafe — sistem navigasi evakuasi banjir untuk Kota Medan, Indonesia. 

Sebelum mengerjakan apapun, baca file DESIGN_SPEC.md di root folder ini sebagai panduan desain dan pengembangan yang harus diikuti sepenuhnya.

Tugas saya sekarang adalah: [ISI TUGAS DI SINI]
```

Ganti [ISI TUGAS DI SINI] dengan tugas spesifik, contoh:
- "Buat semua halaman sesuai struktur di DESIGN_SPEC.md"
- "Revisi app.py agar UI-nya sesuai panduan di DESIGN_SPEC.md"
- "Tambahkan header dan footer global ke semua halaman"
