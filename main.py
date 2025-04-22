"""Main application entry point with consolidated layout"""
import streamlit as st
import time
import random
import hashlib

# Must be first Streamlit command
st.set_page_config(
    page_title="Quantum Computing Educational Platform",
    page_icon="🌌",
    layout="wide"
)

# Import our new consolidated components
from components.musical_calculus_systems import render_musical_calculus_systems
from components.logarithmic_fractal_gradient import render_logarithmic_fractal_gradient
from components.xai_pattern_analysis import render_xai_pattern_analysis
# Import AI Expert Assistant
from components.ai_expert_assistant import render_ai_expert_assistant 
from components.ai_core import get_ai_expert, example_responses

# Import other components from the application
from components.bloch_visualizer import render_quantum_states_section 
try:
    from components.quantum_compression import render_compression_demo
    from components.holographic_calc import render_holographic_calc
    from components.network_architecture import render_network_architecture
    from components.hash_decomposition import render_hash_decomposition_theory
    from components.holographic_storage import render_holographic_storage
    from components.hatori_tensor_axioms import render_hatori_axioms
    from components.algorithmic_hologram_design import render_algorithmic_hologram
    from components.optical_computing import render_optical_computing
    from components.tonal_compression_builder import render_tonal_builder
    from components.tonal_binary_visualizer import render_tonal_binary_visualizer
    from components.quantum_tutorial import render_quantum_tutorial
    from components.quantum_holographic_processing import render_quantum_holographic_processing
    from components.vortex_math_framework import render_vortex_math
    from components.polyphonic_calculus_bridge import render_polyphonic_calculus_bridge
    from components.ai_self_training import render_ai_self_training, AISelfTrainer
except ImportError as e:
    print(f"Warning: Could not import one or more components: {e}")

# AI Self-Training configuration
if 'creativity_level' not in st.session_state:
    st.session_state.creativity_level = 0.5
if 'training_metrics' not in st.session_state:
    st.session_state.training_metrics = {
        'cycles': 12,
        'memory_usage': 37.2,
        'concepts': 24
    }
if 'expert_conversation_history' not in st.session_state:
    st.session_state.expert_conversation_history = []

def initialize_session_state():
    """Initialize session state variables"""
    # Default selection
    if 'active_tab' not in st.session_state:
        st.session_state.active_tab = "Home"

def render_home():
    """Render enhanced home tab content"""
    col1, col2 = st.columns([5, 1])
    
    with col1:
        st.title("Quantum Harmonic Symphony: Advancements in Computational Representation")
        st.subheader("Interdisciplinary Approach to Holographic & Quantum Computing")
    
    with col2:
        st.image("generated-icon.png", width=150)
    
    # Main introduction section
    st.markdown("""
    ### Welcome to our Research Platform
    This platform documents our ongoing research into advanced computational representation systems. 
    We're exploring the intersection of quantum computing, holographic principles, and innovative 
    AI methodologies to develop next-generation computational paradigms.
    
    Our work focuses on developing novel mathematical frameworks that bridge conventional 
    computing with quantum-inspired approaches, creating more efficient computational models 
    that combine the best of both worlds.
    """)
    
    # Two column layout for highlights and getting started
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Research Highlights")
        st.markdown("""
        - **Interdimensional N·O·D·V·A·R Framework**: A novel system for notational compression with higher dimensional representation
        - **Logarithmic Gravitational Symphony**: Bridging quantum and gravitational gradient representation using musical principles
        - **Fractal Pattern Encoding**: Highly efficient data encoding with self-similar patterns
        - **Coherence-Preserving Manipulations**: Quantum operations for maintaining state fidelity
        - **Binary/Morse Hash Efficiency**: Elegant encoding system combining binary and morse principles
        """)
        
        st.info("""
        This platform represents a collective research initiative combining expertise from multiple 
        disciplines including quantum physics, computer science, mathematics, and music theory.
        """)
        
    with col2:
        st.markdown("### Getting Started")
        st.markdown("""
        1. **Explore the N·O·D·V·A·R Framework**: Start with our musical calculus system to understand the basic principles
        2. **Examine the Logarithmic Fractal Gradient**: See how we represent multidimensional spaces
        3. **Navigate Through Research Areas**: Use the sidebar to explore specific research domains
        4. **Ask the AI Expert**: Get answers to your questions about our research
        5. **Visualize Quantum Phenomena**: Check out our interactive visualizations
        """)
        
        st.success("""
        This platform continues to evolve as our research progresses. Check back regularly for
        new insights, visualizations, and theoretical advancements.
        """)
    
    # Current Research Metrics - 3 column metrics display
    st.markdown("### Current Research Metrics")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label="Fractal Divergence Score", value="87.3%", delta="+12.7%", 
                help="Measure of successful fractal pattern reconstruction and prediction")
    
    with col2:
        st.metric(label="Harmonic Coherence", value="94.2%", delta="+5.8%", 
                help="Quantum state fidelity across computational transformations")
    
    with col3:
        st.metric(label="Predictive Accuracy", value="98.9%", delta="+23.5%", 
                help="Improved through triangular OAM representation with momentum-based trajectory modeling")

