"""Anggota 3 - Topik 09. Data benchmark dosen. Jalankan: python 3_main.py"""
import argparse
import importlib
from pathlib import Path
import sys

v=importlib.import_module('3_data_validation')
a=importlib.import_module('3_assumption_analysis')
t=importlib.import_module('3_paired_t_test')
s=importlib.import_module('3_sensitivity_analysis')
i=importlib.import_module('3_interpretation')


def run(input_path,output=None,alpha=.05,repeats=3,folds=10,source_quality='unspecified'):
    if not 0<alpha<1:
        raise ValueError('Alpha harus lebih dari 0 dan kurang dari 1.')
    data,audit,quality=v.load(input_path,repeats,folds,source_quality)
    assumptions,outliers,qq=a.analyze(data,alpha)
    tests,effects=t.analyze(data,alpha)
    sensitivity,repeat=s.analyze(data,alpha,folds)
    summary=i.build(tests,effects,assumptions,sensitivity)
    audit.loc[len(audit)]=['alpha',alpha]
    audit.loc[len(audit)]=['difference_direction','KNN - DT; ms and percentage points']
    audit.loc[len(audit)]=['independence','not established; all inferential outputs nominal or sensitivity']
    tables={'3_paired_input.csv':data,'3_data_validation.csv':audit,'3_assumption_tests.csv':assumptions,
            '3_difference_outliers.csv':outliers,'3_qqplot_data.csv':qq,'3_paired_t_test.csv':tests,
            '3_effect_size_ci.csv':effects,'3_sensitivity_tests.csv':sensitivity,
            '3_repeat_consistency.csv':repeat,'3_interpretation.csv':summary}
    out=Path(output or (Path(__file__).resolve().parent / ('3_results' if quality == 'DOSEN_BREAST_CANCER_CONVERTED' else '3_results_PROVISIONAL' if quality.startswith('PROVISIONAL') else '3_results_OTHER'))).resolve()
    if any(out/name==Path(input_path).resolve() for name in tables):
        raise ValueError('Output tidak boleh menimpa input.')
    out.mkdir(parents=True,exist_ok=True)
    for name,table in tables.items():
        table=table.copy();table.insert(0,'Source_Quality',quality)
        table.to_csv(out/name,index=False,encoding='utf-8',na_rep='')
    print(f'Sumber: {quality}; {len(data)} pasangan. Alpha={alpha}.')
    print(tests[['Metric','N','Mean_Difference','t_Statistic','DF','p_Value','Decision']].to_string(index=False))
    print('PERHATIAN: paired t-test dan CI nominal; fold repeated CV tidak independen secara otomatis.')
    print(f'{len(tables)} CSV disimpan di {out}')
    return tables


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',type=Path,help='CSV bersih Anggota 2 (default: Anggota 2/2_results/2_cleaned_benchmark_results.csv)')
    p.add_argument('--output',type=Path,help='Default: Anggota 3/3_results untuk data dosen')
    p.add_argument('--alpha',type=float,default=.05)
    p.add_argument('--repeats',type=int,default=3)
    p.add_argument('--folds',type=int,default=10)
    p.add_argument('--source-quality',choices=['unspecified','original','rounded'],default='unspecified',help='original hanya jika CSV berasal dari benchmark asli, bukan transkripsi')
    args=p.parse_args()
    try:
        run(args.input or v.locate_input(),args.output,args.alpha,args.repeats,args.folds,args.source_quality)
    except (ValueError,OSError,ArithmeticError) as e:
        print(f'ERROR: {e}',file=sys.stderr);return 1
    return 0

if __name__=='__main__':
    sys.exit(main())
