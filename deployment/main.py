"""Main application entry point with minimal dependencies for deployment"""
import streamlit as st

# Must be first Streamlit command
st.set_page_config(
    page_title="Quantum Computing Educational Platform",
    page_icon="🌌",
    layout="wide"
)

# Import minimal components
from components.quantum_logarithmic_harmonic_logging_simple import render_quantum_logarithmic_harmonic_logging
from components.information_preservation import render_information_preservation

# Initialize session state if needed
if 'active_tab' not in st.session_state:
    st.session_state.active_tab = 'Home'
if 'build_version' not in st.session_state:
    st.session_state.build_version = "7.3.0"
if 'build_date' not in st.session_state:
    st.session_state.build_date = "April 20, 2025 (Streamlined Interface)"

def render_home():
    """Render simplified home tab content"""
    st.title("🌌 Quantum Harmonic Symphony Platform")
    
    # Introduction section with technology reveal style
    st.write("""
    ## Introducing Quantum Harmonic Symphony
    
    A revolutionary quantum-inspired computational framework that transcends conventional 
    boundaries between mathematics, music, and quantum mechanics.
    """)
    
    # Latest enhancements section
    st.subheader("🔬 Latest System Enhancements")
    
    st.success("### Quantum Logarithmic Harmonic Logging 🔄 NEW!")
    st.write("""
    Revolutionary system that achieves 99% overhead reduction through specialized morse/binary pattern matching 
    and chunking schemes with Library of Babel structural indexing. Integrates musical theory with vortex mathematics (3-6-9) 
    and recursive fractal mapping to quantify gravitational logarithmic gradients in cymatic tensor structures. 
    """)
    if st.button("Explore Quantum Logarithmic Harmonic Logging", key="home_quantum_logging"):
        st.session_state.active_tab = "Quantum Logarithmic Harmonic Logging"

    st.info("""
    ## Build Information
    
    **Version:** 7.3.0  
    **Build Date:** April 20, 2025 (Streamlined Interface)  
    **Features:** Quantum Logarithmic Harmonic Logging, Morse Binary Coding, Library of Babel Structural Indexing
    """)

def render_tabs():
    """Render tab content using session state to track active tab"""
    
    # Navigation sidebar 
    with st.sidebar:
        st.title("Navigation")
        
        # Main navigation buttons
        if st.button("🏠 Home", key="btn_Home", use_container_width=True):
            st.session_state.active_tab = "Home"
        if st.button("📊 Quantum Logarithmic Harmonic Logging", key="btn_Logging", use_container_width=True):
            st.session_state.active_tab = "Quantum Logarithmic Harmonic Logging"
        if st.button("📚 Complete Theoretical Documentation", key="btn_Docs", use_container_width=True):
            st.session_state.active_tab = "Complete Documentation"
        
        # Display build information
        st.write("---")
        st.caption(f"Version {st.session_state.build_version} | {st.session_state.build_date}")
        st.caption("© 2025 Quantum Harmonic Symphony")
    
    # Display selected tab content
    if st.session_state.active_tab == "Home":
        render_home()
    elif st.session_state.active_tab == "Quantum Logarithmic Harmonic Logging":
        render_quantum_logarithmic_harmonic_logging()
    elif st.session_state.active_tab == "Complete Documentation":
        render_information_preservation()

if __name__ == "__main__":
    render_tabs()