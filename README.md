# Analisis Fluktuasi dan Dinamika Harga Pangan Strategis di Indonesia

**Capstone Project – Celerates Acceleration Mastery Program (CAMP) Batch 5**  
**Track:** Data Analyst & Business Intelligence (DABI)

## 1. Project Overview

Proyek ini menganalisis fluktuasi dan dinamika harga pangan strategis di Indonesia dengan memanfaatkan data harga pangan dari Pusat Informasi Harga Pangan Strategis (PIHPS) Bank Indonesia serta indikator kemiskinan dari Badan Pusat Statistik (BPS).

Pengolahan data dilakukan melalui proses Extract, Transform, Load (ETL), penyimpanan dalam basis data terstruktur, pembentukan data mart, analisis deskriptif, dan visualisasi interaktif menggunakan Tableau Public.

## 2. Project Objectives

- Mengintegrasikan data harga pangan dan indikator kemiskinan dari sumber data yang berbeda.
- Melakukan pembersihan, standardisasi, dan transformasi data agar siap dianalisis.
- Membangun data warehouse dan data mart untuk mendukung analisis.
- Mengidentifikasi pola perubahan harga, volatilitas, dan anomali harga pangan.
- Menyajikan hasil analisis melalui dashboard interaktif.

## 3. Dataset

### 3.1 PIHPS Bank Indonesia

Data PIHPS terdiri atas 40 file Excel yang mencakup 10 komoditas, 34 provinsi, dan empat jenis pasar: Pasar Modern, Pasar Tradisional, Pedagang Besar, dan Produsen. Periode data yang digunakan adalah Januari 2024 sampai April 2026.

Hasil pengolahan menghasilkan 36.204 baris data harga pangan bulanan, dengan 28 periode pengamatan. Terdapat 486 nilai harga yang kosong (sekitar 1,3%) dan tidak ditemukan duplikasi berdasarkan kombinasi kunci data yang diperiksa.

### 3.2 BPS

Data BPS terdiri atas enam file CSV dengan indikator Garis Kemiskinan (GK) dan Persentase Penduduk Miskin (P0). Data mencakup 34 provinsi dan periode Semester I 2024 sampai Semester I 2026. Setelah proses ETL, tabel fakta kemiskinan berisi 505 baris.

## 4. Data Preprocessing

Tahapan preprocessing meliputi:

1. Pemeriksaan struktur dan konsistensi data dari setiap file sumber.
2. Penyeragaman nama kolom, format tanggal, nama wilayah, dan kategori komoditas.
3. Penanganan nilai kosong dan pemeriksaan data duplikat.
4. Transformasi data harga dari format lebar (*wide*) menjadi format panjang (*long*).
5. Validasi hasil transformasi sebelum data dimuat ke basis data.

Salah satu keluaran pengolahan data PIHPS adalah `harga_pangan_long.csv`.

## 5. ETL and Data Warehouse

Proses ETL menggunakan Python (Pandas) dan Pentaho Data Integration, sedangkan PostgreSQL digunakan sebagai basis data.

Basis data `pangan_dw` menggunakan tiga skema:

- `stg`: penyimpanan data hasil ekstraksi dan staging.
- `dwh`: penyimpanan tabel dimensi dan fakta.
- `mart`: penyimpanan data mart yang telah disiapkan untuk analisis.

Proses Pentaho disusun dalam transformasi berikut:

- `T1_dim_wilayah_komoditas.ktr`
- `T2_fact_harga.ktr`
- `T3_fact_kemiskinan.ktr`
- `T4_build_mart.ktr`
- `T5_export_tableau.ktr`
- Job utama: `J_load_dwh.kjb`

Data warehouse memuat tabel fakta harga (`fact_harga`) dan fakta kemiskinan (`fact_kemiskinan`), serta tabel dimensi pendukung.

### 5.1 Data Mart

Enam data mart yang dibangun adalah:

| Data mart | Kegunaan |
|---|---|
| `mart_harga` | Data harga pangan untuk analisis umum |
| `mart_tren` | Analisis tren harga dan moving average |
| `mart_volatilitas` | Pengukuran volatilitas harga |
| `mart_anomali` | Identifikasi titik harga yang terindikasi anomali |
| `mart_beban_harga` | Perbandingan harga komoditas dengan Garis Kemiskinan |
| `mart_selisih_rantai` | Analisis selisih harga pada tingkat pasar yang dibandingkan |

## 6. Analysis Methods

Analisis yang digunakan bersifat deskriptif dan meliputi:

- **Moving Average 3 Bulan:** mengamati kecenderungan tren harga dengan merata-ratakan tiga periode bulanan.
- **Coefficient of Variation (CV):** mengukur volatilitas relatif harga.
- **Z-score:** mengidentifikasi pengamatan harga yang menyimpang dari pola rata-rata berdasarkan ukuran simpangan baku.
- **Analisis disparitas wilayah:** membandingkan harga atau selisih harga antardaerah.
- **Rasio harga terhadap Garis Kemiskinan:** memberikan gambaran perbandingan nilai harga komoditas dengan GK, bukan ukuran langsung pengeluaran rumah tangga.
- **Analisis selisih harga ant tingkat pasar:** membandingkan harga pada pasar yang tersedia dalam data; selisih ini bukan laba bersih atau margin keuntungan aktual.

## 7. Key Findings

Beberapa hasil analisis deskriptif yang diperoleh:

