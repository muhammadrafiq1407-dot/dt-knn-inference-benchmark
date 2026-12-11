"""Visualisasi hasil statistik; tidak mengubah data atau metode analisis."""
from pathlib import Path
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

DT, KNN, ACCENT = '#147D9B', '#D17A22', '#4F6DAD'
METRICS = [('Inference', 'Inferensi', 'ms', 'ms'), ('Accuracy', 'Akurasi', '%', 'pp')]


def canvas(title, dataset, note, panels=1):
    fig, axes = plt.subplots(1, panels, figsize=(10.8 if panels==2 else 8.6, 5.4), squeeze=False)
    fig.patch.set_facecolor('#F4F7FA')
    fig.suptitle(title, fontsize=17, fontweight='bold', color='#18324B', y=.97)
    fig.text(.5,.91,dataset,ha='center',fontsize=10,color='#40556B')
    fig.text(.5,.025,note,ha='center',fontsize=9,color='#40556B',wrap=True)
    for ax in axes.flat:
        ax.set_facecolor('white')
        ax.grid(axis='y',alpha=.22)
        ax.set_axisbelow(True)
        for side in ['top','right']:
            ax.spines[side].set_visible(False)
    fig.subplots_adjust(top=.82,bottom=.18,left=.12,right=.96,wspace=.35)
    return fig, list(axes.flat)


def fmt(value):
    return f'{value:.4f}' if abs(value)<10 else f'{value:.2f}'


def labels(ax, bars):
    ax.bar_label(bars, labels=[fmt(b.get_height()) for b in bars],padding=4,fontsize=9)
    ax.margins(y=.18)


def qq(ax, x, y):
    ax.scatter(x,y,color=DT,s=24,alpha=.85,label='Observasi')
    if len(x)>1:
        slope, intercept=np.polyfit(x,y,1)
        ax.plot(x,slope*x+intercept,color=KNN,ls='--',label='Garis referensi')
    ax.set_xlabel('Kuantil normal teoretis'); ax.set_ylabel('Kuantil observasi'); ax.legend(fontsize=8)


def render(tables, dataset, output, selection, show=False):
    output=Path(output)/'grafik'; output.mkdir(parents=True,exist_ok=True)
    ids=range(1,11) if selection==0 else [selection]
    paths=[]
    for index in ids:
        fig=build_chart(index,tables,dataset)
        path=output/f'{ROLE}_grafik_{index:02d}.png'
        fig.savefig(path,dpi=300,facecolor=fig.get_facecolor())
        paths.append(path)
        if not show:
            plt.close(fig)
        print(f'  [OK] {path.name} | {CHARTS[index-1]}')
    if show:
        backend=matplotlib.get_backend().lower()
        if backend in ('agg','pdf','svg','ps','cairo','template','pgf') or 'inline' in backend:
            print('  Jendela grafik tidak tersedia pada backend ini; buka PNG di folder grafik.')
        else:
            print('  Tutup jendela grafik untuk kembali ke menu.')
            plt.show(block=True)
        plt.close('all')
    print(f'  Lokasi: {output.resolve()}')
    return paths


def menu(analyze, dataset, source, output, dashboard):
    """analyze() mengembalikan (tabel, lokasi output, label sumber aktual)."""
    result=None
    def get_result(refresh=False):
        nonlocal result
        if refresh or result is None:
            result=analyze()
        return result
    def choose():
        dashboard.section('PILIH GRAFIK')
        for j,name in enumerate(CHARTS,1):
            print(f'  [{j:02d}] {name}')
        print('  [0] Kembali')
        value=input('  Pilihan grafik: ').strip()
        if value=='0': return
        if not value.isdecimal() or not 1<=int(value)<=10:
            print('  [!] Pilihan harus 0 sampai 10.'); return
        tables,folder,caption=get_result()
        render(tables,caption,folder,int(value),show=True)
    while True:
        dashboard.title(f'ANGGOTA {ROLE}',dataset,'Analisis Statistik | Menu Interaktif')
        for line in ['[1] Informasi sumber data','[2] Jalankan / tampilkan analisis statistik','[3] Pilih dan tampilkan satu grafik','[4] Ekspor semua 10 grafik ke PNG','[5] Jalankan analisis + ekspor semua grafik','[0] Keluar']:
            print('  '+line)
        try:
            value=input('  Masukkan pilihan [0-5]: ').strip()
            if value=='0': print('  Terima kasih.'); return
            if value=='1':
                print(f'  Input: {source}\n  Output: {output or "otomatis berdasarkan validasi sumber"}')
                print('  Seluruh data valid dipertahankan; tidak ada input angka penelitian manual.')
            elif value=='2': get_result(True)
            elif value=='3': choose()
            elif value in ('4','5'):
                tables,folder,caption=get_result(value=='5'); render(tables,caption,folder,0)
            else: print('  [!] Pilihan tidak valid. Masukkan angka 0-5.')
        except (EOFError,KeyboardInterrupt):
            print('\n  Program ditutup.'); return
        except (ValueError,OSError,ArithmeticError,RuntimeError,ImportError) as exc:
            print(f'  [ERROR] {exc}')

ROLE=3
CHARTS=['Histogram selisih inferensi','Histogram selisih akurasi','Q-Q plot selisih inferensi','Q-Q plot selisih akurasi','Interval kepercayaan selisih inferensi','Interval kepercayaan selisih akurasi','Daerah kritis t-test inferensi','Daerah kritis t-test akurasi','Effect size Cohen dz','Perbandingan p-value dan sensitivitas']


