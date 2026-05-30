# ============================================================
#   Student Performance Predictor — Streamlit Web App
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
from auth import login_page, logout

# ── Auth Gate ─────────────────────────────────────────────────
if "user" not in st.session_state:
    login_page()
    st.stop()

# ── Page config ───────────────────────────────────────────────
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide"
)

# ── Custom CSS ────────────────────────────────────────────────
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0a0a0a, #1a1a2e, #16213e);
        color: white;
    }
    .main-title {
        text-align: center;
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(90deg, #00d2ff, #3a7bd5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding: 20px 0 5px 0;
        letter-spacing: -1px;
    }
    .sub-title {
        text-align: center;
        color: #8892a4;
        font-size: 1.05rem;
        margin-bottom: 30px;
    }
    .section-header {
        font-size: 1rem;
        font-weight: 700;
        color: #00d2ff;
        margin: 25px 0 12px 0;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .result-box {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        border: 1px solid rgba(0, 210, 255, 0.3);
        border-radius: 20px;
        padding: 35px;
        text-align: center;
        margin-top: 20px;
        box-shadow: 0 0 40px rgba(0, 210, 255, 0.1);
    }
    .grade-number {
        font-size: 5rem;
        font-weight: 900;
        background: linear-gradient(90deg, #00d2ff, #3a7bd5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    [data-testid="stSidebar"] {
        background: #0d0d1a !important;
        border-right: 1px solid rgba(0, 210, 255, 0.15);
    }
    .stButton > button {
        background: linear-gradient(90deg, #00d2ff, #3a7bd5);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 14px 30px;
        font-size: 1.05rem;
        font-weight: 700;
        width: 100%;
        letter-spacing: 0.5px;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0, 210, 255, 0.35);
        opacity: 0.92;
    }
    .stSelectbox > div > div {
        background: rgba(255,255,255,0.04) !important;
        border: 1px solid rgba(255,255,255,0.08) !important;
        border-radius: 8px !important;
    }
    [data-testid="metric-container"] {
        background: rgba(0, 210, 255, 0.05);
        border-radius: 12px;
        padding: 15px;
        border: 1px solid rgba(0, 210, 255, 0.15);
    }
    [data-testid="stMetricValue"] {
        color: #00d2ff !important;
        font-weight: 800;
    }
    hr {
        border-color: rgba(255,255,255,0.07) !important;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 20px 0;'>
        <div style='font-size:3rem;'>🎓</div>
        <div style='font-size:1.2rem; font-weight:700; color:white; letter-spacing:1px;'>STUDENT PREDICTOR</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("<span style='color:#8892a4; font-size:0.85rem;'>LOGGED IN AS</span>", unsafe_allow_html=True)
    st.markdown(f"<span style='color:#00d2ff; font-size:0.9rem;'>{st.session_state['user'].email}</span>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("<span style='color:#8892a4; font-size:0.85rem;'>ABOUT</span>", unsafe_allow_html=True)
    st.markdown("<span style='color:#ccd6f6; font-size:0.9rem;'>Predicts student final grade (G3) using XGBoost ML model trained on UCI Student Performance Dataset.</span>", unsafe_allow_html=True)
    st.markdown("---")
    if st.button("🚪 Logout"):
        logout()

# ── Header ────────────────────────────────────────────────────
st.markdown('<div class="main-title">🎓 Student Performance Predictor</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Fill in student details below to predict the final grade (G3)</div>', unsafe_allow_html=True)
st.markdown("---")

# ── Load model ────────────────────────────────────────────────
@st.cache_resource
def load_model():
    return joblib.load(os.path.join(os.path.dirname(__file__), "student_xgb_model.pkl"))

model = load_model()

# ── Personal Information ───────────────────────────────────────
st.markdown('<div class="section-header">👤 Personal Information</div>', unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)
with col1:
    school  = st.selectbox("🏫 School", [0, 1], format_func=lambda x: "GP" if x == 0 else "MS")
    sex     = st.selectbox("⚧ Sex", [0, 1], format_func=lambda x: "Female" if x == 0 else "Male")
    age     = st.slider("🎂 Age", 15, 22, 17)
with col2:
    address = st.selectbox("🏠 Address", [0, 1], format_func=lambda x: "Urban" if x == 1 else "Rural")
    famsize = st.selectbox("👨‍👩‍👧 Family Size", [0, 1], format_func=lambda x: "≤3" if x == 0 else ">3")
    Pstatus = st.selectbox("💑 Parents Status", [0, 1], format_func=lambda x: "Apart" if x == 0 else "Together")
with col3:
    Medu = st.slider("👩‍🎓 Mother Education (0–4)", 0, 4, 2)
    Fedu = st.slider("👨‍🎓 Father Education (0–4)", 0, 4, 2)
with col4:
    Mjob     = st.selectbox("👩‍💼 Mother's Job", [0, 1, 2, 3, 4])
    Fjob     = st.selectbox("👨‍💼 Father's Job", [0, 1, 2, 3, 4])
    reason   = st.selectbox("❓ Reason for School (0–3)", [0, 1, 2, 3])
    guardian = st.selectbox("🛡 Guardian", [0, 1, 2], format_func=lambda x: ["Mother","Father","Other"][x])

# ── Academic Information ───────────────────────────────────────
st.markdown('<div class="section-header">📚 Academic Information</div>', unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)
with col1:
    traveltime = st.slider("🚌 Travel Time (1–4)", 1, 4, 1)
    studytime  = st.slider("📖 Study Time (1–4)", 1, 4, 2)
    failures   = st.slider("❌ Past Failures (0–4)", 0, 4, 0)
with col2:
    schoolsup = st.selectbox("🏫 School Support", [0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
    famsup    = st.selectbox("👪 Family Support", [0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
    paid      = st.selectbox("💰 Extra Paid Classes", [0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
with col3:
    activities = st.selectbox("⚽ Extracurricular", [0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
    nursery    = st.selectbox("🧒 Attended Nursery", [0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
    higher     = st.selectbox("🎯 Wants Higher Edu.", [0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
with col4:
    internet = st.selectbox("🌐 Internet at Home", [0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
    G1       = st.slider("📝 Period 1 Grade (0–20)", 0, 20, 10)
    G2       = st.slider("📝 Period 2 Grade (0–20)", 0, 20, 10)

# ── Lifestyle & Health ─────────────────────────────────────────
st.markdown('<div class="section-header">🎭 Lifestyle & Health</div>', unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)
with col1:
    romantic = st.selectbox("❤️ In a Relationship", [0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
    famrel   = st.slider("👨‍👩‍👧 Family Relations (1–5)", 1, 5, 3)
with col2:
    freetime = st.slider("⏰ Free Time (1–5)", 1, 5, 3)
    goout    = st.slider("🎉 Going Out (1–5)", 1, 5, 2)
with col3:
    Dalc = st.slider("🍺 Weekday Alcohol (1–5)", 1, 5, 1)
    Walc = st.slider("🍻 Weekend Alcohol (1–5)", 1, 5, 1)
with col4:
    health   = st.slider("❤️‍🩹 Health Status (1–5)", 1, 5, 3)
    absences = st.slider("🏃 Absences (0–93)", 0, 93, 4)

st.markdown("---")

# ── Predict ───────────────────────────────────────────────────
if st.button("🔮 Predict Final Grade", use_container_width=True):
    input_data = pd.DataFrame([[
        school, sex, age, address, famsize, Pstatus,
        Medu, Fedu, Mjob, Fjob, reason, guardian,
        traveltime, studytime, failures, schoolsup, famsup,
        paid, activities, nursery, higher, internet, romantic,
        famrel, freetime, goout, Dalc, Walc, health, absences,
        G1, G2
    ]], columns=[
        "school","sex","age","address","famsize","Pstatus",
        "Medu","Fedu","Mjob","Fjob","reason","guardian",
        "traveltime","studytime","failures","schoolsup","famsup",
        "paid","activities","nursery","higher","internet","romantic",
        "famrel","freetime","goout","Dalc","Walc","health","absences",
        "G1","G2"
    ])

    prediction = model.predict(input_data)[0]
    prediction = max(0, min(20, round(prediction, 1)))

    if prediction >= 14:
        grade_label = "Excellent"
        emoji = "🟢"
        color = "#48bb78"
    elif prediction >= 10:
        grade_label = "Pass"
        emoji = "🟡"
        color = "#ecc94b"
    else:
        grade_label = "At Risk"
        emoji = "🔴"
        color = "#fc8181"

    st.markdown(f"""
    <div class="result-box">
        <div style='color:#8892a4; font-size:0.85rem; letter-spacing:2px; text-transform:uppercase; margin-bottom:10px;'>Predicted Final Grade (G3)</div>
        <div class="grade-number">{prediction:.1f}<span style='font-size:2rem; color:#8892a4'> / 20</span></div>
        <div style='margin-top:15px;'>
            <span style='background:{color}; color:white; font-weight:700; font-size:1.1rem;
                         padding:8px 28px; border-radius:25px; letter-spacing:1px;'>
                {emoji} {grade_label}
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("📊 Grade Score", f"{prediction:.1f} / 20")
    col_b.metric("📈 Percentage", f"{prediction/20*100:.1f}%")
    col_c.metric("🏆 Performance", f"{emoji} {grade_label}")

    st.progress(int(prediction / 20 * 100))
    st.caption("Grade scale: 0–9 = Fail · 10–13 = Pass · 14–20 = Excellent")

st.markdown("---")
st.markdown("<div style='text-align:center; color:#4a5568; font-size:0.85rem;'>Model: XGBoost · UCI Student Performance Dataset · Built with Streamlit</div>", unsafe_allow_html=True)