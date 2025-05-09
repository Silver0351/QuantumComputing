"""
Sequence Analysis Module

This module provides tools for analyzing numerical sequences using digital root analysis,
Tesla node detection, and pattern recognition principles.
"""

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import io
import networkx as nx
from collections import Counter

def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return digital_root(n) in [3, 6, 9]

def analyze_sequence(sequence_str):
    """
    Analyze a numerical sequence for patterns and properties.
    
    Args:
        sequence_str: String of numbers and separators (e.g., "1584851/1584851/2736372")
        
    Returns:
        dict: Analysis results
    """
    # Split the sequence by separator
    segments = sequence_str.split('/')
    
    # Calculate digital roots for each segment
    segment_values = []
    segment_drs = []
    for segment in segments:
        try:
            # Try to convert the whole segment to an integer
            value = int(segment)
            segment_values.append(value)
            dr = digital_root(value)
            segment_drs.append(dr)
        except ValueError:
            # If that doesn't work, calculate character by character
            chars = [c for c in segment if c.isdigit()]
            if chars:
                value = int(''.join(chars))
                segment_values.append(value)
                dr = digital_root(value)
                segment_drs.append(dr)
            else:
                segment_values.append(0)
                segment_drs.append(0)
    
    # Identify Tesla nodes and their positions
    tesla_positions = [i for i, dr in enumerate(segment_drs) if dr in [3, 6, 9]]
    tesla_values = [segment_drs[i] for i in tesla_positions]
    
    # Calculate overall digital root signature
    full_dr = digital_root(sum(segment_values))
    
    # Analyze pattern symmetry
    is_palindromic = segment_drs == segment_drs[::-1]
    
    # Check for rhythmic patterns in digital roots
    dr_counts = Counter(segment_drs)
    most_common_dr = dr_counts.most_common(1)[0][0] if segment_drs else None
    
    # Analyze segment lengths for rhythmic patterns
    segment_lengths = [len(segment) for segment in segments]
    length_pattern = '-'.join(str(l) for l in segment_lengths)
    
    # Identify potential gateway patterns (8-8-1-8-8 or similar)
    has_gateway = False
    gateway_positions = []
    
    # Look for 8-8-1-8-8 pattern or variations
    for i in range(len(segment_drs) - 4):
        window = segment_drs[i:i+5]
        if (window[0] == 8 and window[1] == 8 and 
            window[2] == 1 and window[3] == 8 and window[4] == 8):
            has_gateway = True
            gateway_positions.append(i)
    
    # Look for 5-5-3-5 limerick pattern
    has_limerick = False
    limerick_positions = []
    
    for i in range(len(segment_drs) - 3):
        window = segment_drs[i:i+4]
        if window[0] == 5 and window[1] == 5 and window[2] == 3 and window[3] == 5:
            has_limerick = True
            limerick_positions.append(i)
    
    # Count standalone 9s (especially useful for control modules)
    nine_count = segment_drs.count(9)
    
    # Calculate harmonic resonance metrics
    harmonic_resonance = 0
    
    # Higher resonance if Tesla nodes are evenly distributed
    if tesla_positions:
        tesla_spacing = np.diff(tesla_positions)
        spacing_std = np.std(tesla_spacing) if len(tesla_spacing) > 0 else 0
        if spacing_std < 2 and len(tesla_positions) > 2:
            harmonic_resonance += 25
    
    # Higher resonance if digital root sum is a Tesla node
    if is_tesla_node(sum(segment_drs)):
        harmonic_resonance += 30
    
    # Higher resonance if has palindromic properties
    if is_palindromic:
        harmonic_resonance += 20
    
    # Higher resonance if contains gateway pattern
    if has_gateway:
        harmonic_resonance += 25
        
    # Higher resonance with limerick pattern
    if has_limerick:
        harmonic_resonance += 15
        
    # Clip to 100%
    harmonic_resonance = min(100, harmonic_resonance)
    
    # Calculate symmetry scores
    position_symmetry = 0
    value_symmetry = 0
    
    # Calculate position symmetry
    if tesla_positions:
        # Get positions normalized to 0-1 range
        norm_positions = [p/len(segment_drs) for p in tesla_positions]
        
        # Calculate deviations from perfect symmetry
        deviations = []
        for i, pos in enumerate(norm_positions):
            expected = i / (len(norm_positions) - 1) if len(norm_positions) > 1 else 0.5
            deviations.append(abs(pos - expected))
        
        # Convert to symmetry score (0-100)
        if deviations:
            position_symmetry = 100 * (1 - sum(deviations) / len(deviations))
    
    # Calculate value symmetry
    if len(segment_drs) > 1:
        mid = len(segment_drs) // 2
        left = segment_drs[:mid]
        right = segment_drs[mid+(len(segment_drs)%2):][::-1]  # Reverse for symmetry
        
        # Count matching values
        matches = sum(l == r for l, r in zip(left, right))
        value_symmetry = 100 * matches / len(left) if left else 0
    
    # Return analysis results
    return {
        "segments": segments,
        "segment_values": segment_values,
        "segment_drs": segment_drs,
        "dr_string": '-'.join(str(dr) for dr in segment_drs),
        "tesla_positions": tesla_positions,
        "tesla_values": tesla_values,
        "tesla_count": len(tesla_positions),
        "full_dr": full_dr,
        "is_palindromic": is_palindromic,
        "most_common_dr": most_common_dr,
        "segment_lengths": segment_lengths,
        "length_pattern": length_pattern,
        "has_gateway": has_gateway,
        "gateway_positions": gateway_positions,
        "has_limerick": has_limerick,
        "limerick_positions": limerick_positions,
        "nine_count": nine_count,
        "harmonic_resonance": harmonic_resonance,
        "position_symmetry": position_symmetry,
        "value_symmetry": value_symmetry
    }

