import streamlit as st
import pandas as pd
import joblib
import folium
from streamlit_folium import folium_static
from data_collection import collect_road_data, collect_accident_data, collect_weather_data, get_road_features

# Load models
lr_model = joblib.load('logistic_regression_model.pkl')
rf_model = joblib.load('random_forest_model.pkl')

# Fixed data for prediction
fixed_data = {
    'Jungle Corasia Road': [42.1, 4.8, 50, 2100, 9, 0.41, 1, 3],
    'Rapti Nagar Road': [35.0, 6.0, 60, 1500, 3, 0.25, 0, 2],
    'Mohaddipur Bypass': [25.0, 8.0, 40, 800, 1, 0.10, 0, 1]
}

risk_labels = {0: 'Low Risk', 1: 'Moderate Risk', 2: 'High Risk'}

st.title("VisionDrive: Accident-Prone Area Prediction")

st.sidebar.header("Select Model")
model_choice = st.sidebar.selectbox("Choose Model", ["Logistic Regression", "Random Forest"])

st.sidebar.header("Prediction Mode")
mode = st.sidebar.selectbox("Choose Mode", ["Select Road Segment", "Input Custom Area Parameters"])

if mode == "Select Road Segment":
    st.header("Select Road Segment")
    road_choice = st.selectbox("Choose Road", list(fixed_data.keys()))

    if st.button("Predict Risk"):
        features = fixed_data[road_choice]
        model = lr_model if model_choice == "Logistic Regression" else rf_model
        prediction = model.predict([features])[0]
        proba = model.predict_proba([features])[0]
        risk = risk_labels[prediction]
        score = max(proba) * 100

        st.write(f"**Road:** {road_choice}")
        st.write(f"**Predicted Risk:** {risk}")
        st.write(f"**Confidence Score:** {score:.2f}%")

        # Simple map placeholder
        m = folium.Map(location=[26.76, 83.37], zoom_start=13)
        folium.Marker([26.76, 83.37], popup=f"{road_choice}: {risk}").add_to(m)
        folium_static(m)

elif mode == "Input Custom Area Parameters":
    st.header("Input Area Parameters")

    # Input fields for features
    curvature = st.number_input("Curvature (degrees)", min_value=0.0, value=42.1)
    road_width = st.number_input("Road Width (meters)", min_value=0.0, value=4.8)
    speed_limit = st.number_input("Speed Limit (km/h)", min_value=0, value=50)
    traffic_density = st.number_input("Traffic Density (vehicles/day)", min_value=0, value=2100)
    accident_history = st.number_input("Accident History (3 years)", min_value=0, value=9)
    weather_fog = st.slider("Weather Fog Frequency", min_value=0.0, max_value=1.0, value=0.41)
    intersection = st.selectbox("Intersection within 50m", [0, 1])
    surface_quality = st.slider("Surface Quality (1=Good, 3=Very Poor)", min_value=1, max_value=3, value=3)

    # Optional: Latitude and Longitude for map
    lat = st.number_input("Latitude", value=26.76)
    lon = st.number_input("Longitude", value=83.37)

    features = [curvature, road_width, speed_limit, traffic_density, accident_history, weather_fog, intersection, surface_quality]

    if st.button("Predict Risk for this Area"):
        model = lr_model if model_choice == "Logistic Regression" else rf_model
        prediction = model.predict([features])[0]
        proba = model.predict_proba([features])[0]
        risk = risk_labels[prediction]
        score = max(proba) * 100

        st.write(f"**Predicted Risk:** {risk}")
        st.write(f"**Confidence Score:** {score:.2f}%")

        # Display map with marker
        m = folium.Map(location=[lat, lon], zoom_start=15)
        color = 'green' if prediction == 0 else 'orange' if prediction == 1 else 'red'
        folium.Marker([lat, lon], popup=f"Risk: {risk}", icon=folium.Icon(color=color)).add_to(m)
        folium_static(m)

st.header("Model Training Results")
st.write("Run model_training.py to see accuracies.")