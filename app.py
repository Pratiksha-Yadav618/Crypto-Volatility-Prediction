import streamlit as st
import pickle
import numpy as np

#  Load saved model, scaler, features
with open('crypto_model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('crypto_scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)

with open('feature_names.pkl', 'rb') as f:
    features = pickle.load(f)

# App Title
st.title("Cryptocurrency Volatility Predictor")
st.write("Enter cryptocurrency market data to predict volatility")

# Sidebar inputs
st.sidebar.header("Input Market Data")

open_price  = st.sidebar.number_input("Open Price (USD)",  min_value=0.0, value=100.0)
high_price  = st.sidebar.number_input("High Price (USD)",  min_value=0.0, value=110.0)
low_price   = st.sidebar.number_input("Low Price (USD)",   min_value=0.0, value=90.0)
close_price = st.sidebar.number_input("Close Price (USD)", min_value=0.0, value=105.0)
volume      = st.sidebar.number_input("Volume",            min_value=0.0, value=1000000.0)
market_cap  = st.sidebar.number_input("Market Cap (USD)",  min_value=0.0, value=10000000.0)

# Calculated features (auto calculated from inputs)
daily_return    = ((close_price - open_price) / open_price) * 100
price_range     = high_price - low_price
liquidity_ratio = volume / market_cap if market_cap > 0 else 0

# For simplicity use close as MA approximation
MA_7  = close_price
MA_30 = close_price

# Volatility approximation
volatility_30d = abs(daily_return) * 2

# Show calculated values
st.subheader("Calculated Features")
col1, col2, col3 = st.columns(3)
col1.metric("Daily Return",     f"{daily_return:.2f}%")
col2.metric("Price Range",      f"${price_range:.2f}")
col3.metric("Liquidity Ratio",  f"{liquidity_ratio:.6f}")

# Predict button
if st.button(" Predict Volatility"):

    # Prepare input
    input_data = np.array([[
        open_price, high_price, low_price, close_price,
        volume, market_cap, daily_return, MA_7, MA_30,
        volatility_30d, liquidity_ratio, price_range
    ]])

    # Scale & predict
    input_scaled = scaler.transform(input_data)
    prediction   = model.predict(input_scaled)[0]

    # Show result
    st.subheader("Volatility Prediction")

    if prediction < 5:
        st.success(f"Low Volatility: {prediction:.2f}%")
        st.write("Market appears **stable** — lower risk period")
    elif prediction < 15:
        st.warning(f"Medium Volatility: {prediction:.2f}%")
        st.write("Market has **moderate risk** — trade carefully")
    else:
        st.error(f"High Volatility: {prediction:.2f}%")
        st.write("Market is **highly unstable** — very high risk!")

# Footer
st.markdown("---")
st.markdown("Built with using Random Forest ML Model | R² Score: 0.85")