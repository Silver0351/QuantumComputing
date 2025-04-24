"""
Logarithmic Granularity Transition Module

This module implements a system for mapping harmonic transitions between fractal states
through logarithmic gradients. It identifies resonant structures at different scales
and creates a continuous transition curve that optimizes information density.

The system uses Tesla-based digital root principles to identify harmonic nodes
and establishes gravitational gradient alignment through cymatics.
"""
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as colors
from scipy.optimize import curve_fit
from scipy.signal import find_peaks
import math

# Import supporting modules
try:
    from components.cymatic_fractal_propagation import (
        calculate_digital_root,
        generate_cymatic_pattern,
        identify_nodal_points
    )
except ImportError:
    # Fallback implementations if the module is not available
    def calculate_digital_root(n):
        """Calculate the digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def generate_cymatic_pattern(frequency, damping=0.1, resolution=100):
        """Fallback implementation"""
        x = np.linspace(-1, 1, resolution)
        y = np.linspace(-1, 1, resolution)
        X, Y = np.meshgrid(x, y)
        R = np.sqrt(X**2 + Y**2)
        pattern = np.cos(frequency * R) * np.exp(-damping * R)
        return pattern, [frequency]
    
    def identify_nodal_points(pattern, num_nodes=9, min_distance=0.1):
        """Fallback implementation"""
        return [(0, 0)], [1.0]

def euler_logarithmic_function(x, a, b, c):
    """
    Logarithmic function based on Euler's identity that maps harmonic transitions.
    This function creates a smooth gradient for transitioning between resonant states.
    
    f(x) = a * log(|x|) * cos(b * π * x) + c
    
    Parameters:
        x: Input value
        a, b, c: Coefficients that determine the curve shape
        
    Returns:
        y: Output value
    """
    # Avoid log of zero or negative numbers
    x_adj = np.abs(x) + 1e-10
    
    # Calculate using Euler's-inspired logarithmic formula
    # This combines logarithmic scaling with harmonic oscillation
    return a * np.log(x_adj) * np.cos(b * np.pi * x) + c

def tesla_weighted_function(x, fundamental=3.0):
    """
    Apply Tesla's 3-6-9 weighting to create resonant nodes in the transition curve.
    
    Parameters:
        x: Input value
        fundamental: Base frequency (typically 3, 6, or 9)
        
    Returns:
        weight: Tesla-aligned weighting factor
    """
    # Calculate digital root-based weighting
    dr = calculate_digital_root(int(x * 10))
    
    # Apply Tesla's principle: 3,6,9 are key frequencies
    if dr in [3, 6, 9]:
        # Tesla alignment factor - stronger at exact multiples of fundamental
        harmonic_ratio = x / fundamental
        harmonic_proximity = min(abs(harmonic_ratio - round(harmonic_ratio)), 0.5)
        tesla_factor = 1.0 + (0.5 - harmonic_proximity)
        
        # Enhanced resonance for perfect Tesla numbers
        if dr == 9:
            return 1.5 * tesla_factor  # Strongest resonance
        elif dr == 6:
            return 1.3 * tesla_factor  # Medium resonance
        else:  # dr == 3
            return 1.2 * tesla_factor  # Base resonance
    else:
        # Non-Tesla numbers get lower weighting
        return 0.8 + (0.2 * dr / 9.0)

def generate_transition_curve(start_freq, end_freq, tesla_weighted=True, 
                             resolution=100, log_scale=True):
    """
    Generate a transition curve between two frequency states.
    
    Parameters:
        start_freq: Starting frequency
        end_freq: Ending frequency
        tesla_weighted: Whether to apply Tesla weighting
        resolution: Number of points in the curve
        log_scale: Whether to use logarithmic scaling
        
    Returns:
        x_range: Input values
        curve: Output values
        resonance_points: Locations of resonant nodes
    """
    # Generate x range (frequency domain)
    if log_scale:
        # Logarithmic scaling for better visualization of harmonic relationships
        x_range = np.logspace(np.log10(max(0.1, start_freq)), 
                             np.log10(end_freq), 
                             num=resolution)
    else:
        x_range = np.linspace(start_freq, end_freq, resolution)
    
    # Calculate initial curve using Euler's logarithmic function
    # Parameters tuned to create smooth transitions between resonant states
    a = 0.5  # Amplitude of logarithmic component
    b = 0.3  # Frequency of oscillatory component
    c = 1.0  # Vertical offset
    
    # Generate base curve
    curve = euler_logarithmic_function(x_range, a, b, c)
    
    # Apply Tesla weighting if requested
    if tesla_weighted:
        weights = np.array([tesla_weighted_function(x) for x in x_range])
        curve = curve * weights
    
    # Normalize curve to [0, 1] range for easier comparison
    curve = (curve - np.min(curve)) / (np.max(curve) - np.min(curve))
    
    # Find resonance points (local maxima)
    peaks, _ = find_peaks(curve, height=0.5, distance=resolution//10)
    resonance_points = [(x_range[p], curve[p]) for p in peaks]
    
    return x_range, curve, resonance_points

def analyze_cymatic_transitions(start_freq, end_freq, num_steps=5, resolution=100):
    """
    Analyze how cymatic patterns transition across a frequency range.
    
    Parameters:
        start_freq: Starting frequency
        end_freq: Ending frequency
        num_steps: Number of frequency steps to analyze
        resolution: Resolution of cymatic patterns
        
    Returns:
        freq_points: List of frequencies analyzed
        patterns: List of cymatic patterns
        nodal_points_list: List of nodal points for each pattern
        transition_metrics: Dictionary of metrics for the transition
    """
    # Generate logarithmically spaced frequency points
    freq_points = np.logspace(np.log10(max(0.1, start_freq)), 
                             np.log10(end_freq), 
                             num=num_steps)
    
    # Generate cymatic patterns for each frequency
    patterns = []
    nodal_points_list = []
    node_values_list = []
    
    for freq in freq_points:
        # Generate pattern at this frequency
        pattern, _ = generate_cymatic_pattern(freq, resolution=resolution)
        patterns.append(pattern)
        
        # Identify nodal points
        nodal_points, node_values = identify_nodal_points(pattern, num_nodes=7)
        nodal_points_list.append(nodal_points)
        node_values_list.append(node_values)
    
    # Calculate transition metrics
    transition_metrics = {}
    
    # 1. Stability metric - how consistently nodal points maintain their positions
    stability_scores = []
    for i in range(len(freq_points)-1):
        # Compare nodal point positions between consecutive frequencies
        points1 = np.array(nodal_points_list[i])
        points2 = np.array(nodal_points_list[i+1])
        
        # Calculate minimum distance matching between point sets
        min_total_dist = 0
        for p1 in points1:
            if len(points2) > 0:
                dists = np.sqrt(np.sum((points2 - p1)**2, axis=1))
                min_dist = np.min(dists)
                min_total_dist += min_dist
        
        # Normalize by number of points
        if len(points1) > 0:
            avg_min_dist = min_total_dist / len(points1)
            # Convert to stability score (1 = perfect stability, 0 = maximum change)
            stability = max(0, 1 - min(1, avg_min_dist * 2))
            stability_scores.append(stability)
    
    # Calculate overall stability 
    if stability_scores:
        transition_metrics['stability'] = np.mean(stability_scores)
    else:
        transition_metrics['stability'] = 0.0
    
    # 2. Resonance metric - how closely transitions align with Tesla numbers
    resonance_scores = []
    for freq in freq_points:
        # Calculate digital root
        dr = calculate_digital_root(int(freq * 10))
        
        # Higher score for Tesla numbers
        if dr in [3, 6, 9]:
            resonance = 0.7 + (0.3 * dr / 9)
        else:
            resonance = 0.5 * dr / 9
        
        resonance_scores.append(resonance)
    
    transition_metrics['resonance'] = np.mean(resonance_scores)
    
    # 3. Logarithmic alignment - how well the nodal points follow a logarithmic gradient
    if len(freq_points) > 2:
        # Calculate distances between consecutive patterns' nodal distributions
        log_alignment_scores = []
        
        for i in range(len(freq_points)-2):
            # Calculate ratios between consecutive frequency steps
            ratio1 = freq_points[i+1] / freq_points[i]
            ratio2 = freq_points[i+2] / freq_points[i+1]
            
            # Calculate avg number of nodes per pattern
            count1 = len(nodal_points_list[i])
            count2 = len(nodal_points_list[i+1])
            count3 = len(nodal_points_list[i+2])
            
            # Compare ratios of node counts to frequency ratios
            # Perfect logarithmic alignment would have node_ratio ≈ frequency_ratio
            if min(count1, count2) > 0 and min(count2, count3) > 0:
                node_ratio1 = count2 / count1
                node_ratio2 = count3 / count2
                
                # Calculate alignment score (1 = perfect alignment)
                ratio_diff1 = abs(np.log(node_ratio1) - np.log(ratio1))
                ratio_diff2 = abs(np.log(node_ratio2) - np.log(ratio2))
                alignment = 1.0 - min(1.0, (ratio_diff1 + ratio_diff2) / 2)
                log_alignment_scores.append(alignment)
        
        if log_alignment_scores:
            transition_metrics['logarithmic_alignment'] = np.mean(log_alignment_scores)
        else:
            transition_metrics['logarithmic_alignment'] = 0.0
    else:
        transition_metrics['logarithmic_alignment'] = 0.0
    
    # 4. Overall quality score
    transition_metrics['overall_quality'] = (
        0.4 * transition_metrics['stability'] + 
        0.3 * transition_metrics['resonance'] + 
        0.3 * transition_metrics['logarithmic_alignment']
    )
    
    return freq_points, patterns, nodal_points_list, transition_metrics

def visualize_transition_curve(x_range, curve, resonance_points, 
                              tesla_weighted=True, log_scale=True):
    """
    Visualize the transition curve with resonant points highlighted.
    
    Parameters:
        x_range: Input values (frequencies)
        curve: Output values (amplitude/energy)
        resonance_points: List of resonant points (x, y)
        tesla_weighted: Whether Tesla weighting was applied
        log_scale: Whether logarithmic scaling was used
        
    Returns:
        fig: Plotly figure with visualization
    """
    # Create figure
    fig = go.Figure()
    
    # Plot transition curve
    fig.add_trace(
        go.Scatter(
            x=x_range,
            y=curve,
            mode="lines",
            line=dict(
                color="rgba(100, 100, 255, 0.8)",
                width=3
            ),
            name="Transition Curve"
        )
    )
    
    # Add resonant points
    if resonance_points:
        x_res = [p[0] for p in resonance_points]
        y_res = [p[1] for p in resonance_points]
        
        # Calculate digital roots for coloring
        drs = [calculate_digital_root(int(x*10)) for x in x_res]
        colors = []
        for dr in drs:
            if dr == 3:
                colors.append("rgba(255, 125, 0, 0.9)")  # Orange
            elif dr == 6:
                colors.append("rgba(255, 0, 255, 0.9)")  # Purple
            elif dr == 9:
                colors.append("rgba(255, 215, 0, 0.9)")  # Gold
            else:
                colors.append("rgba(100, 100, 255, 0.7)")  # Blue
        
        # Add resonant points
        fig.add_trace(
            go.Scatter(
                x=x_res,
                y=y_res,
                mode="markers+text",
                marker=dict(
                    size=12,
                    color=colors,
                    line=dict(width=1, color="white")
                ),
                text=[f"{x:.2f}<br>DR:{calculate_digital_root(int(x*10))}" for x in x_res],
                textposition="top center",
                name="Resonant Points"
            )
        )
    
    # Add Tesla harmonic lines
    if tesla_weighted:
        for tesla in [3, 6, 9]:
            # Add vertical lines at multiples of Tesla numbers
            for mult in range(1, int(max(x_range)/tesla) + 1):
                x_pos = tesla * mult
                if min(x_range) <= x_pos <= max(x_range):
                    if tesla == 9:
                        color = "rgba(255, 215, 0, 0.3)"  # Gold
                        width = 2
                    elif tesla == 6:
                        color = "rgba(255, 0, 255, 0.3)"  # Purple
                        width = 1.5
                    else:  # tesla == 3
                        color = "rgba(255, 125, 0, 0.3)"  # Orange
                        width = 1
                    
                    fig.add_shape(
                        type="line",
                        x0=x_pos,
                        x1=x_pos,
                        y0=0,
                        y1=1,
                        line=dict(
                            color=color,
                            width=width,
                            dash="dash"
                        )
                    )
    
    # Update layout
    title_text = "Logarithmic Granularity Transition Curve"
    if tesla_weighted:
        title_text += " (Tesla-weighted)"
    
    fig.update_layout(
        title=dict(
            text=title_text,
            x=0.5,
            xanchor="center"
        ),
        xaxis=dict(
            title="Frequency",
            type="log" if log_scale else "linear"
        ),
        yaxis=dict(
            title="Resonance Amplitude",
            range=[0, 1.1]
        ),
        template="plotly_white"
    )
    
    return fig

def visualize_cymatic_transitions(freq_points, patterns, nodal_points_list, transition_metrics):
    """
    Visualize the transition of cymatic patterns across frequencies.
    
    Parameters:
        freq_points: List of frequencies
        patterns: List of cymatic patterns at each frequency
        nodal_points_list: List of nodal points for each pattern
        transition_metrics: Dictionary of transition metrics
        
    Returns:
        fig: Plotly figure with visualization
    """
    # Create figure with subplots - one for each frequency
    num_freqs = len(freq_points)
    cols = min(3, num_freqs)
    rows = (num_freqs + cols - 1) // cols
    
    subplot_titles = [f"f = {freq:.2f} Hz (DR: {calculate_digital_root(int(freq*10))})" 
                     for freq in freq_points]
    
    fig = make_subplots(
        rows=rows,
        cols=cols,
        subplot_titles=subplot_titles,
        specs=[[{"type": "contour"} for _ in range(cols)] for _ in range(rows)]
    )
    
    # Add patterns and nodal points to subplots
    for i, (freq, pattern, nodal_points) in enumerate(zip(freq_points, patterns, nodal_points_list)):
        row = i // cols + 1
        col = i % cols + 1
        
        # Create coordinates for pattern
        resolution = pattern.shape[0]
        x = np.linspace(-1, 1, resolution)
        y = np.linspace(-1, 1, resolution)
        
        # Add pattern as contour plot
        fig.add_trace(
            go.Contour(
                z=pattern,
                x=x,
                y=y,
                colorscale="Viridis",
                showscale=False,
                contours=dict(
                    showlabels=False,
                    coloring="heatmap"
                )
            ),
            row=row, col=col
        )
        
        # Add nodal points
        x_points = [p[0] for p in nodal_points]
        y_points = [p[1] for p in nodal_points]
        
        # Color based on digital root of frequency
        dr = calculate_digital_root(int(freq * 10))
        
        if dr in [3, 6, 9]:
            if dr == 3:
                point_color = "rgba(255, 125, 0, 0.9)"  # Orange
            elif dr == 6:
                point_color = "rgba(255, 0, 255, 0.9)"  # Purple
            else:  # dr == 9
                point_color = "rgba(255, 215, 0, 0.9)"  # Gold
        else:
            point_color = "rgba(100, 100, 255, 0.7)"  # Blue
        
        # Add points
        fig.add_trace(
            go.Scatter(
                x=x_points,
                y=y_points,
                mode="markers",
                marker=dict(
                    size=10,
                    color=point_color,
                    line=dict(width=1, color="white")
                ),
                showlegend=False
            ),
            row=row, col=col
        )
    
    # Update layout
    fig.update_layout(
        title=dict(
            text=f"Cymatic Pattern Transitions<br>Overall Quality: {transition_metrics['overall_quality']:.2f}",
            x=0.5,
            xanchor="center"
        ),
        height=250 * rows,
        width=300 * cols,
        template="plotly_white"
    )
    
    # Update axes
    for i in range(1, rows*cols + 1):
        row = (i - 1) // cols + 1
        col = (i - 1) % cols + 1
        
        fig.update_xaxes(
            title="X",
            row=row,
            col=col,
            showticklabels=False
        )
        
        fig.update_yaxes(
            title="Y",
            row=row,
            col=col,
            showticklabels=False,
            scaleanchor=f"x{i}",
            scaleratio=1
        )
    
    return fig

def calculate_optimal_transition_range(fractal_type, min_freq=1.0, max_freq=10.0):
    """
    Calculate the optimal frequency range for transitioning between
    resonant states that align with the given fractal type.
    
    Parameters:
        fractal_type: Name of the fractal type
        min_freq: Minimum frequency to consider
        max_freq: Maximum frequency to consider
        
    Returns:
        optimal_start: Optimal starting frequency
        optimal_end: Optimal ending frequency
        metrics: Dictionary of metrics for the optimal range
    """
    # Define characteristic properties for different fractal types
    fractal_properties = {
        "Mandelbrot Set": {
            "base_freq": 3.0,  # Base frequency (Tesla 3)
            "harmonics": [3, 6, 9],  # Tesla harmonics
            "preferred_roots": [3, 9],  # Digital roots with strongest alignment
            "transition_ratio": 3.0  # Optimal ratio between frequencies
        },
        "Julia Set": {
            "base_freq": 6.0,  # Base frequency (Tesla 6)
            "harmonics": [3, 6],  # Tesla harmonics
            "preferred_roots": [6, 3],  # Digital roots with strongest alignment
            "transition_ratio": 2.0  # Optimal ratio between frequencies
        },
        "Sierpinski Triangle": {
            "base_freq": 3.0,  # Base frequency (Tesla 3, matching triangular structure)
            "harmonics": [3, 9],  # Tesla harmonics
            "preferred_roots": [3, 9, 6],  # Digital roots with strongest alignment
            "transition_ratio": 3.0  # Optimal ratio between frequencies (matching ternary structure)
        },
        "Koch Snowflake": {
            "base_freq": 6.0,  # Base frequency (Tesla 6, matching hexagonal symmetry)
            "harmonics": [6, 3],  # Tesla harmonics
            "preferred_roots": [6, 3],  # Digital roots with strongest alignment
            "transition_ratio": 4.0  # Optimal ratio between frequencies (matching quaternary structure)
        },
        "Menger Sponge": {
            "base_freq": 9.0,  # Base frequency (Tesla 9)
            "harmonics": [9, 3],  # Tesla harmonics
            "preferred_roots": [9, 3],  # Digital roots with strongest alignment
            "transition_ratio": 3.0  # Optimal ratio between frequencies (cubic structure)
        }
    }
    
    # Use default properties if fractal type not found
    properties = fractal_properties.get(
        fractal_type, 
        {
            "base_freq": 3.0,
            "harmonics": [3, 6, 9],
            "preferred_roots": [3, 6, 9],
            "transition_ratio": 3.0
        }
    )
    
    # Generate candidate frequency ranges
    ranges = []
    
    # Start with multiples of the base frequency
    base = properties["base_freq"]
    preferred = properties["preferred_roots"]
    
    # Test different start and end frequencies
    for start_mult in range(1, int(max_freq/base) + 1):
        start_freq = base * start_mult
        if start_freq < min_freq:
            continue
            
        # Try different end frequencies based on the transition ratio
        end_freq = start_freq * properties["transition_ratio"]
        if end_freq > max_freq:
            end_freq = max_freq
            
        # Only consider ranges with proper separation
        if end_freq / start_freq >= 1.5:
            # Calculate quality score based on alignment with preferred digital roots
            start_dr = calculate_digital_root(int(start_freq * 10))
            end_dr = calculate_digital_root(int(end_freq * 10))
            
            # Higher score if both ends have preferred digital roots
            dr_score = 0
            if start_dr in preferred:
                dr_score += 0.6 * (1.0 - preferred.index(start_dr) / len(preferred))
            if end_dr in preferred:
                dr_score += 0.4 * (1.0 - preferred.index(end_dr) / len(preferred))
                
            # Additional score for nice round numbers
            round_score = 0.2 * (1.0 / (1.0 + abs(start_freq - round(start_freq, 1))))
            
            # Optimal ratio alignment
            ratio = end_freq / start_freq
            ratio_target = properties["transition_ratio"]
            ratio_score = 0.4 * (1.0 - min(1.0, abs(ratio - ratio_target) / ratio_target))
            
            # Overall score
            score = dr_score + round_score + ratio_score
            
            # Add to candidates
            ranges.append({
                "start": start_freq,
                "end": end_freq,
                "score": score
            })
    
    # Find best range
    if ranges:
        best_range = max(ranges, key=lambda x: x["score"])
        optimal_start = best_range["start"]
        optimal_end = best_range["end"]
        
        # Calculate detailed metrics
        metrics = {
            "alignment_score": best_range["score"],
            "start_digital_root": calculate_digital_root(int(optimal_start * 10)),
            "end_digital_root": calculate_digital_root(int(optimal_end * 10)),
            "frequency_ratio": optimal_end / optimal_start,
            "target_ratio": properties["transition_ratio"],
            "preferred_roots": properties["preferred_roots"]
        }
        
        return optimal_start, optimal_end, metrics
    else:
        # Default values if no good range found
        return min_freq, min_freq * 3, {
            "alignment_score": 0.0,
            "start_digital_root": calculate_digital_root(int(min_freq * 10)),
            "end_digital_root": calculate_digital_root(int(min_freq * 3 * 10)),
            "frequency_ratio": 3.0,
            "target_ratio": properties["transition_ratio"],
            "preferred_roots": properties["preferred_roots"]
        }

def render_logarithmic_granularity_section():
    """Render the logarithmic granularity transition section in the UI."""
    
    st.markdown("""
    ## Logarithmic Granularity Transition Analysis
    
    This experimental module analyzes the logarithmic transitions between resonant states
    in fractal systems. By mapping the transitions between cymatic patterns at different 
    frequencies, we can identify optimal pathways for fluid resonance, coherence, and
    density optimization.
    
    The system uses Tesla's 3-6-9 principles to identify key resonant frequencies and
    establishes gravitational gradient alignment through cymatics.
    """)
    
    # Create tabs for different sections
    tab1, tab2 = st.tabs(["Transition Curve Analysis", "Cymatic Pattern Transitions"])
    
    with tab1:
        st.markdown("""
        ### Transition Curve Analysis
        
        The transition curve visualizes how energy flows between resonant states across a
        frequency range. Points of resonance occur at specific frequencies that align with
        natural harmonic principles, particularly at Tesla numbers (3, 6, 9) and their multiples.
        """)
        
        # Frequency range selection
        col1, col2 = st.columns(2)
        
        with col1:
            # Option to find optimal range for fractal type
            use_optimal = st.checkbox(
                "Find Optimal Frequency Range",
                value=True,
                help="Automatically find the optimal frequency range for the selected fractal type"
            )
            
            fractal_type = st.selectbox(
                "Fractal Type",
                ["Mandelbrot Set", "Julia Set", "Sierpinski Triangle", "Koch Snowflake", "Menger Sponge"],
                help="The fractal type to analyze"
            )
        
        with col2:
            # Manual frequency range selection
            min_freq = st.slider(
                "Minimum Frequency", 
                min_value=1.0, 
                max_value=20.0, 
                value=3.0, 
                step=0.1,
                disabled=use_optimal,
                help="Starting frequency for the transition analysis"
            )
            
            max_freq = st.slider(
                "Maximum Frequency", 
                min_value=min_freq + 0.1, 
                max_value=30.0, 
                value=min(30.0, min_freq * 3), 
                step=0.1,
                disabled=use_optimal,
                help="Ending frequency for the transition analysis"
            )
        
        # Additional options
        col1, col2 = st.columns(2)
        
        with col1:
            resolution = st.slider(
                "Curve Resolution",
                min_value=50,
                max_value=500,
                value=200,
                step=50,
                help="Number of points to calculate in the transition curve"
            )
            
            tesla_weighted = st.checkbox(
                "Apply Tesla Weighting",
                value=True,
                help="Apply special weighting to Tesla numbers (3, 6, 9)"
            )
        
        with col2:
            log_scale = st.checkbox(
                "Use Logarithmic Scale",
                value=True,
                help="Use logarithmic scaling for frequency axis"
            )
        
        # Generate transition curve
        if st.button("Generate Transition Curve", use_container_width=True):
            with st.spinner("Analyzing logarithmic transition curves..."):
                try:
                    # Find optimal range if requested
                    if use_optimal:
                        start_freq, end_freq, metrics = calculate_optimal_transition_range(
                            fractal_type=fractal_type,
                            min_freq=1.0,
                            max_freq=30.0
                        )
                        
                        # Display optimal range information
                        st.success(f"""
                        **Optimal Frequency Range for {fractal_type}:**  
                        {start_freq:.2f} Hz (DR: {metrics['start_digital_root']}) → 
                        {end_freq:.2f} Hz (DR: {metrics['end_digital_root']})  
                        Frequency Ratio: {metrics['frequency_ratio']:.2f} (Target: {metrics['target_ratio']:.1f})  
                        Alignment Score: {metrics['alignment_score']:.2f}
                        """)
                    else:
                        start_freq = min_freq
                        end_freq = max_freq
                    
                    # Generate transition curve
                    x_range, curve, resonance_points = generate_transition_curve(
                        start_freq=start_freq,
                        end_freq=end_freq,
                        tesla_weighted=tesla_weighted,
                        resolution=resolution,
                        log_scale=log_scale
                    )
                    
                    # Visualize transition curve
                    fig = visualize_transition_curve(
                        x_range=x_range,
                        curve=curve,
                        resonance_points=resonance_points,
                        tesla_weighted=tesla_weighted,
                        log_scale=log_scale
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Display resonant points
                    if resonance_points:
                        st.subheader("Resonant Frequencies")
                        
                        # Create table of resonant points
                        resonance_data = []
                        for x, y in resonance_points:
                            dr = calculate_digital_root(int(x * 10))
                            tesla_alignment = "Yes" if dr in [3, 6, 9] else "No"
                            resonance_data.append({
                                "Frequency": f"{x:.2f} Hz",
                                "Digital Root": dr,
                                "Tesla Alignment": tesla_alignment,
                                "Resonance Strength": f"{y:.2f}"
                            })
                        
                        df = pd.DataFrame(resonance_data)
                        st.dataframe(df, use_container_width=True, hide_index=True)
                        
                        # Add interpretation
                        if any(calculate_digital_root(int(x[0] * 10)) in [3, 6, 9] for x in resonance_points):
                            st.success("""
                            **Analysis:** The transition curve shows strong resonance at Tesla-aligned frequencies
                            (with digital roots 3, 6, and 9). These points represent optimal states for
                            information transfer in the fractal system.
                            """)
                        else:
                            st.info("""
                            **Analysis:** The selected frequency range does not contain strong Tesla-aligned
                            resonance points. Consider adjusting the range to include frequencies with
                            digital roots of 3, 6, or 9 for optimal resonance.
                            """)
                    else:
                        st.warning("No significant resonance points detected in this frequency range.")
                    
                except Exception as e:
                    st.error(f"Error generating transition curve: {str(e)}")
    
    with tab2:
        st.markdown("""
        ### Cymatic Pattern Transitions
        
        This analysis shows how cymatic patterns evolve across a frequency range, revealing
        the formation of nodal points that correspond to resonant structures in the fractal system.
        
        The transition quality metrics measure how well the patterns maintain stable nodal arrangements,
        align with Tesla principles, and follow logarithmic scaling laws.
        """)
        
        # Frequency range selection
        col1, col2 = st.columns(2)
        
        with col1:
            # Option to find optimal range for fractal type
            use_optimal_cymatic = st.checkbox(
                "Find Optimal Frequency Range for Patterns",
                value=True,
                help="Automatically find the optimal frequency range for the selected fractal type"
            )
            
            fractal_type_cymatic = st.selectbox(
                "Fractal Type for Patterns",
                ["Mandelbrot Set", "Julia Set", "Sierpinski Triangle", "Koch Snowflake", "Menger Sponge"],
                help="The fractal type to analyze"
            )
        
        with col2:
            # Manual frequency range selection
            min_freq_cymatic = st.slider(
                "Minimum Pattern Frequency", 
                min_value=1.0, 
                max_value=20.0, 
                value=3.0, 
                step=0.1,
                disabled=use_optimal_cymatic,
                help="Starting frequency for pattern analysis"
            )
            
            max_freq_cymatic = st.slider(
                "Maximum Pattern Frequency", 
                min_value=min_freq_cymatic + 0.1, 
                max_value=30.0, 
                value=min(30.0, min_freq_cymatic * 3), 
                step=0.1,
                disabled=use_optimal_cymatic,
                help="Ending frequency for pattern analysis"
            )
            
            num_steps = st.slider(
                "Number of Pattern Steps",
                min_value=3,
                max_value=9,
                value=5,
                help="Number of frequency steps to analyze"
            )
        
        # Generate cymatic pattern transitions
        if st.button("Analyze Cymatic Patterns", use_container_width=True):
            with st.spinner("Analyzing cymatic pattern transitions..."):
                try:
                    # Find optimal range if requested
                    if use_optimal_cymatic:
                        start_freq, end_freq, metrics = calculate_optimal_transition_range(
                            fractal_type=fractal_type_cymatic,
                            min_freq=1.0,
                            max_freq=30.0
                        )
                        
                        # Display optimal range information
                        st.success(f"""
                        **Optimal Frequency Range for {fractal_type_cymatic}:**  
                        {start_freq:.2f} Hz (DR: {metrics['start_digital_root']}) → 
                        {end_freq:.2f} Hz (DR: {metrics['end_digital_root']})  
                        Frequency Ratio: {metrics['frequency_ratio']:.2f} (Target: {metrics['target_ratio']:.1f})
                        """)
                    else:
                        start_freq = min_freq_cymatic
                        end_freq = max_freq_cymatic
                    
                    # Analyze cymatic transitions
                    freq_points, patterns, nodal_points_list, transition_metrics = analyze_cymatic_transitions(
                        start_freq=start_freq,
                        end_freq=end_freq,
                        num_steps=num_steps,
                        resolution=100
                    )
                    
                    # Visualize transition patterns
                    fig = visualize_cymatic_transitions(
                        freq_points=freq_points,
                        patterns=patterns,
                        nodal_points_list=nodal_points_list,
                        transition_metrics=transition_metrics
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Display metrics
                    st.subheader("Transition Quality Metrics")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric(
                            "Stability",
                            f"{transition_metrics['stability']:.2f}",
                            help="How consistently nodal points maintain positions across frequency changes"
                        )
                    
                    with col2:
                        st.metric(
                            "Resonance",
                            f"{transition_metrics['resonance']:.2f}",
                            help="How well the frequencies align with Tesla principles"
                        )
                    
                    with col3:
                        st.metric(
                            "Logarithmic Alignment",
                            f"{transition_metrics['logarithmic_alignment']:.2f}",
                            help="How well nodal points follow logarithmic scaling laws"
                        )
                    
                    # Overall quality analysis
                    quality = transition_metrics["overall_quality"]
                    
                    if quality > 0.8:
                        st.success(f"""
                        **Excellent Transition Quality ({quality:.2f})**: This frequency range shows 
                        exceptional alignment with the natural resonant properties of {fractal_type_cymatic}.
                        The transitions between states follow logarithmic scaling laws and maintain stable
                        nodal arrangements with strong Tesla alignment.
                        """)
                    elif quality > 0.6:
                        st.success(f"""
                        **Good Transition Quality ({quality:.2f})**: This frequency range shows 
                        good alignment with the natural properties of {fractal_type_cymatic}.
                        The transitions generally follow expected patterns with moderate stability.
                        """)
                    elif quality > 0.4:
                        st.info(f"""
                        **Moderate Transition Quality ({quality:.2f})**: This frequency range shows 
                        some alignment with the natural properties of {fractal_type_cymatic},
                        but could be improved with better frequency selection.
                        """)
                    else:
                        st.warning(f"""
                        **Low Transition Quality ({quality:.2f})**: This frequency range shows 
                        poor alignment with the natural properties of {fractal_type_cymatic}.
                        Consider using the optimal frequency range option.
                        """)
                    
                    # Technical details
                    with st.expander("Technical Details"):
                        st.markdown("""
                        ### Logarithmic Granularity Analysis
                        
                        The analysis identifies how cymatic patterns transition across frequency ranges by:
                        
                        1. **Nodal Point Identification**: Identifying stable points in standing wave patterns
                        2. **Digital Root Analysis**: Applying Tesla's 3-6-9 principles to find resonant frequencies
                        3. **Transition Stability**: Measuring how consistently nodal structures maintain their form
                        4. **Logarithmic Scaling**: Evaluating how well transitions follow logarithmic gradients
                        
                        The optimal frequency range provides the smoothest transition between resonant states
                        while maintaining alignment with the natural mathematical properties of the fractal type.
                        """)
                        
                        # Show frequency details
                        st.subheader("Frequency Points")
                        freq_data = []
                        for i, freq in enumerate(freq_points):
                            dr = calculate_digital_root(int(freq * 10))
                            tesla = "Yes" if dr in [3, 6, 9] else "No"
                            nodes = len(nodal_points_list[i]) if i < len(nodal_points_list) else 0
                            
                            freq_data.append({
                                "Frequency": f"{freq:.2f} Hz",
                                "Digital Root": dr,
                                "Tesla Aligned": tesla,
                                "Nodal Points": nodes
                            })
                        
                        df = pd.DataFrame(freq_data)
                        st.dataframe(df, use_container_width=True, hide_index=True)
                        
                except Exception as e:
                    st.error(f"Error analyzing cymatic patterns: {str(e)}")
    
    # Technical explanation
    with st.expander("Understanding Logarithmic Granularity Transitions"):
        st.markdown("""
        ## Theoretical Background
        
        The logarithmic granularity transition system maps the continuous flow between resonant states
        in fractal systems. This approach is based on several key principles:
        
        ### 1. Tesla's 3-6-9 Resonance Principle
        
        Nikola Tesla's famous quote "If you only knew the magnificence of the 3, 6, and 9, then you
        would have a key to the universe" is implemented through digital root analysis. Frequencies
        with digital roots of 3, 6, and 9 create special resonant patterns that maximize information
        transfer and create harmonic standing waves.
        
        ### 2. Euler's Logarithmic Gradient
        
        The transition curve is modeled using an Euler-inspired logarithmic function that combines
        logarithmic scaling with harmonic oscillation. This creates smooth transitions between
        discrete resonant states while preserving logarithmic relationships.
        
        ### 3. Cymatic Pattern Formation
        
        Cymatics reveals how vibration organizes matter into geometric patterns. By analyzing how
        these patterns change across frequencies, we can identify natural resonant structures that
        align with fractal geometries. The nodal points in these patterns represent stable energy
        states in the gravitational gradient.
        
        ### 4. Fractal-Specific Alignment
        
        Different fractal types have unique mathematical properties that align with specific
        frequency ratios and resonant patterns:
        
        - **Mandelbrot Set**: Aligns with base-3 frequency ratios due to its cardioid structure
        - **Julia Set**: Prefers base-2 frequency scaling matching its binary bifurcation patterns
        - **Sierpinski Triangle**: Naturally resonates with ternary (base-3) frequency ratios
        - **Koch Snowflake**: Aligns with quaternary (base-4) frequency relationships
        - **Menger Sponge**: Optimally structured around 3^3 (27) nodal arrangements
        
        ### 5. Gravitational Gradient Mapping
        
        The system identifies how resonant structures align with logarithmic gravitational gradients,
        creating a continuous transition curve between stable states. This provides a mathematical
        framework for optimizing information density and coherence across dimensional boundaries.
        """)
        
        st.info("""
        **Practical Applications**: This approach enables optimization of node placement in fractal
        systems by identifying natural resonant structures that maximize information density and
        minimize energy loss during transitions between states. By aligning node configurations
        with these natural patterns, we can create more efficient and coherent fractal systems.
        """)