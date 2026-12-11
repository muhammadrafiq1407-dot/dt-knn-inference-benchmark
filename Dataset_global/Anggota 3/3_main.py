"""Anggota 3 | Topik 09 | Healthcare Dataset | Eksperimen mandiri (CSV benchmark asli)."""
import argparse
import importlib
from pathlib import Path
import sys

v=importlib.import_module('3_data_validation')
a=importlib.import_module('3_assumption_analysis')
t=importlib.import_module('3_paired_t_test')
s=importlib.import_module('3_sensitivity_analysis')
i=importlib.import_module('3_interpretation')

DATASET = 'Healthcare Dataset | Eksperimen mandiri (CSV benchmark asli)'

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




def run(input_path,output=None,alpha=.05,repeats=3,folds=10,source_quality='unspecified',plain=False):
    dashboard=Dashboard(plain)
    dashboard.title('ANGGOTA 3', DATASET, 'Reysa Priatna | Inferential Statistical Analyst')
    if not 0<alpha<1:
        raise ValueError('Alpha harus lebih dari 0 dan kurang dari 1.')
    data,audit,quality=v.load(input_path,repeats,folds,source_quality)
    dashboard.step(1, 5, "Validasi pasangan selesai")
    assumptions,outliers,qq=a.analyze(data,alpha)
    dashboard.step(2, 5, "Shapiro-Wilk, Levene dan Q-Q selesai")
    tests,effects=t.analyze(data,alpha)
    dashboard.step(3, 5, "Paired t-test, CI, effect size dan Holm selesai")
    sensitivity,repeat=s.analyze(data,alpha,folds)
    summary=i.build(tests,effects,assumptions,sensitivity,'per batch 300 observasi uji pada setiap fold' if quality == v.SOURCE_QUALITY else "(unit pengukuran pada CSV)")
    dashboard.step(4, 5, "Sensitivitas dan interpretasi selesai")
    audit.loc[len(audit)]=['alpha',alpha]
    audit.loc[len(audit)]=['difference_direction','KNN - DT; ms and percentage points']
    audit.loc[len(audit)]=['independence','not established; all inferential outputs nominal or sensitivity']
    tables={'3_paired_input.csv':data,'3_data_validation.csv':audit,'3_assumption_tests.csv':assumptions,
            '3_difference_outliers.csv':outliers,'3_qqplot_data.csv':qq,'3_paired_t_test.csv':tests,
            '3_effect_size_ci.csv':effects,'3_sensitivity_tests.csv':sensitivity,
            '3_repeat_consistency.csv':repeat,'3_interpretation.csv':summary}
    out=Path(output or (Path(__file__).resolve().parent / ('3_results' if quality == v.SOURCE_QUALITY else '3_results_PROVISIONAL' if quality.startswith('PROVISIONAL') else '3_results_OTHER'))).resolve()
    if out == (Path(__file__).resolve().parent / '3_results') and quality != v.SOURCE_QUALITY:
        raise ValueError('Output utama 3_results hanya untuk sumber resmi varian ini. Gunakan --output berbeda untuk data lain.')
    if any(out/name==Path(input_path).resolve() for name in tables):
        raise ValueError('Output tidak boleh menimpa input.')
    out.mkdir(parents=True,exist_ok=True)
    for name,table in tables.items():
        table=table.copy();table.insert(0,'Source_Quality',quality)
        table.to_csv(out/name,index=False,encoding='utf-8',na_rep='')
    dashboard.step(5, 5, "Seluruh CSV berhasil disimpan")

    metric_label = {'Inference':'Inferensi', 'Accuracy':'Akurasi'}
    dashboard.section('01  Validasi dan desain', '🔎')
    print(f'  Sumber : {quality}')
    print(f'  File   : {Path(input_path).resolve()}')
    print(f'  {len(data)} pasangan | {repeats} repeat x {folds} fold | alpha={alpha:g} | dua arah')
    print('  H0: mean selisih KNN-DT = 0; H1: mean selisih KNN-DT != 0')
    dashboard.section('02  Pemeriksaan asumsi - selisih berpasangan')
    dashboard.table(['Metrik','Shapiro W','p Shapiro','Normalitas','Outlier'],
        [(metric_label[r.Metric],number(r.Shapiro_W,6),probability(r.Shapiro_p), 'Ditolak' if r.Normality_Screen=='Reject_normality' else 'Tidak ditolak' if r.Normality_Screen=='No_evidence_against_normality' else 'N/A',r.Outlier_Count) for r in assumptions.itertuples()],numeric=(1,2,4))
    print('  Levene: diagnostik tambahan, bukan syarat paired t-test.')
    dashboard.section('03  Paired t-test (nominal)', '📐')
    dashboard.table(['Metrik','Mean diff','t-hitung','df','p-value'],
        [(metric_label[r.Metric],number(r.Mean_Difference,6),number(r.t_Statistic,6),r.DF,probability(r.p_Value)) for r in tests.itertuples()],numeric=(1,2,3,4))
    for r in tests.itertuples():
        print('  '+dashboard.paint(f'{metric_label[r.Metric]}: {r.Decision}', '1;32' if r.Decision.startswith('Tolak') else '1;33'))
        print(f'    t-kritis: [{number(r.t_Critical_Lower,6)}, {number(r.t_Critical_Upper,6)}] | Validasi SciPy: {r.Verification}')
    dashboard.section(f'04  CI {100*(1-alpha):g}% nominal dan effect size')
    dashboard.table(['Metrik','CI bawah','CI atas','Cohen dz','Holm p'],
        [(metric_label[r.Metric],number(r.CI_Lower,6),number(r.CI_Upper,6),number(r.Cohens_dz,6),probability(r.Holm_p)) for r in tests.itertuples()],numeric=(1,2,3,4))
    print('  Satuan selisih: inferensi ms; akurasi percentage point (pp).')
    dashboard.section('05  Analisis sensitivitas')
    dashboard.table(['Metrik','Metode','p-value','Keputusan'],
        [(metric_label[r.Metric],'Wilcoxon' if r.Method.startswith('Wilcoxon') else 'Corrected t',probability(r.p_Value),r.Decision.replace(' (nominal)','')) for r in sensitivity.itertuples()],numeric=(2,))
    dashboard.section('06  Interpretasi praktis', '💡')
    for r in summary.itertuples():
        print(f'  {metric_label[r.Metric]}:')
        import textwrap
        for message in (r.Practical_Interpretation, r.Normality_Interpretation, r.Deployment_Recommendation):
            print(textwrap.fill(message,width=dashboard.width,initial_indent='    ',subsequent_indent='    '))
    print('  PERHATIAN: gagal menolak H0 bukan bukti kesamaan.')
    print('  Fold CV berulang tidak independen secara otomatis; hasil inferensial bersifat nominal.')
    dashboard.finish(len(tables), out)
    return tables


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',type=Path,help='CSV bersih Anggota 2 (default: Anggota 2/2_results/2_cleaned_benchmark_results.csv)')
    p.add_argument('--output',type=Path,help='Default: Anggota 3/3_results untuk sumber varian ini')
    p.add_argument('--alpha',type=float,default=.05)
    p.add_argument('--repeats',type=int,default=3)
    p.add_argument('--folds',type=int,default=10)
    p.add_argument('--source-quality',choices=['unspecified','original','rounded'],default='unspecified',help='original hanya jika CSV berasal dari benchmark asli, bukan transkripsi')
    p.add_argument('--plain',action='store_true',help='Tampilan sederhana tanpa warna dan emoji')
    p.add_argument('--menu',action='store_true',help='Paksa menu interaktif')
    p.add_argument('--all-graphs',action='store_true',help='Analisis dan ekspor 10 PNG tanpa membuka jendela')
    p.add_argument('--no-menu',action='store_true',help='Jalankan analisis CSV saja seperti versi awal')
    args=p.parse_args()
    try:
        source=args.input or v.locate_input()
        def analyze():
            tables=run(source,args.output,args.alpha,args.repeats,args.folds,args.source_quality,plain=args.plain)
            quality=tables['3_data_validation.csv'].set_index('Check').loc['source_quality','Value']
            folder=args.output or Path(__file__).resolve().parent / ('3_results' if quality==v.SOURCE_QUALITY else '3_results_PROVISIONAL' if quality.startswith('PROVISIONAL') else '3_results_OTHER')
            caption=DATASET if quality==v.SOURCE_QUALITY else f'Sumber alternatif | {quality}'
            return tables,folder,caption
        interactive=args.menu or (not args.no_menu and not args.all_graphs and len(sys.argv)==1 and sys.stdin.isatty())
        if args.all_graphs or interactive:
            visual=importlib.import_module('3_visualization')
            if args.all_graphs:
                tables,folder,caption=analyze(); visual.render(tables,caption,folder,0)
            else:
                visual.menu(analyze,DATASET,source,args.output,Dashboard(args.plain))
        else: analyze()
    except (ValueError,OSError,ArithmeticError,ImportError,RuntimeError) as e:
        print(f'ERROR: {e}',file=sys.stderr);return 1
    return 0

if __name__=='__main__':
    sys.exit(main())
