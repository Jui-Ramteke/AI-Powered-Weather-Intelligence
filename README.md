# 🌍 AI-Powered Weather Intelligence Platform

This project is a sophisticated **AI-Powered Weather Intelligence Platform**, developed as a final-year Computer Science Engineering capstone. It transforms raw meteorological data into a high-fidelity command center, utilizing real-time telemetry, predictive AI scoring, and geospatial mapping to identify and log atmospheric anomalies.

---

### 🛠️ Project Overview
This platform is an enterprise-grade solution designed to monitor, analyze, and predict meteorological events. Unlike standard weather apps, this system utilizes a custom **AI Logic Engine** to calculate risk scores and generate automated security alerts. It provides a full-stack experience featuring real-time data streaming, database persistence, and professional-grade document generation.

### ⚠️ Problem Statement
Standard meteorological tools often provide raw data without context, making it difficult for stakeholders to identify immediate threats like localized heatwaves, sudden precipitation, or dangerous wind gusts. There is a lack of integrated systems that combine live monitoring with a permanent historical audit trail for disaster management and urban planning.

### 🏭 Industry Relevance
*   **Disaster Management:** Real-time logging of "Critical" alerts allows for faster emergency response.
*   **Agriculture:** High-accuracy humidity and rain monitoring assist in precision farming.
*   **Smart Cities:** Geospatial threat distribution helps urban planners understand climate impact on specific city sectors.

---

### ✨ Core Features
*   **Unified Command Center:** A sleek "Neon UI" landing page with system health telemetry.
*   **AI Threat Detection:** Automated alerts for rain, heatwaves, and wind thresholds.
*   **Predictive Analytics:** 7-day predictive modeling with interactive multi-layer charts.
*   **Geospatial Intelligence:** Interactive radar sweeps with localized weather symbol overlays.
*   **Enterprise Reporting:** On-demand generation of professional **PDF reports** and **CSV exports**.
*   **Data Persistence:** A robust SQLite backend that logs every atmospheric breach for historical analysis.

---

### 💻 Tech Stack
*   **Frontend:** Streamlit (Glassmorphism UI/UX)
*   **Backend:** Python 3.10+
*   **Database:** SQLite3 with SQLAlchemy ORM
*   **APIs:** Open-Meteo (Geocoding & Forecast)
*   **Visualizations:** Plotly Graph Objects & Folium
*   **Reporting:** FPDF2 Engine

---

### 📂 Folder Structure

```text
Weather-Intelligence-Platform/
├── app.py                      # Main landing page & routing
├── core/
│   ├── ai_engine.py            # Logic for risk scoring
│   ├── api_client.py           # Meteorological data uplink
│   └── db_manager.py           # SQLAlchemy database configuration
├── pages/
│   ├── 1_🏠_Dashboard.py        # Real-time monitoring
│   ├── 2_🌦_Forecasts.py        # Predictive analytics
│   ├── 3_🚨_Alerts.py           # Historical security log
│   ├── 4_📊_Analytics.py        # Reporting & Snapshot engine
│   ├── 5_🗺️_Maps.py             # Geospatial radar
│   └── 6_⚙️_Settings.py         # System configuration
├── assets/
│   └── style.css               # Custom Glassmorphism styling
├── images/                     # System screenshots
└── weather_data.db             # Local SQLite database
```
🚀 How to Run
Clone the Repository:

Bash

git clone https://github.com/Jui-Ramteke/AI-Powered-Weather-Intelligence.git

cd AI-Powered-Weather-Intelligence

Install Dependencies:

Bash
    pip install streamlit pandas requests folium streamlit-folium plotly sqlalchemy fpdf2
    ```

3.  **Execute Platform:**
    
```bash
    streamlit run app.py
```

### 🖼️ Screenshots & Sample Output

| **1. Command Center Overview** | **2. Real-Time Dashboard** |
| :---: | :---: |
| <img src="images/1.png" width="400"/> | <img src="images/2.png" width="400"/> |
| *System health and module navigation* | *Live telemetry and AI alert cards* |

| **3. Predictive Analytics** | **4. Alert Security Log** |
| :---: | :---: |
| <img src="images/3.png" width="400"/> | <img src="images/4.png" width="400"/> |
| *7-day trendlines and AI insights* | *Historical audit trail of weather breaches* |

| **5. Reporting Hub** | **6. CSV Alert Export** |
| :---: | :---: |
| <img src="images/5.png" width="400"/> | <img src="images/6.png" width="400"/> |
| *Incident vs. Wind hybrid telemetry* | *Raw database extract for spreadsheet analysis* |

| **7. Professional PDF Report** | **8. Daily Forecast CSV** |
| :---: | :---: |
| <img src="images/7.png" width="400"/> | <img src="images/8.png" width="400"/> |
| *Automated executive summary document* | *Exportable predictive timeline data* |

| **9. Master Database Archive** | **10. System Configuration** |
| :---: | :---: |
| <img src="images/9.png" width="400"/> | <img src="images/10.png" width="400"/> |
| *Direct view of the SQL persistence layer* | *AI threshold and API calibration* |

---

### 🎓 Learning Outcomes
*   **Full-Stack Integration:** Bridging live REST APIs with a persistent SQL database.
*   **Data Visualization:** Mastering Plotly and Folium for complex meteorological data representation.
*   **Enterprise Logic:** Developing an AI risk scoring engine based on environmental variables.
*   **UI/UX Design:** Implementing custom CSS and glassmorphism in a Streamlit environment.

---

👨‍💻 Author Jui Ramteke

Email: juiramteke20@gmail.com

GitHub: https://github.com/Jui-Ramteke

LinkedIn: https://www.linkedin.com/in/jui-ramteke/

Instagram: https://www.instagram.com/jui_ramteke_/
