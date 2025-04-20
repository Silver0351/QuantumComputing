"""
Harmonic Gravitational Simulation component for the Quantum Harmonic Symphony platform.

This component integrates a simulation of dynamic adaptive systems that optimize
cymatic harmonics through stochastic convergence to achieve optimal gravitational
harmonic transitions.

Features:
1. Time Step Tunneling - Models transitions completing before a time step ends
2. Musical Notation Integration - Mathematical framework using musical principles
3. 4D Cymatic Topological Structures - Full spatial dimensions plus time
4. Fractal Transitions - Smooth movement between states preserving integrity
5. Dimensional & Time Step Density Control - Adjustable complexity/resolution
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import importlib.util
import os
import sys
import time
import json
import base64
from io import BytesIO
import math
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
import matplotlib.cm as cm

# Import our simulation modules
def import_simulation_module():
    """Import the harmonic_gradient_simulation module dynamically."""
    try:
        # Try direct import first
        import harmonic_gradient_simulation
        return harmonic_gradient_simulation
    except ImportError:
        # If that fails, try dynamic import
        module_name = "harmonic_gradient_simulation"
        file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), f"{module_name}.py")
        
        if not os.path.exists(file_path):
            st.error(f"Could not find {module_name}.py at {file_path}")
            return None
            
        spec = importlib.util.spec_from_file_location(module_name, file_path)
        if spec and spec.loader:
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module
        return None

def import_adaptive_temporal_module():
    """Import the adaptive_temporal_resolution_test module dynamically."""
    try:
        # Try direct import first
        import adaptive_temporal_resolution_test
        return adaptive_temporal_resolution_test
    except ImportError:
        # If that fails, try dynamic import
        module_name = "adaptive_temporal_resolution_test"
        file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), f"{module_name}.py")
        
        if not os.path.exists(file_path):
            st.error(f"Could not find {module_name}.py at {file_path}")
            return None
            
        spec = importlib.util.spec_from_file_location(module_name, file_path)
        if spec and spec.loader:
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module
        return None

def render_harmonic_gravitational_simulation():
    """Render the Harmonic Gravitational Simulation component."""
    # Load the harmonic_gradient_simulation module
    hgs = import_simulation_module()
    if not hgs:
        st.error("Failed to import harmonic_gradient_simulation module.")
        return
    
    # Define constants for convenient access
    NOTES = hgs.NOTES if hasattr(hgs, 'NOTES') else ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
    NOTE_COLORS = hgs.NOTE_COLORS if hasattr(hgs, 'NOTE_COLORS') else {
        'C': '#FF0000',   # Red (lowest frequency note in standard octave)
        'C#': '#FF4000',  # Red-Orange
        'D': '#FF8000',   # Orange
        'D#': '#FFBF00',  # Orange-Yellow
        'E': '#FFFF00',   # Yellow
        'F': '#80FF00',   # Yellow-Green
        'F#': '#00FF00',  # Green
        'G': '#00FF80',   # Green-Cyan
        'G#': '#00FFFF',  # Cyan
        'A': '#0080FF',   # Cyan-Blue
        'A#': '#0000FF',  # Blue
        'B': '#8000FF'    # Violet (highest frequency note in standard octave)
    }
    
    # Page title and introduction
    st.title("🎵 Quantum Harmonic Gravitational Symphony")
    
    # High-level explanation
    st.markdown("""
    ## Temporal-Spatial-Frequency Harmonic Integration

    This simulation demonstrates a revolutionary system that dynamically adjusts cymatic harmonics 
    through stochastic convergence to achieve optimal gravitational harmonic transitions. The system 
    uses musical notation as a mathematical framework with color coding to represent tonal qualities 
    visually and mathematically.
    
    The approach builds on our existing logarithmic quantum gravity framework, providing:
    
    1. **Triple Nested Notation Model** - A visual representation that simultaneously functions as a mathematical equation
    2. **Logarithmic Multi-Sensory Mapping** - Color characteristics logarithmically matched to audio characteristics
    3. **Time-Step Tunneling** - Capability to model transitions that complete before a time step ends
    4. **Musical-Mathematical Framework** - Using musical principles as the basis for complex calculations
    """)
    
    # Create tabs for simulation controls, visualization, and technical details
    tab1, tab2, tab3 = st.tabs(["Simulation Controls", "Visualization Gallery", "Technical Details"])
    
    with tab1:
        st.subheader("Simulation Parameters")
        
        col1, col2 = st.columns(2)
        
        with col1:
            dimensions = st.slider("Dimensions", min_value=3, max_value=15, value=9, 
                                step=1, help="Number of dimensions in the spatial grid")
            iterations = st.slider("Iterations", min_value=10, max_value=200, value=50, 
                                 step=10, help="Number of iterations to run the simulation")
            learning_rate = st.slider("Learning Rate", min_value=0.001, max_value=0.1, value=0.01, 
                                    format="%.3f", help="Learning rate for adaptive optimization")
            
        with col2:
            enable_tunneling = st.checkbox("Enable Time-Step Tunneling", value=True, 
                                        help="Model transitions that complete before a time step ends")
            enable_musical_mapping = st.checkbox("Enable Musical Notation Mapping", value=True,
                                              help="Use musical notation as a mathematical framework")
            time_step_density = st.slider("Time Step Density", min_value=0.1, max_value=2.0, value=1.0,
                                       help="Density of time steps (higher = more granular)")
            fractal_depth = st.slider("Fractal Depth", min_value=1, max_value=5, value=3,
                                   help="Depth of fractal representation (higher = more detail)")
        
        # Run simulation button
        if st.button("Run Simulation", type="primary"):
            with st.spinner("Running simulation..."):
                start_time = time.time()
                
                # Run the simulation with the selected parameters
                results = hgs.run_simulation(
                    dimensions=dimensions,
                    iterations=iterations,
                    learning_rate=learning_rate,
                    enable_tunneling=enable_tunneling,
                    enable_musical_mapping=enable_musical_mapping,
                    time_step_density=time_step_density,
                    fractal_depth=fractal_depth
                )
                
                elapsed_time = time.time() - start_time
                
                # Store results in session state
                st.session_state.harmonic_sim_results = results
                st.session_state.harmonic_sim_time = elapsed_time
                
                # Display simulation completion message
                st.success(f"Simulation completed in {elapsed_time:.2f} seconds. View results in the Visualization tab.")
                
                # Display key metrics
                metrics = results['metrics']
                st.subheader("Simulation Metrics")
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Final Distance to Target", f"{metrics['final_distance']:.4f}")
                    st.metric("Convergence Speed", f"{metrics['convergence_speed']} iterations")
                
                with col2:
                    if 'tunneling_count' in metrics:
                        st.metric("Tunneling Events", f"{metrics['tunneling_count']}")
                        st.metric("Tunneling Efficiency", f"{metrics['tunneling_efficiency']:.2%}")
                    
                with col3:
                    st.metric("Avg. Improvement/Iteration", f"{metrics['avg_improvement_per_iteration']:.6f}")
                    st.metric("Computation Time", f"{elapsed_time:.2f} seconds")
    
    with tab2:
        if 'harmonic_sim_results' not in st.session_state:
            st.info("Run a simulation to view visualizations here.")
        else:
            results = st.session_state.harmonic_sim_results
            
            # Create visualization selection
            st.subheader("Simulation Visualizations")
            visualization_type = st.selectbox(
                "Select Visualization Type",
                ["Musical Notation", "State Evolution", "Transition Templates", "Tunneling Events", "Technical Analysis"]
            )
            
            if visualization_type == "Musical Notation":
                simulator = results['metrics']['simulator']
                
                # Allow selecting from iteration history if available
                if simulator.history['musical_patterns']:
                    max_iter = len(simulator.history['musical_patterns']) - 1
                    selected_iter = st.slider("Select Iteration", 0, max_iter, max_iter)
                    
                    # Get visualization for selected iteration
                    fig = simulator.visualize_musical_notation(selected_iter)
                    if fig:
                        st.plotly_chart(fig, use_container_width=True)
                        
                        st.markdown("""
                        ### Musical Notation Visualization
                        
                        This visualization shows the harmonic state represented as musical notation with:
                        
                        - Notes mapped to specific hues based on their frequency position
                        - Octaves mapped to brightness levels
                        - Flowing paths connecting similar notes to show harmonic relationships
                        - Musical staff-like circular boundaries for context
                        
                        The visualization uses a logarithmic mapping that aligns with how humans perceive 
                        both color and sound, creating a unified multi-sensory representation.
                        """)
                    else:
                        st.warning("Could not generate musical notation visualization for this iteration.")
                else:
                    st.warning("No musical pattern data available. Run a simulation with Musical Notation Mapping enabled.")
            
            elif visualization_type == "State Evolution":
                simulator = results['metrics']['simulator']
                
                # Generate state evolution visualization
                fig = simulator.visualize_state_evolution(interval=5)
                if fig:
                    st.plotly_chart(fig, use_container_width=True)
                    
                    st.markdown("""
                    ### State Evolution Visualization
                    
                    This visualization shows how the state evolves over time, providing insights into:
                    
                    - Convergence pattern toward the target state
                    - Transition dynamics and stability
                    - Effects of harmonic optimizations
                    
                    Rapid initial convergence followed by fine-tuning is typical of effective 
                    stochastic optimization processes.
                    """)
                else:
                    st.warning("Could not generate state evolution visualization.")
            
            elif visualization_type == "Transition Templates":
                simulator = results['metrics']['simulator']
                
                # Generate transition templates visualization
                fig = simulator.visualize_transition_templates()
                if fig:
                    st.plotly_chart(fig, use_container_width=True)
                    
                    st.markdown("""
                    ### Transition Templates Visualization
                    
                    This visualization shows the evolved transition templates that guide state changes:
                    
                    - Templates represent harmonic patterns that facilitate efficient transitions
                    - Brighter regions show higher influence areas
                    - Templates evolve during simulation to optimize transition pathways
                    
                    Notice how certain patterns emerge, particularly around digital root 9 positions,
                    forming efficient pathways for state transitions.
                    """)
                else:
                    st.warning("Could not generate transition templates visualization.")
            
            elif visualization_type == "Tunneling Events":
                simulator = results['metrics']['simulator']
                
                if not simulator.enable_tunneling:
                    st.warning("Time-Step Tunneling was not enabled for this simulation. Run a new simulation with tunneling enabled.")
                elif not simulator.history['tunneling_events']:
                    st.warning("No tunneling events occurred during this simulation, despite tunneling being enabled.")
                else:
                    # Allow selecting from tunneling events
                    tunneling_events = [i for i, event in enumerate(simulator.history['tunneling_events']) if event]
                    
                    if tunneling_events:
                        selected_event = st.selectbox(
                            "Select Tunneling Event", 
                            tunneling_events,
                            format_func=lambda x: f"Event at iteration {x}"
                        )
                        
                        # Visualize selected tunneling event
                        fig = simulator.visualize_tunneling_event(selected_event)
                        if fig:
                            st.plotly_chart(fig, use_container_width=True)
                            
                            # Also show tunneling statistics
                            stats_fig = simulator.visualize_tunneling_statistics()
                            if stats_fig:
                                st.plotly_chart(stats_fig, use_container_width=True)
                            
                            st.markdown("""
                            ### Tunneling Event Visualization
                            
                            This visualization shows a tunneling event where a transition completes before 
                            a time step ends. Key insights:
                            
                            - Sub-time steps show the intermediate states during tunneling
                            - The system can take advantage of efficient pathways to "tunnel" through
                              energy barriers
                            - Tunneling significantly accelerates convergence by finding shortcuts in
                              the state space
                            
                            The tunneling statistics show the distribution and effectiveness of tunneling
                            events throughout the simulation.
                            """)
                        else:
                            st.warning("Could not generate tunneling event visualization.")
                    else:
                        st.warning("No tunneling events detected in this simulation run.")
            
            elif visualization_type == "Technical Analysis":
                simulator = results['metrics']['simulator']
                metrics = results['metrics']
                
                # Create metrics visualization
                fig = make_subplots(
                    rows=2, cols=2,
                    subplot_titles=["Distance to Target", "Transition Efficiency", 
                                  "Tesla Concentration", "Harmonic Metrics"],
                    specs=[[{"type": "scatter"}, {"type": "scatter"}],
                          [{"type": "scatter"}, {"type": "scatter"}]]
                )
                
                # Distance to target over iterations
                distances = simulator.history['distances']
                fig.add_trace(
                    go.Scatter(
                        y=distances,
                        mode='lines+markers',
                        name='Distance to Target',
                        line=dict(color='blue', width=2),
                        marker=dict(size=4)
                    ),
                    row=1, col=1
                )
                
                # Transition efficiencies over iterations
                efficiencies = simulator.history['transition_efficiencies']
                if efficiencies:
                    fig.add_trace(
                        go.Scatter(
                            y=efficiencies,
                            mode='lines+markers',
                            name='Transition Efficiency',
                            line=dict(color='green', width=2),
                            marker=dict(size=4)
                        ),
                        row=1, col=2
                    )
                
                # Tesla concentration over iterations
                harmonic_metrics = simulator.history['harmonic_metrics']
                if harmonic_metrics:
                    tesla_concentrations = [m['tesla_concentration'] for m in harmonic_metrics]
                    fig.add_trace(
                        go.Scatter(
                            y=tesla_concentrations,
                            mode='lines+markers',
                            name='Tesla Concentration',
                            line=dict(color='purple', width=2),
                            marker=dict(size=4)
                        ),
                        row=2, col=1
                    )
                    
                    # Other harmonic metrics
                    harmonic_balances = [m['harmonic_balance'] for m in harmonic_metrics]
                    fig.add_trace(
                        go.Scatter(
                            y=harmonic_balances,
                            mode='lines+markers',
                            name='Harmonic Balance',
                            line=dict(color='orange', width=2),
                            marker=dict(size=4)
                        ),
                        row=2, col=2
                    )
                
                # Update layout
                fig.update_layout(
                    height=700,
                    title_text="Technical Analysis of Simulation",
                    showlegend=True
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Display comprehensive metrics table
                st.subheader("Comprehensive Metrics")
                
                metrics_df = pd.DataFrame({
                    'Metric': [
                        'Final Distance to Target',
                        'Initial Distance to Target',
                        'Improvement',
                        'Convergence Speed (iterations)',
                        'Average Improvement per Iteration',
                        'Tunneling Events',
                        'Tunneling Efficiency',
                        'Computation Time (seconds)',
                        'Final Tesla Concentration',
                        'Final Harmonic Balance'
                    ],
                    'Value': [
                        f"{metrics['final_distance']:.6f}",
                        f"{metrics['initial_distance']:.6f}",
                        f"{(metrics['initial_distance'] - metrics['final_distance']) / metrics['initial_distance']:.2%}",
                        f"{metrics['convergence_speed']}",
                        f"{metrics['avg_improvement_per_iteration']:.6f}",
                        f"{metrics.get('tunneling_count', 'N/A')}",
                        f"{metrics.get('tunneling_efficiency', 0):.2%}" if 'tunneling_efficiency' in metrics else 'N/A',
                        f"{st.session_state.harmonic_sim_time:.2f}",
                        f"{harmonic_metrics[-1]['tesla_concentration']:.6f}" if harmonic_metrics else 'N/A',
                        f"{harmonic_metrics[-1]['harmonic_balance']:.6f}" if harmonic_metrics else 'N/A'
                    ]
                })
                
                st.table(metrics_df)
    
    with tab3:
        st.subheader("Technical Implementation Details")
        
        st.markdown("""
        ### Key Technologies
        
        This simulation integrates several advanced technologies to model harmonic gravitational transitions:
        
        1. **Time-Step Tunneling**
           - Models transitions that complete before a time step ends using quantum-inspired tunneling
           - Accelerates convergence by finding shortcuts through the state space
           - Implemented using sub-time step integration with momentum-based predictive modeling
        
        2. **Musical Notation Mathematical Framework**
           - Uses musical theory as a mathematical basis for calculations
           - Maps notes to frequencies using equal temperament tuning (A4 = 440Hz)
           - Applies logarithmic relationships between notes, octaves, and frequencies
           - Creates a multi-sensory representation that aids pattern recognition
        
        3. **Logarithmic Color-Audio Mapping**
           - Color characteristics logarithmically matched to audio characteristics
           - Hue corresponds to note position (C through B)
           - Brightness corresponds to octave (higher octaves = brighter colors)
           - Creates redundant pattern recognition and error correction
           
        4. **Stochastic Gradient Convergence**
           - Self-optimizing system using adaptive transition templates
           - Templates evolve based on their success in reducing distance to target
           - System learns optimal pathways through reinforcement
           - Special emphasis on 3-6-9 Tesla patterns for enhanced efficiency
        
        5. **Gravitational Harmonic Templates**
           - Target states incorporate gravitational logarithmic gradients
           - Embedding of Tesla patterns (3,6,9) in specific locations
           - Logarithmic scaling to create natural gravitational gradient
           - Weighted metrics with higher importance for Tesla positions
        """)
        
        with st.expander("Algorithm Details"):
            st.code("""
