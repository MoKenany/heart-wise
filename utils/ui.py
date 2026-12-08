from pathlib import Path
import pandas as pd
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
    st.session_state.heartwise_active_page = title
    if "heartwise_dark_mode" not in st.session_state:
        st.session_state.heartwise_dark_mode = False

    css_path = PROJECT_DIR / "assets" / "styles.css"
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)
    if st.session_state.heartwise_dark_mode:
        dark_css_path = PROJECT_DIR / "assets" / "dark-theme.css"
        if dark_css_path.exists():
            st.markdown(
                f"<style>{dark_css_path.read_text(encoding='utf-8')}</style>",
                unsafe_allow_html=True,
            )


def render_sidebar():
    active_page = st.session_state.get("heartwise_active_page", "Home")
    with st.sidebar:
        logo = ASSETS_DIR / "logo.svg"
        if logo.exists():
            st.image(str(logo), width=56)
        st.markdown("### HeartWise AI")
        st.caption("Understand Your Heart Health.")
        st.markdown("---")

        pages = (
            ("Home", "pages/1_Home.py", ":material/home:"),
            ("Health Assessment", "pages/2_Health_Assessment.py", ":material/monitor_heart:"),
            ("Results Dashboard", "pages/3_Results_Dashboard.py", ":material/analytics:"),
            ("Heart Health Guide", "pages/4_Heart_Health_Guide.py", ":material/lightbulb:"),
            ("About", "pages/5_About.py", ":material/info:"),
        )
        for label, page_path, icon in pages:
            if st.button(
                label,
                icon=icon,
                type="primary" if label == active_page else "secondary",
                use_container_width=True,
                key=f"sidebar-nav-{label.lower().replace(' ', '-')}",
            ):
                st.switch_page(page_path)

        with st.container(key="sidebar-footer"):
            is_dark = st.session_state.heartwise_dark_mode
            if st.button(
                "Switch to light mode" if is_dark else "Switch to dark mode",
                icon=":material/light_mode:" if is_dark else ":material/dark_mode:",
                use_container_width=True,
                key="heartwise_theme_toggle",
            ):
                st.session_state.heartwise_dark_mode = not is_dark
                st.rerun()


def render_dataframe(dataframe: pd.DataFrame):
    if not st.session_state.get("heartwise_dark_mode", False):
        st.table(dataframe)
        return

    table_html = dataframe.to_html(
        index=False,
        border=0,
        classes="heartwise-data-table",
        escape=True,
    )
    st.markdown(
        f'<div class="heartwise-table-container">{table_html}</div>',
        unsafe_allow_html=True,
    )
