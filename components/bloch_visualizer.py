import streamlit as st
import streamlit.components.v1 as components

def render_bloch_network():
    """Render the interactive Bloch sphere network visualization"""
    # Load the HTML file
    with open('assets/bloch_network.html', 'r') as f:
        html_content = f.read()
    
    # Embed the visualization with appropriate height
    components.html(html_content, height=600)

def show_bloch_network_controls():
    """Show controls for the Bloch network visualization"""
    st.sidebar.markdown("### 🎮 Visualization Controls")
    
    # Add control explanations
    st.sidebar.markdown("""
    **Transform Modes:**
    - **Quantum Evolution**: Orbital motion showing state transitions
    - **Holographic Flow**: Wave-like motion demonstrating calculus interpolation
    - **Tonal Matrix**: Pulsing motion representing Gibberlink encoding
    """)
