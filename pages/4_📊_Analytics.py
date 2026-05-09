import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import requests
from fpdf import FPDF
from core.db_manager import Session, AlertLog

# 1. Page Configuration
st.set_page_config(page_title="Analytics & Reporting", layout="wide", initial_sidebar_state="expanded")

# --- 2. UI UTILITIES ---
def load_css(file_name):
    """Loads custom CSS for glassmorphism and neon effects."""
    try:
        with open(file_name, encoding="utf-8") as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
    except:
        pass

load_css("assets/style.css")

# --- 3. PDF GENERATION ENGINE ---
class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.set_text_color(56, 189, 248) # Neon Blue
        self.cell(0, 10, 'Weather Intelligence Platform - Official Report', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def create_pdf(df, report_type):
    """Generates a formatted PDF from database alerts using fpdf2 byte handling."""
    pdf = PDFReport()
    pdf.add_page()
    
    pdf.set_font('Arial', 'B', 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, f'Report Type: {report_type}', 0, 1)
    pdf.cell(0, 10, f'Generated On: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}', 0, 1)
    pdf.ln(10)
    
    # Table Header
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(40, 10, 'Timestamp', 1)
    pdf.cell(40, 10, 'City', 1)
    pdf.cell(60, 10, 'Alert Type', 1)
    pdf.cell(40, 10, 'Severity', 1)
    pdf.ln()
    
    # Table Content
    pdf.set_font('Arial', '', 9)
    for i, row in df.head(30).iterrows():
        pdf.cell(40, 10, str(row['timestamp'])[:16], 1)
        pdf.cell(40, 10, str(row['city'])[:15], 1)
        pdf.cell(60, 10, str(row['alert_type'])[:25], 1)
        pdf.cell(40, 10, str(row['severity']), 1)
        pdf.ln()
        
    # Return as raw bytes for Streamlit download button
    return bytes(pdf.output())

# --- 4. DATA AGGREGATION (DATABASE) ---
session = Session()
df_alerts = pd.read_sql(session.query(AlertLog).statement, session.bind)
session.close()

# Sidebar Settings
with st.sidebar:
    st.markdown("### 📊 Report Settings")
    target_city = st.text_input("Report Target City", "Chandrapur")
    st.info("Analytics engine synthesizes historical logs with real-time predictive models.")

# --- 5. HEADER ---
st.markdown("## 📊 Forecast Snapshot & Reporting")
st.caption(f"Advanced telemetry synthesis for {target_city} | System Version 2.0.4")
st.markdown("---")

# --- 6. HYBRID SNAPSHOT GRAPH (Reference Photo Style) ---
try:
    # API Fetching for the hybrid chart
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={target_city}&count=1&format=json"
    geo_data = requests.get(geo_url).json()
    lat, lon = geo_data['results'][0]['latitude'], geo_data['results'][0]['longitude']
    
    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=precipitation_probability,wind_speed_10m,wind_gusts_10m&timezone=auto"
    w_data = requests.get(weather_url).json()
    
    # Time intervals matching reference image image_775030_2.jpg
    intervals = [0, 6, 12, 18, 24, 48, 72]
    x_labels = ["0hrs", "6hrs", "12hrs", "18hrs", "24hrs", "48hrs", "72hrs"]
    
    incidents = [w_data['hourly']['precipitation_probability'][i] for i in intervals]
    wind_speeds = [w_data['hourly']['wind_speed_10m'][i] for i in intervals]
    gusts = [w_data['hourly']['wind_gusts_10m'][i] for i in intervals]

    st.markdown("### 📈 Forecast Snapshot: Incident vs Wind/Gust")
    fig = go.Figure()

    # Bar Component (Incidents/Rain Probability)
    fig.add_trace(go.Bar(
        x=x_labels, y=incidents, name="Incident (Rain %)",
        marker_color='#6366F1', width=0.15, yaxis='y1'
    ))

    # Line Component (Wind Speed)
    fig.add_trace(go.Scatter(
        x=x_labels, y=wind_speeds, name="Wind Speed",
        mode='lines+markers', line=dict(color='#84CC16', width=3, shape='spline'),
        marker=dict(size=8), yaxis='y2'
    ))

    # Dot-Line Component (Gusts)
    fig.add_trace(go.Scatter(
        x=x_labels, y=gusts, name="Gust",
        mode='lines', line=dict(color='#F59E0B', width=2, shape='spline', dash='dot'),
        yaxis='y2'
    ))

    fig.update_layout(
        template="plotly_dark", paper_bgcolor='#1E293B', plot_bgcolor='#1E293B',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        yaxis=dict(showgrid=False, showticklabels=False, range=[0, 100]),
        yaxis2=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', overlaying='y', side='right'),
        height=350, margin=dict(l=20, r=20, t=40, b=20)
    )
    st.plotly_chart(fig, use_container_width=True)

except Exception as e:
    st.warning(f"Telemetry uplink failed for {target_city}. Graphical snapshot restricted.")

st.markdown("<br>", unsafe_allow_html=True)

# --- 7. DOCUMENT GENERATION CENTER (With Unique Key Fixes) ---
st.markdown("### 🗄️ Document Generation Center")
st.write("Generate and export standardized reports for regional monitoring.")

report_col1, report_col2, report_col3 = st.columns(3)

with report_col1:
    st.markdown('<div class="custom-card" style="border-top: 3px solid #10B981; min-height: 150px;">'
                '<h4>✅ Alert Reports (CSV)</h4>'
                '<p style="font-size: 13px; color: #94A3B8;">Raw database extract of all historical alerts.</p></div>', unsafe_allow_html=True)
    if not df_alerts.empty:
        csv_alerts = df_alerts.to_csv(index=False).encode('utf-8')
        st.download_button("📥 Download CSV", data=csv_alerts, file_name=f"Alert_Report_{datetime.now().date()}.csv", key="btn_csv_alerts", use_container_width=True)
    else:
        st.button("No Data Available", disabled=True, key="btn_no_data_1", use_container_width=True)

with report_col2:
    st.markdown('<div class="custom-card" style="border-top: 3px solid #38BDF8; min-height: 150px;">'
                '<h4>✅ Weather Summary (PDF)</h4>'
                '<p style="font-size: 13px; color: #94A3B8;">Formatted executive summary of recent threats.</p></div>', unsafe_allow_html=True)
    if not df_alerts.empty:
        pdf_bytes = create_pdf(df_alerts, "Executive Weather & Alert Summary")
        st.download_button("📄 Download PDF Report", data=pdf_bytes, file_name=f"Weather_Summary_{datetime.now().date()}.pdf", key="btn_pdf_summary", use_container_width=True)
    else:
        st.button("No Data Available", disabled=True, key="btn_no_data_2", use_container_width=True)

with report_col3:
    st.markdown('<div class="custom-card" style="border-top: 3px solid #FBBF24; min-height: 150px;">'
                '<h4>✅ Daily Forecast (CSV)</h4>'
                '<p style="font-size: 13px; color: #94A3B8;">Export today\'s timeline data and probabilities.</p></div>', unsafe_allow_html=True)
    try:
        df_forecast = pd.DataFrame({"Time": x_labels, "Rain%": incidents, "Wind": wind_speeds, "Gust": gusts})
        csv_forecast = df_forecast.to_csv(index=False).encode('utf-8')
        st.download_button("📥 Download Forecast CSV", data=csv_forecast, file_name=f"Daily_Forecast_{target_city}.csv", key="btn_csv_forecast", use_container_width=True)
    except:
        st.button("Data Unavailable", disabled=True, key="btn_no_data_3", use_container_width=True)

# --- 8. DEEP ANALYTICS TABS (With Pandas Naming Fix) ---
st.markdown("<br>", unsafe_allow_html=True)
tab_geo, tab_raw = st.tabs(["🌍 Regional Risk Distribution", "🗄️ Master Database Archive"])

with tab_geo:
    if not df_alerts.empty:
        # Prepare the data with the new Pandas 'count' naming convention
        city_counts = df_alerts['city'].value_counts().reset_index()
        
        fig_bar = px.bar(
            city_counts, 
            x='city',       # The names of the regions
            y='count',      # The volume of alerts
            color='city', 
            template="plotly_dark",
            labels={'city': 'Region', 'count': 'Alert Count'},
            title="Geospatial Threat Frequency"
        )
        
        fig_bar.update_layout(showlegend=False, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_bar, use_container_width=True)
    else:
        st.info("📊 Insufficient data for regional synthesis. Log alerts on the dashboard to populate this matrix.")

with tab_raw:
    if not df_alerts.empty:
        st.dataframe(df_alerts.sort_values(by='timestamp', ascending=False), use_container_width=True, hide_index=True)
    else:
        st.info("Database is currently empty.")