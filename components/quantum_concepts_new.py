import streamlit as st
import numpy as np
from math import cos, sin, pi
import plotly.graph_objects as go
from datetime import datetime
from utils.math_renderer import render_quantum_state, render_math_equation
from utils.temporal_math_index import temporal_math_index

def render_concepts():
    """Main entry point for quantum concepts visualization"""
    st.title("Quantum Computing Educational Platform")

    # Main navigation tabs from ea8032b8
    tabs = st.tabs([
        "Introduction",
        "Quantum States",
        "Quantum Gates",
        "Error Correction",
        "Topological Protection"
    ])

    # Initialize page content
    with tabs[0]:
        render_introduction()
    with tabs[1]:
        render_quantum_states()
    with tabs[2]:
        render_quantum_gates()
    with tabs[3]:
        render_error_correction()
    with tabs[4]:
        render_topological_protection()

def render_introduction():
    """Render introduction page"""
    st.header("Welcome to Quantum Computing")
    st.write("""
    This educational platform provides interactive learning experiences for quantum computing concepts.
    Use the tabs above to explore different topics.
    """)

def render_quantum_states():
    """Render quantum states visualization"""
    st.header("Quantum States")

    # Interactive controls
    col1, col2 = st.columns(2)
    with col1:
        theta = st.slider("θ (Polar angle)", 0.0, pi, pi/2, 0.01)
    with col2:
        phi = st.slider("φ (Azimuthal angle)", 0.0, 2*pi, 0.0, 0.01)

    # Create and display Bloch sphere
    fig = create_bloch_sphere(theta, phi)
    st.plotly_chart(fig, use_container_width=True)

    # Calculate and display state values
    alpha = cos(theta/2)
    beta = sin(theta/2) * complex(cos(phi), sin(phi))

    # Store in temporal index
    temporal_math_index.store_calculation(
        f"state_{datetime.now().isoformat()}",
        {'theta': theta, 'phi': phi}
    )

    # Display state information
    col1, col2 = st.columns(2)
    with col1:
        render_quantum_state("|ψ⟩ = ", f"{alpha:.3f}|0⟩ + {beta:.3f}|1⟩")
    with col2:
        render_math_equation(f"|0⟩ probability: {abs(alpha)**2:.3f}")
        render_math_equation(f"|1⟩ probability: {abs(beta)**2:.3f}")

def render_quantum_gates():
    """Render quantum gates section"""
    st.header("Quantum Gates")
    st.write("Interactive quantum gate demonstrations coming soon.")

def render_error_correction():
    """Render error correction section"""
    st.header("Error Correction")
    st.write("Quantum error correction visualizations coming soon.")

def render_topological_protection():
    """Render topological protection section"""
    st.header("Topological Protection")
    st.write("Topological quantum computing concepts coming soon.")

@st.cache_data(show_spinner=False)
def create_bloch_sphere(theta: float, phi: float) -> go.Figure:
    """Create an interactive Bloch sphere visualization"""
    # Calculate the point on the Bloch sphere
    x = sin(theta) * cos(phi)
    y = sin(theta) * sin(phi)
    z = cos(theta)

    # Create sphere
    u = np.linspace(0, 2*pi, 100)
    v = np.linspace(0, pi, 100)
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

    # Update layout
    fig.update_layout(
        title=dict(text="Bloch Sphere"),
        width=600,
        height=600,
        scene=dict(
            xaxis=dict(title="X", showbackground=False),
            yaxis=dict(title="Y", showbackground=False),
            zaxis=dict(title="Z", showbackground=False),
            camera=dict(eye=dict(x=1.5, y=1.5, z=1.5))
        )
    )
    return fig