import streamlit as st
import numpy as np
import plotly.graph_objects as go
from typing import Dict, Any
from .tab_state_manager import tab_state_manager

def render_secret_state_analysis():
    """Render the secret state analysis visualization"""
    st.header("🔐 Quantum Secret State Analysis")
    
    st.markdown("""
    This module analyzes quantum states using advanced visualization techniques to explore
    hidden patterns and correlations in quantum data.
    """)

    # Get current tab state
    tab_state = tab_state_manager.get_tab_state("Secret State Analysis")
    if not tab_state:
        st.error("Failed to load tab state")
        return

    # Create columns for layout
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("State Vector Analysis")
        theta = tab_state.get('theta', 0.9273)  # Default values from our database
        phi = tab_state.get('phi', 1.2217)
        amplitude = tab_state.get('amplitude', 0.96)
        
        # Display state parameters
        st.metric("State Vector Amplitude", f"{amplitude:.3f}")
        st.metric("Theta (Polar Angle)", f"{theta:.3f}")
        st.metric("Phi (Azimuthal Angle)", f"{phi:.3f}")
        
        # Add interactive controls
        st.markdown("### 🎮 Analysis Controls")
        analysis_mode = st.selectbox(
            "Select Analysis Mode",
            ["Standard", "Advanced", "Holographic"],
            key="analysis_mode"
        )

    with col2:
        st.subheader("Quantum State Visualization")
        fig = create_state_visualization(theta, phi, amplitude)
        st.plotly_chart(fig, use_container_width=True)
    
    # State composition section
    st.subheader("State Composition")
    st.markdown("""
    The quantum state can be represented as:
    |ψ⟩ = α|0⟩ + β|1⟩
    
    where:
    - α = cos(θ/2)
    - β = e^(iφ)sin(θ/2)
    """)
    
    # Calculate state vector components
    alpha = amplitude * np.cos(theta/2)
    beta = amplitude * np.exp(1j * phi) * np.sin(theta/2)
    
    # Display probabilities
    prob_0 = abs(alpha)**2
    prob_1 = abs(beta)**2
    
    cols = st.columns(2)
    with cols[0]:
        st.metric("|0⟩ Probability", f"{prob_0:.3f}")
    with cols[1]:
        st.metric("|1⟩ Probability", f"{prob_1:.3f}")

def create_state_visualization(theta: float, phi: float, amplitude: float = 1.0) -> go.Figure:
    """Create interactive Bloch sphere visualization"""
    # Calculate the point on the Bloch sphere
    x = amplitude * np.sin(theta) * np.cos(phi)
    y = amplitude * np.sin(theta) * np.sin(phi)
    z = amplitude * np.cos(theta)
    
    # Create sphere
    u = np.linspace(0, 2*np.pi, 100)
    v = np.linspace(0, np.pi, 100)
    x_sphere = np.outer(np.cos(u), np.sin(v))
    y_sphere = np.outer(np.sin(u), np.sin(v))
    z_sphere = np.outer(np.ones(100), np.cos(v))
    
    # Create figure
    fig = go.Figure()
    
    # Add sphere surface
    fig.add_trace(go.Surface(
        x=x_sphere, y=y_sphere, z=z_sphere,
        opacity=0.3,
        colorscale='Blues',
        showscale=False
    ))
    
    # Add state vector
    fig.add_trace(go.Scatter3d(
        x=[0, x], y=[0, y], z=[0, z],
        mode='lines+markers',
        line=dict(color='red', width=5),
        marker=dict(size=[1, 8], color='red')
    ))
    
    # Add basis state labels
    fig.add_trace(go.Scatter3d(
        x=[0], y=[0], z=[1],
        mode='markers+text',
        text=['|0⟩'],
        textposition='top center',
        marker=dict(size=1, opacity=0)
    ))
    fig.add_trace(go.Scatter3d(
        x=[0], y=[0], z=[-1],
        mode='markers+text',
        text=['|1⟩'],
        textposition='bottom center',
        marker=dict(size=1, opacity=0)
    ))
    
    # Update layout
    fig.update_layout(
        title=dict(
            text="Secret State Visualization",
            x=0.5,
            y=0.95
        ),
        scene=dict(
            xaxis=dict(title="X", showbackground=False),
            yaxis=dict(title="Y", showbackground=False),
            zaxis=dict(title="Z", showbackground=False),
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.5),
                up=dict(x=0, y=0, z=1)
            )
        ),
        margin=dict(l=0, r=0, t=30, b=0)
    )
    
    return fig
