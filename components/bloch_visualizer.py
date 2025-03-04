import streamlit as st
import streamlit.components.v1 as components
import numpy as np
import plotly.graph_objects as go

def render_bloch_network():
    """Render the interactive Bloch sphere network visualization"""
    st.markdown("""
    ### 🌐 Quantum Network Visualization

    Our advanced quantum network visualization system demonstrates the complex interactions
    between multiple quantum states in real-time. This visualization shows:

    1. **State Evolution**
       - Real-time quantum state transitions
       - Coherence preservation tracking
       - Entanglement dynamics visualization
       - Multi-qubit interaction patterns

    2. **Network Dynamics**
       - Quantum state coupling strength
       - Coherent information transfer
       - Error correction pathways
       - State synchronization metrics
    """)

    # Load the HTML file
    try:
        with open('assets/bloch_network.html', 'r') as f:
            html_content = f.read()

        # Embed the visualization with appropriate height
        components.html(html_content, height=600)
    except FileNotFoundError:
        st.error("""
        Network visualization template not found. 
        Please ensure assets/bloch_network.html exists.
        """)

def render_quantum_bloch_sphere(theta: float, phi: float, amplitude: float = 1.0):
    """
    Render an enhanced quantum state Bloch sphere visualization with detailed state information

    Parameters:
    - theta: Polar angle (0 to π)
    - phi: Azimuthal angle (0 to 2π)
    - amplitude: State vector magnitude (0 to 1)
    """
    # Calculate the point on the Bloch sphere
    x = amplitude * np.sin(theta) * np.cos(phi)
    y = amplitude * np.sin(theta) * np.sin(phi)
    z = amplitude * np.cos(theta)

    # Create sphere with enhanced resolution
    u = np.linspace(0, 2*np.pi, 100)
    v = np.linspace(0, np.pi, 100)
    x_sphere = np.outer(np.cos(u), np.sin(v))
    y_sphere = np.outer(np.sin(u), np.sin(v))
    z_sphere = np.outer(np.ones(100), np.cos(v))

    # Create enhanced figure
    fig = go.Figure()

    # Add sphere surface with improved appearance
    fig.add_trace(go.Surface(
        x=x_sphere, y=y_sphere, z=z_sphere,
        opacity=0.3,
        colorscale='Blues',
        showscale=False,
        hoverinfo='skip'
    ))

    # Add state vector with enhanced styling
    fig.add_trace(go.Scatter3d(
        x=[0, x], y=[0, y], z=[0, z],
        mode='lines+markers',
        line=dict(color='red', width=5),
        marker=dict(
            size=[1, 8],
            color=['red', 'red'],
            symbol=['circle', 'diamond']
        ),
        name='State Vector',
        hovertemplate=(
            "State Vector<br>" +
            "x: %{x:.3f}<br>" +
            "y: %{y:.3f}<br>" +
            "z: %{z:.3f}<br>" +
            "<extra></extra>"
        )
    ))

    # Add basis state labels with improved positioning
    fig.add_trace(go.Scatter3d(
        x=[0], y=[0], z=[1.2],
        mode='text',
        text=['|0⟩'],
        textposition='top center',
        name='|0⟩ state',
        showlegend=False,
        hoverinfo='skip'
    ))
    fig.add_trace(go.Scatter3d(
        x=[0], y=[0], z=[-1.2],
        mode='text',
        text=['|1⟩'],
        textposition='bottom center',
        name='|1⟩ state',
        showlegend=False,
        hoverinfo='skip'
    ))

    # Add axis labels
    axis_length = 1.5
    # X-axis
    fig.add_trace(go.Scatter3d(
        x=[-axis_length, axis_length], y=[0, 0], z=[0, 0],
        mode='lines',
        line=dict(color='gray', width=2),
        name='X-axis',
        showlegend=False
    ))
    # Y-axis
    fig.add_trace(go.Scatter3d(
        x=[0, 0], y=[-axis_length, axis_length], z=[0, 0],
        mode='lines',
        line=dict(color='gray', width=2),
        name='Y-axis',
        showlegend=False
    ))
    # Z-axis
    fig.add_trace(go.Scatter3d(
        x=[0, 0], y=[0, 0], z=[-axis_length, axis_length],
        mode='lines',
        line=dict(color='gray', width=2),
        name='Z-axis',
        showlegend=False
    ))

    # Update layout with enhanced styling
    fig.update_layout(
        title=dict(
            text="Quantum State Visualization",
            x=0.5,
            y=0.95,
            xanchor='center',
            yanchor='top',
            font=dict(size=24)
        ),
        width=700,
        height=700,
        scene=dict(
            xaxis=dict(title="X", showbackground=False, range=[-1.5, 1.5]),
            yaxis=dict(title="Y", showbackground=False, range=[-1.5, 1.5]),
            zaxis=dict(title="Z", showbackground=False, range=[-1.5, 1.5]),
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.5),
                up=dict(x=0, y=0, z=1)
            ),
            aspectmode='cube'
        ),
        margin=dict(l=0, r=0, t=30, b=0)
    )

    return st.plotly_chart(fig, use_container_width=True)

