import streamlit as st
import pandas as pd
import numpy as np
from landslide_core import predict_with_free_apis
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Landslide Risk Dashboard", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stMetric {
        background-color: #1e2130;
        padding: 15px;
        border-radius: 10px;
    }
    h1 {
        color: #ffffff;
        font-weight: 700;
    }
    h3 {
        color: #a0a0a0;
        font-weight: 400;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🌍 Landslide Risk Monitoring Dashboard")
st.markdown("### District-Level Risk Assessment (Manipur)")
st.divider()

# Expanded district boundaries with better coverage
DISTRICTS = {
    "Imphal West": {
        "lat_min": 24.70, "lat_max": 24.90, 
        "lon_min": 93.80, "lon_max": 94.00,
        "grid_size": 5
    },
    "Imphal East": {
        "lat_min": 24.70, "lat_max": 24.95,
        "lon_min": 93.95, "lon_max": 94.15,
        "grid_size": 5
    },
    "Churachandpur": {
        "lat_min": 24.10, "lat_max": 24.50,
        "lon_min": 93.40, "lon_max": 93.80,
        "grid_size": 6
    },
    "Ukhrul": {
        "lat_min": 25.00, "lat_max": 25.35,
        "lon_min": 94.20, "lon_max": 94.55,
        "grid_size": 6
    },
    "Senapati": {
        "lat_min": 24.95, "lat_max": 25.30,
        "lon_min": 93.65, "lon_max": 94.05,
        "grid_size": 5
    },
    "Thoubal": {
        "lat_min": 24.50, "lat_max": 24.75,
        "lon_min": 93.90, "lon_max": 94.20,
        "grid_size": 5
    },
    "Bishnupur": {
        "lat_min": 24.45, "lat_max": 24.70,
        "lon_min": 93.70, "lon_max": 93.95,
        "grid_size": 4
    },
    "Chandel": {
        "lat_min": 24.15, "lat_max": 24.50,
        "lon_min": 94.05, "lon_max": 94.45,
        "grid_size": 5
    },
    "Tamenglong": {
        "lat_min": 24.85, "lat_max": 25.30,
        "lon_min": 93.25, "lon_max": 93.70,
        "grid_size": 6
    }
}

# District selection
col1, col2 = st.columns([3, 1])
with col1:
    selected_district = st.selectbox(
        "Select District",
        list(DISTRICTS.keys()),
        index=0
    )
with col2:
    st.write("")  # Spacer
    st.write("")

# Info about the analysis
bounds = DISTRICTS[selected_district]
grid_size = bounds["grid_size"]
total_calls = grid_size ** 2

st.info(f"ℹ️ This analysis will cover **{total_calls} strategic points** across {selected_district} district and may take **{total_calls * 3}-{total_calls * 5} seconds**.")

if st.button("🗺️ Generate District Risk Map", type="primary", use_container_width=True):
    
    lat_values = np.linspace(bounds["lat_min"], bounds["lat_max"], grid_size)
    lon_values = np.linspace(bounds["lon_min"], bounds["lon_max"], grid_size)
    
    results = []
    
    # Progress tracking
    progress_text = st.empty()
    progress_bar = st.progress(0)
    total_points = len(lat_values) * len(lon_values)
    current = 0
    
    with st.spinner(f"🔍 Analyzing {selected_district} district..."):
        for lat in lat_values:
            for lon in lon_values:
                try:
                    progress_text.text(f"Analyzing point {current + 1}/{total_points} ({lat:.4f}, {lon:.4f})")
                    result, env = predict_with_free_apis(lat, lon)
                    
                    results.append({
                        "Latitude": round(lat, 4),
                        "Longitude": round(lon, 4),
                        "Risk Level": result["risk_level"],
                        "Probability (%)": round(result["landslide_probability"] * 100, 2),
                        "Elevation": env.get("elevation", "N/A"),
                        "Slope": env.get("slope", "N/A"),
                        "Rainfall": env.get("rainfall", "N/A")
                    })
                except Exception as e:
                    st.warning(f"⚠️ Error at ({lat:.4f}, {lon:.4f}): {str(e)}")
                    results.append({
                        "Latitude": round(lat, 4),
                        "Longitude": round(lon, 4),
                        "Risk Level": "ERROR",
                        "Probability (%)": 0,
                        "Elevation": "N/A",
                        "Slope": "N/A",
                        "Rainfall": "N/A"
                    })
                
                current += 1
                progress_bar.progress(current / total_points)
    
    progress_text.empty()
    progress_bar.empty()
    
    df = pd.DataFrame(results)
    st.success(f"✅ Completed analysis for {selected_district}")
    
    # ========================================
    # METRICS ROW
    # ========================================
    st.markdown("---")
    col1, col2, col3, col4 = st.columns(4)
    
    high_risk = df[df["Risk Level"] == "High"].shape[0]
    medium_risk = df[df["Risk Level"] == "Medium"].shape[0]
    low_risk = df[df["Risk Level"] == "Low"].shape[0]
    minimal_risk = df[df["Risk Level"] == "MINIMAL"].shape[0]
    
    with col1:
        st.metric("🔴 High Risk Zones", high_risk)
    with col2:
        st.metric("🟡 Medium Risk Zones", medium_risk)
    with col3:
        st.metric("🟢 Low Risk Zones", low_risk)
    with col4:
        st.metric("⚪ Minimal Risk Zones", minimal_risk)
    
    # ========================================
    # INTERACTIVE MAP WITH PLOTLY
    # ========================================
    st.markdown("---")
    st.subheader("🗺️ Risk Map")
    
    # Color mapping
    color_map = {
        "High": "red",
        "Medium": "orange",
        "Low": "yellow",
        "MINIMAL": "lightblue",
        "ERROR": "gray"
    }
    
    df["color"] = df["Risk Level"].map(color_map)
    
    # Create interactive scatter map
    fig = px.scatter_mapbox(
        df,
        lat="Latitude",
        lon="Longitude",
        color="Risk Level",
        color_discrete_map=color_map,
        size="Probability (%)",
        hover_data={
            "Latitude": ":.4f",
            "Longitude": ":.4f",
            "Probability (%)": True,
            "Elevation": True,
            "Slope": True,
            "color": False
        },
        zoom=9,
        height=600,
        title=f"{selected_district} Landslide Risk Assessment"
    )
    
    fig.update_layout(
        mapbox_style="carto-darkmatter",
        paper_bgcolor="#0e1117",
        plot_bgcolor="#0e1117",
        font=dict(color="white"),
        margin={"r": 0, "t": 50, "l": 0, "b": 0}
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # ========================================
    # DATA TABLE
    # ========================================
    st.markdown("---")
    st.subheader("📊 District Risk Grid")
    
    # Style the dataframe
    def color_risk_level(val):
        color_dict = {
            'High': 'background-color: #ff4444; color: white',
            'Medium': 'background-color: #ffaa00; color: black',
            'Low': 'background-color: #ffff00; color: black',
            'MINIMAL': 'background-color: #87CEEB; color: black',
            'ERROR': 'background-color: #808080; color: white'
        }
        return color_dict.get(val, '')
    
    styled_df = df.drop(columns=['color']).style.applymap(
        color_risk_level, 
        subset=['Risk Level']
    )
    
    st.dataframe(styled_df, use_container_width=True, height=400)
    
    # ========================================
    # RISK DISTRIBUTION CHART
    # ========================================
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Risk Distribution")
        risk_counts = df["Risk Level"].value_counts()
        
        fig_pie = go.Figure(data=[go.Pie(
            labels=risk_counts.index,
            values=risk_counts.values,
            marker=dict(colors=[color_map.get(level, 'gray') for level in risk_counts.index]),
            hole=0.4
        )])
        
        fig_pie.update_layout(
            paper_bgcolor="#0e1117",
            plot_bgcolor="#0e1117",
            font=dict(color="white"),
            showlegend=True,
            height=400
        )
        
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        st.subheader("📊 Probability Distribution")
        
        fig_hist = px.histogram(
            df,
            x="Probability (%)",
            nbins=20,
            color="Risk Level",
            color_discrete_map=color_map,
            labels={"Probability (%)": "Landslide Probability (%)"}
        )
        
        fig_hist.update_layout(
            paper_bgcolor="#0e1117",
            plot_bgcolor="#0e1117",
            font=dict(color="white"),
            height=400,
            bargap=0.1
        )
        
        st.plotly_chart(fig_hist, use_container_width=True)
    
    # ========================================
    # DOWNLOAD BUTTON
    # ========================================
    st.markdown("---")
    csv = df.drop(columns=['color']).to_csv(index=False)
    st.download_button(
        label="📥 Download Results as CSV",
        data=csv,
        file_name=f"{selected_district}_landslide_risk_analysis.csv",
        mime="text/csv",
        type="primary",
        use_container_width=True
    )