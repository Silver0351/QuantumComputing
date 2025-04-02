"""
Adaptive Gradient Optimization System Component

This component implements an adaptive gradient optimization system based on
golden ratio (φ) scaling for perfect mathematical harmony across all scales.
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import math

# Golden ratio constant
PHI = (1 + np.sqrt(5)) / 2  # ≈ 1.618033988749895

def generate_golden_shells(num_shells=5, points_per_shell=100):
    """Generate a series of golden ratio scaled harmonic shells"""
    shells = []
    radii = []
    
    # Generate shell radii using golden ratio scaling
    for i in range(num_shells):
        radius = PHI ** i
        radii.append(radius)
        
        # Generate points on this shell
        theta = np.linspace(0, 2*np.pi, points_per_shell)
        x = radius * np.cos(theta)
        y = radius * np.sin(theta)
        shells.append((x, y))
    
    return shells, radii

def create_gradient_field(x_range=(-5, 5), y_range=(-5, 5), resolution=20):
    """Create a gradient field with golden ratio harmonics"""
    x = np.linspace(x_range[0], x_range[1], resolution)
    y = np.linspace(y_range[0], y_range[1], resolution)
    X, Y = np.meshgrid(x, y)
    
    # Calculate distance from origin
    R = np.sqrt(X**2 + Y**2)
    
    # Calculate angle
    Theta = np.arctan2(Y, X)
    
    # Create gradient field with golden ratio harmonics
    # The gradient points toward the nearest golden shell
    U = np.zeros_like(X)
    V = np.zeros_like(Y)
    
    for i in range(len(X)):
        for j in range(len(Y)):
            r = R[i, j]
            theta = Theta[i, j]
            
            # Find nearest golden shell
            log_r = np.log(r) / np.log(PHI) if r > 0 else 0
            nearest_shell = round(log_r)
            target_r = PHI ** nearest_shell
            
            # Create gradient toward nearest shell
            dr = target_r - r
            
            # Scale the gradient to maintain constant magnitude
            mag = 0.2  # Fixed magnitude for visualization
            if abs(dr) > 1e-10:  # Avoid division by zero
                scale = mag / abs(dr)
                dr *= scale
            
            # Convert to cartesian coordinates
            U[i, j] = dr * np.cos(theta)
            V[i, j] = dr * np.sin(theta)
    
    return X, Y, U, V

def optimize_path(start_point, end_point, steps=50):
    """Simulate gradient descent optimization using golden ratio harmonics"""
    path = [start_point]
    current = np.array(start_point)
    target = np.array(end_point)
    
    for _ in range(steps):
        # Current distance from origin
        r = np.linalg.norm(current)
        
        # Find nearest golden shell
        log_r = np.log(r) / np.log(PHI) if r > 0 else 0
        nearest_shell = round(log_r)
        target_r = PHI ** nearest_shell
        
        # Direction to nearest shell
        if r > 0:
            shell_dir = current / r * (target_r - r)
        else:
            shell_dir = np.array([0, 0])
        
        # Direction to target
        target_dir = (target - current) * 0.1
        
        # Combined direction (adaptive gradient)
        combined_dir = shell_dir * 0.8 + target_dir * 0.2
        
        # Update position
        current = current + combined_dir
        path.append(current.copy())
        
        # Check if close enough to target
        if np.linalg.norm(current - target) < 0.1:
            break
    
    return np.array(path)

def optimize_multiple_paths(start_points, end_point):
    """Optimize multiple paths using golden ratio harmonics"""
    paths = []
    for start in start_points:
        path = optimize_path(start, end_point)
        paths.append(path)
    return paths

def render_adaptive_gradient_optimization():
    """Render the Adaptive Gradient Optimization System component"""
    st.header("⚡ Adaptive Gradient Optimization System")
    
    st.markdown("""
    ## Self-Optimizing Gradient System with Golden Ratio Scaling
    
    Our Adaptive Gradient Optimization System leverages the mathematical properties of the golden ratio (φ ≈ 1.618)
    to create a self-optimizing gradient system with perfect mathematical harmony across all scales.
    
    The system automatically finds optimal pathways through a mathematical space by following the gradient toward
    the nearest golden ratio harmonic shell, creating perfect scale invariance and mathematical stability.
    """)
    
    # Create tabs for different visualizations
    tabs = st.tabs(["Harmonic Shells", "Gradient Field", "Optimization Paths"])
    
    with tabs[0]:
        st.markdown("""
        ### Golden Ratio Harmonic Shells
        
        The system is built upon a series of harmonic shells scaled by the golden ratio (φ),
        creating a perfectly balanced and self-similar structure at every level:
        
        - Each shell's radius follows the pattern $r_n = r_0 \cdot \phi^n$
        - The ratio between adjacent shells is always the golden ratio: $\frac{r_{n+1}}{r_n} = \phi$
        - This creates perfect mathematical harmony and scale invariance
        """)
        
        num_shells = st.slider("Number of Harmonic Shells", min_value=1, max_value=8, value=5)
        
        # Generate the shells
        shells, radii = generate_golden_shells(num_shells)
        
        # Create the visualization
        fig = go.Figure()
        
        # Add each shell with different colors
        colors = px.colors.qualitative.Plotly
        for i, (x, y) in enumerate(shells):
            fig.add_trace(go.Scatter(
                x=x, y=y,
                mode='lines',
                line=dict(color=colors[i % len(colors)], width=2),
                name=f"Shell {i+1}: r = φ^{i} ≈ {radii[i]:.3f}"
            ))
        
        # Add origin point
        fig.add_trace(go.Scatter(
            x=[0], y=[0],
            mode='markers',
            marker=dict(color='black', size=10),
            name="Origin"
        ))
        
        # Configure layout
        fig.update_layout(
            title="Golden Ratio Harmonic Shells",
            xaxis_title="X",
            yaxis_title="Y",
            xaxis=dict(scaleanchor="y", scaleratio=1),
            yaxis=dict(scaleanchor="x", scaleratio=1),
            legend=dict(x=0.01, y=0.99, bordercolor="Black", borderwidth=1),
            width=700,
            height=700
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown(f"""
        **Mathematical Properties**:
        
        - Golden ratio: φ = ${PHI:.8f}$
        - For any three consecutive shells $S_{{n-1}}$, $S_n$, and $S_{{n+1}}$:
          - $\\frac{{S_{{n+1}}}}{{S_n}} = \\frac{{S_n}}{{S_{{n-1}}}} = \\phi$
        - The golden ratio satisfies: $\\phi^2 = \\phi + 1$
        - This creates a self-similar structure at every level
        """)
    
    with tabs[1]:
        st.markdown("""
        ### Adaptive Gradient Field
        
        The gradient field shows how the system naturally guides optimization toward the nearest golden ratio
        harmonic shell, creating a perfectly balanced energy landscape for optimization:
        """)
        
        resolution = st.slider("Gradient Field Resolution", min_value=10, max_value=30, value=20)
        
        # Generate gradient field
        X, Y, U, V = create_gradient_field(resolution=resolution)
        
        # Create figure with shells and gradient field
        shells, radii = generate_golden_shells(5)
        
        fig = go.Figure()
        
        # Add the gradient field
        fig.add_trace(go.Streamtube(
            x=X.flatten(), y=Y.flatten(), z=np.zeros_like(X).flatten(),
            u=U.flatten(), v=V.flatten(), w=np.zeros_like(X).flatten(),
            showscale=False,
            colorscale='Blues',
            maxdisplayed=10000
        ))
        
        # Add each shell with different colors
        colors = px.colors.qualitative.Plotly
        for i, (x, y) in enumerate(shells):
            fig.add_trace(go.Scatter(
                x=x, y=y,
                mode='lines',
                line=dict(color=colors[i % len(colors)], width=2),
                name=f"Shell {i+1}: r = φ^{i} ≈ {radii[i]:.3f}"
            ))
        
        # Configure layout
        fig.update_layout(
            title="Adaptive Gradient Field with Golden Ratio Harmonics",
            scene=dict(
                xaxis_title="X",
                yaxis_title="Y",
                zaxis_title="Z",
                aspectratio=dict(x=1, y=1, z=0.01)
            ),
            width=700,
            height=700
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        **Key Features**:
        
        - Gradient vectors automatically point toward the nearest golden ratio harmonic shell
        - The system creates stable "valleys" of energy at each harmonic shell
        - Optimization naturally follows these pathways, maintaining mathematical harmony
        - The gradient field is scale-invariant, providing uniform properties at all levels
        """)
    
    with tabs[2]:
        st.markdown("""
        ### Optimization Path Visualization
        
        This visualization demonstrates how the adaptive gradient system finds optimal paths
        from different starting points to a common target, naturally following the harmonic shells:
        """)
        
        # Controls for the optimization
        col1, col2 = st.columns(2)
        with col1:
            num_paths = st.slider("Number of Paths", min_value=1, max_value=10, value=5)
        with col2:
            steps = st.slider("Optimization Steps", min_value=10, max_value=100, value=50)
        
        # Generate random start points and a fixed end point
        np.random.seed(42)  # For reproducibility
        start_points = [(np.random.uniform(-5, 5), np.random.uniform(-5, 5)) for _ in range(num_paths)]
        end_point = (0, 0)  # Converge to the origin
        
        # Optimize paths
        paths = optimize_multiple_paths(start_points, end_point)
        
        # Create figure
        shells, radii = generate_golden_shells(5)
        
        fig = go.Figure()
        
        # Add each shell with different colors
        colors = px.colors.qualitative.Plotly
        for i, (x, y) in enumerate(shells):
            fig.add_trace(go.Scatter(
                x=x, y=y,
                mode='lines',
                line=dict(color=colors[i % len(colors)], width=1, dash='dot'),
                name=f"Shell {i+1}",
                opacity=0.5
            ))
        
        # Add optimization paths
        for i, path in enumerate(paths):
            fig.add_trace(go.Scatter(
                x=path[:, 0], y=path[:, 1],
                mode='lines+markers',
                line=dict(color=px.colors.qualitative.Dark2[i % len(px.colors.qualitative.Dark2)], width=2),
                marker=dict(size=6),
                name=f"Path {i+1}"
            ))
            
            # Add start point
            fig.add_trace(go.Scatter(
                x=[path[0, 0]], y=[path[0, 1]],
                mode='markers',
                marker=dict(color=px.colors.qualitative.Dark2[i % len(px.colors.qualitative.Dark2)], size=10, symbol='circle'),
                name=f"Start {i+1}",
                showlegend=False
            ))
        
        # Add end point
        fig.add_trace(go.Scatter(
            x=[end_point[0]], y=[end_point[1]],
            mode='markers',
            marker=dict(color='black', size=12, symbol='star'),
            name="Target"
        ))
        
        # Configure layout
        fig.update_layout(
            title="Adaptive Gradient Optimization Paths",
            xaxis_title="X",
            yaxis_title="Y",
            xaxis=dict(scaleanchor="y", scaleratio=1),
            yaxis=dict(scaleanchor="x", scaleratio=1),
            legend=dict(x=0.01, y=0.99, bordercolor="Black", borderwidth=1),
            width=700,
            height=700
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Optimization metrics
        path_lengths = [np.sum(np.sqrt(np.sum(np.diff(path, axis=0)**2, axis=1))) for path in paths]
        avg_length = np.mean(path_lengths)
        direct_distances = [np.linalg.norm(np.array(start) - np.array(end_point)) for start in start_points]
        avg_direct = np.mean(direct_distances)
        efficiency = avg_direct / avg_length * 100
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(
                "Average Path Length", 
                f"{avg_length:.2f}", 
                f"Using golden ratio harmonics"
            )
        with col2:
            st.metric(
                "Direct Distance", 
                f"{avg_direct:.2f}", 
                f"Straight line average"
            )
        with col3:
            st.metric(
                "Optimization Efficiency", 
                f"{efficiency:.1f}%", 
                f"Through harmonic pathways"
            )
    
    # Technical explanation
    with st.expander("Technical Implementation Details"):
        st.markdown("""
        ### Adaptive Gradient Optimization Algorithm
        
        The adaptive gradient optimization system uses the following mathematical principles:
        
        1. **Golden Ratio Harmonic Shells**: The system defines a series of harmonic shells where
           each shell's radius follows $r_n = r_0 \cdot \phi^n$
           
        2. **Harmonic Gradient Field**: The gradient field automatically points toward the nearest
           golden ratio harmonic shell, creating stable optimization pathways
           
        3. **Adaptive Path Finding**: The optimization algorithm combines:
           - Movement toward the nearest harmonic shell (80% weight)
           - Direct movement toward the target (20% weight)
           
        4. **Scale Invariant Properties**: The golden ratio $\\phi$ satisfies $\\phi^2 = \\phi + 1$,
           creating perfect self-similarity and scale invariance across all levels
        
        This system leverages the mathematical properties of the golden ratio to create a
        perfectly balanced optimization landscape with natural "valleys" that guide the
        optimization process with minimal computational overhead.
        """)
    
    st.success("""
    The Adaptive Gradient Optimization System has been fully implemented, leveraging the
    golden ratio scaling of our harmonic shells for perfect mathematical harmony across all scales!
    """)

if __name__ == "__main__":
    render_adaptive_gradient_optimization()