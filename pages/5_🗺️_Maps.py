import streamlit as st
import folium
from folium.features import DivIcon
from streamlit_folium import st_folium
import requests
from datetime import datetime
from core.ai_engine import calculate_risk_score

st.set_page_config(page_title="Geospatial Intelligence", layout="wide", initial_sidebar_state="expanded")

# --- 1. UI & SYMBOL UTILITIES ---
def load_css(file_name):
    try:
        with open(file_name, encoding="utf-8") as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except: pass

# Mapping Open-Meteo codes to symbols and glow colors
def get_weather_symbol(code):
    symbols = {
        0: ("☀️", "#FBBF24"), # Clear
        1: ("🌤️", "#FBBF24"), # Mostly Clear
        2: ("⛅", "#94A3B8"), # Partly Cloudy
        3: ("☁️", "#64748B"), # Cloudy
        61: ("🌧️", "#38BDF8"), # Rain
        63: ("🌧️", "#38BDF8"),
        95: ("⛈️", "#EF4444"), # Storm
    }
    return symbols.get(code, ("🌍", "#38BDF8"))

load_css("assets/style.css")

# --- 2. SIDEBAR ---
with st.sidebar:
    st.markdown("### 🗺️ Radar Controls")
    with st.form("map_search_form"):
        target_city = st.text_input("Target Location", "Chandrapur")
        submitted = st.form_submit_button("Scan Region")

# --- 3. DATA & MAPPING LOGIC ---
geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={target_city}&count=1&language=en&format=json"

try:
    geo_resp = requests.get(geo_url, timeout=10)
    geo_data = geo_resp.json()

    if geo_data.get('results'):
        res = geo_data['results'][0]
        lat, lon = res['latitude'], res['longitude']
        
        # Fetch current weather including the WMO code for symbols
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,weather_code&timezone=auto"
        w_data = requests.get(weather_url).json()['current']
        
        symbol, glow_color = get_weather_symbol(w_data['weather_code'])

        st.markdown(f"## 🗺️ Geospatial Intelligence: {res['name']}")
        
        # --- 4. THE FOLIUM MAP WITH SYMBOLS ---
        # Using OpenStreetMap for better symbol visibility
        m = folium.Map(location=[lat, lon], zoom_start=11, tiles="OpenStreetMap")

        # CREATE THE CUSTOM WEATHER SYMBOL MARKER
        icon_html = f"""
            <div style="
                font-size: 40px; 
                text-shadow: 0 0 15px {glow_color};
                display: flex;
                justify-content: center;
                align-items: center;
                width: 60px;
                height: 60px;
            ">
                {symbol}
            </div>
        """

        folium.Marker(
            [lat, lon],
            icon=DivIcon(
                icon_size=(60, 60),
                icon_anchor=(30, 30),
                html=icon_html,
            ),
            tooltip=f"{res['name']}: {w_data['temperature_2m']}°C"
        ).add_to(m)

        # Add the Radar Radius
        folium.Circle(
            location=[lat, lon],
            radius=10000,
            color=glow_color,
            fill=True,
            fill_opacity=0.1,
            weight=1
        ).add_to(m)

        st_folium(m, width="100%", height=500)
    else:
        st.warning("City not found.")
except Exception as e:
    st.error(f"Uplink Error: {e}")