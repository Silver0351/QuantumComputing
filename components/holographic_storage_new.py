import streamlit as st
import numpy as np
import plotly.graph_objects as go

def create_2d_tensor_matrix():
    """Create 2D tensor matrix visualization with enhanced stick notations"""
    try:
        fig = go.Figure()

        # Create top grid with enhanced visibility
        top_y = 6  # Increased spacing
        for i in range(4):
            for j in range(4):
                fig.add_shape(
                    type="rect",
                    x0=i, y0=j+top_y, 
                    x1=i+1, y1=j+1+top_y,
                    fillcolor='rgba(30,30,30,0.4)',
                    line=dict(color="white", width=1),
                )

        # Add state labels with enhanced visibility
        labels = {
            (0, top_y+3): "Ω₁",  # Origin state 1
            (0, top_y+2): "Ω₂",  # Origin state 2
            (2, top_y+3): "Δ₁",  # Destination state 1
            (3, top_y+3): "Δ₂",  # Destination state 2
            (3, top_y+2): "Δ₃"   # Destination state 3
        }

        for (x, y), label in labels.items():
            fig.add_annotation(
                x=x + 0.5,
                y=y + 0.5,
                text=label,
                showarrow=False,
                font=dict(size=16, color='white')
            )

        # Add colored stick notations with improved spacing
        stick_patterns = [
            {'x': 1, 'y': top_y+3, 'color': 'rgba(255,140,0,0.95)', 'angle': 45},
            {'x': 1, 'y': top_y+2, 'color': 'rgba(30,144,255,0.95)', 'angle': -45},
            {'x': 2, 'y': top_y+2, 'color': 'rgba(50,205,50,0.95)', 'angle': 45}
        ]

        for pattern in stick_patterns:
            x, y = pattern['x'], pattern['y']
            # Add gradient effect for smoother transitions
            points = np.linspace(0, 1, 100)
            if pattern['angle'] == 45:
                x_coords = np.interp(points, [0, 1], [x, x+1])
                y_coords = np.interp(points, [0, 1], [y, y+1])
            else:
                x_coords = np.interp(points, [0, 1], [x, x+1])
                y_coords = np.interp(points, [0, 1], [y+1, y])

            fig.add_trace(go.Scatter(
                x=x_coords,
                y=y_coords,
                mode='lines',
                line=dict(
                    color=pattern['color'],
                    width=4,
                ),
                showlegend=False
            ))

        # Add branching matrices with improved spacing
        branch_positions = [
            {'x': -8, 'y': 0, 'label': 'Storage Region A'},
            {'x': 0, 'y': -6, 'label': 'Processing Hub'},
            {'x': 8, 'y': 0, 'label': 'Storage Region B'},
            {'x': -4, 'y': -3, 'label': 'Transfer Node A'},
            {'x': 4, 'y': -3, 'label': 'Transfer Node B'}
        ]

        # Add parallel interpolated connections between all layers
        for i, pos1 in enumerate(branch_positions):
            for j, pos2 in enumerate(branch_positions[i+1:], i+1):
                # Create multiple parallel paths between nodes
                base_x1, base_y1 = pos1['x'] + 2, pos1['y'] + 2
                base_x2, base_y2 = pos2['x'] + 2, pos2['y'] + 2

                # Create 3 parallel paths with slight offsets
                offsets = [(-0.2, -0.2), (0, 0), (0.2, 0.2)]
                colors = ['rgba(255,140,0,0.6)', 'rgba(30,144,255,0.6)', 'rgba(50,205,50,0.6)']

                for offset, color in zip(offsets, colors):
                    x1 = base_x1 + offset[0]
                    y1 = base_y1 + offset[1]
                    x2 = base_x2 + offset[0]
                    y2 = base_y2 + offset[1]

                    # Create curved path
                    t = np.linspace(0, 1, 100)
                    x = x1 + (x2-x1)*t + 0.5*np.sin(np.pi*t)*(y2-y1)/3
                    y = y1 + (y2-y1)*t + 0.5*np.sin(np.pi*t)*(x2-x1)/3

                    fig.add_trace(go.Scatter(
                        x=x, y=y,
                        mode='lines',
                        line=dict(
                            color=color,
                            width=2,
                            dash='dot',
                        ),
                        showlegend=False
                    ))

        # Add multidimensional transition indicators
        for i, pos1 in enumerate(branch_positions[:-1]):
            pos2 = branch_positions[i+1]
            mid_x = (pos1['x'] + pos2['x']) / 2
            mid_y = (pos1['y'] + pos2['y']) / 2

            # Add transition markers
            fig.add_trace(go.Scatter(
                x=[mid_x],
                y=[mid_y],
                mode='markers',
                marker=dict(
                    symbol='diamond',
                    size=8,
                    color='rgba(255,255,255,0.8)',
                    line=dict(color='rgba(255,255,255,0.5)', width=1)
                ),
                showlegend=False
            ))

        # Update layout with enhanced visibility and space
        fig.update_layout(
            title=dict(
                text="4D Tensor State Network",
                font=dict(color='white', size=24)
            ),
            width=1000,
            height=800,
            showlegend=False,
            xaxis=dict(
                range=[-12, 12],
                showgrid=False,
                zeroline=False,
                showticklabels=False
            ),
            yaxis=dict(
                range=[-12, 20],
                showgrid=False,
                zeroline=False,
                showticklabels=False
            ),
            plot_bgcolor='black',
            paper_bgcolor='black',
            margin=dict(l=40, r=40, t=60, b=40)
        )

        return fig
    except Exception as e:
        st.error(f"Error in tensor visualization: {str(e)}")
        return None

