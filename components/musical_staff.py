"""
Musical Staff Visualization Component

This module provides a clean implementation of musical staff visualization
for the Musical Calculus Notation system.
"""

import streamlit as st

def render_tesla_oscillation_staff():
    """
    Render a clean Tesla Oscillation musical staff visualization.
    """
    # First display the explanation
    st.markdown("### Musical Notation Visualization")
    st.markdown("""
    This visualization represents the computational string using musical notation.
    
    * **Horizontal axis**: Time position
    * **Vertical axis**: Pitch (note)
    * **Note size**: Duration (larger = longer note)
    * **Opacity**: Velocity/intensity
    * **Color**: Note color (based on chromatic scale)
    * **Star symbol**: Tesla nodes (digital root 3, 6, or 9)
    """)
    
    # Then display just the clean musical staff image
    st.markdown("#### Musical Notation: Tesla Oscillation")
    st.image("assets/tesla_staff_clean_only.png", use_container_width=True)

def render_polyphonic_staff():
    """
    Render a clean multi-voice polyphonic staff visualization.
    """
    # Title and explanation above the clean image
    st.markdown("#### Musical Calculus Notation: Polyphonic Computational Strings")
    
    st.markdown("""
    This visualization shows multiple computational strings arranged in a polyphonic framework.
    Each voice (Violin 1, Violin 2, Violin 3, Bass) represents a different mathematical trajectory.
    The combined patterns reveal higher-dimensional relationships through temporal alignment.
    """)
    
    # Display the polyphonic staff image
    st.image("assets/polyphonic_staff_clean.png", use_container_width=True)