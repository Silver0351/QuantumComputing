import streamlit as st
from data.quantum_concepts import QUANTUM_CONCEPTS
from utils.ai_helper import ai_explainer
from utils.math_renderer import render_quantum_state, render_math_equation, render_circuit_equation
from utils.documentation_database import populate_database
from math import cos, sin
import numpy as np

def get_concept_categories():
    """Get all concepts organized by categories from the documentation database"""
    db = populate_database()
    all_docs = db.get_all_documents()

    # Organize concepts by category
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

    # Get all concepts from database
    concept_categories = get_concept_categories()

    # Create tabs for main categories
    concept_tabs = st.tabs([
        "Quantum States & Operations",
        "Topological Protection",
        "Error Correction",
        "System Integration",
        "Concept Browser"
    ])

    with concept_tabs[0]:
        st.subheader("Quantum States and Operations")

        # Interactive state visualization
        st.write("""
        Quantum states and operations form the foundation of our topological architecture.
        These concepts enable robust quantum information processing through geometric protection.
        """)

        col1, col2 = st.columns(2)
        with col1:
            alpha = st.slider("State amplitude (α)", -1.0, 1.0, 0.707, 0.001)
            beta = (1 - alpha**2)**0.5

        with col2:
            phase = st.slider("Phase angle (φ)", 0.0, 2*3.14159, 0.0, 0.01)
            beta = beta * complex(cos(phase), sin(phase))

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
                "system_role": "Creates superposition states for quantum parallelism"
            },
            "CNOT": {
                "matrix": r"CNOT = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}",
                "effect": r"|1⟩|x⟩ \rightarrow |1⟩|x \oplus 1⟩",
                "system_role": "Implements controlled operations for error correction"
            },
            "Phase": {
                "matrix": r"S = \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}",
                "effect": r"|1⟩ \rightarrow i|1⟩",
                "system_role": "Provides phase control for topological operations"
            },
            "Toffoli": {
                "matrix": r"T = |0⟩⟨0|\otimes I \otimes I + |1⟩⟨1|\otimes CNOT",
                "effect": r"|a,b,c⟩ \rightarrow |a,b,c \oplus (a \cdot b)⟩",
                "system_role": "Implements universal quantum computation primitives"
            }
        }

        st.write(f"### {gate_choice} Gate")
        st.write(f"**System Role:** {gates[gate_choice]['system_role']}")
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
        st.subheader("Concept Browser")
        st.write("Explore all quantum computing concepts in our system")

        # Filter by category
        selected_category = st.selectbox(
            "Filter by category",
            list(concept_categories.keys())
        )

        # Display concepts
        for concept in concept_categories[selected_category]:
            with st.expander(f"📚 {concept.title()}"):
                # Get concept details from AI explainer
                details = ai_explainer.get_concept_details(concept)

                st.write("### Basic Explanation")
                st.write(details['explanation'])

                if details['math_formulation']:
                    st.write("### Mathematical Formulation")
                    render_math_equation(details['math_formulation'])

                if details['examples']:
                    st.write("### Examples")
                    for example in details['examples']:
                        st.write(f"- {example}")

                if details['applications']:
                    st.write("### Applications in Our System")
                    for app in details['applications']:
                        st.write(f"- {app}")