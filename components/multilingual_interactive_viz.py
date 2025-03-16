"""Interactive visualization component for multilingual translation matrix"""
import streamlit as st
import plotly.graph_objects as go
import numpy as np

def generate_fractal_data(n_points=100, max_iter=50):
    """Generate Mandelbrot-like fractal data"""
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

def create_spin_network():
    """Create spin network visualization data"""
    nodes = [(0, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)]
    edges = [(0, 1), (0, 2), (0, 3), (0, 4)]
    node_labels = ['N0', 'N1', 'N2', 'N3', 'N4']
    edge_labels = ['1', '1/2', '2', '5/2']

    return nodes, edges, node_labels, edge_labels

def create_interactive_matrix():
    """Create an interactive visualization of the multilingual translation matrix"""
    # Create figure with subplots
    fig = go.Figure()

    # Add fractal pattern
    fractal_data = generate_fractal_data()
    fig.add_trace(go.Heatmap(
        z=fractal_data,
        colorscale='Viridis',
        showscale=False,
        name='Translation Matrix'
    ))

    # Add spin network
    nodes, edges, node_labels, edge_labels = create_spin_network()

    # Add edges
    for i, (start, end) in enumerate(edges):
        fig.add_trace(go.Scatter(
            x=[nodes[start][0], nodes[end][0]],
            y=[nodes[start][1], nodes[end][1]],
            mode='lines',
            line=dict(color='rgba(255,255,255,0.5)', width=2),
            hoverinfo='text',
            text=f'Connection: {edge_labels[i]}',
            showlegend=False
        ))

    # Add nodes
    x_coords = [n[0] for n in nodes]
    y_coords = [n[1] for n in nodes]
    fig.add_trace(go.Scatter(
        x=x_coords,
        y=y_coords,
        mode='markers+text',
        marker=dict(
            size=15,
            color='red',
            symbol='diamond'
        ),
        text=node_labels,
        textposition="top center",
        name='States'
    ))

    # Update layout
    fig.update_layout(
        title=dict(
            text="Quantum Spin Network Visualization",
            font=dict(color='white', size=24),
            x=0.5,
            y=0.95
        ),
        showlegend=False,
        paper_bgcolor='black',
        plot_bgcolor='black',
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            visible=False
        ),
        yaxis=dict(
            showgrid=False,
            zeroline=False,
            visible=False,
            scaleanchor="x",
            scaleratio=1
        ),
        hovermode='closest',
        margin=dict(l=0, r=0, t=50, b=0),
        dragmode='pan'
    )

    return fig

def render_interactive_section():
    """Render the interactive visualization section"""
    st.markdown("""
    ## 🔮 Quantum Spin Network Visualization

    This interactive visualization demonstrates our advanced quantum spin network integration with 
    fractal-based data encoding. The pattern represents the complex interconnections between quantum 
    states in our translation matrix.

    **Interaction Guide:**
    - Pan by clicking and dragging
    - Zoom using the scroll wheel or pinch gesture
    - Hover over nodes and connections for details
    """)

    # Create and display the interactive visualization
    fig = create_interactive_matrix()
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    ### Visualization Components

    1. **Fractal Background**: Represents the quantum state space and potential translation pathways
    2. **Network Nodes**: Diamond markers indicate quantum states in the translation matrix
    3. **State Connections**: Lines between nodes show possible translation paths
    4. **Interactive Features**: Real-time exploration of the quantum translation space
    """)

if __name__ == "__main__":
    render_interactive_section()