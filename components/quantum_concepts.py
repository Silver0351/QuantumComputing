import streamlit as st
from data.quantum_concepts import QUANTUM_CONCEPTS
from utils.ai_helper import ai_explainer
from utils.math_renderer import render_quantum_state, render_math_equation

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

        # Example of a quantum state with mathematical notation
        render_quantum_state(
            "A general single-qubit state:",
            r"|ψ⟩ = α|0⟩ + β|1⟩, where |α|² + |β|² = 1"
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
            "Hadamard": r"H = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}",
            "CNOT": r"CNOT = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}",
            "Phase": r"S = \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}",
            "Toffoli": "The Toffoli gate performs a controlled-controlled-NOT operation"
        }

        selected_gate = st.selectbox(
            "Select a gate to examine",
            list(gates.keys())
        )

        st.write(f"### {selected_gate} Gate")
        if selected_gate != "Toffoli":
            render_math_equation(gates[selected_gate])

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
        render_math_equation(r"\oint_C A \cdot dl = \Phi_B")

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

        # Example of error correction code with mathematical notation
        render_quantum_state(
            "The bit-flip code encoding:",
            r"|ψ⟩ → α|000⟩ + β|111⟩"
        )

        with st.expander("🤖 AI-Generated Error Correction Strategies"):
            error_strategies = ai_explainer.explain_concept("quantum error correction methods")
            st.write(error_strategies)