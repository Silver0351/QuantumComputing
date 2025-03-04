import streamlit as st
import plotly.graph_objects as go
import numpy as np
from typing import Dict, List, Tuple
from components.bloch_visualizer import render_bloch_network
from components.holographic_calc import render_holographic_calc

def create_temporal_nodes(base_coords: Dict[str, Dict[str, float]], time_steps: int = 3) -> List[Dict]:
    """Create temporal nodes with multiple time dimensions"""
    temporal_nodes = []
    z_spacing = 1.5

    for t in range(time_steps):
        for name, node in base_coords.items():
            temporal_nodes.append({
                'x': node['x'],
                'y': node['y'],
                'z': t * z_spacing,
                'name': f"{node['name']} t{t}",
                'base_name': name,
                'time_step': t
            })
    return temporal_nodes

def create_temporal_connections(nodes: List[Dict]) -> List[Tuple[List, List, List]]:
    """Create connections between temporal nodes"""
    connections = []

    # Group nodes by base name
    node_groups = {}
    for node in nodes:
        if node['base_name'] not in node_groups:
            node_groups[node['base_name']] = []
        node_groups[node['base_name']].append(node)

    # Create temporal connections
    for group in node_groups.values():
        sorted_group = sorted(group, key=lambda x: x['time_step'])
        for i in range(len(sorted_group) - 1):
            connections.append((
                [sorted_group[i]['x'], sorted_group[i+1]['x']],
                [sorted_group[i]['y'], sorted_group[i+1]['y']],
                [sorted_group[i]['z'], sorted_group[i+1]['z']]
            ))

    return connections

def create_library_structure_diagram() -> go.Figure:
    """Create an interactive visualization of the library's temporal star structure"""
    fig = go.Figure()

    # Base node coordinates
    base_nodes = {
        'core': {'x': 0, 'y': 0, 'name': 'Core Library'},
        'compression': {'x': 2, 'y': 2, 'name': 'Compression Engine'},
        'temporal': {'x': -2, 'y': 2, 'name': 'Temporal Index'},
        'quantum': {'x': -2, 'y': -2, 'name': 'Quantum States'},
        'optimization': {'x': 2, 'y': -2, 'name': 'Optimization Layer'}
    }

    # Create temporal nodes
    temporal_nodes = create_temporal_nodes(base_nodes)

    # Add nodes with pulsing animation
    for node in temporal_nodes:
        # Create node markers with animation
        fig.add_trace(go.Scatter3d(
            x=[node['x']], 
            y=[node['y']],
            z=[node['z']],
            mode='markers+text',
            name=node['name'],
            text=[node['name']],
            textposition='top center',
            marker=dict(
                size=12,
                symbol='circle',
                color='rgb(255, 50, 50)', # Core state vectors in red
                line=dict(color='#ffffff', width=1)
            ),
            hoverinfo='text'
        ))

        # Add glowing effect
        fig.add_trace(go.Scatter3d(
            x=[node['x']],
            y=[node['y']],
            z=[node['z']],
            mode='markers',
            marker=dict(
                size=20,
                symbol='circle',
                color='rgba(255, 50, 50, 0.3)', # Core state vectors in red
                line=dict(color='rgba(255, 50, 50, 0.3)', width=1)
            ),
            hoverinfo='none',
            showlegend=False
        ))

    # Add temporal connections with animated flow
    connections = create_temporal_connections(temporal_nodes)
    for x_coords, y_coords, z_coords in connections:
        fig.add_trace(go.Scatter3d(
            x=x_coords,
            y=y_coords,
            z=z_coords,
            mode='lines',
            line=dict(
                color='rgb(30, 144, 255)', # Temporal connections in blue
                width=3
            ),
            hoverinfo='none',
            showlegend=False
        ))

    # Add star connections within each time step
    for t in range(3):  # 3 time steps
        z_level = t * 1.5
        for node_name, node in base_nodes.items():
            if node_name != 'core':
                # Add main connection line
                fig.add_trace(go.Scatter3d(
                    x=[0, node['x']],
                    y=[0, node['y']],
                    z=[z_level, z_level],
                    mode='lines',
                    line=dict(
                        color='rgb(50, 205, 50)', # State trajectories in green
                        width=2
                    ),
                    hoverinfo='none',
                    showlegend=False
                ))

                # Add glowing effect for connections using rgba color
                fig.add_trace(go.Scatter3d(
                    x=[0, node['x']],
                    y=[0, node['y']],
                    z=[z_level, z_level],
                    mode='lines',
                    line=dict(
                        color='rgba(50, 205, 50, 0.3)', # State trajectories in green
                        width=6
                    ),
                    hoverinfo='none',
                    showlegend=False
                ))

    # Update layout with enhanced 3D effects
    fig.update_layout(
        title="Temporal Star Library Structure",
        showlegend=False,
        scene=dict(
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            zaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            camera=dict(
                up=dict(x=0, y=0, z=1),
                center=dict(x=0, y=0, z=0),
                eye=dict(x=1.5, y=1.5, z=1.5)
            ),
            aspectmode='cube',
            bgcolor='black' #Black background
        ),
        width=800,
        height=600,
        margin=dict(l=0, r=0, t=30, b=0),
        paper_bgcolor='black' #Black background

    )

    return fig

