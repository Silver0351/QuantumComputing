"""
Detailed analysis of multidimensional pathways and information flow
in the modified sequence configuration.
"""

import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict

# Define the two sequences for comparison
ORIGINAL_SEQUENCE = "1/5/1/3/6/9/10/1/5/1/50/1/5/1/363/696/1/8/1/90/1/999999/9999999/3636363/12321/54545/99999/1/5/1/8/363/369/636/999/12321/5/4/5/4/55555/44444/151/363/696/1/8/1/1/1/1/1/7/3/7/3/1/2/6/2/6/1/9999999/363/999999/636/99999/969/8/1/5/1/12321/8/1/181/8/151/696/969/369/181/8/1/10/1583615472519/15836154725194951/278451/154872/10/2/7/2/7/10/151/555/444/111/9/8/1/181/8/151/20/12321/696/969/369/181/8/1/5/1"

MODIFIED_SEQUENCE = "1/5/1/3/6/9/10/1/5/1/50/1/5/1/363/696/1/8/1/90/1/999999/9999999/3636363/12321/54545/99999/1/5/1/8/363/369/636/999/12321/5/4/5/4/55555/44444/151/363/696/1/8/1/1/1/1/1/7/3/7/3/1/2/6/2/6/1/90/9999999/363/999999/636/99999/969/8/1/5/1/12321/8/1/181/8/151/696/969/369/181/8/1/10/1583615472519/15836154725194951/278451/154872/10/2/7/2/7/10/151/555/444/111/9/8/1/181/8/151/90/20/12321/696/969/369/181/8/1/5/1"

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

def analyze_dimensional_pathways(sequence_str, dimensions=9):
    """
    Analyze the multidimensional pathways in the sequence
    to identify information flow patterns across dimensions.
    """
    values = parse_sequence(sequence_str)
    dr_values = [digital_root(n) for n in values]
    
    # Divide sequence into dimensional segments
    segment_size = len(values) // dimensions
    segments = [values[i:i+segment_size] for i in range(0, len(values), segment_size)][:dimensions]
    dr_segments = [dr_values[i:i+segment_size] for i in range(0, len(dr_values), segment_size)][:dimensions]
    
    # Calculate dimensional characteristics
    dimensional_stats = []
    for i, (segment, dr_segment) in enumerate(zip(segments, dr_segments)):
        dim_index = i + 1
        
        # Count Tesla nodes in this dimension
        tesla_count = sum(1 for dr in dr_segment if dr in [3, 6, 9])
        tesla_percentage = tesla_count / len(dr_segment) * 100
        
        # Calculate average value and digital root
        avg_value = sum(segment) / len(segment) if segment else 0
        avg_dr = sum(dr_segment) / len(dr_segment) if dr_segment else 0
        
        # Identify important sequences/patterns in this dimension
        patterns = []
        # Check for 3/6/9 pattern
        for j in range(len(dr_segment) - 2):
            if dr_segment[j:j+3] == [3, 6, 9]:
                patterns.append("3/6/9")
        
        # Check for 1/5/1 pattern (Golden ratio)
        for j in range(len(dr_segment) - 2):
            if dr_segment[j:j+3] == [1, 5, 1]:
                patterns.append("1/5/1")
        
        # Check for buffer zones (1/1/1/1/1)
        for j in range(len(dr_segment) - 4):
            if dr_segment[j:j+5] == [1, 1, 1, 1, 1]:
                patterns.append("1/1/1/1/1")
        
        dimensional_stats.append({
            "Dimension": dim_index,
            "Tesla Count": tesla_count,
            "Tesla Percentage": tesla_percentage,
            "Average Value": avg_value,
            "Average DR": avg_dr,
            "Patterns": patterns,
            "DR Distribution": {i: dr_segment.count(i) for i in range(1, 10)}
        })
    
    return dimensional_stats

