"""Uji utama Topik 09: paired t-test dua arah dan CI t nominal."""
import importlib
import math
import numpy as np
import pandas as pd
from scipy import stats
v=importlib.import_module('3_data_validation')


def decision(p,alpha):
    return 'Undefined' if not np.isfinite(p) else 'Tolak H0 (nominal)' if p<alpha else 'Gagal Tolak H0 (nominal)'


def compute(d,alpha=.05):
    d=np.asarray(d,dtype=float); n=len(d); df=n-1
    mean=float(d.mean()); sd=float(d.std(ddof=1)); se=sd/math.sqrt(n)
    crit=float(stats.t.ppf(1-alpha/2,df))
    t=mean/se if se>0 else np.nan
    p=float(2*stats.t.sf(abs(t),df)) if np.isfinite(t) else np.nan
    return dict(N=n,DF=df,Sum_Difference=float(d.sum()),Mean_Difference=mean,Sample_SD=sd,Sample_Variance=sd**2,
                Standard_Error=se,t_Statistic=t,t_Critical_Lower=-crit,t_Critical_Upper=crit,p_Value=p,Alpha=alpha,
                Confidence_Level=1-alpha,CI_Lower=mean-crit*se if se>0 else np.nan,CI_Upper=mean+crit*se if se>0 else np.nan,
                Cohens_dz=mean/sd if sd>0 else np.nan,Decision=decision(p,alpha))


def holm(pvalues):
    """Koreksi Holm untuk dua metrik. NaN tidak dianggap signifikan; tetap hitung keluarga penuh."""
    ps=np.asarray(pvalues,float); m=len(ps); result=np.full(m,np.nan); running=0.
    for j,idx in enumerate(np.argsort(np.where(np.isfinite(ps),ps,np.inf))):
        if np.isfinite(ps[idx]):
            running=max(running,(m-j)*ps[idx]); result[idx]=min(1.,running)
    return result


def analyze(data,alpha):
    tests=[]; effects=[]
    for metric,(dt,knn,unit) in v.METRICS.items():
        d=v.difference(data,metric); r=compute(d,alpha)
        library=stats.ttest_rel(data[knn],data[dt]) if r['Sample_SD']>0 else None
        if library is not None and not (np.isclose(r['t_Statistic'],library.statistic,rtol=1e-10,atol=1e-12) and np.isclose(r['p_Value'],library.pvalue,rtol=1e-10,atol=1e-30)):
            raise ArithmeticError('Perhitungan manual dan SciPy tidak cocok.')
        tests.append(dict(Metric=metric,Unit=unit,Difference='KNN - DT',H0='mean difference = 0',H1='mean difference != 0',Tail='two-sided',**r,
                          Scipy_t=library.statistic if library is not None else np.nan,Scipy_p=library.pvalue if library is not None else np.nan,
                          Verification='PASS' if library is not None else 'UNDEFINED_ZERO_SD',Inference_Status='Nominal; repeated folds not independent'))
        dz=r['Cohens_dz']; magnitude=('Undefined' if not np.isfinite(dz) else 'Negligible' if abs(dz)<.2 else 'Small' if abs(dz)<.5 else 'Medium' if abs(dz)<.8 else 'Large')
        a,b=float(data[dt].mean()),float(data[knn].mean())
        effects.append(dict(Metric=metric,Unit=unit,Mean_DT=a,Mean_KNN=b,Mean_Difference=r['Mean_Difference'],Cohens_dz=dz,Abs_dz=abs(dz),Magnitude_Heuristic=magnitude,
                            CI_Lower_Nominal=r['CI_Lower'],CI_Upper_Nominal=r['CI_Upper'],KNN_over_DT_Mean_Ratio=b/a if unit=='ms' else np.nan,
                            DT_Latency_Reduction_pct=100*(b-a)/b if unit=='ms' else np.nan,
                            DT_SD=float(data[dt].std(ddof=1)),KNN_SD=float(data[knn].std(ddof=1)),
                            DT_Better_Pairs=int((d>0).sum() if unit=='ms' else (d<0).sum()),KNN_Better_Pairs=int((d<0).sum() if unit=='ms' else (d>0).sum()),Ties=int((d==0).sum()),
                            Note='Effect sign follows KNN-DT; magnitude thresholds only heuristic. CI is nominal.'))
    t=pd.DataFrame(tests); t['Holm_p']=holm(t.p_Value);t['Holm_Decision']=[decision(p,alpha) for p in t.Holm_p]
    return t,pd.DataFrame(effects)
