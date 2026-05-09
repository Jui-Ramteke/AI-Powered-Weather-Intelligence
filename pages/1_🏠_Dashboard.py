import streamlit as st
import datetime
from dotenv import load_dotenv
import os

# 1. IMPORT LOGGING FUNCTION
from core.api_client import get_weather_data
from core.db_manager import log_alert

st.set_page_config(page_title="Dashboard", layout="wide", initial_sidebar_state="expanded")

# --- 2. UI UTILITIES ---

def load_css(file_name):
    with open(file_name, encoding="utf-8") as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

def get_time_greeting():
    now = datetime.datetime.now()
    hour = now.hour
    if 5 <= hour < 12: return "Good Morning"
    elif 12 <= hour < 17: return "Good Afternoon"
    elif 17 <= hour < 21: return "Good Evening"
    else: return "Good Night"

def feels_like_delta_text(text):
    st.markdown(f'<div class="feels-like-delta">{text}</div>', unsafe_allow_html=True)

def custom_metric_card(title, value, condition_text, condition_color_class):
    html = f"""
    <div class="custom-card metric-container">
        <div class="stMetricLabel"><p>{title}</p></div>
        <div class="stMetricValue"><div>{value}</div></div>
        <div class="main-condition-text text-accent-{condition_color_class}">{condition_text}</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def custom_alert_card(title, value, severity):
    severity_map = {
        "Low": ("🟢", "sev-low", ""),
        "Medium": ("🟡", "sev-medium", ""),
        "High": ("🟠", "sev-high", "pulse-glow-high"),
        "Critical": ("🔴", "sev-critical", "pulse-glow-critical"),
    }
    icon, css_class, pulse = severity_map.get(severity, ("⚡", "sev-low", ""))
    html = f"""
    <div class="custom-card neon-alert-card glowing-border glowing-border-{css_class} {pulse}">
        <div class="card-header">
            {icon} <span class="card-title text-accent-{css_class}">{title}</span>
        </div>
        <div class="card-value text-{css_class}">{value}</div>
        <div class="card-severity text-accent-{css_class}">{severity} Severity</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

# --- 3. MAIN EXECUTION ---

load_css("assets/style.css")
load_dotenv()

col_date, col_search = st.columns([1, 1])
with col_date:
    st.markdown(f"### {get_time_greeting()}")
    st.caption(f"Today is {datetime.datetime.now().strftime('%A, %d %b, %Y')}")

with col_search:
    target_city = st.text_input("🔍 Search your location", "Chandrapur")

st.markdown("---")

weather = get_weather_data(target_city)

if weather:
    left_col, right_col = st.columns([1.2, 2])

    with left_col:
        condition_accent = "rain-blue" if weather['rain'] > 0 else "neon-blue"
        condition_label = "🌧️ Rain Detected" if weather['rain'] > 0 else "☀️ Clear Skies"
        
        custom_metric_card("Current Temperature", f"{weather['temp']}°C", condition_label, condition_accent)
        feels_like_delta_text(f"Feels like {weather['feels_like']}°C &nbsp; | &nbsp; ⬆️ High: {weather['temp_max']}°C")
        
        st.subheader("Saved Locations")
        with st.expander("📍 Nagpur, Maharashtra", expanded=True):
            st.metric("Temperature", "32°C", "Sunny")

    with right_col:
        st.subheader(f"Today's Highlight in {weather['city']}")
        h_col1, h_col2 = st.columns(2)
        with h_col1:
            st.metric(label="💨 Wind Status", value=f"{weather['wind']} km/h")
            st.metric(label="☀️ UV Index", value="4 UV", delta="Moderate", delta_color="off")
        with h_col2:
            hum_delta = "High" if weather['humidity'] > 80 else "Normal"
            st.metric(label="💧 Humidity", value=f"{weather['humidity']}%", delta=hum_delta, delta_color="inverse")
            st.metric(label="👁️ Visibility", value="10 km")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # --- 🚨 UPDATED ALERT ENGINE WITH LOGGING ---
        st.subheader("🚨 Extreme Alerts")
        a_col1, a_col2 = st.columns(2)
        
        with a_col1:
            if weather['rain'] > 0:
                custom_alert_card("Rain Alert", f"{weather['rain']}mm detected", "Critical")
                log_alert(weather['city'], "Rain Alert", "Critical") # LOG TO DB
            else:
                custom_alert_card("Rain Monitor", "No precipitation", "Low")
                
            wind_sev = "High" if weather['wind'] > 25 else "Low"
            if wind_sev == "High":
                log_alert(weather['city'], "High Winds", "High") # LOG TO DB
            custom_alert_card("Wind Speed", f"{weather['wind']} km/h", wind_sev)

        with a_col2:
            if weather['temp_max'] > 40:
                temp_sev = "Critical"
                log_alert(weather['city'], "Extreme Heatwave", "Critical") # LOG TO DB
            elif weather['temp_max'] > 35:
                temp_sev = "High"
                log_alert(weather['city'], "High Temperature", "High") # LOG TO DB
            else:
                temp_sev = "Low"
            
            custom_alert_card("Heatwave Risk", f"Peak: {weather['temp_max']}°C", temp_sev)
            custom_alert_card("UV Alert", "Index is safe", "Low")
else:
    st.error(f"⚠️ City '{target_city}' not found.")