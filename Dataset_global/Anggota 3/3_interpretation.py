"""Ringkasan keputusan statistik dan makna praktis dengan batasan CV."""
import pandas as pd


def build(tests,effects,assumptions,sensitivity):
    rows=[]
    for _,t in tests.iterrows():
        m=t.Metric; e=effects[effects.Metric==m].iloc[0]; a=assumptions[assumptions.Metric==m].iloc[0]
        corrected=sensitivity[(sensitivity.Metric==m)&sensitivity.Method.str.startswith('Corrected')].iloc[0]
        if m=='Inference':
            practical=f'Latensi rata-rata DT {e.Mean_DT:.6f} ms, KNN {e.Mean_KNN:.6f} ms per batch; reduksi DT {e.DT_Latency_Reduction_pct:.2f}% (negatif berarti DT lebih lambat).'
        else:
            practical=f'Akurasi rata-rata DT {e.Mean_DT:.4f}%, KNN {e.Mean_KNN:.4f}%; selisih KNN-DT {e.Mean_Difference:.4f} pp. SD DT {e.DT_SD:.4f} pp, KNN {e.KNN_SD:.4f} pp.'
        rows.append(dict(Metric=m,Nominal_Decision=t.Decision,Holm_Decision=t.Holm_Decision,Normality_Screen=a.Normality_Screen,
                         Corrected_Sensitivity_Decision=corrected.Decision,Practical_Interpretation=practical,
                         Statistical_Interpretation='Keputusan bersifat nominal, bukan bukti final; gagal menolak H0 tidak membuktikan kesamaan.',
                         Limitation='Fold berulang menggunakan dataset tumpang tindih; independensi tidak terjamin. Satu eksperimen tidak membuktikan generalisasi atau validitas klinis.'))
    return pd.DataFrame(rows)
