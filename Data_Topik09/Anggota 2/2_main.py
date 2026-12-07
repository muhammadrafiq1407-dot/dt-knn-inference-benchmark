"""Anggota 2 | Topik 09 | Data benchmark Breast Cancer pemberian dosen. Jalankan: python 2_main.py"""
import argparse
import importlib
from pathlib import Path
import hashlib
import sys

clean=importlib.import_module('2_data_cleaning')
stats=importlib.import_module('2_descriptive_analysis')
out=importlib.import_module('2_outlier_analysis')
dist=importlib.import_module('2_distribution_analysis')


def run(input_path, output_dir, repeats=3, folds=10):
    if repeats<1 or folds<2 or repeats*folds<4:
        raise ValueError('Gunakan repeats >= 1, folds >= 2, total pasangan >= 4.')
    input_path=Path(input_path).resolve()
    rounded = any(tag in str(input_path).upper() for tag in ('PROVISIONAL', 'ROUNDED', 'SEMENTARA'))
    digest=hashlib.sha256(input_path.read_bytes()).hexdigest()
    data,audit=clean.clean_benchmark(input_path,repeats,folds)
    paired=stats.paired_data(data)
    summary=stats.descriptive(paired)
    details,flagged=out.detect_outliers(paired,summary)
    histogram,qq,box=dist.distribution_tables(paired,summary)
    audit.loc[audit.Check.eq('source'),'Value']=input_path.name
    audit.loc[len(audit)]=['source_sha256',digest]
    official = Path(__file__).resolve().parent.parent / 'Data_mentah' / 'hasil_data_mentah.csv'
    is_official = official.is_file() and digest == hashlib.sha256(official.read_bytes()).hexdigest()
    quality = ('PROVISIONAL_ROUNDED_REPORT' if rounded else
               'DOSEN_BREAST_CANCER_CONVERTED' if is_official else
               'USER_SUPPLIED_CSV_NOT_INDEPENDENTLY_VERIFIED')
    audit.loc[len(audit)]=['source_quality', quality]
    if is_official and not rounded:
        audit.loc[len(audit)]=['source_note','Data benchmark dosen dari Data_mentah/hasil_data_mentah.csv; bukan hasil benchmark mandiri.']
        audit.loc[len(audit)]=['repeat_mapping','Repeat/Fold dipetakan dari nomor 1–30; diasumsikan urutan 3 x 10 fold.']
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
    output_dir=Path(output_dir).resolve()
    if any(output_dir/name==input_path for name in tables):
        raise ValueError('Lokasi output tidak boleh menimpa file sumber.')
    output_dir.mkdir(parents=True,exist_ok=True)
    for name,table in tables.items():
        table.to_csv(output_dir/name,index=False,encoding='utf-8',na_rep='')
    print(f'Validasi berhasil: {len(data)} pasangan, {len(flagged)} penandaan outlier lintas metrik.')
    print('Outlier tetap dipertahankan. Ringkasan statistik:')
    print(summary[['Metric','N','Mean','Median','Sample_SD','IQR','Outlier_Count','CI_95_Lower','CI_95_Upper']].to_string(index=False))
    print(f'{len(tables)} CSV disimpan di {output_dir}')
    return tables


def locate_input():
    source = Path(__file__).resolve().parent.parent / 'Data_mentah' / 'hasil_data_mentah.csv'
    if source.is_file():
        return source
    raise FileNotFoundError('Data terbaru tidak ditemukan: Data_mentah/hasil_data_mentah.csv')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,help='CSV data dosen yang telah dikonversi (default: Data_mentah/hasil_data_mentah.csv)')
    parser.add_argument('--output',type=Path,default=None,help='Folder hasil CSV (default: Anggota 2/2_results untuk data dosen)')
    parser.add_argument('--repeats',type=int,default=3)
    parser.add_argument('--folds',type=int,default=10)
    args=parser.parse_args()
    try:
        source=args.input or locate_input()
        official = locate_input() if args.input is None else Path(__file__).resolve().parent.parent / 'Data_mentah' / 'hasil_data_mentah.csv'
        is_official = official.is_file() and hashlib.sha256(source.read_bytes()).hexdigest() == hashlib.sha256(official.read_bytes()).hexdigest()
        output = args.output or (Path(__file__).resolve().parent / ('2_results' if is_official else '2_results_OTHER'))
        run(source,output,args.repeats,args.folds)
    except (ValueError,OSError) as exc:
        print(f'ERROR: {exc}',file=sys.stderr)
        return 1
    return 0


if __name__=='__main__':
    sys.exit(main())