def create_state_space_diagram():
    """Create state space diagram with enhanced Z4 representation"""
    try:
        fig = go.Figure()

        # Create 2x2 grid with quadrant labels and enhanced colors
        quadrants = {
            'αα': {'pos': (0.5, 0.5), 'color': 'rgba(255,255,180,0.3)', 'desc': 'Primary Storage | Maximum Stability'},
            'αβ': {'pos': (0.5, -0.5), 'color': 'rgba(180,255,180,0.3)', 'desc': 'Dynamic Operations | State Transitions'},
            'ββ': {'pos': (-0.5, -0.5), 'color': 'rgba(180,180,255,0.3)', 'desc': 'High Energy | Rapid Processing'},
            'βα': {'pos': (-0.5, 0.5), 'color': 'rgba(255,180,180,0.3)', 'desc': 'Redundant Storage | Error Protection'}
        }

        for label, data in quadrants.items():
            x, y = data['pos']
            fig.add_shape(
                type="rect",
                x0=x-0.5, y0=y-0.5,
                x1=x+0.5, y1=y+0.5,
                fillcolor=data['color'],
                line=dict(color='rgba(255,255,255,0.8)', width=2),
            )
            # Add state label
            fig.add_annotation(
                x=x, y=y+0.2,
                text=label,
                showarrow=False,
                font=dict(size=24, color='white', family='Arial')
            )
            # Add description
            fig.add_annotation(
                x=x, y=y-0.2,
                text=data['desc'],
                showarrow=False,
                font=dict(size=12, color='rgba(255,255,255,0.9)', family='Arial')
            )

        # Update layout with enhanced visibility
        fig.update_layout(
            title=dict(
                text='Z₄ State Space',
                font=dict(color='white', size=24)
            ),
            width=1000,
            height=800,
            showlegend=False,
            xaxis=dict(
                range=[-1.2, 1.2],
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                showline=False
            ),
            yaxis=dict(
                range=[-1.2, 1.2],
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                showline=False
            ),
            plot_bgcolor='black',
            paper_bgcolor='black',
            margin=dict(l=40, r=40, t=60, b=40)
        )

        return fig
    except Exception as e:
        st.error(f"Error in state space visualization: {str(e)}")
        return None

