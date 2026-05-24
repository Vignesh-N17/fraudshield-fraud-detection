import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.data_generator import generate_data
from utils.model_trainer import train_models

st.title("📊 FraudShield Overview")
with st.spinner("Loading data & training model (first run ~2 mins)..."):
    df = generate_data()
    rf, le, metrics = train_models(df)

total = len(df)
frauds = df['is_fraud'].sum()
fraud_pct = frauds/total*100
fraud_amt = df[df['is_fraud']==1]['amount'].sum()
legit_amt = df[df['is_fraud']==0]['amount'].sum()

c1,c2,c3,c4,c5,c6 = st.columns(6)
c1.metric("Total Transactions", f"{total:,}")
c2.metric("Fraud Detected",     f"{frauds:,} ({fraud_pct:.1f}%)")
c3.metric("Amount Lost",        f"${fraud_amt:,.0f}")
c4.metric("Model Accuracy",     f"{metrics['accuracy']}%")
c5.metric("ROC AUC",            f"{metrics['roc_auc']}%")
c6.metric("Money Saved",        f"${legit_amt:,.0f}")

st.divider()
import plotly.graph_objects as go

st.subheader("💰 Daily Fraud Amount Trend")
df['date'] = df['timestamp'].dt.date
daily = df[df['is_fraud']==1].groupby('date')['amount'].sum().reset_index()
fig = go.Figure(go.Scatter(x=daily['date'], y=daily['amount'],
    fill='tozeroy', line=dict(color='#ff4466', width=2),
    fillcolor='rgba(255,68,102,0.15)'))
fig.update_layout(paper_bgcolor='#0B0E14', plot_bgcolor='#0f1520',
    font_color='#e0e0e0', height=300,
    yaxis=dict(gridcolor='#1e2a3a', tickprefix='$'),
    xaxis=dict(gridcolor='#1e2a3a'), margin=dict(t=10,b=10))
st.plotly_chart(fig, use_container_width=True)
