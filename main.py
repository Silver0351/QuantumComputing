"""Main application entry point with consolidated layout"""
import streamlit as st
from components.bloch_visualizer import render_quantum_states_section 
from components.coherence_superiority import render_coherence_superiority_content
from components.quantum_compression import render_compression_demo

# Configure Streamlit page - this must be the first Streamlit command
st.set_page_config(
    page_title="Quantum Computing Educational Platform",
    page_icon="🌌",
    layout="wide"
)

# Initialize session state if needed
if 'active_tab' not in st.session_state:
    st.session_state.active_tab = 'Home'

def render_home():
    """Render home tab content"""
    st.title("🌌 Quantum Computing Educational Platform")
    st.markdown("""
    Welcome to our advanced quantum computing platform. This interactive environment 
    allows you to explore and understand complex quantum concepts through:

    - Interactive visualizations
    - Real-time quantum simulations
    - Advanced state analysis tools
    - Performance optimization metrics
    """)

def main():
    """Main application entry point"""
    try:
        # Sidebar navigation
        st.sidebar.title("🌌 Navigation")

        # Main navigation tabs
        if st.sidebar.button("🏠 Home", key="nav_home"):
            st.session_state.active_tab = "Home"
        if st.sidebar.button("🎯 Quantum Visualization", key="nav_vis"):
            st.session_state.active_tab = "Quantum Visualization"
        if st.sidebar.button("💫 Coherence Superiority", key="nav_coherence"):
            st.session_state.active_tab = "Coherence Superiority"
        if st.sidebar.button("📊 Quantum Compression", key="nav_compression"):
            st.session_state.active_tab = "Quantum Compression"

        # Render active tab content
        if st.session_state.active_tab == "Home":
            render_home()
        elif st.session_state.active_tab == "Quantum Visualization":
            render_quantum_states_section()
        elif st.session_state.active_tab == "Coherence Superiority":
            render_coherence_superiority_content()
        elif st.session_state.active_tab == "Quantum Compression":
            render_compression_demo()

    except Exception as e:
        st.error("An error occurred while rendering the application. Please refresh the page.")

if __name__ == "__main__":
    main()