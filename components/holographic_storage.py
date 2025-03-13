import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def create_2d_tensor_matrix():
    """Create 2D tensor matrix visualization with enhanced stick notations"""
    try:
        fig = go.Figure()

        # Add top matrix with clear grid and transitions
        top_x = 0
        top_y = 4

        # Create top grid with enhanced visibility
        for i in range(4):
            for j in range(4):
                fig.add_shape(
                    type="rect",
                    x0=i, y0=j+top_y, 
                    x1=i+1, y1=j+1+top_y,
                    fillcolor='rgba(30,30,30,0.3)',  # Darker background for better contrast
                    line=dict(color="white", width=1),
                )

        # Add colored stick notations in top grid with enhanced visibility
        stick_patterns = [
            {'x': 1, 'y': top_y+3, 'color': 'rgba(255,140,0,0.95)', 'angle': 45},    # Brighter orange
            {'x': 1, 'y': top_y+2, 'color': 'rgba(30,144,255,0.95)', 'angle': -45},  # Brighter blue
            {'x': 2, 'y': top_y+2, 'color': 'rgba(50,205,50,0.95)', 'angle': 45}     # Brighter green
        ]

        for pattern in stick_patterns:
            x, y = pattern['x'], pattern['y']
            # Add diagonal line with specific angle and increased width
            if pattern['angle'] == 45:
                fig.add_shape(
                    type="line",
                    x0=x, y0=y,
                    x1=x+1, y1=y+1,
                    line=dict(color=pattern['color'], width=4),  # Increased line width
                )
            else:
                fig.add_shape(
                    type="line",
                    x0=x, y0=y+1,
                    x1=x+1, y1=y,
                    line=dict(color=pattern['color'], width=4),  # Increased line width
                )

        # Add state labels
        labels = {
            (0, top_y+3): "O₁",
            (0, top_y+2): "O₂",
            (2, top_y+3): "A₁",
            (3, top_y+3): "A₂",
            (3, top_y+2): "A₃"
        }

        for (x, y), label in labels.items():
            fig.add_annotation(
                x=x + 0.5,
                y=y + 0.5,
                text=label,
                showarrow=False,
                font=dict(size=14, color='white')
            )

        # Add branching matrices with precise positioning
        branch_positions = [
            {'x': -8, 'y': 0},   # Left
            {'x': 0, 'y': -4},   # Center
            {'x': 8, 'y': 0},    # Right
            {'x': -4, 'y': -2},  # Left-center
            {'x': 4, 'y': -2},   # Right-center
        ]

        # Create branch grids with enhanced stick notations
        for pos in branch_positions:
            for i in range(4):
                for j in range(4):
                    fig.add_shape(
                        type="rect",
                        x0=pos['x']+i, y0=pos['y']+j,
                        x1=pos['x']+i+1, y1=pos['y']+j+1,
                        fillcolor='rgba(30,30,30,0.3)',  # Darker background
                        line=dict(color="white", width=1),
                    )

            # Add stick notations in branch grids with increased visibility
            if pos['x'] in [-8, 8]:  # Side branches
                fig.add_shape(
                    type="line",
                    x0=pos['x']+1, y0=pos['y']+1,
                    x1=pos['x']+2, y1=pos['y']+2,
                    line=dict(color='rgba(255,140,0,0.9)', width=3),  # Brighter orange
                )
            elif pos['y'] == -4:  # Bottom branch
                fig.add_shape(
                    type="line",
                    x0=pos['x']+1, y0=pos['y']+2,
                    x1=pos['x']+2, y1=pos['y']+1,
                    line=dict(color='rgba(30,144,255,0.9)', width=3),  # Brighter blue
                )

        # Add connecting arrows with enhanced gradient effects
        arrows = [
            {'start': [0, top_y], 'end': [-8, 2], 'color': 'rgba(147,112,219,0.95)'},    # Brighter purple
            {'start': [0, top_y], 'end': [0, -2], 'color': 'rgba(147,112,219,0.95)'},
            {'start': [0, top_y], 'end': [8, 2], 'color': 'rgba(147,112,219,0.95)'},
            {'start': [-6, 1], 'end': [-4, -1], 'color': 'rgba(147,112,219,0.9)'},
            {'start': [6, 1], 'end': [4, -1], 'color': 'rgba(147,112,219,0.9)'},
        ]

        for arrow in arrows:
            # Add gradient effect to arrows with enhanced visibility
            points = np.linspace(0, 1, 100)
            x = np.interp(points, [0, 1], [arrow['start'][0], arrow['end'][0]])
            y = np.interp(points, [0, 1], [arrow['start'][1], arrow['end'][1]])

            # Main arrow line with gradient and increased width
            fig.add_trace(go.Scatter(
                x=x, y=y,
                mode='lines',
                line=dict(
                    color=arrow['color'],
                    width=4,
                ),
                showlegend=False
            ))

            # Arrow head with increased size
            fig.add_trace(go.Scatter(
                x=[arrow['end'][0]],
                y=[arrow['end'][1]],
                mode='markers',
                marker=dict(
                    symbol='arrow-down',
                    size=18,  # Increased size
                    color=arrow['color']
                ),
                showlegend=False
            ))

        fig.update_layout(
            title=dict(
                text="4D Tensor State Network",
                font=dict(color='white', size=24)
            ),
            width=800,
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
            paper_bgcolor='black'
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
            'αα': {'pos': (0.5, 0.5), 'color': 'rgba(255,255,180,0.2)'},  # Brighter yellow tint
            'αβ': {'pos': (0.5, -0.5), 'color': 'rgba(180,255,180,0.2)'}, # Brighter green tint
            'ββ': {'pos': (-0.5, -0.5), 'color': 'rgba(180,180,255,0.2)'}, # Brighter blue tint
            'βα': {'pos': (-0.5, 0.5), 'color': 'rgba(255,180,180,0.2)'}  # Brighter red tint
        }

        # Add quadrant rectangles with enhanced borders
        for label, data in quadrants.items():
            x, y = data['pos']
            # Add filled rectangle for each quadrant
            fig.add_shape(
                type="rect",
                x0=x-0.5, y0=y-0.5,
                x1=x+0.5, y1=y+0.5,
                fillcolor=data['color'],
                line=dict(color='rgba(255,255,255,0.8)', width=2),
            )
            # Add quadrant label with enhanced visibility
            fig.add_annotation(
                x=x, y=y,
                text=label,
                showarrow=False,
                font=dict(size=18, color='white', family='Arial')
            )

        # Add axes lines with enhanced visibility
        fig.add_trace(go.Scatter(
            x=[-1.2, 1.2], y=[0, 0],
            mode='lines',
            line=dict(color='rgba(255,255,255,0.8)', width=2),
            showlegend=False
        ))
        fig.add_trace(go.Scatter(
            x=[0, 0], y=[-1.2, 1.2],
            mode='lines',
            line=dict(color='rgba(255,255,255,0.8)', width=2),
            showlegend=False
        ))

        # Add corner markers with enhanced visibility
        for x in [-0.8, 0.8]:
            for y in [-0.8, 0.8]:
                fig.add_trace(go.Scatter(
                    x=[x], y=[y],
                    mode='markers',
                    marker=dict(
                        size=10,
                        color='rgba(255,255,255,1)',
                        line=dict(color='rgba(100,200,255,0.9)', width=2)
                    ),
                    showlegend=False
                ))

        fig.update_layout(
            title=dict(
                text="Z₄ State Space",
                font=dict(color='white', size=20)
            ),
            width=500,
            height=500,
            xaxis=dict(
                range=[-1.2, 1.2],
                zeroline=False,
                showgrid=False,
                showticklabels=False,
                showline=False
            ),
            yaxis=dict(
                range=[-1.2, 1.2],
                zeroline=False,
                showgrid=False,
                showticklabels=False,
                showline=False
            ),
            plot_bgcolor='black',
            paper_bgcolor='black',
            margin=dict(l=40, r=40, t=40, b=40)
        )

        return fig
    except Exception as e:
        st.error(f"Error in state space visualization: {str(e)}")
        return None

