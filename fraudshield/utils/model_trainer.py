import pandas as pd
import numpy as np
import joblib
import os
import streamlit as st
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, roc_auc_score, confusion_matrix, roc_curve)
from imblearn.over_sampling import SMOTE

FEATURES = ['amount','transaction_hour','day_of_week','distance_from_home','account_age_days','cat_encoded']
MODEL_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'rf_model.pkl')
ENC_PATH   = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'encoder.pkl')

def _prepare(df):
    le = LabelEncoder()
    df = df.copy()
    df['cat_encoded'] = le.fit_transform(df['merchant_category'])
    return df, le

@st.cache_resource
def train_models(df):
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    df2, le = _prepare(df)
    X = df2[FEATURES].values
    y = df2['is_fraud'].values
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    sm = SMOTE(random_state=42)
    X_res, y_res = sm.fit_resample(X_train, y_train)
    rf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    rf.fit(X_res, y_res)
    joblib.dump(rf, MODEL_PATH)
    joblib.dump(le, ENC_PATH)
    y_pred  = rf.predict(X_test)
    y_proba = rf.predict_proba(X_test)[:,1]
    fpr, tpr, _ = roc_curve(y_test, y_proba)
    cm = confusion_matrix(y_test, y_pred)
    metrics = {
        'accuracy':  round(accuracy_score(y_test, y_pred)*100, 2),
        'precision': round(precision_score(y_test, y_pred)*100, 2),
        'recall':    round(recall_score(y_test, y_pred)*100, 2),
        'f1':        round(f1_score(y_test, y_pred)*100, 2),
        'roc_auc':   round(roc_auc_score(y_test, y_proba)*100, 2),
        'cm':        cm,
        'fpr':       fpr,
        'tpr':       tpr,
        'feature_importance': dict(zip(FEATURES, rf.feature_importances_))
    }
    return rf, le, metrics

def predict_fraud(amount, hour, day, distance, acct_age, category):
    if not os.path.exists(MODEL_PATH):
        return 0.5
    rf = joblib.load(MODEL_PATH)
    le = joblib.load(ENC_PATH)
    try:
        cat_enc = le.transform([category])[0]
    except Exception:
        cat_enc = 0
    X = np.array([[amount, hour, day, distance, acct_age, cat_enc]])
    return rf.predict_proba(X)[0][1]
