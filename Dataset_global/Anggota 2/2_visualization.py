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

ROLE=2
CHARTS=['Mean dan SD inferensi','Mean dan SD akurasi','Histogram inferensi','Histogram akurasi','Boxplot inferensi','Boxplot akurasi','Mean inferensi per repeat','Mean akurasi per repeat','Perbandingan jumlah pasangan unggul','Q-Q plot inferensi dan akurasi (DT/KNN)']


def build_chart(index,tables,dataset):
    data=tables['2_paired_differences.csv']; stats=tables['2_descriptive_statistics.csv'].set_index('Metric')
    metric, label, unit, _=METRICS[(index-1)%2]
    suffix='Inference_ms' if metric=='Inference' else 'Accuracy_pct'
    keys=['DT_'+suffix,'KNN_'+suffix]
    vals=[data[k].to_numpy() for k in keys]
    names=['Decision Tree','KNN']; colors=[DT,KNN]
    note=f'n = {len(data)} pasangan | Data valid dipertahankan'
    if index==10:
        fig,axes=canvas(CHARTS[index-1],dataset,note,2)
        table=tables['2_qqplot_data.csv']
        for ax, suffix, label,unit in zip(axes,['Inference_ms','Accuracy_pct'],['Inferensi','Akurasi'],['ms','%']):
            for name,color,key in zip(names,colors,['DT_'+suffix,'KNN_'+suffix]):
                d=table[table.Metric==key]; x=d.Theoretical_Quantile.to_numpy(); y=d.Observed_Quantile.to_numpy()
                ax.scatter(x,y,color=color,s=18,label=name)
                if len(x)>1:
                    slope,intercept=np.polyfit(x,y,1); ax.plot(x,slope*x+intercept,ls='--',color=color,alpha=.7)
            ax.set_title(label); ax.set_xlabel('Kuantil normal teoretis'); ax.set_ylabel(f'Kuantil observasi ({unit})'); ax.legend(fontsize=8)
        return fig
    if index==9:
        fig,axes=canvas(CHARTS[index-1],dataset,note+' | Inferensi: lebih rendah; akurasi: lebih tinggi')
        ax=axes[0]; table=tables['2_performance_comparison.csv'].set_index('Metric'); x=np.arange(2)
        for j,(key,name,color) in enumerate(zip(['DT_Better_Pairs','KNN_Better_Pairs','Ties'],['DT unggul','KNN unggul','Seri'],[DT,KNN,'#8395A7'])):
            bars=ax.bar(x+(j-1)*.24,table.loc[['Inference_ms','Accuracy_pct'],key],.23,label=name,color=color); ax.bar_label(bars,padding=3)
        ax.set_xticks(x,['Inferensi','Akurasi']); ax.set_ylabel('Jumlah pasangan'); ax.legend(); ax.margins(y=.2)
        return fig
    if index<=2: note+=' | Error bar = SD sampel, bukan CI'
    if index in (5,6): note+=' | Whisker 1,5 IQR; titik ekstrem tidak dibuang'
    fig,axes=canvas(CHARTS[index-1],dataset,note); ax=axes[0]
    if index<=2:
        mean=stats.loc[keys,'Mean']; sd=stats.loc[keys,'Sample_SD']; bars=ax.bar(names,mean,yerr=sd,capsize=6,color=colors,width=.5)
        for j,(m,s) in enumerate(zip(mean,sd)): ax.annotate(fmt(m),(j,m+s),xytext=(0,6),textcoords='offset points',ha='center',fontsize=10)
        ax.margins(y=.22); ax.set_ylabel(f'{label} ({unit})')
    elif index<=4:
        tab=tables['2_histogram_distribution.csv']
        for key,name,color in zip(keys,names,colors):
            d=tab[tab.Metric==key]; ax.bar(d.Lower,d.Frequency,width=d.Upper-d.Lower,align='edge',alpha=.48,color=color,edgecolor=color,label=name)
        ax.set_xlabel(f'{label} ({unit})'); ax.set_ylabel('Frekuensi'); ax.legend()
    elif index<=6:
        bp=ax.boxplot(vals,patch_artist=True,whis=1.5)
        for patch,color in zip(bp['boxes'],colors): patch.set_facecolor(color);patch.set_alpha(.65)
        ax.set_xticks([1,2],names); ax.set_ylabel(f'{label} ({unit})')
    else:
        tab=tables['2_statistics_by_repeat.csv']
        for key,name,color in zip(keys,names,colors):
            d=tab[tab.Metric==key].sort_values('Repeat'); ax.errorbar(d.Repeat,d.Mean,yerr=d.Sample_SD,marker='o',capsize=5,color=color,label=name)
        ax.set_xticks(sorted(tab.Repeat.unique())); ax.set_xlabel('Repeat'); ax.set_ylabel(f'Mean ± SD ({unit})'); ax.legend()
    return fig
