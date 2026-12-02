"""Halaman Predictive Analytics AIRWISE V3 — KPI lengkap dan evaluasi model."""

import pandas as pd
import plotly.express as px
import streamlit as st
from views.common import (
    COLORS, MODEL_COLORS, hero, section, chart, insight, footer, load_csv, metric_card,
)

hero(
    '02 / PREDICTIVE INTELLIGENCE',
    'How reliable are our PM2.5 predictions?',
    'Explore model accuracy, regional differences, and prediction errors during high-pollution hours.',
)

base = load_csv('airwise_dashboard_monitoring.csv').copy()
base['timestamp_sg'] = pd.to_datetime(base['timestamp_sg'],errors='coerce')
for col in ['actual_pm25','pred_persistence','pred_random_forest','pred_ensemble']:
    base[col] = pd.to_numeric(base[col],errors='coerce')

models = {
    'Weighted Ensemble':'pred_ensemble',
    'Random Forest':'pred_random_forest',
    'Persistence':'pred_persistence',
}
st.sidebar.subheader('Forecast filters')
region_options=['All regions']+sorted(base['region'].dropna().unique().tolist())
region=st.sidebar.selectbox('Region',region_options,format_func=lambda v: v.title() if v!='All regions' else v)
model=st.sidebar.selectbox('Prediction model',list(models))

filtered=base if region=='All regions' else base[base['region']==region].copy()
selected_col=models[model]
filtered=filtered.dropna(subset=['timestamp_sg','actual_pm25',selected_col]).copy()
if filtered.empty:
    st.warning('No evaluation observations match the selected filters.');st.stop()

errors=filtered[selected_col]-filtered['actual_pm25']
mae=errors.abs().mean()
rmse=errors.pow(2).mean()**.5
bias=errors.mean()

section('Model performance at a glance','Accuracy indicators')
a,b,c,d=st.columns(4,gap='medium')
with a: metric_card('Selected model',model,'Prediction method being evaluated',long=True)
with b: metric_card('MAE',f'{mae:.2f} µg/m³','Average absolute prediction error')
with c: metric_card('RMSE',f'{rmse:.2f} µg/m³','Penalizes larger errors more strongly')
with d: metric_card('Prediction bias',f'{bias:+.2f} µg/m³','Positive = model overpredicts')

# Perbandingan dilakukan pada baris observasi yang sama untuk semua model.
complete=filtered.dropna(subset=list(models.values())).copy()
scores=pd.DataFrame([
    {'Model':label,'MAE':(complete[col]-complete['actual_pm25']).abs().mean(),
     'RMSE':((complete[col]-complete['actual_pm25']).pow(2).mean())**.5}
    for label,col in models.items()
]).sort_values('MAE')

best=scores.iloc[0]
if len(complete)>0:
    insight('What the results mean',
        f'On the selected evaluation data, {best["Model"]} achieves the lowest MAE '
        f'({best["MAE"]:.2f} µg/m³). MAE is the average magnitude of prediction errors; '
        'RMSE gives larger mistakes extra weight. Model quality should not be judged by MAE alone.')

section('Actual versus predicted PM2.5','Prediction tracking')
with st.container(border=True):
    daily=filtered.assign(day=filtered['timestamp_sg'].dt.floor('D')).groupby(
        'day',as_index=False)[['actual_pm25',selected_col]].mean()
    long=daily.rename(columns={'actual_pm25':'Actual PM2.5',selected_col:'Predicted PM2.5'}).melt(
        id_vars='day',var_name='Series',value_name='PM2.5')
    fig=px.line(long,x='day',y='PM2.5',color='Series',
        color_discrete_map={'Actual PM2.5':'#4B75D7','Predicted PM2.5':'#1AA99A'},
        labels={'day':'Date','PM2.5':'PM2.5 (µg/m³)'})
    fig.update_traces(line=dict(width=2.7))
    fig.update_layout(hovermode='x unified',legend=dict(orientation='h',y=1.12,x=0))
    chart(fig,390)
    st.caption('Each point is a daily average of region-hour observations; this chart does not show hourly extremes.')

