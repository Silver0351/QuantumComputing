import streamlit as st
from data.quantum_concepts import QUANTUM_CONCEPTS
from utils.ai_helper import ai_explainer
from utils.math_renderer import render_quantum_state, render_math_equation, render_circuit_equation
from math import cos, sin


def render_concepts():
    st.header("Quantum Computing Concepts")

    concept_tabs = st.tabs([
        "Quantum States",
        "Quantum Gates",
        "Topological Protection",
        "Error Correction"
    ])

    with concept_tabs[0]:
        st.subheader("Quantum States")
        basic_explanation = """
        Quantum states are the fundamental building blocks of quantum computation.
        They can exist in superposition of multiple classical states simultaneously.
        """
        st.write(basic_explanation)

        # Interactive state visualization
        st.subheader("Interactive State Visualization")
        col1, col2 = st.columns(2)
        with col1:
            alpha = st.slider("α value", -1.0, 1.0, 0.707, 0.001)
            beta = (1 - alpha**2)**0.5  # Ensure normalization

        with col2:
            phase = st.slider("Phase (φ)", 0.0, 2*3.14159, 0.0, 0.01)
            beta = beta * complex(cos(phase), sin(phase))

        # Display state with current parameters
        render_quantum_state(
            "Current quantum state:",
            f"|ψ⟩ = {alpha:.3f}|0⟩ + {beta:.3f}|1⟩"
        )

        with st.expander("🤖 AI-Powered Detailed Explanation"):
            ai_explanation = ai_explainer.explain_concept("quantum states and superposition")
            st.write(ai_explanation)

    with concept_tabs[1]:
        st.subheader("Quantum Gates")
        gate_explanation = """
        Quantum gates are the basic operations that can be performed on quantum bits.
        """
        st.write(gate_explanation)

        # Common gates with mathematical representations
        gates = {
            "Hadamard": {
                "matrix": r"H = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}",
                "effect": r"|0⟩ \rightarrow \frac{1}{\sqrt{2}}(|0⟩ + |1⟩)",
                "description": "Creates superposition states"
            },
            "CNOT": {
                "matrix": r"CNOT = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}",
                "effect": r"|1⟩|x⟩ \rightarrow |1⟩|x \oplus 1⟩",
                "description": "Two-qubit controlled operation"
            },
            "Phase": {
                "matrix": r"S = \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}",
                "effect": r"|1⟩ \rightarrow i|1⟩",
                "description": "Adds a phase of i to |1⟩"
            },
            "Toffoli": {
                "description": "Three-qubit controlled-controlled-NOT gate",
                "effect": r"|a,b,c⟩ \rightarrow |a,b,c \oplus (a \cdot b)⟩"
            }
        }

        selected_gate = st.selectbox(
            "Select a gate to examine",
            list(gates.keys())
        )

        st.write(f"### {selected_gate} Gate")
        st.write(gates[selected_gate]["description"])

        if "matrix" in gates[selected_gate]:
            st.write("Matrix representation:")
            render_math_equation(gates[selected_gate]["matrix"])

        st.write("Effect on quantum states:")
        render_circuit_equation("", gates[selected_gate]["effect"])

        with st.expander(f"🤖 AI Analysis of {selected_gate} Gate"):
            gate_analysis = ai_explainer.explain_concept(f"{selected_gate} gate in quantum computing")
            st.write(gate_analysis)

    with concept_tabs[2]:
        st.subheader("Topological Protection")
        topology_explanation = """
        Topological protection provides stability to quantum states through
        geometric properties of the system.
        """
        st.write(topology_explanation)

        # Example of topological concepts with mathematical notation
        st.write("Aharonov-Bohm Effect:")
        render_math_equation(r"\oint_C A \cdot dl = \Phi_B")

        st.write("Berry Phase:")
        render_math_equation(r"\gamma = i \oint \langle \psi(R)|\nabla_R|\psi(R)\rangle \cdot dR")

        with st.expander("🤖 AI-Powered Implementation Insights"):
            topology_insights = ai_explainer.explain_concept("topological protection in quantum computing")
            st.write(topology_insights)

    with concept_tabs[3]:
        st.subheader("Error Correction")
        error_explanation = """
        Quantum error correction is essential for maintaining quantum information
        integrity during computation.
        """
        st.write(error_explanation)

        # Example of error correction codes
        st.write("### Common Error Correction Codes")

        # Bit-flip code
        render_quantum_state(
            "Bit-flip code encoding:",
            r"|ψ⟩ → α|000⟩ + β|111⟩"
        )

        # Phase-flip code
        render_quantum_state(
            "Phase-flip code encoding:",
            r"|ψ⟩ → α(|+⟩|+⟩|+⟩) + β(|-⟩|-⟩|-⟩)"
        )

        with st.expander("🤖 AI-Generated Error Correction Strategies"):
            error_strategies = ai_explainer.explain_concept("quantum error correction methods")
            st.write(error_strategies)