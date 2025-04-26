"""
Tensor Visualization Module

This module provides visualization functions for tensor states
in both gravitational and phase-polar frameworks.
"""

import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def create_unified_visualization(tensor_state, view_type="combined"):
    """
    Create visualization of unified tensor state.
    
    Args:
        tensor_state: UnifiedTensorState object
        view_type: Type of visualization
            - "combined": Show all aspects
            - "phase": Focus on phase
            - "polarization": Focus on polarization
            - "coherence": Focus on coherence
            
    Returns:
        fig: Plotly figure object
    """
    dimensions = tensor_state.dimensions
    
    if view_type == "combined":
        # Create 3-panel view with phase, polarization, and coherence
        fig = make_subplots(rows=1, cols=3, 
                           subplot_titles=("Phase Field", "Polarization Field", "Coherence Enhancement"),
                           specs=[[{"type": "heatmap"}, {"type": "heatmap"}, {"type": "heatmap"}]])
        
        # Phase field (using HSV color scale for circular values)
        fig.add_trace(
            go.Heatmap(
                z=tensor_state.phase,
                x=np.arange(dimensions),
                y=np.arange(dimensions),
                colorscale='HSV',
                showscale=True,
                colorbar=dict(title="Phase (rad)", x=0.3),
            ),
            row=1, col=1
        )
        
        # Polarization field
        fig.add_trace(
            go.Heatmap(
                z=tensor_state.polarization,
                x=np.arange(dimensions),
                y=np.arange(dimensions),
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(title="Polarization (°)", x=0.64),
            ),
            row=1, col=2
        )
        
        # Calculate base coherence for enhancement visualization
        base_coherence = np.exp(-tensor_state.rs/(2*tensor_state.r))
        
        # Coherence enhancement field
        fig.add_trace(
            go.Heatmap(
                z=tensor_state.coherence / base_coherence,
                x=np.arange(dimensions),
                y=np.arange(dimensions),
                colorscale='Plasma',
                showscale=True,
                colorbar=dict(title="Coherence Enhancement", x=0.99),
            ),
            row=1, col=3
        )
        
        # Highlight Tesla nodes on all panels
        tesla_x = []
        tesla_y = []
        
        for i in range(dimensions):
            for j in range(dimensions):
                if tensor_state.tesla_mask[i,j]:
                    tesla_x.append(j)
                    tesla_y.append(i)
        
        for col in range(1, 4):
            fig.add_trace(
                go.Scatter(
                    x=tesla_x,
                    y=tesla_y,
                    mode='markers',
                    marker=dict(
                        symbol='circle-open',
                        size=8,
                        color='rgba(255,255,255,0.7)',
                        line=dict(width=1)
                    ),
                    showlegend=(col == 1),
                    name="Tesla Nodes"
                ),
                row=1, col=col
            )
        
        # Add polarization direction vectors (downsampled for clarity)
        skip = max(1, dimensions // 10)
        u = np.cos(np.radians(tensor_state.polarization))
        v = np.sin(np.radians(tensor_state.polarization))
        
        x_coords = []
        y_coords = []
        directions = []
        
        for i in range(0, dimensions, skip):
            for j in range(0, dimensions, skip):
                x_coords.append(j)
                y_coords.append(i)
                
                # Determine arrow direction
                if u[i,j] > 0 and v[i,j] > 0:
                    directions.append('↗')
                elif u[i,j] > 0 and v[i,j] < 0:
                    directions.append('↘')
                elif u[i,j] < 0 and v[i,j] < 0:
                    directions.append('↙')
                else:
                    directions.append('↖')
        
        fig.add_trace(
            go.Scatter(
                x=x_coords,
                y=y_coords,
                mode='markers+text',
                marker=dict(
                    color='rgba(0,0,0,0)',
                    size=1,
                ),
                text=directions,
                textposition="middle center",
                textfont=dict(
                    color='rgba(255,255,255,0.8)',
                    size=10,
                ),
                showlegend=False,
            ),
            row=1, col=2
        )
        
        # Update layout
        fig.update_layout(
            title="Unified Tensor Field Visualization",
            height=400,
            width=1200,
            margin=dict(l=50, r=50, t=100, b=50),
        )
        
        # Additional layout adjustments
        for i in range(1, 4):
            fig.update_xaxes(title="X Dimension", row=1, col=i)
            fig.update_yaxes(title="Y Dimension", row=1, col=i)
    
    elif view_type == "phase":
        # Create phase-focused visualization
        fig = go.Figure()
        
        # Phase field heatmap
        fig.add_trace(
            go.Heatmap(
                z=tensor_state.phase,
                x=np.arange(dimensions),
                y=np.arange(dimensions),
                colorscale='HSV',
                showscale=True,
                colorbar=dict(title="Phase (rad)"),
            )
        )
        
        # Highlight Tesla nodes
        tesla_x = []
        tesla_y = []
        
        for i in range(dimensions):
            for j in range(dimensions):
                if tensor_state.tesla_mask[i,j]:
                    tesla_x.append(j)
                    tesla_y.append(i)
        
        fig.add_trace(
            go.Scatter(
                x=tesla_x,
                y=tesla_y,
                mode='markers',
                marker=dict(
                    symbol='circle-open',
                    size=8,
                    color='rgba(255,255,255,0.7)',
                    line=dict(width=1)
                ),
                name="Tesla Nodes"
            )
        )
        
        # Scale phases to [0,9] range for digital root visualization
        scaled_phases = tensor_state.phase * 9 / (2 * np.pi)
        dr_phases = np.zeros_like(scaled_phases)
        for i in range(dimensions):
            for j in range(dimensions):
                dr_phases[i,j] = (scaled_phases[i,j] % 9) + 1
        
        # Add digital root annotations for key points
        annotations = []
        for i in range(dimensions):
            for j in range(dimensions):
                if tensor_state.tesla_mask[i,j]:
                    annotations.append(
                        dict(
                            x=j,
                            y=i,
                            text=f"{dr_phases[i,j]:.1f}",
                            showarrow=False,
                            font=dict(color="white", size=8)
                        )
                    )
        
        fig.update_layout(
            title="Phase Field Visualization",
            annotations=annotations,
            height=600,
            width=800,
        )
        
    elif view_type == "polarization":
        # Create polarization-focused visualization
        fig = go.Figure()
        
        # Polarization field heatmap
        fig.add_trace(
            go.Heatmap(
                z=tensor_state.polarization,
                x=np.arange(dimensions),
                y=np.arange(dimensions),
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(title="Polarization (°)"),
            )
        )
        
        # Similar Tesla node highlighting and annotations as phase view
        # [Additional polarization-specific visualization code]
        
    elif view_type == "coherence":
        # Create coherence-focused visualization
        fig = go.Figure()
        
        # Calculate base coherence for enhancement visualization
        base_coherence = np.exp(-tensor_state.rs/(2*tensor_state.r))
        
        # Coherence enhancement field
        fig.add_trace(
            go.Heatmap(
                z=tensor_state.coherence / base_coherence,
                x=np.arange(dimensions),
                y=np.arange(dimensions),
                colorscale='Plasma',
                showscale=True,
                colorbar=dict(title="Coherence Enhancement"),
            )
        )
        
        # Similar Tesla node highlighting and annotations as other views
        # [Additional coherence-specific visualization code]
    
    return fig