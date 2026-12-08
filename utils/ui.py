from pathlib import Path
import streamlit as st

PROJECT_DIR = Path(__file__).parent.parent
ASSETS_DIR = PROJECT_DIR / "assets" / "images"


def configure_page(title: str):
    st.set_page_config(
        page_title=f"{title} | HeartWise AI",
        page_icon=str(ASSETS_DIR / "favicon.png"),
        layout="wide",
        initial_sidebar_state="expanded",
    )
    css_path = PROJECT_DIR / "assets" / "styles.css"
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def render_sidebar():
    with st.sidebar:
        logo = ASSETS_DIR / "logo.svg"
        if logo.exists():
            st.image(str(logo), width=56)
        st.markdown("### HeartWise AI")
        st.caption("Understand Your Heart Health.")
        st.markdown("---")

    st.sidebar.page_link("pages/1_Home.py", label="Home", icon=":material/home:")
    st.sidebar.page_link("pages/2_Health_Assessment.py", label="Health Assessment", icon=":material/monitor_heart:")
    st.sidebar.page_link("pages/3_Results_Dashboard.py", label="Results Dashboard", icon=":material/analytics:")
    st.sidebar.page_link("pages/4_Heart_Health_Guide.py", label="Heart Health Guide", icon=":material/lightbulb:")
    st.sidebar.page_link("pages/5_About.py", label="About", icon=":material/info:")
