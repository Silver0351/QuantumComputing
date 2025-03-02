import streamlit as st
from components.state_indexer import content_mapper
from datetime import datetime
import time
import logging
import numpy as np  # Add numpy import for quantum state calculations

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_overview_content():
    """Test overview content in staging environment"""
    # Test header content
    header_content = {
        'title': '🌟 Quantum Computing Platform',
        'subtitle': 'Advanced Learning Through Holographic Temporal Indexing',
        'intro_text': """
        Step into the future of quantum education, where advanced visualization 
        meets intuitive learning. Our platform bridges the gap between complex 
        quantum concepts and practical understanding through revolutionary 
        holographic temporal indexing.
        """
    }
    header_key = content_mapper.map_content_section('header', header_content, staging=True)

    # Test overview content with richer details
    overview = {
        'title': 'Journey Into Quantum Computing',
        'narrative_intro': """
        Welcome to a revolutionary approach to quantum computing education. 
        Our platform represents the convergence of cutting-edge visualization 
        technology and advanced learning methodologies.
        """,
        'key_capabilities': [
            {
                'title': '🎯 Interactive Exploration',
                'description': 'Experience quantum computing through our advanced visualization system'
            },
            {
                'title': '🌌 Holographic Learning',
                'description': 'Our unique holographic temporal mapping system'
            },
            {
                'title': '🔄 Dynamic Adaptation',
                'description': 'Personalized learning experience'
            }
        ],
        'learning_journey': {
            'title': '📚 Your Learning Journey',
            'description': 'Begin your quantum computing journey with carefully curated content',
            'benefits': [
                'Foundational quantum mechanics principles',
                'Hands-on quantum circuit design',
                'Advanced algorithm implementation',
                'Real-world application exploration'
            ]
        }
    }
    overview_key = content_mapper.map_content_section('overview', overview, staging=True)

    return header_key, overview_key

