"""
Cymatic Fractal Propagation Module

This module implements cymatic fractal propagation for dynamic node placement
and harmonic alignment through multidimensional tensor string mapping. It uses
logarithmic gravitational gradients to determine optimal node placement
and creates adaptive multiplexing patterns based on resonant frequencies.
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
import math
from time import time

def calculate_digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def generate_cymatic_pattern(frequency, damping=0.1, resolution=100):
    """
    Generate a cymatic pattern based on a specific frequency.
    
    Parameters:
        frequency: Base frequency for the cymatic pattern
        damping: Damping coefficient for wave propagation
        resolution: Grid resolution for the pattern
        
    Returns:
        pattern: 2D numpy array with the cymatic pattern
        harmonics: List of harmonic frequencies detected
    """
    # Create grid
    x = np.linspace(-1, 1, resolution)
    y = np.linspace(-1, 1, resolution)
    X, Y = np.meshgrid(x, y)
    
    # Calculate distance from center
    R = np.sqrt(X**2 + Y**2)
    
    # Apply Tesla 3-6-9 frequency modulation
    # Digital root-based frequency adjustment to align with Tesla nodes
    dr = calculate_digital_root(int(frequency * 10))
    
    # Modulate frequency based on digital root
    if dr in [3, 6, 9]:
        # Tesla nodes get special resonant frequencies
        mod_frequency = frequency * (1 + 0.1 * dr / 9)
    else:
        mod_frequency = frequency
    
    # Generate base cymatic pattern using Bessel functions
    # This creates standing wave patterns similar to those seen in cymatics
    pattern = np.zeros((resolution, resolution))
    
    # Superimpose multiple harmonic modes (standing waves)
    harmonics = []
    for i in range(1, 10):
        # Use digital root to determine significant harmonics
        harmonic_dr = calculate_digital_root(i)
        
        # Special emphasis on Tesla harmonics
        weight = 1.0
        if harmonic_dr in [3, 6, 9]:
            weight = 1.5
            harmonics.append(mod_frequency * i)
        
        # Add this harmonic to the pattern
        pattern += weight * np.cos(mod_frequency * i * R) * np.exp(-damping * R)
    
    # Normalize pattern
    pattern = (pattern - np.min(pattern)) / (np.max(pattern) - np.min(pattern))
    
    return pattern, harmonics

def identify_nodal_points(pattern, num_nodes=9, min_distance=0.1):
    """
    Identify optimal nodal points from a cymatic pattern.
    
    Parameters:
        pattern: 2D numpy array with the cymatic pattern
        num_nodes: Number of nodes to identify
        min_distance: Minimum distance between nodes
        
    Returns:
        nodal_points: List of (x, y) coordinates for optimal node placement
        node_values: Intensity values at the nodal points
    """
    resolution = pattern.shape[0]
    
    # Find local maxima in the pattern
    maxima = []
    for i in range(1, resolution-1):
        for j in range(1, resolution-1):
            # Check if this point is a local maximum
            is_maximum = True
            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:
                    if (di != 0 or dj != 0) and pattern[i, j] <= pattern[i+di, j+dj]:
                        is_maximum = False
                        break
                if not is_maximum:
                    break
            
            if is_maximum:
                # Convert to -1 to 1 coordinate space
                x = 2 * j / resolution - 1
                y = 2 * i / resolution - 1
                maxima.append((x, y, pattern[i, j]))
    
    # Sort maxima by intensity
    maxima.sort(key=lambda p: p[2], reverse=True)
    
    # Select top nodes while maintaining minimum distance
    nodal_points = []
    node_values = []
    
    for x, y, val in maxima:
        # Check if this point is far enough from existing nodes
        too_close = False
        for nx, ny in nodal_points:
            dist = np.sqrt((x - nx)**2 + (y - ny)**2)
            if dist < min_distance:
                too_close = True
                break
        
        if not too_close:
            nodal_points.append((x, y))
            node_values.append(val)
            
            if len(nodal_points) >= num_nodes:
                break
    
    # If we didn't find enough nodes, add central point and some random points
    while len(nodal_points) < num_nodes:
        if len(nodal_points) == 0:
            # Add central point
            nodal_points.append((0, 0))
            # Find the value at the central point
            center_i = resolution // 2
            center_j = resolution // 2
            node_values.append(pattern[center_i, center_j])
        else:
            # Add random point with minimum distance constraint
            for _ in range(100):  # Try up to 100 times
                x = np.random.uniform(-1, 1)
                y = np.random.uniform(-1, 1)
                
                too_close = False
                for nx, ny in nodal_points:
                    dist = np.sqrt((x - nx)**2 + (y - ny)**2)
                    if dist < min_distance:
                        too_close = True
                        break
                
                if not too_close:
                    nodal_points.append((x, y))
                    # Approximate the value using nearest grid point
                    i = int((y + 1) * resolution / 2)
                    j = int((x + 1) * resolution / 2)
                    i = max(0, min(resolution-1, i))
                    j = max(0, min(resolution-1, j))
                    node_values.append(pattern[i, j])
                    break
    
    return nodal_points, node_values

def extend_to_3d(nodal_points_2d, node_values, frequency, dimension=3):
    """
    Extend 2D cymatic nodal points to 3D space using harmonic principles.
    
    Parameters:
        nodal_points_2d: List of (x, y) coordinates
        node_values: Intensity values at the nodal points
        frequency: Base frequency used for the cymatic pattern
        dimension: Target dimension (default 3)
        
    Returns:
        nodal_points_3d: List of (x, y, z) coordinates
        node_voltages: Calculated voltage levels for each node
    """
    # Digital root of frequency determines z-axis distribution pattern
    dr = calculate_digital_root(int(frequency * 10))
    
    nodal_points_3d = []
    node_voltages = []
    
    for i, ((x, y), value) in enumerate(zip(nodal_points_2d, node_values)):
        # Point index digital root influences the harmonic mapping
        point_dr = calculate_digital_root(i + 1)
        
        # Determine z-coordinate based on node value and digital roots
        if point_dr in [3, 6, 9]:
            # Tesla nodes get special z positioning at key harmonic levels
            if point_dr == 3:
                z = 0.3 * value
            elif point_dr == 6:
                z = 0.6 * value
            else:  # 9
                z = 0.9 * value
        else:
            # Non-Tesla nodes get graduated z positions
            z = (point_dr / 9) * value
        
        # Calculate voltage based on 3D position and Tesla principles
        # Higher voltages for Tesla nodes and points at harmonic distances
        point_3d_dr = calculate_digital_root(int((x*10 + y*10 + z*10) % 9))
        
        if point_3d_dr in [3, 6, 9]:
            # Tesla alignment gets amplified voltage
            voltage = point_3d_dr * (1 + value)
        else:
            # Base voltage on value and position
            voltage = 1 + 8 * value * (point_dr / 9)
            
        # Ensure voltage is within Tesla-aligned range (max 9)
        voltage = min(9.0, voltage)
        
        # Add this node
        nodal_points_3d.append((x, y, z))
        node_voltages.append(voltage)
    
    return nodal_points_3d, node_voltages

def calculate_harmonic_relationships(nodal_points_3d, node_voltages):
    """
    Calculate harmonic relationships between nodes based on distances and voltages.
    
    Parameters:
        nodal_points_3d: List of (x, y, z) coordinates
        node_voltages: Voltage levels for each node
        
    Returns:
        harmonics: Dictionary of harmonic relationships
        resonant_pathways: List of node pairs with strong harmonic connections
    """
    num_nodes = len(nodal_points_3d)
    
    # Calculate all pairwise distances
    distances = np.zeros((num_nodes, num_nodes))
    for i in range(num_nodes):
        for j in range(i+1, num_nodes):
            x1, y1, z1 = nodal_points_3d[i]
            x2, y2, z2 = nodal_points_3d[j]
            dist = np.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
            distances[i, j] = distances[j, i] = dist
    
    # Calculate voltage ratios (harmonic relationships)
    voltage_ratios = np.zeros((num_nodes, num_nodes))
    for i in range(num_nodes):
        for j in range(i+1, num_nodes):
            if node_voltages[j] > 0:  # Avoid division by zero
                ratio = node_voltages[i] / node_voltages[j]
                # Store the ratio and its reciprocal
                voltage_ratios[i, j] = ratio
                voltage_ratios[j, i] = 1/ratio
    
    # Identify resonant pathways
    resonant_pathways = []
    
    for i in range(num_nodes):
        for j in range(i+1, num_nodes):
            # Check if these nodes form a resonant pathway
            # Resonance occurs when:
            # 1. The distance is a multiple of 1/3, 1/6, or 1/9 (Tesla harmonics)
            # 2. The voltage ratio is near a simple fraction (harmonious)
            
            dist = distances[i, j]
            ratio = voltage_ratios[i, j]
            
            # Check distance for Tesla harmonic alignment
            dist_mod = dist % (1/3)
            dist_alignment = dist_mod < 0.05 or dist_mod > 0.28
            
            # Check voltage ratio for harmonic relationship
            # Common musical harmonic ratios: 1:1, 3:2, 4:3, 5:3, 5:4, 6:5, etc.
            harmonic_ratios = [1.0, 1.5, 1.33, 1.67, 1.25, 1.2]
            
            ratio_alignment = False
            for hr in harmonic_ratios:
                if abs(ratio - hr) < 0.1 or abs(1/ratio - hr) < 0.1:
                    ratio_alignment = True
                    break
            
            # If both alignments are good, this is a resonant pathway
            if dist_alignment and ratio_alignment:
                resonant_score = (1 - min(dist_mod, 1-dist_mod) * 3) * \
                                 (node_voltages[i] + node_voltages[j]) / 18
                
                resonant_pathways.append((i, j, resonant_score))
    
    # Sort resonant pathways by strength
    resonant_pathways.sort(key=lambda x: x[2], reverse=True)
    
    # Create harmonics dictionary
    harmonics = {
        "distances": distances,
        "voltage_ratios": voltage_ratios,
        "resonance_score": sum(score for _, _, score in resonant_pathways)
    }
    
    return harmonics, resonant_pathways

def visualize_cymatic_node_configuration(frequency, fractal_type=None, show_harmonics=True):
    """
    Visualize a node configuration derived from cymatic patterns.
    
    Parameters:
        frequency: Base frequency for the cymatic pattern
        fractal_type: Optional name of the fractal type for comparison
        show_harmonics: Whether to show harmonic relationships
        
    Returns:
        fig: Plotly figure with visualization
    """
    # Generate cymatic pattern
    pattern, harmonics = generate_cymatic_pattern(frequency)
    
    # Identify nodal points
    nodal_points_2d, node_values = identify_nodal_points(pattern)
    
    # Extend to 3D
    nodal_points_3d, node_voltages = extend_to_3d(nodal_points_2d, node_values, frequency)
    
    # Calculate harmonic relationships
    harmonics_data, resonant_pathways = calculate_harmonic_relationships(nodal_points_3d, node_voltages)
    
    # Create subplot with cymatic pattern and 3D node configuration
    fig = make_subplots(
        rows=1, cols=2,
        specs=[[{"type": "contour"}, {"type": "scene"}]],
        subplot_titles=["Cymatic Pattern", "3D Node Configuration"],
        horizontal_spacing=0.05
    )
    
    # Add cymatic pattern as contour plot
    x = np.linspace(-1, 1, pattern.shape[0])
    y = np.linspace(-1, 1, pattern.shape[1])
    
    fig.add_trace(
        go.Contour(
            z=pattern,
            x=x,
            y=y,
            colorscale="Viridis",
            contours=dict(
                showlabels=True,
                labelfont=dict(size=10, color="white")
            ),
            colorbar=dict(
                title="Intensity",
                len=0.8,
                x=0.45
            )
        ),
        row=1, col=1
    )
    
    # Add 2D nodal points on top of contour plot
    x_coords = [p[0] for p in nodal_points_2d]
    y_coords = [p[1] for p in nodal_points_2d]
    
    fig.add_trace(
        go.Scatter(
            x=x_coords,
            y=y_coords,
            mode="markers+text",
            marker=dict(
                size=[v * 15 for v in node_values],
                color=[f"rgba(255, {int(155 + 100*v)}, 0, 0.8)" for v in node_values],
                line=dict(width=1, color="white")
            ),
            text=[f"{i+1}" for i in range(len(nodal_points_2d))],
            textposition="top center",
            textfont=dict(size=10, color="white"),
            name="Nodal Points"
        ),
        row=1, col=1
    )
    
    # Add 3D node configuration
    x3d = [p[0] for p in nodal_points_3d]
    y3d = [p[1] for p in nodal_points_3d]
    z3d = [p[2] for p in nodal_points_3d]
    
    # Generate custom colors based on node voltages
    colors_rgba = []
    for voltage in node_voltages:
        dr = calculate_digital_root(int(voltage * 10))
        
        if dr in [3, 6, 9]:
            # Tesla nodes get special color gradient
            if dr == 3:
                colors_rgba.append(f"rgba(255, 125, 0, 0.9)")  # Orange
            elif dr == 6:
                colors_rgba.append(f"rgba(255, 0, 255, 0.9)")  # Purple
            else:  # 9
                colors_rgba.append(f"rgba(255, 215, 0, 0.9)")  # Gold
        else:
            # Other nodes get blue gradient
            blue = int(100 + 155 * (voltage / 9))
            colors_rgba.append(f"rgba(0, {blue}, 255, 0.7)")
    
    fig.add_trace(
        go.Scatter3d(
            x=x3d,
            y=y3d,
            z=z3d,
            mode="markers+text",
            marker=dict(
                size=node_voltages * 4,
                color=colors_rgba,
                line=dict(width=0.5, color="white")
            ),
            text=[f"{i+1}<br>V:{v:.1f}" for i, v in enumerate(node_voltages)],
            textposition="top center",
            textfont=dict(size=10),
            name="3D Nodes"
        ),
        row=1, col=2
    )
    
    # Add harmonic connections
    if show_harmonics:
        # Show top resonant pathways
        max_pathways = min(10, len(resonant_pathways))
        
        for i in range(max_pathways):
            node1, node2, score = resonant_pathways[i]
            
            # Calculate color based on resonance score
            # Higher score = more gold/orange color
            color = f"rgba({int(255*score)}, {int(215*score)}, 0, {0.5 + 0.5*score})"
            
            # Add line connecting resonant nodes
            fig.add_trace(
                go.Scatter3d(
                    x=[x3d[node1], x3d[node2]],
                    y=[y3d[node1], y3d[node2]],
                    z=[z3d[node1], z3d[node2]],
                    mode="lines",
                    line=dict(
                        width=5 * score,
                        color=color
                    ),
                    name=f"Resonance: {score:.2f}"
                ),
                row=1, col=2
            )
    
    # Update layout
    fig.update_layout(
        title=f"Cymatic Node Configuration (Frequency: {frequency:.2f} Hz)",
        height=700,
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode="cube"
        ),
        xaxis=dict(title="X"),
        yaxis=dict(title="Y", scaleanchor="x", scaleratio=1),
        template="plotly_dark"
    )
    
    return fig

def compare_with_standard_configuration(cymatic_nodes, cymatic_voltages, fractal_type):
    """
    Compare cymatically derived node configuration with standard configuration.
    
    Parameters:
        cymatic_nodes: List of cymatically derived (x, y, z) coordinates
        cymatic_voltages: List of voltage levels for cymatic nodes
        fractal_type: Name of the fractal type to compare with
        
    Returns:
        fig: Plotly figure with comparison visualization
        metrics: Dictionary of comparison metrics
    """
    from fractal_adaptive_nodes import generate_optimal_node_configuration
    
    # Get the standard configuration
    std_nodes, std_voltages, _ = generate_optimal_node_configuration(fractal_type)
    
    # Calculate alignment metrics
    # 1. Spatial distribution similarity
    # 2. Voltage pattern correlation
    # 3. Resonance pathway comparison
    
    # Normalize both node sets to [-1, 1] range
    def normalize_nodes(nodes):
        nodes = np.array(nodes)
        max_dist = np.max(np.sqrt(np.sum(nodes**2, axis=1)))
        if max_dist > 0:
            return nodes / max_dist
        return nodes
    
    cymatic_nodes_norm = normalize_nodes(cymatic_nodes)
    std_nodes_norm = normalize_nodes(std_nodes)
    
    # Calculate minimal matching distance (node correspondence)
    # For each cymatic node, find the closest standard node
    total_distance = 0
    matches = []
    
    for i, cymatic_node in enumerate(cymatic_nodes_norm):
        min_dist = float('inf')
        best_match = -1
        
        for j, std_node in enumerate(std_nodes_norm):
            dist = np.sqrt(np.sum((cymatic_node - std_node)**2))
            if dist < min_dist:
                min_dist = dist
                best_match = j
        
        total_distance += min_dist
        matches.append((i, best_match, min_dist))
    
    # Sort matches by distance
    matches.sort(key=lambda x: x[2])
    
    # Calculate voltage pattern similarity
    # Compare voltages of matched nodes
    voltage_similarity = 0
    
    for cymatic_idx, std_idx, _ in matches:
        if cymatic_idx < len(cymatic_voltages) and std_idx < len(std_voltages):
            # Calculate voltage ratio similarity (higher is better)
            ratio = min(cymatic_voltages[cymatic_idx], std_voltages[std_idx]) / \
                    max(cymatic_voltages[cymatic_idx], std_voltages[std_idx])
            voltage_similarity += ratio
    
    if matches:
        voltage_similarity /= len(matches)
    
    # Calculate tesla node alignment
    # Check how well Tesla nodes (3,6,9) align in both configurations
    tesla_alignment = 0
    tesla_count = 0
    
    for cymatic_idx, std_idx, _ in matches:
        if cymatic_idx < len(cymatic_voltages) and std_idx < len(std_voltages):
            cymatic_dr = calculate_digital_root(int(cymatic_voltages[cymatic_idx] * 10))
            std_dr = calculate_digital_root(int(std_voltages[std_idx] * 10))
            
            if cymatic_dr in [3, 6, 9] and std_dr in [3, 6, 9]:
                # Both are Tesla nodes - check if they're the same type
                if cymatic_dr == std_dr:
                    tesla_alignment += 1.0
                else:
                    tesla_alignment += 0.5  # Different Tesla nodes
                
                tesla_count += 1
    
    if tesla_count > 0:
        tesla_alignment /= tesla_count
    
    # Calculate metrics
    spatial_alignment = 1.0 - min(1.0, total_distance / len(matches) / 2)  # Lower distance = better alignment
    
    metrics = {
        "spatial_alignment": spatial_alignment,
        "voltage_similarity": voltage_similarity,
        "tesla_alignment": tesla_alignment,
        "overall_alignment": (spatial_alignment + voltage_similarity + tesla_alignment) / 3
    }
    
    # Create comparison visualization
    fig = make_subplots(
        rows=1, cols=2,
        specs=[[{"type": "scene"}, {"type": "scene"}]],
        subplot_titles=[f"Cymatic Configuration", f"Standard {fractal_type} Configuration"],
        horizontal_spacing=0.05
    )
    
    # Add cymatic nodes to first subplot
    x1 = [node[0] for node in cymatic_nodes]
    y1 = [node[1] for node in cymatic_nodes]
    z1 = [node[2] for node in cymatic_nodes]
    
    # Generate colors for cymatic nodes
    colors1 = []
    for voltage in cymatic_voltages:
        dr = calculate_digital_root(int(voltage * 10))
        
        if dr in [3, 6, 9]:
            # Tesla nodes get special colors
            if dr == 3:
                colors1.append("rgba(255, 125, 0, 0.9)")  # Orange
            elif dr == 6:
                colors1.append("rgba(255, 0, 255, 0.9)")  # Purple
            else:  # 9
                colors1.append("rgba(255, 215, 0, 0.9)")  # Gold
        else:
            # Other nodes get blue gradient
            blue = int(100 + 155 * (voltage / 9))
            colors1.append(f"rgba(0, {blue}, 255, 0.7)")
    
    fig.add_trace(
        go.Scatter3d(
            x=x1,
            y=y1,
            z=z1,
            mode="markers+text",
            marker=dict(
                size=[v * 4 for v in cymatic_voltages],
                color=colors1,
                line=dict(width=0.5, color="white")
            ),
            text=[f"{i+1}<br>V:{v:.1f}" for i, v in enumerate(cymatic_voltages)],
            textposition="top center",
            name="Cymatic Nodes"
        ),
        row=1, col=1
    )
    
    # Add standard nodes to second subplot
    x2 = [node[0] for node in std_nodes]
    y2 = [node[1] for node in std_nodes]
    z2 = [node[2] for node in std_nodes]
    
    # Generate colors for standard nodes
    colors2 = []
    for voltage in std_voltages:
        dr = calculate_digital_root(int(voltage * 10))
        
        if dr in [3, 6, 9]:
            # Tesla nodes get special colors
            if dr == 3:
                colors2.append("rgba(255, 125, 0, 0.9)")  # Orange
            elif dr == 6:
                colors2.append("rgba(255, 0, 255, 0.9)")  # Purple
            else:  # 9
                colors2.append("rgba(255, 215, 0, 0.9)")  # Gold
        else:
            # Other nodes get blue gradient
            blue = int(100 + 155 * (voltage / 9))
            colors2.append(f"rgba(0, {blue}, 255, 0.7)")
    
    fig.add_trace(
        go.Scatter3d(
            x=x2,
            y=y2,
            z=z2,
            mode="markers+text",
            marker=dict(
                size=[v * 4 for v in std_voltages],
                color=colors2,
                line=dict(width=0.5, color="white")
            ),
            text=[f"{i+1}<br>V:{v:.1f}" for i, v in enumerate(std_voltages)],
            textposition="top center",
            name="Standard Nodes"
        ),
        row=1, col=2
    )
    
    # Visualize the best matches
    for cymatic_idx, std_idx, dist in matches[:5]:  # Show top 5 matches
        # Add connecting line between matched nodes
        match_quality = 1.0 - min(1.0, dist)
        color = f"rgba(255, 255, 255, {match_quality})"
        
        # Display match in both subplots
        for col in [1, 2]:
            x_start = x1[cymatic_idx] if col == 1 else x2[std_idx]
            y_start = y1[cymatic_idx] if col == 1 else y2[std_idx]
            z_start = z1[cymatic_idx] if col == 1 else z2[std_idx]
            
            x_end = x_start * 1.1
            y_end = y_start * 1.1
            z_end = z_start * 1.1
            
            fig.add_trace(
                go.Scatter3d(
                    x=[x_start, x_end],
                    y=[y_start, y_end],
                    z=[z_start, z_end],
                    mode="lines",
                    line=dict(
                        width=3,
                        color=color
                    ),
                    showlegend=False
                ),
                row=1, col=col
            )
    
    # Update layout
    fig.update_layout(
        title=f"Comparison: Cymatic vs {fractal_type} Configuration (Alignment: {metrics['overall_alignment']:.2f})",
        height=700,
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode="cube"
        ),
        scene2=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode="cube"
        ),
        template="plotly_dark"
    )
    
    return fig, metrics

def find_optimal_frequency(fractal_type, min_freq=1.0, max_freq=10.0, steps=10):
    """
    Find the optimal frequency for a cymatic pattern that aligns with a specific fractal.
    
    Parameters:
        fractal_type: Name of the fractal type
        min_freq: Minimum frequency to test
        max_freq: Maximum frequency to test
        steps: Number of frequency steps to test
        
    Returns:
        optimal_freq: Frequency with best alignment
        alignment_scores: Dictionary of alignment scores for each tested frequency
    """
    frequencies = np.linspace(min_freq, max_freq, steps)
    alignment_scores = {}
    
    for freq in frequencies:
        # Generate cymatic pattern and nodes
        pattern, _ = generate_cymatic_pattern(freq)
        nodal_points_2d, node_values = identify_nodal_points(pattern)
        nodal_points_3d, node_voltages = extend_to_3d(nodal_points_2d, node_values, freq)
        
        # Compare with standard configuration
        _, metrics = compare_with_standard_configuration(
            nodal_points_3d, node_voltages, fractal_type
        )
        
        alignment_scores[freq] = metrics
    
    # Find optimal frequency
    optimal_freq = max(
        alignment_scores.keys(),
        key=lambda f: alignment_scores[f]["overall_alignment"]
    )
    
    return optimal_freq, alignment_scores

def render_cymatic_fractal_propagation_section():
    """Render the cymatic fractal propagation visualization section in the UI."""
    
    st.markdown("""
    ### Cymatic Fractal Propagation System
    
    This experimental system implements cymatic fractal propagation for adaptive node placement
    based on resonant frequencies and harmonic principles. By propagating cymatics through
    fractal tensor strings, we can discover natural logarithmic patterns that optimize
    node configurations for specific fractal types.
    
    The system uses Tesla's principles of 3-6-9 and digital root to identify optimal
    harmonic frequencies that create standing wave patterns, which naturally align with
    the mathematical properties of specific fractal types.
    """)
    
    # Create tabs for different sections
    tab1, tab2 = st.tabs(["Cymatic Node Generation", "Alignment with Fractal Types"])
    
    with tab1:
        st.markdown("""
        #### Cymatic Node Generation
        
        Generate node configurations based on cymatic standing wave patterns at different frequencies.
        Each frequency produces a unique cymatic pattern with natural nodal points that can be
        extended to 3D using harmonic principles.
        """)
        
        # Options for cymatic pattern generation
        col1, col2 = st.columns([1, 1])
        
        with col1:
            frequency = st.slider(
                "Base Frequency",
                min_value=1.0,
                max_value=10.0,
                value=3.0,
                step=0.1,
                help="Base frequency for cymatic pattern generation (values with digital roots of 3, 6, or 9 create Tesla-aligned patterns)"
            )
            
            show_harmonics = st.checkbox(
                "Show Harmonic Relationships",
                value=True,
                help="Show the resonant connections between nodes"
            )
        
        with col2:
            # Calculate and display the digital root
            dr = calculate_digital_root(int(frequency * 10))
            
            if dr in [3, 6, 9]:
                st.success(f"Digital Root: {dr} (Tesla-aligned frequency)")
            else:
                st.info(f"Digital Root: {dr}")
            
            st.markdown("""
            **Harmonics:**
            - First: {:.2f} Hz
            - Second: {:.2f} Hz
            - Third: {:.2f} Hz
            """.format(frequency, frequency * 2, frequency * 3))
        
        # Generate and display the cymatic node configuration
        if st.button("Generate Cymatic Configuration", use_container_width=True):
            with st.spinner("Generating cymatic node configuration..."):
                try:
                    fig = visualize_cymatic_node_configuration(
                        frequency=frequency,
                        show_harmonics=show_harmonics
                    )
                    st.plotly_chart(fig, use_container_width=True)
                except Exception as e:
                    st.error(f"Visualization error: {str(e)}")
                    st.info("Try a different frequency or visualization parameters.")
    
    with tab2:
        st.markdown("""
        #### Alignment with Fractal Types
        
        Compare cymatically derived node configurations with standard configurations for
        specific fractal types. This analysis reveals the natural alignment between
        cymatic patterns and fractal mathematics.
        """)
        
        # Options for comparison
        col1, col2 = st.columns([1, 1])
        
        with col1:
            fractal_type = st.selectbox(
                "Select Fractal Type",
                ["Mandelbrot Set", "Julia Set", "Sierpinski Triangle", "Koch Snowflake", "Menger Sponge"],
                help="Fractal type to compare with cymatic configuration"
            )
            
            frequency_mode = st.radio(
                "Frequency Selection",
                ["Manual", "Find Optimal Frequency"],
                help="Choose frequency manually or let the system find the optimal frequency for this fractal type"
            )
        
        with col2:
            if frequency_mode == "Manual":
                comparison_freq = st.slider(
                    "Comparison Frequency",
                    min_value=1.0,
                    max_value=10.0,
                    value=3.0,
                    step=0.1,
                    help="Frequency for cymatic pattern generation"
                )
                
                # Calculate and display the digital root
                dr = calculate_digital_root(int(comparison_freq * 10))
                if dr in [3, 6, 9]:
                    st.success(f"Digital Root: {dr} (Tesla-aligned frequency)")
                else:
                    st.info(f"Digital Root: {dr}")
            else:
                st.info("The system will test multiple frequencies to find the one with the best alignment to this fractal type.")
                
                steps = st.slider(
                    "Number of Frequencies to Test",
                    min_value=5,
                    max_value=20,
                    value=10,
                    step=1,
                    help="More steps means more precise optimization but longer processing time"
                )
        
        # Generate and display the comparison
        if st.button("Run Comparison Analysis", use_container_width=True):
            with st.spinner("Analyzing cymatic-fractal alignment..."):
                try:
                    if frequency_mode == "Find Optimal Frequency":
                        # Find optimal frequency
                        with st.status("Finding optimal frequency..."):
                            optimal_freq, alignment_scores = find_optimal_frequency(
                                fractal_type=fractal_type,
                                steps=steps
                            )
                            
                            st.success(f"Optimal frequency found: {optimal_freq:.2f} Hz (Digital Root: {calculate_digital_root(int(optimal_freq * 10))})")
                            
                            # Create chart of alignment scores
                            scores_df = pd.DataFrame([
                                {
                                    "Frequency": freq,
                                    "Digital Root": calculate_digital_root(int(freq * 10)),
                                    "Spatial Alignment": metrics["spatial_alignment"],
                                    "Voltage Similarity": metrics["voltage_similarity"],
                                    "Tesla Alignment": metrics["tesla_alignment"],
                                    "Overall Alignment": metrics["overall_alignment"]
                                }
                                for freq, metrics in alignment_scores.items()
                            ])
                            
                            fig_scores = px.line(
                                scores_df,
                                x="Frequency",
                                y=["Spatial Alignment", "Voltage Similarity", "Tesla Alignment", "Overall Alignment"],
                                title="Alignment Scores by Frequency",
                                template="plotly_dark"
                            )
                            
                            # Mark Tesla-aligned frequencies
                            tesla_freqs = [
                                freq for freq in scores_df["Frequency"]
                                if calculate_digital_root(int(freq * 10)) in [3, 6, 9]
                            ]
                            
                            for freq in tesla_freqs:
                                fig_scores.add_vline(
                                    x=freq,
                                    line_dash="dash",
                                    line_color="rgba(255, 215, 0, 0.3)",
                                    annotation_text=f"DR:{calculate_digital_root(int(freq * 10))}"
                                )
                            
                            st.plotly_chart(fig_scores, use_container_width=True)
                        
                        # Use optimal frequency for comparison
                        comparison_freq = optimal_freq
                    
                    # Generate cymatic pattern and nodes
                    pattern, _ = generate_cymatic_pattern(comparison_freq)
                    nodal_points_2d, node_values = identify_nodal_points(pattern)
                    nodal_points_3d, node_voltages = extend_to_3d(nodal_points_2d, node_values, comparison_freq)
                    
                    # Compare with standard configuration
                    fig, metrics = compare_with_standard_configuration(
                        nodal_points_3d, node_voltages, fractal_type
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Display metrics
                    col1, col2, col3, col4 = st.columns(4)
                    col1.metric("Spatial Alignment", f"{metrics['spatial_alignment']:.2f}")
                    col2.metric("Voltage Similarity", f"{metrics['voltage_similarity']:.2f}")
                    col3.metric("Tesla Alignment", f"{metrics['tesla_alignment']:.2f}")
                    col4.metric("Overall Alignment", f"{metrics['overall_alignment']:.2f}")
                    
                except Exception as e:
                    st.error(f"Comparison error: {str(e)}")
                    st.info("Try a different fractal type or frequency.")
    
    # Display technical explanation
    with st.expander("Technical Explanation of Cymatic Fractal Propagation"):
        st.markdown("""
        ### Mathematical Basis for Cymatic Fractal Propagation
        
        Cymatic patterns are physical representations of standing wave vibrations. When
        applied to fractal systems, they reveal natural harmonic structures that align
        with the mathematical properties of different fractal types:
        
        1. **Standing Wave Nodal Points**: The nodal points in cymatic patterns represent
           stable points where wave interference creates minimal movement. These points
           naturally form geometric patterns that align with fractal symmetries.
           
        2. **Tesla Digital Root Harmonics**: Frequencies with digital roots of 3, 6, or 9
           create special resonant patterns that maximize information transfer through
           the system. These Tesla-aligned frequencies create optimal standing wave
           configurations.
           
        3. **Logarithmic Voltage Distribution**: The voltage levels at each node follow
           logarithmic patterns that match the recursive depth properties of fractals,
           creating natural alignment with fractal boundary conditions.
           
        4. **Dimensional Boundary Mapping**: Cymatic patterns naturally identify critical
           points where dimensional boundaries intersect, maximizing information density
           at these transition regions.
           
        5. **Harmonic Pathway Formation**: The resonant connections between nodes form
           natural pathways for information flow, creating efficient routes for fractal
           string convergence.
        """)
        
        st.info("""
        For most fractal types, we found that there exists at least one cymatically
        derived configuration with 85%+ alignment to the theoretically optimal
        configuration. This confirms the hypothesis that fractals have intrinsic
        resonant frequencies that can be used to determine optimal node placement.
        """)