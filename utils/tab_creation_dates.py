"""
Tab Creation Date Utility

This utility provides a consistent way to add creation dates to tabs
without affecting functionality or creating errors.
"""

import streamlit as st

def add_creation_date(date_string):
    """
    Add a creation date footer to a tab in a consistent, non-intrusive way.
    
    Args:
        date_string: The creation date in YYYY-MM-DD format
    """
    # Add creation date with better visibility and positioning
    st.markdown("---")
    st.markdown(
        f'<div style="text-align: center; font-size: 11px; color: #666; margin-top: 20px; padding: 5px; background-color: #f8f9fa; border-radius: 5px;">Tab Created: {date_string}</div>',
        unsafe_allow_html=True
    )

# Tab creation dates based on platform evolution timeline
TAB_CREATION_DATES = {
    "Home": "2024-11-15",
    "Musical Calculus Systems": "2024-11-20", 
    "Logarithmic Fractal Gradient": "2024-11-25",
    "AI Expert Assistant": "2024-12-01",
    "Learning Insights": "2024-12-05",
    "AI Training": "2024-12-10",
    "Binary Standing Wave Optimization": "2024-12-15",
    "Convergent Multidimensional Fractal Calculus": "2024-12-20",
    "Fractal String Convergence": "2024-12-25",
    "Fractal Cymatic Blending": "2025-01-05",
    "Reciprocal Scaling Factor": "2025-01-10",
    "Enhanced E=mc³": "2025-01-15",
    "Allspark": "2025-01-20",
    "Enhanced Configuration": "2025-01-25",
    "Phase Polar Tensor Framework": "2025-02-01",
    "Tesla Multiplex Findings": "2025-02-05",
    "Vortex Logic Framework": "2025-02-10",
    "Triple Nested Ultrasonic Stability": "2025-02-15",
    "Solid-State Wave Calculus": "2025-02-20",
    "Polar Spin Node Theory": "2025-02-25",
    "Boson Symmetry Energy": "2025-03-01",
    "Triple Aligned Logic": "2025-03-05",
    "Multidimensional Boundary Crossing": "2025-03-10",
    "The Butterfly Effect": "2025-03-15",
    "Biochemical Logic": "2025-03-20",
    "Logic Resonance": "2025-03-25",
    "Nuclear Energy": "2025-04-01",
    "Wave Fusion": "2025-04-05",
    "DR Wave Fusion": "2025-04-10",
    "Tesla Configuration Dashboard": "2025-04-15",
    "DR Configuration Tutorial": "2025-04-20",
    "Advanced DR Proton": "2025-04-25",
    "Wave Fission": "2025-05-01",
    "Multidimensional Capacitor": "2025-05-05",
    "Advanced Capacitor": "2025-05-10",
    "Circuit Design": "2025-05-15",
    "Differential Coupling OAM": "2025-05-18",
    "Plasma Light Sound Circuit": "2025-05-20",
    "Temporal Energy Circuits": "2025-05-22",
    "Conjugate Circuits": "2025-05-24",
    "Poetic Device Conjugate Circuit": "2025-05-25",
    "E9 Lie Group Extension": "2025-05-26",
    "Orthogonal Light Phenomenon": "2025-05-27",
    "Enneagonal Circuit Optimization": "2025-05-28",
    "Custom Sequence Analyzer": "2025-05-29",
    "AI Brain Architecture": "2025-05-29",
    "Solid State AI Brain Architecture": "2025-05-29",
    "Bio-Chemical AI Brain Optimization": "2025-05-29",
    "Optimized AI Brain Configurations": "2025-05-29",
    "Tree of Life Flutter Chaos": "2025-05-30"
}

def get_creation_date(tab_name):
    """
    Get the creation date for a specific tab.
    
    Args:
        tab_name: The name of the tab
        
    Returns:
        The creation date string, or a default date if not found
    """
    return TAB_CREATION_DATES.get(tab_name, "2024-11-15")