import streamlit as st
from data.quantum_concepts import QUANTUM_CONCEPTS
from utils.ai_helper import ai_explainer
from utils.math_renderer import render_quantum_state, render_math_equation, render_circuit_equation
from utils.documentation_database import populate_database
from math import cos, sin, pi
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def visualize_cymatic_pattern(frequencies, amplitudes):
    """Create a 3D visualization of cymatic patterns"""
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection='3d')

    x = np.linspace(0, 10, 100)
    y = np.linspace(0, 10, 100)
    X, Y = np.meshgrid(x, y)

    Z = np.zeros_like(X)
    for f, a in zip(frequencies, amplitudes):
        Z += a * np.sin(f * X) * np.sin(f * Y)

    ax.plot_surface(X, Y, Z, cmap='viridis')
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Amplitude')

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

        col1, col2 = st.columns(2)
        with col1:
            alpha = st.slider("State amplitude (α)", -1.0, 1.0, 0.707, 0.001)
            beta = (1 - alpha**2)**0.5

        with col2:
            phase = st.slider("Phase angle (φ)", 0.0, 2*pi, 0.0, 0.01)
            beta = beta * complex(cos(phase), sin(phase))

        # Display quantum state
        render_quantum_state(
            "Current quantum state:",
            f"|ψ⟩ = {alpha:.3f}|0⟩ + {beta:.3f}|1⟩"
        )

        # Gate operations with explanations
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
        Below is a demonstration of our Cymatic Data Network, which uses wave patterns
        to encode and process information, inspired by quantum mechanical principles.
        """)

        # Interactive Cymatic visualization
        st.write("### Cymatic Data Encoding")
        num_waves = st.slider("Number of wave components", 1, 5, 3)

        frequencies = []
        amplitudes = []
        for i in range(num_waves):
            col1, col2 = st.columns(2)
            with col1:
                freq = st.slider(f"Frequency {i+1}", 0.1, 5.0, 1.0, 0.1)
                frequencies.append(freq)
            with col2:
                amp = st.slider(f"Amplitude {i+1}", 0.0, 1.0, 0.5, 0.1)
                amplitudes.append(amp)

        # Create and display the visualization
        fig = visualize_cymatic_pattern(frequencies, amplitudes)
        st.pyplot(fig)
        plt.close(fig)

        st.write("""
        ### Implementation Details
        The Cymatic Data Network demonstrates several quantum-inspired principles:
        1. **Superposition**: Multiple wave patterns combine to create complex states
        2. **Interference**: Wave patterns interact constructively and destructively
        3. **State Measurement**: Pattern analysis extracts encoded information
        4. **Error Correction**: Redundant encoding provides noise resistance
        """)

        # Example code
        st.write("### Example Implementation")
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