"""Validasi pasangan benchmark tanpa menghapus, mengimputasi, atau membulatkan data."""
from pathlib import Path
import hashlib
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / 'Anggota 1' / 'raw_benchmark_results.csv'
SOURCE_QUALITY = 'HEALTHCARE_GLOBAL_RAW_BENCHMARK'
FALLBACK = ROOT / '3_benchmark_from_member2_PROVISIONAL.csv'
IDS = ['Run_ID', 'Repeat', 'Fold']
METRICS = {'Inference': ('DT_Inference_ms', 'KNN_Inference_ms', 'ms'),
           'Accuracy': ('DT_Accuracy_pct', 'KNN_Accuracy_pct', 'percentage point')}
COLS = IDS + [col for dt, knn, _ in METRICS.values() for col in (dt, knn)]


def locate_input():
    source = ROOT.parent / 'Anggota 2' / '2_results' / '2_cleaned_benchmark_results.csv'
    if not source.is_file():
        raise FileNotFoundError('Data bersih anggota 2 tidak ditemukan. Jalankan 2_main.py terlebih dahulu.')
    if not matches_variant_data(pd.read_csv(source, float_precision="round_trip")):
        raise ValueError('Data bersih anggota 2 tidak sesuai sumber varian ini. Jalankan ulang 2_main.py.')
    return source


def matches_variant_data(data):
    """Bandingkan nilai dan identitas pasangan dengan CSV sumber varian ini di repository."""
    source = SOURCE
    if not source.is_file():
        return False
    ref = pd.read_csv(source, float_precision="round_trip")
    if not set(COLS).issubset(data.columns) or not set(COLS).issubset(ref.columns):
        return False
    left = data[COLS].sort_values('Run_ID').to_numpy(float)
    right = ref[COLS].sort_values('Run_ID').to_numpy(float)
    return left.shape == right.shape and np.allclose(left, right, rtol=0, atol=1e-12)


def load(path, repeats=3, folds=10, declared='unspecified'):
    path = Path(path).resolve()
    if repeats < 1 or folds < 2 or repeats * folds < 4:
        raise ValueError('Desain harus memiliki minimal 4 pasangan dan 2 fold.')
    data = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = set(COLS) - set(data.columns)
    if missing:
        raise ValueError(f'Kolom wajib tidak ditemukan: {sorted(missing)}')
    data = data[COLS].copy()
    for col in COLS:
        try:
            data[col] = pd.to_numeric(data[col], errors='raise')
        except (ValueError, TypeError) as e:
            raise ValueError(f'{col}: nilai bukan numerik; periksa tanggal/format CSV.') from e
    if not np.isfinite(data.to_numpy(dtype=float)).all():
        raise ValueError('Data kosong, NaN atau infinite tidak diizinkan.')
    for col in IDS:
        if not (data[col] % 1 == 0).all():
            raise ValueError(f'{col} harus bilangan bulat.')
        data[col] = data[col].astype(int)
    if len(data) != repeats * folds or data.Run_ID.duplicated().any() or data.duplicated(['Repeat', 'Fold']).any():
        raise ValueError('Jumlah/keunikan pasangan tidak sesuai desain. Tidak ada data yang dibuang.')
    expected = {(r, f) for r in range(1, repeats+1) for f in range(1, folds+1)}
    if set(zip(data.Repeat, data.Fold)) != expected or set(data.Run_ID) != set(range(1,len(data)+1)):
        raise ValueError('Run_ID atau kombinasi Repeat/Fold tidak lengkap.')
    for dt, knn, unit in METRICS.values():
        if unit == 'ms' and not (data[[dt,knn]] > 0).all().all():
            raise ValueError('Latensi harus positif.')
        if unit != 'ms' and not ((data[[dt,knn]] >= 0) & (data[[dt,knn]] <= 100)).all().all():
            raise ValueError('Akurasi harus berada pada 0–100 persen.')
    data = data.sort_values('Run_ID').reset_index(drop=True)
    same = False
    if FALLBACK.is_file():
        ref = pd.read_csv(FALLBACK).sort_values('Run_ID').reset_index(drop=True)
        same = data.shape == ref.shape and np.array_equal(data.to_numpy(float), ref[COLS].to_numpy(float))
    provisional = same or any(x in str(path).upper() for x in ('PROVISIONAL','ROUNDED','SEMENTARA')) or declared == 'rounded'
    quality = ('PROVISIONAL_ROUNDED_MEMBER2' if provisional else
               SOURCE_QUALITY if matches_variant_data(data) else
               'USER_DECLARED_ORIGINAL_NOT_INDEPENDENTLY_VERIFIED' if declared == 'original' else
               'USER_SUPPLIED_UNVERIFIED')
    if provisional and declared == 'original':
        raise ValueError('Input teridentifikasi sementara; tidak boleh diberi label original.')
    audit = pd.DataFrame({'Check':['input_file','sha256','source_quality','n_pairs','repeats','folds','missing_cells','duplicate_pairs','deleted_rows','pairing','source_note'],
                          'Value':[path.name,hashlib.sha256(path.read_bytes()).hexdigest(),quality,len(data),repeats,folds,0,0,0,'Run_ID + Repeat + Fold',
                                   'Latensi 4 desimal, akurasi 2 desimal dari tabel laporan anggota 1 via anggota 2; bukan CSV asli.' if provisional else 'CSV benchmark asli Anggota 1 di repository; hasil eksperimen mandiri Healthcare, bukan tabel laporan yang dibulatkan.' if quality == SOURCE_QUALITY else 'Asal CSV dinyatakan pengguna; tidak diverifikasi independen.']})
    if quality == SOURCE_QUALITY:
        audit.loc[len(audit)] = ['repeat_mapping','Repeat/Fold tercatat langsung dalam CSV benchmark anggota 1.']
    for metric,(dt,knn,unit) in METRICS.items():
        data[f'{metric}_Diff_KNN_minus_DT_'+('ms' if unit=='ms' else 'pp')] = data[knn]-data[dt]
    return data, audit, quality


def difference(data, metric):
    dt,knn,_ = METRICS[metric]
    return (data[knn]-data[dt]).to_numpy(float)
