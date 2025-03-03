import streamlit as st
import numpy as np
import plotly.graph_objects as go
from .virtual_coherence_manager import CoherenceEnvironmentManager

def run_coherence_demo():
    st.title("Quantum-Inspired Coherence Maintenance Demo")

    # Initialize manager if not in session state
    if 'coherence_manager' not in st.session_state:
        st.session_state.coherence_manager = CoherenceEnvironmentManager(
            coherence_threshold=0.7
        )

    manager = st.session_state.coherence_manager

    # Controls
    st.sidebar.markdown("### Simulation Controls")
    steps = st.sidebar.slider("Number of Steps", 10, 1000, 100)

    if st.sidebar.button("Run Simulation"):
        # Run calculation with automatic coherence maintenance
        results = manager.run_with_coherence_maintenance(steps)

        # Get calculation history
        history = manager.get_calculation_history()
        env_ids, coherence_levels = zip(*history)

        # Plot coherence levels
        fig = go.Figure()

        # Add coherence plot
        fig.add_trace(go.Scatter(
            y=coherence_levels,
            mode='lines',
            name='Coherence Level',
            line=dict(color='blue')
        ))

        # Add threshold line
        fig.add_hline(
            y=manager.coherence_threshold,
            line_dash="dash",
            line_color="red",
            annotation_text="Coherence Threshold"
        )

        # Update layout
        fig.update_layout(
            title="Coherence Level Over Time",
            xaxis_title="Calculation Step",
            yaxis_title="Coherence Level",
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

        # Display environment transitions
        unique_envs = list(dict.fromkeys(env_ids))
        st.markdown("### Environment Transitions")
        st.write(f"Number of environments used: {len(unique_envs)}")

        # Show final permutation matrix
        if results:
            st.markdown("### Final Permutation Matrix")
            st.write(results[-1])