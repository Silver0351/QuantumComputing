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
            symbol = "H"
            color_scale = "Viridis"
        elif gate_type == "CNOT":
            matrix = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
            symbol = "X"
            color_scale = "RdBu"
        elif gate_type == "Phase":
            matrix = np.array([[1, 0], [0, 1j]], dtype=complex)
            symbol = "S"
            color_scale = "Plasma"
        else:  # Toffoli
            matrix = np.eye(8)
            symbol = "T"
            color_scale = "Magma"

        logger.debug(f"Matrix created with shape: {matrix.shape}")

        # Store in temporal index with coordinates
        coordinates = temporal_math_index.create_coordinate_index(
            timestamp=0.5,  # Center of timeline
            calculation_data=matrix
        )

        # Store visualization data with high priority
        temporal_math_index.store_calculation(
            f"gate_matrix_{gate_type}",
            matrix,
            priority=0.9
        )

        # Matrix visualization with enhanced styling
        matrix_fig = go.Figure(data=[go.Heatmap(
            z=np.real(matrix) if gate_type != "Phase" else np.abs(matrix),
            text=[[f"{x:.2f}" for x in row] for row in matrix],
            texttemplate="%{text}",
            colorscale=color_scale,
            showscale=True,
            colorbar=dict(
                title="Value",
                titleside="right",
                titlefont=dict(size=14)
            )
        )])

        matrix_fig.update_layout(
            title=dict(
                text=f"{gate_type} Gate Matrix",
                font=dict(size=16),
                x=0.5,
                y=0.95
            ),
            width=400,
            height=400,
            margin=dict(l=50, r=50, t=80, b=50),
            paper_bgcolor='white',
            plot_bgcolor='white',
            xaxis=dict(
                title="Column Index",
                showgrid=True,
                gridwidth=1,
                gridcolor='lightgray',
                zeroline=False
            ),
            yaxis=dict(
                title="Row Index",
                showgrid=True,
                gridwidth=1,
                gridcolor='lightgray',
                zeroline=False
            )
        )

        logger.debug("Matrix figure created successfully")

        # Circuit visualization with temporal data
        circuit_fig = go.Figure()

        # Set dimensions and styles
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

            # Add qubit labels
            circuit_fig.add_annotation(
                text=f"|q{i}⟩",
                x=-20,
                y=i * 100,
                showarrow=False,
                font=dict(size=14)
            )

        # Add gate-specific elements with superposition tracking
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
                font=dict(size=16, color="black")
            )

        elif gate_type == "CNOT":
            # Control point
            circuit_fig.add_trace(go.Scatter(
                x=[width/2], y=[0],
                mode='markers',
                marker=dict(size=12, color='black', symbol='circle'),
                showlegend=False
            ))
            # Target circle with temporal data
            theta = np.linspace(0, 2*np.pi, 50)
            circuit_fig.add_trace(go.Scatter(
                x=25*np.cos(theta) + width/2,
                y=25*np.sin(theta) + 100,
                mode='lines',
                line=dict(color='black', width=2),
                fill='none',
                showlegend=False
            ))
            # Add X in target
            circuit_fig.add_annotation(
                x=width/2, y=100,
                text="⊕",
                showarrow=False,
                font=dict(size=20)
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
                font=dict(size=16, color="black")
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
            theta = np.linspace(0, 2*np.pi, 50)
            circuit_fig.add_trace(go.Scatter(
                x=25*np.cos(theta) + width/2,
                y=25*np.sin(theta) + 200,
                mode='lines',
                line=dict(color='black', width=2),
                fill='none',
                showlegend=False
            ))
            # Add X in target
            circuit_fig.add_annotation(
                x=width/2, y=200,
                text="⊕",
                showarrow=False,
                font=dict(size=20)
            )
            # Connecting line
            circuit_fig.add_trace(go.Scatter(
                x=[width/2, width/2],
                y=[0, 200],
                mode='lines',
                line=dict(color='black', width=2),
                showlegend=False
            ))

        # Store circuit visualization data in temporal index
        temporal_math_index.store_calculation(
            f"gate_circuit_{gate_type}",
            {
                'width': width,
                'height': height,
                'num_qubits': num_qubits,
                'theta': theta if 'theta' in locals() else None
            },
            priority=0.9
        )

        # Update circuit layout
        circuit_fig.update_layout(
            title=dict(
                text=f"{gate_type} Gate Circuit",
                font=dict(size=16),
                x=0.5,
                y=0.95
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
                range=[-50, width+50]
            ),
            yaxis=dict(
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                range=[-50, height+50]
            )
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

        # Introductory text
        st.write("""
        Quantum gates are the fundamental building blocks of quantum circuits. They perform 
        operations on qubits, similar to how classical logic gates operate on classical bits, 
        but with the additional capabilities of quantum mechanics.
        """)

        # Gate selection
        gate_type = st.selectbox(
            "Select Quantum Gate",
            ["Hadamard", "CNOT", "Phase", "Toffoli"],
            help="Choose a quantum gate to explore its properties"
        )

        # Gate information with enhanced descriptions
        gates = {
            "Hadamard": {
                "effect": r"|0\rangle \rightarrow \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)",
                "description": """
                The Hadamard (H) gate creates quantum superposition by transforming basis states 
                into equal superpositions:

                **Mathematical Properties:**
                - Transforms |0⟩ into (|0⟩ + |1⟩)/√2
                - Transforms |1⟩ into (|0⟩ - |1⟩)/√2
                - Self-inverse: H² = I

                **Key Applications:**
                - Creating superposition states
                - Quantum Fourier transforms
                - Initializing quantum algorithms
                """,
                "applications": [
                    "Quantum Algorithm Initialization",
                    "Quantum Fourier Transform",
                    "Bell State Preparation"
                ]
            },
            "CNOT": {
                "effect": r"|a\rangle|b\rangle \rightarrow |a\rangle|b \oplus a\rangle",
                "description": """
                The Controlled-NOT (CNOT) gate is a two-qubit gate that performs a controlled bit flip:

                **Mathematical Properties:**
                - Control qubit unchanged
                - Target qubit flipped if control is |1⟩
                - Creates entanglement
                - Self-inverse operation

                **Key Applications:**
                - Generating entangled states
                - Quantum error correction
                - Quantum teleportation protocols
                """,
                "applications": [
                    "Quantum Error Correction",
                    "Entanglement Generation",
                    "Quantum Teleportation"
                ]
            },
            "Phase": {
                "effect": r"|1\rangle \rightarrow i|1\rangle",
                "description": """
                The Phase (S) gate introduces a quantum phase shift without changing probabilities:

                **Mathematical Properties:**
                - Adds π/2 phase to |1⟩ state
                - Leaves |0⟩ unchanged
                - S⁴ = I (identity)

                **Key Applications:**
                - Phase estimation
                - Quantum Fourier transform
                - Topological quantum computing
                """,
                "applications": [
                    "Quantum Phase Estimation",
                    "Quantum State Preparation",
                    "Quantum Interference"
                ]
            },
            "Toffoli": {
                "effect": r"|a,b,c\rangle \rightarrow |a,b,c \oplus (a \cdot b)\rangle",
                "description": """
                The Toffoli (CCNOT) gate is a three-qubit controlled operation:

                **Mathematical Properties:**
                - Two control qubits
                - One target qubit
                - Reversible classical computation
                - Universal for quantum computation

                **Key Applications:**
                - Reversible classical computation
                - Quantum arithmetic
                - Quantum error correction
                """,
                "applications": [
                    "Universal Quantum Computation",
                    "Quantum Arithmetic",
                    "Reversible Classical Operations"
                ]
            }
        }

        # Create two columns for layout
        col1, col2 = st.columns([1, 1])

        with col1:
            # Effect and Description
            st.write("### Effect on Quantum States")
            render_circuit_equation("", gates[gate_type]["effect"])

            st.write("### Gate Description")
            st.write(gates[gate_type]["description"])

        with col2:
            # Create visualizations
            logger.debug("Creating gate visualizations")
            matrix_fig, circuit_fig = render_quantum_gate_visualization(gate_type)

            if matrix_fig is not None and circuit_fig is not None:
                st.plotly_chart(matrix_fig, use_container_width=True)
                st.plotly_chart(circuit_fig, use_container_width=True)
            else:
                st.error("Failed to create gate visualizations")

        # Applications section in its own row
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