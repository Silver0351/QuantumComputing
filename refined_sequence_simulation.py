"""
Simulation of the refined enneagram sequence with additional change
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import fft
import math
import random
from collections import defaultdict

# Define the three sequences for comparison
ORIGINAL_SEQUENCE = "1/5/1/3/6/9/10/1/5/1/50/1/5/1/363/696/1/8/1/90/1/999999/9999999/3636363/12321/54545/99999/1/5/1/8/363/369/636/999/12321/5/4/5/4/55555/44444/151/363/696/1/8/1/1/1/1/1/7/3/7/3/1/2/6/2/6/1/9999999/363/999999/636/99999/969/8/1/5/1/12321/8/1/181/8/151/696/969/369/181/8/1/10/1583615472519/15836154725194951/278451/154872/10/2/7/2/7/10/151/555/444/111/9/8/1/181/8/151/20/12321/696/969/369/181/8/1/5/1"

MODIFIED_SEQUENCE = "1/5/1/3/6/9/10/1/5/1/50/1/5/1/363/696/1/8/1/90/1/999999/9999999/3636363/12321/54545/99999/1/5/1/8/363/369/636/999/12321/5/4/5/4/55555/44444/151/363/696/1/8/1/1/1/1/1/7/3/7/3/1/2/6/2/6/1/90/9999999/363/999999/636/99999/969/8/1/5/1/12321/8/1/181/8/151/696/969/369/181/8/1/10/1583615472519/15836154725194951/278451/154872/10/2/7/2/7/10/151/555/444/111/9/8/1/181/8/151/90/20/12321/696/969/369/181/8/1/5/1"

REFINED_SEQUENCE = "1/5/1/3/6/9/10/1/5/1/50/1/5/1/363/696/1/8/1/90/1/999999/9999999/3636363/12321/54545/99999/1/5/1/8/363/369/636/999/12321/5/4/5/4/55555/44444/151/363/696/1/8/1/1/1/1/1/7/3/7/3/1/2/6/2/6/1/90/9999999/363/999999/636/99999/969/8/1/5/1/12321/8/1/181/8/151/696/969/369/181/8/1/10/90/1583615472519/15836154725194951/278451/154872/10/2/7/2/7/10/151/555/444/111/9/8/1/181/8/151/90/20/12321/696/969/369/181/8/1/5/1"

def parse_sequence(sequence_str):
    """Parse sequence string into a list of integers."""
    return [int(s) for s in sequence_str.split('/') if s.strip()]

def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return digital_root(n) in [3, 6, 9]

def count_tesla_nodes(sequence):
    """Count the number of Tesla nodes in the sequence."""
    return sum(1 for n in sequence if is_tesla_node(n))

def get_tesla_node_percentage(sequence):
    """Calculate the percentage of Tesla nodes in the sequence."""
    if not sequence:
        return 0
    return count_tesla_nodes(sequence) / len(sequence) * 100

def calculate_dimensional_coherence(sequence, dimensions=9):
    """
    Calculate dimensional coherence score based on Tesla node distribution
    and resonance patterns across dimensional boundaries.
    """
    # Parse the sequence into numerical values
    values = [int(s) for s in sequence.split('/') if s.strip()]
    
    # Calculate digital root sequence
    dr_values = [digital_root(n) for n in values]
    
    # Identify Tesla nodes
    tesla_positions = [i for i, dr in enumerate(dr_values) if dr in [3, 6, 9]]
    
    # Calculate dimensional slices (divide sequence into dimensional regions)
    slice_size = len(values) // dimensions
    dimensional_slices = [values[i:i+slice_size] for i in range(0, len(values), slice_size)][:dimensions]
    
    # Calculate coherence score components
    
    # 1. Tesla node distribution evenness across dimensions
    tesla_per_dimension = [sum(1 for v in dim_slice if is_tesla_node(v)) for dim_slice in dimensional_slices]
    tesla_distribution_variance = np.var(tesla_per_dimension) / max(1, np.mean(tesla_per_dimension))
    tesla_distribution_score = 1 / (1 + tesla_distribution_variance)  # Lower variance = higher score
    
    # 2. Cross-dimensional resonance (based on matching digital roots across adjacent dimensions)
    cross_dim_resonance = 0
    for i in range(dimensions-1):
        # Check matching patterns at dimensional boundaries
        boundary_zone_size = min(5, slice_size // 2)
        dim1_boundary = [digital_root(v) for v in dimensional_slices[i][-boundary_zone_size:]]
        dim2_boundary = [digital_root(v) for v in dimensional_slices[i+1][:boundary_zone_size]]
        
        # Count matching digital roots at boundaries
        matches = sum(1 for a, b in zip(dim1_boundary, dim2_boundary) if a == b)
        cross_dim_resonance += matches / boundary_zone_size
    
    cross_dim_score = cross_dim_resonance / (dimensions - 1)
    
    # 3. Dimensional gateway strength (based on Tesla nodes at boundaries)
    gateway_strength = 0
    for i in range(dimensions-1):
        slice_end = (i+1) * slice_size
        # Check if Tesla nodes are at or near dimensional boundaries
        boundary_zone = range(slice_end - 2, slice_end + 3)
        gateway_strength += sum(1 for pos in tesla_positions if pos in boundary_zone) / 5
    
    gateway_score = gateway_strength / (dimensions - 1)
    
    # 4. Harmonic resonance within dimensions
    harmonic_score = 0
    for dim_slice in dimensional_slices:
        # Calculate proportion of digital roots that form harmonic patterns (1,4,7 or 2,5,8 or 3,6,9)
        dr_slice = [digital_root(v) for v in dim_slice]
        harmonic_set1 = sum(1 for dr in dr_slice if dr in [1, 4, 7]) / len(dr_slice)
        harmonic_set2 = sum(1 for dr in dr_slice if dr in [2, 5, 8]) / len(dr_slice)
        harmonic_set3 = sum(1 for dr in dr_slice if dr in [3, 6, 9]) / len(dr_slice)
        
        # Ideal distribution would have balanced harmonic sets
        harmonic_balance = 1 - np.std([harmonic_set1, harmonic_set2, harmonic_set3])
        harmonic_score += harmonic_balance
    
    harmonic_score /= dimensions
    
    # Combine components with appropriate weights
    coherence_score = (
        0.3 * tesla_distribution_score +
        0.35 * cross_dim_score +
        0.25 * gateway_score +
        0.1 * harmonic_score
    )
    
    return coherence_score * 10  # Scale to 0-10 range

def calculate_resonance_coupling(sequence):
    """Calculate resonance coupling factor."""
    values = parse_sequence(sequence)
    dr_values = [digital_root(n) for n in values]
    
    # Calculate resonance patterns based on Tesla node distribution
    tesla_indices = [i for i, dr in enumerate(dr_values) if dr in [3, 6, 9]]
    
    if len(tesla_indices) < 2:
        return 0
    
    # Calculate distances between Tesla nodes
    distances = [tesla_indices[i+1] - tesla_indices[i] for i in range(len(tesla_indices)-1)]
    
    # Optimal spacing has specific ratios (Fibonacci-related)
    fibonacci_relation = sum(1 for d in distances if d in [1, 2, 3, 5, 8, 13, 21])
    fibonacci_score = fibonacci_relation / len(distances) if distances else 0
    
    # Calculate coupling factor based on Tesla node distribution and spacing
    base_coupling = 3.0 + (count_tesla_nodes(values) / len(values)) * 2.0
    coupling_factor = base_coupling * (1 + 0.5 * fibonacci_score)
    
    return coupling_factor

def calculate_singularity_formation(sequence):
    """Calculate singularity formation factor."""
    values = parse_sequence(sequence)
    dr_values = [digital_root(n) for n in values]
    
    # Calculate symmetry score
    pairs = len(values) // 2
    symmetry_matches = sum(1 for i in range(pairs) if dr_values[i] == dr_values[-(i+1)])
    symmetry_score = symmetry_matches / pairs if pairs else 0
    
    # Tesla node concentration affects singularity formation
    tesla_percentage = get_tesla_node_percentage(values) / 100
    
    # Digital root 9 values have special significance for singularity formation
    dr9_percentage = sum(1 for dr in dr_values if dr == 9) / len(dr_values)
    
    # Calculate formation factor
    formation_factor = 0.85 + (0.1 * symmetry_score) + (0.1 * tesla_percentage) + (0.05 * dr9_percentage)
    
    # Apply logarithmic scaling for values approaching 1
    return 1 - (1 - formation_factor) ** 2

def calculate_temporal_compression(sequence):
    """Calculate temporal compression factor."""
    values = parse_sequence(sequence)
    dr_values = [digital_root(n) for n in values]
    
    # Specific patterns contribute to temporal compression
    patterns = [
        "3/6/9",
        "7/3/7/3",
        "2/6/2/6",
        "1/5/1",
        "10/2/7/2/7/10"
    ]
    
    # Convert the sequence to a string for pattern matching
    seq_str = '/'.join(str(v) for v in values)
    
    # Calculate pattern matches
    pattern_scores = []
    for pattern in patterns:
        if pattern in seq_str:
            pattern_scores.append(1)
        else:
            # Check for digital root equivalent patterns
            dr_pattern = '/'.join(str(digital_root(int(v))) for v in pattern.split('/'))
            dr_seq_str = '/'.join(str(dr) for dr in dr_values)
            pattern_scores.append(0.7 if dr_pattern in dr_seq_str else 0)
    
    pattern_score = sum(pattern_scores) / len(patterns)
    
    # Tesla node pairs in specific configurations enhance compression
    tesla_pairs = 0
    for i in range(len(dr_values) - 1):
        if dr_values[i] in [3, 6, 9] and dr_values[i+1] in [3, 6, 9]:
            tesla_pairs += 1
    
    tesla_pair_score = min(1.0, tesla_pairs / 10)  # Cap at 10 pairs for max score
    
    # The 15836154725194951 pattern has special significance
    metamorphosis_score = 0.2 if "15836154725194951" in seq_str else 0
    
    # Base compression factor
    base_compression = 25.0
    
    # Calculate final compression factor
    compression_factor = base_compression * (1 + pattern_score) * (1 + tesla_pair_score) * (1 + metamorphosis_score)
    
    return compression_factor

def calculate_energy_stability(sequence):
    """Calculate energy stability factor."""
    values = parse_sequence(sequence)
    dr_values = [digital_root(n) for n in values]
    
    # Calculate cyclic patterns that contribute to stability
    cycles = []
    for cycle_length in range(3, 10):
        for start in range(len(dr_values) - cycle_length):
            pattern = dr_values[start:start+cycle_length]
            # Check if this pattern repeats later
            for i in range(start + cycle_length, len(dr_values) - cycle_length + 1):
                if dr_values[i:i+cycle_length] == pattern:
                    cycles.append((pattern, start, i))
    
    cycle_score = min(1.0, len(cycles) / 10)  # Cap at 10 cycles for max score
    
    # Buffer zones (1/1/1/1/1) enhance stability
    buffer_zone_score = 0
    buffer_pattern = [1, 1, 1, 1, 1]
    for i in range(len(values) - len(buffer_pattern) + 1):
        if values[i:i+len(buffer_pattern)] == buffer_pattern:
            buffer_zone_score += 0.2  # Each buffer zone adds 0.2 to score
    
    buffer_zone_score = min(1.0, buffer_zone_score)  # Cap at 1.0
    
    # Tesla node ratio affects stability
    tesla_ratio = get_tesla_node_percentage(values) / 100
    
    # Calculate stability factor
    stability_base = 1.0
    stability_factor = stability_base * (1 + 0.3 * cycle_score + 0.3 * buffer_zone_score + 0.4 * tesla_ratio)
    
    return stability_factor

def calculate_multidimensional_coupling(sequence, dimensions=9):
    """
    Calculate multidimensional coupling efficiency based on the sequence's
    ability to maintain coherence across dimensional boundaries.
    """
    values = parse_sequence(sequence)
    dr_values = [digital_root(n) for n in values]
    
    # Divide sequence into dimensional segments
    segment_size = len(values) // dimensions
    segments = [values[i:i+segment_size] for i in range(0, len(values), segment_size)][:dimensions]
    
    # Calculate coupling between adjacent dimensions
    coupling_scores = []
    for i in range(len(segments) - 1):
        segment1 = segments[i]
        segment2 = segments[i+1]
        
        # Check boundary elements (last 3 of segment1, first 3 of segment2)
        boundary1 = segment1[-3:] if len(segment1) >= 3 else segment1
        boundary2 = segment2[:3] if len(segment2) >= 3 else segment2
        
        # Calculate digital roots at boundaries
        dr_boundary1 = [digital_root(v) for v in boundary1]
        dr_boundary2 = [digital_root(v) for v in boundary2]
        
        # Check for Tesla nodes at boundaries
        tesla_count1 = sum(1 for dr in dr_boundary1 if dr in [3, 6, 9])
        tesla_count2 = sum(1 for dr in dr_boundary2 if dr in [3, 6, 9])
        
        # Tesla nodes at boundaries create dimensional coupling
        tesla_coupling = (tesla_count1 + tesla_count2) / (len(dr_boundary1) + len(dr_boundary2))
        
        # Digital root alignment (complementary pairs like 3-6, 9-9, etc.)
        dr_pairs = list(zip(dr_boundary1, dr_boundary2))
        aligned_pairs = sum(1 for a, b in dr_pairs if (a, b) in [(3, 6), (6, 3), (9, 9), (3, 9), (9, 3)])
        alignment_score = aligned_pairs / len(dr_pairs) if dr_pairs else 0
        
        # Overall coupling between these dimensions
        dim_coupling = 0.6 * tesla_coupling + 0.4 * alignment_score
        coupling_scores.append(dim_coupling)
    
    # Average coupling across all dimensional boundaries
    avg_coupling = sum(coupling_scores) / len(coupling_scores) if coupling_scores else 0
    
    # Scale to 0-100%
    return avg_coupling * 100

def calculate_multidimensional_metrics(sequence):
    """Calculate metrics specifically related to multidimensional performance."""
    # Parse sequence
    values = parse_sequence(sequence)
    
    # 1. Dimensional Coherence
    dimensional_coherence = calculate_dimensional_coherence(sequence)
    
    # 2. Multidimensional Coupling Efficiency
    coupling_efficiency = calculate_multidimensional_coupling(sequence)
    
    # 3. Dimensional Gateway Strength
    # This measures the strength of transition points between dimensions
    dr_values = [digital_root(n) for n in values]
    segment_size = len(values) // 9  # Assuming 9 dimensions
    gateway_strengths = []
    
    for i in range(8):  # 8 boundaries between 9 dimensions
        boundary_pos = (i+1) * segment_size
        # Check 2 elements on each side of the boundary
        boundary_zone = values[max(0, boundary_pos-2):min(len(values), boundary_pos+3)]
        dr_zone = [digital_root(v) for v in boundary_zone]
        tesla_count = sum(1 for dr in dr_zone if dr in [3, 6, 9])
        dr9_count = sum(1 for dr in dr_zone if dr == 9)
        
        # Gateway strength is based on Tesla nodes and especially DR9 values
        strength = (tesla_count / len(dr_zone)) * (1 + dr9_count/len(dr_zone))
        gateway_strengths.append(strength)
    
    avg_gateway_strength = sum(gateway_strengths) / len(gateway_strengths) * 10  # Scale to 0-10
    
    # 4. Non-Linear Information Capacity
    # Based on Tesla node distribution and specific pattern frequencies
    tesla_percentage = get_tesla_node_percentage(values)
    
    # Check for critical patterns that enhance non-linear processing
    patterns = ["90/9", "7/3/7/3", "2/6/2/6", "3/6/9", "9/9/9"]
    seq_str = '/'.join(str(v) for v in values)
    
    pattern_matches = sum(1 for pattern in patterns if pattern in seq_str)
    pattern_score = pattern_matches / len(patterns)
    
    # Non-linear capacity combines Tesla percentage and pattern recognition
    non_linear_capacity = (tesla_percentage/100 * 0.6 + pattern_score * 0.4) * 100
    
    return {
        "Dimensional Coherence": dimensional_coherence,
        "Multidimensional Coupling Efficiency": coupling_efficiency,
        "Dimensional Gateway Strength": avg_gateway_strength,
        "Non-Linear Information Capacity": non_linear_capacity
    }

def analyze_dimensional_boundaries(sequence_str, dimensions=9):
    """
    Analyze the dimensional boundaries in the sequence to identify
    strengths and weaknesses in multidimensional coupling.
    """
    values = parse_sequence(sequence_str)
    dr_values = [digital_root(n) for n in values]
    
    # Divide sequence into dimensional segments
    segment_size = len(values) // dimensions
    segments = [values[i:i+segment_size] for i in range(0, len(values), segment_size)][:dimensions]
    
    # Analyze each boundary between dimensions
    boundary_analysis = []
    for i in range(len(segments) - 1):
        segment1 = segments[i]
        segment2 = segments[i+1]
        
        # Define boundary zone (last 5 of segment1, first 5 of segment2)
        boundary_size = 5
        boundary1 = segment1[-boundary_size:] if len(segment1) >= boundary_size else segment1
        boundary2 = segment2[:boundary_size] if len(segment2) >= boundary_size else segment2
        
        # Calculate digital roots at boundaries
        dr_boundary1 = [digital_root(v) for v in boundary1]
        dr_boundary2 = [digital_root(v) for v in boundary2]
        
        # Count Tesla nodes at boundaries
        tesla_count1 = sum(1 for dr in dr_boundary1 if dr in [3, 6, 9])
        tesla_count2 = sum(1 for dr in dr_boundary2 if dr in [3, 6, 9])
        
        # Check for DR=9 values (strongest Tesla nodes)
        dr9_count1 = sum(1 for dr in dr_boundary1 if dr == 9)
        dr9_count2 = sum(1 for dr in dr_boundary2 if dr == 9)
        
        # Analyze transition patterns
        # Specific patterns like 9-9, 3-6, 6-3 create strong coupling
        transition_patterns = []
        for j in range(min(len(dr_boundary1), len(dr_boundary2))):
            if (dr_boundary1[j], dr_boundary2[j]) in [(3, 6), (6, 3), (9, 9), (3, 9), (9, 3)]:
                transition_patterns.append((dr_boundary1[j], dr_boundary2[j]))
        
        # Calculate coupling strength for this boundary
        coupling_strength = (
            (tesla_count1 + tesla_count2) / (len(dr_boundary1) + len(dr_boundary2)) * 0.5 +
            (dr9_count1 + dr9_count2) / (len(dr_boundary1) + len(dr_boundary2)) * 0.3 +
            len(transition_patterns) / boundary_size * 0.2
        ) * 10  # Scale to 0-10
        
        boundary_analysis.append({
            "Boundary": f"Dim {i+1}-{i+2}",
            "Tesla Count": tesla_count1 + tesla_count2,
            "DR9 Count": dr9_count1 + dr9_count2,
            "Transition Patterns": transition_patterns,
            "Coupling Strength": coupling_strength
        })
    
    return boundary_analysis

def run_simulation():
    """Run comparative simulation between original, modified and refined sequences."""
    # Parse sequences
    original_seq = parse_sequence(ORIGINAL_SEQUENCE)
    modified_seq = parse_sequence(MODIFIED_SEQUENCE)
    refined_seq = parse_sequence(REFINED_SEQUENCE)
    
    # Calculate basic metrics
    original_metrics = {
        "Resonance Coupling": calculate_resonance_coupling(ORIGINAL_SEQUENCE),
        "Singularity Formation": calculate_singularity_formation(ORIGINAL_SEQUENCE),
        "Temporal Compression": calculate_temporal_compression(ORIGINAL_SEQUENCE),
        "Energy Stability": calculate_energy_stability(ORIGINAL_SEQUENCE),
    }
    
    modified_metrics = {
        "Resonance Coupling": calculate_resonance_coupling(MODIFIED_SEQUENCE),
        "Singularity Formation": calculate_singularity_formation(MODIFIED_SEQUENCE),
        "Temporal Compression": calculate_temporal_compression(MODIFIED_SEQUENCE),
        "Energy Stability": calculate_energy_stability(MODIFIED_SEQUENCE),
    }
    
    refined_metrics = {
        "Resonance Coupling": calculate_resonance_coupling(REFINED_SEQUENCE),
        "Singularity Formation": calculate_singularity_formation(REFINED_SEQUENCE),
        "Temporal Compression": calculate_temporal_compression(REFINED_SEQUENCE),
        "Energy Stability": calculate_energy_stability(REFINED_SEQUENCE),
    }
    
    # Calculate multidimensional metrics
    original_multidim = calculate_multidimensional_metrics(ORIGINAL_SEQUENCE)
    modified_multidim = calculate_multidimensional_metrics(MODIFIED_SEQUENCE)
    refined_multidim = calculate_multidimensional_metrics(REFINED_SEQUENCE)
    
    # Combine all metrics
    original_metrics.update(original_multidim)
    modified_metrics.update(modified_multidim)
    refined_metrics.update(refined_multidim)
    
    # Calculate percentage changes from original
    mod_percent_changes = {}
    refined_percent_changes = {}
    for key in original_metrics:
        if original_metrics[key] > 0:
            mod_percent_changes[key] = ((modified_metrics[key] - original_metrics[key]) / original_metrics[key]) * 100
            refined_percent_changes[key] = ((refined_metrics[key] - original_metrics[key]) / original_metrics[key]) * 100
        else:
            mod_percent_changes[key] = float('inf') if modified_metrics[key] > 0 else 0
            refined_percent_changes[key] = float('inf') if refined_metrics[key] > 0 else 0
            
    # Calculate percentage changes from modified to refined
    refined_vs_modified = {}
    for key in modified_metrics:
        if modified_metrics[key] > 0:
            refined_vs_modified[key] = ((refined_metrics[key] - modified_metrics[key]) / modified_metrics[key]) * 100
        else:
            refined_vs_modified[key] = float('inf') if refined_metrics[key] > 0 else 0
    
    # Print results
    print("\n=== SIMULATION RESULTS ===\n")
    print("Metric                            | Original    | Modified    | Refined     | Change from Original | Change from Modified")
    print("-" * 120)
    for key in original_metrics:
        print(f"{key:35} | {original_metrics[key]:10.4f} | {modified_metrics[key]:10.4f} | {refined_metrics[key]:10.4f} | {refined_percent_changes[key]:+8.2f}% | {refined_vs_modified[key]:+8.2f}%")
    
    # Return metrics for further analysis
    return {
        "original": original_metrics,
        "modified": modified_metrics,
        "refined": refined_metrics,
        "refined_vs_original": refined_percent_changes,
        "refined_vs_modified": refined_vs_modified
    }

def analyze_dimensional_boundaries_comparison():
    """Compare dimensional boundaries across the three sequence versions."""
    original_boundaries = analyze_dimensional_boundaries(ORIGINAL_SEQUENCE)
    modified_boundaries = analyze_dimensional_boundaries(MODIFIED_SEQUENCE)
    refined_boundaries = analyze_dimensional_boundaries(REFINED_SEQUENCE)
    
    # Print comparative analysis
    print("\n=== DIMENSIONAL BOUNDARY ANALYSIS ===\n")
    print("Boundary | Original    | Modified    | Refined     | Change from Orig. | Change from Mod.")
    print("-" * 100)
    
    for i, (orig, mod, ref) in enumerate(zip(original_boundaries, modified_boundaries, refined_boundaries)):
        boundary = orig["Boundary"]
        orig_strength = orig["Coupling Strength"]
        mod_strength = mod["Coupling Strength"]
        ref_strength = ref["Coupling Strength"]
        
        change_from_orig = ((ref_strength - orig_strength) / orig_strength) * 100 if orig_strength > 0 else 0
        change_from_mod = ((ref_strength - mod_strength) / mod_strength) * 100 if mod_strength > 0 else 0
        
        print(f"{boundary:8} | {orig_strength:10.2f} | {mod_strength:10.2f} | {ref_strength:10.2f} | {change_from_orig:+15.2f}% | {change_from_mod:+15.2f}%")
    
    # Calculate averages
    orig_avg = sum(b["Coupling Strength"] for b in original_boundaries) / len(original_boundaries)
    mod_avg = sum(b["Coupling Strength"] for b in modified_boundaries) / len(modified_boundaries)
    ref_avg = sum(b["Coupling Strength"] for b in refined_boundaries) / len(refined_boundaries)
    
    avg_change_from_orig = ((ref_avg - orig_avg) / orig_avg) * 100 if orig_avg > 0 else 0
    avg_change_from_mod = ((ref_avg - mod_avg) / mod_avg) * 100 if mod_avg > 0 else 0
    
    print("-" * 100)
    print(f"Average  | {orig_avg:10.2f} | {mod_avg:10.2f} | {ref_avg:10.2f} | {avg_change_from_orig:+15.2f}% | {avg_change_from_mod:+15.2f}%")
    
    return {
        "original_boundaries": original_boundaries,
        "modified_boundaries": modified_boundaries,
        "refined_boundaries": refined_boundaries
    }

def analyze_key_differences():
    """Analyze the key differences between the refined and modified sequences."""
    modified_values = parse_sequence(MODIFIED_SEQUENCE)
    refined_values = parse_sequence(REFINED_SEQUENCE)
    
    # Find positions where sequences differ
    differences = []
    for i, (mod, ref) in enumerate(zip(modified_values, refined_values)):
        if mod != ref:
            differences.append({
                "Position": i,
                "Modified": mod,
                "Refined": ref,
                "Modified DR": digital_root(mod),
                "Refined DR": digital_root(ref)
            })
    
    # Print differences
    print("\n=== KEY SEQUENCE DIFFERENCES ===\n")
    print("Position | Modified (DR) | Refined (DR) | Effect")
    print("-" * 80)
    
    for diff in differences:
        pos = diff["Position"]
        
        # Get context (3 elements before and after)
        context_start = max(0, pos - 3)
        context_end = min(len(modified_values), pos + 4)
        
        modified_context = modified_values[context_start:context_end]
        refined_context = refined_values[context_start:context_end]
        
        modified_str = f"{diff['Modified']} (DR={diff['Modified DR']})"
        refined_str = f"{diff['Refined']} (DR={diff['Refined DR']})"
        
        # Determine effect of change
        effects = []
        
        # Check Tesla node change
        if is_tesla_node(diff["Modified"]) != is_tesla_node(diff["Refined"]):
            effects.append("Tesla node added/removed")
        
        # Check digital root change
        if diff["Modified DR"] != diff["Refined DR"]:
            effects.append(f"DR changed: {diff['Modified DR']} → {diff['Refined DR']}")
        
        # Check for specific pattern formation
        if diff["Refined"] == 90:
            effects.append("Added 90 (DR9) transition node")
        
        effect_str = ", ".join(effects) if effects else "Minor numeric value change"
        
        # Format context to highlight the changed element
        def format_context(ctx, change_pos):
            relative_pos = change_pos - context_start
            return "/".join(
                f"[{v}]" if i == relative_pos else str(v)
                for i, v in enumerate(ctx)
            )
        
        print(f"{pos:8} | {modified_str:13} | {refined_str:13} | {effect_str}")
    
    return differences

if __name__ == "__main__":
    results = run_simulation()
    analyze_dimensional_boundaries_comparison()
    analyze_key_differences()