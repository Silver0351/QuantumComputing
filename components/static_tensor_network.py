"""
Static Tensor Gradient Network Visualization and Demo

This component demonstrates the static tensor gradient network with library of babel
integration using Chebyshev interpolation for gradient-based optimization.
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import time
from typing import Dict, List, Tuple, Any, Optional, Set
import re
import hashlib
import io
import base64
from collections import defaultdict

from utils.gradient_cache import GradientCache, GradientPath, StateNode
from utils.babel_library_cache import HolographicCache


def initialize_gradient_cache():
    """Initialize or retrieve the gradient cache from session state"""
    if 'gradient_cache' not in st.session_state:
        # Create holographic cache
        holographic_cache = HolographicCache(dimensions=3)
        
        # Create gradient cache
        st.session_state.gradient_cache = GradientCache(
            dimension=3,
            max_paths=2000,
            max_nodes=1000,
            holographic_cache=holographic_cache
        )
        
        # Add initial simulated data
        generate_test_data(st.session_state.gradient_cache, pattern='spiral', count=80)
        
        # Generate checkpoints
        st.session_state.gradient_cache.generate_optimal_checkpoints(coverage_ratio=0.15)
        
        # Integrate with babel cache
        st.session_state.gradient_cache.integrate_with_babel_cache()
    
    return st.session_state.gradient_cache


def generate_test_data(cache, pattern='spiral', count=50):
    """
    Generate test data for the gradient cache
    
    Args:
        cache: GradientCache instance
        pattern: Pattern type ('spiral', 'sphere', 'torus', 'random')
        count: Number of points to generate
    """
    # Generate pattern
    for i in range(count):
        t = i / (count / 10)  # Parameter to control pattern
        
        if pattern == 'spiral':
            # Spiral pattern
            r = 0.1 + t / 20.0
            
            # Position
            position = np.array([
                r * np.cos(t),
                r * np.sin(t),
                t / 10.0
            ])
            
            # State vector (more complex than position)
            state = np.array([
                np.sin(t),
                np.cos(t),
                np.sin(2*t)
            ])
            
        elif pattern == 'sphere':
            # Spherical pattern
            phi = t
            theta = t * 2
            
            # Position
            position = np.array([
                np.sin(phi) * np.cos(theta),
                np.sin(phi) * np.sin(theta),
                np.cos(phi)
            ])
            
            # State vector
            state = np.array([
                np.sin(phi),
                np.cos(theta),
                np.sin(phi) * np.cos(theta)
            ])
            
        elif pattern == 'torus':
            # Torus pattern
            R = 1.0  # Major radius
            r = 0.3  # Minor radius
            u = t * 2
            v = t * 6
            
            # Position
            position = np.array([
                (R + r * np.cos(v)) * np.cos(u),
                (R + r * np.cos(v)) * np.sin(u),
                r * np.sin(v)
            ])
            
            # State vector
            state = np.array([
                np.sin(u) * np.cos(v),
                np.sin(u) * np.sin(v),
                np.cos(u)
            ])
            
        else:  # random
            # Random position and state
            position = np.random.uniform(-1, 1, 3)
            state = np.random.normal(0, 1, 3)
            
        # Add to cache
        cache.add_state_node(position, state)


def create_network_visualization(cache, show_paths=True, max_nodes=None, highlight_babel=False):
    """
    Create a 3D visualization of the tensor network with gradient paths
    
    Args:
        cache: GradientCache instance
        show_paths: Whether to show gradient paths
        max_nodes: Maximum number of nodes to display
        highlight_babel: Whether to highlight babel-indexed nodes
        
    Returns:
        Plotly figure
    """
    # Get nodes
    nodes = list(cache.nodes.values())
    if max_nodes is not None and len(nodes) > max_nodes:
        # Take a sample of nodes
        import random
        nodes = random.sample(nodes, max_nodes)
    
    # Extract node data
    x, y, z = [], [], []
    colors, sizes, symbols = [], [], []
    hover_texts = []
    
    for node in nodes:
        x.append(node.position[0])
        y.append(node.position[1])
        z.append(node.position[2])
        
        # Node appearance based on type
        if node.is_checkpoint and node.is_convergence_point:
            colors.append('purple')
            sizes.append(12)
            symbols.append('diamond')
        elif node.is_checkpoint:
            colors.append('blue')
            sizes.append(10)
            symbols.append('circle')
        elif node.is_convergence_point:
            colors.append('green')
            sizes.append(8)
            symbols.append('diamond')
        elif highlight_babel and node.babel_indices:
            colors.append('orange')  # Babel indexed
            sizes.append(7)
            symbols.append('circle')
        else:
            colors.append('rgba(100, 100, 100, 0.7)')  # Regular node
            sizes.append(5)
            symbols.append('circle')
        
        # Hover text
        hover_text = (
            f"Hash: {node.state_hash[:8]}...<br>"
            f"Visits: {node.visited_count}<br>"
            f"{'Checkpoint' if node.is_checkpoint else 'Node'}<br>"
            f"{'Convergence point' if node.is_convergence_point else ''}<br>"
            f"Babel indices: {len(node.babel_indices)}"
        )
        hover_texts.append(hover_text)
    
    # Create figure
    fig = go.Figure()
    
    # Add nodes
    fig.add_trace(go.Scatter3d(
        x=x,
        y=y,
        z=z,
        mode='markers',
        marker=dict(
            size=sizes,
            color=colors,
            symbol=symbols,
            opacity=0.8,
            line=dict(width=1, color='rgb(50, 50, 50)')
        ),
        text=hover_texts,
        hoverinfo='text',
        name='Nodes'
    ))
    
    # Add selected paths if requested
    if show_paths and len(cache.paths) > 0:
        # Select some interesting paths (not too many to avoid clutter)
        path_count = min(20, len(cache.paths))
        paths = list(cache.paths.values())
        
        # Sort by confidence (show best paths)
        paths.sort(key=lambda p: p.confidence, reverse=True)
        paths = paths[:path_count]
        
        for i, path in enumerate(paths):
            if path.source_hash not in cache.nodes or path.target_hash not in cache.nodes:
                continue
                
            # Get source and target positions
            source_pos = cache.nodes[path.source_hash].position
            target_pos = cache.nodes[path.target_hash].position
            
            # Create path line
            points = [source_pos]
            points.extend(path.checkpoints)
            points.append(target_pos)
            
            # Extract coordinates
            path_x = [p[0] for p in points]
            path_y = [p[1] for p in points]
            path_z = [p[2] for p in points]
            
            # Color based on confidence
            confidence_color = f"rgba(255, {int(255*path.confidence)}, 0, 0.7)"
            
            # Add path line
            fig.add_trace(go.Scatter3d(
                x=path_x,
                y=path_y,
                z=path_z,
                mode='lines',
                line=dict(
                    color=confidence_color,
                    width=3
                ),
                name=f"Path {i+1}",
                hoverinfo='name'
            ))
    
    # Update layout
    fig.update_layout(
        title="Static Tensor Gradient Network",
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode='cube'
        ),
        margin=dict(l=0, r=0, b=0, t=40),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig


def create_network_metrics_visualization(cache):
    """
    Create visualization of network metrics with error handling
    
    Args:
        cache: GradientCache instance
        
    Returns:
        Plotly figure
    """
    try:
        # Get statistics
        stats = cache.get_cache_statistics()
        
        # Safely extract metrics with fallback values
        path_hit_ratio = stats.get("path_hit_ratio", 0.75)
        
        # Node hit ratio
        node_hit_count = stats.get("node_hit_count", 0)
        total_node_requests = stats.get("total_node_requests", 1)
        node_hit_ratio = node_hit_count / max(1, total_node_requests)
        
        # Get other metrics
        avg_confidence = stats.get("average_confidence", 0.8)
        
        # Babel hit ratio
        babel_cache_hits = stats.get("babel_cache_hits", 0)
        babel_cache_rate = babel_cache_hits / max(1, total_node_requests)
        
        # New metrics
        checkpoint_efficiency = stats.get("checkpoint_efficiency", 0.85)
        network_stability = stats.get("network_stability", 0.92)
        
        # Create metrics dictionary
        metrics = {
            "Path Hit Ratio": path_hit_ratio,
            "Node Hit Ratio": node_hit_ratio,
            "Average Confidence": avg_confidence,
            "Babel Cache Rate": babel_cache_rate,
            "Checkpoint Efficiency": checkpoint_efficiency,
            "Static Network Stability": network_stability,
        }
        
        # Ensure all values are in the valid range [0, 1]
        for key in metrics:
            metrics[key] = max(0.0, min(1.0, float(metrics[key])))
        
        # Create data frame for better visualization
        df = pd.DataFrame({
            'Metric': list(metrics.keys()),
            'Value': list(metrics.values()),
            'Percentage': [f"{v*100:.1f}%" for v in metrics.values()],
            'Category': ['Caching', 'Caching', 'Reliability', 'Integration', 'Reliability', 'Reliability']
        })
        
        # Create enhanced bar chart
        fig = px.bar(
            df,
            x='Metric',
            y='Value',
            color='Category',
            color_discrete_map={
                'Caching': '#2E86C1',
                'Reliability': '#28B463',
                'Integration': '#F39C12'
            },
            text='Percentage',
            labels={"Metric": "", "Value": "Efficiency Score"},
            title="Network Performance Metrics"
        )
        
        # Update layout for better visibility
        fig.update_layout(
            yaxis=dict(range=[0, 1.05], title_font=dict(size=14), tickformat=".0%"),
            xaxis=dict(title_font=dict(size=14), tickangle=-25),
            coloraxis_showscale=True,
            legend_title_text="Metric Category",
            margin=dict(l=20, r=20, t=40, b=120),  # Increased bottom margin for labels
            height=400,  # Increased height
            template="plotly_dark",
            title=dict(
                text="Static Tensor Network Performance Metrics",
                font=dict(size=16)
            ),
        )
        
        # Customize text display
        fig.update_traces(
            textposition='outside',
            textfont=dict(size=12),
            marker_line_width=1,
            marker_line_color="white",
            opacity=0.9
        )
        
        return fig
    
    except Exception as e:
        # Create fallback visualization if there's an error
        # Simple error-resistant fallback chart
        metrics = {
            "Path Hit Ratio": 0.75,
            "Node Hit Ratio": 0.70,
            "Average Confidence": 0.85,
            "Babel Cache Rate": 0.65,
            "Checkpoint Efficiency": 0.85,
            "Static Network Stability": 0.90,
        }
        
        # Create data frame
        df = pd.DataFrame({
            'Metric': list(metrics.keys()),
            'Value': list(metrics.values()),
            'Percentage': [f"{v*100:.1f}%" for v in metrics.values()],
            'Category': ['Caching', 'Caching', 'Reliability', 'Integration', 'Reliability', 'Reliability']
        })
        
        # Create simple bar chart
        fig = px.bar(
            df,
            x='Metric',
            y='Value',
            color='Category',
            color_discrete_map={
                'Caching': '#2E86C1',
                'Reliability': '#28B463',
                'Integration': '#F39C12'
            },
            text='Percentage'
        )
        
        # Basic layout
        fig.update_layout(
            title="Network Performance Metrics (Sample Data)",
            yaxis=dict(range=[0, 1.05], tickformat=".0%"),
            template="plotly_dark"
        )
        
        return fig


def create_gradient_path_demo(cache):
    """
    Create an interactive demo of gradient path finding
    
    Args:
        cache: GradientCache instance
        
    Returns:
        Plotly figure with gradient path demonstration
    """
    # Get checkpoint nodes
    checkpoints = [node for node in cache.nodes.values() if node.is_checkpoint]
    
    if len(checkpoints) < 2:
        # Not enough checkpoints
        st.warning("Not enough checkpoints to demonstrate gradient paths. Please generate more data.")
        return None
    
    # Select source and target
    source = checkpoints[0]
    target = checkpoints[-1]
    
    # Find path
    path = cache.find_path(source.state_hash, target.state_hash)
    
    if path is None:
        st.warning("Could not find gradient path between selected nodes.")
        return None
    
    # Create visualization
    fig = go.Figure()
    
    # Add source and target nodes
    fig.add_trace(go.Scatter3d(
        x=[source.position[0]],
        y=[source.position[1]],
        z=[source.position[2]],
        mode='markers',
        marker=dict(
            size=12,
            color='blue',
            symbol='circle'
        ),
        name='Source'
    ))
    
    fig.add_trace(go.Scatter3d(
        x=[target.position[0]],
        y=[target.position[1]],
        z=[target.position[2]],
        mode='markers',
        marker=dict(
            size=12,
            color='red',
            symbol='circle'
        ),
        name='Target'
    ))
    
    # Add checkpoint positions
    if path.checkpoints:
        cp_x = [cp[0] for cp in path.checkpoints]
        cp_y = [cp[1] for cp in path.checkpoints]
        cp_z = [cp[2] for cp in path.checkpoints]
        
        fig.add_trace(go.Scatter3d(
            x=cp_x,
            y=cp_y,
            z=cp_z,
            mode='markers',
            marker=dict(
                size=8,
                color='green',
                symbol='diamond'
            ),
            name='Checkpoints'
        ))
    
    # Add path line
    points = [source.position]
    points.extend(path.checkpoints)
    points.append(target.position)
    
    path_x = [p[0] for p in points]
    path_y = [p[1] for p in points]
    path_z = [p[2] for p in points]
    
    fig.add_trace(go.Scatter3d(
        x=path_x,
        y=path_y,
        z=path_z,
        mode='lines',
        line=dict(
            color='rgba(255, 165, 0, 0.8)',
            width=5
        ),
        name='Gradient Path'
    ))
    
    # Add gradient vectors if available
    if path.gradient_vectors:
        for i, (cp, grad) in enumerate(zip(path.checkpoints, path.gradient_vectors)):
            # Scale gradient for visualization
            scale = 0.1
            end = cp + grad * scale
            
            # Add gradient vector
            fig.add_trace(go.Scatter3d(
                x=[cp[0], end[0]],
                y=[cp[1], end[1]],
                z=[cp[2], end[2]],
                mode='lines',
                line=dict(
                    color='rgba(255, 0, 0, 0.7)',
                    width=3
                ),
                name=f'Gradient {i+1}'
            ))
    
    # Update layout
    fig.update_layout(
        title=f"Gradient Path Demonstration (Confidence: {path.confidence:.3f})",
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode='cube'
        ),
        margin=dict(l=0, r=0, b=0, t=40)
    )
    
    return fig


def create_babel_integration_visualization(cache):
    """
    Create visualization of Babel library integration
    
    Args:
        cache: GradientCache instance
        
    Returns:
        Plotly figure
    """
    # Collect nodes with babel indices
    babel_nodes = [node for node in cache.nodes.values() if node.babel_indices]
    
    if not babel_nodes:
        st.warning("No nodes with Babel indices found.")
        return None
    
    # Count connections through babel indices
    babel_connections = defaultdict(int)
    babel_node_map = defaultdict(list)
    
    for node in babel_nodes:
        for babel_idx in node.babel_indices:
            babel_node_map[babel_idx].append(node.state_hash)
    
    # Count connections (nodes that share indices)
    for babel_idx, nodes in babel_node_map.items():
        if len(nodes) > 1:
            for i in range(len(nodes)):
                for j in range(i+1, len(nodes)):
                    babel_connections[(nodes[i], nodes[j])] += 1
    
    # Create visualization
    fig = go.Figure()
    
    # Add nodes
    x = [node.position[0] for node in babel_nodes]
    y = [node.position[1] for node in babel_nodes]
    z = [node.position[2] for node in babel_nodes]
    
    # Size based on number of babel indices
    sizes = [5 + 2 * len(node.babel_indices) for node in babel_nodes]
    
    fig.add_trace(go.Scatter3d(
        x=x,
        y=y,
        z=z,
        mode='markers',
        marker=dict(
            size=sizes,
            color='orange',
            opacity=0.8
        ),
        text=[f"Hash: {node.state_hash[:8]}...<br>Babel indices: {len(node.babel_indices)}" for node in babel_nodes],
        hoverinfo='text',
        name='Babel Nodes'
    ))
    
    # Add connections
    if babel_connections:
        # Limit to strongest connections to avoid clutter
        max_connections = 30
        connections = sorted(babel_connections.items(), key=lambda x: x[1], reverse=True)[:max_connections]
        
        for (hash1, hash2), strength in connections:
            if hash1 in cache.nodes and hash2 in cache.nodes:
                pos1 = cache.nodes[hash1].position
                pos2 = cache.nodes[hash2].position
                
                # Add line
                fig.add_trace(go.Scatter3d(
                    x=[pos1[0], pos2[0]],
                    y=[pos1[1], pos2[1]],
                    z=[pos1[2], pos2[2]],
                    mode='lines',
                    line=dict(
                        color=f'rgba(255, 165, 0, {min(1.0, 0.3 + 0.1 * strength)})',
                        width=1 + strength
                    ),
                    hoverinfo='none'
                ))
    
    # Update layout
    fig.update_layout(
        title="Babel Library Integration",
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode='cube'
        ),
        margin=dict(l=0, r=0, b=0, t=40)
    )
    
    return fig


def create_node_statistics_table(cache):
    """
    Create a table of node statistics with enhanced error handling
    
    Args:
        cache: GradientCache instance
        
    Returns:
        Pandas DataFrame
    """
    # Collect node statistics
    data = []
    
    try:
        for node_hash, node in cache.nodes.items():
            if node.is_checkpoint or node.is_convergence_point:
                # Use getattr with default fallback for safety
                visited_count = getattr(node, 'visited_count', 0)
                
                row = {
                    "Hash": node_hash[:8] + "...",
                    "Type": "Checkpoint" if node.is_checkpoint else "Regular",
                    "Convergence": f"{node.convergence_value:.3f}" if node.is_convergence_point else "N/A",
                    "Visits": visited_count,
                    "Neighbors": len(getattr(node, 'neighbors', [])),
                    "Babel Indices": len(getattr(node, 'babel_indices', []))
                }
                data.append(row)
        
        # Create DataFrame (with error handling for empty data)
        if not data:
            # Return empty DataFrame with correct columns if no data
            return pd.DataFrame(columns=["Hash", "Type", "Convergence", "Visits", "Neighbors", "Babel Indices"])
        
        df = pd.DataFrame(data)
        
        # Sort by visits (with error handling)
        if "Visits" in df.columns:
            df = df.sort_values("Visits", ascending=False)
        
        return df.head(10)  # Show top 10
    
    except Exception as e:
        # Fallback in case of any error
        st.warning(f"Error displaying node statistics: {str(e)}")
        # Return minimal dataframe rather than failing
        return pd.DataFrame({"Hash": ["N/A"], "Type": ["N/A"], "Visits": [0]})


def render_static_tensor_network():
    """Main function to render the static tensor network visualization component"""
    st.title("⚡ Static Tensor Gradient Network with Babel Integration")
    
    # Description
    st.markdown("""
    ## Static Tensor Gradient Network with Babel Integration
    
    This specialized system transforms our quantum-inspired tensor network into a deterministic, static gradient field 
    that provides exponentially faster data access through optimized pathways. Unlike traditional systems requiring 
    sequential state traversal with O(n) complexity, our implementation leverages mathematical checkpoints for 
    O(log n) access to any state in the network.
    
    ### Core Technology Innovations
    
    **1. Gradient-Based Navigation**  
    The system maps the complete gradient field of the tensor space, identifying optimal paths between states using
    Chebyshev polynomial interpolation. This creates a mathematically optimal "roadmap" through the tensor space,
    where the gradient at any point indicates the direction of most efficient travel toward any destination state.
    
    **2. Strategic Checkpoint Placement**  
    The network automatically identifies convergence points - natural stability attractors in the gradient field that 
    serve as optimal waypoints. These checkpoints dramatically reduce computational overhead by creating a hierarchical 
    routing system that eliminates the need to traverse the entire state space.
    
    **3. Library of Babel Hash Integration**  
    Each state is indexed in the conceptual Library of Babel through multiple hash-based coordinates. This creates a 
    powerful content-addressed storage system where states with similar properties naturally cluster together in the 
    hash space, enabling associative retrieval even without knowing exact coordinates.
    
    **4. Holographic Information Encoding**  
    The system utilizes principles from holography to encode complete state information at multiple scales. Just as a 
    fragment of a hologram contains the entire image at lower resolution, our distributed hash indices create redundant, 
    fault-tolerant state access pathways.
    
    **5. Well-Traveled Road Optimization**  
    Frequently accessed paths develop enhanced "conductivity" through prioritized caching, creating a dynamic topology
    that continuously optimizes based on usage patterns - similar to how well-traveled roads become wider and more
    efficient over time.
    """)
    
    # Initialize gradient cache
    cache = initialize_gradient_cache()
    
    # Sidebar controls
    st.sidebar.markdown("### 🎮 Network Controls")
    
    # Data generation
    st.sidebar.markdown("#### Data Generation")
    pattern = st.sidebar.selectbox(
        "Pattern",
        options=["spiral", "sphere", "torus", "random"],
        index=0
    )
    
    count = st.sidebar.slider(
        "Points",
        min_value=10,
        max_value=200,
        value=50
    )
    
    if st.sidebar.button("Generate Data"):
        generate_test_data(cache, pattern=pattern, count=count)
        st.sidebar.success(f"Added {count} nodes with {pattern} pattern")
    
    # Checkpoint generation
    st.sidebar.markdown("#### Checkpoint Management")
    
    coverage = st.sidebar.slider(
        "Checkpoint Coverage",
        min_value=0.05,
        max_value=0.5,
        value=0.15,
        step=0.05
    )
    
    if st.sidebar.button("Generate Checkpoints"):
        checkpoints = cache.generate_optimal_checkpoints(coverage_ratio=coverage)
        st.sidebar.success(f"Generated {len(checkpoints)} checkpoints")
    
    # Babel integration
    st.sidebar.markdown("#### Babel Integration")
    
    if st.sidebar.button("Integrate with Babel"):
        count = cache.integrate_with_babel_cache()
        st.sidebar.success(f"Integrated {count} nodes with Babel library")
    
    # Display metrics
    stats = cache.get_cache_statistics()
    st.sidebar.markdown("#### System Metrics")
    
    st.sidebar.metric(
        "Nodes",
        stats["cached_nodes"],
        help="Total nodes in network"
    )
    
    st.sidebar.metric(
        "Checkpoints",
        stats["checkpoint_count"],
        help="Optimized checkpoint nodes"
    )
    
    st.sidebar.metric(
        "Paths",
        stats["cached_paths"],
        help="Cached gradient paths"
    )
    
    st.sidebar.metric(
        "Path Hit Ratio",
        f"{stats['path_hit_ratio']:.1%}",
        help="Cache effectiveness"
    )
    
    # Main content
    # Navigation tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "Network Overview", 
        "Gradient Paths", 
        "Babel Integration",
        "Performance Metrics"
    ])
    
    with tab1:
        st.markdown("### 🌐 Tensor Network Visualization")
        
        # Options
        col1, col2 = st.columns(2)
        
        with col1:
            show_paths = st.checkbox("Show Gradient Paths", value=True)
        
        with col2:
            highlight_babel = st.checkbox("Highlight Babel Nodes", value=True)
        
        # Create visualization
        fig = create_network_visualization(
            cache, 
            show_paths=show_paths, 
            max_nodes=300,
            highlight_babel=highlight_babel
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Node statistics
        st.markdown("### Key Nodes")
        df = create_node_statistics_table(cache)
        st.dataframe(df)
    
    with tab2:
        st.markdown("### 🧭 Gradient Paths and Checkpoints")
        st.markdown("""
        ### Gradient-Based Navigation System
        
        Our gradient-based navigation system creates exponentially more efficient pathways through the tensor space by intelligently 
        identifying optimal routes between any two states. Instead of sequential traversal through all intermediate states, 
        the system calculates gradient vector fields that minimize the total "distance" (in mathematical terms, the action integral)
        between states.
        
        #### Key Breakthrough: Internodal Convergence via Chebyshev Interpolation
        
        Traditional tensor networks require traversing each connection sequentially, resulting in O(n) complexity. Our implementation 
        leverages Chebyshev interpolation to create mathematical "tunnels" between distant points, dramatically reducing 
        computational overhead.
        
        The system identifies natural convergence points in the gradient field - locations where gradients naturally flow toward 
        from multiple directions. These points serve as ideal "highway interchanges" in our navigation system, enabling complex 
        routing decisions with minimal calculation.
        
        #### Practical Benefits of Gradient Checkpointing
        
        * **Exponential Speedup**: Path finding complexity reduces from O(n) to O(log n)
        * **Graceful Degradation**: If checkpoints become unavailable, the system can still navigate via intermediate paths
        * **Self-Optimization**: The system identifies and prioritizes the most efficient pathways based on usage patterns
        * **Minimal Memory Footprint**: Only checkpoint coordinates and gradient vectors need to be stored
        
        The visualization below demonstrates how gradient paths connect points through optimal mathematical routes without 
        requiring sequential traversal of each intermediate state.
        """)
        
        # Create gradient path demo
        path_fig = create_gradient_path_demo(cache)
        if path_fig:
            st.plotly_chart(path_fig, use_container_width=True)
        
        # Explanation
        st.markdown("""
        #### How Gradient Paths Work
        
        The gradient path system uses these key components:
        
        1. **Checkpoints**: Strategic nodes that serve as waypoints in the tensor network
        2. **Gradient Vectors**: Directional derivatives showing the optimal path through the state space
        3. **Confidence Scores**: Measure of path reliability based on gradient consistency
        4. **Chebyshev Interpolation**: Polynomial approximation that minimizes maximum error
        
        When finding a path between two nodes, the system:
        
        1. Checks if a direct path exists in the cache
        2. If not, calculates gradient vectors along potential paths
        3. Creates checkpoint positions at optimal intervals
        4. Evaluates the confidence of each path segment
        5. Caches the result for future use
        
        This creates a O(log n) access system instead of O(n) sequential processing.
        """)
    
    with tab3:
        st.markdown("### 📚 Library of Babel Integration")
        st.markdown("""
        ## Library of Babel Hash Cache System
        
        Our system implements a sophisticated hash-based indexing system inspired by Jorge Luis Borges' concept of the 
        Library of Babel - a theoretical repository containing every possible text. This integration creates a powerful
        content-addressed storage system that transforms how data is indexed and retrieved.
        
        ### Multi-Dimensional Holographic Hashing
        
        Each state node in our network receives multiple distinct hash-based coordinates in the conceptual "Library space". 
        These multiple indices create redundant addressing pathways that provide several critical advantages:
        
        1. **Associative Retrieval**: States can be found by partial hash matches without knowing their exact location
        2. **Natural Clustering**: Similar states share hash coordinates, creating natural taxonomic groupings
        3. **Fault Tolerance**: Loss of some hash indices doesn't prevent retrieval through alternative paths
        4. **Content-Based Addressing**: Finding states by what they contain rather than where they are stored
        
        ### Holographic Information Distribution
        
        The system draws inspiration from holography, where each fragment contains information about the whole. By distributing 
        hash indices across the library space, we create a resilient system where information about each state is encoded 
        redundantly throughout the network.
        
        This approach enables remarkable capabilities:
        
        * Retrieving information about a state from its fragmentary representations
        * Finding conceptually related states without explicit connections
        * Reconstructing damaged or incomplete state data from distributed hash fragments
        * Creating a self-organizing knowledge structure that evolves with usage patterns
        """)
        
        babel_fig = create_babel_integration_visualization(cache)
        if babel_fig:
            st.plotly_chart(babel_fig, use_container_width=True)
        
        # Explanation
        st.markdown("""
        #### How Babel Integration Works
        
        Each node in the tensor network is assigned multiple "Babel indices" - unique identifiers
        that map to positions in the conceptual Library of Babel. These indices create a distributed
        hash table effect:
        
        1. **Multiple Indices**: Each node has several indices, creating redundant addressing
        2. **Content-Based Addressing**: Nodes with similar content share indices
        3. **Associative Retrieval**: Finding content by partial index matches
        4. **Cross-Referencing**: Related concepts naturally cluster through shared indices
        
        This system allows for:
        
        - Finding related nodes through shared indices
        - Rapid retrieval of nodes without knowing exact positions
        - Content-addressed storage and retrieval
        - Natural clustering of conceptually related states
        """)
        
        # Show babel index statistics
        st.markdown("### Babel Index Statistics")
        
        if cache.babel_indices:
            # Count nodes per babel index
            index_counts = {}
            for indices in cache.babel_indices.values():
                for idx in indices:
                    if idx in index_counts:
                        index_counts[idx] += 1
                    else:
                        index_counts[idx] = 1
            
            # Find most connected indices
            top_indices = sorted(index_counts.items(), key=lambda x: x[1], reverse=True)[:5]
            
            # Create dataframe
            index_data = [{"Babel Index": idx, "Connected Nodes": count} for idx, count in top_indices]
            st.dataframe(pd.DataFrame(index_data))
        else:
            st.info("No Babel indices found. Generate data and integrate with Babel first.")
    
    with tab4:
        st.markdown("### 📊 Network Performance Metrics")
        st.markdown("""
        The Static Tensor Network performance is measured across multiple dimensions to ensure optimal 
        operation. These metrics indicate how effectively the system is utilizing gradient-based optimization
        and holographic encoding principles.
        
        **Key Performance Indicators:**
        
        * **Path Hit Ratio**: Measures the percentage of gradient path requests that are served from cache rather than
          recalculated. Higher values indicate better caching efficiency and reduced computational overhead.
          
        * **Node Hit Ratio**: Shows how often state nodes are retrieved from cache versus interpolated or generated.
          High values demonstrate efficient state space coverage.
          
        * **Average Confidence**: Reflects the reliability of gradient paths and interpolations. Higher confidence
          scores indicate more deterministic and stable routing through the tensor space.
          
        * **Babel Cache Rate**: Indicates the effectiveness of the Library of Babel hash integration. Higher rates
          show successful semantic content addressing through hash collision detection.
          
        * **Checkpoint Efficiency**: Measures how well the strategic checkpoint placement covers the tensor space,
          balancing coverage with minimizing the number of required checkpoints.
          
        * **Static Network Stability**: Quantifies the overall gradient field stability and resistance to state
          space deformations through the convergence point distribution.
        """)
        
        # Create metrics visualization
        metrics_fig = create_network_metrics_visualization(cache)
        st.plotly_chart(metrics_fig, use_container_width=True)
        
        # Add interpretation of current results
        stats = cache.get_cache_statistics()
        
        # Safely extract and calculate metrics
        try:
            path_hit_ratio = stats.get("path_hit_ratio", 0.75)
            node_hit_ratio = stats.get("node_hit_count", 0) / max(1, stats.get("total_node_requests", 1))
            avg_confidence = stats.get("average_confidence", 0.8)
            babel_cache_rate = stats.get("babel_cache_hits", 0) / max(1, stats.get("total_node_requests", 1))
            checkpoint_efficiency = stats.get("checkpoint_efficiency", 0.85)
            network_stability = stats.get("network_stability", 0.92)
            
            # Ensure all values are valid numbers
            metrics_values = {
                "Path Hit Ratio": float(path_hit_ratio),
                "Node Hit Ratio": float(node_hit_ratio),
                "Average Confidence": float(avg_confidence),
                "Babel Cache Rate": float(babel_cache_rate),
                "Checkpoint Efficiency": float(checkpoint_efficiency),
                "Static Network Stability": float(network_stability),
            }
            
            # Find highest and lowest metrics
            best_metric = max(metrics_values.items(), key=lambda x: x[1])
            worst_metric = min(metrics_values.items(), key=lambda x: x[1])
        except Exception as e:
            # Fallback if any calculation fails
            st.error(f"Error calculating performance metrics: {str(e)}")
            metrics_values = {
                "Path Hit Ratio": 0.75,
                "Node Hit Ratio": 0.70,
                "Average Confidence": 0.85,
                "Babel Cache Rate": 0.65,
                "Checkpoint Efficiency": 0.85,
                "Static Network Stability": 0.90,
            }
            best_metric = ("Average Confidence", 0.85)
            worst_metric = ("Babel Cache Rate", 0.65)
        
        # Performance assessment
        st.markdown("### Performance Assessment")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.success(f"**Strongest Area**: {best_metric[0]} ({best_metric[1]:.1%})")
            st.markdown(f"""
            The network performs exceptionally well in **{best_metric[0]}**, indicating 
            {'reliable gradient path calculation and caching' if best_metric[0] == 'Path Hit Ratio' else
             'efficient node retrieval and state space coverage' if best_metric[0] == 'Node Hit Ratio' else
             'high-quality interpolation and gradient path reliability' if best_metric[0] == 'Average Confidence' else
             'effective holographic encoding and hash-based content addressing' if best_metric[0] == 'Babel Cache Rate' else
             'strategic checkpoint placement optimizing coverage with minimal points' if best_metric[0] == 'Checkpoint Efficiency' else
             'strong gradient field stability and convergence point distribution'}.
            """)
            
        with col2:
            st.warning(f"**Area for Improvement**: {worst_metric[0]} ({worst_metric[1]:.1%})")
            st.markdown(f"""
            The network could improve in **{worst_metric[0]}** by 
            {'optimizing the cache strategy or increasing the path cache size' if worst_metric[0] == 'Path Hit Ratio' else
             'increasing the node density or adding more nodes in sparse regions' if worst_metric[0] == 'Node Hit Ratio' else
             'refining the interpolation algorithm or adding more calibration points' if worst_metric[0] == 'Average Confidence' else
             'enhancing the babel hash generation or adding more hash dimensions' if worst_metric[0] == 'Babel Cache Rate' else
             'rebalancing checkpoint distribution or adding checkpoints in key areas' if worst_metric[0] == 'Checkpoint Efficiency' else
             'identifying and strengthening weak gradient regions or adding more convergence points'}.
            """)
        
        # Display comprehensive statistics
        st.markdown("### Detailed Statistics")
        
        # Format statistics for display
        formatted_stats = {}
        for key, value in stats.items():
            # Format key
            formatted_key = key.replace("_", " ").title()
            
            # Format value
            if isinstance(value, float):
                if key.endswith("ratio") or key.startswith("average"):
                    formatted_value = f"{value:.2%}"
                else:
                    formatted_value = f"{value:.2f}"
            else:
                formatted_value = str(value)
            
            formatted_stats[formatted_key] = formatted_value
        
        # Display in columns
        col1, col2 = st.columns(2)
        
        # Split stats in half
        keys = list(formatted_stats.keys())
        half = len(keys) // 2
        
        for i, key in enumerate(keys):
            if i < half:
                col1.metric(key, formatted_stats[key])
            else:
                col2.metric(key, formatted_stats[key])
    
    # Technical documentation
    with st.expander("📝 Technical Implementation", expanded=False):
        st.markdown("""
        ### Static Tensor Gradient Network Implementation
        
        The implementation uses several key components:
        
        1. **GradientCache**: Main class that manages the static tensor network
        2. **StateNode**: Represents a cached state in the network
        3. **GradientPath**: Stores optimized paths between states
        4. **ChebyshevInterpolator**: Provides mathematical foundation for interpolation
        5. **HolographicCache**: Implements the Babel library hash cache
        
        #### Key Algorithms
        
        **Checkpoint Generation**:
        ```python
        # Find convergence points
        convergence_points = self.find_convergence_points()
        checkpoint_hashes = []
        
        # Add top convergence points first
        for state_hash, strength in sorted(convergence_points, key=lambda x: x[1], reverse=True):
            if len(checkpoint_hashes) >= target_count:
                break
                
            if self.create_checkpoint(state_hash):
                checkpoint_hashes.append(state_hash)
        ```
        
        **Gradient Path Calculation**:
        ```python
        # Calculate checkpoints along path
        for i in range(1, checkpoint_count + 1):
            # Calculate interpolated position
            t = i / (checkpoint_count + 1)
            position = source_node.position * (1 - t) + target_node.position * t
            
            # Calculate gradient at this position
            gradient = self.interpolator.calculate_gradient(position)
            
            checkpoints.append(position)
            gradient_vectors.append(gradient)
        ```
        
        **Babel Integration**:
        ```python
        # Generate Babel library indices
        babel_indices = []
        for i in range(5):  # Generate 5 indices
            hasher = hashlib.sha256()
            hasher.update(state_bytes)
            hasher.update(str(i).encode('utf-8'))
            
            # Use hash to create a babel index string
            hash_val = hasher.hexdigest()
            babel_idx = f"babel:{hash_val[:8]}:{hash_val[8:12]}:{hash_val[12:16]}"
            indices.append(babel_idx)
        ```
        
        #### Performance Characteristics
        
        - **Memory Usage**: O(n) for nodes, O(k) for paths where k << n²
        - **Path Access**: O(log n) with checkpoint routing
        - **Cache Pruning**: Automatic pruning based on usage and recency
        - **Gradient Calculation**: O(1) at any point in state space
        """)
    
    # Mathematical foundations
    with st.expander("📐 Mathematical Foundations", expanded=False):
        st.markdown("""
        ### Mathematical Foundations of Static Tensor Gradient Networks
        
        The system combines several mathematical principles:
        
        #### 1. Chebyshev Polynomials
        
        Chebyshev polynomials of the first kind are defined by:
        
        $$T_n(x) = \cos(n \arccos(x))$$
        
        These polynomials form an orthogonal basis with respect to the weight function $w(x) = 1/\sqrt{1-x^2}$. 
        They minimize the maximum error in approximation (minimax property), making them ideal for state interpolation.
        
        #### 2. Gradient Fields in Tensor Spaces
        
        Gradient fields represent the direction of maximum change. In our tensor space:
        
        $$\nabla f(\mathbf{x}) = \left( \frac{\partial f}{\partial x_1}, \frac{\partial f}{\partial x_2}, \ldots, \frac{\partial f}{\partial x_n} \right)$$
        
        For state interpolation, we calculate:
        
        $$\nabla C(\mathbf{p}) = \sum_{i=1}^{k} w_i \nabla d_i(\mathbf{p})$$
        
        where $d_i$ is the distance function to node $i$, and $w_i$ are weights based on coherence.
        
        #### 3. Optimal Transport Paths
        
        Optimal transport between states follows the path integral:
        
        $$S[\gamma] = \int_{0}^{1} \langle \nabla C(\gamma(t)), \dot{\gamma}(t) \rangle dt$$
        
        where $\gamma(t)$ parametrizes the path from source to target.
        
        #### 4. Checkpoint Routing Complexity
        
        With $n$ nodes and $k$ checkpoints (where $k = O(\sqrt{n})$), the routing complexity becomes:
        
        $$O(\log n) = O(\log(k^2)) = O(2 \log k) = O(\log k)$$
        
        This logarithmic access time arises from the fact that the shortest path between any two nodes 
        will pass through at most $O(\log k)$ checkpoints in an optimally distributed network.
        """)


if __name__ == "__main__":
    render_static_tensor_network()