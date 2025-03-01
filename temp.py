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
                "matrix": r"H = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}",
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
                "matrix": r"CNOT = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{bmatrix}",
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
                "matrix": r"S = \begin{bmatrix} 1 & 0 \\ 0 & i \end{bmatrix}",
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
                "matrix": r"CCNOT = \begin{bmatrix} 1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 & 0 & 0 & 1 & 0 \end{bmatrix}",
                "applications": [
                    "Universal quantum computation",
                    "Quantum arithmetic",
                    "Reversible classical operations"
                ]
            }
        }

        # Display gate properties
        st.markdown("### Gate Properties")
        
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Effect on States:**")
            render_circuit_equation("", gates[gate_type]["effect"])
            
            st.write("**Matrix Form:**")
            render_math_equation(gates[gate_type]["matrix"])

        with col2:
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