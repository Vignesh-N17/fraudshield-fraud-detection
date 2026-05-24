import streamlit as st
import plotly.graph_objects as go
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.data_generator import generate_data
from utils.model_trainer import train_models, predict_fraud

st.title("⚡ Live Fraud Checker")
st.caption("Enter transaction details to get instant fraud probability")

with st.spinner("Loading model..."):
    df = generate_data()
    train_models(df)

cats = ['grocery','restaurant','online_retail','gas_station',
        'entertainment','travel','atm','electronics','pharmacy','luxury']

with st.form("fraud_form"):
    c1,c2,c3 = st.columns(3)
    amount   = c1.number_input("Transaction Amount ($)", 1.0, 10000.0, 150.0)
    hour     = c2.slider("Transaction Hour", 0, 23, 14)
    day      = c3.selectbox("Day of Week", range(7), format_func=lambda x: ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'][x])
    c4,c5    = st.columns(2)
    distance = c4.number_input("Distance from Home (km)", 0.0, 2000.0, 10.0)
    acct_age = c5.number_input("Account Age (days)", 1, 5000, 365)
    category = st.selectbox("Merchant Category", cats)
    submitted = st.form_submit_button("🔍 Check Fraud Risk", use_container_width=True)

if submitted:
    prob = predict_fraud(amount, hour, day, distance, acct_age, category)
    pct  = prob * 100
    color = "#00ff88" if pct < 30 else ("#ffd700" if pct < 70 else "#ff4466")
    label = "✅ LOW RISK" if pct < 30 else ("⚠️ MEDIUM RISK" if pct < 70 else "🚨 HIGH RISK — FRAUD LIKELY")

    fig = go.Figure(go.Indicator(
        mode="gauge+number", value=pct,
        title={'text': "Fraud Probability", 'font': {'color': '#e0e0e0'}},
        number={'suffix': '%', 'font': {'color': color, 'size': 40}},
        gauge={
            'axis': {'range': [0,100], 'tickcolor': '#e0e0e0'},
            'bar':  {'color': color},
            'steps': [
                {'range': [0,30],  'color': 'rgba(0,255,136,0.15)'},
                {'range': [30,70], 'color': 'rgba(255,215,0,0.15)'},
                {'range': [70,100],'color': 'rgba(255,68,102,0.15)'},
            ],
            'threshold': {'line': {'color': color, 'width': 4}, 'value': pct}
        }
    ))
    fig.update_layout(paper_bgcolor='#0B0E14', font_color='#e0e0e0', height=350)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown(f"### {label}")

    st.subheader("🔎 Top Risk Factors")
    reasons = []
    if amount > 500:   reasons.append(f"💰 High amount: ${amount:.2f}")
    if hour in [0,1,2,3,22,23]: reasons.append(f"🌙 Late night transaction: {hour}:00")
    if distance > 100: reasons.append(f"📍 Far from home: {distance:.0f} km")
    if acct_age < 90:  reasons.append(f"🆕 New account: {acct_age} days old")
    if category in ['atm','electronics','luxury']: reasons.append(f"🏪 High-risk category: {category}")
    if not reasons: reasons.append("✅ No major risk factors detected")
    for r in reasons[:3]:
        st.info(r)
