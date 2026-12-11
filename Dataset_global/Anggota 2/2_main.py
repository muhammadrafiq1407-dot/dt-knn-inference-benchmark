"""Anggota 2 | Topik 09 | Healthcare Dataset | Eksperimen mandiri (CSV benchmark asli)."""
import argparse
import importlib
from pathlib import Path
import hashlib
import sys

clean=importlib.import_module('2_data_cleaning')
stats=importlib.import_module('2_descriptive_analysis')
out=importlib.import_module('2_outlier_analysis')
dist=importlib.import_module('2_distribution_analysis')

DATASET = 'Healthcare Dataset | Eksperimen mandiri (CSV benchmark asli)'
SOURCE_QUALITY = 'HEALTHCARE_GLOBAL_RAW_BENCHMARK'
SOURCE = Path(__file__).resolve().parent.parent / 'Anggota 1' / 'raw_benchmark_results.csv'

# Tampilan terminal (standard library saja; tidak mempengaruhi perhitungan).
import os
import shutil
import time
import math


class Dashboard:
    def __init__(self, plain=False):
        self.tty = bool(getattr(sys.stdout, 'isatty', lambda: False)()) and not plain
        self.color = self.tty and 'NO_COLOR' not in os.environ and os.environ.get('TERM') != 'dumb'
        if self.color and os.name == 'nt':
            try:
                import ctypes
                kernel = ctypes.windll.kernel32
                handle = kernel.GetStdHandle(-11)
                mode = ctypes.c_uint()
                self.color = bool(kernel.GetConsoleMode(handle, ctypes.byref(mode)) and kernel.SetConsoleMode(handle, mode.value | 4))
            except (AttributeError, OSError):
                self.color = False
        # Emoji hanya jika terminal interaktif mendukung encoding-nya.
        self.unicode = self.tty
        if self.unicode:
            try:
                '📊✓━█░'.encode(getattr(sys.stdout, 'encoding', None) or 'ascii')
            except (UnicodeError, LookupError):
                self.unicode = False
        self.width = max(45, min(92, shutil.get_terminal_size((92, 24)).columns - 1))
        self.started = time.perf_counter()

    def paint(self, text, code):
        return f'\033[{code}m{text}\033[0m' if self.color else str(text)

    def icon(self, symbol, fallback='*'):
        return symbol if self.unicode else fallback

    def line(self):
        print(self.paint(('━' if self.unicode else '-') * self.width, '90'))

    def title(self, name, dataset, role):
        print()
        self.line()
        print(self.paint(f'{self.icon("📊", "[UAS]")} TOPIK 09  |  KELOMPOK 4  |  {name}', '1;36'))
        print(self.paint(f'    {dataset}', '1;35'))
        print(f'    {role}')
        self.line()

    def section(self, title, icon='📌'):
        print('\n' + self.paint(f'{self.icon(icon)} {title}', '1;36'))

    def step(self, done, total, label):
        # Progress aktual per tahap; tidak ada sleep atau spinner palsu.
        filled = int(16 * done / total)
        bar = ('█' if self.unicode else '#') * filled + ('░' if self.unicode else '.') * (16-filled)
        print(f'  {self.paint("[" + bar + "]", "32")} {done}/{total}  {label}', flush=True)

    def metric_bar(self, label, value, maximum, unit, color):
        if maximum <= 0 or not math.isfinite(float(value)):
            return
        count = max(0, min(24, round(24 * value / maximum)))
        # Visual only: bar length is not used in any statistical calculation.
        block, empty = ('█', '░') if self.unicode else ('#', '.')
        bar = self.paint(block * count, color) + self.paint(empty * (24-count), '90')
        print(f'  {label:<5} {bar}  {number(value, 4)} {unit}')

    def table(self, headers, rows, numeric=()):
        rows = [tuple(str(x) for x in row) for row in rows]
        widths = [max(len(str(h)), *(len(row[j]) for row in rows)) if rows else len(str(h)) for j,h in enumerate(headers)]
        def fmt(row):
            return ' | '.join(str(x).rjust(widths[j]) if j in numeric else str(x).ljust(widths[j]) for j,x in enumerate(row))
        print(self.paint(fmt(headers), '1;34'))
        print(self.paint('-+-'.join('-'*w for w in widths), '90'))
        for row in rows:
            print(fmt(row))

    def finish(self, count, output):
        self.line()
        print(self.paint(f'{self.icon("✅", "[OK]")} SELESAI | {count} CSV tersimpan | {time.perf_counter()-self.started:.2f} detik', '1;32'))
        print(f'   Output: {output}')
        self.line()


def number(value, places=4):
    try:
        return f'{float(value):.{places}f}' if math.isfinite(float(value)) else 'N/A'
    except (TypeError, ValueError):
        return 'N/A'


