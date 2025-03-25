"""
Byzantine Network Visualizer

This module provides visualization components for the Byzantine fault-tolerant
Chebyshev interpolation system, helping to demonstrate how Byzantine consensus
mechanisms ensure accurate gradient calculations in a distributed node network.

Key features:
1. Interactive 3D visualization of the node network
2. Live monitoring of node status and trust scores
3. Consensus process visualization
4. Fault simulation and recovery demonstration
5. Performance metrics display
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import time
import random
from typing import Dict, List, Tuple, Optional, Any, Union

# Import system components
from utils.byzantine_chebyshev_system import ByzantineChebyshevSystem
from utils.byzantine_node_manager import NodeStatus


# Create a global instance only when needed
_byzantine_system = None


def get_byzantine_system(recreate=False):
    """
    Get or create the Byzantine Chebyshev system instance
    
    Args:
        recreate: Whether to force recreation of the system
        
    Returns:
        ByzantineChebyshevSystem instance
    """
    global _byzantine_system
    
    if _byzantine_system is None or recreate:
        # Configure system from session state or defaults
        node_count = st.session_state.get("byzantine_node_count", 7)
        redundancy = st.session_state.get("byzantine_redundancy", 3) 
        consensus_threshold = st.session_state.get("byzantine_consensus_threshold", 0.67)
        dimension = st.session_state.get("byzantine_dimension", 3)
        
        # Create the system
        _byzantine_system = ByzantineChebyshevSystem(
            dimension=dimension,
            node_count=node_count,
            redundancy_factor=redundancy,
            consensus_threshold=consensus_threshold,
            enable_dynamic_chunking=True
        )
        
        # Initialize with some state nodes
        _initialize_state_nodes(_byzantine_system)
        
    return _byzantine_system


def _initialize_state_nodes(system: ByzantineChebyshevSystem, node_count: int = 15):
    """
    Initialize some state nodes in the Byzantine system
    
    Args:
        system: The Byzantine Chebyshev system
        node_count: Number of initial nodes to create
    """
    dimension = system.dimension
    
    # Create nodes with various patterns
    for i in range(node_count):
        # Generate a position using different patterns for variety
        if i % 3 == 0:
            # Grid-like pattern
            pos = np.array([
                (i % 5) / 5 * 2 - 1,
                ((i // 5) % 5) / 5 * 2 - 1,
                (i % 2) * 0.5
            ])
            if dimension > 3:
                # Add extra dimensions
                pos = np.append(pos, np.zeros(dimension - 3))
        elif i % 3 == 1:
            # Spherical pattern
            theta = i / node_count * np.pi
            phi = i / node_count * 2 * np.pi
            pos = np.array([
                np.sin(theta) * np.cos(phi),
                np.sin(theta) * np.sin(phi),
                np.cos(theta)
            ])
            if dimension > 3:
                # Add extra dimensions
                pos = np.append(pos, np.zeros(dimension - 3))
        else:
            # Random pattern
            pos = np.random.uniform(-1, 1, dimension)
        
        # Create a state vector - using a pattern based on position
        # This will create states that vary smoothly across the space
        state = np.zeros(2**dimension)  # Complex state vector
        
        # Set components based on position
        for j in range(min(dimension, len(pos))):
            freq = j + 1
            phase = pos[j] * np.pi
            for k in range(len(state)):
                # Create a complex oscillating pattern
                state[k] += np.sin(freq * k / len(state) * 2 * np.pi + phase)
                
        # Normalize the state
        state = state / np.linalg.norm(state)
        
        # Add the node
        system.add_state_node(pos, state)


def visualize_byzantine_network():
    """Visualize the Byzantine node network in 3D"""
    # Get the system and network visualization data
    system = get_byzantine_system()
    network_data = system.visualize_network()
    
    # Extract data
    positions = network_data["positions"]
    connections = network_data["connections"]
    node_status = network_data["node_status"]
    trust_scores = network_data["trust_scores"]
    
    # Create the figure
    fig = go.Figure()
    
    # Add connections (edges) first so they appear behind nodes
    for source_id, target_id in connections:
        source_pos = positions[source_id]
        target_pos = positions[target_id]
        
        # Get status for line color
        source_status = node_status[source_id]
        target_status = node_status[target_id]
        
        # If either node is faulty, show red connection
        if "faulty" in (source_status, target_status):
            line_color = "rgba(255, 0, 0, 0.5)"
        elif "suspect" in (source_status, target_status):
            line_color = "rgba(255, 165, 0, 0.5)"
        else:
            line_color = "rgba(100, 100, 200, 0.5)"
            
        # Add line
        fig.add_trace(go.Scatter3d(
            x=[source_pos[0], target_pos[0]],
            y=[source_pos[1], target_pos[1]],
            z=[source_pos[2], target_pos[2]],
            mode="lines",
            line=dict(color=line_color, width=3),
            hoverinfo="none",
            showlegend=False
        ))
    
    # Prepare node data
    node_x = []
    node_y = []
    node_z = []
    node_colors = []
    node_sizes = []
    node_texts = []
    
    for node_id, pos in positions.items():
        node_x.append(pos[0])
        node_y.append(pos[1])
        node_z.append(pos[2])
        
        status = node_status[node_id]
        trust = trust_scores[node_id]
        
        # Determine color by status
        if status == "faulty":
            color = "rgb(255, 0, 0)"
        elif status == "suspect":
            color = "rgb(255, 165, 0)"
        elif status == "active":
            # Color gradient from light blue to dark blue based on trust
            blue = int(100 + trust * 155)
            color = f"rgb(0, 100, {blue})"
        else:
            color = "rgb(150, 150, 150)"
            
        node_colors.append(color)
        
        # Size based on trust score
        size = 10 + trust * 15
        node_sizes.append(size)
        
        # Hover text
        text = f"Node: {node_id}<br>Status: {status}<br>Trust: {trust:.2f}"
        node_texts.append(text)
    
    # Add nodes
    fig.add_trace(go.Scatter3d(
        x=node_x,
        y=node_y,
        z=node_z,
        mode="markers",
        marker=dict(
            size=node_sizes,
            color=node_colors,
            opacity=0.8
        ),
        text=node_texts,
        hoverinfo="text"
    ))
    
    # Configure layout
    fig.update_layout(
        title="Byzantine Fault-Tolerant Node Network",
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode="cube"
        ),
        margin=dict(l=0, r=0, b=0, t=30),
        scene_camera=dict(
            eye=dict(x=1.5, y=1.5, z=1.2)
        ),
        height=600
    )
    
    return fig


def visualize_consensus_process():
    """Visualize the consensus process in Byzantine fault tolerance"""
    # Create figure
    fig = go.Figure()
    
    # Define the demonstration data
    nodes = [f"Node {i+1}" for i in range(7)]
    
    # Define positions - correct and incorrect values
    correct_value = 0.75
    
    values = [
        correct_value,               # Node 1 - correct
        correct_value * 1.05,        # Node 2 - correct with minor variation
        correct_value * 1.1,         # Node 3 - correct with variation
        correct_value * 0.9,         # Node 4 - correct with variation
        correct_value * 0.95,        # Node 5 - correct with minor variation
        correct_value * 2.5,         # Node 6 - Byzantine fault (major error)
        correct_value * 0.2          # Node 7 - Byzantine fault (major error)
    ]
    
    # Calculate median and threshold for outlier detection
    median_value = np.median(values)
    mad = np.median([abs(v - median_value) for v in values])
    threshold = median_value + 3 * 1.4826 * mad
    
    # Determine which nodes are outliers (Byzantine)
    colors = []
    for value in values:
        if abs(value - median_value) > threshold:
            colors.append("rgba(255, 0, 0, 0.8)")  # Red for Byzantine nodes
        else:
            colors.append("rgba(0, 100, 200, 0.8)")  # Blue for correct nodes
    
    # Add bars for each node's value
    fig.add_trace(go.Bar(
        x=nodes,
        y=values,
        marker_color=colors,
        text=[f"{v:.2f}" for v in values],
        textposition="auto"
    ))
    
    # Add a line for the median (consensus value)
    fig.add_shape(
        type="line",
        x0=-0.5,
        x1=len(nodes) - 0.5,
        y0=median_value,
        y1=median_value,
        line=dict(
            color="green",
            width=3,
            dash="dash"
        )
    )
    
    # Add annotation for the median
    fig.add_annotation(
        x=len(nodes) - 1,
        y=median_value + 0.1,
        text=f"Consensus: {median_value:.2f}",
        showarrow=False,
        font=dict(
            size=14,
            color="green"
        )
    )
    
    # Add lines for the Byzantine threshold
    fig.add_shape(
        type="line",
        x0=-0.5,
        x1=len(nodes) - 0.5,
        y0=threshold,
        y1=threshold,
        line=dict(
            color="red",
            width=2,
            dash="dot"
        )
    )
    
    fig.add_shape(
        type="line",
        x0=-0.5,
        x1=len(nodes) - 0.5,
        y0=median_value - (threshold - median_value),
        y1=median_value - (threshold - median_value),
        line=dict(
            color="red",
            width=2,
            dash="dot"
        )
    )
    
    # Update layout
    fig.update_layout(
        title="Byzantine Consensus Process Demonstration",
        xaxis_title="Nodes",
        yaxis_title="Calculated Value",
        height=400,
        margin=dict(l=40, r=40, t=50, b=40)
    )
    
    return fig


def visualize_performance_metrics(system: ByzantineChebyshevSystem):
    """Visualize performance metrics for the Byzantine Chebyshev system"""
    metrics = system.get_performance_metrics()
    
    # Create metrics displays
    col1, col2, col3 = st.columns(3)
    
    system_metrics = metrics["system_metrics"]
    byz_metrics = metrics["byzantine_chebyshev_metrics"]
    
    with col1:
        st.metric("Success Rate", f"{byz_metrics['success_rate']:.1%}")
        st.metric("Active Nodes", f"{system_metrics['active_nodes']} / {system_metrics['node_count']}")
        
    with col2:
        st.metric("Avg. Interpolation Time", f"{byz_metrics['avg_interpolation_time']*1000:.1f} ms")
        st.metric("Avg. Gradient Time", f"{byz_metrics['avg_gradient_time']*1000:.1f} ms")
        
    with col3:
        st.metric("Error Corrections", f"{byz_metrics['error_correction_events']}")
        st.metric("Consensus Threshold", f"{system_metrics['consensus_threshold']:.1%}")
    
    # Node metrics table
    st.subheader("Node Status Overview")
    
    node_metrics = metrics["node_metrics"]
    node_data = []
    
    for node_id, node_metric in node_metrics.items():
        node_data.append({
            "Node ID": node_id,
            "Status": node_metric["status"].capitalize(),
            "Trust Score": f"{node_metric['trust_score']:.2f}",
            "Error Count": node_metric["error_count"],
            "Contributions": node_metric["contributions"],
            "Avg. Calc Time (ms)": f"{node_metric['avg_calculation_time']*1000:.1f}"
        })
    
    # Create DataFrame and display
    node_df = pd.DataFrame(node_data)
    
    # Add styling
    def highlight_status(val):
        if val == "Faulty":
            return "background-color: rgba(255, 0, 0, 0.2)"
        elif val == "Suspect":
            return "background-color: rgba(255, 165, 0, 0.2)"
        elif val == "Active":
            return "background-color: rgba(0, 255, 0, 0.1)"
        return ""
    
    def highlight_trust(val):
        val_num = float(val)
        if val_num < 0.5:
            return "color: red"
        elif val_num < 0.7:
            return "color: orange"
        return "color: green"
    
    # Apply styling and show table
    styled_df = node_df.style.applymap(highlight_status, subset=["Status"]) \
                            .applymap(highlight_trust, subset=["Trust Score"])
    
    st.dataframe(styled_df)


def simulate_byzantine_calculation(system: ByzantineChebyshevSystem):
    """
    Simulate a Byzantine fault-tolerant calculation with visualizations
    """
    st.subheader("Simulation: Byzantine Fault-Tolerant Calculation")
    
    # Simulation controls
    col1, col2 = st.columns(2)
    
    with col1:
        dimension = system.dimension
        coordinates = []
        
        for i in range(dimension):
            coord = st.slider(
                f"Dimension {i+1}",
                min_value=-1.0,
                max_value=1.0,
                value=0.0,
                step=0.1,
                key=f"sim_dim_{i}"
            )
            coordinates.append(coord)
            
        position = np.array(coordinates)
        
    with col2:
        fault_probability = st.slider(
            "Byzantine Fault Probability",
            min_value=0.0,
            max_value=1.0,
            value=0.2,
            step=0.05,
            key="fault_prob"
        )
        
        fault_magnitude = st.slider(
            "Fault Magnitude",
            min_value=1.0,
            max_value=10.0,
            value=3.0,
            step=0.5,
            key="fault_mag"
        )
        
        st.markdown("Click the button below to run a simulated Byzantine fault-tolerant calculation at the specified position:")
        run_simulation = st.button("Run Simulation", key="run_sim")
    
    # Run the simulation when button is clicked
    if run_simulation:
        st.markdown("---")
        st.markdown("### Simulation Results")
        
        # Setup fault simulation in some nodes
        for node_id, node in system.node_manager.nodes.items():
            # Randomly decide if this node will be faulty
            is_faulty = random.random() < fault_probability
            node.simulate_byzantine = is_faulty
            if is_faulty:
                node.failure_probability = 0.9  # High chance to produce errors
            else:
                node.failure_probability = 0.0
        
        # Create a placeholder for results
        result_placeholder = st.empty()
        
        # Simulate a gradient calculation
        with st.spinner("Calculating gradient with Byzantine consensus..."):
            time.sleep(1)  # Simulate processing time
            gradient, confidence = system.calculate_gradient(position)
            
            # Show results
            result_placeholder.markdown(f"""
            **Calculation Results:**
            - Position: {position}
            - Gradient Magnitude: {np.linalg.norm(gradient):.4f}
            - Consensus Confidence: {confidence:.1%}
            """)
                
        # Show the updated node network after calculation
        st.subheader("Node Network After Calculation")
        network_fig = visualize_byzantine_network()
        st.plotly_chart(network_fig, use_container_width=True)
        
        # Show the consensus process
        st.subheader("Consensus Process Visualization")
        consensus_fig = visualize_consensus_process()
        st.plotly_chart(consensus_fig, use_container_width=True)
        
        # Reset simulation
        for node_id, node in system.node_manager.nodes.items():
            node.simulate_byzantine = False
            node.failure_probability = 0.0


def render_byzantine_network():
    """Render the Byzantine Network Visualization page"""
    st.title("Byzantine Fault-Tolerant State Space Monitoring")
    
    st.markdown("""
    This section demonstrates how Byzantine fault tolerance enhances our Chebyshev interpolation system,
    allowing for distributed, fault-tolerant monitoring of quantum spin network state spaces.
    
    The system divides the state space into chunks that are processed independently by multiple nodes 
    in parallel, with Byzantine consensus mechanisms to ensure accurate results even when some nodes
    are faulty or malicious.
    """)
    
    # System configuration
    with st.expander("System Configuration"):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.session_state.byzantine_node_count = st.number_input(
                "Number of Nodes",
                min_value=3,
                max_value=20,
                value=st.session_state.get("byzantine_node_count", 7),
                help="Number of nodes in the Byzantine network"
            )
            
        with col2:
            st.session_state.byzantine_redundancy = st.number_input(
                "Redundancy Factor",
                min_value=2,
                max_value=st.session_state.get("byzantine_node_count", 7) - 1,
                value=min(3, st.session_state.get("byzantine_node_count", 7) - 1),
                help="Number of nodes that verify each calculation"
            )
            
        with col3:
            st.session_state.byzantine_consensus_threshold = st.slider(
                "Consensus Threshold",
                min_value=0.5,
                max_value=1.0,
                value=st.session_state.get("byzantine_consensus_threshold", 0.67),
                step=0.01,
                help="Fraction of nodes required to reach consensus"
            )
            
        st.session_state.byzantine_dimension = st.slider(
            "State Space Dimension",
            min_value=2,
            max_value=5,
            value=st.session_state.get("byzantine_dimension", 3),
            help="Dimensionality of the state space"
        )
        
        if st.button("Apply Configuration"):
            # Force recreation of the system with new settings
            get_byzantine_system(recreate=True)
            st.success("Configuration applied successfully!")
    
    # Main visualization section
    st.subheader("Node Network Visualization")
    
    # Get the system instance
    system = get_byzantine_system()
    
    # Show the interactive 3D network visualization
    network_fig = visualize_byzantine_network()
    st.plotly_chart(network_fig, use_container_width=True)
    
    st.markdown("""
    The 3D visualization above shows:
    - **Nodes**: Each sphere represents a processing node responsible for a region of state space
    - **Connections**: Lines show communication pathways between neighboring nodes
    - **Colors**: Blue nodes are healthy, orange are suspect, and red are faulty
    - **Size**: Node size represents trust score - larger nodes have higher trust
    
    Hover over nodes to see detailed information.
    """)
    
    # Performance metrics
    st.markdown("---")
    st.subheader("System Performance Metrics")
    visualize_performance_metrics(system)
    
    # Add a simulation section
    st.markdown("---")
    simulate_byzantine_calculation(system)
    
    # Explanation section
    with st.expander("How Byzantine Fault Tolerance Works"):
        st.markdown("""
        ### Byzantine Fault Tolerance in Quantum State Space Monitoring
        
        Byzantine fault tolerance allows a distributed system to reach consensus even when some nodes
        provide incorrect results due to faults or malicious behavior. In our system:
        
        1. **State Space Chunking**: The quantum state space is divided into regions, with each node 
           responsible for monitoring one region
        
        2. **Redundant Calculations**: Multiple nodes verify each calculation independently
        
        3. **Median Consensus**: Results are compared using median-based consensus, which is robust to outliers
        
        4. **Trust Scoring**: Nodes are assigned trust scores based on their agreement with consensus
        
        5. **Dynamic Node Management**: Faulty nodes can be detected and their influence reduced
        
        This approach provides several advantages for our Chebyshev interpolation system:
        
        - **Fault Resilience**: Accurate results even with ~30% faulty nodes
        - **Parallel Processing**: Efficient computation through distributed processing
        - **Self-Healing**: The system adjusts to node failures automatically
        - **Scalability**: Can scale to larger state spaces and more nodes
        """)
        
    with st.expander("Technical Implementation Details"):
        st.markdown("""
        ### Technical Implementation
        
        Our Byzantine Chebyshev system integrates three key components:
        
        1. **Byzantine Node Manager**: Manages the node network, consensus process, and fault detection
        
        2. **Chebyshev Interpolator**: Performs polynomial interpolation for accurate state space monitoring
        
        3. **Gradient Cache**: Optimizes access to frequently used paths in the state space
        
        Key algorithms include:
        
        - **State Space Division**: Recursive bisection algorithm to divide space among nodes
        - **Byzantine Consensus**: Median-based consensus with MAD (Median Absolute Deviation) for outlier detection
        - **Trust Calculation**: Exponentially weighted scoring system based on agreement history
        - **Dynamic Chunking**: Adaptive adjustment of chunk sizes based on performance metrics
        
        The architecture is designed to be resilient to various Byzantine fault scenarios:
        
        - **Crash Faults**: Nodes that stop responding
        - **Value Faults**: Nodes that return incorrect values
        - **Inconsistency Faults**: Nodes that return different values for the same query
        
        Our implementation ensures that with a proper redundancy factor and consensus threshold,
        the system can tolerate up to f = (n-1)/3 faulty nodes in a network of n nodes.
        """)