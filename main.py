import streamlit as st
import graphviz as graphviz
from components import code_analysis, architecture_viz, quantum_concepts
from components.documentation_debug import debug_documentation_viewer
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
         "Code Implementation", "Interactive Examples", "Debug Documentation"]
    )

    st.sidebar.progress(st.session_state.progress)

    if section == "Introduction":
        st.header("Introduction to Topological Quantum Architecture")
        st.write("""
        This interactive documentation provides a comprehensive guide to understanding
        and implementing Topological Quantum Architecture. Navigate through different
        sections using the sidebar to learn about various aspects of the system.
        """)

        st.image("assets/quantum_circuit.svg",
                caption="Quantum Circuit Representation")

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
        st.header("Interactive Examples")
        with st.expander("Quantum Circuit Simulator"):
            st.write("Interactive quantum circuit simulation coming soon...")
        st.session_state.progress = 1.0

    elif section == "Debug Documentation":
        debug_documentation_viewer()

if __name__ == "__main__":
    main()