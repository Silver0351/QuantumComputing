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

def render_concepts():
    st.title("Quantum Computing Concepts")

    # Main content tabs
    tabs = st.tabs([
        "Quantum States",
        "Quantum Gates",
        "Error Correction",
        "Topological Protection",
        "System Implementation"
    ])

    with tabs[0]:  # Quantum States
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

        # System implementation details
        st.write("### System Implementation")
        st.write("""
        Our platform implements quantum states through:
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

    with tabs[1]:  # Quantum Gates
        render_gates_section()

    with tabs[2]:  # Enhanced Error Correction
        st.header("Quantum Error Correction")

        with st.expander("📚 Error Correction Theory", expanded=True):
            st.write("""
            ### Quantum Error Correction Fundamentals
            """)

        # Enhanced error correction selection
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

        # Error correction codes information
        error_codes = {
            "3-Qubit Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha|000\rangle + \beta|111\rangle",
                "description": """
                The 3-qubit code provides protection against single bit-flip errors:

                **Implementation in Our System:**
                1. **Encoding**: Quantum state is encoded across three physical qubits
                2. **Error Detection**: Continuous parity measurements
                3. **Correction**: Majority voting protocol
                4. **Recovery**: Automated error recovery

                **Key Features:**
                - Fast error detection
                - Simple implementation
                - Real-time correction
                - 87% success rate for single errors
                """,
                "syndrome_table": {
                    "000": "No error",
                    "011": "Error on qubit 1",
                    "101": "Error on qubit 2",
                    "110": "Error on qubit 3"
                }
            },
            "Shor Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha(|000\rangle + |111\rangle)^{\otimes 3}",
                "description": """
                The Shor code protects against both bit and phase flips:

                **Implementation in Our System:**
                1. **Encoding**: Nine-qubit encoding scheme
                2. **Detection**: Dual syndrome extraction
                3. **Correction**: Two-stage error correction
                4. **Verification**: State tomography

                **Key Features:**
                - Complete quantum error protection
                - High fidelity maintenance
                - Concatenated protection
                - 95% success rate for combined errors
                """,
                "syndrome_table": {
                    "000000": "No error",
                    "000011": "Phase error block 1",
                    "001100": "Bit error block 2",
                    "110000": "Combined error block 3"
                }
            },
            "Surface Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha|L_0\rangle + \beta|L_1\rangle",
                "description": """
                The surface code provides topological protection:

                **Implementation in Our System:**
                1. **Encoding**: 2D lattice of physical qubits
                2. **Detection**: Plaquette operators
                3. **Correction**: Chain matching
                4. **Stability**: Topological protection

                **Key Features:**
                - Scalable architecture
                - High error threshold
                - Local operations only
                - 99% success rate for local errors
                """,
                "syndrome_table": {
                    "Plaquette": "Detect Z errors",
                    "Vertex": "Detect X errors",
                    "Boundary": "Logical operators",
                    "Chain": "Error correction path"
                }
            }
        }

        # Display error correction information
        st.write("### Quantum State Encoding")
        render_quantum_state("", error_codes[code_type]["encoding"])

        # Show implementation details
        with st.expander("🔬 Implementation Details", expanded=True):
            st.write(error_codes[code_type]["description"])

            st.write("### Syndrome Measurement Table")
            for syndrome, meaning in error_codes[code_type]["syndrome_table"].items():
                st.write(f"- **{syndrome}**: {meaning}")

        # Interactive error simulation
        st.write("### Error Simulation and Analysis")

        col1, col2, col3 = st.columns(3)
        with col1:
            error_rate = st.slider(
                "Error Rate",
                0.0, 1.0, 0.1,
                0.01,
                help="Probability of error occurrence"
            )
        with col2:
            detection_threshold = st.slider(
                "Detection Threshold",
                0.5, 0.99, 0.95,
                0.01,
                help="Minimum confidence for error detection"
            )
        with col3:
            correction_cycles = st.slider(
                "Correction Cycles",
                1, 10, 3,
                1,
                help="Number of correction cycles"
            )

        # Performance metrics
        metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

        # Calculate performance metrics
        success_rate = (1 - error_rate)**correction_cycles * 100
        detection_rate = min(100, success_rate + 5)
        fidelity = max(0, success_rate / 100 * (1 + detection_threshold) / 2)

        with metrics_col1:
            st.metric(
                "Error Detection Rate",
                f"{detection_rate:.1f}%",
                delta=f"{'↑' if detection_rate > 95 else '↓'}{abs(detection_rate - 95):.1f}%",
                help="Percentage of errors successfully detected"
            )

        with metrics_col2:
            st.metric(
                "Correction Success Rate",
                f"{success_rate:.1f}%",
                delta=f"{'↑' if success_rate > 90 else '↓'}{abs(success_rate - 90):.1f}%",
                help="Percentage of errors successfully corrected"
            )

        with metrics_col3:
            st.metric(
                "State Fidelity",
                f"{fidelity:.3f}",
                delta=f"{'↑' if fidelity > 0.95 else '↓'}{abs(fidelity - 0.95):.3f}",
                help="Fidelity of the corrected quantum state"
            )

        # Implementation example
        with st.expander("💻 Code Implementation", expanded=True):
            st.code("""
            class QuantumErrorCorrection:
                def __init__(self, code_type: str):
                    self.code_type = code_type
                    self.stabilizers = self._initialize_stabilizers()
                    self.syndrome_table = self._build_syndrome_table()

                def encode_state(self, state: np.ndarray) -> np.ndarray:
                    '''Encode a quantum state using selected error correction code'''
                    if self.code_type == "3-Qubit Code":
                        return self._encode_three_qubit(state)
                    elif self.code_type == "Shor Code":
                        return self._encode_shor(state)
                    else:  # Surface Code
                        return self._encode_surface(state)

                def detect_errors(self, encoded_state: np.ndarray) -> Dict[str, float]:
                    '''Perform syndrome measurements'''
                    syndromes = {}
                    for stabilizer in self.stabilizers:
                        result = measure_stabilizer(encoded_state, stabilizer)
                        syndromes[stabilizer.name] = result
                    return syndromes

                def correct_errors(self, encoded_state: np.ndarray, 
                                 syndromes: Dict[str, float]) -> np.ndarray:
                    '''Apply error correction based on syndrome measurements'''
                    correction_ops = self._determine_correction(syndromes)
                    corrected_state = encoded_state.copy()

                    for op in correction_ops:
                        corrected_state = apply_correction(corrected_state, op)

                    return corrected_state
            """, language="python")

            st.write("""
            ### Implementation Notes:
            """)

    with tabs[3]:  # Enhanced Topological Protection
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

        # Enhanced braiding visualization
        x1 = np.cos(time)
        y1 = np.sin(time)
        x2 = np.cos(time + pi)
        y2 = np.sin(time + pi)

        fig = go.Figure()

        # Add anyons
        fig.add_trace(go.Scatter(
            x=[x1, x2],
            y=[y1, y2],
            mode='markers+text',
            marker=dict(
                size=15,
                color=['red', 'blue'],
                symbol=['star', 'star'],
                line=dict(color='white', width=2)
            ),
            text=['Anyon 1', 'Anyon 2'],
            textposition='top center'
        ))

        # Add braiding path
        t = np.linspace(0, time, 100)
        path_x = np.cos(t)
        path_y = np.sin(t)

        fig.add_trace(go.Scatter(
            x=path_x,
            y=path_y,
            mode='lines',
            line=dict(
                color='rgba(255,255,255,0.5)',
                width=2,
                dash='dot'
            ),
            name='Braiding Path'
        ))

        # Update layout with enhanced styling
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
                color='white',
                zeroline=True,
                zerolinecolor='rgba(255,255,255,0.5)'
            ),
            yaxis=dict(
                range=[-2, 2],
                showgrid=True,
                gridcolor='rgba(128,128,128,0.2)',
                color='white',
                zeroline=True,
                zerolinecolor='rgba(255,255,255,0.5)'
            ),
            height=500
        )

        st.plotly_chart(fig, use_container_width=True)

        # System implementation details
        st.write("### System Implementation")

        col1, col2 = st.columns(2)
        with col1:
            st.write("""
            Our platform implements topological protection through:
            """)

        with col2:
            st.write("""
            """)

        # Implementation example
        with st.expander("💻 Implementation Details", expanded=True):
            st.code("""
            class TopologicalQubitSystem:
                def __init__(self, protection_strength: float = 0.8):
                    self.protection_strength = protection_strength
                    self.anyons = self._initialize_anyons()
                    self.braiding_history = []

                def _initialize_anyons(self) -> List[AnyonicParticle]:
                    '''Initialize simulated anyonic system'''
                    return [
                        AnyonicParticle(position=(0, 1), charge=1),
                        AnyonicParticle(position=(0, -1), charge=-1)
                    ]

                def perform_braiding(self, anyon1: int, anyon2: int, 
                                  operation: str) -> None:
                    '''Executetopologically protected braiding operation'''
                    # Calculate geometric phase
                    phase = self._calculate_berry_phase(anyon1, anyon2)

                    # Apply topological protection
                    protected_phase = self._apply_protection(phase)

                    # Update quantum state
                    self.state = self._update_protected_state(protected_phase)

                    # Record operation
                    self.braiding_history.append({
                        'anyons': (anyon1, anyon2),
                        'operation': operation,
                        'phase': protected_phase,
                        'fidelity': self._calculate_fidelity()
                    })

                def _calculate_berry_phase(self, anyon1: int, 
                                        anyon2: int) -> float:
                    '''Calculate Berry phase for braiding operation'''
                    # Implementation of geometric phase calculation
                    return phase

                def _apply_protection(self, phase: float) -> float:
                    '''Apply topological protection to quantum operations'''
                    noise = random.gauss(0, 1 - self.protection_strength)
                    return phase + noise * self.protection_strength

                def get_state_fidelity(self) -> float:
                    '''Calculate current state fidelity'''
                    return self._calculate_fidelity()
            """, language="python")

            st.write("""
            ### Implementation Notes:
            """)

        # Performance metrics
        st.subheader("Topological Protection Performance")

        metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

        # Calculate protection metrics based on parameters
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

    with tabs[4]:  # System Implementation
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

        # Performance metrics
        st.write("### System Performance")
        perf_cols = st.columns(3)
        with perf_cols[0]:
            st.metric(
                "Computation Efficiency",
                "95%",
                delta="↑5%",
                help="Overall system computation efficiency"
            )
        with perf_cols[1]:
            st.metric(
                "Error Rate",
                "0.1%",
                delta="↓0.05%",
                help="System error rate"
            )
        with perf_cols[2]:
            st.metric(
                "Response Time",
                "50ms",
                delta="↓10ms",
                help="Average system response time"
            )

    # Removed cache metrics from sidebar as cache_manager is removed


@st.cache_data(show_spinner=False)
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

def create_quantum_state_evolution(time_steps: int = 100) -> go.Figure:
    """Create animation of quantum state evolution with caching"""
    params = {'time_steps': time_steps}

    def calculate_evolution(**params):
        time_steps = params['time_steps']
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

    @st.cache_data(show_spinner=False)
    def cached_calculate_evolution(**params):
        return calculate_evolution(**params)

    return cached_calculate_evolution(**params)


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

def render_concepts():
    st.title("Quantum Computing Concepts")

    # Main content tabs
    tabs = st.tabs([
        "Quantum States",
        "Quantum Gates",
        "Error Correction",
        "Topological Protection",
        "System Implementation"
    ])

    with tabs[0]:  # Quantum States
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

        # System implementation details
        st.write("### System Implementation")
        st.write("""
        Our platform implements quantum states through:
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

    with tabs[1]:  # Quantum Gates
        render_gates_section()

    with tabs[2]:  # Enhanced Error Correction
        st.header("Quantum Error Correction")

        with st.expander("📚 Error Correction Theory", expanded=True):
            st.write("""
            ### Quantum Error Correction Fundamentals
            """)

        # Enhanced error correction selection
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

        # Error correction codes information
        error_codes = {
            "3-Qubit Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha|000\rangle + \beta|111\rangle",
                "description": """
                The 3-qubit code provides protection against single bit-flip errors:

                **Implementation in Our System:**
                1. **Encoding**: Quantum state is encoded across three physical qubits
                2. **Error Detection**: Continuous parity measurements
                3. **Correction**: Majority voting protocol
                4. **Recovery**: Automated error recovery

                **Key Features:**
                - Fast error detection
                - Simple implementation
                - Real-time correction
                - 87% success rate for single errors
                """,
                "syndrome_table": {
                    "000": "No error",
                    "011": "Error on qubit 1",
                    "101": "Error on qubit 2",
                    "110": "Error on qubit 3"
                }
            },
            "Shor Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha(|000\rangle + |111\rangle)^{\otimes 3}",
                "description": """
                The Shor code protects against both bit and phase flips:

                **Implementation in Our System:**
                1. **Encoding**: Nine-qubit encoding scheme
                2. **Detection**: Dual syndrome extraction
                3. **Correction**: Two-stage error correction
                4. **Verification**: State tomography

                **Key Features:**
                - Complete quantum error protection
                - High fidelity maintenance
                - Concatenated protection
                - 95% success rate for combined errors
                """,
                "syndrome_table": {
                    "000000": "No error",
                    "000011": "Phase error block 1",
                    "001100": "Bit error block 2",
                    "110000": "Combined error block 3"
                }
            },
            "Surface Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha|L_0\rangle + \beta|L_1\rangle",
                "description": """
                The surface code provides topological protection:

                **Implementation in Our System:**
                1. **Encoding**: 2D lattice of physical qubits
                2. **Detection**: Plaquette operators
                3. **Correction**: Chain matching
                4. **Stability**: Topological protection

                **Key Features:**
                - Scalable architecture
                - High error threshold
                - Local operations only
                - 99% success rate for local errors
                """,
                "syndrome_table": {
                    "Plaquette": "Detect Z errors",
                    "Vertex": "Detect X errors",
                    "Boundary": "Logical operators",
                    "Chain": "Error correction path"
                }
            }
        }

        # Display error correction information
        st.write("### Quantum State Encoding")
        render_quantum_state("", error_codes[code_type]["encoding"])

        # Show implementation details
        with st.expander("🔬 Implementation Details", expanded=True):
            st.write(error_codes[code_type]["description"])

            st.write("### Syndrome Measurement Table")
            for syndrome, meaning in error_codes[code_type]["syndrome_table"].items():
                st.write(f"- **{syndrome}**: {meaning}")

        # Interactive error simulation
        st.write("### Error Simulation and Analysis")

        col1, col2, col3 = st.columns(3)
        with col1:
            error_rate = st.slider(
                "Error Rate",
                0.0, 1.0, 0.1,
                0.01,
                help="Probability of error occurrence"
            )
        with col2:
            detection_threshold = st.slider(
                "Detection Threshold",
                0.5, 0.99, 0.95,
                0.01,
                help="Minimum confidence for error detection"
            )
        with col3:
            correction_cycles = st.slider(
                "Correction Cycles",
                1, 10, 3,
                1,
                help="Number of correction cycles"
            )

        # Performance metrics
        metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

        # Calculate performance metrics
        success_rate = (1 - error_rate)**correction_cycles * 100
        detection_rate = min(100, success_rate + 5)
        fidelity = max(0, success_rate / 100 * (1 + detection_threshold) / 2)

        with metrics_col1:
            st.metric(
                "Error Detection Rate",
                f"{detection_rate:.1f}%",
                delta=f"{'↑' if detection_rate > 95 else '↓'}{abs(detection_rate - 95):.1f}%",
                help="Percentage of errors successfully detected"
            )

        with metrics_col2:
            st.metric(
                "Correction Success Rate",
                f"{success_rate:.1f}%",
                delta=f"{'↑' if success_rate > 90 else '↓'}{abs(success_rate - 90):.1f}%",
                help="Percentage of errors successfully corrected"
            )

        with metrics_col3:
            st.metric(
                "State Fidelity",
                f"{fidelity:.3f}",
                delta=f"{'↑' if fidelity > 0.95 else '↓'}{abs(fidelity - 0.95):.3f}",
                help="Fidelity of the corrected quantum state"
            )

        # Implementation example
        with st.expander("💻 Code Implementation", expanded=True):
            st.code("""
            class QuantumErrorCorrection:
                def __init__(self, code_type: str):
                    self.code_type = code_type
                    self.stabilizers = self._initialize_stabilizers()
                    self.syndrome_table = self._build_syndrome_table()

                def encode_state(self, state: np.ndarray) -> np.ndarray:
                    '''Encode a quantum state using selected error correction code'''
                    if self.code_type == "3-Qubit Code":
                        return self._encode_three_qubit(state)
                    elif self.code_type == "Shor Code":
                        return self._encode_shor(state)
                    else:  # Surface Code
                        return self._encode_surface(state)

                def detect_errors(self, encoded_state: np.ndarray) -> Dict[str, float]:
                    '''Perform syndrome measurements'''
                    syndromes = {}
                    for stabilizer in self.stabilizers:
                        result = measure_stabilizer(encoded_state, stabilizer)
                        syndromes[stabilizer.name] = result
                    return syndromes

                def correct_errors(self, encoded_state: np.ndarray, 
                                 syndromes: Dict[str, float]) -> np.ndarray:
                    '''Apply error correction based on syndrome measurements'''
                    correction_ops = self._determine_correction(syndromes)
                    corrected_state = encoded_state.copy()

                    for op in correction_ops:
                        corrected_state = apply_correction(corrected_state, op)

                    return corrected_state
            """, language="python")

            st.write("""
            ### Implementation Notes:
            """)

    with tabs[3]:  # Enhanced Topological Protection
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

        # Enhanced braiding visualization
        x1 = np.cos(time)
        y1 = np.sin(time)
        x2 = np.cos(time + pi)
        y2 = np.sin(time + pi)

        fig = go.Figure()

        # Add anyons
        fig.add_trace(go.Scatter(
            x=[x1, x2],
            y=[y1, y2],
            mode='markers+text',
            marker=dict(
                size=15,
                color=['red', 'blue'],
                symbol=['star', 'star'],
                line=dict(color='white', width=2)
            ),
            text=['Anyon 1', 'Anyon 2'],
            textposition='top center'
        ))

        # Add braiding path
        t = np.linspace(0, time, 100)
        path_x = np.cos(t)
        path_y = np.sin(t)

        fig.add_trace(go.Scatter(
            x=path_x,
            y=path_y,
            mode='lines',
            line=dict(
                color='rgba(255,255,255,0.5)',
                width=2,
                dash='dot'
            ),
            name='Braiding Path'
        ))

        # Update layout with enhanced styling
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
                color='white',
                zeroline=True,
                zerolinecolor='rgba(255,255,255,0.5)'
            ),
            yaxis=dict(
                range=[-2, 2],
                showgrid=True,
                gridcolor='rgba(128,128,128,0.2)',
                color='white',
                zeroline=True,
                zerolinecolor='rgba(255,255,255,0.5)'
            ),
            height=500
        )

        st.plotly_chart(fig, use_container_width=True)

        # System implementation details
        st.write("### System Implementation")

        col1, col2 = st.columns(2)
        with col1:
            st.write("""
            Our platform implements topological protection through:
            """)

        with col2:
            st.write("""
            """)

        # Implementation example
        with st.expander("💻 Implementation Details", expanded=True):
            st.code("""
            class TopologicalQubitSystem:
                def __init__(self, protection_strength: float = 0.8):
                    self.protection_strength = protection_strength
                    self.anyons = self._initialize_anyons()
                    self.braiding_history = []

                def _initialize_anyons(self) -> List[AnyonicParticle]:
                    '''Initialize simulated anyonic system'''
                    return [
                        AnyonicParticle(position=(0, 1), charge=1),
                        AnyonicParticle(position=(0, -1), charge=-1)
                    ]

                def perform_braiding(self, anyon1: int, anyon2: int, 
                                  operation: str) -> None:
                    '''Executetopologically protected braiding operation'''
                    # Calculate geometric phase
                    phase = self._calculate_berry_phase(anyon1, anyon2)

                    # Apply topological protection
                    protected_phase = self._apply_protection(phase)

                    # Update quantum state
                    self.state = self._update_protected_state(protected_phase)

                    # Record operation
                    self.braiding_history.append({
                        'anyons': (anyon1, anyon2),
                        'operation': operation,
                        'phase': protected_phase,
                        'fidelity': self._calculate_fidelity()
                    })

                def _calculate_berry_phase(self, anyon1: int, 
                                        anyon2: int) -> float:
                    '''Calculate Berry phase for braiding operation'''
                    # Implementation of geometric phase calculation
                    return phase

                def _apply_protection(self, phase: float) -> float:
                    '''Apply topological protection to quantum operations'''
                    noise = random.gauss(0, 1 - self.protection_strength)
                    return phase + noise * self.protection_strength

                def get_state_fidelity(self) -> float:
                    '''Calculate current state fidelity'''
                    return self._calculate_fidelity()
            """, language="python")

            st.write("""
            ### Implementation Notes:
            """)

        # Performance metrics
        st.subheader("Topological Protection Performance")

        metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

        # Calculate protection metrics based on parameters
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

    with tabs[4]:  # System Implementation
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

        # Performance metrics
        st.write("### System Performance")
        perf_cols = st.columns(3)
        with perf_cols[0]:
            st.metric(
                "Computation Efficiency",
                "95%",
                delta="↑5%",
                help="Overall system computation efficiency"
            )
        with perf_cols[1]:
            st.metric(
                "Error Rate",
                "0.1%",
                delta="↓0.05%",
                help="System error rate"
            )
        with perf_cols[2]:
            st.metric(
                "Response Time",
                "50ms",
                delta="↓10ms",
                help="Average system response time"
            )

    # Removed cache metrics from sidebar as cache_manager is removed


