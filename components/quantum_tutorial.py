"""
Playful Onboarding Tutorial Component with Interactive Quantum Metaphors

This component provides an engaging, metaphor-driven introduction to quantum computing concepts.
It uses familiar, everyday metaphors to build intuition for abstract quantum principles.
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib import colors
import time
import random
from typing import Dict, List, Tuple, Any, Optional
import base64
from io import BytesIO

# Helper functions for visualizations
def get_gradient_color(value, min_val=0, max_val=1, 
                      start_color=(0, 0, 255), end_color=(255, 0, 0)):
    """Get color from gradient based on value"""
    if value <= min_val:
        return start_color
    if value >= max_val:
        return end_color
    
    # Calculate interpolation factor
    factor = (value - min_val) / (max_val - min_val)
    
    # Interpolate each color component
    r = int(start_color[0] + factor * (end_color[0] - start_color[0]))
    g = int(start_color[1] + factor * (end_color[1] - start_color[1]))
    b = int(start_color[2] + factor * (end_color[2] - start_color[2]))
    
    return (r, g, b)

def rgb_to_hex(rgb):
    """Convert RGB tuple to hex string"""
    return f'#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}'

def create_bloch_sphere_metaphor():
    """Create a Bloch sphere visualization with everyday metaphor elements"""
    # Create figure
    fig = go.Figure()
    
    # Create a unit sphere
    u, v = np.mgrid[0:2*np.pi:20j, 0:np.pi:10j]
    x = np.cos(u) * np.sin(v)
    y = np.sin(u) * np.sin(v)
    z = np.cos(v)
    
    # Add sphere
    fig.add_trace(go.Surface(
        x=x, y=y, z=z,
        colorscale=[[0, 'rgba(200, 200, 255, 0.3)'], [1, 'rgba(200, 200, 255, 0.3)']],
        showscale=False,
        hoverinfo='none'
    ))
    
    # Add metaphor elements - Earth poles and compass points
    # North and South poles (quantum basis states |0⟩ and |1⟩)
    fig.add_trace(go.Scatter3d(
        x=[0, 0], y=[0, 0], z=[1, -1],
        mode='markers+text',
        marker=dict(size=10, color=['#3498db', '#e74c3c']),
        text=['North (|0⟩)', 'South (|1⟩)'],
        textposition='bottom center',
        showlegend=False
    ))
    
    # Equator points (superposition examples)
    equator_points = [
        (1, 0, 0, 'East (|+⟩)', '#2ecc71'),
        (-1, 0, 0, 'West (|-⟩)', '#2ecc71'),
        (0, 1, 0, 'Front (|i+⟩)', '#9b59b6'),
        (0, -1, 0, 'Back (|i-⟩)', '#9b59b6')
    ]
    
    fig.add_trace(go.Scatter3d(
        x=[p[0] for p in equator_points],
        y=[p[1] for p in equator_points],
        z=[p[2] for p in equator_points],
        mode='markers+text',
        marker=dict(size=8, color=[p[4] for p in equator_points]),
        text=[p[3] for p in equator_points],
        textposition='bottom center',
        showlegend=False
    ))
    
    # Add axes
    axes_length = 1.3
    axes = [
        ([0, axes_length], [0, 0], [0, 0], 'X', '#e74c3c'),
        ([0, 0], [0, axes_length], [0, 0], 'Y', '#3498db'),
        ([0, 0], [0, 0], [0, axes_length], 'Z', '#2ecc71')
    ]
    
    for axis in axes:
        fig.add_trace(go.Scatter3d(
            x=axis[0], y=axis[1], z=axis[2],
            mode='lines+text',
            line=dict(color=axis[4], width=4),
            text=[None, axis[3]],
            textposition='top center',
            showlegend=False
        ))
    
    # Add a sample qubit state as a 'traveler' on the sphere
    theta, phi = np.pi/4, np.pi/3
    x_pos = np.sin(theta) * np.cos(phi)
    y_pos = np.sin(theta) * np.sin(phi)
    z_pos = np.cos(theta)
    
    fig.add_trace(go.Scatter3d(
        x=[x_pos], y=[y_pos], z=[z_pos],
        mode='markers+text',
        marker=dict(size=12, color='#f1c40f', symbol='diamond'),
        text=['Traveler (Qubit)'],
        textposition='top center',
        showlegend=False
    ))
    
    # Add arrow from origin to point
    fig.add_trace(go.Scatter3d(
        x=[0, x_pos], y=[0, y_pos], z=[0, z_pos],
        mode='lines',
        line=dict(color='#f1c40f', width=5),
        showlegend=False
    ))
    
    # Layout
    fig.update_layout(
        title="The Quantum Globe: Where Your Qubit Can Be Anywhere",
        width=700,
        height=700,
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode='cube',
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.2)
            )
        ),
        margin=dict(l=0, r=0, b=0, t=30)
    )
    
    return fig

def create_superposition_waves_plotly():
    """Create superposition wave visualization using Plotly"""
    # Create data points
    x = np.linspace(0, 10, 500)
    
    # Three different phases for visualization
    phases = [0, 0.7, 1.4]
    
    # Create subplots
    fig = go.Figure()
    
    # Add first wave (|0⟩ state)
    y1 = np.sin(x) * 0.8
    fig.add_trace(go.Scatter(
        x=x, y=y1,
        mode='lines',
        line=dict(color='#3498db', width=3),
        name='Wave 1 (|0⟩ state)'
    ))
    
    # Add second wave (|1⟩ state)
    y2 = 0.5 * np.sin(2 * x)
    fig.add_trace(go.Scatter(
        x=x, y=y2,
        mode='lines',
        line=dict(color='#e74c3c', width=3),
        name='Wave 2 (|1⟩ state)'
    ))
    
    # Add combined wave (superposition state)
    y3 = y1 + y2
    fig.add_trace(go.Scatter(
        x=x, y=y3,
        mode='lines',
        line=dict(color='#2ecc71', width=4),
        name='Combined (Superposition)'
    ))
    
    # Add constructive interference highlight
    constructive_x = [3.5, 3.5, 4.0, 4.0]  
    constructive_y = [-2, 2, 2, -2]
    fig.add_trace(go.Scatter(
        x=constructive_x, 
        y=constructive_y,
        fill="toself",
        fillcolor="rgba(46, 204, 113, 0.2)",
        line=dict(color="rgba(46, 204, 113, 0.8)"),
        name="Constructive interference",
        hoverinfo="skip"
    ))
    
    # Add destructive interference highlight
    destructive_x = [7.7, 7.7, 8.2, 8.2]
    destructive_y = [-2, 2, 2, -2]  
    fig.add_trace(go.Scatter(
        x=destructive_x, 
        y=destructive_y,
        fill="toself",
        fillcolor="rgba(231, 76, 60, 0.2)",
        line=dict(color="rgba(231, 76, 60, 0.8)"),
        name="Destructive interference",
        hoverinfo="skip"
    ))
    
    # Add annotations
    fig.add_annotation(
        x=3.75, y=1.7,
        text="Constructive<br>Interference",
        showarrow=True,
        arrowhead=2,
        arrowsize=1,
        arrowwidth=2,
        arrowcolor="#2ecc71",
        font=dict(size=12, color="#2ecc71")
    )
    
    fig.add_annotation(
        x=7.95, y=-0.3,
        text="Destructive<br>Interference",
        showarrow=True,
        arrowhead=2,
        arrowsize=1,
        arrowwidth=2,
        arrowcolor="#e74c3c",
        font=dict(size=12, color="#e74c3c")
    )
    
    # Add probability visualization
    prob_x = [1.5, 1.5, 2.0, 2.0]
    prob_y = [-2, 2, 2, -2]
    fig.add_trace(go.Scatter(
        x=prob_x, 
        y=prob_y,
        fill="toself",
        fillcolor="rgba(155, 89, 182, 0.2)",
        line=dict(color="rgba(155, 89, 182, 0.8)"),
        name="Probability region",
        hoverinfo="skip"
    ))
    
    fig.add_annotation(
        x=1.75, y=0,
        text="Probability = |amplitude|²",
        showarrow=True,
        arrowhead=2,
        arrowsize=1,
        arrowwidth=2,
        arrowcolor="#9b59b6",
        font=dict(size=12, color="#9b59b6")
    )
    
    # Update layout
    fig.update_layout(
        title="Quantum Superposition: Wave Metaphor",
        xaxis_title="Space",
        yaxis_title="Amplitude",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="center",
            x=0.5
        ),
        autosize=False,
        width=800,
        height=500,
        margin=dict(l=50, r=50, t=80, b=50),
        plot_bgcolor='rgba(240, 240, 240, 0.8)'
    )
    
    fig.update_xaxes(
        gridcolor='rgba(200, 200, 200, 0.3)',
        zeroline=True,
        zerolinecolor='rgba(0, 0, 0, 0.3)',
        zerolinewidth=1.5
    )
    
    fig.update_yaxes(
        gridcolor='rgba(200, 200, 200, 0.3)',
        zeroline=True,
        zerolinecolor='rgba(0, 0, 0, 0.3)',
        zerolinewidth=1.5,
        range=[-2, 2]
    )
    
    return fig

def create_entanglement_metaphor():
    """Create a visualization for quantum entanglement using a dance metaphor"""
    # Creating a figure for synchronized dancers
    fig = go.Figure()
    
    # Time points
    t = np.linspace(0, 2*np.pi, 30)
    
    # Create two dancers (entangled qubits) that move in synchronized patterns
    # When one spins clockwise, the other spins counter-clockwise
    x1 = 4 * np.cos(t)
    y1 = 4 * np.sin(t)
    
    x2 = 4 * np.cos(t + np.pi)  # 180 degrees out of phase
    y2 = 4 * np.sin(t + np.pi)
    
    # Create color gradient that changes with position
    colors1 = [rgb_to_hex(get_gradient_color((i % 15)/15, 
                                             start_color=(41, 128, 185), 
                                             end_color=(231, 76, 60))) 
              for i in range(len(t))]
    
    colors2 = [rgb_to_hex(get_gradient_color((i % 15)/15, 
                                             start_color=(231, 76, 60), 
                                             end_color=(41, 128, 185))) 
              for i in range(len(t))]
    
    # Add first dancer trace with arrows showing direction
    for i in range(len(t)-1):
        fig.add_trace(go.Scatter(
            x=[x1[i], x1[i+1]], 
            y=[y1[i], y1[i+1]],
            mode='lines',
            line=dict(width=5, color=colors1[i]),
            showlegend=False
        ))
        
        # Add arrow at every 3rd point
        if i % 3 == 0:
            angle = np.arctan2(y1[i+1] - y1[i], x1[i+1] - x1[i])
            arrow_x = x1[i+1] - 0.4 * np.cos(angle - np.pi/6)
            arrow_y = y1[i+1] - 0.4 * np.sin(angle - np.pi/6)
            
            fig.add_trace(go.Scatter(
                x=[arrow_x, x1[i+1]], 
                y=[arrow_y, y1[i+1]],
                mode='lines',
                line=dict(width=5, color=colors1[i]),
                showlegend=False
            ))
    
    # Add second dancer trace with arrows
    for i in range(len(t)-1):
        fig.add_trace(go.Scatter(
            x=[x2[i], x2[i+1]], 
            y=[y2[i], y2[i+1]],
            mode='lines',
            line=dict(width=5, color=colors2[i]),
            showlegend=False
        ))
        
        # Add arrow at every 3rd point
        if i % 3 == 0:
            angle = np.arctan2(y2[i+1] - y2[i], x2[i+1] - x2[i])
            arrow_x = x2[i+1] - 0.4 * np.cos(angle - np.pi/6)
            arrow_y = y2[i+1] - 0.4 * np.sin(angle - np.pi/6)
            
            fig.add_trace(go.Scatter(
                x=[arrow_x, x2[i+1]], 
                y=[arrow_y, y2[i+1]],
                mode='lines',
                line=dict(width=5, color=colors2[i]),
                showlegend=False
            ))
    
    # Add dancers as markers
    fig.add_trace(go.Scatter(
        x=[x1[-1]], y=[y1[-1]],
        mode='markers+text',
        marker=dict(size=15, color='#3498db', symbol='circle'),
        text=['Dancer A'],
        textposition='top center',
        name='Qubit A'
    ))
    
    fig.add_trace(go.Scatter(
        x=[x2[-1]], y=[y2[-1]],
        mode='markers+text',
        marker=dict(size=15, color='#e74c3c', symbol='circle'),
        text=['Dancer B'],
        textposition='top center',
        name='Qubit B'
    ))
    
    # Add invisible connecting line to show relationship
    fig.add_trace(go.Scatter(
        x=[x1[-1], x2[-1]], 
        y=[y1[-1], y2[-1]],
        mode='lines',
        line=dict(dash='dash', color='rgba(0,0,0,0.5)'),
        name='Entanglement'
    ))
    
    # Update layout
    fig.update_layout(
        title="Quantum Entanglement: The Synchronized Dance",
        width=700,
        height=500,
        xaxis=dict(
            range=[-6, 6],
            showticklabels=False,
            showgrid=False,
            zeroline=False
        ),
        yaxis=dict(
            range=[-6, 6],
            showticklabels=False,
            showgrid=False,
            zeroline=False
        ),
        plot_bgcolor='rgba(240,240,240,0.8)',
        margin=dict(l=20, r=20, t=50, b=20)
    )
    
    return fig

def create_gradient_network_metaphor():
    """Create a gradient network metaphor using a hiking trail analogy"""
    # Create a mountain landscape with trails (gradient paths)
    
    # Generate terrain data
    n = 100
    x = np.linspace(-5, 5, n)
    y = np.linspace(-5, 5, n)
    X, Y = np.meshgrid(x, y)
    
    # Create a complex terrain with multiple peaks and valleys
    Z = (
        3 * np.exp(-0.2 * (X**2 + Y**2)) - 
        2 * np.exp(-0.5 * ((X-2)**2 + (Y-2)**2)) +
        1.5 * np.exp(-0.7 * ((X+2)**2 + (Y-1)**2)) -
        1 * np.exp(-0.9 * ((X-1)**2 + (Y+2)**2))
    )
    
    # Create the terrain visualization
    fig = go.Figure()
    
    # Add terrain surface
    fig.add_trace(go.Surface(
        z=Z,
        x=X,
        y=Y,
        colorscale='Viridis',
        lighting=dict(
            ambient=0.8,
            diffuse=0.9,
            roughness=0.6,
            specular=0.4
        ),
        contours=dict(
            z=dict(
                show=True,
                usecolormap=True,
                highlightcolor="white",
                project=dict(z=True)
            )
        ),
        name='Terrain'
    ))
    
    # Generate a few hiking trails (gradient paths)
    trails = [
        # Each trail is: starting point (x, y), color, name
        ((-3, -3), "#e74c3c", "Steep Trail (Fast Path)"),
        ((-2, 2), "#3498db", "Scenic Route (Cached Path)"),
        ((3, -2), "#2ecc71", "Explorer's Path (New Path)")
    ]
    
    # Create trails
    for start_point, color, name in trails:
        # Generate trail
        start_x, start_y = start_point
        trail_x, trail_y = [start_x], [start_y]
        
        # Simple gradient descent to find path
        for _ in range(15):
            # Get current position
            x_pos, y_pos = trail_x[-1], trail_y[-1]
            
            # Skip if outside bounds
            if (x_pos <= -5 or x_pos >= 5 or y_pos <= -5 or y_pos >= 5):
                break
                
            # Find indices in grid
            x_idx = int((x_pos + 5) / 10 * (n-1))
            y_idx = int((y_pos + 5) / 10 * (n-1))
            
            # Calculate gradient
            if 0 < x_idx < n-1 and 0 < y_idx < n-1:
                dx = (Z[y_idx, x_idx+1] - Z[y_idx, x_idx-1]) / 2
                dy = (Z[y_idx+1, x_idx] - Z[y_idx-1, x_idx]) / 2
            else:
                # Edge case, just move in a predetermined direction
                dx, dy = 0.1, 0.1
            
            # Normalize gradient
            magnitude = np.sqrt(dx**2 + dy**2)
            if magnitude > 0:
                dx, dy = dx/magnitude, dy/magnitude
            
            # Move downhill (negative gradient) with some random variation
            next_x = x_pos - 0.5 * dx + 0.05 * np.random.randn()
            next_y = y_pos - 0.5 * dy + 0.05 * np.random.randn()
            
            trail_x.append(next_x)
            trail_y.append(next_y)
        
        # Get z coordinates for the trail
        trail_z = []
        for i in range(len(trail_x)):
            x_idx = int((trail_x[i] + 5) / 10 * (n-1))
            y_idx = int((trail_y[i] + 5) / 10 * (n-1))
            x_idx = max(0, min(x_idx, n-1))
            y_idx = max(0, min(y_idx, n-1))
            trail_z.append(Z[y_idx, x_idx] + 0.05)  # Slightly above surface
        
        # Add trail to figure
        fig.add_trace(go.Scatter3d(
            x=trail_x,
            y=trail_y,
            z=trail_z,
            mode='lines',
            line=dict(color=color, width=5),
            name=name
        ))
        
        # Add hiker (starting point)
        fig.add_trace(go.Scatter3d(
            x=[trail_x[0]],
            y=[trail_y[0]],
            z=[trail_z[0] + 0.2],  # Slightly above trail
            mode='markers',
            marker=dict(size=8, color=color, symbol='circle'),
            name=f"Start: {name}"
        ))
        
        # Add destination (ending point)
        fig.add_trace(go.Scatter3d(
            x=[trail_x[-1]],
            y=[trail_y[-1]],
            z=[trail_z[-1] + 0.2],  # Slightly above trail
            mode='markers',
            marker=dict(size=8, color=color, symbol='diamond'),
            name=f"End: {name}"
        ))
    
    # Add checkpoints (strategic resting points on the trail)
    checkpoints = [
        ((-1, 0), "#f39c12", "Checkpoint Alpha"),
        ((0, 1), "#9b59b6", "Checkpoint Beta"),
        ((1, -1), "#1abc9c", "Checkpoint Gamma")
    ]
    
    checkpoint_x = [p[0][0] for p in checkpoints]
    checkpoint_y = [p[0][1] for p in checkpoints]
    checkpoint_z = []
    
    for i in range(len(checkpoint_x)):
        x_idx = int((checkpoint_x[i] + 5) / 10 * (n-1))
        y_idx = int((checkpoint_y[i] + 5) / 10 * (n-1))
        x_idx = max(0, min(x_idx, n-1))
        y_idx = max(0, min(y_idx, n-1))
        checkpoint_z.append(Z[y_idx, x_idx] + 0.2)  # Slightly above surface
    
    fig.add_trace(go.Scatter3d(
        x=checkpoint_x,
        y=checkpoint_y,
        z=checkpoint_z,
        mode='markers+text',
        marker=dict(size=10, color=[p[1] for p in checkpoints], symbol='diamond'),
        text=[p[2] for p in checkpoints],
        name="Checkpoints"
    ))
    
    # Update layout
    fig.update_layout(
        title="The Gradient Network: Hiking Through Quantum State Space",
        width=800,
        height=700,
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Altitude",
            aspectratio=dict(x=1, y=1, z=0.5),
            camera=dict(
                eye=dict(x=1.5, y=-1.5, z=1.2)
            )
        ),
        margin=dict(l=0, r=0, b=0, t=30)
    )
    
    return fig

def create_tensor_origami():
    """Create an interactive origami-based visualization for tensor folding metaphor"""
    # Create figure
    fig = go.Figure()
    
    # Define the 2D folding pattern (unfolded state)
    # This represents a 2D origami pattern that folds into a 3D tensor structure
    
    # Base square grid
    grid_size = 5
    x_flat = []
    y_flat = []
    z_flat = []
    colors_flat = []
    
    # Create the 2D folding pattern with crease lines
    for i in range(grid_size + 1):
        for j in range(grid_size + 1):
            x_flat.append(i)
            y_flat.append(j)
            z_flat.append(0)
            # Color the vertices based on their position (tensor indices)
            colors_flat.append(f'rgb({30+40*i}, {100+25*j}, {180})')
    
    # Add the 2D pattern (flat sheet)
    fig.add_trace(go.Scatter3d(
        x=x_flat,
        y=y_flat, 
        z=z_flat,
        mode='markers',
        marker=dict(
            size=6,
            color=colors_flat,
            opacity=0.8
        ),
        name='2D Folding Pattern'
    ))
    
    # Create grid lines for the 2D pattern (creases)
    for i in range(grid_size + 1):
        # Horizontal lines
        x_line = [0, grid_size]
        y_line = [i, i]
        z_line = [0, 0]
        fig.add_trace(go.Scatter3d(
            x=x_line, 
            y=y_line, 
            z=z_line,
            mode='lines',
            line=dict(color='rgba(100, 100, 100, 0.4)', width=2, dash='dot'),
            showlegend=False
        ))
        
        # Vertical lines
        x_line = [i, i]
        y_line = [0, grid_size]
        z_line = [0, 0]
        fig.add_trace(go.Scatter3d(
            x=x_line, 
            y=y_line, 
            z=z_line,
            mode='lines',
            line=dict(color='rgba(100, 100, 100, 0.4)', width=2, dash='dot'),
            showlegend=False
        ))
    
    # Add diagonal fold lines that indicate how it would fold up
    fig.add_trace(go.Scatter3d(
        x=[0, grid_size],
        y=[0, grid_size],
        z=[0, 0],
        mode='lines',
        line=dict(color='rgba(255, 0, 0, 0.7)', width=3),
        name='Primary Fold Line'
    ))
    
    fig.add_trace(go.Scatter3d(
        x=[0, grid_size],
        y=[grid_size, 0],
        z=[0, 0],
        mode='lines',
        line=dict(color='rgba(0, 0, 255, 0.7)', width=3),
        name='Secondary Fold Line'
    ))
    
    # Now create the partially folded 3D version
    # This shows the same pattern but folded into 3D space
    x_folded = []
    y_folded = []
    z_folded = []
    colors_folded = []
    
    # Create a mapping between 2D points and their 3D folded positions
    # This mimics the folding process from 2D to 3D
    fold_height = 2.5  # Maximum height of the fold
    
    for i in range(grid_size + 1):
        for j in range(grid_size + 1):
            # Calculate fold height based on position
            # This creates a tent-like 3D structure from the 2D sheet
            fold_factor = 1 - abs((i - j) / grid_size)
            fold_z = fold_height * fold_factor * (1 - abs(i/grid_size - 0.5) - abs(j/grid_size - 0.5))
            
            # Apply a transformation that creates a 3D tensor structure
            x_folded.append(i)
            y_folded.append(j)
            z_folded.append(fold_z)
            colors_folded.append(f'rgb({30+40*i}, {100+25*j}, {180+40*int(fold_z)})')
    
    # Add the 3D folded structure
    fig.add_trace(go.Scatter3d(
        x=x_folded,
        y=y_folded, 
        z=z_folded,
        mode='markers',
        marker=dict(
            size=6,
            color=colors_folded,
            opacity=0.8
        ),
        name='3D Tensor Structure'
    ))
    
    # Connect points in the 3D structure to show the folded grid
    for i in range(grid_size + 1):
        # Horizontal folded lines
        x_points = []
        y_points = []
        z_points = []
        for j in range(grid_size + 1):
            idx = i * (grid_size + 1) + j
            x_points.append(x_folded[idx])
            y_points.append(y_folded[idx])
            z_points.append(z_folded[idx])
        
        fig.add_trace(go.Scatter3d(
            x=x_points, 
            y=y_points, 
            z=z_points,
            mode='lines',
            line=dict(color='rgba(100, 100, 100, 0.4)', width=1),
            showlegend=False
        ))
        
        # Vertical folded lines
        x_points = []
        y_points = []
        z_points = []
        for j in range(grid_size + 1):
            idx = j * (grid_size + 1) + i
            x_points.append(x_folded[idx])
            y_points.append(y_folded[idx])
            z_points.append(z_folded[idx])
        
        fig.add_trace(go.Scatter3d(
            x=x_points, 
            y=y_points, 
            z=z_points,
            mode='lines',
            line=dict(color='rgba(100, 100, 100, 0.4)', width=1),
            showlegend=False
        ))
    
    # Add arrows to show information flow in the tensor network
    arrow_scale = 0.7
    for i in range(1, grid_size, 2):
        for j in range(1, grid_size, 2):
            # Get 3D coordinates for this point
            idx = i * (grid_size + 1) + j
            x_start, y_start, z_start = x_folded[idx], y_folded[idx], z_folded[idx]
            
            # Create arrows in different directions to show tensor connections
            for direction in [(1, 0), (0, 1), (1, 1), (-1, 1)]:
                dx, dy = direction
                end_i, end_j = i + dx, j + dy
                
                # Skip if out of bounds
                if end_i < 0 or end_i > grid_size or end_j < 0 or end_j > grid_size:
                    continue
                
                end_idx = end_i * (grid_size + 1) + end_j
                x_end, y_end, z_end = x_folded[end_idx], y_folded[end_idx], z_folded[end_idx]
                
                # Create an arrow
                fig.add_trace(go.Scatter3d(
                    x=[x_start, x_start + arrow_scale*(x_end-x_start)],
                    y=[y_start, y_start + arrow_scale*(y_end-y_start)],
                    z=[z_start, z_start + arrow_scale*(z_end-z_start)],
                    mode='lines',
                    line=dict(
                        color='rgba(255, 165, 0, 0.8)',
                        width=4
                    ),
                    showlegend=False
                ))
    
    # Add annotations to explain the relation between 2D and 3D
    fig.add_trace(go.Scatter3d(
        x=[grid_size/2],
        y=[grid_size/2],
        z=[0],
        mode='text',
        text=["2D Matrix Representation"],
        textfont=dict(size=12),
        showlegend=False
    ))
    
    fig.add_trace(go.Scatter3d(
        x=[grid_size/2],
        y=[grid_size/2],
        z=[fold_height*0.7],
        mode='text',
        text=["3D Tensor Network"],
        textfont=dict(size=12),
        showlegend=False
    ))
    
    # Set up the layout
    fig.update_layout(
        title="Tensor Origami: 2D to 3D Transformation",
        scene=dict(
            xaxis_title="X Dimension",
            yaxis_title="Y Dimension",
            zaxis_title="Z Dimension (Folded Space)",
            aspectmode='cube',
        ),
        legend=dict(
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=0.01
        ),
        margin=dict(l=0, r=0, b=0, t=30),
        scene_camera=dict(
            eye=dict(x=1.5, y=1.5, z=1.2),
            up=dict(x=0, y=0, z=1)
        )
    )
    
    return fig

def create_library_metaphor():
    """Create a visualization for the Library of Babel using a library metaphor"""
    # Create a hexagonal library structure
    
    # Create hexagon coordinates
    def hexagon(r, center_x=0, center_y=0):
        """Return x, y coordinates of hexagon with radius r"""
        angles = np.linspace(0, 2*np.pi, 7)[:-1]  # 6 points, excluding the duplicate
        x = center_x + r * np.cos(angles)
        y = center_y + r * np.sin(angles)
        return x, y
    
    # Create figure
    fig = go.Figure()
    
    # Add central hexagon (special reading room)
    x0, y0 = hexagon(0.5)
    fig.add_trace(go.Scatter(
        x=x0, y=y0,
        fill='toself',
        fillcolor='rgba(52, 152, 219, 0.5)',
        line=dict(color='rgba(52, 152, 219, 1)', width=2),
        name='Central Reading Room',
        text=['Central Reading Room'],
        showlegend=True
    ))
    
    # Add first ring of hexagons (main library sections)
    centers = []
    labels = ['History', 'Science', 'Art', 'Math', 'Philosophy', 'Literature']
    colors = ['#e74c3c', '#2ecc71', '#f39c12', '#9b59b6', '#1abc9c', '#e67e22']
    
    for i in range(6):
        angle = i * np.pi/3
        center_x = 1.5 * np.cos(angle)
        center_y = 1.5 * np.sin(angle)
        centers.append((center_x, center_y))
        
        x, y = hexagon(0.5, center_x, center_y)
        fig.add_trace(go.Scatter(
            x=x, y=y,
            fill='toself',
            fillcolor=f'rgba({int(colors[i][1:3], 16)}, {int(colors[i][3:5], 16)}, {int(colors[i][5:7], 16)}, 0.5)',
            line=dict(color=colors[i], width=2),
            name=labels[i],
            text=[labels[i]],
            showlegend=True
        ))
    
    # Add connecting paths between rooms
    # Central to each outer room
    for i, (center_x, center_y) in enumerate(centers):
        fig.add_trace(go.Scatter(
            x=[0, center_x], y=[0, center_y],
            mode='lines',
            line=dict(color='rgba(0, 0, 0, 0.5)', width=2, dash='dash'),
            showlegend=False
        ))
    
    # Add connecting paths between adjacent outer rooms
    for i in range(6):
        x1, y1 = centers[i]
        x2, y2 = centers[(i+1)%6]
        fig.add_trace(go.Scatter(
            x=[x1, x2], y=[y1, y2],
            mode='lines',
            line=dict(color='rgba(0, 0, 0, 0.3)', width=1, dash='dash'),
            showlegend=False
        ))
    
    # Add books as small markers in each section
    for i, (center_x, center_y) in enumerate(centers):
        # Generate random book positions within each hexagon
        n_books = 15
        r_values = 0.4 * np.random.random(n_books)
        theta_values = 2 * np.pi * np.random.random(n_books)
        
        book_x = center_x + r_values * np.cos(theta_values)
        book_y = center_y + r_values * np.sin(theta_values)
        
        fig.add_trace(go.Scatter(
            x=book_x, y=book_y,
            mode='markers',
            marker=dict(
                size=6,
                color=colors[i],
                symbol='square',
                line=dict(width=1, color='#333333')
            ),
            name=f'Books: {labels[i]}',
            showlegend=False
        ))
    
    # Add a special "search path" through the library
    search_path = [
        (0, 0),  # Start at central room
        centers[2],  # Art
        centers[5],  # Literature
        centers[0],  # History
        centers[3],  # Math
        (0, 0)   # Back to central room
    ]
    
    fig.add_trace(go.Scatter(
        x=[p[0] for p in search_path],
        y=[p[1] for p in search_path],
        mode='lines+markers',
        line=dict(color='#3498db', width=3),
        marker=dict(size=8, symbol='circle'),
        name='Babel Hash Path',
        showlegend=True
    ))
    
    # Update layout
    fig.update_layout(
        title="The Library of Babel: Content-Addressable Hash System",
        width=800,
        height=600,
        plot_bgcolor='rgba(240, 240, 240, 0.8)',
        xaxis=dict(
            range=[-2.5, 2.5],
            showticklabels=False,
            showgrid=False,
            zeroline=False
        ),
        yaxis=dict(
            range=[-2.5, 2.5],
            showticklabels=False,
            showgrid=False,
            zeroline=False,
            scaleanchor="x",
            scaleratio=1
        ),
        margin=dict(l=20, r=20, t=50, b=20)
    )
    
    return fig

def create_string_tensor_visualization():
    """Create a visualization of string-based tensor with polynomial interpolation"""
    # Create string-based tensors represented as polynomial functions
    # Each string is represented by a polynomial function
    
    # Define our base polynomial functions (strings)
    def poly1(x):
        return 0.5*x**2 - 0.3*x + 1
        
    def poly2(x):
        return -0.2*x**2 + 1.5*x - 0.5
        
    def poly3(x):
        return 0.1*x**3 - 0.4*x + 2
    
    # Generate x values
    x = np.linspace(-3, 3, 100)
    
    # Calculate y values for each polynomial
    y1 = poly1(x)
    y2 = poly2(x)
    y3 = poly3(x)
    
    # Create figure
    fig = go.Figure()
    
    # Add base polynomials (our "strings")
    fig.add_trace(go.Scatter(
        x=x, y=y1,
        mode='lines',
        line=dict(color='#3498db', width=3),
        name='String A: 0.5x² - 0.3x + 1'
    ))
    
    fig.add_trace(go.Scatter(
        x=x, y=y2,
        mode='lines',
        line=dict(color='#e74c3c', width=3),
        name='String B: -0.2x² + 1.5x - 0.5'
    ))
    
    fig.add_trace(go.Scatter(
        x=x, y=y3,
        mode='lines',
        line=dict(color='#2ecc71', width=3),
        name='String C: 0.1x³ - 0.4x + 2'
    ))
    
    # Create interpolated "gradients" between strings at different points
    # These represent tensor connections in the gradient
    
    # Points to highlight for interpolation
    interp_points = [
        (-2, 'Point 1'), 
        (0, 'Point 2'), 
        (2, 'Point 3')
    ]
    
    # Add interpolation markers and connecting lines
    for x_pos, label in interp_points:
        # Find the corresponding y values on each curve
        y_pos1 = poly1(x_pos)
        y_pos2 = poly2(x_pos)
        y_pos3 = poly3(x_pos)
        
        # Add markers at the points
        fig.add_trace(go.Scatter(
            x=[x_pos, x_pos, x_pos],
            y=[y_pos1, y_pos2, y_pos3],
            mode='markers',
            marker=dict(size=10, color=['#3498db', '#e74c3c', '#2ecc71']),
            showlegend=False
        ))
        
        # Add connecting lines to show tensor structure
        fig.add_trace(go.Scatter(
            x=[x_pos, x_pos],
            y=[y_pos1, y_pos2],
            mode='lines',
            line=dict(color='rgba(150, 150, 150, 0.7)', width=2, dash='dash'),
            showlegend=False
        ))
        
        fig.add_trace(go.Scatter(
            x=[x_pos, x_pos],
            y=[y_pos2, y_pos3],
            mode='lines',
            line=dict(color='rgba(150, 150, 150, 0.7)', width=2, dash='dash'),
            showlegend=False
        ))
        
        fig.add_trace(go.Scatter(
            x=[x_pos, x_pos],
            y=[y_pos1, y_pos3],
            mode='lines',
            line=dict(color='rgba(150, 150, 150, 0.7)', width=2, dash='dash'),
            showlegend=False
        ))
        
        # Add text annotation
        fig.add_annotation(
            x=x_pos,
            y=max(y_pos1, y_pos2, y_pos3) + 0.5,
            text=label,
            showarrow=True,
            arrowhead=2,
            arrowcolor="#9b59b6",
            arrowwidth=1.5,
            arrowsize=1,
            font=dict(color="#9b59b6", size=12)
        )
    
    # Add interpolated polynomials to show gradient states
    # This creates new "strings" that represent the interpolated states
    
    # Between String A and String B
    alpha = 0.4  # Interpolation factor
    y_interp1 = alpha * y1 + (1-alpha) * y2
    
    fig.add_trace(go.Scatter(
        x=x, y=y_interp1,
        mode='lines',
        line=dict(color='#9b59b6', width=2, dash='dot'),
        name=f'Gradient AB (α={alpha})'
    ))
    
    # Between String B and String C
    alpha = 0.7  # Different interpolation factor
    y_interp2 = alpha * y2 + (1-alpha) * y3
    
    fig.add_trace(go.Scatter(
        x=x, y=y_interp2,
        mode='lines',
        line=dict(color='#f39c12', width=2, dash='dot'),
        name=f'Gradient BC (α={alpha})'
    ))
    
    # Add error states - polynomials that have "deviated" from expected interpolation
    # This represents errors in the tensor
    x_err = np.linspace(0.5, 2.5, 30)
    y_err = y_interp2[50:80] + 0.7 * np.random.rand(30) - 0.2
    
    fig.add_trace(go.Scatter(
        x=x_err, y=y_err,
        mode='lines',
        line=dict(color='#e67e22', width=3),
        name='Error State'
    ))
    
    # Add correction path showing how error correction works
    # This represents how the system corrects errors
    x_correction = np.linspace(0.5, 2.5, 6)
    y_start = y_err 
    y_end = y_interp2[50:80:5]
    
    for i in range(len(x_correction)-1):
        fig.add_trace(go.Scatter(
            x=[x_correction[i], x_correction[i+1]],
            y=[y_start[i*5], y_end[i+1]],
            mode='lines+markers',
            line=dict(color='#e67e22', width=1.5, dash='dashdot'),
            marker=dict(size=8, color='#c0392b'),
            showlegend=(i==0),
            name='Correction Path'
        ))
    
    # Add shaded region to highlight tensor structure
    x_fill = np.concatenate([x, x[::-1]])
    y_fill = np.concatenate([y1, y3[::-1]])
    
    fig.add_trace(go.Scatter(
        x=x_fill, 
        y=y_fill,
        fill='toself',
        fillcolor='rgba(100, 100, 200, 0.1)',
        line=dict(color='rgba(100, 100, 200, 0.2)'),
        name='Tensor Space',
        hoverinfo='skip'
    ))
    
    # Update layout
    fig.update_layout(
        title="String Tensor Representation with Polynomial Gradients",
        xaxis_title="Parameter Space",
        yaxis_title="Function Value",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="center",
            x=0.5
        ),
        width=800,
        height=600,
        plot_bgcolor='rgba(240, 240, 240, 0.8)'
    )
    
    fig.update_xaxes(
        gridcolor='rgba(200, 200, 200, 0.3)',
        zeroline=True,
        zerolinecolor='rgba(0, 0, 0, 0.3)',
        zerolinewidth=1.5
    )
    
    fig.update_yaxes(
        gridcolor='rgba(200, 200, 200, 0.3)',
        zeroline=True,
        zerolinecolor='rgba(0, 0, 0, 0.3)',
        zerolinewidth=1.5
    )
    
    return fig

def render_quantum_tutorial():
    """Main function to render the quantum tutorial component"""
    st.markdown("<h1 style='text-align: center;'>🔍 Quantum Computing Through Metaphors</h1>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style='background-color: #f0f5ff; padding: 15px; border-radius: 10px; border-left: 5px solid #3498db;'>
    <h3 style='margin-top: 0;'>Welcome to Your Quantum Journey!</h3>
    <p>
    Abstract quantum concepts can be challenging to understand, but everyday metaphors can help build intuition.
    This interactive tutorial uses familiar concepts to explain the strange, wonderful world of quantum computing.
    </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Tutorial sections in tabs
    tutorial_tab1, tutorial_tab2, tutorial_tab3, tutorial_tab4, tutorial_tab5, tutorial_tab6, tutorial_tab7 = st.tabs([
        "🌎 Quantum States: The Globe Traveler", 
        "🌊 Superposition: Ripples in a Pond",
        "💃 Entanglement: The Synchronized Dance",
        "🏞️ Gradient Networks: Mountain Trails",
        "📚 Library of Babel: Infinite Knowledge",
        "🧵 String Tensors: Polynomial Gradients",
        "📐 Tensor Origami: 2D to 3D Mapping"
    ])
    
    # Tab 1: Quantum States as Globe Exploration
    with tutorial_tab1:
        st.markdown("""
        ## Quantum States: The Globe Traveler
        
        Imagine our qubit as a traveler on a globe (the Bloch sphere). 
        
        * **North Pole** represents state |0⟩ (classical bit 0)
        * **South Pole** represents state |1⟩ (classical bit 1)
        * **Anywhere else** on the globe represents a **quantum superposition**
        
        Unlike a classical bit that can only be at the North or South poles, 
        our quantum traveler can be anywhere on the globe's surface!
        
        The **exact position** is defined by two coordinates:
        * **Latitude** (θ, theta): How far from North pole (0 to π)
        * **Longitude** (φ, phi): Position around the equator (0 to 2π)
        
        #### Try to visualize:
        * North Pole = Pure |0⟩ state
        * South Pole = Pure |1⟩ state
        * Equator = Equal superposition of |0⟩ and |1⟩ (with different phases)
        """)
        
        # Display the Bloch sphere visualization
        bloch_fig = create_bloch_sphere_metaphor()
        st.plotly_chart(bloch_fig, use_container_width=True)
        
        with st.expander("Why is this useful to understand?"):
            st.markdown("""
            When we work with quantum states in our gradient network and holographic system:
            
            1. **Position matters**: The position of a quantum state on this sphere determines its properties
            2. **Paths matter**: Moving between states follows paths on this sphere
            3. **Geometric understanding**: Many quantum algorithms can be understood as specific motions on this sphere
            
            Our system uses this geometric understanding to create optimized "roadmaps" through quantum state space!
            """)
    
    # Tab 2: Superposition as Wave Interference
    with tutorial_tab2:
        st.markdown("""
        ## Superposition: Ripples in a Pond
        
        Think of quantum superposition like overlapping ripples in a pond.
        
        * When you drop two stones in water, their waves combine
        * Where waves meet, they can **add together** (constructive interference) or **cancel out** (destructive interference)
        * The combined wave pattern contains information about **both** original waves
        
        Similarly, a qubit in superposition is like a combined wave pattern:
        * It exists in a combination of states |0⟩ and |1⟩ simultaneously
        * The "amplitude" of each state determines the probability of measuring that result
        * When we observe (measure) the qubit, the wave function "collapses" to just one state
        
        #### The Mathematical Reality:
        * A qubit in superposition is described as: α|0⟩ + β|1⟩
        * Where probabilities |α|² + |β|² = 1
        * Measuring gives |0⟩ with probability |α|² or |1⟩ with probability |β|²
        """)
        
        # Create Plotly wave visualization
        superposition_fig = create_superposition_waves_plotly()
        st.plotly_chart(superposition_fig, use_container_width=True)
        
        with st.expander("How do we use superposition in our system?"):
            st.markdown("""
            In our static tensor gradient network:
            
            1. **Parallel Processing**: Superposition allows calculations to consider multiple paths simultaneously
            2. **Quantum Advantage**: Searching through all possible paths happens in parallel through superposition
            3. **Efficient Representation**: Our system uses superposition principles to represent complex gradient spaces
            
            When one wave (blue) represents |0⟩ and another wave (red) represents |1⟩, their combined wave (green) represents a superposition of both!
            """)
            
            st.success("Practical Takeaway: When our system talks about 'quantum state superposition', it means the system exists in multiple states at once, allowing for more efficient exploration of the solution space.")
    
    # Tab 3: Entanglement as Synchronized Dancing
    with tutorial_tab3:
        st.markdown("""
        ## Entanglement: The Synchronized Dance
        
        Quantum entanglement is like two dancers performing a perfectly synchronized routine.
        
        * Two dancers (qubits) become "entangled" through special preparation
        * No matter how far apart they move, their actions remain perfectly coordinated
        * If one dancer spins clockwise, the other immediately spins counter-clockwise
        * This happens instantly, with no visible communication between them
        
        This "spooky action at a distance" (as Einstein called it) is a fundamental feature of quantum mechanics:
        
        * Entangled qubits share a single quantum state
        * Measuring one immediately affects the other, regardless of distance
        * The "knowledge" transfers faster than the speed of light
        * Yet, amazingly, no useful information can be transmitted this way
        
        #### In mathematical terms:
        * Entangled qubits cannot be described independently
        * Their joint state cannot be factored into individual states
        * Example of an entangled state: |ψ⟩ = (|00⟩ + |11⟩)/√2
        """)
        
        # Display entanglement visualization
        entanglement_fig = create_entanglement_metaphor()
        st.plotly_chart(entanglement_fig, use_container_width=True)
        
        with st.expander("How does entanglement help our system?"):
            st.markdown("""
            In our holographic system and gradient networks:
            
            1. **Information Linking**: Entanglement allows distinct parts of our tensor network to maintain correlations
            2. **Efficient Updates**: When one part of the network changes, entangled sections update automatically
            3. **Error Correlation**: Errors in one section help identify potential errors in entangled sections
            
            The metaphor of synchronized dancers helps visualize how changes in one part of our system propagate to other parts without explicit updating.
            """)
    
    # Tab 4: Gradient Networks as Mountain Trails
    with tutorial_tab4:
        st.markdown("""
        ## Gradient Networks: Mountain Trails
        
        Our static tensor gradient network is like an optimized hiking trail system through mountains.
        
        * **Terrain** represents the complex quantum state space
        * **Hikers** are like data requests moving through the system
        * **Trails** are optimized paths (gradients) between important locations
        * **Checkpoints** are strategic locations that provide shortcuts
        
        In traditional systems, to get from point A to B:
        * You must visit all points in between (like walking every step of the path)
        * This is slow and requires O(n) operations
        
        In our gradient network system:
        * We maintain a "trail map" of the optimal paths
        * Checkpoints allow hikers to "teleport" to known locations
        * This creates logarithmic O(log n) access to any point
        * Frequently used trails become better maintained (cached)
        
        #### The mathematical insights:
        * Gradient field maps the direction of steepest descent/ascent at each point
        * Chebyshev polynomials optimize interpolation between checkpoints
        * Strategic checkpoint placement minimizes overall travel distance
        """)
        
        # Display gradient network visualization
        gradient_fig = create_gradient_network_metaphor()
        st.plotly_chart(gradient_fig, use_container_width=True)
        
        with st.expander("How does this translate to our actual system?"):
            st.markdown("""
            Our static tensor gradient network:
            
            1. **Gradient Mapping**: Creates a mathematical "map" of the fastest paths through tensor space
            2. **Cached Paths**: Remembers frequently used routes to avoid recalculation
            3. **Strategic Checkpoints**: Places mathematical reference points at key locations
            4. **Chebyshev Optimization**: Uses advanced mathematics to interpolate between known points
            
            Just as a hiker doesn't need to explore the entire mountain to reach the peak, our system doesn't need to process the entire tensor space to find optimal paths!
            """)
    
    # Tab 5: Library of Babel Metaphor
    with tutorial_tab5:
        st.markdown("""
        ## Library of Babel: Infinite Knowledge
        
        Our hash-based storage system works like Jorge Luis Borges' Library of Babel:
        
        * The library contains every possible book
        * Instead of searching by title, we search by content
        * Given any page, we can immediately find its exact location
        * The location is a direct function of the content itself
        
        This is content-addressable storage:
        
        * Data is retrieved based on what it contains, not where it's stored
        * Each piece of data has a unique "hash" (like coordinates in the library)
        * Finding data becomes O(1) - instant retrieval regardless of library size
        * Similar content has similar coordinates (semantic locality)
        
        #### The mathematical foundation:
        * Content hashing creates a unique fingerprint for each piece of data
        * Locality-sensitive hashing ensures similar content has similar fingerprints
        * Holographic encoding spreads information across the system for resilience
        """)
        
        # Display Library of Babel visualization
        library_fig = create_library_metaphor()
        st.plotly_chart(library_fig, use_container_width=True)
        
        with st.expander("How does this apply to our tensor gradient system?"):
            st.markdown("""
            In our Library of Babel integration:
            
            1. **Content Addressing**: States are identified by their content, not by arbitrary IDs
            2. **Hash Pathways**: Similar states have similar hashes, creating natural "neighborhoods"
            3. **O(1) Retrieval**: States can be retrieved instantly regardless of system size
            4. **Semantic Coherence**: The hash structure maintains relationships between related states
            
            This creates an efficient lookup system that fundamentally understands the relationships between quantum states!
            """)
    
    # Tab 6: String Tensors with Polynomial Functions
    with tutorial_tab6:
        st.markdown("""
        ## String Tensors: Polynomial Gradients
        
        Tensors can be visualized as interconnected polynomial functions or "strings" that evolve through parameter space:
        
        * **Strings** are represented as polynomial functions (like y = ax² + bx + c)
        * **Tensor structure** forms when we connect these strings at various points
        * **Gradients** are created through polynomial interpolation between strings
        * **Errors** appear as deviations from expected interpolation
        
        In our static environment:
        * String tensors maintain fixed relationships
        * Interpolation creates consistent new "strings" between existing ones
        * The tensor structure is predictable and errors are easy to detect
        
        In our dynamic environment:
        * Strings constantly evolve according to their equations
        * We need both pre-interpolation and post-interpolation error correction
        * Pre-correction anticipates how strings will change
        * Post-correction fixes errors after they occur
        
        #### Mathematical representation:
        * Base strings are polynomial functions: f₁(x), f₂(x), f₃(x)
        * Interpolation: f_interp(x) = α·f₁(x) + (1-α)·f₂(x) where α is the interpolation factor
        * Error detection: |f_actual(x) - f_expected(x)| > threshold
        """)
        
        # Display string tensor visualization
        string_tensor_fig = create_string_tensor_visualization()
        st.plotly_chart(string_tensor_fig, use_container_width=True)
        
        with st.expander("How does this relate to our tensor gradient system?"):
            st.markdown("""
            In our tensor gradient network:
            
            1. **String Representation**: Core functions in our system are represented as mathematical "strings"
            2. **Gradient Space**: The space between strings forms our interpolation gradient
            3. **Tensor Structure**: Connections between strings at different points create the tensor network
            4. **Error Correction**: Both pre and post error correction work together to maintain tensor coherence
            
            The visualization shows how our system creates smooth transitions between states through interpolation, and how errors are detected and corrected along these paths.
            """)
            
        with st.expander("Why do we need both pre and post error correction?"):
            st.markdown("""
            Our system uses both types of error correction for complete reliability:
            
            1. **Pre-Interpolation** (Predictive):
               * Anticipates tensor changes before they happen
               * Based on historical patterns and mathematical predictions
               * Prevents many errors from occurring in the first place
               * Works well for predictable patterns
               * Example: The system predicts string movement and begins adjusting before errors occur
            
            2. **Post-Interpolation** (Reactive):
               * Detects and fixes errors after they occur
               * Based on comparing actual vs. expected states
               * Handles unexpected deviations that prediction missed
               * Important safety net for unexpected events
               * Example: The orange correction path shows adjustment back to expected state
            
            Together, these create a robust system that handles both predictable and unexpected tensor evolution!
            """)
            
    # Tab 7: Tensor Origami - 2D to 3D Mapping
    with tutorial_tab7:
        st.markdown("""
        ## Tensor Origami: 2D to 3D Mapping
        
        Origami (paper folding) provides a perfect metaphor for how holographic tensor environments work:
        
        * A **flat sheet of paper** represents a 2D matrix/tensor
        * **Folding the paper** transforms it into a 3D structure
        * **Fold lines** (creases) define how dimensions connect
        * **Fold patterns** determine the resulting 3D structure
        
        In our holographic tensor environment:
        
        * **2D matrices** are "folded" into higher-dimensional tensors
        * **Folding operations** create relationships between dimensions
        * **Crease patterns** define information pathways
        * **Fold intersections** create information nodes
        
        This transformation allows us to:
        
        * Represent complex multi-dimensional data in simpler formats
        * Create mappings between different dimensional representations
        * Preserve relationships even when the format changes
        * Transform data between 2D and 3D representations efficiently
        
        #### Mathematical representation:
        * 2D matrix entries become coordinates in the unfolded state
        * Fold operations are tensor transformations
        * The folded state shows tensor rank and interconnections
        * Information flows along fold lines (tensor indices)
        """)
        
        # Create an integrated visualization approach based on the reference image
        st.markdown("### Tensor Origami System")
        
        # Use the reference image as inspiration for a unified visualization
        st.image("assets/fractal_spin_network.png", caption="Fractal Spin Network: Inspiration for our Tensor Origami System")
        
        # Add an interactive element to demonstrate the folding concept
        st.markdown("#### Interactive Demonstration: 2D to 3D Folding Process")
        fold_percent = st.slider("Folding Progress", 0, 100, 50, help="Adjust to visualize the folding process from 2D to 3D")
        
        # Create a simple demonstration of the folding process based on slider
        import plotly.graph_objects as go
        import numpy as np
        
        def create_folding_demo(fold_percent):
            # Base parameters for the folding demo
            fold_factor = fold_percent / 100.0
            grid_size = 4
            
            # Create a figure
            fig = go.Figure()
            
            # Create the base 2D grid points
            x_grid, y_grid = np.meshgrid(np.linspace(0, grid_size, grid_size+1), 
                                          np.linspace(0, grid_size, grid_size+1))
            x_flat = x_grid.flatten()
            y_flat = y_grid.flatten()
            
            # Calculate folded z-coordinates based on fold pattern and slider
            # Using a simplex pattern that creates a fold along diagonals
            z_fold = np.zeros_like(x_flat)
            max_height = 2.0
            
            for i in range(len(x_flat)):
                x, y = x_flat[i], y_flat[i]
                # Calculate folding height based on position pattern
                fold_height = max_height * (1 - abs((x/grid_size - y/grid_size)))
                # Apply the fold percentage
                z_fold[i] = fold_height * fold_factor
            
            # Color points based on height
            colors = [f'rgb({int(50+150*z/max_height)}, {int(100+100*z/max_height)}, {int(200)})'
                     for z in z_fold]
            
            # Plot points in 3D
            fig.add_trace(go.Scatter3d(
                x=x_flat, y=y_flat, z=z_fold,
                mode='markers',
                marker=dict(
                    size=8,
                    color=colors,
                    opacity=0.8
                ),
                name='Folding Points'
            ))
            
            # Add grid lines showing the folding pattern
            for i in range(grid_size + 1):
                # Horizontal grid lines
                x_line = x_grid[i]
                y_line = y_grid[i]
                z_line = np.zeros(grid_size + 1)
                for j in range(grid_size + 1):
                    idx = i * (grid_size + 1) + j
                    z_line[j] = z_fold[idx]
                
                fig.add_trace(go.Scatter3d(
                    x=x_line, y=y_line, z=z_line,
                    mode='lines',
                    line=dict(color='rgba(100, 100, 100, 0.8)', width=3),
                    showlegend=False
                ))
                
                # Vertical grid lines
                x_line = x_grid[:,i]
                y_line = y_grid[:,i]
                z_line = np.zeros(grid_size + 1)
                for j in range(grid_size + 1):
                    idx = j * (grid_size + 1) + i
                    z_line[j] = z_fold[idx]
                
                fig.add_trace(go.Scatter3d(
                    x=x_line, y=y_line, z=z_line,
                    mode='lines',
                    line=dict(color='rgba(100, 100, 100, 0.8)', width=3),
                    showlegend=False
                ))
            
            # Add diagonal fold line
            fig.add_trace(go.Scatter3d(
                x=[0, grid_size],
                y=[0, grid_size],
                z=[0, 0],
                mode='lines',
                line=dict(color='rgba(255, 0, 0, 0.9)', width=4),
                name='Primary Fold Line'
            ))
            
            # Add information flow arrows where tensor operations happen
            if fold_factor > 0.3:
                # Only show these when folded enough to be visible
                for i in range(1, grid_size, 2):
                    for j in range(1, grid_size, 2):
                        idx = i * (grid_size + 1) + j
                        x_start, y_start, z_start = x_flat[idx], y_flat[idx], z_fold[idx]
                        
                        # Create an information flow arrow
                        arrow_length = 0.3 + 0.3 * fold_factor
                        
                        fig.add_trace(go.Scatter3d(
                            x=[x_start, x_start],
                            y=[y_start, y_start],
                            z=[z_start, z_start + arrow_length],
                            mode='lines',
                            line=dict(color='rgba(0, 255, 0, 0.8)', width=5),
                            showlegend=(i==1 and j==1),
                            name='Information Flow'
                        ))
            
            # Configure layout
            fig.update_layout(
                title=f"Origami Folding Process: {fold_percent}% Complete",
                scene=dict(
                    xaxis_title="X (Matrix Dimension)",
                    yaxis_title="Y (Matrix Dimension)",
                    zaxis_title="Z (Tensor Dimension)",
                    aspectmode='cube',
                ),
                margin=dict(l=0, r=0, b=0, t=30),
                scene_camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.2),
                    up=dict(x=0, y=0, z=1)
                ),
                height=500
            )
            
            return fig
        
        # Display the folding demonstration
        folding_fig = create_folding_demo(fold_percent)
        st.plotly_chart(folding_fig, use_container_width=True)
        
        # Explanation of the connection between the image and tensor origami concepts
        st.markdown("""
        The fractal spin network shown above serves as the foundation for our tensor origami system, illustrating:
        
        1. **2D to 3D Transformation**: Just as the fractal pattern shows transformations across dimensions,
           our tensor origami system folds 2D matrices into higher-dimensional tensor structures
        
        2. **Information Pathways**: The network connections visible in the fractal represent the fold lines
           in our origami system that define information flow paths
        
        3. **Node Intersections**: Where lines meet in the fractal network, computational nodes form in our
           tensor system, creating interconnection points for data processing
        
        4. **Geometric Encoding**: The geometric patterns showcase how multi-dimensional data can be
           represented through carefully designed spatial relationships
        """)
        
        with st.expander("How is origami related to our tensor system?"):
            st.markdown("""
            In our tensor network and holographic encoding:
            
            1. **Dimensional Transformation**: Just as origami transforms 2D paper into 3D structures, our system transforms lower-dimensional data representations into higher-dimensional tensor spaces
            
            2. **Preserved Relationships**: The fold lines preserve relationships between points in 2D and 3D space - similarly our system maintains data relationships across dimensional transformations
            
            3. **Information Pathways**: The creases in origami become information flow channels in our tensor network
            
            4. **Node Creation**: Where fold lines intersect, we create computational nodes in our tensor network
            
            5. **Reversible Transformations**: Just as origami can be folded and unfolded, our system can transform data between different dimensional representations without information loss
            """)
            
        with st.expander("Why does this dimensional mapping matter?"):
            st.markdown("""
            The origami-like dimensional mapping provides crucial benefits:
            
            1. **Computational Efficiency**: Many algorithms work more efficiently in specific dimensional representations
            
            2. **Data Compression**: Higher-dimensional relationships can be encoded in lower-dimensional formats
            
            3. **Information Density**: The folded structure stores more information in less space
            
            4. **Pattern Recognition**: Complex patterns in higher dimensions become visible in the folded structure
            
            5. **Gradient Propagation**: Information and gradients flow naturally along the fold lines of our tensor network
            
            This approach allows our system to optimize both storage and computation by choosing the most appropriate dimensional representation for each task!
            """)
    
    # Final section - Putting it all together
    st.markdown("""
    ---
    
    ## Putting It All Together
    
    These metaphors combine to explain how our system works:
    
    1. **Quantum States** (Globe Traveler): Our system manages quantum states positioned on the Bloch sphere
    
    2. **Superposition** (Wave Interference): We use superposition principles for efficient parallel processing
    
    3. **Entanglement** (Synchronized Dance): Parts of our system maintain correlations through entanglement-like properties
    
    4. **Gradient Networks** (Mountain Trails): We create optimized paths through the state space with strategic checkpoints
    
    5. **Library of Babel** (Infinite Library): We use content-addressable hashing for efficient storage and retrieval
    
    6. **String Tensors** (Polynomial Gradients): We represent tensors as interconnected polynomial functions with error correction
    
    7. **Tensor Origami** (2D to 3D Mapping): We transform between dimensional representations using origami-inspired folding patterns
    
    Together, these create a powerful system that navigates the complexity of quantum-inspired algorithms with unprecedented efficiency!
    """)
    
    # Call to action
    st.success("Now that you understand the metaphors, explore the actual system components to see these principles in action!")