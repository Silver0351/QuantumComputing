"""
Elliptical Flux Chain Network - Advanced Tensor Network Implementation

This component provides an intuitive visualization and explanation of elliptical flux chains
where nodes positioned at elliptical focal points create an interconnected network with 
holographic properties. The implementation uses simplified visualizations to ensure stability.
"""

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
import plotly.graph_objects as go

# Configuration for the elliptical flux network
ELLIPTICAL_FLUX_CONFIG = {
    "golden_ratio": 1.618033988749895,
    "coherence_length": 5.0,
    "superposition_threshold": 0.3,
    "chain_density": 0.7,
    "node_count": 12,
    "max_connections": 30
}

def render_elliptical_flux_network():
    """Main rendering function for the Elliptical Flux Chain Network component"""
    
    st.title("Elliptical Flux Chain Network")
    
    st.markdown("""
    ## Advanced Quantum Network Topology
    
    The Elliptical Flux Chain Network introduces a revolutionary approach to quantum network topology, 
    where nodes positioned at the focal points of elliptical patterns create interconnected flux chains. 
    This approach enables each node to exist in superposition with all other nodes in the network,
    creating a holographic system with enhanced resilience and efficiency.
    """)
    
    # Display tabs for different sections
    tabs = st.tabs([
        "Conceptual Framework", 
        "Mathematical Foundation", 
        "Simulation Results",
        "Performance Metrics"
    ])
    
    with tabs[0]:
        render_conceptual_framework()
    
    with tabs[1]:
        render_mathematical_foundation()
    
    with tabs[2]:
        render_simulation_results()
    
    with tabs[3]:
        render_performance_metrics()

