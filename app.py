import streamlit as st
import numpy as np
import pickle

# Page config
st.set_page_config(page_title="Food Delivery Predictor", page_icon="🍔", layout="centered")

# Load model
model = pickle.load(open('model.pkl','rb'))

# Title
st.markdown("<h1 style='text-align: center; color: orange;'>🍔 Food Delivery Time Predictor</h1>", unsafe_allow_html=True)

st.write("### Enter Delivery Details 👇")

# Layout columns
col1, col2 = st.columns(2)

with col1:
    distance = st.number_input("📍 Distance (km)", min_value=0.0)
    weather = st.selectbox("🌦 Weather", ["Sunny","Rainy","Cloudy"])
    traffic = st.selectbox("🚦 Traffic", ["Low","Medium","High"])

with col2:
    time_of_day = st.selectbox("⏰ Time of Day", ["Morning","Afternoon","Evening","Night"])
    vehicle = st.selectbox("🚗 Vehicle", ["Bike","Car","Scooter"])
    prep_time = st.number_input("🍳 Preparation Time", min_value=0)
    experience = st.number_input("👨‍💼 Experience (yrs)", min_value=0)

# Encoding
weather_map = {"Sunny":0,"Rainy":1,"Cloudy":2}
traffic_map = {"Low":0,"Medium":1,"High":2}
time_map = {"Morning":0,"Afternoon":1,"Evening":2,"Night":3}
vehicle_map = {"Bike":0,"Car":1,"Scooter":2}

# Button
if st.button("🚀 Predict Delivery Time"):

    input_data = np.array([[distance,
                            weather_map[weather],
                            traffic_map[traffic],
                            time_map[time_of_day],
                            vehicle_map[vehicle],
                            prep_time,
                            experience]])

    result = model.predict(input_data)

    st.success(f"⏱ Estimated Delivery Time: {round(result[0],2)} minutes")

# Footer
st.markdown("---")
st.markdown("<p style='text-align:center;'>Made by Anand Singh🚀</p>", unsafe_allow_html=True)