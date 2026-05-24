import streamlit as st
import plotly.graph_objects as go
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.data_generator import generate_data

st.title("📈 Fraud Patterns")
df = generate_data()
fraud = df[df['is_fraud']==1]
legit = df[df['is_fraud']==0]

col1, col2 = st.columns(2)

with col1:
    st.subheader("Fraud by Hour of Day")
    h = fraud.groupby('transaction_hour').size().reset_index(name='count')
    fig = go.Figure(go.Bar(x=h['transaction_hour'], y=h['count'],
        marker_color='#ff4466'))
    fig.update_layout(paper_bgcolor='#0B0E14', plot_bgcolor='#0f1520',
        font_color='#e0e0e0', height=280,
        xaxis=dict(title='Hour', gridcolor='#1e2a3a'),
        yaxis=dict(gridcolor='#1e2a3a'), margin=dict(t=10,b=10))
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Fraud by Merchant Category")
    c = fraud.groupby('merchant_category').size().sort_values(ascending=True)
    fig2 = go.Figure(go.Bar(x=c.values, y=c.index, orientation='h',
        marker_color='#ff4466'))
    fig2.update_layout(paper_bgcolor='#0B0E14', plot_bgcolor='#0f1520',
        font_color='#e0e0e0', height=280,
        xaxis=dict(gridcolor='#1e2a3a'), yaxis=dict(gridcolor='#1e2a3a'),
        margin=dict(t=10,b=10))
    st.plotly_chart(fig2, use_container_width=True)

col3, col4 = st.columns(2)
with col3:
    st.subheader("Amount Distribution: Fraud vs Legit")
    fig3 = go.Figure()
    fig3.add_trace(go.Histogram(x=legit['amount'].clip(upper=500), name='Legit',
        marker_color='#00ff88', opacity=0.6, nbinsx=50))
    fig3.add_trace(go.Histogram(x=fraud['amount'].clip(upper=3000), name='Fraud',
        marker_color='#ff4466', opacity=0.6, nbinsx=50))
    fig3.update_layout(barmode='overlay', paper_bgcolor='#0B0E14',
        plot_bgcolor='#0f1520', font_color='#e0e0e0', height=280,
        xaxis=dict(title='Amount ($)', gridcolor='#1e2a3a'),
        yaxis=dict(gridcolor='#1e2a3a'), margin=dict(t=10,b=10))
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    st.subheader("Fraud by Day of Week")
    days = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
    d = fraud.groupby('day_of_week').size().reset_index(name='count')
    d['day_name'] = d['day_of_week'].map(lambda x: days[x])
    fig4 = go.Figure(go.Bar(x=d['day_name'], y=d['count'],
        marker_color='#ffd700'))
    fig4.update_layout(paper_bgcolor='#0B0E14', plot_bgcolor='#0f1520',
        font_color='#e0e0e0', height=280,
        xaxis=dict(gridcolor='#1e2a3a'), yaxis=dict(gridcolor='#1e2a3a'),
        margin=dict(t=10,b=10))
    st.plotly_chart(fig4, use_container_width=True)