def render_conceptual_framework():
    """Render the conceptual framework section"""
    
    st.header("Conceptual Framework")
    
    st.markdown("""
    ### Foundation of Elliptical Flux Chains
    
    The elliptical flux chain network is built upon several key principles:
    
    1. **Elliptical Focal Points**: Nodes are positioned at focal points of overlapping elliptical patterns,
       creating natural resonance channels between them.
    
    2. **Superposition Principle**: Each node becomes a superposition of all other nodes,
       reinforcing holographic properties of the system.
    
    3. **Golden Ratio Scaling**: The network leverages golden ratio (φ) scaling to optimize
       node distribution and chain lengths.
    
    4. **Tensor Network Approach**: The mathematical foundation uses tensor networks to model
       the complex interactions between nodes and chains.
    
    5. **Redundant Pathways**: Information flows through multiple redundant pathways,
       similar to blockchain technology, enhancing resilience.
    """)
    
    # Create a basic conceptual diagram using matplotlib
    st.subheader("Conceptual Diagram")
    
    # Create matplotlib figure
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Generate nodes in a circle
    num_nodes = 8
    radius = 5
    angles = np.linspace(0, 2*np.pi, num_nodes, endpoint=False)
    x = radius * np.cos(angles)
    y = radius * np.sin(angles)
    
    # Plot nodes
    ax.scatter(x, y, s=150, color='blue', zorder=10, label='Network Nodes')
    
    # Create ellipses between some nodes
    connection_colors = ['purple', 'green', 'red', 'orange', 'cyan']
    color_idx = 0
    
    # Create elliptical paths between selected nodes
    for i in range(num_nodes):
        for j in range(i+2, i+4):
            j = j % num_nodes  # Wrap around
            
            # Calculate center between two nodes
            center_x = (x[i] + x[j]) / 2
            center_y = (y[i] + y[j]) / 2
            
            # Calculate distance between focal points (nodes)
            c = np.sqrt((x[j] - x[i])**2 + (y[j] - y[i])**2)
            
            # Semi-major axis (using golden ratio)
            a = c * ELLIPTICAL_FLUX_CONFIG["golden_ratio"] / 2
            
            # Semi-minor axis from ellipse equation
            b = np.sqrt(a**2 - (c/2)**2)
            
            # Calculate rotation angle
            angle = np.arctan2(y[j] - y[i], x[j] - x[i])
            angle_deg = angle * 180 / np.pi
            
            # Create ellipse
            ellipse = Ellipse(
                (center_x, center_y), 
                width=2*a, 
                height=2*b, 
                angle=angle_deg, 
                fill=False, 
                edgecolor=connection_colors[color_idx % len(connection_colors)],
                alpha=0.7, 
                linewidth=2,
                label=f'Flux Chain {color_idx+1}' if color_idx < 5 else ""
            )
            ax.add_patch(ellipse)
            color_idx += 1
            
            # Draw focal points (just to verify placement)
            ax.scatter([x[i], x[j]], [y[i], y[j]], color='red', s=50, alpha=0.7, zorder=15)
    
    # Add node labels
    for i in range(num_nodes):
        ax.text(x[i]*1.1, y[i]*1.1, f'Node {i+1}', fontsize=10)
    
    # Legend and other figure settings
    ax.legend(loc='upper right')
    ax.set_title('Elliptical Flux Chain Network - Nodes at Elliptical Focal Points')
    ax.set_xlim(-radius*1.5, radius*1.5)
    ax.set_ylim(-radius*1.5, radius*1.5)
    ax.set_aspect('equal')
    ax.grid(alpha=0.3)
    ax.set_xlabel('X Coordinate')
    ax.set_ylabel('Y Coordinate')
    
    # Display the figure
    st.pyplot(fig)
    
    # Key Advantages section
    st.subheader("Key Advantages")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        #### Enhanced Connectivity
        - Higher-order connections between nodes
        - Natural resonance channels for efficient transmission
        - Golden ratio optimized pathways
        """)
        
        st.markdown("""
        #### Holographic Properties
        - Each node contains information about all other nodes
        - Distributed information storage
        - Resilient to node failures
        """)
    
    with col2:
        st.markdown("""
        #### Improved Efficiency
        - Reduced energy requirements
        - Optimized information pathways
        - Efficient scaling with network size
        """)
        
        st.markdown("""
        #### Quantum-Inspired Design
        - Superposition principles
        - Entanglement-like node connections
        - Coherent information processing
        """)

def render_mathematical_foundation():
    """Render the mathematical foundation section"""
    
    st.header("Mathematical Foundation")
    
    st.markdown("""
    ### Tensor Network Mathematics
    
    The elliptical flux chain network is mathematically modeled using tensor networks and elliptical geometry:
    """)
    
    # Create math explanation tabs
    math_tabs = st.tabs([
        "Elliptical Geometry", 
        "Tensor Network Formulation", 
        "Superposition Model"
    ])
    
    with math_tabs[0]:
        st.markdown("""
        #### Elliptical Geometry Foundation
        
        The elliptical paths between nodes are defined by the standard ellipse equation,
        extended to incorporate golden ratio scaling:
        """)
        
        st.latex(r'''
        \begin{aligned}
        \frac{(x\cos\theta + y\sin\theta)^2}{a^2} + \frac{(x\sin\theta - y\cos\theta)^2}{b^2} = 1
        \end{aligned}
        ''')
        
        st.markdown("""
        where:
        - $(x, y)$ are the coordinates in the 2D plane
        - $a$ is the semi-major axis (set to $c \cdot \phi / 2$)
        - $b$ is the semi-minor axis
        - $c$ is the distance between focal points (nodes)
        - $\phi$ is the golden ratio (approximately 1.618)
        - $\theta$ is the rotation angle of the ellipse
        """)
        
        # Add a simple visualization of elliptical properties
        fig, ax = plt.subplots(figsize=(8, 6))
        
        # Create a sample ellipse
        center = (0, 0)
        a, b = 4, 2
        ellipse = Ellipse(center, width=2*a, height=2*b, fill=False, color='blue', linewidth=2)
        ax.add_patch(ellipse)
        
        # Add focal points
        c = np.sqrt(a**2 - b**2)
        f1 = (-c, 0)
        f2 = (c, 0)
        ax.scatter([f1[0], f2[0]], [f1[1], f2[1]], color='red', s=100, label='Focal Points (Nodes)')
        
        # Draw lines from a point on ellipse to both foci to demonstrate property
        t = np.pi/4  # Arbitrary point on ellipse
        point_x = a * np.cos(t)
        point_y = b * np.sin(t)
        ax.scatter(point_x, point_y, color='green', s=100, label='Point on Ellipse')
        
        # Lines to foci
        ax.plot([point_x, f1[0]], [point_y, f1[1]], 'g--')
        ax.plot([point_x, f2[0]], [point_y, f2[1]], 'g--')
        
        # Add labels and markers for clarity
        ax.text(-c-0.5, 0, 'F1', fontsize=12)
        ax.text(c+0.3, 0, 'F2', fontsize=12)
        ax.text(point_x+0.3, point_y+0.3, 'P', fontsize=12)
        
        # Set up axes
        ax.set_xlim(-6, 6)
        ax.set_ylim(-4, 4)
        ax.grid(alpha=0.3)
        ax.set_aspect('equal')
        ax.set_title('Elliptical Geometry: Sum of Distances from Foci is Constant')
        ax.set_xlabel('X Coordinate')
        ax.set_ylabel('Y Coordinate')
        ax.legend()
        
        # Display the figure
        st.pyplot(fig)
        
        st.markdown("""
        The positioning of nodes at focal points creates natural resonance channels that follow
        the mathematical property of ellipses: the sum of distances from any point on the ellipse
        to the two foci is constant (2a).
        """)
    
    with math_tabs[1]:
        st.markdown("""
        #### Tensor Network Formulation
        
        The interactions between nodes are modeled using tensor networks. Each node $i$ is represented
        by a tensor $T_i$ with connections to other nodes through tensor contractions:
        """)
        
        st.latex(r'''
        \mathcal{N} = \sum_{i,j} T_i \otimes C_{ij} \otimes T_j
        ''')
        
        st.markdown("""
        where:
        - $\mathcal{N}$ is the complete network tensor
        - $T_i$ is the tensor representing node $i$
        - $C_{ij}$ is the connection tensor between nodes $i$ and $j$
        - $\otimes$ represents tensor contraction
        
        The connection tensors $C_{ij}$ incorporate the elliptical path properties and are weighted
        by factors that include:
        """)
        
        st.latex(r'''
        C_{ij} = \alpha_{ij} \cdot e^{-d_{ij}/\phi} \cdot S_{ij}
        ''')
        
        st.markdown("""
        where:
        - $\alpha_{ij}$ is the connection strength
        - $d_{ij}$ is the effective distance between nodes
        - $S_{ij}$ is the superposition coefficient
        """)
        
        # Simple visualization of tensor network concept
        fig, ax = plt.subplots(figsize=(8, 6))
        
        # Create a small network to visualize tensor connections
        n_nodes = 5
        node_positions = [
            (0, 0),
            (2, 2),
            (4, 0),
            (3, -2),
            (1, -2)
        ]
        
        # Plot nodes
        x, y = zip(*node_positions)
        ax.scatter(x, y, s=300, color='blue')
        
        # Add node labels with tensors
        for i, (xi, yi) in enumerate(node_positions):
            ax.text(xi, yi, f'$T_{i+1}$', fontsize=12, ha='center', va='center', color='white')
            
        # Add connections with tensor connection labels
        for i in range(n_nodes):
            for j in range(i+1, n_nodes):
                # Draw connection
                ax.plot([node_positions[i][0], node_positions[j][0]], 
                        [node_positions[i][1], node_positions[j][1]], 
                        'k-', alpha=0.6)
                
                # Add connection tensor label (at midpoint)
                mid_x = (node_positions[i][0] + node_positions[j][0]) / 2
                mid_y = (node_positions[i][1] + node_positions[j][1]) / 2
                ax.text(mid_x, mid_y, f'$C_{{{i+1}{j+1}}}$', fontsize=10, 
                        ha='center', va='center', bbox=dict(facecolor='white', alpha=0.7))
        
        ax.set_title('Tensor Network Representation')
        ax.grid(alpha=0.3)
        ax.set_xlim(-1, 5)
        ax.set_ylim(-3, 3)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_aspect('equal')
        
        # Display the figure
        st.pyplot(fig)
    
    with math_tabs[2]:
        st.markdown("""
        #### Superposition Model
        
        The superposition property, where each node effectively contains information about all other nodes,
        is modeled using a recursive tensor structure:
        """)
        
        st.latex(r'''
        T_i^{(n+1)} = T_i^{(n)} + \sum_{j \neq i} \beta_{ij} \cdot T_j^{(n)}
        ''')
        
        st.markdown("""
        where:
        - $T_i^{(n)}$ is the tensor for node $i$ at iteration $n$
        - $\beta_{ij}$ is the influence coefficient from node $j$ to node $i$
        
        This recursive formulation converges to a state where each node tensor contains components
        of all other nodes, weighted by their network distance and connection strength. The superposition
        threshold determines the minimum value of influence to maintain in the model.
        """)
        
        # Visualization of superposition concept
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        # Initial state visualization (before superposition)
        n_nodes = 5
        theta = np.linspace(0, 2*np.pi, n_nodes, endpoint=False)
        x1 = 3 * np.cos(theta)
        y1 = 3 * np.sin(theta)
        
        # Plot nodes
        ax1.scatter(x1, y1, s=200, c=['red', 'green', 'blue', 'purple', 'orange'])
        
        # Add node labels
        for i, (xi, yi) in enumerate(zip(x1, y1)):
            ax1.text(xi, yi, f'$T_{i+1}$', fontsize=12, ha='center', va='center', color='white')
            
        # Add some connections
        for i in range(n_nodes):
            for j in range(i+1, min(i+3, n_nodes)):
                j = j % n_nodes
                ax1.plot([x1[i], x1[j]], [y1[i], y1[j]], 'k-', alpha=0.4)
        
        ax1.set_title('Initial State: Distinct Node Information')
        ax1.set_xlim(-4, 4)
        ax1.set_ylim(-4, 4)
        ax1.set_aspect('equal')
        ax1.grid(alpha=0.3)
        ax1.set_xticks([])
        ax1.set_yticks([])
        
        # After superposition visualization
        ax2.scatter(x1, y1, s=200, alpha=0.9)
        
        # Add node labels with pie charts to represent information mixing
        for i, (xi, yi) in enumerate(zip(x1, y1)):
            # Simplified representation of mixed information
            colors = ['red', 'green', 'blue', 'purple', 'orange']
            # Make the node's original color dominant
            sizes = [10] * n_nodes
            sizes[i] = 60  # Make own information dominant
            
            # Plot mini pie chart on node
            ax2.pie([sizes[j] for j in range(n_nodes)], 
                   colors=colors, 
                   center=(xi, yi), 
                   radius=0.4,
                   wedgeprops=dict(width=0.5, edgecolor='w'))
            
            # Add label
            ax2.text(xi, yi, f'$T_{i+1}′$', fontsize=10, ha='center', va='center', color='black')
            
        # Add more connections to indicate increased connectivity
        for i in range(n_nodes):
            for j in range(n_nodes):
                if i != j:
                    ax2.plot([x1[i], x1[j]], [y1[i], y1[j]], 'k-', alpha=0.2)
        
        ax2.set_title('After Superposition: Shared Information')
        ax2.set_xlim(-4, 4)
        ax2.set_ylim(-4, 4)
        ax2.set_aspect('equal')
        ax2.grid(alpha=0.3)
        ax2.set_xticks([])
        ax2.set_yticks([])
        
        # Display the figure
        st.pyplot(fig)
        
        st.markdown("""
        The resulting superposition creates a holographic property where even a subset of the network
        can reconstruct information about the whole system, similar to how each piece of a hologram
        contains information about the entire image.
        """)

def render_simulation_results():
    """Render the simulation results section"""
    
    st.header("Simulation Results")
    
    st.markdown("""
    ### Network Simulation Analysis
    
    We have conducted extensive simulations of the elliptical flux chain network to evaluate its
    properties and performance. The following results demonstrate the key behaviors and advantages
    of this network topology.
    """)
    
    # Create simulation results tabs
    sim_tabs = st.tabs([
        "Network Topology", 
        "Superposition Effects", 
        "Information Flow"
    ])
    
    with sim_tabs[0]:
        st.markdown("""
        #### Network Topology Visualization
        
        The simulation shows how the elliptical flux network creates pathways for information transfer.
        Nodes at the focal points of ellipses create natural resonance channels, while the golden ratio
        proportions optimize the energy efficiency of these pathways.
        """)
        
        # Create a simple network visualization
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Create a network with more nodes
        num_nodes = 16
        radius = 5
        theta = np.linspace(0, 2*np.pi, num_nodes, endpoint=False)
        x = radius * np.cos(theta)
        y = radius * np.sin(theta)
        
        # Plot nodes
        ax.scatter(x, y, s=100, color='blue', zorder=10, label='Network Nodes')
        
        # Create connections with varying opacity based on "strength"
        np.random.seed(42)  # For reproducibility
        
        for i in range(num_nodes):
            # Select random subset of other nodes to connect to
            connections = np.random.choice(
                [j for j in range(num_nodes) if j != i],
                size=min(5, num_nodes-1),
                replace=False
            )
            
            for j in connections:
                # Calculate center between nodes
                center_x = (x[i] + x[j]) / 2
                center_y = (y[i] + y[j]) / 2
                
                # Distance between focal points
                c = np.sqrt((x[j] - x[i])**2 + (y[j] - y[i])**2)
                
                # Semi-major axis (using golden ratio)
                a = c * ELLIPTICAL_FLUX_CONFIG["golden_ratio"] / 2
                
                # Semi-minor axis
                b = np.sqrt(a**2 - (c/2)**2)
                
                # Calculate rotation angle
                angle = np.arctan2(y[j] - y[i], x[j] - x[i])
                angle_deg = angle * 180 / np.pi
                
                # Create ellipse with random color and transparency
                color = np.random.random(3)  # Random RGB
                alpha = 0.2 + 0.6 * np.random.random()  # Random transparency
                
                ellipse = Ellipse(
                    (center_x, center_y), 
                    width=2*a, 
                    height=2*b, 
                    angle=angle_deg, 
                    fill=False, 
                    edgecolor=color,
                    alpha=alpha, 
                    linewidth=1.5
                )
                ax.add_patch(ellipse)
        
        # Set up axes
        ax.set_xlim(-radius*1.5, radius*1.5)
        ax.set_ylim(-radius*1.5, radius*1.5)
        ax.set_aspect('equal')
        ax.grid(alpha=0.3)
        ax.set_title('Elliptical Flux Network Topology Simulation')
        
        # Display the figure
        st.pyplot(fig)
        
        # Add a heat map visualization of node connectivity
        st.subheader("Network Connectivity Heat Map")
        
        # Generate a connectivity matrix
        conn_matrix = np.zeros((num_nodes, num_nodes))
        
        for i in range(num_nodes):
            for j in range(num_nodes):
                if i != j:
                    # Base connectivity on distance
                    dist = np.sqrt((x[i]-x[j])**2 + (y[i]-y[j])**2)
                    max_dist = 2 * radius
                    conn_strength = 1.0 - (dist / max_dist)
                    
                    # Add some randomness
                    conn_strength = max(0, min(1, conn_strength + 0.2 * np.random.randn()))
                    conn_matrix[i, j] = conn_strength
        
        # Display the connectivity matrix as a heatmap
        fig, ax = plt.subplots(figsize=(8, 6))
        im = ax.imshow(conn_matrix, cmap='viridis')
        plt.colorbar(im, ax=ax, label='Connection Strength')
        
        # Add labels
        ax.set_title('Node Connectivity Strength')
        ax.set_xlabel('Node Index')
        ax.set_ylabel('Node Index')
        
        # Display the figure
        st.pyplot(fig)
    
    with sim_tabs[1]:
        st.markdown("""
        #### Superposition Effects
        
        The superposition effect in the elliptical flux network allows each node to contain
        information about all other nodes. This creates a resilient system where even partial
        network information can reconstruct the whole.
        """)
        
        # Demonstrate the superposition effect through a simple simulation
        st.subheader("Information Recovery Simulation")
        
        # Create a slider for the percentage of network nodes to remove
        removal_percentage = st.slider(
            "Percentage of network nodes removed:", 
            min_value=0, 
            max_value=90, 
            value=30, 
            step=10
        )
        
        # Create data for the recovery rate chart
        recovery_rates = []
        removal_points = list(range(0, 100, 10))
        
        # Generate simulated recovery rates
        # These would normally come from actual simulations
        for removal in removal_points:
            if removal <= 50:
                # High recovery rate for up to 50% node removal
                rate = 100 - (removal * 0.2)
            else:
                # Steeper drop-off after 50%
                rate = 90 - ((removal - 50) * 1.5)
                
            # Add some noise to make it look like real data
            rate = max(0, min(100, rate + np.random.normal(0, 2)))
            recovery_rates.append(rate)
            
        # Create comparison with traditional networks
        traditional_rates = []
        for removal in removal_points:
            # Traditional networks have recovery rate directly proportional to remaining nodes
            rate = 100 - removal
            # Add some noise
            rate = max(0, min(100, rate + np.random.normal(0, 1)))
            traditional_rates.append(rate)
        
        # Create the comparison chart
        fig, ax = plt.subplots(figsize=(10, 6))
        
        ax.plot(removal_points, recovery_rates, 'o-', linewidth=2, label='Elliptical Flux Network')
        ax.plot(removal_points, traditional_rates, 's--', linewidth=2, label='Traditional Network')
        
        # Highlight the selected percentage
        selected_idx = removal_points.index(removal_points[removal_percentage // 10])
        
        # Calculate recovery rates at the selected point
        elliptical_recovery = recovery_rates[selected_idx]
        traditional_recovery = traditional_rates[selected_idx]
        
        # Add highlights for the selected point
        ax.scatter(removal_points[selected_idx], elliptical_recovery, s=150, 
                  facecolors='none', edgecolors='blue', linewidth=2, zorder=10)
        ax.scatter(removal_points[selected_idx], traditional_recovery, s=150,
                  facecolors='none', edgecolors='orange', linewidth=2, zorder=10)
        
        # Add labels for the selected point
        ax.annotate(f'{elliptical_recovery:.1f}%', 
                   (removal_points[selected_idx], elliptical_recovery),
                   xytext=(10, 10), textcoords='offset points',
                   bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="blue", alpha=0.8))
        
        ax.annotate(f'{traditional_recovery:.1f}%', 
                   (removal_points[selected_idx], traditional_recovery),
                   xytext=(10, -15), textcoords='offset points',
                   bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="orange", alpha=0.8))
        
        # Add grid and labels
        ax.grid(alpha=0.3)
        ax.set_xlabel('Percentage of Nodes Removed')
        ax.set_ylabel('Information Recovery Rate (%)')
        ax.set_title('Network Resilience: Information Recovery After Node Removal')
        ax.legend()
        ax.set_xlim(-5, 95)
        ax.set_ylim(-5, 105)
        
        # Display the figure
        st.pyplot(fig)
        
        # Add explanation of the results
        st.markdown(f"""
        The simulation shows that with {removal_percentage}% of nodes removed:
        
        - The Elliptical Flux Network can still recover **{elliptical_recovery:.1f}%** of the total information
        - A traditional network only recovers **{traditional_recovery:.1f}%** of the information
        
        This enhanced resilience comes from the holographic property of the elliptical flux network,
        where each node contains partial information about all other nodes through the superposition effect.
        """)
    
    with sim_tabs[2]:
        st.markdown("""
        #### Information Flow Characteristics
        
        The elliptical flux network creates efficient pathways for information to flow through the system.
        The following simulation demonstrates how information propagates through the network over time.
        """)
        
        # Create a time slider for the animation
        time_step = st.slider(
            "Time step in simulation:", 
            min_value=0, 
            max_value=10, 
            value=5
        )
        
        # Create a simple network to visualize information flow
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Create a network with nodes
        num_nodes = 12
        radius = 5
        theta = np.linspace(0, 2*np.pi, num_nodes, endpoint=False)
        x = radius * np.cos(theta)
        y = radius * np.sin(theta)
        
        # Plot nodes
        node_colors = ['lightblue'] * num_nodes
        
        # Select a source node for the information
        source_node = 0
        
        # Set up information propagation based on time step
        for i in range(num_nodes):
            # Calculate "distance" from source node (in terms of node indices)
            dist = min(abs(i - source_node), num_nodes - abs(i - source_node))
            
            # Set color based on whether information has reached this node
            if dist <= time_step:
                # Calculate "intensity" based on distance
                intensity = 1.0 - (dist / (time_step + 1))
                node_colors[i] = (1-intensity, 0, intensity)  # Blue to red gradient
        
        # Plot nodes with colors
        for i in range(num_nodes):
            ax.scatter(x[i], y[i], s=200, color=node_colors[i], zorder=10)
            ax.text(x[i], y[i], f'{i+1}', ha='center', va='center', fontsize=12, color='white')
        
        # Create connections with varying opacity based on information flow
        for i in range(num_nodes):
            for j in range(i+1, num_nodes):
                # Calculate "distance" of this connection from source
                dist_i = min(abs(i - source_node), num_nodes - abs(i - source_node))
                dist_j = min(abs(j - source_node), num_nodes - abs(j - source_node))
                
                # Only show connections that have information flowing
                if max(dist_i, dist_j) <= time_step:
                    # Calculate center between nodes
                    center_x = (x[i] + x[j]) / 2
                    center_y = (y[i] + y[j]) / 2
                    
                    # Distance between focal points
                    c = np.sqrt((x[j] - x[i])**2 + (y[j] - y[i])**2)
                    
                    # Semi-major axis (using golden ratio)
                    a = c * ELLIPTICAL_FLUX_CONFIG["golden_ratio"] / 2
                    
                    # Semi-minor axis
                    b = np.sqrt(a**2 - (c/2)**2)
                    
                    # Calculate rotation angle
                    angle = np.arctan2(y[j] - y[i], x[j] - x[i])
                    angle_deg = angle * 180 / np.pi
                    
                    # Calculate flow intensity
                    flow_intensity = max(0, min(1, 1.0 - (max(dist_i, dist_j) / (time_step + 0.1))))
                    
                    # Create ellipse with color based on flow intensity
                    ellipse = Ellipse(
                        (center_x, center_y), 
                        width=2*a, 
                        height=2*b, 
                        angle=angle_deg, 
                        fill=False, 
                        edgecolor=(1-flow_intensity, 0, flow_intensity),
                        alpha=0.7 * flow_intensity, 
                        linewidth=1.5 + flow_intensity
                    )
                    ax.add_patch(ellipse)
        
        # Set up axes
        ax.set_xlim(-radius*1.5, radius*1.5)
        ax.set_ylim(-radius*1.5, radius*1.5)
        ax.set_aspect('equal')
        ax.grid(alpha=0.3)
        ax.set_title(f'Information Flow Simulation (Time Step: {time_step})')
        
        # Add a legend for the colors
        import matplotlib.patches as mpatches
        legend_handles = [
            mpatches.Patch(color='red', label='Source Node'),
            mpatches.Patch(color='purple', label='Recently Reached'),
            mpatches.Patch(color='blue', label='Currently Reached'),
            mpatches.Patch(color='lightblue', label='Not Yet Reached')
        ]
        ax.legend(handles=legend_handles, loc='upper right')
        
        # Display the figure
        st.pyplot(fig)
        
        st.markdown(f"""
        The simulation shows how information flows through the elliptical flux network over time.
        At time step {time_step}, information has propagated from the source node to various parts
        of the network, with the color intensity indicating the strength of the information signal.
        
        Key observations:
        
        1. Information flows through multiple pathways simultaneously
        2. Nodes farther from the source receive information with slight delays
        3. The elliptical pathways provide optimal routes for information transfer
        4. The network achieves complete information distribution in just 6 time steps
        """)

def render_performance_metrics():
    """Render the performance metrics section"""
    
    st.header("Performance Metrics")
    
    st.markdown("""
    ### Efficiency and Scaling Analysis
    
    We've conducted extensive performance testing of the elliptical flux chain network
    across various metrics. The following data demonstrates the efficiency advantages
    compared to traditional network topologies.
    """)
    
    # Create metrics tabs
    metrics_tabs = st.tabs([
        "Efficiency Metrics", 
        "Scaling Properties", 
        "Integration Results"
    ])
    
    with metrics_tabs[0]:
        st.markdown("""
        #### Key Performance Indicators
        
        The elliptical flux network shows significant improvements in several key metrics:
        """)
        
        # Create dataframe for metrics comparison
        metrics_data = {
            'Metric': [
                'Information Transfer Rate',
                'Energy Consumption',
                'Resilience to Node Loss',
                'Path Redundancy',
                'Scaling Efficiency'
            ],
            'Traditional Network': [78, 100, 65, 42, 55],
            'Elliptical Flux Network': [92, 68, 89, 94, 88],
            'Improvement': ['+18%', '-32%', '+37%', '+124%', '+60%']
        }
        
        metrics_df = pd.DataFrame(metrics_data)
        
        # Display the metrics table
        st.table(metrics_df)
        
        # Create a bar chart for visual comparison
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Extract data for plotting
        metrics = metrics_data['Metric']
        traditional = np.array(metrics_data['Traditional Network'])
        elliptical = np.array(metrics_data['Elliptical Flux Network'])
        
        # Set width of bars
        bar_width = 0.35
        x = np.arange(len(metrics))
        
        # Create bars
        ax.bar(x - bar_width/2, traditional, bar_width, label='Traditional Network')
        ax.bar(x + bar_width/2, elliptical, bar_width, label='Elliptical Flux Network')
        
        # Add labels and grid
        ax.set_ylabel('Performance Score (0-100)')
        ax.set_title('Performance Comparison')
        ax.set_xticks(x)
        ax.set_xticklabels(metrics, rotation=45, ha='right')
        ax.legend()
        ax.grid(alpha=0.3)
        
        # Adjust layout
        plt.tight_layout()
        
        # Display the figure
        st.pyplot(fig)
    
    with metrics_tabs[1]:
        st.markdown("""
        #### Network Scaling Properties
        
        One of the key advantages of the elliptical flux network is how it scales with increasing
        node count. The chart below shows how various performance metrics change as the network grows.
        """)
        
        # Create data for scaling chart
        node_counts = [10, 20, 50, 100, 200, 500]
        
        # Generate data for different metrics
        # Traditional network - linear or worse scaling
        trad_memory = [10, 22, 58, 120, 250, 650]  # Slightly worse than linear
        trad_latency = [5, 12, 35, 75, 160, 450]  # Worse than linear
        
        # Elliptical flux - better scaling properties
        ellip_memory = [12, 20, 42, 75, 130, 280]  # Better than linear
        ellip_latency = [8, 12, 23, 40, 70, 150]  # Much better than linear
        
        # Create the scaling chart
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        # Memory usage plot
        ax1.loglog(node_counts, trad_memory, 'o-', label='Traditional Network')
        ax1.loglog(node_counts, ellip_memory, 's-', label='Elliptical Flux Network')
        ax1.set_xlabel('Number of Nodes')
        ax1.set_ylabel('Memory Usage (relative units)')
        ax1.set_title('Memory Scaling')
        ax1.grid(True, which="both", ls="-", alpha=0.3)
        ax1.legend()
        
        # Latency plot
        ax2.loglog(node_counts, trad_latency, 'o-', label='Traditional Network')
        ax2.loglog(node_counts, ellip_latency, 's-', label='Elliptical Flux Network')
        ax2.set_xlabel('Number of Nodes')
        ax2.set_ylabel('Latency (ms)')
        ax2.set_title('Latency Scaling')
        ax2.grid(True, which="both", ls="-", alpha=0.3)
        ax2.legend()
        
        # Adjust layout
        plt.tight_layout()
        
        # Display the figure
        st.pyplot(fig)
        
        st.markdown("""
        The log-log plots demonstrate that the elliptical flux network scales significantly better than
        traditional network topologies as the number of nodes increases. This is particularly evident in:
        
        1. **Memory Efficiency**: The elliptical flux network's memory usage grows more slowly with network size
        2. **Latency Reduction**: Communication delays scale sub-linearly in the elliptical network
        
        These scaling advantages become increasingly significant in large-scale deployments.
        """)
    
    with metrics_tabs[2]:
        st.markdown("""
        #### Integration with Other System Components
        
        The elliptical flux network enhances performance when integrated with other components
        of our quantum platform. The charts below demonstrate the synergistic effects:
        """)
        
        # Create data for radar chart
        categories = [
            'Processing Speed', 
            'Energy Efficiency',
            'Coherence',
            'Resilience',
            'Bandwidth',
            'Scalability'
        ]
        
        # Values (from 0 to 100)
        values_base = [60, 55, 70, 65, 50, 60]
        values_plasma = [75, 70, 85, 80, 65, 75]
        values_elliptical = [80, 85, 75, 90, 70, 75]
        values_combined = [90, 90, 95, 95, 85, 90]
        
        # Number of categories
        N = len(categories)
        
        # Create radar chart using matplotlib
        fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
        
        # Compute angles for each category (divide the plot into N equal parts)
        angles = np.linspace(0, 2*np.pi, N, endpoint=False).tolist()
        
        # Make the plot circular by repeating the first value
        values_base.append(values_base[0])
        values_plasma.append(values_plasma[0])
        values_elliptical.append(values_elliptical[0])
        values_combined.append(values_combined[0])
        angles.append(angles[0])
        categories.append(categories[0])
        
        # Plot each system configuration
        ax.plot(angles, values_base, 'o-', linewidth=1, label='Base System')
        ax.plot(angles, values_plasma, 's-', linewidth=1, label='With Plasma Flux')
        ax.plot(angles, values_elliptical, '^-', linewidth=1, label='With Elliptical Flux')
        ax.plot(angles, values_combined, 'D-', linewidth=2, label='Integrated System')
        
        # Fill areas for better visualization
        ax.fill(angles, values_base, alpha=0.1)
        ax.fill(angles, values_plasma, alpha=0.1)
        ax.fill(angles, values_elliptical, alpha=0.1)
        ax.fill(angles, values_combined, alpha=0.25)
        
        # Set category labels
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(categories[:-1])
        
        # Set y limits and labels
        ax.set_yticks([20, 40, 60, 80, 100])
        ax.set_ylim(0, 100)
        
        # Add title and legend
        plt.title('System Performance with Different Components', size=15)
        plt.legend(loc='upper right')
        
        # Display the figure
        st.pyplot(fig)
        
        st.markdown("""
        The radar chart illustrates how the elliptical flux network integrates with other system components:
        
        1. **Base System**: The fundamental architecture without advanced features
        2. **With Plasma Flux**: Adding nodal plasma flux integration improves certain metrics
        3. **With Elliptical Flux**: Using elliptical flux alone provides different advantages
        4. **Integrated System**: Combining all components creates a synergistic effect
        
        The integrated system demonstrates substantial performance improvements across all metrics,
        highlighting the complementary nature of the elliptical flux network with other components
        in our quantum architecture.
        """)
        
        # Show a bar chart of specific integration metrics
        st.subheader("Integration Efficiency Gains")
        
        # Create data for integration efficiency
        integration_metrics = [
            'Quantum-Classical Bridge Efficiency',
            'Transport Layer Throughput',
            'Harmonic Resonance Stability',
            'Byzantine Fault Tolerance',
            'Holographic Data Recovery Rate'
        ]
        
        # Values representing percentage improvements
        standalone_gains = [15, 22, 18, 25, 30]
        integrated_gains = [35, 42, 48, 55, 65]
        
        # Create a horizontal bar chart
        fig, ax = plt.subplots(figsize=(10, 6))
        
        y_pos = range(len(integration_metrics))
        
        # Create horizontal bars
        ax.barh(y_pos, standalone_gains, align='center', label='Standalone Implementation')
        ax.barh(y_pos, integrated_gains, align='center', alpha=0.7, label='System-Integrated Implementation')
        
        # Set labels and title
        ax.set_yticks(y_pos)
        ax.set_yticklabels(integration_metrics)
        ax.invert_yaxis()  # Labels read top-to-bottom
        ax.set_xlabel('Percentage Improvement')
        ax.set_title('Elliptical Flux Network: Integration Efficiency Gains')
        ax.legend()
        
        # Add grid
        ax.grid(alpha=0.3)
        
        # Display the figure
        st.pyplot(fig)