def render_secret_app():
    """Render the secret application content with temporal indexing"""
    # Create a prominent container for status messages
    status_container = st.empty()

    # Test content in staging first
    header_key, overview_key = test_overview_content()

    # Verify content in staging before promoting to production
    if st.sidebar.button("Promote to Production"):
        with status_container:
            st.info("📤 Starting promotion process...")
            time.sleep(0.5)  # Brief pause to show initial status

            try:
                with st.spinner("🔄 Promoting content to production..."):
                    progress_bar = st.progress(0)

                    # Promote header content
                    logger.info("Starting header content promotion")
                    promotion_success_header = content_mapper.promote_from_staging(header_key)
                    progress_bar.progress(50)
                    time.sleep(1)  # Visual pause for first step

                    # Promote overview content
                    logger.info("Starting overview content promotion")
                    promotion_success_overview = content_mapper.promote_from_staging(overview_key)
                    progress_bar.progress(100)
                    time.sleep(2)  # Longer pause to show completion

                    if promotion_success_header and promotion_success_overview:
                        st.success("✅ Content successfully promoted to production!")
                        st.balloons()  # Add visual celebration
                        time.sleep(5)  # Extended pause to ensure visibility
                        st.rerun()  # Refresh the page
                    else:
                        st.error("❌ Error promoting content to production")
                        time.sleep(3)  # Show error message longer
            except Exception as e:
                st.error(f"❌ Error during promotion: {str(e)}")
                logger.error(f"Promotion error: {str(e)}")
                time.sleep(3)  # Show error message longer
                return

    try:
        # Display content from either staging or production
        header_data = content_mapper.retrieve_content(header_key)
        overview_data = content_mapper.retrieve_content(overview_key)

        if header_data is None or overview_data is None:
            with status_container:
                st.error("❌ Error retrieving content. Please ensure content is available in staging or production.")
            return

        # Display header with safe access
        header_content = header_data.get('content', {})
        st.markdown(f"""
        <div style='text-align: center; padding: 20px 0;'>
            <h1>{header_content.get('title', 'Quantum Computing Platform')}</h1>
            <p style='font-size: 1.2em; color: #666;'>
                {header_content.get('subtitle', 'Advanced Learning Through Holographic Temporal Indexing')}
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.write(header_content.get('intro_text', ''))

        # Environment indicator
        st.sidebar.markdown("### 🔧 Environment Status")
        environment = "Staging" if header_key in content_mapper.staging_space else "Production"
        st.sidebar.info(f"Current Environment: {environment}")

        # Main navigation tabs
        tabs = st.tabs([
            "Overview",
            "Quantum States",
            "System Architecture",
            "Learning Resources",
            "Research Portal"
        ])

        # Overview tab with enhanced content
        with tabs[0]:
            overview_content = overview_data.get('content', {})
            st.header(overview_content.get('title', 'Journey Into Quantum Computing'))
            st.write(overview_content.get('narrative_intro', ''))

            # Display key capabilities with safe access
            for capability in overview_content.get('key_capabilities', []):
                st.subheader(capability.get('title', ''))
                st.write(capability.get('description', ''))
                st.markdown("---")

            # Display learning journey with safe access
            learning_journey = overview_content.get('learning_journey', {})
            st.subheader(learning_journey.get('title', ''))
            st.write(learning_journey.get('description', ''))
            for benefit in learning_journey.get('benefits', []):
                st.markdown(f"- {benefit}")

        # Quantum States tab with interactive content
        with tabs[1]:
            st.header("Quantum States")

            st.markdown("""
            ### Understanding Quantum States

            Quantum states are the foundation of quantum computing. They represent the mathematical 
            description of quantum systems and their properties.

            #### Key Concepts:
            """)

            # Create columns for layout
            col1, col2 = st.columns(2)

            with col1:
                st.markdown("""
                🔸 **Superposition**
                - A quantum state can exist in multiple states simultaneously
                - Represented as a linear combination of basis states
                - Collapses to a classical state upon measurement

                🔸 **Quantum Bits (Qubits)**
                - The fundamental unit of quantum information
                - Can be in state |0⟩, |1⟩, or any superposition
                - Visualized on the Bloch sphere
                """)

            with col2:
                st.markdown("""
                🔸 **Entanglement**
                - Quantum correlation between multiple qubits
                - Einstein's "spooky action at a distance"
                - Key resource for quantum algorithms

                🔸 **Quantum Measurement**
                - Process of observing quantum states
                - Changes the state irreversibly
                - Yields probabilistic outcomes
                """)

            # Interactive demonstration section
            st.markdown("### 🎮 Interactive Demonstrations")

            # Add simple qubit state selector
            st.subheader("Explore Qubit States")
            theta = st.slider("θ (Theta)", 0.0, np.pi, np.pi/2, 0.1,
                                help="Rotation angle from |0⟩ state (polar angle)")
            phi = st.slider("φ (Phi)", 0.0, 2*np.pi, 0.0, 0.1,
                               help="Phase angle (azimuthal angle)")

            # State description
            st.markdown(f"""
            Current quantum state:
            ```
            |ψ⟩ = cos(θ/2)|0⟩ + e^(iφ)sin(θ/2)|1⟩
            ```

            This represents a single qubit state with:
            - Probability of measuring |0⟩: {np.cos(theta/2)**2:.3f}
            - Probability of measuring |1⟩: {np.sin(theta/2)**2:.3f}
            """)

            # Visualization section
            st.markdown("### 📊 Visualizations")
            st.info("""
            The Bloch sphere visualization will be rendered here, showing the current
            state vector based on the selected θ and φ angles.

            - The blue arrow represents the quantum state vector
            - |0⟩ is at the top of the sphere
            - |1⟩ is at the bottom of the sphere
            """)

            # Resources section
            st.markdown("### 📚 Additional Resources")
            st.markdown("""
            - [📖 Quantum Computing Primer](https://quantum-computing.ibm.com/composer/docs/iqx/guide/)
            - [🎥 Video: Understanding Quantum States](https://www.youtube.com/watch?v=ZqF-9kJAyGM)
            - [📑 Research Paper: Quantum State Tomography](https://arxiv.org/abs/quant-ph/0302028)
            """)

        with tabs[2]:
            st.header("System Architecture")
            st.write("Content coming soon...")

        with tabs[3]:
            st.header("Learning Resources")
            st.write("Content coming soon...")

        with tabs[4]:
            st.header("Research Portal")
            st.write("Content coming soon...")

    except Exception as e:
        with status_container:
            logger.error(f"Error rendering content: {str(e)}")
            st.error(f"❌ Error rendering content: {str(e)}")

def main():
    """Main application entry point"""
    st.set_page_config(
        page_title="Quantum Computing Library",
        page_icon="📚",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Initialize navigation state
    if 'current_page' not in st.session_state:
        st.session_state.current_page = 'home'

    # Sidebar navigation
    st.sidebar.title("Navigation")

    # Regular navigation
    if st.sidebar.button("Home"):
        st.session_state.current_page = 'home'

    # Separator
    st.sidebar.markdown("---")

    # Advanced access section
    st.sidebar.markdown("### 🤫 Advanced Access")
    if st.sidebar.button("Secret Application"):
        st.session_state.current_page = 'secret'
    if st.sidebar.button("Temporal Library Architecture"):
        st.session_state.current_page = 'temporal'

    # Render selected page
    if st.session_state.current_page == 'home':
        st.title("Quantum Computing Library")
    elif st.session_state.current_page == 'secret':
        render_secret_app()
    elif st.session_state.current_page == 'temporal':
        st.title("Temporal Library Architecture")
        st.write("Coming soon...")

if __name__ == "__main__":
    main()