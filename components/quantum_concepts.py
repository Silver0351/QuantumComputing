import streamlit as st
import plotly.graph_objects as go
import numpy as np
from data.quantum_concepts import QUANTUM_CONCEPTS
from utils.ai_helper import ai_explainer
from utils.math_renderer import render_quantum_state, render_math_equation, render_circuit_equation
from utils.documentation_database import populate_database
from math import cos, sin, pi

def create_bloch_sphere(theta, phi):
    """Create an interactive Bloch sphere visualization using plotly"""
    # Calculate the point on the Bloch sphere
    x = sin(theta) * cos(phi)
    y = sin(theta) * sin(phi)
    z = cos(theta)

    # Create the sphere
    u = np.linspace(0, 2*pi, 100)
    v = np.linspace(0, pi, 100)
    x_sphere = np.outer(np.cos(u), np.sin(v))
    y_sphere = np.outer(np.sin(u), np.sin(v))
    z_sphere = np.outer(np.ones(100), np.cos(v))

    # Create the figure
    fig = go.Figure()

    # Add the sphere surface
    fig.add_trace(go.Surface(
        x=x_sphere, y=y_sphere, z=z_sphere,
        opacity=0.3,
        showscale=False
    ))

    # Add the state vector
    fig.add_trace(go.Scatter3d(
        x=[0, x], y=[0, y], z=[0, z],
        mode='lines+markers',
        line=dict(color='red', width=5),
        marker=dict(size=[0, 8])
    ))

    # Update layout
    fig.update_layout(
        width=600,
        height=600,
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z"
        )
    )

    return fig

def get_concept_categories():
    """Get all concepts organized by categories from the documentation database"""
    db = populate_database()
    all_docs = db.get_all_documents()

    categorized_concepts = {
        'quantum_states': [],
        'quantum_gates': [],
        'topology': [],
        'error_correction': [],
        'system_integration': []
    }

    for doc in all_docs:
        for category, concepts in doc.concepts.items():
            if category in categorized_concepts:
                categorized_concepts[category].extend(concepts)

    # Remove duplicates and sort
    for category in categorized_concepts:
        categorized_concepts[category] = sorted(list(set(categorized_concepts[category])))

    return categorized_concepts

