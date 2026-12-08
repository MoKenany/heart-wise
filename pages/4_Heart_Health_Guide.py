import streamlit as st
import base64
from utils.ui import configure_page, render_sidebar, ASSETS_DIR

configure_page("Heart Health Guide")
render_sidebar()

st.markdown(
    '<div class="page-header"><h1>Heart Health Guide</h1>'
    '<p>Simple, general habits that support everyday heart health.</p></div>',
    unsafe_allow_html=True,
)

tips = [
    ("Healthy Nutrition", "nutrition.jpg", "Choose a variety of vegetables, fruits, whole grains, and lean protein sources.", ["Use less added sugar and high-salt foods.", "Build balanced meals with portion variety."]),
    ("Regular Physical Activity", "physical_activity.jpg", "Find movement you enjoy and make it part of your regular routine.", ["Start gradually and increase at a comfortable pace.", "Walking, swimming, and cycling are common options."]),
    ("Quality Sleep", "sleep.jpg", "A consistent sleep schedule supports overall health and daily wellbeing.", ["Keep a regular bedtime and wake time.", "Create a calm, dark sleeping environment."]),
    ("Avoid Smoking", None, "Avoiding tobacco is one of the most important steps for cardiovascular health.", ["Ask a healthcare professional about cessation support.", "Avoid secondhand smoke when possible."]),
    ("Managing Stress", "stress_management.jpg", "Manage stress with simple relaxation practices and social support.", ["Try slow breathing, mindfulness, or gentle movement.", "Make time for activities that help you recharge."]),
    ("Regular Health Checkups", "health_checkup.jpg", "Routine visits help healthcare professionals monitor your health over time.", ["Discuss personal screening needs with your provider.", "Keep track of any advice or follow-up appointments."]),
]

for index in range(0, len(tips), 2):
    cols = st.columns(2, gap="large")
    for col, (title, filename, description, actions) in zip(cols, tips[index:index + 2]):
        with col:
            image_html = ""
            if filename:
                image = ASSETS_DIR / filename
                if image.exists():
                    image_html = (
                        '<div class="guide-image">'
                        f'<img src="data:image/jpeg;base64,{base64.b64encode(image.read_bytes()).decode()}" alt="{title}">'
                        '</div>'
                    )
            action_html = "".join(f"<li>{action}</li>" for action in actions)
            st.markdown(
                '<div class="guide-card guide-grid-card">'
                f'{image_html}<h3>{title}</h3><p>{description}</p><ul>{action_html}</ul>'
                '</div>',
                unsafe_allow_html=True,
            )
