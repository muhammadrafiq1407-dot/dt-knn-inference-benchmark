# Protokol Eksperimen — Topik 09 (UAS Statistik)

**Judul:** Evaluasi Konsistensi dan Kecepatan Inferensi Model Machine Learning Sederhana — Decision Tree vs. K-Nearest Neighbors (KNN)

---

## 1. Tujuan Eksperimen

Eksperimen ini bertujuan mengumpulkan data benchmark berpasangan (*paired samples*) untuk membandingkan dua model klasifikasi klasik—**Decision Tree** dan **KNN**—dari dua aspek utama:
1. **Kecepatan Inferensi (ms):** Rata-rata waktu eksekusi `.predict(X_test)` per fold.
2. **Konsistensi Performa (%):** Stabilitas akurasi klasifikasi di seluruh putaran validasi silang.

Dataset yang digunakan adalah `Healthcare_Dataset_Sample_3000.csv` (3.000 baris, 31 fitur numerik, 0 missing values, dan 1 kolom target `Test_Results_Target` dengan 3 kelas seimbang masing-masing 1.000 baris).

---

## 2. Desain Validasi & Arsitektur Pipeline

- **Skema Validasi:** `RepeatedStratifiedKFold(n_splits=10, n_repeats=3, random_state=42)` menghasilkan **30 putaran berpasangan** (`Run_ID` 1 s.d. 30).
- **Desain Berpasangan:** Pada setiap fold, model Decision Tree dan KNN dilatih pada subset `X_train, y_train` yang identik dan dievaluasi pada `X_test, y_test` yang sama.
- **Pencegahan Data Leakage:** `StandardScaler()` ditempatkan di dalam `sklearn.pipeline.Pipeline` pada masing-masing model agar parameter penskalaan hanya dipelajari dari `X_train` di tiap fold (krusial untuk menjaga akurasi jarak pada KNN tanpa kebocoran data uji).
- **Konfigurasi Terpusat:** Seluruh hyperparameter dan parameter eksperimen disimpan di `experiment_configuration.json` agar dapat direproduksi tanpa mengubah kode.

---

## 3. Protokol Kontrol Lingkungan Eksekusi

Untuk meminimalkan *noise* latensi akibat *thermal throttling*, *power saving*, atau interferensi sistem operasi selama pengukuran waktu inferensi, ikuti daftar periksa berikut sebelum menjalankan `benchmark.py`:

### A. Kontrol Perangkat Keras & OS (Sebelum Menjalankan Script)
1. **Charger Terpasang:** Pastikan laptop terhubung ke adaptor daya listrik (bukan mode baterai) untuk mencegah pembatasan clock CPU.
2. **Mode Performa Tinggi:** Atur Windows Power Mode ke **Best Performance** (atau High Performance).
3. **Tutup Aplikasi Berat:** Tutup browser dengan banyak tab, IDE lain, aplikasi meeting/streaming, unduhan latar belakang, atau proses berat lainnya agar beban CPU stabil.

### B. Kontrol di Dalam Script (`benchmark.py`)
1. **Warm-up Run:** Script menjalankan 1 kali fitting dan prediksi di luar loop pencatatan untuk memanaskan cache CPU dan inisialisasi library numerik (NumPy/scikit-learn).
2. **Isolasi Garbage Collector:** `gc.disable()` diaktifkan tepat sebelum blok pengukuran `.predict(X_test)` dan `gc.enable()` dipanggil kembali segera setelah pengukuran selesai agar jeda pengumpulan sampah memori tidak mencemari latensi inferensi.
3. **Pengukuran Presisi Tinggi:** Setiap fold mengukur `.predict(X_test)` sebanyak `20` kali (`inference_repeats_per_fold`) menggunakan `time.perf_counter()`, lalu mengambil rata-ratanya dan mengonversinya ke **milidetik (ms)**.

---

## 4. Panduan Menjalankan Eksperimen & Serah Terima (Ke Anggota 2)

### Langkah Eksekusi
Buka terminal di direktori utama proyek, lalu jalankan:

```bash
pip install -r requirements.txt
python benchmark.py
```

### Output yang Dihasilkan
Setelah `benchmark.py` selesai berjalan tanpa error, dua file berikut siap diserahkan ke **Anggota 2 (Analisis Statistik)**:
1. **`raw_benchmark_results.csv`** — Data hasil 30 putaran berpasangan (format CSV standar: pemisah koma `,`, desimal titik `.`) dengan kolom:
   - `Run_ID`, `Repeat`, `Fold`
   - `DT_Inference_ms`, `KNN_Inference_ms`
   - `DT_Accuracy_pct`, `KNN_Accuracy_pct`
2. **`hardware_software_specs.md`** — Catatan otomatis spesifikasi OS, CPU, jumlah core/thread, RAM, versi Python dan library, serta timestamp eksekusi untuk kebutuhan pelaporan metodologi.
