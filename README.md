# MedanSafe: Sistem Navigasi Evakuasi Banjir Kota Medan

Website berbasis Streamlit yang membantu warga Kota Medan menemukan rute evakuasi teraman dan tempat pengungsian terdekat saat banjir terjadi. Sistem menggabungkan data citra satelit banjir, ketinggian tanah, curah hujan, dan jaringan jalan untuk menghitung rute yang menghindari jalan-jalan yang berpotensi tergenang.

Dibuat oleh Bintang Hutagalung.

---

## Fitur Utama

- Pencarian rute evakuasi dari lokasi pengguna ke tempat pengungsian terdekat
- Visualisasi peta zona rawan banjir seluruh Kota Medan
- Informasi tingkat risiko banjir per kecamatan
- Download peta rute evakuasi untuk digunakan tanpa koneksi internet
- Integrasi langsung dengan Google Maps untuk navigasi turn-by-turn
- Panduan persiapan sebelum, saat, dan setelah banjir
- Daftar nomor darurat resmi Kota Medan

---

## Teknologi yang Digunakan

- Python 3.12
- Streamlit: framework antarmuka web
- OSMnx: pengambilan dan pemrosesan jaringan jalan dari OpenStreetMap
- NetworkX: struktur graf dan algoritma A*
- scikit-learn: model Random Forest untuk prediksi risiko banjir
- Folium + streamlit-folium: peta interaktif
- geopy (Nominatim): geocoding nama jalan ke koordinat
- scipy: KD-Tree untuk pencarian titik terdekat

---

## Cara Kerja Sistem

### 1. Prediksi Risiko Banjir

Setiap titik persimpangan jalan di Kota Medan diberi skor risiko banjir antara 0 hingga 1 menggunakan model Random Forest yang dilatih dari tiga sumber data:

- Data banjir historis dari citra satelit Sentinel SAR (5 kejadian banjir besar, 2021-2025)
- Data ketinggian tanah dari SRTM resolusi 30 meter
- Data curah hujan bulanan dari GPM IMERG

### 2. Pencarian Rute Evakuasi

Sistem menggunakan algoritma A* dengan bobot jarak yang dimodifikasi berdasarkan skor risiko setiap segmen jalan. Jalan dengan risiko tinggi diberi penalti sehingga rute yang dihasilkan secara otomatis menghindari area yang berpotensi tergenang.

Proses pencarian rute:

1. Geocoding: nama jalan dikonversi ke koordinat menggunakan Nominatim
2. Identifikasi tepi graf yang tergenang berdasarkan data SAR historis
3. BFS (Breadth-First Search) untuk menemukan titik aman terdekat dari lokasi pengguna jika posisi awal berada di area banjir
4. A* weighted untuk menghitung rute optimal ke setiap tempat evakuasi kandidat
5. Penampilan 5 rute terbaik diurutkan dari jarak terpendek

---

## Sumber Data

| Data | Sumber | Keterangan |
|---|---|---|
| Banjir historis | Sentinel SAR | 5 kejadian banjir, 2021-2025 |
| Ketinggian tanah | SRTM 30m | Resolusi 30 meter per piksel |
| Curah hujan | GPM IMERG | Data bulanan |
| Jaringan jalan | OpenStreetMap via OSMnx | 42.678 persimpangan, 99.736 ruas jalan |
| Tempat evakuasi | OpenStreetMap | 513+ lokasi: RS, klinik, sekolah, kantor kecamatan |

---

## Statistik Sistem

- 42.678 titik persimpangan jalan terpetakan
- 99.736 ruas jalan di seluruh Kota Medan
- 513+ tempat evakuasi tersedia
- 458 titik banjir historis terdata
- Rentang data banjir: 2021 hingga 2025

---

## Struktur Proyek

```
medansafe/
├── Beranda.py                      # Halaman sambutan dan navigasi utama
├── pages/
│   ├── 1_Cari_Evakuasi.py          # Pencarian rute evakuasi
│   ├── 2_Peta_Risiko.py            # Peta zona rawan banjir interaktif
│   ├── 3_Zona_Rawan.py             # Tingkat risiko per kecamatan
│   ├── 4_Persiapan_Banjir.py       # Panduan dan checklist persiapan
│   ├── 5_Cara_Pakai.py             # Panduan penggunaan website
│   ├── 6_FAQ.py                    # Pertanyaan yang sering ditanyakan
│   ├── 7_Hubungi_Bantuan.py        # Nomor darurat resmi
│   └── 8_Tentang.py                # Informasi proyek dan pembuat
├── utils/
│   ├── components.py               # Header dan footer global
│   ├── routing.py                  # Algoritma A*, BFS, haversine
│   ├── geocoding.py                # Geocoding via Nominatim
│   └── map_builder.py              # Pembangunan peta Folium
├── data/
│   ├── medan_graph.graphml         # Graf jaringan jalan Kota Medan
│   ├── flood_susceptibility_rf.pkl # Model Random Forest terlatih
│   ├── node_risk.pkl               # Skor risiko per titik jalan
│   ├── evacuation_posts.json       # Daftar tempat evakuasi
│   ├── sar_flood_coords.json       # Koordinat banjir historis SAR
│   ├── dem_coords.json             # Data ketinggian tanah
│   └── gpm_coords.json             # Data curah hujan
├── .streamlit/
│   └── config.toml                 # Konfigurasi tema Streamlit
└── requirements.txt
```

---

## Instalasi dan Menjalankan Secara Lokal

### Prasyarat

- Python 3.10 atau lebih baru
- pip

### Langkah Instalasi

```bash
# Clone repositori
git clone https://github.com/BINTANNG99/medansafe.git
cd medansafe

# Buat virtual environment
python -m venv .venv

# Aktifkan virtual environment
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Install dependensi
pip install -r requirements.txt

# Jalankan aplikasi
streamlit run Beranda.py
```

Buka browser ke http://localhost:8501.

---

## Notebook Riset

File `MedanSafe_Routing_Evakuasi_Banjir_AStar_SentinelSAR_DEM_GPM_RandomForest_Geocoding_OSMnx.ipynb` berisi seluruh proses riset, mulai dari pengambilan data satelit, pelatihan model Random Forest, pembangunan graf jaringan jalan, hingga validasi algoritma routing.

---

## Kontak

- Email: <EMAIL>
- WhatsApp: 081299902313
- GitHub: BINTANNG99

---

## Disclaimer

MedanSafe adalah proyek penelitian independen dan bukan website resmi pemerintah. Rute evakuasi yang ditampilkan berdasarkan data historis dan mungkin berbeda dari kondisi aktual saat banjir terjadi. Selalu ikuti instruksi dari petugas BPBD dan Tim SAR yang ada di lapangan.

Untuk keadaan darurat, hubungi 112.
