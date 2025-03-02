import streamlit as st
import numpy as np
from math import cos, sin, pi
import plotly.graph_objects as go
from datetime import datetime
from utils.math_renderer import render_quantum_state, render_math_equation
from utils.temporal_math_index import temporal_math_index

def render_concepts():
    """Main entry point for quantum concepts visualization"""

    # Main navigation using the original structure from ea8032b8
    st.title("📚 Advanced Quantum Computation")

    # Sidebar controls
    st.sidebar.subheader("Session Controls")
    if st.sidebar.button("Reset Session"):
        st.session_state.clear()
        st.experimental_rerun()

    # Book selection in sidebar
    selected_book = st.sidebar.selectbox(
        "Select Book",
        ["Introduction to QC", "Advanced Topics", "Research Papers"],
        key="book_selector"
    )

    # Create main content area
    main_content = st.container()

    with main_content:
        # Main navigation tabs
        tabs = st.tabs([
            "Introduction",
            "Quantum States",
            "Quantum Gates",
            "Error Correction",
            "Quantum Algorithms"
        ])

        # Tab content
        with tabs[0]:
            render_introduction()
        with tabs[1]:
            render_quantum_states()
        with tabs[2]:
            render_quantum_gates()
        with tabs[3]:
            render_error_correction()
        with tabs[4]:
            render_quantum_algorithms()

def render_introduction():
    st.header("Welcome to Quantum Computing")
    st.write("""
    Explore the fascinating world of quantum computation through our interactive platform.
    This educational resource provides hands-on experience with quantum concepts.
    """)

def render_quantum_states():
    st.header("Quantum States")

    # Interactive controls
    col1, col2 = st.columns(2)
    with col1:
        theta = st.slider("θ (Polar angle)", 0.0, pi, pi/2, 0.01)
    with col2:
        phi = st.slider("φ (Azimuthal angle)", 0.0, 2*pi, 0.0, 0.01)

    # Create Bloch sphere
    fig = create_bloch_sphere(theta, phi)
    st.plotly_chart(fig, use_container_width=True)

    # Calculate state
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
        st.write(f"Probability |0⟩: {abs(alpha)**2:.3f}")
        st.write(f"Probability |1⟩: {abs(beta)**2:.3f}")

def render_quantum_gates():
    st.header("Quantum Gates")
    st.write("Quantum gate operations coming soon.")

def render_error_correction():
    st.header("Error Correction")
    st.write("Error correction concepts coming soon.")

def render_quantum_algorithms():
    st.header("Quantum Algorithms")
    st.write("Quantum algorithms overview coming soon.")

@st.cache_data(show_spinner=False)
def create_bloch_sphere(theta: float, phi: float) -> go.Figure:
    """Create an interactive Bloch sphere visualization"""
    # Calculate point on sphere
    x = sin(theta) * cos(phi)
    y = sin(theta) * sin(phi)
    z = cos(theta)

    # Create sphere
    u = np.linspace(0, 2*pi, 100)
    v = np.linspace(0, pi, 100)
    x_sphere = np.outer(np.cos(u), np.sin(v))
    y_sphere = np.outer(np.sin(u), np.sin(v))
    z_sphere = np.outer(np.ones(100), np.cos(v))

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