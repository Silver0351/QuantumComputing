import streamlit as st
from data.quantum_concepts import QUANTUM_CONCEPTS
from utils.ai_helper import ai_explainer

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

        with st.expander("🤖 AI-Powered Detailed Explanation"):
            ai_explanation = ai_explainer.explain_concept("quantum states and superposition")
            st.write(ai_explanation)

    with concept_tabs[1]:
        st.subheader("Quantum Gates")
        gate_explanation = """
        Quantum gates are the basic operations that can be performed on quantum bits.
        Common gates include:
        - Hadamard (H)
        - CNOT
        - Phase (S)
        - Toffoli
        """
        st.write(gate_explanation)

        selected_gate = st.selectbox(
            "Select a gate for AI analysis",
            ["Hadamard", "CNOT", "Phase", "Toffoli"]
        )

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

        with st.expander("🤖 AI-Generated Error Correction Strategies"):
            error_strategies = ai_explainer.explain_concept("quantum error correction methods")
            st.write(error_strategies)