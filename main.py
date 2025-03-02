import streamlit as st
from components.quantum_concepts_new import render_concepts

def main():
    """Main application entry point"""
    st.set_page_config(
        page_title="Quantum Computing Educational Platform",
        page_icon="⚛️",
        layout="wide"
    )

    render_concepts()

if __name__ == "__main__":
    main()