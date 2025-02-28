import streamlit as st
import plotly.graph_objects as go
import numpy as np
from math import cos, sin, pi
from utils.math_renderer import render_quantum_state, render_math_equation, render_circuit_equation
from utils.ai_helper import ai_explainer
from utils.documentation_database import populate_database
from utils.cache_system import quantum_cache
import json
from datetime import datetime

def create_bloch_sphere(theta: float, phi: float) -> go.Figure:
    """Create an interactive Bloch sphere visualization with enhanced dark theme"""
    # Calculate the point on the Bloch sphere
    x = sin(theta) * cos(phi)
    y = sin(theta) * sin(phi)
    z = cos(theta)

    # Create the sphere surface
    u = np.linspace(0, 2*pi, 100)
    v = np.linspace(0, pi, 100)
    x_sphere = np.outer(np.cos(u), np.sin(v))
    y_sphere = np.outer(np.sin(u), np.sin(v))
    z_sphere = np.outer(np.ones(100), np.cos(v))

    fig = go.Figure()

    # Add the sphere surface with enhanced styling
    fig.add_trace(go.Surface(
        x=x_sphere, y=y_sphere, z=z_sphere,
        opacity=0.3,
        colorscale='Blues',
        showscale=False
    ))

    # Add the state vector with enhanced styling
    fig.add_trace(go.Scatter3d(
        x=[0, x], y=[0, y], z=[0, z],
        mode='lines+markers',
        line=dict(color='red', width=5),
        marker=dict(size=[1, 8], color='red')
    ))

    # Add axis labels
    axis_length = 1.5
    # X-axis
    fig.add_trace(go.Scatter3d(
        x=[-axis_length, axis_length], y=[0, 0], z=[0, 0],
        mode='lines',
        line=dict(color='white', width=2),
        name='X-axis'
    ))
    # Y-axis
    fig.add_trace(go.Scatter3d(
        x=[0, 0], y=[-axis_length, axis_length], z=[0, 0],
        mode='lines',
        line=dict(color='white', width=2),
        name='Y-axis'
    ))
    # Z-axis
    fig.add_trace(go.Scatter3d(
        x=[0, 0], y=[0, 0], z=[-axis_length, axis_length],
        mode='lines',
        line=dict(color='white', width=2),
        name='Z-axis'
    ))

    # Update layout with dark theme
    fig.update_layout(
        title=dict(
            text="Bloch Sphere Representation",
            font=dict(size=24, color='white')
        ),
        width=600,
        height=600,
        paper_bgcolor='black',
        scene=dict(
            xaxis=dict(
                title="X", showbackground=False,
                gridcolor='rgba(255, 255, 255, 0.1)',
                color='white'
            ),
            yaxis=dict(
                title="Y", showbackground=False,
                gridcolor='rgba(255, 255, 255, 0.1)',
                color='white'
            ),
            zaxis=dict(
                title="Z", showbackground=False,
                gridcolor='rgba(255, 255, 255, 0.1)',
                color='white'
            ),
            bgcolor='black',
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.5)
            )
        )
    )

    return fig

def create_cached_bloch_sphere(theta: float, phi: float) -> go.Figure:
    """Create a cached Bloch sphere visualization"""
    # Create state data for caching
    state_data = {
        'theta': theta,
        'phi': phi,
        'type': 'bloch_sphere'
    }

    # Check if we need to recompute
    if not quantum_cache.needs_update(state_data):
        snapshot = quantum_cache.get_latest_snapshot()
        if snapshot and 'figure_data' in snapshot.data:
            return go.Figure(snapshot.data['figure_data'])

    # Create new visualization
    fig = create_bloch_sphere(theta, phi)

    # Cache the result
    state_data['figure_data'] = fig.to_dict()
    quantum_cache.store_snapshot(state_data)

    return fig

def create_quantum_state_evolution(time_steps: int = 100) -> go.Figure:
    """Create animation of quantum state evolution"""
    t = np.linspace(0, 2*pi, time_steps)
    x = np.cos(t)
    y = np.sin(t)
    z = np.cos(t/2)

    fig = go.Figure()

    # Add evolving state vector
    fig.add_trace(go.Scatter3d(
        x=x, y=y, z=z,
        mode='lines',
        line=dict(color='red', width=4),
        name='State Evolution'
    ))

    # Update layout with dark theme
    fig.update_layout(
        title=dict(
            text="Quantum State Evolution",
            font=dict(size=24, color='white')
        ),
        width=600,
        height=600,
        paper_bgcolor='black',
        scene=dict(
            xaxis=dict(range=[-1, 1], title="X", color='white'),
            yaxis=dict(range=[-1, 1], title="Y", color='white'),
            zaxis=dict(range=[-1, 1], title="Z", color='white'),
            bgcolor='black'
        )
    )

    return fig

