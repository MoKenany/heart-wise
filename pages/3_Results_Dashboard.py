import pandas as pd
import streamlit as st
from utils.prediction import FEATURE_NAMES
from utils.ui import configure_page, render_sidebar
from utils.visualizations import plot_numerical_bars, plot_categorical_summary

configure_page("Results Dashboard")
render_sidebar()

st.markdown(
    '<div class="page-header"><h1>Results Dashboard</h1>'
    '<p>Review the actual model output and submitted values.</p></div>',
    unsafe_allow_html=True,
)
prediction = st.session_state.get("prediction")
form_data = st.session_state.get("form_data", {})

if prediction is None:
    st.warning("No assessment result is available. Complete the Health Assessment first.")
    if st.button("Go to Assessment", type="primary"):
        st.switch_page("pages/2_Health_Assessment.py")
else:
    if prediction == 1:
        st.markdown(
            '<div class="result-card result-warning">'
            '<h2>Heart Disease Detected by the Model</h2>'
            '<p>This is the binary classification output from the existing model.</p>'
            '</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="result-card result-positive">'
            '<h2>No Heart Disease Detected by the Model</h2>'
            '<p>This is the binary classification output from the existing model.</p>'
            '</div>',
            unsafe_allow_html=True,
        )

    st.caption("This is a machine learning classification result, not a confirmed medical diagnosis.")
    st.markdown("---")

    st.subheader("Assessment Summary")
    summary = pd.DataFrame([{name: form_data.get(name) for name in FEATURE_NAMES}])
    st.dataframe(summary, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.subheader("Submitted Value Visualizations")
    plot_numerical_bars(form_data)
    st.markdown("#### Categorical inputs")
    plot_categorical_summary(form_data)

    st.markdown("---")
    left, right = st.columns(2)
    with left:
        if st.button("Start New Assessment", type="primary", use_container_width=True):
            st.session_state.step = 1
            st.session_state.form_data = {}
            st.session_state.prediction = None
            st.switch_page("pages/2_Health_Assessment.py")
    with right:
        if st.button("Return to Home", use_container_width=True):
            st.switch_page("pages/1_Home.py")
