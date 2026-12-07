"""Tandai outlier dengan pagar Tukey 1,5 IQR. Tidak ada penghapusan data."""
import pandas as pd


def detect_outliers(df, summary):
    rows=[]
    for s in summary.to_dict('records'):
        metric=s['Metric']
        for row in df[['Run_ID','Repeat','Fold',metric]].itertuples(index=False,name=None):
            run,repeat,fold,value=row
            status='LOW' if value<s['Lower_Fence'] else 'HIGH' if value>s['Upper_Fence'] else 'NORMAL'
            rows.append({'Run_ID':run,'Repeat':repeat,'Fold':fold,'Metric':metric,
                         'Value':value,'Q1':s['Q1'],'Q3':s['Q3'],'IQR':s['IQR'],
                         'Lower_Fence':s['Lower_Fence'],'Upper_Fence':s['Upper_Fence'],
                         'Status':status,'Action':'RETAIN'})
    detail=pd.DataFrame(rows)
    flagged=detail.loc[detail.Status.ne('NORMAL')].copy()
    return detail, flagged
