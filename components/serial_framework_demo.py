"""
Serial Framework Demonstration for Chebyshev Interpolation

This component demonstrates how Chebyshev interpolation can be applied to serial data streams,
showing the practical applications of quantum-inspired state space monitoring techniques in
traditional sequential processing frameworks.
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import time
from typing import Dict, List, Tuple, Any, Optional
import psutil

from utils.serial_adapter import SerialAdapter, SerialDataPoint


def initialize_adapter():
    """Initialize or retrieve the serial adapter from session state"""
    if 'serial_adapter' not in st.session_state:
        st.session_state.serial_adapter = SerialAdapter(dimension=3, buffer_size=200)
        # Add initial simulated data
        add_simulated_data(st.session_state.serial_adapter, pattern='sine', count=30)
    
    return st.session_state.serial_adapter


def add_simulated_data(adapter, pattern='sine', count=10, anomaly_probability=0.05):
    """
    Add simulated data to the adapter
    
    Args:
        adapter: SerialAdapter instance
        pattern: Type of pattern to generate ('sine', 'circle', 'spiral', 'random')
        count: Number of points to add
        anomaly_probability: Probability of introducing anomalies
    """
    # Get last index for continuity
    t_offset = 0
    last_points = adapter.get_latest_data(1)
    if last_points:
        t_offset = (last_points[0].index + 1) / 10.0
    
    # Generate data points
    for i in range(count):
        t = t_offset + i / 10.0
        
        # Determine if this should be an anomaly
        is_anomaly = np.random.random() < anomaly_probability
        
        if pattern == 'sine':
            if is_anomaly:
                # Add anomaly (random deviation)
                data = np.array([
                    np.sin(t) + np.random.normal(0, 0.5),
                    np.cos(t) + np.random.normal(0, 0.5),
                    np.sin(t) * np.cos(t) + np.random.normal(0, 0.5)
                ])
            else:
                # Normal sine wave pattern
                data = np.array([
                    np.sin(t),
                    np.cos(t),
                    np.sin(t) * np.cos(t)
                ])
        elif pattern == 'circle':
            if is_anomaly:
                # Add anomaly
                data = np.array([
                    np.cos(t) + np.random.normal(0, 0.5),
                    np.sin(t) + np.random.normal(0, 0.5),
                    0.2 + np.random.normal(0, 0.5)
                ])
            else:
                # Circle pattern
                data = np.array([
                    np.cos(t),
                    np.sin(t),
                    0.2
                ])
        elif pattern == 'spiral':
            r = 0.1 + (t / 20.0)
            if is_anomaly:
                # Add anomaly
                data = np.array([
                    r * np.cos(t) + np.random.normal(0, 0.3),
                    r * np.sin(t) + np.random.normal(0, 0.3),
                    t / 10.0 + np.random.normal(0, 0.3)
                ])
            else:
                # Spiral pattern
                data = np.array([
                    r * np.cos(t),
                    r * np.sin(t),
                    t / 10.0
                ])
        else:  # random
            if is_anomaly:
                # More extreme random
                data = np.random.normal(0, 1.0, 3)
            else:
                # Normal random
                data = np.random.normal(0, 0.5, 3)
        
        # Add to adapter
        metadata = {"pattern": pattern, "is_anomaly": is_anomaly}
        adapter.add_data_point(data, metadata)


def create_data_viz(adapter, max_points=100, highlight_anomalies=True):
    """
    Create an interactive 3D visualization of the serial data stream
    
    Args:
        adapter: SerialAdapter instance
        max_points: Maximum number of points to display
        highlight_anomalies: Whether to highlight detected anomalies
        
    Returns:
        Plotly figure
    """
    # Get recent data points
    recent_points = adapter.get_latest_data(max_points)
    recent_points.reverse()  # Oldest first for better visualization
    
    # Extract coordinates
    x = []
    y = []
    z = []
    colors = []
    sizes = []
    hover_texts = []
    
    # Detect anomalies if needed
    anomalies = adapter.detect_anomalies(window_size=min(20, len(recent_points))) if highlight_anomalies else []
    
    for point in recent_points:
        x.append(point.data[0])
        y.append(point.data[1])
        z.append(point.data[2])
        
        # Set color based on coherence
        if point.index in anomalies:
            colors.append('red')  # Anomaly
            sizes.append(10)
        elif point.is_interpolated:
            colors.append('purple')  # Interpolated point
            sizes.append(8)
        else:
            # Color gradient based on coherence
            coherence = point.coherence
            if coherence > 0.8:
                colors.append('green')
            elif coherence > 0.6:
                colors.append('lime')
            elif coherence > 0.4:
                colors.append('yellow')
            else:
                colors.append('orange')
            sizes.append(6)
            
        # Hover text
        hover_text = (f"Index: {point.index}<br>"
                      f"Coherence: {point.coherence:.3f}<br>"
                      f"{'Anomaly' if point.index in anomalies else 'Normal'}<br>"
                      f"{'Interpolated' if point.is_interpolated else 'Original'}")
        hover_texts.append(hover_text)
    
    # Create scatter3d trace for data points
    scatter = go.Scatter3d(
        x=x,
        y=y,
        z=z,
        mode='markers',
        marker=dict(
            size=sizes,
            color=colors,
            opacity=0.8,
            symbol='circle'
        ),
        text=hover_texts,
        hoverinfo='text',
        name='Data Points'
    )
    
    # Create line trace to show data flow
    line = go.Scatter3d(
        x=x,
        y=y,
        z=z,
        mode='lines',
        line=dict(
            color='lightblue',
            width=3
        ),
        hoverinfo='none',
        name='Data Flow'
    )
    
    # Add convergence points if any
    convergence_points = adapter.get_convergence_points()
    if convergence_points:
        conv_x = []
        conv_y = []
        conv_z = []
        conv_text = []
        
        for pos, strength in convergence_points:
            conv_x.append(pos[0])
            conv_y.append(pos[1])
            conv_z.append(pos[2])
            conv_text.append(f"Convergence point<br>Strength: {strength:.3f}")
        
        convergence = go.Scatter3d(
            x=conv_x,
            y=conv_y,
            z=conv_z,
            mode='markers',
            marker=dict(
                size=12,
                color='blue',
                symbol='diamond',
                opacity=0.8
            ),
            text=conv_text,
            hoverinfo='text',
            name='Convergence Points'
        )
        
        # Create figure with all traces
        fig = go.Figure(data=[line, scatter, convergence])
    else:
        # Create figure without convergence points
        fig = go.Figure(data=[line, scatter])
    
    # Update layout
    fig.update_layout(
        title="Serial Data Stream with Chebyshev Interpolation",
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode='cube'
        ),
        margin=dict(l=0, r=0, b=0, t=30),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig


def create_metrics_viz(adapter):
    """
    Create a visualization of system metrics
    
    Args:
        adapter: SerialAdapter instance
        
    Returns:
        Plotly figure
    """
    # Get metrics
    metrics = adapter.get_metrics()
    
    # Create bar chart of key metrics
    metric_keys = [
        'coherence', 'stability', 'uniformity', 
        'connectivity', 'interpolation_quality'
    ]
    
    values = [metrics[key] for key in metric_keys]
    labels = [key.replace('_', ' ').title() for key in metric_keys]
    
    fig = go.Figure(data=[
        go.Bar(
            x=labels,
            y=values,
            marker_color=[
                'rgba(50, 171, 96, 0.8)',
                'rgba(50, 171, 96, 0.8)' if metrics['stability'] > 0.7 else 'rgba(255, 144, 14, 0.8)',
                'rgba(50, 171, 96, 0.8)' if metrics['uniformity'] > 0.7 else 'rgba(255, 144, 14, 0.8)',
                'rgba(50, 171, 96, 0.8)' if metrics['connectivity'] > 0.7 else 'rgba(255, 144, 14, 0.8)',
                'rgba(50, 171, 96, 0.8)' if metrics['interpolation_quality'] > 0.7 else 'rgba(255, 144, 14, 0.8)'
            ]
        )
    ])
    
    fig.update_layout(
        title="System Metrics",
        yaxis=dict(
            title="Value",
            tickformat=".0%",
            range=[0, 1]
        ),
        margin=dict(l=0, r=0, t=30, b=0)
    )
    
    return fig


def create_coherence_timeline(adapter, max_points=50):
    """
    Create a timeline visualization of coherence values
    
    Args:
        adapter: SerialAdapter instance
        max_points: Maximum points to show
        
    Returns:
        Plotly figure
    """
    # Get recent points
    recent_points = adapter.get_latest_data(max_points)
    recent_points.reverse()  # Oldest first
    
    if not recent_points:
        # Create empty figure if no data
        fig = go.Figure()
        fig.update_layout(
            title="Coherence Timeline",
            xaxis_title="Data Point Index",
            yaxis_title="Coherence",
            yaxis=dict(range=[0, 1])
        )
        return fig
    
    # Extract indices and coherence values
    indices = [p.index for p in recent_points]
    coherence = [p.coherence for p in recent_points]
    is_interpolated = [p.is_interpolated for p in recent_points]
    colors = ['purple' if interp else 'green' for interp in is_interpolated]
    
    # Create figure
    fig = go.Figure()
    
    # Add scatter plot for regular points
    fig.add_trace(go.Scatter(
        x=indices,
        y=coherence,
        mode='lines+markers',
        marker=dict(
            size=8,
            color=colors
        ),
        line=dict(
            color='rgba(50, 171, 96, 0.8)',
            width=2
        ),
        name='Coherence'
    ))
    
    # Add threshold line
    fig.add_trace(go.Scatter(
        x=[min(indices), max(indices)],
        y=[0.7, 0.7],
        mode='lines',
        line=dict(
            color='rgba(255, 0, 0, 0.5)',
            width=2,
            dash='dash'
        ),
        name='Threshold'
    ))
    
    # Update layout
    fig.update_layout(
        title="Coherence Timeline",
        xaxis_title="Data Point Index",
        yaxis_title="Coherence",
        yaxis=dict(range=[0, 1.1]),
        margin=dict(l=0, r=0, t=30, b=0),
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig


def create_data_table(adapter, max_rows=10):
    """
    Create a data table of recent points
    
    Args:
        adapter: SerialAdapter instance
        max_rows: Maximum rows to display
        
    Returns:
        Pandas DataFrame
    """
    # Get recent points
    recent_points = adapter.get_latest_data(max_rows)
    
    if not recent_points:
        return pd.DataFrame()
    
    # Create data rows
    data = []
    for point in recent_points:
        row = {
            "Index": point.index,
            "X": f"{point.data[0]:.3f}",
            "Y": f"{point.data[1]:.3f}",
            "Z": f"{point.data[2]:.3f}",
            "Coherence": f"{point.coherence:.3f}",
            "Type": "Interpolated" if point.is_interpolated else "Original",
            "Anomaly": "Yes" if point.metadata.get("is_anomaly", False) else "No"
        }
        data.append(row)
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    return df


def perform_correction(adapter, anomalies):
    """
    Perform correction on detected anomalies
    
    Args:
        adapter: SerialAdapter instance
        anomalies: List of anomaly indices
        
    Returns:
        Number of successfully corrected points
    """
    corrections = 0
    for idx in anomalies:
        success = adapter.correct_data_point(idx)
        if success:
            corrections += 1
    
    return corrections


def render_serial_framework_demo():
    """Render the serial framework demonstration component"""
    st.title("🌐 Serial Framework Integration with Chebyshev Interpolation")
    
    # Description
    st.markdown("""
    ## Serial Framework Adaptation with Deterministic Tensor Gradients
    
    Our Serial Framework Adaptation creates a powerful bridge between quantum-inspired tensor networks and traditional 
    sequential data processing systems. By transforming our holographic tensor environment into a deterministic 
    serial framework, we bring the performance benefits of gradient-based state space monitoring to conventional 
    applications while maintaining mathematical rigor.
    
    ### Bridging Quantum and Classical Paradigms
    
    The serial adapter implements a "frozen" topology of the quantum tensor network where all states become 
    deterministic rather than probabilistic. This critical transformation enables precise gradient calculations 
    and predictable navigation through the state space with guaranteed performance characteristics.
    
    This system creates a mathematical framework where:
    
    **1. Holographic Coherence Principles** are translated into deterministic error correction mechanisms  
    **2. Quantum State Superposition** becomes multi-dimensional data representation with gradient relationships  
    **3. Non-local Quantum Effects** transform into optimized routing through mathematical checkpoint systems  
    **4. Tensor Environment Monitoring** converts to precise gradient field calculations in Euclidean space  
    **5. Quantum Error Correction** manifests as Chebyshev-optimized interpolation between valid data states
    
    ### Practical Applications of Serial Adaptation
    
    This adaptation enables multiple practical applications in conventional computing environments:
    
    * **High-Performance Data Streaming** with automatic error detection and correction
    * **Resilient Sequential Processing** that maintains coherence despite interruptions
    * **Optimized Memory Access Patterns** through gradient-based data locality
    * **Predictive Data Prefetching** using gradient field extrapolation
    * **O(log n) Access Time** for arbitrary data retrieval through checkpoint routing
    
    The visualization below demonstrates how this framework maintains coherence in serial data streams, automatically 
    detecting anomalies and applying Chebyshev-optimal corrections to preserve data integrity.
    """)
    
    # Initialize adapter
    adapter = initialize_adapter()
    
    # Create sidebar controls
    st.sidebar.markdown("### 🎮 Control Panel")
    
    # Data generation
    st.sidebar.markdown("#### Data Generation")
    pattern = st.sidebar.selectbox(
        "Data Pattern",
        options=["sine", "circle", "spiral", "random"],
        index=0
    )
    
    count = st.sidebar.slider(
        "Points to Generate",
        min_value=1,
        max_value=50,
        value=10
    )
    
    anomaly_prob = st.sidebar.slider(
        "Anomaly Probability",
        min_value=0.0,
        max_value=0.5,
        value=0.1,
        step=0.01
    )
    
    if st.sidebar.button("Generate Data"):
        add_simulated_data(
            adapter, 
            pattern=pattern, 
            count=count, 
            anomaly_probability=anomaly_prob
        )
        st.sidebar.success(f"Added {count} new data points")
    
    # Anomaly detection and correction
    st.sidebar.markdown("#### Anomaly Management")
    
    detection_window = st.sidebar.slider(
        "Detection Window",
        min_value=5,
        max_value=50,
        value=20
    )
    
    if st.sidebar.button("Detect Anomalies"):
        anomalies = adapter.detect_anomalies(window_size=detection_window)
        st.session_state.detected_anomalies = anomalies
        if anomalies:
            st.sidebar.warning(f"Detected {len(anomalies)} anomalies: {anomalies}")
        else:
            st.sidebar.success("No anomalies detected")
    
    if hasattr(st.session_state, 'detected_anomalies') and st.session_state.detected_anomalies:
        if st.sidebar.button("Correct Anomalies"):
            corrections = perform_correction(adapter, st.session_state.detected_anomalies)
            st.sidebar.success(f"Corrected {corrections} out of {len(st.session_state.detected_anomalies)} anomalies")
            st.session_state.detected_anomalies = []
    
    # System metrics
    st.sidebar.markdown("#### System Metrics")
    metrics = adapter.get_metrics()
    
    st.sidebar.progress(metrics['coherence'])
    st.sidebar.caption(f"Coherence: {metrics['coherence']:.1%}")
    
    st.sidebar.progress(metrics['stability'])
    st.sidebar.caption(f"Stability: {metrics['stability']:.1%}")
    
    st.sidebar.progress(metrics['interpolation_quality'])
    st.sidebar.caption(f"Interpolation Quality: {metrics['interpolation_quality']:.1%}")
    
    # Main content
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # 3D visualization
        st.markdown("### 3D Data Visualization")
        fig = create_data_viz(adapter, max_points=100)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Metrics visualization
        st.markdown("### System Performance")
        metrics_fig = create_metrics_viz(adapter)
        st.plotly_chart(metrics_fig, use_container_width=True)
        
        # Coherence timeline
        st.markdown("### Coherence Timeline")
        timeline_fig = create_coherence_timeline(adapter)
        st.plotly_chart(timeline_fig, use_container_width=True)
    
    # Data table
    st.markdown("### Recent Data Points")
    df = create_data_table(adapter, max_rows=10)
    st.dataframe(df)
    
    # Concept explanation
    with st.expander("📚 Serial Framework Adaptation Concept", expanded=False):
        st.markdown("""
        ### Applying Chebyshev Interpolation to Serial Data
        
        Traditional data processing frameworks operate sequentially, without the quantum 
        properties that enable our interpolation methods in tensor environments. This component 
        demonstrates how we can adapt these concepts for conventional usage:
        
        1. **Sequential Data as State Space**
           Each data point is treated as a position in a state space, allowing us to build 
           a gradient field using the same Chebyshev mathematics.
        
        2. **Coherence Adaptation**
           Instead of quantum coherence, we use data consistency as our metric, detecting 
           anomalies as deviations from expected patterns.
        
        3. **Gradient-Based Correction**
           The gradients calculated using Chebyshev interpolation identify the direction 
           of maximum consistency improvement, allowing corrections without data loss.
        
        4. **Convergence Point Analysis**
           Identifying points where gradients converge helps find stable states in the data 
           stream, useful for pattern recognition and anomaly detection.
        
        5. **Serialization With Integrity Preservation**
           Our approach enables compression and serialization while maintaining data 
           integrity through interpolated relationship preservation.
        """)
    
    # Technical implementation
    with st.expander("🔧 Technical Implementation", expanded=False):
        st.markdown("""
        ### Implementation Architecture
        
        Our serial framework adaptation uses these key components:
        
        1. **SerialDataPoint**: Represents a single data point in the stream with metadata
        2. **SerialStreamBuffer**: Circular buffer for efficient data management
        3. **ChebyshevInterpolator**: Core mathematics from our quantum system
        4. **SerialAdapter**: Bridge between sequential data and interpolation space
        
        The system monitors coherence continuously in the background, applying the 
        same mathematical principles as our quantum state space monitor but adapted 
        for classical data streams.
        
        ### Algorithm Overview
        
        1. Each incoming data point is added to both the serial buffer and the interpolator
        2. Coherence values are calculated based on consistency with recent data
        3. Anomalies are detected as points with coherence below thresholds
        4. Corrections use three-point Chebyshev interpolation to estimate proper values
        5. Convergence points are identified for stability analysis
        
        The implementation achieves O(log n) performance for most operations through 
        efficient data structures and mathematical optimizations.
        
        ### Mathematical Foundation of Serial Adaptation
        
        The adaptation from quantum tensor environments to deterministic serial frameworks relies on several key mathematical transformations:
        
        #### 1. Deterministic Gradient Field Calculation
        
        In the deterministic serial context, we define the gradient at position $p$ as:
        
        $$\\nabla f(p) = \\sum_{i \\in N(p)} w_i \\cdot \\frac{p_i - p}{||p_i - p||} \\cdot C_i$$
        
        Where:
        - $N(p)$ is the neighborhood of points around $p$
        - $w_i$ is the weight based on distance and coherence
        - $C_i$ is the coherence value of point $i$
        
        #### 2. Chebyshev Polynomial Interpolation
        
        For interpolating between data points, we use Chebyshev polynomials:
        
        $$T_n(x) = \\cos(n \\arccos(x))$$
        
        This provides minimax error optimization, creating the most accurate possible interpolation between known states with bounded error distribution.
        
        #### 3. Coherence Calculation in Serial Streams
        
        Coherence for a data point is calculated as:
        
        $$C(p) = (1 - \\alpha) \\cdot C_{temporal}(p) + \\alpha \\cdot C_{spatial}(p)$$
        
        Where:
        - $C_{temporal}$ measures consistency with the temporal sequence
        - $C_{spatial}$ measures consistency in the state space
        - $\\alpha$ is a weighting factor (typically 0.3-0.4)
        
        #### 4. Anomaly Detection via Gradient Deviation
        
        We detect anomalies using gradient deviation scoring:
        
        $$A(p) = ||\\nabla f_{actual}(p) - \\nabla f_{expected}(p)||$$
        
        Points where $A(p)$ exceeds a threshold are flagged as anomalies.
        
        #### 5. Checkpoint Routing System
        
        The checkpoint system creates a logarithmic routing structure:
        
        $$d(p_1, p_n) \\approx \\sum_{i=1}^{\\log_2 n} d(c_i, c_{i+1})$$
        
        Where:
        - $d$ is the distance function
        - $c_i$ are optimally placed checkpoints
        - $p_1$ and $p_n$ are the source and destination
        
        This creates the O(log n) access pattern that makes our system efficient for large datasets.
        """)


if __name__ == "__main__":
    render_serial_framework_demo()