"""Analisis tambahan, bukan pengganti rancangan eksperimen yang independen."""
import importlib
import numpy as np
import pandas as pd
from scipy import stats
v=importlib.import_module('3_data_validation')
test=importlib.import_module('3_paired_t_test')


def analyze(data,alpha,folds):
    rows=[]; repeat=[]
    for metric in v.METRICS:
        d=v.difference(data,metric); n=len(d); r=test.compute(d,alpha)
        # Wilcoxon tests symmetric difference distribution/location, not equality of means.
        if np.all(d==0):
            w,p=np.nan,np.nan
        else:
            w,p=stats.wilcoxon(d,alternative='two-sided',zero_method='wilcox',correction=True,method='approx')
        rows.append(dict(Metric=metric,Method='Wilcoxon signed-rank (normal approximation)',Statistic=w,DF=np.nan,p_Value=p,Alpha=alpha,Decision=test.decision(p,alpha),CI_Lower=np.nan,CI_Upper=np.nan,Effective_SE=np.nan,Test_Train_Ratio=np.nan,
                         Caveat='Exploratory; assumes independent and symmetric differences; targets location not mean; zeros excluded.'))
        # Corrected resampled t heuristic: SE = SD sqrt(1/n + n_test/n_train).
        # Equal-sized k-fold: ratio = 1/(k-1). Not a guaranteed valid model for timing data.
        ratio=1/(folds-1); se=r['Sample_SD']*np.sqrt(1/n+ratio)
        t=r['Mean_Difference']/se if se>0 else np.nan
        p=float(2*stats.t.sf(abs(t),n-1)) if np.isfinite(t) else np.nan
        crit=stats.t.ppf(1-alpha/2,n-1)
        rows.append(dict(Metric=metric,Method='Corrected resampled t (sensitivity heuristic)',Statistic=t,DF=n-1,p_Value=p,Alpha=alpha,Decision=test.decision(p,alpha),
                         CI_Lower=r['Mean_Difference']-crit*se if se>0 else np.nan,CI_Upper=r['Mean_Difference']+crit*se if se>0 else np.nan,Effective_SE=se,Test_Train_Ratio=ratio,
                         Caveat='Approximate CV correction; assumes equal fold sizes; not validated for hardware timing. Does not prove independence.'))
        for rid,g in data.groupby('Repeat'):
            x=v.difference(g,metric)
            repeat.append(dict(Metric=metric,Repeat=int(rid),N=len(x),Mean_Difference=x.mean(),Sample_SD=x.std(ddof=1),Min=x.min(),Max=x.max(),
                               Positive_Count=int((x>0).sum()),Negative_Count=int((x<0).sum()),Ties=int((x==0).sum()),Note='Descriptive only; repeats reuse dataset.'))
    return pd.DataFrame(rows),pd.DataFrame(repeat)
