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

        # Gate matrices with proper mathematical notation
        matrices = {
            "Hadamard": {
                "matrix": np.array([[1, 1], [1, -1]]) / np.sqrt(2),
                "latex": r"H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}",
                "color_scale": "RdBu"
            },
            "CNOT": {
                "matrix": np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]),
                "latex": r"CNOT = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}",
                "color_scale": "Viridis"
            },
            "Phase": {
                "matrix": np.array([[1, 0], [0, 1j]], dtype=complex),
                "latex": r"S = \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}",
                "color_scale": "Plasma"
            },
            "Toffoli": {
                "matrix": np.eye(8),
                "latex": r"CCNOT = |0\rangle\langle0|\otimes I \otimes I + |1\rangle\langle1|\otimes CNOT",
                "color_scale": "Magma"
            }
        }

        matrix = matrices[gate_type]["matrix"]
        color_scale = matrices[gate_type]["color_scale"]

        # Store matrix data in temporal index
        coordinates = temporal_math_index.create_coordinate_index(
            timestamp=0.5,
            calculation_data=matrix
        )

        temporal_math_index.store_calculation(
            f"gate_matrix_{gate_type}",
            matrix,
            dependencies=[f"gate_visual_{gate_type}"]
        )

        # Matrix visualization
        matrix_fig = go.Figure(data=[go.Heatmap(
            z=np.real(matrix) if gate_type != "Phase" else np.abs(matrix),
            text=[[f"{x:.2f}" for x in row] for row in matrix],
            texttemplate="%{text}",
            colorscale=color_scale,
            showscale=True,
            colorbar=dict(
                title="Value",
                titleside="right",
                tickfont=dict(size=12)
            )
        )])

        matrix_fig.update_layout(
            title=dict(
                text="Matrix Representation",
                x=0.5,
                y=0.95,
                font=dict(size=16)
            ),
            width=400,
            height=400,
            paper_bgcolor='white',
            plot_bgcolor='white',
            xaxis=dict(
                title="Column Index",
                gridcolor='lightgray',
                showgrid=True,
                zeroline=False
            ),
            yaxis=dict(
                title="Row Index",
                gridcolor='lightgray',
                showgrid=True,
                zeroline=False
            ),
            margin=dict(l=50, r=50, t=80, b=50)
        )

        # Circuit visualization
        circuit_fig = go.Figure()

        # Base dimensions
        width = 600
        height = 300 if gate_type in ["Hadamard", "Phase"] else 400
        grid_color = 'rgba(128, 128, 128, 0.2)'

        # Add background grid
        for x in np.linspace(0, width, 20):
            circuit_fig.add_shape(
                type="line",
                x0=x, x1=x,
                y0=0, y1=height,
                line=dict(color=grid_color, width=1)
            )

        # Add qubit lines
        num_qubits = 3 if gate_type == "Toffoli" else (2 if gate_type == "CNOT" else 1)
        for i in range(num_qubits):
            circuit_fig.add_trace(go.Scatter(
                x=[0, width],
                y=[i * 100, i * 100],
                mode='lines',
                line=dict(color='black', width=2),
                showlegend=False
            ))

            # Add qubit labels
            circuit_fig.add_annotation(
                text=f"|q{i}⟩",
                x=-20,
                y=i * 100,
                showarrow=False,
                font=dict(size=14)
            )

        # Define theta for circular elements
        theta = np.linspace(0, 2*np.pi, 50)

        # Add gate-specific elements
        if gate_type == "Hadamard":
            circuit_fig.add_shape(
                type="rect",
                x0=width/2 - 25, y0=-25,
                x1=width/2 + 25, y1=25,
                line=dict(color="black", width=2),
                fillcolor="white"
            )
            circuit_fig.add_annotation(
                x=width/2, y=0,
                text="H",
                showarrow=False,
                font=dict(size=16)
            )

        elif gate_type == "CNOT":
            # Control point
            circuit_fig.add_trace(go.Scatter(
                x=[width/2], y=[0],
                mode='markers',
                marker=dict(size=12, symbol='circle-dot', color='black'),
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
            # Add cross
            circuit_fig.add_shape(
                type="line",
                x0=width/2-25, x1=width/2+25,
                y0=100, y1=100,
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
            circuit_fig.add_shape(
                type="rect",
                x0=width/2 - 25, y0=-25,
                x1=width/2 + 25, y1=25,
                line=dict(color="black", width=2),
                fillcolor="white"
            )
            circuit_fig.add_annotation(
                x=width/2, y=0,
                text="S",
                showarrow=False,
                font=dict(size=16)
            )

        elif gate_type == "Toffoli":
            # Control points
            for i in range(2):
                circuit_fig.add_trace(go.Scatter(
                    x=[width/2],
                    y=[i * 100],
                    mode='markers',
                    marker=dict(size=12, symbol='circle-dot', color='black'),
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
            # Add cross
            circuit_fig.add_shape(
                type="line",
                x0=width/2-25, x1=width/2+25,
                y0=200, y1=200,
                line=dict(color="black", width=2)
            )
            # Connecting line
            circuit_fig.add_trace(go.Scatter(
                x=[width/2, width/2],
                y=[0, 200],
                mode='lines',
                line=dict(color='black', width=2),
                showlegend=False
            ))

        # Store circuit data in temporal index
        temporal_math_index.store_calculation(
            f"gate_circuit_{gate_type}",
            {
                'width': width,
                'height': height,
                'num_qubits': num_qubits,
                'coordinates': coordinates
            }
        )

        # Update circuit layout
        circuit_fig.update_layout(
            title=dict(
                text="Circuit Diagram",
                x=0.5,
                y=0.95,
                font=dict(size=16)
            ),
            showlegend=False,
            plot_bgcolor='white',
            width=width,
            height=height,
            margin=dict(l=50, r=50, t=80, b=50),
            xaxis=dict(
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                range=[0, width]
            ),
            yaxis=dict(
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                range=[-50, num_qubits * 100 + 50]
            )
        )

        return matrix_fig, circuit_fig, matrices[gate_type]["latex"]

    except Exception as e:
        logger.error(f"Error creating visualizations: {str(e)}")
        return None, None, None

def render_gates_section():
    """Render the quantum gates section with enhanced mathematical notation"""
    try:
        st.header("Quantum Gates")

        # Introductory text
        st.write("""
        ### Quantum Gate Theory
        Quantum gates are the fundamental building blocks of quantum circuits, implementing unitary 
        transformations on quantum states. Each gate represents a specific mathematical operation 
        that evolves the quantum state while preserving its quantum properties.
        """)

        # Gate selection with enhanced information
        gate_type = st.selectbox(
            "Select Quantum Gate",
            ["Hadamard", "CNOT", "Phase", "Toffoli"],
            help="Choose a quantum gate to explore its properties"
        )

        # Enhanced gate information with mathematical properties
        gates = {
            "Hadamard": {
                "effect": r"|0\rangle \rightarrow \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle), |1\rangle \rightarrow \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)",
                "properties": """
                **Mathematical Properties:**
                - Unitary: H†H = I
                - Hermitian: H† = H
                - Self-inverse: H² = I
                
                **Key Features:**
                - Creates equal superposition states
                - Essential for quantum parallelism
                - Implements basis transformation between X and Z bases
                
                **Implementation Details:**
                - Realized through π/2 rotations around specific axes
                - Phase-sensitive operation requiring precise timing
                - Typical fidelity: >99% in modern systems
                """,
                "applications": [
                    "Quantum Algorithm Initialization",
                    "Quantum Fourier Transform",
                    "Bell State Preparation"
                ]
            },
            "CNOT": {
                "effect": r"|a\rangle|b\rangle \rightarrow |a\rangle|b \oplus a\rangle",
                "properties": """
                **Mathematical Properties:**
                - Unitary: CNOT†CNOT = I
                - Self-inverse: CNOT² = I
                - Non-separable operation
                
                **Key Features:**
                - Creates quantum entanglement
                - Implements controlled bit-flip
                - Basic building block for quantum error correction
                
                **Implementation Details:**
                - Requires two-qubit coherent control
                - Implemented through controlled-phase + single-qubit rotations
                - Typical fidelity: >97% in modern systems
                """,
                "applications": [
                    "Quantum Error Correction",
                    "Entanglement Generation",
                    "Quantum Teleportation"
                ]
            },
            "Phase": {
                "effect": r"|1\rangle \rightarrow i|1\rangle",
                "properties": """
                **Mathematical Properties:**
                - Unitary: S†S = I
                - Fourth root of Z: S⁴ = I
                - Preserves computational basis states
                
                **Key Features:**
                - Implements π/2 phase rotation
                - Essential for T-gate construction
                - Key component in fault-tolerant computing
                
                **Implementation Details:**
                - Realized through controlled evolution time
                - Phase-sensitive requiring precise timing
                - Typical fidelity: >99.5% in modern systems
                """,
                "applications": [
                    "Quantum Phase Estimation", 
                    "Topological Quantum Computing",
                    "Quantum State Preparation"
                ]
            },
            "Toffoli": {
                "effect": r"|a,b,c\rangle \rightarrow |a,b,c \oplus (a \cdot b)\rangle",
                "properties": """
                **Mathematical Properties:**
                - Unitary: CCNOT†CCNOT = I
                - Self-inverse: CCNOT² = I
                - Universal for classical computation
                
                **Key Features:**
                - Implements reversible AND operation
                - Universal for classical computation
                - Key component in quantum arithmetic
                
                **Implementation Details:**
                - Decomposed into ~6 CNOT gates
                - Requires three-qubit coherent control
                - Typical fidelity: >95% in modern systems
                """,
                "applications": [
                    "Quantum Arithmetic",
                    "Reversible Computing",
                    "Quantum Error Correction"
                ]
            }
        }

        # Create two columns for layout
        col1, col2 = st.columns([1, 1])

        with col1:
            # Mathematical representation
            st.write("### Mathematical Representation")
            matrix_fig, circuit_fig, latex = render_quantum_gate_visualization(gate_type)
            if latex:
                render_math_equation(latex)
            
            st.write("### Effect on Quantum States")
            render_circuit_equation("", gates[gate_type]["effect"])

            # Properties and implementation details
            st.write("### Properties and Implementation")
            st.write(gates[gate_type]["properties"])

        with col2:
            # Create visualizations with temporal indexing
            logger.debug("Creating gate visualizations")
            if matrix_fig is not None and circuit_fig is not None:
                st.plotly_chart(matrix_fig, use_container_width=True)
                st.plotly_chart(circuit_fig, use_container_width=True)
            else:
                st.error("Failed to create gate visualizations")

        # Applications section with interactive elements
        st.write("### Applications")
        app_cols = st.columns(len(gates[gate_type]["applications"]))
        for i, app in enumerate(gates[gate_type]["applications"]):
            with app_cols[i]:
                with st.expander(f"🔍 {app}", expanded=False):
                    explanation = ai_explainer.explain_concept(f"{gate_type} gate in {app}")
                    st.write(explanation if explanation else "")

        logger.debug("Gates section rendered successfully")

    except Exception as e:
        logger.error(f"Error rendering gates section: {str(e)}")
        st.error("An error occurred while rendering the quantum gates section")