def probability(value):
    try:
        p = float(value)
        if not math.isfinite(p):
            return 'N/A'
        if p == 0:
            return '0 (underflow)'  # bukan klaim peluang persis nol
        return f'{p:.3e}' if p < .0001 else f'{p:.6f}'
    except (TypeError, ValueError):
        return 'N/A'




def run(input_path, output_dir, repeats=3, folds=10, plain=False):
    dashboard = Dashboard(plain)
    dashboard.title("ANGGOTA 2", DATASET, "Fatimah Azzahra | Data Management & Descriptive Analyst")
    if repeats<1 or folds<2 or repeats*folds<4:
        raise ValueError('Gunakan repeats >= 1, folds >= 2, total pasangan >= 4.')
    input_path=Path(input_path).resolve()
    rounded = any(tag in str(input_path).upper() for tag in ('PROVISIONAL', 'ROUNDED', 'SEMENTARA'))
    digest=hashlib.sha256(input_path.read_bytes()).hexdigest()
    data,audit=clean.clean_benchmark(input_path,repeats,folds)
    dashboard.step(1, 5, "Validasi dan cleaning selesai")
    paired=stats.paired_data(data)
    summary=stats.descriptive(paired)
    dashboard.step(2, 5, "Statistik deskriptif dan CI selesai")
    details,flagged=out.detect_outliers(paired,summary)
    histogram,qq,box=dist.distribution_tables(paired,summary)
    dashboard.step(3, 5, "Outlier, histogram, Q-Q dan boxplot selesai")
    audit.loc[audit.Check.eq('source'),'Value']=input_path.name
    audit.loc[len(audit)]=['source_sha256',digest]
    official = SOURCE
    is_official = official.is_file() and digest == hashlib.sha256(official.read_bytes()).hexdigest()
    quality = ('PROVISIONAL_ROUNDED_REPORT' if rounded else
               SOURCE_QUALITY if is_official else
               'USER_SUPPLIED_CSV_NOT_INDEPENDENTLY_VERIFIED')
    audit.loc[len(audit)]=['source_quality', quality]
    if is_official and not rounded:
        audit.loc[len(audit)]=['source_note','CSV benchmark asli Anggota 1 di repository; hasil eksperimen mandiri Healthcare, bukan tabel laporan yang dibulatkan.']
        audit.loc[len(audit)]=['repeat_mapping','Repeat/Fold tercatat langsung dalam CSV benchmark anggota 1.']
    audit.loc[len(audit)]=['ci_note','CI t 95% nominal; independensi antar-fold tidak terjamin.']
    if rounded:
        audit.loc[len(audit)]=['source_document','Laporan_Anggota_1_Statistik_Topik_09_Lengkap_Justify.docx']
        audit.loc[len(audit)]=['source_precision','Latency: 4 decimal places; accuracy: 2 decimal places']
        audit.loc[len(audit)]=['source_warning','Not the original raw CSV. Replace before final inferential analysis.']
        print('PERINGATAN: hasil sementara dari tabel laporan yang dibulatkan, bukan CSV asli.')
    tables={
        '2_cleaned_benchmark_results.csv':data,
        '2_paired_differences.csv':paired,
        '2_descriptive_statistics.csv':summary,
        '2_statistics_by_repeat.csv':stats.by_repeat(paired),
        '2_performance_comparison.csv':stats.comparison(paired),
        '2_outlier_analysis.csv':details,
        '2_flagged_outliers.csv':flagged,
        '2_histogram_distribution.csv':histogram,
        '2_qqplot_data.csv':qq,
        '2_boxplot_summary.csv':box,
        '2_data_validation.csv':audit,
    }
    dashboard.step(4, 5, "Tabel hasil siap diekspor")
    output_dir=Path(output_dir).resolve()
    if output_dir == (Path(__file__).resolve().parent / "2_results") and quality != SOURCE_QUALITY:
        raise ValueError("Output utama 2_results hanya untuk sumber resmi varian ini. Gunakan --output berbeda untuk data lain.")
    if any(output_dir/name==input_path for name in tables):
        raise ValueError('Lokasi output tidak boleh menimpa file sumber.')
    output_dir.mkdir(parents=True,exist_ok=True)
    for name,table in tables.items():
        table.to_csv(output_dir/name,index=False,encoding='utf-8',na_rep='')
    dashboard.step(5, 5, "Seluruh CSV berhasil disimpan")

    dashboard.section('01  Validasi data', '🔎')
    print(f'  Sumber : {quality}')
    print(f'  File   : {input_path}')
    print(f'  Pasangan valid: {len(data)}  |  Repeat: {repeats}  |  Fold: {folds}')
    print(f'  Penandaan outlier global (lintas seri): {len(flagged)}; semua pasangan valid dipertahankan.')
    dashboard.section('02  Statistik deskriptif - pemusatan dan penyebaran')
    names = dict(zip(stats.METRICS+stats.DIFFS, ['DT inferensi (ms)', 'KNN inferensi (ms)', 'DT akurasi (%)', 'KNN akurasi (%)', 'Selisih inf. (ms)', 'Selisih akur. (pp)']))
    dashboard.table(['Metrik', 'n', 'Mean', 'Median', 'SD sampel', 'IQR'],
        [(names[r.Metric], r.N, number(r.Mean,6), number(r.Median), number(r.Sample_SD,6), number(r.IQR)) for r in summary.itertuples()], numeric=(1,2,3,4,5))
    dashboard.section('03  Interval kepercayaan 95% (nominal)', '📐')
    dashboard.table(['Metrik', 'SE', 'CI bawah', 'CI atas', 'Outlier'],
        [(names[r.Metric],number(r.Standard_Error,6),number(r.CI_95_Lower,6),number(r.CI_95_Upper,6),r.Outlier_Count) for r in summary.itertuples()], numeric=(1,2,3,4))
    dashboard.section('04  Perbandingan performa', '⚡')
    comp = tables['2_performance_comparison.csv'].set_index('Metric')
    lat, acc = comp.loc['Inference_ms'], comp.loc['Accuracy_pct']
    dashboard.table(['Metrik', 'DT lebih baik', 'KNN lebih baik', 'Seri'],
        [('Inferensi',int(lat.DT_Better_Pairs),int(lat.KNN_Better_Pairs),int(lat.Ties)),('Akurasi',int(acc.DT_Better_Pairs),int(acc.KNN_Better_Pairs),int(acc.Ties))],numeric=(1,2,3))
    print('\n  Mean inferensi (skala 0 sampai mean terbesar):')
    max_latency=max(lat.DT_Mean,lat.KNN_Mean)
    dashboard.metric_bar('DT',lat.DT_Mean,max_latency,'ms','36')
    dashboard.metric_bar('KNN',lat.KNN_Mean,max_latency,'ms','35')
    print('\n  Mean akurasi (skala 0-100%):')
    dashboard.metric_bar('DT',acc.DT_Mean,100,'%','36')
    dashboard.metric_bar('KNN',acc.KNN_Mean,100,'%','35')
    print()
    print(f'  Rasio mean latensi KNN/DT : {number(lat.Ratio_of_Means_KNN_over_DT,2)}x')
    print(f'  Reduksi latensi DT vs KNN : {number(lat.DT_Latency_Reduction_vs_KNN_pct,2)}%')
    print(f'  Selisih mean akurasi KNN-DT: {number(acc.Mean_Difference_KNN_minus_DT,6)} pp')
    print('  Catatan: CI nominal; independensi antar-fold belum terjamin.')
    dashboard.finish(len(tables), output_dir)
    return tables


