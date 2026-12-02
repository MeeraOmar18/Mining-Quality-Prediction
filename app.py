import os
import pickle
import streamlit as st
import pandas as pd
import joblib
# Page configuration
st.set_page_config(
    page_title="Mining Quality Prediction",
    page_icon="⛏️",
    layout="wide"
)

def load_artifact(filename):
    possible_paths = [
        filename,
        os.path.join("exported_artifacts", filename),
        os.path.join("models", filename),
        os.path.join("app", filename)
    ]
    for path in possible_paths:
        if os.path.exists(path):
            try:
                return joblib.load(path)
            except Exception:
                with open(path, "rb") as f:
                    return pickle.load(f)
    st.error("Missing required file: " + filename)
    st.stop()

# Load model and feature information
model = load_artifact("best_model.pkl")
feature_names = load_artifact("feature_names.pkl")
default_values = load_artifact("default_values.pkl")

# Application title
st.title("⛏️ Smart Mining Quality Prediction System")
st.write(
    "This application predicts the percentage of silica "
    "concentrate using mining process measurements."
)
st.info("Machine Learning Model: Linear Regression")
st.warning(
    "Academic prototype: The model has limited predictive "
    "performance and should not replace laboratory testing."
)

# User inputs
st.header("Enter Mining Process Measurements")
input_data = {}
columns = st.columns(3)

for i, feature in enumerate(feature_names):
    # Calculate engineered ratio separately
    if feature == "feed_silica_iron_ratio":
        continue
    with columns[i % 3]:
        input_data[feature] = st.number_input(
            label=feature,
            value=float(default_values[feature]),
            format="%.4f"
        )

# Prediction button
if st.button("Predict Silica Concentration", type="primary"):
    # Calculate engineered feature
    if "feed_silica_iron_ratio" in feature_names:
        if input_data["% Iron Feed"] == 0:
            st.error("Iron Feed must not be zero.")
            st.stop()
        input_data["feed_silica_iron_ratio"] = (
            input_data["% Silica Feed"] / input_data["% Iron Feed"]
        )

    # Prepare input data
    input_df = pd.DataFrame(
        [input_data],
        columns=feature_names
    )

    # Generate prediction
    prediction = float(model.predict(input_df)[0])
    formatted_prediction = str(round(prediction, 4)) + "%"

    # Display prediction
    st.header("Prediction Results")
    st.metric(
        "Predicted Silica Concentration",
        formatted_prediction
    )

    # Display quality category
    if prediction < 0 or prediction > 100:
        st.error("Prediction is outside the valid percentage range.")
    elif prediction <= 2:
        st.success("Quality Category: Low Impurity")
    elif prediction <= 3.5:
        st.warning("Quality Category: Moderate Impurity")
    else:
        st.error("Quality Category: High Impurity")
    st.caption("Quality categories are project-defined thresholds.")

# Business value
st.header("Business Value")
st.write(
    "This system demonstrates how machine learning could "
    "support earlier quality estimation, production monitoring "
    "and operational decision-making in mining plants."
)

# Footer
st.divider()
st.caption("CDS 4003 | Data Science for Business Application | Final Project")
