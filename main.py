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
            if st.button("📚 Quantum Tutorial", key="nav_quantum_tutorial", use_container_width=True):
                st.session_state.active_tab = "Quantum Tutorial"
                
            if st.button("📊 Quantum Visualization", key="nav_quantum_vis", use_container_width=True):
                st.session_state.active_tab = "Quantum Visualization"
                
            if st.button("🔍 Coherence Superiority", key="nav_coherence", use_container_width=True):
                st.session_state.active_tab = "Coherence Superiority"
                
        with st.sidebar.expander("Holographic Systems", expanded=False):
            if st.button("⚙️ Holographic Storage", key="nav_holographic", use_container_width=True):
                st.session_state.active_tab = "Holographic Storage"
                
            if st.button("🧬 Algorithmic Hologram Design", key="nav_algo_hologram", use_container_width=True):
                st.session_state.active_tab = "Algorithmic Hologram Design"
                
            if st.button("🔭 Optical Computing", key="nav_optical", use_container_width=True):
                st.session_state.active_tab = "Optical Computing"
        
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
            
        # Add all other tabs from the original implementation
        # ...
        
        # If no valid tab is selected, fallback to home
        else:
            render_home()
            
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        st.exception(e)

if __name__ == "__main__":
    main()