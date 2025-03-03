import streamlit as st
import streamlit.components.v1 as components

def render_holographic_calc():
    """Render the holographic calculus visualization"""
    # Load the HTML file
    with open('assets/holographic_calc.html', 'r') as f:
        html_content = f.read()
    
    # Embed the visualization with appropriate height
    components.html(html_content, height=600)

def show_holographic_controls():
    """Show controls for the holographic visualization"""
    st.sidebar.markdown("### 🎯 Holographic Controls")
    
    # Add control explanations
    st.sidebar.markdown("""
    **Interactive Features:**
    - Drag the red and blue points to manipulate boundary states
    - Observe the corresponding geodesic in the bulk space
    - Monitor the quantum state transitions in real-time
    """)
