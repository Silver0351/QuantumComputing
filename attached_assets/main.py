import streamlit as st
import numpy as np
from components.downloads_manager import render_downloads_section

# Set page configuration
st.set_page_config(
    page_title="Quantum Computing Educational Platform",
    page_icon="🌌",
    layout="wide"
)

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = 'home'

def navigation():
    """Render the navigation sidebar"""
    with st.sidebar:
        st.title("Navigation")

        # Basic navigation buttons
        if st.button("🏠 Home", key="nav_home"):
            st.session_state.page = 'home'
        if st.button("🔍 Quantum States", key="nav_quantum"):
            st.session_state.page = 'quantum_states'
        if st.button("📚 Library", key="nav_library"):
            st.session_state.page = 'library'
        if st.button("🧮 Hatori Tensor Axioms", key="nav_hatori"):
            st.session_state.page = 'hatori'
        if st.button("🔄 Spin Networks", key="nav_spin"):
            st.session_state.page = 'spin_networks'
        if st.button("📥 Downloads", key="nav_downloads"):
            st.session_state.page = 'downloads'

def render_spin_networks():
    """Render a minimal spin networks page"""
    st.title("🔄 Spin Networks")
    st.write("Spin Networks visualization coming soon.")

def main():
    """Main application entry point"""
    # Render navigation
    navigation()

    # Simple page routing
    if st.session_state.page == 'home':
        st.title("🌌 Quantum Computing Platform")
    elif st.session_state.page == 'spin_networks':
        render_spin_networks()
    elif st.session_state.page == 'downloads':
        render_downloads_section()

if __name__ == "__main__":
    main()