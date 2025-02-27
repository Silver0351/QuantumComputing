import streamlit as st
import graphviz as graphviz
from components import code_analysis, architecture_viz, quantum_concepts
from components.documentation_debug import debug_documentation_viewer
from components.dod_hacking_app import render_dod_hacking_app
from utils import code_highlighter

def init_session_state():
    if 'progress' not in st.session_state:
        st.session_state.progress = 0
    if 'current_section' not in st.session_state:
        st.session_state.current_section = "Introduction"

def main():
    st.set_page_config(
        page_title="Topological Quantum Architecture Documentation",
        page_icon="🔄",
        layout="wide"
    )

    init_session_state()

    st.title("Topological Quantum Architecture Documentation")

    # Sidebar navigation
    st.sidebar.title("Navigation")
    section = st.sidebar.radio(
        "Select Section",
        ["Introduction", "Quantum Concepts", "Architecture", 
         "Code Implementation", "Interactive Examples", "Debug Documentation",
         "DOD Hacking App"]
    )

    st.sidebar.progress(st.session_state.progress)

    if section == "Introduction":
        st.header("Introduction to Topological Quantum Architecture")

        # System Overview
        st.write("""
        Welcome to the Topological Quantum Architecture documentation platform. This comprehensive system 
        integrates advanced quantum computing concepts with practical implementation tools, focusing on 
        topological protection and error correction in quantum architectures.

        ### System Architecture
        Our platform consists of five interconnected components:

        1. **Quantum Concepts Engine**: 
           - Interactive visualization of quantum states and operations
           - Real-time manipulation of quantum parameters
           - Mathematical foundations with LaTeX rendering

        2. **Architecture Visualization**:
           - Topological quantum circuit representations
           - Error correction mechanisms
           - System integration diagrams

        3. **Code Implementation Framework**:
           - Quantum circuit implementation examples
           - Error correction protocols
           - Integration patterns

        4. **Interactive Examples**:
           - Live quantum circuit simulation
           - Real-time state visualization
           - Error correction demonstrations

        5. **Documentation Debug Tools**:
           - Cross-repository documentation matching
           - Code-documentation pair analysis
           - Concept extraction and verification
        """)

        # Architecture Diagram
        st.subheader("System Integration Diagram")
        graph = graphviz.Digraph()
        graph.attr(rankdir='LR')

        # Add nodes
        graph.node("concepts", "Quantum\nConcepts", shape="box")
        graph.node("arch", "Architecture\nVisualization", shape="box")
        graph.node("code", "Code\nImplementation", shape="box")
        graph.node("interactive", "Interactive\nExamples", shape="box")
        graph.node("debug", "Debug\nTools", shape="box")
        graph.node("core", "Core System", shape="ellipse")

        # Add edges
        graph.edge("concepts", "core")
        graph.edge("arch", "core")
        graph.edge("code", "core")
        graph.edge("interactive", "core")
        graph.edge("core", "debug")

        st.graphviz_chart(graph)

        # Key Features
        st.subheader("Key Features")
        col1, col2 = st.columns(2)

        with col1:
            st.write("""
            💫 **Quantum Visualization**
            - Interactive state manipulation
            - Circuit diagram rendering
            - Real-time simulation

            🔒 **Topological Protection**
            - Error correction implementation
            - Stability analysis
            - Fault tolerance metrics
            """)

        with col2:
            st.write("""
            📚 **Documentation Integration**
            - Cross-repository analysis
            - Automated concept matching
            - Code-doc pair verification

            🔧 **Development Tools**
            - Interactive debugging
            - Real-time validation
            - Comprehensive testing
            """)

        st.session_state.progress = 0.2

    elif section == "Quantum Concepts":
        quantum_concepts.render_concepts()
        st.session_state.progress = 0.4

    elif section == "Architecture":
        architecture_viz.render_architecture()
        st.session_state.progress = 0.6

    elif section == "Code Implementation":
        code_analysis.render_implementation()
        st.session_state.progress = 0.8

    elif section == "Interactive Examples":
        from components.interactive_examples import render_interactive_examples
        render_interactive_examples()
        st.session_state.progress = 1.0

    elif section == "Debug Documentation":
        debug_documentation_viewer()

    elif section == "DOD Hacking App":
        render_dod_hacking_app()

if __name__ == "__main__":
    main()