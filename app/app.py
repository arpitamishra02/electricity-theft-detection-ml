import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent

# Load saved model and preprocessing files
model = joblib.load(BASE_DIR / "models" / "random_forest_model.pkl")
scaler = joblib.load(BASE_DIR / "models" / "scaler.pkl")
feature_columns = joblib.load(BASE_DIR / "models" / "feature_columns.pkl")
scale_columns = joblib.load(BASE_DIR / "models" / "scale_columns.pkl")

# Application title
st.title("AI-Based Electricity Theft Detection System")

st.write(
    "Enter the electricity consumption details below "
    "to predict whether electricity theft is suspected."
)

# Input form
st.header("Customer Electricity Details")

with st.form("theft_detection_form"):

    connection_type = st.selectbox(
        "Connection Type",
        ["Residential", "Commercial", "Industrial"]
    )

    monthly = st.number_input(
        "Monthly Consumption", min_value=0.0, value=150.0
    )

    previous = st.number_input(
        "Previous Month Consumption", min_value=0.0, value=150.0
    )

    avg = st.number_input(
        "Average Consumption (6 Months)", min_value=0.0, value=300.0
    )

    maximum = st.number_input(
        "Maximum Consumption (6 Months)", min_value=0.0, value=350.0
    )

    minimum = st.number_input(
        "Minimum Consumption (6 Months)", min_value=0.0, value=250.0
    )

    voltage = st.selectbox(
        "Voltage Fluctuations", [0, 1, 2, 3, 4]
    )

    season = st.selectbox(
        "Season", ["Summer", "Winter"]
    )

    ratio = st.number_input(
        "Consumption Ratio",
        min_value=0.0,
        max_value=1.0,
        value=0.50
    )

    submit = st.form_submit_button("Predict Electricity Theft")
    
# Prediction logic
if submit:

    input_data = pd.DataFrame([{
        "Monthly Consumption": monthly,
        "Previous Month Consumption": previous,
        "Avg Consumption 6M": avg,
        "Max Consumption 6M": maximum,
        "Min Consumption 6M": minimum,
        "Voltage Fluctuations": voltage,
        "Consumption Ratio": ratio,
        "Connection Type": connection_type,
        "Seasonal Factor": season
    }])

    input_data = pd.get_dummies(
        input_data,
        columns=["Connection Type", "Seasonal Factor"],
        dtype=int
    )

    input_data = input_data.reindex(
        columns=feature_columns,
        fill_value=0
    )

    input_data[scale_columns] = scaler.transform(
        input_data[scale_columns]
    )

    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0]

       
    st.write("Prediction:", prediction)

    st.write(
        "Probability of No Theft:",
        round(probability[0] * 100, 2), "%"
    )

    st.write(
        "Probability of Theft:",
        round(probability[1] * 100, 2), "%"
    )

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error("Possible Electricity Theft Detected!")
    else:
        st.success("No Electricity Theft Detected.")

    st.caption(
        "This is an ML-based prediction, not conclusive proof of electricity theft."
    )