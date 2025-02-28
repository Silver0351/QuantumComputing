import streamlit as st
from utils.documentation_database import populate_database
from utils.code_library import CodeLibrary, CodeSegment, analyze_code_content
from utils.math_renderer import render_math_equation
from datetime import datetime
from typing import List, Tuple
import numpy as np
import scipy.linalg

def debug_documentation_viewer():
    """
    Debug viewer for documentation matching results with enhanced concept explanations
    """
    st.header("Documentation Analysis Debug View")

    # Initialize session state for tracking open concept
    if 'current_concept' not in st.session_state:
        st.session_state.current_concept = None

    # Initialize debug log container
    if 'debug_logs' not in st.session_state:
        st.session_state.debug_logs = []

    # Create a container for debug logs
    debug_container = st.empty()

    def add_debug_log(message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        st.session_state.debug_logs.append(f"[{timestamp}] {message}")
        if len(st.session_state.debug_logs) > 100:
            st.session_state.debug_logs = st.session_state.debug_logs[-100:]
        debug_text = "\n".join(st.session_state.debug_logs)
        debug_container.text_area("Debug Logs", debug_text, height=200)

    if st.button("Analyze Documentation"):
        with st.spinner("Analyzing documentation and code..."):
            # Initialize and populate database
            doc_db = populate_database()
            all_docs = doc_db.get_all_documents()
            documents = [doc for doc in all_docs if not doc.is_code]

            # Debug information
            add_debug_log(f"Total documents found: {len(all_docs)}")
            add_debug_log(f"Documentation files: {len(documents)}")
            add_debug_log(f"Code files: {len([doc for doc in all_docs if doc.is_code])}")

            # Filter options
            concept_filter = st.multiselect(
                "Filter by concepts",
                ["quantum_states", "quantum_gates", "topology", 
                 "error_correction", "system_integration"]
            )

            # Filter documents based on selection
            filtered_docs = sorted([
                doc for doc in documents 
                if not concept_filter or 
                any(concept in doc.concepts for concept in concept_filter)
            ], key=lambda x: x.title)

            st.text(f"Displaying {len(filtered_docs)} documentation-code pairs")

            # Display documents with enhanced explanations
            for doc in filtered_docs:
                with st.expander(f"📄 {doc.title}", expanded=False):
                    col1, col2 = st.columns(2)

                    with col1:
                        st.subheader("Documentation")
                        if doc.related_file:
                            st.info(f"Related code file: {doc.related_file}")
                            add_debug_log(f"Processing pair: {doc.title} ↔ {doc.related_file}")
                        else:
                            st.warning("No related code file found")
                            add_debug_log(f"No code file found for: {doc.title}")

                        # Concept list with detailed explanations
                        st.write("### Concepts Found")
                        for concept, terms in doc.concepts.items():
                            # Create a unique key for each button
                            button_key = f"{doc.title}_{concept}"

                            # Check if this button should be expanded
                            if st.button(f"🔍 {concept.title()}", key=button_key):
                                # Close previously open concept and open this one
                                st.session_state.current_concept = button_key

                            # Show content if this concept is selected
                            if st.session_state.current_concept == button_key:
                                st.markdown("---")
                                st.write(f"**Key Terms:** {', '.join(terms)}")
                                st.write(get_detailed_concept_explanation(concept))
                                st.markdown("---")

                    with col2:
                        st.subheader("Associated Code")
                        if doc.related_file:
                            try:
                                code_segment = doc_db.code_library.get_segment(doc.related_file)
                                if code_segment:
                                    st.code(code_segment.content, language="python")

                                    if code_segment.concepts:
                                        st.write("### Implementation Details")
                                        for concept, terms in code_segment.concepts.items():
                                            st.write(f"**{concept}**")
                                            st.write(f"Key components: {', '.join(terms)}")
                                            st.write(get_implementation_details(concept))
                                else:
                                    st.warning(f"No matching code segment found for: {doc.related_file}")
                            except Exception as e:
                                st.error(f"Error loading code segment: {str(e)}")

                    # Content tabs with enhanced information
                    theoretical_tab, implementation_tab, math_tab = st.tabs([
                        "Theoretical Foundation",
                        "Implementation Details",
                        "Mathematical Framework"
                    ])

                    with theoretical_tab:
                        st.write("### Theoretical Background")
                        st.write(get_theoretical_background(doc.title))
                        # Add concept-specific theories
                        for concept in doc.concepts:
                            st.write(f"#### {concept.title()}")
                            st.write(get_detailed_concept_explanation(concept))

                    with implementation_tab:
                        st.write("### System Implementation")
                        st.write(get_implementation_overview(doc.title))
                        # Add concept-specific implementations
                        for concept in doc.concepts:
                            st.write(f"#### {concept.title()}")
                            st.write(get_implementation_details(concept))

                    with math_tab:
                        st.write("### Mathematical Framework")
                        for concept in doc.concepts:
                            st.write(f"#### {concept.title()}")
                            equations = get_mathematical_framework(concept)
                            for eq, description in equations:
                                st.write(f"**{description}:**")
                                render_math_equation(eq)

def get_detailed_concept_explanation(concept: str) -> str:
    """Provide comprehensive explanations from readme files"""
    explanations = {
        "quantum_states": """
        ### Quantum States and Superposition

        A foundational concept in quantum computing that enables quantum algorithms:

        1. **State Representation**
           - Pure States (|ψ⟩ = α|0⟩ + β|1⟩)
           - Mixed States (Density Matrix)
           - Bloch Sphere Visualization

        2. **Key Properties**
           - Quantum Superposition
           - Phase Relationships
           - Entanglement
           - Measurement

        3. **Implementation Methods**
           - Wave-based Encoding
           - Geometric Control
           - State Preparation
           - Measurement Protocols
        """,
        "quantum_gates": """
        ### Quantum Gates and Operations

        Essential operations for quantum computation:

        1. **Universal Gate Set**
           - Single-Qubit Gates
           - Two-Qubit Gates
           - Multi-Qubit Operations

        2. **Implementation**
           - Physical Realization
           - Error Mitigation
           - Control Systems

        3. **Applications**
           - Algorithm Implementation
           - Error Correction
           - State Manipulation
        """,
        "topology": """
        ### Topological Quantum Computing

        Protected quantum computation through geometric properties:

        1. **Topological Protection**
           - Geometric Phase Invariants
           - Non-Abelian Anyons
           - Braiding Operations
           - Ground State Manifolds

        2. **Implementation Features**
           - Surface Code Architecture
           - Edge Mode Engineering
           - Majorana Zero Modes
           - Topological Qubits

        3. **Error Protection**
           - Non-Local Information Encoding
           - Decoherence Resistance
           - Stable Ground States
           - Protected Gate Operations

        4. **System Integration**
           - Hybrid Quantum Systems
           - Classical Control Interface
           - Measurement Protocols
           - State Verification
        """,
        "error_correction": """
        ### Quantum Error Correction

        Protecting quantum information:

        1. **Error Types**
           - Bit Flips
           - Phase Flips
           - Combined Errors

        2. **Correction Methods**
           - Surface Codes
           - Stabilizer Codes
           - Recovery Operations

        3. **Implementation**
           - Syndrome Measurement
           - Error Detection
           - Correction Protocols
        """,
        "system_integration": """
        ### Quantum-Classical System Integration

        Bridging quantum and classical computing domains:

        1. **Interface Architecture**
           - Control Systems
           - Measurement Interface
           - Classical Processing
           - Data Flow Management

        2. **Performance Optimization**
           - Resource Allocation
           - Execution Scheduling
           - Memory Management
           - I/O Operations

        3. **Monitoring Systems**
           - Real-time Feedback
           - Error Detection
           - State Verification
           - Performance Metrics

        4. **Development Tools**
           - Debugging Interface
           - Visualization Tools
           - Performance Profiling
           - System Diagnostics
        """
    }
    return explanations.get(concept, "Detailed explanation not available.")

def get_implementation_details(concept: str) -> str:
    """Generate implementation details"""
    implementations = {
        "quantum_states": """
        ```python
        class QuantumState:
            def __init__(self, alpha, beta):
                self.alpha = alpha
                self.beta = beta
                self.normalize()

            def normalize(self):
                norm = np.sqrt(abs(self.alpha)**2 + abs(self.beta)**2)
                self.alpha /= norm
                self.beta /= norm
        ```
        """,
        "quantum_gates": """
        ```python
        def hadamard_gate():
            return np.array([[1, 1], [1, -1]]) / np.sqrt(2)

        def phase_gate(phi):
            return np.array([[1, 0], [0, np.exp(1j * phi)]])
        ```
        """,
        "error_correction": """
        ```python
        class ErrorCorrection:
            def __init__(self, code_type: str = "surface"):
                self.code_type = code_type
                self.stabilizers = self._initialize_stabilizers()

            def _initialize_stabilizers(self) -> List[np.ndarray]:
                '''Initialize stabilizer generators'''
                if self.code_type == "surface":
                    return self._surface_code_stabilizers()
                return self._general_stabilizers()

            def measure_syndrome(self, state: QuantumState) -> Dict[str, float]:
                '''Perform syndrome measurements'''
                results = {}
                for stabilizer in self.stabilizers:
                    results[str(stabilizer)] = self._measure_stabilizer(
                        state, stabilizer
                    )
                return results

            def correct_errors(self, state: QuantumState, 
                                 syndrome: Dict[str, float]) -> QuantumState:
                '''Apply error correction based on syndrome'''
                correction = self._determine_correction(syndrome)
                return self._apply_correction(state, correction)
        ```
        """,
        "system_integration": """
        ```python
        # Example code for system integration
        import qiskit
        # ...rest of the code for system integration...
        ```
        """
    }
    return implementations.get(concept, "Implementation details not available.")

def get_mathematical_framework(concept: str) -> List[Tuple[str, str]]:
    """Generate mathematical equations and descriptions"""
    frameworks = {
        "quantum_states": [
            (r"|\psi\rangle = \alpha|0\rangle + \beta|1\rangle", 
             "Quantum State"),
            (r"\rho = \sum_i p_i|\psi_i\rangle\langle\psi_i|", 
             "Density Matrix")
        ],
        "quantum_gates": [
            (r"H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}",
             "Hadamard Gate")
        ],
        "error_correction": [
            (r"S_i = \prod_{j \in \partial i} \sigma^x_j \prod_{k \in i} \sigma^z_k", 
             "Surface Code Stabilizer"),
            (r"|\psi_L\rangle = \alpha|000\rangle + \beta|111\rangle", 
             "Three-Qubit Code"),
            (r"F = \sqrt{\langle\psi|U^\dagger U|\psi\rangle}", 
             "Gate Fidelity")
        ],
        "system_integration":[
            (r"C = \sum_{i=1}^N c_i \hat{H}_i", "System Hamiltonian"),
            (r"\dot{\rho} = -i[\hat{H}, \rho]", "von Neumann Equation")
        ]
    }
    return frameworks.get(concept, [("No equations available", "No framework found")])

def get_theoretical_background(title: str) -> str:
    """Generate theoretical background based on document title"""
    # Implementation would return theoretical background for the given title
    return f"Theoretical background for {title}"

def get_implementation_overview(title: str) -> str:
    """Generate implementation overview based on document title"""
    # Implementation would return implementation details for the given title
    return f"Implementation overview for {title}"

if __name__ == "__main__":
    debug_documentation_viewer()