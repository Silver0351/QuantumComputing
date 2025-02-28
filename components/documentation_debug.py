import streamlit as st
from utils.documentation_database import populate_database, DocumentEntry
from utils.code_library import CodeLibrary, CodeSegment, analyze_code_content
from utils.math_renderer import render_math_equation
from datetime import datetime
from typing import List, Tuple

def debug_documentation_viewer():
    """
    Debug viewer for documentation matching results with enhanced concept explanations
    """
    st.header("Documentation Analysis Debug View")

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
                with st.expander(f"📄 {doc.title}"):
                    col1, col2 = st.columns(2)

                    with col1:
                        st.subheader("Documentation")
                        if doc.related_file:
                            st.info(f"Related code file: {doc.related_file}")
                            add_debug_log(f"Processing pair: {doc.title} ↔ {doc.related_file}")
                        else:
                            st.warning("No related code file found")
                            add_debug_log(f"No code file found for: {doc.title}")

                        st.write("### Concepts Found:")
                        for concept, terms in doc.concepts.items():
                            with st.expander(f"🔍 {concept.title()}", expanded=True):
                                st.write(f"**Key Terms:** {', '.join(terms)}")
                                st.write("\n**Detailed Explanation:**")
                                detailed_explanation = get_detailed_concept_explanation(concept)
                                st.write(detailed_explanation)

                    with col2:
                        st.subheader("Associated Code")
                        if doc.related_file:
                            try:
                                code_segment = doc_db.code_library.get_segment(doc.related_file)
                                if code_segment:
                                    st.text_area(
                                        "Code Implementation",
                                        code_segment.content,
                                        height=200,
                                        key=f"code_{doc.title}"
                                    )
                                    if code_segment.concepts:
                                        st.write("### Implementation Details:")
                                        for concept, terms in code_segment.concepts.items():
                                            st.write(f"**{concept}:**")
                                            st.write(f"- Key components: {', '.join(terms)}")
                                            st.write(get_implementation_details(concept))
                                else:
                                    st.warning(f"No matching code segment found for: {doc.related_file}")
                            except Exception as e:
                                st.error(f"Error loading code segment: {str(e)}")

                    # Content tabs with enhanced information
                    tabs = st.tabs([
                        "Theoretical Foundation",
                        "Implementation Details",
                        "Mathematical Framework"
                    ])

                    with tabs[0]:
                        st.write("### Theoretical Background")
                        st.write(get_theoretical_background(doc.title))

                    with tabs[1]:
                        st.write("### System Implementation")
                        st.write(get_implementation_overview(doc.title))

                    with tabs[2]:
                        equations = get_mathematical_framework(doc.title)
                        for eq, description in equations:
                            st.write(f"**{description}:**")
                            render_math_equation(eq)

def get_detailed_concept_explanation(concept: str) -> str:
    """Provide detailed explanation for quantum computing concepts"""
    explanations = {
        "quantum_states": """
        Quantum states form the fundamental building blocks of quantum computing:

        1. **Superposition**
           - Quantum bits exist in multiple states simultaneously
           - Enables parallel processing capabilities
           - Forms basis for quantum algorithm speedup

        2. **State Evolution**
           - Controlled by unitary transformations
           - Preserves quantum information
           - Enables quantum computation

        3. **Measurement**
           - Collapses superposition to classical states
           - Probabilistic outcomes based on amplitudes
           - Key for quantum algorithm outputs
        """,
        "quantum_gates": """
        Quantum gates are the operational elements of quantum computation:

        1. **Single-Qubit Gates**
           - Hadamard (H): Creates superposition
           - Phase (S): Adds quantum phases
           - Pauli gates (X,Y,Z): Basic state manipulations

        2. **Multi-Qubit Gates**
           - CNOT: Creates entanglement
           - Toffoli: Universal for classical computation
           - SWAP: Exchanges qubit states

        3. **Gate Operations**
           - Unitary evolution
           - Reversible computation
           - Error-resistant implementations
        """,
        "topology": """
        Topological protection provides robust quantum computation:

        1. **Geometric Properties**
           - Immune to local perturbations
           - Global state protection
           - Stable quantum memory

        2. **Braiding Operations**
           - Topologically protected gates
           - Anyonic statistics
           - Fault-tolerant computation

        3. **Error Prevention**
           - Inherent error protection
           - Stable quantum computation
           - Long coherence times
        """,
        "error_correction": """
        Quantum error correction ensures reliable quantum computation:

        1. **Error Types**
           - Bit flips: X errors
           - Phase flips: Z errors
           - Combined errors: Y errors

        2. **Correction Codes**
           - Surface codes
           - Stabilizer codes
           - Concatenated codes

        3. **Implementation**
           - Syndrome measurement
           - Error detection
           - Recovery operations
        """,
        "system_integration": """
        System integration combines classical and quantum components:

        1. **Interface Layer**
           - Classical control systems
           - Quantum state preparation
           - Measurement processing

        2. **Control Systems**
           - Real-time feedback
           - Error tracking
           - State verification

        3. **Performance Optimization**
           - Resource management
           - Execution scheduling
           - Result validation
        """
    }
    return explanations.get(concept, "Detailed explanation not available for this concept.")

def get_theoretical_background(title: str) -> str:
    """Generate theoretical background based on document title"""
    # Implementation would return theoretical background for the given title
    return f"Theoretical background for {title}"

def get_implementation_overview(title: str) -> str:
    """Generate implementation overview based on document title"""
    # Implementation would return implementation details for the given title
    return f"Implementation overview for {title}"

def get_implementation_details(concept: str) -> str:
    """Generate detailed implementation information for a concept"""
    # Implementation would return specific implementation details
    return f"Detailed implementation information for {concept}"

def get_mathematical_framework(title: str) -> List[Tuple[str, str]]:
    """Generate relevant mathematical equations and descriptions"""
    # Implementation would return list of equations and descriptions
    return [("E = mc^2", "Energy-Mass Equivalence")]