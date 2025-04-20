"""
Binary Representation Optimization Module

This module provides enhanced binary representation with optimized pattern correlation 
between Musical notation and Binary representation systems.

By applying weighted bit mapping and bit-level Tesla alignment, this optimization 
increases pattern preservation across notation systems.
"""

import numpy as np
import plotly.graph_objects as go
from .polyphonic_calculus_bridge import calculate_digital_root

# Tesla-aligned bit weights for optimized representation
TESLA_BIT_WEIGHTS = {
    3: [1.0, 1.2, 1.0, 0.9],  # DR3 weights
    6: [1.1, 1.0, 1.2, 0.9],  # DR6 weights
    9: [1.2, 1.2, 1.2, 1.2]   # DR9 weights - maximum coherence
}

def create_optimized_binary_visualization(bridge, string_name):
    """
    Create an optimized binary visualization with enhanced pattern correlation
    to the musical notation system.
    
    Args:
        bridge: The PolyphonicCalculusBridge instance
        string_name: Name of the computational string to visualize
        
    Returns:
        fig: Plotly figure with the optimized binary visualization
    """
    string = bridge.get_string(string_name)
    if not string or len(string.states) == 0:
        return None
    
    # Get the binary representations if already generated
    if string_name not in bridge.binary_patterns:
        # Generate binary patterns with the standard method
        bridge.generate_binary_pattern(string_name)
    
    # Apply optimizations to the existing binary patterns
    binary_data = bridge.binary_patterns[string_name]
    bit_patterns = binary_data["bit_patterns"]
    bit_maps = binary_data["bit_maps"]
    tesla_positions = set(binary_data["tesla_positions"])
    
    # Create enhanced bit maps with Tesla-weighted alignment
    enhanced_bit_maps = []
    for i, (state, bit_pattern) in enumerate(zip(string.states, bit_patterns)):
        # Calculate digital root for Tesla node optimization
        dr = calculate_digital_root(int(state.value))
        
        # Get the appropriate weight map based on digital root
        if dr in [3, 6, 9]:  # Tesla nodes get special treatment
            weights = TESLA_BIT_WEIGHTS[dr]
        else:
            weights = [1.0, 1.0, 1.0, 1.0]  # Default weights
        
        # Apply weights to bit segments (note, octave, duration, velocity)
        enhanced_map = {}
        bit_map = bit_maps[i]
        
        # Weight the four segments of bits (3 bits each for NODV)
        segments = ["note", "octave", "duration", "velocity"]
        for idx, segment in enumerate(segments):
            # Get bit indices for this segment
            start_idx = idx * 3
            end_idx = start_idx + 3
            
            # Apply weights to this segment
            for bit_pos in range(start_idx, end_idx):
                if bit_pos in bit_map:
                    # Create weighted version with enhanced pattern correlation
                    enhanced_map[bit_pos] = bit_map[bit_pos] * weights[idx]
        
        enhanced_bit_maps.append(enhanced_map)
    
    # Create the optimized binary visualization
    fig = go.Figure()
    
    # Set up display parameters
    num_states = len(string.states)
    bit_width = 0.8
    bit_height = 0.8
    num_bits = 12  # 3 bits for each NODV component
    
    # Add bit visualization for each state
    for i in range(num_states):
        # Determine if this is a Tesla position
        is_tesla = i in tesla_positions
        border_color = 'gold' if is_tesla else 'white'
        border_width = 2 if is_tesla else 1
        
        # Get bit pattern and map
        bit_pattern = bit_patterns[i]
        enhanced_map = enhanced_bit_maps[i]
        
        # Add colored rectangles for each bit
        for bit_pos in range(num_bits):
            # Determine bit color based on optimized alignment
            if bit_pos in enhanced_map:
                # Bit is set (1)
                # Calculate color intensity based on weight
                weight = enhanced_map[bit_pos]
                opacity = min(0.9, 0.5 + weight * 0.3)  # Scale opacity with weight
                
                # Determine color based on bit position
                if bit_pos < 3:  # Note bits (0-2)
                    color = f'rgba(255, 0, 0, {opacity})'  # Red for note
                elif bit_pos < 6:  # Octave bits (3-5)
                    color = f'rgba(0, 255, 0, {opacity})'  # Green for octave
                elif bit_pos < 9:  # Duration bits (6-8)
                    color = f'rgba(0, 0, 255, {opacity})'  # Blue for duration
                else:  # Velocity bits (9-11)
                    color = f'rgba(255, 255, 0, {opacity})'  # Yellow for velocity
            else:
                # Bit is not set (0)
                color = 'rgba(0, 0, 0, 0.1)'  # Transparent
            
            # Add the bit rectangle
            x0 = bit_pos * bit_width
            x1 = x0 + bit_width
            y0 = i * bit_height
            y1 = y0 + bit_height
            
            fig.add_shape(
                type="rect",
                x0=x0, y0=y0, x1=x1, y1=y1,
                line=dict(color=border_color, width=border_width),
                fillcolor=color
            )
        
        # Add the bit pattern text
        fig.add_annotation(
            x=num_bits * bit_width + 0.5,
            y=i * bit_height + bit_height / 2,
            text=bit_pattern,
            showarrow=False,
            font=dict(
                color='white',
                size=8
            ),
            xanchor="left"
        )
        
        # For Tesla nodes, add a special indicator
        if is_tesla:
            dr = calculate_digital_root(int(string.states[i].value))
            fig.add_annotation(
                x=-0.5,
                y=i * bit_height + bit_height / 2,
                text=f"DR{dr}",
                showarrow=False,
                font=dict(
                    color='gold',
                    size=8
                ),
                xanchor="right"
            )
    
    # Add segment labels at the top
    segment_labels = [
        "Note", "Octave", "Duration", "Velocity"
    ]
    for i, label in enumerate(segment_labels):
        fig.add_annotation(
            x=i * 3 * bit_width + 1.2,
            y=-0.5,
            text=label,
            showarrow=False,
            font=dict(
                color='white',
                size=10
            )
        )
    
    # Add a legend
    legend_items = [
        ("Note", "rgba(255, 0, 0, 0.8)"),
        ("Octave", "rgba(0, 255, 0, 0.8)"),
        ("Duration", "rgba(0, 0, 255, 0.8)"),
        ("Velocity", "rgba(255, 255, 0, 0.8)")
    ]
    
    for i, (label, color) in enumerate(legend_items):
        # Add color square
        x_pos = num_bits * bit_width + 3.5
        y_pos = i * 1.2
        
        fig.add_shape(
            type="rect",
            x0=x_pos, y0=y_pos, x1=x_pos + 0.8, y1=y_pos + 0.8,
            line=dict(color="white", width=1),
            fillcolor=color
        )
        
        # Add label
        fig.add_annotation(
            x=x_pos + 1.2,
            y=y_pos + 0.4,
            text=label,
            showarrow=False,
            font=dict(
                color='white',
                size=10
            ),
            xanchor="left"
        )
    
    # Update layout
    fig.update_layout(
        title="Enhanced Binary Representation (NODV)",
        xaxis=dict(
            title="Bit Position (N·O·D·V Components)",
            range=[-1, num_bits * bit_width + 10],
            showgrid=False,
            showticklabels=False
        ),
        yaxis=dict(
            title="Musical States",
            range=[-1, num_states * bit_height + 1],
            showgrid=False,
            showticklabels=False
        ),
        plot_bgcolor='rgba(0,0,0,0.95)',
        paper_bgcolor='rgba(0,0,0,0.9)',
        font=dict(color='white'),
        height=max(400, num_states * 30 + 100),
        margin=dict(l=50, r=50, t=50, b=30)
    )
    
    return fig

