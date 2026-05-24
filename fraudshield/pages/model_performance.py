import streamlit as st
import plotly.graph_objects as go
import plotly.figure_factory as ff
import numpy as np
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.data_generator import generate_data
from utils.model_trainer import train_models

st.title("🤖 Model Performance")
with st.spinner("Loading..."):
    df = generate_data()
    _, _, metrics = train_models(df)

c1,c2,c3,c4 = st.columns(4)
c1.metric("Accuracy",  f"{metrics['accuracy']}%")
c2.metric("Precision", f"{metrics['precision']}%")
c3.metric("Recall",    f"{metrics['recall']}%")
c4.metric("F1 Score",  f"{metrics['f1']}%")
st.divider()

col1, col2 = st.columns(2)
with col1:
    st.subheader("Confusion Matrix")
    cm = metrics['cm']
    fig = ff.create_annotated_heatmap(
        z=cm, x=['Predicted Legit','Predicted Fraud'],
        y=['Actual Legit','Actual Fraud'],
        colorscale=[[0,'#0f1520'],[1,'#ff4466']], showscale=False)
    fig.update_layout(paper_bgcolor='#0B0E14', font_color='#e0e0e0',
        height=320, margin=dict(t=30,b=10))
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("ROC Curve")
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=metrics['fpr'], y=metrics['tpr'],
        line=dict(color='#00ff88', width=2), name=f"AUC={metrics['roc_auc']}%"))
    fig2.add_trace(go.Scatter(x=[0,1], y=[0,1],
        line=dict(color='#556677', dash='dash'), name='Random'))
    fig2.update_layout(paper_bgcolor='#0B0E14', plot_bgcolor='#0f1520',
        font_color='#e0e0e0', height=320,
        xaxis=dict(title='FPR', gridcolor='#1e2a3a'),
        yaxis=dict(title='TPR', gridcolor='#1e2a3a'),
        margin=dict(t=10,b=10))
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("Feature Importance")
fi = metrics['feature_importance']
fig3 = go.Figure(go.Bar(
    x=list(fi.values()), y=list(fi.keys()), orientation='h',
    marker_color='#00ff88'))
fig3.update_layout(paper_bgcolor='#0B0E14', plot_bgcolor='#0f1520',
    font_color='#e0e0e0', height=300,
    xaxis=dict(gridcolor='#1e2a3a'), yaxis=dict(gridcolor='#1e2a3a'),
    margin=dict(t=10,b=10))
st.plotly_chart(fig3, use_container_width=True)