def render_concepts():
    st.header("Quantum Computing Concepts")

    concept_categories = get_concept_categories()

    concept_tabs = st.tabs([
        "Quantum States & Operations",
        "Topological Protection",
        "Error Correction",
        "System Integration",
        "Practical Examples"
    ])

    with concept_tabs[0]:
        st.subheader("Quantum States and Operations")

        st.write("""
        Quantum states and operations form the foundation of our topological architecture.
        These concepts enable robust quantum information processing through geometric protection.
        Below is an interactive demonstration of quantum state manipulation and visualization.
        """)

        # Interactive Bloch sphere
        st.write("### Bloch Sphere Visualization")
        col1, col2 = st.columns(2)
        with col1:
            theta = st.slider("Polar angle (θ)", 0.0, pi, pi/2, 0.01)
        with col2:
            phi = st.slider("Azimuthal angle (φ)", 0.0, 2*pi, 0.0, 0.01)

        # Calculate quantum state parameters
        alpha = cos(theta/2)
        beta = sin(theta/2) * complex(cos(phi), sin(phi))

        # Display the Bloch sphere
        fig = create_bloch_sphere(theta, phi)
        st.plotly_chart(fig)

        # Display quantum state
        render_quantum_state(
            "Current quantum state:",
            f"|ψ⟩ = {alpha:.3f}|0⟩ + {beta:.3f}|1⟩"
        )

        # Gate operations
        st.subheader("Quantum Gate Operations")
        gate_choice = st.selectbox(
            "Select a quantum gate",
            ["Hadamard", "CNOT", "Phase", "Toffoli"]
        )

        gates = {
            "Hadamard": {
                "matrix": r"H = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}",
                "effect": r"|0⟩ \rightarrow \frac{1}{\sqrt{2}}(|0⟩ + |1⟩)",
                "system_role": "Creates superposition states for quantum parallelism",
                "implementation": "Used in our system for initializing quantum data encoding"
            },
            "CNOT": {
                "matrix": r"CNOT = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}",
                "effect": r"|1⟩|x⟩ \rightarrow |1⟩|x \oplus 1⟩",
                "system_role": "Implements controlled operations for error correction",
                "implementation": "Critical for implementing error detection circuits"
            },
            "Phase": {
                "matrix": r"S = \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}",
                "effect": r"|1⟩ \rightarrow i|1⟩",
                "system_role": "Provides phase control for topological operations",
                "implementation": "Used in topological braiding operations"
            },
            "Toffoli": {
                "matrix": r"T = |0⟩⟨0|\otimes I \otimes I + |1⟩⟨1|\otimes CNOT",
                "effect": r"|a,b,c⟩ \rightarrow |a,b,c \oplus (a \cdot b)⟩",
                "system_role": "Implements universal quantum computation primitives",
                "implementation": "Forms the basis for complex quantum algorithms"
            }
        }

        st.write(f"### {gate_choice} Gate")
        st.write(f"**System Role:** {gates[gate_choice]['system_role']}")
        st.write(f"**Implementation:** {gates[gate_choice]['implementation']}")
        st.write("Matrix representation:")
        render_math_equation(gates[gate_choice]["matrix"])
        st.write("Effect on quantum states:")
        render_circuit_equation("", gates[gate_choice]["effect"])

    with concept_tabs[1]:
        st.subheader("Topological Protection")
        st.write("""
        Topological protection provides stability to quantum states through geometric properties.
        Our system leverages these properties for robust quantum information processing.
        """)

        # Topological concepts visualization
        st.write("### Key Topological Concepts")
        for concept in concept_categories['topology']:
            with st.expander(f"🔄 {concept.title()}"):
                explanation = ai_explainer.explain_concept(
                    f"{concept} in topological quantum computing"
                )
                st.write(explanation)

        # Example: Berry Phase visualization
        st.write("### Berry Phase Visualization")
        render_math_equation(r"\gamma = i \oint \langle \psi(R)|\nabla_R|\psi(R)\rangle \cdot dR")

    with concept_tabs[2]:
        st.subheader("Error Correction")
        st.write("""
        Quantum error correction is essential for maintaining quantum information integrity.
        Our architecture implements various error correction protocols.
        """)

        # Error correction visualization
        st.write("### Error Correction Codes")
        code_type = st.selectbox(
            "Select error correction type",
            ["Bit-flip", "Phase-flip", "Surface code"]
        )

        if code_type == "Bit-flip":
            render_quantum_state(
                "Bit-flip code encoding:",
                r"|ψ⟩ → α|000⟩ + β|111⟩"
            )
        elif code_type == "Phase-flip":
            render_quantum_state(
                "Phase-flip code encoding:",
                r"|ψ⟩ → α(|+⟩|+⟩|+⟩) + β(|-⟩|-⟩|-⟩)"
            )
        else:
            st.write("Surface code visualization coming soon...")

    with concept_tabs[3]:
        st.subheader("System Integration")
        st.write("""
        System integration combines classical and quantum components for practical implementation.
        """)

        # Integration concepts
        for concept in concept_categories['system_integration']:
            with st.expander(f"🔌 {concept.title()}"):
                explanation = ai_explainer.explain_concept(
                    f"{concept} in quantum computing systems"
                )
                st.write(explanation)

    with concept_tabs[4]:
        st.subheader("Practical Examples")
        st.write("""
        Our system implements quantum-inspired algorithms using classical systems.
        Below is an example from our Cymatic Data Network implementation, which
        demonstrates quantum-inspired data encoding techniques.
        """)

        st.code("""
        def encode_data(self, data):
            '''
            Encode numerical data into wave patterns
            '''
            frequencies = np.linspace(20, 20000, len(data))
            amplitudes = data / np.max(np.abs(data))
            phases = np.random.uniform(0, 2 * np.pi, len(data))

            # Generate wave patterns
            sine_waves = [
                amplitudes[i] * np.sin(2 * np.pi * frequencies[i] * time + phases[i])
                for i in range(len(data))
            ]
            return sine_waves
        """, language="python")

        st.write("""
        ### Implementation Details
        The Cymatic Data Network demonstrates several quantum-inspired principles:
        1. **Superposition**: Multiple wave patterns combine to create complex states
        2. **Interference**: Wave patterns interact constructively and destructively
        3. **State Measurement**: Pattern analysis extracts encoded information
        4. **Error Correction**: Redundant encoding provides noise resistance
        """)