import streamlit as st

st.set_page_config(page_title="FraudShield", page_icon="🛡️", layout="wide",
                   initial_sidebar_state="expanded")

st.markdown("""
<style>
.stApp{background:#0B0E14}
section[data-testid="stSidebar"]{background:#0f1520;border-right:1px solid #1e2a3a}
.metric-card{background:linear-gradient(135deg,#1a1f2e,#0f1520);border:1px solid #1e2a3a;
border-radius:12px;padding:18px;margin:6px 0}
h1,h2,h3{color:#fff!important}
.block-container{padding-top:1.5rem!important}
</style>""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🛡️ FraudShield")
    st.markdown("*AI-Powered Fraud Detection*")
    st.divider()

pages = {
    "📊 Overview":            "pages/overview.py",
    "🤖 Model Performance":   "pages/model_performance.py",
    "🔍 Transaction Explorer":"pages/transaction_explorer.py",
    "⚡ Live Fraud Checker":  "pages/fraud_checker.py",
    "📈 Fraud Patterns":      "pages/fraud_patterns.py",
}
pg = st.navigation([st.Page(v, title=k) for k, v in pages.items()])
pg.run()