def create_3d_tensor_network():
    """Create enhanced 3D tensor network visualization with dense cube structure"""
    try:
        n = 20  # Increased density for smoother visualization
        x = np.linspace(-1, 1, n)
        y = np.linspace(-1, 1, n)
        z = np.linspace(-1, 1, n)
        points = []
        colors = []
        sizes = []

        # Create dense cube structure
        for i in x:
            for j in y:
                for k in z:
                    points.append([i, j, k])
                    phase = (np.sin(i*np.pi) + np.cos(j*np.pi) + np.sin(k*np.pi))/3
                    colors.append(phase)
                    size = 4 + 3 * np.abs(phase)
                    sizes.append(size)

        points = np.array(points)

        # Create figure
        fig = go.Figure()

        # Add points
        fig.add_trace(go.Scatter3d(
            x=points[:, 0],
            y=points[:, 1],
            z=points[:, 2],
            mode='markers',
            marker=dict(
                size=sizes,
                color=colors,
                colorscale='Viridis',
                opacity=0.8,
                line=dict(color='rgba(255,255,255,0.2)', width=0.5)
            ),
            name='Tensor Nodes'
        ))

        # Add axis labels
        axis_labels = dict(
            showbackground=True,
            backgroundcolor='rgb(10, 10, 10)',
            gridcolor='rgba(255, 255, 255, 0.3)',
            showgrid=True,
            zeroline=False,
            showticklabels=False,
            title=''
        )

        # Update layout
        fig.update_layout(
            title=dict(
                text='3D Tensor Network Structure',
                font=dict(color='white', size=24)
            ),
            width=1000,
            height=800,
            scene=dict(
                xaxis=axis_labels,
                yaxis=axis_labels,
                zaxis=axis_labels,
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                ),
                aspectratio=dict(x=1, y=1, z=1)
            ),
            showlegend=True,
            plot_bgcolor='black',
            paper_bgcolor='black'
        )

        return fig
    except Exception as e:
        st.error(f"Error in 3D visualization: {str(e)}")
        return None

def create_thin_film_visualization():
    """Create enhanced thin film interface visualization"""
    try:
        fig = go.Figure()

        # Create layered structure
        layers = ['Air Interface', 'Active Storage', 'Lower Interface']
        y_positions = [3, 2, 1]
        colors = ['rgba(255,255,255,0.2)', 'rgba(100,200,255,0.3)', 'rgba(50,150,255,0.2)']

        # Add layers
        for layer, y, color in zip(layers, y_positions, colors):
            fig.add_shape(
                type="rect",
                x0=0, y0=y-0.4,
                x1=10, y1=y+0.4,
                fillcolor=color,
                line=dict(color='rgba(255,255,255,0.8)', width=2),
            )
            fig.add_annotation(
                x=-0.5, y=y,
                text=layer,
                showarrow=False,
                font=dict(color='white', size=14)
            )

        # Add incoming light beams
        x_start = np.linspace(0, 9, 5)
        for i, x in enumerate(x_start):
            # Incoming beam
            fig.add_trace(go.Scatter(
                x=[x, x+0.5],
                y=[4, 3],
                mode='lines',
                line=dict(color='rgba(255,255,0,0.6)', width=2),
                name='Incoming Light',
                showlegend=(i == 0)
            ))

            # Reflected beam
            fig.add_trace(go.Scatter(
                x=[x+0.5, x+1],
                y=[3, 4],
                mode='lines',
                line=dict(color='rgba(255,140,0,0.6)', width=2, dash='dot'),
                name='Reflected',
                showlegend=(i == 0)
            ))

            # Refracted beam
            fig.add_trace(go.Scatter(
                x=[x+0.5, x+0.7],
                y=[3, 2],
                mode='lines',
                line=dict(color='rgba(0,255,255,0.6)', width=2),
                name='Refracted',
                showlegend=(i == 0)
            ))

        # Add quantum state indicators
        fig.add_trace(go.Scatter(
            x=[2.5, 5, 7.5],
            y=[2, 2, 2],
            mode='markers',
            marker=dict(
                size=12,
                color='rgba(255,255,255,0.8)',
                symbol='diamond',
                line=dict(color='rgba(255,255,255,0.5)', width=1)
            ),
            name='Quantum State Points'
        ))

        # Update layout
        fig.update_layout(
            title=dict(
                text="Quantum State Encoding Through Thin Film Interference",
                font=dict(color='white', size=24)
            ),
            width=1000,
            height=500,
            showlegend=True,
            legend=dict(
                x=1.02,
                y=0.98,
                xanchor='left',
                yanchor='top',
                bgcolor='rgba(0,0,0,0.5)',
                bordercolor='rgba(255,255,255,0.3)',
                borderwidth=1,
                font=dict(color='white')
            ),
            xaxis=dict(
                range=[-1, 11],
                showgrid=False,
                zeroline=False,
                showticklabels=False
            ),
            yaxis=dict(
                range=[0, 4.5],
                showgrid=False,
                zeroline=False,
                showticklabels=False
            ),
            plot_bgcolor='black',
            paper_bgcolor='black',
            margin=dict(l=100, r=150, t=60, b=40)
        )

        return fig
    except Exception as e:
        st.error(f"Error in thin film visualization: {str(e)}")
        return None

