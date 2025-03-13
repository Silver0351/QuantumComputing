import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def create_2d_tensor_matrix():
    """Create 2D tensor matrix visualization with branching pattern"""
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

def render_holographic_storage():
    """Render the Holographic Storage analysis page"""
    st.title("💎 Holographic Storage System")

    # Set page background to black
    st.markdown("""
    <style>
    .stApp {
        background-color: black;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

    # Create visualization
    tensor_viz = create_2d_tensor_matrix()
    if tensor_viz:
        st.plotly_chart(tensor_viz, use_container_width=True)

    # Add description
    st.markdown("""
    ### 4D Tensor Network Architecture

    The visualization shows the complex relationships between quantum states:

    - **Colored Sticks**: Represent tensor relationships and strength
    - **Grid Structure**: Shows possible state configurations
    - **Arrows**: Indicate state transitions and information flow
    - **Branch Pattern**: Demonstrates parallel state evolution paths
    """)

if __name__ == "__main__":
    render_holographic_storage()