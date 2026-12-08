<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=190&color=0:142D47,50:0D9488,100:7C3AED&text=Decision%20Tree%20vs%20KNN&fontColor=ffffff&fontSize=46&fontAlignY=36&desc=Konsistensi%20%26%20Kecepatan%20Inferensi%20%E2%80%A2%20Healthcare%20Dataset&descAlignY=58&descSize=18" alt="Banner: Decision Tree vs KNN" width="100%"/>

# Evaluasi Konsistensi dan Kecepatan Inferensi Model Machine Learning Sederhana

### Decision Tree dan K-Nearest Neighbors (KNN) pada Healthcare Dataset

**Proyek UAS Statistik · Kelompok 4 · Topik 09**
Program Studi Teknik Informatika · Fakultas Sains dan Teknologi
Universitas Islam Negeri Sultan Syarif Kasim Riau

<br/>

![Python](https://img.shields.io/badge/Python-3.10.11-142D47?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-2.2.6-0891B2?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.3.3-142D47?style=flat-square&logo=pandas&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-1.15.3-0891B2?style=flat-square&logo=scipy&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.7.2-D97706?style=flat-square&logo=scikitlearn&logoColor=white)
![Excel](https://img.shields.io/badge/Analisis%20Pendukung-Microsoft%20Excel-059669?style=flat-square&logo=microsoftexcel&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Classification-142D47?style=flat-square)
![Statistical Analysis](https://img.shields.io/badge/Statistical-Analysis-0891B2?style=flat-square)
![Decision Tree](https://img.shields.io/badge/Decision%20Tree-DT-0D9488?style=flat-square)
![KNN](https://img.shields.io/badge/KNN-K%3D5-7C3AED?style=flat-square)
![Paired t-test](https://img.shields.io/badge/Paired-t--test-0891B2?style=flat-square)
![Confidence Interval](https://img.shields.io/badge/Confidence%20Interval-95%25-0891B2?style=flat-square)
![Dual Dataset](https://img.shields.io/badge/Dual-Dataset-2563EB?style=flat-square)
![Unit Tests](https://img.shields.io/badge/unit%20tests-58%20passed-22C55E?style=flat-square)
![Windows 11](https://img.shields.io/badge/Windows-11-142D47?style=flat-square&logo=windows11&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-Repository-142D47?style=flat-square&logo=github&logoColor=white)

<br/>

> **Ringkasan singkat.** Repository ini membandingkan **Decision Tree** dan **KNN (K = 5)** dari sisi **waktu inferensi** dan **akurasi** melalui 30 pasangan pengukuran (Repeated Stratified K-Fold 3 × 10). Penelitian utama memakai **Healthcare Dataset** (eksperimen mandiri kelompok). Analisis tambahan memakai **data pengukuran Topik 09 pemberian dosen (Breast Cancer)**. Kedua jalur **tidak pernah digabung**.

</div>

---

## 👥 Identitas Kelompok

| Komponen | Keterangan |
|:--|:--|
| Universitas | Universitas Islam Negeri Sultan Syarif Kasim Riau |
| Fakultas | Sains dan Teknologi |
| Program Studi | Teknik Informatika |
| Mata Kuliah | Statistik (PIF251314) · 3 SKS |
| Dosen Pengampu | Siska Kurnia Gusti, S.T., M.Sc. |
| Kelas / Semester | 3B / 3 |
| Tahun Akademik | 2026/2027 |
| Kelompok / Topik | Kelompok 4 / Topik 09 |
| Algoritma | Decision Tree dan K-Nearest Neighbors |
| Bahasa Pemrograman | Python |
| Analisis Pendukung | Microsoft Excel |

| No. | Nama | NIM | Peran |
|:--:|:--|:--|:--|
| 1 | M. Rafiq Al-ghifari | 12550111036 | System and Benchmarking Engineer |
| 2 | Fatimah Azzahra | 12550120340 | Data Management and Descriptive Analyst |
| 3 | Reysa Priatna | 12550111074 | Inferential Statistical Analyst |

> [!NOTE]
> **Keterbatasan audit dokumentasi ini.** README disusun dari audit working copy lokal repository
> (<https://github.com/muhammadrafiq1407-dot/dt-knn-inference-benchmark.git>) per 8 Desember 2026. Pada working copy tersebut **belum tersedia** berkas grafik PNG, workbook Excel (`.xlsx`), template Excel dosen, laporan individu/laporan akhir, maupun berkas logo UIN. Karena itu README **tidak menampilkan gambar grafik atau tautan ke berkas tersebut**; bagian terkait menandai statusnya secara eksplisit. Logo resmi UIN tidak disematkan karena tidak ada berkas logo di repository dan keterjangkauan URL situs fakultas tidak dapat dipastikan.

---

<a id="daftar-isi"></a>
## 📑 Daftar Isi

**Pembuka** — [Overview](#s05) · [Konsep Dual Dataset](#s06) · [Arsitektur Repository](#s07)

**🌐 BAGIAN I — Dataset Global: Healthcare**
[8 Latar Belakang](#s08) · [9 Rumusan Masalah](#s09) · [10 Tujuan](#s10) · [11 Dataset](#s11) · [12 Kamus Atribut](#s12) · [13 Preprocessing](#s13) · [14 Decision Tree](#s14) · [15 KNN](#s15) · [16 Perbandingan Algoritma](#s16) · [17 Hardware & Software](#s17) · [18 Metodologi](#s18) · [19 Repeated Stratified K-Fold](#s19) · [20 Protokol Benchmark](#s20) · [21 Anggota 1](#s21) · [22 Benchmark Mentah](#s22) · [23 Anggota 2](#s23) · [24 Statistik Deskriptif](#s24) · [25 Distribusi & Visualisasi](#s25) · [26 CI 95%](#s26) · [27 Konsistensi & Outlier](#s27) · [28 Anggota 3](#s28) · [29 Hipotesis](#s29) · [30 Uji Asumsi](#s30) · [31 Paired t-test](#s31) · [32 CI Selisih](#s32) · [33 Effect Size](#s33) · [34 Sensitivitas](#s34) · [35 Interpretasi](#s35) · [36 Kesimpulan](#s36) · [37 Struktur File](#s37) · [38 Menjalankan](#s38) · [39 Unit Testing](#s39) · [40 Excel & Dokumentasi](#s40)

**🎓 BAGIAN II — Dataset Dosen: Breast Cancer**
[41 Latar Belakang](#s41) · [42 Sumber Data](#s42) · [43 Struktur Data](#s43) · [44 Konversi](#s44) · [45 Skenario Dosen](#s45) · [46 Anggota 2](#s46) · [47 Deskriptif](#s47) · [48 CI](#s48) · [49 Distribusi & Outlier](#s49) · [50 Anggota 3](#s50) · [51 Hipotesis](#s51) · [52 Asumsi](#s52) · [53 Paired t-test](#s53) · [54 CI & Effect Size](#s54) · [55 Sensitivitas](#s55) · [56 Interpretasi Praktis](#s56) · [57 Kesimpulan](#s57) · [58 Struktur File](#s58) · [59 Menjalankan](#s59) · [60 Unit Testing](#s60) · [61 Template Excel Dosen](#s61) · [62 Workbook Excel](#s62)

**Penutup** — [63 Perbandingan Temuan](#s63) · [64 Keterbatasan](#s64) · [65 Reproduksibilitas](#s65) · [66 Troubleshooting](#s66) · [67 Kontribusi](#s67) · [68 Referensi](#s68) · [69 Penutup](#s69)

---

<a id="s05"></a>
## 🔭 5. Overview Proyek

Proyek ini mengevaluasi dua model klasifikasi sederhana pada dua dimensi: **kecepatan inferensi** (ms) dan **konsistensi akurasi** (%). Setiap jalur analisis menghasilkan **30 pasangan pengamatan** (satu pasangan = hasil Decision Tree dan KNN pada fold yang sama), lalu dianalisis dengan statistik deskriptif dan inferensial (paired t-test, CI 95%, effect size, analisis sensitivitas).

**Temuan utama Healthcare (dari CSV hasil eksekusi aktual):**

| Indikator | Decision Tree | KNN |
|:--|--:|--:|
| Jumlah pasangan | 30 | 30 |
| Mean inferensi (per batch 300 observasi uji) | **1,001968 ms** | **10,826500 ms** |
| SD inferensi | 0,224227 ms | 1,375557 ms |
| Mean akurasi | 33,522222 % | 32,555556 % |
| Rasio mean latensi KNN/DT | **10,81×** (KNN lebih lambat) | |
| Pengurangan latensi DT terhadap KNN | **90,75 %** | |

> [!WARNING]
> Akurasi kedua model berada di sekitar 33 %, yaitu mendekati tingkat tebakan acak untuk tiga kelas seimbang (1/3 ≈ 33,33 %). Perbandingan akurasi pada Healthcare karenanya adalah perbandingan dua model yang performanya mendekati *chance level*, bukan bukti bahwa salah satu model berguna secara klinis.

---

<a id="s06"></a>
## 🧬 6. Konsep Dual Dataset

Repository memiliki **dua jalur analisis yang berdiri sendiri**.

| Aspek | 🌐 Dataset Global | 🎓 Dataset Dosen |
|:--|:--|:--|
| Dataset | Healthcare | Breast Cancer |
| Sumber | Kaggle | Excel Topik 09 pemberian dosen |
| Kedudukan | Penelitian utama | Analisis tambahan |
| Benchmarking | Eksperimen mandiri kelompok | Data pengukuran dari dosen |
| Model | Decision Tree dan KNN | Decision Tree dan KNN |
| Jumlah pasangan | 30 | 30 |
| Metrik | Waktu inferensi dan akurasi | Waktu inferensi dan akurasi |
| Statistik | Deskriptif dan inferensial | Deskriptif dan inferensial |
| Python | Versi Healthcare (`Dataset_global/`) | Versi Breast Cancer (`Data_Topik09/`) |
| Excel | Analisis Healthcare | Analisis Breast Cancer |
| Output | Folder tersendiri | Folder tersendiri |

Kedua dataset **dianalisis terpisah** untuk menghindari pencampuran karakteristik data, lingkungan eksperimen (perangkat, versi library, kondisi sistem), dan sumber data. **Data tidak digabung menjadi 60 pasangan.** Perbandingan antardataset (bagian [63](#s63)) hanya **deskriptif-interpretatif** terhadap pola temuan, bukan perbandingan terkontrol yang mengisolasi pengaruh dataset.

---

<a id="s07"></a>
## 📂 7. Arsitektur Repository

Struktur di bawah ini diambil dari folder aktual (perhatikan penamaan: `Dataset_global` dan `Data_Topik09`, bukan `Dataset_Dosen`). Folder `.venv`, `venv`, `__pycache__`, dan cache Python **bukan bagian distribusi** (sudah diabaikan oleh [`.gitignore`](.gitignore)).

```text
dt-knn-inference-benchmark/
│
├── Dataset_global/                      # 🌐 Penelitian utama: Healthcare
│   ├── Anggota 1/                       #    Benchmark (dataset, model, config, hasil mentah)
│   ├── Anggota 2/                       #    Validasi + statistik deskriptif
│   │   ├── 2_results/                   #    Output resmi (dari benchmark asli)
│   │   └── 2_results_PROVISIONAL/       #    ⚠️ Arsip lama, bukan hasil final
│   └── Anggota 3/                       #    Statistik inferensial
│       ├── 3_results/                   #    Output resmi (dari benchmark asli)
│       └── 3_results_PROVISIONAL/       #    ⚠️ Arsip lama, bukan hasil final
│
├── Data_Topik09/                        # 🎓 Analisis tambahan: Breast Cancer (dosen)
│   ├── Data_mentah/                     #    Data dosen + script konversi
│   ├── Anggota 2/2_results/             #    Output deskriptif
│   └── Anggota 3/3_results/             #    Output inferensial
│
├── README.md
├── requirements.txt
└── .gitignore
```

| Folder / Berkas | Fungsi |
|:--|:--|
| `Dataset_global/Anggota 1/` | Dataset kerja, `preprocessing.py`, `models.py`, `benchmark.py`, konfigurasi, protokol, spesifikasi, CSV benchmark asli |
| `Dataset_global/Anggota 2/` | Pembersihan, statistik deskriptif, distribusi, outlier Healthcare |
| `Dataset_global/Anggota 3/` | Asumsi, paired t-test, sensitivitas, interpretasi Healthcare |
| `Data_Topik09/Data_mentah/` | `Topik09_ML.csv` (asli dosen), `convert_csv.py`, `hasil_data_mentah.csv` |
| `Data_Topik09/Anggota 2` & `Anggota 3` | Script dan hasil analisis data dosen |
| `requirements.txt` | Daftar dependensi (**tanpa pin versi**: `pandas`, `numpy`, `scikit-learn`, `psutil`, `scipy`) |
| `.gitignore` | Mengabaikan venv, cache Python, berkas lingkungan, log, IDE |

<details>
<summary><b>📜 Daftar berkas lengkap (klik untuk membuka)</b></summary>

```text
Dataset_global/Anggota 1/    benchmark.py, models.py, preprocessing.py,
                             experiment_configuration.json, experiment_protocol.md,
                             hardware_software_specs.md, Healthcare_Dataset_Sample_3000.csv,
                             raw_benchmark_results.csv
Dataset_global/Anggota 2/    2_main.py, 2_data_cleaning.py, 2_descriptive_analysis.py,
                             2_distribution_analysis.py, 2_outlier_analysis.py, 2_test_analysis.py,
                             2_benchmark_from_report_ROUNDED.csv (arsip lama)
Dataset_global/Anggota 2/2_results/   11 CSV (lihat bagian 37)
Dataset_global/Anggota 3/    3_main.py, 3_data_validation.py, 3_assumption_analysis.py,
                             3_paired_t_test.py, 3_sensitivity_analysis.py, 3_interpretation.py,
                             3_test_analysis.py, 3_benchmark_from_member2_PROVISIONAL.csv (arsip lama)
Dataset_global/Anggota 3/3_results/   10 CSV (lihat bagian 37)
Data_Topik09/Data_mentah/    Topik09_ML.csv, convert_csv.py, hasil_data_mentah.csv
Data_Topik09/Anggota 2/      script 2_*.py (set yang sama), 2_results/ (11 CSV)
Data_Topik09/Anggota 3/      script 3_*.py (set yang sama), 3_results/ (10 CSV)
```

</details>

---

# 🌐 BAGIAN I — DATASET GLOBAL: HEALTHCARE

<a id="s08"></a>
## 🧠 8. Latar Belakang Penelitian

Machine learning menjadi kompetensi inti Teknik Informatika karena hampir setiap sistem cerdas, mulai dari rekomendasi, deteksi anomali, hingga pendukung keputusan, bergantung pada model prediktif. Ketika model dipasang pada layanan nyata, **waktu inferensi** menjadi kendala teknis: model yang akurat tetapi lambat dapat menghambat sistem yang melayani banyak permintaan atau berjalan pada perangkat terbatas.

Efisiensi komputasi dan akurasi saling berkaitan sebagai *trade-off*. Model yang lebih cepat belum tentu lebih akurat, dan sebaliknya. Selain rata-rata, **konsistensi performa** (sebaran hasil antar-pengulangan) juga penting: sistem yang sesekali sangat lambat sulit dijamin kualitas layanannya, sehingga ukuran penyebaran seperti simpangan baku dan koefisien variasi ikut dievaluasi.

**Decision Tree** adalah *eager learner*: pola dipelajari saat pelatihan menjadi struktur pohon, sehingga inferensi hanya menelusuri satu jalur dari akar ke daun. **KNN** adalah *lazy learner*: tidak ada model eksplisit, dan setiap prediksi menghitung jarak ke data latih. Perbedaan ini menimbulkan hipotesis awal bahwa DT lebih cepat saat inferensi; hipotesis tersebut perlu diuji secara empiris, bukan diasumsikan.

Waktu eksekusi sangat berfluktuasi akibat sistem operasi, cache, dan beban CPU, sehingga satu pengukuran tidak cukup. Karena itu dilakukan **benchmarking berulang**. **Statistik deskriptif** merangkum pusat dan sebaran, sedangkan **statistik inferensial** (uji hipotesis, interval kepercayaan, effect size) menilai apakah selisih yang teramati cukup besar dibanding variasi acak. Pengujian hipotesis memberi kerangka keputusan yang transparan dengan tingkat signifikansi α = 0,05.

<a id="s09"></a>
## ❓ 9. Rumusan Masalah

1. Bagaimana karakteristik deskriptif waktu inferensi dan akurasi Decision Tree dan KNN pada Healthcare Dataset?
2. Apakah terdapat perbedaan rata-rata waktu inferensi antara kedua model pada pasangan fold yang sama?
3. Apakah terdapat perbedaan rata-rata akurasi antara kedua model pada pasangan fold yang sama?
4. Seberapa besar selisih tersebut (interval kepercayaan dan effect size), dan seberapa konsisten hasilnya antar-fold dan antar-repeat?
5. Bagaimana keterbatasan metodologis (misalnya ketidakindependenan fold) memengaruhi interpretasi?

<a id="s10"></a>
## 🎯 10. Tujuan Penelitian

1. Mengukur waktu inferensi dan akurasi kedua model melalui benchmark berulang yang terkontrol dalam kode.
2. Menyajikan statistik deskriptif lengkap, distribusi, dan identifikasi pencilan.
3. Menguji perbedaan berpasangan dengan paired t-test dua arah (α = 0,05) beserta CI selisih dan effect size.
4. Melakukan analisis sensitivitas dan menyusun interpretasi yang jujur terhadap keterbatasan desain.

<a id="s11"></a>
## 🗃️ 11. Sumber dan Karakteristik Dataset

- **Dataset publik asli:** <https://www.kaggle.com/datasets/prasad22/healthcare-dataset>
- **Dataset kerja kelompok:** [`Healthcare_Dataset_Sample_3000.csv`](Dataset_global/Anggota%201/Healthcare_Dataset_Sample_3000.csv)

Dataset kerja adalah versi siap-model yang telah diolah kelompok: seluruh kolom numerik, dengan atribut kategorikal sudah berbentuk kolom biner (*one-hot*). Dokumentasi di repository **tidak mencatat** riwayat langkah transformasi dari data Kaggle ke berkas kerja, dan tidak mencatat arti angka label 0/1/2 pada target. Keduanya tidak dikarang di sini.

**Verifikasi dari berkas aktual** (dibaca dengan pandas sesuai konfigurasi):

| Properti | Nilai terverifikasi |
|:--|:--|
| Observasi | **3.000** |
| Atribut | **32** (31 prediktor + 1 target) |
| Target | `Test_Results_Target` (klasifikasi 3 kelas: 0, 1, 2) |
| Distribusi kelas | 0 → **1.000**, 1 → **1.000**, 2 → **1.000** (seimbang) |
| Missing value | 0 |
| Baris duplikat | 0 |
| Tipe | 31 kolom `int64`, 1 kolom `float64` (`Billing Amount`) |
| Delimiter | titik koma `;` |
| Desimal | koma `,` |
| Encoding | `utf-8-sig` |

Contoh data (3 baris pertama, sebagian kolom, dari CSV aktual):

| Age | Gender | Billing Amount | Length_of_Stay | Blood Type_AB- | Medical Condition_Arthritis | Admission Type_Elective | … | Test_Results_Target |
|--:|--:|--:|--:|--:|--:|--:|:--:|--:|
| 69 | 0 | 29815,54 | 6 | 1 | 1 | 1 | … | 1 |
| 61 | 0 | 790,08 | 12 | 0 | 0 | 0 | … | 1 |
| 39 | 0 | 45625,13 | 6 | 0 | 0 | 0 | … | 1 |

Ringkasan atribut numerik utama: `Age` 13–88 (mean 51,522); `Billing Amount` 53,26–190.021,48 (mean 26.181,66); `Length_of_Stay` 1–30 (mean 15,513); `Gender` 0 = 1.541 baris, 1 = 1.459 baris (arti kode tidak didokumentasikan).

<a id="s12"></a>
## 📖 12. Kamus Atribut

| Kelompok atribut | Jumlah | Kolom aktual |
|:--|:--:|:--|
| Age, Gender, Billing Amount, Length_of_Stay | 4 | numerik / biner |
| Blood Type | 8 | `A+`, `A-`, `AB+`, `AB-`, `B+`, `B-`, `O+`, `O-` |
| Medical Condition | 6 | Arthritis, Asthma, Cancer, Diabetes, Hypertension, Obesity |
| Insurance Provider | 5 | Aetna, Blue Cross, Cigna, Medicare, UnitedHealthcare |
| Admission Type | 3 | Elective, Emergency, Urgent |
| Medication | 5 | Aspirin, Ibuprofen, Lipitor, Paracetamol, Penicillin |
| Test_Results_Target | 1 | target |
| **Total** | **32** | 31 prediktor + 1 target |

<a id="s13"></a>
## 🧹 13. Data Preparation dan Preprocessing

Modul [`preprocessing.py`](Dataset_global/Anggota%201/preprocessing.py) memuat dataset memakai parameter dari konfigurasi dan menjalankan *assertion* integritas:

| Pemeriksaan | Implementasi |
|:--|:--|
| Jumlah baris | `len(df) == 3000` |
| Jumlah kolom | `df.shape[1] == 32` |
| Missing value | `df.isna().sum().sum() == 0` |
| Tipe data | semua kolom numerik |
| Kolom target | `Test_Results_Target` harus ada |
| Fitur | `X.shape[1] == 31` |

Pemisahan `X` (31 fitur) dan `y` (target) dilakukan di sini. **Penskalaan tidak dilakukan di preprocessing**, melainkan di dalam `Pipeline` (bagian [14–15](#s14)) agar parameter skala hanya dipelajari dari data latih tiap fold.

<a id="s14"></a>
## 🌳 14. Decision Tree

**Konsep.** Pohon keputusan memecah data secara rekursif berdasarkan aturan ambang pada fitur. *Root node* memuat seluruh data latih; *internal node* menguji satu fitur terhadap ambang; *branch* adalah hasil uji; *leaf node* menyimpan label kelas.

- **Training:** algoritma memilih pemisahan yang paling menurunkan ketidakmurnian (secara default `DecisionTreeClassifier` scikit-learn memakai kriteria Gini) hingga kondisi berhenti terpenuhi.
- **Inferensi:** observasi ditelusuri (*tree traversal*) dari akar sampai daun sesuai hasil uji tiap node.
- **Kedalaman dan waktu:** semakin dalam jalur yang harus dilalui, semakin banyak uji per observasi. Pada proyek ini `dt_params` hanya `{"random_state": 42}`, sehingga kedalaman tidak dibatasi dan hasil nyata bergantung pada pohon yang terbentuk.
- **Kelebihan:** inferensi cepat, interpretabel. **Keterbatasan:** rentan *overfitting* tanpa pembatasan, tidak stabil terhadap perubahan data kecil.

```mermaid
flowchart TD
    R["Root: uji fitur A <= ambang"] -->|ya| N1["Node: uji fitur B <= ambang"]
    R -->|tidak| L3(["Leaf: kelas 2"])
    N1 -->|ya| L1(["Leaf: kelas 0"])
    N1 -->|tidak| L2(["Leaf: kelas 1"])
    classDef root fill:#142D47,stroke:#0D9488,color:#fff
    classDef node fill:#0D9488,stroke:#142D47,color:#fff
    classDef leaf fill:#22C55E,stroke:#142D47,color:#06210f
    class R root
    class N1 node
    class L1,L2,L3 leaf
```

> *Ilustrasi konsep. Diagram ini bukan pohon aktual hasil pelatihan pada Healthcare Dataset.*

<a id="s15"></a>
## 🎯 15. K-Nearest Neighbors

- **Lazy learning:** `fit()` hanya menyimpan data latih; pekerjaan utama terjadi saat `predict()`.
- **Tetangga terdekat:** untuk tiap observasi uji dicari **K = 5** observasi latih dengan jarak terkecil.
- **Jarak:** metrik default `KNeighborsClassifier` adalah Minkowski dengan p = 2, yaitu **jarak Euclidean**: d(x, y) = √Σ(xᵢ − yᵢ)².
- **Majority voting:** kelas yang paling banyak di antara 5 tetangga menjadi prediksi.
- **Ukuran data latih:** semakin banyak data latih, semakin banyak jarak yang harus dihitung per prediksi (bergantung pada algoritma pencarian tetangga yang dipilih scikit-learn secara otomatis).
- **Dimensi fitur:** pada dimensi tinggi jarak cenderung kurang membedakan (*curse of dimensionality*); di sini 31 fitur, banyak di antaranya biner.
- **Kelebihan:** sederhana, tanpa fase pelatihan berat. **Keterbatasan:** inferensi lebih mahal, sensitif terhadap skala fitur.

```mermaid
flowchart LR
    Q(["Observasi uji"]) --> D["Hitung jarak Euclidean ke data latih"]
    D --> S["Pilih K = 5 tetangga terdekat"]
    S --> V{"Majority voting"}
    V --> P(["Kelas prediksi"])
    classDef q fill:#2563EB,stroke:#142D47,color:#fff
    classDef k fill:#7C3AED,stroke:#142D47,color:#fff
    class Q,P q
    class D,S,V k
```

> *Ilustrasi konsep alur prediksi KNN.*

### 📐 StandardScaler

$$z = \frac{x - \mu}{\sigma}$$

`StandardScaler` mengubah tiap fitur menjadi rata-rata 0 dan simpangan baku 1. Tanpa itu, fitur berskala besar (misalnya `Billing Amount` hingga 190.021) mendominasi jarak Euclidean. Pada proyek ini scaler dipasang di **kedua** pipeline (DT dan KNN) agar perlakuan input identik, dan karena `Pipeline.fit()` dipanggil hanya pada `X_train`, **μ dan σ dipelajari hanya dari data latih** lalu diterapkan ke data uji (mencegah *data leakage*).

> [!NOTE]
> Tidak ada klaim kompleksitas komputasi (Big-O) tertentu untuk kedua model di sini. Waktu nyata bergantung pada implementasi scikit-learn, pilihan algoritma internal, dan konfigurasi estimator; yang dilaporkan adalah **hasil pengukuran empiris**.

<a id="s16"></a>
## ⚖️ 16. Perbandingan Karakteristik Algoritma

| Aspek | 🌳 Decision Tree | 🎯 KNN (K = 5) |
|:--|:--|:--|
| Tipe belajar | Eager | Lazy |
| Saat `fit()` | Membangun pohon | Menyimpan data latih |
| Saat `predict()` | Menelusuri pohon | Menghitung jarak ke data latih |
| Sensitivitas skala | Rendah (tetap diskalakan di pipeline) | Tinggi |
| Parameter di proyek | `random_state=42` | `n_neighbors=5` |
| Interpretabilitas | Tinggi | Rendah |
| Hipotesis kecepatan inferensi | Lebih cepat | Lebih lambat |

<a id="s17"></a>
## 💻 17. Konfigurasi Hardware dan Software

**Perangkat benchmark (Anggota 1)**, tercatat otomatis di [`hardware_software_specs.md`](Dataset_global/Anggota%201/hardware_software_specs.md) (eksekusi `2026-12-04 14:17:42 SE Asia Standard Time (UTC+0700)`):

| Komponen | Spesifikasi | Sumber |
|:--|:--|:--|
| Sistem operasi | Windows 11 (AMD64) | tercatat otomatis |
| Prosesor | 13th Gen Intel(R) Core(TM) i7-13620H | tercatat otomatis |
| Core / thread | 10 core / 16 thread | tercatat otomatis |
| Frekuensi saat eksekusi | 2400 MHz (maks 2400 MHz menurut psutil) | tercatat otomatis |
| RAM | 15,67 GB (≈ 16 GB) | tercatat otomatis |
| Python | 3.10.11 (CPython) | tercatat otomatis |
| NumPy / Pandas | 2.2.6 / 2.3.3 | tercatat otomatis |
| scikit-learn / psutil | 1.7.2 / 7.2.2 | tercatat otomatis |
| Laptop | Lenovo IdeaPad Slim 3 | keterangan tim, tidak dicatat `benchmark.py` |
| Storage / GPU | SSD NVMe / Intel UHD Graphics | keterangan tim, tidak dicatat `benchmark.py` |

> [!IMPORTANT]
> Benchmark berjalan pada **CPU** memakai scikit-learn. Tidak ada kode yang memakai GPU, sehingga GPU **tidak** dianggap berperan.

**Environment analisis statistik (Anggota 2 dan 3)** berbeda peran dari perangkat benchmark. Pada pemeriksaan audit ini, script dijalankan dengan Python 3.10.11, NumPy 2.2.6, Pandas 2.3.3, **SciPy 1.15.3**, scikit-learn 1.7.2, psutil 7.2.2. SciPy hanya dipakai oleh analisis statistik. Perhitungan statistik tidak bergantung pada kecepatan perangkat, tetapi **angka latensi** hanya berlaku untuk perangkat benchmark Anggota 1. `requirements.txt` tidak mengunci versi, sehingga versi di atas adalah versi yang terverifikasi, bukan yang dipaksakan.

<a id="s18"></a>
## 🧪 18. Metodologi Eksperimen

1. Dataset divalidasi (3.000 × 32).
2. Dua pipeline dibuat: `StandardScaler → DecisionTreeClassifier` dan `StandardScaler → KNeighborsClassifier(K=5)`.
3. *Warm-up* dijalankan satu kali di luar pencatatan.
4. Untuk 30 split (RepeatedStratifiedKFold) kedua model dilatih pada **data latih yang sama** dan diuji pada **data uji yang sama** (desain berpasangan).
5. Per fold dicatat waktu inferensi rata-rata dan akurasi tiap model → `raw_benchmark_results.csv`.
6. Anggota 2 memvalidasi dan menghitung statistik deskriptif; Anggota 3 melakukan inferensi.

<a id="s19"></a>
## 🔁 19. Repeated Stratified K-Fold Cross-Validation

Konfigurasi aktual ([`experiment_configuration.json`](Dataset_global/Anggota%201/experiment_configuration.json) dan [`benchmark.py`](Dataset_global/Anggota%201/benchmark.py)):

| Parameter | Nilai |
|:--|--:|
| Jumlah fold (`cv_n_splits`) | 10 |
| Jumlah repeat (`cv_n_repeats`) | 3 |
| Jumlah pasangan | 30 |
| Random state | 42 |
| Data latih per fold | 2.700 (3.000 × 9/10) |
| Data uji per fold | 300 (3.000 × 1/10) |
| Pengulangan `predict` per model per fold (`inference_repeats_per_fold`) | 20 |

```mermaid
flowchart LR
    A[("Dataset<br/>3.000 baris")] --> B["Stratified Split<br/>10 fold"]
    B --> C["Training<br/>2.700 baris"]
    C --> D["Testing<br/>300 baris"]
    D --> E["Ukur DT dan KNN<br/>20x predict"]
    E --> F{"Repeat ke-1..3<br/>selesai?"}
    F -->|belum| B
    F -->|sudah| G[["raw_benchmark_results.csv<br/>30 pasangan"]]
    classDef data fill:#2563EB,stroke:#142D47,color:#fff
    classDef dt fill:#0D9488,stroke:#142D47,color:#fff
    classDef out fill:#142D47,stroke:#0891B2,color:#fff
    class A data
    class B,C,D,E dt
    class F,G out
```

**Tiga angka yang tidak boleh tertukar:**

| Angka | Arti |
|:--|:--|
| **3.000** | observasi pada dataset |
| **30** | pasangan pengukuran (3 repeat × 10 fold); ini ukuran sampel paired t-test |
| **1.200** | pemanggilan `predict` terukur per jalur (30 fold × 20 pengulangan × 2 model) |

> [!WARNING]
> Meskipun ada 30 pasangan, fold-fold tersebut **tidak otomatis independen**: data latih antar-fold saling tumpang tindih, dan ketiga repeat memakai ulang dataset yang sama. Seluruh inferensi berikutnya karenanya bersifat **nominal**.

<a id="s20"></a>
## ⏱️ 20. Protokol Benchmarking

| Tahap | Implementasi dalam kode |
|:--|:--|
| Pembacaan konfigurasi | `load_config()` membaca JSON |
| Validasi dataset | `load_and_validate_data()` |
| Pembuatan model | `get_models()` → dua `Pipeline` baru **per fold** |
| Pembagian data | `RepeatedStratifiedKFold(10, 3, random_state=42)` |
| Training | `fit(X_train, y_train)` untuk kedua model |
| Warm-up | satu `fit` + `predict` pada split pertama, tidak dicatat |
| Pengukuran | `measure_inference_time_ms()` |
| Evaluasi akurasi | `accuracy_score(y_test, y_pred) * 100` |
| Ekspor | `to_csv(..., sep=",", decimal=".")` |

**Fungsi komponen kontrol:**

- `time.perf_counter()` — penghitung waktu beresolusi tinggi dan monoton.
- **Random seed** (`random_state=42`) — split dan `DecisionTreeClassifier` reproduktif.
- **Garbage collector** — `gc.disable()` sebelum dan `gc.enable()` (di `finally`) sesudah blok pengukuran, agar jeda pembersihan memori tidak tercampur.
- **Pengulangan pengukuran** — `predict` dipanggil 20 kali per model per fold dan dirata-rata.

**Kontrol yang benar-benar ada di kode:** warm-up, GC dinonaktifkan sementara, 20 pengulangan, seed tetap, split identik untuk kedua model.

**Rekomendasi lingkungan yang tertulis di `experiment_protocol.md` tetapi tidak ada bukti pelaksanaannya di repository:** charger terpasang, Windows Power Mode "Best Performance", menutup aplikasi berat. Kondisi ini tidak dapat diverifikasi dari CSV maupun log, sehingga tidak diklaim telah diterapkan.

```python
# benchmark.py — fungsi pengukuran (kode aktual)
gc.disable()
try:
    start_time = time.perf_counter()
    for _ in range(repeats):
        y_pred = model.predict(X_test)
    elapsed_seconds = time.perf_counter() - start_time
finally:
    gc.enable()
mean_latency_ms = (elapsed_seconds / repeats) * 1000.0
```

### 📐 Metrik

$$\text{Inference Time (ms)} = \frac{\text{Total durasi prediksi (detik)}}{\text{Jumlah pengulangan}} \times 1.000$$

$$\text{Accuracy (\%)} = \frac{\text{Jumlah prediksi benar}}{\text{Jumlah data uji}} \times 100\%$$

> [!IMPORTANT]
> Waktu inferensi Healthcare adalah **rata-rata durasi `predict` satu batch uji berisi 300 observasi**, termasuk overhead pipeline (`StandardScaler.transform` + prediksi model). Nilai ini **bukan** waktu inferensi satu pasien.

<a id="s21"></a>
## 🛠️ 21. Anggota 1 — System and Benchmarking Engineer

**M. Rafiq Al-ghifari (12550111036)** menyusun seluruh komponen benchmark pada `Dataset_global/Anggota 1/`:

| File | Fungsi |
|:--|:--|
| [`preprocessing.py`](Dataset_global/Anggota%201/preprocessing.py) | Persiapan dan validasi data |
| [`models.py`](Dataset_global/Anggota%201/models.py) | Pipeline DT dan KNN |
| [`benchmark.py`](Dataset_global/Anggota%201/benchmark.py) | Pelaksanaan benchmark + pencatatan spesifikasi |
| [`experiment_configuration.json`](Dataset_global/Anggota%201/experiment_configuration.json) | Parameter eksperimen |
| [`experiment_protocol.md`](Dataset_global/Anggota%201/experiment_protocol.md) | Dokumentasi prosedur |
| [`hardware_software_specs.md`](Dataset_global/Anggota%201/hardware_software_specs.md) | Spesifikasi perangkat (dibuat otomatis) |
| [`raw_benchmark_results.csv`](Dataset_global/Anggota%201/raw_benchmark_results.csv) | Hasil benchmark asli |

```mermaid
flowchart LR
    C["experiment_configuration.json"] --> P["preprocessing.py<br/>load + assert"]
    P --> M["models.py<br/>Pipeline DT & KNN"]
    M --> B["benchmark.py<br/>warm-up, 30 fold, ukur"]
    B --> R[["raw_benchmark_results.csv"]]
    B --> H[["hardware_software_specs.md"]]
    classDef a fill:#142D47,stroke:#2563EB,color:#fff
    class C,P,M,B,R,H a
```

```python
# models.py — kode aktual (ringkas)
"DecisionTree": Pipeline([("scaler", StandardScaler()),
                          ("clf", DecisionTreeClassifier(**dt_params))]),
"KNN":          Pipeline([("scaler", StandardScaler()),
                          ("clf", KNeighborsClassifier(**knn_params))]),
```

```python
# benchmark.py — validasi silang berulang (kode aktual)
cv = RepeatedStratifiedKFold(n_splits=n_splits, n_repeats=n_repeats, random_state=random_state)
```

<a id="s22"></a>
## 🧾 22. Hasil Benchmark Mentah

**Sumber utama Healthcare = [`raw_benchmark_results.csv`](Dataset_global/Anggota%201/raw_benchmark_results.csv)** (CSV asli Anggota 1; SHA-256 `189ef35f…ecf2c`, tercatat oleh Anggota 2 dan 3). Berkas `2_benchmark_from_report_ROUNDED.csv` dan `3_benchmark_from_member2_PROVISIONAL.csv` adalah **data lama** dari masa ketika CSV asli belum tersedia (dibulatkan/transkripsi laporan) dan **tidak dipakai** pada hasil final; folder `*_results_PROVISIONAL` juga arsip dan **tidak digabung** dengan hasil asli.

Struktur 7 atribut, 30 baris, sudah diperiksa (tidak ada missing value, tidak ada pasangan ganda):

| Atribut | Arti |
|:--|:--|
| `Run_ID` | 1–30 |
| `Repeat` | 1–3 |
| `Fold` | 1–10 |
| `DT_Inference_ms`, `KNN_Inference_ms` | rata-rata waktu `predict` batch 300 observasi (ms) |
| `DT_Accuracy_pct`, `KNN_Accuracy_pct` | akurasi (%) |

Cuplikan 5 baris pertama (CSV aktual):

| Run_ID | Repeat | Fold | DT_Inference_ms | KNN_Inference_ms | DT_Accuracy_pct | KNN_Accuracy_pct |
|--:|--:|--:|--:|--:|--:|--:|
| 1 | 1 | 1 | 0,952320 | 12,313500 | 32,666667 | 30,000000 |
| 2 | 1 | 2 | 1,257840 | 12,167425 | 30,000000 | 30,666667 |
| 3 | 1 | 3 | 0,837600 | 10,417635 | 38,666667 | 34,333333 |
| 4 | 1 | 4 | 1,043970 | 12,579985 | 31,000000 | 30,000000 |
| 5 | 1 | 5 | 0,846330 | 8,282850 | 40,000000 | 36,000000 |

<a id="s23"></a>
## 📊 23. Anggota 2 — Data Management and Descriptive Analyst

**Fatimah Azzahra (12550120340)** membangun modul validasi, statistik deskriptif, distribusi, dan outlier pada `Dataset_global/Anggota 2/`.

| File | Input | Proses | Output |
|:--|:--|:--|:--|
| [`2_main.py`](Dataset_global/Anggota%202/2_main.py) | CSV Anggota 1 (default) | Orkestrasi, dashboard terminal (`--plain` untuk tampilan polos) | 11 CSV di `2_results/` |
| [`2_data_cleaning.py`](Dataset_global/Anggota%202/2_data_cleaning.py) | CSV benchmark | Validasi header, tipe, rentang, kelengkapan pasangan | data bersih + audit |
| [`2_descriptive_analysis.py`](Dataset_global/Anggota%202/2_descriptive_analysis.py) | data bersih | Selisih berpasangan, statistik, SE, CI | statistik, perbandingan, per-repeat |
| [`2_distribution_analysis.py`](Dataset_global/Anggota%202/2_distribution_analysis.py) | data berpasangan | Histogram (6 kelas), Q-Q, ringkasan boxplot | tabel distribusi |
| [`2_outlier_analysis.py`](Dataset_global/Anggota%202/2_outlier_analysis.py) | data + ringkasan | Pagar Tukey (1,5 × IQR) | outlier lengkap + yang ditandai |
| [`2_test_analysis.py`](Dataset_global/Anggota%202/2_test_analysis.py) | — | 12 pengujian unit | — |

```mermaid
flowchart LR
    A["Raw Benchmark"] --> B["Validation"] --> C["Data Cleaning"] --> D["Descriptive Statistics"] --> E["Distribution"] --> F["Outlier Analysis"] --> G["CSV Export"] --> H["Excel Validation"]
    classDef s fill:#0891B2,stroke:#142D47,color:#fff
    classDef x fill:#059669,stroke:#142D47,color:#fff
    class A,B,C,D,E,F,G s
    class H x
```

> *Tahap "Excel Validation" adalah rancangan alur kerja kelompok; workbook Excel belum tersedia di repository sehingga validasinya tidak dilaporkan di sini (lihat [bagian 40](#s40)).*

**Validasi yang dilakukan** (hasil di [`2_data_validation.csv`](Dataset_global/Anggota%202/2_results/2_data_validation.csv)): header 7 kolom wajib, missing value, nilai tidak valid/tipe non-numerik, duplikasi (identik dihapus, konflik ditolak), latensi positif, akurasi 0–100 %, `Run_ID`/`Repeat`/`Fold`, kelengkapan 30 pasangan unik, serta kesesuaian dengan CSV asli (hash SHA-256). Hasil Healthcare: `input_records=30`, `missing_values=0`, `invalid_values=0`, `unique_pairs=30`, `outliers_removed=0`, `imputed_values=0`, **`validation_status=PASS`**.

> [!NOTE]
> **Pencilan tidak otomatis dihapus.** Observasi di luar pagar Tukey hanya **ditandai** (`Action = RETAIN`); seluruh pasangan valid dipertahankan.

<a id="s24"></a>
## 📈 24. Statistik Deskriptif Lengkap (Healthcare)

Sumber: [`2_descriptive_statistics.csv`](Dataset_global/Anggota%202/2_results/2_descriptive_statistics.csv). N = 30 pasangan. Selisih = KNN − DT. Satuan: inferensi ms, akurasi % (selisih dalam *percentage point*, pp).

| Statistik | DT inferensi (ms) | KNN inferensi (ms) | DT akurasi (%) | KNN akurasi (%) | Selisih inferensi (ms) | Selisih akurasi (pp) |
|:--|--:|--:|--:|--:|--:|--:|
| Count | 30 | 30 | 30 | 30 | 30 | 30 |
| Sum | 30,059050 | 324,795010 | 1005,666667 | 976,666667 | 294,735960 | −29,000000 |
| **Mean** | **1,001968** | **10,826500** | **33,522222** | **32,555556** | 9,824532 | −0,966667 |
| Median | 0,911503 | 10,482428 | 33,000000 | 33,000000 | 9,720705 | −0,500000 |
| Varians sampel | 0,050278 | 1,892157 | 12,993742 | 6,523627 | 1,894916 | 16,807280 |
| **SD sampel** | **0,224227** | **1,375557** | 3,604683 | 2,554139 | 1,376559 | 4,099668 |
| Minimum | 0,685845 | 8,282850 | 28,666667 | 27,666667 | 7,212800 | −8,666667 |
| Maksimum | 1,762510 | 12,848620 | 41,666667 | 36,666667 | 12,012180 | 7,000000 |
| Range | 1,076665 | 4,565770 | 13,000000 | 9,000000 | 4,799380 | 15,666667 |
| Q1 | 0,850578 | 9,742658 | 31,000000 | 30,416667 | 8,793934 | −3,333333 |
| Q3 | 1,161042 | 12,276981 | 35,583333 | 34,333333 | 10,886404 | 1,583333 |
| IQR | 0,310465 | 2,534324 | 4,583333 | 3,916667 | 2,092470 | 4,916667 |
| Lower Fence | 0,384880 | 5,941172 | 24,125000 | 24,541667 | 5,655229 | −10,708333 |
| Upper Fence | 1,626740 | 16,078467 | 42,458333 | 40,208333 | 14,025109 | 8,958333 |
| Jumlah outlier | **1** | 0 | 0 | 0 | 0 | 0 |
| CV (%) | 22,3786 | 12,7055 | 10,7531 | 7,8455 | — | — |
| Skewness | 1,370630 | 0,006071 | 0,726924 | −0,236370 | −0,080134 | −0,051217 |
| Excess kurtosis | 3,067960 | −1,150206 | −0,115554 | −0,857434 | −1,051598 | −0,129544 |
| Standard error | 0,040938 | 0,251141 | 0,658122 | 0,466320 | 0,251324 | 0,748494 |
| CI 95% bawah | 0,918241 | 10,312859 | 32,176211 | 31,601824 | 9,310516 | −2,497508 |
| CI 95% atas | 1,085696 | 11,340142 | 34,868233 | 33,509287 | 10,338548 | 0,564175 |

CV tidak dihitung untuk selisih karena rata-rata selisih dapat mendekati nol atau bertanda negatif.

**Konsistensi angka dengan acuan:** mean inferensi 1,001968 ms (DT) dan 10,826500 ms (KNN), SD 0,224227 dan 1,375557 ms, mean akurasi 33,522222 % dan 32,555556 % — **sama** dengan hasil eksekusi aktual. Rasio mean latensi KNN/DT = 10,826500 / 1,001968 = **10,805** (≈ 10,81×), pengurangan latensi DT = (10,826500 − 1,001968) / 10,826500 = **90,75 %**. Angka PROVISIONAL lama (0,890970 ms dan 10,618383 ms) **bukan** hasil final.

### 📐 Rumus, Excel, Python, dan Substitusi

| Ukuran | Rumus | Excel | Python | Substitusi (DT inferensi) |
|:--|:--|:--|:--|:--|
| Mean | x̄ = Σxᵢ / n | `=AVERAGE(D2:D31)` | `s.mean()` | 30,059050 / 30 = 1,001968 |
| Varians sampel | s² = Σ(xᵢ−x̄)² / (n−1) | `=VAR.S(...)` | `s.var(ddof=1)` | 0,050278 |
| SD sampel | s = √s² | `=STDEV.S(...)` | `s.std(ddof=1)` | √0,050278 = 0,224227 |
| Standard error | SE = s / √n | `=STDEV.S(...)/SQRT(30)` | `s/np.sqrt(n)` | 0,224227 / 5,477226 = 0,040938 |
| IQR | Q3 − Q1 | `=QUARTILE.INC(r,3)-QUARTILE.INC(r,1)` | `quantile([.25,.75])` | 1,161042 − 0,850578 = 0,310465 |
| Pagar Tukey | Q1 − 1,5·IQR ; Q3 + 1,5·IQR | rumus sel | `q1-1.5*iqr` | 0,384880 ; 1,626740 |
| CV | (s / x̄) × 100 % | `=STDEV.S/AVERAGE*100` | `s.std(ddof=1)/s.mean()*100` | 0,224227/1,001968×100 = 22,3786 % |
| CI 95 % | x̄ ± t₀,₉₇₅;₂₉ · SE | `=AVERAGE ± T.INV.2T(0.05,29)*SE` | `stats.t.ppf(.975, 29)` | 1,001968 ± 2,045230 × 0,040938 = [0,918241 ; 1,085696] |
| Skewness / excess kurtosis | momen ke-3 / ke-4 terstandar | `=SKEW` / `=KURT` | `stats.skew`, `stats.kurtosis` | 1,370630 / 3,067960 |

> *Kuartil memakai interpolasi linear (setara `QUARTILE.INC`). Rumus Excel adalah padanan fungsional; workbook Excel resmi belum tersedia di repository.*

**Variabilitas absolut vs relatif.** SD (absolut) berkarakter satuan yang sama dengan data: SD KNN (1,376 ms) jauh lebih besar dari SD DT (0,224 ms). Namun koefisien variasi (relatif terhadap mean) menunjukkan sebaliknya: DT **22,38 %** vs KNN **12,71 %**. Artinya KNN lebih berfluktuasi secara absolut, tetapi DT relatif lebih tidak stabil terhadap ukuran latensinya sendiri; satu nilai DT (1,762510 ms, Run 26) berada di atas pagar atas.

<a id="s25"></a>
## 🖼️ 25. Distribusi Frekuensi dan Visualisasi

Sumber: [`2_histogram_distribution.csv`](Dataset_global/Anggota%202/2_results/2_histogram_distribution.csv), [`2_boxplot_summary.csv`](Dataset_global/Anggota%202/2_results/2_boxplot_summary.csv), [`2_qqplot_data.csv`](Dataset_global/Anggota%202/2_results/2_qqplot_data.csv). Pada hasil dihitung 6 kelas per metrik (inferensi DT dan KNN memakai kelas bersama sehingga seluruh DT jatuh di kelas pertama).

| Kelas akurasi (%) | Frekuensi DT | Frekuensi KNN |
|:--|--:|--:|
| 27,667 – 30,000 | 5 | 4 |
| 30,000 – 32,333 | 8 | 8 |
| 32,333 – 34,667 | 8 | 12 |
| 34,667 – 37,000 | 4 | 6 |
| 37,000 – 39,333 | 2 | 0 |
| 39,333 – 41,667 | 3 | 0 |

| Kelas inferensi (ms) | Frekuensi DT | Frekuensi KNN |
|:--|--:|--:|
| 0,686 – 2,713 | 30 | 0 |
| 2,713 – 4,740 | 0 | 0 |
| 4,740 – 6,767 | 0 | 0 |
| 6,767 – 8,794 | 0 | 2 |
| 8,794 – 10,821 | 0 | 14 |
| 10,821 – 12,849 | 0 | 14 |

> [!WARNING]
> **Grafik PNG belum tersedia.** Repository tidak memuat berkas gambar. Karena itu tidak ada gambar yang ditampilkan, dan tidak ada gambar lama yang dipakai sebagai pengganti. Daftar grafik yang direncanakan beserta **data CSV pembentuknya** (sudah tersedia) adalah:

| Grafik | Satuan | Sumber data (CSV aktual) | Status |
|:--|:--|:--|:--|
| Histogram inferensi / akurasi | ms / % | `2_histogram_distribution.csv` | Data ✅ · gambar belum ada |
| Boxplot inferensi / akurasi | ms / % | `2_boxplot_summary.csv` | Data ✅ · gambar belum ada |
| Perbandingan mean + error bar CI 95 % | ms / % | `2_descriptive_statistics.csv` | Data ✅ · gambar belum ada |
| Perbandingan per fold | ms / % | `2_cleaned_benchmark_results.csv` | Data ✅ · gambar belum ada |
| Analisis per repeat | ms / % | `2_statistics_by_repeat.csv` | Data ✅ · gambar belum ada |
| Distribusi selisih | ms / pp | `2_paired_differences.csv` | Data ✅ · gambar belum ada |
| Q-Q plot | kuantil | `2_qqplot_data.csv`, `3_qqplot_data.csv` | Data ✅ · gambar belum ada |
| Kurva distribusi t, effect size, CI selisih | — | `3_paired_t_test.csv`, `3_effect_size_ci.csv` | Data ✅ · gambar belum ada |

Satu-satunya visual yang dapat digambarkan langsung dari hasil aktual saat ini adalah ringkasan mean berikut (data: `2_descriptive_statistics.csv`).

```mermaid
xychart-beta
    title "Mean waktu inferensi per batch 300 observasi (ms) - Healthcare"
    x-axis ["Decision Tree", "KNN"]
    y-axis "ms" 0 --> 12
    bar [1.001968, 10.8265]
```

<a id="s26"></a>
## 📏 26. Confidence Interval 95%

CI t 95 % untuk mean (df = 29, t kritis = 2,045230), **nominal** karena independensi antar-fold tidak terjamin.

| Metrik | Mean | SE | CI bawah | CI atas |
|:--|--:|--:|--:|--:|
| DT inferensi (ms) | 1,001968 | 0,040938 | 0,918241 | 1,085696 |
| KNN inferensi (ms) | 10,826500 | 0,251141 | 10,312859 | 11,340142 |
| DT akurasi (%) | 33,522222 | 0,658122 | 32,176211 | 34,868233 |
| KNN akurasi (%) | 32,555556 | 0,466320 | 31,601824 | 33,509287 |

CI inferensi DT dan KNN tidak beririsan (batas atas DT 1,086 ms ≪ batas bawah KNN 10,313 ms), sedangkan CI akurasi saling tumpang tindih dan mencakup 33,33 %.

<a id="s27"></a>
## 🔍 27. Analisis Konsistensi dan Outlier

**Outlier (pagar Tukey 1,5 × IQR)** — hanya satu pencilan di antara 4 metrik utama dan 2 selisih: **Run 26 (Repeat 3, Fold 6), DT inferensi = 1,762510 ms** (> pagar atas 1,626740 ms), status `HIGH`, `Action = RETAIN`. Penyebabnya tidak dapat disimpulkan dari data (dapat berupa fluktuasi sistem), sehingga tidak diklaim.

**Konsistensi per repeat** ([`2_statistics_by_repeat.csv`](Dataset_global/Anggota%202/2_results/2_statistics_by_repeat.csv)):

| Repeat | Mean DT (ms) | SD DT | Mean KNN (ms) | SD KNN | Mean akurasi DT (%) | Mean akurasi KNN (%) |
|:--:|--:|--:|--:|--:|--:|--:|
| 1 | 0,961248 | 0,174701 | 11,515569 | 1,502078 | 33,500000 | 32,633333 |
| 2 | 0,950608 | 0,162433 | 10,510664 | 0,924253 | 34,033333 | 32,500000 |
| 3 | 1,094048 | 0,301508 | 10,453268 | 1,480972 | 33,033333 | 32,533333 |

Arah selisih latensi konsisten: DT lebih cepat pada **30 dari 30** pasangan. Pada akurasi, DT lebih tinggi pada 17 pasangan dan KNN pada 13, tanpa pola konsisten.

<a id="s28"></a>
## 🧮 28. Anggota 3 — Inferential Statistical Analyst

**Reysa Priatna (12550111074)** membangun modul inferensial pada `Dataset_global/Anggota 3/`.

| File | Fungsi |
|:--|:--|
| [`3_main.py`](Dataset_global/Anggota%203/3_main.py) | Orkestrasi + dashboard terminal; 10 CSV ke `3_results/` |
| [`3_data_validation.py`](Dataset_global/Anggota%203/3_data_validation.py) | Validasi pasangan, penentuan kualitas sumber (hash terhadap sumber resmi) |
| [`3_assumption_analysis.py`](Dataset_global/Anggota%203/3_assumption_analysis.py) | Shapiro-Wilk, Levene (diagnostik), pagar Tukey, data Q-Q |
| [`3_paired_t_test.py`](Dataset_global/Anggota%203/3_paired_t_test.py) | Paired t-test manual + verifikasi SciPy, CI, Cohen's dz, koreksi Holm |
| [`3_sensitivity_analysis.py`](Dataset_global/Anggota%203/3_sensitivity_analysis.py) | Wilcoxon, corrected resampled t, konsistensi per repeat |
| [`3_interpretation.py`](Dataset_global/Anggota%203/3_interpretation.py) | Ringkasan keputusan dan batasan |
| [`3_test_analysis.py`](Dataset_global/Anggota%203/3_test_analysis.py) | 17 pengujian unit |

Input default: `Anggota 2/2_results/2_cleaned_benchmark_results.csv`.

> [!NOTE]
> Folder `3_results/` Healthcare **dihasilkan dengan menjalankan `3_main.py` pada audit ini** (sebelumnya hanya `3_results_PROVISIONAL` yang ada di working copy). Pada saat README ditulis, berkas tersebut belum ter-commit.

<a id="s29"></a>
## ⚖️ 29. Perumusan Hipotesis

Selisih berpasangan dₖ = nilai KNN − nilai DT pada fold ke-k; uji dua arah, α = 0,05.

| Metrik | H₀ | H₁ |
|:--|:--|:--|
| Waktu inferensi | μ_d = 0 | μ_d ≠ 0 |
| Akurasi | μ_d = 0 | μ_d ≠ 0 |

Dua metrik diuji, sehingga dilaporkan juga p-value terkoreksi Holm.

<a id="s30"></a>
## 🧪 30. Uji Asumsi

Asumsi utama paired t-test: selisih berdistribusi mendekati normal dan pengamatan independen.

| Metrik | Shapiro-Wilk W | p | Keputusan | Outlier selisih |
|:--|--:|--:|:--|--:|
| Inferensi | 0,961753 | 0,343180 | Tidak ada bukti melawan normalitas | 0 |
| Akurasi | 0,959312 | 0,297445 | Tidak ada bukti melawan normalitas | 0 |

- Normalitas tidak ditolak, tetapi ini **bukan bukti normalitas**, dan n = 30 memberi kekuatan uji terbatas.
- **Independensi tidak terpenuhi secara terjamin** (fold CV berulang saling tumpang tindih).
- Levene (inferensi p = 2,75×10⁻⁹; akurasi p = 0,155) hanya diagnostik tambahan, **bukan** syarat paired t-test.

<a id="s31"></a>
## 📐 31. Paired t-test

$$t = \frac{\bar d}{s_d/\sqrt{n}},\qquad df = n-1 = 29,\qquad t_{crit} = \pm 2{,}045230$$

| Metrik | Mean selisih | SD selisih | SE | t | df | p-value | Keputusan nominal | p Holm |
|:--|--:|--:|--:|--:|:--:|--:|:--|--:|
| Inferensi (ms) | 9,824532 | 1,376559 | 0,251324 | **39,091071** | 29 | 1,222×10⁻²⁶ | **Tolak H₀** | 2,443×10⁻²⁶ |
| Akurasi (pp) | −0,966667 | 4,099668 | 0,748494 | −1,291483 | 29 | 0,206736 | Gagal tolak H₀ | 0,206736 |

Substitusi inferensi: t = 9,824532 / 0,251324 = 39,0911. Hasil manual sama dengan `scipy.stats.ttest_rel` (verifikasi `PASS`).

<a id="s32"></a>
## 📏 32. Confidence Interval Selisih

| Metrik | Mean selisih | CI 95 % nominal | Mencakup 0? |
|:--|--:|:--|:--:|
| Inferensi (ms) | 9,824532 | [9,310516 ; 10,338548] | Tidak |
| Akurasi (pp) | −0,966667 | [−2,497508 ; 0,564175] | Ya |

<a id="s33"></a>
## 💪 33. Effect Size

Cohen's d_z = d̄ / s_d. Ambang konvensional (|dz| < 0,2 diabaikan, < 0,5 kecil, < 0,8 sedang, selebihnya besar) hanyalah patokan heuristik.

| Metrik | d_z | Kategori heuristik |
|:--|--:|:--|
| Inferensi | 7,137021 | Large |
| Akurasi | −0,235791 | Small |

Rasio latensi KNN/DT 10,805; pengurangan latensi DT 90,75 %.

<a id="s34"></a>
## 🔬 34. Analisis Sensitivitas

| Metrik | Metode | Statistik | p-value | Keputusan | CI 95 % |
|:--|:--|--:|--:|:--|:--|
| Inferensi | Wilcoxon signed-rank | W = 0 | 1,825×10⁻⁶ | Tolak H₀ | — |
| Inferensi | Corrected resampled t | 18,778743 | 8,990×10⁻¹⁸ | Tolak H₀ | [8,754523 ; 10,894541] |
| Akurasi | Wilcoxon signed-rank | W = 174 | 0,232674 | Gagal tolak H₀ | — |
| Akurasi | Corrected resampled t | −0,620408 | 0,539834 | Gagal tolak H₀ | [−4,153367 ; 2,220034] |

Koreksi resampled memakai SE = s_d·√(1/n + n_uji/n_latih) dengan rasio 1/9; ini heuristik dan tidak divalidasi untuk data waktu perangkat keras. Kesimpulan **tidak berubah** pada semua metode.

<a id="s35"></a>
## 💡 35. Interpretasi Statistik dan Teknis

**Statistik.** Pada Healthcare, DT terbukti lebih cepat (semua metode menolak H₀ dan 30/30 pasangan searah). Untuk akurasi tidak ada bukti perbedaan; **gagal menolak H₀ bukan bukti kesamaan**.

**Teknis.** Pada konfigurasi ini, satu batch 300 observasi diproses DT sekitar 1,00 ms dan KNN sekitar 10,83 ms (termasuk overhead pipeline). Arah ini sesuai ekspektasi bahwa KNN menghitung jarak ke 2.700 data latih saat prediksi, tetapi **mekanisme tidak diuji langsung** oleh eksperimen ini. Karena akurasi kedua model mendekati peluang acak 1/3, pemilihan DT untuk Healthcare dalam studi ini lebih berdasar efisiensi, bukan kualitas prediksi.

<a id="s36"></a>
## ✅ 36. Kesimpulan Healthcare

1. Waktu inferensi DT (1,001968 ms) jauh lebih rendah dari KNN (10,826500 ms): rasio ≈ 10,81×, reduksi 90,75 %; perbedaan signifikan secara nominal (t = 39,09; p ≈ 1,2×10⁻²⁶; dz = 7,14).
2. Akurasi tidak berbeda signifikan (selisih −0,97 pp; p = 0,207; CI [−2,50 ; 0,56]).
3. Kedua model berakurasi sekitar 33 %, mendekati tebakan acak tiga kelas.
4. Hasil bersifat nominal karena independensi antar-fold tidak terjamin, dari satu perangkat, satu dataset, dan satu konfigurasi estimator.

<a id="s37"></a>
## 🗂️ 37. Struktur File Healthcare

```text
Dataset_global/
├── Anggota 1/    benchmark.py · models.py · preprocessing.py · experiment_configuration.json
│                 experiment_protocol.md · hardware_software_specs.md
│                 Healthcare_Dataset_Sample_3000.csv · raw_benchmark_results.csv
├── Anggota 2/    2_*.py (6 berkas)
│   └── 2_results/   2_boxplot_summary · 2_cleaned_benchmark_results · 2_data_validation
│                    2_descriptive_statistics · 2_flagged_outliers · 2_histogram_distribution
│                    2_outlier_analysis · 2_paired_differences · 2_performance_comparison
│                    2_qqplot_data · 2_statistics_by_repeat   (.csv)
└── Anggota 3/    3_*.py (7 berkas)
    └── 3_results/   3_assumption_tests · 3_data_validation · 3_difference_outliers
                     3_effect_size_ci · 3_interpretation · 3_paired_input · 3_paired_t_test
                     3_qqplot_data · 3_repeat_consistency · 3_sensitivity_tests   (.csv)
```

<a id="s38"></a>
## 🚀 38. Panduan Menjalankan Program Healthcare

```powershell
# 0) Dari root repository (disarankan memakai virtual environment di luar versi git)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 1) (Opsional) Ulangi benchmark; hasilnya bergantung pada perangkat dan akan berbeda dari CSV acuan
cd "Dataset_global\Anggota 1"
python benchmark.py

# 2) Anggota 2: default membaca ..\Anggota 1\raw_benchmark_results.csv -> 2_results\
cd "..\Anggota 2"
python 2_main.py            # tambahkan --plain untuk tampilan tanpa warna/emoji

# 3) Anggota 3: default membaca ..\Anggota 2\2_results\2_cleaned_benchmark_results.csv -> 3_results\
cd "..\Anggota 3"
python 3_main.py
```

| Parameter | Script | Fungsi |
|:--|:--|:--|
| `--input`, `--output` | 2 dan 3 | CSV masukan dan folder keluaran khusus |
| `--repeats`, `--folds` | 2 dan 3 | default 3 dan 10 |
| `--alpha` | 3 | default 0,05 |
| `--source-quality` | 3 | `unspecified` / `original` / `rounded` |
| `--plain` | 2 dan 3 | tampilan polos |

> [!WARNING]
> Menjalankan ulang `benchmark.py` menimpa `raw_benchmark_results.csv` dengan hasil pengukuran baru. Semua angka README ini mengacu pada CSV yang ada saat audit. Script menolak menulis ke `2_results`/`3_results` bila sumber bukan CSV resmi varian tersebut.

<a id="s39"></a>
## 🧪 39. Unit Testing Healthcare

Dijalankan saat audit (`python -m unittest 2_test_analysis` dan `3_test_analysis` dari folder masing-masing):

| Suite | Jumlah | Hasil |
|:--|:--:|:--|
| `Anggota 2/2_test_analysis.py` | 12 | ✅ OK |
| `Anggota 3/3_test_analysis.py` | 17 | ✅ OK |
| **Total Healthcare** | **29** | ✅ semua berhasil |

Cakupan: pipeline end-to-end, penolakan tanggal/pasangan hilang/duplikat/akurasi tidak valid, pemertahanan outlier, arah selisih, CI 95 %, kecocokan manual-SciPy, koreksi Holm, kasus konstan, serta perlindungan agar sumber salah tidak menimpa hasil resmi. Tidak ada klaim *coverage* atau status CI/build.

<a id="s40"></a>
## 📘 40. Workbook Excel dan Dokumentasi Healthcare

| Item | Status di repository |
|:--|:--|
| Workbook Excel Healthcare (`.xlsx`) | ❌ Belum tersedia, tidak ditautkan |
| Dokumentasi Markdown | ✅ [`experiment_protocol.md`](Dataset_global/Anggota%201/experiment_protocol.md), [`hardware_software_specs.md`](Dataset_global/Anggota%201/hardware_software_specs.md) |
| Konfigurasi JSON | ✅ [`experiment_configuration.json`](Dataset_global/Anggota%201/experiment_configuration.json) |
| Laporan individu / laporan akhir | ❌ Belum tersedia di repository |

Excel direncanakan sebagai analisis pendukung untuk memverifikasi hasil Python (rumus pada bagian [24](#s24)). Hasil validasinya tidak dilaporkan karena workbook belum ada.


---

# 🎓 BAGIAN II — DATASET DOSEN: BREAST CANCER

> [!NOTE]
> Bagian ini adalah **analisis tambahan** yang **berdiri sendiri**. Datanya tidak digabung dengan Healthcare, dan angka di sini tidak boleh dicampur dengan angka Bagian I.

<a id="s41"></a>
## 🎓 41. Latar Belakang Analisis Tambahan

Selain eksperimen mandiri pada Healthcare, dosen pengampu memberikan data pengukuran Topik 09 untuk perbandingan Decision Tree dan KNN pada **Breast Cancer Dataset**. Analisis tambahan ini menerapkan **alur statistik yang sama** (deskriptif → asumsi → paired t-test → CI → effect size → sensitivitas) pada data tersebut, sehingga pola temuan dapat dibandingkan secara deskriptif dengan Healthcare.

Judul analisis: **Analisis Statistik Perbandingan Performa Decision Tree dan K-Nearest Neighbors pada Breast Cancer Dataset Berdasarkan Data Topik 09 Pemberian Dosen.**

<a id="s42"></a>
## 📥 42. Sumber Data Topik 09

| Properti | Keterangan |
|:--|:--|
| Sumber | Data Topik 09 pemberian dosen |
| Berkas di repository | [`Topik09_ML.csv`](Data_Topik09/Data_mentah/Topik09_ML.csv) (bentuk CSV) |
| Sifat data | Data **pengukuran** (bukan benchmark mandiri kelompok) |
| Jumlah pasangan | 30 |

Repository **hanya memuat bentuk CSV** dari data dosen. Berkas Excel asli pemberian dosen tidak ada di working copy yang diaudit. Berkas ini juga **tidak memuat fitur atau label Breast Cancer**, hanya hasil pengukuran waktu dan akurasi; identitas dataset "Breast Cancer" mengikuti keterangan dari tugas Topik 09. Spesifikasi perangkat, ukuran data uji, dan parameter model yang dipakai dosen **tidak tercatat** di repository sehingga tidak dikarang di sini.

<a id="s43"></a>
## 🧱 43. Struktur Data Asli

[`Topik09_ML.csv`](Data_Topik09/Data_mentah/Topik09_ML.csv): delimiter `;`, desimal `,`, encoding `utf-8-sig`, 30 baris.

| Kolom asli | Arti |
|:--|:--|
| `Fold` | nomor 1–30 |
| `KNN_Inferensi_ms`, `DecisionTree_Inferensi_ms` | waktu inferensi (ms), 3 desimal |
| `KNN_Akurasi_Persen`, `DecisionTree_Akurasi_Persen` | akurasi (%), 2 desimal |

Cuplikan: `Fold 1 → KNN 3,206 ms / 91,00 %; DT 0,249 ms / 91,76 %`.

<a id="s44"></a>
## 🔄 44. Konversi Data

[`convert_csv.py`](Data_Topik09/Data_mentah/convert_csv.py) mengubah format dosen ke format 7 kolom yang sama dengan Healthcare, menghasilkan [`hasil_data_mentah.csv`](Data_Topik09/Data_mentah/hasil_data_mentah.csv):

| Kolom hasil | Pemetaan (dari kode) |
|:--|:--|
| `Run_ID` | = `Fold` asli (1–30) |
| `Repeat` | `((Fold − 1) // 10) + 1` |
| `Fold` | `((Fold − 1) % 10) + 1` |
| `DT_*`, `KNN_*` | disalin dari kolom berpadanan |

> [!WARNING]
> **Asumsi pemetaan.** Data dosen tidak memuat kolom repeat; pembagian 3 repeat × 10 fold **diasumsikan** dari urutan 1–30. Asumsi ini dicatat pada `2_data_validation.csv` (`repeat_mapping`).

<a id="s45"></a>
## 📋 45. Skenario Eksperimen dari Dosen

Skenario yang terdokumentasi di repository terbatas pada struktur data: **30 pasangan** hasil DT dan KNN dengan metrik waktu inferensi dan akurasi. Detail protokol dosen (jumlah data, hardware, jumlah pengulangan prediksi, satuan batch) **tidak tersedia**, sehingga latensi diinterpretasikan sebagai "unit pengukuran pada CSV" (sesuai teks keluaran `3_main.py`) dan tidak dibandingkan secara mutlak dengan latensi Healthcare.

<a id="s46"></a>
## 📊 46. Implementasi Anggota 2

**Fatimah Azzahra** memakai set script yang sama dengan Healthcare di `Data_Topik09/Anggota 2/` ([`2_main.py`](Data_Topik09/Anggota%202/2_main.py), [`2_data_cleaning.py`](Data_Topik09/Anggota%202/2_data_cleaning.py), [`2_descriptive_analysis.py`](Data_Topik09/Anggota%202/2_descriptive_analysis.py), [`2_distribution_analysis.py`](Data_Topik09/Anggota%202/2_distribution_analysis.py), [`2_outlier_analysis.py`](Data_Topik09/Anggota%202/2_outlier_analysis.py), [`2_test_analysis.py`](Data_Topik09/Anggota%202/2_test_analysis.py)). Perbedaan varian: sumber default `Data_mentah/hasil_data_mentah.csv`, kualitas sumber `DOSEN_BREAST_CANCER_CONVERTED`. Validasi: 30 rekaman, 0 missing, 0 invalid, 30 pasangan unik, `PASS` (SHA-256 `19df9fba…3c51`). Output di [`2_results/`](Data_Topik09/Anggota%202/2_results/).

<a id="s47"></a>
## 📈 47. Statistik Deskriptif (Breast Cancer)

Sumber: [`2_descriptive_statistics.csv`](Data_Topik09/Anggota%202/2_results/2_descriptive_statistics.csv). N = 30. Selisih = KNN − DT.

| Statistik | DT inferensi | KNN inferensi | DT akurasi (%) | KNN akurasi (%) | Selisih inferensi | Selisih akurasi (pp) |
|:--|--:|--:|--:|--:|--:|--:|
| Count | 30 | 30 | 30 | 30 | 30 | 30 |
| Sum | 7,118000 | 100,063000 | 2796,230000 | 2795,610000 | 92,945000 | −0,620000 |
| **Mean** | **0,237267** | **3,335433** | **93,207667** | **93,187000** | 3,098167 | −0,020667 |
| Median | 0,236500 | 3,371500 | 92,710000 | 93,535000 | 3,103000 | −0,420000 |
| Varians sampel | 0,001940 | 0,060965 | 7,627570 | 2,993498 | 0,058799 | 4,334682 |
| SD sampel | 0,044040 | 0,246911 | 2,761806 | 1,730173 | 0,242486 | 2,081990 |
| Minimum | 0,155000 | 2,657000 | 87,090000 | 88,940000 | 2,410000 | −3,230000 |
| Maksimum | 0,326000 | 3,713000 | 97,500000 | 95,840000 | 3,513000 | 3,010000 |
| Range | 0,171000 | 1,056000 | 10,410000 | 6,900000 | 1,103000 | 6,240000 |
| Q1 | 0,205250 | 3,227250 | 91,592500 | 92,270000 | 2,991000 | −1,872500 |
| Q3 | 0,262000 | 3,455750 | 95,487500 | 94,300000 | 3,231000 | 1,925000 |
| IQR | 0,056750 | 0,228500 | 3,895000 | 2,030000 | 0,240000 | 3,797500 |
| Lower Fence | 0,120125 | 2,884500 | 85,750000 | 89,225000 | 2,631000 | −7,568750 |
| Upper Fence | 0,347125 | 3,798500 | 101,330000 | 97,345000 | 3,591000 | 7,621250 |
| Jumlah outlier | 0 | **2** | 0 | **1** | **2** | 0 |
| CV (%) | 18,5614 | 7,4027 | 2,9631 | 1,8567 | — | — |
| Skewness | 0,000967 | −0,875851 | −0,110489 | −0,786715 | −0,762988 | 0,059698 |
| Excess kurtosis | −0,599853 | 1,194012 | −0,725428 | 0,069368 | 1,447776 | −1,557723 |
| Standard error | 0,008041 | 0,045080 | 0,504234 | 0,315885 | 0,044272 | 0,380118 |
| CI 95% bawah | 0,220822 | 3,243235 | 92,176392 | 92,540943 | 3,007621 | −0,798095 |
| CI 95% atas | 0,253711 | 3,427631 | 94,238942 | 93,833057 | 3,188712 | 0,756761 |

Rumus dan padanan Excel/Python sama dengan [bagian 24](#s24). Contoh substitusi KNN inferensi: SE = 0,246911 / √30 = 0,045080; CI = 3,335433 ± 2,045230 × 0,045080 = [3,243235 ; 3,427631]. Pagar atas akurasi DT (101,33 %) melebihi 100 % karena pagar Tukey adalah batas statistik, bukan batas fisik.

Perbandingan: rasio mean latensi KNN/DT = **14,06×**, pengurangan latensi DT = **92,89 %**; DT lebih cepat pada 30/30 pasangan; akurasi DT lebih tinggi pada 16 dan KNN pada 14 pasangan.

<a id="s48"></a>
## 📏 48. Confidence Interval

| Metrik | Mean | SE | CI 95 % bawah | CI 95 % atas |
|:--|--:|--:|--:|--:|
| DT inferensi | 0,237267 | 0,008041 | 0,220822 | 0,253711 |
| KNN inferensi | 3,335433 | 0,045080 | 3,243235 | 3,427631 |
| DT akurasi (%) | 93,207667 | 0,504234 | 92,176392 | 94,238942 |
| KNN akurasi (%) | 93,187000 | 0,315885 | 92,540943 | 93,833057 |

CI akurasi kedua model hampir berimpit; CI inferensi tidak beririsan. CI bersifat nominal.

<a id="s49"></a>
## 🔍 49. Distribusi dan Outlier

Titik ditandai (pagar Tukey, semuanya `RETAIN`, bersumber `2_flagged_outliers.csv`):

| Run | Repeat/Fold | Metrik | Nilai | Status |
|:--:|:--:|:--|--:|:--:|
| 2 | 1/2 | KNN inferensi | 2,800 | LOW |
| 20 | 2/10 | KNN inferensi | 2,657 | LOW |
| 29 | 3/9 | KNN akurasi | 88,94 | LOW |
| 2 | 1/2 | Selisih inferensi | 2,602 | LOW |
| 20 | 2/10 | Selisih inferensi | 2,410 | LOW |

Distribusi KNN inferensi condong ke kiri (skewness −0,876) dengan ekor rendah; grafik PNG untuk dataset ini **belum tersedia** (data pembentuk: `2_histogram_distribution.csv`, `2_boxplot_summary.csv`, `2_qqplot_data.csv`).

<a id="s50"></a>
## 🧮 50. Implementasi Anggota 3

**Reysa Priatna** memakai set script inferensial yang sama pada `Data_Topik09/Anggota 3/` ([`3_main.py`](Data_Topik09/Anggota%203/3_main.py), [`3_data_validation.py`](Data_Topik09/Anggota%203/3_data_validation.py), [`3_assumption_analysis.py`](Data_Topik09/Anggota%203/3_assumption_analysis.py), [`3_paired_t_test.py`](Data_Topik09/Anggota%203/3_paired_t_test.py), [`3_sensitivity_analysis.py`](Data_Topik09/Anggota%203/3_sensitivity_analysis.py), [`3_interpretation.py`](Data_Topik09/Anggota%203/3_interpretation.py), [`3_test_analysis.py`](Data_Topik09/Anggota%203/3_test_analysis.py)); hasil di [`3_results/`](Data_Topik09/Anggota%203/3_results/).

<a id="s51"></a>
## ⚖️ 51. Perumusan Hipotesis

Sama dengan [bagian 29](#s29): H₀: μ_d = 0; H₁: μ_d ≠ 0 (KNN − DT), dua arah, α = 0,05, untuk waktu inferensi dan akurasi.

<a id="s52"></a>
## 🧪 52. Uji Asumsi

| Metrik | Shapiro-Wilk W | p | Keputusan | Outlier selisih |
|:--|--:|--:|:--|--:|
| Inferensi | 0,949527 | 0,164195 | Tidak ada bukti melawan normalitas | 2 |
| Akurasi | 0,904809 | **0,011033** | **Normalitas ditolak** | 0 |

> [!WARNING]
> Normalitas selisih **akurasi ditolak**, sehingga paired t-test akurasi harus dibaca hati-hati dan didampingi Wilcoxon. Independensi fold juga tidak terjamin.

<a id="s53"></a>
## 📐 53. Paired t-test

| Metrik | Mean selisih | SD selisih | SE | t | df | p-value | Keputusan nominal | p Holm |
|:--|--:|--:|--:|--:|:--:|--:|:--|--:|
| Inferensi | 3,098167 | 0,242486 | 0,044272 | **69,980900** | 29 | 6,782×10⁻³⁴ | **Tolak H₀** | 1,356×10⁻³³ |
| Akurasi (pp) | −0,020667 | 2,081990 | 0,380118 | −0,054369 | 29 | 0,957014 | Gagal tolak H₀ | 0,957014 |

<a id="s54"></a>
## 💪 54. Confidence Interval dan Effect Size

| Metrik | CI 95 % selisih (nominal) | Cohen's d_z | Kategori heuristik |
|:--|:--|--:|:--|
| Inferensi (ms) | [3,007621 ; 3,188712] | 12,776706 | Large |
| Akurasi (pp) | [−0,798095 ; 0,756761] | −0,009926 | Negligible |

<a id="s55"></a>
## 🔬 55. Analisis Sensitivitas

| Metrik | Metode | Statistik | p-value | Keputusan | CI 95 % |
|:--|:--|--:|--:|:--|:--|
| Inferensi | Wilcoxon | W = 0 | 1,825×10⁻⁶ | Tolak H₀ | — |
| Inferensi | Corrected resampled t | 33,617737 | 8,849×10⁻²⁵ | Tolak H₀ | [2,909681 ; 3,286652] |
| Akurasi | Wilcoxon | W = 230 | 0,967185 | Gagal tolak H₀ | — |
| Akurasi | Corrected resampled t | −0,026118 | 0,979342 | Gagal tolak H₀ | [−1,639012 ; 1,597678] |

Kesimpulan tidak berubah antar metode.

<a id="s56"></a>
## 💡 56. Interpretasi Praktis

DT secara konsisten lebih cepat (rata-rata 0,237 vs 3,335 satuan CSV; selisih 3,098 dengan CI sempit), sedangkan akurasi keduanya praktis identik (≈ 93,2 %; selisih −0,02 pp). Dalam data ini DT memberi keuntungan kecepatan **tanpa** kehilangan akurasi yang terdeteksi. Namun, **gagal menolak H₀ pada akurasi bukan bukti kesamaan**, dan hasil nominal karena fold tidak independen.

<a id="s57"></a>
## ✅ 57. Kesimpulan Breast Cancer

1. DT jauh lebih cepat (rasio ≈ 14,06×, reduksi 92,89 %; t = 69,98; p ≈ 6,8×10⁻³⁴; dz = 12,78).
2. Akurasi tidak berbeda signifikan (p = 0,957; CI [−0,80 ; 0,76]); normalitas selisih akurasi ditolak, tetapi Wilcoxon sejalan.
3. Analisis memakai data pengukuran dosen dengan pemetaan repeat/fold yang diasumsikan; hasil bersifat nominal.

<a id="s58"></a>
## 🗂️ 58. Struktur File Dataset Dosen

```text
Data_Topik09/
├── Data_mentah/   Topik09_ML.csv · convert_csv.py · hasil_data_mentah.csv
├── Anggota 2/     2_*.py (6 berkas) · 2_benchmark_from_report_ROUNDED.csv (arsip lama)
│   └── 2_results/    11 CSV (set sama dengan Healthcare)
└── Anggota 3/     3_*.py (7 berkas) · 3_benchmark_from_member2_PROVISIONAL.csv (arsip lama)
    └── 3_results/    10 CSV (set sama dengan Healthcare)
```

Dua berkas CSV bernama `ROUNDED`/`PROVISIONAL` di folder ini adalah arsip lama dan bukan sumber analisis varian dosen.

<a id="s59"></a>
## 🚀 59. Panduan Menjalankan Program

```powershell
# Dari root repository, environment sudah aktif dan dependensi terpasang
# 1) Konversi (opsional; hasil_data_mentah.csv sudah tersedia)
cd "Data_Topik09\Data_mentah"
python convert_csv.py

# 2) Anggota 2: default membaca ..\Data_mentah\hasil_data_mentah.csv -> 2_results\
cd "..\Anggota 2"
python 2_main.py

# 3) Anggota 3: default membaca ..\Anggota 2\2_results\2_cleaned_benchmark_results.csv -> 3_results\
cd "..\Anggota 3"
python 3_main.py
```

Parameter sama dengan [bagian 38](#s38). Jalankan dari dalam folder masing-masing script.

<a id="s60"></a>
## 🧪 60. Unit Testing

| Suite | Jumlah | Hasil |
|:--|:--:|:--|
| `Data_Topik09/Anggota 2/2_test_analysis.py` | 12 | ✅ OK |
| `Data_Topik09/Anggota 3/3_test_analysis.py` | 17 | ✅ OK |
| **Total dataset dosen** | **29** | ✅ semua berhasil |

Total gabungan kedua varian: **58 pengujian berhasil** (dasar badge di bagian atas), dijalankan pada audit ini.

<a id="s61"></a>
## 📑 61. Template Excel Dosen

Template Excel pemberian dosen **tidak ada** pada working copy yang diaudit, sehingga tidak ditautkan. Hanya bentuk CSV (`Topik09_ML.csv`) yang tersedia.

<a id="s62"></a>
## 📗 62. Workbook Anggota 2 dan Anggota 3

Workbook Excel Anggota 2 dan Anggota 3 untuk dataset dosen **belum tersedia** di repository. Setelah workbook diunggah, bagian ini dapat memuat tautan dan hasil validasinya terhadap CSV Python.

---

# 🔚 PENUTUP

<a id="s63"></a>
## 🔀 63. Perbandingan Temuan Kedua Dataset

> [!WARNING]
> Perbandingan ini **deskriptif dan interpretatif**. Kedua jalur berbeda dalam dataset, perangkat, protokol, dan satuan batch, sehingga **bukan perbandingan terkontrol** dan tidak dilakukan uji statistik lintas dataset. Data tidak digabung.

| Temuan | 🌐 Healthcare | 🎓 Breast Cancer |
|:--|--:|--:|
| Mean inferensi DT | 1,001968 ms | 0,237267 |
| Mean inferensi KNN | 10,826500 ms | 3,335433 |
| Rasio KNN/DT | 10,81× | 14,06× |
| Pengurangan latensi DT | 90,75 % | 92,89 % |
| DT lebih cepat | 30/30 | 30/30 |
| Mean akurasi DT | 33,52 % | 93,21 % |
| Mean akurasi KNN | 32,56 % | 93,19 % |
| Selisih akurasi (KNN−DT) | −0,97 pp (p = 0,207) | −0,02 pp (p = 0,957) |
| Cohen's d_z inferensi | 7,14 | 12,78 |
| Normalitas selisih akurasi | tidak ditolak | **ditolak** |

**Pola yang konsisten:** DT lebih cepat pada semua pasangan di kedua jalur dan akurasi tidak berbeda signifikan. **Perbedaan level** (akurasi ≈ 33 % vs ≈ 93 %, latensi per batch yang berbeda) tidak dapat diatribusikan pada dataset semata karena perangkat dan protokol berbeda.

<a id="s64"></a>
## ⚠️ 64. Keterbatasan Penelitian

- **Independensi:** fold CV berulang saling tumpang tindih; p-value dan CI bersifat nominal.
- **Satu perangkat, satu konfigurasi:** latensi Healthcare hanya berlaku untuk perangkat Anggota 1 dan hiperparameter default (DT tanpa batas kedalaman, K = 5).
- **Latensi per batch:** bukan latensi per pasien; termasuk overhead pipeline.
- **Healthcare mendekati chance level** (≈ 33 %): perbandingan akurasi kurang bermakna.
- **Kontrol lingkungan:** rekomendasi charger/power mode/tutup aplikasi tidak terbukti dilakukan.
- **Data dosen:** protokol tidak terdokumentasi; pemetaan repeat/fold diasumsikan.
- **Dokumentasi:** belum ada grafik PNG, workbook Excel, laporan, dan logo di repository; versi library tidak dikunci di `requirements.txt`.
- **Dataset kerja:** langkah turunan dari data Kaggle dan arti label 0/1/2 tidak terdokumentasi.
- **Tanpa klaim klinis:** hasil tidak membuktikan validitas diagnosis.

<a id="s65"></a>
## ♻️ 65. Reproduksibilitas

- Pembagian data dan model deterministik (`random_state=42`).
- Statistik Python **sepenuhnya reproduktif** dari CSV yang sama: hasil di README ini dapat diverifikasi ulang dengan `2_main.py` dan `3_main.py`.
- Latensi **tidak** persis reproduktif bila `benchmark.py` dijalankan ulang (bergantung kondisi sistem).
- Hash SHA-256 sumber dicatat di `2_data_validation.csv` dan `3_data_validation.csv`.
- Versi terverifikasi: Python 3.10.11, NumPy 2.2.6, Pandas 2.3.3, SciPy 1.15.3, scikit-learn 1.7.2, psutil 7.2.2.

<a id="s66"></a>
## 🛟 66. Troubleshooting

| Gejala | Penyebab / Solusi |
|:--|:--|
| `ModuleNotFoundError: 2_data_cleaning` | Jalankan script dari dalam folder `Anggota 2`/`Anggota 3` masing-masing. |
| `ERROR: Output utama ... hanya untuk sumber resmi` | Anda memberi `--input` yang bukan CSV resmi varian; gunakan `--output` folder lain. |
| Anggota 3 menolak CSV bersih lama | Jalankan ulang `2_main.py` lebih dulu agar `2_cleaned_benchmark_results.csv` sesuai varian. |
| Karakter/emoji rusak di terminal | Gunakan `--plain`. |
| `Activate.ps1` diblokir | Atur execution policy untuk sesi (`Set-ExecutionPolicy -Scope Process RemoteSigned`). |
| Angka desimal berkoma terbaca salah | Dataset kerja dan CSV dosen mentah memakai `;` dan `,`; CSV benchmark memakai `,` dan `.`. |
| Teks `â€“` pada `repeat_mapping` di `Data_Topik09/.../2_data_validation.csv` | Karakter tanda hubung (–) tersimpan dengan encoding keliru; tidak memengaruhi angka. |

<a id="s67"></a>
## 👥 67. Pembagian Kontribusi Anggota

Kontribusi diuraikan berdasarkan **berkas dan pekerjaan aktual** di repository. Tidak ada persentase kontribusi dan tidak ada klaim riwayat kerja yang tidak terdokumentasi.

| Anggota | Peran | Pekerjaan yang terdokumentasi di repository |
|:--|:--|:--|
| **M. Rafiq Al-ghifari** (12550111036) | System and Benchmarking Engineer | Dataset kerja Healthcare; `preprocessing.py`, `models.py`, `benchmark.py`; konfigurasi, protokol, spesifikasi, `raw_benchmark_results.csv`; pengelola repository (remote GitHub) |
| **Fatimah Azzahra** (12550120340) | Data Management and Descriptive Analyst | Seluruh `2_*.py` (cleaning, deskriptif, distribusi, outlier, dashboard, uji) untuk kedua varian dan seluruh `2_results/` |
| **Reysa Priatna** (12550111074) | Inferential Statistical Analyst | Seluruh `3_*.py` (validasi, asumsi, paired t-test, sensitivitas, interpretasi, uji) untuk kedua varian dan seluruh `3_results/` |

> Konversi data dosen (`convert_csv.py`) dan penyusunan README ini tidak memiliki atribusi anggota yang terdokumentasi di repository.

<a id="s68"></a>
## 📚 68. Referensi

1. Prasad, "Healthcare Dataset", Kaggle. <https://www.kaggle.com/datasets/prasad22/healthcare-dataset>
2. Pedregosa et al. (2011). *Scikit-learn: Machine Learning in Python.* JMLR 12, 2825–2830.
3. Virtanen et al. (2020). *SciPy 1.0.* Nature Methods 17, 261–272.
4. Harris et al. (2020). *Array programming with NumPy.* Nature 585, 357–362.
5. Nadeau & Bengio (2003). *Inference for the Generalization Error.* Machine Learning 52, 239–281 (dasar koreksi resampled t).
6. Dokumentasi scikit-learn: `RepeatedStratifiedKFold`, `DecisionTreeClassifier`, `KNeighborsClassifier`, `StandardScaler`, `Pipeline`.
7. Panduan Proyek UAS Statistik Topik 09, Siska Kurnia Gusti, S.T., M.Sc.

<a id="s69"></a>
## 🏁 69. Penutup Repository

<div align="center">

**Proyek UAS Statistik · Kelompok 4 · Topik 09 · Kelas 3B**
Program Studi Teknik Informatika · Fakultas Sains dan Teknologi · UIN Sultan Syarif Kasim Riau
Dosen Pengampu: Siska Kurnia Gusti, S.T., M.Sc. · Tahun Akademik 2026/2027

*Hasil dalam dokumen ini bersifat nominal dan terbatas pada data serta perangkat yang dijelaskan.*

[⬆️ Kembali ke atas](#daftar-isi)

</div>
