"""Halaman Descriptive Analytics AIRWISE V3 — data historis 2023–2024."""

import pandas as pd
import plotly.express as px
import streamlit as st
from views.common import COLORS, hero, section, chart, insight, footer, load_csv, metric_card

hero(
    '01 / DESCRIPTIVE INTELLIGENCE',
    "Explore Singapore's air quality",
    'Historical PM2.5 trends across five regions, with transparent data coverage and interactive time filters.',
)

df = load_csv('airwise_dashboard_historical.csv').copy()
df['timestamp_sg'] = pd.to_datetime(df['timestamp_sg'], errors='coerce')
df['pm25_one_hourly'] = pd.to_numeric(df['pm25_one_hourly'], errors='coerce')
for col in ['year','day_of_week','hour']:
    df[col] = pd.to_numeric(df[col],errors='coerce')
df['is_observed'] = df['is_observed'].astype(str).str.lower().eq('true')

st.sidebar.subheader('Historical filters')
year_options = sorted(df['year'].dropna().astype(int).unique().tolist())
region_options = sorted(df['region'].dropna().unique().tolist())
years = st.sidebar.multiselect('Year',year_options,default=year_options)
regions = st.sidebar.multiselect('Region',region_options,default=region_options,format_func=str.title)
if not years or not regions:
    st.warning('Select at least one year and one region.');st.stop()

selected = df[df['year'].isin(years) & df['region'].isin(regions)].copy()
observed = selected.dropna(subset=['timestamp_sg','pm25_one_hourly']).copy()
if observed.empty:
    st.warning('No observed PM2.5 values for this filter.');st.stop()

average = observed['pm25_one_hourly'].mean()
peak = observed['pm25_one_hourly'].max()
completeness = selected['is_observed'].mean() * 100
region_avg = observed.groupby('region')['pm25_one_hourly'].mean().sort_values(ascending=False)

section('Air quality at a glance', 'Key indicators')
cols = st.columns(4,gap='medium')
with cols[0]: metric_card('Average hourly PM2.5',f'{average:.2f} µg/m³','Mean of observed hourly readings')
with cols[1]: metric_card('Highest hourly PM2.5',f'{peak:.0f} µg/m³','Maximum observed reading')
with cols[2]: metric_card('Data completeness',f'{completeness:.1f}%','Observed / expected region-hours')
with cols[3]: metric_card('Highest-average region',region_avg.index[0].title(),'Based on current year and region filters')

section('Historical PM2.5 trend','Daily patterns')
with st.container(border=True):
    daily = observed.assign(day=observed['timestamp_sg'].dt.floor('D')).groupby(
        ['day','region'],as_index=False)['pm25_one_hourly'].mean()
    fig = px.line(
        daily,x='day',y='pm25_one_hourly',color='region',color_discrete_map=COLORS,
        labels={'day':'Date','pm25_one_hourly':'PM2.5 (µg/m³)','region':'Region'},
    )
    fig.update_traces(line=dict(width=2.4))
    fig.update_layout(hovermode='x unified',legend=dict(orientation='h',y=1.15,x=0))
    chart(fig,400)

left,right = st.columns(2,gap='medium')
with left:
    section('Regional comparison','Spatial patterns')
    with st.container(border=True):
        r = region_avg.rename('avg_pm25').reset_index()
        fig=px.bar(r,x='region',y='avg_pm25',color='region',color_discrete_map=COLORS,
                   text='avg_pm25',labels={'region':'Region','avg_pm25':'Average PM2.5 (µg/m³)'})
        fig.update_traces(texttemplate='%{text:.1f}',textposition='outside',cliponaxis=False)
        fig.update_layout(yaxis_range=[0,float(r['avg_pm25'].max())*1.18])
        chart(fig,340,False)
with right:
    section('Monthly PM2.5 variation','Seasonal patterns')
    with st.container(border=True):
        monthly=observed.assign(
            month=observed['timestamp_sg'].dt.to_period('M').dt.to_timestamp()
        ).groupby(['month','region'],as_index=False)['pm25_one_hourly'].mean()
        fig=px.line(monthly,x='month',y='pm25_one_hourly',color='region',color_discrete_map=COLORS,
                    markers=True,labels={'month':'Month','pm25_one_hourly':'PM2.5 (µg/m³)'})
        fig.update_traces(line=dict(width=2.3))
        fig.update_layout(legend=dict(orientation='h',y=1.2,x=0))
        chart(fig,340)

section('When pollution tends to peak','Hour-by-weekday view')
with st.container(border=True):
    pivot=observed.pivot_table(index='day_of_week',columns='hour',values='pm25_one_hourly',aggfunc='mean')
    pivot=pivot.reindex(index=range(7),columns=range(24))
    fig=px.imshow(
        pivot,x=list(range(24)),y=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],aspect='auto',
        color_continuous_scale=['#DCF3EE','#8BCFCB','#519AB7','#334D9D'],
        labels={'x':'Hour (Singapore time)','y':'Day','color':'PM2.5 (µg/m³)'},
    )
    chart(fig,345)

insight('Key historical finding',
        f'{region_avg.index[0].title()} has the highest mean PM2.5 among the selected regions '
        f'({region_avg.iloc[0]:.2f} µg/m³). Data completeness is {completeness:.1f}%. '
        'Missing readings are excluded from averages, not replaced by zero.')

with st.expander('Data quality and export'):
    st.write(f'Expected region-hours: {len(selected):,} | Observed: {len(observed):,} | Missing: {len(selected)-len(observed):,}')
    st.download_button('Download filtered historical data',selected.to_csv(index=False).encode('utf-8'),
                       file_name='airwise_historical_filtered.csv',mime='text/csv')
footer('Source: AIRWISE processed Singapore PM2.5 2023–2024. Time zone: Asia/Singapore. Background map is decorative and stylized.')
