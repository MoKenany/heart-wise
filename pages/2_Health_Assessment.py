import streamlit as st
from utils.prediction import make_prediction
from utils.ui import configure_page, render_sidebar

configure_page("Health Assessment")
render_sidebar()

if "step" not in st.session_state:
    st.session_state.step = 1
if "form_data" not in st.session_state:
    st.session_state.form_data = {}

step = st.session_state.step
form_data = st.session_state.form_data

st.markdown(
    '<div class="page-header"><h1>Health Assessment</h1>'
    '<p>Complete the three-step health information form.</p></div>',
    unsafe_allow_html=True,
)
progress_step = min(step, 3)
st.markdown(
    f'<p><strong>Step {progress_step} of 3</strong></p>'
    f'<div class="progress-track"><div class="progress-fill" style="width:{progress_step * 33.333}%"></div></div>',
    unsafe_allow_html=True,
)

with st.form(key=f"assessment_step_{step}", clear_on_submit=False):
    if step == 1:
        st.subheader("Personal Information")
        age = st.number_input("Age", min_value=1, max_value=120, value=int(form_data.get("Age", 30)), help="Age in years.")
        sex = st.selectbox("Sex", ["M", "F"], index=["M", "F"].index(form_data.get("Sex", "M")))
        left, right = st.columns(2)
        with right:
            submitted = st.form_submit_button("Next", type="primary", use_container_width=True)
        if submitted:
            form_data.update({"Age": age, "Sex": sex})
            st.session_state.step = 2
            st.rerun()

    elif step == 2:
        st.subheader("Heart Measurements")
        resting_bp = st.number_input("Resting Blood Pressure", min_value=50, max_value=250, value=int(form_data.get("RestingBP", 120)), help="Measured in mm Hg.")
        cholesterol = st.number_input("Cholesterol", min_value=100, max_value=600, value=int(form_data.get("Cholesterol", 200)), help="Measured in mg/dl.")
        fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", [0, 1], index=int(form_data.get("FastingBS", 0)), format_func=lambda v: "Yes" if v == 1 else "No")
        left, right = st.columns(2)
        with left:
            back = st.form_submit_button("Back", use_container_width=True)
        with right:
            submitted = st.form_submit_button("Next", type="primary", use_container_width=True)
        if back:
            form_data.update({"RestingBP": resting_bp, "Cholesterol": cholesterol, "FastingBS": fasting_bs})
            st.session_state.step = 1
            st.rerun()
        if submitted:
            form_data.update({"RestingBP": resting_bp, "Cholesterol": cholesterol, "FastingBS": fasting_bs})
            st.session_state.step = 3
            st.rerun()

    elif step == 3:
        st.subheader("Heart Activity & ECG")
        chest_pain = st.selectbox("Chest Pain Type", ["TA", "ATA", "NAP", "ASY"], index=["TA", "ATA", "NAP", "ASY"].index(form_data.get("ChestPainType", "TA")), help="TA: typical angina; ATA: atypical angina; NAP: non-anginal pain; ASY: asymptomatic.")
        resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"], index=["Normal", "ST", "LVH"].index(form_data.get("RestingECG", "Normal")))
        max_hr = st.number_input("Maximum Heart Rate", min_value=60, max_value=220, value=int(form_data.get("MaxHR", 150)), help="Measured in beats per minute.")
        exercise_angina = st.selectbox("Exercise-Induced Angina", ["Y", "N"], index=["Y", "N"].index(form_data.get("ExerciseAngina", "N")))
        oldpeak = st.number_input("Oldpeak", min_value=0.0, max_value=6.0, value=float(form_data.get("Oldpeak", 1.0)), step=0.1, help="ST depression induced by exercise.")
        st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"], index=["Up", "Flat", "Down"].index(form_data.get("ST_Slope", "Up")))
        left, right = st.columns(2)
        with left:
            back = st.form_submit_button("Back", use_container_width=True)
        with right:
            submitted = st.form_submit_button("Review Information", type="primary", use_container_width=True)
        if back:
            form_data.update({"ChestPainType": chest_pain, "RestingECG": resting_ecg, "MaxHR": max_hr, "ExerciseAngina": exercise_angina, "Oldpeak": oldpeak, "ST_Slope": st_slope})
            st.session_state.step = 2
            st.rerun()
        if submitted:
            form_data.update({"ChestPainType": chest_pain, "RestingECG": resting_ecg, "MaxHR": max_hr, "ExerciseAngina": exercise_angina, "Oldpeak": oldpeak, "ST_Slope": st_slope})
            st.session_state.step = 4
            st.rerun()

    elif step == 4:
        st.subheader("Review Your Information")
        labels = [
            ("Age", "years"), ("Sex", ""), ("ChestPainType", ""),
            ("RestingBP", "mm Hg"), ("Cholesterol", "mg/dl"),
            ("FastingBS", ""), ("RestingECG", ""), ("MaxHR", "bpm"),
            ("ExerciseAngina", ""), ("Oldpeak", ""), ("ST_Slope", ""),
        ]
        review_items = []
        for name, unit in labels:
            value = "Yes" if name == "FastingBS" and form_data.get(name) == 1 else (
                "No" if name == "FastingBS" else form_data.get(name)
            )
            suffix = f" {unit}" if unit else ""
            review_items.append(
                f'<div class="review-item"><strong>{name}</strong><span>{value}{suffix}</span></div>'
            )
        st.markdown(f'<div class="review-grid">{"".join(review_items)}</div>', unsafe_allow_html=True)

        left, center, right = st.columns([1, 1, 1])
        with left:
            back = st.form_submit_button("Back", use_container_width=True)
        with right:
            analyze = st.form_submit_button("Analyze My Data", type="primary", use_container_width=True)
        if back:
            st.session_state.step = 3
            st.rerun()
        if analyze:
            try:
                st.session_state.prediction = make_prediction(form_data)
                st.switch_page("pages/3_Results_Dashboard.py")
            except Exception as exc:
                st.error(f"The assessment could not be submitted: {exc}")
