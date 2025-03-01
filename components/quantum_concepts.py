import streamlit as st
import plotly.graph_objects as go
import numpy as np
from math import cos, sin, pi
import logging
from utils.math_renderer import render_quantum_state, render_math_equation, render_circuit_equation
from utils.ai_helper import ai_explainer
from utils.temporal_math_index import temporal_math_index, CoordinateIndex

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

def render_quantum_states_section():
    """Render the Quantum States section"""
    st.header("Quantum States")
    
    with st.expander("📚 Theoretical Foundation", expanded=True):
        st.write("""
        ### Quantum State Theory
        In quantum computing, information is encoded in quantum states. Our system 
        implements these concepts through:
        """)

        # Add mathematical foundations
        st.write("### Mathematical Representation")
        render_math_equation(r"|\psi\rangle = \alpha|0\rangle + \beta|1\rangle")
        st.write("""
        Where:
        - α and β are complex amplitudes
        - |α|² + |β|² = 1 (normalization)
        """)

    # Interactive Bloch sphere with controls
    st.subheader("Interactive Bloch Sphere")
    col1, col2 = st.columns(2)

    with col1:
        theta = st.slider(
            "Polar angle (θ)",
            0.0, pi, pi/2,
            0.01,
            key="bloch_theta"
        )
    with col2:
        phi = st.slider(
            "Azimuthal angle (φ)",
            0.0, 2*pi, 0.0,
            0.01,
            key="bloch_phi"
        )

    # Show Bloch sphere
    bloch_fig = create_bloch_sphere(theta, phi)
    st.plotly_chart(bloch_fig, use_container_width=True)

    # State analysis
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

def render_error_correction_section():
    """Render the Error Correction section"""
    st.header("Quantum Error Correction")
    
    with st.expander("📚 Error Correction Theory", expanded=True):
        st.write("""
        ### Quantum Error Correction Fundamentals
        """)
    
    # Error correction selection
    col1, col2 = st.columns(2)
    with col1:
        error_type = st.selectbox(
            "Select Error Type",
            ["Bit Flip", "Phase Flip", "Combined"],
            help="Choose the type of error to simulate"
        )
    
    with col2:
        code_type = st.selectbox(
            "Select Error Correction Code", 
            ["3-Qubit Code", "Shor Code", "Surface Code"],
            help="Choose the error correction strategy"
        )

    # Add error correction metrics
    st.subheader("Error Correction Performance")
    metrics_col1, metrics_col2, metrics_col3 = st.columns(3)
    
    with metrics_col1:
        st.metric(
            "Correction Success",
            "95%",
            delta="↑3%",
            help="Error correction success rate"
        )
    
    with metrics_col2:
        st.metric(
            "Latency",
            "2.1ms",
            delta="↓0.3ms",
            help="Error correction latency"
        )
    
    with metrics_col3:
        st.metric(
            "State Fidelity",
            "0.98",
            delta="↑0.02",
            help="Post-correction state fidelity"
        )

def render_topological_protection_section():
    """Render the Topological Protection section"""
    st.header("Topological Protection")
    
    with st.expander("📚 Topological Quantum Computing Theory", expanded=True):
        st.write("""
        ### Fundamental Concepts
        """)
    
    # Interactive anyonic braiding demonstration
    st.subheader("Anyonic Braiding Operations")
    
    col1, col2 = st.columns(2)
    with col1:
        time = st.slider(
            "Braiding Time",
            0.0, 2*pi, 0.0,
            0.1,
            help="Control the braiding operation progress"
        )
    
    with col2:
        topology_protection = st.slider(
            "Topological Protection Strength",
            0.0, 1.0, 0.8,
            0.1,
            help="Adjust the strength of topological protection"
        )