left,right=st.columns(2,gap='medium')
with left:
    section('Which model is most accurate?','MAE benchmark')
    with st.container(border=True):
        fig=px.bar(scores,x='MAE',y='Model',orientation='h',color='Model',
            color_discrete_map=MODEL_COLORS,text='MAE',labels={'MAE':'MAE (µg/m³)','Model':'Model'})
        fig.update_traces(texttemplate='%{text:.2f}',textposition='outside',cliponaxis=False)
        fig.update_yaxes(categoryorder='total descending')
        fig.update_layout(xaxis_range=[0,scores['MAE'].max()*1.25])
        chart(fig,340,False,True)
with right:
    section('Where are errors largest?','Regional diagnostics')
    with st.container(border=True):
        region_errors=filtered.assign(absolute_error=errors.abs()).groupby('region',as_index=False)['absolute_error'].mean()
        fig=px.bar(region_errors,x='region',y='absolute_error',color='region',color_discrete_map=COLORS,
                   text='absolute_error',labels={'region':'Region','absolute_error':'MAE (µg/m³)'})
        fig.update_traces(texttemplate='%{text:.2f}',textposition='outside',cliponaxis=False)
        fig.update_layout(yaxis_range=[0,max(1.0,region_errors['absolute_error'].max()*1.2)])
        chart(fig,340,False)

# Mengkaji jam-jam dengan nilai PM2.5 >= 27 sebagai analisis eksploratif.
# Batas ini BUKAN klaim ambang regulasi kesehatan atau AQI.
section('Performance during elevated PM2.5','Model robustness')
threshold=27
high=complete[complete['actual_pm25']>=threshold].copy()
with st.container(border=True):
    x,y=st.columns([1,2],gap='large')
    with x:
        metric_card('Elevated-PM2.5 observations',f'{len(high):,}',
                    f'Observed values ≥ {threshold} µg/m³ (exploratory threshold)')
        if not high.empty:
            elevated_mae=(high[selected_col]-high['actual_pm25']).abs().mean()
            st.caption(f'{model} elevated-hour MAE: {elevated_mae:.2f} µg/m³')
    with y:
        if high.empty:
            st.info('No observations at or above this threshold for the selected filters.')
        else:
            high_scores=pd.DataFrame([
                {'Model':label,'MAE':(high[col]-high['actual_pm25']).abs().mean()}
                for label,col in models.items()
            ]).sort_values('MAE')
            fig=px.bar(high_scores,y='Model',x='MAE',orientation='h',color='Model',
                       color_discrete_map=MODEL_COLORS,text='MAE',labels={'MAE':'Elevated-hour MAE (µg/m³)'})
            fig.update_traces(texttemplate='%{text:.2f}',textposition='outside',cliponaxis=False)
            fig.update_yaxes(categoryorder='total descending')
            fig.update_layout(xaxis_range=[0,high_scores['MAE'].max()*1.24])
            chart(fig,280,False,True)
    st.caption('The ≥27 µg/m³ cutoff is used for exploratory stress testing; it is not a regulatory PM2.5 standard.')

with st.expander('Evaluation coverage, metric definitions and export'):
    st.write(f'Records evaluated: {len(filtered):,} region-hour observations across {filtered["timestamp_sg"].nunique():,} eligible hours.')
    st.markdown('**MAE** — average absolute difference between predicted and measured PM2.5.  \n'
                '**RMSE** — square root of average squared errors.  \n'
                '**Bias** — average (predicted − actual).')
    st.download_button('Download filtered evaluation data',filtered.to_csv(index=False).encode('utf-8'),
                       file_name='airwise_prediction_evaluation.csv',mime='text/csv')
footer('Historical model evaluation, not a real-time forecast. Actual measurements were only available after observation. Missing/invalid values are excluded.')
