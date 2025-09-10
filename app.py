import streamlit as st
import pandas as pd
import joblib
import datetime
import os
from design import set_page_config, header, sidebar, display_results, display_confidence_intervals

# Page setup
set_page_config()
header()

# Load model with caching
@st.cache_resource
def load_model():
    model_path = os.path.join(os.getcwd(), "crop_price_model.pkl")
    return joblib.load(model_path)

model = load_model()

# Sidebar inputs
crop, months_ahead = sidebar()

# Predict button
if st.button("Predict"):
    try:
        forecast = model.get_forecast(steps=months_ahead)
        prediction = forecast.predicted_mean

        last_date = datetime.date.today()
        future_dates = pd.date_range(start=last_date, periods=months_ahead + 1, freq="M")[1:]

        results = pd.DataFrame({
            "Date": future_dates,
            f"{crop} Price (₹)": prediction.values.round(2)
        })

        display_results(results, crop)

        if hasattr(forecast, 'conf_int'):
            conf_int = forecast.conf_int()
            display_confidence_intervals(conf_int)

    except Exception as e:
        st.error(f"❌ Prediction failed: {e}")
