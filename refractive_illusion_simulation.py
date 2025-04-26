"""
Refractive Illusion Simulation

This script simulates our theory about how a shrinking void inside a black hole could create 
the appearance of an expanding universe through refractive illusion.

When run standalone, this script will display the simulation without requiring the full application.
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import pandas as pd

from components.cosmic_connections_tab import render_cosmic_connections_tab

if __name__ == "__main__":
    st.set_page_config(
        page_title="Refractive Illusion Simulation", 
        layout="wide",
        initial_sidebar_state="collapsed"
    )
    
    # Add a title at the top
    st.title("Black Hole Refractive Illusion Simulation")
    st.markdown("""
    ### Understanding the Cosmic Expansion Illusion
    
    This simulation demonstrates our theory that cosmic expansion might be an optical illusion created by 
    viewing the universe from inside a black hole with a shrinking central void.
    
    The simulation below includes:
    - The "Crystal Ball" refractive model
    - Cosmic zooming effect visualization 
    - Black hole collapse cycle diagrams
    - Gravity tunneling escape mechanism
    
    Note: This is a simplified visualization of complex theoretical physics concepts.
    """)
    
    # Create a button to transition to the full interface
    if st.button("View Full Interactive Interface", type="primary"):
        st.session_state.show_full_interface = True
    else:
        st.session_state.show_full_interface = False
    
    # Either show simplified visualization or full tab
    if st.session_state.get('show_full_interface', False):
        render_cosmic_connections_tab()
    else:
        # Show a simplified version of the refractive illusion model
        st.subheader("Refractive Illusion Simplified Model")
        
        # Create a basic visualization
        fig = go.Figure()
        
        # Create outer sphere (observable universe boundary)
        outer_radius = 10.0
        u, v = np.mgrid[0:2*np.pi:40j, 0:np.pi:20j]
        x_outer = outer_radius * np.cos(u) * np.sin(v)
        y_outer = outer_radius * np.sin(u) * np.sin(v)
        z_outer = outer_radius * np.cos(v)
        
        # Create inner void sphere
        void_size = 3.0
        x_inner = void_size * np.cos(u) * np.sin(v)
        y_inner = void_size * np.sin(u) * np.sin(v)
        z_inner = void_size * np.cos(v)
        
        # Add outer sphere
        fig.add_trace(go.Surface(
            x=x_outer, y=y_outer, z=z_outer,
            colorscale=[[0, 'rgb(200, 200, 250)'], [1, 'rgb(200, 200, 250)']],
            opacity=0.3,
            showscale=False,
            name="Observable Universe Boundary"
        ))
        
        # Add inner void sphere
        fig.add_trace(go.Surface(
            x=x_inner, y=y_inner, z=z_inner,
            colorscale=[[0, 'rgb(50, 50, 50)'], [1, 'rgb(50, 50, 50)']],
            opacity=0.8,
            showscale=False,
            name="Void"
        ))
        
        # Update layout
        fig.update_layout(
            title="Crystal Ball Model of a Black Hole Universe",
            scene=dict(
                xaxis_title="",
                yaxis_title="",
                zaxis_title="",
                aspectmode='cube',
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                )
            ),
            height=600
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        ### Key Insights
        
        1. **Refractive Illusion**: If we consider the possibility that our universe exists within a black hole, 
        with a shrinking void at its center, the refractive properties could create an optical illusion of expansion.
        
        2. **Zooming Effect**: As the void shrinks, distant objects appear to move away from us 
        when in reality, it's the refractive medium changing.
        
        3. **Black Hole Collapse Cycle**: When a black hole void completely collapses, it may trigger 
        a new big bang, suggesting a recursive, cyclical cosmos.
        
        4. **Gravity Tunneling**: This approach raises the question of whether advanced civilizations 
        could escape the cycle through "gravity tunneling" - essentially exiting through the event horizon 
        before the collapse triggers a new big bang.
        
        5. **Great Filter**: The requirement to develop gravity tunneling technology could represent 
        a cosmic "filter" for advanced civilizations.
        """)
            
        st.caption("Click the 'View Full Interactive Interface' button for the complete simulation.")