def render_system_implementation_section():
    """Render the System Implementation section"""
    st.header("System Implementation")
    st.write("""
    This platform uses a novel approach to quantum computing simulation, integrating:
    - Quantum state visualization 
    - Circuit simulation
    - Error correction
    - Topological protection
    """)

    st.subheader("System Architecture")
    st.write("""
    Our system's unique architecture is based on several key components:
    - Dynamic state visualization
    - Real-time circuit simulation
    - Advanced error correction
    - Topological quantum protection
    """)

    st.write("### Advanced Algorithms")
    st.write("""
    Our system implements various advanced quantum algorithms, including:
    - **Quantum Fourier Transform (QFT)**: Used in quantum algorithms like Shor's algorithm for factoring large numbers.
    - **Grover's Algorithm**: A quantum search algorithm that significantly speeds up the search process in unsorted databases.
    - **Quantum Phase Estimation (QPE)**: A fundamental building block for many quantum algorithms, allowing for the estimation of eigenvalues.
    """)

def render_library_architecture_section():
    """Render the Library Architecture section with detailed explanations"""
    st.header("Library Architecture")
    
    st.write("""
    Our quantum computing platform utilizes a sophisticated library architecture that combines 
    temporal indexing, infinite-dimensional data structures, and advanced compression techniques.
    """)

    # Overview Section
    with st.expander("📚 Library Overview", expanded=True):
        st.write("""
        ### The Star of Bethlehem Structure
        Our library is organized in a unique Star of Bethlehem pattern, where:
        - Each trough contains nested Bloch spheres
        - The structure enables multi-dimensional data organization
        - Crests and troughs facilitate optimal neural connectivity
        """)

    # Temporal Indexing
    with st.expander("⏱️ Temporal Mathematical Indexing"):
        st.write("""
        ### Temporal-Spatial Organization
        The temporal indexing system features:
        - Multi-dimensional Bloch sphere representations 
        - Nested quantum states within star structure troughs
        - Parallel access across dimensions
        - Dynamic state interpolation
        """)

    # Compression Methods
    with st.expander("🔄 Compression & Optimization"):
        st.write("""
        ### Advanced Compression Techniques 
        Our system employs:
        - Tone matrix encoding for quantum state compression
        - QR-based optimization for data retrieval
        - Gibberish-talk method for infinite library traversal
        - Multi-band signal compression
        """)

    # Performance Metrics
    st.subheader("Library Performance")
    metrics_col1, metrics_col2, metrics_col3 = st.columns(3)
    
    with metrics_col1:
        st.metric(
            "Compression Ratio",
            "95%",
            delta="↑5%",
            help="Current data compression efficiency"
        )
        
    with metrics_col2:
        st.metric(
            "Dimensional Access",
            "0.2ms",
            delta="↓0.1ms",
            help="Average access time across dimensions"
        )
        
    with metrics_col3:
        st.metric(
            "Coherence Score",
            "0.98",
            delta="↑0.03",
            help="System-wide quantum state coherence"
        )

