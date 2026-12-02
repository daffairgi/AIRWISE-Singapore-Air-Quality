"""Halaman Prescriptive Analytics AIRWISE V3 — menjelaskan keputusan, bukan hanya grafik."""

import pandas as pd
import plotly.express as px
import streamlit as st
from views.common import (
    COLORS, MODEL_COLORS, hero, section, chart, insight,
    footer, load_csv, metric_card, short_note,
)

hero(
    '03 / DECISION INTELLIGENCE',
    'Turn predictions into monitoring priorities',
    'Compare resource scenarios, identify priority regions, and inspect historical Top-2 assignments.',
)

scenarios=load_csv('airwise_dashboard_scenario.csv').copy()
regional=load_csv('airwise_dashboard_region_summary.csv').copy()
schedule=load_csv('airwise_monitoring_schedule_top2.csv').copy()

# Data uji 2024; setiap angka berasal dari CSV ekspor hasil Colab.
scenarios['Capacity']=pd.to_numeric(scenarios['Capacity'],errors='coerce')
for col in ['Capture Rate (%)','Gap from Ideal','Average Selected PM2.5','Ideal Average PM2.5']:
    scenarios[col]=pd.to_numeric(scenarios[col],errors='coerce')
regional['selection_rate_pct']=pd.to_numeric(regional['selection_rate_pct'],errors='coerce')
regional['average_pm25']=pd.to_numeric(regional['average_pm25'],errors='coerce')
regional['average_error']=pd.to_numeric(regional['average_error'],errors='coerce')

capacities=sorted(scenarios['Capacity'].dropna().astype(int).unique().tolist())
if not capacities:
    st.error('Simulation data is empty.');st.stop()
capacity=st.select_slider(
    'Monitoring capacity (regions per hour)',options=capacities,
    value=2 if 2 in capacities else capacities[0],
    help='Explore the observed trade-offs between monitoring 1, 2 or 3 of 5 regions.',
)
scenario=scenarios[scenarios['Capacity']==capacity].copy()
scenario=scenario.sort_values(['Gap from Ideal','Capture Rate (%)'],ascending=[True,False])
best=scenario.iloc[0]
rotation=scenario[scenario['Strategy']=='Equal Rotation']
if rotation.empty:
    st.error('Equal Rotation baseline is missing from the scenario data.');st.stop()
rotation=rotation.iloc[0]

best_strategy=str(best['Strategy'])
best_capture=float(best['Capture Rate (%)'])
best_gap=float(best['Gap from Ideal'])
rotation_capture=float(rotation['Capture Rate (%)'])
benefit=best_capture-rotation_capture

section('Recommended monitoring approach','Decision summary')
a,b,c,d=st.columns(4,gap='medium')
with a: metric_card('Recommended strategy',best_strategy.replace('-Based',''),
                    'Lowest gap to ideal for selected capacity',long=True)
with b: metric_card('Capacity',f'{capacity} of 5 regions',
                    'Number prioritized each hour',long=True)
with c: metric_card('Capture rate',f'{best_capture:.2f}%',
                    'Tie-aware selection accuracy')
with d: metric_card('Gain versus equal rotation',f'+{benefit:.2f} pp',
                    'Percentage points, not relative %')

# Menjelaskan alasan rekomendasi dan batasan penerapan.
insight(
    'Recommended decision',
    f'With capacity {capacity}, the lowest-gap strategy is {best_strategy} '
    f'(gap {best_gap:.3f} µg/m³). It captures {best_capture:.2f}% of ideal '
    f'selections versus {rotation_capture:.2f}% for fixed rotation. '
    'Use predicted PM2.5 to prioritize regions before measurements become available. '
    'These results are retrospective; operational effectiveness still needs validation.'
)

section('What does this capacity change?','Scenario interpretation')
l,r=st.columns(2,gap='medium')
with l:
    metric_card('Selected-region average',f'{float(best["Average Selected PM2.5"]):.3f} µg/m³',
                'Mean measured PM2.5 of chosen regions')
with r:
    metric_card('Gap from ideal',f'{best_gap:.3f} µg/m³',
                'Difference versus perfect hindsight selection')

# Perbandingan strategi pada kapasitas yang dipilih dengan label dapat terbaca.
left,right=st.columns(2,gap='medium')
with left:
    section('Which strategy captures the right regions?','Higher capture is better')
    with st.container(border=True):
        plotdata=scenario.sort_values('Capture Rate (%)')
        fig=px.bar(plotdata,x='Capture Rate (%)',y='Strategy',orientation='h',color='Strategy',
                   text='Capture Rate (%)',color_discrete_map=MODEL_COLORS,
                   labels={'Capture Rate (%)':'Capture rate (%)','Strategy':''})
        fig.update_traces(texttemplate='%{text:.1f}%',textposition='outside',cliponaxis=False)
        fig.update_layout(xaxis_range=[0,max(100,plotdata['Capture Rate (%)'].max()*1.12)])
        chart(fig,330,False,True)
with right:
    section('How far are we from ideal selection?','Lower gap is better')
    with st.container(border=True):
        plotdata=scenario.sort_values('Gap from Ideal',ascending=False)
        fig=px.bar(plotdata,x='Gap from Ideal',y='Strategy',orientation='h',color='Strategy',
                   text='Gap from Ideal',color_discrete_map=MODEL_COLORS,
                   labels={'Gap from Ideal':'Gap from ideal (µg/m³)','Strategy':''})
        fig.update_traces(texttemplate='%{text:.3f}',textposition='outside',cliponaxis=False)
        fig.update_layout(xaxis_range=[0,max(.1,plotdata['Gap from Ideal'].max()*1.22)])
        chart(fig,330,False,True)

