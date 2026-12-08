"""Ringkasan keputusan statistik dan makna praktis dengan batasan CV."""
import pandas as pd


def build(tests,effects,assumptions,sensitivity,latency_context="per fold"):
    rows=[]
    for _,t in tests.iterrows():
        m=t.Metric; e=effects[effects.Metric==m].iloc[0]; a=assumptions[assumptions.Metric==m].iloc[0]
        corrected=sensitivity[(sensitivity.Metric==m)&sensitivity.Method.str.startswith('Corrected')].iloc[0]
        if m=='Inference':
            practical=f'Latensi rata-rata DT {e.Mean_DT:.6f} ms, KNN {e.Mean_KNN:.6f} ms {latency_context}; reduksi DT {e.DT_Latency_Reduction_pct:.2f}% (negatif berarti DT lebih lambat).'
        else:
            practical=f'Akurasi rata-rata DT {e.Mean_DT:.4f}%, KNN {e.Mean_KNN:.4f}%; selisih KNN-DT {e.Mean_Difference:.4f} pp. SD DT {e.DT_SD:.4f} pp, KNN {e.KNN_SD:.4f} pp.'
        wilcoxon=sensitivity[(sensitivity.Metric==m)&sensitivity.Method.str.startswith('Wilcoxon')].iloc[0]
        normality_note = ('Shapiro-Wilk menolak normalitas selisih; paired t-test nominal perlu ditafsirkan hati-hati. '
                          'Wilcoxon ditampilkan sebagai analisis sensitivitas, bukan uji kesamaan mean; simetri dan independensi juga belum terjamin.'
                          if a.Normality_Screen == 'Reject_normality' else
                          'Normalitas selisih tidak ditolak; ini bukan bukti normalitas atau independensi.'
                          if a.Normality_Screen == 'No_evidence_against_normality' else
                          'Normalitas selisih tidak dapat dinilai.')
        if m=='Inference':
            recommendation = ('Pertimbangkan DT untuk kebutuhan inferensi cepat berdasarkan data ini.' if e.Mean_DT < e.Mean_KNN else
                              'Pertimbangkan KNN untuk kebutuhan inferensi cepat berdasarkan data ini.' if e.Mean_DT > e.Mean_KNN else
                              'Tidak ada keunggulan mean latensi pada data ini.')
        else:
            recommendation = 'Evaluasi kebutuhan akurasi dan validasi tambahan sebelum deployment; gagal menolak H0 bukan bukti ekuivalensi atau kelayakan klinis.'
        rows.append(dict(Metric=m,Nominal_Decision=t.Decision,Holm_Decision=t.Holm_Decision,Normality_Screen=a.Normality_Screen,
                         Corrected_Sensitivity_Decision=corrected.Decision,Wilcoxon_Decision=wilcoxon.Decision,
                         Normality_Interpretation=normality_note,Practical_Interpretation=practical,Deployment_Recommendation=recommendation,
                         Statistical_Interpretation='Keputusan bersifat nominal, bukan bukti final; gagal menolak H0 tidak membuktikan kesamaan.',
                         Limitation='Fold berulang menggunakan dataset tumpang tindih; independensi tidak terjamin. Satu eksperimen tidak membuktikan generalisasi atau validitas klinis.'))
    return pd.DataFrame(rows)
