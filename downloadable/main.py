import streamlit as st
from components.virtual_environment import render_virtual_environment

def main():
    st.set_page_config(
        page_title="Quantum Computing Virtual Environment",
        page_icon="🌌",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    render_virtual_environment()

if __name__ == "__main__":
    main()