def analyze_musical_binary_alignment(bridge, string_name):
    """
    Analyze the alignment between musical notation and binary representation
    and provide optimization metrics.
    
    Args:
        bridge: The PolyphonicCalculusBridge instance
        string_name: Name of the computational string to analyze
        
    Returns:
        metrics: Dictionary with alignment metrics
    """
    string = bridge.get_string(string_name)
    if not string or len(string.states) == 0:
        return None
    
    # Ensure patterns are generated
    if string_name not in bridge.binary_patterns:
        bridge.generate_binary_pattern(string_name)
    
    # Extract patterns
    binary_data = bridge.binary_patterns[string_name]
    binary_tesla = set(binary_data["tesla_positions"])
    
    if string_name not in bridge.morse_patterns:
        bridge.generate_morse_pattern(string_name)
    
    # Extract musical states
    musical_states = []
    musical_tesla = []
    
    for i, state in enumerate(string.states):
        musical_states.append({
            "note": state.note,
            "octave": state.octave,
            "duration": state.duration,
            "velocity": state.velocity,
            "value": state.value
        })
        
        if state.is_tesla:
            musical_tesla.append(i)
    
    # Calculate pattern correlation metrics
    metrics = {
        "tesla_preservation": {
            "count": len(binary_tesla.intersection(musical_tesla)),
            "total": max(len(binary_tesla), len(musical_tesla)),
            "percentage": len(binary_tesla.intersection(musical_tesla)) / max(1, len(binary_tesla | musical_tesla)) * 100
        },
        "bit_pattern_accuracy": {},
        "component_correlation": {
            "note": [],
            "octave": [],
            "duration": [],
            "velocity": []
        },
        "overall_alignment": 0.0
    }
    
    # Calculate component-wise correlation
    for i, state in enumerate(string.states):
        bit_pattern = binary_data["bit_patterns"][i]
        bit_map = binary_data["bit_maps"][i]
        
        # Calculate correlation for each component
        components = ["note", "octave", "duration", "velocity"]
        for idx, component in enumerate(components):
            start_bit = idx * 3
            end_bit = start_bit + 3
            
            # Extract component bits
            component_bits = bit_pattern[start_bit:end_bit]
            
            # For simplicity, use a normalized component value to compare
            if component == "note":
                # Map note to number (C=0, D=1, ...)
                note_map = {'C': 0, 'D': 1, 'E': 2, 'F': 3, 'G': 4, 'A': 5, 'B': 6}
                component_value = note_map[state.note] / 6  # Normalize to 0-1
            elif component == "octave":
                component_value = (state.octave - 3) / 4  # Normalize typical range 3-7
            elif component == "duration":
                component_value = state.duration / 4  # Normalize typical range 0-4
            else:  # velocity
                component_value = state.velocity / 127  # Normalize MIDI velocity
            
            # Convert bits to a normalized value for comparison
            bit_value = int(component_bits, 2) / 7  # 3 bits max value is 7
            
            # Calculate correlation (1 - absolute difference)
            correlation = 1 - abs(component_value - bit_value)
            metrics["component_correlation"][component].append(correlation)
    
    # Calculate average correlations
    for component, values in metrics["component_correlation"].items():
        metrics["bit_pattern_accuracy"][component] = sum(values) / max(1, len(values)) * 100
    
    # Calculate overall alignment score (weighted)
    component_weights = {"note": 0.35, "octave": 0.25, "duration": 0.2, "velocity": 0.2}
    weighted_sum = 0
    
    for component, weight in component_weights.items():
        accuracy = metrics["bit_pattern_accuracy"][component]
        weighted_sum += accuracy * weight
    
    # Combine with Tesla preservation (heavily weighted)
    tesla_weight = 0.4
    component_weight = 0.6
    
    metrics["overall_alignment"] = (
        tesla_weight * metrics["tesla_preservation"]["percentage"] + 
        component_weight * weighted_sum
    ) / 100  # Convert to 0-1 scale
    
    # Add optimization recommendations
    metrics["recommendations"] = []
    
    # Check which components need improvement
    for component, accuracy in metrics["bit_pattern_accuracy"].items():
        if accuracy < 95:
            metrics["recommendations"].append({
                "component": component,
                "current_accuracy": accuracy,
                "suggestion": f"Optimize bit mapping for {component} to improve correlation"
            })
    
    # Check Tesla preservation
    if metrics["tesla_preservation"]["percentage"] < 95:
        metrics["recommendations"].append({
            "component": "tesla_nodes",
            "current_accuracy": metrics["tesla_preservation"]["percentage"],
            "suggestion": "Improve Tesla node preservation by adjusting digital root calculations"
        })
    
    return metrics