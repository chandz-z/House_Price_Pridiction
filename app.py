import streamlit as st
import pandas as pd
import pickle

with open("house_price_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("🏠 House Price Prediction")
st.write("Enter property details to predict the house price.")

longitude = st.number_input("Longitude", value=-122.23)
latitude = st.number_input("Latitude", value=37.88)
age = st.number_input("Housing Median Age", value=20.0)
rooms = st.number_input("Total Rooms", value=1000.0)
bedrooms = st.number_input("Total Bedrooms", value=200.0)
population = st.number_input("Population", value=500.0)
households = st.number_input("Households", value=150.0)
income = st.number_input("Median Income", value=4.0)

ocean = st.selectbox(
    "Ocean Proximity",
    ["<1H OCEAN", "INLAND", "ISLAND", "NEAR BAY", "NEAR OCEAN"]
)

if st.button("Predict House Price"):

    ocean_values = {
        "ocean_proximity_<1H OCEAN": int(ocean == "<1H OCEAN"),
        "ocean_proximity_INLAND": int(ocean == "INLAND"),
        "ocean_proximity_ISLAND": int(ocean == "ISLAND"),
        "ocean_proximity_NEAR BAY": int(ocean == "NEAR BAY"),
        "ocean_proximity_NEAR OCEAN": int(ocean == "NEAR OCEAN")
    }

    data = {
        "longitude": longitude,
        "latitude": latitude,
        "housing_median_age": age,
        "total_rooms": rooms,
        "total_bedrooms": bedrooms,
        "population": population,
        "households": households,
        "median_income": income,
        **ocean_values
    }

    input_df = pd.DataFrame([data])

    prediction = model.predict(input_df)

    st.success(f"Predicted House Price: ${prediction[0]:,.2f}")