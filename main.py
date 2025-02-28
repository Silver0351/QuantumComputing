import streamlit as st
import graphviz as graphviz
from components import code_analysis, architecture_viz, quantum_concepts
from components.documentation_debug import debug_documentation_viewer
from components.jail_break_app import render_jail_break_app  # Updated import
from components.search_history_viewer import render_search_history
from utils import code_highlighter
from utils.ai_helper import ai_explainer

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

    # Updated sidebar navigation with new name
    st.sidebar.title("Navigation")
    section = st.sidebar.radio(
        "Select Section",
        ["Introduction", "Quantum Concepts", "Architecture", 
         "Interactive Examples", "Debug Documentation",
         "Search History", "Jail Break App"]  # Updated name
    )

    st.sidebar.progress(st.session_state.progress)

    if section == "Introduction":
        st.header("Welcome to Quantum Computing Innovation")

        # Overview with AI-powered explanation
        with st.expander("🌟 Platform Overview", expanded=True):
            st.write("""
            Welcome to our advanced quantum computing platform that bridges theoretical concepts 
            with practical implementations. This comprehensive system integrates quantum computing 
            principles with robust error correction and topological protection mechanisms.
            """)

            if st.button("🤖 Get AI Explanation"):
                explanation = ai_explainer.explain_concept(
                    "quantum computing topological protection and error correction"
                )
                st.info(explanation)

        # Core Components
        st.subheader("Core System Components")
        cols = st.columns(2)

        with cols[0]:
            with st.expander("🎯 Key Features", expanded=True):
                st.markdown("""
                - **Interactive Visualization**
                  - Real-time quantum state manipulation
                  - Dynamic circuit simulations
                  - Topological pattern analysis

                - **Error Protection**
                  - Topological error correction
                  - State stabilization
                  - Quantum noise reduction

                - **Learning Tools**
                  - Step-by-step tutorials
                  - Interactive code examples
                  - Real-time feedback
                """)

        with cols[1]:
            with st.expander("🔧 Technical Capabilities", expanded=True):
                st.markdown("""
                - **Quantum Operations**
                  - State preparation and measurement
                  - Gate-level manipulations
                  - Error detection and correction

                - **System Integration**
                  - Classical-quantum interface
                  - Hardware abstraction layer
                  - Extensible architecture

                - **Development Tools**
                  - Code analysis and optimization
                  - Performance profiling
                  - Debugging utilities
                """)

        # System Architecture Diagram
        st.subheader("System Architecture")
        graph = create_architecture_diagram()
        st.graphviz_chart(graph)

        # Getting Started Guide
        st.subheader("Getting Started")
        with st.expander("📚 Quick Start Guide", expanded=True):
            st.markdown("""
            1. **Explore Quantum Concepts**
               - Start with basic quantum states
               - Learn about quantum gates
               - Understand error correction

            2. **Try Interactive Examples**
               - Manipulate quantum states
               - Visualize quantum circuits
               - Test error correction

            3. **Develop Your Applications**
               - Use our API
               - Implement quantum algorithms
               - Deploy quantum-inspired solutions
            """)

            st.info("""
            💡 **Pro Tip**: Use the navigation sidebar to move between different sections 
            and explore our comprehensive documentation and interactive examples.
            """)

        st.session_state.progress = 0.2

    elif section == "Quantum Concepts":
        quantum_concepts.render_concepts()
        st.session_state.progress = 0.4

    elif section == "Architecture":
        architecture_viz.render_architecture()
        st.session_state.progress = 0.6

    elif section == "Interactive Examples":
        from components.interactive_examples import render_interactive_examples
        render_interactive_examples()
        st.session_state.progress = 1.0

    elif section == "Debug Documentation":
        debug_documentation_viewer()

    elif section == "Search History":
        render_search_history()

    elif section == "Jail Break App":  # Updated section name
        render_jail_break_app()  # Updated function call

def create_architecture_diagram():
    """Create an enhanced architecture diagram"""
    graph = graphviz.Digraph()
    graph.attr(rankdir='TB')

    # Add main components
    with graph.subgraph(name='cluster_0') as c:
        c.attr(label='Core System')
        c.attr(style='rounded')
        c.node('quantum_core', 'Quantum\nProcessing Core', shape='doubleoctagon')
        c.node('error_correction', 'Error\nCorrection', shape='box')
        c.node('topo_protection', 'Topological\nProtection', shape='box')

    # Add interface layer
    with graph.subgraph(name='cluster_1') as c:
        c.attr(label='Interface Layer')
        c.attr(style='rounded')
        c.node('visualization', 'Interactive\nVisualization', shape='box')
        c.node('analysis', 'Analysis\nTools', shape='box')
        c.node('simulation', 'Quantum\nSimulation', shape='box')

    # Add user layer
    with graph.subgraph(name='cluster_2') as c:
        c.attr(label='User Interface')
        c.attr(style='rounded')
        c.node('ui', 'Web Interface', shape='box')
        c.node('api', 'API Access', shape='box')

    # Add connections
    graph.edge('ui', 'visualization')
    graph.edge('ui', 'analysis')
    graph.edge('api', 'simulation')
    graph.edge('visualization', 'quantum_core')
    graph.edge('analysis', 'error_correction')
    graph.edge('simulation', 'topo_protection')
    graph.edge('error_correction', 'quantum_core')
    graph.edge('topo_protection', 'quantum_core')

    return graph

if __name__ == "__main__":
    main()