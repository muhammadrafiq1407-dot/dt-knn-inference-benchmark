"""Statistik deskriptif: simpangan baku/varians sampel, kuartil inklusif."""
import numpy as np
import pandas as pd
from scipy import stats

METRICS = ['DT_Inference_ms', 'KNN_Inference_ms', 'DT_Accuracy_pct', 'KNN_Accuracy_pct']
DIFFS = ['Inference_Diff_KNN_minus_DT_ms', 'Accuracy_Diff_KNN_minus_DT_pp']


def paired_data(df):
    result = df.copy()
    result[DIFFS[0]] = result.KNN_Inference_ms - result.DT_Inference_ms
    result[DIFFS[1]] = result.KNN_Accuracy_pct - result.DT_Accuracy_pct
    result['Speed_Ratio_KNN_over_DT'] = result.KNN_Inference_ms / result.DT_Inference_ms
    return result


def describe_series(s, name):
    n = len(s)
    q1, q3 = s.quantile([.25,.75], interpolation='linear')
    iqr = q3-q1
    low, high = q1-1.5*iqr, q3+1.5*iqr
    mean, sd = s.mean(), s.std(ddof=1)
    # CI t 95% nominal untuk mean; tidak mengoreksi dependensi repeated CV.
    se = sd / np.sqrt(n) if n > 1 else np.nan
    t_critical = stats.t.ppf(0.975, df=n-1) if n > 1 else np.nan
    ci_lower = mean - t_critical * se
    ci_upper = mean + t_critical * se
    # CV hanya untuk skala rasio positif; tidak untuk selisih bertanda.
    cv = 100*sd/mean if name in METRICS and mean > 0 else np.nan
    return {'Metric': name, 'N': n, 'Sum': s.sum(), 'Mean': mean, 'Median': s.median(),
            'Sample_SD': sd, 'Sample_Variance': s.var(ddof=1), 'Min': s.min(),
            'Max': s.max(), 'Range': s.max()-s.min(), 'Q1': q1, 'Q3': q3,
            'IQR': iqr, 'Lower_Fence': low, 'Upper_Fence': high,
            'Outlier_Count': int(((s<low)|(s>high)).sum()), 'CV_pct': cv,
            'Skewness': s.skew() if s.nunique()>1 else np.nan,
            'Excess_Kurtosis': s.kurt() if s.nunique()>1 else np.nan,
            'Standard_Error': se, 'CI_95_Lower': ci_lower, 'CI_95_Upper': ci_upper}


def descriptive(df):
    return pd.DataFrame([describe_series(df[c],c) for c in METRICS+DIFFS])


def by_repeat(df):
    rows=[]
    for repeat,g in df.groupby('Repeat',sort=True):
        for name in METRICS+DIFFS:
            rows.append({'Repeat':repeat, **describe_series(g[name],name)})
    return pd.DataFrame(rows)


def comparison(df):
    rows=[]
    for metric,dt,knn in [('Inference_ms',METRICS[0],METRICS[1]),('Accuracy_pct',METRICS[2],METRICS[3])]:
        a,b=df[dt],df[knn]
        diff=b-a
        rows.append({'Metric':metric,'DT_Mean':a.mean(),'KNN_Mean':b.mean(),
                     'DT_SD':a.std(ddof=1),'KNN_SD':b.std(ddof=1),
                     'Mean_Difference_KNN_minus_DT':diff.mean(),
                     'DT_Better_Pairs':int((a<b).sum() if metric=='Inference_ms' else (a>b).sum()),
                     'KNN_Better_Pairs':int((b<a).sum() if metric=='Inference_ms' else (b>a).sum()),
                     'Ties':int((a==b).sum()),
                     'Ratio_of_Means_KNN_over_DT':b.mean()/a.mean() if metric=='Inference_ms' else np.nan,
                     'DT_Latency_Reduction_vs_KNN_pct':100*(b.mean()-a.mean())/b.mean() if metric=='Inference_ms' else np.nan})
    return pd.DataFrame(rows)
