import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="UK Used Car Fair Price Checker", page_icon="🚗", layout="centered")

st.title("🚗 UK Used-Car Fair Price & Deal Checker")
st.write("Enter a vehicle's details below to estimate its fair UK market value and check whether an asking price is a good deal.")

@st.cache_resource
def load_assets():
    model = joblib.load("models/car_price_model.joblib")
    brand_models = joblib.load("models/brand_models.joblib")
    return model, brand_models

model, brand_models = load_assets()

col1, col2 = st.columns(2)

with col1:
    brand = st.selectbox("Brand", sorted(brand_models.keys()))
    car_model = st.selectbox("Model", brand_models[brand])
    year = st.slider("Registration Year", min_value=2000, max_value=2020, value=2017)
    transmission = st.selectbox("Transmission", ["Manual", "Automatic", "Semi-Auto", "Other"])

with col2:
    fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "Hybrid", "Electric", "Other"])
    mileage = st.number_input("Mileage (miles)", min_value=0, max_value=300000, value=35000, step=1000)
    engine_size = st.number_input("Engine Size (L)", min_value=0.0, max_value=6.5, value=1.5, step=0.1)
    tax = st.number_input("Annual Road Tax (£)", min_value=0, max_value=600, value=145, step=5)
    mpg = st.number_input("Fuel Economy (MPG)", min_value=10.0, max_value=200.0, value=55.0, step=1.0)

asking_price = st.number_input("Seller's Asking Price (£) — Optional (to check deal quality)", min_value=0, value=0, step=250)

if st.button("Estimate Fair Price", type="primary"):
    input_df = pd.DataFrame([{
        "brand": brand,
        "model": car_model,
        "year": year,
        "transmission": transmission,
        "mileage": mileage,
        "fuelType": fuel_type,
        "tax": tax,
        "mpg": mpg,
        "engineSize": engine_size
    }])

    predicted_price = model.predict(input_df)[0]
    low_range = max(0, predicted_price - 1373)
    high_range = predicted_price + 1373

    st.subheader(f"Estimated Fair Value: £{predicted_price:,.0f}")
    st.caption(f"Typical market range (±£1,373 MAE): **£{low_range:,.0f} – £{high_range:,.0f}**")

    if asking_price > 0:
        diff = asking_price - predicted_price
        if diff < -1000:
            st.success(f"🔥 Great Deal! Listed **£{abs(diff):,.0f} below** estimated market value.")
        elif diff <= 1000:
            st.info(f"✅ Fair Price! Within £1,000 of the estimated market value (diff: £{diff:+,.0f}).")
        else:
            st.warning(f"⚠️ Overpriced: Listed **£{diff:,.0f} above** estimated market value.")
