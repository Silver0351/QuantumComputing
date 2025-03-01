import logging
import sys
import streamlit as st
import graphviz as graphviz
from components import code_analysis, architecture_viz, quantum_concepts
from components.documentation_debug import debug_documentation_viewer
from components.jail_break_app import render_jail_break_app
from utils import code_highlighter

# Configure logging
logging.basicConfig(
    level=logging.ERROR,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stdout
)
logger = logging.getLogger(__name__)

@st.cache_data(show_spinner=False)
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
        """
    }

def render_introduction():
    """Non-cached introduction section renderer"""
    try:
        logger.info("Rendering introduction section")
        st.header("Welcome to Quantum Computing Innovation")

        # Get cached content
        content = get_introduction_content()

        # Overview section
        with st.expander("🌟 Platform Overview", expanded=True):
            st.write(content["overview"])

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
        if graph:
            st.graphviz_chart(graph, use_container_width=True)
        else:
            st.error("Failed to load architecture diagram")

        logger.info("Introduction section rendered successfully")
    except Exception as e:
        logger.error(f"Error rendering introduction: {str(e)}", exc_info=True)
        st.error("Failed to load introduction section. Please try refreshing the page.")

def init_session_state():
    """Initialize session state with proper typing and defaults"""
    try:
        # Initialize all required session state variables at startup
        defaults = {
            'progress': 0.0,
            'current_section': "Introduction",
            'loaded_components': set(),
            'last_interaction': 0,  # Changed from None to 0
            'component_states': {}
        }

        for key, default_value in defaults.items():
            if key not in st.session_state:
                st.session_state[key] = default_value

        logger.info("Session state initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize session state: {str(e)}")
        raise

def get_session_value(key, default=None):
    """Safely get session state value"""
    try:
        # Ensure numeric values are properly initialized
        if key == 'last_interaction':
            return int(st.session_state.get(key, 0))
        return st.session_state.get(key, default)
    except Exception as e:
        logger.error(f"Error accessing session state key {key}: {str(e)}")
        return default

@st.cache_resource(show_spinner=False)
def create_architecture_diagram():
    """Create an enhanced architecture diagram with caching"""
    try:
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
    except Exception as e:
        logger.error(f"Failed to create architecture diagram: {str(e)}")
        return None

def render_section_with_error_boundary(section_name, render_func):
    """Wrapper to handle section rendering with proper error handling"""
    try:
        # Create unique key for this section's components
        base_key = f"section_{section_name}"

        # Check if we need to render this section
        if section_name not in get_session_value('loaded_components', set()):
            with st.spinner(f"Loading {section_name}..."):
                render_func()
                st.session_state.loaded_components.add(section_name)
                logger.info(f"Successfully rendered section: {section_name}")

        # Update last interaction timestamp with proper integer handling
        st.session_state.last_interaction = get_session_value('last_interaction', 0) + 1

    except Exception as e:
        logger.error(f"Error rendering section {section_name}: {str(e)}", exc_info=True)
        st.error(f"Error loading section: {str(e)}")
        if 'loaded_components' in st.session_state:
            st.session_state.loaded_components.discard(section_name)

def main():
    try:
        logger.info("Starting application...")

        # Initialize session state before any UI rendering
        init_session_state()

        st.set_page_config(
            page_title="Quantum Computing Platform",
            page_icon="🔄",
            layout="wide",
            initial_sidebar_state="expanded"
        )

        # Optimized sidebar navigation
        st.sidebar.title("Navigation")
        section = st.sidebar.radio(
            "Select Section",
            ["Introduction", "Quantum Concepts", "Architecture", 
             "Interactive Examples", "Debug Documentation",
             "Secret App"],
            key=f"nav_radio_{get_session_value('last_interaction', 0)}"
        )

        # Progress tracking
        st.sidebar.progress(get_session_value('progress', 0.0))

        # Handle section changes
        if section != get_session_value('current_section'):
            st.session_state.current_section = section
            st.session_state.loaded_components.clear()
            logger.info(f"Switching to section: {section}")

        # Render sections with error boundaries and progress tracking
        if section == "Introduction":
            render_section_with_error_boundary("intro", render_introduction)
            st.session_state.progress = 0.2

        elif section == "Quantum Concepts":
            render_section_with_error_boundary("concepts", quantum_concepts.render_concepts)
            st.session_state.progress = 0.4

        elif section == "Architecture":
            render_section_with_error_boundary("arch", architecture_viz.render_architecture)
            st.session_state.progress = 0.6

        elif section == "Interactive Examples":
            def render_examples():
                from components.interactive_examples import render_interactive_examples
                render_interactive_examples()
            render_section_with_error_boundary("examples", render_examples)
            st.session_state.progress = 1.0

        elif section == "Debug Documentation":
            render_section_with_error_boundary("debug", debug_documentation_viewer)

        elif section == "Secret App":
            render_section_with_error_boundary("secret", render_jail_break_app)

    except Exception as e:
        logger.error(f"Critical error during startup: {str(e)}", exc_info=True)
        st.error(f"Error during startup: {str(e)}")

if __name__ == "__main__":
    try:
        logger.info("Initializing main program...")
        main()
    except Exception as e:
        logger.error(f"Fatal error in main program: {str(e)}", exc_info=True)