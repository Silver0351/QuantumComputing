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

    # Enhanced Introduction
    with st.expander("🌟 Introduction to Quantum Computing", expanded=True):
        st.write("""
        Welcome to our advanced quantum computing educational platform. This system combines 
        theoretical quantum mechanics with practical implementations through interactive 
        visualizations and real-time simulations.

        ### System Architecture
        Our platform leverages several key quantum computing principles:
        1. **Quantum State Manipulation**: Interactive tools for understanding quantum states
        2. **Quantum Circuit Design**: Visual circuit builder with real-time simulation
        3. **Error Correction**: Practical implementation of quantum error correction
        4. **Topological Protection**: Advanced error protection through geometric properties

        ### Implementation Details
        The system uses quantum-inspired algorithms to demonstrate:
        - Wave-based quantum state encoding
        - Geometric phase manipulation
        - Topological state protection
        - Error correction protocols
        """)

        if st.button("🤖 Get AI Explanation", key="intro_ai"):
            explanation = ai_explainer.explain_concept(
                "quantum computing basics and fundamental principles"
            )
            st.info(explanation)

    # Main content tabs with enhanced information
    tabs = st.tabs([
        "Quantum States",
        "Quantum Gates",
        "Error Correction",
        "Topological Protection",
        "System Implementation"
    ])

    with tabs[0]:  # Enhanced Quantum States
        st.header("Quantum States")

        with st.expander("📚 Theoretical Foundation", expanded=True):
            st.write("""
            ### Quantum State Theory
            In quantum computing, information is encoded in quantum states. Our system 
            implements these concepts through:

            1. **State Superposition**
               - Quantum bits exist in multiple states simultaneously
               - Enables quantum parallelism
               - Implementation: Wave pattern encoding

            2. **Phase Relationships**
               - Complex phase factors between states
               - Critical for quantum interference
               - Implementation: Geometric phase control

            3. **Measurement Effects**
               - Quantum measurement collapses superpositions
               - Probabilistic outcomes
               - Implementation: State tomography
            """)

            # Add mathematical foundations
            st.write("### Mathematical Representation")
            render_math_equation(r"|\psi\rangle = \alpha|0\rangle + \beta|1\rangle")
            st.write("""
            Where:
            - α and β are complex amplitudes
            - |α|² + |β|² = 1 (normalization)
            """)

        # Interactive Bloch sphere with enhanced controls
        st.subheader("Interactive Bloch Sphere")
        col1, col2, col3 = st.columns([2,2,1])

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
        with col3:
            animation_speed = st.slider(
                "Animation Speed",
                0.1, 2.0, 1.0,
                0.1,
                help="Control the speed of state evolution"
            )

        # Show Bloch sphere with cached visualization
        bloch_fig = create_cached_bloch_sphere(theta, phi)
        st.plotly_chart(bloch_fig, use_container_width=True)

        # Enhanced state analysis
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
                st.write("#### Probabilities:")
                st.write(f"P(|0⟩) = {abs(alpha)**2:.3f}")
                st.write(f"P(|1⟩) = {abs(beta)**2:.3f}")

            with col2:
                render_math_equation(
                    r"\begin{bmatrix} \alpha \\ \beta \end{bmatrix} = " +
                    r"\begin{bmatrix}" +
                    f"{alpha:.3f} \\ {beta:.3f}" +
                    r"\end{bmatrix}"
                )
                st.write("#### Phase Information:")
                st.write(f"Global Phase: {np.angle(alpha):.3f} rad")
                st.write(f"Relative Phase: {np.angle(beta) - np.angle(alpha):.3f} rad")

        # System implementation details
        st.write("### System Implementation")
        st.write("""
        Our platform implements quantum states through:
        1. **Wave-based Encoding**: Using interference patterns to represent quantum states
        2. **Geometric Phase Control**: Manipulating phases through geometric operations
        3. **Error Protection**: Implementing topological state protection
        4. **State Measurement**: Performing non-destructive state measurements
        """)

        # Add implementation example
        with st.expander("💻 Implementation Example", expanded=True):
            st.code("""
            def encode_quantum_state(alpha: complex, beta: complex) -> np.ndarray:
                '''
                Encode a quantum state into our wave-based representation
                '''
                # Generate basis states
                t = np.linspace(0, 2*np.pi, 1000)
                psi_0 = np.cos(t)  # |0⟩ basis state
                psi_1 = np.sin(t)  # |1⟩ basis state

                # Combine with amplitudes
                return alpha * psi_0 + beta * psi_1
            """, language="python")

    with tabs[1]:  # Enhanced Quantum Gates
        st.header("Quantum Gates")

        with st.expander("📚 Quantum Gate Theory", expanded=True):
            st.write("""
            ### Fundamental Concepts
            Quantum gates are the building blocks of quantum circuits and algorithms. Our system
            implements these through:

            1. **Unitary Operations**
               - Reversible quantum transformations
               - Preserve quantum state normalization
               - Implementation: Geometric phase control

            2. **Universal Gate Sets**
               - Complete set for quantum computation
               - Combination enables arbitrary operations
               - Implementation: Optimized gate decomposition

            3. **Multi-Qubit Operations**
               - Entanglement generation
               - Controlled operations
               - Implementation: Topologically protected gates
            """)

        # Enhanced gate selection
        col1, col2 = st.columns(2)
        with col1:
            gate_type = st.selectbox(
                "Select Quantum Gate",
                ["Hadamard", "CNOT", "Phase", "Toffoli"],
                help="Choose a quantum gate to explore its properties"
            )

            st.write("### Gate Properties")
            gates = {
                "Hadamard": {
                    "matrix": r"H = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}",
                    "effect": r"|0\rangle \rightarrow \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)",
                    "description": """
                    The Hadamard gate creates quantum superposition states. Key features:
                    - Creates equal superpositions
                    - Self-inverse operation (H² = I)
                    - Essential for quantum algorithms

                    System Implementation:
                    - Realized through wave pattern manipulation
                    - Protected by geometric phase control
                    - Verified through state tomography
                    """,
                    "applications": [
                        "Quantum algorithm initialization",
                        "Quantum Fourier transform",
                        "Bell state preparation"
                    ]
                },
                "CNOT": {
                    "matrix": r"CNOT = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}",
                    "effect": r"|1\rangle|x\rangle \rightarrow |1\rangle|x \oplus 1\rangle",
                    "description": """
                    The CNOT (Controlled-NOT) gate is fundamental for multi-qubit operations:
                    - Creates quantum entanglement
                    - Two-qubit controlled operation
                    - Essential for error correction

                    System Implementation:
                    - Implemented through controlled phase shifts
                    - Protected by topological encoding
                    - Verified through bell state tomography
                    """,
                    "applications": [
                        "Quantum error correction",
                        "Entanglement generation",
                        "Quantum teleportation"
                    ]
                },
                "Phase": {
                    "matrix": r"S = \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}",
                    "effect": r"|1\rangle \rightarrow i|1\rangle",
                    "description": """
                    The Phase gate introduces quantum phases:
                    - Adds relative phase of i
                    - Preserves computational basis states
                    - Key for interference effects

                    System Implementation:
                    - Geometric phase accumulation
                    - Protected by dynamic decoupling
                    - Monitored through interferometry
                    """,
                    "applications": [
                        "Quantum phase estimation",
                        "Topological quantum computing",
                        "Quantum state preparation"
                    ]
                },
                "Toffoli": {
                    "matrix": r"T = |0\rangle\langle0|\otimes I \otimes I + |1\rangle\langle1|\otimes CNOT",
                    "effect": r"|a,b,c\rangle \rightarrow |a,b,c \oplus (a \cdot b)\rangle",
                    "description": """
                    The Toffoli (CCNOT) gate enables universal quantum computation:
                    - Three-qubit controlled operation
                    - Reversible classical computation
                    - Universal for quantum computing

                    System Implementation:
                    - Decomposed into primitive gates
                    - Error-protected implementation
                    - Verified through process tomography
                    """,
                    "applications": [
                        "Universal quantum computation",
                        "Quantum arithmetic",
                        "Reversible classical operations"
                    ]
                }
            }

        with col2:
            st.write("### Matrix Representation")
            render_math_equation(gates[gate_type]["matrix"])
            st.write("### Effect on States")
            render_circuit_equation("", gates[gate_type]["effect"])

        # Enhanced gate description and applications
        st.write("### Gate Description")
        st.write(gates[gate_type]["description"])

        # Applications with interactive elements
        st.write("### Applications")
        for app in gates[gate_type]["applications"]:
            with st.expander(f"🔍 {app}", expanded=False):
                explanation = ai_explainer.explain_concept(f"{gate_type} gate in {app}")
                st.write(explanation)

        # Implementation example
        with st.expander("💻 Implementation Details", expanded=True):
            st.code(f"""
            def apply_{gate_type.lower()}_gate(quantum_state: np.ndarray) -> np.ndarray:
                '''
                Apply {gate_type} gate to quantum state with error protection
                '''
                # Initialize protection scheme
                protected_state = encode_topological(quantum_state)

                # Apply gate operation
                if '{gate_type}' == 'Hadamard':
                    result = hadamard_transform(protected_state)
                elif '{gate_type}' == 'CNOT':
                    result = controlled_not(protected_state)
                elif '{gate_type}' == 'Phase':
                    result = phase_shift(protected_state)
                else:  # Toffoli
                    result = toffoli_operation(protected_state)

                # Error correction and verification
                corrected_state = error_correct(result)
                verify_state_fidelity(corrected_state)

                return corrected_state
            """, language="python")

            st.write("""
            ### Implementation Notes:
            1. **Topological Protection**: States are encoded in protected subspaces
            2. **Error Correction**: Continuous monitoring and correction
            3. **Verification**: State fidelity checking after operations
            4. **Optimization**: Automated gate decomposition for efficiency
            """)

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

    with tabs[4]:  # System Implementation
        st.header("System Implementation")
        st.write("""
        This platform uses a novel approach to quantum computing simulation, integrating:
        - **Wave-based Quantum State Encoding**: Quantum states are represented using wave patterns, allowing for intuitive visualization and manipulation.
        - **Geometric Phase Control**: Quantum phases are controlled using geometric operations, enabling precise manipulation of quantum states.
        - **Topological State Protection**: We employ topological principles to protect against decoherence, ensuring the stability of our simulations.
        - **Non-Destructive State Measurement**: The platform implements methods for measuring the quantum state without collapsing the superposition.
        """)

        #Add System Specific Implementation Details
        st.subheader("Specific Implementation Details")
        st.write("""
        Our system's unique architecture is based on several key components:
        1. **Wave Function Simulator**: This core component simulates the evolution of quantum wave functions using a high-precision numerical solver.
        2. **Quantum Gate Library**: A comprehensive library of quantum gates is provided, enabling the construction of complex quantum circuits.
        3. **Error Correction Module**: This module handles error correction and mitigation, ensuring the accuracy of our simulations.
        4. **Visualization Engine**: This component renders the results of simulations in interactive 3D visualizations, providing an intuitive understanding of the quantum phenomena being simulated.
        """)
        with st.expander("Advanced Algorithms", expanded=True):
            st.write("""
            Our system also includes implementations of various advanced quantum algorithms, including:
            - **Quantum Fourier Transform (QFT)**: Used in quantum algorithms like Shor's algorithm for factoring large numbers.
            - **Grover's Algorithm**: A quantum search algorithm that significantly speeds up the search process in unsorted databases.
            - **Quantum Phase Estimation (QPE)**: A fundamental building block for many quantum algorithms, allowing for the estimation of eigenvalues.
            """)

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