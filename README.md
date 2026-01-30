# geo_risk_ai
🌍 Landslide Risk Intelligence System
AI-Powered District-Level Disaster Monitoring Dashboard

Real-time landslide risk prediction using Machine Learning + Environmental Data APIs
Built for proactive disaster management & district-level governance.

🚨 Problem Statement

Landslides in hilly regions like Manipur cause:

Loss of lives

Infrastructure damage

Road blockages

Economic disruption

Current systems are reactive.

We built a predictive AI-based monitoring dashboard that enables authorities to monitor risk at the district and grid level.

💡 Our Solution

An AI-powered web dashboard that:

Predicts landslide probability using ML

Uses live environmental data (rainfall, soil, slope, etc.)

Divides districts into geo-grid cells

Displays risk levels for each cell

Enables district-level monitoring

Supports data export for authorities

🧠 How It Works

1️⃣ User selects a district
2️⃣ System divides district into multiple geo-cells
3️⃣ For each cell:

Fetches environmental parameters (Free APIs)

Runs trained ML model
4️⃣ Outputs:

Risk Level (Low / Medium / High)

Probability %

Environmental breakdown

🏗️ System Architecture
User (Dashboard)
        ↓
Streamlit Frontend
        ↓
Landslide Core Engine
        ↓
Live Environmental APIs + ML Model
        ↓
Risk Prediction Output

📊 Features

✅ District-level monitoring
✅ Geo-grid based prediction
✅ Machine Learning (XGBoost / Sklearn)
✅ Real-time environmental integration
✅ CSV export for authorities
✅ Clean Owner Dashboard UI
✅ Scalable architecture

🧪 Machine Learning Model

Algorithm: XGBoost / Ensemble Model

Model Serialization: Joblib

Features:

Rainfall

Soil Saturation

Slope Angle

Vegetation Cover

Earthquake Activity

Proximity to Water

Soil Type

🛠️ Tech Stack

Python

Streamlit

XGBoost

Scikit-learn

Pandas

NumPy

Plotly

Joblib

Requests (API Integration)

📂 Project Structure
ML_APP/
│
├── streamlit_app.py        # Frontend Dashboard
├── landslide_core.py       # ML + API logic
├── model_package/          # Trained model files
├── requirements.txt
└── README.md