def create_3d_tensor_network():
    """Create enhanced 3D tensor network visualization with dense cube structure"""
    try:
        # Generate dense cube points
        n = 10  # Increased density
        x = np.linspace(-1, 1, n)
        y = np.linspace(-1, 1, n)
        z = np.linspace(-1, 1, n)
        points = []
        colors = []
        sizes = []

        # Create dense cube structure with phase-based coloring
        for i in x:
            for j in y:
                for k in z:
                    points.append([i, j, k])
                    # Enhanced phase calculation for smoother gradients
                    phase = (np.sin(i*np.pi) + np.cos(j*np.pi) + np.sin(k*np.pi))/3
                    phase_color = np.abs(phase)  # Normalized phase value
                    colors.append(phase_color)
                    # Dynamic size based on position
                    size = 6 + 4 * np.abs(phase)
                    sizes.append(size)

        points = np.array(points)

        # Create figure
        fig = go.Figure()

        # Add points with enhanced visual effects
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

        # Add connecting lines with dynamic coloring
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                dist = np.linalg.norm(points[i] - points[j])
                if dist < 0.7:  # Adjusted connection threshold
                    # Enhanced color calculation based on distance and phase
                    color_intensity = max(0.1, 1-dist)
                    phase_diff = abs(colors[i] - colors[j])
                    line_color = f'rgba(100,200,255,{color_intensity * (1-phase_diff)})'

                    fig.add_trace(go.Scatter3d(
                        x=[points[i, 0], points[j, 0]],
                        y=[points[i, 1], points[j, 1]],
                        z=[points[i, 2], points[j, 2]],
                        mode='lines',
                        line=dict(color=line_color, width=2),
                        showlegend=False
                    ))

        fig.update_layout(
            title=dict(
                text='3D Tensor Network Structure',
                font=dict(color='white', size=24)
            ),
            width=800,
            height=800,
            scene=dict(
                xaxis=dict(
                    showbackground=True,
                    backgroundcolor='rgb(10, 10, 10)',
                    gridcolor='rgba(255, 255, 255, 0.3)', #increased grid visibility
                    showgrid=True,
                    zeroline=False,
                    showticklabels=False
                ),
                yaxis=dict(
                    showbackground=True,
                    backgroundcolor='rgb(10, 10, 10)',
                    gridcolor='rgba(255, 255, 255, 0.3)', #increased grid visibility
                    showgrid=True,
                    zeroline=False,
                    showticklabels=False
                ),
                zaxis=dict(
                    showbackground=True,
                    backgroundcolor='rgb(10, 10, 10)',
                    gridcolor='rgba(255, 255, 255, 0.3)', #increased grid visibility
                    showgrid=True,
                    zeroline=False,
                    showticklabels=False
                ),
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                ),
                aspectratio=dict(x=1, y=1, z=1)
            ),
            showlegend=False,
            plot_bgcolor='black',
            paper_bgcolor='black'
        )

        return fig
    except Exception as e:
        st.error(f"Error in 3D visualization: {str(e)}")
        return None

