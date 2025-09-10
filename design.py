import streamlit as st

def set_page_config():
    st.set_page_config(
        page_title="Crop Price Forecast",
        page_icon="🌱",
        layout="centered",
        initial_sidebar_state="expanded"
    )

def header():
    st.title("🌾 Crop Price Prediction")
    st.markdown("""
    <style>
    .big-font {
        font-size:20px !important;
    }
    </style>
    """, unsafe_allow_html=True)
    st.markdown('<p class="big-font">Predict future crop prices using a trained ARIMA/SARIMA model.</p>', unsafe_allow_html=True)

def sidebar():
    st.sidebar.header("Settings")
    months_ahead = st.sidebar.slider("Months ahead to predict", 1, 24, 3)
    crop = st.sidebar.selectbox("Select Crop", ["maize"])  # Add more crops if available
    return crop, months_ahead

def display_results(results, crop):
    st.success("✅ Prediction Results")
    st.dataframe(results)
    st.line_chart(results.set_index("Date"))

def display_confidence_intervals(conf_int):
    st.info("Confidence Intervals")
    st.dataframe(conf_int.round(2))
