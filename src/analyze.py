import pandas as pd
import numpy as np
import os

data_folder = "data"
files = {
    2015: "result2015.xlsx",
    2020: "result2020.xlsx",
    2021: "result2021.xlsx",
    2022: "result2022.xlsx"
}
dataframes = []
for year, fname in files.items():
    path = os.path.join(data_folder, fname)
    df = pd.read_excel(path)
    df['year'] = year
    dataframes.append(df)
    print(f"✅ Загружен {fname}: {df.shape}")
merged = pd.concat(dataframes, ignore_index=True)
print("\n📊 Итоговый размер:", merged.shape)
merged = merged.dropna(axis=1, how='all')
id_col = None
for c in merged.columns:
    if 'ID' in c or 'id' in c.lower():
        id_col = c
        break
if not id_col:
    raise ValueError("Не найден столбец с ID вуза!")
num_cols = merged.select_dtypes(include=['int64','float64']).columns.tolist()
if 'year' in num_cols:
    num_cols.remove('year')
forecast_rows = []
for vid, group in merged.groupby(id_col):
    g = group.groupby('year')[num_cols].mean().reset_index()
    g = g.sort_values('year')
    future = {'year': 2024, id_col: vid}
    for col in num_cols:
        vals = g[['year', col]].dropna()
        if len(vals) >= 2:
            x = vals['year']
            y = vals[col]
            k = np.polyfit(x, y, 1)[0]
            b = np.polyfit(x, y, 1)[1] 
            pred = k * 2024 + b
            future[col] = max(pred, 0) 
        else:
            future[col] = np.nan
    forecast_rows.append(future)

forecast_df = pd.DataFrame(forecast_rows)
meta_cols = ['VUZ', 'Region', 'Type', 'Site']
meta = merged.groupby(id_col)[meta_cols].first().reset_index()
forecast_final = forecast_df.merge(meta, on=id_col, how='left')
output_path = os.path.join(data_folder, "forecast_2024.csv")
forecast_final.to_csv(output_path, index=False, encoding='utf-8-sig')
print(f"\nПрогноз на 2024 год сохранён в: {output_path}")
print("Размер прогноза:", forecast_final.shape)
print("\nПример:")
print(forecast_final.head())
