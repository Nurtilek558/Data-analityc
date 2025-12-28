import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

data_folder = "data"
file_name = "forecast_2024.csv"
output_folder = "plots"
os.makedirs(output_folder, exist_ok=True)
data = pd.read_csv(os.path.join(data_folder, file_name), encoding='utf-8-sig')
rename_dict = {
    'Число публикаций организации, индексируемых в информационно-аналитической системе научного цитирования РИНЦ, в расчете на 100 НПР[н]': 'Публикации',
    'Средний балл ЕГЭ студентов, принятых по результатам ЕГЭ на обучение по очной форме по программам бакалавриата и специалитета за счет средств соответствующих бюджетов бюджетной системы РФ': 'Средний_балл_ЕГЭ_бюджет',
    'Средний балл ЕГЭ студентов, принятых по результатам ЕГЭ на обучение по очной форме по программам бакалавриата и специалитета с оплатой стоимости затрат на обучение физическими и юридическими лицами': 'Средний_балл_ЕГЭ_платно',
    'Количество полученных грантов за отчетный год в расчете на 100 НПР[н]': 'Гранты'
}
rename_dict = {k:v for k,v in rename_dict.items() if k in data.columns}
data.rename(columns=rename_dict, inplace=True)
num_cols = list(rename_dict.values())
data['VUZ_short'] = data['VUZ'].str.slice(0, 30)
sns.set_style("whitegrid")
palette = sns.color_palette("Set2")
for col in num_cols:
    top10 = data.sort_values(col, ascending=False).head(10).copy()
    plt.figure(figsize=(14,7))
    barplot = sns.barplot(data=top10, x='VUZ_short', y=col, palette=palette)
    for p in barplot.patches:
        height = p.get_height()
        barplot.annotate(f'{height:.1f}', 
                         (p.get_x() + p.get_width() / 2., height),
                         ha='center', va='bottom', fontsize=10)
    
    plt.xticks(rotation=45, ha='right')
    plt.ylabel(col)
    plt.title(f"Топ 10 вузов по {col} (2024)", fontsize=16)
    plt.tight_layout()
    
    plt.savefig(os.path.join(output_folder, f"{col}.png"))
    plt.close()
    print(f"✅ Сохранён график: {col}.png")

print("\nВсе графики построены и сохранены в папке 'plots'.")
