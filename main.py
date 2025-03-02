import streamlit as st
from components.state_indexer import content_mapper, StateIndexManager
from datetime import datetime
import time
import logging
import numpy as np
from components.bloch_visualizer import render_bloch_network
from components.holographic_calc import render_holographic_calc
from components.quantum_compression import render_compression_demo
import streamlit.components.v1 as components
from components.temporal_library_viz import render_temporal_library_viz

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize state manager
state_manager = StateIndexManager()

def test_overview_content():
    """Test overview content in staging environment"""
    # Test header content
    header_content = {
        'title': '🌟 Quantum Computing Platform',
        'subtitle': 'Advanced Learning Through Holographic Temporal Indexing',
        'intro_text': """
        Welcome to the future of quantum education, where cutting-edge visualization meets 
        intuitive learning. Our revolutionary platform transforms complex quantum concepts 
        into accessible knowledge through our groundbreaking holographic temporal indexing system.
        Experience quantum computing like never before with real-time interaction, adaptive 
        learning paths, and state-of-the-art visualization technology.
        """
    }
    header_key = content_mapper.map_content_section('header', header_content, staging=True)

    # Test overview content
    overview = {
        'title': 'Journey Into Quantum Computing',
        'narrative_intro': """
        Step into a revolutionary approach to quantum computing education. Our platform 
        represents the perfect convergence of cutting-edge visualization technology and 
        advanced learning methodologies.
        """,
        'key_capabilities': [
            {
                'title': '🎯 Interactive Exploration',
                'description': 'Experience hands-on interaction with quantum states and algorithms.'
            },
            {
                'title': '🌌 Holographic Learning',
                'description': 'Visualize quantum concepts through our unique spatial-temporal interface.'
            }
        ],
        'learning_journey': {
            'title': '📚 Your Learning Journey',
            'description': 'Begin your quantum computing journey with our curated content.',
            'benefits': [
                'Master quantum mechanics through interactive demonstrations',
                'Develop practical skills in quantum circuit design',
                'Learn advanced quantum algorithms'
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

        # Display content sections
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

    except Exception as e:
        with status_container:
            logger.error(f"Error rendering content: {str(e)}")
            st.error(f"❌ Error rendering content: {str(e)}")

def render_overview():
    st.title("Overview")
    st.write("This is the overview section.")

def render_benchmarks():
    st.title("Benchmarks")
    st.write("This is the benchmarks section.")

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
        render_overview()
    elif st.session_state.current_page == 'secret':
        render_secret_app()
    elif st.session_state.current_page == 'temporal':
        render_temporal_library_viz()

if __name__ == "__main__":
    main()