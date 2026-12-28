# Concrete Strength Predictor

This project helps predict the **28-day compressive strength of concrete** from its mix ingredients.

## Use the app

The app is built with Gradio and can be run locally or deployed to Hugging Face Spaces.

No coding is required:

1. Open the live app.
2. Enter the concrete mix quantities in kg/m³.
3. Select **Predict strength**.
4. Read the estimated strength in MPa.

## What the project shows

The model compares a standard cement-only mix with a mix that replaces 50% of the cement with fly ash.

![Cost and strength comparison](chart_cost_strength.png)

### What this graph means

- The optimized mix costs **$93.89/m³**, compared with **$122.27/m³** for the baseline.
- The optimized mix has an estimated strength of **50.1 MPa**, compared with **41.4 MPa** for the baseline.
- The red dashed line marks the **40 MPa target**.
- In this example, the optimized mix is both lower cost and stronger than the baseline.

## What most affects strength

![Top drivers of concrete strength](chart_feature_importance.png)

The most important factor is the **water-to-binder ratio**. This compares the amount of water with the total cementitious material.

In simple terms:

- A lower water-to-binder ratio generally supports higher strength.
- Total binder and the water-to-cement ratio also have a strong influence.
- Cement quantity, blast furnace slag, and fine aggregate have smaller influences in this model.

## Project files

- `app.py` — deployment entry point for Gradio
- `source/app.py` — the Gradio prediction app
- `dropout_model.joblib` — the trained prediction model
- `concrete_strength.csv` — the source dataset
- `chart_cost_strength.png` — cost and strength comparison
- `chart_feature_importance.png` — main strength drivers

## Important note

This app is a planning and learning tool. It provides an estimate, not a substitute for laboratory testing, engineering review, or structural approval.
