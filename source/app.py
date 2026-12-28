from pathlib import Path

import gradio as gr
import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent.parent / "dropout_model.joblib"


def load_model():
    return joblib.load(MODEL_PATH)


def predict_strength(
    cement,
    slag,
    fly_ash,
    water,
    superplasticizer,
    coarse,
    fine,
):
    if cement <= 0:
        return "Cement must be greater than zero."

    total_binder = cement + slag + fly_ash
    if total_binder <= 0:
        return "Total binder must be greater than zero."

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
    return f"Predicted compressive strength: {prediction:.2f} MPa"


demo = gr.Interface(
    fn=predict_strength,
    inputs=[
        gr.Number(label="Cement", minimum=0, maximum=1000, value=540),
        gr.Number(label="Blast furnace slag", minimum=0, maximum=1000, value=0),
        gr.Number(label="Fly ash", minimum=0, maximum=1000, value=0),
        gr.Number(label="Water", minimum=0, maximum=1000, value=162),
        gr.Number(label="Superplasticizer", minimum=0, maximum=100, value=2.5),
        gr.Number(label="Coarse aggregate", minimum=0, maximum=2000, value=1055),
        gr.Number(label="Fine aggregate", minimum=0, maximum=2000, value=676),
    ],
    outputs=gr.Textbox(label="Prediction"),
    title="Concrete Strength Predictor",
    description="Enter the concrete mix quantities in kg/m³ to estimate 28-day compressive strength.",
    submit_btn="Predict strength",
)


if __name__ == "__main__":
    demo.launch()