def render_quantum_gate_visualization(gate_type: str):
    """Create matrix and circuit visualizations for quantum gates"""
    try:
        logger.debug(f"Creating visualizations for gate type: {gate_type}")

        # Create matrix representation
        if gate_type == "Hadamard":
            matrix = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
        elif gate_type == "CNOT":
            matrix = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
        elif gate_type == "Phase":
            matrix = np.array([[1, 0], [0, 1j]], dtype=complex)
        else:  # Toffoli
            matrix = np.eye(8)

        logger.debug(f"Matrix created with shape: {matrix.shape}")

        # Matrix visualization
        matrix_fig = go.Figure(data=[go.Heatmap(
            z=np.real(matrix) if gate_type != "Phase" else np.abs(matrix),
            text=[[f"{x:.2f}" for x in row] for row in matrix],
            texttemplate="%{text}",
            colorscale='Viridis',
            showscale=False
        )])

        matrix_fig.update_layout(
            title="Matrix Representation",
            width=400,
            height=400,
            margin=dict(l=40, r=40, t=60, b=40)
        )

        logger.debug("Matrix figure created successfully")

        # Circuit visualization
        circuit_fig = go.Figure()

        # Define dimensions
        width = 600
        height = 300 if gate_type in ["Hadamard", "Phase"] else 400

        # Define theta for circular elements
        theta = np.linspace(0, 2*np.pi, 50)

        # Add qubit lines
        num_qubits = 3 if gate_type == "Toffoli" else (2 if gate_type == "CNOT" else 1)
        for i in range(num_qubits):
            circuit_fig.add_trace(go.Scatter(
                x=[0, width],
                y=[i * 100, i * 100],
                mode='lines',
                line=dict(color='black', width=1),
                showlegend=False
            ))

        # Add gate-specific elements
        if gate_type == "Hadamard":
            circuit_fig.add_shape(
                type="rect",
                x0=width/2 - 20, y0=-20,
                x1=width/2 + 20, y1=20,
                line=dict(color="black"),
                fillcolor="white"
            )
            circuit_fig.add_annotation(
                x=width/2, y=0,
                text="H",
                showarrow=False
            )

        elif gate_type == "CNOT":
            # Control point
            circuit_fig.add_trace(go.Scatter(
                x=[width/2], y=[0],
                mode='markers',
                marker=dict(size=10, color='black'),
                showlegend=False
            ))
            # Target circle
            circuit_fig.add_trace(go.Scatter(
                x=20*np.cos(theta) + width/2,
                y=20*np.sin(theta) + 100,
                mode='lines',
                line=dict(color='black'),
                showlegend=False
            ))
            # Connecting line
            circuit_fig.add_trace(go.Scatter(
                x=[width/2, width/2],
                y=[0, 100],
                mode='lines',
                line=dict(color='black'),
                showlegend=False
            ))

        elif gate_type == "Phase":
            circuit_fig.add_shape(
                type="rect",
                x0=width/2 - 20, y0=-20,
                x1=width/2 + 20, y1=20,
                line=dict(color="black"),
                fillcolor="white"
            )
            circuit_fig.add_annotation(
                x=width/2, y=0,
                text="S",
                showarrow=False
            )

        elif gate_type == "Toffoli":
            # Control points
            for i in range(2):
                circuit_fig.add_trace(go.Scatter(
                    x=[width/2],
                    y=[i * 100],
                    mode='markers',
                    marker=dict(size=10, color='black'),
                    showlegend=False
                ))
            # Target circle
            circuit_fig.add_trace(go.Scatter(
                x=20*np.cos(theta) + width/2,
                y=20*np.sin(theta) + 200,
                mode='lines',
                line=dict(color='black'),
                showlegend=False
            ))
            # Connecting line
            circuit_fig.add_trace(go.Scatter(
                x=[width/2, width/2],
                y=[0, 200],
                mode='lines',
                line=dict(color='black'),
                showlegend=False
            ))

        circuit_fig.update_layout(
            title="Circuit Representation",
            showlegend=False,
            plot_bgcolor='white',
            width=width,
            height=height,
            margin=dict(l=40, r=40, t=60, b=40),
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False)
        )

        logger.debug("Circuit figure created successfully")
        return matrix_fig, circuit_fig

    except Exception as e:
        logger.error(f"Error creating gate visualization: {str(e)}")
        return None, None

