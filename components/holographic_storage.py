import streamlit as st
import numpy as np
import plotly.graph_objects as go
from utils import system_monitor
from components.system_monitor_window import render_system_monitor
from components.algorithmic_hologram_design import render_algorithmic_hologram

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

        # Update layout with enhanced visibility and space
        fig.update_layout(
            title=dict(
                text="4D Tensor State Network",
                font=dict(color='white', size=24)
            ),
            width=1000,
            height=800,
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
    """Create enhanced Z4 state space diagram"""
    try:
        fig = go.Figure()

        # Create grid with enhanced colors
        quadrants = {
            'αα': {'pos': (0.5, 0.5), 'color': 'rgba(255,255,180,0.3)', 'desc': 'Primary Storage'},
            'αβ': {'pos': (0.5, -0.5), 'color': 'rgba(180,255,180,0.3)', 'desc': 'Operations'},
            'ββ': {'pos': (-0.5, -0.5), 'color': 'rgba(180,180,255,0.3)', 'desc': 'Processing'},
            'βα': {'pos': (-0.5, 0.5), 'color': 'rgba(255,180,180,0.3)', 'desc': 'Error Protection'}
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
            fig.add_annotation(
                x=x, y=y+0.2,
                text=label,
                showarrow=False,
                font=dict(size=24, color='white')
            )
            fig.add_annotation(
                x=x, y=y-0.2,
                text=data['desc'],
                showarrow=False,
                font=dict(size=12, color='white')
            )

        # Update layout
        fig.update_layout(
            title=dict(
                text="Z₄ State Space",
                font=dict(color='white', size=24)
            ),
            width=800,
            height=800,
            showlegend=False,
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
        fig = go.Figure()

        # Create 3D grid points
        x = np.linspace(-1, 1, 10)
        y = np.linspace(-1, 1, 10)
        z = np.linspace(-1, 1, 10)
        points = []
        colors = []

        for i in x:
            for j in y:
                for k in z:
                    points.append([i, j, k])
                    phase = (np.sin(i*np.pi) + np.cos(j*np.pi) + np.sin(k*np.pi))/3
                    colors.append(phase)

        points = np.array(points)

        # Add points
        fig.add_trace(go.Scatter3d(
            x=points[:, 0],
            y=points[:, 1],
            z=points[:, 2],
            mode='markers',
            marker=dict(
                size=5,
                color=colors,
                colorscale='Viridis',
                opacity=0.8
            )
        ))

        # Update layout
        fig.update_layout(
            title=dict(
                text='3D Tensor Network',
                font=dict(color='white', size=24)
            ),
            width=800,
            height=800,
            scene=dict(
                xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                zaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            ),
            showlegend=False,
            plot_bgcolor='black',
            paper_bgcolor='black'
        )

        return fig
    except Exception as e:
        st.error(f"Error in 3D visualization: {str(e)}")
        return None

def create_thin_film_visualization():
    """Create visualization for thin film interference"""
    try:
        fig = go.Figure()

        # Create layers
        layers = ['Interface', 'Storage', 'Substrate']
        y_positions = [3, 2, 1]
        colors = ['rgba(255,255,255,0.2)', 'rgba(100,200,255,0.3)', 'rgba(50,150,255,0.2)']

        for layer, y, color in zip(layers, y_positions, colors):
            fig.add_shape(
                type="rect",
                x0=0, y0=y-0.4,
                x1=10, y1=y+0.4,
                fillcolor=color,
                line=dict(color='white', width=2),
            )
            fig.add_annotation(
                x=-0.5, y=y,
                text=layer,
                showarrow=False,
                font=dict(color='white', size=14)
            )

        # Update layout
        fig.update_layout(
            title=dict(
                text="Quantum State Encoding",
                font=dict(color='white', size=24)
            ),
            width=800,
            height=400,
            showlegend=False,
            plot_bgcolor='black',
            paper_bgcolor='black'
        )

        return fig
    except Exception as e:
        st.error(f"Error in thin film visualization: {str(e)}")
        return None

def render_holographic_storage():
    """Render the Holographic Storage analysis page"""
    try:
        # Set dark theme
        st.markdown("""
        <style>
        .stApp {
            background-color: black;
            color: white;
        }
        </style>
        """, unsafe_allow_html=True)

        # Render system monitor
        render_system_monitor()

        # Main title
        st.title("💎 Holographic Storage System")

        # Create tabs
        tabs = st.tabs([
            "4D Tensor Network",
            "State Space",
            "3D Network",
            "Thin Film",
            "Design"
        ])
        
        # 4D Tensor Network Tab
        with tabs[0]:
            st.markdown("### 4D Tensor State Network")
            fig = create_2d_tensor_matrix()
            if fig:
                st.plotly_chart(fig, use_container_width=True)
        
        # State Space Tab
        with tabs[1]:
            st.markdown("### Z₄ State Space")
            fig = create_state_space_diagram()
            if fig:
                st.plotly_chart(fig, use_container_width=True)
        
        # 3D Network Tab
        with tabs[2]:
            st.markdown("### 3D Tensor Network")
            fig = create_3d_tensor_network()
            if fig:
                st.plotly_chart(fig, use_container_width=True)
        
        # Thin Film Tab
        with tabs[3]:
            st.markdown("### Quantum Encoding")
            fig = create_thin_film_visualization()
            if fig:
                st.plotly_chart(fig, use_container_width=True)
        
        # Design Tab
        with tabs[4]:
            render_algorithmic_hologram()

    except Exception as e:
        st.error(f"Error in holographic storage: {str(e)}")

if __name__ == "__main__":
    render_holographic_storage()