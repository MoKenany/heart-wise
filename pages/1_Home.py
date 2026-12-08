import streamlit as st
import base64
from utils.ui import configure_page, render_sidebar, ASSETS_DIR

configure_page("Home")
render_sidebar()

hero = ASSETS_DIR / "hero_heart_anatomy.jpg"
hero_left, hero_right = st.columns([1.12, 0.88], gap="large", vertical_alignment="center")

with hero_left: 
    st.markdown(
        '<div class="eyebrow"><span class="eyebrow-dot"></span>AI-powered heart health awareness</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<h1 class="hero-title">Understand Your<br><span class="teal-text">Heart Health.</span></h1>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="hero-lead">Complete a guided health assessment and receive a clear binary '
        'classification from the existing HeartWise machine learning model.</p>',
        unsafe_allow_html=True,
    )
    button_col, privacy_col = st.columns([0.48, 0.52], gap="medium")
    with button_col:
        if st.button("Start Assessment", type="primary", use_container_width=True):
            st.switch_page("pages/2_Health_Assessment.py")
    with privacy_col:
        st.markdown(
            '<div class="privacy-note"><span>✓</span><div><strong>Private flow</strong><small>No account required</small></div></div>',
            unsafe_allow_html=True,
        )
    metric_a, metric_b, metric_c = st.columns(3)
    for metric, (value, label) in zip(
        (metric_a, metric_b, metric_c),
        (("11", "Health inputs"), ("3", "Simple steps"), ("2", "Model outputs")),
    ):
        with metric:
            st.markdown(
                f'<div class="hero-metric"><strong>{value}</strong><span>{label}</span></div>',
                unsafe_allow_html=True,
            )

with hero_right:
    if hero.exists():
        st.markdown(
            f'<div class="medical-visual">'
            f'<div class="orbit orbit-one"></div>'
            f'<div class="orbit orbit-two"></div>'
            f'<img src="data:image/jpeg;base64,{base64.b64encode(hero.read_bytes()).decode()}" '
            f'alt="Medical heart illustration">'
            f'<div class="floating-chip chip-top"><span class="chip-icon">♥</span><div><small>Model category</small><strong>Binary</strong></div></div>'
            f'<div class="floating-chip chip-bottom"><span class="live-dot"></span><div><small>Assessment</small><strong>Guided in 3 steps</strong></div></div>'
            f'</div>',
            unsafe_allow_html=True,
        )

st.markdown('<div class="section-heading"><span>THE PROCESS</span><h2>Three steps. One clear result.</h2></div>', unsafe_allow_html=True)
step_cols = st.columns(3, gap="medium")
steps = [
    ("01", "A", "Share your information", "Complete three short sections with clear descriptions."),
    ("02", "AI", "AI model processes", "The existing model evaluates the 11 submitted features."),
    ("03", "R", "Review your result", "View the binary output and your submitted data summary."),
]
for col, (number, icon, title, description) in zip(step_cols, steps):
    with col:
        st.markdown(
            f'<div class="process-card">'
            f'<div class="process-top"><span class="process-icon">{icon}</span><span class="process-number">{number}</span></div>'
            f'<h3>{title}</h3><p>{description}</p>'
            f'</div>',
            unsafe_allow_html=True,
        )

st.markdown('<div class="section-heading compact"><span>HEALTH PROFILE</span><h2>What you will be asked</h2></div>', unsafe_allow_html=True)
parameters = [
    ("P", "Personal", "Age, Sex", "1"),
    ("H", "Heart measurements", "Blood pressure, cholesterol, fasting blood sugar", "2"),
    ("ECG", "Activity & ECG", "Chest pain, ECG, max heart rate, angina, Oldpeak, ST slope", "3"),
]
cols = st.columns(3)
for col, (icon, title, text, step) in zip(cols, parameters):
    with col:
        st.markdown(
            f'<div class="profile-card">'
            f'<div class="profile-head"><span class="profile-icon">{icon}</span><span>Step {step}</span></div>'
            f'<h3>{title}</h3><p>{text}</p>'
            f'<div class="profile-line"></div>'
            f'</div>',
            unsafe_allow_html=True,
        )

st.markdown('<div class="section-heading compact"><span>DAILY WELLNESS</span><h2>Small habits for heart-aware living</h2></div>', unsafe_allow_html=True)
tips = [
    ("N", "Nutrition", "nutrition.jpg", "Choose varied, balanced meals."),
    ("A", "Physical activity", "physical_activity.jpg", "Make regular movement part of your routine."),
    ("S", "Quality sleep", "sleep.jpg", "Keep a consistent sleep schedule."),
]
cols = st.columns(3)
for col, (icon, title, filename, text) in zip(cols, tips):
    with col:
        image = ASSETS_DIR / filename
        if image.exists():
            encoded = base64.b64encode(image.read_bytes()).decode()
            st.markdown(
                f'<div class="guide-card">'
                f'<div class="guide-image"><img src="data:image/jpeg;base64,{encoded}" alt="{title}"></div>'
                f'<div class="tip-title"><strong>{title}</strong></div>'
                f'<p class="tip-text">{text}</p>'
                f'</div>',
                unsafe_allow_html=True,
            )

st.info(
    "**Medical disclaimer:** HeartWise AI is an educational machine learning demonstration "
    "and does not provide a confirmed diagnosis or replace professional medical advice."
)