def render_concepts():
    st.title("Quantum Computing Concepts")

    # Add system status indicator
    cache_status = quantum_cache.get_latest_snapshot()
    if cache_status:
        last_update = datetime.fromtimestamp(cache_status.timestamp)
        st.sidebar.info(f"System Cache Status: Active\nLast Update: {last_update.strftime('%H:%M:%S')}")

    # Introduction
    with st.expander("🌟 Introduction to Quantum Computing", expanded=True):
        st.write("""
        Quantum computing harnesses the principles of quantum mechanics to process information
        in fundamentally new ways. This section explores key concepts through interactive
        visualizations and explanations.
        """)

        if st.button("🤖 Get AI Explanation", key="intro_ai"):
            explanation = ai_explainer.explain_concept(
                "quantum computing basics and fundamental principles"
            )
            st.info(explanation)

    # Main content tabs
    tabs = st.tabs([
        "Quantum States",
        "Quantum Gates",
        "Error Correction",
        "Topological Protection",
        "Advanced Topics"
    ])

    with tabs[0]:  # Quantum States
        st.header("Quantum States")

        # Interactive Bloch sphere
        st.subheader("Interactive Bloch Sphere")
        col1, col2 = st.columns(2)

        with col1:
            theta = st.slider(
                "Polar angle (θ)",
                0.0, pi, pi/2,
                0.01,
                help="Control the polar angle of the quantum state"
            )
        with col2:
            phi = st.slider(
                "Azimuthal angle (φ)",
                0.0, 2*pi, 0.0,
                0.01,
                help="Control the azimuthal angle of the quantum state"
            )

        # Show Bloch sphere
        bloch_fig = create_cached_bloch_sphere(theta, phi)
        st.plotly_chart(bloch_fig, use_container_width=True)

        # State information
        st.subheader("Quantum State Analysis")
        alpha = cos(theta/2)
        beta = sin(theta/2) * complex(cos(phi), sin(phi))

        with st.expander("📊 State Details", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                render_quantum_state(
                    "State Vector:",
                    f"|ψ⟩ = {alpha:.3f}|0⟩ + {beta:.3f}|1⟩"
                )
            with col2:
                render_math_equation(
                    r"\begin{bmatrix} \alpha \\ \beta \end{bmatrix} = " +
                    r"\begin{bmatrix}" +
                    f"{alpha:.3f} \\ {beta:.3f}" +
                    r"\end{bmatrix}"
                )

        # State evolution visualization
        st.subheader("Quantum State Evolution")
        evolution_fig = create_quantum_state_evolution()
        st.plotly_chart(evolution_fig, use_container_width=True)

    with tabs[1]:  # Quantum Gates
        st.header("Quantum Gates")

        # Gate selection
        gate_type = st.selectbox(
            "Select Quantum Gate",
            ["Hadamard", "CNOT", "Phase", "Toffoli"]
        )

        # Gate information
        gates = {
            "Hadamard": {
                "matrix": r"H = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}",
                "effect": r"|0\rangle \rightarrow \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)",
                "description": """
                The Hadamard gate creates quantum superposition states. It's fundamental for:
                - Quantum algorithm initialization
                - Creating equal superpositions
                - Quantum Fourier transforms
                """
            },
            "CNOT": {
                "matrix": r"CNOT = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}",
                "effect": r"|1\rangle|x\rangle \rightarrow |1\rangle|x \oplus 1\rangle",
                "description": """
                The CNOT (Controlled-NOT) gate is essential for:
                - Creating entangled states
                - Implementing quantum error correction
                - Building universal quantum circuits
                """
            },
            "Phase": {
                "matrix": r"S = \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}",
                "effect": r"|1\rangle \rightarrow i|1\rangle",
                "description": """
                The Phase gate introduces quantum phases:
                - Crucial for quantum interference
                - Used in quantum Fourier transforms
                - Important for topological quantum computing
                """
            },
            "Toffoli": {
                "matrix": r"T = |0\rangle\langle0|\otimes I \otimes I + |1\rangle\langle1|\otimes CNOT",
                "effect": r"|a,b,c\rangle \rightarrow |a,b,c \oplus (a \cdot b)\rangle",
                "description": """
                The Toffoli (CCNOT) gate enables:
                - Classical reversible computation
                - Universal quantum computation
                - Quantum error correction
                """
            }
        }

        col1, col2 = st.columns(2)
        with col1:
            st.write("### Matrix Representation")
            render_math_equation(gates[gate_type]["matrix"])

            st.write("### Effect on States")
            render_circuit_equation("", gates[gate_type]["effect"])

        with col2:
            st.write("### Applications")
            st.write(gates[gate_type]["description"])

    with tabs[2]:  # Error Correction
        st.header("Quantum Error Correction")

        # Error correction types
        error_type = st.selectbox(
            "Select Error Correction Method",
            ["Bit Flip Code", "Phase Flip Code", "Shor Code"]
        )

        error_codes = {
            "Bit Flip Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha|000\rangle + \beta|111\rangle",
                "description": """
                The bit flip code protects against X errors (bit flips):
                1. Encodes one logical qubit into three physical qubits
                2. Uses majority voting for error correction
                3. Can detect and correct single bit flip errors
                """
            },
            "Phase Flip Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha|+++\rangle + \beta|---\rangle",
                "description": """
                The phase flip code protects against Z errors (phase flips):
                1. Uses the Hadamard basis for encoding
                2. Detects phase errors through syndrome measurement
                3. Preserves quantum superposition states
                """
            },
            "Shor Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha(|000\rangle + |111\rangle)^{\otimes 3}",
                "description": """
                The Shor code provides complete quantum error protection:
                1. Protects against both bit and phase errors
                2. Encodes one logical qubit into nine physical qubits
                3. Can correct arbitrary single-qubit errors
                """
            }
        }

        # Display error correction information
        st.write("### Quantum State Encoding")
        render_quantum_state("", error_codes[error_type]["encoding"])

        st.write("### Protection Mechanism")
        st.write(error_codes[error_type]["description"])

        # Add interactive error simulation
        st.write("### Error Simulation")
        error_rate = st.slider(
            "Error Rate",
            0.0, 1.0, 0.1,
            0.01,
            help="Probability of error occurrence"
        )

        success_rate = (1 - error_rate)**3 * 100  # Simple error model
        st.metric(
            "Error Correction Success Rate",
            f"{success_rate:.1f}%",
            delta=f"{100-success_rate:.1f}% failure rate"
        )

    with tabs[3]:  # Topological Protection
        st.header("Topological Protection")

        st.write("""
        Topological quantum computation provides inherent error protection through
        geometric properties of quantum states. This approach offers robust
        quantum information processing.
        """)

        # Add interactive demonstration of braiding
        st.subheader("Anyonic Braiding Operations")
        time = st.slider(
            "Braiding Time",
            0.0, 2*pi, 0.0,
            0.1,
            help="Control the braiding operation progress"
        )

        # Simple visualization of braiding
        x = np.cos(time)
        y = np.sin(time)

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=[x, -x],
            y=[y, -y],
            mode='markers+text',
            marker=dict(size=15, color=['red', 'blue']),
            text=['Anyon 1', 'Anyon 2'],
            textposition='top center'
        ))

        fig.update_layout(
            title=dict(
                text="Anyonic Braiding Visualization",
                font=dict(size=20, color='white')
            ),
            showlegend=False,
            paper_bgcolor='black',
            plot_bgcolor='black',
            xaxis=dict(
                range=[-2, 2],
                showgrid=True,
                gridcolor='rgba(128,128,128,0.2)',
                color='white'
            ),
            yaxis=dict(
                range=[-2, 2],
                showgrid=True,
                gridcolor='rgba(128,128,128,0.2)',
                color='white'
            ),
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

    with tabs[4]:  # Advanced Topics
        st.header("Advanced Topics")

        advanced_topics = [
            "Quantum Algorithms",
            "Quantum Error Mitigation",
            "Quantum Machine Learning",
            "Topological Quantum Field Theory"
        ]

        for topic in advanced_topics:
            with st.expander(f"🔬 {topic}"):
                if st.button("Get AI Explanation", key=f"ai_{topic}"):
                    explanation = ai_explainer.explain_concept(topic)
                    st.info(explanation)

    # Add cache metrics to sidebar with real performance data
    if st.sidebar.checkbox("Show System Performance Metrics"):
        st.sidebar.write("### System Performance")

        metrics = quantum_cache.get_performance_metrics()

        metrics_col1, metrics_col2 = st.sidebar.columns(2)
        with metrics_col1:
            st.metric(
                "Cache Hit Rate",
                f"{metrics['hit_rate']:.1f}%",
                delta=f"↑{(metrics['hit_rate'] - 90):.1f}%" if metrics['hit_rate'] > 90 else f"↓{(90 - metrics['hit_rate']):.1f}%",
                help="Percentage of visualization requests served from cache"
            )
        with metrics_col2:
            st.metric(
                "Response Time",
                f"{metrics['avg_response_time']*1000:.0f}ms",
                delta=f"↓{((0.1 - metrics['avg_response_time'])*1000):.0f}ms" if metrics['avg_response_time'] < 0.1 else f"↑{((metrics['avg_response_time'] - 0.1)*1000):.0f}ms",
                help="Average time to render visualizations"
            )

        # Add compression metrics
        st.sidebar.write("### Data Compression")
        st.sidebar.metric(
            "Compression Ratio",
            f"{metrics['avg_compression_ratio']:.1f}x",
            delta="Optimal" if metrics['avg_compression_ratio'] > 2 else "Good",
            help="Average data compression ratio achieved"
        )

        # Add temporal index status
        st.sidebar.write("### Temporal Index Status")
        latest_snapshot = quantum_cache.get_latest_snapshot()
        if latest_snapshot:
            index_health = len(quantum_cache._temporal_index) / 1000  # Normalize to 0-1
            st.sidebar.progress(min(1.0, index_health))
            st.sidebar.caption(f"Index Size: {len(quantum_cache._temporal_index)} snapshots")
            st.sidebar.caption(f"Last Update: {datetime.fromtimestamp(latest_snapshot.timestamp).strftime('%H:%M:%S')}")

if __name__ == "__main__":
    render_concepts()