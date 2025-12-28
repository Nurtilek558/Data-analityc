import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Аналитика вузов 2024", layout="wide")
st.title("📊 Аналитика и прогноз вузов 2024")

data = pd.read_csv("data/forecast_2024.csv", encoding='utf-8-sig')
data['Region'] = data['Region'].fillna("Не указан")
data['VUZ_short'] = data['VUZ'].str.slice(0,30)

cols_to_plot = {
    'Публикации': 'Число публикаций организации, индексируемых в информационно-аналитической системе научного цитирования РИНЦ, в расчете на 100 НПР[н]',
    'Гранты': 'Количество полученных грантов за отчетный год в расчете на 100 НПР[н]',
    'Средний балл ЕГЭ (бюджет)': 'Средний балл ЕГЭ студентов, принятых по результатам ЕГЭ на обучение по очной форме по программам бакалавриата и специалитета за счет средств соответствующих бюджетов бюджетной системы РФ'
}

choice = st.selectbox("Выберите показатель", list(cols_to_plot.keys()))
y_col = cols_to_plot[choice]

regions = list(data['Region'].unique())
regions.insert(0, "Все регионы")
selected_region = st.selectbox("Выберите регион", regions)

if selected_region != "Все регионы":
    filtered_data = data[data['Region'] == selected_region].copy()
else:
    filtered_data = data.copy()

st.subheader(f"Топ-10 вузов по {choice}")
top10 = filtered_data.sort_values(y_col, ascending=False).head(10)
st.dataframe(top10[['VUZ', 'Region', y_col]])

fig = px.bar(top10, x='VUZ_short', y=y_col, color=y_col, text=y_col, height=500)
fig.update_layout(xaxis_tickangle=-45, title_text=f"Топ-10 вузов по {choice} (2024)")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Scatter plot: Публикации vs Гранты")
pub_col = 'Число публикаций организации, индексируемых в информационно-аналитической системе научного цитирования РИНЦ, в расчете на 100 НПР[н]'
grant_col = 'Количество полученных грантов за отчетный год в расчете на 100 НПР[н]'
eges_col = 'Средний балл ЕГЭ студентов, принятых по результатам ЕГЭ на обучение по очной форме по программам бакалавриата и специалитета за счет средств соответствующих бюджетов бюджетной системы РФ'

filtered_data[pub_col] = filtered_data[pub_col].fillna(0)
filtered_data[grant_col] = filtered_data[grant_col].fillna(0)
filtered_data[eges_col] = filtered_data[eges_col].fillna(filtered_data[eges_col].mean())

scatter = px.scatter(
    filtered_data,
    x=pub_col,
    y=grant_col,
    size=eges_col,
    hover_name='VUZ',
    color='Region',
    height=600
)
st.plotly_chart(scatter, use_container_width=True)

st.subheader("Средний показатель по регионам")
region_avg = filtered_data.groupby('Region')[y_col].mean().reset_index()
fig2 = px.bar(region_avg, x='Region', y=y_col, color=y_col, text=y_col, height=500)
fig2.update_layout(title_text=f"Средний {choice} по регионам")
st.plotly_chart(fig2, use_container_width=True)
