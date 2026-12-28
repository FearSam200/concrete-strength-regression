from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

MODEL_PATH = Path(__file__).resolve().parent.parent / "dropout_model.joblib"

st.set_page_config(page_title="Concrete Strength Predictor", page_icon="🏗️")

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

st.title("Concrete Strength Predictor")
st.write("Enter the concrete mix quantities in kg/m³.")

cement = st.number_input("Cement", 0.0, 1000.0, 540.0)
slag = st.number_input("Blast furnace slag", 0.0, 1000.0, 0.0)
fly_ash = st.number_input("Fly ash", 0.0, 1000.0, 0.0)
water = st.number_input("Water", 0.0, 1000.0, 162.0)
superplasticizer = st.number_input("Superplasticizer", 0.0, 100.0, 2.5)
coarse = st.number_input("Coarse aggregate", 0.0, 2000.0, 1055.0)
fine = st.number_input("Fine aggregate", 0.0, 2000.0, 676.0)

if st.button("Predict strength"):
    if cement <= 0:
        st.error("Cement must be greater than zero.")
    else:
        total_binder = cement + slag + fly_ash
        if total_binder <= 0:
            st.error("Total binder must be greater than zero.")
        else:
            features = pd.DataFrame(
                [[
                    cement,
                    slag,
                    fly_ash,
                    water,
                    superplasticizer,
                    coarse,
                    fine,
                    total_binder,
                    water / cement,
                    water / total_binder,
                    coarse + fine,
                ]],
                columns=[
                    "cement_kg_m3",
                    "blast_furnace_slag_kg_m3",
                    "fly_ash_kg_m3",
                    "water_kg_m3",
                    "superplasticizer_kg_m3",
                    "coarse_aggregate_kg_m3",
                    "fine_aggregate_kg_m3",
                    "total_binder",
                    "water_cement_ratio",
                    "water_binder_ratio",
                    "total_aggregate",
                ],
            )

            prediction = load_model().predict(features)[0]
            st.success(f"Predicted compressive strength: {prediction:.2f} MPa")
            