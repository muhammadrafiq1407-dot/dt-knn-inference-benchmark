"""Uji mandiri menggunakan fixture sintetis sementara, BUKAN data eksperimen."""
import importlib
import tempfile
import unittest
from pathlib import Path
import contextlib
import io
import pandas as pd
import numpy as np
from scipy import stats as scipy_stats

main=importlib.import_module('2_main')
clean=importlib.import_module('2_data_cleaning')
stats=importlib.import_module('2_descriptive_analysis')

class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        self.path=self.root/'raw_benchmark_results.csv'
        self.df=pd.DataFrame([(i+1,i//10+1,i%10+1,1+i/100,8+i/10,30+i/10,32-i/10) for i in range(30)],columns=clean.COLUMNS)
        self.df.to_csv(self.path,index=False)
    def tearDown(self):
        self.temp.cleanup()
    def test_pipeline(self):
        with contextlib.redirect_stdout(io.StringIO()):
            t=main.run(self.path,self.root/'results')
        self.assertEqual(len(t),11)
        self.assertEqual(len(t['2_cleaned_benchmark_results.csv']),30)
        s=t['2_descriptive_statistics.csv'].iloc[0]
        self.assertAlmostEqual(s.Mean,self.df.DT_Inference_ms.mean())
        self.assertAlmostEqual(s.Sample_SD,np.std(self.df.DT_Inference_ms,ddof=1))
        self.assertEqual(len(t['2_outlier_analysis.csv']),180)
        self.assertTrue((t['2_histogram_distribution.csv'].groupby('Metric').Frequency.sum()==30).all())
        self.assertEqual(len(t['2_qqplot_data.csv']),180)
        self.assertEqual(len(list((self.root/'results').glob('*.csv'))),11)
    def test_date_rejected(self):
        self.df['DT_Inference_ms']=self.df.DT_Inference_ms.astype(str)
        self.df.loc[0,'DT_Inference_ms']='10/03/1900 16.18.00'
        self.df.to_csv(self.path,index=False)
        with self.assertRaisesRegex(ValueError,'bukan angka valid'):
            clean.clean_benchmark(self.path)
    def test_missing_pair_rejected(self):
        self.df.iloc[:-1].to_csv(self.path,index=False)
        with self.assertRaisesRegex(ValueError,'tidak lengkap'):
            clean.clean_benchmark(self.path)
    def test_identical_duplicate(self):
        pd.concat([self.df,self.df.iloc[:1]]).to_csv(self.path,index=False)
        result,audit=clean.clean_benchmark(self.path)
        self.assertEqual(len(result),30)
        self.assertEqual(audit.set_index('Check').loc['identical_duplicates_removed','Value'],1)
    def test_conflicting_duplicate(self):
        extra=self.df.iloc[:1].copy(); extra['DT_Inference_ms']=99
        pd.concat([self.df,extra]).to_csv(self.path,index=False)
        with self.assertRaisesRegex(ValueError,'duplikat'):
            clean.clean_benchmark(self.path)
    def test_outlier_retained(self):
        self.df.loc[29,'DT_Inference_ms']=100
        self.df.to_csv(self.path,index=False)
        with contextlib.redirect_stdout(io.StringIO()):
            t=main.run(self.path,self.root/'results')
        self.assertEqual(len(t['2_cleaned_benchmark_results.csv']),30)
        self.assertTrue(((t['2_flagged_outliers.csv'].Run_ID==30)&(t['2_flagged_outliers.csv'].Metric=='DT_Inference_ms')).any())
    def test_paired_direction(self):
        p=stats.paired_data(self.df)
        self.assertAlmostEqual(p.iloc[0][stats.DIFFS[0]],7)
        self.assertAlmostEqual(p.iloc[0][stats.DIFFS[1]],2)
    def test_ci_95(self):
        x = self.df.DT_Inference_ms
        r = stats.describe_series(x, 'DT_Inference_ms')
        se = scipy_stats.sem(x)
        lo, hi = scipy_stats.t.interval(.95, len(x)-1, loc=x.mean(), scale=se)
        self.assertAlmostEqual(r['Standard_Error'], se)
        self.assertAlmostEqual(r['CI_95_Lower'], lo)
        self.assertAlmostEqual(r['CI_95_Upper'], hi)
    def test_default_input(self):
        source = main.SOURCE
        if source.is_file():
            self.assertEqual(main.locate_input(), source)
        else:
            with self.assertRaises(FileNotFoundError):
                main.locate_input()
    def test_invalid_accuracy(self):
        self.df.loc[0,'DT_Accuracy_pct']=101
        self.df.to_csv(self.path,index=False)
        with self.assertRaisesRegex(ValueError,'di luar'):
            clean.clean_benchmark(self.path)

    def test_wrong_source_cannot_overwrite_main_results(self):
        with contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(ValueError, 'Output utama'):
                main.run(self.path, Path(main.__file__).resolve().parent / '2_results', plain=True)

    def test_plain_dashboard(self):
        with contextlib.redirect_stdout(io.StringIO()) as captured:
            main.run(self.path, self.root/'plain_results', plain=True)
        self.assertIn('SELESAI', captured.getvalue())
        self.assertNotIn('\033[', captured.getvalue())

if __name__=='__main__':
    unittest.main(verbosity=2)
