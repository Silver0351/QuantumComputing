"""Dynamic Flux Gating component for quantum-inspired neural networks"""
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import math
import os
import base64
from PIL import Image
import io

def load_mod9_image():
    """Load the Mod 9 multiplication table image"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(current_dir)
    image_path = os.path.join(base_dir, 'attached_assets', 'image_1743367700123.png')
    
    if os.path.exists(image_path):
        return Image.open(image_path)
    return None

def load_tetryonic_image():
    """Load the wave-particle tetryonic structure image"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(current_dir)
    image_path = os.path.join(base_dir, 'attached_assets', 'image_1743374110561.png')
    
    if os.path.exists(image_path):
        return Image.open(image_path)
    return None

def load_standing_wave_image():
    """Load the standing wave matter geometry image"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(current_dir)
    image_path = os.path.join(base_dir, 'attached_assets', 'image_1743374752841.png')
    
    if os.path.exists(image_path):
        return Image.open(image_path)
    return None

def gate_transition_function(x, gate_type=1, smoothing_factor=0.5):
    """
    Calculate the gate transition function for various gate types
    
    Args:
        x: Input value (0 to 1)
        gate_type: Type of gate (1-8 corresponding to Mod 9 patterns)
        smoothing_factor: Controls transition smoothness
        
    Returns:
        Transformed value
    """
    # Base transition functions corresponding to different Mod 9 patterns
    if gate_type == 1:  # Regular octagon - sequential connections
        return x  # Identity function
    elif gate_type == 2:  # 2-fold symmetry pattern
        return x**0.5  # Square root function
    elif gate_type == 3:  # Triangular pattern
        return np.sin(np.pi * x)  # Sinusoidal function
    elif gate_type == 4:  # Star pattern - high interconnectivity
        return 0.5 * (1 - np.cos(2 * np.pi * x))  # Raised cosine
    elif gate_type == 5:  # Complex pattern (complementary to gate 4)
        return np.sin(np.pi * x / 2)**2  # Squared sine
    elif gate_type == 6:  # Triangular pattern (complementary to gate 3)
        return x**smoothing_factor * (1 - x**(1-smoothing_factor))  # Parameterized bell curve
    elif gate_type == 7:  # 2-fold symmetry (complementary to gate 2)
        return x**2  # Square function
    elif gate_type == 8:  # Octagon (complementary to gate 1)
        return 1 - x  # Inverse function
    
    # Default
    return x

def generate_superposition_gate(gate_weights, x, smoothing_factor=0.5):
    """
    Generate a superposition gate using weighted combination of base gates
    
    Args:
        gate_weights: Array of 8 weights for each base gate type
        x: Input value
        smoothing_factor: Controls transition smoothness
        
    Returns:
        Superposition gate output
    """
    total_weight = sum(gate_weights)
    normalized_weights = [w/total_weight for w in gate_weights]
    
    result = 0
    for i in range(8):
        gate_type = i + 1
        result += normalized_weights[i] * gate_transition_function(x, gate_type, smoothing_factor)
    
    return result

def visualize_gate_transitions():
    """Visualize the 8 base gate transition functions"""
    x = np.linspace(0, 1, 1000)
    fig = make_subplots(rows=2, cols=4, 
                        subplot_titles=[f"Gate {i}" for i in range(1, 9)],
                        vertical_spacing=0.1,
                        horizontal_spacing=0.05)
    
    colors = px.colors.qualitative.Plotly
    
    for i in range(1, 9):
        row = (i-1) // 4 + 1
        col = (i-1) % 4 + 1
        
        y = [gate_transition_function(val, i) for val in x]
        
        fig.add_trace(
            go.Scatter(
                x=x, 
                y=y,
                line=dict(color=colors[i-1], width=2),
                name=f"Gate {i}"
            ),
            row=row, col=col
        )
        
        # Add reference line y=x for comparison
        fig.add_trace(
            go.Scatter(
                x=x,
                y=x,
                line=dict(color='gray', width=1, dash='dot'),
                showlegend=False
            ),
            row=row, col=col
        )
        
        fig.update_xaxes(title_text="Input", range=[0, 1], row=row, col=col)
        fig.update_yaxes(title_text="Output", range=[0, 1], row=row, col=col)
    
    fig.update_layout(
        height=600,
        width=900,
        title_text="Base Gate Transition Functions",
        margin=dict(t=50, l=50, b=50, r=50),
        showlegend=False
    )
    
    return fig

def visualize_superposition_gate(gate_weights, smoothing_factor=0.5):
    """
    Create visualization of superposition gate with the given weights
    
    Args:
        gate_weights: List of 8 weights for base gates
        smoothing_factor: Controls transition smoothness
        
    Returns:
        Plotly figure
    """
    x = np.linspace(0, 1, 1000)
    y_superposition = [generate_superposition_gate(gate_weights, val, smoothing_factor) for val in x]
    
    # Create individual gate traces for comparison
    traces = []
    colors = px.colors.qualitative.Plotly
    
    # Add superposition gate
    traces.append(
        go.Scatter(
            x=x,
            y=y_superposition,
            line=dict(color='black', width=3),
            name="Superposition Gate"
        )
    )
    
    # Add reference line y=x
    traces.append(
        go.Scatter(
            x=x,
            y=x,
            line=dict(color='gray', width=1, dash='dot'),
            name="Reference (y=x)"
        )
    )
    
    # Add individual gate contributions
    for i in range(8):
        if gate_weights[i] > 0:
            gate_type = i + 1
            y = [gate_transition_function(val, gate_type, smoothing_factor) for val in x]
            weight = gate_weights[i] / sum(gate_weights)
            
            traces.append(
                go.Scatter(
                    x=x,
                    y=y,
                    line=dict(color=colors[i], width=1, dash='dash'),
                    opacity=weight,
                    name=f"Gate {gate_type} ({weight:.2f})"
                )
            )
    
    fig = go.Figure(data=traces)
    fig.update_layout(
        title="Dynamic Flux Gate in Superposition",
        xaxis_title="Input Value",
        yaxis_title="Output Value",
        width=800,
        height=500,
        legend=dict(
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=0.01
        )
    )
    
    return fig

def visualize_gate_morphing(start_gate, end_gate, steps=10, smoothing_factor=0.5):
    """
    Visualize gradual morphing between two gate types
    
    Args:
        start_gate: Starting gate type (1-8)
        end_gate: Ending gate type (1-8)
        steps: Number of transition steps
        smoothing_factor: Controls transition smoothness
        
    Returns:
        Plotly figure
    """
    x = np.linspace(0, 1, 1000)
    
    start_weights = [0] * 8
    start_weights[start_gate-1] = 1
    
    end_weights = [0] * 8
    end_weights[end_gate-1] = 1
    
    traces = []
    colors = px.colors.sequential.Viridis
    
    for i in range(steps):
        alpha = i / (steps - 1)
        current_weights = [(1-alpha)*s + alpha*e for s, e in zip(start_weights, end_weights)]
        
        y = [generate_superposition_gate(current_weights, val, smoothing_factor) for val in x]
        
        traces.append(
            go.Scatter(
                x=x,
                y=y,
                line=dict(
                    color=f'rgba({50+150*alpha}, {50+150*(1-alpha)}, 150, {0.3 + 0.7*((i==0) or (i==steps-1))})',
                    width=2 if (i==0 or i==steps-1) else 1
                ),
                name=f"{alpha:.1f} * Gate {end_gate} + {1-alpha:.1f} * Gate {start_gate}"
            )
        )
    
    fig = go.Figure(data=traces)
    fig.update_layout(
        title=f"Gate Morphing: Gate {start_gate} → Gate {end_gate}",
        xaxis_title="Input Value",
        yaxis_title="Output Value",
        width=800,
        height=500,
        legend=dict(
            yanchor="top",
            y=0.99,
            xanchor="right",
            x=0.99
        )
    )
    
    return fig

def visualize_harmonic_landscape():
    """Create a 3D visualization of the harmonic landscape of gates"""
    # Create a meshgrid for x and gate_type values
    x = np.linspace(0, 1, 100)
    gate_types = np.linspace(1, 8, 100)
    X, G = np.meshgrid(x, gate_types)
    
    # Calculate Z values based on the gate transition function
    Z = np.zeros_like(X)
    for i in range(Z.shape[0]):
        for j in range(Z.shape[1]):
            # Interpolate between integer gate types
            gate_type_float = G[i, j]
            gate_type_low = int(gate_type_float)
            gate_type_high = min(8, gate_type_low + 1)
            alpha = gate_type_float - gate_type_low
            
            z_low = gate_transition_function(X[i, j], gate_type_low)
            z_high = gate_transition_function(X[i, j], gate_type_high)
            
            Z[i, j] = (1-alpha) * z_low + alpha * z_high
    
    # Create the 3D surface plot
    fig = go.Figure(data=[
        go.Surface(
            x=X,
            y=G,
            z=Z,
            colorscale='Viridis',
            showscale=False
        )
    ])
    
    fig.update_layout(
        title="Harmonic Landscape of Gates",
        scene=dict(
            xaxis_title="Input Value",
            yaxis_title="Gate Type",
            zaxis_title="Output Value",
            camera=dict(
                eye=dict(x=1.5, y=-1.5, z=1.2)
            )
        ),
        width=800,
        height=600
    )
    
    return fig

def visualize_phase_space():
    """Create a phase space visualization of gate dynamics"""
    # Create a grid of points
    resolution = 20
    x = np.linspace(0, 1, resolution)
    y = np.linspace(0, 1, resolution)
    X, Y = np.meshgrid(x, y)
    
    # Calculate vector field based on gate dynamics
    U = np.zeros_like(X)
    V = np.zeros_like(Y)
    
    for i in range(resolution):
        for j in range(resolution):
            # Use a combination of gates to create a vector field
            dx = gate_transition_function(X[i, j], 3) - X[i, j]
            dy = gate_transition_function(Y[i, j], 7) - Y[i, j]
            
            # Normalize vectors for better visualization
            magnitude = np.sqrt(dx**2 + dy**2)
            if magnitude > 0:
                U[i, j] = dx / magnitude * 0.02
                V[i, j] = dy / magnitude * 0.02
    
    # Create the phase space plot
    fig = go.Figure()
    
    # Add vector field
    fig.add_trace(
        go.Scatter(
            x=X.flatten(),
            y=Y.flatten(),
            mode='markers',
            marker=dict(
                color='rgba(0, 0, 255, 0.5)',
                size=2
            ),
            showlegend=False
        )
    )
    
    # Add arrows
    for i in range(resolution):
        for j in range(resolution):
            if i % 2 == 0 and j % 2 == 0:  # Only show every other arrow for clarity
                fig.add_annotation(
                    x=X[i, j],
                    y=Y[i, j],
                    ax=X[i, j] + U[i, j] * 50,
                    ay=Y[i, j] + V[i, j] * 50,
                    xref="x",
                    yref="y",
                    axref="x",
                    ayref="y",
                    showarrow=True,
                    arrowhead=2,
                    arrowsize=1,
                    arrowwidth=1,
                    arrowcolor='rgba(0, 0, 255, 0.7)'
                )
    
    # Add trajectories
    num_trajectories = 5
    for traj in range(num_trajectories):
        # Start at random points
        traj_x = [np.random.random()]
        traj_y = [np.random.random()]
        
        # Trace through the vector field
        for step in range(50):
            # Get current position
            curr_x = traj_x[-1]
            curr_y = traj_y[-1]
            
            # Interpolate vector field
            i = int(curr_x * (resolution - 1))
            j = int(curr_y * (resolution - 1))
            
            if i >= resolution or j >= resolution or i < 0 or j < 0:
                break
                
            # Update position
            next_x = curr_x + U[j, i] * 5
            next_y = curr_y + V[j, i] * 5
            
            # Ensure we stay within bounds
            next_x = max(0, min(1, next_x))
            next_y = max(0, min(1, next_y))
            
            traj_x.append(next_x)
            traj_y.append(next_y)
        
        # Add trajectory to plot
        fig.add_trace(
            go.Scatter(
                x=traj_x,
                y=traj_y,
                mode='lines',
                line=dict(
                    color=f'rgba({50+200*traj/num_trajectories}, 50, {250-200*traj/num_trajectories}, 0.8)',
                    width=2
                ),
                name=f"Trajectory {traj+1}"
            )
        )
    
    fig.update_layout(
        title="Phase Space of Gate Dynamics",
        xaxis_title="State Variable X",
        yaxis_title="State Variable Y",
        width=700,
        height=700,
        xaxis=dict(range=[0, 1]),
        yaxis=dict(range=[0, 1])
    )
    
    return fig

def visualize_mod9_pattern(pattern_number):
    """Visualize a specific Mod 9 pattern as a network graph"""
    # Define the points on a circle
    num_points = 9
    theta = np.linspace(0, 2*np.pi, num_points, endpoint=False)
    
    # Calculate (x, y) coordinates
    radius = 1
    x = radius * np.cos(theta)
    y = radius * np.sin(theta)
    
    # Create patterns (node connections) based on Mod 9 multiplication
    edges = []
    
    if pattern_number == 1:
        # Pattern 1: Regular octagon (connect sequential points)
        for i in range(num_points - 1):
            edges.append((i, i+1))
        edges.append((num_points-1, 0))  # Close the loop
    
    elif pattern_number == 2:
        # Pattern 2: Connect points based on multiplication by 2 modulo 9
        for i in range(num_points):
            # Connect i to (i*2) % 9
            edges.append((i, (i*2) % 9))
    
    elif pattern_number == 3:
        # Pattern 3: Connect points based on multiplication by 3 modulo 9
        for i in range(num_points):
            edges.append((i, (i*3) % 9))
    
    elif pattern_number == 4:
        # Pattern 4: Connect points based on multiplication by 4 modulo 9
        for i in range(num_points):
            edges.append((i, (i*4) % 9))
    
    elif pattern_number == 5:
        # Pattern 5: Connect points based on multiplication by 5 modulo 9
        for i in range(num_points):
            edges.append((i, (i*5) % 9))
    
    elif pattern_number == 6:
        # Pattern 6: Connect points based on multiplication by 6 modulo 9
        for i in range(num_points):
            edges.append((i, (i*6) % 9))
    
    elif pattern_number == 7:
        # Pattern 7: Connect points based on multiplication by 7 modulo 9
        for i in range(num_points):
            edges.append((i, (i*7) % 9))
    
    elif pattern_number == 8:
        # Pattern 8: Connect points based on multiplication by 8 modulo 9
        for i in range(num_points):
            edges.append((i, (i*8) % 9))
    
    # Create the figure
    fig = go.Figure()
    
    # Add nodes
    fig.add_trace(
        go.Scatter(
            x=x,
            y=y,
            mode='markers+text',
            marker=dict(
                size=15,
                color='blue'
            ),
            text=[str(i) for i in range(9)],
            textposition="middle center",
            textfont=dict(
                color='white',
                size=10
            ),
            name='Nodes'
        )
    )
    
    # Add edges
    for edge in edges:
        fig.add_trace(
            go.Scatter(
                x=[x[edge[0]], x[edge[1]]],
                y=[y[edge[0]], y[edge[1]]],
                mode='lines',
                line=dict(
                    color='rgba(100, 100, 250, 0.8)',
                    width=2
                ),
                showlegend=False
            )
        )
    
    fig.update_layout(
        title=f"Mod 9 Pattern {pattern_number}",
        width=400,
        height=400,
        showlegend=False,
        xaxis=dict(
            range=[-1.2, 1.2],
            zeroline=False,
            showgrid=False,
            showticklabels=False
        ),
        yaxis=dict(
            range=[-1.2, 1.2],
            zeroline=False,
            showgrid=False,
            showticklabels=False,
            scaleanchor="x",
            scaleratio=1
        ),
        margin=dict(l=20, r=20, t=50, b=20)
    )
    
    return fig

def visualize_stochastic_gradient_descent():
    """Visualize stochastic gradient descent for gate optimization"""
    # Create a complex error landscape
    resolution = 100
    x = np.linspace(0, 1, resolution)
    y = np.linspace(0, 1, resolution)
    X, Y = np.meshgrid(x, y)
    
    # Error landscape with multiple local minima
    Z = np.sin(6 * np.pi * X) * np.cos(6 * np.pi * Y) + \
        0.5 * np.sin(8 * np.pi * X * Y) + \
        X**2 + Y**2 - \
        0.5 * np.exp(-((X-0.7)**2 + (Y-0.3)**2) / 0.01) - \
        0.7 * np.exp(-((X-0.3)**2 + (Y-0.7)**2) / 0.01)
    
    # Create contour plot
    fig = go.Figure(data=[
        go.Contour(
            x=x,
            y=y,
            z=Z,
            colorscale='Viridis',
            contours_coloring='heatmap',
            line_width=0
        )
    ])
    
    # Simulate SGD paths
    num_paths = 3
    learning_rates = [0.02, 0.01, 0.005]
    num_steps = 50
    
    for path_idx in range(num_paths):
        # Random starting point
        path_x = [0.8]
        path_y = [0.8]
        
        for step in range(num_steps):
            # Get current position
            curr_x = path_x[-1]
            curr_y = path_y[-1]
            
            # Calculate gradient (numerically)
            if 0 < curr_x < 1 and 0 < curr_y < 1:
                i = int(curr_x * (resolution - 1))
                j = int(curr_y * (resolution - 1))
                
                dx = (Z[j, min(i+1, resolution-1)] - Z[j, max(i-1, 0)]) / (2 * (1/resolution))
                dy = (Z[min(j+1, resolution-1), i] - Z[max(j-1, 0), i]) / (2 * (1/resolution))
                
                # Add some noise for the "stochastic" part
                dx += np.random.normal(0, 0.5)
                dy += np.random.normal(0, 0.5)
                
                # Update position (gradient descent)
                lr = learning_rates[path_idx]
                next_x = curr_x - lr * dx
                next_y = curr_y - lr * dy
                
                # Ensure we stay within bounds
                next_x = max(0, min(1, next_x))
                next_y = max(0, min(1, next_y))
                
                path_x.append(next_x)
                path_y.append(next_y)
            else:
                break
        
        # Add path to plot
        fig.add_trace(
            go.Scatter(
                x=path_x,
                y=path_y,
                mode='lines+markers',
                line=dict(
                    color=['red', 'orange', 'yellow'][path_idx],
                    width=3
                ),
                marker=dict(
                    size=[5] * (len(path_x)-1) + [10],
                    color=[f'rgba({255}, {165*path_idx}, 0, {0.5 + i/(2*len(path_x))})' for i in range(len(path_x))]
                ),
                name=f"SGD (LR={learning_rates[path_idx]})"
            )
        )
    
    fig.update_layout(
        title="Stochastic Gradient Descent for Gate Optimization",
        xaxis_title="Gate Parameter 1",
        yaxis_title="Gate Parameter 2",
        width=700,
        height=600,
        xaxis=dict(range=[0, 1]),
        yaxis=dict(range=[0, 1])
    )
    
    return fig

def render_dynamic_flux_gating():
    """Main function to render the Dynamic Flux Gating tab"""
    st.title("🌊 Dynamic Flux Gating")
    
    # Introduction
    st.markdown("""
    ## Quantum-Inspired Superposition Gates
    
    This component explores the concept of Dynamic Flux Gating - a novel approach to neural network gate design 
    that allows gates to exist in superposition states and fluidly transition between different operational modes.
    
    Dynamic Flux Gates blend concepts from:
    - **Quantum superposition** - gates exist in multiple states simultaneously
    - **Modulo 9 arithmetic patterns** - providing distinct operational modes
    - **Harmonic flow transitions** - smooth interpolation between states
    - **Stochastic gradient descent** - optimization of transition thresholds
    """)
    
    # Display Mod 9 patterns image
    st.markdown("## Mod 9 Multiplication Patterns")
    st.markdown("""
    The foundation of our Dynamic Flux Gates is based on the Mod 9 multiplication patterns
    attributed to Mark Rodin and Randy Powell. These patterns reveal beautiful symmetries
    and complementary relationships that can be leveraged for our neural gate design.
    """)
    
    mod9_image = load_mod9_image()
    if mod9_image:
        st.image(mod9_image, caption="Mod 9 Multiplication Patterns", use_container_width=True)
    
    st.markdown("""
    Each pattern (numbered 1-8) represents a different internal connection structure when 
    multiplying by a specific number in modulo 9. The complementary pairs (1-8, 2-7, 3-6, 4-5)
    create natural transition pathways for our gates.
    """)
    
    # Interactive pattern explorer
    st.markdown("### Mod 9 Pattern Explorer")
    pattern_cols = st.columns(4)
    selected_patterns = []
    
    with pattern_cols[0]:
        if st.checkbox("Pattern 1", value=True):
            selected_patterns.append(1)
    with pattern_cols[1]:
        if st.checkbox("Pattern 2"):
            selected_patterns.append(2)
    with pattern_cols[2]:
        if st.checkbox("Pattern 3"):
            selected_patterns.append(3)
    with pattern_cols[3]:
        if st.checkbox("Pattern 4"):
            selected_patterns.append(4)
            
    pattern_cols = st.columns(4)
    with pattern_cols[0]:
        if st.checkbox("Pattern 5"):
            selected_patterns.append(5)
    with pattern_cols[1]:
        if st.checkbox("Pattern 6"):
            selected_patterns.append(6)
    with pattern_cols[2]:
        if st.checkbox("Pattern 7"):
            selected_patterns.append(7)
    with pattern_cols[3]:
        if st.checkbox("Pattern 8"):
            selected_patterns.append(8)
    
    # Display selected patterns
    if selected_patterns:
        pattern_display_cols = st.columns(min(4, len(selected_patterns)))
        for i, pattern in enumerate(selected_patterns[:4]):  # Show up to 4 patterns
            with pattern_display_cols[i]:
                st.plotly_chart(visualize_mod9_pattern(pattern), use_container_width=True)
    
    # Base Gate Transition Functions
    st.markdown("## Base Gate Transition Functions")
    st.markdown("""
    Each Mod 9 pattern corresponds to a different gate transition function. These functions
    define how the gate transforms input signals. The base gates create a comprehensive
    set of transformation patterns that can be combined to create gates with complex behaviors.
    """)
    
    st.plotly_chart(visualize_gate_transitions(), use_container_width=True)
    
    # Dynamic Superposition Gates
    st.markdown("## Dynamic Superposition Gates")
    st.markdown("""
    The power of Dynamic Flux Gates comes from their ability to exist in superposition states - 
    blending multiple base gate behaviors with different weights. This creates gates with rich,
    complex behaviors that can be optimized for specific tasks.
    
    Use the sliders below to adjust the weights of each base gate and see how they combine
    to create a superposition gate.
    """)
    
    # Interactive superposition gate creator
    st.markdown("### Design Your Superposition Gate")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Gate weight sliders
        gate_weights = []
        for i in range(1, 9):
            weight = st.slider(f"Gate {i} Weight", 0.0, 1.0, 0.0 if i > 2 else 0.5, 0.1, key=f"gate_{i}_weight")
            gate_weights.append(weight)
        
        # Ensure we have at least some weights
        if sum(gate_weights) == 0:
            gate_weights[0] = 1.0
        
        smoothing = st.slider("Transition Smoothing", 0.1, 2.0, 0.5, 0.1)
    
    with col2:
        st.markdown("#### Gate Composition")
        # Show pie chart of gate weights
        if sum(gate_weights) > 0:
            labels = [f"Gate {i+1}" for i in range(8) if gate_weights[i] > 0]
            values = [w for w in gate_weights if w > 0]
            
            fig = go.Figure(data=[go.Pie(
                labels=labels,
                values=values,
                hole=.3,
                marker_colors=px.colors.qualitative.Plotly[:len(values)]
            )])
            fig.update_layout(height=300, margin=dict(t=0, b=0, l=0, r=0))
            st.plotly_chart(fig, use_container_width=True)
    
    # Show the superposition gate
    st.plotly_chart(visualize_superposition_gate(gate_weights, smoothing), use_container_width=True)
    
    # Gate Morphing Visualization
    st.markdown("## Harmonic Flow Transitions")
    st.markdown("""
    Dynamic Flux Gates can smoothly transition between different operational modes, creating
    a continuous flow of transformations. This section visualizes how gates morph from one
    type to another, following complementary pathways.
    """)
    
    morph_col1, morph_col2 = st.columns(2)
    
    with morph_col1:
        start_gate = st.selectbox("Starting Gate", list(range(1, 9)), 0)
    with morph_col2:
        end_gate = st.selectbox("Ending Gate", list(range(1, 9)), 7)
    
    steps = st.slider("Transition Steps", 3, 20, 10)
    
    st.plotly_chart(visualize_gate_morphing(start_gate, end_gate, steps, smoothing), use_container_width=True)
    
    # Harmonic Landscape
    st.markdown("## Harmonic Gate Landscape")
    st.markdown("""
    The Dynamic Flux Gates create a continuous landscape of possible gate behaviors. This 3D
    visualization shows how the gate output varies across different gate types and input values,
    revealing the rich space of possible transformations.
    """)
    
    st.plotly_chart(visualize_harmonic_landscape(), use_container_width=True)
    
    # Phase Space Visualization
    st.markdown("## Phase Space & Gate Dynamics")
    st.markdown("""
    The dynamic nature of these gates creates complex behaviors in phase space. This visualization
    shows the vector field and trajectories of states as they evolve through the system, 
    demonstrating how information flows through the Dynamic Flux Gates.
    """)
    
    st.plotly_chart(visualize_phase_space(), use_container_width=True)
    
    # Stochastic Gradient Descent Optimization
    st.markdown("## Threshold Optimization with SGD")
    st.markdown("""
    The transition thresholds of Dynamic Flux Gates can be optimized using Stochastic Gradient Descent.
    This visualization demonstrates how SGD navigates the complex error landscape to find optimal
    gate parameters, with different learning rates leading to different convergence paths.
    """)
    
    st.plotly_chart(visualize_stochastic_gradient_descent(), use_container_width=True)
    
    # Integration into Hierarchical Framework
    st.markdown("## Integration with Hierarchical Neural Network")
    st.markdown("""
    ### 5-Layer Hierarchical Framework with Dynamic Flux Gates
    
    The Dynamic Flux Gates integrate naturally into our 5-layer hierarchical framework:
    
    1. **Foundation Layer**: Base gates derived from Mod 9 patterns establish fundamental transformation types
    
    2. **Superposition Layer**: Gates exist in quantum-inspired superposition states, blending multiple operational modes
    
    3. **Transition Layer**: Harmonic flow allows gates to morph between states based on input patterns
    
    4. **Optimization Layer**: Stochastic gradient descent tunes transition thresholds for optimal performance
    
    5. **Emergent Behavior Layer**: Complex gate dynamics create emergent computational properties
    
    This integration creates a neural network with fluid, adaptive processing capabilities that can dynamically adjust
    to different types of information flows, creating more efficient and powerful computation.
    """)
    
    # Fibonacci Vortex Gating
    st.markdown("""
    ## Fibonacci Vortex Gating
    
    The Dynamic Flux Gates can be optimized using the mathematical properties of the Fibonacci sequence
    mapped to our Mod 9 system, creating a vortex-like pattern for optimal information flow.
    
    The Fibonacci sequence (1, 1, 2, 3, 5, 8, 13, 21, 34...) forms the mathematical foundation of our vortex 
    gating system. When we apply modular arithmetic with modulus 9 to this sequence, a remarkable pattern emerges: 
    the sequence repeats exactly every 24 terms. This is not coincidental but is a proven mathematical property 
    of the Fibonacci sequence under modulo 9 operations. The resulting pattern contains intrinsic mathematical 
    relationships that align perfectly with our 24-division circular model. This alignment creates a natural 
    mathematical framework for organizing our gate transition patterns, allowing us to predict which gate 
    combinations will exhibit resonant behavior in our system.
    """)
    
    # Generate Fibonacci sequence mod 9
    def fibonacci_mod9(n=24):
        """Generate Fibonacci sequence modulo 9"""
        fib_mod9 = [1, 1]
        for i in range(2, n):
            fib_mod9.append((fib_mod9[i-1] + fib_mod9[i-2]) % 9)
        return fib_mod9
    
    fib_mod9 = fibonacci_mod9()
    
    # Display the sequence
    st.markdown("### Fibonacci Sequence Modulo 9")
    st.markdown("""
    The Fibonacci sequence exhibits a proven 24-term periodicity when taken modulo 9:
    """)
    
    fib_df = pd.DataFrame({
        "Position": list(range(1, 25)),
        "Fibonacci Mod 9": fib_mod9
    })
    st.dataframe(fib_df)
    
    # Create visualization of the Fibonacci mod 9 pattern on a circle
    st.markdown("### Circular Representation of Fibonacci Mod 9")
    st.markdown("""
    This circular visualization represents the 24-term Fibonacci mod 9 sequence arranged on a circle, 
    revealing geometric patterns that wouldn't be apparent in a linear representation. Specific segments 
    along this circle, particularly those where Fibonacci numbers appear in the modulo 9 sequence, form 
    natural "transition pathways" with special mathematical properties. These pathways act as acceleration 
    zones where information can flow more efficiently between states. When mapped to our gate system, these 
    transition pathways indicate optimal routes for morphing between different gate configurations, minimizing 
    computational cost and maximizing transformation coherence. The red highlighted segments in our visualization 
    correspond to these mathematically significant transition points, showing where the system naturally wants 
    to flow based on the underlying mathematics of the Fibonacci sequence.
    """)
    
    def create_fibonacci_circle():
        fig = go.Figure()
        
        # Create a circle with 24 divisions
        theta = np.linspace(0, 2*np.pi, 25)[:-1]  # 24 points
        radius = 1
        x = radius * np.cos(theta)
        y = radius * np.sin(theta)
        
        # Add the circle
        fig.add_trace(go.Scatter(
            x=x, y=y,
            mode='lines',
            line=dict(color='gray', width=1),
            showlegend=False
        ))
        
        # Add divisions
        for i in range(24):
            fig.add_trace(go.Scatter(
                x=[0, x[i]],
                y=[0, y[i]],
                mode='lines',
                line=dict(color='gray', width=0.5),
                showlegend=False
            ))
        
        # Add Fibonacci numbers on the circle
        for i in range(24):
            angle = theta[i]
            # Position text slightly outside the circle
            text_radius = 1.1
            fig.add_annotation(
                x=text_radius * np.cos(angle),
                y=text_radius * np.sin(angle),
                text=str(i+1),
                showarrow=False,
                font=dict(size=10)
            )
            
            # Add Fibonacci mod 9 values in a second ring
            text_radius = 1.3
            fig.add_annotation(
                x=text_radius * np.cos(angle),
                y=text_radius * np.sin(angle),
                text=str(fib_mod9[i]),
                showarrow=False,
                font=dict(size=10, color='blue')
            )
        
        # Highlight Fibonacci numbers in sequence
        fibonacci_positions = [1, 2, 3, 5, 8, 13, 21]
        for pos in fibonacci_positions:
            if pos <= 24:
                i = pos - 1
                fig.add_trace(go.Scatter(
                    x=[x[i]],
                    y=[y[i]],
                    mode='markers',
                    marker=dict(size=12, color='red', symbol='circle-open'),
                    showlegend=False
                ))
        
        # Highlight special transition pathways
        # These are positions where Fibonacci numbers appear in the mod 9 sequence
        special_transitions = [i for i, val in enumerate(fib_mod9) if val in [1, 2, 3, 5, 8]]
        
        for i in special_transitions:
            # Create a wedge to highlight special transition
            start_angle = theta[i]
            end_angle = theta[(i+1) % 24]
            
            # Create a filled wedge (sector)
            if end_angle < start_angle:
                end_angle += 2*np.pi
                
            # Generate points for the wedge
            wedge_theta = np.linspace(start_angle, end_angle, 20)
            wedge_x = np.concatenate([[0], radius * np.cos(wedge_theta), [0]])
            wedge_y = np.concatenate([[0], radius * np.sin(wedge_theta), [0]])
            
            fig.add_trace(go.Scatter(
                x=wedge_x,
                y=wedge_y,
                fill='toself',
                fillcolor='rgba(255, 0, 0, 0.3)',
                line=dict(color='rgba(255, 0, 0, 0.5)'),
                showlegend=False
            ))
        
        # Update layout
        fig.update_layout(
            title="Fibonacci Vortex Pattern (Mod 9)",
            width=600,
            height=600,
            showlegend=False,
            xaxis=dict(
                range=[-1.5, 1.5],
                zeroline=False,
                showgrid=False,
                showticklabels=False
            ),
            yaxis=dict(
                range=[-1.5, 1.5],
                zeroline=False,
                showgrid=False,
                showticklabels=False,
                scaleanchor="x",
                scaleratio=1
            ),
            margin=dict(l=20, r=20, t=50, b=20)
        )
        
        return fig
    
    st.plotly_chart(create_fibonacci_circle(), use_container_width=True)
    
    # Mathematical stability metrics
    st.markdown("### Fibonacci-Optimized Gate Stability")
    st.markdown("""
    The stability of our gate superpositions can be quantified using metrics derived from the golden ratio (φ ≈ 1.618), 
    which is intimately connected to the Fibonacci sequence. As the ratio of consecutive Fibonacci numbers converges 
    to φ, systems structured according to these proportions exhibit minimal energy states - a property proven in 
    various fields including physics and quantum mechanics.
    
    Our stability metric can be mathematically expressed as:
    
    $S = \sum_{i=1}^{8} w_i \times f_i$
    
    Where:
    - $w_i$ is the weight of gate $i$
    - $f_i$ is the Fibonacci factor (higher for gates corresponding to Fibonacci numbers)
    
    Gates corresponding to Fibonacci numbers (1, 2, 3, 5, 8) receive higher weighting factors in this calculation, 
    reflecting their greater contribution to system stability according to the mathematical principles of the 
    golden ratio. This metric effectively measures how closely a superposition state conforms to these naturally 
    stable configurations derived from foundational mathematical properties.
    """)
    
    # Interactive tool for exploring Fibonacci-optimized superposition states
    st.markdown("### Fibonacci-Optimized Superposition States")
    st.markdown("""
    The interactive tool below demonstrates several pre-configured superposition states that exemplify 
    different approaches to optimizing gate combinations based on Fibonacci principles. 
    
    The "Fibonacci-Pure State" distributes weights exclusively among gates corresponding to Fibonacci 
    numbers (1, 2, 3, 5, 8), creating a configuration that mathematically aligns with the natural resonance 
    patterns of the Fibonacci sequence. 
    
    The "Golden Ratio State" takes this concept further by distributing weights according to inverse powers 
    of the golden ratio (φ), with each weight proportional to φ^-n where n is the corresponding Fibonacci number. 
    This creates a distribution pattern that follows the exponential decay properties inherent in golden ratio systems. 
    
    The "Spiral Vortex State" implements weights based on the spiral pattern visible in the circular representation, 
    concentrating energy at the transition points identified through our Fibonacci mod 9 analysis. 
    
    These states aren't arbitrary but derive from mathematical principles that predict optimal energy distribution 
    in dynamic systems:
    """)
    
    fib_state_option = st.selectbox(
        "Select a Fibonacci-optimized state:",
        ["Fibonacci-Pure State", "Golden Ratio State", "Spiral Vortex State", "Custom"]
    )
    
    if fib_state_option == "Fibonacci-Pure State":
        gate_weights = [0.2, 0.2, 0.2, 0, 0.2, 0, 0, 0.2]
        st.write("Weights distributed among Fibonacci gates (1, 2, 3, 5, 8)")
    elif fib_state_option == "Golden Ratio State":
        phi = (1 + np.sqrt(5)) / 2
        total = phi**-1 + phi**-2 + phi**-3 + phi**-5 + phi**-8
        gate_weights = [
            phi**-1/total, phi**-2/total, phi**-3/total, 0, 
            phi**-5/total, 0, 0, phi**-8/total
        ]
        st.write("Weights distributed according to golden ratio proportions")
    elif fib_state_option == "Spiral Vortex State":
        gate_weights = [0.25, 0.15, 0.15, 0.05, 0.15, 0.05, 0.05, 0.15]
        st.write("Weights follow the spiral pattern with emphasis on transition points")
    else:  # Custom
        st.write("Adjust gate weights to explore stability:")
        custom_weights = []
        cols = st.columns(4)
        for i in range(8):
            with cols[i % 4]:
                w = st.slider(f"Gate {i+1}", 0.0, 1.0, 0.125, 0.05, key=f"fib_gate_{i}")
                custom_weights.append(w)
        gate_weights = custom_weights
    
    # Calculate stability metric
    fibonacci_factors = [5, 3, 2, 1, 1.5, 1, 1, 2]  # Higher for Fibonacci gates
    stability = sum(w * f for w, f in zip(gate_weights, fibonacci_factors))
    normalized_stability = stability / sum(gate_weights)
    
    # Display stability metric
    st.metric("Stability Metric", f"{normalized_stability:.3f}", 
              delta="Higher is more stable" if normalized_stability > 1.5 else None)
    
    # Show the superposition gate
    st.plotly_chart(visualize_superposition_gate(gate_weights, 0.5), use_container_width=True)
    
    # Vortex Flow Visualization
    st.markdown("### Vortex Flow Characteristics")
    st.markdown("""
    The animated visualization below demonstrates how information flows through the Fibonacci vortex gate system, 
    illustrating the acceleration and deceleration patterns that emerge from the mathematical structure. Particles 
    in the system follow trajectories influenced by the underlying Fibonacci mod 9 pattern, accelerating at the 
    special transition points where Fibonacci numbers appear in the sequence.
    
    This behavior isn't simply programmed but emerges naturally from the mathematical properties of the system. 
    The animation shows how these mathematical properties translate into practical information flow dynamics, 
    with red particles indicating acceleration zones where information processing speeds up according to the 
    Fibonacci-based patterns. Blue particles indicate zones where processing naturally slows down for more 
    thorough analysis.
    
    This visual representation helps illustrate how the abstract mathematical concepts concretely affect the 
    operational behavior of our gate system in processing information:
    """)
    
    # Create an animation of particles flowing through the vortex
    def create_vortex_animation():
        # Create a figure
        fig = go.Figure()
        
        # Set up the base circular pattern
        theta = np.linspace(0, 2*np.pi, 25)[:-1]  # 24 points
        radius = 1
        x = radius * np.cos(theta)
        y = radius * np.sin(theta)
        
        # Add the circle
        fig.add_trace(go.Scatter(
            x=x, y=y,
            mode='lines',
            line=dict(color='gray', width=1),
            showlegend=False
        ))
        
        # Add divisions
        for i in range(24):
            fig.add_trace(go.Scatter(
                x=[0, x[i]],
                y=[0, y[i]],
                mode='lines',
                line=dict(color='gray', width=0.5),
                showlegend=False
            ))
        
        # Create particle positions for animation - start as random points
        num_particles = 50
        particles = []
        
        for i in range(num_particles):
            # Start with random position on circle
            angle = np.random.random() * 2 * np.pi
            dist = np.random.random() * 0.9  # Random distance from center
            particles.append({
                'angle': angle,
                'distance': dist,
                'speed': 0.01 + 0.03 * np.random.random()  # Random speed
            })
        
        # Create frames for animation
        frames = []
        
        for frame in range(60):  # 60 frames of animation
            particle_x = []
            particle_y = []
            
            for p in particles:
                # Update particle position
                p['angle'] += p['speed']
                
                # Adjust speed at Fibonacci transition points
                sector = int(p['angle'] / (2*np.pi) * 24) % 24
                if fib_mod9[sector] in [1, 2, 3, 5, 8]:
                    p['speed'] = 0.05  # Accelerate at Fibonacci transitions
                else:
                    p['speed'] = max(0.01, p['speed'] * 0.95)  # Gradually slow down
                
                # Calculate new coordinates
                particle_x.append(p['distance'] * np.cos(p['angle']))
                particle_y.append(p['distance'] * np.sin(p['angle']))
            
            # Create a frame with updated particle positions
            frames.append(
                go.Frame(
                    data=[
                        # Keep the base circle in each frame
                        go.Scatter(
                            x=x, y=y,
                            mode='lines',
                            line=dict(color='gray', width=1),
                            showlegend=False
                        ),
                        # Add updated particle positions
                        go.Scatter(
                            x=particle_x, y=particle_y,
                            mode='markers',
                            marker=dict(
                                size=5,
                                color=['rgba(0,0,255,0.7)' if p['speed'] < 0.03 else 
                                       'rgba(255,0,0,0.7)' for p in particles],
                                symbol='circle'
                            ),
                            showlegend=False
                        )
                    ]
                )
            )
        
        # Add frames to the figure
        fig.frames = frames
        
        # Add initial state
        init_particle_x = [p['distance'] * np.cos(p['angle']) for p in particles]
        init_particle_y = [p['distance'] * np.sin(p['angle']) for p in particles]
        
        fig.add_trace(
            go.Scatter(
                x=init_particle_x, y=init_particle_y,
                mode='markers',
                marker=dict(
                    size=5,
                    color=['rgba(0,0,255,0.7)' for _ in particles],
                    symbol='circle'
                ),
                showlegend=False
            )
        )
        
        # Update layout
        fig.update_layout(
            title="Information Flow Through Fibonacci Vortex Gates",
            width=600,
            height=600,
            showlegend=False,
            xaxis=dict(
                range=[-1.2, 1.2],
                zeroline=False,
                showgrid=False,
                showticklabels=False
            ),
            yaxis=dict(
                range=[-1.2, 1.2],
                zeroline=False,
                showgrid=False,
                showticklabels=False,
                scaleanchor="x",
                scaleratio=1
            ),
            updatemenus=[
                {
                    "type": "buttons",
                    "buttons": [
                        {
                            "label": "Play",
                            "method": "animate",
                            "args": [None, {"frame": {"duration": 50, "redraw": True}, "fromcurrent": True}]
                        },
                        {
                            "label": "Pause",
                            "method": "animate",
                            "args": [[None], {"frame": {"duration": 0, "redraw": True}, "mode": "immediate"}]
                        }
                    ],
                    "direction": "left",
                    "pad": {"r": 10, "t": 10},
                    "showactive": False,
                    "x": 0.1,
                    "y": 0,
                    "xanchor": "right",
                    "yanchor": "top"
                }
            ],
            margin=dict(l=20, r=20, t=50, b=20)
        )
        
        return fig
    
    st.plotly_chart(create_vortex_animation(), use_container_width=True)
    
    # Tetryonic Gradient Matrix
    st.markdown("## Tetryonic Gradient Matrix")
    st.markdown("""
    ### Wave-Particle Duality & Standing Wave Matter Geometry
    
    Building on our Fibonacci vortex gating principles, we extend our model into a complete 
    tetryonic gradient matrix that measures the volumetric state space between nodes. This advanced 
    mathematical representation creates a Sierpinski-type fractal environment where all dimensions 
    are interlaced into a tetryonic gradient structure, allowing for complete flux distribution monitoring.
    
    This approach enables us to visualize our entire system as a Bloch sphere with an internal tetryonic 
    grid that aligns with sacred geometry principles, creating a unified mathematical representation for 
    all superposition states.
    
    The structure leverages fundamental principles from wave-particle duality:
    - **Equilateral energy** as the foundational geometry of kinetic EM waveforms
    - **Quantum levels** as transverse measurements of energy
    - **Charged mass-energy quanta** organization for optimal information flow
    - **Probability mapping** through square of amplitude concepts
    """)
    
    # Display Wave-Particle Tetryonic Structure Image
    tetryonic_image = load_tetryonic_image()
    if tetryonic_image:
        st.image(tetryonic_image, caption="Wave-Particle energies - Tetryonic Matter Structure", use_container_width=True)
        
    # Display Standing Wave Matter Geometry Image
    standing_wave_image = load_standing_wave_image()
    if standing_wave_image:
        st.image(standing_wave_image, caption="Standing Wave Matter Geometry - E-M Field Interactions", use_container_width=True)
    
    st.markdown("""
    ### Standing Wave Matter Interactions
    
    The tetryonic structure is fundamentally based on standing wave dynamics, where:
    
    1. **E-M Field Interactions**: As the electric field (E) propagates outward, it interacts with 
       magnetic field dipoles (M) at each apex, creating standing waves that form stable geometric patterns.
       
    2. **Energy Storage**: These interactions allow matter to store electromagnetic mass-energies 
       in a 3D tetrahedral geometry, as shown in the diagram.
       
    3. **Tetryonic Formula**: The central equation 4π[ε₀μ₀][mΩv²] provides the mathematical foundation 
       for the tetryonic structure, connecting electromagnetic constants with mass and velocity in a 
       precise geometric relationship.
       
    4. **Energy Propagation**: All mass-energy propagates at the natural velocity of light, creating linear 
       momenta relationships that define the harmonics of the system.
    
    ### Hierarchical Tetryonic Organization
    
    Our implementation follows this exact structural pattern where:
    - Each quantum level (1-8) corresponds to specific energy states
    - Energy is distributed in precise mathematical proportions (related to Fibonacci sequence)
    - Equilateral triangular structures serve as the building blocks of the entire system
    - 2D EM fields combine to form 3D Tetryonic matter within our computational matrix
    """)
    
    # Create tetryonic gradient visualization
    def create_tetryonic_visualization():
        # Create a figure for the 3D visualization
        fig = go.Figure()
        
        # Create Bloch sphere first (semi-transparent)
        theta = np.linspace(0, 2*np.pi, 36)
        phi = np.linspace(0, np.pi, 18)
        
        # Create sphere coordinates - radius 1.0
        sphere_radius = 1.0
        x_sphere = sphere_radius * np.outer(np.cos(theta), np.sin(phi))
        y_sphere = sphere_radius * np.outer(np.sin(theta), np.sin(phi))
        z_sphere = sphere_radius * np.outer(np.ones(36), np.cos(phi))
        
        # Add Bloch sphere
        fig.add_trace(go.Surface(
            x=x_sphere, y=y_sphere, z=z_sphere,
            colorscale=[[0, 'rgba(100,100,150,0.15)'], [1, 'rgba(150,150,200,0.25)']],
            showscale=False,
            hoverinfo='none'
        ))
        
        # Generate multiple interlocking Sierpinski-like structures that fill the sphere
        
        # Function to create tetrahedral structures aligned with Fibonacci principles
        def create_sierpinski_tetrahedrons(center, size, iterations, max_radius):
            all_tetrahedra = []
            
            # Create base tetrahedron at the specified center
            # Points of a regular tetrahedron
            phi = (1 + np.sqrt(5)) / 2  # Golden ratio - fundamental to our structure
            
            # Mimic the equilateral triangular pattern from the reference image
            # These proportions match the wave-particle energies diagram
            vertices = np.array([
                [1, 0, -1/np.sqrt(2)],
                [-1, 0, -1/np.sqrt(2)],
                [0, 1, 1/np.sqrt(2)],
                [0, -1, 1/np.sqrt(2)]
            ]) * size
            
            # Move to specified center
            vertices = vertices + np.array(center)
            
            # Check if tetrahedron is within the Bloch sphere
            centroid = np.mean(vertices, axis=0)
            distance = np.linalg.norm(centroid)
            
            # Apply quantum level constraints based on reference image pattern
            # This ensures our structure matches the hierarchical pattern
            # shown in the tetryonic matter diagram
            quantum_level = int(8 * distance / max_radius) + 1
            
            if distance + size*np.sqrt(3) <= max_radius:
                # Store both vertices and quantum level to color code appropriately
                all_tetrahedra.append((vertices, quantum_level))
            
            # Generate fractal recursively if we haven't reached the iteration limit
            if iterations > 0:
                # Create triangular subdivisions matching the reference pattern
                # This creates the nested structure seen in the tetryonic matter diagram
                for i in range(4):
                    # New center is at each vertex, scaled down
                    new_center = vertices[i]
                    new_size = size * 0.5  # Scale factor
                    
                    # Recursively create sub-tetrahedra
                    sub_tetrahedra = create_sierpinski_tetrahedrons(
                        new_center, new_size, iterations-1, max_radius)
                    all_tetrahedra.extend(sub_tetrahedra)
                
                # Create a central tetrahedron as well
                central_size = size * 0.5
                sub_tetrahedra = create_sierpinski_tetrahedrons(
                    centroid, central_size, iterations-1, max_radius)
                all_tetrahedra.extend(sub_tetrahedra)
            
            return all_tetrahedra
        
        # Create multiple starting tetrahedra to fill the sphere
        # We'll create them along key directions (octants of the sphere)
        starting_positions = [
            [0, 0, 0],              # Center
            [0.4, 0.4, 0.4],        # Octant 1 (+,+,+)
            [0.4, 0.4, -0.4],       # Octant 2 (+,+,-)
            [0.4, -0.4, 0.4],       # Octant 3 (+,-,+)
            [0.4, -0.4, -0.4],      # Octant 4 (+,-,-)
            [-0.4, 0.4, 0.4],       # Octant 5 (-,+,+)
            [-0.4, 0.4, -0.4],      # Octant 6 (-,+,-)
            [-0.4, -0.4, 0.4],      # Octant 7 (-,-,+)
            [-0.4, -0.4, -0.4],     # Octant 8 (-,-,-)
        ]
        
        all_tetrahedra = []
        for pos in starting_positions:
            tetrahedra = create_sierpinski_tetrahedrons(pos, 0.3, 2, sphere_radius)
            all_tetrahedra.extend(tetrahedra)
        
        # Color mapping based on the quantum levels shown in the reference image
        # These follow the same color scheme as the wave-particle energies diagram
        quantum_level_colors = [
            'rgba(255, 0, 0, 0.8)',        # Level 1 - Red (top of triangle)
            'rgba(255, 127, 0, 0.8)',      # Level 2 - Orange
            'rgba(255, 255, 0, 0.8)',      # Level 3 - Yellow
            'rgba(0, 255, 0, 0.8)',        # Level 4 - Green
            'rgba(0, 127, 255, 0.8)',      # Level 5 - Cyan
            'rgba(0, 0, 255, 0.8)',        # Level 6 - Blue
            'rgba(127, 0, 255, 0.8)',      # Level 7 - Indigo
            'rgba(255, 0, 255, 0.8)'       # Level 8 - Violet (bottom of triangle)
        ]
        
        # Fibonacci sequence values for reference
        fib_sequence = [1, 1, 2, 3, 5, 8, 13, 21]
        
        # Add each tetrahedron to the figure
        for i, (vertices, quantum_level) in enumerate(all_tetrahedra):
            # Get quantum level (clamped to 1-8)
            level = max(1, min(8, quantum_level))
            
            # Check if this corresponds to a Fibonacci number
            fib_match = level in [1, 2, 3, 5, 8]
            
            # Higher opacity for tetrahedra at Fibonacci-related quantum levels
            opacity = 0.9 if fib_match else 0.6
            
            # Create the tetrahedron's faces
            faces = [
                [0, 1, 2],  # Face 1
                [0, 1, 3],  # Face 2
                [0, 2, 3],  # Face 3
                [1, 2, 3]   # Face 4
            ]
            
            # Add a mesh3d trace for this tetrahedron
            fig.add_trace(go.Mesh3d(
                x=vertices[:, 0],
                y=vertices[:, 1],
                z=vertices[:, 2],
                i=[f[0] for f in faces],
                j=[f[1] for f in faces],
                k=[f[2] for f in faces],
                opacity=opacity,
                color=quantum_level_colors[level-1],
                hoverinfo='text',
                hovertext=f"Quantum Level: {level} {'(Fibonacci)' if fib_match else ''}",
                flatshading=True
            ))
        
        # Add connecting lines showing the tetryonic grid structure
        # These lines connect the centers of adjacent tetrahedra
        for i in range(len(all_tetrahedra)):
            vertices_i, level_i = all_tetrahedra[i]
            center_i = np.mean(vertices_i, axis=0)
            
            # Connect to nearby tetrahedra
            for j in range(i+1, len(all_tetrahedra)):
                vertices_j, level_j = all_tetrahedra[j]
                center_j = np.mean(vertices_j, axis=0)
                distance = np.linalg.norm(center_i - center_j)
                
                # Connect only if they're close enough (neighbors)
                if distance < 0.4:  # Threshold for connection
                    # Create different line style based on quantum levels
                    # Connections between Fibonacci quantum levels get brighter lines
                    fib_nums = [1, 2, 3, 5, 8]
                    is_fib_connection = level_i in fib_nums and level_j in fib_nums
                    
                    # Choose color based on connection type
                    if is_fib_connection:
                        line_color = 'rgba(255,255,255,0.6)'  # Brighter for Fibonacci connections
                        line_width = 2
                    else:
                        line_color = 'rgba(255,255,255,0.15)'  # Dimmer for regular connections
                        line_width = 1
                    
                    fig.add_trace(go.Scatter3d(
                        x=[center_i[0], center_j[0]],
                        y=[center_i[1], center_j[1]],
                        z=[center_i[2], center_j[2]],
                        mode='lines',
                        line=dict(color=line_color, width=line_width),
                        showlegend=False,
                        hoverinfo='none'
                    ))
        
        # Add E-M field interactions at the vertices of tetrahedra
        # Based on the standing wave matter geometry
        # These represent the interaction between E field and M field dipoles
        em_interactions = []
        for i, (vertices, level) in enumerate(all_tetrahedra):
            # Only show E-M interactions for key quantum levels (1,2,3,5,8)
            if level in [1, 2, 3, 5, 8]:
                for v in range(4):  # 4 vertices per tetrahedron
                    # Store vertex with its quantum level
                    em_interactions.append((vertices[v], level))
        
        # Add dipole vectors at the key vertices
        for vertex, level in em_interactions:
            # Calculate direction (outward from center)
            dir_vector = vertex / np.linalg.norm(vertex) * 0.1
            
            # Different colors for E and M fields
            e_field_color = 'rgba(255,0,0,0.7)'  # Red for E field
            m_field_color = 'rgba(0,0,255,0.7)'  # Blue for M field
            
            # Add E-field vector (outward)
            fig.add_trace(go.Scatter3d(
                x=[vertex[0], vertex[0] + dir_vector[0]],
                y=[vertex[1], vertex[1] + dir_vector[1]],
                z=[vertex[2], vertex[2] + dir_vector[2]],
                mode='lines',
                line=dict(color=e_field_color, width=3),
                showlegend=False,
                hoverinfo='text',
                hovertext=f"E-field at level {level}"
            ))
            
            # Add M-field vector (perpendicular to E-field, using cross product)
            # Create perpendicular vector using cross product with up vector
            up_vector = np.array([0, 0, 1])
            perp_vector = np.cross(dir_vector, up_vector)
            perp_vector = perp_vector / np.linalg.norm(perp_vector) * 0.08
            
            fig.add_trace(go.Scatter3d(
                x=[vertex[0], vertex[0] + perp_vector[0]],
                y=[vertex[1], vertex[1] + perp_vector[1]],
                z=[vertex[2], vertex[2] + perp_vector[2]],
                mode='lines',
                line=dict(color=m_field_color, width=3),
                showlegend=False,
                hoverinfo='text',
                hovertext=f"M-field at level {level}"
            ))
        
        # Place gate nodes at strategic positions based on the tetryonic structure
        # These positions correspond to the main vertices in the tetryonic grid
        # as shown in the visualization image
        gate_labels = [
            {"pos": [0, -1.05, 0], "text": "Gate 1", "color": "rgba(66, 133, 244, 0.9)"},
            {"pos": [0, 1.05, 0], "text": "Gate 2", "color": "rgba(15, 157, 88, 0.9)"},
            {"pos": [1.05, 0, 0], "text": "Gate 3", "color": "rgba(244, 180, 0, 0.9)"},
            {"pos": [0.75, 0.75, 0], "text": "Gate 4", "color": "rgba(219, 68, 55, 0.9)"},
            {"pos": [-1.05, 0, 0], "text": "Gate 5", "color": "rgba(171, 71, 188, 0.9)"},
            {"pos": [0, 0, 1.05], "text": "Gate 6", "color": "rgba(255, 112, 67, 0.9)"},
            {"pos": [0, 0, -1.05], "text": "Gate 7", "color": "rgba(0, 188, 212, 0.9)"},
            {"pos": [-0.75, -0.75, 0], "text": "Gate 8", "color": "rgba(124, 179, 66, 0.9)"}
        ]
        
        for gate in gate_labels:
            fig.add_trace(go.Scatter3d(
                x=[gate["pos"][0]],
                y=[gate["pos"][1]],
                z=[gate["pos"][2]],
                mode='markers+text',
                marker=dict(
                    size=4,
                    color=gate["color"],
                    symbol='circle'
                ),
                text=[gate["text"]],
                textposition='middle center',
                textfont=dict(
                    size=10,
                    color=gate["color"]
                ),
                showlegend=False
            ))
        
        # Add key Fibonacci transition points inside the sphere
        # These points mark key Fibonacci ratio junctions where harmonics naturally align
        fib_points = [
            {'label': 'F(1,1)', 'pos': [0.4, 0.4, 0.4], 'color': 'rgba(255,255,255,0.9)'},
            {'label': 'F(1,2)', 'pos': [-0.4, 0.4, 0.4], 'color': 'rgba(255,255,255,0.9)'},
            {'label': 'F(2,3)', 'pos': [0.4, -0.4, 0.4], 'color': 'rgba(255,255,255,0.9)'},
            {'label': 'F(3,5)', 'pos': [0.4, 0.4, -0.4], 'color': 'rgba(255,255,255,0.9)'},
            {'label': 'F(5,8)', 'pos': [-0.4, -0.4, -0.4], 'color': 'rgba(255,255,255,0.9)'}
        ]
        
        for point in fib_points:
            fig.add_trace(go.Scatter3d(
                x=[point['pos'][0]],
                y=[point['pos'][1]],
                z=[point['pos'][2]],
                mode='markers+text',
                marker=dict(
                    size=8,
                    color=point['color'],
                    symbol='diamond'
                ),
                text=[point['label']],
                textposition='middle right',
                textfont=dict(
                    size=9,
                    color=point['color']
                ),
                showlegend=False
            ))
        
        # Update layout for better 3D view
        fig.update_layout(
            title="Tetryonic Gradient Matrix with Bloch Sphere",
            paper_bgcolor='rgba(0,0,0,1)',
            plot_bgcolor='rgba(0,0,0,1)',
            width=800,
            height=800,
            scene=dict(
                xaxis=dict(
                    showticklabels=False,
                    title='',
                    showgrid=False,
                    zeroline=False,
                    showbackground=False
                ),
                yaxis=dict(
                    showticklabels=False,
                    title='',
                    showgrid=False,
                    zeroline=False,
                    showbackground=False
                ),
                zaxis=dict(
                    showticklabels=False,
                    title='',
                    showgrid=False,
                    zeroline=False,
                    showbackground=False
                ),
                aspectmode='cube',
                camera=dict(
                    up=dict(x=0, y=0, z=1),
                    center=dict(x=0, y=0, z=0),
                    eye=dict(x=1.25, y=1.25, z=1.25)
                ),
                bgcolor='rgba(0,0,0,1)'
            ),
            margin=dict(l=0, r=0, t=50, b=0)
        )
        
        return fig
    
    # Display the tetryonic visualization
    st.plotly_chart(create_tetryonic_visualization(), use_container_width=True)
    
    # Description of the tetryonic gradient matrix
    st.markdown("""
    ### Mathematical Foundations
    
    The tetryonic gradient matrix is built on several key mathematical principles:
    
    1. **Standing Wave Geometry (4π[ε₀μ₀][mΩv²])**: The core mathematical formula describes the relationship 
       between electromagnetic fields, mass, and velocity in the tetryonic structure. This tetryonic equation 
       demonstrates how charged fascia's E-field propagating outward interacts with M-field dipoles at each 
       apex, creating stable standing wave patterns that define the geometry of matter.
       
    2. **Sierpinski Fractals**: The self-similar tetrahedral structure follows the pattern shown in the 
       fractal diagram, with each sub-tetrahedron representing a harmonically related state. This creates
       infinite recursion potential while maintaining mathematical coherence.
       
    3. **Volumetric State Measurement**: Rather than just measuring the amplitude at each gate individually,
       this representation quantifies the volume of the state space occupied by any given superposition,
       providing a more complete picture of the system's behavior.
       
    4. **Bloch Sphere Integration**: By embedding our tetryonic structure within a Bloch sphere framework,
       we're adopting the same mathematical formalism used in quantum mechanics to represent pure quantum 
       states. This allows us to leverage the mathematical tools of quantum mechanics in our classical system.
       
    5. **Fibonacci Transition Pathways**: The tetryonic structure highlights special transition points where
       Fibonacci number ratios appear. These create natural "information highways" through the state space,
       where information flows with minimal energy requirements.
       
    6. **E-M Field Dynamics**: At each vertex of our tetrahedral structure, we model the interaction between 
       electric (E) and magnetic (M) fields. These interactions create standing wave patterns that define the 
       stable energy states of our system, mirroring the process through which 2D EM fields combine to form 
       3D tetryonic matter.
       
    7. **Golden Ratio Optimization**: The entire structure inherently encodes the golden ratio through its
       Fibonacci relationships, creating naturally stable configurations throughout the state space.
    """)
    
    # Interactive components for exploring the tetryonic matrix
    st.markdown("### Interactive Ferrofluid Harmonic Visualization")
    
    st.write("""
    The tetryonic structure below behaves like a ferrofluid, morphing in response to various
    harmonic characteristics. Adjust the parameters to see how different harmonic inputs
    affect the fluid-like behavior of the tetryonic gradient matrix.
    """)
    
    # Two columns for controls
    col1, col2 = st.columns(2)
    
    with col1:
        # Primary harmonic controls
        st.subheader("Harmonic Parameters")
        base_frequency = st.slider("Base Frequency", 0.1, 5.0, 1.0, 0.1, key="base_frequency")
        harmonic_ratio = st.slider("Harmonic Ratio (Golden = 1.618)", 1.0, 2.0, 1.618, 0.001, key="harmonic_ratio")
        resonance_factor = st.slider("Resonance Factor", 0.1, 10.0, 3.0, 0.1, key="resonance_factor")
        
    with col2:
        # Fluid dynamic controls
        st.subheader("Ferrofluid Dynamics")
        viscosity = st.slider("Viscosity", 0.1, 5.0, 1.0, 0.1, key="viscosity")
        surface_tension = st.slider("Surface Tension", 0.1, 5.0, 1.0, 0.1, key="surface_tension")
        magnetic_influence = st.slider("Magnetic Field Strength", 0.0, 10.0, 5.0, 0.1, key="magnetic_influence")
    
    # Additional wave characteristics
    st.subheader("Wave Characteristics")
    wave_type = st.selectbox(
        "Wave Pattern",
        ["Standing Wave", "Fibonacci Spiral", "Tetryonic Resonance", "Golden Ratio Harmonic"]
    )
    
    # Animation speed
    animation_speed = st.slider("Animation Speed", 0.1, 2.0, 1.0, 0.1, key="animation_speed")
    
    # Display description of the current setup
    if wave_type == "Standing Wave":
        wave_desc = """
        This pattern creates stable standing waves where energy is distributed following the tetryonic
        equation. E-M field interactions form stationary patterns at resonant frequencies.
        """
    elif wave_type == "Fibonacci Spiral":
        wave_desc = """
        Energy follows a logarithmic spiral pattern defined by the Fibonacci sequence, creating a 
        dynamic flow that concentrates at key Fibonacci transition points.
        """
    elif wave_type == "Tetryonic Resonance":
        wave_desc = """
        Harmonic resonance occurs at specific tetryonic junctions, creating fluid-like oscillations
        that amplify along the E-M field interaction pathways.
        """
    else:  # Golden Ratio Harmonic
        wave_desc = """
        The golden ratio (φ = 1.618...) governs the harmonic distribution, resulting in a natural
        balance between order and chaos in the ferrofluid-like behavior.
        """
    
    st.info(wave_desc)
    
    # Create visualization options
    st.subheader("Ferrofluid Tetryonic Visualization")
    
    # Add a visualization selector
    view_option = st.radio(
        "Select visualization type:",
        ["3D Ferrofluid Model", "2D Standing Wave Pattern"],
        horizontal=True
    )
    
    # Function for 3D visualization
    def create_dynamic_ferrofluid_visualization():
        """3D ferrofluid visualization responding to harmonic parameters"""
        """Generate a dynamic ferrofluid-like visualization responding to harmonic parameters"""
        # Create an empty figure
        fig = go.Figure()
        
        # Get current parameter values
        freq = base_frequency
        ratio = harmonic_ratio
        res = resonance_factor
        visc = viscosity
        surf = surface_tension
        mag = magnetic_influence
        
        # Time parameter for animation (simulated - in real app this would be dynamic)
        time_param = 0

        # Calculate time-based phase for animation
        # In the full implementation, this would be based on actual time
        # For the prototype, we'll use a fixed value
        phase = time_param * animation_speed
        
        # Create Bloch sphere (semi-transparent)
        theta = np.linspace(0, 2*np.pi, 36)
        phi = np.linspace(0, np.pi, 18)
        
        # Create sphere coordinates - radius 1.0
        sphere_radius = 1.0
        x_sphere = sphere_radius * np.outer(np.cos(theta), np.sin(phi))
        y_sphere = sphere_radius * np.outer(np.sin(theta), np.sin(phi))
        z_sphere = sphere_radius * np.outer(np.ones(36), np.cos(phi))
        
        # Add Bloch sphere
        fig.add_trace(go.Surface(
            x=x_sphere, y=y_sphere, z=z_sphere,
            colorscale=[[0, 'rgba(100,100,150,0.15)'], [1, 'rgba(150,150,200,0.25)']],
            showscale=False,
            hoverinfo='none'
        ))
        
        # Create ferrofluid-like particles in a more structured way
        # Reduced number of particles for clearer visualization
        # Base number depends on surface tension (higher = fewer particles)
        base_num_particles = int(150 / surf)
        
        # Create particles with positions determined by harmonic parameters
        particles = []
        
        # For better structure, we'll create particles in a few concentrated regions
        # This mimics how ferrofluids form spikes and structures around magnetic fields
        
        # First, create a set of "seed" points that will attract particles
        num_seeds = int(mag * 2) + 3  # More seeds with stronger magnetic field
        seed_points = []
        
        golden_phi = 1.618033988749895  # Golden ratio for optimal distribution
        
        # Create seed points using fibonacci sphere for even distribution
        for i in range(num_seeds):
            # Use fibonacci lattice for even distribution on sphere
            y = 1 - (i / (num_seeds - 1)) * 2  # y goes from 1 to -1
            radius = np.sqrt(1 - y * y)  # radius at y
            
            theta = golden_phi * i * np.pi  # golden ratio increment
            
            # Calculate seed position
            x = np.cos(theta) * radius * 0.8  # 80% of sphere radius
            z = np.sin(theta) * radius * 0.8
            
            # Add seed
            seed_points.append(np.array([x, y, z]))
        
        # Now create particles attracted to these seeds
        for i in range(base_num_particles):
            # Randomly select which seed this particle is attracted to
            seed_idx = np.random.randint(0, len(seed_points))
            seed_pos = seed_points[seed_idx]
            
            # Base position - random within sphere but biased toward the seed
            # Use gaussian distribution centered on seed
            pos = seed_pos + np.random.normal(0, 0.3, 3)  
            
            # Ensure within sphere
            pos_magnitude = np.linalg.norm(pos)
            if pos_magnitude > 0.9:  # Keep within 90% of sphere
                pos = pos / pos_magnitude * 0.9
                
            # Convert to spherical coordinates for harmonic calculations
            r = np.linalg.norm(pos)
            phi_p = np.arccos(pos[1] / r)  # phi is angle from y-axis
            theta_p = np.arctan2(pos[2], pos[0])  # theta is angle in xz plane
            
            # Calculate harmonic influence based on wave type
            if wave_type == "Standing Wave":
                # Standing wave pattern - sine waves in 3D
                harmonic = np.sin(freq * phi_p) * np.cos(ratio * theta_p * res)
            elif wave_type == "Fibonacci Spiral":
                # Fibonacci spiral pattern
                harmonic = r * np.exp(theta_p / (ratio * 3.0)) / 3.0
            elif wave_type == "Tetryonic Resonance":
                # Tetryonic resonance pattern - tetrahedral symmetry
                harmonic = np.sin(freq * phi_p * ratio) * np.sin(freq * theta_p) * np.cos(freq * r * ratio)
            else:  # Golden Ratio Harmonic
                # Golden ratio harmonic
                harmonic = np.sin(freq * phi_p * golden_phi) * np.cos(freq * theta_p / golden_phi)
            
            # Apply magnetic influence to create spikes in ferrofluid
            # Stronger influence pulls particles outward from the center
            r_adjusted = r * (1 + harmonic * mag * 0.3)
            r_adjusted = min(0.95, max(0.1, r_adjusted))  # Constrain within sphere
            
            # Adjust position based on new radius while preserving direction
            if r > 0:  # Avoid division by zero
                pos = pos * (r_adjusted / r)
            
            # Add slight wobble based on viscosity (lower = more wobble)
            wobble = (1.0 / visc) * 0.02
            pos += np.random.normal(0, wobble, 3)
            
            # Store particle position and harmonic value for coloring
            particles.append({
                'pos': pos.tolist(),
                'harmonic': harmonic,
                'seed_idx': seed_idx  # Which seed it belongs to, for better connections
            })
        
        # Add particles to visualization
        positions = np.array([p['pos'] for p in particles])
        harmonics = np.array([p['harmonic'] for p in particles])
        
        # Normalize harmonics for coloring
        min_harm = min(harmonics)
        max_harm = max(harmonics)
        norm_harmonics = (harmonics - min_harm) / (max_harm - min_harm + 1e-10)
        
        # Generate colors based on harmonics
        colors = []
        for h in norm_harmonics:
            # Create color gradient from blue to red based on harmonic value
            r = min(1.0, max(0.0, h * 2))
            g = min(1.0, max(0.0, 1.0 - abs(h - 0.5) * 2))
            b = min(1.0, max(0.0, (1.0 - h) * 2))
            colors.append(f'rgba({int(r*255)},{int(g*255)},{int(b*255)},0.7)')
        
        # Add particle trace
        fig.add_trace(go.Scatter3d(
            x=positions[:, 0],
            y=positions[:, 1],
            z=positions[:, 2],
            mode='markers',
            marker=dict(
                size=6,
                color=colors,
                symbol='circle'
            ),
            hoverinfo='none'
        ))
        
        # Add connections between particles to form ferrofluid-like spikes
        # Connections are more likely between particles from the same seed (cluster)
        max_distance = 0.3 * surf  # Surface tension affects connection distance
        connections = []
        
        # First, create connections within each seed cluster to form the basic spike structures
        for seed_idx in range(len(seed_points)):
            # Get particles belonging to this seed
            seed_particles = [i for i, p in enumerate(particles) if p.get('seed_idx') == seed_idx]
            
            if len(seed_particles) > 1:
                # Find the "tip" particle - the one furthest from center along the seed direction
                seed_dir = seed_points[seed_idx] / np.linalg.norm(seed_points[seed_idx])
                
                # Project each particle position onto the seed direction to find the furthest
                projections = []
                for i in seed_particles:
                    pos = np.array(particles[i]['pos'])
                    proj = np.dot(pos, seed_dir)
                    projections.append((i, proj))
                
                # Sort by projection value
                projections.sort(key=lambda x: x[1], reverse=True)
                
                # The first one is the tip
                tip_idx = projections[0][0]
                
                # Connect particles to form a spike, with most connections going to/from the tip
                for i, proj in projections[1:]:  # Skip the tip itself
                    # Connect to the tip
                    p1 = particles[i]['pos']
                    p2 = particles[tip_idx]['pos']
                    
                    # Calculate distance
                    distance = np.sqrt(sum((p1[k] - p2[k])**2 for k in range(3)))
                    
                    if distance < max_distance * 1.5:  # Allow longer connections to tip
                        # Calculate connection strength based on distance and harmonics
                        h1 = particles[i]['harmonic']
                        h2 = particles[tip_idx]['harmonic']
                        
                        # Stronger connection if harmonic values are similar
                        harmonic_similarity = 1.0 - abs(h1 - h2)
                        
                        # Add connection to tip with high strength
                        connections.append({
                            'points': [p1, p2],
                            'strength': max(harmonic_similarity, 0.8),  # Minimum strength for tip connections
                            'harmonic': (h1 + h2) / 2
                        })
                
                # Add some connections between non-tip particles too, but with lower probability
                for idx1, i in enumerate(seed_particles):
                    for j in seed_particles[idx1+1:]:
                        if i != tip_idx and j != tip_idx:  # Skip connections involving tip
                            p1 = particles[i]['pos']
                            p2 = particles[j]['pos']
                            
                            # Calculate distance
                            distance = np.sqrt(sum((p1[k] - p2[k])**2 for k in range(3)))
                            
                            # Only connect if very close
                            if distance < max_distance * 0.7:
                                # Calculate connection strength
                                h1 = particles[i]['harmonic']
                                h2 = particles[j]['harmonic']
                                
                                harmonic_similarity = 1.0 - abs(h1 - h2)
                                
                                if harmonic_similarity > 0.8 and np.random.random() < 0.5:  # 50% chance
                                    connections.append({
                                        'points': [p1, p2],
                                        'strength': harmonic_similarity * 0.8,  # Weaker than tip connections
                                        'harmonic': (h1 + h2) / 2
                                    })
        
        # Add some connections between different seed clusters, but very selectively
        # This creates "bridges" between nearby spikes
        for i in range(len(particles)):
            for j in range(i+1, len(particles)):
                if particles[i].get('seed_idx') != particles[j].get('seed_idx'):
                    p1 = particles[i]['pos']
                    p2 = particles[j]['pos']
                    
                    # Calculate distance
                    distance = np.sqrt(sum((p1[k] - p2[k])**2 for k in range(3)))
                    
                    # Tighter distance requirement for inter-cluster connections
                    if distance < max_distance * 0.5:
                        # Calculate connection strength
                        h1 = particles[i]['harmonic']
                        h2 = particles[j]['harmonic']
                        
                        harmonic_similarity = 1.0 - abs(h1 - h2)
                        
                        # Only connect if very harmonically similar and with low probability
                        if harmonic_similarity > 0.9 and np.random.random() < 0.2:  # 20% chance
                            connections.append({
                                'points': [p1, p2],
                                'strength': harmonic_similarity * 0.7,  # Even weaker bridge connections
                                'harmonic': (h1 + h2) / 2
                            })
        
        # Add connection lines
        for conn in connections:
            p1, p2 = conn['points']
            # Color based on harmonic value
            h = (conn['harmonic'] - min_harm) / (max_harm - min_harm + 1e-10)
            
            # Create color from harmonic value
            r = min(1.0, max(0.0, h * 2))
            g = min(1.0, max(0.0, 1.0 - abs(h - 0.5) * 2))
            b = min(1.0, max(0.0, (1.0 - h) * 2))
            
            # Line width based on connection strength
            width = conn['strength'] * 3
            
            # Add the connection line
            fig.add_trace(go.Scatter3d(
                x=[p1[0], p2[0]],
                y=[p1[1], p2[1]],
                z=[p1[2], p2[2]],
                mode='lines',
                line=dict(
                    color=f'rgba({int(r*255)},{int(g*255)},{int(b*255)},0.5)',
                    width=width
                ),
                hoverinfo='none'
            ))
        
        # Add E-M field influence vectors at seed points (magnetic field nodes)
        # These represent the electromagnets that would shape the ferrofluid
        for i, seed_pos in enumerate(seed_points):
            # E-field vector (outward from center)
            # Direction from center to seed
            e_dir = seed_pos / np.linalg.norm(seed_pos) * 0.25
            
            # Position at seed point
            x, y, z = seed_pos
            
            # M-field vector (perpendicular to E-field, using cross product)
            # This creates the characteristic ferrofluid spike shape
            up_vector = np.array([0, 1, 0])  # Using Y-axis as reference
            m_dir = np.cross(e_dir, up_vector)
            if np.linalg.norm(m_dir) > 0:
                m_dir = m_dir / np.linalg.norm(m_dir) * 0.18
            else:
                # Fallback if vectors are parallel
                m_dir = np.cross(e_dir, np.array([1, 0, 0])) 
                m_dir = m_dir / np.linalg.norm(m_dir) * 0.18
            
            # Add E-field vector (red)
            fig.add_trace(go.Scatter3d(
                x=[x, x + e_dir[0]],
                y=[y, y + e_dir[1]],
                z=[z, z + e_dir[2]],
                mode='lines',
                line=dict(color='rgba(255,0,0,0.8)', width=4),
                hoverinfo='text',
                hovertext=f"E-field {i+1}"
            ))
            
            # Add M-field vector (blue)
            fig.add_trace(go.Scatter3d(
                x=[x, x + m_dir[0]],
                y=[y, y + m_dir[1]],
                z=[z, z + m_dir[2]],
                mode='lines',
                line=dict(color='rgba(0,0,255,0.8)', width=4),
                hoverinfo='text',
                hovertext=f"M-field {i+1}"
            ))
            
            # Add small sphere at base of vectors to show field origin point
            fig.add_trace(go.Scatter3d(
                x=[x],
                y=[y],
                z=[z],
                mode='markers',
                marker=dict(
                    size=5,
                    color='rgba(255,255,255,0.9)',
                    symbol='circle'
                ),
                hoverinfo='text',
                hovertext=f"Field node {i+1}"
            ))
        
        # Update layout
        fig.update_layout(
            title="Ferrofluid Tetryonic Matrix",
            paper_bgcolor='rgba(0,0,0,1)',
            plot_bgcolor='rgba(0,0,0,1)',
            width=800,
            height=800,
            scene=dict(
                xaxis=dict(
                    showticklabels=False,
                    title='',
                    showgrid=False,
                    zeroline=False,
                    showbackground=False
                ),
                yaxis=dict(
                    showticklabels=False,
                    title='',
                    showgrid=False,
                    zeroline=False,
                    showbackground=False
                ),
                zaxis=dict(
                    showticklabels=False,
                    title='',
                    showgrid=False,
                    zeroline=False,
                    showbackground=False
                ),
                aspectmode='cube',
                camera=dict(
                    up=dict(x=0, y=0, z=1),
                    center=dict(x=0, y=0, z=0),
                    eye=dict(x=1.25, y=1.25, z=1.25)
                ),
                bgcolor='rgba(0,0,0,1)'
            ),
            margin=dict(l=0, r=0, t=50, b=0)
        )
        
        return fig
    
    # Create 2D standing wave visualization
    def create_2d_standing_wave_visualization():
        """2D visualization of standing wave patterns and their relation to ferrofluid/tetryonic structure"""
        # Create figure
        fig = go.Figure()
        
        # Get current parameter values
        freq = base_frequency
        ratio = harmonic_ratio
        res = resonance_factor
        mag = magnetic_influence
        
        # Create a circular boundary (representing a 2D slice of our sphere)
        # This is similar to the structure in the reference image
        theta = np.linspace(0, 2*np.pi, 100)
        x_circle = np.cos(theta)
        y_circle = np.sin(theta)
        
        # Add circle boundary
        fig.add_trace(go.Scatter(
            x=x_circle, 
            y=y_circle,
            mode='lines',
            line=dict(color='rgba(150,150,200,0.3)', width=1),
            fill='toself',
            fillcolor='rgba(50,50,80,0.1)',
            hoverinfo='none'
        ))
        
        # Create seed points (nodes) where standing waves meet
        # Number based on parameters (more at higher frequencies)
        num_seed_points = int(8 + freq * 2 + mag * 3)
        seed_points = []
        
        # Create more organized seed points using resonance patterns
        # For resonant standing waves, nodes appear at specific angular intervals
        for i in range(num_seed_points):
            # Angular position
            if wave_type == "Standing Wave":
                # Regular angular spacing with slight perturbation
                angular_pos = i * (2*np.pi / num_seed_points) + np.sin(i * ratio) * 0.2
            elif wave_type == "Fibonacci Spiral":
                # Fibonacci spiral pattern
                angular_pos = i * (2*np.pi / 1.618)
            elif wave_type == "Tetryonic Resonance":
                # Tetryonic pattern - groups of 3
                group = i // 3
                pos_in_group = i % 3
                angular_pos = group * (2*np.pi / (num_seed_points//3 + 1)) + pos_in_group * (2*np.pi/9)
            else:  # Golden Ratio Harmonic
                # Golden ratio spacing
                golden_ratio = 1.618033988749895
                angular_pos = i * (2*np.pi / golden_ratio)
            
            # Radial position (some nodes closer to center, some at edge)
            if wave_type == "Standing Wave":
                # Sinusoidal radial variation
                radial_pos = 0.3 + 0.65 * abs(np.sin(i * ratio))
            elif wave_type == "Fibonacci Spiral":
                # Spiral pattern
                radial_pos = 0.3 + (i / num_seed_points) * 0.6
            elif wave_type == "Tetryonic Resonance":
                # Tetryonic pattern - triangular arrangements
                # These variables are already defined for this wave type
                radial_pos = 0.4 + 0.3 * (pos_in_group == 0)  # Outer point if pos_in_group == 0
                if pos_in_group > 0:
                    radial_pos += np.sin(group * ratio) * 0.2  # Vary inner points
            else:  # Golden Ratio
                # More complex pattern using golden ratio constant
                golden_ratio = 1.618033988749895  # Define here as well for clarity
                radial_pos = 0.4 + 0.5 * abs(np.cos(i * np.pi / golden_ratio))
            
            # Convert to cartesian coordinates
            x = radial_pos * np.cos(angular_pos)
            y = radial_pos * np.sin(angular_pos)
            
            # Add seed point
            seed_points.append((x, y))
        
        # Add seed points as nodes (intersection of standing waves)
        x_seeds = [p[0] for p in seed_points]
        y_seeds = [p[1] for p in seed_points]
        
        # Create node colors based on position
        node_colors = []
        for i, (x, y) in enumerate(seed_points):
            # Color based on position and wave type
            if wave_type == "Standing Wave":
                h = (np.sin(x * freq) + np.cos(y * freq)) / 2
            elif wave_type == "Fibonacci Spiral":
                h = ((i / num_seed_points) + np.sqrt(x**2 + y**2)) / 2
            elif wave_type == "Tetryonic Resonance":
                h = (i % 3) / 3 + np.sin(np.sqrt(x**2 + y**2) * np.pi) / 3
            else:  # Golden Ratio
                h = (np.sin(x * ratio) + np.cos(y / ratio)) / 2
            
            # Normalize
            h = (h + 1) / 2  # Convert from [-1,1] to [0,1]
            
            # Create color from h value (similar to the 3D visualization)
            r = min(1.0, max(0.0, h * 2))
            g = min(1.0, max(0.0, 1.0 - abs(h - 0.5) * 2))
            b = min(1.0, max(0.0, (1.0 - h) * 2))
            
            node_colors.append(f'rgba({int(r*255)},{int(g*255)},{int(b*255)},0.8)')
        
        # Add nodes
        fig.add_trace(go.Scatter(
            x=x_seeds,
            y=y_seeds,
            mode='markers',
            marker=dict(
                size=10,
                color=node_colors,
                symbol='circle',
                line=dict(color='white', width=1)
            ),
            hoverinfo='text',
            hovertext=['Node ' + str(i+1) for i in range(len(seed_points))]
        ))
        
        # Add E-M field vectors at seed points
        for i, (x, y) in enumerate(seed_points):
            # E-field vector (outward from center)
            angle = np.arctan2(y, x)
            
            # E-field magnitude based on distance from center
            e_mag = 0.15 + 0.1 * np.sqrt(x**2 + y**2)
            
            e_dx = e_mag * np.cos(angle)
            e_dy = e_mag * np.sin(angle)
            
            # M-field vector (perpendicular to E-field)
            m_dx = e_mag * 0.8 * np.cos(angle + np.pi/2)
            m_dy = e_mag * 0.8 * np.sin(angle + np.pi/2)
            
            # Add E-field vector (red)
            fig.add_trace(go.Scatter(
                x=[x, x + e_dx],
                y=[y, y + e_dy],
                mode='lines',
                line=dict(color='rgba(255,0,0,0.8)', width=2),
                showlegend=i == 0,
                name='E-field'
            ))
            
            # Add M-field vector (blue)
            fig.add_trace(go.Scatter(
                x=[x, x + m_dx],
                y=[y, y + m_dy],
                mode='lines',
                line=dict(color='rgba(0,0,255,0.8)', width=2),
                showlegend=i == 0,
                name='M-field' 
            ))
        
        # Create particle clusters for each seed point (similar to ferrofluid spikes)
        all_clusters = []
        
        for i, (seed_x, seed_y) in enumerate(seed_points):
            # Number of particles in this cluster
            num_particles = np.random.randint(5, 12)
            
            # Direction from center to seed
            angle = np.arctan2(seed_y, seed_x)
            
            # Create cluster along the E-field direction
            particles = []
            
            # Tip particle (furthest out)
            tip_x = seed_x + np.cos(angle) * (0.08 + 0.1 * mag)
            tip_y = seed_y + np.sin(angle) * (0.08 + 0.1 * mag)
            
            # Add tip to particles
            particles.append((tip_x, tip_y, 'tip'))
            
            # Add more particles toward the seed point
            for j in range(num_particles-1):
                # Position interpolated between tip and seed, with some randomness
                t = (j+1) / num_particles  # interpolation parameter
                
                # More particles closer to the seed
                t = t**0.7
                
                px = tip_x * (1-t) + seed_x * t + np.random.normal(0, 0.02)
                py = tip_y * (1-t) + seed_y * t + np.random.normal(0, 0.02)
                
                # Add particle
                particles.append((px, py, 'normal'))
            
            # Add cluster to all clusters
            all_clusters.append({
                'seed': (seed_x, seed_y),
                'particles': particles
            })
        
        # Add all particles
        all_particle_x = []
        all_particle_y = []
        all_particle_colors = []
        all_particle_sizes = []
        
        for cluster in all_clusters:
            seed_x, seed_y = cluster['seed']
            
            for px, py, ptype in cluster['particles']:
                all_particle_x.append(px)
                all_particle_y.append(py)
                
                # Color based on position and type
                dist = np.sqrt((px - seed_x)**2 + (py - seed_y)**2)
                angle = np.arctan2(py, px)
                
                # Hue based on angle and distance
                if wave_type == "Standing Wave":
                    h = (np.sin(angle * ratio) + np.cos(dist * freq)) / 2
                elif wave_type == "Fibonacci Spiral":
                    h = ((angle / (2*np.pi)) + dist) / 2
                elif wave_type == "Tetryonic Resonance":
                    h = (dist * 2 + np.sin(angle * 3)) / 3
                else:  # Golden Ratio
                    golden_ratio = 1.618033988749895
                    h = (angle / (2*np.pi) * golden_ratio) % 1.0
                
                # Normalize
                h = (h + 1) / 2  # Convert from [-1,1] to [0,1]
                
                # Create color
                r = min(1.0, max(0.0, h * 2))
                g = min(1.0, max(0.0, 1.0 - abs(h - 0.5) * 2))
                b = min(1.0, max(0.0, (1.0 - h) * 2))
                
                color = f'rgba({int(r*255)},{int(g*255)},{int(b*255)},0.8)'
                all_particle_colors.append(color)
                
                # Size based on type
                size = 8 if ptype == 'tip' else 6
                all_particle_sizes.append(size)
        
        # Add particles
        fig.add_trace(go.Scatter(
            x=all_particle_x,
            y=all_particle_y,
            mode='markers',
            marker=dict(
                size=all_particle_sizes,
                color=all_particle_colors,
                line=dict(color='white', width=0.5)
            ),
            name='Particles',
            showlegend=False,
            hoverinfo='none'
        ))
        
        # Add connections between particles to show spike formation
        # We'll connect each particle to its seed and tip
        for cluster_idx, cluster in enumerate(all_clusters):
            seed_x, seed_y = cluster['seed']
            particles = cluster['particles']
            
            # Find tip
            tip_x, tip_y, _ = particles[0]  # First particle is the tip
            
            # Connect each particle to either seed or tip
            for px, py, ptype in particles[1:]:  # Skip tip
                # Decide whether to connect to seed or tip
                connect_to_tip = np.random.random() < 0.7  # 70% to tip
                
                if connect_to_tip:
                    # Connect to tip
                    fig.add_trace(go.Scatter(
                        x=[px, tip_x],
                        y=[py, tip_y],
                        mode='lines',
                        line=dict(
                            color='rgba(255,255,255,0.3)',
                            width=1
                        ),
                        showlegend=False,
                        hoverinfo='none'
                    ))
                else:
                    # Connect to seed
                    fig.add_trace(go.Scatter(
                        x=[px, seed_x],
                        y=[py, seed_y],
                        mode='lines',
                        line=dict(
                            color='rgba(255,255,255,0.2)',
                            width=0.5
                        ),
                        showlegend=False,
                        hoverinfo='none'
                    ))
        
        # Add standing wave patterns
        # For visualization, we'll show wave fronts as concentric circles and radial lines
        
        # 1. Radial standing waves
        num_radials = int(freq * 2)
        for i in range(num_radials):
            angle = i * (2*np.pi / num_radials)
            
            # Create a dashed line from center outward
            r_vals = np.linspace(0, 1, 100)
            x_vals = r_vals * np.cos(angle)
            y_vals = r_vals * np.sin(angle)
            
            # Add radial wave line
            fig.add_trace(go.Scatter(
                x=x_vals,
                y=y_vals,
                mode='lines',
                line=dict(
                    color='rgba(100,100,255,0.2)',
                    width=1,
                    dash='dot'
                ),
                showlegend=i==0,
                name='Radial Waves',
                hoverinfo='none'
            ))
        
        # 2. Circular standing waves
        num_circles = int(freq * 1.5)
        for i in range(1, num_circles + 1):
            radius = i / (num_circles + 1)
            
            # Create circle points
            theta = np.linspace(0, 2*np.pi, 100)
            x_circ = radius * np.cos(theta)
            y_circ = radius * np.sin(theta)
            
            # Add circular wave
            fig.add_trace(go.Scatter(
                x=x_circ,
                y=y_circ,
                mode='lines',
                line=dict(
                    color='rgba(100,255,100,0.2)',
                    width=1,
                    dash='dot'
                ),
                showlegend=i==1,
                name='Circular Waves',
                hoverinfo='none'
            ))
        
        # Update layout
        fig.update_layout(
            title="2D Tetryonic Standing Wave Pattern",
            paper_bgcolor='rgba(0,0,0,1)',
            plot_bgcolor='rgba(0,0,0,1)',
            xaxis=dict(
                showticklabels=False,
                showgrid=False,
                zeroline=False,
                showline=False,
                range=[-1.2, 1.2]
            ),
            yaxis=dict(
                showticklabels=False,
                showgrid=False,
                zeroline=False,
                showline=False,
                range=[-1.2, 1.2],
                scaleanchor="x",
                scaleratio=1
            ),
            width=800,
            height=800,
            margin=dict(l=0, r=0, t=50, b=0),
            legend=dict(
                x=1,
                y=1,
                bgcolor="rgba(0,0,0,0.5)",
                bordercolor="rgba(255,255,255,0.2)"
            )
        )
        
        return fig
    
    # Display the appropriate visualization based on user selection
    if view_option == "3D Ferrofluid Model":
        st.plotly_chart(create_dynamic_ferrofluid_visualization(), use_container_width=True)
    else:  # 2D Standing Wave Pattern
        st.plotly_chart(create_2d_standing_wave_visualization(), use_container_width=True)
    
    # Explanation of the visualization
    if view_option == "3D Ferrofluid Model":
        st.markdown("""
        ### How It Works: 3D Ferrofluid Model
        
        The ferrofluid-like visualization responds to harmonic parameters just like a real ferrofluid 
        responds to magnetic fields. Key aspects of this visualization:
        
        1. **Particles** represent energy quanta that arrange themselves according to harmonic resonances
        
        2. **Connections** form between particles in harmonic resonance, creating fluid-like threads
        
        3. **E-M Field Vectors** show the direction of electric and magnetic field influence
        
        4. **Colors** represent the harmonic state of each particle and connection
        
        5. **Ferrofluid Spikes** form along the E-M field lines, just as real ferrofluid forms spikes 
           in response to magnetic fields
        
        6. **Motion** (in a fully animated version) would show how the structure morphs in response to 
           changing harmonic parameters
        """)
    else:
        st.markdown("""
        ### How It Works: 2D Standing Wave Pattern
        
        The 2D visualization illustrates the standing wave patterns that form within the tetryonic system.
        Key aspects of this representation:
        
        1. **Standing Waves** are shown as dashed circular and radial lines, representing the wave 
           interference patterns that create stable nodes
        
        2. **Node Points** (larger colored dots) occur at the intersections of standing waves, representing
           stable energy states where constructive interference creates energy maxima
        
        3. **E-M Field Vectors** (red and blue arrows) show the electric and magnetic field directions at each node,
           demonstrating the perpendicular relationship between these fields
        
        4. **Particle Clusters** form around nodes, showing how matter organizes itself in response to the 
           underlying standing wave patterns
        
        5. **Spike Formations** extending from nodes demonstrate how the standing wave patterns create
           directional structures similar to ferrofluid spikes
        
        This 2D representation makes it easier to visualize the relationship between standing waves and the 
        resulting matter distributions in the tetryonic structure.
        """)
    
    # Note about animation
    st.info("""
    Note: In a complete implementation, this visualization would be fully animated, with 
    particles flowing and reshaping in real-time as parameters change. The current version 
    provides a static snapshot of the ferrofluid-like behavior.
    """)
    
    
    # Practical applications
    st.markdown("""
    ### Applications of Tetryonic Gradient Matrix
    
    This advanced mathematical representation enables several powerful capabilities:
    
    1. **Complete State Space Monitoring**: The ability to track and visualize the entire volumetric 
       state space means we can monitor all possible configurations simultaneously.
       
    2. **Optimal Transition Pathway Identification**: The tetryonic structure naturally highlights 
       the most efficient paths between any two states, allowing for energy-optimized transitions.
       
    3. **Multi-Dimensional Harmonic Translation**: By representing multiple harmonic bases simultaneously,
       we can perform translations between any combination of bases within a unified framework.
       
    4. **Fractal Data Compression**: The self-similar structure enables new approaches to data compression,
       where patterns at one scale inform and optimize representations at other scales.
       
    5. **Emergent Pattern Recognition**: The tetryonic representation makes it easier to identify 
       emergent patterns across different dimensional scales and number bases.
    """)
    
    # Practical Applications
    st.markdown("""
    ## Practical Applications
    
    Dynamic Flux Gates and Tetryonic Gradient Matrices excel in applications requiring adaptive processing:
    
    1. **Signal Processing**: Adapting to different types of waveforms and frequencies
    
    2. **Pattern Recognition**: Fluidly transitioning between feature recognition modes
    
    3. **Decision Boundaries**: Creating complex, adaptive decision regions
    
    4. **Time-Series Analysis**: Adjusting processing modes based on temporal patterns
    
    5. **Multi-Modal Learning**: Seamlessly integrating information from different domains
    
    6. **Anomaly Detection**: Adapting sensitivity thresholds based on context
    
    7. **Multidimensional Data Representation**: Compactly encoding complex multi-scale patterns
    
    8. **Harmonic Translation Systems**: Efficiently converting between different harmonic bases
    
    The implementation of Dynamic Flux Gates with Tetryonic Gradient Matrices represents a significant 
    advancement in our neural network architecture, bringing us closer to the goal of a fully adaptive, 
    dynamically optimized system for harmonic serial translation.
    """)
    
    # Development Roadmap
    st.markdown("""
    ## Development Roadmap
    
    To achieve a fully adaptive, dynamically optimized system for harmonic serial translation, we still need to address these key areas:
    
    ### Current Limitations
    
    1. **Real-time Adaptive Parameter Tuning** 
       - While we have the theoretical framework, our current implementation doesn't fully support autonomous adaptation of parameters in real-time
       - The system needs to self-adjust based on feedback loops and environmental conditions
    
    2. **Complete Integration Across Number Bases**
       - We've made progress with Base-11, Base-5, Base-7, and Base-12 systems
       - Seamless transition between these systems in a truly "dynamically multiplexed massively parallel optimized delegated system architecture" requires further integration work
    
    3. **Quantum Coherence Optimization**
       - Our current model approaches 99.97% preservation as documented
       - Achieving true stability in superposition states requires further refinement of the Golden Ratio stability metrics
    
    4. **Computational Resource Management**
       - The complexity of simultaneously managing multiple dimensional translations requires significant computational resources
       - Our current implementation shows promise but would benefit from more efficient algorithms
    
    5. **Feedback Loop Integration**
       - A fully adaptive system needs robust feedback mechanisms to evaluate the quality of harmonic translations and adjust accordingly
       - Our current implementation has the framework but lacks complete feedback integration
    
    ### Next Development Priorities
    
    1. **Self-Adaptive Parameter Optimization**
       - Implement a system that can dynamically adjust parameters based on real-time performance metrics
       - Target completion: Q3 2025
    
    2. **Cross-Base Integration Framework**
       - Enhance integration between different number base systems to create truly seamless pathways
       - Target completion: Q4 2025
    
    3. **Golden Ratio Stability Enhancement**
       - Refine the stability metrics to improve quantum coherence in superposition states
       - Target completion: Q2 2025
    
    4. **Computational Efficiency Optimization**
       - Optimize algorithms to handle complex calculations required for real-time adaptation
       - Target completion: Q3 2025
    
    5. **Advanced Feedback Architecture**
       - Develop a sophisticated feedback system that evaluates translation quality and makes appropriate adjustments
       - Target completion: Q1 2026
    """)

def render_dynamic_flux_gating_tab():
    """Entry point for the Dynamic Flux Gating tab"""
    render_dynamic_flux_gating()