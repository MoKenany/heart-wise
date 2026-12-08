import streamlit as st
import pandas as pd
import plotly.graph_objects as go

def plot_numerical_bars(form_data):
    dark_mode = st.session_state.get("heartwise_dark_mode", False)
    labels = ["Age (years)", "Resting BP (mm Hg)", "Cholesterol (mg/dl)", "Max HR (bpm)"]
    values = [
        float(form_data["Age"]),
        float(form_data["RestingBP"]),
        float(form_data["Cholesterol"]),
        float(form_data["MaxHR"]),
    ]
    fig = go.Figure(go.Bar(
        x=labels,
        y=values,
        text=[str(v) for v in values],
        textposition="outside",
        marker_color=["#10243B", "#20B8A5", "#4C789B", "#75C9BC"],
        cliponaxis=False,
    ))
    fig.update_layout(
        title="Key Submitted Measurements",
        template="plotly_dark" if dark_mode else "plotly_white",
        paper_bgcolor="rgba(0,0,0,0)" if dark_mode else "white",
        plot_bgcolor="rgba(0,0,0,0)" if dark_mode else "white",
        font_color="#E5EDF5" if dark_mode else "#263746",
        height=390,
        margin=dict(l=40, r=20, t=70, b=80),
        yaxis=dict(title="Submitted value"),
        xaxis=dict(title=None),
    )
    st.plotly_chart(fig, use_container_width=True, key="numerical_summary")

def plot_categorical_summary(form_data):
    labels = ["Sex", "Chest Pain", "Resting ECG", "Exercise Angina", "ST Slope"]
    values = [
        form_data["Sex"],
        form_data["ChestPainType"],
        form_data["RestingECG"],
        form_data["ExerciseAngina"],
        form_data["ST_Slope"],
    ]
    summary = pd.DataFrame({"Parameter": labels, "Submitted value": values})
    st.dataframe(summary, use_container_width=True, hide_index=True)