def create_babel_visualization():
    """Create enhanced 3D visualization for the Library of Babel quantum storage architecture"""
    try:
        # Generate base structure
        layers = 3
        rings = 3
        points = []
        colors = []
        sizes = []
        interpolation_points = []
        interpolation_colors = []
        hash_cache_points = []
        hash_cache_colors = []

        # Create hexagonal structure in 3D
        for layer in range(layers):
            z_pos = layer * 2 - 2
            for ring in range(rings):
                n_points = max(1, 6 * ring)
                radius = (ring + 1) * 2
                
                for point in range(n_points):
                    angle = 2 * np.pi * point / n_points
                    x_pos = radius * np.cos(angle)
                    y_pos = radius * np.sin(angle)
                    
                    points.append([x_pos, y_pos, z_pos])
                    
                    r = np.sqrt(x_pos**2 + y_pos**2 + z_pos**2)
                    phase = np.arctan2(y_pos, x_pos)
                    state_complexity = (np.sin(phase) + np.cos(r * np.pi))/2
                    colors.append(state_complexity)
                    
                    size = 15 - (ring * 2)
                    sizes.append(size)

                    # Generate hash cache points
                    if point % 2 == 0:
                        hash_x = x_pos * 0.8
                        hash_y = y_pos * 0.8
                        hash_z = z_pos + 0.5
                        hash_cache_points.append([hash_x, hash_y, hash_z])
                        hash_complexity = (np.cos(phase) + np.sin(r * np.pi))/2
                        hash_cache_colors.append(hash_complexity)

                    # Generate interpolation points
                    if layer < layers - 1:
                        n_interp = 5
                        for i in range(n_interp):
                            interp_z = z_pos + (2 * (i + 1) / (n_interp + 1))
                            interp_angle = angle + (i + 1) * np.pi / (n_interp + 1) / 3
                            interp_x = radius * np.cos(interp_angle) * (1 + i * 0.05)
                            interp_y = radius * np.sin(interp_angle) * (1 + i * 0.05)
                            
                            interpolation_points.append([interp_x, interp_y, interp_z])
                            interp_r = np.sqrt(interp_x**2 + interp_y**2 + interp_z**2)
                            interp_phase = np.arctan2(interp_y, interp_x)
                            interp_complexity = (np.sin(interp_phase) + np.cos(interp_r * np.pi))/2
                            interpolation_colors.append(interp_complexity)

        points = np.array(points)
        interpolation_points = np.array(interpolation_points)
        hash_cache_points = np.array(hash_cache_points)

        # Create figure
        fig = go.Figure()

        # Add main nodes
        fig.add_trace(go.Scatter3d(
            x=points[:, 0],
            y=points[:, 1],
            z=points[:, 2],
            mode='markers',
            marker=dict(
                size=sizes,
                color=colors,
                colorscale='Viridis',
                line=dict(color='rgb(255,255,255)', width=1)
            ),
            name='Quantum Storage Nodes'
        ))

        # Add hash cache points
        fig.add_trace(go.Scatter3d(
            x=hash_cache_points[:, 0],
            y=hash_cache_points[:, 1],
            z=hash_cache_points[:, 2],
            mode='markers',
            marker=dict(
                symbol='square',
                size=6,
                color=hash_cache_colors,
                colorscale='Plasma',
                line=dict(color='rgb(255,255,255)', width=0.5)
            ),
            name='Hash Cache Points'
        ))

        # Add interpolation points
        if len(interpolation_points) > 0:
            fig.add_trace(go.Scatter3d(
                x=interpolation_points[:, 0],
                y=interpolation_points[:, 1],
                z=interpolation_points[:, 2],
                mode='markers',
                marker=dict(
                    size=4,
                    color=interpolation_colors,
                    colorscale='Plasma',
                    line=dict(color='rgb(255,255,255)', width=0.5)
                ),
                name='State Interpolation'
            ))

        # Update layout
        fig.update_layout(
            title=dict(
                text="Quantum Library of Babel - 3D Architecture",
                font=dict(color='white', size=24)
            ),
            width=1000,
            height=800,
            scene=dict(
                xaxis=dict(
                    showbackground=True,
                    backgroundcolor='rgb(10, 10, 10)',
                    gridcolor='rgb(128,128,128)',
                    showgrid=True,
                    zeroline=False,
                    showticklabels=False,
                    range=[-8, 8]
                ),
                yaxis=dict(
                    showbackground=True,
                    backgroundcolor='rgb(10, 10, 10)',
                    gridcolor='rgb(128,128,128)',
                    showgrid=True,
                    zeroline=False,
                    showticklabels=False,
                    range=[-8, 8]
                ),
                zaxis=dict(
                    showbackground=True,
                    backgroundcolor='rgb(10, 10, 10)',
                    gridcolor='rgb(128,128,128)',
                    showgrid=True,
                    zeroline=False,
                    showticklabels=False,
                    range=[-8, 8]
                ),
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                ),
                aspectratio=dict(x=1, y=1, z=1)
            ),
            showlegend=True,
            legend=dict(
                x=1.02,
                y=0.98,
                xanchor='left',
                yanchor='top',
                bgcolor='rgb(0,0,0)',
                bordercolor='rgb(255,255,255)',
                borderwidth=1,
                font=dict(color='white', size=12)
            ),
            plot_bgcolor='black',
            paper_bgcolor='black'
        )

        return fig
    except Exception as e:
        st.error(f"Error in babel visualization: {str(e)}")
        return None

