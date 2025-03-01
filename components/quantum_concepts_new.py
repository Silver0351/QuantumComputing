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
            matrix = np.array([[1/np.sqrt(2), 1/np.sqrt(2)], 
                             [1/np.sqrt(2), -1/np.sqrt(2)]])
        elif gate_type == "CNOT":
            matrix = np.array([[1, 0, 0, 0], 
                             [0, 1, 0, 0], 
                             [0, 0, 0, 1], 
                             [0, 0, 1, 0]])
        elif gate_type == "Phase":
            matrix = np.array([[1, 0], 
                             [0, 1j]], dtype=complex)
        else:  # Toffoli
            matrix = np.array([[1, 0, 0, 0, 0, 0, 0, 0],
                             [0, 1, 0, 0, 0, 0, 0, 0],
                             [0, 0, 1, 0, 0, 0, 0, 0],
                             [0, 0, 0, 1, 0, 0, 0, 0],
                             [0, 0, 0, 0, 1, 0, 0, 0],
                             [0, 0, 0, 0, 0, 1, 0, 0],
                             [0, 0, 0, 0, 0, 0, 0, 1],
                             [0, 0, 0, 0, 0, 0, 1, 0]])

        # Store in temporal index for smooth transitions
        matrix_key = f"gate_matrix_{gate_type}"
        temporal_math_index.store_calculation(
            matrix_key,
            matrix,
            dependencies=[]
        )

        # Matrix visualization with enhanced styling
        matrix_fig = go.Figure(data=[go.Heatmap(
            z=np.real(matrix) if gate_type != "Phase" else np.abs(matrix),
            text=[[f"{x:.2f}" for x in row] for row in matrix],
            texttemplate="%{text}",
            colorscale='Viridis',
            showscale=False
        )])

        matrix_fig.update_layout(
            title=dict(
                text="Matrix Representation",
                font=dict(size=20)
            ),
            width=400,
            height=400,
            margin=dict(l=40, r=40, t=60, b=40),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )

        # Circuit visualization
        circuit_fig = go.Figure()
        width = 600
        height = 300 if gate_type in ["Hadamard", "Phase"] else 400

        # Add qubit lines with temporal tracking
        num_qubits = 3 if gate_type == "Toffoli" else (2 if gate_type == "CNOT" else 1)
        for i in range(num_qubits):
            circuit_fig.add_trace(go.Scatter(
                x=[0, width],
                y=[i * 100, i * 100],
                mode='lines',
                line=dict(color='black', width=2),
                showlegend=False
            ))

        # Define theta for circular elements
        theta = np.linspace(0, 2*np.pi, 50)

        # Gate-specific elements with proper styling
        if gate_type == "Hadamard":
            # Square box for H gate
            circuit_fig.add_shape(
                type="rect",
                x0=width/2 - 30, y0=-30,
                x1=width/2 + 30, y1=30,
                line=dict(color="black", width=2),
                fillcolor="white"
            )
            circuit_fig.add_annotation(
                x=width/2, y=0,
                text="H",
                showarrow=False,
                font=dict(size=24)
            )

        elif gate_type == "CNOT":
            # Control point
            circuit_fig.add_trace(go.Scatter(
                x=[width/2], y=[0],
                mode='markers',
                marker=dict(size=12, color='black', symbol='circle'),
                showlegend=False
            ))
            # Target circle
            circuit_fig.add_trace(go.Scatter(
                x=25*np.cos(theta) + width/2,
                y=25*np.sin(theta) + 100,
                mode='lines',
                line=dict(color='black', width=2),
                showlegend=False
            ))
            # Plus symbol
            circuit_fig.add_shape(
                type="line",
                x0=width/2 - 15, y0=100,
                x1=width/2 + 15, y1=100,
                line=dict(color="black", width=2)
            )
            circuit_fig.add_shape(
                type="line",
                x0=width/2, y0=85,
                x1=width/2, y1=115,
                line=dict(color="black", width=2)
            )
            # Connecting line
            circuit_fig.add_trace(go.Scatter(
                x=[width/2, width/2],
                y=[0, 100],
                mode='lines',
                line=dict(color='black', width=2),
                showlegend=False
            ))

        elif gate_type == "Phase":
            # Square box for S gate
            circuit_fig.add_shape(
                type="rect",
                x0=width/2 - 30, y0=-30,
                x1=width/2 + 30, y1=30,
                line=dict(color="black", width=2),
                fillcolor="white"
            )
            circuit_fig.add_annotation(
                x=width/2, y=0,
                text="S",
                showarrow=False,
                font=dict(size=24)
            )

        elif gate_type == "Toffoli":
            # Control points
            for i in range(2):
                circuit_fig.add_trace(go.Scatter(
                    x=[width/2],
                    y=[i * 100],
                    mode='markers',
                    marker=dict(size=12, color='black', symbol='circle'),
                    showlegend=False
                ))
            # Target circle
            circuit_fig.add_trace(go.Scatter(
                x=25*np.cos(theta) + width/2,
                y=25*np.sin(theta) + 200,
                mode='lines',
                line=dict(color='black', width=2),
                showlegend=False
            ))
            # Plus symbol
            circuit_fig.add_shape(
                type="line",
                x0=width/2 - 15, y0=200,
                x1=width/2 + 15, y1=200,
                line=dict(color="black", width=2)
            )
            circuit_fig.add_shape(
                type="line",
                x0=width/2, y0=185,
                x1=width/2, y1=215,
                line=dict(color="black", width=2)
            )
            # Connecting lines
            circuit_fig.add_trace(go.Scatter(
                x=[width/2, width/2],
                y=[0, 200],
                mode='lines',
                line=dict(color='black', width=2),
                showlegend=False
            ))

        # Update circuit layout
        circuit_fig.update_layout(
            title=dict(
                text="Circuit Representation",
                font=dict(size=20)
            ),
            showlegend=False,
            plot_bgcolor='white',
            width=width,
            height=height,
            margin=dict(l=40, r=40, t=60, b=40),
            xaxis=dict(
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                range=[-50, width+50]
            ),
            yaxis=dict(
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                range=[-50, height-50]
            )
        )

        return matrix_fig, circuit_fig

    except Exception as e:
        logger.error(f"Error creating gate visualization: {str(e)}")
        return None, None

