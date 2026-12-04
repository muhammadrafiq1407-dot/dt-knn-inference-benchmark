# Spesifikasi Hardware & Software Eksperimen

> File ini diperbarui secara otomatis oleh `benchmark.py` setiap kali eksperimen selesai dijalankan.

**Timestamp Eksekusi:** `2026-12-04 11:47:25 SE Asia Standard Time (UTC+0700)`

## 1. Spesifikasi Hardware

| Komponen                             | Detail                               |
| :----------------------------------- | :----------------------------------- |
| **Sistem Operasi**                   | Windows 11                           |
| **Arsitektur**                       | AMD64                                |
| **Prosesor (CPU)**                   | 13th Gen Intel(R) Core(TM) i7-13620H |
| **Physical Cores / Logical Threads** | 10 Cores / 16 Threads                |
| **Frekuensi CPU (Saat Eksekusi)**    | 2400 MHz (Max: 2400 MHz)             |
| **Total RAM**                        | 15.67 GB                             |

## 2. Spesifikasi Software & Library

| Komponen         | Versi             |
| :--------------- | :---------------- |
| **Python**       | 3.10.11 (CPython) |
| **scikit-learn** | 1.7.2             |
| **pandas**       | 2.3.3             |
| **numpy**        | 2.2.6             |
| **psutil**       | 7.2.2             |

## 3. Ringkasan Konfigurasi Eksekusi

| Parameter                    | Nilai                                                 |
| :--------------------------- | :---------------------------------------------------- |
| **Dataset**                  | `Healthcare_Dataset_Sample_3000.csv`                  |
| **Cross-Validation**         | 3x10-fold RepeatedStratifiedKFold (`random_state=42`) |
| **Inference Repeats / Fold** | 20                                                    |
| **DecisionTree Params**      | `{"random_state": 42}`                                |
| **KNN Params**               | `{"n_neighbors": 5}`                                  |
| **Output CSV**               | `raw_benchmark_results.csv`                           |