def generate_sequence_visualization(sequence_str, title="Sequence Analysis Visualization"):
    """
    Generate a comprehensive visualization of a sequence.
    
    Args:
        sequence_str: Sequence string to analyze
        title: Plot title
        
    Returns:
        fig: Plotly figure
    """
    # Analyze the sequence
    analysis = analyze_sequence(sequence_str)
    
    # Extract important data
    drs = analysis["segment_drs"]
    is_tesla = [dr in [3, 6, 9] for dr in drs]
    segment_indices = list(range(len(drs)))
    
    # Create a new figure
    fig = go.Figure()
    
    # Add digital root line
    fig.add_trace(go.Scatter(
        x=segment_indices,
        y=drs,
        mode='lines+markers',
        name='Digital Root',
        marker=dict(
            size=12,
            color=['red' if t else 'blue' for t in is_tesla],
            symbol=['circle' if t else 'circle-open' for t in is_tesla]
        ),
        line=dict(width=2, color='blue')
    ))
    
    # Add Tesla node highlights
    tesla_indices = [i for i, t in enumerate(is_tesla) if t]
    tesla_drs = [drs[i] for i in tesla_indices]
    
    if tesla_indices:
        fig.add_trace(go.Scatter(
            x=tesla_indices,
            y=tesla_drs,
            mode='markers',
            name='Tesla Nodes (3,6,9)',
            marker=dict(size=16, color='red', line=dict(width=2, color='black'))
        ))
    
    # Add gateway pattern highlights if present
    if analysis["has_gateway"]:
        for pos in analysis["gateway_positions"]:
            fig.add_shape(
                type="rect",
                x0=pos-0.5, y0=0,
                x1=pos+4.5, y1=10,
                line=dict(color="rgba(255,165,0,0.5)", width=2),
                fillcolor="rgba(255,165,0,0.1)",
            )
            fig.add_annotation(
                x=pos+2, y=9.5,
                text="Gateway Pattern",
                showarrow=False,
                font=dict(color="orange", size=12)
            )
    
    # Add limerick pattern highlights if present
    if analysis["has_limerick"]:
        for pos in analysis["limerick_positions"]:
            fig.add_shape(
                type="rect",
                x0=pos-0.5, y0=0,
                x1=pos+3.5, y1=10,
                line=dict(color="rgba(0,128,0,0.5)", width=2),
                fillcolor="rgba(0,128,0,0.1)",
            )
            fig.add_annotation(
                x=pos+1.5, y=8.5,
                text="Limerick Pattern",
                showarrow=False,
                font=dict(color="green", size=12)
            )
    
    # Update layout
    fig.update_layout(
        title=title,
        xaxis_title="Segment Index",
        yaxis_title="Digital Root Value",
        legend_title="Elements",
        yaxis=dict(
            tickmode='array',
            tickvals=list(range(1, 10)),
            range=[0, 10]
        ),
        xaxis=dict(
            tickmode='array',
            tickvals=segment_indices
        )
    )
    
    return fig

