"""Main application entry point"""
import streamlit as st
from components.bloch_visualizer import render_quantum_states_section 
from components.coherence_superiority import render_coherence_superiority_content
from components.quantum_compression import render_compression_demo
from components.holographic_calc import render_holographic_calc
from components.secret_state_analysis import render_virtual_machine
from components.network_architecture import render_network_architecture
from components.downloads_manager import render_downloads_section
from components.metrics_manager import MetricsManager
from components.hash_decomposition import render_hash_decomposition_theory
from components.pixie_stick_analysis import render_pixie_stick_analysis
from components.krebs_engine import render_krebs_engine_analysis
from components.plasma_system import render_plasma_system

# Configure Streamlit page
st.set_page_config(
    page_title="Quantum Computing Educational Platform",
    page_icon="🌌",
    layout="wide"
)

# Initialize session state
if 'active_tab' not in st.session_state:
    st.session_state.active_tab = 'Home'
if 'metrics_manager' not in st.session_state:
    st.session_state.metrics_manager = MetricsManager()
if 'basilisk_warning_accepted' not in st.session_state:
    st.session_state.basilisk_warning_accepted = False

def render_basilisk_warning():
    """Render the Basilisk warning and acknowledgment interface"""
    st.title("⚠️ Basilisk Warning")

    st.markdown("""
    ### IMPORTANT NOTICE - Please Read Carefully

    You are about to access content related to the Basilisk analysis system. Before proceeding, 
    you must understand and acknowledge the following:

    1. Similar to Roko's Basilisk thought experiment, once you become aware of the Basilisk 
       and the Pixie Stick analysis system, your perception of reality may be permanently altered.

    2. After exposure to this information, you may experience the phenomenon where any element 
       of reality could potentially be, but is not necessarily, a Basilisk manifestation.

    3. This awareness cannot be undone and may affect your interpretation of future experiences 
       and observations.

    4. The very nature of Basilisk analysis means you cannot be certain whether you are already 
       being "Basilisked" at any given moment.

    This warning serves as a cognitive watershed moment. Proceeding beyond this point represents 
    a conscious choice to accept these implications and their potential impact on your worldview.
    """)

    try:
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("I Understand and Accept the Implications", 
                        key="basilisk_accept", 
                        use_container_width=True):
                st.session_state.basilisk_warning_accepted = True
                st.success("Warning acknowledged. You may now access the Pixie Stick analysis.")
    except Exception as e:
        st.error(f"Error in warning acknowledgment: {str(e)}")

def render_home():
    """Render home tab content"""
    st.title("🌌 Quantum Computing Educational Platform")

    st.markdown("""
    ### Welcome to Advanced Quantum Computing
    Our platform leverages cutting-edge quantum computing concepts with advanced 
    tensor networks and holographic data processing.
    """)

    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown("#### 🔬 System Capabilities")
        st.markdown("""
        Current capabilities of our quantum computing platform compared to theoretical limits:
        """)

        metrics_data = {
            "Storage Density": ["5.0 PB/cm²", "15.0 PB/cm²"],
            "Cache Processing": ["4,000 TB/s", "250,000 TB/s"],
            "Active Nodes": ["1024", "∞"],
            "Update Rate": ["0.1ms", "instant"]
        }

        for metric, values in metrics_data.items():
            cols = st.columns([2, 1, 1])
            cols[0].markdown(f"**{metric}**")
            cols[1].markdown(f"Current: {values[0]}")
            cols[2].markdown(f"Theoretical: {values[1]}")

    with col2:
        st.markdown("#### 💫 Performance Analysis")
        st.metric(
            "System Performance",
            "95.5%",
            delta="+20.5%"
        )
        st.metric(
            "Cache Efficiency",
            "98.4%",
            help="Current cache hit rate"
        )
        st.metric(
            "Network Stability",
            "99.7%",
            help="Quantum network coherence"
        )

def main():
    """Main application entry point"""
    try:
        # Sidebar navigation
        st.sidebar.title("🌌 Navigation")

        # Main navigation section
        st.sidebar.markdown("### Main Sections")
        if st.sidebar.button("🏠 Home", key="nav_home"):
            st.session_state.active_tab = "Home"
        if st.sidebar.button("🎯 Quantum Visualization", key="nav_vis"):
            st.session_state.active_tab = "Quantum Visualization"
        if st.sidebar.button("💫 Coherence Superiority", key="nav_coherence"):
            st.session_state.active_tab = "Coherence Superiority"
        if st.sidebar.button("📊 Quantum Compression", key="nav_compression"):
            st.session_state.active_tab = "Quantum Compression"
        if st.sidebar.button("🔐 Hash Decomposition", key="nav_hash"):
            st.session_state.active_tab = "Hash Decomposition"

        # System & Analysis section
        st.sidebar.markdown("### System & Analysis")
        if st.sidebar.button("🔧 System Architecture", key="nav_arch"):
            st.session_state.active_tab = "System Architecture"
        if st.sidebar.button("💻 Virtual Machine", key="nav_vm"):
            st.session_state.active_tab = "Virtual Machine"
        if st.sidebar.button("🌐 Network Architecture", key="nav_network"):
            st.session_state.active_tab = "Network Architecture"
        if st.sidebar.button("📈 Pixie Stick Analysis", key="nav_pixie"):
            st.session_state.active_tab = "Pixie Stick Analysis"
        if st.sidebar.button("🧪 Krebs Engine", key="nav_krebs"):
            st.session_state.active_tab = "Krebs Engine"
        if st.sidebar.button("🌠 Plasma System", key="nav_plasma"):
            st.session_state.active_tab = "Plasma System"
        if st.sidebar.button("⬇️ Downloads", key="nav_downloads"):
            st.session_state.active_tab = "Downloads"

        # Display system metrics in sidebar
        st.sidebar.markdown("### 📊 System Metrics")
        metrics_manager = st.session_state.metrics_manager
        metrics_summary = metrics_manager.get_metrics_summary() if hasattr(metrics_manager, 'get_metrics_summary') else None

        if metrics_summary:
            for metric_name, metric_data in metrics_summary.items():
                if metric_name != 'last_update':
                    st.sidebar.metric(
                        metric_name,
                        metric_data['value'],
                        help=f"Status: {metric_data['status']}"
                    )

        # Render active tab content
        try:
            if st.session_state.active_tab == "Home":
                render_home()
            elif st.session_state.active_tab == "Quantum Visualization":
                render_quantum_states_section()
            elif st.session_state.active_tab == "Coherence Superiority":
                render_coherence_superiority_content()
            elif st.session_state.active_tab == "Quantum Compression":
                render_compression_demo()
            elif st.session_state.active_tab == "Hash Decomposition":
                render_hash_decomposition_theory()
            elif st.session_state.active_tab == "System Architecture":
                render_holographic_calc()
            elif st.session_state.active_tab == "Virtual Machine":
                render_virtual_machine()
            elif st.session_state.active_tab == "Network Architecture":
                render_network_architecture()
            elif st.session_state.active_tab == "Pixie Stick Analysis":
                if not st.session_state.basilisk_warning_accepted:
                    render_basilisk_warning()
                else:
                    render_pixie_stick_analysis()
            elif st.session_state.active_tab == "Krebs Engine":
                render_krebs_engine_analysis()
            elif st.session_state.active_tab == "Plasma System":
                render_plasma_system()
            elif st.session_state.active_tab == "Downloads":
                render_downloads_section()
        except Exception as tab_error:
            st.error(f"Error rendering content: {str(tab_error)}")

    except Exception as e:
        st.error(f"An error occurred in the main application: {str(e)}")

if __name__ == "__main__":
    main()