def analyze_multidimensional_flow(sequence_str, dimensions=9):
    """
    Analyze the information flow across dimensions in the sequence.
    """
    values = parse_sequence(sequence_str)
    dr_values = [digital_root(n) for n in values]
    
    # Find all Tesla nodes and their positions
    tesla_positions = [(i, v, dr) for i, (v, dr) in enumerate(zip(values, dr_values)) if dr in [3, 6, 9]]
    
    # Organize Tesla nodes by dimension
    dim_size = len(values) // dimensions
    tesla_by_dim = defaultdict(list)
    
    for pos, val, dr in tesla_positions:
        dim = (pos // dim_size) + 1
        dim_pos = pos % dim_size
        tesla_by_dim[dim].append((dim_pos, val, dr))
    
    # Analyze information flow paths through Tesla nodes
    flow_paths = []
    
    # Identify sequential paths across dimensional boundaries
    for dim in range(1, dimensions):
        current_dim_nodes = sorted(tesla_by_dim[dim], key=lambda x: x[0])
        next_dim_nodes = sorted(tesla_by_dim[dim+1], key=lambda x: x[0])
        
        # Check for potential flow paths (nodes near the boundary)
        boundary_area = dim_size // 4  # Consider nodes within 25% of boundary
        
        # Nodes in current dimension near the end
        current_boundary_nodes = [n for n in current_dim_nodes if n[0] >= dim_size - boundary_area]
        
        # Nodes in next dimension near the beginning
        next_boundary_nodes = [n for n in next_dim_nodes if n[0] < boundary_area]
        
        if current_boundary_nodes and next_boundary_nodes:
            # Sort by proximity to boundary
            current_boundary_nodes.sort(key=lambda x: dim_size - x[0])
            next_boundary_nodes.sort(key=lambda x: x[0])
            
            # Create flow path
            flow_paths.append({
                "From": f"Dim {dim}: {current_boundary_nodes[0][2]} (pos {current_boundary_nodes[0][0]})",
                "To": f"Dim {dim+1}: {next_boundary_nodes[0][2]} (pos {next_boundary_nodes[0][0]})",
                "Strength": calculate_path_strength(current_boundary_nodes[0][2], next_boundary_nodes[0][2])
            })
    
    return {
        "Tesla by Dimension": dict(tesla_by_dim),
        "Flow Paths": flow_paths
    }

def calculate_path_strength(source_dr, target_dr):
    """
    Calculate the strength of a multidimensional path based on the source
    and target Tesla node values.
    
    The theory is that certain combinations create stronger pathways:
    9→9: Strongest possible connection
    3→6, 6→3: Complementary connections (strong)
    3→9, 9→3, 6→9, 9→6: Enhanced connections (very strong)
    """
    path_strengths = {
        (9, 9): 10.0,  # Perfect resonance
        (3, 6): 8.5,   # Complementary upward
        (6, 3): 8.5,   # Complementary downward
        (3, 9): 9.0,   # Enhanced upward
        (9, 3): 9.0,   # Enhanced downward
        (6, 9): 9.0,   # Enhanced upward
        (9, 6): 9.0,   # Enhanced downward
    }
    
    return path_strengths.get((source_dr, target_dr), 7.0)  # Default for other combinations

def analyze_differences():
    """
    Compare the multidimensional characteristics between the original
    and modified sequences.
    """
    original_stats = analyze_dimensional_pathways(ORIGINAL_SEQUENCE)
    modified_stats = analyze_dimensional_pathways(MODIFIED_SEQUENCE)
    
    original_flow = analyze_multidimensional_flow(ORIGINAL_SEQUENCE)
    modified_flow = analyze_multidimensional_flow(MODIFIED_SEQUENCE)
    
    # Compare Tesla node distribution by dimension
    print("\n=== TESLA NODE DISTRIBUTION BY DIMENSION ===\n")
    print("Dimension | Original Count (%) | Modified Count (%) | Change")
    print("-" * 70)
    
    total_original_tesla = sum(dim["Tesla Count"] for dim in original_stats)
    total_modified_tesla = sum(dim["Tesla Count"] for dim in modified_stats)
    
    for i in range(len(original_stats)):
        orig_count = original_stats[i]["Tesla Count"]
        mod_count = modified_stats[i]["Tesla Count"]
        
        orig_pct = orig_count / len(original_stats[i]["DR Distribution"])
        mod_pct = mod_count / len(modified_stats[i]["DR Distribution"])
        
        change = mod_count - orig_count
        
        print(f"Dim {i+1:2}   | {orig_count:4} ({orig_pct*100:5.1f}%) | {mod_count:4} ({mod_pct*100:5.1f}%) | {change:+2}")
    
    print("-" * 70)
    print(f"Total    | {total_original_tesla:4}            | {total_modified_tesla:4}            | {total_modified_tesla-total_original_tesla:+2}")
    
    # Compare non-linear information pathways
    print("\n=== MULTIDIMENSIONAL FLOW PATHS ===\n")
    print("Flow Path | Original Strength | Modified Strength | Change")
    print("-" * 70)
    
    # Get all possible dimension pairs
    dim_pairs = [(i, i+1) for i in range(1, 9)]
    
    # Extract flow paths
    original_paths = {(int(p["From"].split()[1][:-1]), int(p["To"].split()[1][:-1])): p["Strength"] 
                     for p in original_flow["Flow Paths"]}
    
    modified_paths = {(int(p["From"].split()[1][:-1]), int(p["To"].split()[1][:-1])): p["Strength"] 
                     for p in modified_flow["Flow Paths"]}
    
    total_original_strength = 0
    total_modified_strength = 0
    
    for dim1, dim2 in dim_pairs:
        orig_strength = original_paths.get((dim1, dim2), 0)
        mod_strength = modified_paths.get((dim1, dim2), 0)
        
        change = mod_strength - orig_strength
        change_pct = (change / orig_strength * 100) if orig_strength > 0 else float('inf')
        
        print(f"Dim {dim1}-{dim2} | {orig_strength:16.2f} | {mod_strength:16.2f} | {change:+7.2f} ({change_pct:+6.1f}%)")
        
        total_original_strength += orig_strength
        total_modified_strength += mod_strength
    
    print("-" * 70)
    
    total_change = total_modified_strength - total_original_strength
    total_change_pct = (total_change / total_original_strength * 100) if total_original_strength > 0 else float('inf')
    
    print(f"Total     | {total_original_strength:16.2f} | {total_modified_strength:16.2f} | {total_change:+7.2f} ({total_change_pct:+6.1f}%)")
    
    # Compare DR9 distribution (most important for multidimensional coupling)
    print("\n=== DR9 DISTRIBUTION BY DIMENSION ===\n")
    print("Dimension | Original DR9 Count | Modified DR9 Count | Change")
    print("-" * 70)
    
    total_original_dr9 = 0
    total_modified_dr9 = 0
    
    for i in range(len(original_stats)):
        orig_dr9 = original_stats[i]["DR Distribution"].get(9, 0)
        mod_dr9 = modified_stats[i]["DR Distribution"].get(9, 0)
        
        change = mod_dr9 - orig_dr9
        
        print(f"Dim {i+1:2}   | {orig_dr9:18} | {mod_dr9:18} | {change:+6}")
        
        total_original_dr9 += orig_dr9
        total_modified_dr9 += mod_dr9
    
    print("-" * 70)
    print(f"Total    | {total_original_dr9:18} | {total_modified_dr9:18} | {total_modified_dr9-total_original_dr9:+6}")
    
    # Summary of key multidimensional improvements
    dr9_increase = (total_modified_dr9 - total_original_dr9)
    flow_strength_increase = total_change_pct
    
    print("\n=== MULTIDIMENSIONAL IMPROVEMENT SUMMARY ===\n")
    print(f"1. DR9 Node Increase: {dr9_increase:+d} nodes (+{dr9_increase/total_original_dr9*100:.2f}%)")
    print(f"2. Flow Path Strength: {flow_strength_increase:+.2f}%")
    
    # Calculate overall multidimensional enhancement
    # Weighted average of improvements
    overall_enhancement = (
        0.4 * (dr9_increase/total_original_dr9*100) +
        0.6 * flow_strength_increase
    )
    
    print(f"3. Overall Multidimensional Enhancement: {overall_enhancement:+.2f}%")
    
    return {
        "original_stats": original_stats,
        "modified_stats": modified_stats,
        "original_flow": original_flow,
        "modified_flow": modified_flow,
        "overall_enhancement": overall_enhancement
    }

if __name__ == "__main__":
    analyze_differences()