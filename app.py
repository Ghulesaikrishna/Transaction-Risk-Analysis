import streamlit as st
import numpy as np
import pandas as pd
import pickle
import keras
import tensorflow as tf
import keras
# or
from tensorflow import keras
...
model = keras.models.load_model("model__2_.keras")
from datetime import datetime
import time
 
# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="FinShield · AML Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)
 
# ─── CSS ────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@500;700&display=swap');
 
/* ── Base ── */
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
 
.stApp {
    background: #080d1a;
    color: #c8d6f0;
}
 
/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0d1526 !important;
    border-right: 1px solid #1a2540;
}
[data-testid="stSidebar"] * { color: #c8d6f0 !important; }
 
/* ── Hero ── */
.hero {
    background: linear-gradient(135deg, #0d1a35 0%, #0a1628 60%, #0d1526 100%);
    border: 1px solid #1e3060;
    border-radius: 16px;
    padding: 36px 40px 28px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 220px; height: 220px;
    background: radial-gradient(circle, rgba(0,163,255,0.12) 0%, transparent 70%);
    border-radius: 50%;
}
.hero::after {
    content: '';
    position: absolute;
    bottom: -40px; left: 30%;
    width: 160px; height: 160px;
    background: radial-gradient(circle, rgba(99,102,241,0.1) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-badge {
    display: inline-flex; align-items: center; gap: 6px;
    background: rgba(0,163,255,0.1);
    border: 1px solid rgba(0,163,255,0.25);
    color: #38b2ff;
    font-size: 11px; font-weight: 600; letter-spacing: 0.08em;
    padding: 4px 12px; border-radius: 20px;
    text-transform: uppercase; margin-bottom: 14px;
}
.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.2rem; font-weight: 700;
    color: #ffffff; margin: 0 0 10px;
    line-height: 1.2;
}
.hero-title span { color: #38b2ff; }
.hero-sub {
    font-size: 0.95rem; color: #7a90b8; max-width: 480px; line-height: 1.6;
}
 
/* ── Cards ── */
.metric-card {
    background: #0d1526;
    border: 1px solid #1a2540;
    border-radius: 12px;
    padding: 20px 22px;
}
.metric-label {
    font-size: 11px; font-weight: 600; letter-spacing: 0.08em;
    color: #4a6490; text-transform: uppercase; margin-bottom: 6px;
}
.metric-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.7rem; font-weight: 700; color: #fff;
}
.metric-sub { font-size: 12px; color: #4a6490; margin-top: 2px; }
 
/* ── Section headers ── */
.section-header {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1rem; font-weight: 600; color: #8ba8d8;
    text-transform: uppercase; letter-spacing: 0.08em;
    margin: 8px 0 18px; display: flex; align-items: center; gap: 8px;
}
.section-header::after {
    content: ''; flex: 1; height: 1px; background: #1a2540;
}
 
/* ── Inputs ── */
.stSelectbox label, .stNumberInput label, .stSlider label {
    color: #7a90b8 !important; font-size: 13px !important; font-weight: 500 !important;
}
.stSelectbox > div > div {
    background: #0d1526 !important;
    border-color: #1e3060 !important;
    color: #c8d6f0 !important;
    border-radius: 8px !important;
}
.stNumberInput > div > div > input {
    background: #0d1526 !important;
    border-color: #1e3060 !important;
    color: #c8d6f0 !important;
    border-radius: 8px !important;
}
 
/* ── Predict button ── */
.stButton > button {
    background: linear-gradient(135deg, #0056c7 0%, #0080ff 100%) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 15px !important;
    padding: 14px 32px !important;
    width: 100% !important;
    letter-spacing: 0.02em;
    transition: all 0.2s;
    box-shadow: 0 4px 20px rgba(0,128,255,0.25);
}
.stButton > button:hover {
    box-shadow: 0 6px 30px rgba(0,128,255,0.4) !important;
    transform: translateY(-1px) !important;
}
 
/* ── Result boxes ── */
.result-safe {
    background: linear-gradient(135deg, #021f0d, #022b12);
    border: 1px solid #0a5e28;
    border-radius: 16px; padding: 28px 32px; text-align: center;
}
.result-fraud {
    background: linear-gradient(135deg, #200808, #2d0a0a);
    border: 1px solid #7a1010;
    border-radius: 16px; padding: 28px 32px; text-align: center;
}
.result-icon { font-size: 3rem; margin-bottom: 10px; }
.result-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.6rem; font-weight: 700; margin-bottom: 6px;
}
.result-safe .result-title { color: #22c55e; }
.result-fraud .result-title { color: #f87171; }
.result-conf { font-size: 1rem; color: #7a90b8; margin-bottom: 16px; }
.result-detail { font-size: 13px; color: #4a6490; line-height: 1.6; }
 
/* ── Gauge bar ── */
.gauge-wrap { margin: 18px 0 8px; }
.gauge-track {
    background: #1a2540; border-radius: 99px;
    height: 10px; width: 100%; overflow: hidden;
}
.gauge-fill-safe {
    background: linear-gradient(90deg, #16a34a, #22c55e);
    height: 100%; border-radius: 99px; transition: width 0.8s ease;
}
.gauge-fill-fraud {
    background: linear-gradient(90deg, #991b1b, #f87171);
    height: 100%; border-radius: 99px; transition: width 0.8s ease;
}
.gauge-labels {
    display: flex; justify-content: space-between;
    font-size: 11px; color: #4a6490; margin-top: 4px;
}
 
/* ── Info pill ── */
.info-pill {
    display: inline-flex; align-items: center; gap: 6px;
    background: rgba(56,178,255,0.08);
    border: 1px solid rgba(56,178,255,0.18);
    color: #38b2ff; border-radius: 8px;
    font-size: 12px; padding: 6px 12px; margin: 4px 4px 4px 0;
}
 
/* ── Feature highlight ── */
.feature-row {
    display: flex; justify-content: space-between;
    padding: 10px 0; border-bottom: 1px solid #1a2540;
    font-size: 13px;
}
.feature-row:last-child { border-bottom: none; }
.feature-name { color: #7a90b8; }
.feature-val { color: #c8d6f0; font-weight: 500; }
 
/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1.5rem; padding-bottom: 2rem; }
</style>
""", unsafe_allow_html=True)
 
 
# ─── Load Model & Preprocessor ──────────────────────────────────────────────
@st.cache_resource
def load_assets():
    with open("preprocessor__2_.pkl", "rb") as f:
        preprocessor = pickle.load(f)
    model = tf.keras.models.load_model("model__2_.keras")
    return preprocessor, model
 
 
# ─── Constants ──────────────────────────────────────────────────────────────
CURRENCIES = [
    'US Dollar', 'Euro', 'UK Pound', 'Bitcoin', 'Yen', 'Yuan',
    'Canadian Dollar', 'Australian Dollar', 'Swiss Franc', 'Ruble',
    'Rupee', 'Brazilian Real', 'Mexican Peso', 'Saudi Riyal', 'Shekel',
]
PAYMENT_FORMATS = ['Wire', 'Credit Card', 'Cash', 'ACH', 'Cheque', 'Bitcoin', 'Reinvestment']
 
 
# ─── Sidebar ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding: 8px 0 24px;">
        <div style="font-family:'Space Grotesk',sans-serif; font-size:1.2rem; font-weight:700; color:#fff;">
            🛡️ FinShield
        </div>
        <div style="font-size:11px; color:#4a6490; margin-top:2px;">AML Detection Engine v2.0</div>
    </div>
    """, unsafe_allow_html=True)
 
    st.markdown('<div class="section-header">Model Info</div>', unsafe_allow_html=True)
 
    st.markdown("""
    <div class="metric-card" style="margin-bottom:12px;">
        <div class="metric-label">Architecture</div>
        <div style="font-size:13px;color:#c8d6f0;">Deep Neural Network</div>
        <div style="font-size:11px;color:#4a6490;margin-top:4px;">Dense → BN → Dropout → Sigmoid</div>
    </div>
    <div class="metric-card" style="margin-bottom:12px;">
        <div class="metric-label">Training</div>
        <div style="font-size:13px;color:#c8d6f0;">SMOTE + Optuna Tuning</div>
        <div style="font-size:11px;color:#4a6490;margin-top:4px;">Handles class imbalance</div>
    </div>
    <div class="metric-card" style="margin-bottom:12px;">
        <div class="metric-label">Input Features</div>
        <div style="font-size:13px;color:#c8d6f0;">10 engineered features</div>
        <div style="font-size:11px;color:#4a6490;margin-top:4px;">Numeric + Categorical</div>
    </div>
    """, unsafe_allow_html=True)
 
    st.markdown('<div class="section-header" style="margin-top:20px;">Risk Signals</div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="font-size:12px; color:#4a6490; line-height:1.8;">
        ⚡ Currency mismatch<br>
        ⚡ Large amount difference<br>
        ⚡ Unusual bank frequency<br>
        ⚡ High-risk payment format<br>
        ⚡ Off-hours transactions
    </div>
    """, unsafe_allow_html=True)
 
 
# ─── Hero ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">🔒 Anti-Money Laundering</div>
    <div class="hero-title">Transaction <span>Risk Analysis</span></div>
    <div class="hero-sub">
        Enter the details of a financial transaction below. Our deep learning
        model will assess it for suspicious patterns and money laundering risk
        in real time.
    </div>
</div>
""", unsafe_allow_html=True)
 
# ─── Top Metrics ────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">Model Type</div>
        <div class="metric-value">DNN</div>
        <div class="metric-sub">Binary classifier</div>
    </div>""", unsafe_allow_html=True)
with c2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">Optimizer</div>
        <div class="metric-value">Adam</div>
        <div class="metric-sub">lr = 1.52e-3</div>
    </div>""", unsafe_allow_html=True)
with c3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">Currencies</div>
        <div class="metric-value">15</div>
        <div class="metric-sub">Supported globally</div>
    </div>""", unsafe_allow_html=True)
with c4:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">Regularization</div>
        <div class="metric-value">L1 + BN</div>
        <div class="metric-sub">Dropout 10.7%</div>
    </div>""", unsafe_allow_html=True)
 
st.markdown("<br>", unsafe_allow_html=True)
 
# ─── Main Form ──────────────────────────────────────────────────────────────
left, right = st.columns([1.6, 1], gap="large")
 
with left:
    st.markdown('<div class="section-header">Transaction Details</div>', unsafe_allow_html=True)
 
    r1c1, r1c2 = st.columns(2)
    with r1c1:
        amount_paid = st.number_input(
            "Amount Paid", min_value=0.0, value=10000.0, step=100.0,
            help="The amount sent by the originating account"
        )
        payment_currency = st.selectbox("Payment Currency", CURRENCIES, index=0)
    with r1c2:
        amount_received = st.number_input(
            "Amount Received", min_value=0.0, value=9950.0, step=100.0,
            help="The amount received by the destination account"
        )
        receiving_currency = st.selectbox("Receiving Currency", CURRENCIES, index=0)
 
    r2c1, r2c2, r2c3 = st.columns(3)
    with r2c1:
        payment_format = st.selectbox("Payment Format", PAYMENT_FORMATS)
    with r2c2:
        from_bank_freq = st.number_input(
            "From Bank Frequency", min_value=0.0, max_value=1.0, value=0.05,
            step=0.001, format="%.4f",
            help="Relative frequency of the sending bank in the dataset"
        )
    with r2c3:
        to_bank_freq = st.number_input(
            "To Bank Frequency", min_value=0.0, max_value=1.0, value=0.05,
            step=0.001, format="%.4f",
            help="Relative frequency of the receiving bank in the dataset"
        )
 
    hour = st.slider(
        "Transaction Hour (24h)", min_value=0, max_value=23, value=14,
        help="Hour of day when the transaction occurred"
    )
 
    # Derived features preview
    amount_diff = amount_paid - amount_received
    currency_mismatch = payment_currency != receiving_currency
 
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">Derived Signals</div>', unsafe_allow_html=True)
 
    p1, p2, p3 = st.columns(3)
    mismatch_color = "#f87171" if currency_mismatch else "#22c55e"
    mismatch_text = "⚠️ Mismatch" if currency_mismatch else "✅ Match"
    diff_color = "#f87171" if abs(amount_diff) > 5000 else "#22c55e"
 
    with p1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Amount Difference</div>
            <div style="font-size:1.3rem;font-weight:700;color:{diff_color};">
                ${amount_diff:,.2f}
            </div>
        </div>""", unsafe_allow_html=True)
    with p2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Currency Status</div>
            <div style="font-size:1.1rem;font-weight:700;color:{mismatch_color};">
                {mismatch_text}
            </div>
        </div>""", unsafe_allow_html=True)
    with p3:
        hour_label = "🌙 Off-hours" if (hour < 6 or hour > 22) else "☀️ Business hours"
        hour_color = "#f87171" if (hour < 6 or hour > 22) else "#22c55e"
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Time of Day</div>
            <div style="font-size:1.1rem;font-weight:700;color:{hour_color};">
                {hour_label}
            </div>
        </div>""", unsafe_allow_html=True)
 
    st.markdown("<br>", unsafe_allow_html=True)
    predict_btn = st.button("🔍  Analyze Transaction", use_container_width=True)
 
 
# ─── Results Panel ──────────────────────────────────────────────────────────
with right:
    st.markdown('<div class="section-header">Analysis Result</div>', unsafe_allow_html=True)
 
    result_placeholder = st.empty()
 
    if not predict_btn:
        result_placeholder.markdown("""
        <div style="background:#0d1526;border:1px dashed #1a2540;border-radius:16px;
                    padding:40px 24px;text-align:center;color:#4a6490;">
            <div style="font-size:2.5rem;margin-bottom:12px;">🔎</div>
            <div style="font-size:14px;font-weight:500;color:#7a90b8;">Awaiting transaction</div>
            <div style="font-size:12px;margin-top:6px;">
                Fill in the form and click<br><strong style="color:#38b2ff;">Analyze Transaction</strong>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        with st.spinner("Running inference…"):
            time.sleep(0.4)  # brief visual pause for UX
 
        try:
            preprocessor, model = load_assets()
 
            input_df = pd.DataFrame([{
                'Amount Received': amount_received,
                'Amount Paid': amount_paid,
                'Hour': hour,
                'Amount_Diffrerence': amount_diff,
                'Payment_unmatch': int(currency_mismatch),
                'From Bank Frequency': from_bank_freq,
                'To Bank Frequency': to_bank_freq,
                'Receiving Currency': receiving_currency,
                'Payment Currency': payment_currency,
                'Payment Format': payment_format,
            }])
 
            X = preprocessor.transform(input_df)
            prob = float(model.predict(X, verbose=0)[0][0])
            label = int(prob > 0.5)
            conf_pct = prob * 100 if label == 1 else (1 - prob) * 100
 
            if label == 0:
                result_placeholder.markdown(f"""
                <div class="result-safe">
                    <div class="result-icon">✅</div>
                    <div class="result-title">Legitimate</div>
                    <div class="result-conf">Confidence: {conf_pct:.1f}%</div>
                    <div class="gauge-wrap">
                        <div class="gauge-track">
                            <div class="gauge-fill-safe" style="width:{conf_pct}%;"></div>
                        </div>
                        <div class="gauge-labels"><span>0%</span><span>100%</span></div>
                    </div>
                    <div class="result-detail">
                        No significant laundering indicators detected.<br>
                        This transaction appears consistent with normal financial activity.
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                result_placeholder.markdown(f"""
                <div class="result-fraud">
                    <div class="result-icon">🚨</div>
                    <div class="result-title">Suspicious</div>
                    <div class="result-conf">Confidence: {conf_pct:.1f}%</div>
                    <div class="gauge-wrap">
                        <div class="gauge-track">
                            <div class="gauge-fill-fraud" style="width:{conf_pct}%;"></div>
                        </div>
                        <div class="gauge-labels"><span>0%</span><span>100%</span></div>
                    </div>
                    <div class="result-detail">
                        ⚠️ This transaction has been flagged for review.<br>
                        Recommend escalation to your compliance team.
                    </div>
                </div>
                """, unsafe_allow_html=True)
 
            # Feature summary below result
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="section-header">Input Summary</div>', unsafe_allow_html=True)
            st.markdown(f"""
            <div class="metric-card">
                <div class="feature-row"><span class="feature-name">Amount Paid</span><span class="feature-val">${amount_paid:,.2f}</span></div>
                <div class="feature-row"><span class="feature-name">Amount Received</span><span class="feature-val">${amount_received:,.2f}</span></div>
                <div class="feature-row"><span class="feature-name">Payment Format</span><span class="feature-val">{payment_format}</span></div>
                <div class="feature-row"><span class="feature-name">Currencies</span><span class="feature-val">{payment_currency} → {receiving_currency}</span></div>
                <div class="feature-row"><span class="feature-name">Hour</span><span class="feature-val">{hour:02d}:00</span></div>
                <div class="feature-row"><span class="feature-name">Raw Score</span><span class="feature-val">{prob:.4f}</span></div>
            </div>
            """, unsafe_allow_html=True)
 
        except Exception as e:
            result_placeholder.error(f"Prediction error: {e}")
            st.info("Make sure `model__2_.keras` and `preprocessor__2_.pkl` are in the same folder as `app.py`.")
 
 
# ─── Footer ─────────────────────────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""pip install streamlit==1.58.0 tensorflow==2.21.0 scikit-learn==1.6.1 numpy pandas
<div style="text-align:center;font-size:11px;color:#2a3a58;padding:12px 0;border-top:1px solid #1a2540;">
    FinShield AML Detection · Deep Learning · For compliance & research purposes only
</div>
""", unsafe_allow_html=True)