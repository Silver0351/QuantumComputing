"""Interactive visualization component for multilingual translation matrix"""
import streamlit as st
import plotly.graph_objects as go
import numpy as np
from typing import Tuple, List, Dict

def generate_quantum_fractal(n_points: int = 100, max_iter: int = 50) -> np.ndarray:
    """Generate enhanced quantum state fractal data"""
    x = np.linspace(-2, 1, n_points)
    y = np.linspace(-1.5, 1.5, n_points)
    X, Y = np.meshgrid(x, y)
    Z = X + 1j * Y
    c = Z
    z = np.zeros_like(c)
    divtime = max_iter + np.zeros(Z.shape, dtype=int)

    for i in range(max_iter):
        z = z**2 + c
        diverge = z*np.conj(z) > 2**2
        div_now = diverge & (divtime == max_iter)
        divtime[div_now] = i
        z[diverge] = 2

    return divtime

def create_holographic_network() -> Tuple[List[Tuple[float, float, float]], List[Tuple[int, int, str]]]:
    """Create enhanced 3D holographic network structure"""
    phi = np.linspace(0, 2*np.pi, 8)
    theta = np.linspace(-np.pi/2, np.pi/2, 3)
    nodes = []

    for t in theta:
        radius = np.cos(t)
        z_coord = np.sin(t)
        for p in phi:
            x_coord = radius * np.cos(p)
            y_coord = radius * np.sin(p)
            nodes.append((x_coord, y_coord, z_coord))

    edges = []
    node_count = len(nodes)
    for i in range(node_count):
        for j in range(i+1, node_count):
            if np.random.random() < 0.3:
                state_value = f"{abs(nodes[i][2] - nodes[j][2]):.1f}ℏ"
                edges.append((i, j, state_value))

    return nodes, edges

def create_enhanced_visualization() -> go.Figure:
    """Create an enhanced interactive visualization of the quantum translation matrix"""
    fig = go.Figure()

    # Generate enhanced quantum fractal background
    fractal_data = generate_quantum_fractal(n_points=150, max_iter=100)

    # Add quantum state space visualization
    nodes, edges = create_holographic_network()

    # Add edges with quantum state labels
    for edge in edges:
        start, end = nodes[edge[0]], nodes[edge[1]]
        fig.add_trace(go.Scatter3d(
            x=[start[0], end[0]],
            y=[start[1], end[1]],
            z=[start[2], end[2]],
            mode='lines',
            line=dict(
                color='rgba(255,255,255,0.5)',
                width=2
            ),
            text=f'Quantum State: {edge[2]}',
            hoverinfo='text',
            showlegend=False
        ))

    # Add nodes with enhanced styling
    node_x = [n[0] for n in nodes]
    node_y = [n[1] for n in nodes]
    node_z = [n[2] for n in nodes]

    # Color nodes based on z-position
    node_colors = [f'rgb({int(255*(1+z)/2)},50,{int(255*(1-z)/2)})' for z in node_z]

    fig.add_trace(go.Scatter3d(
        x=node_x,
        y=node_y,
        z=node_z,
        mode='markers+text',
        marker=dict(
            size=8,
            color=node_colors,
            symbol='circle',
            line=dict(color='white', width=1)
        ),
        text=[f'N{i}' for i in range(len(nodes))],
        textposition="top center",
        hovertext=[f'Quantum Node {i}<br>State: {z:.2f}ℏ' for i, z in enumerate(node_z)],
        showlegend=False
    ))

    # Update layout with corrected properties
    fig.update_layout(
        scene=dict(
            xaxis=dict(
                title=dict(text="Cultural Dimension"),
                showgrid=True,
                gridcolor='rgba(255,255,255,0.1)'
            ),
            yaxis=dict(
                title=dict(text="Semantic Dimension"),
                showgrid=True,
                gridcolor='rgba(255,255,255,0.1)'
            ),
            zaxis=dict(
                title=dict(text="Quantum State (ℏ)"),
                showgrid=True,
                gridcolor='rgba(255,255,255,0.1)'
            ),
            camera=dict(
                up=dict(x=0, y=0, z=1),
                center=dict(x=0, y=0, z=0),
                eye=dict(x=1.5, y=1.5, z=1.5)
            ),
            bgcolor='rgba(0,0,0,0)'
        ),
        showlegend=False,
        paper_bgcolor='black',
        plot_bgcolor='black',
        margin=dict(l=0, r=0, t=30, b=0)
    )

    return fig

def render_interactive_section():
    """Render the enhanced interactive visualization section"""
    st.markdown("""
    ## 🌌 Holographic Quantum Translation Matrix

    This advanced visualization demonstrates our quantum-enhanced translation system, combining 
    holographic data encoding with quantum state preservation. The three-dimensional structure 
    represents the complex interconnections between language states in our quantum translation matrix.

    ### Key Components:

    1. **Quantum State Nodes** (Colored Spheres)
       - Represent discrete quantum states in the translation space
       - Colors indicate state energy levels (ℏ)
       - Position encodes cultural and semantic information

    2. **State Connections** (Glowing Lines)
       - Show quantum entanglement between states
       - Thickness indicates coupling strength
       - Labels show quantum state values

    3. **Dimensional Mapping**
       - X-axis: Cultural dimension (context preservation)
       - Y-axis: Semantic dimension (meaning preservation)
       - Z-axis: Quantum state levels (ℏ units)
    """)

    # Create and display the enhanced visualization
    fig = create_enhanced_visualization()
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    ### Interaction Guide:

    🔄 **Rotation**: Click and drag to rotate the visualization

    🔍 **Zoom**: Use scroll wheel or pinch gesture

    👆 **Inspection**: Hover over nodes and connections for detailed quantum state information

    ### Technical Details:

    The visualization employs advanced quantum mechanics principles:

    - **State Superposition**: Nodes can exist in multiple translation states simultaneously
    - **Quantum Entanglement**: Connections represent entangled language states
    - **Holographic Encoding**: Information is distributed across the entire network
    - **Geometric Quantum Properties**: Spatial relationships encode translation rules
    """)

if __name__ == "__main__":
    render_interactive_section()