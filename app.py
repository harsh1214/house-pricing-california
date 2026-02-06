import streamlit as st
import pandas as pd
import joblib

st.title("House Price Prediction App")

model_path = "rf_pipline_model_10k.pkl"

try:
    model = joblib.load(model_path)
    st.success("Model loaded successfully!")
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()

st.subheader("Enter the details of the house:")

MedInc = st.number_input("Median Income", 0.0)
HouseAge = st.number_input("House Age", 0.0)
AveRooms = st.number_input("Average Rooms", 0.0)
AveBedrms = st.number_input("Average Bedrooms", 0.0)
Population = st.number_input("Population", 0.0)
AveOccup = st.number_input("Average Occupancy", 0.0)
Latitude = st.number_input("Latitude", 0.0)
Longitude = st.number_input("Longitude", 0.0)

if st.button("Predict Price"):
    input_data = pd.DataFrame(
        [[
            MedInc,
            HouseAge,
            AveRooms,
            AveBedrms,
            Population,
            AveOccup,
            Latitude,
            Longitude,
        ]],
        columns=[
            "MedInc",
            "HouseAge",
            "AveRooms",
            "AveBedrms",
            "Population",
            "AveOccup",
            "Latitude",
            "Longitude",
        ],
    )

    prediction = model.predict(input_data)
    st.success(f"Predicted House Price: ${prediction[0]*100000:.2f}")