def generate_polar_visualization(sequence_str, title="Sequence Polar Representation"):
    """
    Generate a polar visualization of the sequence.
    
    Args:
        sequence_str: Sequence string to analyze
        title: Plot title
        
    Returns:
        fig: Plotly figure
    """
    # Analyze the sequence
    analysis = analyze_sequence(sequence_str)
    
    # Extract digital roots
    drs = analysis["segment_drs"]
    
    # Calculate angles
    n = len(drs)
    angles = [i * (360 / n) for i in range(n)]
    
    # Create figure
    fig = go.Figure()
    
    # Add markers for each point
    node_colors = ['red' if dr in [3, 6, 9] else 'blue' for dr in drs]
    
    # Add sequence points
    fig.add_trace(go.Scatterpolar(
        r=drs,
        theta=angles,
        mode='markers',
        name='Digital Roots',
        marker=dict(size=12, color=node_colors)
    ))
    
    # Add connecting lines
    fig.add_trace(go.Scatterpolar(
        r=drs,
        theta=angles,
        mode='lines',
        name='Connections',
        line=dict(width=1, color='rgba(0,0,255,0.3)'),
        showlegend=False
    ))
    
    # Add a reference circle
    reference = [4.5] * n  # Middle reference value
    fig.add_trace(go.Scatterpolar(
        r=reference,
        theta=angles,
        mode='lines',
        name='Reference',
        line=dict(width=1, color='gray', dash='dash')
    ))
    
    # Highlight Tesla nodes
    tesla_indices = [i for i, dr in enumerate(drs) if dr in [3, 6, 9]]
    tesla_drs = [drs[i] for i in tesla_indices]
    tesla_angles = [angles[i] for i in tesla_indices]
    
    if tesla_indices:
        fig.add_trace(go.Scatterpolar(
            r=tesla_drs,
            theta=tesla_angles,
            mode='markers',
            name='Tesla Nodes (3,6,9)',
            marker=dict(size=16, color='red')
        ))
    
    # Update layout
    fig.update_layout(
        title=title,
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10]
            ),
            angularaxis=dict(
                direction='clockwise',
                tickmode='array',
                tickvals=[0, 45, 90, 135, 180, 225, 270, 315],
                ticktext=['0°', '45°', '90°', '135°', '180°', '225°', '270°', '315°']
            )
        ),
        showlegend=True
    )
    
    return fig

def generate_metrics_display(analysis):
    """
    Generate metrics display data based on analysis results.
    
    Args:
        analysis: Analysis results dictionary
        
    Returns:
        metrics: Dictionary of metrics with values and deltas
    """
    metrics = {}
    
    # Calculate expected values based on our known optimal configurations
    expected_tesla_ratio = 0.33  # Expecting about 1/3 of segments to be Tesla nodes
    expected_gateway_count = 1
    expected_limerick_count = 2
    
    # Tesla node density
    tesla_ratio = analysis["tesla_count"] / len(analysis["segment_drs"]) if analysis["segment_drs"] else 0
    tesla_delta = 100 * (tesla_ratio - expected_tesla_ratio) / expected_tesla_ratio
    
    # Gateway patterns
    gateway_count = len(analysis["gateway_positions"])
    gateway_delta = 100 * (gateway_count - expected_gateway_count) / expected_gateway_count if expected_gateway_count > 0 else 0
    
    # Limerick patterns
    limerick_count = len(analysis["limerick_positions"])
    limerick_delta = 100 * (limerick_count - expected_limerick_count) / expected_limerick_count if expected_limerick_count > 0 else 0
    
    # Add the metrics
    metrics["Harmonic Resonance"] = {
        "value": f"{analysis['harmonic_resonance']:.1f}%",
        "delta": f"{analysis['harmonic_resonance'] - 70:.1f}%"  # 70% is our baseline
    }
    
    metrics["Tesla Node Density"] = {
        "value": f"{tesla_ratio:.2f}",
        "delta": f"{tesla_delta:.1f}%"
    }
    
    metrics["Symmetry Score"] = {
        "value": f"{(analysis['position_symmetry'] + analysis['value_symmetry'])/2:.1f}%",
        "delta": f"{(analysis['position_symmetry'] + analysis['value_symmetry'])/2 - 70:.1f}%"  # 70% is baseline
    }
    
    metrics["Gateway Patterns"] = {
        "value": str(gateway_count),
        "delta": f"{gateway_delta:.1f}%"
    }
    
    metrics["Limerick Structures"] = {
        "value": str(limerick_count),
        "delta": f"{limerick_delta:.1f}%"
    }
    
    return metrics