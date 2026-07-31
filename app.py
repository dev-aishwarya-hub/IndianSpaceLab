import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Heat Wave Risk Tracker", layout="wide")

st.title("Heat Wave Vulnerability & Ground Assessment Tool")
st.caption("Ground-Level Monitoring, GIS Mapping & Vulnerability Indexing")

# Initialize Session State for Data Storage
if 'surveys' not in st.session_state:
    st.session_state.surveys = pd.DataFrame(columns=[
        "Location", "Latitude", "Longitude", "Temperature", "Target Group", "Water Access", "Shade Access", "Vulnerability Score"
    ])

# Helper Function: Vulnerability Score
def calculate_score(temp, group, water, shade):
    score = 0
    if temp > 42: score += 40
    elif temp > 38: score += 25
    else: score += 10

    group_risk = {'Construction': 30, 'Street Vendor': 25, 'Farmer': 25, 'Elderly': 20, 'Slum Resident': 20, 'Other': 10}
    score += group_risk.get(group, 10)

    if not water: score += 15
    if not shade: score += 15

    return min(score, 100)

# Sidebar: Data Entry
st.sidebar.header("Field Survey Input")
location = st.sidebar.text_input("Zone / Location Name", "Connaught Place")
lat = st.sidebar.number_input("Latitude", value=28.6139, format="%.4f")
lon = st.sidebar.number_input("Longitude", value=77.2090, format="%.4f")
temp = st.sidebar.number_input("Observed Temp (°C)", value=42.0)
group = st.sidebar.selectbox("Target Vulnerable Group", ['Construction', 'Street Vendor', 'Farmer', 'Elderly', 'Slum Resident', 'Other'])
water = st.sidebar.checkbox("Drinking Water Available")
shade = st.sidebar.checkbox("Adequate Shade Available")

if st.sidebar.button("Log Survey Data"):
    score = calculate_score(temp, group, water, shade)
    new_entry = pd.DataFrame([{
        "Location": location, "Latitude": lat, "Longitude": lon, 
        "Temperature": temp, "Target Group": group, 
        "Water Access": "Yes" if water else "No", 
        "Shade Access": "Yes" if shade else "No", 
        "Vulnerability Score": score
    }])
    st.session_state.surveys = pd.concat([st.session_state.surveys, new_entry], ignore_index=True)
    st.sidebar.success("Survey logged successfully!")

# Main Panel: Map & Data
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Spatial Vulnerability Map")
    m = folium.Map(location=[28.6139, 77.2090], zoom_start=11)
    
    for _, row in st.session_state.surveys.iterrows():
        color = 'red' if row['Vulnerability Score'] > 70 else 'orange' if row['Vulnerability Score'] > 40 else 'green'
        folium.CircleMarker(
            location=[row['Latitude'], row['Longitude']],
            radius=9,
            color=color,
            fill=True,
            fill_color=color,
            popup=f"<b>{row['Location']}</b><br>Temp: {row['Temperature']}°C<br>Group: {row['Target Group']}<br>Risk Score: {row['Vulnerability Score']}/100"
        ).add_to(m)
        
    st_folium(m, width=700, height=500)

with col2:
    st.subheader("Logged Data")
    st.dataframe(st.session_state.surveys[["Location", "Temperature", "Vulnerability Score"]])