import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from core.db_manager import Session, AlertLog

# 1. Page Configuration
st.set_page_config(page_title="Alert Intelligence", layout="wide", initial_sidebar_state="expanded")

# --- 2. UI UTILITIES (Neon & Glass Style) ---

def load_css(file_name):
    """Loads and injects custom CSS with UTF-8 support."""
    with open(file_name, encoding="utf-8") as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

def render_history_card(city, alert_type, severity, timestamp):
    """Renders a historical log card using the neon severity theme."""
    severity_map = {
        "Low": ("🟢", "sev-low"),
        "Medium": ("🟡", "sev-medium"),
        "High": ("🟠", "sev-high"),
        "Critical": ("🔴", "sev-critical"),
    }
    icon, css_class = severity_map.get(severity, ("⚡", "sev-low"))
    
    html = f"""
    <div class="custom-card" style="margin-bottom: 12px; border-left: 4px solid var(--{css_class});">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <div>
                <span style="font-size: 18px; font-weight: 700;">{icon} {alert_type}</span>
                <div style="font-size: 14px; color: rgba(255,255,255,0.6);">{city}</div>
            </div>
            <div style="text-align: right;">
                <div class="text-accent-{css_class}" style="font-size: 12px; font-weight: 600; text-transform: uppercase;">{severity}</div>
                <div style="font-size: 12px; color: rgba(255,255,255,0.4);">{timestamp}</div>
            </div>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

# --- 3. DATA ENGINE ---

load_css("assets/style.css")

# Fetch Logs from Database
session = Session()
query = session.query(AlertLog).order_by(AlertLog.timestamp.desc())
df = pd.read_sql(query.statement, session.bind)
session.close()

# Sidebar Management
with st.sidebar:
    st.markdown("### 🚨 Alert Controls")
    filter_city = st.text_input("Filter by City", "")
    filter_sev = st.multiselect("Filter Severity", ["Low", "Medium", "High", "Critical"], default=["Low", "Medium", "High", "Critical"])
    st.markdown("---")
    if st.button("🔄 Refresh Logs"):
        st.rerun()
    st.info("System tracking active for regional atmospheric patterns.")

# --- 4. DASHBOARD HEADER ---
st.markdown(f"## 🚨 Alert Intelligence & Security Log")
st.caption(f"System Operational | Real-time pattern analysis as of {datetime.now().strftime('%H:%M:%S')}")

st.markdown("---")

if not df.empty:
    # --- 5. ANALYTICS SUMMARY ---
    col1, col2, col3, col4 = st.columns(4)
    
    total_alerts = len(df)
    critical_count = len(df[df['severity'] == 'Critical'])
    high_count = len(df[df['severity'] == 'High'])
    
    with col1:
        st.metric("Total Logged Events", total_alerts)
    with col2:
        st.metric("Critical Breaches", critical_count, delta="Immediate Action" if critical_count > 0 else "Normal")
    with col3:
        st.metric("High Priority", high_count)
    with col4:
        st.metric("System Health", "98.4%", delta="Stable")

    st.markdown("<br>", unsafe_allow_html=True)

    # --- 6. VISUALIZATION LAYER ---
    col_chart, col_dist = st.columns([2, 1])
    
    with col_chart:
        st.markdown("### 📈 Incident Timeline")
        df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
        trend_df = df.groupby('hour').size().reset_index(name='count')
        
        fig_trend = px.line(trend_df, x='hour', y='count', markers=True, color_discrete_sequence=['#38BDF8'])
        fig_trend.update_layout(template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', 
                                plot_bgcolor='rgba(0,0,0,0)', height=300, margin=dict(l=0,r=0,t=20,b=0))
        st.plotly_chart(fig_trend, use_container_width=True)

    with col_dist:
        st.markdown("### 📊 Severity Distribution")
        # FIXED: color_discrete_map ensures hex colors match the severity levels
        fig_pie = px.pie(df, names='severity', hole=0.6,
                         color='severity',
                         color_discrete_map={
                             'Critical': '#EF4444', 
                             'High': '#F97316', 
                             'Medium': '#FBBF24', 
                             'Low': '#10B981'
                         })
        fig_pie.update_layout(template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', 
                              plot_bgcolor='rgba(0,0,0,0)', height=300, showlegend=False, margin=dict(l=0,r=0,t=20,b=0))
        st.plotly_chart(fig_pie, use_container_width=True)

    # --- 7. FILTERED HISTORICAL LOG ---
    st.markdown("### 📁 Historical Archive")
    
    filtered_df = df.copy()
    if filter_city:
        filtered_df = filtered_df[filtered_df['city'].str.contains(filter_city, case=False)]
    if filter_sev:
        filtered_df = filtered_df[filtered_df['severity'].isin(filter_sev)]

    if not filtered_df.empty:
        for _, row in filtered_df.head(15).iterrows():
            render_history_card(
                city=row['city'],
                alert_type=row['alert_type'],
                severity=row['severity'],
                timestamp=pd.to_datetime(row['timestamp']).strftime('%Y-%m-%d %H:%M')
            )
    else:
        st.warning("No records match the current filters.")
else:
    st.info("🌌 The Intelligence Log is currently empty. Logs will appear here once weather risks are detected.")