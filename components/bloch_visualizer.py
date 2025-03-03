import streamlit as st
import streamlit.components.v1 as components
import numpy as np
import plotly.graph_objects as go

def render_bloch_network():
    """Render the interactive Bloch sphere network visualization"""
    # Load the HTML file
    with open('assets/bloch_network.html', 'r') as f:
        html_content = f.read()

    # Embed the visualization with appropriate height
    components.html(html_content, height=600)

def render_quantum_bloch_sphere(theta: float, phi: float, amplitude: float = 1.0):
    """Render a pure quantum state Bloch sphere visualization"""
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

    # Add |0⟩ and |1⟩ basis state labels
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
            text="Quantum State Visualization",
            x=0.5,
            y=0.95
        ),
        width=600,
        height=600,
        scene=dict(
            xaxis=dict(title="X", showbackground=False),
            yaxis=dict(title="Y", showbackground=False),
            zaxis=dict(title="Z", showbackground=False),
            camera=dict(
                eye=dict(x=1, y=1, z=1),
                up=dict(x=0, y=0, z=1)
            )
        ),
        margin=dict(l=0, r=0, t=30, b=0)
    )

    return st.plotly_chart(fig, use_container_width=True)

def render_quantum_states_section():
    """Render the quantum states visualization section"""
    st.markdown("""
    ### 🎯 Quantum State Visualization

    Explore quantum states through interactive visualizations:
    1. Single qubit states on the Bloch sphere
    2. Multi-qubit entanglement networks
    3. Temporal evolution patterns
    """)

    # Add controls for quantum state parameters
    col1, col2, col3 = st.columns(3)

    with col1:
        theta = st.slider("θ (Theta)", 0.0, np.pi, np.pi/2, 0.01)
    with col2:
        phi = st.slider("φ (Phi)", 0.0, 2*np.pi, 0.0, 0.01)
    with col3:
        amplitude = st.slider("Amplitude", 0.0, 1.0, 1.0, 0.01)

    # Render Bloch sphere
    render_quantum_bloch_sphere(theta, phi, amplitude)

    # Display state information
    st.markdown("#### 📊 Current State Parameters")

    # Calculate state vector components
    alpha = np.cos(theta/2)
    beta = np.exp(1j*phi) * np.sin(theta/2)

    st.markdown(f"""
    State vector: |ψ⟩ = {alpha:.3f}|0⟩ + {beta:.3f}|1⟩

    Properties:
    - Probability |0⟩: {abs(alpha)**2:.3f}
    - Probability |1⟩: {abs(beta)**2:.3f}
    - Phase angle: {phi*180/np.pi:.1f}°
    - Amplitude: {amplitude:.3f}
    """)

    # Add network visualization
    st.markdown("### 🌐 Quantum Network Visualization")
    render_bloch_network()

    # Add visualization controls
    show_bloch_network_controls()

def show_bloch_network_controls():
    """Show controls for the Bloch network visualization"""
    st.markdown("""
    ### 🎮 Visualization Controls

    **Transform Modes:**
    - **Quantum Evolution**: Orbital motion showing state transitions
    - **Holographic Flow**: Wave-like motion demonstrating calculus interpolation
    - **Tonal Matrix**: Pulsing motion representing Gibberlink encoding
    """)