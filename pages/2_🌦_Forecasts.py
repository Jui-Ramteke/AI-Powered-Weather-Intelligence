import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
import requests

# Import AI Logic from your backend
from core.ai_engine import calculate_risk_score, get_ai_recommendations

# 1. Page Configuration
st.set_page_config(page_title="Forecast Intelligence", layout="wide", initial_sidebar_state="expanded")

# --- 2. UI UTILITIES ---
def load_css(file_name):
    with open(file_name, encoding="utf-8") as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

def render_forecast_card(day, temp_max, temp_min, condition, rain_prob):
    html = f"""
    <div class="custom-card" style="text-align: center; padding: 15px; margin: 5px; border: 1px solid rgba(56, 189, 248, 0.2);">
        <div style="color: rgba(255,255,255,0.7); font-size: 14px; margin-bottom: 8px;">{day}</div>
        <div style="font-size: 22px; font-weight: 700; color: #FFFFFF;">{temp_max}°</div>
        <div style="font-size: 14px; color: #38BDF8; margin-bottom: 10px;">{temp_min}°</div>
        <div style="font-size: 12px; color: #60A5FA;">💧 {rain_prob}%</div>
        <div style="font-size: 11px; margin-top: 5px; color: rgba(255,255,255,0.6);">{condition}</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

# --- 3. DATA ENGINE & SIDEBAR ---
load_css("assets/style.css")

with st.sidebar:
    st.markdown("### 🔍 Forecast Controls")
    with st.form("search_form"):
        target_city = st.text_input("Change Location", "Chandrapur")
        submitted = st.form_submit_button("Analyze Forecast")
    st.markdown("---")
    st.info("Switch between tabs to view different meteorological perspectives.")

# --- 4. FIXED API FETCHING ---
geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={target_city}&count=1&language=en&format=json"

try:
    geo_resp = requests.get(geo_url, timeout=10)
    geo_resp.raise_for_status() 
    geo_data = geo_resp.json()

    if geo_data.get('results'):
        res = geo_data['results'][0]
        lat, lon = res['latitude'], res['longitude']
        state = res.get('admin1', '')
        display_name = f"{res['name']}, {state}" if state else res['name']

        # Parameters corrected for Cloud Cover
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m,precipitation_probability,cloud_cover&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code&timezone=auto"
        
        weather_resp = requests.get(weather_url, timeout=10)
        weather_resp.raise_for_status()
        data = weather_resp.json()

        if 'daily' in data:
            st.markdown(f"## 🌦 {display_name} Predictive Analytics")
            st.caption(f"Comprehensive multi-layer forecast for {datetime.now().strftime('%d %B, %Y')}")

            # --- 5. TABBED ANALYTICS SYSTEM ---
            # Using Tabs to separate chart styles for better understanding
            tab1, tab2, tab3 = st.tabs(["🌡️ Temperature Range", "🌧️ Precipitation Probability", "☁️ Atmospheric Data"])

            with tab1:
                # STYLE: Range Spline Chart (Shows the gap between High and Low)
                fig_temp = go.Figure()
                # Shaded Range Area
                fig_temp.add_trace(go.Scatter(
                    x=data['daily']['time'] + data['daily']['time'][::-1],
                    y=data['daily']['temperature_2m_max'] + data['daily']['temperature_2m_min'][::-1],
                    fill='toself',
                    fillcolor='rgba(56, 189, 248, 0.1)',
                    line_color='rgba(255,255,255,0)',
                    name='Temp Range',
                    hoverinfo='skip'
                ))
                # Day High Line
                fig_temp.add_trace(go.Scatter(
                    x=data['daily']['time'], y=data['daily']['temperature_2m_max'],
                    name="Day High", line=dict(color='#EF4444', width=3, shape='spline')
                ))
                # Night Low Line
                fig_temp.add_trace(go.Scatter(
                    x=data['daily']['time'], y=data['daily']['temperature_2m_min'],
                    name="Night Low", line=dict(color='#3B82F6', width=3, shape='spline')
                ))
                fig_temp.update_layout(template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', height=400, margin=dict(l=0,r=0,t=20,b=0))
                st.plotly_chart(fig_temp, use_container_width=True)

            with tab2:
                # STYLE: Gradient Area Chart for Rain
                fig_rain = go.Figure()
                fig_rain.add_trace(go.Scatter(
                    x=data['daily']['time'], y=data['daily']['precipitation_probability_max'],
                    fill='tozeroy', name="Rain Chance",
                    line=dict(color='#22D3EE', width=3, shape='spline'),
                    fillcolor='rgba(34, 211, 238, 0.2)'
                ))
                fig_rain.update_layout(template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', height=400, yaxis=dict(range=[0, 100]), margin=dict(l=0,r=0,t=20,b=0))
                st.plotly_chart(fig_rain, use_container_width=True)

            with tab3:
                # STYLE: Cloud Cover Comparison
                fig_cloud = go.Figure()
                fig_cloud.add_trace(go.Scatter(
                    x=data['hourly']['time'][:168:12], y=data['hourly']['cloud_cover'][:168:12],
                    mode='lines+markers', name="Cloud Cover %",
                    line=dict(color='#8B5CF6', width=2, dash='dot'),
                    marker=dict(size=8, color='#8B5CF6')
                ))
                fig_cloud.update_layout(template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', height=400, margin=dict(l=0,r=0,t=20,b=0))
                st.plotly_chart(fig_cloud, use_container_width=True)

            # --- 6. 7-DAY GRID ---
            st.markdown("### 📅 Weekly Timeline")
            cols = st.columns(7)
            weather_desc = {0: "Clear", 1: "Mostly Clear", 3: "Cloudy", 63: "Rain", 95: "Storm"}

            for i in range(7):
                with cols[i]:
                    date_obj = datetime.strptime(data['daily']['time'][i], '%Y-%m-%d')
                    render_forecast_card(date_obj.strftime('%a'), data['daily']['temperature_2m_max'][i], data['daily']['temperature_2m_min'][i], weather_desc.get(data['daily']['weather_code'][i], "Stable"), data['daily']['precipitation_probability_max'][i])

            # --- 7. AI & HOURLY ---
            st.markdown("<br>", unsafe_allow_html=True)
            col_ai, col_hourly = st.columns([1, 1.5])
            with col_ai:
                st.markdown("### 🤖 AI Forecast Insights")
                risk_score = calculate_risk_score(data['daily']['temperature_2m_max'][0], 50, 15, data['daily']['precipitation_probability_max'][0])
                st.markdown(f"""<div class="custom-card" style="border-left: 5px solid #38BDF8;"><div style="font-size: 42px; font-weight: 800; color: #38BDF8;">{risk_score}/100</div></div>""", unsafe_allow_html=True)
                for rec in get_ai_recommendations(data['daily']['temperature_2m_max'][0], data['daily']['precipitation_probability_max'][0], 15):
                    st.write(rec)

            with col_hourly:
                st.markdown("### ⏰ Next 24 Hours")
                hourly_df = pd.DataFrame({"Time": [t.split("T")[1] for t in data['hourly']['time'][:24]], "Temp (°C)": data['hourly']['temperature_2m'][:24], "Rain (%)": data['hourly']['precipitation_probability'][:24]})
                st.dataframe(hourly_df, use_container_width=True, hide_index=True, column_config={"Rain (%)": st.column_config.ProgressColumn(format="%d%%", min_value=0, max_value=100)})
        else:
            st.error("📡 API Error: Data format unrecognized.")
    else:
        st.warning(f"📍 City '{target_city}' not found.")

except requests.exceptions.RequestException as e:
    st.error(f"🌐 Connection Error: {e}")