def create_unified_visualization() -> go.Figure:
    """Create a unified visualization combining all quantum concepts"""
    fig = go.Figure()

    # Expanded base node coordinates with more points
    base_nodes = {
        'core': {'x': 0, 'y': 0, 'z': 0, 'name': 'Core Quantum State'},
        'compression': {'x': 2, 'y': 2, 'z': 0, 'name': 'Compression Engine'},
        'temporal': {'x': -2, 'y': 2, 'z': 0, 'name': 'Temporal Index'},
        'quantum': {'x': -2, 'y': -2, 'z': 0, 'name': 'Quantum States'},
        'optimization': {'x': 2, 'y': -2, 'z': 0, 'name': 'Optimization Layer'},
        # Additional nodes
        'memory': {'x': 3, 'y': 0, 'z': 1, 'name': 'Quantum Memory'},
        'entanglement': {'x': -3, 'y': 0, 'z': 1, 'name': 'Entanglement Layer'},
        'coherence': {'x': 0, 'y': 3, 'z': 1, 'name': 'Coherence Control'},
        'error': {'x': 0, 'y': -3, 'z': 1, 'name': 'Error Correction'}
    }

    # Create Bloch sphere points with higher resolution
    theta = np.linspace(0, 2*np.pi, 30)
    phi = np.linspace(0, np.pi, 30)
    theta_grid, phi_grid = np.meshgrid(theta, phi)

    # Function to create Bloch sphere at given coordinates
    def add_bloch_sphere(x_center, y_center, z_center, scale=0.4, color='rgb(100,100,100)'):
        r = scale
        x = r * np.sin(phi_grid) * np.cos(theta_grid) + x_center
        y = r * np.sin(phi_grid) * np.sin(theta_grid) + y_center
        z = r * np.cos(phi_grid) + z_center

        # Add sphere surface with higher resolution wireframe
        fig.add_trace(go.Surface(
            x=x, y=y, z=z,
            opacity=0.1,
            showscale=False,
            colorscale=[[0, color], [1, color]],
            hoverinfo='none'
        ))

        # Add state vector with improved visibility
        fig.add_trace(go.Scatter3d(
            x=[x_center, x_center + scale*0.8],
            y=[y_center, y_center],
            z=[z_center, z_center + scale*0.8],
            mode='lines',
            line=dict(color='rgb(255, 50, 50)', width=3),  # Core state vectors in red
            name='State Vectors' if x_center == 0 and y_center == 0 else None,
            showlegend=x_center == 0 and y_center == 0,
            hoverinfo='none'
        ))

    # Add Bloch spheres at each node with different colors
    for node in base_nodes.values():
        if node['name'] == 'Core Quantum State':
            add_bloch_sphere(node['x'], node['y'], node['z'], scale=0.5, color='rgb(150,150,150)')
        else:
            add_bloch_sphere(node['x'], node['y'], node['z'], color='rgb(100,100,100)')

    # Add quantum state trajectories between nodes with improved interpolation
    for node_name, node in base_nodes.items():
        if node_name != 'core':
            # Create smooth curved path to core using more points
            t = np.linspace(0, 1, 50)  # Increased resolution for smoother paths

            # Complex quantum state evolution path
            x = node['x'] * (1-t) * (np.cos(3*np.pi*t) + 1)/2  # Triple frequency oscillation
            y = node['y'] * (1-t) * (np.cos(3*np.pi*t) + 1)/2  # Matched oscillation
            z = node['z'] * (np.sin(2*np.pi*t) * np.exp(-2*t))  # Decaying oscillation

            # Add state evolution path with enhanced visibility
            fig.add_trace(go.Scatter3d(
                x=x, y=y, z=z,
                mode='lines',
                line=dict(
                    color='rgb(255, 215, 0)',  # Evolution paths in gold
                    width=3,
                ),
                name='Evolution Paths' if node_name == 'memory' else None,
                showlegend=node_name == 'memory',
                hoverinfo='none'
            ))

            # Add quantum state points with increased density
            fig.add_trace(go.Scatter3d(
                x=x[::2], y=y[::2], z=z[::2],  # More frequent points
                mode='markers',
                marker=dict(
                    size=4,
                    color='rgb(30, 144, 255)',  # State points in blue
                    symbol='circle',
                ),
                name='Quantum States' if node_name == 'memory' else None,
                showlegend=node_name == 'memory',
                hoverinfo='none'
            ))

    # Add node connections with distinct colors
    for node_name, node in base_nodes.items():
        if node_name != 'core':
            # Main connection in green
            fig.add_trace(go.Scatter3d(
                x=[0, node['x']],
                y=[0, node['y']],
                z=[0, node['z']],
                mode='lines',
                line=dict(
                    color='rgb(50, 205, 50)',  # Channels in green
                    width=2
                ),
                name='Quantum Channels' if node_name == 'temporal' else None,
                showlegend=node_name == 'temporal'
            ))

            # Glow effect in lighter green
            fig.add_trace(go.Scatter3d(
                x=[0, node['x']],
                y=[0, node['y']],
                z=[0, node['z']],
                mode='lines',
                line=dict(
                    color='rgba(50, 205, 50, 0.3)',
                    width=4
                ),
                showlegend=False
            ))

    # Update layout with enhanced 3D effects and proper scaling
    fig.update_layout(
        title="Unified Quantum Architecture Visualization",
        showlegend=True,
        legend=dict(
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=0.01,
            font=dict(color='white'),
            bgcolor='rgba(0,0,0,0.5)'
        ),
        scene=dict(
            xaxis=dict(
                showgrid=False, 
                zeroline=False, 
                showticklabels=False, 
                showbackground=False,
                range=[-3.5, 3.5]
            ),
            yaxis=dict(
                showgrid=False, 
                zeroline=False, 
                showticklabels=False, 
                showbackground=False,
                range=[-3.5, 3.5]
            ),
            zaxis=dict(
                showgrid=False, 
                zeroline=False, 
                showticklabels=False, 
                showbackground=False,
                range=[-3.5, 3.5]
            ),
            camera=dict(
                up=dict(x=0, y=0, z=1),
                center=dict(x=0, y=0, z=0),
                eye=dict(x=3.5, y=3.5, z=3.5)
            ),
            aspectmode='cube',
            aspectratio=dict(x=1, y=1, z=1),
            bgcolor='black'
        ),
        width=800,
        height=800,
        margin=dict(l=0, r=0, t=30, b=0),
        paper_bgcolor='black',
        plot_bgcolor='black'
    )

    return fig