# Pseudocode for Harmonic Gravitational Simulation

function run_simulation(dimensions, iterations, learning_rate,
                       enable_tunneling, enable_musical_mapping,
                       time_step_density, fractal_depth):
    
    # Initialize simulator
    simulator = HarmonicGradientSimulator(
        dimensions, learning_rate, enable_tunneling,
        enable_musical_mapping, time_step_density, fractal_depth
    )
    
    # Run simulation for specified iterations
    simulator.run_simulation(iterations)
    
    # Collect and return results
    return {
        'metrics': {
            'simulator': simulator,
            'final_distance': simulator.history['distances'][-1],
            'initial_distance': simulator.history['distances'][0],
            'convergence_speed': calculate_convergence_speed(simulator.history['distances']),
            'avg_improvement_per_iteration': calculate_avg_improvement(simulator.history['distances']),
            'tunneling_count': count_tunneling_events(simulator.history['tunneling_events']),
            'tunneling_efficiency': calculate_tunneling_efficiency(simulator.history['tunneling_events'])
        },
        'visualization': {
            'state_evolution': simulator.visualize_state_evolution(),
            'musical_notation': simulator.visualize_musical_notation(),
            'transition_templates': simulator.visualize_transition_templates(),
            'tunneling_statistics': simulator.visualize_tunneling_statistics()
        }
    }
    
