import pandas as pd


df =pd.read_csv('Topik09_ML.csv', sep=';', decimal='.', encoding='utf-8-sig')

fold_num = df['Fold'].astype(int)

out = pd.DataFrame({
    'Run_ID': fold_num,
    'Repeat' : ((fold_num - 1) // 10)+1,
    'Fold': ((fold_num - 1) % 10) + 1,      # berulang 1..10 tiap Repeat
    'DT_Inference_ms': df['DecisionTree_Inferensi_ms'],
    'KNN_Inference_ms': df['KNN_Inferensi_ms'],
    'DT_Accuracy_pct': df['DecisionTree_Akurasi_Persen'],
    'KNN_Accuracy_pct': df['KNN_Akurasi_Persen'],
})

out.to_csv('breast_cancer_benchmark.csv', index=False, encoding='utf-8')
print('Berhasil dikonversi:', len(out), 'baris')
