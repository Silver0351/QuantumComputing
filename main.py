import streamlit as st
from components.virtual_environment import render_virtual_environment

# Set page configuration
st.set_page_config(
    page_title="Quantum Computing Educational Platform",
    page_icon="🌌",
    layout="wide"
)

# Render the main virtual environment interface
render_virtual_environment()