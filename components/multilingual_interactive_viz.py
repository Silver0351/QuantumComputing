"""Interactive visualization component for multilingual translation matrix"""
import streamlit as st
import plotly.graph_objects as go
import numpy as np

def create_interactive_matrix():
    """Create an interactive visualization of the multilingual translation matrix"""
    # Create figure with subplots
    fig = go.Figure()

    # Generate fractal pattern data (simplified Mandelbrot-like)
    n_points = 1000
    x = np.linspace(-2, 1, n_points)
    y = np.linspace(-1.5, 1.5, n_points)
    X, Y = np.meshgrid(x, y)
    Z = X + 1j * Y
    
    # Create mandelbrot set
    max_iter = 100
    c = Z.copy()
    Z = np.zeros_like(c)
    divtime = max_iter + np.zeros(Z.shape, dtype=int)

    for i in range(max_iter):
        Z = Z**2 + c
        diverge = Z*np.conj(Z) > 2**2
        div_now = diverge & (divtime == max_iter)
        divtime[div_now] = i
        Z[diverge] = 2

    # Add fractal pattern
    fig.add_trace(go.Heatmap(
        z=divtime,
        colorscale='Viridis',
        showscale=False,
        name='Translation Matrix'
    ))

    # Add nodes for languages
    languages = ['English', 'Spanish', 'French', 'German', 'Chinese', 'Japanese']
    angles = np.linspace(0, 2*np.pi, len(languages), endpoint=False)
    radius = 1.2
    x_coords = radius * np.cos(angles)
    y_coords = radius * np.sin(angles)

    # Add connections between languages
    for i in range(len(languages)):
        for j in range(i+1, len(languages)):
            fig.add_trace(go.Scatter(
                x=[x_coords[i], x_coords[j]],
                y=[y_coords[i], y_coords[j]],
                mode='lines',
                line=dict(color='rgba(255,255,255,0.3)', width=1),
                hoverinfo='none',
                showlegend=False
            ))

    # Add language nodes
    fig.add_trace(go.Scatter(
        x=x_coords,
        y=y_coords,
        mode='markers+text',
        marker=dict(
            size=15,
            color='white',
            symbol='diamond'
        ),
        text=languages,
        textposition="top center",
        name='Languages'
    ))

    # Update layout
    fig.update_layout(
        title=dict(
            text="Interactive Multilingual Translation Matrix",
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
    ## 🌐 Interactive Translation Matrix
    
    Explore our advanced multilingual translation system through this interactive visualization. 
    The fractal background represents the complex interconnections between languages, while the 
    nodes represent individual languages in our translation network.
    
    **Interaction Guide:**
    - Pan by clicking and dragging
    - Zoom using the scroll wheel or pinch gesture
    - Hover over language nodes for details
    """)

    # Create and display the interactive visualization
    fig = create_interactive_matrix()
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    ### Matrix Features
    
    This visualization demonstrates several key aspects of our translation system:
    
    1. **Fractal Complexity**: The background pattern represents the intricate relationships 
       between languages, showing how translation paths can branch and interconnect.
       
    2. **Language Nodes**: Diamond markers represent supported languages, with connections 
       showing direct translation paths.
       
    3. **Dynamic Interactions**: The interactive nature of the visualization mirrors our 
       system's ability to dynamically adapt to different translation contexts.
    """)

if __name__ == "__main__":
    render_interactive_section()
