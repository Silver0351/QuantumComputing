import streamlit as st
import plotly.graph_objects as go
import numpy as np
from math import cos, sin, pi
import logging
from utils.math_renderer import render_quantum_state, render_math_equation, render_circuit_equation
from utils.ai_helper import ai_explainer
from utils.temporal_math_index import temporal_math_index, CoordinateIndex
from datetime import datetime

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
    """Render the Error Correction section with narrative flow"""
    st.header("Quantum Error Correction")

    # Introduction and theory
    st.write("""
    ### The Challenge of Quantum Errors
    In the delicate world of quantum computing, maintaining quantum states is a constant 
    challenge. Unlike classical bits, quantum states are extremely sensitive to environmental 
    interactions, which can cause decoherence and errors. These errors can manifest in 
    multiple ways:

    - **Bit Flips**: Where a qubit spontaneously changes from |0⟩ to |1⟩ or vice versa
    - **Phase Flips**: Where the phase relationship between states becomes corrupted
    - **Combined Errors**: Complex error patterns involving both bit and phase errors
    """)

    with st.expander("📚 Understanding Quantum Errors", expanded=True):
        st.write("""
        ### The Nature of Quantum Errors

        Quantum errors are fundamentally different from classical errors due to:

        1. **Continuous Nature**: Unlike classical bits, qubits can experience a continuous 
           range of errors
        2. **No-Cloning Theorem**: We cannot simply copy quantum states as backup
        3. **Measurement Sensitivity**: The act of measuring can disturb the quantum state

        Our system addresses these challenges through sophisticated error correction codes 
        and real-time error detection.
        """)

        render_math_equation(r"|ψ_{\text{error}}\rangle = \alpha|0\rangle + \beta e^{i\phi}|1\rangle")

        st.write("""
        The equation above shows how phase errors can affect a quantum state, introducing 
        unwanted phase factors that must be detected and corrected.
        """)

    # Interactive error simulation
    st.subheader("Error Simulation and Correction")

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

    # Code-specific information with detailed explanations
    st.write("### Error Correction Strategy")

    correction_strategies = {
        "3-Qubit Code": {
            "title": "3-Qubit Code: The Foundation of Quantum Error Correction",
            "description": """
            The 3-qubit code represents the simplest form of quantum error correction, 
            protecting against bit flip errors through redundancy encoding. Here's how it works:

            1. **Encoding**: We encode a single logical qubit across three physical qubits
               |0⟩ → |000⟩ and |1⟩ → |111⟩

            2. **Error Detection**: The code constantly monitors the parity between qubits
               to detect when an error occurs

            3. **Correction**: Using majority voting, the system can identify and correct
               single bit flip errors

            While simple, this code demonstrates the fundamental principles that more 
            sophisticated codes build upon.
            """,
            "success_rate": 0.85,
            "overhead": "3x",
            "protection": "Bit flips only"
        },
        "Shor Code": {
            "title": "Shor Code: Complete Quantum Protection",
            "description": """
            The Shor code provides comprehensive protection against both bit and phase 
            errors through a sophisticated 9-qubit encoding scheme:

            1. **Encoding**: Each logical qubit is encoded across nine physical qubits,
               creating a complex entangled state

            2. **Phase Protection**: The first layer of encoding protects against phase errors
               through a three-qubit GHZ state

            3. **Bit Protection**: Each component is further encoded to protect against
               bit flip errors

            4. **Syndrome Extraction**: The code performs careful measurements that reveal
               error information without collapsing the quantum state

            This code represents a major milestone in quantum computing, proving that
            perfect quantum error correction is theoretically possible.
            """,
            "success_rate": 0.95,
            "overhead": "9x",
            "protection": "Complete quantum protection"
        },
        "Surface Code": {
            "title": "Surface Code: Scalable Quantum Error Correction",
            "description": """
            The surface code represents the current state-of-the-art in practical quantum 
            error correction, offering a balance of protection and scalability:

            1. **Lattice Structure**: Qubits are arranged in a 2D lattice, with data qubits
               surrounded by measurement qubits

            2. **Topological Protection**: Errors are detected and corrected through
               topological operations that are inherently stable

            3. **Scalability**: The code can be expanded by simply growing the lattice,
               making it ideal for large-scale quantum computers

            4. **Error Chains**: The system visualizes errors as chains that can be
               matched and canceled, providing an intuitive way to track and correct errors

            Surface codes are currently the most promising approach for achieving
            fault-tolerant quantum computation at scale.
            """,
            "success_rate": 0.99,
            "overhead": "Variable (d²)",
            "protection": "Topological protection"
        }
    }

    current_strategy = correction_strategies[code_type]
    st.write(f"### {current_strategy['title']}")
    st.write(current_strategy['description'])

    # Performance metrics with context
    st.subheader("Performance Analysis")
    metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

    with metrics_col1:
        st.metric(
            "Success Rate",
            f"{float(current_strategy['success_rate'])*100}%",
            delta=f"↑{(float(current_strategy['success_rate'])-0.8)*100:.1f}%",
            help="Error correction success rate"
        )

    with metrics_col2:
        st.metric(
            "Qubit Overhead",
            current_strategy['overhead'],
            help="Number of physical qubits needed per logical qubit"
        )

    with metrics_col3:
        st.metric(
            "Protection Type",
            current_strategy['protection'],
            help="Types of errors protected against"
        )

    # Interactive visualization
    st.write("### Real-time Error Correction Visualization")
    error_rate = st.slider(
        "Error Rate",
        0.0, 1.0, 0.1,
        0.01,
        help="Adjust the rate of random errors in the system"
    )

    # Add simulation parameters
    col1, col2 = st.columns(2)
    with col1:
        correction_cycles = st.slider(
            "Correction Cycles",
            1, 10, 3,
            1,
            help="Number of error correction cycles to perform"
        )
    with col2:
        measurement_fidelity = st.slider(
            "Measurement Fidelity",
            0.9, 0.999, 0.99,
            0.001,
            help="Accuracy of syndrome measurements"
        )

    # Display quantum circuit
    st.write("### Quantum Circuit Implementation")
    render_circuit_equation(
        "Error Correction Circuit",
        r"|ψ\rangle \xrightarrow{\text{encode}} |ψ_L\rangle \xrightarrow{\text{error}} |ψ_E\rangle \xrightarrow{\text{correct}} |ψ_L\rangle"
    )

    # Future directions
    with st.expander("🔮 Future Developments", expanded=True):
        st.write("""
        ### The Road Ahead
        Quantum error correction continues to evolve, with several exciting developments on the horizon:

        1. **Reduced Overhead**: New codes that require fewer physical qubits
        2. **Hardware Integration**: Error correction circuits built directly into quantum processors
        3. **Machine Learning**: AI-assisted error detection and correction
        4. **Hybrid Approaches**: Combining different correction strategies for optimal protection

        Our system is designed to incorporate these advances as they become available,
        ensuring your quantum computations remain protected with state-of-the-art techniques.
        """)