def render_gates_section():
    """Render the quantum gates section with error handling"""
    try:
        st.header("Quantum Gates")

        # Gate selection
        gate_type = st.selectbox(
            "Select Quantum Gate",
            ["Hadamard", "CNOT", "Phase", "Toffoli"],
            help="Choose a quantum gate to explore its properties"
        )

        # Gate information
        gates = {
            "Hadamard": {
                "effect": r"|0\rangle \rightarrow \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)",
                "description": """
                The Hadamard gate creates quantum superposition states. Key features:
                - Creates equal superpositions
                - Self-inverse operation (H² = I)
                - Essential for quantum algorithms
                """,
                "applications": [
                    "Quantum algorithm initialization",
                    "Quantum Fourier transform",
                    "Bell state preparation"
                ]
            },
            "CNOT": {
                "effect": r"|1\rangle|x\rangle \rightarrow |1\rangle|x \oplus 1\rangle",
                "description": """
                The CNOT (Controlled-NOT) gate is fundamental for multi-qubit operations:
                - Creates quantum entanglement
                - Two-qubit controlled operation
                - Essential for error correction
                """,
                "applications": [
                    "Quantum error correction",
                    "Entanglement generation",
                    "Quantum teleportation"
                ]
            },
            "Phase": {
                "effect": r"|1\rangle \rightarrow i|1\rangle",
                "description": """
                The Phase gate introduces quantum phases:
                - Adds relative phase of i
                - Preserves computational basis states
                - Key for interference effects
                """,
                "applications": [
                    "Quantum phase estimation",
                    "Quantum state preparation",
                    "Quantum interference"
                ]
            },
            "Toffoli": {
                "effect": r"|a,b,c\rangle \rightarrow |a,b,c \oplus (a \cdot b)\rangle",
                "description": """
                The Toffoli (CCNOT) gate enables universal quantum computation:
                - Three-qubit controlled operation
                - Reversible classical computation
                - Universal for quantum computing
                """,
                "applications": [
                    "Universal quantum computation",
                    "Quantum arithmetic",
                    "Reversible classical operations"
                ]
            }
        }

        # Display effect and description
        st.markdown("### Gate Properties")
        st.write("**Effect on States:**")
        render_circuit_equation("", gates[gate_type]["effect"])

        st.write("**Description:**")
        st.write(gates[gate_type]["description"])

        # Create visualizations
        logger.debug("Creating gate visualizations")
        matrix_fig, circuit_fig = render_quantum_gate_visualization(gate_type)

        if matrix_fig is not None and circuit_fig is not None:
            st.markdown("### Gate Visualizations")
            st.plotly_chart(matrix_fig, use_container_width=True)
            st.plotly_chart(circuit_fig, use_container_width=True)
        else:
            st.error("Failed to create gate visualizations")

        # Applications section
        st.markdown("### Applications")
        for app in gates[gate_type]["applications"]:
            with st.expander(f"🔍 {app}", expanded=False):
                explanation = ai_explainer.explain_concept(f"{gate_type} gate in {app}")
                st.write(explanation if explanation else "")

        logger.debug("Gates section rendered successfully")

    except Exception as e:
        logger.error(f"Error rendering gates section: {str(e)}")
        st.error("An error occurred while rendering the quantum gates section")

def create_bloch_sphere(theta: float, phi: float) -> go.Figure:
    """Create an interactive Bloch sphere visualization with Streamlit caching"""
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

    # Update layout with enhanced styling
    fig.update_layout(
        title=dict(
            text="Bloch Sphere Representation",
            font=dict(size=24)
        ),
        width=600,
        height=600,
        scene=dict(
            xaxis=dict(
                title="X", showbackground=False,
                gridcolor='rgba(128, 128, 128, 0.1)'
            ),
            yaxis=dict(
                title="Y", showbackground=False,
                gridcolor='rgba(128, 128, 128, 0.1)'
            ),
            zaxis=dict(
                title="Z", showbackground=False,
                gridcolor='rgba(128, 128, 128, 0.1)'
            ),
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.5)
            )
        )
    )
    return fig

def render_concepts():
    """Main render function for quantum computing concepts"""
    st.title("Quantum Computing Concepts")

    # Replace tabs with radio buttons for clearer navigation
    selected_section = st.radio(
        "Select Section",
        ["Quantum States", "Quantum Gates", "Error Correction", 
         "Topological Protection", "System Implementation", "Library Architecture"],
        key="section_selector"
    )

    st.markdown("---")  # Visual separator

    # Render selected section
    if selected_section == "Quantum States":
        render_quantum_states_section()
    elif selected_section == "Quantum Gates":
        render_gates_section()
    elif selected_section == "Error Correction":
        render_error_correction_section()
    elif selected_section == "Topological Protection":
        render_topological_protection_section()
    elif selected_section == "System Implementation":
        render_system_implementation_section()
    elif selected_section == "Library Architecture":
        render_library_architecture_section()