- Komoditas dengan volatilitas tertinggi adalah Cabai Rawit (24,37%), Cabai Merah (23,46%), dan Bawang Merah (15,32%).
- Komoditas dengan volatilitas terendah adalah Daging Sapi (1,65%), Minyak Goreng (1,94%), dan Beras (2,08%).
- Terdapat 1.370 titik pengamatan yang teridentifikasi sebagai anomali berdasarkan kriteria analisis yang digunakan.
- Rata-rata rasio harga terhadap Garis Kemiskinan yang ditampilkan dalam analisis adalah 6,79%, sedangkan rata-rata Persentase Penduduk Miskin (P0) adalah 8,96%.
- Rata-rata selisih harga pada analisis rantai pasar adalah 35,83% untuk 32 provinsi yang memiliki data pembanding yang sesuai.

Temuan tersebut merupakan hasil analisis deskriptif atas data dan periode yang digunakan. Temuan tidak menunjukkan hubungan sebab-akibat dan tidak dapat langsung ditafsirkan sebagai ukuran keuntungan pelaku distribusi maupun pengeluaran rumah tangga.

## 8. Dashboard and Visualization

Dashboard dibuat menggunakan Tableau Public dengan font Tableau Medium dan palet warna teal, biru kehijauan, krem, oranye, serta putih.


## 8. Dashboard and Visualization

Dashboard dikembangkan menggunakan Tableau Public dengan font Tableau Medium dan kombinasi warna teal, biru kehijauan, krem, oranye, serta putih.

### 8.1 Dashboard Design

Rancangan awal dashboard digunakan sebagai acuan dalam menentukan tata letak, pemilihan indikator, dan komponen visual sebelum proses implementasi.

**Dashboard 1 – Monitor Volatilitas Harga dan Lonjakan Musiman Pangan**

![Rancangan Dashboard 1](dashboard/screenshots/Mockup Dashboard 1.webp)

**Dashboard 2 – Evaluasi Pemerataan Kesejahteraan: Beban Garis Kemiskinan dan Margin Distribusi**

![Rancangan Dashboard 2](dashboard/screenshots/dashboard_2_design.webp)

### 8.2 Dashboard Implementation

**Dashboard 1 – Monitor Volatilitas Harga dan Lonjakan Musiman Pangan (2024–2026)**

![Hasil Dashboard 1](dashboard/screenshots/dashboard_1.webp)

Dashboard pertama menampilkan rata-rata harga nasional, indeks volatilitas, dampak lonjakan harga pada HBKN, frekuensi anomali harga, persebaran rata-rata harga pangan, komoditas dengan volatilitas tertinggi, serta tren harga bulanan dibandingkan Moving Average 3 Bulan.

**Dashboard 2 – Evaluasi Pemerataan Kesejahteraan: Beban Garis Kemiskinan dan Margin Distribusi**

![Hasil Dashboard 2](dashboard/screenshots/dashboard_2.webp)

Dashboard kedua menyajikan indikator beban harga terhadap Garis Kemiskinan, tingkat kemiskinan regional (P0), margin rantai pasok, disparitas margin rantai pasok, kuadran kerentanan kemiskinan terhadap beban harga, serta matriks beban harga berdasarkan provinsi dan periode semester.


### 8.2 Dashboard Implementation

**Dashboard 1 – Monitor Volatilitas Harga dan Lonjakan Musiman Pangan (2024–2026)**

![Hasil Dashboard 1](dashboard/screenshots/dashboard_1.webp)

Dashboard pertama menampilkan rata-rata harga nasional, indeks volatilitas, dampak lonjakan harga pada HBKN, frekuensi anomali harga, persebaran rata-rata harga pangan, komoditas dengan volatilitas tertinggi, serta tren harga bulanan dibandingkan Moving Average 3 Bulan.

**Dashboard 2 – Evaluasi Pemerataan Kesejahteraan: Beban Garis Kemiskinan dan Margin Distribusi**

![Hasil Dashboard 2](dashboard/screenshots/dashboard_2.webp)

Dashboard kedua menyajikan indikator beban harga terhadap Garis Kemiskinan, tingkat kemiskinan regional (P0), margin rantai pasok, disparitas margin rantai pasok, kuadran kerentanan kemiskinan terhadap beban harga, serta matriks beban harga berdasarkan provinsi dan periode semester.

## 9. Tools and Technologies

| Kategori | Tools |
|---|---|
| Data processing | Python, Pandas, NumPy |
| ETL | Pentaho Data Integration |
| Database | PostgreSQL |
| Database client | DBeaver |
| Data visualization | Tableau Public |
| Supporting tools | Microsoft Excel |

## 10. Project Structure

```text
.
├── README.md
└── dashboard/
    └── screenshots/
        ├── dashboard_1_design.webp
        ├── dashboard_2_design.webp
        ├── dashboard_1.webp
        └── dashboard_2.webp
```

Tambahkan folder dan berkas lain seperti `scripts/`, `notebooks/`, `database/`, `pentaho/`, dan `data/` apabila berkas proyek terkait memang disertakan dalam repository.

## 11. Project Team

Capstone Project ini merupakan bagian dari Celerates Acceleration Mastery Program (CAMP) Batch 5 pada track Data Analyst & Business Intelligence.

Tambahkan nama anggota tim dan pembagian kontribusi sesuai susunan tim proyek.

## 12. Disclaimer

Analisis dalam proyek ini bersifat deskriptif dan bergantung pada cakupan, kualitas, serta ketersediaan data yang digunakan. Rasio harga terhadap Garis Kemiskinan bukan ukuran langsung pengeluaran rumah tangga. Selisih harga antartingkat pasar bukan laba bersih atau margin keuntungan aktual. Hasil analisis juga tidak dimaksudkan untuk menyimpulkan hubungan sebab-akibat.
