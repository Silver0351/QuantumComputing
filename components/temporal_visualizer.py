"""Temporal holographic system visualization component"""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from typing import Dict, List, Optional, Tuple
from utils.data_types import BlochCoordinate, StarStructure, BabelIndex

def render_temporal_architecture():
    """Render the temporal holographic architecture visualization"""
    st.markdown("""
    ## 🌌 Temporal Holographic Architecture
    
    This visualization demonstrates our system's unique temporal-holographic architecture:
    - Green spiral represents the primary temporal evolution path
    - Red trajectory shows parallel processing capabilities
    - Blue points indicate quantum state checkpoints
    - Yellow markers highlight key temporal intersections
    """)

    # Create base visualization
    fig = create_temporal_sphere()
    
    # Add interactive controls
    with st.sidebar:
        st.markdown("### Visualization Controls")
        temporal_speed = st.slider("Temporal Evolution Speed", 0.1, 2.0, 1.0)
        parallel_paths = st.slider("Parallel Paths", 1, 5, 3)
        show_markers = st.checkbox("Show State Markers", True)
        
    # Update visualization based on controls
    update_temporal_paths(fig, temporal_speed, parallel_paths, show_markers)
    
    # Display the visualization
    st.plotly_chart(fig, use_container_width=True)
    
    # Add system explanation
    with st.expander("🔍 Understanding the Visualization"):
        st.markdown("""
        ### Key Components:
        
        1. **Temporal Evolution (Green Spiral)**
           - Represents quantum state evolution through time
           - Driven by holographic calculus transformations
           - Shows continuous state transitions
        
        2. **Parallel Capabilities (Red Path)**
           - Demonstrates simultaneous quantum operations
           - Intersects with main evolution path
           - Enables multi-dimensional processing
        
        3. **State Markers**
           - Blue points: Quantum state checkpoints
           - Yellow markers: Critical temporal junctions
           - Intersection points: State synchronization
        
        4. **Holographic Structure**
           - Wireframe: Quantum state space
           - Grid density: Information capacity
           - Surface opacity: Quantum coherence
        """)

def create_temporal_sphere() -> go.Figure:
    """Create the base temporal sphere visualization"""
    # Parameters for the sphere's wireframe
    theta = np.linspace(0, np.pi, 20)
    phi = np.linspace(0, 2 * np.pi, 40)
    
    # Generate sphere wireframe coordinates
    theta_grid, phi_grid = np.meshgrid(theta, phi)
    x_grid = np.sin(theta_grid) * np.cos(phi_grid)
    y_grid = np.sin(theta_grid) * np.sin(phi_grid)
    z_grid = np.cos(theta_grid)
    
    # Create figure
    fig = go.Figure()
    
    # Add wireframe lines
    for i in range(len(theta)):
        fig.add_trace(
            go.Scatter3d(
                x=x_grid[:, i], y=y_grid[:, i], z=z_grid[:, i],
                mode='lines', line=dict(color='gray', width=1)
            )
        )
    for i in range(len(phi)):
        fig.add_trace(
            go.Scatter3d(
                x=x_grid[i, :], y=y_grid[i, :], z=z_grid[i, :],
                mode='lines', line=dict(color='gray', width=1)
            )
        )
    
    # Add axes labels
    labels = [
        go.Scatter3d(x=[0], y=[0], z=[1.1], text=['|0⟩'], mode='text',
                    textfont=dict(color='black', size=16)),
        go.Scatter3d(x=[0], y=[0], z=[-1.1], text=['|1⟩'], mode='text',
                    textfont=dict(color='black', size=16)),
        go.Scatter3d(x=[1.1], y=[0], z=[0], text=['|x⟩'], mode='text',
                    textfont=dict(color='black', size=16)),
        go.Scatter3d(x=[0], y=[1.1], z=[0], text=['|y⟩'], mode='text',
                    textfont=dict(color='black', size=16))
    ]
    
    for label in labels:
        fig.add_trace(label)
    
    # Update layout
    fig.update_layout(
        showlegend=False,
        scene=dict(
            xaxis=dict(showticklabels=False, showgrid=False, zeroline=False),
            yaxis=dict(showticklabels=False, showgrid=False, zeroline=False),
            zaxis=dict(showticklabels=False, showgrid=False, zeroline=False),
            camera=dict(eye=dict(x=1.5, y=1.5, z=1.5))
        ),
        margin=dict(l=0, r=0, t=0, b=0)
    )
    
    return fig

def update_temporal_paths(fig: go.Figure, speed: float, num_paths: int, show_markers: bool):
    """Update the temporal evolution paths on the visualization"""
    # Green spiral trajectory (temporal evolution)
    t = np.linspace(0, np.pi, 100)
    k = 10 * speed  # Number of turns scaled by speed
    theta_spiral = t
    phi_spiral = k * t
    x_spiral = np.sin(theta_spiral) * np.cos(phi_spiral)
    y_spiral = np.sin(theta_spiral) * np.sin(phi_spiral)
    z_spiral = np.cos(theta_spiral)
    
    fig.add_trace(go.Scatter3d(
        x=x_spiral, y=y_spiral, z=z_spiral,
        mode='lines', line=dict(color='green', width=4),
        name='Temporal Evolution'
    ))
    
    # Add parallel paths
    for i in range(num_paths):
        t_red = np.linspace(0, np.pi, 50)
        k_red = 5 * speed * (i + 1) / num_paths
        theta_red = t_red
        phi_red = k_red * t_red + (2 * np.pi * i / num_paths)
        x_red = np.sin(theta_red) * np.cos(phi_red)
        y_red = np.sin(theta_red) * np.sin(phi_red)
        z_red = np.cos(theta_red)
        
        fig.add_trace(go.Scatter3d(
            x=x_red, y=y_red, z=z_red,
            mode='lines+markers',
            marker=dict(color='red', size=3),
            line=dict(color='red', width=2),
            name=f'Parallel Path {i+1}'
        ))
    
    if show_markers:
        # Blue points (quantum states)
        points_idx = np.linspace(0, len(t) - 1, 10, dtype=int)
        fig.add_trace(go.Scatter3d(
            x=x_spiral[points_idx], y=y_spiral[points_idx], z=z_spiral[points_idx],
            mode='markers', marker=dict(color='blue', size=5),
            name='Quantum States'
        ))
        
        # Yellow points (temporal intersections)
        for i in range(num_paths):
            points_idx = np.linspace(0, len(t_red) - 1, 5, dtype=int)
            fig.add_trace(go.Scatter3d(
                x=x_red[points_idx], y=y_red[points_idx], z=z_red[points_idx],
                mode='markers', marker=dict(color='yellow', size=6),
                name=f'Temporal Intersections {i+1}'
            ))
