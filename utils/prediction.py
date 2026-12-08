import joblib
import pandas as pd
import streamlit as st
from pathlib import Path

FEATURE_NAMES = [
    "Age", "Sex", "ChestPainType", "RestingBP", "Cholesterol",
    "FastingBS", "RestingECG", "MaxHR", "ExerciseAngina",
    "Oldpeak", "ST_Slope",
]


@st.cache_resource
def get_model():
    model_path = Path(__file__).parent.parent / "model.joblib"
    return joblib.load(model_path)


def build_input_dataframe(form_data):
    missing = [name for name in FEATURE_NAMES if name not in form_data]
    if missing:
        raise ValueError(f"Missing required model inputs: {', '.join(missing)}")

    input_df = pd.DataFrame([[form_data[name] for name in FEATURE_NAMES]], columns=FEATURE_NAMES)
    input_df["Age"] = pd.to_numeric(input_df["Age"])
    input_df["RestingBP"] = pd.to_numeric(input_df["RestingBP"])
    input_df["Cholesterol"] = pd.to_numeric(input_df["Cholesterol"])
    input_df["FastingBS"] = pd.to_numeric(input_df["FastingBS"])
    input_df["MaxHR"] = pd.to_numeric(input_df["MaxHR"])
    input_df["Oldpeak"] = pd.to_numeric(input_df["Oldpeak"])
    return input_df


def make_prediction(form_data):
    model = get_model()
    input_df = build_input_dataframe(form_data)
    return int(model.predict(input_df)[0])
