
import numpy as np
import pandas as pd
import joblib
import streamlit as st

from pathlib import Path


# ============================================================
# PROJECT PATHS
# ============================================================
APP_ROOT = Path(__file__).resolve().parents[1]

MODEL_DIR = APP_ROOT / "models"

MODEL_PATH = MODEL_DIR / "Random_Forest.pkl"
FEATURE_PATH = MODEL_DIR / "feature_order.csv"
ENCODER_PATH = MODEL_DIR / "label_encoder.pkl"


# Hide this symptom from the app and ignore it during prediction.
# The trained model still receives all 93 features; this feature is always 0.
EXCLUDED_SYMPTOMS = {"eye_moves_abnormally"}


# ============================================================
# LOAD TRAINED RANDOM FOREST MODEL
# ============================================================

@st.cache_resource
def load_prediction_model():

    model = joblib.load(MODEL_PATH)
    encoder = joblib.load(ENCODER_PATH)

    feature_df = pd.read_csv(FEATURE_PATH)
    feature_columns = feature_df["feature"].tolist()

    # Verify feature count
    if len(feature_columns) != model.n_features_in_:
        raise ValueError(
            f"Feature mismatch: CSV has {len(feature_columns)}, "
            f"model expects {model.n_features_in_}"
        )

    # Verify class count
    if len(encoder.classes_) != len(model.classes_):
        raise ValueError("Model and label encoder class counts differ.")

    return model, encoder, feature_columns


# ============================================================
# DECODE MODEL CLASS LABEL
# ============================================================

def decode_class(class_value, encoder):

    # Our Random Forest was trained with encoded integer labels.
    if isinstance(class_value, (int, np.integer)):
        return str(
            encoder.inverse_transform([int(class_value)])[0]
        )

    return str(class_value)


# ============================================================
# PREDICT DISEASE
# ============================================================

def predict_disease(selected_symptoms):

    model, encoder, feature_columns = load_prediction_model()

    # Remove duplicates and ignore excluded symptoms while preserving order.
    selected_symptoms = [
        symptom for symptom in dict.fromkeys(selected_symptoms)
        if symptom not in EXCLUDED_SYMPTOMS
    ]

    if not selected_symptoms:
        raise ValueError("Please select at least one symptom.")

    # Validate symptom names
    unknown_symptoms = [
        symptom for symptom in selected_symptoms
        if symptom not in feature_columns
    ]

    if unknown_symptoms:
        raise ValueError(
            f"Unknown or unsupported symptoms: {unknown_symptoms}"
        )

    # Create one input row with exactly 93 features
    input_data = pd.DataFrame(
        np.zeros((1, len(feature_columns)), dtype=np.int8),
        columns=feature_columns
    )

    # Mark selected symptoms as present
    for symptom in selected_symptoms:
        input_data.loc[0, symptom] = 1

    # Generate probabilities
    probabilities = model.predict_proba(input_data)[0]

    # Sort predictions from highest to lowest
    sorted_indices = np.argsort(probabilities)[::-1]

    top_predictions = []

    for index in sorted_indices[:3]:

        class_value = model.classes_[index]

        disease = decode_class(class_value, encoder)

        top_predictions.append({
            "disease": disease,
            "probability": float(probabilities[index])
        })

    best_prediction = top_predictions[0]

    return {
        "disease": best_prediction["disease"],
        "probability": best_prediction["probability"],
        "top_predictions": top_predictions
    }


# ============================================================
# GET AVAILABLE SYMPTOMS
# ============================================================

def get_available_symptoms():

    _, _, feature_columns = load_prediction_model()

    return [
        symptom for symptom in feature_columns
        if symptom not in EXCLUDED_SYMPTOMS
    ]
