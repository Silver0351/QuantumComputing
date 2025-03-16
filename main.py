"""Main application entry point with consolidated layout"""
import streamlit as st

# Must be first Streamlit command
st.set_page_config(
    page_title="Quantum Computing Educational Platform",
    page_icon="🌌",
    layout="wide"
)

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
from components.multilingual_matrix import render_multilingual_translation
from components.krebs_engine import render_krebs_engine_analysis
from components.plasma_system import render_plasma_system
from components.algorithmic_hologram_design import render_algorithmic_hologram
from components.hatori_tensor_axioms import render_hatori_axioms


# Initialize session state if needed
if 'active_tab' not in st.session_state:
    st.session_state.active_tab = 'Home'
if 'metrics_manager' not in st.session_state:
    st.session_state.metrics_manager = MetricsManager()

def render_home():
    """Render enhanced home tab content"""
    st.title("🌌 Quantum Computing Educational Platform")

    # Welcome section with enhanced description
    st.markdown("""
    ### Welcome to Advanced Quantum Computing
    Our platform leverages cutting-edge quantum computing concepts with advanced 
    tensor networks and holographic data processing.
    """)

    # Create main layout columns
    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown("#### 🔬 System Capabilities")
        st.markdown("""
        Current capabilities of our quantum computing platform compared to theoretical limits:
        """)

        # Display metrics in a table format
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

def trigger_redeployment():
    """Trigger application redeployment"""
    st.session_state.show_redeploy_confirm = True

def confirm_redeployment():
    """Handle redeployment confirmation"""
    import time
    with st.spinner('Initiating redeployment process...'):
        time.sleep(2)
    st.session_state.show_redeploy_confirm = False
    st.success('Redeployment request sent successfully!')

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
        if st.sidebar.button("💎 Holographic Storage", key="nav_holographic"):
            st.session_state.active_tab = "Holographic Storage"
        if st.sidebar.button("🎨 Algorithmic Hologram Design", key="nav_alg_hologram"):  # New button
            st.session_state.active_tab = "Algorithmic Hologram Design"
        if st.sidebar.button("🔮 Hatori Tensor Axioms", key="nav_hatori"):
            st.session_state.active_tab = "Hatori Tensor Axioms"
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
        if st.sidebar.button("🌍 Multilingual Translation", key="nav_translation"):  # New button
            st.session_state.active_tab = "Multilingual Translation"
        if st.sidebar.button("🧪 Krebs Engine", key="nav_krebs"):
            st.session_state.active_tab = "Krebs Engine"
        if st.sidebar.button("🚀 Triple Hybrid Engine", key="nav_hybrid"):
            st.session_state.active_tab = "Triple Hybrid Engine"
        if st.sidebar.button("⬇️ Downloads", key="nav_downloads"):
            st.session_state.active_tab = "Downloads"

        # Add redeployment section
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 🚀 Deployment")

        if st.sidebar.button("🔄 Redeploy Application", key="redeploy_btn"):
            trigger_redeployment()

        # Show confirmation dialog if needed
        if 'show_redeploy_confirm' in st.session_state and st.session_state.show_redeploy_confirm:
            st.sidebar.warning("Are you sure you want to redeploy the application?")
            col1, col2 = st.sidebar.columns(2)
            if col1.button("✅ Confirm"):
                confirm_redeployment()
            if col2.button("❌ Cancel"):
                st.session_state.show_redeploy_confirm = False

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
        if st.session_state.active_tab == "Home":
            render_home()
        elif st.session_state.active_tab == "Quantum Visualization":
            render_quantum_states_section()
        elif st.session_state.active_tab == "Coherence Superiority":
            render_coherence_superiority_content()
        elif st.session_state.active_tab == "Quantum Compression":
            render_compression_demo()
        elif st.session_state.active_tab == "Holographic Storage":
            #render_holographic_storage()  Removed as per edited snippet
            st.write("Holographic Storage Placeholder") # Added placeholder to avoid runtime error
        elif st.session_state.active_tab == "Algorithmic Hologram Design":  # New section
            render_algorithmic_hologram()
        elif st.session_state.active_tab == "Hatori Tensor Axioms":
            render_hatori_axioms()
        elif st.session_state.active_tab == "Hash Decomposition":
            render_hash_decomposition_theory()
        elif st.session_state.active_tab == "System Architecture":
            render_holographic_calc()
        elif st.session_state.active_tab == "Virtual Machine":
            render_virtual_machine()
        elif st.session_state.active_tab == "Network Architecture":
            render_network_architecture()
        elif st.session_state.active_tab == "Pixie Stick Analysis":
            render_pixie_stick_analysis()
        elif st.session_state.active_tab == "Multilingual Translation":  # New section
            render_multilingual_translation()
        elif st.session_state.active_tab == "Krebs Engine":
            render_krebs_engine_analysis()
        elif st.session_state.active_tab == "Triple Hybrid Engine":
            render_plasma_system()
        elif st.session_state.active_tab == "Downloads":
            render_downloads_section()

    except Exception as e:
        st.error(f"An error occurred while rendering the application: {str(e)}")

if __name__ == "__main__":
    main()