section('Monitoring capacity trade-offs','What-if simulation')
with st.container(border=True):
    line=px.line(
        scenarios.sort_values('Capacity'),x='Capacity',y='Capture Rate (%)',
        color='Strategy',markers=True,color_discrete_map=MODEL_COLORS,
        labels={'Capacity':'Regions monitored per hour','Capture Rate (%)':'Capture rate (%)'},
    )
    line.update_traces(line=dict(width=2.6),marker=dict(size=9))
    line.update_xaxes(tickmode='array',tickvals=capacities)
    line.update_layout(legend=dict(orientation='h',y=1.20,x=0))
    chart(line,365)
    st.caption('Capture rate generally rises when more regions are selected. That does not prove the larger capacity is economical; AIRWISE has no verified monitoring cost data.')

# Menampilkan tabel audit ringkas untuk setiap opsi kapasitas.
with st.expander('Detailed simulation results'):
    display=scenarios[['Capacity','Strategy','Capture Rate (%)','Average Selected PM2.5','Gap from Ideal']].copy()
    st.dataframe(display.round(3),hide_index=True,use_container_width=True)
    st.download_button('Download scenario comparison',scenarios.to_csv(index=False).encode('utf-8'),
                       file_name='airwise_capacity_comparison.csv',mime='text/csv')

section('Which regions are prioritized most often?','Historical monitoring priorities')
regional=regional.sort_values('selection_rate_pct',ascending=False)
with st.container(border=True):
    fig=px.bar(regional,x='region',y='selection_rate_pct',color='region',color_discrete_map=COLORS,
               text='selection_rate_pct',labels={'region':'Region','selection_rate_pct':'Hours selected (%)'})
    fig.update_traces(texttemplate='%{text:.1f}%',textposition='outside',cliponaxis=False)
    fig.update_layout(yaxis_range=[0,max(65.,regional['selection_rate_pct'].max()*1.20)])
    chart(fig,330,False)

# Tabel keputusan menggabungkan tingkat pemilihan, konsentrasi, dan error.
region_table=regional[['region','selection_rate_pct','average_pm25','average_error']].copy()
region_table.columns=['Region','Share of hours selected (%)','Observed average PM2.5','Prediction MAE']
region_table['Region']=region_table['Region'].str.title()

with st.container(border=True):
    st.markdown('**Regional decision matrix**')
    st.dataframe(region_table.round(2),hide_index=True,use_container_width=True)
    if len(regional)>=2:
        highest=regional.iloc[0]
        lowest=regional.iloc[-1]
        st.caption(
            f'{highest["region"].title()} was selected most often '
            f'({highest["selection_rate_pct"]:.1f}% of evaluated hours); '
            f'{lowest["region"].title()} was selected least often '
            f'({lowest["selection_rate_pct"]:.1f}%). These are model-driven historical priorities, not fixed future risk rankings.'
        )

section('Inspect a specific monitoring decision','Historical Top-2 log')
st.caption('Top-2 assignments below are only available for capacity = 2. The capacity slider above does not recalculate the historical schedule for capacities 1 or 3.')
schedule['timestamp']=pd.to_datetime(schedule['timestamp'],errors='coerce',utc=True).dt.tz_convert('Asia/Singapore')
schedule['day']=schedule['timestamp'].dt.date
schedule['hour']=schedule['timestamp'].dt.hour
schedule['Predicted PM2.5']=pd.to_numeric(schedule['Predicted PM2.5'],errors='coerce')
schedule['Actual PM2.5']=pd.to_numeric(schedule['Actual PM2.5'],errors='coerce')
schedule['Priority Rank']=pd.to_numeric(schedule['Priority Rank'],errors='coerce')
days=sorted(schedule['day'].dropna().unique().tolist())
if days:
    chosen=st.date_input('Evaluation date',value=days[0],min_value=days[0],max_value=days[-1])
    day_data=schedule[schedule['day']==chosen].copy()
    if day_data.empty:
        st.info('No complete evaluation hours are available on that date.')
    else:
        hours=sorted(day_data['hour'].dropna().astype(int).unique().tolist())
        hour=st.select_slider('Evaluation hour (Singapore time)',options=hours,value=hours[0])
        at_hour=day_data[day_data['hour']==hour].sort_values('Priority Rank')
        if len(at_hour)==2:
            left,right=st.columns(2,gap='medium')
            for component,(_,row) in zip([left,right],at_hour.iterrows()):
                with component:
                    metric_card(f'Priority {int(row["Priority Rank"])}',row['region'].title(),
                        f'Predicted {row["Predicted PM2.5"]:.2f} | Observed {row["Actual PM2.5"]:.2f} µg/m³')
        st.caption('The observed value is shown only for retrospective evaluation; it is not known when a future monitoring choice would be made.')
        with st.expander('Full-day Top-2 assignments'):
            day_data['Singapore time']=day_data['timestamp'].dt.strftime('%Y-%m-%d %H:%M')
            st.dataframe(
                day_data[['Singapore time','region','Predicted PM2.5','Actual PM2.5','Priority Rank']].rename(
                    columns={'region':'Region','Priority Rank':'Priority'}),
                hide_index=True,use_container_width=True,height=350,
            )
            st.download_button('Download selected day',day_data.to_csv(index=False).encode('utf-8'),
                               file_name='airwise_selected_day.csv',mime='text/csv')

insight('Important decision limits',
    'Weighted Ensemble has the smallest gap from ideal across evaluated capacities, but at capacity 2 '
    'Persistence has a slightly higher capture rate. Capacity 2 is an illustration, not a cost-optimized choice. '
    'AIRWISE prioritizes monitoring locations; it does not measure the effect of pollution-reduction interventions.')
footer('All recommendations use historical evaluation data. No live PM2.5 readings, precise sensor coordinates, cost estimates, or verified pollution-reduction effects are supplied.')