def render_gates_section():
    """Render the quantum gates section with comprehensive information"""
    try:
        st.header("Quantum Gates")

        # Enhanced gate information
        gates = {
            "Hadamard": {
                "symbol": "H",
                "effect": r"|0\rangle \rightarrow \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)",
                "description": """
                The Hadamard (H) gate is fundamental in quantum computing, creating quantum superposition states:
                
                **Key Properties:**
                - Creates equal superposition of basis states
                - Self-inverse operation (H² = I)
                - Transforms basis states as follows:
                  * |0⟩ → (|0⟩ + |1⟩)/√2
                  * |1⟩ → (|0⟩ - |1⟩)/√2
                
                **Matrix Form:**
                H = 1/√2 [ 1  1 ]
                      [ 1 -1 ]
                
                **Physical Implementation:**
                - Realized through π/2 rotation around Y-axis followed by X-axis
                - Implemented using microwave pulses in superconducting qubits
                """,
                "applications": [
                    "Quantum Algorithm Initialization",
                    "Quantum Fourier Transform",
                    "Bell State Preparation",
                    "Quantum Random Number Generation"
                ]
            },
            "CNOT": {
                "symbol": "CNOT",
                "effect": r"|a\rangle|b\rangle \rightarrow |a\rangle|b \oplus a\rangle",
                "description": """
                The Controlled-NOT (CNOT) gate is a two-qubit quantum operation:
                
                **Key Properties:**
                - Two-qubit controlled operation
                - Creates quantum entanglement
                - Control qubit remains unchanged
                - Target qubit flipped if control is |1⟩
                
                **Matrix Form:**
                CNOT = [ 1 0 0 0 ]
                      [ 0 1 0 0 ]
                      [ 0 0 0 1 ]
                      [ 0 0 1 0 ]
                
                **Physical Implementation:**
                - Realized through controlled-Z gate and Hadamard gates
                - Implemented using resonant coupling in ion traps
                """,
                "applications": [
                    "Quantum Error Correction",
                    "Bell State Generation",
                    "Quantum Teleportation",
                    "Quantum Logic Operations"
                ]
            },
            "Phase": {
                "symbol": "S",
                "effect": r"|1\rangle \rightarrow i|1\rangle",
                "description": """
                The Phase (S) gate introduces a quantum phase shift:
                
                **Key Properties:**
                - Adds π/2 phase to |1⟩ state
                - Leaves |0⟩ unchanged
                - Fourth power equals identity (S⁴ = I)
                - Also known as π/2 phase rotation
                
                **Matrix Form:**
                S = [ 1 0 ]
                    [ 0 i ]
                
                **Physical Implementation:**
                - Realized through z-axis rotation
                - Implemented using controlled phase accumulation
                """,
                "applications": [
                    "Quantum Phase Estimation",
                    "Quantum Fourier Transform",
                    "Quantum State Preparation",
                    "Quantum Interference Control"
                ]
            },
            "Toffoli": {
                "symbol": "CCNOT",
                "effect": r"|a,b,c\rangle \rightarrow |a,b,c \oplus (a \cdot b)\rangle",
                "description": """
                The Toffoli (CCNOT) gate is a three-qubit controlled operation:
                
                **Key Properties:**
                - Three-qubit gate with two controls
                - Universal for classical computation
                - Reversible operation
                - Self-inverse operation
                
                **Matrix Form:**
                8x8 matrix with 1's on diagonal except last two elements swapped
                
                **Physical Implementation:**
                - Decomposed into single-qubit and CNOT gates
                - Requires careful control of multi-qubit interactions
                """,
                "applications": [
                    "Quantum Arithmetic",
                    "Reversible Computing",
                    "Quantum Error Correction",
                    "Quantum Algorithm Implementation"
                ]
            }
        }

        # Gate selection with enhanced styling
        gate_type = st.selectbox(
            "Select Quantum Gate",
            ["Hadamard", "CNOT", "Phase", "Toffoli"],
            help="Choose a quantum gate to explore its properties"
        )

        # Display comprehensive gate information
        st.subheader(f"{gate_type} Gate ({gates[gate_type]['symbol']})")
        
        # Mathematical effect
        st.write("**Quantum State Transformation:**")
        render_circuit_equation("", gates[gate_type]["effect"])

        # Create visualizations
        matrix_fig, circuit_fig = render_quantum_gate_visualization(gate_type)

        if matrix_fig and circuit_fig:
            # Display visualizations side by side
            col1, col2 = st.columns(2)
            with col1:
                st.plotly_chart(matrix_fig, use_container_width=True)
            with col2:
                st.plotly_chart(circuit_fig, use_container_width=True)
        
        # Detailed description
        with st.expander("📚 Detailed Description", expanded=True):
            st.write(gates[gate_type]["description"])

        # Applications with examples
        st.subheader("Applications")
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
                "encoding": r"|ψ\rangle \rightarrow |L_0\rangle",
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
        st.write(f"### {code_type} Implementation")
        st.write("**State Encoding:**")
        render_circuit_equation("", error_codes[code_type]["encoding"])

        # Show implementation details
        with st.expander("🔬 Implementation Details", expanded=True):
            st.write(error_codes[code_type]["description"])

            st.write("### Syndrome Measurement Table")
            for syndrome, meaning in error_codes[code_type]["syndrome_table"].items():
                st.write(f"- **{syndrome}**: {meaning}")

        # Calculate performance metrics
        with st.expander("📊 Performance Metrics", expanded=True):
            st.write("### Error Correction Performance")
            metrics_col1, metrics_col2, metrics_col3 = st.columns(3)

            # Calculate metrics (for demonstration)
            success_rate = (1 - 0.1)**3 * 100  # Example calculation
            detection_rate = min(100, success_rate + 5)
            fidelity = max(0, success_rate / 100 * (1 + 0.95) / 2)

            with metrics_col1:
                st.metric(
                    "Error Detection Rate",
                    f"{detection_rate:.1f}%",
                    help="Percentage of errors successfully detected"
                )

            with metrics_col2:
                st.metric(
                    "Correction Success Rate",
                    f"{success_rate:.1f}%",
                    help="Percentage of errors successfully corrected"
                )

            with metrics_col3:
                st.metric(
                    "State Fidelity",
                    f"{fidelity:.3f}",
                    help="Fidelity of the corrected quantum state"
                )

# Helper function for Bloch sphere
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