# Pseudocode for core simulation functions

function _attempt_tunneling(current_state, target_state, template_idx):
    # Attempt time-step tunneling (quantum-inspired shortcut)
    
    # 1. Calculate momentum vector based on recent state changes
    momentum = calculate_momentum_vector(history_states)
    
    # 2. Project future states based on momentum
    projected_states = project_future_states(current_state, momentum, MAX_TUNNELING_STEPS)
    
    # 3. Check if any projected state is closer to target than 
    #    what we would achieve with a normal transition
    normal_transition = apply_transition(current_state, templates[template_idx])
    normal_distance = calculate_distance(normal_transition, target_state)
    
    best_tunneling_state = None
    best_tunneling_distance = float('inf')
    tunneling_path = []
    
    for i, state in enumerate(projected_states):
        distance = calculate_distance(state, target_state)
        if distance < best_tunneling_distance:
            best_tunneling_distance = distance
            best_tunneling_state = state
            tunneling_path = projected_states[:i+1]
    
    # 4. Return tunneling result if better than normal transition
    if best_tunneling_distance < normal_distance:
        return True, best_tunneling_state, tunneling_path
    else:
        return False, normal_transition, []
        
function state_to_musical_pattern(state):
    # Convert state matrix to musical notation representation
    
    # 1. Scale state values to frequency range (20Hz to 20,000Hz, log scale)
    frequencies = scale_to_frequency_range(state)
    
    # 2. Convert frequencies to nearest musical notes and octaves
    notes, octaves = convert_frequencies_to_notes(frequencies)
    
    # 3. Apply logarithmic color mapping based on note and octave
    colors = map_notes_to_colors(notes, octaves)
    
    return {
        'notes': notes,
        'octaves': octaves,
        'colors': colors,
        'frequencies': frequencies
    }
            """, language="python")
        
        with st.expander("Mathematical Foundations"):
            st.markdown("""
            ### Key Mathematical Principles
            
            1. **Frequency to Note Conversion**
               - Equal temperament tuning: Each half step is 2^(1/12) frequency ratio
               - A4 = 440Hz as reference
               - Formula: half_steps = 12 * log2(f / 440.0)
               - Note = NOTES[note_index], where note_index = (half_steps + 9) % 12
               - Octave = 4 + (half_steps + 9) // 12
            
            2. **Logarithmic Color Mapping**
               - Base color determined by note (C = Red, G = Cyan, B = Violet)
               - Brightness factor = (octave - min_octave) / (max_octave - min_octave)
               - Logarithmic perceptual adjustment: brightness = log(1 + 9 * brightness) / log(10)
               - RGB adjustment preserves hue while adjusting brightness
            
            3. **Distance Calculation with Tesla Weighting**
               - Weighted Frobenius norm with higher weights for Tesla positions
               - Weights[i,j] = 2.0 if digital_root(i*j) in [3,6,9] else 1.0
               - Distance = sqrt(sum((weights * (state1 - state2))^2))
            
            4. **Tunneling Probability**
               - Based on momentum vector and recent state changes
               - Tunneling threshold determines likelihood of attempting tunneling
               - Projecting future states uses momentum-based prediction
               - Distance improvement required for successful tunneling
            
            5. **Template Selection and Evolution**
               - Templates scored based on their ability to reduce distance to target
               - Evolution applies small random adjustments to successful templates
               - Reinforcement increases probability of selecting successful templates
               - Special emphasis on Tesla patterns for enhanced efficiency
            """)
        
        with st.expander("Performance Enhancements"):
            st.markdown("""
            ### Performance Enhancement Techniques
            
            1. **Adaptive Learning Rate**
               - Automatically adjusts based on progress
               - Slows down when approaching convergence
               - Accelerates when progress is consistent
            
            2. **Memory Optimization**
               - Stores only significant state transitions
               - Uses sparse representation for similar states
               - Optimized data structures for fast lookup
            
            3. **Computational Efficiency**
               - Vectorized operations using NumPy for parallel processing
               - Caching of frequent calculations
               - Lazy evaluation of visualizations
            
            4. **Template Specialization**
               - Templates evolve to specialize in different transition types
               - System learns which templates work best for which situations
               - Creates a diverse set of transition strategies
            """)
            
        with st.expander("Integration with Existing Systems"):
            st.markdown("""
            ### Integration with Quantum Harmonic Symphony Platform
            
            This simulation integrates with our existing systems:
            
            1. **Quantum Logarithmic Harmonic Logging**
               - Both use harmonic principles as mathematical foundation
               - Complementary approaches to pattern representation
               - Shared focus on Tesla patterns (3,6,9) for enhanced efficiency
            
            2. **ESP32 Unified Implementation**
               - Simulation results can be encoded using the Morse/Binary hash method
               - Compressed representation suitable for embedded systems
               - Patterns discovered in simulation inform ESP32 optimization
            
            3. **Quantum Gravity Component**
               - Shares the concept of gravitational logarithmic gradients
               - Complementary visualization techniques
               - Both utilize harmonic patterns for optimization
            """)

# Function to render adaptive temporal resolution tab
def render_adaptive_temporal_resolution():
    """Render the Adaptive Temporal Resolution testing module."""
    # Load the adaptive_temporal_resolution_test module
    atr = import_adaptive_temporal_module()
    if not atr:
        st.error("Failed to import adaptive_temporal_resolution_test module.")
        return
    
    st.title("⏱️ Adaptive Temporal Resolution through Gradient Flux Tunneling")
    
    st.markdown("""
    ## Non-Uniform Time Steps for Precise State Space Positioning
    
    Traditional simulations use uniform time steps, but nature rarely follows such rigid timing.
    Our adaptive temporal resolution system dynamically adjusts time step size based on gradient flux,
    providing higher resolution in complex transition areas and lower resolution in stable regions.
    
    ### New Features: Logarithmic Trajectory & Velocity Tracking
    
    We now logarithmically track trajectory and velocity variables that are tied to both harmonic and 
    gravitational gradients. The system detects boundary crossings when trajectories and velocities fall outside 
    timestep intervals, providing a more precise representation of the quantum system.
    
    This advanced approach:
    
    1. **Enhances Accuracy** - Places temporal focus where it's most needed
    2. **Improves Efficiency** - Reduces computational overhead in stable regions
    3. **Detects Anomalies** - Identifies harmonic disruptions and trajectory bifurcations
    4. **Preserves Tesla Node Integrity** - Maintains special properties of 3,6,9 positions
    5. **Visualizes Trajectories** - 3D visualization of trajectory paths with velocity as color
    6. **Maps Phase Space** - Shows logarithmic relationship between harmonic and gravitational gradients
    """)
    
    # Create tabs for simulation controls, results, and visualization
    tab1, tab2 = st.tabs(["Run Comparison", "View Results"])
    
    with tab1:
        st.subheader("Comparative Analysis Parameters")
        
        col1, col2 = st.columns(2)
        
        with col1:
            dimensions = st.slider("Dimensions", min_value=3, max_value=21, value=15, 
                            step=2, help="Number of dimensions in the spatial grid")
            iterations = st.slider("Base Iterations", min_value=10, max_value=200, value=50, 
                             step=10, help="Number of iterations for base simulation")
            learning_rate = st.slider("Learning Rate", min_value=0.001, max_value=0.1, value=0.02, 
                                format="%.3f", help="Learning rate for adaptive optimization")
            
        with col2:
            enable_musical_mapping = st.checkbox("Enable Musical Notation Mapping", value=True,
                                          help="Use musical notation as a mathematical framework")
            time_step_density = st.slider("Time Step Density", min_value=0.5, max_value=2.0, value=1.0,
                                   help="Density of time steps (higher = more granular)")
            fractal_depth = st.slider("Fractal Depth", min_value=1, max_value=5, value=3,
                               help="Depth of fractal representation (higher = more detail)")
        
        # Run simulation button
        if st.button("Run Comparative Analysis", type="primary"):
            with st.spinner("Running comparative analysis..."):
                # Create parameters dict for the comparison
                params = {
                    "dimensions": dimensions,
                    "iterations": iterations,
                    "learning_rate": learning_rate,
                    "enable_musical_mapping": enable_musical_mapping,
                    "time_step_density": time_step_density,
                    "fractal_depth": fractal_depth
                }
                
                # Store parameters in session state for reference
                st.session_state.atr_params = params
                
                # Run the comparative analysis
                try:
                    results = atr.run_comparative_analysis()
                    
                    # Store results in session state
                    st.session_state.atr_results = results
                    
                    # Create visualizations
                    fig = atr.create_visualizations(results)
                    st.session_state.atr_fig = fig
                    
                    st.success("Comparative analysis completed successfully. View results in the Results tab.")
                    
                    # Display a quick preview of trajectory and velocity tracking
                    st.subheader("Logarithmic Trajectory & Velocity Tracking")
                    st.info("""
                    The simulation tracks trajectories and velocities logarithmically, tying them to both 
                    harmonic and gravitational gradients. This provides a more precise representation of 
                    the quantum system.
                    
                    Switch to the Results tab to see the full visualizations and analysis.
                    """)
                except Exception as e:
                    st.error(f"Error during comparative analysis: {str(e)}")
    
    with tab2:
        if 'atr_results' not in st.session_state:
            st.info("Run a comparative analysis to view results here.")
        else:
            results = st.session_state.atr_results
            
            # Display key performance metrics
            st.subheader("Performance Comparison")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Accuracy Improvement", f"{results['improvement']['final_distance']:.2f}%", 
                        help="Percentage improvement in final distance to target")
            
            with col2:
                st.metric("Convergence Speed Improvement", f"{results['improvement']['convergence_speed']:.2f}%",
                        help="Percentage improvement in iterations to reach 90% convergence")
            
            with col3:
                st.metric("Computation Efficiency", f"{results['improvement']['computation_efficiency']:.2f}%",
                        help="Percentage improvement in computation time")
            
            # Display anomaly information if available
            if results['improvement']['anomalies_detected'] > 0:
                st.subheader("Anomaly Analysis")
                st.info(f"Detected {results['improvement']['anomalies_detected']} anomalies during simulation.")
                
                # If we have anomaly types, display a breakdown
                if 'anomaly_types' in results['adaptive']:
                    # Count anomalies by type
                    anomaly_types = [t for i, t in enumerate(results['adaptive']['anomaly_types']) 
                                  if i < len(results['adaptive']['anomalies']) and results['adaptive']['anomalies'][i]]
                    
                    type_counts = {}
                    for t in anomaly_types:
                        if t != 'none':
                            type_counts[t] = type_counts.get(t, 0) + 1
                    
                    # Display anomaly breakdown
                    if type_counts:
                        st.write("Anomaly breakdown:")
                        for t, count in type_counts.items():
                            st.write(f"- {t.replace('_', ' ').title()}: {count}")
            
            # Display boundary crossing information if available
            if ('boundary_crossing_counts' in results['adaptive'] and 
                any(results['adaptive']['boundary_crossing_counts'])):
                
                st.subheader("Boundary Crossing Analysis")
                
                # Count total boundary crossings
                total_crossings = sum(results['adaptive']['boundary_crossing_counts'])
                st.info(f"Detected {total_crossings} boundary crossings during simulation.")
                
                # Calculate average severity
                if total_crossings > 0:
                    severities = [s for s in results['adaptive']['boundary_crossing_severities'] if s > 0]
                    avg_severity = sum(severities) / len(severities) if severities else 0
                    max_severity = max(severities) if severities else 0
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("Average Crossing Severity", f"{avg_severity:.2f}")
                    with col2:
                        st.metric("Maximum Crossing Severity", f"{max_severity:.2f}")
                
                # Check for Tesla node crossings
                tesla_crossings = []
                for i, count in enumerate(results['adaptive']['boundary_crossing_counts']):
                    if count > 0 and i < len(results['adaptive']['boundary_crossing_locations']):
                        locations = results['adaptive']['boundary_crossing_locations'][i]
                        for loc in locations:
                            if isinstance(loc, tuple) and len(loc) == 2:
                                i, j = loc
                                dr = 1 + ((i*j - 1) % 9) if i*j > 0 else 0
                                if dr in [3, 6, 9]:
                                    tesla_crossings.append(loc)
                
                if tesla_crossings:
                    st.success(f"Found {len(tesla_crossings)} boundary crossings at Tesla nodes (3,6,9).")
                    
                    # Show average harmonic-gravitational ratio
                    if 'harmonic_gravitational_ratios' in results['adaptive']:
                        ratios = results['adaptive']['harmonic_gravitational_ratios']
                        if ratios:
                            avg_ratio = sum(ratios) / len(ratios)
                            st.metric("Average Harmonic/Gravitational Ratio", f"{avg_ratio:.4f}", 
                                    help="Ratio of harmonic gradient magnitude to gravitational gradient magnitude")
                            
                    # Show Tesla node interaction strength
                    if 'tesla_interaction_strengths' in results['adaptive']:
                        strengths = results['adaptive']['tesla_interaction_strengths']
                        if strengths:
                            avg_strength = sum(strengths) / len(strengths)
                            st.metric("Average Tesla Node Interaction Strength", f"{avg_strength:.4f}",
                                    help="Ratio of energy at Tesla nodes (3,6,9) compared to other positions")
            
            # Display comprehensive visualizations
            st.subheader("Visualization Results")
            
            if 'atr_fig' in st.session_state:
                st.plotly_chart(st.session_state.atr_fig, use_container_width=True)
                
                st.markdown("""
                ### Visualization Explanation
                
                1. **Convergence Comparison** - Shows how quickly each approach converges to the target state
                2. **Time Step Adaptation** - Shows how time steps are adjusted based on gradient flux
                3. **Gradient Flux Magnitude** - Shows the complexity of transitions over time
                4. **Boundary Crossing Detection** - Identifies when trajectories cross timestep boundaries
                5. **State Evolution** - Shows how the state evolves in each approach
                6. **Harmonic-Gravitational Gradient** - Analyzes the relationship between harmonic and gravitational forces
                7. **Tesla Node Interactions** - Shows how positions with digital roots 3,6,9 influence energy flow
                8. **Trajectory & Velocity Analysis** - 3D visualization of trajectory paths with velocity as color
                9. **Logarithmic Phase Space** - Shows the relationship between harmonic and gravitational gradients
                """)
                
                st.subheader("Logarithmic Tracking System Explanation")
                
                st.markdown("""
                ### How Logarithmic Trajectory & Velocity Tracking Works
                
                Our new approach logarithmically tracks trajectory and velocity variables tied to both harmonic and 
                gravitational gradients. This creates a more nuanced understanding of the quantum state space.
                
                **Key Components:**
                
                1. **Trajectory Tracking**: We continuously monitor the path of the state through the quantum 
                   state space, focusing on patterns that emerge at Tesla nodes (3,6,9 positions).
                
                2. **Velocity Tracking**: The rate of change in state values is tracked logarithmically, 
                   revealing acceleration and deceleration patterns in the quantum evolution.
                
                3. **Boundary Crossing Detection**: When trajectories or velocities fall outside timestep 
                   intervals, we identify these as boundary crossings. These often indicate potential 
                   anomalies or areas needing higher resolution.
                
                4. **Harmonic-Gravitational Ratio**: The relationship between harmonic and gravitational gradients 
                   provides insight into which force is dominating the system's evolution at any given time.
                
                5. **Tesla Node Interaction**: Special attention is given to positions with digital roots 3, 6, and 9,
                   which serve as energy flow conduits in the state space.
                
                The 3D visualization shows trajectory paths with velocity represented as color, revealing how
                the state moves through the quantum space over time. The Logarithmic Phase Space plot shows
                the relationship between harmonic and gravitational gradients, creating a phase portrait of
                the system's evolution.
                
                This approach significantly improves accuracy (by {results['improvement']['final_distance']:.2f}%) and
                convergence speed (by {results['improvement']['convergence_speed']:.2f}%), while providing deeper
                insights into the quantum system's behavior.
                """)
            else:
                st.warning("Visualization data not available.")

# Function to be called from main.py
def render_harmonic_gravitational_symphony():
    """Entry point from main application."""
    # Create tabs for different simulation modes
    mode_tab1, mode_tab2 = st.tabs(["Standard Simulation", "Adaptive Temporal Resolution"])
    
    with mode_tab1:
        render_harmonic_gravitational_simulation()
    
    with mode_tab2:
        render_adaptive_temporal_resolution()