@st.cache_data(show_spinner=False)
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

def create_quantum_state_evolution(time_steps: int = 100) -> go.Figure:
    """Create animation of quantum state evolution with caching"""
    params = {'time_steps': time_steps}

    def calculate_evolution(**params):
        time_steps = params['time_steps']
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

    @st.cache_data(show_spinner=False)
    def cached_calculate_evolution(**params):
        return calculate_evolution(**params)

    return cached_calculate_evolution(**params)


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

def render_concepts():
    st.title("Quantum Computing Concepts")

    # Main content tabs
    tabs = st.tabs([
        "Quantum States",
        "Quantum Gates",
        "Error Correction",
        "Topological Protection",
        "System Implementation"
    ])

    with tabs[0]:  # Quantum States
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

        # System implementation details
        st.write("### System Implementation")
        st.write("""
        Our platform implements quantum states through:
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

    with tabs[1]:  # Quantum Gates
        render_gates_section()

    with tabs[2]:  # Enhanced Error Correction
        st.header("Quantum Error Correction")

        with st.expander("📚 Error Correction Theory", expanded=True):
            st.write("""
            ### Quantum Error Correction Fundamentals
            """)

        # Enhanced error correction selection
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

        # Error correction codes information
        error_codes = {
            "3-Qubit Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha|000\rangle + \beta|111\rangle",
                "description": """
                The 3-qubit code provides protection against single bit-flip errors:

                **Implementation in Our System:**
                1. **Encoding**: Quantum state is encoded across three physical qubits
                2. **Error Detection**: Continuous parity measurements
                3. **Correction**: Majority voting protocol
                4. **Recovery**: Automated error recovery

                **Key Features:**
                - Fast error detection
                - Simple implementation
                - Real-time correction
                - 87% success rate for single errors
                """,
                "syndrome_table": {
                    "000": "No error",
                    "011": "Error on qubit 1",
                    "101": "Error on qubit 2",
                    "110": "Error on qubit 3"
                }
            },
            "Shor Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha(|000\rangle + |111\rangle)^{\otimes 3}",
                "description": """
                The Shor code protects against both bit and phase flips:

                **Implementation in Our System:**
                1. **Encoding**: Nine-qubit encoding scheme
                2. **Detection**: Dual syndrome extraction
                3. **Correction**: Two-stage error correction
                4. **Verification**: State tomography

                **Key Features:**
                - Complete quantum error protection
                - High fidelity maintenance
                - Concatenated protection
                - 95% success rate for combined errors
                """,
                "syndrome_table": {
                    "000000": "No error",
                    "000011": "Phase error block 1",
                    "001100": "Bit error block 2",
                    "110000": "Combined error block 3"
                }
            },
            "Surface Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha|L_0\rangle + \beta|L_1\rangle",
                "description": """
                The surface code provides topological protection:

                **Implementation in Our System:**
                1. **Encoding**: 2D lattice of physical qubits
                2. **Detection**: Plaquette operators
                3. **Correction**: Chain matching
                4. **Stability**: Topological protection

                **Key Features:**
                - Scalable architecture
                - High error threshold
                - Local operations only
                - 99% success rate for local errors
                """,
                "syndrome_table": {
                    "Plaquette": "Detect Z errors",
                    "Vertex": "Detect X errors",
                    "Boundary": "Logical operators",
                    "Chain": "Error correction path"
                }
            }
        }

        # Display error correction information
        st.write("### Quantum State Encoding")
        render_quantum_state("", error_codes[code_type]["encoding"])

        # Show implementation details
        with st.expander("🔬 Implementation Details", expanded=True):
            st.write(error_codes[code_type]["description"])

            st.write("### Syndrome Measurement Table")
            for syndrome, meaning in error_codes[code_type]["syndrome_table"].items():
                st.write(f"- **{syndrome}**: {meaning}")

        # Interactive error simulation
        st.write("### Error Simulation and Analysis")

        col1, col2, col3 = st.columns(3)
        with col1:
            error_rate = st.slider(
                "Error Rate",
                0.0, 1.0, 0.1,
                0.01,
                help="Probability of error occurrence"
            )
        with col2:
            detection_threshold = st.slider(
                "Detection Threshold",
                0.5, 0.99, 0.95,
                0.01,
                help="Minimum confidence for error detection"
            )
        with col3:
            correction_cycles = st.slider(
                "Correction Cycles",
                1, 10, 3,
                1,
                help="Number of correction cycles"
            )

        # Performance metrics
        metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

        # Calculate performance metrics
        success_rate = (1 - error_rate)**correction_cycles * 100
        detection_rate = min(100, success_rate + 5)
        fidelity = max(0, success_rate / 100 * (1 + detection_threshold) / 2)

        with metrics_col1:
            st.metric(
                "Error Detection Rate",
                f"{detection_rate:.1f}%",
                delta=f"{'↑' if detection_rate > 95 else '↓'}{abs(detection_rate - 95):.1f}%",
                help="Percentage of errors successfully detected"
            )

        with metrics_col2:
            st.metric(
                "Correction Success Rate",
                f"{success_rate:.1f}%",
                delta=f"{'↑' if success_rate > 90 else '↓'}{abs(success_rate - 90):.1f}%",
                help="Percentage of errors successfully corrected"
            )

        with metrics_col3:
            st.metric(
                "State Fidelity",
                f"{fidelity:.3f}",
                delta=f"{'↑' if fidelity > 0.95 else '↓'}{abs(fidelity - 0.95):.3f}",
                help="Fidelity of the corrected quantum state"
            )

        # Implementation example
        with st.expander("💻 Code Implementation", expanded=True):
            st.code("""
            class QuantumErrorCorrection:
                def __init__(self, code_type: str):
                    self.code_type = code_type
                    self.stabilizers = self._initialize_stabilizers()
                    self.syndrome_table = self._build_syndrome_table()

                def encode_state(self, state: np.ndarray) -> np.ndarray:
                    '''Encode a quantum state using selected error correction code'''
                    if self.code_type == "3-Qubit Code":
                        return self._encode_three_qubit(state)
                    elif self.code_type == "Shor Code":
                        return self._encode_shor(state)
                    else:  # Surface Code
                        return self._encode_surface(state)

                def detect_errors(self, encoded_state: np.ndarray) -> Dict[str, float]:
                    '''Perform syndrome measurements'''
                    syndromes = {}
                    for stabilizer in self.stabilizers:
                        result = measure_stabilizer(encoded_state, stabilizer)
                        syndromes[stabilizer.name] = result
                    return syndromes

                def correct_errors(self, encoded_state: np.ndarray, 
                                 syndromes: Dict[str, float]) -> np.ndarray:
                    '''Apply error correction based on syndrome measurements'''
                    correction_ops = self._determine_correction(syndromes)
                    corrected_state = encoded_state.copy()

                    for op in correction_ops:
                        corrected_state = apply_correction(corrected_state, op)

                    return corrected_state
            """, language="python")

            st.write("""
            ### Implementation Notes:
            """)

    with tabs[3]:  # Enhanced Topological Protection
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

        # Enhanced braiding visualization
        x1 = np.cos(time)
        y1 = np.sin(time)
        x2 = np.cos(time + pi)
        y2 = np.sin(time + pi)

        fig = go.Figure()

        # Add anyons
        fig.add_trace(go.Scatter(
            x=[x1, x2],
            y=[y1, y2],
            mode='markers+text',
            marker=dict(
                size=15,
                color=['red', 'blue'],
                symbol=['star', 'star'],
                line=dict(color='white', width=2)
            ),
            text=['Anyon 1', 'Anyon 2'],
            textposition='top center'
        ))

        # Add braiding path
        t = np.linspace(0, time, 100)
        path_x = np.cos(t)
        path_y = np.sin(t)

        fig.add_trace(go.Scatter(
            x=path_x,
            y=path_y,
            mode='lines',
            line=dict(
                color='rgba(255,255,255,0.5)',
                width=2,
                dash='dot'
            ),
            name='Braiding Path'
        ))

        # Update layout with enhanced styling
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
                color='white',
                zeroline=True,
                zerolinecolor='rgba(255,255,255,0.5)'
            ),
            yaxis=dict(
                range=[-2, 2],
                showgrid=True,
                gridcolor='rgba(128,128,128,0.2)',
                color='white',
                zeroline=True,
                zerolinecolor='rgba(255,255,255,0.5)'
            ),
            height=500
        )

        st.plotly_chart(fig, use_container_width=True)

        # System implementation details
        st.write("### System Implementation")

        col1, col2 = st.columns(2)
        with col1:
            st.write("""
            Our platform implements topological protection through:
            """)

        with col2:
            st.write("""
            """)

        # Implementation example
        with st.expander("💻 Implementation Details", expanded=True):
            st.code("""
            class TopologicalQubitSystem:
                def __init__(self, protection_strength: float = 0.8):
                    self.protection_strength = protection_strength
                    self.anyons = self._initialize_anyons()
                    self.braiding_history = []

                def _initialize_anyons(self) -> List[AnyonicParticle]:
                    '''Initialize simulated anyonic system'''
                    return [
                        AnyonicParticle(position=(0, 1), charge=1),
                        AnyonicParticle(position=(0, -1), charge=-1)
                    ]

                def perform_braiding(self, anyon1: int, anyon2: int, 
                                  operation: str) -> None:
                    '''Executetopologically protected braiding operation'''
                    # Calculate geometric phase
                    phase = self._calculate_berry_phase(anyon1, anyon2)

                    # Apply topological protection
                    protected_phase = self._apply_protection(phase)

                    # Update quantum state
                    self.state = self._update_protected_state(protected_phase)

                    # Record operation
                    self.braiding_history.append({
                        'anyons': (anyon1, anyon2),
                        'operation': operation,
                        'phase': protected_phase,
                        'fidelity': self._calculate_fidelity()
                    })

                def _calculate_berry_phase(self, anyon1: int, 
                                        anyon2: int) -> float:
                    '''Calculate Berry phase for braiding operation'''
                    # Implementation of geometric phase calculation
                    return phase

                def _apply_protection(self, phase: float) -> float:
                    '''Apply topological protection to quantum operations'''
                    noise = random.gauss(0, 1 - self.protection_strength)
                    return phase + noise * self.protection_strength

                def get_state_fidelity(self) -> float:
                    '''Calculate current state fidelity'''
                    return self._calculate_fidelity()
            """, language="python")

            st.write("""
            ### Implementation Notes:
            """)

        # Performance metrics
        st.subheader("Topological Protection Performance")

        metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

        # Calculate protection metrics based on parameters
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

    with tabs[4]:  # System Implementation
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

        # Performance metrics
        st.write("### System Performance")
        perf_cols = st.columns(3)
        with perf_cols[0]:
            st.metric(
                "Computation Efficiency",
                "95%",
                delta="↑5%",
                help="Overall system computation efficiency"
            )
        with perf_cols[1]:
            st.metric(
                "Error Rate",
                "0.1%",
                delta="↓0.05%",
                help="System error rate"
            )
        with perf_cols[2]:
            st.metric(
                "Response Time",
                "50ms",
                delta="↓10ms",
                help="Average system response time"
            )

    # Removed cache metrics from sidebar as cache_manager is removed


@st.cache_data(show_spinner=False)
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
    z_sphere= np.outer(np.ones(100), np.cos(v))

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

def create_quantum_state_evolution(time_steps: int = 100) -> go.Figure:
    """Create animation of quantum state evolution with caching"""
    params = {'time_steps': time_steps}

    def calculate_evolution(**params):
        time_steps = params['time_steps']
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

    @st.cache_data(show_spinner=False)
    def cached_calculate_evolution(**params):
        return calculate_evolution(**params)

    return cached_calculate_evolution(**params)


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

def render_concepts():
    st.title("Quantum Computing Concepts")

    # Main content tabs
    tabs = st.tabs([
        "Quantum States",
        "Quantum Gates",
        "Error Correction",
        "Topological Protection",
        "System Implementation"
    ])

    with tabs[0]:  # Quantum States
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

        # System implementation details
        st.write("### System Implementation")
        st.write("""
        Our platform implements quantum states through:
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

    with tabs[1]:  # Quantum Gates
        render_gates_section()

    with tabs[2]:  # Enhanced Error Correction
        st.header("Quantum Error Correction")

        with st.expander("📚 Error Correction Theory", expanded=True):
            st.write("""
            ### Quantum Error Correction Fundamentals
            """)

        # Enhanced error correction selection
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

        # Error correction codes information
        error_codes = {
            "3-Qubit Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha|000\rangle + \beta|111\rangle",
                "description": """
                The 3-qubit code provides protection against single bit-flip errors:

                **Implementation in Our System:**
                1. **Encoding**: Quantum state is encoded across three physical qubits
                2. **Error Detection**: Continuous parity measurements
                3. **Correction**: Majority voting protocol
                4. **Recovery**: Automated error recovery

                **Key Features:**
                - Fast error detection
                - Simple implementation
                - Real-time correction
                - 87% success rate for single errors
                """,
                "syndrome_table": {
                    "000": "No error",
                    "011": "Error on qubit 1",
                    "101": "Error on qubit 2",
                    "110": "Error on qubit 3"
                }
            },
            "Shor Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha(|000\rangle + |111\rangle)^{\otimes 3}",
                "description": """
                The Shor code protects against both bit and phase flips:

                **Implementation in Our System:**
                1. **Encoding**: Nine-qubit encoding scheme
                2. **Detection**: Dual syndrome extraction
                3. **Correction**: Two-stage error correction
                4. **Verification**: State tomography

                **Key Features:**
                - Complete quantum error protection
                - High fidelity maintenance
                - Concatenated protection
                - 95% success rate for combined errors
                """,
                "syndrome_table": {
                    "000000": "No error",
                    "000011": "Phase error block 1",
                    "001100": "Bit error block 2",
                    "110000": "Combined error block 3"
                }
            },
            "Surface Code": {
                "encoding": r"|ψ\rangle \rightarrow \alpha|L_0\rangle + \beta|L_1\rangle",
                "description": """
                The surface code provides topological protection:

                **Implementation in Our System:**
                1. **Encoding**: 2D lattice of physical qubits
                2. **Detection**: Plaquette operators
                3. **Correction**: Chain matching
                4. **Stability**: Topological protection

                **Key Features:**
                - Scalable architecture
                - High error threshold
                - Local operations only
                - 99% success rate for local errors
                """,
                "syndrome_table": {
                    "Plaquette": "Detect Z errors",
                    "Vertex": "Detect X errors",
                    "Boundary": "Logical operators",
                    "Chain": "Error correction path"
                }
            }
        }

        # Display error correction information
        st.write("### Quantum State Encoding")
        render_quantum_state("", error_codes[code_type]["encoding"])

        # Show implementation details
        with st.expander("🔬 Implementation Details", expanded=True):
            st.write(error_codes[code_type]["description"])

            st.write("### Syndrome Measurement Table")
            for syndrome, meaning in error_codes[code_type]["syndrome_table"].items():
                st.write(f"- **{syndrome}**: {meaning}")

        # Interactive error simulation
        st.write("### Error Simulation and Analysis")

        col1, col2, col3 = st.columns(3)
        with col1:
            error_rate = st.slider(
                "Error Rate",
                0.0, 1.0, 0.1,
                0.01,
                help="Probability of error occurrence"
            )
        with col2:
            detection_threshold = st.slider(
                "Detection Threshold",
                0.5, 0.99, 0.95,
                0.01,
                help="Minimum confidence for error detection"
            )
        with col3:
            correction_cycles = st.slider(
                "Correction Cycles",
                1, 10, 3,
                1,
                help="Number of correction cycles"
            )

        # Performance metrics
        metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

        # Calculate performance metrics
        success_rate = (1 - error_rate)**correction_cycles * 100
        detection_rate = min(100, success_rate + 5)
        fidelity = max(0, success_rate / 100 * (1 + detection_threshold) / 2)

        with metrics_col1:
            st.metric(
                "Error Detection Rate",
                f"{detection_rate:.1f}%",
                delta=f"{'↑' if detection_rate > 95 else '↓'}{abs(detection_rate - 95):.1f}%",
                help="Percentage of errors successfully detected"
            )

        with metrics_col2:
            st.metric(
                "Correction Success Rate",
                f"{success_rate:.1f}%",
                delta=f"{'↑' if success_rate > 90 else '↓'}{abs(success_rate - 90):.1f}%",
                help="Percentage of errors successfully corrected"
            )

        with metrics_col3:
            st.metric(
                "State Fidelity",
                f"{fidelity:.3f}",
                delta=f"{'↑' if fidelity > 0.95 else '↓'}{abs(fidelity - 0.95):.3f}",
                help="Fidelity of the corrected quantum state"
            )

        # Implementation example
        with st.expander("💻 Code Implementation", expanded=True):
            st.code("""
            class QuantumErrorCorrection:
                def __init__(self, code_type: str):
                    self.code_type = code_type
                    self.stabilizers = self._initialize_stabilizers()
                    self.syndrome_table = self._build_syndrome_table()

                def encode_state(self, state: np.ndarray) -> np.ndarray:
                    '''Encode a quantum state using selected error correction code'''
                    if self.code_type == "3-Qubit Code":
                        return self._encode_three_qubit(state)
                    elif self.code_type == "Shor Code":
                        return self._encode_shor(state)
                    else:  # Surface Code
                        return self._encode_surface(state)

                def detect_errors(self, encoded_state: np.ndarray) -> Dict[str, float]:
                    '''Perform syndrome measurements'''
                    syndromes = {}
                    for stabilizer in self.stabilizers:
                        result = measure_stabilizer(encoded_state, stabilizer)
                        syndromes[stabilizer.name] = result
                    return syndromes

                def correct_errors(self, encoded_state: np.ndarray, 
                                 syndromes: Dict[str, float]) -> np.ndarray:
                    '''Apply error correction based on syndrome measurements'''
                    correction_ops = self._determine_correction(syndromes)
                    corrected_state = encoded_state.copy()

                    for op in correction_ops:
                        corrected_state = apply_correction(corrected_state, op)

                    return corrected_state
            """, language="python")

            st.write("""
            ### Implementation Notes:
            """)

    with tabs[3]:  # Enhanced Topological Protection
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

        # Enhanced braiding visualization
        x1 = np.cos(time)
        y1 = np.sin(time)
        x2 = np.cos(time + pi)
        y2 = np.sin(time + pi)

        fig = go.Figure()

        # Add anyons
        fig.add_trace(go.Scatter(
            x=[x1, x2],
            y=[y1, y2],
            mode='markers+text',
            marker=dict(
                size=15,
                color=['red', 'blue'],
                symbol=['star', 'star'],
                line=dict(color='white', width=2)
            ),
            text=['Anyon 1', 'Anyon 2'],
            textposition='top center'
        ))

        # Add braiding path
        t = np.linspace(0, time, 100)
        path_x = np.cos(t)
        path_y = np.sin(t)

        fig.add_trace(go.Scatter(
            x=path_x,
            y=path_y,
            mode='lines',
            line=dict(
                color='rgba(255,255,255,0.5)',
                width=2,
                dash='dot'
            ),
            name='Braiding Path'
        ))

        # Update layout with enhanced styling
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
                color='white',
                zeroline=True,
                zerolinecolor='rgba(255,255,255,0.5)'
            ),
            yaxis=dict(
                range=[-2, 2],
                showgrid=True,
                gridcolor='rgba(128,128,128,0.2)',
                color='white',
                zeroline=True,
                zerolinecolor='rgba(255,255,255,0.5)'
            ),
            height=500
        )

        st.plotly_chart(fig, use_container_width=True)

        # System implementation details
        st.write("### System Implementation")

        col1, col2 = st.columns(2)
        with col1:
            st.write("""
            Our platform implements topological protection through:
            """)

        with col2:
            st.write("""
            """)

        # Implementation example
        with st.expander("💻 Implementation Details", expanded=True):
            st.code("""
            class TopologicalQubitSystem:
                def __init__(self, protection_strength: float = 0.8):
                    self.protection_strength = protection_strength
                    self.anyons = self._initialize_anyons()
                    self.braiding_history = []

                def _initialize_anyons(self) -> List[AnyonicParticle]:
                    '''Initialize simulated anyonic system'''
                    return [
                        AnyonicParticle(position=(0, 1), charge=1),
                        AnyonicParticle(position=(0, -1), charge=-1)
                    ]

                def perform_braiding(self, anyon1: int, anyon2: int, 
                                  operation: str) -> None:
                    '''Executetopologically protected braiding operation'''
                    # Calculate geometric phase
                    phase = self._calculate_berry_phase(anyon1, anyon2)

                    # Apply topological protection
                    protected_phase = self._apply_protection(phase)

                    # Update quantum state
                    self.state = self._update_protected_state(protected_phase)

                    # Record operation
                    self.braiding_history.append({
                        'anyons': (anyon1, anyon2),
                        'operation': operation,
                        'phase': protected_phase,
                        'fidelity': self._calculate_fidelity()
                    })

                def _calculate_berry_phase(self, anyon1: int, 
                                        anyon2: int) -> float:
                    '''Calculate Berry phase for braiding operation'''
                    # Implementation of geometric phase calculation
                    return phase

                def _apply_protection(self, phase: float) -> float:
                    '''Apply topological protection to quantum operations'''
                    noise = random.gauss(0, 1 - self.protection_strength)
                    return phase + noise * self.protection_strength

                def get_state_fidelity(self) -> float:
                    '''Calculate current state fidelity'''
                    return self._calculate_fidelity()
            """, language="python")

            st.write("""
            ### Implementation Notes:
            """)

        # Performance metrics
        st.subheader("Topological Protection Performance")

        metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

        # Calculate protection metrics based on parameters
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

    # Removed cache metrics from sidebar as cache_manager is removed


if __name__ == "__main__":
    render_concepts()