"""Anggota 2 | Topik 09 | Jalankan: python 2_main.py --input raw_benchmark_results.csv"""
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
    rounded = input_path.name == '2_benchmark_from_report_ROUNDED.csv'
    digest=hashlib.sha256(input_path.read_bytes()).hexdigest()
    data,audit=clean.clean_benchmark(input_path,repeats,folds)
    paired=stats.paired_data(data)
    summary=stats.descriptive(paired)
    details,flagged=out.detect_outliers(paired,summary)
    histogram,qq,box=dist.distribution_tables(paired,summary)
    audit.loc[audit.Check.eq('source'),'Value']=input_path.name
    audit.loc[len(audit)]=['source_sha256',digest]
    audit.loc[len(audit)]=['source_quality','PROVISIONAL_ROUNDED_REPORT' if rounded else 'USER_SUPPLIED_CSV_NOT_INDEPENDENTLY_VERIFIED']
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
    print(summary[['Metric','N','Mean','Median','Sample_SD','IQR','Outlier_Count']].to_string(index=False))
    print(f'{len(tables)} CSV disimpan di {output_dir}')
    return tables


def locate_input():
    for root in (Path.cwd(),Path(__file__).resolve().parent,Path(__file__).resolve().parent.parent):
        for relative in ('Data_mentah/hasil_data_mentah.csv','2_raw_benchmark_results.csv','data/raw/raw_benchmark_results.csv'):
            candidate=root/relative
            if candidate.is_file():
                return candidate
    fallback=Path(__file__).resolve().parent/'2_benchmark_from_report_ROUNDED.csv'
    if fallback.is_file():
        return fallback
    raise FileNotFoundError('raw_benchmark_results.csv tidak ditemukan. Gunakan --input PATH.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,help='CSV asli hasil benchmark Anggota 1')
    parser.add_argument('--output',type=Path,default=None,help='Folder hasil CSV (default: 2_results atau 2_results_PROVISIONAL)')
    parser.add_argument('--repeats',type=int,default=3)
    parser.add_argument('--folds',type=int,default=10)
    args=parser.parse_args()
    try:
        source=args.input or locate_input()
        output=args.output or Path('2_results_PROVISIONAL' if source.name == '2_benchmark_from_report_ROUNDED.csv' else '2_results')
        run(source,output,args.repeats,args.folds)
    except (ValueError,OSError) as exc:
        print(f'ERROR: {exc}',file=sys.stderr)
        return 1
    return 0


if __name__=='__main__':
    sys.exit(main())
