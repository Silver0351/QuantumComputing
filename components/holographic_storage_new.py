import streamlit as st
import numpy as np
import plotly.graph_objects as go
from utils import system_monitor
from components.system_monitor_window import render_system_monitor

def render_reflection_array_visualization():
    """Render 3D visualization of reflection/refraction array with tetryonic patterns"""
    # Create the base figure
    fig = go.Figure()

    # Generate tetryonic pattern points with higher resolution
    theta = np.linspace(0, 2*np.pi, 40)
    phi = np.linspace(0, np.pi, 30)
    r = np.linspace(0.5, 1, 4)  # Added more layers for better depth

    # Create the curved convergence structure with folding lines
    for radius in r:
        x = radius * np.outer(np.cos(theta), np.sin(phi))
        y = radius * np.outer(np.sin(theta), np.sin(phi))
        z = radius * np.outer(np.ones(40), np.cos(phi))

        # Add curved surface with enhanced transparency
        fig.add_trace(go.Surface(
            x=x, y=y, z=z,
            opacity=0.2,
            colorscale='Viridis',
            showscale=False
        ))

        # Add folding lines with distinct pattern
        for i in range(0, 40, 4):
            fig.add_trace(go.Scatter3d(
                x=x[i,:],
                y=y[i,:],
                z=z[i,:],
                mode='lines',
                line=dict(
                    color='rgba(255,255,255,0.8)',
                    width=2,
                    dash='dash'
                ),
                showlegend=False
            ))

    # Add stochastic probabilistic connections
    node_positions = [
        (0.7, 0.7, 0.7), (-0.7, 0.7, 0.7), (0.7, -0.7, 0.7),
        (-0.7, -0.7, 0.7), (0, 0, 1), (0, 0, 0),
        (0.5, 0.5, 0.5), (-0.5, 0.5, 0.5)  # Additional nodes for more pathways
    ]

    # Add nodes with enhanced visibility
    for i, pos in enumerate(node_positions):
        fig.add_trace(go.Scatter3d(
            x=[pos[0]], y=[pos[1]], z=[pos[2]],
            mode='markers+text',
            marker=dict(
                size=12,
                color=['red', 'blue', 'green', 'yellow', 'white', 'purple', 'cyan', 'orange'][i],
                symbol='circle'
            ),
            text=[f'N{i+1}'],
            textposition="top center",
            showlegend=False
        ))

    # Add curved stochastic connections
    for i in range(len(node_positions)):
        for j in range(i + 1, len(node_positions)):
            # Calculate midpoint with random offset for curved path
            mid_x = (node_positions[i][0] + node_positions[j][0])/2 + np.random.uniform(-0.1, 0.1)
            mid_y = (node_positions[i][1] + node_positions[j][1])/2 + np.random.uniform(-0.1, 0.1)
            mid_z = (node_positions[i][2] + node_positions[j][2])/2 + np.random.uniform(-0.1, 0.1)

            # Create curved path using multiple points
            t = np.linspace(0, 1, 20)
            curve_x = node_positions[i][0]*(1-t)**2 + 2*mid_x*t*(1-t) + node_positions[j][0]*t**2
            curve_y = node_positions[i][1]*(1-t)**2 + 2*mid_y*t*(1-t) + node_positions[j][1]*t**2
            curve_z = node_positions[i][2]*(1-t)**2 + 2*mid_z*t*(1-t) + node_positions[j][2]*t**2

            fig.add_trace(go.Scatter3d(
                x=curve_x, y=curve_y, z=curve_z,
                mode='lines',
                line=dict(
                    color='rgba(255,255,255,0.3)',
                    width=2,
                    dash='dot'
                ),
                showlegend=False
            ))

    # Update layout with improved camera angle
    fig.update_layout(
        title="Reflection & Refraction Array with Tetryonic Patterns",
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y", 
            zaxis_title="Z",
            camera=dict(
                eye=dict(x=1.8, y=1.8, z=1.5),
                up=dict(x=0, y=0, z=1)
            ),
            aspectmode='cube'
        ),
        showlegend=False
    )

    return fig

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

        # Render system monitor in sidebar
        render_system_monitor()

        # Main title
        st.title("💎 Holographic Storage System")

        # Create tabs for different visualizations
        viz_tabs = st.tabs([
            "4D Tensor Network", 
            "Z₄ State Space", 
            "3D Network Structure",
            "Thin Film Interface",
            "Library of Babel",
            "Reflection Array"
        ])
        
        # 4D Tensor Network Tab
        with viz_tabs[0]:
            st.markdown("### 4D Tensor State Network Visualization")
            tensor_fig = create_2d_tensor_matrix()
            if tensor_fig:
                st.plotly_chart(tensor_fig, use_container_width=True)
        
        # Z₄ State Space Tab
        with viz_tabs[1]:
            st.markdown("### Z₄ State Space Analysis")
            state_fig = create_state_space_diagram()
            if state_fig:
                st.plotly_chart(state_fig, use_container_width=True)
        
        # 3D Network Structure Tab
        with viz_tabs[2]:
            st.markdown("### 3D Tensor Network Structure")
            network_fig = create_3d_tensor_network()
            if network_fig:
                st.plotly_chart(network_fig, use_container_width=True)
        
        # Thin Film Interface Tab
        with viz_tabs[3]:
            st.markdown("### Quantum State Encoding Through Thin Film")
            film_fig = create_thin_film_visualization()
            if film_fig:
                st.plotly_chart(film_fig, use_container_width=True)
                
        # Library of Babel Tab
        with viz_tabs[4]:
            st.markdown("""
            ### Quantum Library of Babel - Tensor-Hash Integration Architecture

            Our quantum Library of Babel implementation leverages an advanced tensor-hash cache architecture,
            integrating real-time monitoring through Bottom for system optimization:
            """)
            babel_fig = create_babel_visualization()
            if babel_fig:
                st.plotly_chart(babel_fig, use_container_width=True)

        # Reflection Array Tab
        with viz_tabs[5]:
            st.markdown("### Reflection Array Visualization")
            reflection_fig = render_reflection_array_visualization()
            if reflection_fig:
                st.plotly_chart(reflection_fig, use_container_width=True)

    except Exception as e:
        st.error(f"An error occurred: {e}")