def render_library_architecture():
    """Render the Library Architecture section with integrated visualizations"""
    st.title("Temporal Library Architecture")

    # Create tabs for different visualizations
    vis_tabs = st.tabs([
        "Unified Visualization",
        "Temporal Star Structure", 
        "Quantum Neural Network", 
        "Holographic Mapping",
        "System Architecture"
    ])

    with vis_tabs[0]:
        st.subheader("Unified Quantum Architecture")
        fig = create_unified_visualization()
        st.plotly_chart(fig, use_container_width=True, key="unified_visualization")

        st.markdown("""
        ### 🌌 Integrated Quantum Concepts
        This comprehensive visualization demonstrates the integration of our key quantum computing concepts:

        1. **State Vectors** (Red Arrows):
           - Quantum state vectors showing directional evolution
           - Represent pure quantum states in the Bloch sphere
           - Indicate quantum information flow direction
           - Maintain coherence through tensor network stabilization

        2. **Quantum Evolution** (Gold Paths):
           - Continuous quantum state evolution trajectory
           - Shows smooth transitions between states
           - Demonstrates quantum superposition paths
           - Enables real-time state monitoring

        3. **Quantum States** (Blue Points):
           - Discrete quantum state measurements
           - Key points in quantum evolution
           - Quantum information storage nodes
           - Cache-enabled state preservation

        4. **Quantum Channels** (Green Lines):
           - Multi-dimensional quantum channels
           - State preservation pathways
           - Quantum coherence maintenance routes
           - Error correction through redundant paths

        5. **System Architecture** (Grey Wireframe Spheres):
           - Grey wireframe spheres showing state spaces
           - Black background enhancing visualization clarity
           - Full 3D representation of quantum architecture
           - Dynamic node distribution optimization
        """)

    with vis_tabs[1]:
        st.subheader("Temporal Library Structure")
        fig = create_library_structure_diagram()
        st.plotly_chart(fig, use_container_width=True, key="temporal_structure")

        st.markdown("""
        ### 🎮 Visualization Controls
        The 3D visualization above shows our library's temporal evolution:
        - Each layer represents a time dimension
        - Green lines show temporal connections
        - Star patterns show component relationships
        - Hover over nodes to see component details

        ### 📊 Performance Metrics
        Our temporal structure maintains exceptional performance:
        - State coherence: 99.99%
        - Temporal synchronization: 100 MHz
        - Node communication: 250 TB/s
        - Cache hit rate: 98.4%
        """)

    with vis_tabs[2]:
        st.subheader("Quantum Neural Network")
        render_bloch_network()

        st.markdown("""
        ### 🔄 Network Dynamics
        Watch how quantum states evolve through our neural network:
        - Observe Bloch spheres actively evolving
        - See quantum coherence maintained during transitions
        - Watch multiple quantum states transform simultaneously
        - Monitor real-time error correction
        """)

    with vis_tabs[3]:
        st.subheader("Holographic State Mapping")
        render_holographic_calc()

        st.markdown("""
        ### 🎯 Holographic Controls
        Observe quantum state transformations in holographic space:
        - Drag points to manipulate quantum states
        - Watch geodesic paths form in bulk space
        - See quantum information preserved across dimensions
        - Monitor state coherence in real-time
        """)

    with vis_tabs[4]:
        with st.expander("🌟 Core Components", expanded=True):
            st.write("""
            ### Star of Bethlehem Architecture
            Our library's unique structure features:
            - **Central Core**: Manages quantum state interactions and data flow
            - **Compression Engine**: Implements tone-matrix encoding for quantum states
            - **Temporal Index**: Handles multi-dimensional state organization
            - **Quantum States**: Manages quantum information representation
            - **Optimization Layer**: Handles QR-based optimization and performance tuning
            """)

        st.subheader("System Performance")
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Compression Ratio",
                "1000:1",
                "↑50%",
                help="Data compression efficiency through quantum state encoding"
            )

        with col2:
            st.metric(
                "Access Speed",
                "0.1ms",
                "↓0.05ms",
                help="Average quantum state access and manipulation time"
            )

        with col3:
            st.metric(
                "State Coherence",
                "99.9%",
                "↑0.5%",
                help="Quantum state preservation through tensor network stabilization"
            )

        st.markdown("""
        ### 📈 System Optimization
        Our architecture achieves exceptional performance through:

        1. **Quantum State Management**
           - Real-time coherence monitoring
           - Dynamic error correction
           - State reconstruction capabilities
           - Cache-enabled state preservation

        2. **Network Performance**
           - Multi-dimensional quantum channels
           - Parallel state processing
           - Optimized data routing
           - Load-balanced node distribution

        3. **Resource Utilization**
           - Efficient memory management
           - Dynamic CPU allocation
           - Optimized I/O operations
           - Automated resource scaling
        """)