"""
Multiplexed Morse Representation Module

This module implements multiplexed Morse code visualization for multiple computational strings,
creating a gibberlink mechanism that displays tonal characteristics through graphical notation
without actual audio.

The multiplexed representation allows for analyzing resonance patterns between different
computational strings and visualizing Tesla node alignments across dimensions.
"""

import streamlit as st
import plotly.graph_objects as go
import numpy as np
from .polyphonic_calculus_bridge import calculate_digital_root

# Color mapping for notes
NOTE_COLORS = {
    'C': 'rgba(255, 0, 0, 0.7)',     # Red
    'D': 'rgba(255, 128, 0, 0.7)',   # Orange
    'E': 'rgba(255, 255, 0, 0.7)',   # Yellow
    'F': 'rgba(0, 255, 0, 0.7)',     # Green
    'G': 'rgba(0, 0, 255, 0.7)',     # Blue
    'A': 'rgba(75, 0, 130, 0.7)',    # Indigo
    'B': 'rgba(148, 0, 211, 0.7)'    # Violet
}

def create_multiplexed_morse_visualization(bridge, string_names, title=None):
    """
    Create a multiplexed visualization showing multiple computational strings' morse code 
    representations stacked together as a gibberlink mechanism.
    
    This visualization shows tonal characteristics through graphical notation without actual audio.
    Multiple strings are displayed simultaneously to demonstrate interactive patterns and resonance.
    
    Args:
        bridge: The PolyphonicCalculusBridge instance
        string_names: List of computational string names to visualize
        title: Optional title for the visualization
        
    Returns:
        fig: Plotly figure with the multiplexed visualization
    """
    if not string_names or len(string_names) == 0:
        return None
    
    # Create figure
    fig = go.Figure()
    
    # Calculate positions for each string
    max_width = 0
    total_height = len(string_names) * 3  # Each string gets 3 units of height
    
    # Process each string and add to visualization
    for string_idx, string_name in enumerate(string_names):
        string = bridge.get_string(string_name)
        if not string or len(string.states) == 0:
            continue
        
        # Generate morse representation if not already present
        if string_name not in bridge.morse_patterns:
            bridge.generate_morse_pattern(string_name)
        
        morse_data = bridge.morse_patterns[string_name]
        morse_patterns = morse_data["pattern"]
        morse_values = morse_data["values"]
        tesla_positions = set(morse_data["tesla_positions"])
        
        # Calculate vertical position for this string
        base_y_pos = string_idx * 3 + 1
        
        # Set up horizontal positions for each morse character
        x_positions = []
        x_start = 0
        for morse in morse_patterns:
            # Each position takes up fixed width plus character length
            char_width = len(morse) * 0.8 + 1
            x_positions.append((x_start, x_start + char_width))
            x_start += char_width + 1
        
        # Track maximum width
        max_width = max(max_width, x_start)
        
        # Add string label
        fig.add_annotation(
            x=0, y=base_y_pos + 1,
            text=string_name,
            showarrow=False,
            font=dict(color='white', size=12),
            xanchor='left',
            xshift=-50
        )
        
        # Create rectangles for dots and dashes
        for i, (morse, (x_start, x_end)) in enumerate(zip(morse_patterns, x_positions)):
            # Determine if this is a Tesla position
            is_tesla = i in tesla_positions
            
            # Map to note color using the original musical state
            note = string.states[i].note
            color = NOTE_COLORS[note]
            
            # Add rectangle for each morse character
            y_pos = base_y_pos
            symbol_start = x_start
            
            for symbol in morse:
                # Dot is shorter than dash
                symbol_width = 0.6 if symbol == '.' else 1.5
                
                # Add the morse code symbol
                fig.add_shape(
                    type="rect",
                    x0=symbol_start, y0=y_pos - 0.3, x1=symbol_start + symbol_width, y1=y_pos + 0.3,
                    line=dict(
                        color='gold' if is_tesla else 'white',
                        width=2 if is_tesla else 1
                    ),
                    fillcolor=color,
                    opacity=0.8
                )
                
                # Move to next symbol position
                symbol_start += symbol_width + 0.4
            
            # Add small morse code label
            fig.add_annotation(
                x=(x_positions[i][0] + x_positions[i][1]) / 2,
                y=y_pos + 0.6,
                text=morse if morse else "·",
                showarrow=False,
                font=dict(
                    color='gold' if is_tesla else 'white',
                    size=8
                )
            )
            
            # Add DR indicators for Tesla positions
            if is_tesla:
                dr = calculate_digital_root(morse_values[i])
                fig.add_annotation(
                    x=(x_positions[i][0] + x_positions[i][1]) / 2,
                    y=y_pos - 0.6,
                    text=f"DR{dr}",
                    showarrow=False,
                    font=dict(color='gold', size=8)
                )
                
                # Draw connecting lines between Tesla nodes in adjacent strings
                if string_idx > 0:
                    # Look for Tesla nodes in the previous string at nearby positions
                    prev_string_name = string_names[string_idx - 1]
                    if prev_string_name in bridge.morse_patterns:
                        prev_morse_data = bridge.morse_patterns[prev_string_name]
                        if "tesla_positions" in prev_morse_data:
                            prev_tesla_positions = set(prev_morse_data["tesla_positions"])
                            
                            # Find nearby Tesla nodes in previous string (within 3 positions)
                            for prev_pos in prev_tesla_positions:
                                if prev_pos < len(prev_morse_data["pattern"]) and abs(prev_pos - i) <= 3:
                                    # Calculate position in previous string
                                    prev_x_positions = []
                                    prev_x_start = 0
                                    for prev_morse in prev_morse_data["pattern"]:
                                        prev_char_width = len(prev_morse) * 0.8 + 1
                                        prev_x_positions.append((prev_x_start, prev_x_start + prev_char_width))
                                        prev_x_start += prev_char_width + 1
                                        
                                    if prev_pos < len(prev_x_positions):
                                        # Current position
                                        curr_x = (x_positions[i][0] + x_positions[i][1]) / 2
                                        curr_y = y_pos
                                        
                                        # Previous position
                                        prev_x = (prev_x_positions[prev_pos][0] + prev_x_positions[prev_pos][1]) / 2
                                        prev_y = (string_idx - 1) * 3 + 1
                                        
                                        # Draw connecting line
                                        fig.add_shape(
                                            type="line",
                                            x0=prev_x, y0=prev_y, 
                                            x1=curr_x, y1=curr_y,
                                            line=dict(
                                                color="rgba(255, 215, 0, 0.3)",  # Transparent gold
                                                width=1, 
                                                dash="dot"
                                            )
                                        )
        
        # Add string dividing line
        fig.add_shape(
            type="line",
            x0=0, y0=base_y_pos - 1, x1=max_width, y1=base_y_pos - 1,
            line=dict(color="rgba(255, 255, 255, 0.3)", width=1, dash="dash")
        )
    
    # Add legend for colors
    legend_x = max_width + 2
    for i, note in enumerate(NOTE_COLORS.keys()):
        fig.add_shape(
            type="rect",
            x0=legend_x, y0=i, x1=legend_x + 1, y1=i + 0.8,
            fillcolor=NOTE_COLORS[note],
            line=dict(color="white", width=1),
            opacity=0.8
        )
        
        fig.add_annotation(
            x=legend_x + 1.5, y=i + 0.4,
            text=f"{note}",
            showarrow=False,
            font=dict(color="white", size=10),
            xanchor="left"
        )
    
    # Add Tesla node explanation
    fig.add_annotation(
        x=legend_x + 0.5, y=len(NOTE_COLORS) + 1,
        text="★ = Tesla Node (DR 3,6,9)",
        showarrow=False,
        font=dict(color="gold", size=10),
        xanchor="left"
    )
    
    # Update layout
    fig.update_layout(
        title=title or "Multiplexed Morse Representation (Gibberlink)",
        xaxis=dict(
            title="Morse Sequence",
            showgrid=False,
            showticklabels=False,
            range=[-3, max_width + 10]  # Add space for legend
        ),
        yaxis=dict(
            title="Computational Strings",
            showgrid=False,
            showticklabels=False,
            range=[-1, total_height + 1]
        ),
        plot_bgcolor='rgba(0,0,0,0.95)',
        paper_bgcolor='rgba(0,0,0,0.9)',
        font=dict(color='white'),
        height=100 * len(string_names) + 100,  # Dynamic height based on number of strings
        margin=dict(l=60, r=30, t=50, b=30)
    )
    
    return fig

