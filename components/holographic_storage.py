import streamlit as st
import numpy as np
import plotly.graph_objects as go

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
                    fillcolor='rgba(30,30,30,0.3)',
                    line=dict(color="white", width=1),
                )

        # Add colored stick notations with enhanced visibility
        stick_patterns = [
            {'x': 1, 'y': top_y+3, 'color': 'rgba(255,140,0,0.95)', 'angle': 45},    # Brighter orange
            {'x': 1, 'y': top_y+2, 'color': 'rgba(30,144,255,0.95)', 'angle': -45},  # Brighter blue
            {'x': 2, 'y': top_y+2, 'color': 'rgba(50,205,50,0.95)', 'angle': 45}     # Brighter green
        ]

        for pattern in stick_patterns:
            x, y = pattern['x'], pattern['y']
            if pattern['angle'] == 45:
                fig.add_shape(
                    type="line",
                    x0=x, y0=y,
                    x1=x+1, y1=y+1,
                    line=dict(color=pattern['color'], width=4),
                )
            else:
                fig.add_shape(
                    type="line",
                    x0=x, y0=y+1,
                    x1=x+1, y1=y,
                    line=dict(color=pattern['color'], width=4),
                )

        # Update layout with better visibility
        fig.update_layout(
            title=dict(
                text="4D Tensor State Network",
                font=dict(color='white', size=24)
            ),
            width=800,
            height=600,
            showlegend=False,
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
            'αα': {'pos': (0.5, 0.5), 'color': 'rgba(255,255,180,0.2)'},
            'αβ': {'pos': (0.5, -0.5), 'color': 'rgba(180,255,180,0.2)'},
            'ββ': {'pos': (-0.5, -0.5), 'color': 'rgba(180,180,255,0.2)'},
            'βα': {'pos': (-0.5, 0.5), 'color': 'rgba(255,180,180,0.2)'}
        }

        # Add quadrant rectangles with enhanced borders
        for label, data in quadrants.items():
            x, y = data['pos']
            fig.add_shape(
                type="rect",
                x0=x-0.5, y0=y-0.5,
                x1=x+0.5, y1=y+0.5,
                fillcolor=data['color'],
                line=dict(color='rgba(255,255,255,0.8)', width=2),
            )
            fig.add_annotation(
                x=x, y=y,
                text=label,
                showarrow=False,
                font=dict(size=18, color='white', family='Arial')
            )

        # Update layout
        fig.update_layout(
            title=dict(
                text="Z₄ State Space",
                font=dict(color='white', size=24)
            ),
            width=800,
            height=600,
            showlegend=False,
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
    try:
        st.set_page_config(layout="wide")

        # Set dark theme
        st.markdown("""
        <style>
        .stApp {
            background-color: black;
            color: white;
        }
        </style>
        """, unsafe_allow_html=True)

        st.title("💎 Holographic Storage System")

        # Create tensor visualization
        st.subheader("4D Tensor State Network")
        tensor_viz = create_2d_tensor_matrix()
        if tensor_viz:
            st.plotly_chart(tensor_viz, use_container_width=True)

        # Create state space visualization
        st.subheader("Z₄ State Space")
        state_viz = create_state_space_diagram()
        if state_viz:
            st.plotly_chart(state_viz, use_container_width=True)

        # Add thin film interference explanation
        st.subheader("Thin Film Interference Storage Medium")
        st.image("attached_assets/image_1741887262768.png", caption="Thin Film Interference Pattern", use_column_width=True)

        st.markdown("""
        Our holographic storage system utilizes advanced thin film interference patterns to achieve unprecedented 
        storage density and data stability. The system leverages quantum optical effects in carefully engineered 
        multilayer structures.

        #### Key Components:

        1. **Air Interface Layer**
        - Primary interface for incident light beams
        - Controls initial phase relationships
        - Enables precise beam manipulation

        2. **Active Storage Film**
        - Specialized medium for quantum state encoding
        - Optimized thickness for interference patterns
        - Maintains quantum coherence

        3. **Lower Interface Layer**
        - Stabilizes interference patterns
        - Maintains phase relationships
        - Enables complex state manipulation
        """)

    except Exception as e:
        st.error(f"Error rendering page: {str(e)}")

if __name__ == "__main__":
    render_holographic_storage()