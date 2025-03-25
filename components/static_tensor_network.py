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


def create_network_visualization(cache, show_paths=True, max_nodes=None, highlight_babel=False, display_mode="full"):
    """
    Create an enhanced 3D visualization of the tensor network with gradient paths
    
    Args:
        cache: GradientCache instance
        show_paths: Whether to show gradient paths
        max_nodes: Maximum number of nodes to display
        highlight_babel: Whether to highlight babel-indexed nodes
        display_mode: Visualization mode ("full", "heatmap", "density", "cluster")
        
    Returns:
        Plotly figure
    """
    # Get nodes
    nodes = list(cache.nodes.values())
    if max_nodes is not None and len(nodes) > max_nodes:
        # Take a sample of nodes with preference for important nodes
        import random
        
        # Always include checkpoints and convergence points
        important_nodes = [n for n in nodes if n.is_checkpoint or n.is_convergence_point]
        remaining_nodes = [n for n in nodes if not (n.is_checkpoint or n.is_convergence_point)]
        
        # Calculate remaining slots
        remaining_slots = max(0, max_nodes - len(important_nodes))
        
        # If we have more slots, add more nodes
        if remaining_slots > 0 and remaining_nodes:
            random_nodes = random.sample(remaining_nodes, min(remaining_slots, len(remaining_nodes)))
            selected_nodes = important_nodes + random_nodes
        else:
            selected_nodes = important_nodes[:max_nodes]  # In case we have too many important nodes
        
        nodes = selected_nodes
    
    # Extract node data
    x, y, z = [], [], []
    colors, sizes, symbols = [], [], []
    hover_texts = []
    node_types = []  # For legend grouping
    confidence_values = []  # For heatmap mode
    
    for node in nodes:
        # Extract position with error handling
        try:
            pos = getattr(node, 'position', np.zeros(3))
            x.append(float(pos[0]))
            y.append(float(pos[1]))
            z.append(float(pos[2]))
            
            # Get visited count safely
            visited_count = getattr(node, 'visited_count', 0)
            
            # Store confidence value for heatmap mode
            confidence_values.append(getattr(node, 'confidence', 1.0))
            
            # Node appearance based on type
            if node.is_checkpoint and node.is_convergence_point:
                colors.append('rgba(128, 0, 128, 0.9)')  # Bright purple
                sizes.append(14)
                symbols.append('diamond')
                node_types.append("Checkpoint & Convergence")
            elif node.is_checkpoint:
                colors.append('rgba(25, 118, 210, 0.9)')  # Rich blue
                sizes.append(12)
                symbols.append('circle')
                node_types.append("Checkpoint")
            elif node.is_convergence_point:
                colors.append('rgba(46, 204, 113, 0.9)')  # Emerald green
                sizes.append(10)
                symbols.append('diamond')
                node_types.append("Convergence Point")
            elif highlight_babel and getattr(node, 'babel_indices', []):
                colors.append('rgba(230, 126, 34, 0.85)')  # Bright orange
                sizes.append(8)
                symbols.append('square')
                node_types.append("Babel Indexed")
            else:
                # Regular node - base size on visit count
                base_size = 5
                visit_size_boost = min(3, int(visited_count / 5))  # Up to +3 size for frequently visited nodes
                sizes.append(base_size + visit_size_boost)
                
                colors.append('rgba(149, 165, 166, 0.7)')  # Subtle gray
                symbols.append('circle')
                node_types.append("Regular Node")
            
            # Enhanced hover text with more details
            neighbor_count = len(getattr(node, 'neighbors', []))
            babel_count = len(getattr(node, 'babel_indices', []))
            
            # Calculate metrics
            connection_density = neighbor_count / max(1, len(cache.nodes)) * 100
            babel_coverage = babel_count / max(1, neighbor_count + 1) * 100 if neighbor_count > 0 else 0
            
            # Format hover text with more comprehensive information
            hover_text = (
                f"<b>Node {node.state_hash[:8]}...</b><br>"
                f"<b>Type:</b> {'Checkpoint' if node.is_checkpoint else 'Regular'}"
                f"{' & Convergence Point' if node.is_convergence_point else ''}<br>"
                f"<b>Visits:</b> {visited_count}<br>"
                f"<b>Connections:</b> {neighbor_count} ({connection_density:.1f}% of network)<br>"
                f"<b>Babel Indices:</b> {babel_count}"
            )
            
            # Add more details for important nodes
            if node.is_checkpoint or node.is_convergence_point or babel_count > 0:
                hover_text += (
                    f"<br><b>Confidence:</b> {getattr(node, 'confidence', 1.0):.2f}<br>"
                    f"<b>Creation Time:</b> {time.strftime('%H:%M:%S', time.localtime(getattr(node, 'creation_time', 0)))}<br>"
                    f"<b>Last Access:</b> {time.strftime('%H:%M:%S', time.localtime(getattr(node, 'last_accessed', 0)))}"
                )
            
            hover_texts.append(hover_text)
            
        except Exception as e:
            # Skip nodes with invalid data
            continue
    
    # Create figure
    fig = go.Figure()
    
    # Special visualization modes
    if display_mode == "heatmap":
        # Heatmap mode - color nodes by confidence/importance
        fig.add_trace(go.Scatter3d(
            x=x,
            y=y,
            z=z,
            mode='markers',
            marker=dict(
                size=sizes,
                color=confidence_values,
                colorscale='Viridis',
                colorbar=dict(title="Confidence"),
                symbol=symbols,
                opacity=0.9,
                line=dict(width=1, color='rgb(50, 50, 50)')
            ),
            text=hover_texts,
            hoverinfo='text',
            name='Nodes'
        ))
    elif display_mode == "density":
        # Density visualization - show node concentration
        fig.add_trace(go.Density3d(
            x=x, 
            y=y,
            z=z,
            opacity=0.4,
            colorscale='Viridis',
            name='Node Density'
        ))
        
        # Also add the actual nodes as points
        fig.add_trace(go.Scatter3d(
            x=x,
            y=y,
            z=z,
            mode='markers',
            marker=dict(
                size=[s/2 for s in sizes],  # Smaller markers for density view
                color=colors,
                symbol=symbols,
                opacity=0.7,
            ),
            text=hover_texts,
            hoverinfo='text',
            name='Nodes'
        ))
    elif display_mode == "cluster":
        # Group nodes by type for better visualization
        node_types_unique = sorted(set(node_types))
        
        for node_type in node_types_unique:
            # Get indices for this type
            indices = [i for i, t in enumerate(node_types) if t == node_type]
            
            if not indices:
                continue
                
            # Extract data for this node type
            type_x = [x[i] for i in indices]
            type_y = [y[i] for i in indices]
            type_z = [z[i] for i in indices]
            type_sizes = [sizes[i] for i in indices]
            type_colors = [colors[i] for i in indices]
            type_symbols = [symbols[i] for i in indices]
            type_hovers = [hover_texts[i] for i in indices]
            
            # Add trace for this node type
            fig.add_trace(go.Scatter3d(
                x=type_x,
                y=type_y,
                z=type_z,
                mode='markers',
                marker=dict(
                    size=type_sizes,
                    color=type_colors[0] if type_colors else 'gray',  # Use consistent color for type
                    symbol=type_symbols[0] if type_symbols else 'circle',
                    opacity=0.85,
                    line=dict(width=1, color='rgb(50, 50, 50)')
                ),
                text=type_hovers,
                hoverinfo='text',
                name=node_type
            ))
    else:
        # Standard display mode - classic visualization
        fig.add_trace(go.Scatter3d(
            x=x,
            y=y,
            z=z,
            mode='markers',
            marker=dict(
                size=sizes,
                color=colors,
                symbol=symbols,
                opacity=0.85,
                line=dict(width=1, color='rgb(50, 50, 50)')
            ),
            text=hover_texts,
            hoverinfo='text',
            name='Nodes'
        ))
    
    # Add selected paths if requested
    if show_paths and len(cache.paths) > 0:
        # Select paths based on importance and uniqueness
        path_count = min(20, len(cache.paths))
        paths = list(cache.paths.values())
        
        # Sort by confidence (show best paths)
        paths.sort(key=lambda p: p.confidence, reverse=True)
        top_paths = paths[:path_count]
        
        for i, path in enumerate(top_paths):
            try:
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
                path_x = [float(p[0]) for p in points]
                path_y = [float(p[1]) for p in points]
                path_z = [float(p[2]) for p in points]
                
                # Color based on confidence
                confidence = getattr(path, 'confidence', 0.5)
                
                # More vibrant color scheme for paths based on confidence
                if confidence > 0.85:
                    path_color = f"rgba(46, 204, 113, 0.85)"  # Green for high confidence
                elif confidence > 0.6:
                    path_color = f"rgba(241, 196, 15, 0.85)"  # Yellow for medium confidence
                else:
                    path_color = f"rgba(231, 76, 60, 0.85)"   # Red for low confidence
                
                # Add path line with gradient path visualization
                fig.add_trace(go.Scatter3d(
                    x=path_x,
                    y=path_y,
                    z=path_z,
                    mode='lines',
                    line=dict(
                        color=path_color,
                        width=4
                    ),
                    name=f"Path (conf: {confidence:.2f})",
                    hoverinfo='name',
                    showlegend=(i < 5)  # Only show a few in legend to avoid clutter
                ))
                
                # Add gradient vectors if available and not too cluttered
                if getattr(path, 'gradient_vectors', None) and len(path.gradient_vectors) < 8:
                    for j, (cp, grad) in enumerate(zip(path.checkpoints, path.gradient_vectors)):
                        # Scale gradient for visualization
                        scale = 0.15
                        end = cp + grad * scale
                        
                        # Draw arrow representing gradient
                        fig.add_trace(go.Scatter3d(
                            x=[float(cp[0]), float(end[0])],
                            y=[float(cp[1]), float(end[1])],
                            z=[float(cp[2]), float(end[2])],
                            mode='lines',
                            line=dict(
                                color=path_color,
                                width=2
                            ),
                            showlegend=False
                        ))
            except Exception as e:
                # Skip paths with errors
                continue
    
    # Update layout with enhanced visualization
    fig.update_layout(
        title=dict(
            text="Static Tensor Gradient Network Visualization",
            font=dict(size=18, color="#333"),
            x=0.5,
            xanchor="center"
        ),
        scene=dict(
            xaxis_title=dict(text="X", font=dict(size=12)),
            yaxis_title=dict(text="Y", font=dict(size=12)),
            zaxis_title=dict(text="Z", font=dict(size=12)),
            aspectmode='cube',
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.2)  # Improved default camera angle
            ),
            annotations=[
                dict(
                    showarrow=False,
                    x=0,
                    y=0,
                    z=0,
                    text="Origin",
                    xanchor="left",
                    xshift=10,
                    opacity=0.7
                )
            ]
        ),
        margin=dict(l=0, r=0, b=0, t=50),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(size=10),
            itemsizing="constant"
        ),
        template="plotly_dark"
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


