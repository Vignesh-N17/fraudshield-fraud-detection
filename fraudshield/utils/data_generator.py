import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import streamlit as st

@st.cache_data
def generate_data(n=50000, fraud_rate=0.03, seed=42):
    np.random.seed(seed)
    n_fraud = int(n * fraud_rate)
    n_legit = n - n_fraud
    categories = ['grocery','restaurant','online_retail','gas_station',
                  'entertainment','travel','atm','electronics','pharmacy','luxury']

    def make_rows(n_rows, is_fraud):
        base = datetime(2024, 1, 1)
        ts = [base + timedelta(seconds=int(x)) for x in np.random.randint(0, 365*24*3600, n_rows)]
        if is_fraud:
            amounts   = np.round(np.random.exponential(800, n_rows).clip(50, 8000), 2)
            cat_idx   = np.random.choice([6,7,9,4], n_rows)
            distances = np.round(np.random.exponential(200, n_rows).clip(50, 2000), 1)
            acct_age  = np.random.randint(1, 180, n_rows)
            hours     = np.random.choice([0,1,2,3,22,23], n_rows)
            days      = np.random.randint(0, 7, n_rows)
        else:
            amounts   = np.round(np.random.exponential(80, n_rows).clip(1, 500), 2)
            cat_idx   = np.random.randint(0, len(categories), n_rows)
            distances = np.round(np.random.exponential(15, n_rows).clip(0, 100), 1)
            acct_age  = np.random.randint(30, 3650, n_rows)
            hours     = np.array([t.hour for t in ts])
            days      = np.array([t.weekday() for t in ts])
        return pd.DataFrame({
            'transaction_id':     [f'TXN{np.random.randint(100000,999999)}' for _ in range(n_rows)],
            'timestamp':          ts,
            'amount':             amounts,
            'merchant_category':  [categories[i] for i in cat_idx],
            'transaction_hour':   hours,
            'day_of_week':        days,
            'distance_from_home': distances,
            'account_age_days':   acct_age,
            'is_fraud':           int(is_fraud)
        })

    df = pd.concat([make_rows(n_legit, False), make_rows(n_fraud, True)], ignore_index=True)
    return df.sample(frac=1, random_state=seed).reset_index(drop=True)
