import streamlit as st
import graphviz as graphviz
from components import code_analysis, architecture_viz, quantum_concepts
from components.documentation_debug import debug_documentation_viewer
from components.jail_break_app import render_jail_break_app
from utils import code_highlighter
from utils.ai_helper import ai_explainer

# Enhanced session state management
def init_session_state():
    """Initialize session state with proper typing and defaults"""
    if 'progress' not in st.session_state:
        st.session_state.progress = 0.0
    if 'current_section' not in st.session_state:
        st.session_state.current_section = "Introduction"
    if 'cache_timestamp' not in st.session_state:
        st.session_state.cache_timestamp = None
    if 'loaded_components' not in st.session_state:
        st.session_state.loaded_components = set()

@st.cache_resource
def create_architecture_diagram():
    """Create an enhanced architecture diagram with caching"""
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

@st.cache_data
def get_introduction_content():
    """Cached introduction content"""
    return {
        "overview": """
        Welcome to our advanced quantum computing platform that bridges theoretical concepts 
        with practical implementations. This comprehensive system integrates quantum computing 
        principles with robust error correction and topological protection mechanisms.
        """,
        "key_features": """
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
        """,
        "technical_capabilities": """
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
        """,
        "getting_started": """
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
        """
    }

def render_introduction():
    """Non-cached introduction section renderer with interactive elements"""
    st.header("Welcome to Quantum Computing Innovation")

    # Get cached content
    content = get_introduction_content()

    # Overview with AI-powered explanation
    with st.expander("🌟 Platform Overview", expanded=True):
        st.write(content["overview"])

        # Interactive elements in their own container
        with st.container():
            if st.button("🤖 Get AI Explanation", key="ai_explain_btn"):
                try:
                    with st.spinner("Generating explanation..."):
                        explanation = ai_explainer.explain_concept(
                            "quantum computing topological protection and error correction"
                        )
                        if explanation:
                            st.success("Explanation generated successfully!")
                            st.info(explanation)
                        else:
                            st.warning("No explanation available for this topic.")
                except Exception as e:
                    st.error(f"Error generating explanation: {str(e)}")

    # Core Components
    st.subheader("Core System Components")
    cols = st.columns(2)

    with cols[0]:
        with st.expander("🎯 Key Features", expanded=True):
            st.markdown(content["key_features"])

    with cols[1]:
        with st.expander("🔧 Technical Capabilities", expanded=True):
            st.markdown(content["technical_capabilities"])

    # System Architecture Diagram
    st.subheader("System Architecture")
    graph = create_architecture_diagram()
    st.graphviz_chart(graph)

    # Getting Started Guide
    st.subheader("Getting Started")
    with st.expander("📚 Quick Start Guide", expanded=True):
        st.markdown(content["getting_started"])
        st.info("""
        💡 **Pro Tip**: Use the navigation sidebar to move between different sections 
        and explore our comprehensive documentation and interactive examples.
        """)

def main():
    st.set_page_config(
        page_title="Topological Quantum Architecture Documentation",
        page_icon="🔄",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    init_session_state()

    # Optimized sidebar navigation
    st.sidebar.title("Navigation")
    section = st.sidebar.radio(
        "Select Section",
        ["Introduction", "Quantum Concepts", "Architecture", 
         "Interactive Examples", "Debug Documentation",
         "Secret App"],
        key="nav_radio"
    )

    # Progress tracking
    st.sidebar.progress(st.session_state.progress)

    # Content rendering with lazy loading
    if section != st.session_state.current_section:
        st.session_state.current_section = section
        st.session_state.loaded_components.clear()

    if section == "Introduction":
        if "intro" not in st.session_state.loaded_components:
            render_introduction()
            st.session_state.loaded_components.add("intro")
        st.session_state.progress = 0.2

    elif section == "Quantum Concepts":
        if "concepts" not in st.session_state.loaded_components:
            quantum_concepts.render_concepts()
            st.session_state.loaded_components.add("concepts")
        st.session_state.progress = 0.4

    elif section == "Architecture":
        if "arch" not in st.session_state.loaded_components:
            architecture_viz.render_architecture()
            st.session_state.loaded_components.add("arch")
        st.session_state.progress = 0.6

    elif section == "Interactive Examples":
        if "examples" not in st.session_state.loaded_components:
            from components.interactive_examples import render_interactive_examples
            render_interactive_examples()
            st.session_state.loaded_components.add("examples")
        st.session_state.progress = 1.0

    elif section == "Debug Documentation":
        if "debug" not in st.session_state.loaded_components:
            debug_documentation_viewer()
            st.session_state.loaded_components.add("debug")

    elif section == "Secret App":
        if "secret" not in st.session_state.loaded_components:
            render_jail_break_app()
            st.session_state.loaded_components.add("secret")

if __name__ == "__main__":
    main()