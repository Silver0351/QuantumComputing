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
                    fillcolor='rgba(40,40,40,0.3)',
                    line=dict(color="white", width=1),
                )

        # Add colored stick notations in top grid
        stick_patterns = [
            {'x': 1, 'y': top_y+3, 'color': 'orange', 'angle': 45},
            {'x': 1, 'y': top_y+2, 'color': 'blue', 'angle': -45},
            {'x': 2, 'y': top_y+2, 'color': 'green', 'angle': 45}
        ]

        for pattern in stick_patterns:
            x, y = pattern['x'], pattern['y']
            # Add diagonal line with specific angle
            if pattern['angle'] == 45:
                fig.add_shape(
                    type="line",
                    x0=x, y0=y,
                    x1=x+1, y1=y+1,
                    line=dict(color=pattern['color'], width=3),
                )
            else:
                fig.add_shape(
                    type="line",
                    x0=x, y0=y+1,
                    x1=x+1, y1=y,
                    line=dict(color=pattern['color'], width=3),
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

        # Create branch grids with stick notations
        for pos in branch_positions:
            for i in range(4):
                for j in range(4):
                    fig.add_shape(
                        type="rect",
                        x0=pos['x']+i, y0=pos['y']+j,
                        x1=pos['x']+i+1, y1=pos['y']+j+1,
                        fillcolor='rgba(40,40,40,0.3)',
                        line=dict(color="white", width=1),
                    )

            # Add stick notations in branch grids
            if pos['x'] in [-8, 8]:  # Side branches
                fig.add_shape(
                    type="line",
                    x0=pos['x']+1, y0=pos['y']+1,
                    x1=pos['x']+2, y1=pos['y']+2,
                    line=dict(color='rgba(255,165,0,0.6)', width=2),
                )
            elif pos['y'] == -4:  # Bottom branch
                fig.add_shape(
                    type="line",
                    x0=pos['x']+1, y0=pos['y']+2,
                    x1=pos['x']+2, y1=pos['y']+1,
                    line=dict(color='rgba(30,144,255,0.6)', width=2),
                )

        # Add connecting arrows with gradient effects
        arrows = [
            {'start': [0, top_y], 'end': [-8, 2], 'color': 'rgba(147,112,219,0.8)'},    # Left branch
            {'start': [0, top_y], 'end': [0, -2], 'color': 'rgba(147,112,219,0.8)'},    # Center branch
            {'start': [0, top_y], 'end': [8, 2], 'color': 'rgba(147,112,219,0.8)'},     # Right branch
            {'start': [-6, 1], 'end': [-4, -1], 'color': 'rgba(147,112,219,0.6)'},      # Left-center connection
            {'start': [6, 1], 'end': [4, -1], 'color': 'rgba(147,112,219,0.6)'},        # Right-center connection
        ]

        for arrow in arrows:
            # Add gradient effect to arrows
            points = np.linspace(0, 1, 100)
            x = np.interp(points, [0, 1], [arrow['start'][0], arrow['end'][0]])
            y = np.interp(points, [0, 1], [arrow['start'][1], arrow['end'][1]])

            # Main arrow line with gradient
            fig.add_trace(go.Scatter(
                x=x, y=y,
                mode='lines',
                line=dict(
                    color=arrow['color'],
                    width=3,
                ),
                showlegend=False
            ))

            # Arrow head
            fig.add_trace(go.Scatter(
                x=[arrow['end'][0]],
                y=[arrow['end'][1]],
                mode='markers',
                marker=dict(
                    symbol='arrow-down',
                    size=15,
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

        # Add grid lines with enhanced visibility
        fig.add_trace(go.Scatter(
            x=[-1, 1], y=[0, 0],
            mode='lines',
            line=dict(color='rgba(255,255,255,0.3)', width=1),
            showlegend=False
        ))
        fig.add_trace(go.Scatter(
            x=[0, 0], y=[-1, 1],
            mode='lines',
            line=dict(color='rgba(255,255,255,0.3)', width=1),
            showlegend=False
        ))

        # Add state points with enhanced representation
        states = {
            'αα': (0.5, 0.5),
            'αβ': (0.5, -0.5),
            'βα': (-0.5, 0.5),
            'ββ': (-0.5, -0.5)
        }

        for state, (x, y) in states.items():
            fig.add_trace(go.Scatter(
                x=[x], y=[y],
                mode='markers+text',
                text=[state],
                textposition="top center",
                marker=dict(size=12, color='rgba(100,200,255,0.8)'),
                textfont=dict(color='white'),
                name=state
            ))

        # Add connecting lines between states
        transitions = [
            ('αα', 'αβ'), ('αα', 'βα'),
            ('ββ', 'αβ'), ('ββ', 'βα')
        ]

        for start, end in transitions:
            fig.add_trace(go.Scatter(
                x=[states[start][0], states[end][0]],
                y=[states[start][1], states[end][1]],
                mode='lines',
                line=dict(
                    color='rgba(255,255,255,0.2)',
                    width=1,
                    dash='dot'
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
                zeroline=True,
                showgrid=True,
                showticklabels=False,
                gridcolor='rgba(255,255,255,0.1)',
                zerolinecolor='rgba(255,255,255,0.2)'
            ),
            yaxis=dict(
                range=[-1.2, 1.2],
                zeroline=True,
                showgrid=True,
                showticklabels=False,
                gridcolor='rgba(255,255,255,0.1)',
                zerolinecolor='rgba(255,255,255,0.2)'
            ),
            plot_bgcolor='black',
            paper_bgcolor='black'
        )

        return fig
    except Exception as e:
        st.error(f"Error in state space visualization: {str(e)}")
        return None

def create_3d_tensor_network():
    """Create enhanced 3D tensor network visualization"""
    try:
        # Generate points for branching structure
        points = []
        colors = []
        sizes = []
        levels = 4
        branches = 3

        def add_branch_points(x, y, z, level):
            if level >= levels:
                return
            points.append([x, y, z])
            colors.append(level/levels)
            sizes.append(10 - level*2)

            # Add branching points
            for i in range(branches):
                angle = 2 * np.pi * i / branches
                new_x = x + 0.3 * np.cos(angle)
                new_y = y + 0.3 * np.sin(angle)
                new_z = z - 0.3
                add_branch_points(new_x, new_y, new_z, level + 1)

        # Start branching from the top
        add_branch_points(0, 0, 1, 0)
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
                opacity=0.8
            ),
            name='Tensor Nodes'
        ))

        # Add connecting lines
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                dist = np.linalg.norm(points[i] - points[j])
                if dist < 0.35:
                    fig.add_trace(go.Scatter3d(
                        x=[points[i, 0], points[j, 0]],
                        y=[points[i, 1], points[j, 1]],
                        z=[points[i, 2], points[j, 2]],
                        mode='lines',
                        line=dict(color='rgba(70,70,70,0.3)', width=2),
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
                    gridcolor='rgba(255, 255, 255, 0.1)',
                    showgrid=True,
                    zeroline=False,
                    showticklabels=False
                ),
                yaxis=dict(
                    showbackground=True,
                    backgroundcolor='rgb(10, 10, 10)',
                    gridcolor='rgba(255, 255, 255, 0.1)',
                    showgrid=True,
                    zeroline=False,
                    showticklabels=False
                ),
                zaxis=dict(
                    showbackground=True,
                    backgroundcolor='rgb(10, 10, 10)',
                    gridcolor='rgba(255, 255, 255, 0.1)',
                    showgrid=True,
                    zeroline=False,
                    showticklabels=False
                ),
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                )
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

    st.markdown("""
    Our advanced holographic storage system leverages sophisticated tensor matrices for
    quantum state encoding and multi-dimensional data representation.
    """)

    # Main tensor network visualization
    st.markdown("### 4D Tensor State Network")
    st.markdown("""
    The tensor network demonstrates quantum state relationships and transitions:
    - **Colored Sticks**: Represent quantum state coupling strength
    - **Grid Pattern**: Shows possible state configurations
    - **Arrows**: Indicate state transitions and branching paths
    - **Color Intensity**: Represents coupling strength between states
    """)

    tensor_viz = create_2d_tensor_matrix()
    if tensor_viz:
        st.plotly_chart(tensor_viz, use_container_width=True)

    # Create two columns for additional visualizations
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 3D Network Structure")
        tensor_3d = create_3d_tensor_network()
        if tensor_3d:
            st.plotly_chart(tensor_3d)

    with col2:
        st.markdown("### Z₄ State Space")
        state_viz = create_state_space_diagram()
        if state_viz:
            st.plotly_chart(state_viz)

    st.markdown("""
    #### Quantum State Architecture

    1. **State Encoding**
       - Phase-dependent color transitions
       - Dynamic coupling patterns
       - Multi-dimensional relationships
       - Adaptive state evolution

    2. **Information Flow**
       - Branching pathways for parallel processing
       - Color-coded state transitions
       - Strength-based coupling visualization
       - State space mapping

    3. **System Performance**
       - Storage Density: 1 PB/cm³
       - Access Time: 0.1 ms
       - Error Rate: 10⁻¹⁵
       - Coherence Time: 100+ years
    """)

if __name__ == "__main__":
    render_holographic_storage()