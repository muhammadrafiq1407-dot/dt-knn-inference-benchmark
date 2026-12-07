# Evaluasi Konsistensi dan Kecepatan Inferensi Model Machine Learning Sederhana: Decision Tree vs. K-Nearest Neighbors

**Studi Komparatif Berpasangan (3×10-Fold Repeated Stratified CV) — Analisis Statistik pada Data Benchmark Topik 09 (`Datatopik09.csv` / `Data_mentah/`)**

Dokumentasi pusat Proyek Ujian Akhir Semester (UAS) Mata Kuliah **Statistik** — memadukan pengelolaan data benchmark, statistik deskriptif, dan pengujian hipotesis inferensial berpasangan untuk membandingkan **kecepatan inferensi** dan **akurasi klasifikasi** model **Decision Tree (DT)** dan **K-Nearest Neighbors (KNN)**.

| Atribut Proyek | Informasi |
| :--- | :--- |
| **Mata Kuliah** | Statistik |
| **Program Studi** | Teknik Informatika |
| **Fakultas / Universitas** | Fakultas Sains dan Teknologi — UIN Sultan Syarif Kasim Riau |
| **Semester / Tahun Akademik** | Semester 3 — 2026/2027 |
| **Kelompok / Topik** | Kelompok 4 — Topik 09 |
| **Sumber Data Resmi Analisis** | [`Data_mentah/Topik09_ML.csv`](Data_mentah/Topik09_ML.csv) → dikonversi ke [`Data_mentah/hasil_data_mentah.csv`](Data_mentah/hasil_data_mentah.csv) (30 pasangan; label kode: `DOSEN_BREAST_CANCER_CONVERTED`) |
| **Repository Utama** | [`muhammadrafiq1407-dot/dt-knn-inference-benchmark`](https://github.com/muhammadrafiq1407-dot/dt-knn-inference-benchmark.git) |

<p align="left">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/SciPy-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white" alt="SciPy" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="Scikit-learn" />
  <img src="https://img.shields.io/badge/Statistical_Analysis-Paired_t--Test-6F42C1?style=for-the-badge" alt="Statistical Analysis" />
</p>

> [!IMPORTANT]
> **Perubahan Dataset (Pembaruan Terbaru):** Seluruh hasil resmi Anggota 2 dan Anggota 3 (`Anggota 2/2_results/` dan `Anggota 3/3_results/`) kini dihitung dari data benchmark **Topik 09** pada [`Data_mentah/hasil_data_mentah.csv`](Data_mentah/hasil_data_mentah.csv), **bukan lagi** dari `Anggota 1/raw_benchmark_results.csv` (eksperimen Healthcare). Hasil lama Healthcare hanya dipertahankan sebagai arsip pembanding pada [Bagian 9](#9-arsip-eksperimen-healthcare-anggota-1).

---

## Daftar Isi

- [1. Ringkasan Eksekutif & Hasil Utama](#1-ringkasan-eksekutif--hasil-utama)
- [2. Temuan Analisis Senior (Berurutan dari Terpenting)](#2-temuan-analisis-senior-berurutan-dari-terpenting)
- [3. Tujuan & Rumusan Masalah](#3-tujuan--rumusan-masalah)
- [4. Anggota Kelompok dan Kontribusi](#4-anggota-kelompok-dan-kontribusi)
- [5. Deskripsi Data & Alur Kerja](#5-deskripsi-data--alur-kerja)
- [6. Hasil Statistik Deskriptif](#6-hasil-statistik-deskriptif)
- [7. Hasil Statistik Inferensial](#7-hasil-statistik-inferensial)
- [8. Metode dan Rumus Statistik](#8-metode-dan-rumus-statistik)
- [9. Arsip Eksperimen Healthcare (Anggota 1)](#9-arsip-eksperimen-healthcare-anggota-1)
- [10. Struktur Repository](#10-struktur-repository)
- [11. Instalasi & Cara Menjalankan](#11-instalasi--cara-menjalankan)
- [12. Pengujian dan Validasi](#12-pengujian-dan-validasi)
- [13. Pembahasan Teknis](#13-pembahasan-teknis)
- [14. Keterbatasan Penelitian](#14-keterbatasan-penelitian)
- [15. Kesimpulan](#15-kesimpulan)
- [16. Rekomendasi Tindak Lanjut](#16-rekomendasi-tindak-lanjut)
- [17. Luaran, Referensi & Apresiasi](#17-luaran-referensi--apresiasi)

---

## 1. Ringkasan Eksekutif & Hasil Utama

Data: **30 pasangan** pengukuran (`3 repeat × 10 fold`), tanpa *missing value*, tanpa duplikat, tanpa penghapusan *outlier*. Selisih dihitung sebagai **KNN − DT**; $\alpha = 0{,}05$, uji dua arah, $df = 29$.

| Metrik | Decision Tree (mean ± SD) | KNN (mean ± SD) | Selisih KNN−DT | $t(29)$ | $p$ (nominal) | Cohen's $d_z$ | Keputusan |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **Latensi inferensi (ms)** | `0,2373 ± 0,0440` | `3,3354 ± 0,2469` | `+3,0982` (CI 95% `[3,0076 ; 3,1887]`) | `69,98` | `6,78 × 10⁻³⁴` | `12,78` (Large) | **Tolak $H_0$** — DT lebih cepat (30/30 pasangan, `14,06×`, reduksi `92,89%`) |
| **Akurasi (%)** | `93,2077 ± 2,7618` | `93,1870 ± 1,7302` | `−0,0207` (CI 95% `[−0,7981 ; 0,7568]`) | `−0,054` | `0,957` | `−0,0099` (Negligible) | **Gagal tolak $H_0$** — DT unggul 16, KNN 14 pasangan |

**Kesimpulan satu kalimat:** pada data Topik 09, Decision Tree **~14× lebih cepat** dengan **akurasi yang tidak berbeda secara statistik** dari KNN; keputusan ini **tetap sama** pada koreksi Holm, uji Wilcoxon, dan *Corrected Resampled t-test*.

---

## 2. Temuan Analisis Senior (Berurutan dari Terpenting)

Hasil audit menyeluruh terhadap seluruh kode, data, keluaran CSV, dan dokumentasi (semua uji unit dijalankan ulang: Anggota 2 = **10/10 OK**, Anggota 3 = **15/15 OK**; seluruh keluaran CSV dihitung ulang dan identik dengan yang tersimpan, selisih hanya derau floating-point ~10⁻¹⁵).

### 🔴 Prioritas 1 — Kritis (memengaruhi validitas & konsistensi laporan)

| # | Temuan | Dampak | Tindakan |
| :-: | :--- | :--- | :--- |
| 1 | **Rantai data terputus.** `Anggota 1` (`benchmark.py`, Healthcare 3.000 baris) tidak lagi menjadi sumber data Anggota 2 & 3. Hasil resmi berasal dari data dosen `Data_mentah/`. Judul, protokol ([`experiment_protocol.md`](Anggota%201/experiment_protocol.md)), dan [`experiment_configuration.json`](Anggota%201/experiment_configuration.json) masih menyatakan Healthcare. | Pembaca laporan bisa mengira hasil 2 & 3 berasal dari benchmark Anggota 1. | Nyatakan eksplisit bahwa Anggota 1 = eksperimen pembanding/arsip; atau jalankan ulang Anggota 1 pada dataset yang sama dengan data dosen. |
| 2 | **Provenans data dosen tidak lengkap.** `Topik09_ML.csv` hanya berisi kolom `Fold` 1–30; tidak ada metadata dataset, ukuran *test fold*, perangkat keras, atau versi pustaka. Pemetaan `Repeat = ((Fold−1)//10)+1` dan `Fold = ((Fold−1)%10)+1` hanyalah **asumsi** (tercatat di `2_data_validation.csv`). Label `BREAST_CANCER` berasal dari kode, bukan dari berkas data. | Analisis per-*repeat* dan klaim "3×10 CV" tidak dapat diverifikasi; latensi tidak dapat ditafsirkan per-sampel. | Minta dosen mengonfirmasi dataset, ukuran fold, dan urutan Repeat/Fold; cantumkan di laporan. |
| 3 | **Independensi tidak terpenuhi.** Fold *Repeated CV* saling tumpang tindih sehingga *paired t-test* dan CI hanya **nominal**; $p = 6{,}8 \times 10^{-34}$ terlalu optimistis. | Nilai $p$ ekstrem tidak boleh dibaca harfiah. | Laporkan $p$ *Corrected Resampled t* sebagai pembanding utama (sudah ada; keputusan sama). |
| 4 | **Folder `venv/` ter-*track* di Git** (~7.128 berkas masih terdaftar di indeks, padahal `.gitignore` memuatnya). | Repository membengkak, tidak portabel, berisiko konflik. | `git rm -r --cached venv` lalu *commit*. (Catatan: README versi lama keliru menyebut `venv` hanya di riwayat.) |

### 🟠 Prioritas 2 — Penting (interpretasi statistik)

| # | Temuan | Penjelasan |
| :-: | :--- | :--- |
| 5 | **"Gagal tolak $H_0$" ≠ "akurasi sama".** Selisih akurasi `−0,02 pp` dengan CI 95% nominal `[−0,80 ; +0,76]` berada di dalam ±1 pp, tetapi CI terkoreksi `[−1,64 ; +1,60]` melewatinya. | Klaim ekuivalensi hanya sah dengan uji **TOST** pada margin yang ditetapkan sebelumnya. Saat ini hanya bisa dikatakan "tidak ada bukti perbedaan". |
| 6 | **Normalitas selisih akurasi ditolak** (Shapiro–Wilk $W = 0{,}9048$, $p = 0{,}0110$), sementara latensi tidak ($p = 0{,}1642$). Skewness akurasi ≈ 0,06 (simetris) sehingga Wilcoxon ($p = 0{,}967$) valid sebagai pendukung. | Keputusan tidak berubah; tetapi paired-t untuk akurasi harus disertai Wilcoxon. |
| 7 | **Ukuran efek latensi ekstrem** ($d_z = 12{,}78$). Selisih nyaris konstan (SD hanya `0,24 ms`, semua 30 selisih positif), sehingga $d_z$ dan Wilcoxon ($W = 0$, $p = 1{,}83 \times 10^{-6}$ — batas terkecil yang mungkin untuk $n = 30$) kehilangan daya diskriminasi. | Interpretasikan kecepatan dari **rasio rata-rata (14,06×)** dan CI dalam ms, bukan dari $d_z$. |
| 8 | **Uji Levene tidak relevan untuk data berpasangan** (hasil: latensi $p = 2{,}5 \times 10^{-5}$, akurasi $p = 0{,}0095$). Kode sudah memberi label *marginal diagnostic only*. | Jangan dipakai sebagai asumsi paired-t; asumsi yang relevan adalah normalitas **selisih** dan independensi. |
| 9 | **Outlier (5 penandaan, semua `LOW`, kebijakan `RETAIN`)**: `KNN_Inference_ms` Run 2 (`2,800`) & Run 20 (`2,657`), `KNN_Accuracy_pct` Run 29 (`88,94`), serta selisih latensi Run 2 & 20. | Wajar dipertahankan (pengukuran valid); tidak mengubah keputusan. |
| 10 | **Konsistensi antar-*repeat* (deskriptif):** selisih latensi positif pada 10/10 fold di tiap repeat (`3,069`, `2,972`, `3,254 ms`); selisih akurasi berbalik arah (`−0,751`, `−0,034`, `+0,723 pp`). | Tidak ada keunggulan akurasi yang stabil bagi salah satu model. |

### 🟡 Prioritas 3 — Dokumentasi & Kebersihan Proyek

| # | Temuan | Status di README ini |
| :-: | :--- | :--- |
| 11 | README lama menjadikan Healthcare sebagai hasil utama, memuat tabel `PROVISIONAL` untuk folder `2_results_PROVISIONAL/` dan `3_results_PROVISIONAL/` yang **sudah tidak ada**. | Diperbarui; Healthcare dipindah ke arsip. |
| 12 | Jumlah uji unit tertulis 8 & 13; kenyataannya **10 & 15**. | Dikoreksi (Bagian 12). |
| 13 | Perintah `3_main.py ... --source-quality original` pada README lama **tidak berpengaruh** untuk data dosen (label otomatis `DOSEN_BREAST_CANCER_CONVERTED` via pencocokan isi berkas); perintah juga merujuk folder `2_results_data_mentah` yang tidak lagi dipakai. | Perintah dikoreksi (Bagian 11). |
| 14 | Berkas fallback `2_benchmark_from_report_ROUNDED.csv` dan `3_benchmark_from_member2_PROVISIONAL.csv` (data transkripsi dibulatkan Healthcare) masih ada; folder `__pycache__/` di root berisi sisa bytecode lama (`benchmark`, `models`, `preprocessing`). | Disarankan diarsipkan/dihapus (Bagian 16). |
| 15 | Workbook Excel (`.xlsx`), grafik (`.png`), dan laporan `.docx` belum ada di repository (data siap-plot tersedia dalam CSV). | Dicatat (Bagian 17). |

### 🟢 Kekuatan Proyek

- Pipeline modular, deterministik, dan **teruji** (25 kasus uji lulus); validasi ketat (tanggal/format salah, pasangan hilang, duplikat konflik, rentang akurasi) dan **tanpa imputasi / penghapusan outlier**.
- Rumus *paired t-test* ditulis manual dan **diverifikasi silang** dengan `scipy.stats.ttest_rel` (`Verification = PASS`, toleransi `rtol=1e-10`).
- Pelacakan kualitas sumber via **SHA-256**, label `Source_Quality`, dan peringatan independensi di setiap keluaran.
- Penyajian lengkap: Holm, CI, Cohen's $d_z$, Wilcoxon, dan *Corrected Resampled t-test*.

---

## 3. Tujuan & Rumusan Masalah

**Tujuan:** (1) memvalidasi dan mendeskripsikan 30 pasangan benchmark DT vs KNN; (2) menguji perbedaan rata-rata latensi dan akurasi dengan *two-tailed paired t-test* ($\alpha = 0{,}05$) beserta koreksi Holm, CI 95%, dan Cohen's $d_z$; (3) melakukan analisis sensitivitas (Wilcoxon & *Corrected Resampled t*) terhadap ketergantungan antar-fold.

**Rumusan masalah:**
1. Apakah waktu inferensi DT dan KNN berbeda signifikan? → **Ya** (DT lebih cepat).
2. Apakah akurasi keduanya berbeda signifikan? → **Tidak ada bukti perbedaan.**
3. Seberapa konsisten kedua metrik antar-fold dan antar-repeat? → latensi konsisten; selisih akurasi berfluktuasi di sekitar nol.
4. Bagaimana sebaran dan *outlier*? → 5 penandaan `LOW`, seluruhnya dipertahankan.
5. Bagaimana *trade-off* kecepatan vs akurasi? → DT unggul pada kecepatan tanpa pengorbanan akurasi yang terbukti.

---

## 4. Anggota Kelompok dan Kontribusi

> [!NOTE]
> Nama lengkap dan NIM tidak tersedia pada kode/metadata repository sehingga memakai *placeholder*. Akun GitHub diambil dari riwayat *commit*.

| Peran | Nama Lengkap | NIM | Akun GitHub | Posisi | Kontribusi Utama |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Anggota 1** | `[Nama Lengkap Anggota 1]` | `[NIM Anggota 1]` | `muhammadrafiq1407-dot` | System & Benchmarking Engineer | Pipeline DT & KNN (`Pipeline` + `StandardScaler`), `RepeatedStratifiedKFold`, pengukuran latensi (`perf_counter`, `gc.disable`), pencatatan spesifikasi, protokol eksperimen; **konversi data dosen** (`Data_mentah/convert_csv.py`). |
| **Anggota 2** | `[Nama Lengkap Anggota 2]` | `[NIM Anggota 2]` | `faatimazzara` | Data Management & Descriptive Analyst | Validasi/pembersihan data tanpa imputasi, statistik deskriptif, per-*repeat*, outlier Tukey, tabel histogram/boxplot/Q-Q, 10 uji unit. **Hasil diperbarui ke data dosen.** |
| **Anggota 3** | `[Nama Lengkap Anggota 3]` | `[NIM Anggota 3]` | `reysapriatna-coder` | Inferential Statistical Analyst | Uji asumsi, paired t-test, Holm, Cohen's $d_z$, Wilcoxon, *Corrected Resampled t*, konsistensi antar-repeat, interpretasi, 15 uji unit. **Hasil diperbarui ke data dosen.** |

---

## 5. Deskripsi Data & Alur Kerja

### A. Data Resmi — Topik 09

- **Sumber mentah:** [`Data_mentah/Topik09_ML.csv`](Data_mentah/Topik09_ML.csv) — 30 baris × 5 kolom (`Fold`, `KNN_Inferensi_ms`, `DecisionTree_Inferensi_ms`, `KNN_Akurasi_Persen`, `DecisionTree_Akurasi_Persen`); pemisah `;`, desimal `,`, *encoding* `utf-8-sig`.
- **Konversi:** [`Data_mentah/convert_csv.py`](Data_mentah/convert_csv.py) memetakan `Fold 1..30` menjadi `Run_ID`, `Repeat` (1–3), `Fold` (1–10) dan menghasilkan [`hasil_data_mentah.csv`](Data_mentah/hasil_data_mentah.csv) (30 × 7, pemisah `,`, desimal `.`).
- **Rentang nilai:** latensi DT `0,155–0,326 ms`, KNN `2,657–3,713 ms`; akurasi DT `87,09–97,50%`, KNN `88,94–95,84%`.
- **Identitas berkas:** SHA-256 `19df9fba…6003c51` (tercatat pada `2_data_validation.csv`/`3_data_validation.csv`). Kode memberi label `DOSEN_BREAST_CANCER_CONVERTED` bila isi berkas identik dengan `hasil_data_mentah.csv`; *bukan* benchmark mandiri.

### B. Struktur 7 Kolom Standar

`Run_ID` (1–30), `Repeat` (1–3), `Fold` (1–10), `DT_Inference_ms`, `KNN_Inference_ms`, `DT_Accuracy_pct`, `KNN_Accuracy_pct`.

### C. Alur Kerja

```mermaid
flowchart TD
    subgraph D["Data Dosen — Topik 09"]
        R["Topik09_ML.csv (30 baris, 5 kolom)"]
        C["convert_csv.py"]
        H["hasil_data_mentah.csv (30 pasangan, 7 kolom)"]
        R --> C --> H
    end
    subgraph A2["Anggota 2 — Data Management & Deskriptif"]
        N7["2_data_cleaning.py (validasi, tanpa imputasi)"]
        N8["Deskriptif, Outlier Tukey, Distribusi"]
        N9["2_results/ (11 CSV) termasuk 2_cleaned_benchmark_results.csv"]
        N7 --> N8 --> N9
    end
    subgraph A3["Anggota 3 — Inferensial"]
        N10["3_data_validation.py (cocokkan dgn data dosen)"]
        N11["Shapiro, Paired t, Holm, Cohen dz"]
        N12["Wilcoxon & Corrected Resampled t"]
        N13["3_interpretation.py"]
        N14["3_results/ (10 CSV)"]
        N10 --> N11 --> N12 --> N13 --> N14
    end
    H --> N7
    N9 --> N10
    subgraph A1["Anggota 1 — Arsip Healthcare (pembanding)"]
        X["benchmark.py -> raw_benchmark_results.csv"]
    end
```

> Desain berpasangan: pada setiap `Run_ID`, DT dan KNN dievaluasi pada pembagian data yang sama, sehingga analisis memakai selisih $d_i = X_{\text{KNN},i} - X_{\text{DT},i}$.

---

## 6. Hasil Statistik Deskriptif

Sumber: [`Anggota 2/2_results/`](Anggota%202/2_results) ($N = 30$).

| Metrik | Mean | Median | Sample SD | Min | Max | IQR | Outlier | CV (%) | Skewness | Excess Kurtosis |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: |
| **DT_Inference_ms** | 0,2373 | 0,2365 | 0,0440 | 0,1550 | 0,3260 | 0,0568 | 0 | 18,56 | 0,0010 | −0,5999 |
| **KNN_Inference_ms** | 3,3354 | 3,3715 | 0,2469 | 2,6570 | 3,7130 | 0,2285 | 2 (`LOW`) | 7,40 | −0,8759 | 1,1940 |
| **DT_Accuracy_pct** | 93,2077 | 92,7100 | 2,7618 | 87,0900 | 97,5000 | 3,8950 | 0 | 2,96 | −0,1105 | −0,7254 |
| **KNN_Accuracy_pct** | 93,1870 | 93,5350 | 1,7302 | 88,9400 | 95,8400 | 2,0300 | 1 (`LOW`) | 1,86 | −0,7867 | 0,0694 |
| **Inference_Diff (KNN−DT, ms)** | 3,0982 | 3,1030 | 0,2425 | 2,4100 | 3,5130 | 0,2400 | 2 (`LOW`) | — | −0,7630 | 1,4478 |
| **Accuracy_Diff (KNN−DT, pp)** | −0,0207 | −0,4200 | 2,0820 | −3,2300 | 3,0100 | 3,7975 | 0 | — | 0,0597 | −1,5577 |

**Ringkasan per-*repeat*** (`2_statistics_by_repeat.csv`, $n = 10$ tiap repeat):

| Repeat | DT latensi (ms) | KNN latensi (ms) | DT akurasi (%) | KNN akurasi (%) |
| :-: | ---: | ---: | ---: | ---: |
| 1 | 0,2371 | 3,3064 | 93,907 | 93,156 |
| 2 | 0,2541 | 3,2257 | 93,844 | 93,810 |
| 3 | 0,2206 | 3,4742 | 91,872 | 92,595 |

**Head-to-head:** DT lebih cepat pada **30/30** pasangan (rasio `14,0577×`, reduksi latensi `92,89%`); akurasi DT unggul **16**, KNN unggul **14**, seri **0**.

**Penandaan outlier (`2_flagged_outliers.csv`, semua `RETAIN`):** `KNN_Inference_ms` Run 2 (`2,800`) dan Run 20 (`2,657`) di bawah *lower fence* `2,8845`; `KNN_Accuracy_pct` Run 29 (`88,94`) di bawah `89,225`; `Inference_Diff` Run 2 (`2,602`) dan Run 20 (`2,410`) di bawah `2,631`.

---

## 7. Hasil Statistik Inferensial

Sumber: [`Anggota 3/3_results/`](Anggota%203/3_results). Karena fold *Repeated CV* tumpang tindih, seluruh $p$ dan CI berstatus **nominal**.

| Parameter | Latensi (KNN−DT, ms) | Akurasi (KNN−DT, pp) |
| :--- | :---: | :---: |
| $N$ / $df$ | `30` / `29` | `30` / `29` |
| Mean selisih $\bar{d}$ | `3,098167` | `−0,020667` |
| SD selisih $s_d$ / SE | `0,242486` / `0,044272` | `2,081990` / `0,380118` |
| Shapiro–Wilk $W$ ($p$) | `0,949527` (`0,164195`, tidak menolak normalitas) | `0,904809` (`0,011033`, **menolak normalitas**) |
| Outlier selisih (Tukey) | `2` (`LOW`, `RETAIN`) | `0` |
| Levene (eksploratori saja) | $F = 21{,}0223$, $p = 2{,}47 \times 10^{-5}$ | $F = 7{,}1875$, $p = 0{,}0095$ |
| $t_{\text{hitung}}$ / $t_{\text{kritis}}$ | **`69,980900`** / `±2,045230` | **`−0,054369`** / `±2,045230` |
| $p$ paired t (nominal) / $p$ Holm | `6,7824 × 10⁻³⁴` / `1,3565 × 10⁻³³` | `0,957014` / `0,957014` |
| CI 95% nominal | `[3,007621 ; 3,188712]` | `[−0,798095 ; 0,756761]` |
| Cohen's $d_z$ | `12,776706` (Large) | `−0,009926` (Negligible) |
| Verifikasi SciPy `ttest_rel` | `PASS` | `PASS` |
| **Keputusan $H_0$ (utama & Holm)** | **Tolak** | **Gagal tolak** |
| Sensitivitas 1: Wilcoxon | $W = 0$, $p = 1{,}8254 \times 10^{-6}$ → Tolak | $W = 230$, $p = 0{,}967185$ → Gagal tolak |
| Sensitivitas 2: Corrected Resampled $t$ | $t = 33{,}6177$, $SE_{\text{eff}} = 0{,}0922$, $p = 8{,}85 \times 10^{-25}$, CI `[2,9097 ; 3,2867]` → Tolak | $t = -0{,}0261$, $SE_{\text{eff}} = 0{,}7913$, $p = 0{,}9793$, CI `[−1,6390 ; 1,5977]` → Gagal tolak |

**Konsistensi antar-repeat (selisih KNN−DT):**

| Repeat | Latensi (ms): mean ± SD, (+/−) | Akurasi (pp): mean ± SD, (+/−) |
| :-: | :--- | :--- |
| 1 | `3,0693 ± 0,2103`, 10/0 | `−0,751 ± 2,061`, 3/7 |
| 2 | `2,9716 ± 0,2500`, 10/0 | `−0,034 ± 2,330`, 4/6 |
| 3 | `3,2536 ± 0,1928`, 10/0 | `+0,723 ± 1,756`, 7/3 |

**Interpretasi:**
- **Latensi:** $H_0$ ditolak pada semua uji (utama, Holm, Wilcoxon, Corrected $t$); seluruh CI jauh di atas nol. Perbedaan signifikan secara statistik **dan** praktis (≈ 3,1 ms lebih cepat per pengukuran, `14,06×`).
- **Akurasi:** gagal menolak $H_0$ pada semua uji; ini **bukan** bukti ekuivalensi (lihat Temuan #5).
- Catatan metodologis: karena Shapiro–Wilk menolak normalitas selisih akurasi, Wilcoxon dilaporkan sebagai konfirmasi (hasil searah).

---

## 8. Metode dan Rumus Statistik

Dengan $n = 30$ pasangan, $k = 10$ fold:

1. **Mean / Varians / SD sampel ($ddof = 1$):** $\bar{x} = \frac{1}{n}\sum x_i$, $\; s^2 = \frac{1}{n-1}\sum (x_i-\bar{x})^2$.
2. **IQR & pagar Tukey:** $\text{IQR} = Q_3 - Q_1$; *fence* $= Q_1 - 1{,}5\,\text{IQR}$ dan $Q_3 + 1{,}5\,\text{IQR}$ (kuartil interpolasi linear).
3. **CV:** $\text{CV}(\%) = \frac{s}{\bar{x}} \times 100$ (hanya untuk metrik rasio positif).
4. **Rasio kecepatan & reduksi latensi:** $\frac{\bar{x}_{\text{KNN}}}{\bar{x}_{\text{DT}}}$ dan $\frac{\bar{x}_{\text{KNN}} - \bar{x}_{\text{DT}}}{\bar{x}_{\text{KNN}}} \times 100\%$.
5. **Selisih berpasangan:** $d_i = X_{\text{KNN},i} - X_{\text{DT},i}$; $\bar{d}$, $s_d$, $SE = s_d/\sqrt{n}$.
6. **Hipotesis:** $H_0: \mu_d = 0$ vs $H_1: \mu_d \neq 0$ ($\alpha = 0{,}05$, dua arah).
7. **Paired $t$:** $t = \frac{\bar{d}}{s_d/\sqrt{n}}$, $df = n-1 = 29$, $p = 2\,P(T_{df} \ge |t|)$, $t_{\text{kritis}} \approx \pm 2{,}045230$.
8. **CI 95%:** $\bar{d} \pm t_{\alpha/2,df}\cdot SE$.
9. **Cohen's $d_z$:** $d_z = \bar{d}/s_d$.
10. **Holm–Bonferroni ($m = 2$):** $p_{\text{Holm},(j)} = \min\!\big(1, \max_{r \le j}[(m-r+1)\,p_{(r)}]\big)$.
11. **Corrected Resampled $t$ (Nadeau & Bengio):** $SE_{\text{corr}} = s_d\sqrt{\frac{1}{n} + \frac{1}{k-1}}$, $t_{\text{corr}} = \bar{d}/SE_{\text{corr}}$.
12. **Wilcoxon signed-rank** (aproksimasi normal) dan **Shapiro–Wilk** dari `scipy.stats`.

---

## 9. Arsip Eksperimen Healthcare (Anggota 1)

Eksperimen mandiri Anggota 1 tetap tersimpan sebagai pembanding, **tidak lagi** menjadi sumber hasil resmi.

- **Data:** [`Anggota 1/Healthcare_Dataset_Sample_3000.csv`](Anggota%201/Healthcare_Dataset_Sample_3000.csv) (3.000 baris × 32 kolom: 31 fitur numerik + `Test_Results_Target`, 3 kelas seimbang @1.000), sumber asli [Kaggle — prasad22/healthcare-dataset](https://www.kaggle.com/datasets/prasad22/healthcare-dataset).
- **Desain:** `Pipeline(StandardScaler → DecisionTree(random_state=42) | KNN(k=5))`, `RepeatedStratifiedKFold(10, 3, random_state=42)`, latensi = rata-rata 20× `.predict(X_test)` dengan *warm-up* dan `gc.disable()`; eksekusi `2026-12-04 14:17:42` (Windows 11, i7-13620H, 15,67 GB RAM, Python 3.10.11, scikit-learn 1.7.2).
- **Hasil ([`raw_benchmark_results.csv`](Anggota%201/raw_benchmark_results.csv)):** DT `1,0020 ± 0,2242 ms` vs KNN `10,8265 ± 1,3756 ms` (≈ `10,8×`); akurasi DT `33,52%` vs KNN `32,56%`.
- **Catatan analis:** akurasi ≈ `33%` pada 3 kelas seimbang setara **tebakan acak** (`33,33%`) — dataset ini tidak memiliki daya prediksi bagi kedua model, sehingga perbandingan akurasinya tidak bermakna. Inilah alasan wajar beralih ke data Topik 09 (akurasi ≈ `93%`).
- Berkas pendukung: [`experiment_protocol.md`](Anggota%201/experiment_protocol.md), [`hardware_software_specs.md`](Anggota%201/hardware_software_specs.md), [`experiment_configuration.json`](Anggota%201/experiment_configuration.json).

---

## 10. Struktur Repository

```text
UAS Statistik Kelompok 4/
├── .gitignore
├── README.md                                   # Dokumentasi utama (file ini)
├── requirements.txt                            # pandas, numpy, scikit-learn, psutil, scipy
│
├── Data_mentah/                                # >>> SUMBER DATA RESMI ANALISIS <<<
│   ├── Topik09_ML.csv                          # Data dosen (30 baris, 5 kolom, ';' & desimal ',')
│   ├── convert_csv.py                          # Konversi ke format 7 kolom standar
│   └── hasil_data_mentah.csv                   # 30 pasangan siap analisis
│
├── Anggota 1/                                  # Benchmark Healthcare (arsip/pembanding)
│   ├── Healthcare_Dataset_Sample_3000.csv
│   ├── experiment_configuration.json
│   ├── preprocessing.py / models.py / benchmark.py
│   ├── raw_benchmark_results.csv
│   ├── experiment_protocol.md / hardware_software_specs.md
│
├── Anggota 2/                                  # Data management & deskriptif
│   ├── 2_main.py  2_data_cleaning.py  2_descriptive_analysis.py
│   ├── 2_outlier_analysis.py  2_distribution_analysis.py
│   ├── 2_test_analysis.py                      # 10 uji unit
│   ├── 2_benchmark_from_report_ROUNDED.csv     # fallback lama (Healthcare, dibulatkan)
│   └── 2_results/                              # 11 CSV (dari data dosen)
│
└── Anggota 3/                                  # Inferensial
    ├── 3_main.py  3_data_validation.py  3_assumption_analysis.py
    ├── 3_paired_t_test.py  3_sensitivity_analysis.py  3_interpretation.py
    ├── 3_test_analysis.py                      # 15 uji unit
    ├── 3_benchmark_from_member2_PROVISIONAL.csv  # fallback lama (Healthcare, dibulatkan)
    └── 3_results/                              # 10 CSV (dari data dosen)
```

> `venv/` dan `__pycache__/` ada di *working directory* lokal; lihat Temuan #4 dan #14.

---

## 11. Instalasi & Cara Menjalankan

**Persiapan (Windows PowerShell, Python 3.10+):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Menjalankan analisis resmi (data dosen):**

```powershell
# 1) Konversi data mentah (opsional; hasil_data_mentah.csv sudah tersedia)
cd "Data_mentah"; python convert_csv.py; cd ..

# 2) Anggota 2 — default membaca ../Data_mentah/hasil_data_mentah.csv, keluaran ke 2_results/
cd "Anggota 2"; python 2_main.py; python 2_test_analysis.py; cd ..

# 3) Anggota 3 — default membaca ../Anggota 2/2_results/2_cleaned_benchmark_results.csv, keluaran ke 3_results/
cd "Anggota 3"; python 3_main.py; python 3_test_analysis.py; cd ..
```

- Anggota 3 menolak input bila data bersih Anggota 2 **tidak cocok** dengan `hasil_data_mentah.csv` (jalankan ulang `2_main.py`).
- Flag `--source-quality original` hanya untuk CSV benchmark mandiri; **tidak** diperlukan untuk data dosen.

**Menjalankan ulang benchmark Healthcare (opsional, arsip):**

```powershell
cd "Anggota 1"; python benchmark.py; cd ..
```

Pastikan charger terpasang, *Power Mode* = *Best Performance*, dan aplikasi berat ditutup (lihat [`experiment_protocol.md`](Anggota%201/experiment_protocol.md)).

---

## 12. Pengujian dan Validasi

Dijalankan ulang pada sesi audit ini dengan `venv\Scripts\python.exe`:

| Komponen | File | Jumlah Uji | Hasil |
| :--- | :--- | :---: | :--- |
| Unit test Anggota 2 | [`2_test_analysis.py`](Anggota%202/2_test_analysis.py) | **10** | **OK** (10/10) — pipeline 11 CSV, rumus mean/SD/CI vs SciPy, penolakan tanggal/pasangan hilang/duplikat konflik/akurasi invalid, retensi outlier, arah selisih, lokasi input default |
| Unit test Anggota 3 | [`3_test_analysis.py`](Anggota%203/3_test_analysis.py) | **15** | **OK** (15/15) — t manual vs SciPy, CI & $d_z$, Holm, SD nol, validasi data, `Effective_SE`, label kualitas sumber (provisional & dosen), interpretasi normalitas, pipeline 10 CSV |
| Verifikasi SciPy internal | `3_paired_t_test.py` | 2 metrik | **PASS** (`t` & `p` cocok dengan `ttest_rel`) |
| Validasi data | `2_data_validation.csv`, `3_data_validation.csv` | — | **PASS**: 30 pasangan, 0 missing, 0 duplikat, 0 outlier dihapus, 0 imputasi |
| Reproduksi hasil | `2_main.py`, `3_main.py` | — | Seluruh CSV dihitung ulang identik (selisih ~10⁻¹⁵) |
| Validasi silang Excel | — | — | **Belum dilakukan** (workbook belum tersedia) |

---

## 13. Pembahasan Teknis

1. **Mengapa DT jauh lebih cepat?** DT (*eager learner*) memprediksi dengan menelusuri pohon, $O(\text{depth})$ per sampel. KNN (*lazy learner*) menghitung jarak ke seluruh data latih pada setiap `predict`, sehingga biayanya naik seiring ukuran data latih dan dimensi fitur. Pada data ini rasio rata-rata `14,06×` (`0,237` vs `3,335 ms`).
2. **Signifikansi statistik vs praktis.** Latensi: signifikan dan bermakna praktis (CI `[3,01 ; 3,19] ms`). Akurasi: selisih `−0,02 pp` ≈ 0; pada skala SD akurasi (`1,7–2,8 pp`) perbedaannya dapat diabaikan.
3. **Stabilitas.** DT lebih stabil dalam *latensi absolut* (SD `0,044` vs `0,247 ms`), tetapi CV relatifnya lebih besar (`18,6%` vs `7,4%`) karena rata-ratanya kecil. Akurasi KNN lebih rapat (SD `1,73` vs `2,76 pp`) tanpa keunggulan rata-rata.
4. **Trade-off.** Untuk sistem berlatensi rendah (*real-time*, *edge*), DT memberikan percepatan ~14× tanpa kehilangan akurasi yang terbukti. Untuk KNN pada data lebih besar dibutuhkan indeks spasial/ANN/reduksi dimensi.

---

## 14. Keterbatasan Penelitian

1. **Provenans data:** data berasal dari dosen; dataset, ukuran fold, perangkat keras, dan urutan Repeat/Fold tidak terdokumentasi (pemetaan diasumsikan).
2. **Independensi:** fold *Repeated CV* tumpang tindih; $p$ dan CI hanya nominal (diperkuat uji sensitivitas, tetapi koreksi Nadeau–Bengio sendiri adalah heuristik dan belum tervalidasi untuk waktu perangkat keras).
3. **Satu dataset & satu konfigurasi:** DT tanpa *pruning*/*tuning* dan KNN `k=5` (jika sesuai konfigurasi dosen); hasil tidak digeneralisasi ke data atau hiperparameter lain.
4. **Ketergantungan lingkungan:** latensi sensitif terhadap perangkat dan penjadwalan OS (terlihat pada *outlier* `LOW` KNN).
5. **Gagal tolak $H_0$ bukan ekuivalensi** (perlu TOST).
6. **Ukuran sampel kecil** ($n = 30$) dan normalitas selisih akurasi ditolak.
7. **Luaran pendukung belum ada:** workbook Excel, grafik `.png`, laporan `.docx`.

---

## 15. Kesimpulan

Berdasarkan 30 pasangan evaluasi `3×10-fold` pada data Topik 09:

1. **Kecepatan inferensi:** DT (`0,2373 ± 0,0440 ms`) jauh lebih cepat daripada KNN (`3,3354 ± 0,2469 ms`) pada seluruh 30 pasangan (`14,06×`, reduksi `92,89%`). $t(29) = 69{,}98$, $p = 6{,}78 \times 10^{-34}$ ($p_{\text{Holm}} = 1{,}36 \times 10^{-33}$), CI 95% `[3,0076 ; 3,1887] ms`, $d_z = 12{,}78$; robust pada Wilcoxon ($p = 1{,}83 \times 10^{-6}$) dan Corrected Resampled $t$ ($p = 8{,}85 \times 10^{-25}$) → **Tolak $H_0$ (nominal)**.
2. **Akurasi:** DT `93,21 ± 2,76%` vs KNN `93,19 ± 1,73%`; selisih `−0,02 pp`, $t(29) = -0{,}054$, $p = 0{,}957$, CI 95% `[−0,80 ; +0,76] pp`, $d_z = -0{,}010$; Wilcoxon $p = 0{,}967$, Corrected $t$ $p = 0{,}979$ → **Gagal tolak $H_0$** (tidak ada bukti perbedaan; bukan bukti kesamaan).
3. **Rekomendasi teknis:** **Decision Tree** lebih efisien dan responsif tanpa pengorbanan akurasi yang terbukti pada konfigurasi eksperimen ini — dengan catatan keterbatasan provenans data dan independensi pada Bagian 14.

---

## 16. Rekomendasi Tindak Lanjut

| Prioritas | Aksi |
| :-: | :--- |
| 🔴 | Konfirmasi dengan dosen: dataset, ukuran fold, urutan Repeat/Fold, perangkat keras; cantumkan di laporan. |
| 🔴 | Selaraskan Anggota 1 (judul, protokol, konfigurasi) dengan data Topik 09 atau tandai tegas sebagai arsip. |
| 🔴 | `git rm -r --cached venv` dan `git rm -r --cached --ignore-unmatch **/__pycache__`, lalu *commit* (venv ter-*track*). |
| 🟠 | Tambahkan **TOST** akurasi (margin mis. ±1 pp) bila ingin mengklaim ekuivalensi; laporkan CI 90% untuk TOST. |
| 🟠 | Sajikan kecepatan melalui rasio & CI (ms), bukan hanya $d_z$. |
| 🟡 | Buat grafik `.png` (histogram, boxplot, Q-Q) dari CSV yang sudah ada; lengkapi validasi silang Excel. |
| 🟡 | Arsipkan/hapus berkas fallback `*_ROUNDED.csv` / `*_PROVISIONAL.csv` dan `__pycache__/` di root. |

---

## 17. Luaran, Referensi & Apresiasi

**Luaran:** skrip Python (`Data_mentah/convert_csv.py`; `Anggota 1/`: `preprocessing.py`, `models.py`, `benchmark.py`; `Anggota 2/2_*.py`; `Anggota 3/3_*.py`); CSV hasil (`Anggota 2/2_results/` 11 berkas, `Anggota 3/3_results/` 10 berkas); data (`Topik09_ML.csv`, `hasil_data_mentah.csv`, Healthcare); dokumentasi (`README.md`, protokol, spesifikasi). *Belum tersedia:* Excel (`.xlsx`), grafik (`.png`), laporan Word (`.docx`).

**Referensi:**
1. Repository: [dt-knn-inference-benchmark](https://github.com/muhammadrafiq1407-dot/dt-knn-inference-benchmark.git).
2. Prasad Patil, *Healthcare Dataset* — [Kaggle](https://www.kaggle.com/datasets/prasad22/healthcare-dataset).
3. Pedregosa, F. et al., *Scikit-learn: Machine Learning in Python*, JMLR.
4. Virtanen, P. et al., *SciPy 1.0*, Nature Methods.
5. Nadeau, C. & Bengio, Y. (2003), *Inference for the Generalization Error*, Machine Learning, 52(3), 239–281.
6. Holm, S. (1979), *A Simple Sequentially Rejective Multiple Test Procedure*, Scandinavian Journal of Statistics, 6(2), 65–70.

**Apresiasi:** Terima kasih kepada **Dosen Pengampu Mata Kuliah Statistik**, Program Studi **Teknik Informatika**, Fakultas **Sains dan Teknologi**, **UIN Sultan Syarif Kasim Riau**, serta seluruh anggota **Kelompok 4** atas kolaborasi lintas modul.