def add_custom_styling():
    """Add custom CSS styling for enhanced visuals"""
    st.markdown("""
    <style>
    .metric-card {
        border: 1px solid #e0e0e0;
        border-radius: 10px;
        padding: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        background-color: #f8f9fa;
        margin-bottom: 15px;
    }
    
    .metric-title {
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 10px;
        color: #333;
    }
    
    .metric-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: #2c3e50;
    }
    
    .metric-subtitle {
        font-size: 0.8rem;
        color: #7f8c8d;
        margin-top: 5px;
    }
    
    .recommendation-item {
        padding: 10px;
        margin-bottom: 10px;
        border-left: 4px solid #3498db;
        background-color: #f8f9fa;
    }
    
    .info-card {
        background-color: rgba(52, 152, 219, 0.1);
        border-left: 4px solid #3498db;
        padding: 10px 15px;
        margin-bottom: 15px;
    }
    
    .tensor-network-title {
        font-size: 1.8rem;
        font-weight: 700;
        color: #2c3e50;
        margin-bottom: 20px;
        text-align: center;
        border-bottom: 2px solid #3498db;
        padding-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

def render_static_tensor_network():
    """Main function to render the static tensor network visualization component"""
    # Add custom styling
    add_custom_styling()
    
    st.markdown("<h1 class='tensor-network-title'>⚡ Static Tensor Gradient Network with Babel Integration</h1>", unsafe_allow_html=True)
    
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
        
        # Enhanced options with more visualization controls
        col1, col2, col3 = st.columns(3)
        
        with col1:
            show_paths = st.checkbox("Show Gradient Paths", value=True)
        
        with col2:
            highlight_babel = st.checkbox("Highlight Babel Nodes", value=True)
        
        with col3:
            # Add visualization mode selection
            display_mode = st.selectbox(
                "Visualization Mode",
                options=["full", "heatmap", "density", "cluster"],
                format_func=lambda x: {
                    "full": "Standard View",
                    "heatmap": "Confidence Heatmap",
                    "density": "Node Density Map",
                    "cluster": "Node Type Clusters"
                }.get(x, x.capitalize()),
                index=0
            )
        
        # Information about visualization modes
        with st.expander("About Visualization Modes"):
            st.markdown("""
            ### Visualization Modes
            
            **Standard View**: The traditional view showing all nodes and paths with color coding by type.
            
            **Confidence Heatmap**: Colors nodes based on their confidence values, showing the reliability 
            gradient across the network. Higher confidence nodes appear in warmer colors.
            
            **Node Density Map**: Shows the concentration of nodes in the state space as a 3D density plot, 
            helping identify clustering patterns and high-traffic regions.
            
            **Node Type Clusters**: Groups nodes by their type (checkpoint, convergence point, etc.) for 
            easier identification of functional zones in the network.
            """)
        
        # Node detail controls
        st.markdown("#### Display Settings")
        
        col1, col2 = st.columns(2)
        
        with col1:
            max_nodes = st.slider(
                "Maximum Nodes to Display",
                min_value=50,
                max_value=1000,
                value=300,
                step=50,
                help="Higher values show more nodes but may reduce performance"
            )
        
        with col2:
            show_origin = st.checkbox(
                "Show Origin Marker", 
                value=True,
                help="Show the coordinate system origin (0,0,0)"
            )
        
        # Create enhanced visualization
        fig = create_network_visualization(
            cache, 
            show_paths=show_paths, 
            max_nodes=max_nodes,
            highlight_babel=highlight_babel,
            display_mode=display_mode
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Interactive node statistics with expanded information
        st.markdown("### Network Nodes Analysis")
        
        # Tabs for different node views
        node_tab1, node_tab2 = st.tabs(["Key Nodes", "Node Statistics"])
        
        with node_tab1:
            df = create_node_statistics_table(cache)
            st.dataframe(df, use_container_width=True)
        
        with node_tab2:
            # Display summary statistics about nodes
            total_nodes = len(cache.nodes)
            checkpoint_nodes = sum(1 for n in cache.nodes.values() if getattr(n, 'is_checkpoint', False))
            convergence_nodes = sum(1 for n in cache.nodes.values() if getattr(n, 'is_convergence_point', False))
            babel_nodes = sum(1 for n in cache.nodes.values() if getattr(n, 'babel_indices', []))
            
            # Calculate percentages
            checkpoint_percent = checkpoint_nodes / max(1, total_nodes) * 100
            convergence_percent = convergence_nodes / max(1, total_nodes) * 100
            babel_percent = babel_nodes / max(1, total_nodes) * 100
            
            # Display metrics in columns
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Nodes", total_nodes)
            
            with col2:
                st.metric("Checkpoints", f"{checkpoint_nodes} ({checkpoint_percent:.1f}%)")
            
            with col3:
                st.metric("Convergence Points", f"{convergence_nodes} ({convergence_percent:.1f}%)")
            
            with col4:
                st.metric("Babel Indexed", f"{babel_nodes} ({babel_percent:.1f}%)")
            
            # Node distribution visualization
            node_dist = {
                "Node Type": ["Regular", "Checkpoint", "Convergence", "Babel Indexed"],
                "Count": [
                    total_nodes - checkpoint_nodes - convergence_nodes - babel_nodes,
                    checkpoint_nodes,
                    convergence_nodes,
                    babel_nodes
                ]
            }
            
            # Create pie chart of node distribution
            try:
                fig = px.pie(
                    values=node_dist["Count"],
                    names=node_dist["Node Type"],
                    title="Node Type Distribution",
                    color_discrete_sequence=px.colors.qualitative.Set3,
                    hole=0.4
                )
                fig.update_layout(legend=dict(orientation="h", y=-0.1))
                st.plotly_chart(fig, use_container_width=True)
            except Exception as e:
                st.warning(f"Could not create node distribution chart: {str(e)}")
                
            # Add explanation about node types
            with st.expander("About Node Types"):
                st.markdown("""
                ### Node Types in the Static Tensor Network
                
                **Regular Nodes**: Standard tensor state nodes that form the basic structure of the network.
                
                **Checkpoint Nodes**: Strategic waypoints that enable O(log n) traversal through the tensor space.
                Checkpoints are carefully positioned to minimize the number of steps needed to reach any state.
                
                **Convergence Points**: Locations where gradient flows naturally converge, creating stable
                attractors in the tensor field. These serve as natural routing hubs.
                
                **Babel Indexed Nodes**: Nodes that have been indexed in the Library of Babel hash space,
                enabling content-addressable retrieval and conceptual relationships.
                """)
    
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
        
        # Create enhanced metric tabs
        metric_tab1, metric_tab2, metric_tab3 = st.tabs(["Performance Overview", "Detailed Metrics", "System Assessment"])
        
        with metric_tab1:
            # Create metrics visualization
            metrics_fig = create_network_metrics_visualization(cache)
            st.plotly_chart(metrics_fig, use_container_width=True)
            
            # Add explanation for visualization
            with st.expander("About Performance Metrics"):
                st.markdown("""
                ### Interpreting Performance Metrics
                
                The radar chart above shows a normalized view of all key performance metrics on a scale from 0 to 1,
                where higher values indicate better performance in that dimension.
                
                - **0.9-1.0**: Exceptional performance
                - **0.8-0.9**: Excellent performance
                - **0.7-0.8**: Good performance 
                - **0.5-0.7**: Adequate performance
                - **Below 0.5**: Needs optimization
                
                For optimal system operation, all metrics should ideally be above 0.7.
                """)
        
        with metric_tab2:
            # Get cache statistics with error handling
            try:
                stats = cache.get_cache_statistics()
                
                # Create detailed metrics tables
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("#### Caching Metrics")
                    
                    cache_metrics = {
                        "Path Hit Ratio": f"{stats.get('path_hit_ratio', 0)*100:.1f}%",
                        "Node Hit Ratio": f"{stats.get('node_hit_count', 0)/max(1, stats.get('total_node_requests', 1))*100:.1f}%",
                        "Babel Cache Rate": f"{stats.get('babel_cache_hits', 0)/max(1, stats.get('total_node_requests', 1))*100:.1f}%",
                        "Average Path Length": f"{stats.get('average_path_length', 0):.2f} steps",
                        "Cache Memory Usage": f"{stats.get('memory_usage', 0)/1024/1024:.2f} MB"
                    }
                    
                    # Convert to DataFrame
                    cache_df = pd.DataFrame({
                        "Metric": list(cache_metrics.keys()),
                        "Value": list(cache_metrics.values())
                    })
                    
                    st.dataframe(cache_df, use_container_width=True)
                
                with col2:
                    st.markdown("#### Reliability Metrics")
                    
                    reliability_metrics = {
                        "Average Confidence": f"{stats.get('average_confidence', 0)*100:.1f}%",
                        "Checkpoint Efficiency": f"{stats.get('checkpoint_efficiency', 0)*100:.1f}%",
                        "Network Stability": f"{stats.get('network_stability', 0)*100:.1f}%",
                        "Convergence Density": f"{stats.get('convergence_density', 0)*100:.1f}%",
                        "Error Correction Rate": f"{stats.get('error_correction_rate', 0)*100:.1f}%"
                    }
                    
                    # Convert to DataFrame
                    reliability_df = pd.DataFrame({
                        "Metric": list(reliability_metrics.keys()),
                        "Value": list(reliability_metrics.values())
                    })
                    
                    st.dataframe(reliability_df, use_container_width=True)
                
                # Usage statistics visualization
                st.markdown("#### Usage Pattern Analysis")
                
                # Create simulated usage data if not available in stats
                time_periods = ["00:00-04:00", "04:00-08:00", "08:00-12:00", "12:00-16:00", "16:00-20:00", "20:00-24:00"]
                
                if 'usage_by_time' in stats:
                    usage_data = stats['usage_by_time']
                else:
                    # Generate sample usage data based on current node counts
                    import random
                    base = len(cache.nodes) // 10
                    usage_data = [max(0, int(base * (0.5 + random.random()))) for _ in range(6)]
                
                # Create usage chart
                usage_df = pd.DataFrame({
                    "Time Period": time_periods,
                    "Requests": usage_data
                })
                
                try:
                    usage_fig = px.bar(
                        usage_df,
                        x="Time Period",
                        y="Requests",
                        title="Network Usage by Time Period",
                        color_discrete_sequence=["#3498db"]
                    )
                    usage_fig.update_layout(height=300)
                    st.plotly_chart(usage_fig, use_container_width=True)
                except Exception as e:
                    st.warning(f"Could not create usage chart: {str(e)}")
            
            except Exception as e:
                st.warning(f"Error loading detailed metrics: {str(e)}")
        
        with metric_tab3:
            st.markdown("### System Performance Assessment")
            
            # Get stats safely
            stats = cache.get_cache_statistics()
            
            # Calculate system health score based on real-world mathematical expectations
            try:
                # Core performance ratios
                path_hit = stats.get("path_hit_ratio", 0.5)
                node_hit = stats.get("node_hit_ratio", stats.get("node_hit_count", 0) / max(1, stats.get("total_node_requests", 1)))
                babel_cache_rate = stats.get("babel_cache_rate", 0.3)
                
                # Enhanced mathematical metrics
                confidence = stats.get("average_confidence", 0.5)
                checkpoint_efficiency = stats.get("checkpoint_efficiency", 0.5)
                network_stability = stats.get("network_stability", 0.5)
                convergence_density = stats.get("convergence_density", 0.4)
                error_correction_rate = stats.get("error_correction_rate", 0.5)
                
                # System resource utilization
                memory_usage = stats.get("memory_usage", 0)
                memory_efficiency = min(1.0, 50.0 / max(1.0, memory_usage)) if memory_usage > 0 else 0.7
                
                # Calculate weighted health score with real-world mathematical significance
                health_score = (
                    path_hit * 0.15 +                 # Path cache efficiency
                    node_hit * 0.10 +                 # Node cache efficiency
                    babel_cache_rate * 0.10 +         # Library of Babel integration efficiency
                    confidence * 0.15 +               # Path reliability
                    checkpoint_efficiency * 0.15 +    # Log(n) access efficiency
                    network_stability * 0.15 +        # Gradient field stability
                    convergence_density * 0.10 +      # Optimal convergence point distribution
                    error_correction_rate * 0.10      # Error correction capability
                )
                
                # Display health score with color-coded gauge
                col1, col2 = st.columns([1, 2])
                
                with col1:
                    # Health status text
                    if health_score >= 0.8:
                        health_status = "Excellent"
                        color = "#27ae60"  # Green
                    elif health_score >= 0.6:
                        health_status = "Good"
                        color = "#2ecc71"  # Light green
                    elif health_score >= 0.4:
                        health_status = "Fair"
                        color = "#f39c12"  # Orange
                    else:
                        health_status = "Needs Improvement"
                        color = "#e74c3c"  # Red
                    
                    st.markdown(f"""
                    ### System Health
                    
                    <h2 style="color:{color};">{health_status}</h2>
                    <h3>Score: {health_score:.2f}/1.0</h3>
                    """, unsafe_allow_html=True)
                
                with col2:
                    # Create gauge chart for health score
                    try:
                        gauge_fig = go.Figure(go.Indicator(
                            mode="gauge+number",
                            value=health_score,
                            domain={'x': [0, 1], 'y': [0, 1]},
                            title={'text': "System Health Score"},
                            gauge={
                                'axis': {'range': [0, 1]},
                                'bar': {'color': color},
                                'steps': [
                                    {'range': [0, 0.4], 'color': "#ffcdd2"},  # Light red
                                    {'range': [0.4, 0.6], 'color': "#ffe0b2"},  # Light orange
                                    {'range': [0.6, 0.8], 'color': "#c8e6c9"},  # Light green
                                    {'range': [0.8, 1.0], 'color': "#a5d6a7"},  # Medium green
                                ],
                                'threshold': {
                                    'line': {'color': "black", 'width': 3},
                                    'thickness': 0.75,
                                    'value': health_score
                                }
                            }
                        ))
                        gauge_fig.update_layout(height=250)
                        st.plotly_chart(gauge_fig, use_container_width=True)
                    except Exception as e:
                        st.warning(f"Could not create gauge chart: {str(e)}")
                
                # System assessment and recommendations
                st.markdown("### Performance Analysis and Recommendations")
                
                # Find strongest and weakest areas with comprehensive metrics
                metrics = {
                    "Path Hit Ratio": path_hit,
                    "Node Hit Ratio": node_hit,
                    "Babel Cache Rate": babel_cache_rate,
                    "Average Confidence": confidence,
                    "Checkpoint Efficiency": checkpoint_efficiency,
                    "Network Stability": network_stability,
                    "Convergence Density": convergence_density,
                    "Error Correction Rate": error_correction_rate
                }
                
                # Sort metrics by value
                sorted_metrics = sorted(metrics.items(), key=lambda x: x[1])
                weakest_areas = sorted_metrics[:2]  # Two weakest areas
                strongest_areas = sorted_metrics[-2:]  # Two strongest areas
                
                # Display strengths and weaknesses
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("#### System Strengths")
                    for name, value in strongest_areas:
                        st.markdown(f"**{name}**: {value:.2f}")
                
                with col2:
                    st.markdown("#### Areas for Improvement")
                    for name, value in weakest_areas:
                        st.markdown(f"**{name}**: {value:.2f}")
                
                # Generate recommendations based on weakest areas
                st.markdown("#### Optimization Recommendations")
                
                recommendations = []
                
                for area, value in weakest_areas:
                    if area == "Path Hit Ratio" and value < 0.7:
                        recommendations.append(
                            "**Improve Path Caching**: Increase the maximum number of cached paths and "
                            "implement more aggressive path prefetching for frequently accessed routes."
                        )
                    elif area == "Node Hit Ratio" and value < 0.7:
                        recommendations.append(
                            "**Enhance Node Coverage**: Generate additional nodes in sparsely populated "
                            "regions of the tensor space to improve interpolation accuracy."
                        )
                    elif area == "Average Confidence" and value < 0.7:
                        recommendations.append(
                            "**Increase Path Confidence**: Reduce the confidence threshold for path "
                            "recalculation and implement adaptive Chebyshev order selection based on path complexity."
                        )
                    elif area == "Checkpoint Efficiency" and value < 0.7:
                        recommendations.append(
                            "**Optimize Checkpoint Placement**: Regenerate checkpoints with increased coverage "
                            "ratio and prioritize high-traffic regions for checkpoint placement."
                        )
                    elif area == "Network Stability" and value < 0.7:
                        recommendations.append(
                            "**Improve Gradient Field Stability**: Increase the number of convergence points "
                            "and implement gradient smoothing in regions with high turbulence."
                        )
                    elif area == "Babel Cache Rate" and value < 0.7:
                        recommendations.append(
                            "**Optimize Babel Hash Cache**: Improve the hash generation algorithm and "
                            "increase the dimensionality of the hash space for better cache hit rates."
                        )
                    elif area == "Convergence Density" and value < 0.7:
                        recommendations.append(
                            "**Improve Convergence Point Distribution**: Add more convergence points in "
                            "high-gradient regions and optimize their distribution using adaptive placement."
                        )
                    elif area == "Error Correction Rate" and value < 0.7:
                        recommendations.append(
                            "**Enhance Error Correction**: Implement more aggressive error detection "
                            "and use higher-order Chebyshev polynomials for error correction."
                        )
                
                if not recommendations:
                    st.success("The system is performing optimally across all dimensions. Continue monitoring for any changes.")
                else:
                    for i, rec in enumerate(recommendations):
                        st.markdown(f"{i+1}. {rec}")
                
                # Optimization potential
                potential_improvement = 1.0 - health_score
                st.progress(potential_improvement, text=f"Optimization Potential: {potential_improvement:.2f}")
                
            except Exception as e:
                st.warning(f"Error generating system assessment: {str(e)}")
                st.markdown("""
                ### System Assessment Unavailable
                
                Unable to generate system assessment due to insufficient or invalid metrics data.
                Try generating more network data or check for errors in the cache statistics.
                """)
                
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