def render_holographic_storage():
    """Render the Holographic Storage analysis page"""
    try:
        # Set dark theme and visual overlay styles
        st.markdown("""
        <style>
        .stApp {
            background-color: black;
            color: white;
        }
        .visual-overlay {
            background-color: black;
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
            position: relative;
            z-index: 1;
        }
        .content-overlay {
            position: relative;
            z-index: 2;
            background-color: black;
        }
        </style>
        """, unsafe_allow_html=True)

        # Main title
        st.title("💎 Holographic Storage System")

        # Create tabs for different visualizations
        viz_tabs = st.tabs([
            "4D Tensor Network", 
            "Z₄ State Space", 
            "3D Network Structure",
            "Thin Film Interface",
            "Library of Babel"
        ])

        # Library of Babel Tab
        with viz_tabs[4]:
            st.markdown("## Quantum Library of Babel Architecture")
            st.markdown("""
            ### Hexagonal Hash Cache Structure
            
            The visualization demonstrates our quantum Library of Babel's unique hexagonal hash cache implementation:

            - **Main Storage Nodes** (Large Spheres): These represent the primary quantum storage points, 
              arranged in a hexagonal pattern for optimal spatial organization. The color gradient indicates 
              the quantum state complexity at each point.

            - **Hash Cache Points** (Square Markers): Located strategically near storage nodes, these points 
              form our distributed hash indexing system. Their placement at key intersections allows for:
              - Rapid state lookup and retrieval through quantum parallelism
              - Efficient routing of quantum information between storage nodes
              - Geometric error protection through symmetrical arrangement

            - **Quantum Channels** (Blue Lines): These connections between hash points represent:
              - Coherent pathways for quantum state transfer
              - Phase-locked information channels
              - Parallel access routes for simultaneous operations

            - **Interpolation Points** (Small Markers): These show the continuous nature of our quantum 
              state space, visualizing:
              - Smooth transitions between storage states
              - Intermediate quantum configurations
              - Dynamic state evolution paths
            """)

            # Display the visualization
            babel_viz = create_babel_visualization()
            if babel_viz:
                st.plotly_chart(babel_viz, use_container_width=True)

            # Add other visualizations
            if viz_tabs[0]:
                tensor_viz = create_2d_tensor_matrix()
                if tensor_viz:
                    st.plotly_chart(tensor_viz, use_container_width=True)

            if viz_tabs[1]:
                state_viz = create_state_space_diagram()
                if state_viz:
                    st.plotly_chart(state_viz, use_container_width=True)

            if viz_tabs[2]:
                network_viz = create_3d_tensor_network()
                if network_viz:
                    st.plotly_chart(network_viz, use_container_width=True)

            if viz_tabs[3]:
                thin_film_viz = create_thin_film_visualization()
                if thin_film_viz:
                    st.plotly_chart(thin_film_viz, use_container_width=True)

    except Exception as e:
        st.error(f"Error in holographic storage visualization: {str(e)}")
        return None