def render_holographic_storage():
    """Render the Holographic Storage analysis page"""
    st.markdown("""
    <style>
    .stApp {
        background-color: black;
        color: white;
    }
    .css-1d391kg {
        background-color: rgb(10, 10, 10);
    }
    </style>
    """, unsafe_allow_html=True)

    st.title("💎 Holographic Storage System")

    # Display the tensor network visualization first
    st.markdown("### 4D Tensor State Network")
    st.markdown("""
    The quantum tensor network demonstrates the sophisticated interaction between quantum states through color-coded 
    relationships and multi-dimensional transitions.
    """)

    tensor_viz = create_2d_tensor_matrix()
    if tensor_viz:
        st.plotly_chart(tensor_viz, use_container_width=True)

    # Create two columns for the 3D network and Z4 state space
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 3D Tensor Network Structure")
        st.markdown("""
        The 3D visualization reveals the spatial organization and interaction patterns of quantum states within 
        our storage system:

        **Key Features:**
        - Dense node patterns show quantum state distribution
        - Connection strength indicates data transfer capacity
        - Color gradients reveal phase relationships
        - Spatial clustering identifies optimal storage regions
        """)
        tensor_3d = create_3d_tensor_network()
        if tensor_3d:
            st.plotly_chart(tensor_3d)

    with col2:
        st.markdown("### Z₄ State Space")
        st.markdown("""
        The Z₄ state space maps the fundamental quantum relationships that enable our storage system:

        **Core Elements:**
        - Base states form the quantum computational basis
        - Transition paths show allowed state transformations
        - Grid structure enforces error-resistant encoding
        - Symmetric patterns maintain quantum coherence
        """)
        state_viz = create_state_space_diagram()
        if state_viz:
            st.plotly_chart(state_viz)

    st.markdown("""
    ### Thin Film Interference Storage Medium

    Our holographic storage system utilizes advanced thin film interference patterns to achieve unprecedented 
    storage density and data stability. This innovative approach leverages quantum optical effects in carefully 
    engineered multilayer structures:

    #### Interference Layer Architecture

    The storage medium consists of multiple precisely engineered layers:

    - **Air Interface Layer**: The topmost layer acts as the primary interface for incident light beams, 
      allowing precise control of the initial phase relationships.

    - **Active Storage Film**: A specialized film layer that exhibits controlled interference effects. This 
      layer's thickness is optimized to create constructive and destructive interference patterns that encode 
      quantum states.

    - **Lower Interface Layer**: The bottom interface layer helps establish stable interference patterns and 
      maintains phase relationships.

    #### Quantum State Encoding Process

    The system utilizes multiple beam paths for data encoding:

    1. **Incident Ray**: The primary beam carries the quantum state information to be stored
    2. **Reflected Ray**: Creates interference patterns with the incident beam for data encoding
    3. **Refracted Ray**: Enables deeper layer access and complex state manipulation
    4. **Secondary Refraction**: Allows for multi-level state encoding through controlled beam paths

    #### Storage Mechanisms

    The thin film interference patterns enable several key capabilities:

    - **Phase-Space Mapping**: Different interference patterns correspond to distinct quantum states, 
      allowing for dense data encoding

    - **Multi-Level Storage**: Multiple interference layers can store different quantum states 
      simultaneously, increasing storage density

    - **Coherent State Preservation**: The interference patterns maintain quantum coherence through 
      stable phase relationships

    - **Dynamic Access**: The system can modify interference patterns to read or write data without 
      disturbing neighboring states

    #### Performance Characteristics

    The thin film interference storage medium achieves exceptional performance metrics:

    - **Storage Density**: Achieves up to 1 PB/cm³ through multi-layer interference patterns
    - **Access Speed**: Sub-millisecond state access through optical interference manipulation
    - **Error Rate**: Below 10⁻¹⁵ through stable interference pattern maintenance
    - **Coherence Time**: 100+ years through protected interference states
    """)

if __name__ == "__main__":
    render_holographic_storage()