import streamlit as st
from components.quantum_concepts import render_concepts

def main():
    """Main application entry point"""
    st.set_page_config(
        page_title="⚛️ Quantum Computing Platform",
        page_icon="🔮",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Add sidebar navigation
    st.sidebar.title("Navigation")

    # Main content
    render_concepts()

if __name__ == "__main__":
    main()