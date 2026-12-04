"""Pemeriksaan normalitas selisih, pagar Tukey, dan data Q-Q; bukan bukti independensi."""
import importlib
import numpy as np
import pandas as pd
from scipy import stats
v = importlib.import_module('3_data_validation')


def analyze(data, alpha):
    assumptions, outliers, qq = [], [], []
    for metric,(dt,knn,unit) in v.METRICS.items():
        d = v.difference(data,metric)
        q1,q3 = np.quantile(d,[.25,.75]); iqr=q3-q1
        low,high=q1-1.5*iqr,q3+1.5*iqr
        flags=(d<low)|(d>high)
        w,p = stats.shapiro(d) if np.ptp(d)>0 else (np.nan,np.nan)
        # Levene is supplementary only; equality of marginal variance is NOT a paired-t assumption.
        a,b=data[dt].to_numpy(float),data[knn].to_numpy(float)
        lev,lp = stats.levene(a,b,center='median') if np.ptp(a)>0 or np.ptp(b)>0 else (np.nan,np.nan)
        assumptions.append(dict(Metric=metric,N=len(d),Shapiro_W=w,Shapiro_p=p,Alpha=alpha,
            Normality_Screen=('Undefined_constant' if not np.isfinite(p) else 'Reject_normality' if p<alpha else 'No_evidence_against_normality'),
            Q1=q1,Q3=q3,IQR=iqr,Lower_Fence=low,Upper_Fence=high,Outlier_Count=int(flags.sum()),
            Skewness=stats.skew(d,bias=False) if np.ptp(d)>0 else np.nan,
            Excess_Kurtosis=stats.kurtosis(d,bias=False) if np.ptp(d)>0 else np.nan,
            Levene_Statistic_Exploratory=lev,Levene_p_Exploratory=lp,
            Levene_Note='Marginal diagnostic only; paired observations violate usual independent-group interpretation; not a paired-t assumption.',
            Independence='Not established; repeated CV folds overlap',Outlier_Policy='Retain all valid pairs'))
        for i,row in data.iterrows():
            outliers.append(dict(Metric=metric,Run_ID=int(row.Run_ID),Repeat=int(row.Repeat),Fold=int(row.Fold),Difference=d[i],Lower_Fence=low,Upper_Fence=high,Is_Outlier=bool(flags[i])))
        theoretical,observed=stats.probplot(d,dist='norm',fit=False)
        for i,(x,y) in enumerate(zip(theoretical,observed),1):
            qq.append(dict(Metric=metric,Rank=i,Theoretical_Normal_Quantile=x,Observed_Difference=y))
    return pd.DataFrame(assumptions),pd.DataFrame(outliers),pd.DataFrame(qq)