def render_quantum_states_section():
    """Render the enhanced quantum states visualization section"""
    st.markdown("""
    # 🎯 Quantum State Visualization

    Welcome to our advanced quantum state visualization system. This interactive platform 
    allows you to explore and understand quantum states through sophisticated visual 
    representations:

    ### Key Features

    1. **Single Qubit Visualization**
       - Real-time Bloch sphere representation
       - Interactive state manipulation
       - Quantum phase visualization
       - Amplitude control and monitoring

    2. **Multi-Qubit Entanglement**
       - Network-based state visualization
       - Entanglement strength monitoring
       - Coherence tracking
       - State evolution patterns

    3. **Temporal Evolution**
       - Dynamic state changes
       - Decoherence monitoring
       - Gate operation effects
       - Error correction visualization
    """)

    # Create enhanced control layout
    st.markdown("### 🎮 Interactive Controls")

    # Add explanatory text
    st.markdown("""
    Use these controls to manipulate the quantum state and observe its behavior 
    on the Bloch sphere. Each parameter provides precise control over different 
    aspects of the quantum state:
    """)

    # Create columns for organized layout
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("#### θ (Theta) Control")
        st.markdown("""
        Controls the polar angle, determining the balance between |0⟩ and |1⟩ states.
        - θ = 0: Pure |0⟩ state
        - θ = π: Pure |1⟩ state
        - θ = π/2: Equal superposition
        """)
        theta = st.slider(
            "θ (Theta)",
            0.0, np.pi, np.pi/2,
            0.01,
            help="Adjust the polar angle of the quantum state"
        )

    with col2:
        st.markdown("#### φ (Phi) Control")
        st.markdown("""
        Controls the azimuthal angle, determining the quantum phase.
        - φ = 0: Real superposition
        - φ = π/2: Imaginary component
        - φ = π: Opposite phase
        """)
        phi = st.slider(
            "φ (Phi)",
            0.0, 2*np.pi, 0.0,
            0.01,
            help="Adjust the phase angle of the quantum state"
        )

    with col3:
        st.markdown("#### Amplitude Control")
        st.markdown("""
        Controls the magnitude of the quantum state vector.
        - 1.0: Pure state
        - <1.0: Mixed state
        - Affects overall state purity
        """)
        amplitude = st.slider(
            "Amplitude",
            0.0, 1.0, 1.0,
            0.01,
            help="Adjust the amplitude of the quantum state"
        )

    # Render enhanced Bloch sphere
    render_quantum_bloch_sphere(theta, phi, amplitude)

    # Display enhanced state information
    st.markdown("### 📊 Quantum State Analysis")

    # Calculate state vector components
    alpha = np.cos(theta/2)
    beta = np.exp(1j*phi) * np.sin(theta/2)

    # Create metrics layout
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### State Vector Components")
        st.latex(f"|\\psi\\rangle = {alpha:.3f}|0\\rangle + {beta:.3f}|1\\rangle")

        st.markdown("#### Probability Distribution")
        st.metric(
            "P(|0⟩)",
            f"{abs(alpha)**2:.3f}",
            help="Probability of measuring the |0⟩ state"
        )
        st.metric(
            "P(|1⟩)",
            f"{abs(beta)**2:.3f}",
            help="Probability of measuring the |1⟩ state"
        )

    with col2:
        st.markdown("#### State Properties")
        st.metric(
            "Phase Angle",
            f"{phi*180/np.pi:.1f}°",
            help="Current phase angle in degrees"
        )
        st.metric(
            "State Purity",
            f"{amplitude:.3f}",
            help="Purity of the quantum state"
        )
        st.metric(
            "Coherence",
            f"{amplitude * np.sin(theta):.3f}",
            help="Quantum coherence measure"
        )

    # Add network visualization
    st.markdown("### 🌐 Quantum Network Visualization")
    render_bloch_network()

    # Add visualization controls
    show_bloch_network_controls()

def show_bloch_network_controls():
    """Show enhanced controls for the Bloch network visualization"""
    st.markdown("""
    ### 🎮 Advanced Visualization Controls

    Explore different aspects of quantum state evolution and interaction:

    1. **Transform Modes**
       - **Quantum Evolution**: Visualize smooth orbital transitions between quantum states,
         demonstrating the continuous nature of quantum evolution under unitary operations.
       - **Holographic Flow**: Experience wave-like motion patterns that represent our
         quantum calculus interpolation system in action.
       - **Tonal Matrix**: Observe pulsing patterns that demonstrate our Gibberlink
         encoding system's quantum state representation.

    2. **Interaction Features**
       - **State Selection**: Choose specific quantum states to track and analyze
       - **Evolution Speed**: Control the rate of quantum state evolution
       - **Visualization Depth**: Adjust the level of detail in state representation
       - **Coherence Tracking**: Monitor quantum state coherence in real-time
    """)

if __name__ == "__main__":
    st.title("Quantum State Visualization")
    render_quantum_states_section()