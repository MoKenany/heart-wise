import streamlit as st
from utils.ui import configure_page, render_sidebar

configure_page("About")
render_sidebar()

st.markdown(
    '<div class="page-header"><h1>About HeartWise AI</h1>'
    '<p>Educational binary heart disease classification demonstration.</p></div>',
    unsafe_allow_html=True,
)

left, right = st.columns([1.45, 0.55], gap="large")
with left:
    st.markdown(
        '<div class="content-card" style="padding:1.5rem">'
        '<h2>Project purpose</h2>'
        '<p>HeartWise AI demonstrates how an existing machine learning model can process '
        'eleven structured health parameters into a clear binary output.</p>'
        '<h3>How classification works</h3>'
        '<ol><li>Enter the assessment information.</li>'
        '<li>The app builds the exact model input DataFrame.</li>'
        '<li>The model returns one of two classes.</li></ol>'
        '</div>',
        unsafe_allow_html=True,
    ) 
with right:
    st.markdown(
        '<div class="content-card" style="padding:1.5rem">'
        '<h3>Model outputs</h3>'
        '<p><strong>0</strong> - No Heart Disease Detected by the Model</p>'
        '<p><strong>1</strong> - Heart Disease Detected by the Model</p>'
        '</div>',
        unsafe_allow_html=True,
    )


st.warning(
    "**Medical disclaimer:** HeartWise AI is not a substitute for professional medical advice, "
    "diagnosis, or treatment. Consult a qualified healthcare professional for health decisions."
)
