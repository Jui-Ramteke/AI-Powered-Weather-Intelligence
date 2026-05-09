import streamlit as st
from core.db_manager import Session, AlertLog

# 1. Page Configuration
st.set_page_config(page_title="System Configuration", layout="wide", initial_sidebar_state="expanded")

def load_css(file_name):
    with open(file_name, encoding="utf-8") as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

load_css("assets/style.css")

# --- Initialize Session State for Settings ---
if 'heat_threshold' not in st.session_state:
    st.session_state.heat_threshold = 35
if 'wind_threshold' not in st.session_state:
    st.session_state.wind_threshold = 25
if 'rain_threshold' not in st.session_state:
    st.session_state.rain_threshold = 5
if 'system_units' not in st.session_state:
    st.session_state.system_units = "Metric (°C, km/h)"

# --- 2. UI HEADER ---
st.markdown("## ⚙️ System Configuration")
st.caption("Adjust AI Engine parameters and core system behaviors.")
st.markdown("---")

col1, col2 = st.columns([1.5, 1])

with col1:
    # --- SECTION A: AI THRESHOLDS ---
    st.markdown("### 🧠 AI Threat Detection Thresholds")
    st.markdown("<p style='color: rgba(255,255,255,0.7); font-size: 14px;'>Adjust the limits that trigger High and Critical alerts across the platform.</p>", unsafe_allow_html=True)
    
    with st.form("threshold_form"):
        new_heat = st.slider("🔥 Heatwave Trigger (°C)", min_value=30, max_value=50, value=st.session_state.heat_threshold)
        new_wind = st.slider("💨 High Wind Trigger (km/h)", min_value=15, max_value=80, value=st.session_state.wind_threshold)
        new_rain = st.slider("💧 Heavy Rain Trigger (mm)", min_value=1, max_value=50, value=st.session_state.rain_threshold)
        
        submitted = st.form_submit_button("Update AI Parameters")
        
        if submitted:
            st.session_state.heat_threshold = new_heat
            st.session_state.wind_threshold = new_wind
            st.session_state.rain_threshold = new_rain
            st.success("✅ AI Logic Engine successfully recalibrated!")

    st.markdown("<br>", unsafe_allow_html=True)
    
    # --- SECTION B: PLATFORM PREFERENCES ---
    st.markdown("### 🖥️ Platform Preferences")
    with st.form("pref_form"):
        new_units = st.selectbox("Measurement System", ["Metric (°C, km/h, mm)", "Imperial (°F, mph, in)"], index=0 if "Metric" in st.session_state.system_units else 1)
        api_key = st.text_input("Custom OpenWeather API Key (Optional)", type="password", placeholder="Leave blank to use default Open-Meteo engine")
        
        pref_submit = st.form_submit_button("Save Preferences")
        if pref_submit:
            st.session_state.system_units = new_units
            st.success("✅ Preferences saved locally.")

with col2:
    # --- SECTION C: DATABASE MANAGEMENT ---
    st.markdown("### 🗄️ Database Management")
    st.markdown("""
    <div class="custom-card" style="border-left: 4px solid #EF4444;">
        <h4 style="color: #EF4444; margin-top: 0;">Danger Zone</h4>
        <p style="color: rgba(255,255,255,0.7); font-size: 14px;">Clearing the database will permanently delete all historical alert data and ruin your analytics.</p>
    </div>
    <br>
    """, unsafe_allow_html=True)
    
    if st.button("🗑️ Purge Historical Logs", type="primary"):
        try:
            db_session = Session()
            db_session.query(AlertLog).delete()
            db_session.commit()
            db_session.close()
            st.success("Database purged successfully. All history erased.")
        except Exception as e:
            st.error(f"Failed to purge database: {e}")
            
    st.markdown("---")
    st.markdown("### ℹ️ System Info")
    st.write("**Core Engine:** Open-Meteo V1")
    st.write("**Database:** SQLite3 / SQLAlchemy")
    st.write("**UI Framework:** Streamlit Glassmorphism")
    st.write("**Build Version:** 2.0.4 (Release Candidate)")