def build_chart(index,tables,dataset):
    data=tables['3_paired_input.csv']; tests=tables['3_paired_t_test.csv'].set_index('Metric'); ass=tables['3_assumption_tests.csv'].set_index('Metric')
    metric,label,_,unit=METRICS[(index-1)%2]
    key='Inference_Diff_KNN_minus_DT_ms' if metric=='Inference' else 'Accuracy_Diff_KNN_minus_DT_pp'
    values=data[key].to_numpy(); r=tests.loc[metric]
    note=f'n = {len(data)} pasangan | KNN - DT | Inferensi nominal: fold tidak independen otomatis'
    fig,axes=canvas(CHARTS[index-1],dataset,note); ax=axes[0]
    if index<=2:
        ax.hist(values,bins='sturges',color=DT,edgecolor='white'); ax.axvline(r.Mean_Difference,color=KNN,ls='--',label=f'Mean = {fmt(r.Mean_Difference)}')
        ax.axvline(0,color='#65758B',ls=':',label='Nol'); ax.set_xlabel(f'Selisih {label.lower()} ({unit})');ax.set_ylabel('Frekuensi');ax.legend()
    elif index<=4:
        q=tables['3_qqplot_data.csv']; q=q[q.Metric==metric]; qq(ax,q.Theoretical_Normal_Quantile.to_numpy(),q.Observed_Difference.to_numpy())
        ax.set_ylabel(f'Selisih observasi ({unit})'); ax.set_title(f'Shapiro-Wilk p = {ass.loc[metric,"Shapiro_p"]:.4g}',fontsize=11)
    elif index<=6:
        ax.axvline(0,color='#65758B',ls='--',label='H0: selisih = 0')
        if np.isfinite([r.Mean_Difference,r.CI_Lower,r.CI_Upper]).all():
            ax.errorbar(r.Mean_Difference,0,xerr=[[max(0,r.Mean_Difference-r.CI_Lower)],[max(0,r.CI_Upper-r.Mean_Difference)]],fmt='o',color=DT,capsize=8,ms=9)
            ax.set_title(f'Mean {fmt(r.Mean_Difference)} | CI [{fmt(r.CI_Lower)}, {fmt(r.CI_Upper)}]',fontsize=11)
        else: ax.text(.5,.5,'CI tidak terdefinisi',transform=ax.transAxes,ha='center')
        ax.set_yticks([]);ax.set_xlabel(f'Selisih ({unit}) | CI {100*r.Confidence_Level:g}% nominal');ax.legend();ax.margins(x=.2)
    elif index<=8:
        from scipy.stats import t
        crit=float(r.t_Critical_Upper); x=np.linspace(-max(4,crit+1),max(4,crit+1),500); y=t.pdf(x,r.DF)
        ax.plot(x,y,color=DT,lw=2,label=f'Distribusi t, df={int(r.DF)}'); ax.fill_between(x,0,y,where=(abs(x)>=crit),color=KNN,alpha=.55,label=f'Daerah tolak H0 (α={r.Alpha:g})')
        ax.axvline(-crit,color=KNN,ls='--');ax.axvline(crit,color=KNN,ls='--')
        observed=float(r.t_Statistic)
        if np.isfinite(observed) and x[0]<=observed<=x[-1]: ax.axvline(observed,color='#A23F61',lw=2,label=f't hitung = {observed:.3f}')
        else: ax.text(.5,.87,f't hitung = {observed:.3g} (di luar rentang)' if not np.isnan(observed) else 't hitung tidak terdefinisi',transform=ax.transAxes,ha='center',color='#A23F61')
        ax.set_title(f't kritis ±{crit:.3f} | p = {r.p_Value:.3g}',fontsize=11); ax.set_xlabel('Nilai t'); ax.set_ylabel('Densitas'); ax.legend(fontsize=8,loc='upper right')
    elif index==9:
        es=tables['3_effect_size_ci.csv'].set_index('Metric'); v=es.loc[['Inference','Accuracy'],'Cohens_dz'].to_numpy(float)
        ax.axhline(0,color='#65758B',lw=1);bars=ax.bar(['Inferensi','Akurasi'],v,color=[DT,KNN],width=.5); labels(ax,bars);ax.set_ylabel('Cohen dz (tanpa satuan)')
        ax.set_title('Tanda mengikuti KNN - DT; besaran bersifat heuristik',fontsize=11)
    else:
        sens=tables['3_sensitivity_tests.csv']; x=np.arange(2)
        methods=[('Paired t',tests.loc[['Inference','Accuracy'],'p_Value'].to_numpy()),('Holm',tests.loc[['Inference','Accuracy'],'Holm_p'].to_numpy())]
        for method in sens.Method.unique():
            s=sens[sens.Method==method].set_index('Metric');methods.append(('Wilcoxon' if method.startswith('Wilcoxon') else 'Corrected t',s.reindex(['Inference','Accuracy']).p_Value.to_numpy()))
        # Skala -log10(p) membandingkan nilai sangat kecil tanpa menyamakan p=0 dengan nol eksak.
        positive=[float(p) for _,vs in methods for p in vs if np.isfinite(p) and p>0]; floor=min(positive+[1e-300]); floor=max(floor,np.nextafter(0.,1.))
        for j,(name,vs) in enumerate(methods):
            transformed=[-np.log10(max(float(p),floor)) if np.isfinite(p) and p>=0 else np.nan for p in vs]
            ax.bar(x+(j-(len(methods)-1)/2)*.19,transformed,.18,color=[DT,KNN,ACCENT,'#8196A3'][j%4],label=name)
        ax.axhline(-np.log10(float(r.Alpha)),ls='--',color='#A23F61',label=f'α={r.Alpha:g}')
        ax.set_xticks(x,['Inferensi','Akurasi']);ax.set_ylabel('-log10(p)');ax.legend(fontsize=8);ax.set_title('Semakin tinggi = p semakin kecil; p=0 diplot pada batas numerik',fontsize=10)
    return fig
