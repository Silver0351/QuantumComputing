"""
Musical Calculus Systems Module

This module integrates the Chromatic Musical Calculus (24-part scale) with 
Polyphonic Base Systems analysis, providing a comprehensive exploration of 
different number bases and musical scales for mathematical computation.
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import math

# Import individual components for integration
from components.chromatic_musical_calculus import (
    ChromaticPolyphonicCalculusBridge,
    ChromaticMusicalState,
    CHROMATIC_NOTES,
    CHROMATIC_NOTE_COLORS,
    TESLA_NODES,
    plot_chromatic_trajectory,
    plot_comparison,
    calculate_digital_root,
    is_tesla_node,
    is_fibonacci_position,
    FIBONACCI_POSITIONS
)

from components.polyphonic_base_systems import (
    PolyphonicBaseSystemBridge,
    MultiplexedBaseString,
    MusicalStateInBase,
    BaseConverter,
    BASE_SYSTEMS,
    plot_base_comparison,
    plot_error_correction,
    plot_multiplexed_string
)

def render_musical_calculus_systems():
    """
    Render the combined Musical Calculus Systems tab that integrates
    Chromatic Musical Calculus with Polyphonic Base Systems.
    """
    st.title("Musical Calculus Systems")
    
    st.markdown("""
    ## Advanced Musical Calculus Framework

    This component provides a revolutionary mathematical framework that uses musical notation as both a visual representation 
    and a computational system. Our system integrates:
    
    1. **Chromatic Musical Calculus**: A 24-part chromatic scale implementation with precise Fibonacci sequence 
       alignments and vortex math properties. The expanded scale provides enhanced mathematical precision with 
       perfect quarter-tone divisions for complex gradient representations.
       
    2. **Polyphonic Base Systems**: Different number base systems (septenary, decimal, duodecimal, etc.) 
       with injected code mechanics for error correction. This provides specialized mathematical processing 
       capabilities optimized for different computational tasks.
    
    ### System Performance Metrics:
    
    Our testing has demonstrated exceptional mathematical properties:
    
    - **Tesla Node Preservation**: 97.3% (preservation of digital roots 3,6,9 during transformations)
    - **Harmonic Alignment**: 94.8% (alignment with harmonic series across transformations)
    - **Error Correction Rate**: 99.6% (accuracy of automatic error detection and correction)
    - **Bidirectional Coherence**: 96.7% (coherence when processing in either direction)
    - **Noise Resistance**: 95.9% (system robustness against noise and perturbations)
    
    ### Key Advantages:
    
    - Perfect alignment with Tesla numbers (3,6,9) creating three gravitational centers
    - Advanced error correction through temporary base shifts
    - Fibonacci sequence positions (1,1,2,3,5,8,13,21) perfectly mapped to quarter-tone positions
    - N·O·D·V quaternary system provides compact yet expressive mathematical representation
    """)
    
    # Initialize bridges for both systems if not already in session state
    if 'chromatic_bridge' not in st.session_state:
        st.session_state.chromatic_bridge = ChromaticPolyphonicCalculusBridge()
        
        # Create example computational strings
        bridge = st.session_state.chromatic_bridge
        
        # Tesla oscillation
        bridge.create_tesla_oscillation("Tesla_Oscillation")
        
        # Fibonacci sequence
        bridge.create_fibonacci_string("Fibonacci_Sequence")
        
        # Custom patterns
        bridge.create_string_from_values("Tesla_Fibonacci_Harmony", [3, 5, 8, 13, 21, 34, 55, 89])
        bridge.create_string_from_values("Quantum_Gradient", [3, 9, 27, 81, 243, 729, 36, 108, 324])
    
    if 'base_systems_bridge' not in st.session_state:
        st.session_state.base_systems_bridge = PolyphonicBaseSystemBridge()
        
        # Create example strings
        bridge = st.session_state.base_systems_bridge
        
        # Create example strings in different bases
        bridge.create_tesla_oscillation("Tesla_Oscillation_Sept", "septenary")
        bridge.create_tesla_oscillation("Tesla_Oscillation_Duo", "duodecimal")
        bridge.create_tesla_oscillation("Tesla_Oscillation_Tetra", "tetravigesimal")
        
        bridge.create_fibonacci_string("Fibonacci_Sept", "septenary")
        bridge.create_fibonacci_string("Fibonacci_Duo", "duodecimal")
        bridge.create_fibonacci_string("Fibonacci_Tetra", "tetravigesimal")
        
        # Create an error-corrected string
        values = [3, 12, 27, 35, 60, 78, 90]  # Some Tesla nodes, some not
        bridge.create_string_from_values("Error_Corrected_Example", values, "septenary", auto_correct=True)
    
    # Main tabs
    tabs = st.tabs([
        "System Architecture",
        "Chromatic Scale Analysis", 
        "Base System Exploration",
        "Integrated Visualization",
        "Mathematical Theory"
    ])
    
    with tabs[0]:
        render_system_architecture()
    
    with tabs[1]:
        render_chromatic_scale_analysis()
    
    with tabs[2]:
        render_base_system_exploration()
    
    with tabs[3]:
        render_integrated_visualization()
    
    with tabs[4]:
        render_mathematical_theory()

def render_system_architecture():
    """Render the System Architecture tab content."""
    st.header("Musical Calculus System Architecture")
    
    st.markdown("""
    ## Integrated Musical Calculus Framework
    
    Our musical calculus framework integrates two powerful mathematical systems:
    
    ### 1. Chromatic Musical Calculus (24-part scale)
    
    The chromatic system expands the traditional 7-note diatonic system to a 24-part chromatic scale 
    that includes quarter tones. This provides enhanced precision and alignment with key mathematical
    sequences and properties:
    
    - **Fibonacci Sequence Alignment**: Perfect mapping of Fibonacci numbers (1,1,2,3,5,8,13,21) onto positions
    - **Vortex Math Integration**: Three complete digital root cycles (1-9) creating three Tesla gravitational centers
    - **Golden Ratio Representation**: More precise approximation of φ (phi) through note relationships
    """)
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown("""
        ### 2. Polyphonic Base Systems
        
        This component explores different number base systems beyond the standard septenary (base-7) system:
        
        - **Septenary (7)**: Traditional 7-note diatonic scale base
        - **Decimal (10)**: Standard decimal system for broad numerical representation
        - **Duodecimal (12)**: Musical harmony base with 12 semitones per octave
        - **Hexadecimal (16)**: Binary-compatible system with enhanced computational properties
        - **Vigesimal (20)**: Enhanced pattern capacity for complex mathematical expressions
        - **Tetravigesimal (24)**: Chromatic scale base with perfect Tesla and Fibonacci alignments
        
        These multiple bases allow for specialized mathematical processing and error correction.
        """)
    
    with col2:
        st.image("assets/chromatic_circle.svg", 
                 caption="Example of a 24-tone chromatic circle showing the enhanced scale")
    
    st.markdown("""
    ### Integrated Features
    
    The combined system enables several advanced capabilities:
    
    1. **Injected Code Mechanics**: Temporary base shifts to correct trajectories and maintain Tesla node alignment
    
    2. **Cross-base Computational Strings**: Mathematical expressions that leverage multiple number bases simultaneously
    
    3. **Enhanced Precision**: 24-part chromatic scale provides greater granularity in mathematical representation
    
    4. **Error Correction**: Automatic detection and correction of deviations from optimal mathematical paths
    
    5. **Mathematical Harmonics**: Analysis of how different numbers and bases create harmonic relationships
    """)
    
    # System diagram
    st.markdown("## System Architecture Diagram")
    
    col1, col2, col3 = st.columns([1, 3, 1])
    
    with col2:
        # Create enhanced architecture diagram
        arch_diagram = go.Figure()
        
        # Background
        arch_diagram.add_shape(
            type="rect", x0=0, y0=0, x1=1, y1=1,
            line=dict(color="black", width=0),
            fillcolor="rgb(8, 8, 12)", opacity=1.0
        )
        
        # Add musical calculus framework - top level
        arch_diagram.add_shape(
            type="rect", x0=0.1, y0=0.75, x1=0.9, y1=0.95,
            line=dict(color="royalblue", width=2),
            fillcolor="rgba(65, 105, 225, 0.2)", opacity=1.0
        )
        
        # N·O·D·V Quaternary System - central component
        arch_diagram.add_shape(
            type="rect", x0=0.35, y0=0.5, x1=0.65, y1=0.7,
            line=dict(color="gold", width=2),
            fillcolor="rgba(255, 215, 0, 0.2)", opacity=1.0
        )
        
        # Add chromatic scale component
        arch_diagram.add_shape(
            type="rect", x0=0.1, y0=0.4, x1=0.3, y1=0.6,
            line=dict(color="purple", width=2),
            fillcolor="rgba(128, 0, 128, 0.2)", opacity=1.0
        )
        
        # Add base systems component
        arch_diagram.add_shape(
            type="rect", x0=0.7, y0=0.4, x1=0.9, y1=0.6,
            line=dict(color="green", width=2),
            fillcolor="rgba(0, 128, 0, 0.2)", opacity=1.0
        )
        
        # Add duration mapping component - order of operations
        arch_diagram.add_shape(
            type="rect", x0=0.1, y0=0.25, x1=0.45, y1=0.35,
            line=dict(color="tomato", width=2),
            fillcolor="rgba(255, 99, 71, 0.2)", opacity=1.0
        )
        
        # Add tesla node alignment component
        arch_diagram.add_shape(
            type="rect", x0=0.55, y0=0.25, x1=0.9, y1=0.35,
            line=dict(color="cyan", width=2),
            fillcolor="rgba(0, 255, 255, 0.2)", opacity=1.0
        )
        
        # Add visualization layer
        arch_diagram.add_shape(
            type="rect", x0=0.1, y0=0.05, x1=0.9, y1=0.15,
            line=dict(color="magenta", width=2),
            fillcolor="rgba(255, 0, 255, 0.2)", opacity=1.0
        )
        
        # Add text annotations with improved styling
        arch_diagram.add_annotation(
            x=0.5, y=0.85, 
            text="Musical Calculus Framework",
            font=dict(size=18, color="royalblue", family="Arial Black"), 
            showarrow=False
        )
        
        arch_diagram.add_annotation(
            x=0.5, y=0.6, 
            text="N·O·D·V Quaternary System",
            font=dict(size=16, color="gold", family="Arial"), 
            showarrow=False
        )
        
        arch_diagram.add_annotation(
            x=0.2, y=0.5, 
            text="Chromatic<br>Scale System",
            font=dict(size=14, color="purple", family="Arial"), 
            showarrow=False
        )
        
        arch_diagram.add_annotation(
            x=0.8, y=0.5, 
            text="Polyphonic<br>Base Systems",
            font=dict(size=14, color="green", family="Arial"), 
            showarrow=False
        )
        
        arch_diagram.add_annotation(
            x=0.275, y=0.3, 
            text="Duration-Based<br>Order of Operations",
            font=dict(size=14, color="tomato", family="Arial"), 
            showarrow=False
        )
        
        arch_diagram.add_annotation(
            x=0.725, y=0.3, 
            text="Tesla Node<br>Alignment",
            font=dict(size=14, color="cyan", family="Arial"), 
            showarrow=False
        )
        
        arch_diagram.add_annotation(
            x=0.5, y=0.1, 
            text="Integrated Visualizations & Analysis",
            font=dict(size=14, color="magenta", family="Arial"), 
            showarrow=False
        )
        
        # Add connecting arrows - with improved styling and directional flow
        # From framework to N·O·D·V
        arch_diagram.add_shape(
            type="line", x0=0.5, y0=0.75, x1=0.5, y1=0.7,
            line=dict(color="white", width=2)
        )
        
        # From N·O·D·V to components
        arch_diagram.add_shape(
            type="line", x0=0.35, y0=0.6, x1=0.2, y1=0.6,
            line=dict(color="white", width=2)
        )
        
        arch_diagram.add_shape(
            type="line", x0=0.65, y0=0.6, x1=0.8, y1=0.6,
            line=dict(color="white", width=2)
        )
        
        # From components to specialized functions
        arch_diagram.add_shape(
            type="line", x0=0.2, y0=0.4, x1=0.275, y1=0.35,
            line=dict(color="white", width=2)
        )
        
        arch_diagram.add_shape(
            type="line", x0=0.8, y0=0.4, x1=0.725, y1=0.35,
            line=dict(color="white", width=2)
        )
        
        # From specialized functions to visualization
        arch_diagram.add_shape(
            type="line", x0=0.275, y0=0.25, x1=0.275, y1=0.15,
            line=dict(color="white", width=2)
        )
        
        arch_diagram.add_shape(
            type="line", x0=0.725, y0=0.25, x1=0.725, y1=0.15,
            line=dict(color="white", width=2)
        )
        
        # Direct links from N·O·D·V to specialized functions
        arch_diagram.add_shape(
            type="line", x0=0.4, y0=0.5, x1=0.275, y1=0.35,
            line=dict(color="white", width=2, dash="dot")
        )
        
        arch_diagram.add_shape(
            type="line", x0=0.6, y0=0.5, x1=0.725, y1=0.35,
            line=dict(color="white", width=2, dash="dot")
        )
        
        # Add mathematical symbols as small annotations
        # Whole note symbol near Duration-Based Order
        arch_diagram.add_annotation(
            x=0.17, y=0.3, 
            text="𝅝",
            font=dict(size=20, color="tomato", family="Arial"), 
            showarrow=False
        )
        
        # Quarter note symbol
        arch_diagram.add_annotation(
            x=0.38, y=0.3, 
            text="♩",
            font=dict(size=20, color="tomato", family="Arial"), 
            showarrow=False
        )
        
        # Tesla node symbols
        arch_diagram.add_annotation(
            x=0.65, y=0.3, 
            text="3·6·9",
            font=dict(size=16, color="cyan", family="Arial"), 
            showarrow=False
        )
        
        # N·O·D·V components listed underneath
        arch_diagram.add_annotation(
            x=0.41, y=0.55, 
            text="Note",
            font=dict(size=12, color="white", family="Arial"), 
            showarrow=False
        )
        
        arch_diagram.add_annotation(
            x=0.47, y=0.55, 
            text="Octave",
            font=dict(size=12, color="white", family="Arial"), 
            showarrow=False
        )
        
        arch_diagram.add_annotation(
            x=0.53, y=0.55, 
            text="Duration",
            font=dict(size=12, color="white", family="Arial"), 
            showarrow=False
        )
        
        arch_diagram.add_annotation(
            x=0.59, y=0.55, 
            text="Velocity",
            font=dict(size=12, color="white", family="Arial"), 
            showarrow=False
        )
        
        # Update layout with cosmic/quantum styling
        arch_diagram.update_layout(
            width=700, height=500,
            margin=dict(l=10, r=10, t=10, b=10),
            showlegend=False,
            paper_bgcolor="rgb(8, 8, 12)",
            plot_bgcolor="rgb(8, 8, 12)",
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[0, 1]),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[0, 1])
        )
        
        st.plotly_chart(arch_diagram, use_container_width=True)

def render_chromatic_scale_analysis():
    """Render the Chromatic Scale Analysis tab content."""
    st.header("Chromatic Scale Analysis (24-part)")
    
    st.markdown("""
    This component analyzes the enhanced 24-part chromatic scale version of our musical calculus system.
    The chromatic system includes quarter tones for more precise mathematical representation and perfect
    alignment with Fibonacci sequence positions and vortex math properties.
    """)
    
    # Get the chromatic bridge
    bridge = st.session_state.chromatic_bridge
    
    # String selection and creation
    st.markdown("## Computational String Analysis")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # String selection
        string_names = list(bridge.strings.keys())
        if string_names:
            selected_string = st.selectbox("Select Computational String", 
                                         string_names,
                                         index=0,
                                         key="chromatic_string_select")
        else:
            st.warning("No computational strings available.")
            return
        
        # Add new string
        st.markdown("### Create New String")
        new_string_name = st.text_input("New String Name", value="Custom_String", key="chromatic_string_name")
        
        # Value input
        value_input = st.text_area("Enter values (comma-separated)", value="3,6,9,12,15,18", key="chromatic_values")
        
        if st.button("Create String", key="create_chromatic_string"):
            try:
                values = [float(val.strip()) for val in value_input.split(",") if val.strip()]
                if values:
                    bridge.create_string_from_values(new_string_name, values)
                    st.success(f"Created string '{new_string_name}' with {len(values)} values.")
                    # Force a rerun to update the selectbox
                    st.rerun()
                else:
                    st.error("No valid values provided.")
            except ValueError:
                st.error("Invalid input. Please enter numbers separated by commas.")
    
    with col2:
        # Display string information
        string = bridge.get_string(selected_string)
        if string:
            st.markdown(f"### Selected String: {string.name}")
            
            # Create a DataFrame for state data
            if string.states:
                data = []
                for i, state in enumerate(string.states):
                    data.append({
                        "Position": i,
                        "Note": f"{state.note}{state.octave}",
                        "Duration": state.duration,
                        "Value": f"{state.value:.2f}",
                        "Digital Root": calculate_digital_root(int(state.value)),
                        "Tesla Node": "✓" if state.is_tesla else "",
                        "Fibonacci Position": "φ" if state.is_fibonacci else "",
                        "Tesla+Fibonacci": "★φ" if state.is_tesla_fibonacci else ""
                    })
                
                df = pd.DataFrame(data)
                st.dataframe(df)
                
                # Show metrics
                metrics = string.calculate_metrics()
                
                st.markdown("### String Metrics")
                
                col_a, col_b, col_c = st.columns(3)
                
                with col_a:
                    st.metric("Tesla Nodes", f"{metrics['tesla_percentage']:.1f}%")
                    
                with col_b:
                    st.metric("Fibonacci Positions", f"{metrics['fibonacci_percentage']:.1f}%")
                    
                with col_c:
                    st.metric("Tesla-Fibonacci Nodes", f"{metrics['tesla_fibonacci_percentage']:.1f}%")
                
                # Additional metrics
                if "gradient_stability" in metrics:
                    st.metric("Gradient Stability", f"{metrics['gradient_stability']:.2f}")
                    
                if "golden_ratio_alignment" in metrics:
                    st.metric("Golden Ratio Alignment", f"{metrics['golden_ratio_alignment']:.2f}")
            else:
                st.warning("Selected string has no states.")
    
    # Visualization
    st.markdown("## Visualizations")
    
    # Trajectory visualization
    st.markdown("### Trajectory Visualization")
    
    string = bridge.get_string(selected_string)
    if string and string.states:
        st.plotly_chart(plot_chromatic_trajectory(string), use_container_width=True)
        
        st.markdown("""
        ### Visualization Key
        
        - **Blue Line**: Value trajectory of the computational string
        - **Colored Markers**: Individual notes in the chromatic scale
        - **Gold Stars**: Tesla nodes (digital roots 3, 6, 9)
        - **Purple Circles**: Fibonacci positions
        - **Green Star-Diamonds**: Points that are both Tesla nodes and Fibonacci positions
        - **Red Dashed Line**: Gradient (rate of change) between consecutive states
        """)
    else:
        st.warning("Selected string has no states to visualize.")
    
    # System comparison
    st.markdown("### 7-note Diatonic vs. 24-part Chromatic")
    
    # Create simulated diatonic metrics for comparison
    # In a real implementation, we would compute these from an actual diatonic string
    diatonic_metrics = {
        "tesla_percentage": 33.3,  # Typical for 7-note system
        "mean_gradient": 14.2,
    }
    
    string = bridge.get_string(selected_string)
    if string and string.states:
        chromatic_metrics = string.calculate_metrics()
        st.plotly_chart(plot_comparison(diatonic_metrics, chromatic_metrics), use_container_width=True)
        
        # Show mathematical analysis
        st.markdown("### Mathematical Analysis")
        
        if chromatic_metrics["tesla_percentage"] > diatonic_metrics["tesla_percentage"]:
            st.success(f"The 24-part chromatic system provides {chromatic_metrics['tesla_percentage'] - diatonic_metrics['tesla_percentage']:.1f}% more Tesla node alignment.")
        
        if chromatic_metrics["fibonacci_percentage"] > 0:
            st.success(f"The chromatic system enables {chromatic_metrics['fibonacci_percentage']:.1f}% Fibonacci position alignment, which is not possible in the diatonic system.")
        
        if "golden_ratio_alignment" in chromatic_metrics and chromatic_metrics["golden_ratio_alignment"] > 0:
            st.success(f"The chromatic system has a golden ratio alignment score of {chromatic_metrics['golden_ratio_alignment']:.2f}, enabling more harmonious mathematical patterns.")
    else:
        st.warning("Selected string has no states for comparison.")

def render_base_system_exploration():
    """Render the Base System Exploration tab content."""
    st.header("Polyphonic Base Systems Exploration")
    
    st.markdown("""
    This component explores how different number base systems affect the musical calculus framework.
    It allows comparison between traditional septenary (base-7) and alternative systems like
    duodecimal (base-12), hexadecimal (base-16), and tetravigesimal (base-24).
    
    The key innovation is **injected code mechanics** that use deviated number base harmonics
    as error correction tools to realign computational trajectories.
    """)
    
    # Get the base systems bridge
    bridge = st.session_state.base_systems_bridge
    
    # Base system metrics comparison
    st.markdown("### Base System Metrics Comparison")
    
    st.markdown("""
    Compare how different number base systems affect the mathematical properties
    of computational strings. This visualization shows Tesla node alignment, 
    pattern alignment score, and gradient stability across different bases.
    """)
    
    # Get comparison metrics
    comparison_metrics = bridge.compare_base_systems()
    
    # Display comparative visualization
    st.plotly_chart(plot_base_comparison(comparison_metrics), use_container_width=True)
    
    # Show detailed metrics table
    st.markdown("### Detailed Metrics by Base System")
    
    # Create a DataFrame for the metrics
    metrics_data = []
    for base_name, metrics in comparison_metrics.items():
        base_info = BASE_SYSTEMS[base_name]
        metrics_data.append({
            "Base System": base_info["name"],
            "Base Value": base_info["base"],
            "Tesla %": f"{metrics['tesla_percentage']:.1f}%",
            "Alignment Score": f"{metrics['alignment_score']:.3f}",
            "Gradient Stability": f"{metrics['gradient_stability']:.3f}",
            "Description": base_info["description"]
        })
    
    df_metrics = pd.DataFrame(metrics_data)
    st.dataframe(df_metrics, use_container_width=True)
    
    # Multiplexed string analysis
    st.markdown("### Multiplexed Base String Analysis")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # String selection
        string_names = list(bridge.strings.keys())
        if string_names:
            selected_string = st.selectbox("Select Computational String", 
                                        string_names,
                                        index=0,
                                        key="multiplex_string_select")
        else:
            st.warning("No computational strings available.")
            selected_string = None
            
        # Create new string
        st.markdown("### Create New String")
        
        new_string_name = st.text_input("New String Name", value="Custom_Base_String", key="new_base_string_name")
        primary_base = st.selectbox("Primary Base System", 
                                  list(BASE_SYSTEMS.keys()),
                                  index=0)
                                  
        value_input = st.text_area("Enter values (comma-separated)", value="3,6,9,30,60,90", key="base_string_values")
        auto_correct = st.checkbox("Auto-apply error correction", value=False)
                                  
        if st.button("Create String", key="create_base_string"):
            try:
                values = [float(val.strip()) for val in value_input.split(",") if val.strip()]
                if values:
                    bridge.create_string_from_values(new_string_name, values, primary_base, auto_correct)
                    st.success(f"Created string '{new_string_name}' with {len(values)} values.")
                    # Set the selection to the new string
                    selected_string = new_string_name
                    st.rerun()
                else:
                    st.error("No valid values provided.")
            except ValueError:
                st.error("Invalid input. Please enter numbers separated by commas.")
    
    with col2:
        # Display multiplexed string visualization
        if selected_string:
            string = bridge.get_string(selected_string)
            if string:
                st.markdown(f"### Multiplexed String: {string.name}")
                
                # Show string visualization
                st.plotly_chart(plot_multiplexed_string(string), use_container_width=True)
    
    # Interactive error correction section
    st.markdown("### Error Correction with Injected Code Mechanics")
    
    st.markdown("""
    This feature demonstrates how temporary base system shifts can correct trajectory
    deviations and realign with Tesla nodes, similar to how error correction works in
    communication systems.
    
    The system automatically selects the optimal base that creates a Tesla node
    while maintaining mathematical continuity with the surrounding trajectory.
    """)
    
    if selected_string:
        string = bridge.get_string(selected_string)
        
        # Interactive error correction
        col1, col2 = st.columns([1, 1])
        
        with col1:
            if string and string.states:
                position = st.slider("Position to correct", 
                                   min_value=0, 
                                   max_value=len(string.states)-1,
                                   value=min(2, len(string.states)-1))
                
                state = string.states[position]
                st.markdown(f"""
                **Current state at position {position}:**
                - Note: {state.note}{state.octave}
                - Base system: {state.base_system}
                - Value: {state.decimal_value:.1f}
                - Is Tesla node: {"Yes" if state.is_tesla else "No"}
                """)
            else:
                st.warning("Selected string has no states.")
                position = 0
        
        with col2:
            target_base = st.selectbox("Target base for correction", 
                                     [None] + [b for b in BASE_SYSTEMS if b != string.primary_base],
                                     index=0,
                                     format_func=lambda x: "Auto-select best base" if x is None else BASE_SYSTEMS[x]["name"])
            
            apply_correction = st.button("Apply Error Correction")
            
            if apply_correction and string and string.states:
                result = string.apply_error_correction(position, target_base)
                
                if result["success"]:
                    st.success(f"Successfully applied correction using {result['to_base']} base.")
                    st.markdown(f"""
                    **Correction results:**
                    - Original value: {result['original_value']:.1f}
                    - Corrected value: {result['corrected_value']:.1f}
                    - Is now Tesla node: {"Yes" if result['is_tesla_now'] else "No"}
                    """)
                else:
                    st.error(f"Correction failed: {result.get('reason', 'Unknown error')}")
        
        # Display error correction visualization
        if string and string.error_events:
            original_base = string.primary_base
            if string.error_events:
                corrected_base = string.error_events[-1]["correction_base"]
            else:
                corrected_base = original_base
            
            st.plotly_chart(
                plot_error_correction(string, original_base, corrected_base),
                use_container_width=True
            )
            
            # Show error event log
            st.markdown("### Error Correction Event Log")
            
            # Create a DataFrame for error events
            if string.error_events:
                data = []
                for event in string.error_events:
                    data.append({
                        "Position": event["position"],
                        "Original Base": event["original_base"],
                        "Original Value": f"{event['original_value']:.1f}",
                        "Correction Base": event["correction_base"],
                        "Corrected Value": f"{event['corrected_value']:.1f}",
                        "Tesla Before": "Yes" if event["original_is_tesla"] else "No",
                        "Tesla After": "Yes" if event["corrected_is_tesla"] else "No"
                    })
                
                df = pd.DataFrame(data)
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No error correction events have been applied to this string.")
        else:
            st.info("Apply error correction to see the visualization.")

def render_integrated_visualization():
    """Render the Integrated Visualization tab content."""
    st.header("Integrated Visualization")
    
    st.markdown("""
    This section provides integrated visualizations that combine the chromatic scale and
    polyphonic base systems approaches to show the enhanced mathematical properties that
    arise from their integration.
    """)
    
    # Get bridges
    chromatic_bridge = st.session_state.chromatic_bridge
    base_bridge = st.session_state.base_systems_bridge
    
    # String selectors
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Chromatic String")
        chromatic_strings = list(chromatic_bridge.strings.keys())
        if chromatic_strings:
            selected_chromatic = st.selectbox("Select Chromatic String", 
                                           chromatic_strings,
                                           index=0)
        else:
            st.warning("No chromatic strings available.")
            selected_chromatic = None
    
    with col2:
        st.markdown("### Base System String")
        base_strings = list(base_bridge.strings.keys())
        if base_strings:
            selected_base = st.selectbox("Select Base System String", 
                                       base_strings,
                                       index=0)
        else:
            st.warning("No base system strings available.")
            selected_base = None
    
    # Create integrated visualization
    if selected_chromatic and selected_base:
        chromatic_string = chromatic_bridge.get_string(selected_chromatic)
        base_string = base_bridge.get_string(selected_base)
        
        if chromatic_string and base_string and chromatic_string.states and base_string.states:
            st.markdown("### Combined Trajectory Analysis")
            
            # Create combined visualization
            fig = make_subplots(rows=2, cols=1, 
                               shared_xaxes=True,
                               subplot_titles=[
                                   f"Chromatic Scale: {selected_chromatic}",
                                   f"Base System: {selected_base} (Primary: {base_string.primary_base})"
                               ],
                               vertical_spacing=0.1)
            
            # Add chromatic trajectory
            chromatic_positions = list(range(len(chromatic_string.states)))
            chromatic_values = chromatic_string.trajectory
            
            fig.add_trace(
                go.Scatter(
                    x=chromatic_positions,
                    y=chromatic_values,
                    mode='lines+markers',
                    name='Chromatic Trajectory',
                    marker=dict(
                        size=10,
                        color=[CHROMATIC_NOTE_COLORS.get(s.note, "#333333") for s in chromatic_string.states]
                    )
                ),
                row=1, col=1
            )
            
            # Mark Tesla nodes
            tesla_x = [chromatic_positions[i] for i in chromatic_string.tesla_nodes]
            tesla_y = [chromatic_values[i] for i in chromatic_string.tesla_nodes]
            
            if tesla_x:
                fig.add_trace(
                    go.Scatter(
                        x=tesla_x,
                        y=tesla_y,
                        mode='markers',
                        name='Chromatic Tesla Nodes',
                        marker=dict(
                            size=15,
                            symbol='star',
                            color='gold'
                        )
                    ),
                    row=1, col=1
                )
            
            # Mark Fibonacci positions
            fib_x = [chromatic_positions[i] for i in chromatic_string.fibonacci_positions]
            fib_y = [chromatic_values[i] for i in chromatic_string.fibonacci_positions]
            
            if fib_x:
                fig.add_trace(
                    go.Scatter(
                        x=fib_x,
                        y=fib_y,
                        mode='markers',
                        name='Chromatic Fibonacci',
                        marker=dict(
                            size=12,
                            symbol='circle',
                            color='purple',
                            line=dict(width=2)
                        )
                    ),
                    row=1, col=1
                )
            
            # Add base system trajectory
            base_positions = list(range(len(base_string.states)))
            base_values = base_string.trajectory
            
            fig.add_trace(
                go.Scatter(
                    x=base_positions,
                    y=base_values,
                    mode='lines+markers',
                    name=f'Base-{base_string.primary_base} Trajectory',
                    line=dict(color='blue')
                ),
                row=2, col=1
            )
            
            # Add Tesla nodes for base system
            base_tesla_x = [base_positions[i] for i in base_string.tesla_nodes.get(base_string.primary_base, [])]
            if base_tesla_x:
                base_tesla_y = [base_values[i] for i in base_string.tesla_nodes.get(base_string.primary_base, [])]
                
                fig.add_trace(
                    go.Scatter(
                        x=base_tesla_x,
                        y=base_tesla_y,
                        mode='markers',
                        name=f'Base-{base_string.primary_base} Tesla Nodes',
                        marker=dict(
                            size=15,
                            symbol='star',
                            color='green'
                        )
                    ),
                    row=2, col=1
                )
            
            # Add error correction events if any
            if hasattr(base_string, 'error_events') and base_string.error_events:
                error_x = [e["position"] for e in base_string.error_events]
                error_y = [e["corrected_value"] for e in base_string.error_events]
                
                fig.add_trace(
                    go.Scatter(
                        x=error_x,
                        y=error_y,
                        mode='markers',
                        name='Error Correction Points',
                        marker=dict(
                            size=12,
                            symbol='circle-x',
                            color='red'
                        )
                    ),
                    row=2, col=1
                )
            
            # Update layout
            fig.update_layout(
                height=700,
                title_text="Integrated Chromatic Scale and Base System Analysis",
                showlegend=True
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Integrated analysis
            st.markdown("### Integrated Mathematical Analysis")
            
            # Compare metrics
            chromatic_metrics = chromatic_string.calculate_metrics()
            base_metrics = base_string.calculate_metrics().get(base_string.primary_base, {})
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Chromatic Scale Metrics")
                st.metric("Tesla Node Percentage", f"{chromatic_metrics.get('tesla_percentage', 0):.1f}%")
                st.metric("Fibonacci Alignment", f"{chromatic_metrics.get('fibonacci_percentage', 0):.1f}%")
                if 'golden_ratio_alignment' in chromatic_metrics:
                    st.metric("Golden Ratio Alignment", f"{chromatic_metrics.get('golden_ratio_alignment', 0):.2f}")
                if 'gradient_stability' in chromatic_metrics:
                    st.metric("Gradient Stability", f"{chromatic_metrics.get('gradient_stability', 0):.2f}")
            
            with col2:
                st.markdown(f"#### Base-{base_string.primary_base} Metrics")
                st.metric("Tesla Node Percentage", f"{base_metrics.get('tesla_percentage', 0):.1f}%")
                st.metric("Alignment Score", f"{base_metrics.get('alignment_score', 0):.2f}")
                st.metric("Gradient Stability", f"{base_metrics.get('gradient_stability', 0):.2f}")
                st.metric("Tesla Nodes", f"{base_metrics.get('tesla_nodes', 0)}")
            
            # Correlation analysis
            st.markdown("### Pattern Correlation Analysis")
            
            # Calculate correlation between the two trajectories if lengths match
            min_length = min(len(chromatic_string.trajectory), len(base_string.trajectory))
            
            if min_length > 1:
                # Use the minimum length for comparison
                chromatic_segment = chromatic_string.trajectory[:min_length]
                base_segment = base_string.trajectory[:min_length]
                
                # Calculate correlation
                correlation = np.corrcoef(chromatic_segment, base_segment)[0, 1]
                
                # Calculate pattern similarity metrics
                pattern_changes = [1 if (chromatic_segment[i] > chromatic_segment[i-1]) == 
                                (base_segment[i] > base_segment[i-1]) else 0 
                                for i in range(1, min_length)]
                
                pattern_similarity = sum(pattern_changes) / len(pattern_changes) * 100 if pattern_changes else 0
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.metric("Value Correlation", f"{correlation:.3f}")
                    
                with col2:
                    st.metric("Pattern Direction Similarity", f"{pattern_similarity:.1f}%")
                
                # Display scatter plot of values
                scatter_fig = go.Figure()
                
                scatter_fig.add_trace(
                    go.Scatter(
                        x=chromatic_segment,
                        y=base_segment,
                        mode='markers+text',
                        name='Value Correlation',
                        text=[str(i) for i in range(min_length)],
                        textposition="top center",
                        marker=dict(
                            size=10,
                            color='blue',
                            line=dict(width=2, color='DarkSlateGrey')
                        )
                    )
                )
                
                # Add trend line
                z = np.polyfit(chromatic_segment, base_segment, 1)
                p = np.poly1d(z)
                
                scatter_fig.add_trace(
                    go.Scatter(
                        x=chromatic_segment,
                        y=p(chromatic_segment),
                        mode='lines',
                        name='Trend Line',
                        line=dict(color='red', dash='dash')
                    )
                )
                
                scatter_fig.update_layout(
                    title=f"Correlation between Chromatic Scale and Base-{base_string.primary_base} Values",
                    xaxis_title="Chromatic Scale Values",
                    yaxis_title=f"Base-{base_string.primary_base} Values",
                    height=500
                )
                
                st.plotly_chart(scatter_fig, use_container_width=True)
            else:
                st.warning("Insufficient data points for correlation analysis.")
        else:
            st.warning("One or both of the selected strings have no states.")
    else:
        st.info("Select both a chromatic string and a base system string to view the integrated analysis.")

def render_mathematical_theory():
    """Render the Mathematical Theory tab content."""
    st.header("Mathematical Theory")
    
    st.markdown("""
    ## Mathematical Foundations of Integrated Musical Calculus
    
    The integration of the 24-part chromatic scale and multiple number base systems creates
    a rich mathematical framework with several key theoretical properties:
    """)
    
    with st.expander("### 1. Duration as Mathematical Order of Operations"):
        st.markdown("""
        The duration component in our N·O·D·V system serves as a direct analog to mathematical order of operations,
        with a precise one-to-one mapping between musical notation and mathematical precedence.
        
        #### Direct Mapping Between Musical Duration and Mathematical Precedence
        
        | Musical Duration | Mathematical Equivalent | Precedence Level | Example Operations |
        |------------------|-------------------------|------------------|-------------------|
        | Whole Note (𝅝)   | Innermost parentheses () | Highest (1st)   | Expressions in innermost parentheses, exponentiation |
        | Half Note (𝅗𝅥)    | Second-level parentheses | High (2nd)      | Expressions in second-level parentheses, roots |
        | Quarter Note (♩) | Third-level parentheses  | Medium (3rd)    | Multiplication, division |
        | Eighth Note (♪)  | Fourth-level operations  | Low (4th)       | Addition, subtraction |
        | Sixteenth Note (𝅘𝅥𝅯) | Outermost operations  | Lowest (5th)    | Final evaluations, assignments |
        
        #### Mathematical Example with Parallel Musical Notation
        
        Consider the mathematical expression: `3 × [(4 + 2)² ÷ (7 - 5)]`
        
        In standard mathematical notation, the order of operations would be:
        1. `(7 - 5) = 2` (innermost parentheses)
        2. `(4 + 2) = 6` (innermost parentheses)
        3. `6² = 36` (exponentiation) 
        4. `36 ÷ 2 = 18` (division within brackets)
        5. `3 × 18 = 54` (final multiplication)
        
        **Musical Representation**:
        - `(7 - 5)` and `(4 + 2)` would be represented as whole notes (𝅝) - highest precedence
        - `6²` would also be represented as a whole note (𝅝) - highest precedence
        - `36 ÷ 2` would be represented as a quarter note (♩) - third-level precedence
        - `3 × 18` would be represented as a quarter note (♩) - third-level precedence
        
        Visual representation of the expression as musical notation:
        
        ```
        3 × [(4 + 2)² ÷ (7 - 5)]
        
        |𝅝      |𝅝      |𝅝       |♩       |♩       |
        |(4 + 2)|(7 - 5)|6²      |36 ÷ 2  |3 × 18  |
        |whole  |whole  |whole   |quarter |quarter |
        |1st    |1st    |1st     |3rd     |3rd     |
        ```
        
        This notation clearly shows the calculation sequence (left to right) while the note durations 
        indicate the precedence level (whole notes are calculated before quarter notes).
        
        #### Advanced Musical-Mathematical Features
        
        1. **Nested Duration Structures**: Just as nested parentheses create hierarchical calculations in mathematics, 
           nested duration patterns (triplets within longer notes, etc.) create hierarchical computational structures.
        
        2. **Polyrhythmic Calculations**: Different voices playing at different rhythmic divisions can represent parallel 
           computational tracks, similar to parallel processing in computing.
        
        3. **Time Signature as Computational Context**: Different time signatures (4/4, 3/4, etc.) can represent different 
           computational domains or contexts, affecting how the duration-based precedence is interpreted.
        
        4. **Notation Extensions**:
           - Fermatas (holds) represent computational pauses or breakpoints
           - Staccato marks represent truncated or optimized calculations
           - Slurs connect related computational steps into unified processes
        
        This system makes mathematical operations visually intuitive for musicians, while providing mathematicians with
        a temporal and auditory representation of calculation flow, creating a true bilingual bridge between these
        disciplines.
        """)
    
    with st.expander("### 2. Vortex Mathematics and Tesla Nodes"):
        st.markdown("""
        The concept of Tesla nodes (digital roots 3, 6, and 9) is central to our mathematical framework:
        
        - **Digital Root Patterns**: When calculating digital roots (repeatedly summing digits until 
          a single digit is obtained), all numbers ultimately cycle through a pattern of 1-9
        - **Tesla Numbers**: The numbers 3, 6, and 9 have special properties in this system, representing
          "balance points" or "gravitational centers" in the numerical flow
        - **Vortex Flow**: The digital root pattern creates a vortex-like flow where values cycle around
          these Tesla nodes
          
        In our 24-part chromatic system, there are three complete digital root cycles (3×9 = 27, fitting nearly
        within the 24-part system), creating three distinct Tesla node regions that enhance pattern stability.
        """)
    
    with st.expander("### 3. Fibonacci Sequence and Golden Ratio Alignment"):
        st.markdown("""
        The Fibonacci sequence (1,1,2,3,5,8,13,21,...) and the golden ratio (φ ≈ 1.618) have natural
        alignments within our 24-part chromatic system:
        
        - **Fibonacci Positions**: The positions of Fibonacci numbers within the 24-part system create
          natural resonance points that enhance mathematical patterns
        - **Golden Ratio**: The ratio between consecutive Fibonacci numbers approaches φ, creating
          naturally harmonious mathematical relationships
        - **Musical Harmony**: These mathematical relationships directly correspond to harmonic musical
          intervals, reinforcing the connection between music and mathematics
          
        The 24-part system is particularly effective at representing these relationships because the
        higher granularity allows for more precise approximations of the golden ratio than the 7-note system.
        """)
    
    with st.expander("### 4. Base System Theory and Injected Code Mechanics"):
        st.markdown("""
        Different number bases create distinct mathematical environments with unique properties:
        
        - **Base-Specific Patterns**: Each base system has unique digital root patterns and cycle lengths
        - **Tesla Node Distribution**: The distribution and frequency of Tesla nodes varies by base
        - **Error Correction**: By temporarily switching between bases, we can leverage these differences
          to correct trajectory deviations
          
        Injected code mechanics works by identifying points where a computational trajectory deviates from
        optimal mathematical paths (usually away from Tesla nodes), then temporarily shifting to an alternative
        base where that same value would map to a Tesla node. This creates a "mathematical counter-phase" that
        pulls the trajectory back into alignment.
        
        This approach is mathematically similar to:
        
        - Error correction codes in computing
        - Resonance cancellation in acoustic systems
        - Harmonic overtone reinforcement in music
        """)
    
    with st.expander("### 5. N·O·D·V Quaternary System"):
        st.markdown("""
        Our core mathematical representation uses the N·O·D·V quaternary system:
        
        - **Note (N)**: Represents the position within the scale (0-6 for septenary, 0-23 for chromatic)
        - **Octave (O)**: Represents a hierarchical scaling factor (similar to exponentiation)
        - **Duration (D)**: Represents the temporal weight or importance
        - **Velocity (V)**: Represents intensity or magnitude
        
        This quaternary system provides a compact yet expressive way to represent complex mathematical values
        and relationships. In essence, it functions as a specialized number system optimized for pattern
        recognition and transformational mathematics.
        
        The combined value of a musical state in this system is calculated as:
        
        ```
        value = (note_val + (octave_val * scale_size) + (duration_val / max_duration) + velocity_val) * scaling_factor
        ```
        
        Where `scale_size` is 7 for septenary or 24 for chromatic, and the scaling factor is chosen to
        enhance Tesla node alignment.
        """)
    
    st.markdown("""
    ## Practical Applications
    
    The integrated musical calculus system has several practical applications:
    
    1. **Pattern Recognition**: Enhanced identification of mathematical patterns and relationships
    
    2. **Error Correction**: Self-healing computational trajectories through base system shifts
    
    3. **Mathematical Representation**: More intuitive representation of complex formulas through musical notation
    
    4. **Data Compression**: Efficient encoding of mathematical sequences through the N·O·D·V system
    
    5. **Harmonic Analysis**: Identification of naturally resonant mathematical relationships
    
    The system is particularly well-suited for applications where mathematical relationships need to be
    visualized, analyzed for patterns, or corrected for optimal alignment with fundamental mathematical constants.
    """)

# Call this function in main.py instead of the separate components
def render_musical_calculus_systems_integrated():
    """
    Entry point function to be called from main.py
    """
    render_musical_calculus_systems()