import streamlit as st
import pandas as pd
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.data_generator import generate_data

st.title("🔍 Transaction Explorer")
df = generate_data()

with st.sidebar:
    fraud_filter = st.selectbox("Filter", ["All","Fraud Only","Legit Only"])
    cats = ['All'] + sorted(df['merchant_category'].unique().tolist())
    cat_filter = st.selectbox("Category", cats)
    min_a, max_a = float(df['amount'].min()), float(df['amount'].max())
    amt_range = st.slider("Amount Range", min_a, max_a, (min_a, max_a))

filtered = df.copy()
if fraud_filter == "Fraud Only": filtered = filtered[filtered['is_fraud']==1]
elif fraud_filter == "Legit Only": filtered = filtered[filtered['is_fraud']==0]
if cat_filter != 'All': filtered = filtered[filtered['merchant_category']==cat_filter]
filtered = filtered[(filtered['amount']>=amt_range[0]) & (filtered['amount']<=amt_range[1])]

c1,c2,c3 = st.columns(3)
c1.metric("Showing", f"{len(filtered):,} transactions")
c2.metric("Fraud",   f"{filtered['is_fraud'].sum():,}")
c3.metric("Total $", f"${filtered['amount'].sum():,.0f}")
st.divider()

show = filtered[['transaction_id','timestamp','amount','merchant_category',
                 'transaction_hour','distance_from_home','account_age_days','is_fraud']].head(500).copy()
show['Status'] = show['is_fraud'].map({1:'🔴 FRAUD', 0:'🟢 LEGIT'})
show = show.drop(columns=['is_fraud'])
st.dataframe(show, use_container_width=True, hide_index=True, height=500)
