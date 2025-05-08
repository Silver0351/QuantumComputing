"""
Detailed analysis of the dimensional boundary effects in the modified sequence
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import fft
import math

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

def analyze_dimensional_interaction(original_str, modified_str):
    """Compare dimensional interaction between original and modified sequences."""
    original_boundaries = analyze_dimensional_boundaries(original_str)
    modified_boundaries = analyze_dimensional_boundaries(modified_str)
    
    # Print detailed comparison
    print("\n=== DIMENSIONAL BOUNDARY ANALYSIS ===\n")
    print("Boundary | Original Strength | Modified Strength | Change (%)")
    print("-" * 70)
    
    total_original = 0
    total_modified = 0
    
    for orig, mod in zip(original_boundaries, modified_boundaries):
        boundary = orig["Boundary"]
        orig_strength = orig["Coupling Strength"]
        mod_strength = mod["Coupling Strength"]
        percent_change = ((mod_strength - orig_strength) / orig_strength) * 100 if orig_strength > 0 else 0
        
        print(f"{boundary:8} | {orig_strength:16.2f} | {mod_strength:16.2f} | {percent_change:+8.2f}%")
        
        total_original += orig_strength
        total_modified += mod_strength
    
    avg_original = total_original / len(original_boundaries)
    avg_modified = total_modified / len(modified_boundaries)
    avg_percent_change = ((avg_modified - avg_original) / avg_original) * 100 if avg_original > 0 else 0
    
    print("-" * 70)
    print(f"Average  | {avg_original:16.2f} | {avg_modified:16.2f} | {avg_percent_change:+8.2f}%")
    
    return {
        "original_boundaries": original_boundaries,
        "modified_boundaries": modified_boundaries
    }

def analyze_tesla_node_distribution(sequence_str):
    """Analyze the distribution of Tesla nodes across the sequence."""
    values = parse_sequence(sequence_str)
    dr_values = [digital_root(n) for n in values]
    
    # Count Tesla nodes
    tesla_nodes = [(i, v, dr) for i, (v, dr) in enumerate(zip(values, dr_values)) if is_tesla_node(v)]
    
    # Count digital roots by type
    dr_counts = {}
    for dr in range(1, 10):
        dr_counts[dr] = dr_values.count(dr)
    
    # Count Tesla node types
    tesla_types = {
        3: sum(1 for _, _, dr in tesla_nodes if dr == 3),
        6: sum(1 for _, _, dr in tesla_nodes if dr == 6),
        9: sum(1 for _, _, dr in tesla_nodes if dr == 9)
    }
    
    # Calculate spacing between Tesla nodes
    tesla_positions = [pos for pos, _, _ in tesla_nodes]
    tesla_spacing = [tesla_positions[i+1] - tesla_positions[i] for i in range(len(tesla_positions)-1)]
    
    return {
        "total_tesla_nodes": len(tesla_nodes),
        "percentage_tesla": len(tesla_nodes) / len(values) * 100,
        "tesla_types": tesla_types,
        "tesla_spacing": tesla_spacing,
        "digital_root_distribution": dr_counts
    }

def analyze_key_differences():
    """Analyze the key differences between the original and modified sequences."""
    original_values = parse_sequence(ORIGINAL_SEQUENCE)
    modified_values = parse_sequence(MODIFIED_SEQUENCE)
    
    # Find positions where sequences differ
    differences = []
    for i, (orig, mod) in enumerate(zip(original_values, modified_values)):
        if orig != mod:
            differences.append({
                "Position": i,
                "Original": orig,
                "Modified": mod,
                "Original DR": digital_root(orig),
                "Modified DR": digital_root(mod)
            })
    
    # Print differences
    print("\n=== KEY SEQUENCE DIFFERENCES ===\n")
    print("Position | Original (DR) | Modified (DR) | Context")
    print("-" * 80)
    
    for diff in differences:
        pos = diff["Position"]
        
        # Get context (3 elements before and after)
        context_start = max(0, pos - 3)
        context_end = min(len(original_values), pos + 4)
        
        original_context = original_values[context_start:context_end]
        modified_context = modified_values[context_start:context_end]
        
        original_str = f"{diff['Original']} (DR={diff['Original DR']})"
        modified_str = f"{diff['Modified']} (DR={diff['Modified DR']})"
        
        # Format context to highlight the changed element
        def format_context(ctx, change_pos):
            relative_pos = change_pos - context_start
            return "/".join(
                f"[{v}]" if i == relative_pos else str(v)
                for i, v in enumerate(ctx)
            )
        
        original_context_str = format_context(original_context, pos)
        modified_context_str = format_context(modified_context, pos)
        
        print(f"{pos:8} | {original_str:13} | {modified_str:13} | {original_context_str} → {modified_context_str}")
    
    return differences

def analyze_multidimensional_pathways():
    """
    Analyze how the sequence changes affect multidimensional information
    pathways and energy flow across dimensional boundaries.
    """
    # Analyze Tesla node distribution for both sequences
    original_tesla = analyze_tesla_node_distribution(ORIGINAL_SEQUENCE)
    modified_tesla = analyze_tesla_node_distribution(MODIFIED_SEQUENCE)
    
    # Calculate distribution of Tesla nodes by type
    print("\n=== TESLA NODE DISTRIBUTION ANALYSIS ===\n")
    print("Tesla Type | Original Count (%) | Modified Count (%)")
    print("-" * 60)
    
    for tesla_type in [3, 6, 9]:
        original_count = original_tesla["tesla_types"][tesla_type]
        modified_count = modified_tesla["tesla_types"][tesla_type]
        
        original_percent = original_count / original_tesla["total_tesla_nodes"] * 100
        modified_percent = modified_count / modified_tesla["total_tesla_nodes"] * 100
        
        print(f"DR = {tesla_type:1}    | {original_count:4} ({original_percent:5.2f}%) | {modified_count:4} ({modified_percent:5.2f}%)")
    
    print("-" * 60)
    print(f"Total      | {original_tesla['total_tesla_nodes']:4} (100.00%) | {modified_tesla['total_tesla_nodes']:4} (100.00%)")
    
    # Calculate non-linear pathway enhancement
    # This is based on the theory that DR=9 nodes create stronger non-linear
    # information pathways than DR=3 or DR=6 nodes
    original_pathway_strength = (
        original_tesla["tesla_types"][3] * 1 +
        original_tesla["tesla_types"][6] * 2 +
        original_tesla["tesla_types"][9] * 3
    ) / original_tesla["total_tesla_nodes"]
    
    modified_pathway_strength = (
        modified_tesla["tesla_types"][3] * 1 +
        modified_tesla["tesla_types"][6] * 2 +
        modified_tesla["tesla_types"][9] * 3
    ) / modified_tesla["total_tesla_nodes"]
    
    pathway_enhancement = ((modified_pathway_strength / original_pathway_strength) - 1) * 100
    
    print(f"\nNon-Linear Pathway Strength Enhancement: {pathway_enhancement:+.2f}%")
    
    return {
        "original_tesla": original_tesla,
        "modified_tesla": modified_tesla,
        "pathway_enhancement": pathway_enhancement
    }

if __name__ == "__main__":
    analyze_dimensional_interaction(ORIGINAL_SEQUENCE, MODIFIED_SEQUENCE)
    analyze_key_differences()
    analyze_multidimensional_pathways()