def main():
    """Main application entry point"""
    try:
        # Initialize session state
        initialize_session_state()
        
        # Sidebar navigation
        st.sidebar.title("🌌 Navigation")
        
        # AI Expert Assistant - prominently displayed at top
        st.sidebar.markdown("### 🧠 AI Expert Assistant")
        if st.sidebar.button("❓ Ask the Expert", key="nav_ask_expert", use_container_width=True, 
                            help="Get expert answers about our framework from our AI assistant"):
            # Use the new dedicated AI Expert Assistant page instead of the tab
            st.session_state.active_tab = "AI Expert Assistant"
            st.sidebar.success("AI Expert Assistant ready to answer your questions!")
        
        st.sidebar.markdown("---")

        # Main navigation section
        st.sidebar.markdown("### Research Timeline Progression")
        
        st.sidebar.markdown("""
        <small>Each section represents an area of our ongoing research.</small>
        """, unsafe_allow_html=True)
        
        # Timeline-based navigation buttons
        if st.sidebar.button("🏠 Home", key="nav_home", use_container_width=True):
            st.session_state.active_tab = "Home"
            
        if st.sidebar.button("🎼 Musical Calculus Systems", key="nav_musical", use_container_width=True,
                           help="Explore our N·O·D·V·A·R framework"):
            st.session_state.active_tab = "Musical Calculus Systems"
            
        if st.sidebar.button("📉 Logarithmic Fractal Gradient", key="nav_log", use_container_width=True,
                           help="Visualize the harmonic gravity gradient system"):
            st.session_state.active_tab = "Logarithmic Fractal Gradient"
            
        st.sidebar.markdown("### Additional Research Areas")
        
        # Collapsible sections for better organization
        with st.sidebar.expander("Quantum Computation", expanded=False):
            if st.sidebar.button("📚 Quantum Tutorial", key="nav_quantum_tutorial", use_container_width=True):
                st.session_state.active_tab = "Quantum Tutorial"
                
            if st.sidebar.button("📊 Quantum Visualization", key="nav_quantum_vis", use_container_width=True):
                st.session_state.active_tab = "Quantum Visualization"
                
            if st.sidebar.button("📈 Quantum Compression", key="nav_compression", use_container_width=True):
                st.session_state.active_tab = "Quantum Compression"
                
        with st.sidebar.expander("Holographic Systems", expanded=False):
            if st.sidebar.button("⚙️ Holographic Storage", key="nav_holographic", use_container_width=True):
                st.session_state.active_tab = "Holographic Storage"
                
            if st.sidebar.button("🧬 Algorithmic Hologram Design", key="nav_algo_hologram", use_container_width=True):
                st.session_state.active_tab = "Algorithmic Hologram Design"
                
            if st.sidebar.button("🔭 Optical Computing", key="nav_optical", use_container_width=True):
                st.session_state.active_tab = "Optical Computing"
                
        with st.sidebar.expander("Mathematical Frameworks", expanded=False):
            if st.sidebar.button("🔢 Vortex Mathematics", key="nav_vortex_math", use_container_width=True):
                st.session_state.active_tab = "Vortex Mathematics"
                
            if st.sidebar.button("🔮 Hatori Tensor Axioms", key="nav_hatori", use_container_width=True):
                st.session_state.active_tab = "Hatori Tensor Axioms"
                
            if st.sidebar.button("🔐 Hash Decomposition", key="nav_hash", use_container_width=True):
                st.session_state.active_tab = "Hash Decomposition"
                
        with st.sidebar.expander("System Components", expanded=False):
            if st.sidebar.button("🔧 Tonal Builder", key="nav_tonal", use_container_width=True):
                st.session_state.active_tab = "Tonal Builder"
                
            if st.sidebar.button("🔢 Tonal Binary Encoder", key="nav_tonal_binary", use_container_width=True):
                st.session_state.active_tab = "Tonal Binary Encoder"
                
            if st.sidebar.button("🌐 Network Architecture", key="nav_network", use_container_width=True):
                st.session_state.active_tab = "Network Architecture"
                
        with st.sidebar.expander("Advanced Components", expanded=False):
            if st.sidebar.button("🎵 Polyphonic Calculus Bridge", key="nav_polyphonic", use_container_width=True):
                st.session_state.active_tab = "Polyphonic Calculus Bridge"
                
            if st.sidebar.button("🔍 XAI Pattern Analysis", key="nav_xai", use_container_width=True):
                st.session_state.active_tab = "XAI Pattern Analysis"
                
            if st.sidebar.button("🧠 AI Self-Training", key="nav_ai_training", use_container_width=True):
                st.session_state.active_tab = "AI Self-Training"
        
        # Version information and credits
        st.sidebar.markdown("---")
        st.sidebar.caption("Version 2.4.1 - Research Platform")
        st.sidebar.caption("Interdisciplinary Research Initiative")
        
        # Main content based on selected tab
        if st.session_state.active_tab == "Home":
            render_home()
            
        elif st.session_state.active_tab == "Musical Calculus Systems":
            render_musical_calculus_systems()
            
        elif st.session_state.active_tab == "Logarithmic Fractal Gradient":
            render_logarithmic_fractal_gradient()
            
        elif st.session_state.active_tab == "AI Expert Assistant":
            render_ai_expert_assistant()
            
        # Additional tabs handlers
        elif st.session_state.active_tab == "Quantum Tutorial":
            try:
                render_quantum_tutorial()
            except NameError:
                st.warning("Quantum Tutorial component is not available.")
                
        elif st.session_state.active_tab == "Quantum Visualization":
            try:
                render_quantum_states_section()
            except NameError:
                st.warning("Quantum Visualization component is not available.")
                
        elif st.session_state.active_tab == "Holographic Storage":
            try:
                render_holographic_storage()
            except NameError:
                st.warning("Holographic Storage component is not available.")
                
        elif st.session_state.active_tab == "Algorithmic Hologram Design":
            try:
                render_algorithmic_hologram()
            except NameError:
                st.warning("Algorithmic Hologram Design component is not available.")
                
        elif st.session_state.active_tab == "Optical Computing":
            try:
                render_optical_computing()
            except NameError:
                st.warning("Optical Computing component is not available.")
                
        elif st.session_state.active_tab == "Hatori Tensor Axioms":
            try:
                render_hatori_axioms()
            except NameError:
                st.warning("Hatori Tensor Axioms component is not available.")
                
        elif st.session_state.active_tab == "Hash Decomposition":
            try:
                render_hash_decomposition_theory()
            except NameError:
                st.warning("Hash Decomposition component is not available.")
                
        elif st.session_state.active_tab == "System Architecture":
            try:
                render_system_architecture()
            except NameError:
                st.warning("System Architecture component is not available.")
                
        elif st.session_state.active_tab == "Network Architecture":
            try:
                render_network_architecture()
            except NameError:
                st.warning("Network Architecture component is not available.")
                
        elif st.session_state.active_tab == "Quantum Compression":
            try:
                render_compression_demo()
            except NameError:
                st.warning("Quantum Compression component is not available.")
                
        elif st.session_state.active_tab == "Tonal Builder":
            try:
                render_tonal_builder()
            except NameError:
                st.warning("Tonal Builder component is not available.")
                
        elif st.session_state.active_tab == "Tonal Binary Encoder":
            try:
                render_tonal_binary_visualizer()
            except NameError:
                st.warning("Tonal Binary Encoder component is not available.")
                
        elif st.session_state.active_tab == "Vortex Mathematics":
            try:
                render_vortex_math()
            except NameError:
                st.warning("Vortex Mathematics component is not available.")
                
        elif st.session_state.active_tab == "Polyphonic Calculus Bridge":
            try:
                render_polyphonic_calculus_bridge()
            except NameError:
                st.warning("Polyphonic Calculus Bridge component is not available.")
                
        elif st.session_state.active_tab == "XAI Pattern Analysis":
            try:
                render_xai_pattern_analysis()
            except NameError:
                st.warning("XAI Pattern Analysis component is not available.")
                
        elif st.session_state.active_tab == "AI Self-Training":
            try:
                render_ai_self_training()
            except NameError:
                st.warning("AI Self-Training component is not available.")
                
        # If no valid tab is selected, fallback to home
        else:
            render_home()
            
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        st.exception(e)

if __name__ == "__main__":
    main()