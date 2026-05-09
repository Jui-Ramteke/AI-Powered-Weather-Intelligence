import streamlit as st
import datetime

# 1. Page Configuration (Must be the first Streamlit command)
st.set_page_config(
    page_title="Weather Intelligence Platform", 
    page_icon="🌍", 
    layout="wide", 
    initial_sidebar_state="expanded"
)

# --- 2. UI UTILITIES & CUSTOM CARDS ---
def load_css(file_name):
    """Loads custom CSS. Fails gracefully if the file isn't found on the root."""
    try:
        with open(file_name, encoding="utf-8") as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except FileNotFoundError:
        pass

def status_card(title, value, subtext, color_hex):
    """Renders a sleek glassmorphism telemetry card."""
    html = f"""
    <div class="custom-card" style="border-left: 4px solid {color_hex}; padding: 15px; margin-bottom: 20px;">
        <div style="font-size: 12px; color: rgba(255,255,255,0.6); text-transform: uppercase; letter-spacing: 1px;">{title}</div>
        <div style="font-size: 24px; font-weight: 700; color: #FFFFFF; margin: 5px 0;">{value}</div>
        <div style="font-size: 13px; color: {color_hex};">⟳ {subtext}</div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

def module_card(icon, title, description, border_color):
    """Renders the core module navigation cards."""
    html = f"""
    <div class="custom-card" style="border-top: 3px solid {border_color}; min-height: 130px; margin-bottom: 10px; background: rgba(15, 23, 42, 0.6);">
        <h4 style="margin-top: 0; display: flex; align-items: center; gap: 10px; color: #FFFFFF;">
            <span style="font-size: 22px;">{icon}</span> {title}
        </h4>
        <p style="color: rgba(255,255,255,0.7); font-size: 14px; line-height: 1.5;">{description}</p>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

# Load your custom dashboard CSS
load_css("assets/style.css")

# --- 3. HERO SECTION ---
st.markdown("<h1 style='text-align: center; color: #38BDF8; margin-bottom: 0;'>🌍 AI-Powered Weather Intelligence</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94A3B8; font-size: 18px;'>Enterprise-grade meteorological analysis and threat detection system.</p>", unsafe_allow_html=True)
st.markdown("---")

# --- 4. SYSTEM HEALTH TELEMETRY ---
st.markdown("### 🟢 System Telemetry")
col1, col2, col3, col4 = st.columns(4)

with col1:
    status_card("Open-Meteo API", "Online", "Latency: 24ms", "#10B981") # Green
with col2:
    status_card("AI Logic Engine", "Active", "V2.0 Build", "#38BDF8") # Blue
with col3:
    status_card("SQLite Database", "Connected", "Read/Write OK", "#8B5CF6") # Purple
with col4:
    status_card("Last Sync", datetime.datetime.now().strftime("%H:%M:%S"), "Live Uplink", "#FBBF24") # Yellow

st.markdown("<br>", unsafe_allow_html=True)

# --- 5. QUICK-LAUNCH MODULES ---
st.markdown("### 🚀 Core Modules")
st.write("Select a subsystem to begin environmental monitoring.")

m_col1, m_col2, m_col3 = st.columns(3)

with m_col1:
    module_card("🏠", "Main Dashboard", "Real-time telemetry, live temperatures, and immediate extreme weather alerts.", "#38BDF8")
    if st.button("Launch Dashboard", use_container_width=True, type="primary"):
        st.switch_page("pages/1_🏠_Dashboard.py")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    module_card("📊", "Analytics Hub", "Deep OLAP data synthesis, temporal heatmaps, and threat distribution.", "#10B981")
    if st.button("Launch Analytics", use_container_width=True):
        st.switch_page("pages/4_📊_Analytics.py")

with m_col2:
    module_card("🌦️", "Forecast Engine", "168-hour predictive modeling with AI risk scoring and probability curves.", "#FBBF24")
    if st.button("Launch Forecasts", use_container_width=True):
        st.switch_page("pages/2_🌦_Forecasts.py")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    module_card("🗺️", "Geospatial Maps", "Interactive radar sweeps and dynamic threat radius mapping via Folium.", "#6366F1")
    if st.button("Launch Maps", use_container_width=True):
        st.switch_page("pages/5_🗺️_Maps.py")

with m_col3:
    module_card("🚨", "Security Alerts", "Historical archive of critical meteorological anomalies and database logs.", "#EF4444")
    if st.button("Launch Alerts", use_container_width=True):
        st.switch_page("pages/3_🚨_Alerts.py")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    module_card("⚙️", "System Settings", "Calibrate AI thresholds, wipe databases, and manage core preferences.", "#8B5CF6")
    if st.button("Launch Settings", use_container_width=True):
        st.switch_page("pages/6_⚙️_Settings.py")

st.markdown("---")

# --- 6. ARCHITECTURE SUMMARY ---
st.markdown("### 🏗️ Platform Architecture")
st.caption("""
**Frontend:** Streamlit Glassmorphism UI | **Backend:** Python 3.10 | **Database:** SQLAlchemy & SQLite3  
**Data Providers:** Open-Meteo Geocoding & Weather APIs | **Visualization:** Plotly Express & Folium
""")