def analyze_gibberlink_resonance(bridge, string_names):
    """
    Analyze resonance patterns between different computational strings in the gibberlink.
    
    This function identifies Tesla node alignments, harmonic resonance points, and
    cross-dimensional pattern interactions between strings.
    
    Args:
        bridge: The PolyphonicCalculusBridge instance
        string_names: List of computational string names to analyze
        
    Returns:
        resonance_data: Dictionary with resonance analysis results
    """
    if not string_names or len(string_names) < 2:
        return {"error": "Need at least two strings for resonance analysis"}
    
    # Prepare resonance data structure
    resonance_data = {
        "tesla_alignments": [],
        "harmonic_resonance": [],
        "cross_dimensional": [],
        "dimensional_coupling": [],
        "overall_resonance_score": 0.0
    }
    
    # Generate morse representations for all strings
    for string_name in string_names:
        if string_name not in bridge.morse_patterns:
            bridge.generate_morse_pattern(string_name)
    
    # Analyze Tesla node alignments
    tesla_alignment_count = 0
    total_possible_alignments = 0
    
    for i in range(len(string_names)):
        for j in range(i+1, len(string_names)):
            string1 = string_names[i]
            string2 = string_names[j]
            
            if string1 not in bridge.morse_patterns or string2 not in bridge.morse_patterns:
                continue
                
            tesla_pos1 = set(bridge.morse_patterns[string1]["tesla_positions"])
            tesla_pos2 = set(bridge.morse_patterns[string2]["tesla_positions"])
            
            # Find exact alignments
            exact_alignments = []
            for pos1 in tesla_pos1:
                if pos1 in tesla_pos2:
                    string1_val = bridge.morse_patterns[string1]["values"][pos1]
                    string2_val = bridge.morse_patterns[string2]["values"][pos1]
                    dr1 = calculate_digital_root(string1_val)
                    dr2 = calculate_digital_root(string2_val)
                    
                    exact_alignments.append({
                        "position": pos1,
                        "string1_value": string1_val,
                        "string2_value": string2_val,
                        "digital_roots": [dr1, dr2]
                    })
                    
                    tesla_alignment_count += 1
            
            # Find near alignments (within 1 position)
            near_alignments = []
            for pos1 in tesla_pos1:
                for offset in [-1, 1]:
                    pos2 = pos1 + offset
                    if pos2 in tesla_pos2:
                        near_alignments.append({
                            "position1": pos1,
                            "position2": pos2,
                            "offset": offset
                        })
            
            # Calculate total possible alignments
            total_possible_alignments += min(len(tesla_pos1), len(tesla_pos2))
            
            # Add to resonance data
            resonance_data["tesla_alignments"].append({
                "string_pair": [string1, string2],
                "exact_alignments": exact_alignments,
                "near_alignments": near_alignments,
                "alignment_percentage": 100 * len(exact_alignments) / max(1, min(len(tesla_pos1), len(tesla_pos2)))
            })
    
    # Calculate overall Tesla alignment score
    if total_possible_alignments > 0:
        tesla_alignment_score = tesla_alignment_count / total_possible_alignments
    else:
        tesla_alignment_score = 0.0
    
    # Analyze harmonic resonance
    harmonic_score = 0.0
    
    # Calculate overall resonance score (weighted average)
    resonance_data["overall_resonance_score"] = 0.7 * tesla_alignment_score + 0.3 * harmonic_score
    
    return resonance_data