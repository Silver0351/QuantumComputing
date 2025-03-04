"""Standardized layout template for quantum computing platform"""
import streamlit as st
import logging
from typing import Callable, Dict, Any, Optional
from .tab_state_manager import tab_state_manager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def render_page_layout(
    tab_name: str,
    content_function: Callable,
    metrics: Optional[Dict[str, Any]] = None,
    show_header: bool = True  # Add control for header visibility
):
    """
    Render a page with standardized layout

    Args:
        tab_name: Name of the current tab
        content_function: Function that renders the main content
        metrics: Optional performance metrics to display
        show_header: Whether to show the header (title and metrics)
    """
    logger.info(f"Rendering layout for tab: {tab_name}")

    # Get tab state for quantum parameters
    tab_state = tab_state_manager.get_tab_state(tab_name)

    # Standard header with quantum parameters if available and header is enabled
    if show_header:
        if tab_state:
            cols = st.columns([2, 1])
            with cols[0]:
                st.title(f"{get_tab_icon(tab_name)} {tab_name}")
            with cols[1]:
                st.metric(
                    "Quantum Coherence", 
                    f"{tab_state.get('amplitude', 0.95):.2%}",
                    help="Current quantum state coherence"
                )
        else:
            st.title(f"{get_tab_icon(tab_name)} {tab_name}")

    # Create main layout with sidebar metrics
    left_col, main_col = st.columns([1, 3])

    with left_col:
        # Standard metrics panel
        st.markdown("### 📊 System Status")
        if metrics and metrics.get('current_metrics'):
            curr_metrics = metrics['current_metrics']
            st.metric(
                "System Load", 
                f"{curr_metrics['tensor_load']:.1f}%",
                help="Current system processing load"
            )
            st.metric(
                "Cache Efficiency",
                curr_metrics['cache_hits'],
                help="Cache hit rate"
            )
            st.metric(
                "Network Stability",
                curr_metrics['network_stability'],
                help="Quantum network coherence"
            )

        # Additional controls section
        st.markdown("### 🎮 Controls")
        render_tab_specific_controls(tab_name)
        st.markdown("---")

    with main_col:
        # Main content area
        try:
            content_function()
        except Exception as e:
            logger.error(f"Error rendering content for {tab_name}: {str(e)}")
            st.error("An error occurred while rendering the content. Please try reloading the page.")

    # Standard footer
    st.markdown("---")
    st.markdown(
        "*Quantum Computing Educational Platform - "
        "Advanced State Analysis*"
    )

def get_tab_icon(tab_name: str) -> str:
    """Get the icon for a specific tab"""
    icon_map = {
        "Home": "🏠",
        "Coherence Superiority": "🌟",
        "Quantum Visualization": "📊",
        "Data Processing": "💾", 
        "System Architecture": "🔧",
        "Secret State Analysis": "🔐"
    }
    return icon_map.get(tab_name, "📋")

def render_tab_specific_controls(tab_name: str):
    """Render controls specific to each tab"""
    # Get tab state
    tab_state = tab_state_manager.get_tab_state(tab_name)
    if not tab_state:
        return

    # Common controls
    st.slider(
        "State Amplitude",
        min_value=0.0,
        max_value=1.0,
        value=tab_state.get('amplitude', 0.95),
        key=f"{tab_name}_amplitude",
        help="Adjust quantum state amplitude"
    )

    # Add tab-specific controls here as needed
    if tab_name == "Quantum Visualization":
        st.selectbox(
            "Visualization Mode",
            ["Bloch Sphere", "State Vector", "Density Matrix"],
            key=f"{tab_name}_viz_mode"
        )
    elif tab_name == "Data Processing":
        st.selectbox(
            "Processing Mode",
            ["Compression", "Error Correction", "State Transfer"],
            key=f"{tab_name}_proc_mode"
        )