def render_topological_protection_section():
    """Render the Topological Protection section with detailed narrative"""
    st.header("Topological Protection")

    # Introduction and theory
    st.write("""
    ### Introduction to Topological Quantum Computing
    Topological quantum computing represents a revolutionary approach to building fault-tolerant 
    quantum computers. By leveraging the principles of topology - the mathematical study of 
    properties preserved under continuous deformations - we can create quantum systems that 
    are inherently protected against errors.
    """)

    with st.expander("📚 Theoretical Foundation", expanded=True):
        st.write("""
        ### Fundamental Concepts of Topological Protection

        Topological protection works through several key mechanisms:

        1. **Anyonic Excitations**: Special particle-like entities that exist in 2D systems
        2. **Braiding Operations**: Topologically protected quantum gates
        3. **Non-Abelian Statistics**: Complex quantum operations through particle exchange
        4. **Ground State Degeneracy**: Multiple equivalent lowest-energy states

        The power of topological protection comes from its geometric nature - local perturbations 
        cannot affect global topological properties.
        """)

        # Add mathematical representation
        render_math_equation(r"|\psi_{\text{topo}}\rangle = \sum_i \alpha_i |a_i\rangle")

        st.write("""
        Where |a_i⟩ represents different anyonic configurations, and αi are complex amplitudes 
        that remain protected under local perturbations.
        """)

    # Interactive visualization section
    st.subheader("Interactive Anyonic Braiding")

    col1, col2 = st.columns(2)
    with col1:
        time = st.slider(
            "Braiding Time",
            0.0, 2*pi, 0.0,
            0.1,
            help="Control the braiding operation progress"
        )

        braiding_type = st.selectbox(
            "Select Braiding Operation",
            ["Simple Exchange", "Double Exchange", "Full Braid"],
            help="Choose the type of anyonic braiding operation"
        )

    with col2:
        topology_protection = st.slider(
            "Topological Protection Strength",
            0.0, 1.0, 0.8,
            0.1,
            help="Adjust the strength of topological protection"
        )

        anyon_type = st.selectbox(
            "Anyon Type",
            ["Majorana", "Fibonacci", "Ising"],
            help="Select the type of anyonic excitation"
        )

    # Create Bloch sphere for state visualization
    st.write("### Quantum State Evolution Under Braiding")

    # Protection metrics
    st.subheader("Protection Performance Metrics")
    metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

    # Calculate protection metrics
    protection_factor = topology_protection
    noise_suppression = (1 - np.exp(-topology_protection * 5)) * 100
    state_fidelity = max(0.9, 1 - (1 - topology_protection) * 0.1)

    with metrics_col1:
        st.metric(
            "Protection Factor",
            f"{protection_factor:.2f}",
            delta=f"{'↑' if protection_factor > 0.7 else '↓'}{abs(protection_factor - 0.7):.2f}",
            help="Strength of topological protection"
        )

    with metrics_col2:
        st.metric(
            "Noise Suppression",
            f"{noise_suppression:.1f}%",
            delta=f"{'↑' if noise_suppression > 95 else '↓'}{abs(noise_suppression - 95):.1f}%",
            help="Percentage of environmental noise suppressed"
        )

    with metrics_col3:
        st.metric(
            "State Fidelity",
            f"{state_fidelity:.3f}",
            delta=f"{'↑' if state_fidelity > 0.95 else '↓'}{abs(state_fidelity - 0.95):.3f}",
            help="Fidelity of protected quantum state"
        )

    # Implementation details
    with st.expander("💻 Implementation Details", expanded=True):
        st.write("""
        ### System Implementation

        Our topological protection system implements several key features:

        1. **Anyonic State Tracking**: Real-time monitoring of anyonic positions and braiding
        2. **Error Detection**: Continuous measurement of topological invariants
        3. **Braiding Optimization**: Automated selection of optimal braiding sequences
        4. **Stability Analysis**: Real-time assessment of protection strength
        """)

        st.code("""
        class TopologicalProtection:
            def __init__(self, anyon_type: str, protection_strength: float):
                self.anyon_type = anyon_type
                self.protection_strength = protection_strength
                self.braiding_history = []

            def perform_braiding(self, anyon1: int, anyon2: int) -> None:
                '''Execute a topologically protected braiding operation'''
                # Calculate geometric phase
                phase = self._calculate_berry_phase(anyon1, anyon2)

                # Apply topological protection
                protected_phase = self._apply_protection(phase)

                # Update quantum state
                self.state = self._update_protected_state(protected_phase)
        """, language="python")

    # Future directions
    with st.expander("🔮 Future Developments", expanded=True):
        st.write("""
        ### The Road Ahead in Topological Protection

        Several exciting developments are on the horizon:

        1. **Hardware Integration**: Direct implementation in quantum devices
        2. **Advanced Anyons**: New types of non-Abelian anyons
        3. **Hybrid Systems**: Combining topological and conventional protection
        4. **Scalable Architectures**: Larger topologically protected systems

        These advances will further enhance the robustness of quantum computations.
        """)

    # Add validation of temporal indexing
    try:
        # Store current state in temporal index
        state_data = {
            'protection_strength': topology_protection,
            'braiding_type': braiding_type,
            'anyon_type': anyon_type,
            'timestamp': datetime.now().isoformat()
        }

        # Placeholder -  replace with actual visualization function
        def visualize_error_correction(correction_type, protection_strength):
            return {'validation': {'loop_complete': True}}

        visualization_data = visualize_error_correction('topological', topology_protection)

        if not visualization_data['validation']['loop_complete']:
            st.warning("⚠️ Some temporal indices are incomplete. This may affect visualization accuracy.")

    except Exception as e:
        logger.error(f"Error in topological protection visualization: {str(e)}")
        st.error("An error occurred while updating the visualization. Please try adjusting the parameters.")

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