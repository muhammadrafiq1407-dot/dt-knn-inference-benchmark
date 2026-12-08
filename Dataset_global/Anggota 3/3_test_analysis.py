"""Unit test mandiri; data sintetis hanya dalam temporary directory."""
import importlib
import tempfile
from pathlib import Path
import unittest
import contextlib
import io
import numpy as np
import pandas as pd
from scipy import stats
v=importlib.import_module('3_data_validation'); t=importlib.import_module('3_paired_t_test')
a=importlib.import_module('3_assumption_analysis'); s=importlib.import_module('3_sensitivity_analysis')
m=importlib.import_module('3_main')

class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/'input.csv'
        self.df=pd.DataFrame({'Run_ID':range(1,31),'Repeat':np.repeat([1,2,3],10),'Fold':np.tile(range(1,11),3),
                              'DT_Inference_ms':np.linspace(.7,1.2,30),'KNN_Inference_ms':np.linspace(7,10,30),
                              'DT_Accuracy_pct':np.linspace(30,40,30),'KNN_Accuracy_pct':np.linspace(31,39,30)})
    def tearDown(self):self.tmp.cleanup()
    def load(self):
        self.df.to_csv(self.path,index=False);return v.load(self.path)[0]
    def test_manual_matches_scipy(self):
        d=np.array([1.,3.,4.,2.,5.]);r=t.compute(d)
        check=stats.ttest_1samp(d,0)
        self.assertAlmostEqual(r['t_Statistic'],check.statistic);self.assertAlmostEqual(r['p_Value'],check.pvalue)
    def test_ci_and_dz(self):
        d=np.array([1.,2.,3.,4.]);r=t.compute(d)
        self.assertAlmostEqual(r['Cohens_dz'],d.mean()/d.std(ddof=1));self.assertAlmostEqual(r['CI_Lower']+r['CI_Upper'],2*d.mean())
    def test_holm(self):np.testing.assert_allclose(t.holm([.04,.01]),[.04,.02])
    def test_constant(self):self.assertEqual(t.compute([1,1,1,1])['Decision'],'Undefined')
    def test_pair_direction(self):self.assertTrue((v.difference(self.load(),'Inference')>0).all())
    def test_date_rejected(self):
        self.df['DT_Inference_ms']=self.df.DT_Inference_ms.astype(object);self.df.loc[0,'DT_Inference_ms']='10/03/1900'
        with self.assertRaises(ValueError):self.load()
    def test_missing_pair(self):
        self.df=self.df.iloc[:-1]
        with self.assertRaises(ValueError):self.load()
    def test_duplicate_pair(self):
        self.df.loc[1,'Fold']=1
        with self.assertRaises(ValueError):self.load()
    def test_accuracy_range(self):
        self.df.loc[1,'DT_Accuracy_pct']=101
        with self.assertRaises(ValueError):self.load()
    def test_outliers_retained(self):
        self.df.loc[0,'KNN_Inference_ms']=1000;d=self.load();ass,detail,qq=a.analyze(d,.05)
        self.assertEqual(len(d),30);self.assertEqual(len(detail),60);self.assertGreater(ass.Outlier_Count.sum(),0);self.assertEqual(len(qq),60)
    def test_corrected_se(self):
        d=self.load();r,_=s.analyze(d,.05,10);x=r.iloc[1]
        self.assertAlmostEqual(x.Effective_SE,v.difference(d,'Inference').std(ddof=1)*np.sqrt(1/30+1/9))
    def test_fallback_quality(self):
        if v.FALLBACK.exists():
            _,_,quality=v.load(v.FALLBACK);self.assertTrue(quality.startswith('PROVISIONAL'))
            with self.assertRaises(ValueError):v.load(v.FALLBACK,declared='original')
    def test_variant_source(self):
        source = v.SOURCE
        if not source.is_file():
            self.skipTest('CSV sumber tidak tersedia pada salinan test')
        data, _, quality = v.load(source)
        self.assertEqual(quality, v.SOURCE_QUALITY)
        self.assertTrue(v.matches_variant_data(data))
        data.loc[0, 'DT_Inference_ms'] += 1
        self.assertFalse(v.matches_variant_data(data))
    def test_normality_interpretation(self):
        source = v.SOURCE
        if not source.is_file():
            self.skipTest('CSV sumber tidak tersedia pada salinan test')
        tables = m.run(source, Path(self.tmp.name)/'teacher_results')
        ass = tables['3_assumption_tests.csv'].set_index('Metric')
        summary = tables['3_interpretation.csv'].set_index('Metric')
        self.assertIn('batch 300', summary.loc['Inference','Practical_Interpretation'])
        if ass.loc['Accuracy','Shapiro_p'] < .05:
            self.assertIn('menolak normalitas', summary.loc['Accuracy','Normality_Interpretation'])
        self.assertIn('Wilcoxon_Decision', summary.columns)
    def test_pipeline(self):
        self.load();out=Path(self.tmp.name)/'results';tables=m.run(self.path,out)
        self.assertEqual(len(tables),10);self.assertEqual(len(list(out.glob('3_*.csv'))),10)
        self.assertEqual(len(tables['3_paired_input.csv']),30)
        self.assertEqual(set(pd.read_csv(out/'3_paired_t_test.csv').Verification),{'PASS'})

    def test_wrong_source_cannot_overwrite_main_results(self):
        self.load()
        with contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(ValueError, 'Output utama'):
                m.run(self.path, v.ROOT/'3_results', plain=True)

    def test_default_rejects_stale_cleaned_data(self):
        from unittest.mock import patch
        root = Path(self.tmp.name)
        mock_root = root/'Anggota 3'
        target = root/'Anggota 2'/'2_results'/'2_cleaned_benchmark_results.csv'
        target.parent.mkdir(parents=True)
        self.df.to_csv(target,index=False)
        if not v.SOURCE.exists():
            self.skipTest('CSV sumber tidak tersedia')
        with patch.object(v,'ROOT',mock_root):
            with self.assertRaisesRegex(ValueError, 'tidak sesuai'):
                v.locate_input()

if __name__=='__main__':unittest.main(verbosity=2)