def locate_input():
    if SOURCE.is_file():
        return SOURCE
    raise FileNotFoundError(f'Sumber varian ini tidak ditemukan: {SOURCE}')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,help=f'CSV benchmark (default: {SOURCE})')
    parser.add_argument('--output',type=Path,default=None,help='Folder hasil CSV (default: Anggota 2/2_results untuk sumber varian ini)')
    parser.add_argument('--repeats',type=int,default=3)
    parser.add_argument('--folds',type=int,default=10)
    parser.add_argument('--plain',action='store_true',help='Tampilan sederhana tanpa warna dan emoji')
    parser.add_argument('--menu',action='store_true',help='Paksa menu interaktif')
    parser.add_argument('--all-graphs',action='store_true',help='Analisis dan ekspor 10 PNG tanpa membuka jendela')
    parser.add_argument('--no-menu',action='store_true',help='Jalankan analisis CSV saja seperti versi awal')
    args=parser.parse_args()
    try:
        source=args.input or locate_input()
        official = SOURCE
        is_official = official.is_file() and hashlib.sha256(source.read_bytes()).hexdigest() == hashlib.sha256(official.read_bytes()).hexdigest()
        output = args.output or (Path(__file__).resolve().parent / ('2_results' if is_official else '2_results_OTHER'))
        def analyze():
            tables=run(source,output,args.repeats,args.folds,plain=args.plain)
            quality=tables['2_data_validation.csv'].set_index('Check').loc['source_quality','Value']
            caption=DATASET if quality==SOURCE_QUALITY else f'Sumber alternatif | {quality}'
            return tables,output,caption
        interactive=args.menu or (not args.no_menu and not args.all_graphs and len(sys.argv)==1 and sys.stdin.isatty())
        if args.all_graphs or interactive:
            visual=importlib.import_module('2_visualization')
            if args.all_graphs:
                tables,folder,caption=analyze(); visual.render(tables,caption,folder,0)
            else:
                visual.menu(analyze,DATASET,source,output,Dashboard(args.plain))
        else: analyze()
    except (ValueError,OSError,ImportError,RuntimeError) as exc:
        print(f'ERROR: {exc}',file=sys.stderr)
        return 1
    return 0


if __name__=='__main__':
    sys.exit(main())
