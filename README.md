# Evaluasi Konsistensi dan Kecepatan Inferensi Model Machine Learning Sederhana: Decision Tree vs. K-Nearest Neighbors

**Studi Komparatif Berpasangan pada Dataset Healthcare (3.000 Observasi) Menggunakan 3×10-Fold Repeated Stratified Cross-Validation**

Dokumentasi pusat Proyek Ujian Akhir Semester (UAS) Mata Kuliah **Statistik** — memadukan rekayasa sistem *benchmarking* komputasi, manajemen data dan analisis statistik deskriptif, serta pengujian hipotesis inferensial berpasangan untuk mengevaluasi kecepatan inferensi, akurasi klasifikasi, dan konsistensi model **Decision Tree** dan **K-Nearest Neighbors (KNN)**.

| Atribut Proyek | Informasi |
| :--- | :--- |
| **Mata Kuliah** | Statistik |
| **Program Studi** | Teknik Informatika |
| **Fakultas / Universitas** | Fakultas Sains dan Teknologi — UIN Sultan Syarif Kasim Riau |
| **Semester / Tahun Akademik** | Semester 3 — 2026/2027 |
| **Kelompok / Topik** | Kelompok 4 — Topik 09 |
| **Dataset Utama** | Healthcare Dataset (sampel 3.000 observasi, 31 fitur numerik, 3 kelas seimbang) |
| **Repository Utama** | [`muhammadrafiq1407-dot/dt-knn-inference-benchmark`](https://github.com/muhammadrafiq1407-dot/dt-knn-inference-benchmark.git) |
| **Sumber Dataset Asli** | [Kaggle — Healthcare Dataset (prasad22)](https://www.kaggle.com/datasets/prasad22/healthcare-dataset) |

<p align="left">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas" />
  <img src="https://img.shields.io/badge/SciPy-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white" alt="SciPy" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="Scikit-learn" />
  <img src="https://img.shields.io/badge/Microsoft_Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white" alt="Microsoft Excel" />
  <img src="https://img.shields.io/badge/Machine_Learning-Decision_Tree_%26_KNN-0A66C2?style=for-the-badge" alt="Machine Learning" />
  <img src="https://img.shields.io/badge/Statistical_Analysis-Paired_t--Test-6F42C1?style=for-the-badge" alt="Statistical Analysis" />
</p>

> [!IMPORTANT]
> **Catatan Audit Sumber Data & Status `PROVISIONAL`:** Repository ini memuat **tiga sumber data benchmark 30 pasangan** yang perlu dibedakan secara jelas:
> 1. **Acuan Utama (Eksperimen Healthcare):** [`Anggota 1/raw_benchmark_results.csv`](Anggota%201/raw_benchmark_results.csv) (eksekusi `2026-12-04 14:17:42`) dari *benchmark* langsung pada `Healthcare_Dataset_Sample_3000.csv`.
> 2. **Keluaran Sementara (`PROVISIONAL`):** [`Anggota 2/2_results_PROVISIONAL/`](Anggota%202/2_results_PROVISIONAL) dan [`Anggota 3/3_results_PROVISIONAL/`](Anggota%203/3_results_PROVISIONAL), yang berasal dari salinan tabel laporan yang dibulatkan pada eksekusi awal (`2026-12-04 11:47:25`).
> 3. **Dataset Mentah Referensi Topik 09 (Pembaruan Terbaru):** [`Data_mentah/Topik09_ML.csv`](Data_mentah/Topik09_ML.csv) beserta hasil konversinya [`Data_mentah/hasil_data_mentah.csv`](Data_mentah/hasil_data_mentah.csv) (dibuat melalui [`Data_mentah/convert_csv.py`](Data_mentah/convert_csv.py)).
>
> Pada dokumentasi ini, **hasil analisis dari CSV benchmark asli Anggota 1 tetap diprioritaskan sebagai acuan utama**, sementara hasil dari folder `PROVISIONAL` maupun dataset referensi [`Data_mentah/hasil_data_mentah.csv`](Data_mentah/hasil_data_mentah.csv) dilaporkan secara transparan sebagai pembanding.

---

## Daftar Isi

- [1. Ringkasan Proyek (Project Overview)](#1-ringkasan-proyek-project-overview)
- [2. Tujuan Penelitian (Research Objectives)](#2-tujuan-penelitian-research-objectives)
- [3. Rumusan Masalah (Research Questions)](#3-rumusan-masalah-research-questions)
- [4. Anggota Kelompok dan Kontribusi (Team Members and Contributions)](#4-anggota-kelompok-dan-kontribusi-team-members-and-contributions)
- [5. Deskripsi Dataset (Dataset Description)](#5-deskripsi-dataset-dataset-description)
- [6. Alur Kerja Penelitian (Research Workflow)](#6-alur-kerja-penelitian-research-workflow)
- [7. Metodologi Eksperimen (Experimental Methodology)](#7-metodologi-eksperimen-experimental-methodology)
- [8. Struktur Repository (Repository Structure)](#8-struktur-repository-repository-structure)
- [9. Stack Teknologi (Technology Stack)](#9-stack-teknologi-technology-stack)
- [10. Instalasi dan Pengaturan (Installation and Setup)](#10-instalasi-dan-pengaturan-installation-and-setup)
- [11. Cara Menjalankan Program (How to Run)](#11-cara-menjalankan-program-how-to-run)
- [12. Metode dan Rumus Statistik (Statistical Methods and Formulas)](#12-metode-dan-rumus-statistik-statistical-methods-and-formulas)
- [13. Hasil Statistik Deskriptif (Descriptive Statistical Results)](#13-hasil-statistik-deskriptif-descriptive-statistical-results)
- [14. Hasil Statistik Inferensial (Inferential Statistical Results)](#14-hasil-statistik-inferensial-inferential-statistical-results)
- [15. Visualisasi Data (Data Visualization)](#15-visualisasi-data-data-visualization)
- [16. Analisis Statistik Excel (Excel Statistical Analysis)](#16-analisis-statistik-excel-excel-statistical-analysis)
- [17. Pengujian dan Validasi (Testing and Validation)](#17-pengujian-dan-validasi-testing-and-validation)
- [18. Pembahasan Teknis (Technical Discussion)](#18-pembahasan-teknis-technical-discussion)
- [19. Keterbatasan Penelitian (Research Limitations)](#19-keterbatasan-penelitian-research-limitations)
- [20. Kesimpulan (Conclusion)](#20-kesimpulan-conclusion)
- [21. Daftar Luaran Proyek (Deliverables)](#21-daftar-luaran-proyek-deliverables)
- [22. Referensi (References)](#22-referensi-references)
- [23. Apresiasi (Acknowledgements)](#23-apresiasi-acknowledgements)

---

## 1. Ringkasan Proyek (Project Overview)

Dalam rekayasa sistem berbasis *machine learning* (ML), pemilihan algoritma klasifikasi tidak cukup hanya mempertimbangkan akurasi prediksi, tetapi juga harus memperhitungkan **kecepatan inferensi** (*inference latency*) serta **konsistensi performa** lintas pembagian data. Pada ranah Teknik Informatika, sistem layanan medis, triase pasien, maupun aplikasi berbasis *real-time* membutuhkan model yang responsif dengan waktu prediksi yang stabil serta terukur secara empiris.

**Statistik** menyediakan kerangka kerja objektif untuk membedakan apakah perbedaan kinerja yang teramati antara dua algoritma merupakan perbedaan sistematis yang signifikan secara statistik atau sekadar fluktuasi acak akibat variasi sampel uji. Penelitian ini mengintegrasikan dua disiplin tersebut melalui eksperimen *benchmarking* terstruktur terhadap dua model klasifikasi fundamental dengan paradigma komputasi yang bertolak belakang:

1. **Decision Tree (`DecisionTreeClassifier`) — *Eager Learner***: Membangun struktur pohon keputusan berbasis aturan pemisahan fitur pada fase pelatihan (`.fit()`). Saat fase inferensi (`.predict()`), data uji hanya perlu menelusuri percabangan pohon hingga mencapai simpul daun (*leaf node*), sehingga kompleksitas waktu inferensi sangat ringan.
2. **K-Nearest Neighbors (`KNeighborsClassifier`) — *Lazy Learner***: Tidak membentuk fungsi keputusan eksplisit saat pelatihan, melainkan menyimpan seluruh data latih yang telah diskalakan dan menghitung jarak (secara bawaan jarak Minkowski/Euclidean dengan $k = 5$) terhadap seluruh titik latih setiap kali melakukan prediksi.

Melalui rancangan *Repeated Stratified K-Fold Cross-Validation* (`3 repeat × 10 fold = 30` pasangan pengukuran) pada sampel **3.000 observasi Healthcare Dataset**, proyek ini mengevaluasi kedua model secara berpasangan (*paired design*) pada data latih dan data uji yang identik. Alur penelitian dibagi ke dalam tiga modul terpadu yang dikerjakan secara berurutan oleh tiga anggota kelompok: (1) perancangan dan eksekusi *benchmark*, (2) pembersihan data dan analisis deskriptif, serta (3) pengujian asumsi dan analisis inferensial.

---

## 2. Tujuan Penelitian (Research Objectives)

Tujuan penelitian disusun dari dua perspektif yang saling melengkapi:

### A. Perspektif Komputasi (Rekayasa Sistem & Machine Learning)
1. Merancang *pipeline* eksperimen *benchmarking* yang terisolasi dari kebocoran data (*data leakage*) dengan menempatkan `StandardScaler` di dalam `sklearn.pipeline.Pipeline` pada setiap *fold*.
2. Mengukur waktu inferensi (`.predict(X_test)`) dalam satuan **milidetik (ms)** dengan presisi tinggi (`time.perf_counter()`), disertai *warm-up pass* dan penonaktifan sementara *Garbage Collector* (`gc.disable()`).
3. Membandingkan rasio waktu inferensi, persentase pengurangan latensi, serta akurasi klasifikasi antara **Decision Tree** dan **KNN** pada kondisi pembagian data yang identik.
4. Menyediakan perangkat lunak modular, teruji (*unit tested*), dan terdokumentasi agar eksperimen dapat direproduksi secara penuh.

### B. Perspektif Statistik (Deskriptif & Inferensial)
1. Memvalidasi integritas struktural data hasil *benchmark* (kelengkapan 30 pasangan `Run_ID`/`Repeat`/`Fold`, tipe numerik, rentang validitas, deteksi duplikasi, dan penandaan *outlier* menggunakan pagar Tukey $1{,}5 \times \text{IQR}$).
2. Menggambarkan distribusi performa masing-masing model dan selisih berpasangannya ($\text{KNN} - \text{DT}$) melalui ukuran pemusatan, penyebaran, *coefficient of variation* (CV), *skewness*, *excess kurtosis*, serta analisis per *repeat*.
3. Menguji asumsi normalitas selisih berpasangan menggunakan **uji Shapiro-Wilk** (serta pemeriksaan eksploratori Levene).
4. Menguji signifikansi perbedaan rata-rata waktu inferensi dan akurasi klasifikasi menggunakan **Two-tailed Paired t-test** ($\alpha = 0{,}05$) lengkap dengan koreksi **Holm-Bonferroni**, interval kepercayaan 95%, serta ukuran efek **Cohen's $d_z$**.
5. Melakukan **analisis sensitivitas** menggunakan uji non-parametrik **Wilcoxon Signed-Rank** dan pendekatan heuristik **Corrected Resampled t-test** guna mengantisipasi ketergantungan antar-*fold* pada *repeated cross-validation*.

---

## 3. Rumusan Masalah (Research Questions)

1. **Perbedaan Waktu Inferensi:** Apakah terdapat perbedaan yang signifikan secara statistik dan praktis pada waktu inferensi (ms) antara model Decision Tree dan K-Nearest Neighbors saat diuji pada *split* data Healthcare yang berpasangan?
2. **Perbedaan Akurasi Klasifikasi:** Apakah terdapat perbedaan yang signifikan pada tingkat akurasi klasifikasi (%) antara Decision Tree dan K-Nearest Neighbors pada dataset Healthcare 3 kelas?
3. **Konsistensi Performa:** Seberapa konsisten waktu inferensi dan akurasi masing-masing model di seluruh 30 putaran validasi silang dan di antara ketiga *repeat* (Repeat 1, Repeat 2, Repeat 3)?
4. **Variabilitas & Outlier:** Bagaimana karakteristik penyebaran data (SD, varians, IQR, CV) serta apakah terdapat observasi *outlier* pada metrik latensi, akurasi, maupun selisih berpasangannya?
5. **Trade-off Kecepatan dan Akurasi:** Bagaimana *trade-off* antara kecepatan inferensi dan capaian akurasi kedua model, serta apa implikasinya bagi pemilihan model dalam implementasi sistem komputasi?

---

## 4. Anggota Kelompok dan Kontribusi (Team Members and Contributions)

> [!NOTE]
> Nama lengkap formal dan Nomor Induk Mahasiswa (NIM) tidak tercantum di dalam file kode maupun metadata dokumen pada repository saat ini, sehingga kolom Nama dan NIM menggunakan *placeholder* resmi tanpa mengarang identitas. Akun kontributor Git yang tercatat pada riwayat *commit* repository dicantumkan sebagai referensi jejak pengerjaan.

| Peran | Nama Lengkap | NIM | Akun GitHub Tercatat | Posisi / Peran Teknis | Tanggung Jawab & Kontribusi Utama |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Anggota 1** | `[Nama Lengkap Anggota 1]` | `[NIM Anggota 1]` | `muhammadrafiq1407-dot` | **System & Benchmarking Engineer** | Persiapan & validasi dataset Healthcare (`3.000` baris); perancangan *pipeline* `DecisionTree` & `KNN`; implementasi `RepeatedStratifiedKFold` (`3×10`); pengukuran latensi (`time.perf_counter()`, `gc.disable()`) dan akurasi; pencatatan spesifikasi hardware/software; protokol eksperimen; penyerahan `raw_benchmark_results.csv` ke Anggota 2. |
| **Anggota 2** | `[Nama Lengkap Anggota 2]` | `[NIM Anggota 2]` | `faatimazzara` | **Data Management & Descriptive Analyst** | Validasi dan pembersihan data hasil *benchmark* (tanpa imputasi/penghapusan *outlier*); pemeriksaan *missing value* & duplikasi; penghitungan statistik deskriptif menyeluruh (mean, median, min, max, range, varians, SD, Q1/Q3, IQR, CV, *skewness*, *kurtosis*); analisis per *repeat* dan selisih berpasangan; pembuatan tabel distribusi frekuensi, boxplot, dan Q-Q plot; *unit testing* (8 uji); penyerahan data bersih ke Anggota 3. |
| **Anggota 3** | `[Nama Lengkap Anggota 3]` | `[NIM Anggota 3]` | `reysapriatna-coder` | **Inferential Statistical Analyst** | Validasi data berpasangan & pelacakan kualitas sumber; perumusan $H_0$/$H_1$ ($\alpha = 0{,}05$); uji asumsi (Shapiro-Wilk, pagar Tukey, Levene eksploratori, Q-Q plot selisih); *Two-tailed Paired t-test*, SE, df, $t_{\text{hitung}}$, $t_{\text{kritis}}$, *p-value*, CI 95%, Cohen's $d_z$, koreksi Holm; analisis sensitivitas (Wilcoxon Signed-Rank & Corrected Resampled *t-test*); analisis konsistensi antar-*repeat*; interpretasi statistik & teknis; *unit testing* (13 uji). |

---

## 5. Deskripsi Dataset (Dataset Description)

Penelitian ini melibatkan **dua tingkat dataset yang berbeda peran** dan tidak boleh tertukar: (1) **Dataset Healthcare** sebagai data masukan pelatihan dan pengujian model ML, serta (2) **Dataset Hasil Benchmark** sebagai data observasi berpasangan untuk analisis statistik.

### A. Dataset Machine Learning — Healthcare Dataset (`3.000` Observasi)

- **File di Repository:** [`Anggota 1/Healthcare_Dataset_Sample_3000.csv`](Anggota%201/Healthcare_Dataset_Sample_3000.csv)
- **Sumber Asli:** [Kaggle — Healthcare Dataset (`prasad22/healthcare-dataset`)](https://www.kaggle.com/datasets/prasad22/healthcare-dataset)
- **Format CSV:** Pemisah titik koma (`;`), pemisah desimal koma (`,`), *encoding* `utf-8-sig`.
- **Dimensi & Integritas:** `3.000` baris observasi × `32` kolom (`31` fitur prediktor numerik + `1` variabel target `Test_Results_Target`), dengan **`0` *missing values*** dan **`0` baris duplikat**.
- **Variabel Target (`Test_Results_Target`):** Klasifikasi multikelas berisi 3 kelas seimbang sempurna, masing-masing berjumlah tepat **`1.000` observasi** (`0`: 1.000, `1`: 1.000, `2`: 1.000).

<details>
<summary><strong>Rincian 32 Atribut pada Healthcare_Dataset_Sample_3000.csv (Klik untuk membuka)</strong></summary>

| Kelompok Atribut | Jumlah Kolom | Nama Kolom | Tipe / Skala Data | Statistik Ringkas Terobservasi |
| :--- | :---: | :--- | :--- | :--- |
| **Demografi & Klinis Kontinu/Diskret** | 4 | `Age`, `Gender`, `Billing Amount`, `Length_of_Stay` | Numerik (`int64` / `float64`) | `Age`: 13–88 (mean 51,52); `Gender`: biner 0/1; `Billing Amount`: 53,26–190.021,48 (mean 26.181,66); `Length_of_Stay`: 1–30 hari (mean 15,51) |
| **Golongan Darah (*One-Hot*)** | 8 | `Blood Type_A+`, `A-`, `AB+`, `AB-`, `B+`, `B-`, `O+`, `O-` | Biner (`0` / `1`) | 8 indikator biner |
| **Kondisi Medis (*One-Hot*)** | 6 | `Medical Condition_Arthritis`, `Asthma`, `Cancer`, `Diabetes`, `Hypertension`, `Obesity` | Biner (`0` / `1`) | 6 indikator biner |
| **Penyedia Asuransi (*One-Hot*)** | 5 | `Insurance Provider_Aetna`, `Blue Cross`, `Cigna`, `Medicare`, `UnitedHealthcare` | Biner (`0` / `1`) | 5 indikator biner |
| **Tipe Admisi (*One-Hot*)** | 3 | `Admission Type_Elective`, `Emergency`, `Urgent` | Biner (`0` / `1`) | 3 indikator biner |
| **Pengobatan (*One-Hot*)** | 5 | `Medication_Aspirin`, `Ibuprofen`, `Lipitor`, `Paracetamol`, `Penicillin` | Biner (`0` / `1`) | 5 indikator biner |
| **Target Klasifikasi** | 1 | `Test_Results_Target` | Multikelas (`0`, `1`, `2`) | 1.000 observasi per kelas |

</details>

- **Preprocessing & Pembagian Data Pelatihan/Pengujian:**
  - Validasi struktural pada [`Anggota 1/preprocessing.py`](Anggota%201/preprocessing.py) memastikan jumlah baris `3.000`, kolom `32`, seluruh kolom bertipe numerik, dan `0` nilai kosong sebelum eksperimen dimulai.
  - Dataset dibagi menggunakan `RepeatedStratifiedKFold(n_splits=10, n_repeats=3, random_state=42)`. Pada setiap *fold*, **90% data (`2.700` baris)** digunakan untuk pelatihan (*training*) dan **10% data (`300` baris)** digunakan untuk pengujian (*testing*) dengan proporsi kelas target terjaga seimbang (masing-masing `100` baris per kelas pada set uji).
  - Penskalaan fitur menggunakan `StandardScaler()` ditempatkan di dalam `Pipeline` setiap model pada tiap *fold* sehingga parameter rata-rata dan simpangan baku hanya dipelajari dari `X_train` (mencegah *data leakage* dan menjaga kesetaraan skala jarak Euclidean bagi KNN).

### B. Dataset Hasil Benchmark (`30` Pasangan Pengukuran)

- **File Primer Asli:** [`Anggota 1/raw_benchmark_results.csv`](Anggota%201/raw_benchmark_results.csv) (`30` baris × `7` kolom, pemisah `,`, desimal `.`).
- **File Transkripsi Sementara (Provisional):** [`Anggota 2/2_benchmark_from_report_ROUNDED.csv`](Anggota%202/2_benchmark_from_report_ROUNDED.csv) dan [`Anggota 3/3_benchmark_from_member2_PROVISIONAL.csv`](Anggota%203/3_benchmark_from_member2_PROVISIONAL.csv).
- **Struktur 7 Kolom:**
  1. `Run_ID` (`1`–`30`): Indeks unik putaran eksperimen berpasangan.
  2. `Repeat` (`1`–`3`): Indeks pengulangan *cross-validation*.
  3. `Fold` (`1`–`10`): Indeks lipatan pada masing-masing *repeat*.
  4. `DT_Inference_ms`: Rata-rata waktu `.predict(X_test)` Decision Tree (ms).
  5. `KNN_Inference_ms`: Rata-rata waktu `.predict(X_test)` KNN (ms).
  6. `DT_Accuracy_pct`: Akurasi klasifikasi Decision Tree (%).
  7. `KNN_Accuracy_pct`: Akurasi klasifikasi KNN (%).

> [!WARNING]
> **Perbedaan Antar-File Sumber Benchmark:** Nilai akurasi (`DT_Accuracy_pct` dan `KNN_Accuracy_pct`) pada `Anggota 1/raw_benchmark_results.csv` dan `2_benchmark_from_report_ROUNDED.csv` identik (kecuali pembulatan 2 desimal pada file *provisional*) karena `random_state=42` bersifat deterministik. Namun, **nilai waktu inferensi (`DT_Inference_ms` dan `KNN_Inference_ms`) berbeda** karena `2_benchmark_from_report_ROUNDED.csv` disalin dari tabel laporan Word pada eksekusi awal (`2026-12-04 11:47:25`), sedangkan `Anggota 1/raw_benchmark_results.csv` yang aktif di repository merupakan hasil eksekusi ulang pada `2026-12-04 14:17:42`.

### C. Dataset Mentah Referensi Topik 09 (`Data_mentah/`)

Sebagai pembaruan terbaru pada repository, ditambahkan direktori [`Data_mentah/`](Data_mentah) yang menyimpan dataset benchmark mentah Topik 09 beserta skrip konversinya ke skema 7 kolom standar proyek:

- **File Sumber Mentah:** [`Data_mentah/Topik09_ML.csv`](Data_mentah/Topik09_ML.csv) — `30` baris (`Fold` `1`–`30`) × `5` kolom (`Fold`, `KNN_Inferensi_ms`, `DecisionTree_Inferensi_ms`, `KNN_Akurasi_Persen`, `DecisionTree_Akurasi_Persen`), menggunakan pemisah titik koma (`;`), pemisah desimal koma (`,`), dan *encoding* `utf-8-sig`. Rentang akurasinya tinggi (`87,09%`–`97,50%`) dengan latensi DT `0,155`–`0,326 ms` dan KNN `2,657`–`3,713 ms`.
- **Skrip Konversi:** [`Data_mentah/convert_csv.py`](Data_mentah/convert_csv.py) — membaca `Topik09_ML.csv` menggunakan `pandas`, memetakan `Fold 1..30` menjadi pasangan terstruktur `Run_ID` (`1..30`), `Repeat` (`1..3` dengan rumus `((fold_num - 1) // 10) + 1`), dan `Fold` (`1..10` dengan rumus `((fold_num - 1) % 10) + 1`), lalu menstandarkan nama kolom serta format pemisah koma (`,`) dan desimal titik (`.`).
- **File Siap Analisis:** [`Data_mentah/hasil_data_mentah.csv`](Data_mentah/hasil_data_mentah.csv) — `30` baris × `7` kolom standar (`Run_ID,Repeat,Fold,DT_Inference_ms,KNN_Inference_ms,DT_Accuracy_pct,KNN_Accuracy_pct`) sehingga dapat langsung dijadikan argumen `--input` pada pipeline [`Anggota 2/2_main.py`](Anggota%202/2_main.py) dan [`Anggota 3/3_main.py`](Anggota%203/3_main.py).

---

## 6. Alur Kerja Penelitian (Research Workflow)

Diagram berikut memetakan alur pengolahan data ujung-ke-ujung (*end-to-end*) serta pembagian tanggung jawab antara **Anggota 1**, **Anggota 2**, dan **Anggota 3**:

```mermaid
flowchart TD
    subgraph A1["Anggota 1 — System & Benchmarking Engineer"]
        N1["Healthcare Dataset (3.000 baris, 32 kolom)"]
        N2["Data Preprocessing & Validasi (preprocessing.py)"]
        N3["Pipeline Decision Tree & KNN (StandardScaler + Classifier)"]
        N4["RepeatedStratifiedKFold (3 Repeat x 10 Fold = 30 Pasangan)"]
        N5["Benchmarking Anggota 1 (Warm-up, gc.disable, perf_counter)"]
        N6["Raw Benchmark CSV (raw_benchmark_results.csv) & Specs MD"]
        N1 --> N2 --> N3 --> N4 --> N5 --> N6
    end

    subgraph A2["Anggota 2 — Data Management & Descriptive Analyst"]
        N7["Data Cleaning & Validasi Anggota 2 (2_data_cleaning.py)"]
        N8["Descriptive Statistics, Outlier Tukey & Distribusi"]
        N9["Cleaned Benchmark CSV (2_cleaned_benchmark_results.csv) + 10 CSV Analisis"]
        N7 --> N8 --> N9
    end

    subgraph A3["Anggota 3 — Inferential Statistical Analyst"]
        N10["Inferential Analysis & Validasi Anggota 3 (3_data_validation.py)"]
        N11["Uji Asumsi & Hipotesis (Shapiro-Wilk, Paired t-test, Holm, Cohen dz)"]
        N12["Analisis Sensitivitas (Wilcoxon & Corrected Resampled t-test)"]
        N13["Technical Interpretation (3_interpretation.py)"]
        N14["Final Conclusion (Latensi Signifikan, Akurasi Tidak Signifikan)"]
        N10 --> N11 --> N12 --> N13 --> N14
    end

    N6 -- "Serah terima CSV benchmark" --> N7
    N9 -- "Serah terima data bersih berpasangan" --> N10
```

---

## 7. Metodologi Eksperimen (Experimental Methodology)

### A. Rancangan Eksperimen & Parameter Model

Seluruh parameter eksperimen dikelola secara terpusat pada [`Anggota 1/experiment_configuration.json`](Anggota%201/experiment_configuration.json):

| Parameter | Konfigurasi | Penjelasan |
| :--- | :--- | :--- |
| **Skema Validasi** | `RepeatedStratifiedKFold` (`n_splits=10`, `n_repeats=3`, `random_state=42`) | Menghasilkan `30` pasangan evaluasi terstratifikasi |
| **Pipeline Model 1 (Decision Tree)** | `Pipeline([("scaler", StandardScaler()), ("clf", DecisionTreeClassifier(random_state=42))])` | *Eager learner* berbasis pohon keputusan; parameter `random_state=42` untuk reproduktibilitas |
| **Pipeline Model 2 (KNN)** | `Pipeline([("scaler", StandardScaler()), ("clf", KNeighborsClassifier(n_neighbors=5))])` | *Lazy learner* berbasis jarak Euclidean dengan $k=5$ tetangga terdekat |
| **Pengulangan Inferensi / Fold** | `inference_repeats_per_fold = 20` | `.predict(X_test)` dipanggil 20 kali berturut-turut lalu dirata-ratakan |
| **Satuan Pengukuran** | Waktu inferensi: **milidetik (ms)**; Akurasi: **persen (%)** | Akurasi dihitung sebagai `accuracy_score(y_test, y_pred) * 100.0` |

### B. Kontrol Lingkungan & Pengukuran Presisi Tinggi

Mengacu pada [`Anggota 1/experiment_protocol.md`](Anggota%201/experiment_protocol.md) dan implementasi di [`Anggota 1/benchmark.py`](Anggota%201/benchmark.py):
1. **Kontrol OS & Perangkat Keras:** Laptop terhubung ke adaptor daya (*charger*), mode daya Windows diatur ke *Best Performance*, serta aplikasi berat ditutup untuk meminimalkan *thermal throttling* dan fluktuasi CPU.
2. **Warm-up Pass (`run_warmup`):** Sebelum putaran pencatatan dimulai, skrip melakukan satu kali `.fit()` dan `.predict()` pada *fold* pertama untuk menstabilkan *cache* CPU dan inisialisasi pustaka numerik.
3. **Isolasi Garbage Collector:** `gc.disable()` dipanggil tepat sebelum pengukuran `.predict(X_test)` dan dipulihkan melalui blok `try ... finally: gc.enable()` agar jeda pengumpulan sampah memori Python tidak mencemari latensi inferensi.
4. **Timer Monotonik Presisi Tinggi:** Pengukuran waktu memakai `time.perf_counter()`, kemudian dihitung rata-rata per panggilan:
   $$\text{Latensi (ms)} = \left(\frac{t_{\text{akhir}} - t_{\text{awal}}}{20}\right) \times 1000$$
5. **Pencatatan Spesifikasi Otomatis:** Setiap eksekusi `benchmark.py` memperbarui [`Anggota 1/hardware_software_specs.md`](Anggota%201/hardware_software_specs.md) menggunakan `platform`, `winreg`, dan `psutil`.

### C. Spesifikasi Perangkat Keras & Perangkat Lunak Eksperimen

Berdasarkan catatan otomatis [`Anggota 1/hardware_software_specs.md`](Anggota%201/hardware_software_specs.md) pada eksekusi `2026-12-04 14:17:42 SE Asia Standard Time (UTC+0700)`:

| Komponen | Spesifikasi Tercatat |
| :--- | :--- |
| **Sistem Operasi & Arsitektur** | Windows 11 (AMD64) |
| **Prosesor (CPU)** | 13th Gen Intel(R) Core(TM) i7-13620H |
| **Core / Thread** | 10 Physical Cores / 16 Logical Threads |
| **Frekuensi CPU (Saat Eksekusi)** | 2400 MHz (Max: 2400 MHz) |
| **Total RAM** | 15.67 GB |
| **Versi Python & Pustaka** | Python `3.10.11` (CPython), `scikit-learn 1.7.2`, `pandas 2.3.3`, `numpy 2.2.6`, `psutil 7.2.2` |

### D. Alasan Penggunaan Pengujian Berpasangan (*Paired Testing*)

Pada setiap putaran `Run_ID` ($i = 1, \dots, 30$), baik Decision Tree maupun KNN dilatih pada subset `(X_train, y_train)` yang sama persis dan dievaluasi pada `(X_test, y_test)` yang identik. Karena kedua pengukuran berasal dari unit pembagian data yang sama (berpasangan dan berkorelasi), variabilitas antar-*fold* yang disebabkan oleh tingkat kesulitan sampel uji dapat dieliminasi dengan menganalisis selisih berpasangan $d_i = X_{\text{KNN}, i} - X_{\text{DT}, i}$ alih-alih uji dua sampel independen.

---

## 8. Struktur Repository (Repository Structure)

Berikut adalah struktur direktori proyek inti saat ini (berkas *bytecode* `__pycache__/*.pyc` telah dihapus dari pelacakan Git dan dikecualikan melalui [`.gitignore`](.gitignore), sedangkan direktori lingkungan virtual `venv/` tidak ditampilkan dalam *source tree* inti di bawah ini):

```text
UAS Statistik Kelompok 4/
├── .gitignore                                         # Aturan pengecualian venv/, __pycache__/, cache IDE, & log
├── README.md                                          # Dokumentasi utama terintegrasi (file ini)
├── requirements.txt                                   # Daftar pustaka Python: pandas, numpy, scikit-learn, psutil, scipy
│
├── Data_mentah/                                       # Dataset mentah referensi Topik 09 & skrip konversi standar
│   ├── Topik09_ML.csv                                 # Data mentah Topik 09 (30 baris, 5 kolom, pemisah ';', desimal ',')
│   ├── convert_csv.py                                 # Skrip konversi Topik09_ML.csv ke format 7 kolom standar proyek
│   └── hasil_data_mentah.csv                          # Output konversi (30 pasangan, 7 kolom standar, siap masuk Anggota 2 & 3)
│
├── Anggota 1/                                         # Modul System & Benchmarking Engineer
│   ├── Healthcare_Dataset_Sample_3000.csv             # Dataset Healthcare (3.000 baris, 32 kolom, pemisah ';', desimal ',')
│   ├── experiment_configuration.json                  # Konfigurasi terpusat eksperimen & hyperparameter model
│   ├── preprocessing.py                               # Loader & validasi integritas struktural dataset Healthcare
│   ├── models.py                                      # Factory Pipeline (StandardScaler + DecisionTree / KNN)
│   ├── benchmark.py                                   # Skrip utama 3x10 RepeatedStratifiedKFold benchmarking
│   ├── raw_benchmark_results.csv                      # Output primer 30 pasangan hasil benchmark (eksekusi 14:17:42)
│   ├── experiment_protocol.md                         # Protokol kontrol lingkungan & panduan serah terima
│   └── hardware_software_specs.md                     # Spesifikasi hardware/software yang dicatat otomatis
│
├── Anggota 2/                                         # Modul Data Management & Descriptive Analyst (awalan "2_")
│   ├── 2_benchmark_from_report_ROUNDED.csv            # Salinan sementara dari tabel laporan Word (pembulatan 4 & 2 desimal)
│   ├── 2_main.py                                      # Orkestrator pipeline pembersihan & analisis deskriptif
│   ├── 2_data_cleaning.py                             # Validasi tipe, pasangan, missing value, & duplikasi (tanpa imputasi)
│   ├── 2_descriptive_analysis.py                      # Statistik deskriptif, analisis per-repeat, & perbandingan model
│   ├── 2_outlier_analysis.py                          # Deteksi outlier pagar Tukey 1.5xIQR (status RETAIN)
│   ├── 2_distribution_analysis.py                     # Tabel numerik histogram (Sturges), boxplot, & Q-Q plot (tanpa PNG)
│   ├── 2_test_analysis.py                             # Unit test mandiri menggunakan fixture sintetis (8 test cases)
│   └── 2_results_PROVISIONAL/                         # Output CSV sementara (dihasilkan dari 2_benchmark_from_report_ROUNDED.csv)
│       ├── 2_cleaned_benchmark_results.csv            # 30 pasangan data bersih terurut (Repeat, Fold)
│       ├── 2_paired_differences.csv                   # Data berpasangan + selisih (KNN - DT) + Speed_Ratio
│       ├── 2_descriptive_statistics.csv               # Ringkasan 18 metrik statistik untuk 4 variabel & 2 selisih
│       ├── 2_statistics_by_repeat.csv                 # Ringkasan statistik deskriptif terpisah untuk Repeat 1, 2, 3
│       ├── 2_performance_comparison.csv               # Perbandingan head-to-head DT vs KNN & reduksi latensi
│       ├── 2_outlier_analysis.csv                     # Evaluasi pagar Tukey untuk 180 sel observasi (30 x 6 metrik)
│       ├── 2_flagged_outliers.csv                     # Daftar baris yang terflagging outlier (kosong pada data provisional)
│       ├── 2_histogram_distribution.csv               # Binning histogram (k = 6 kelas, aturan Sturges)
│       ├── 2_qqplot_data.csv                          # Kuantil teoretis normal vs observasi (180 titik)
│       ├── 2_boxplot_summary.csv                      # Ringkasan whisker & kuartil boxplot
│       └── 2_data_validation.csv                      # Log audit validasi, SHA-256 sumber, & peringatan provisional
│
└── Anggota 3/                                         # Modul Inferential Statistical Analyst (awalan "3_")
    ├── 3_benchmark_from_member2_PROVISIONAL.csv       # Input sementara yang diterima dari Anggota 2
    ├── 3_main.py                                      # Orkestrator pengujian asumsi, paired t-test, & sensitivitas
    ├── 3_data_validation.py                           # Validasi pasangan, pelacakan kualitas sumber & SHA-256
    ├── 3_assumption_analysis.py                       # Uji Shapiro-Wilk, pagar Tukey selisih, Levene eksploratori, & Q-Q
    ├── 3_paired_t_test.py                             # Two-tailed Paired t-test, CI 95%, Cohen's dz, & koreksi Holm
    ├── 3_sensitivity_analysis.py                      # Wilcoxon Signed-Rank, Corrected Resampled t-test, & per-repeat
    ├── 3_interpretation.py                            # Sintesis keputusan statistik, makna praktis, & batasan CV
    ├── 3_test_analysis.py                             # Unit test mandiri menggunakan fixture sintetis (13 test cases)
    └── 3_results_PROVISIONAL/                         # Output CSV sementara (dihasilkan dari 3_benchmark_from_member2_PROVISIONAL.csv)
        ├── 3_paired_input.csv                         # 30 pasangan input + selisih KNN - DT
        ├── 3_data_validation.csv                      # Log audit validasi, SHA-256, alpha, & status independensi
        ├── 3_assumption_tests.csv                     # Hasil Shapiro-Wilk, skewness, kurtosis, Tukey, & Levene
        ├── 3_difference_outliers.csv                  # Audit outlier selisih untuk 60 observasi (30 x 2 metrik)
        ├── 3_qqplot_data.csv                          # Data kuantil normal vs selisih observasi (60 titik)
        ├── 3_paired_t_test.csv                        # Hasil uji utama paired t-test, Holm p-value, & verifikasi SciPy
        ├── 3_effect_size_ci.csv                       # Effect size Cohen's dz, rasio mean, & CI 95% nominal
        ├── 3_sensitivity_tests.csv                    # Hasil Wilcoxon Signed-Rank & Corrected Resampled t-test
        ├── 3_repeat_consistency.csv                   # Ringkasan selisih berpasangan per Repeat (1, 2, 3)
        └── 3_interpretation.csv                       # Ringkasan keputusan nominal, praktis, & keterbatasan
```

---

## 9. Stack Teknologi (Technology Stack)

| Teknologi / Pustaka | Versi Tercatat | Peran dalam Penelitian |
| :--- | :--- | :--- |
| **Python (CPython)** | `3.10.11` | Bahasa pemrograman utama seluruh modul *benchmarking*, pembersihan data, statistik, dan *unit testing* |
| **scikit-learn** | `1.7.2` | Implementasi `Pipeline`, `StandardScaler`, `DecisionTreeClassifier`, `KNeighborsClassifier`, `RepeatedStratifiedKFold`, dan `accuracy_score` |
| **pandas** | `2.3.3` | Manipulasi DataFrame, pembacaan/penulisan CSV, agregasi per-*repeat*, dan penghitungan statistik deskriptif (`skew`, `kurt`, `quantile`) |
| **NumPy** | `2.2.6` | Komputasi vektor numerik, pembentukan *bin* histogram, aritmetika kuantil, serta validasi `np.isfinite` |
| **SciPy (`scipy.stats`)** | Tercantum di `requirements.txt` | Uji normalitas `shapiro`, kuantil normal `probplot`, uji `levene`, distribusi-$t$ (`t.ppf`, `t.sf`), verifikasi `ttest_rel`, serta `wilcoxon` |
| **psutil** | `7.2.2` | Pengambilan jumlah *physical cores*, *logical threads*, frekuensi CPU, dan kapasitas RAM pada `hardware_software_specs.md` |
| **unittest & hashlib** | *Python Standard Library* | Pengujian unit otomatis (total 21 kasus uji di Anggota 2 & 3) serta pelacakan integritas file input via SHA-256 |
| **Microsoft Excel** | — | Alat perhitungan statistik independen yang direncanakan dalam alur proyek (catatan status file Excel dijelaskan pada [Bagian 16](#16-analisis-statistik-excel-excel-statistical-analysis)) |

---

## 10. Instalasi dan Pengaturan (Installation and Setup)

Ikuti langkah berikut menggunakan **Windows PowerShell** untuk menyiapkan lingkungan eksekusi secara bersih dari awal:

1. **Clone repository GitHub:**
   ```powershell
   git clone https://github.com/muhammadrafiq1407-dot/dt-knn-inference-benchmark.git
   ```

2. **Masuk ke direktori root repository:**
   ```powershell
   cd dt-knn-inference-benchmark
   ```

3. **Periksa versi Python yang terpasang (disarankan Python 3.10+):**
   ```powershell
   python --version
   ```

4. **Buat *virtual environment* baru (`venv`):**
   ```powershell
   python -m venv venv
   ```

5. **Aktifkan *virtual environment* di Windows PowerShell:**
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```
   *(Jika eksekusi skrip dibatasi oleh kebijakan PowerShell lokal, jalankan terlebih dahulu `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` pada sesi terminal tersebut.)*

6. **Instal seluruh pustaka yang dibutuhkan dari [`requirements.txt`](requirements.txt):**
   ```powershell
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

7. **Verifikasi instalasi seluruh pustaka inti:**
   ```powershell
   python -c "import pandas, numpy, sklearn, scipy, psutil; print('pandas:', pandas.__version__, '| numpy:', numpy.__version__, '| sklearn:', sklearn.__version__, '| scipy:', scipy.__version__, '| psutil:', psutil.__version__)"
   ```

> [!CAUTION]
> **Jangan memindahkan folder `venv/` antarperangkat atau mengunggahnya ke GitHub.** *Virtual environment* menyimpan jalur absolut sistem (*hardcoded paths*) dan biner spesifik OS/arsitektur yang tidak portabel. Repository ini telah menuliskan `venv/`, `.venv/`, dan `env/` di dalam [`.gitignore`](.gitignore) agar tidak ikut terunggah.

---

## 11. Cara Menjalankan Program (How to Run)

Seluruh tahapan proyek dijalankan secara berurutan dari **Anggota 1 → Anggota 2 → Anggota 3** dengan kondisi *virtual environment* aktif.

### Tahap 1 — Menjalankan Benchmark (Anggota 1)

- **Lokasi eksekusi:** Folder `Anggota 1` (atau dari *root* dengan mengarahkan skrip ke `Anggota 1/benchmark.py`).
- **Input yang dibutuhkan:** [`Anggota 1/Healthcare_Dataset_Sample_3000.csv`](Anggota%201/Healthcare_Dataset_Sample_3000.csv) dan [`Anggota 1/experiment_configuration.json`](Anggota%201/experiment_configuration.json).
- **Perintah PowerShell:**
  ```powershell
  cd "Anggota 1"
  python benchmark.py
  cd ..
  ```
- **Output yang dihasilkan di `Anggota 1/`:**
  - `raw_benchmark_results.csv` (30 pasangan pengukuran latensi & akurasi)
  - `hardware_software_specs.md` (terperbarui otomatis dengan *timestamp* dan spesifikasi sistem saat eksekusi)

> [!TIP]
> Sesuai [`Anggota 1/experiment_protocol.md`](Anggota%201/experiment_protocol.md), pastikan laptop terhubung ke *charger*, Windows Power Mode disetel ke *Best Performance*, dan aplikasi berat ditutup sebelum menjalankan `benchmark.py`.

### Tahap 2 — Menjalankan Pengolahan Data & Statistik Deskriptif (Anggota 2)

- **Lokasi eksekusi:** Folder `Anggota 2`.
- **Input yang dibutuhkan:** File CSV benchmark asli `../Anggota 1/raw_benchmark_results.csv` (jika `--input` tidak diberikan, `2_main.py` hanya mencari `raw_benchmark_results.csv` di *working directory* / `Anggota 2/` / *root*, lalu jatuh ke `2_benchmark_from_report_ROUNDED.csv` dan membuat folder `2_results_PROVISIONAL/`).
- **Perintah PowerShell (menggunakan CSV benchmark asli dari Anggota 1):**
  ```powershell
  cd "Anggota 2"
  python 2_main.py --input "../Anggota 1/raw_benchmark_results.csv" --output "2_results"
  ```
- **Menjalankan *unit testing* Anggota 2:**
  ```powershell
  python 2_test_analysis.py
  cd ..
  ```
- **Output yang dihasilkan di `Anggota 2/2_results/`:** 11 file CSV (`2_cleaned_benchmark_results.csv`, `2_paired_differences.csv`, `2_descriptive_statistics.csv`, `2_statistics_by_repeat.csv`, `2_performance_comparison.csv`, `2_outlier_analysis.csv`, `2_flagged_outliers.csv`, `2_histogram_distribution.csv`, `2_qqplot_data.csv`, `2_boxplot_summary.csv`, `2_data_validation.csv`).

### Tahap 3 — Menjalankan Pengujian Hipotesis Inferensial (Anggota 3)

- **Lokasi eksekusi:** Folder `Anggota 3`.
- **Input yang dibutuhkan:** CSV bersih keluaran Anggota 2 (`../Anggota 2/2_results/2_cleaned_benchmark_results.csv`). Gunakan flag `--source-quality original` **hanya** apabila input berasal dari benchmark asli Anggota 1 (bukan transkripsi laporan yang dibulatkan).
- **Perintah PowerShell:**
  ```powershell
  cd "Anggota 3"
  python 3_main.py --input "../Anggota 2/2_results/2_cleaned_benchmark_results.csv" --output "3_results" --alpha 0.05 --source-quality original
  ```
- **Menjalankan *unit testing* Anggota 3:**
  ```powershell
  python 3_test_analysis.py
  cd ..
  ```
- **Output yang dihasilkan di `Anggota 3/3_results/`:** 10 file CSV (`3_paired_input.csv`, `3_data_validation.csv`, `3_assumption_tests.csv`, `3_difference_outliers.csv`, `3_qqplot_data.csv`, `3_paired_t_test.csv`, `3_effect_size_ci.csv`, `3_sensitivity_tests.csv`, `3_repeat_consistency.csv`, `3_interpretation.csv`).

### Tahap Opsional — Konversi & Analisis Dataset Mentah Topik 09 (`Data_mentah/`)

Apabila ingin mereproduksi konversi data mentah Topik 09 ([`Data_mentah/Topik09_ML.csv`](Data_mentah/Topik09_ML.csv)) dan menganalisisnya menggunakan pipeline Anggota 2 dan Anggota 3:

1. **Konversi `Topik09_ML.csv` ke format 7 kolom standar:**
   ```powershell
   cd "Data_mentah"
   python convert_csv.py
   cd ..
   ```
   Output: [`Data_mentah/hasil_data_mentah.csv`](Data_mentah/hasil_data_mentah.csv) (`30` baris).

2. **Jalankan pipeline Anggota 2 & Anggota 3 terhadap `hasil_data_mentah.csv`:**
   ```powershell
   cd "Anggota 2"
   python 2_main.py --input "../Data_mentah/hasil_data_mentah.csv" --output "2_results_data_mentah"
   cd "../Anggota 3"
   python 3_main.py --input "../Anggota 2/2_results_data_mentah/2_cleaned_benchmark_results.csv" --output "3_results_data_mentah" --alpha 0.05 --source-quality original
   cd ..
   ```

---

## 12. Metode dan Rumus Statistik (Statistical Methods and Formulas)

Seluruh rumus berikut diimplementasikan secara eksplisit pada modul Python Anggota 2 dan Anggota 3 dengan $n = 30$ pasangan observasi:

### A. Statistik Deskriptif & Eksplorasi (Anggota 2)

1. **Rata-rata Sampel (*Sample Mean*):** Mengukur pusat distribusi performa model.
   $$\bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i$$

2. **Median:** Nilai tengah setelah data diurutkan $x_{(1)} \le x_{(2)} \le \dots \le x_{(n)}$; untuk $n = 30$ (genap):
   $$\text{Median} = \frac{x_{(n/2)} + x_{(n/2 + 1)}}{2}$$

3. **Varians Sampel (*Sample Variance*) & Simpangan Baku Sampel (*Sample SD*, $\text{ddof} = 1$):** Mengukur tingkat sebaran nilai terhadap rata-rata dengan koreksi derajat kebebasan $n - 1$.
   $$s^2 = \frac{1}{n - 1} \sum_{i=1}^{n} (x_i - \bar{x})^2, \qquad s = \sqrt{s^2}$$

4. **Interquartile Range (IQR) & Pagar Tukey (*Outlier Fences*):** Mengukur sebaran 50% tengah data (kuartil inklusif `interpolation='linear'`) dan menandai observasi ekstrem tanpa menghapusnya.
   $$\text{IQR} = Q_3 - Q_1$$
   $$\text{Lower Fence} = Q_1 - 1{,}5 \times \text{IQR}, \qquad \text{Upper Fence} = Q_3 + 1{,}5 \times \text{IQR}$$

5. **Coefficient of Variation (CV):** Mengukur variabilitas relatif terhadap rata-rata pada metrik berskala rasio positif ($\bar{x} > 0$, tidak dihitung untuk selisih bertanda).
   $$\text{CV}(\%) = \left(\frac{s}{\bar{x}}\right) \times 100\%$$

6. **Perbandingan Kecepatan Relatif (Rasio Waktu Inferensi & Persentase Pengurangan Latensi):**
   $$\text{Rasio Waktu} = \frac{\bar{x}_{\text{KNN}}}{\bar{x}_{\text{DT}}}, \qquad \text{Reduksi Latensi DT}(\%) = \left(\frac{\bar{x}_{\text{KNN}} - \bar{x}_{\text{DT}}}{\bar{x}_{\text{KNN}}}\right) \times 100\%$$

### B. Statistik Inferensial Berpasangan & Analisis Sensitivitas (Anggota 3)

1. **Selisih Berpasangan (*Paired Difference*, arah $\text{KNN} - \text{DT}$):**
   $$d_i = X_{\text{KNN}, i} - X_{\text{DT}, i}, \qquad i = 1, 2, \dots, n$$
   $$\bar{d} = \frac{1}{n} \sum_{i=1}^{n} d_i, \qquad s_d = \sqrt{\frac{1}{n - 1} \sum_{i=1}^{n} (d_i - \bar{d})^2}$$

2. **Standard Error (SE) dari Rata-rata Selisih:**
   $$SE_{\bar{d}} = \frac{s_d}{\sqrt{n}}$$

3. **Rumusan Hipotesis Dua Arah (*Two-tailed*) pada Taraf Signifikansi $\alpha = 0{,}05$:**
   $$H_0: \mu_d = 0 \quad (\text{tidak terdapat perbedaan rata-rata antara KNN dan DT})$$
   $$H_1: \mu_d \neq 0 \quad (\text{terdapat perbedaan rata-rata antara KNN dan DT})$$

4. **Two-tailed Paired $t$-Test:** Dengan derajat kebebasan $df = n - 1 = 29$:
   $$t_{\text{hitung}} = \frac{\bar{d}}{SE_{\bar{d}}} = \frac{\bar{d}}{s_d / \sqrt{n}}$$
   $$p = 2 \cdot P(T_{df} \ge |t_{\text{hitung}}|)$$
   Keputusan nominal: Tolak $H_0$ apabila $|t_{\text{hitung}}| > t_{\text{kritis}, \alpha/2, df}$ (ekuivalen dengan $p < \alpha$).

5. **Confidence Interval (CI) 95% Nominal untuk $\mu_d$:**
   $$\text{CI}_{95\%} = \bar{d} \pm t_{\alpha/2, \, df} \cdot SE_{\bar{d}}$$

6. **Effect Size (Cohen's $d_z$ untuk Desain Berpasangan):** Mengukur besar efek praktis dalam satuan simpangan baku selisih:
   $$d_z = \frac{\bar{d}}{s_d}$$

7. **Koreksi Holm-Bonferroni (*Multiple Testing Correction* untuk $m = 2$ Metrik):** Mengurutkan nilai $p_{(1)} \le p_{(2)}$ dengan penyesuaian step-down:
   $$p_{\text{Holm}, (j)} = \min\left(1, \, \max_{r \le j} \left[(m - r + 1) \cdot p_{(r)}\right]\right)$$

8. **Corrected Resampled $t$-Test (Analisis Sensitivitas Nadeau & Bengio):** Memperhitungkan rasio data uji terhadap data latih ($n_{\text{test}}/n_{\text{train}} = \frac{1}{k - 1} = \frac{1}{9}$ untuk $k = 10$ *fold*):
   $$SE_{\text{corr}} = s_d \sqrt{\frac{1}{n} + \frac{1}{k - 1}}, \qquad t_{\text{corr}} = \frac{\bar{d}}{SE_{\text{corr}}}$$

<details>
<summary><strong>Keterangan Simbol Matematis (Klik untuk membuka)</strong></summary>

- $n = 30$: Jumlah pasangan pengukuran berpasangan (`3 repeat × 10 fold`).
- $k = 10$: Jumlah *fold* pada validasi silang terstratifikasi.
- $x_i$: Nilai observasi pada putaran ke-$i$ untuk satu model dan satu metrik.
- $d_i$: Selisih berpasangan $\text{KNN} - \text{DT}$ pada putaran ke-$i$ (positif berarti KNN lebih tinggi/lebih lambat pada metrik waktu, atau lebih akurat pada metrik akurasi).
- $\bar{d}, s_d$: Rata-rata dan simpangan baku sampel dari vektor selisih $d$.
- $df = n - 1 = 29$: Derajat kebebasan distribusi-$t$ Student.
- $t_{\alpha/2, 29} \approx 2{,}045230$: Nilai kritis dua arah pada $\alpha = 0{,}05$.

</details>

---

## 13. Hasil Statistik Deskriptif (Descriptive Statistical Results)

### A. Hasil Utama — Berdasarkan CSV Benchmark Asli (`Anggota 1/raw_benchmark_results.csv`, Eksekusi 14:17:42)

Hasil berikut diperoleh dengan menjalankan skrip [`Anggota 2/2_main.py`](Anggota%202/2_main.py) secara langsung terhadap [`Anggota 1/raw_benchmark_results.csv`](Anggota%201/raw_benchmark_results.csv) ($N = 30$ pasangan):

| Metrik | Mean | Median | Sample SD | Sample Var | Min | Max | Range | Q1 | Q3 | IQR | Outliers | CV (%) | Skewness | Excess Kurtosis |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: |
| **DT_Inference_ms** | 1,0020 | 0,9115 | 0,2242 | 0,0503 | 0,6858 | 1,7625 | 1,0767 | 0,8506 | 1,1610 | 0,3105 | 1 (`HIGH`)* | 22,38% | 1,3706 | 3,0680 |
| **KNN_Inference_ms** | 10,8265 | 10,4824 | 1,3756 | 1,8922 | 8,2829 | 12,8486 | 4,5658 | 9,7427 | 12,2770 | 2,5343 | 0 | 12,71% | 0,0061 | -1,1502 |
| **DT_Accuracy_pct** | 33,5222 | 33,0000 | 3,6047 | 12,9937 | 28,6667 | 41,6667 | 13,0000 | 31,0000 | 35,5833 | 4,5833 | 0 | 10,75% | 0,7269 | -0,1156 |
| **KNN_Accuracy_pct** | 32,5556 | 33,0000 | 2,5541 | 6,5236 | 27,6667 | 36,6667 | 9,0000 | 30,4167 | 34,3333 | 3,9167 | 0 | 7,85% | -0,2364 | -0,8574 |
| **Inference_Diff (`KNN - DT`, ms)** | 9,8245 | 9,7207 | 1,3766 | 1,8949 | 7,2128 | 12,0122 | 4,7994 | 8,7939 | 10,8864 | 2,0925 | 0 | — | -0,0801 | -1,0516 |
| **Accuracy_Diff (`KNN - DT`, pp)** | -0,9667 | -0,5000 | 4,0997 | 16,8073 | -8,6667 | 7,0000 | 15,6667 | -3,3333 | 1,5833 | 4,9167 | 0 | — | -0,0512 | -0,1295 |

*\*Catatan Outlier:* Pada `DT_Inference_ms`, `Run_ID = 26` (Repeat 3, Fold 6) tercatat sebesar `1,76251 ms`, melampaui `Upper_Fence = 1,62674 ms` (`Lower_Fence = 0,38488 ms`) dan ditandai `HIGH` dengan kebijakan **`RETAIN`** (dipertahankan karena merupakan pengukuran valid eksekusi komputasi).

#### Perbandingan Head-to-Head & Ringkasan per-Repeat (Dari `raw_benchmark_results.csv`)

- **Kecepatan Inferensi:** Decision Tree lebih cepat pada **30 dari 30 pasangan (100%)** dengan `KNN/DT Mean Ratio = 10,8052×` dan **pengurangan latensi DT sebesar 90,75%** dibanding KNN (`1,0020 ms` vs `10,8265 ms`).
- **Akurasi Klasifikasi:** Decision Tree unggul pada **17 pasangan**, KNN unggul pada **13 pasangan** (`0` seri), dengan rata-rata selisih sangat kecil (`-0,9667 pp` atau DT unggul kurang dari 1 poin persentase).
- **Konsistensi Antar-Repeat:**
  - *Repeat 1:* Mean DT `0,9612 ms` (SD `0,1747 ms`) vs KNN `11,5156 ms` (SD `1,5021 ms`); Akurasi DT `33,50%` (SD `3,63 pp`) vs KNN `32,63%` (SD `2,77 pp`).
  - *Repeat 2:* Mean DT `0,9506 ms` (SD `0,1624 ms`) vs KNN `10,5107 ms` (SD `0,9243 ms`); Akurasi DT `34,03%` (SD `3,72 pp`) vs KNN `32,50%` (SD `2,18 pp`).
  - *Repeat 3:* Mean DT `1,0940 ms` (SD `0,3015 ms`) vs KNN `10,4533 ms` (SD `1,4810 ms`); Akurasi DT `33,03%` (SD `3,78 pp`) vs KNN `32,53%` (SD `2,93 pp`).

### B. Pembanding — Output `PROVISIONAL` yang Tersimpan Saat Ini (`Anggota 2/2_results_PROVISIONAL/`)

Sesuai prinsip transparansi audit, berikut adalah ringkasan nilai aktual yang tersimpan pada [`Anggota 2/2_results_PROVISIONAL/2_descriptive_statistics.csv`](Anggota%202/2_results_PROVISIONAL/2_descriptive_statistics.csv) dan [`Anggota 2/2_results_PROVISIONAL/2_performance_comparison.csv`](Anggota%202/2_results_PROVISIONAL/2_performance_comparison.csv) (berasal dari [`Anggota 2/2_benchmark_from_report_ROUNDED.csv`](Anggota%202/2_benchmark_from_report_ROUNDED.csv)):

<details>
<summary><strong>Tabel Pembanding Hasil PROVISIONAL Anggota 2 (Klik untuk membuka)</strong></summary>

| Metrik (`PROVISIONAL`) | Mean | Median | Sample SD | Min | Max | IQR | Outliers | CV (%) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: |
| **DT_Inference_ms** | 0,8910 | 0,8329 | 0,1886 | 0,6596 | 1,2132 | 0,3308 | 0 | 21,17% |
| **KNN_Inference_ms** | 10,6184 | 10,4024 | 1,4624 | 8,2468 | 13,8823 | 1,8409 | 0 | 13,77% |
| **DT_Accuracy_pct** | 33,5237 | 33,0000 | 3,6048 | 28,6700 | 41,6700 | 4,5850 | 0 | 10,75% |
| **KNN_Accuracy_pct** | 32,5560 | 33,0000 | 2,5545 | 27,6700 | 36,6700 | 3,9150 | 0 | 7,85% |
| **Inference_Diff (`KNN - DT`, ms)** | 9,7274 | 9,4455 | 1,5054 | 7,3730 | 13,1574 | 1,9149 | 0 | — |
| **Accuracy_Diff (`KNN - DT`, pp)** | -0,9677 | -0,5050 | 4,1003 | -8,6700 | 7,0000 | 4,9200 | 0 | — |

- Pada set `PROVISIONAL`: DT menang `30/30` pasangan inferensi (`Ratio = 11,9178×`, reduksi latensi `91,61%`) dan `17/30` pasangan akurasi (`KNN = 13/30`).
- Perbedaan utama dengan CSV asli `14:17:42`: rata-rata latensi DT lebih rendah (`0,8910 ms` vs `1,0020 ms`) tanpa *outlier* pada data *provisional*, sementara metrik akurasi identik hingga perbedaan pembulatan 2 desimal (`33,5237%` vs `33,5222%`).

</details>

### C. Pembanding Tambahan — Dataset Mentah Topik 09 (`Data_mentah/hasil_data_mentah.csv`)

Hasil berikut diperoleh dengan menjalankan [`Anggota 2/2_main.py`](Anggota%202/2_main.py) terhadap dataset hasil konversi [`Data_mentah/hasil_data_mentah.csv`](Data_mentah/hasil_data_mentah.csv) ($N = 30$ pasangan):

<details>
<summary><strong>Tabel Pembanding Hasil Statistik Deskriptif Data Mentah Topik 09 (Klik untuk membuka)</strong></summary>

| Metrik (`Data_mentah`) | Mean | Median | Sample SD | Min | Max | IQR | Outliers | CV (%) | Skewness | Excess Kurtosis |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: |
| **DT_Inference_ms** | 0,2373 | 0,2365 | 0,0440 | 0,1550 | 0,3260 | 0,0568 | 0 | 18,56% | 0,0010 | -0,5999 |
| **KNN_Inference_ms** | 3,3354 | 3,3715 | 0,2469 | 2,6570 | 3,7130 | 0,2285 | 2 (`LOW`)* | 7,40% | -0,8759 | 1,1940 |
| **DT_Accuracy_pct** | 93,2077 | 92,7100 | 2,7618 | 87,0900 | 97,5000 | 3,8950 | 0 | 2,96% | -0,1105 | -0,7254 |
| **KNN_Accuracy_pct** | 93,1870 | 93,5350 | 1,7302 | 88,9400 | 95,8400 | 2,0300 | 1 (`LOW`)* | 1,86% | -0,7867 | 0,0694 |
| **Inference_Diff (`KNN - DT`, ms)** | 3,0982 | 3,1030 | 0,2425 | 2,4100 | 3,5130 | 0,2400 | 2 (`LOW`)* | — | -0,7630 | 1,4478 |
| **Accuracy_Diff (`KNN - DT`, pp)** | -0,0207 | -0,4200 | 2,0820 | -3,2300 | 3,0100 | 3,7975 | 0 | — | 0,0597 | -1,5577 |

*\*Catatan Outlier:* Terdapat 5 penandaan `LOW` lintas metrik (seluruhnya berstatus **`RETAIN`**): `KNN_Inference_ms` pada `Run_ID = 2` (`2,800 ms`) & `Run_ID = 20` (`2,657 ms`), `KNN_Accuracy_pct` pada `Run_ID = 29` (`88,94%`), serta `Inference_Diff` pada `Run_ID = 2` (`2,602 ms`) & `Run_ID = 20` (`2,410 ms`).

- **Perbandingan Head-to-Head:** Decision Tree lebih cepat pada **30/30 pasangan (100%)** dengan `KNN/DT Mean Ratio = 14,0577×` dan **pengurangan latensi DT sebesar 92,89%** (`0,2373 ms` vs `3,3354 ms`). Pada akurasi, DT unggul pada **16 pasangan** dan KNN unggul pada **14 pasangan** (`0` seri), dengan selisih rata-rata mendekati nol (`-0,0207 pp`).
- **Konsistensi Antar-Repeat:** Repeat 1 (`DT 0,2371 ms` vs `KNN 3,3064 ms`; akurasi `93,91%` vs `93,16%`), Repeat 2 (`DT 0,2541 ms` vs `KNN 3,2257 ms`; akurasi `93,84%` vs `93,81%`), Repeat 3 (`DT 0,2206 ms` vs `KNN 3,4742 ms`; akurasi `91,87%` vs `92,60%`).

</details>

### D. Makna Hasil Deskriptif dalam Konteks Penelitian

1. **Kecepatan Inferensi:** Decision Tree beroperasi pada skala sub-milidetik hingga ~1 ms dengan rentang sangat sempit (`0,69–1,76 ms` pada eksperimen Healthcare dan `0,16–0,33 ms` pada `Data_mentah`), sedangkan KNN selalu berada jauh lebih lambat (`8,28–12,85 ms` pada Healthcare; `2,66–3,71 ms` pada `Data_mentah`). Secara praktis, Decision Tree jauh lebih cepat (`10,81×`–`14,06×`) dan lebih mudah diprediksi batas waktunya (*SD* `0,22 ms` vs `1,38 ms`), meskipun `CV` relatif DT (`22,38%`) terlihat lebih besar karena pembaginya (`Mean = 1,00 ms`) sangat kecil.
2. **Akurasi Klasifikasi:** Pada dataset Healthcare 3 kelas seimbang, rata-rata akurasi kedua model berkisar `32,56%–33,52%` (mendekati *baseline* acak `33,33%`), sementara pada dataset referensi `Data_mentah/Topik09_ML.csv` kedua model sama-sama mencapai akurasi tinggi (`~93,2%`). Pada kedua sumber data tersebut, selisih akurasi rata-rata antar-model sangat kecil dan simpangan baku akurasi KNN lebih rapat dibanding Decision Tree.

---

## 14. Hasil Statistik Inferensial (Inferential Statistical Results)

Pengujian hipotesis membedakan secara tegas antara **uji statistik utama** (*Two-tailed Paired t-test* dan koreksi Holm) dengan **analisis sensitivitas tambahan** (*Wilcoxon Signed-Rank* dan *Corrected Resampled t-test*). Karena *3×10 Repeated Stratified CV* menggunakan lipatan yang saling tumpang tindih pada dataset yang sama, seluruh nilai $p$ dan interval kepercayaan berstatus **nominal**.

### A. Hasil Utama — Dari CSV Benchmark Asli (`Anggota 1/raw_benchmark_results.csv` via `3_main.py`)

| Parameter Pengujian | Waktu Inferensi (`KNN - DT`, ms) | Akurasi Klasifikasi (`KNN - DT`, pp) |
| :--- | :---: | :---: |
| **Jumlah Pasangan ($N$)** | `30` | `30` |
| **Derajat Kebebasan ($df$)** | `29` | `29` |
| **Mean Difference ($\bar{d}$)** | `9,824532` ms | `-0,966667` pp |
| **Sample SD Selisih ($s_d$)** | `1,376559` ms | `4,099668` pp |
| **Standard Error ($SE_{\bar{d}}$)** | `0,251324` ms | `0,748494` pp |
| **Shapiro-Wilk Statistic ($W$)** | `0,961753` | `0,959312` |
| **P-value Normalitas (Shapiro-Wilk)** | `0,343180` *(tidak ada bukti menolak normalitas)* | `0,297445` *(tidak ada bukti menolak normalitas)* |
| **Outlier Selisih (Pagar Tukey)** | `0` | `0` |
| **Levene Test (Eksploratori Marjinal)** | $F = 49{,}231244$, $p = 2{,}7500 \times 10^{-9}$ | $F = 2{,}075534$, $p = 0{,}155054$ |
| **$t$-hitung (Paired $t$-test Utama)** | **`39,091071`** | **`-1,291483`** |
| **$t$-kritis ($\alpha = 0{,}05$, dua arah)** | `±2,045230` | `±2,045230` |
| **P-value Paired $t$-test (Nominal)** | **`1,2217 × 10⁻²⁶`** | **`0,206736`** |
| **Holm-adjusted P-value** | **`2,4433 × 10⁻²⁶`** | **`0,206736`** |
| **Confidence Interval 95% (Nominal)** | `[9,310516 ; 10,338548]` ms | `[-2,497508 ; 0,564175]` pp |
| **Effect Size (Cohen's $d_z$)** | `7,137021` *(Large)* | `-0,235791` *(Small)* |
| **Keputusan $H_0$ (Uji Utama & Holm)** | **Tolak $H_0$ (nominal)** | **Gagal Tolak $H_0$ (nominal)** |
| **Sensitivitas 1: Wilcoxon Signed-Rank** | $W = 0{,}0$, $p = 1{,}8254 \times 10^{-6}$ (**Tolak $H_0$ nominal**) | $W = 174{,}0$, $p = 0{,}232674$ (**Gagal Tolak $H_0$ nominal**) |
| **Sensitivitas 2: Corrected Resampled $t$** | $t = 18{,}778743$, $SE_{\text{eff}} = 0{,}523173$, $p = 8{,}9905 \times 10^{-18}$, CI `[8,7545 ; 10,8945]` (**Tolak $H_0$ nominal**) | $t = -0{,}620408$, $SE_{\text{eff}} = 1{,}558114$, $p = 0{,}539834$, CI `[-4,1534 ; 2,2200]` (**Gagal Tolak $H_0$ nominal**) |

### B. Pembanding — Output `PROVISIONAL` yang Tersimpan Saat Ini (`Anggota 3/3_results_PROVISIONAL/`)

Nilai aktual dari file CSV yang saat ini tersimpan di [`Anggota 3/3_results_PROVISIONAL/`](Anggota%203/3_results_PROVISIONAL) (`Source_Quality = PROVISIONAL_ROUNDED_MEMBER2`, dari [`Anggota 3/3_benchmark_from_member2_PROVISIONAL.csv`](Anggota%203/3_benchmark_from_member2_PROVISIONAL.csv)):

<details>
<summary><strong>Tabel Pembanding Hasil Inferensial PROVISIONAL Anggota 3 (Klik untuk membuka)</strong></summary>

| Parameter (`PROVISIONAL`) | Waktu Inferensi (`KNN - DT`, ms) | Akurasi Klasifikasi (`KNN - DT`, pp) |
| :--- | :---: | :---: |
| **Jumlah Pasangan / $df$** | `30` / `29` | `30` / `29` |
| **Mean Difference ($\bar{d}$)** | `9,727413` ms | `-0,967667` pp |
| **SD Selisih / $SE_{\bar{d}}$** | `1,505386` ms / `0,274845` ms | `4,100314` pp / `0,748612` pp |
| **Shapiro-Wilk $W$ ($p$)** | `0,957707` ($p = 0{,}270346$) | `0,959432` ($p = 0{,}299576$) |
| **Levene (Eksploratori)** | $F = 42{,}781891$ ($p = 1{,}7235 \times 10^{-8}$) | $F = 2{,}075290$ ($p = 0{,}155078$) |
| **$t$-hitung / $t$-kritis** | `35,392405` / `±2,045230` | `-1,292615` / `±2,045230` |
| **P-value / Holm P-value** | `2,0601 × 10⁻²⁵` / `4,1203 × 10⁻²⁵` | `0,206349` / `0,206349` |
| **CI 95% Nominal** | `[9,165293 ; 10,289534]` ms | `[-2,498749 ; 0,563416]` pp |
| **Cohen's $d_z$** | `6,461739` *(Large)* | `-0,235998` *(Small)* |
| **Keputusan $H_0$** | **Tolak $H_0$ (nominal)** | **Gagal Tolak $H_0$ (nominal)** |
| **Wilcoxon Signed-Rank** | $W = 0{,}0$, $p = 1{,}8254 \times 10^{-6}$ | $W = 174{,}0$, $p = 0{,}232649$ |
| **Corrected Resampled $t$** | $t = 17{,}001961$, $p = 1{,}2724 \times 10^{-16}$, CI `[8,5573 ; 10,8976]` | $t = -0{,}620952$, $p = 0{,}539481$, CI `[-4,1549 ; 2,2195]` |

*Catatan:* Kedua sumber data Healthcare (`raw_benchmark_results.csv` maupun `PROVISIONAL`) menghasilkan **keputusan statistik yang konsisten sepenuhnya** pada seluruh uji utama, koreksi Holm, dan analisis sensitivitas.

</details>

### C. Pembanding Tambahan — Dataset Mentah Topik 09 (`Data_mentah/hasil_data_mentah.csv` via `3_main.py`)

Hasil pengujian inferensial apabila [`Anggota 3/3_main.py`](Anggota%203/3_main.py) dijalankan terhadap keluaran bersih dari [`Data_mentah/hasil_data_mentah.csv`](Data_mentah/hasil_data_mentah.csv):

<details>
<summary><strong>Tabel Pembanding Hasil Inferensial Data Mentah Topik 09 (Klik untuk membuka)</strong></summary>

| Parameter (`Data_mentah`) | Waktu Inferensi (`KNN - DT`, ms) | Akurasi Klasifikasi (`KNN - DT`, pp) |
| :--- | :---: | :---: |
| **Jumlah Pasangan / $df$** | `30` / `29` | `30` / `29` |
| **Mean Difference ($\bar{d}$)** | `3,098167` ms | `-0,020667` pp |
| **SD Selisih / $SE_{\bar{d}}$** | `0,242486` ms / `0,044272` ms | `2,081990` pp / `0,380118` pp |
| **Shapiro-Wilk $W$ ($p$)** | `0,949527` ($p = 0{,}164195$, *tidak menolak normalitas*) | `0,904809` ($p = 0{,}011033$, ***tolak normalitas***) |
| **Outlier Selisih (Pagar Tukey)** | `2` (`LOW`, `RETAIN`) | `0` |
| **Levene (Eksploratori)** | $F = 21{,}022345$ ($p = 2{,}4685 \times 10^{-5}$) | $F = 7{,}187482$ ($p = 0{,}009543$) |
| **$t$-hitung / $t$-kritis** | **`69,980900`** / `±2,045230` | **`-0,054369`** / `±2,045230` |
| **P-value / Holm P-value** | **`6,7824 × 10⁻³⁴`** / **`1,3565 × 10⁻³³`** | **`0,957014`** / **`0,957014`** |
| **CI 95% Nominal** | `[3,007621 ; 3,188712]` ms | `[-0,798095 ; 0,756761]` pp |
| **Cohen's $d_z$** | `12,776706` *(Large)* | `-0,009926` *(Negligible)* |
| **Keputusan $H_0$ (Uji Utama & Holm)** | **Tolak $H_0$ (nominal)** | **Gagal Tolak $H_0$ (nominal)** |
| **Wilcoxon Signed-Rank** | $W = 0{,}0$, $p = 1{,}8254 \times 10^{-6}$ (**Tolak $H_0$ nominal**) | $W = 230{,}0$, $p = 0{,}967185$ (**Gagal Tolak $H_0$ nominal**) |
| **Corrected Resampled $t$** | $t = 33{,}617737$, $SE_{\text{eff}} = 0{,}092159$, $p = 8{,}8486 \times 10^{-25}$, CI `[2,9097 ; 3,2867]` (**Tolak $H_0$ nominal**) | $t = -0{,}026118$, $SE_{\text{eff}} = 0{,}791278$, $p = 0{,}979342$, CI `[-1,6390 ; 1,5977]` (**Gagal Tolak $H_0$ nominal**) |

*Catatan Metodologis:* Pada `Data_mentah/hasil_data_mentah.csv`, uji Shapiro-Wilk menolak normalitas untuk selisih akurasi ($p = 0{,}0110 < 0{,}05$), sehingga **uji non-parametrik Wilcoxon Signed-Rank** ($p = 0{,}9672$) berperan penting mengonfirmasi hasil *paired t-test*. Seluruh keputusan tetap konsisten dengan eksperimen utama: **perbedaan latensi sangat signifikan** dan **perbedaan akurasi tidak signifikan**.

</details>

### D. Interpretasi Statistik dan Teknis

1. **Konsistensi Antar-Repeat (Selisih `KNN - DT`):**
   - Pada metrik **Inferensi** (`raw_benchmark_results.csv`), selisih selalu positif pada **10/10 *fold*** di setiap *repeat*: Repeat 1 (`10,5543 ± 1,4097 ms`), Repeat 2 (`9,5601 ± 0,9909 ms`), dan Repeat 3 (`9,3592 ± 1,4922 ms`).
   - Pada metrik **Akurasi**, arah selisih terbelah di setiap *repeat*: Repeat 1 (`-0,8667 ± 4,1699 pp`, 5 positif / 5 negatif), Repeat 2 (`-1,5333 ± 3,8752 pp`, 4 positif / 6 negatif), dan Repeat 3 (`-0,5000 ± 4,5980 pp`, 4 positif / 6 negatif).
2. **Makna Keputusan:**
   - Untuk **waktu inferensi**, $H_0$ ditolak secara konsisten di uji utama ($p = 1{,}22 \times 10^{-26}$), koreksi Holm ($p = 2{,}44 \times 10^{-26}$), Wilcoxon ($p = 1{,}83 \times 10^{-6}$), dan Corrected Resampled $t$ ($p = 8{,}99 \times 10^{-18}$). Seluruh CI 95% berada jauh di atas nol.
   - Untuk **akurasi klasifikasi**, gagal menolak $H_0$ ($p = 0{,}2067$, CI 95% melewati nol `[-2,50 ; +0,56] pp`). Secara metodologis, **gagal menolak $H_0$ berarti bukti yang ada belum cukup untuk menyatakan perbedaan akurasi rata-rata yang signifikan**, dan **tidak membuktikan** bahwa kedua model memiliki akurasi sejati yang identik.

---

## 15. Visualisasi Data (Data Visualization)

> [!NOTE]
> **Status File Gambar (`.png`):** Pada kondisi repository saat ini, **belum terdapat file gambar `.png`** yang tersimpan di folder Anggota 1, Anggota 2, maupun Anggota 3 (sebagaimana tertulis pada docstring [`Anggota 2/2_distribution_analysis.py`](Anggota%202/2_distribution_analysis.py): *"Data numerik untuk EDA (histogram, boxplot, Q-Q); tidak membuat gambar"*). Oleh karena itu, bagian ini mendokumentasikan sumber data numerik siap-plot yang telah tersedia di repository beserta interpretasinya, tanpa menautkan path gambar fiktif.

| Kategori Visualisasi | File Data Sumber Tersedia di Repository | Ringkasan Pola & Interpretasi Numerik |
| :--- | :--- | :--- |
| **1. Distribusi Waktu Inferensi** | [`2_histogram_distribution.csv`](Anggota%202/2_results_PROVISIONAL/2_histogram_distribution.csv) | Menggunakan aturan Sturges ($k = 6$ kelas seragam). Pada `raw_benchmark_results.csv`, seluruh 30 nilai DT terpusat di rentang sub-2 ms (`0,69–1,76 ms`), sedangkan KNN menempati kelas atas (`8,28–12,85 ms`) tanpa tumpang tindih (*zero overlap*). |
| **2. Distribusi Akurasi** | [`2_histogram_distribution.csv`](Anggota%202/2_results_PROVISIONAL/2_histogram_distribution.csv) | Kedua model bertumpuk di sekitar pusat yang sama (`30%–37%`), namun sebaran DT sedikit melebar ke kanan hingga `41,67%` (skewness `+0,73`), sedangkan KNN terkonsentrasi lebih sempit (`27,67%–36,67%`). |
| **3. Boxplot** | [`2_boxplot_summary.csv`](Anggota%202/2_results_PROVISIONAL/2_boxplot_summary.csv) | Boxplot memperlihatkan kotak `DT_Inference_ms` (`Q1=0,85`, `Q3=1,16 ms`) terpisah jauh di bawah `KNN_Inference_ms` (`Q1=9,74`, `Q3=12,28 ms`), dengan 1 titik `HIGH` pada `Run_ID=26` (`1,76 ms`). Untuk akurasi, median keduanya identik (`33,00%`) dengan *whisker* saling tumpang tindih. |
| **4. Q-Q Plot (Variabel & Selisih)** | [`2_qqplot_data.csv`](Anggota%202/2_results_PROVISIONAL/2_qqplot_data.csv), [`3_qqplot_data.csv`](Anggota%203/3_results_PROVISIONAL/3_qqplot_data.csv) | Pada Q-Q plot selisih (`3_qqplot_data.csv`), 30 titik kuantil observasi mengikuti garis lurus normal teoretis, selaras dengan uji Shapiro-Wilk yang tidak menolak normalitas ($p = 0{,}343$ untuk inferensi dan $p = 0{,}297$ untuk akurasi). |
| **5. Perbandingan Performa Model** | [`2_performance_comparison.csv`](Anggota%202/2_results_PROVISIONAL/2_performance_comparison.csv) | Menggambarkan dominasi kecepatan DT (`10,81×` lebih cepat; reduksi latensi `90,75%`) berbanding performa akurasi yang seimbang (`DT 33,52%` vs `KNN 32,56%`). |
| **6. Selisih Berpasangan (`KNN - DT`)** | [`2_paired_differences.csv`](Anggota%202/2_results_PROVISIONAL/2_paired_differences.csv), [`3_difference_outliers.csv`](Anggota%203/3_results_PROVISIONAL/3_difference_outliers.csv) | Seluruh 30 selisih waktu berada di atas nol (`+7,21` hingga `+12,01 ms`), sedangkan selisih akurasi berfluktuasi di sekitar nol (`-8,67` hingga `+7,00 pp`) tanpa *outlier* pada kedua selisih. |
| **7. Daerah Kritis Distribusi-$t$** | [`3_paired_t_test.csv`](Anggota%203/3_results_PROVISIONAL/3_paired_t_test.csv) | Dengan $df = 29$ dan batas kritis `±2,0452`: statistik $t$ inferensi (`39,0911`) jatuh ekstrem jauh di dalam daerah penolakan kanan, sedangkan $t$ akurasi (`-1,2915`) berada di dalam daerah penerimaan $H_0$. |
| **8. Confidence Interval 95%** | [`3_effect_size_ci.csv`](Anggota%203/3_results_PROVISIONAL/3_effect_size_ci.csv) | Interval kepercayaan 95% selisih inferensi `[9,31 ; 10,34] ms` seluruhnya positif jauh dari garis nol; CI akurasi `[-2,50 ; +0,56] pp` memotong garis nol. |
| **9. Effect Size (Cohen's $d_z$)** | [`3_effect_size_ci.csv`](Anggota%203/3_results_PROVISIONAL/3_effect_size_ci.csv) | Memperlihatkan kontras magnitudo efek: `|dz| = 7,14` (*Large*) untuk waktu inferensi versus `|dz| = 0,24` (*Small*) untuk akurasi. |
| **10. Perbandingan P-value (Utama vs Sensitivitas)** | [`3_paired_t_test.csv`](Anggota%203/3_results_PROVISIONAL/3_paired_t_test.csv), [`3_sensitivity_tests.csv`](Anggota%203/3_results_PROVISIONAL/3_sensitivity_tests.csv) | Pada inferensi, seluruh $p$-value (Paired $t$, Holm, Wilcoxon, Corrected Resampled $t$) berada jauh di bawah $\alpha = 0{,}05$ (`10⁻²⁶` hingga `10⁻⁶`); pada akurasi, seluruh $p$-value berada di atas $\alpha = 0{,}05$ (`0,2067` hingga `0,5398`). |

---

## 16. Analisis Statistik Excel (Excel Statistical Analysis)

> [!NOTE]
> **Status File Excel (`.xlsx`):** Pada snapshot repository GitHub saat ini, **file workbook Excel (`.xlsx`) milik Anggota 2 dan Anggota 3 belum tersedia di repository**. Oleh sebab itu, tautan langsung ke workbook `.xlsx` maupun verifikasi sel-demi-sel terhadap hasil Excel belum dapat dilakukan dari isi repository ini.

Secara metodologis, rancangan validasi silang independen menggunakan **Microsoft Excel** disusun dengan formula statistik asli Excel (bukan menyalin nilai statis dari Python) agar setiap hasil dapat diaudit secara terpisah:

- **Statistik Deskriptif (Modul Anggota 2):** `=AVERAGE(...)`, `=MEDIAN(...)`, `=MIN(...)`, `=MAX(...)`, `=VAR.S(...)`, `=STDEV.S(...)`, `=QUARTILE.INC(..., 1)` / `=QUARTILE.INC(..., 3)`, `=SKEW(...)`, dan `=KURT(...)` untuk memverifikasi metrik DT, KNN, dan kolom selisih `KNN - DT`.
- **Statistik Inferensial (Modul Anggota 3):** `=COUNT(...)`, `=AVERAGE(diff)`, `=STDEV.S(diff)`, `=STDEV.S(diff)/SQRT(COUNT(diff))` untuk SE, `=T.INV.2T(0.05, df)` untuk $t_{\text{kritis}}$, `=T.DIST.2T(ABS(t_stat), df)` atau `=T.TEST(range_KNN, range_DT, 2, 1)` untuk $p$-value *paired t-test*, serta `=CONFIDENCE.T(0.05, SD_diff, N)` untuk *margin of error* CI 95%.

Setelah workbook `.xlsx` anggota 2 dan anggota 3 diunggah ke repository dan dihitung ulang menggunakan `Anggota 1/raw_benchmark_results.csv`, tautan relatif dan tabel hasil validasi silang Python–Excel dapat langsung ditambahkan ke bagian ini.

---

## 17. Pengujian dan Validasi (Testing and Validation)

Seluruh pengujian di bawah ini **telah dijalankan langsung** menggunakan `venv\Scripts\python.exe` pada sesi verifikasi repository ini:

| Komponen Uji | File Pengujian | Jumlah Kasus Uji | Hasil Eksekusi Terobservasi | Cakupan Validasi |
| :--- | :--- | :---: | :--- | :--- |
| **Unit Test Anggota 2** | [`Anggota 2/2_test_analysis.py`](Anggota%202/2_test_analysis.py) | `8` | **`OK` (8/8 lulus dalam 0,205 detik)** | Menggunakan *fixture* sintetis temporer: kelengkapan *pipeline* (11 CSV), kesesuaian `Mean` & `Sample_SD` dengan NumPy, penolakan format tanggal, penolakan pasangan tidak lengkap, penghapusan duplikat identik, penolakan duplikat konflik, retensi *outlier*, arah selisih berpasangan, dan batas akurasi `0–100%`. |
| **Unit Test Anggota 3** | [`Anggota 3/3_test_analysis.py`](Anggota%203/3_test_analysis.py) | `13` | **`OK` (13/13 lulus dalam 0,195 detik)** | Menggunakan *fixture* sintetis temporer: kesesuaian rumus manual $t$ & $p$ dengan `scipy.stats.ttest_1samp`, konsistensi CI & Cohen's $d_z$, koreksi Holm, penanganan SD nol (`Undefined`), arah selisih, penolakan tanggal/pasangan hilang/duplikat/akurasi invalid, retensi *outlier*, `Effective_SE` Corrected Resampled $t$, deteksi status `PROVISIONAL`, dan *end-to-end pipeline* (10 CSV, `Verification == PASS`). |
| **Verifikasi Internal SciPy (`3_paired_t_test.py`)** | [`Anggota 3/3_paired_t_test.py`](Anggota%203/3_paired_t_test.py) | `2` metrik | **`PASS`** | Memastikan `t_Statistic` dan `p_Value` hasil rumus manual cocok dengan `scipy.stats.ttest_rel(KNN, DT)` pada toleransi `rtol=1e-10` (terverifikasi pada `raw_benchmark_results.csv`, `PROVISIONAL`, dan `Data_mentah/hasil_data_mentah.csv`). |
| **Validasi Integritas & Konversi Data** | `preprocessing.py`, `Data_mentah/convert_csv.py`, `2_data_cleaning.py`, `3_data_validation.py` | — | **`PASS`** | Memverifikasi `3.000` baris Healthcare (`0` missing, `32` kolom numerik), konversi `Topik09_ML.csv` ke `hasil_data_mentah.csv` (`30` pasangan valid), kelengkapan `30` pasangan `Run_ID`/`Repeat`/`Fold`, pelacakan hash SHA-256 file masukan, dan deteksi otomatis kualitas sumber (`PROVISIONAL` vs `original`). |
| **Validasi Silang Excel** | — | — | **Belum dapat diverifikasi** | Workbook `.xlsx` belum tersedia di repository saat dokumentasi ini disusun. |

---

## 18. Pembahasan Teknis (Technical Discussion)

1. **Mengapa Waktu Inferensi Decision Tree dan KNN Berbeda Sangat Drastis?**
   - **Decision Tree (`~1,00 ms`)** merupakan *eager learner*. Kompleksitas prediksi per sampel hanya bergantung pada kedalaman pohon ($O(\text{depth})$) dengan serangkaian perbandingan skalar sederhana.
   - **KNN (`~10,83 ms`)** merupakan *lazy learner*. Pada setiap pemanggilan `.predict(X_test)` untuk `300` sampel uji, model harus menghitung jarak berdimensi `31` fitur terhadap `2.700` sampel latih (kompleksitas $O(N_{\text{train}} \cdot N_{\text{test}} \cdot d)$) dan mencari $k = 5$ tetangga terdekat. Itulah sebabnya KNN `10,81×` lebih lambat dibanding Decision Tree.

2. **Signifikansi Statistik vs. Signifikansi Praktis:**
   - Pada **waktu inferensi**, terdapat kesesuaian penuh antara signifikansi statistik ($p = 1{,}22 \times 10^{-26} \ll 0{,}05$) dan signifikansi praktis (Cohen's $d_z = 7{,}14$, pengurangan latensi `90,75%` atau hemat `~9,82 ms` per *batch* `300` observasi).
   - Pada **akurasi klasifikasi**, selisih rata-rata `-0,97 pp` (`DT 33,52%` vs `KNN 32,56%`) tidak signifikan secara statistik ($p = 0{,}2067$) dan memiliki *effect size* kecil (`|dz| = 0,24`). Selain itu, capaian akurasi sekitar `33%` pada 3 kelas seimbang menunjukkan bahwa fitur dataset sampel ini memiliki daya pisah linier/lokal yang rendah bagi kedua konfigurasi dasar tersebut.

3. **Konsistensi Performa & Trade-off Kecepatan–Akurasi:**
   - Decision Tree menunjukkan **konsistensi absolut waktu inferensi yang tinggi** (`SD = 0,22 ms`, meski sempat terdeteksi 1 *outlier* ringan `1,76 ms` akibat fluktuasi eksekusi CPU pada Repeat 3 Fold 6). Sebaliknya, KNN memiliki variasi waktu lebih lebar (`SD = 1,38 ms`).
   - Pada akurasi, KNN menunjukkan simpangan baku lebih kecil (`2,55 pp`) dibanding Decision Tree (`3,60 pp`), namun keunggulan stabilitas akurasi KNN tersebut tidak disertai keunggulan rata-rata akurasi yang bermakna.
   - Dengan demikian, **Decision Tree memberikan *trade-off* yang jauh lebih menguntungkan** pada skenario ini: kecepatan inferensi ~10× lebih cepat tanpa pengorbanan akurasi yang terbukti signifikan.

4. **Implikasi pada Sistem Komputasi:**
   Untuk sistem produksi berlatensi rendah (*real-time API*, *edge device*, atau *high-throughput batch scoring*), *eager learner* seperti Decision Tree jauh lebih efisien. Jika KNN harus digunakan pada dataset berukuran lebih besar, diperlukan struktur indeks spasial, reduksi dimensi, atau pendekatan *Approximate Nearest Neighbors* (ANN) agar latensi tidak meningkat secara kuadratik/linier terhadap ukuran data latih.

---

## 19. Keterbatasan Penelitian (Research Limitations)

1. **Penggunaan Satu Dataset:** Pengujian hanya dilakukan pada satu sampel 3.000 baris dari *Healthcare Dataset* dengan tiga kelas target seimbang. Hasil tidak dapat digeneralisasi ke domain lain, dataset berdimensi jauh lebih tinggi, atau distribusi kelas tidak seimbang.
2. **Daya Prediktif Dasar pada Konfigurasi Sederhana:** Baik `DecisionTreeClassifier(random_state=42)` (tanpa *pruning* atau *hyperparameter tuning*) maupun `KNeighborsClassifier(n_neighbors=5)` menghasilkan akurasi ~32,6%–33,5% pada 3 kelas seimbang; hasil perbandingan kecepatan dan akurasi dapat berubah bila kedalaman pohon dibatasi (`max_depth`) atau nilai $k$/metrik jarak KNN diubah.
3. **Ketergantungan Antar-Fold pada *Repeated Cross-Validation*:** Pembagian `RepeatedStratifiedKFold(3×10)` menggunakan kembali `3.000` baris data yang sama sehingga himpunan latih dan uji antar-*fold* dan antar-*repeat* saling tumpang tindih. Akibatnya, asumsi independensi observasi klasik tidak terpenuhi secara ketat dan seluruh hasil *paired t-test* serta CI 95% harus diperlakukan sebagai **nominal** (meski telah diperiksa dengan analisis sensitivitas *Corrected Resampled t-test*).
4. **Sensitivitas Lingkungan Eksekusi Perangkat Tunggal:** Pengukuran latensi milidetik dijalankan pada satu perangkat laptop (Windows 11, Intel Core i7-13620H) sehingga tetap rentan terhadap *OS scheduling jitter* (tercermin pada 1 *outlier* `1,76 ms` di `Run_ID = 26`).
5. **Konsolidasi Sumber Data (`raw_benchmark_results.csv`, `PROVISIONAL`, dan `Data_mentah/`):** Repository saat ini menyimpan tiga sumber data benchmark sekaligus: [`Anggota 1/raw_benchmark_results.csv`](Anggota%201/raw_benchmark_results.csv) (eksekusi Healthcare `14:17:42`), folder keluaran [`2_results_PROVISIONAL/`](Anggota%202/2_results_PROVISIONAL) dan [`3_results_PROVISIONAL/`](Anggota%203/3_results_PROVISIONAL) (dari tabel laporan eksekusi `11:47:25`), serta dataset referensi [`Data_mentah/hasil_data_mentah.csv`](Data_mentah/hasil_data_mentah.csv) (konversi dari `Topik09_ML.csv`). Untuk finalisasi pengumpulan laporan, folder keluaran non-provisional (`2_results/` dan `3_results/`) sebaiknya dijalankan ulang secara konsisten dari satu sumber data final yang disepakati kelompok.
6. **Belum Tersedianya Luaran Pendukung di Repository:** Workbook Excel (`.xlsx`), grafik `.png`, serta dokumen laporan `.docx` anggota belum terunggah ke repository ini. Selain itu, meskipun berkas `__pycache__/*.pyc` telah dibersihkan dari pelacakan Git, jejak folder `venv/` dari *commit* awal masih tercatat di riwayat Git dan disarankan untuk dihapus dari indeks pelacakan (`git rm -r --cached venv`) pada pemeliharaan repository berikutnya.

---

## 20. Kesimpulan (Conclusion)

Berdasarkan integrasi seluruh tahapan *benchmarking* komputasi, analisis deskriptif, serta pengujian hipotesis inferensial terhadap **30 pasangan evaluasi `3×10-fold RepeatedStratifiedKFold`** pada sampel **3.000 observasi Healthcare Dataset** (dengan acuan utama [`Anggota 1/raw_benchmark_results.csv`](Anggota%201/raw_benchmark_results.csv)):

1. **Kecepatan Inferensi (Tolak $H_0$ Nominal):** Decision Tree (`1,0020 ± 0,2242 ms`) terbukti secara konsisten jauh lebih cepat dibandingkan K-Nearest Neighbors (`10,8265 ± 1,3756 ms`) pada seluruh 30 pasangan uji (`10,81×` lebih cepat; pengurangan latensi `90,75%`). *Two-tailed Paired t-test* menghasilkan $t(29) = 39{,}0911$, $p = 1{,}2217 \times 10^{-26}$ ($p_{\text{Holm}} = 2{,}4433 \times 10^{-26}$), CI 95% nominal `[9,3105 ; 10,3385] ms`, dan *effect size* besar ($d_z = 7{,}1370$). Keputusan ini tetap kokoh pada uji sensitivitas Wilcoxon Signed-Rank ($p = 1{,}8254 \times 10^{-6}$) dan Corrected Resampled $t$-test ($p = 8{,}9905 \times 10^{-18}$).
2. **Akurasi Klasifikasi (Gagal Tolak $H_0$ Nominal):** Rata-rata akurasi Decision Tree (`33,5222 ± 3,6047%`) dan KNN (`32,5556 ± 2,5541%`) hanya berselisih `-0,9667 pp` dengan $t(29) = -1{,}2915$, $p = 0{,}2067$ ($p_{\text{Holm}} = 0{,}2067$), CI 95% nominal `[-2,4975 ; 0,5642] pp`, dan $d_z = -0{,}2358$, sejalan dengan hasil Wilcoxon ($p = 0{,}2327$) dan Corrected Resampled $t$-test ($p = 0{,}5398$). **Gagal menolak $H_0$ menunjukkan tidak adanya bukti statistik yang cukup untuk menyimpulkan perbedaan akurasi rata-rata yang signifikan, bukan bukti bahwa kedua model memiliki akurasi sejati yang identik.**
3. **Konsistensi & Rekomendasi Teknis:** Dengan perbedaan akurasi yang tidak signifikan dan keunggulan kecepatan inferensi lebih dari 10 kali lipat serta variasi latensi absolut yang jauh lebih sempit, **Decision Tree** merupakan pilihan yang lebih efisien dan responsif dibanding KNN pada konfigurasi eksperimen ini.

---

## 21. Daftar Luaran Proyek (Deliverables)

| Kategori Luaran | Data Mentah & Utilitas | Anggota 1 | Anggota 2 | Anggota 3 |
| :--- | :--- | :--- | :--- | :--- |
| **Skrip Python (`.py`)** | [`Data_mentah/convert_csv.py`](Data_mentah/convert_csv.py) | [`preprocessing.py`](Anggota%201/preprocessing.py), [`models.py`](Anggota%201/models.py), [`benchmark.py`](Anggota%201/benchmark.py) | [`2_main.py`](Anggota%202/2_main.py), [`2_data_cleaning.py`](Anggota%202/2_data_cleaning.py), [`2_descriptive_analysis.py`](Anggota%202/2_descriptive_analysis.py), [`2_outlier_analysis.py`](Anggota%202/2_outlier_analysis.py), [`2_distribution_analysis.py`](Anggota%202/2_distribution_analysis.py), [`2_test_analysis.py`](Anggota%202/2_test_analysis.py) | [`3_main.py`](Anggota%203/3_main.py), [`3_data_validation.py`](Anggota%203/3_data_validation.py), [`3_assumption_analysis.py`](Anggota%203/3_assumption_analysis.py), [`3_paired_t_test.py`](Anggota%203/3_paired_t_test.py), [`3_sensitivity_analysis.py`](Anggota%203/3_sensitivity_analysis.py), [`3_interpretation.py`](Anggota%203/3_interpretation.py), [`3_test_analysis.py`](Anggota%203/3_test_analysis.py) |
| **Dataset & CSV (`.csv`)** | [`Topik09_ML.csv`](Data_mentah/Topik09_ML.csv), [`hasil_data_mentah.csv`](Data_mentah/hasil_data_mentah.csv) | [`Healthcare_Dataset_Sample_3000.csv`](Anggota%201/Healthcare_Dataset_Sample_3000.csv), [`raw_benchmark_results.csv`](Anggota%201/raw_benchmark_results.csv) | [`2_benchmark_from_report_ROUNDED.csv`](Anggota%202/2_benchmark_from_report_ROUNDED.csv) + 11 file CSV pada [`2_results_PROVISIONAL/`](Anggota%202/2_results_PROVISIONAL) *(rekomendasi: jalankan ulang ke `2_results/` dari sumber final)* | [`3_benchmark_from_member2_PROVISIONAL.csv`](Anggota%203/3_benchmark_from_member2_PROVISIONAL.csv) + 10 file CSV pada [`3_results_PROVISIONAL/`](Anggota%203/3_results_PROVISIONAL) *(rekomendasi: jalankan ulang ke `3_results/`)* |
| **Konfigurasi Eksperimen** | — | [`experiment_configuration.json`](Anggota%201/experiment_configuration.json) | — | — |
| **Dokumentasi Markdown (`.md`)** | Terintegrasi pada [`README.md`](README.md) | [`experiment_protocol.md`](Anggota%201/experiment_protocol.md), [`hardware_software_specs.md`](Anggota%201/hardware_software_specs.md) | Terintegrasi pada [`README.md`](README.md) | Terintegrasi pada [`README.md`](README.md) |
| **Excel Workbook (`.xlsx`)** | — | — | *Belum tersedia di repository* | *Belum tersedia di repository* |
| **Grafik Visualisasi (`.png`)** | — | — | *Belum tersedia di repository* (data plot tersedia dalam CSV) | *Belum tersedia di repository* (data plot tersedia dalam CSV) |
| **Dokumen Laporan Word (`.docx`)** | — | *Belum tersedia di repository* (`Laporan_Anggota_1_Statistik_Topik_09_Lengkap_Justify.docx` direferensikan di audit Anggota 2) | *Belum tersedia di repository* | *Belum tersedia di repository* |

---

## 22. Referensi (References)

1. **Repository Utama Proyek:** Kelompok 4 UAS Statistik, *dt-knn-inference-benchmark* — [https://github.com/muhammadrafiq1407-dot/dt-knn-inference-benchmark.git](https://github.com/muhammadrafiq1407-dot/dt-knn-inference-benchmark.git).
2. **Dataset Sumber Asli:** Prasad Patil, *Healthcare Dataset* — Kaggle: [https://www.kaggle.com/datasets/prasad22/healthcare-dataset](https://www.kaggle.com/datasets/prasad22/healthcare-dataset).
3. **Scikit-learn:** Pedregosa, F. et al., *Scikit-learn: Machine Learning in Python*, Journal of Machine Learning Research (digunakan untuk `Pipeline`, `StandardScaler`, `DecisionTreeClassifier`, `KNeighborsClassifier`, dan `RepeatedStratifiedKFold`).
4. **SciPy (`scipy.stats`):** Virtanen, P. et al., *SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python* (digunakan untuk uji Shapiro-Wilk, Levene, `ttest_rel`, `wilcoxon`, `probplot`, dan fungsi distribusi-$t$).
5. **Koreksi *Resampled t-test*:** Nadeau, C., & Bengio, Y. (2003), *Inference for the Generalization Error*, Machine Learning, 52(3), 239–281 (diacu sebagai heuristik analisis sensitivitas pada `3_sensitivity_analysis.py`).
6. **Prosedur Koreksi Holm:** Holm, S. (1979), *A Simple Sequentially Rejective Multiple Test Procedure*, Scandinavian Journal of Statistics, 6(2), 65–70 (diimplementasikan pada `3_paired_t_test.py`).

---

## 23. Apresiasi (Acknowledgements)

Terima kasih disampaikan kepada **Dosen Pengampu Mata Kuliah Statistik**, Program Studi **Teknik Informatika**, Fakultas **Sains dan Teknologi**, **UIN Sultan Syarif Kasim Riau** atas bimbingan akademik dan kerangka topik penelitian yang memadukan statistika inferensial dengan evaluasi sistem komputasi. Apresiasi juga diberikan kepada seluruh anggota **Kelompok 4** (Anggota 1, Anggota 2, dan Anggota 3) atas kolaborasi lintas modul mulai dari perancangan *benchmark*, audit kualitas data, hingga analisis statistik yang transparan dan dapat direproduksi.
