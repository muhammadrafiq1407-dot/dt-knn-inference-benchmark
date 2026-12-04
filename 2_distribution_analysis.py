"""Data numerik untuk EDA (histogram, boxplot, Q-Q); tidak membuat gambar."""
import numpy as np
import pandas as pd
from scipy.stats import probplot


def distribution_tables(df, summary):
    hist, qq, box = [], [], []
    names=summary.Metric.tolist()
    # Batas kelas sama untuk DT dan KNN pada metrik sejenis.
    groups=[names[:2], names[2:4], [names[4]], [names[5]]]
    for group in groups:
        pooled=df[group].to_numpy().ravel()
        k=int(np.ceil(1+np.log2(len(df))))
        edges=np.histogram_bin_edges(pooled,bins=k)
        for name in group:
            counts,_=np.histogram(df[name],bins=edges)
            cumulative=0
            for i,count in enumerate(counts):
                cumulative+=int(count)
                hist.append({'Metric':name,'Bin':i+1,'Lower':edges[i],'Upper':edges[i+1],
                             'Upper_Inclusive':i==len(counts)-1,'Frequency':int(count),
                             'Relative_pct':100*count/len(df),'Cumulative_Frequency':cumulative})
    for s in summary.to_dict('records'):
        name=s['Metric']; x=df[name]
        theoretical,ordered=probplot(x,dist='norm',fit=False)
        for i,(t,v) in enumerate(zip(theoretical,ordered),1):
            qq.append({'Metric':name,'Rank':i,'Theoretical_Quantile':t,'Observed_Quantile':v})
        inner=x[(x>=s['Lower_Fence'])&(x<=s['Upper_Fence'])]
        box.append({'Metric':name,'Whisker_Low':inner.min(),'Q1':s['Q1'],
                    'Median':s['Median'],'Q3':s['Q3'],'Whisker_High':inner.max(),
                    'Outlier_Count':s['Outlier_Count']})
    return pd.DataFrame(hist),pd.DataFrame(qq),pd.DataFrame(box)
