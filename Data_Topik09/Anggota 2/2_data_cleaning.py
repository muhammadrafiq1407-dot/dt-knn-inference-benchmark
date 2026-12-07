"""Validasi hasil benchmark Anggota 1; tidak mengubah file sumber."""
from pathlib import Path
import csv
import re
import numpy as np
import pandas as pd

KEYS = ['Run_ID', 'Repeat', 'Fold']
METRICS = ['DT_Inference_ms', 'KNN_Inference_ms', 'DT_Accuracy_pct', 'KNN_Accuracy_pct']
COLUMNS = KEYS + METRICS
NUMBER = re.compile(r'^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$')


def clean_benchmark(path, repeats=3, folds=10):
    """Return data numerik, audit. Tolak data ambigu; tanpa imputasi/outlier removal."""
    path = Path(path)
    with path.open(encoding='utf-8-sig', newline='') as f:
        sample = f.read(8192)
        f.seek(0)
        try:
            delimiter = csv.Sniffer().sniff(sample, delimiters=',;\t').delimiter
        except csv.Error as exc:
            raise ValueError('Delimiter CSV tidak dikenali.') from exc
        rows = list(csv.reader(f, delimiter=delimiter))
    if not rows:
        raise ValueError('CSV kosong.')
    header = [x.strip() for x in rows[0]]
    if len(header) != len(set(header)) or set(header) != set(COLUMNS):
        raise ValueError(f'Header wajib: {COLUMNS}; ditemukan: {header}')
    data, issues = [], []
    trimmed = 0
    blank = 0
    for line, row in enumerate(rows[1:], 2):
        if not row or all(not v.strip() for v in row):
            blank += 1
            continue
        if len(row) != len(header):
            issues.append(f'Baris CSV {line}: jumlah kolom salah')
            continue
        record = {}
        for col, raw in zip(header, row):
            value = raw.strip()
            trimmed += int(raw != value)
            if not NUMBER.fullmatch(value):
                issues.append(f'Baris CSV {line}, {col}: bukan angka valid ({raw!r})')
                continue
            v = float(value)
            if not np.isfinite(v):
                issues.append(f'Baris CSV {line}, {col}: angka tidak hingga')
            elif col in KEYS:
                if not v.is_integer() or not 1 <= v <= repeats*folds:
                    issues.append(f'Baris CSV {line}, {col}: ID tidak valid')
                else:
                    record[col] = int(v)
            elif col.endswith('_ms') and v <= 0:
                issues.append(f'Baris CSV {line}, {col}: latensi harus positif')
            elif col.endswith('_pct') and not 0 <= v <= 100:
                issues.append(f'Baris CSV {line}, {col}: akurasi di luar 0–100')
            else:
                record[col] = v
        if len(record) == len(COLUMNS):
            data.append(record)
    if issues:
        raise ValueError('Validasi gagal; periksa sumber asli (tidak ada imputasi):\n' + '\n'.join(issues))
    df = pd.DataFrame(data, columns=COLUMNS)
    before = len(df)
    df = df.drop_duplicates().copy()
    removed = before - len(df)
    if df.Run_ID.duplicated().any() or df.duplicated(['Repeat','Fold']).any():
        raise ValueError('Run_ID atau pasangan Repeat/Fold duplikat dengan nilai berbeda.')
    expected = {(r, f) for r in range(1, repeats+1) for f in range(1, folds+1)}
    actual = set(zip(df.Repeat, df.Fold))
    if actual != expected or set(df.Run_ID) != set(range(1, repeats*folds+1)):
        raise ValueError(f'Pasangan tidak lengkap: kurang {sorted(expected-actual)}, ekstra {sorted(actual-expected)}; Run_ID wajib 1–{repeats*folds}.')
    df = df.sort_values(['Repeat','Fold']).reset_index(drop=True)
    audit = pd.DataFrame([
        ('source', str(path)), ('delimiter', repr(delimiter)), ('input_records', before),
        ('blank_records_skipped', blank), ('trimmed_cells', trimmed),
        ('identical_duplicates_removed', removed), ('output_records', len(df)),
        ('missing_values', int(df.isna().sum().sum())), ('invalid_values', 0),
        ('unique_pairs', len(actual)), ('outliers_removed', 0), ('imputed_values', 0),
        ('validation_status', 'PASS')], columns=['Check','Value'])
    return df, audit
