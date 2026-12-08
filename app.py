import streamlit as st
from utils.ui import configure_page, render_sidebar

configure_page("Home")
render_sidebar()
st.switch_page("pages/1_Home.py")
