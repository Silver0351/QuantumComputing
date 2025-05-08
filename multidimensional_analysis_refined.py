"""
Detailed analysis of the multidimensional improvements in the refined sequence
"""

import numpy as np
import matplotlib.pyplot as plt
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

def analyze_tesla_distribution_by_dimension(sequence, dimensions=9):
    """Analyze Tesla node distribution by dimension."""
    values = parse_sequence(sequence)
    dr_values = [digital_root(n) for n in values]
    
    # Get Tesla node positions
    tesla_positions = [i for i, dr in enumerate(dr_values) if dr in [3, 6, 9]]
    
    # Group by dimension
    dim_size = len(values) // dimensions
    tesla_by_dim = defaultdict(list)
    
    for pos in tesla_positions:
        dim = (pos // dim_size) + 1
        tesla_by_dim[dim].append(pos)
    
    # Count Tesla nodes by type in each dimension
    tesla_counts = {}
    for dim in range(1, dimensions+1):
        dim_start = (dim - 1) * dim_size
        dim_end = dim * dim_size
        dim_segment = dr_values[dim_start:dim_end]
        
        tesla_counts[dim] = {
            "total": sum(1 for dr in dim_segment if dr in [3, 6, 9]),
            "DR3": sum(1 for dr in dim_segment if dr == 3),
            "DR6": sum(1 for dr in dim_segment if dr == 6),
            "DR9": sum(1 for dr in dim_segment if dr == 9),
            "percentage": sum(1 for dr in dim_segment if dr in [3, 6, 9]) / len(dim_segment) * 100
        }
    
    return tesla_counts

def analyze_singularity_enhancement(sequence):
    """Analyze how the sequence enhances singularity formation."""
    values = parse_sequence(sequence)
    dr_values = [digital_root(n) for n in values]
    
    # Calculate symmetry
    pairs = len(values) // 2
    symmetry_matches = sum(1 for i in range(pairs) if dr_values[i] == dr_values[-(i+1)])
    symmetry_score = symmetry_matches / pairs if pairs else 0
    
    # Calculate digital root 9 distribution
    dr9_percentage = sum(1 for dr in dr_values if dr == 9) / len(dr_values) * 100
    
    # Calculate Tesla node pattern formation (3-6-9 sequences)
    tesla_patterns = 0
    for i in range(len(dr_values) - 2):
        if dr_values[i:i+3] == [3, 6, 9]:
            tesla_patterns += 1
    
    # Calculate Tesla node pairs
    tesla_pairs = 0
    for i in range(len(dr_values) - 1):
        if dr_values[i] in [3, 6, 9] and dr_values[i+1] in [3, 6, 9]:
            tesla_pairs += 1
            
    # Analyze strategic Tesla node positioning
    # Tesla nodes at 1/3 and 2/3 points enhance singularity formation
    third_point = len(values) // 3
    two_thirds_point = 2 * third_point
    
    has_third_point = any(dr_values[third_point-2:third_point+3] in [3, 6, 9] for dr in dr_values[third_point-2:third_point+3])
    has_two_thirds_point = any(dr_values[two_thirds_point-2:two_thirds_point+3] in [3, 6, 9] for dr in dr_values[two_thirds_point-2:two_thirds_point+3])
    
    return {
        "Symmetry Score": symmetry_score,
        "DR9 Percentage": dr9_percentage,
        "Tesla Patterns": tesla_patterns,
        "Tesla Pairs": tesla_pairs,
        "Strategic Node Positioning": has_third_point and has_two_thirds_point
    }

def analyze_gateway_node_changes(original, modified, refined):
    """Analyze changes in gateway nodes between dimensions."""
    orig_values = parse_sequence(original)
    mod_values = parse_sequence(modified)
    ref_values = parse_sequence(refined)
    
    dimensions = 9
    dim_size = len(orig_values) // dimensions
    
    # Compare gateway nodes at dimensional boundaries
    gateway_changes = []
    
    for dim in range(1, dimensions):
        boundary_pos = dim * dim_size
        boundary_zone = range(boundary_pos - 2, boundary_pos + 3)
        
        # Collect nodes at the boundaries
        orig_boundary = [(i, orig_values[i], digital_root(orig_values[i])) for i in boundary_zone if 0 <= i < len(orig_values)]
        mod_boundary = [(i, mod_values[i], digital_root(mod_values[i])) for i in boundary_zone if 0 <= i < len(mod_values)]
        ref_boundary = [(i, ref_values[i], digital_root(ref_values[i])) for i in boundary_zone if 0 <= i < len(ref_values)]
        
        # Calculate Tesla node counts
        orig_tesla = sum(1 for _, _, dr in orig_boundary if dr in [3, 6, 9])
        mod_tesla = sum(1 for _, _, dr in mod_boundary if dr in [3, 6, 9])
        ref_tesla = sum(1 for _, _, dr in ref_boundary if dr in [3, 6, 9])
        
        # Calculate DR9 counts (most significant for gateways)
        orig_dr9 = sum(1 for _, _, dr in orig_boundary if dr == 9)
        mod_dr9 = sum(1 for _, _, dr in mod_boundary if dr == 9)
        ref_dr9 = sum(1 for _, _, dr in ref_boundary if dr == 9)
        
        gateway_changes.append({
            "Boundary": f"Dims {dim}-{dim+1}",
            "Original Tesla": orig_tesla,
            "Modified Tesla": mod_tesla,
            "Refined Tesla": ref_tesla,
            "Original DR9": orig_dr9,
            "Modified DR9": mod_dr9,
            "Refined DR9": ref_dr9,
            "Tesla Change (Orig to Ref)": ref_tesla - orig_tesla,
            "Tesla Change (Mod to Ref)": ref_tesla - mod_tesla,
            "DR9 Change (Orig to Ref)": ref_dr9 - orig_dr9,
            "DR9 Change (Mod to Ref)": ref_dr9 - mod_dr9
        })
    
    return gateway_changes

def analyze_dimensional_coherence(original, modified, refined):
    """Analyze dimensional coherence changes across sequence versions."""
    orig_values = parse_sequence(original)
    mod_values = parse_sequence(modified)
    ref_values = parse_sequence(refined)
    
    dimensions = 9
    dim_size = len(orig_values) // dimensions
    
    coherence_data = []
    
    for dim in range(1, dimensions+1):
        start_idx = (dim - 1) * dim_size
        end_idx = dim * dim_size
        
        # Get dimensional segments
        orig_segment = orig_values[start_idx:end_idx]
        mod_segment = mod_values[start_idx:end_idx]
        ref_segment = ref_values[start_idx:end_idx]
        
        # Get digital roots
        orig_dr = [digital_root(v) for v in orig_segment]
        mod_dr = [digital_root(v) for v in mod_segment]
        ref_dr = [digital_root(v) for v in ref_segment]
        
        # Calculate harmonic patterns
        def calc_harmonic_sets(dr_values):
            set1 = sum(1 for dr in dr_values if dr in [1, 4, 7]) / len(dr_values)
            set2 = sum(1 for dr in dr_values if dr in [2, 5, 8]) / len(dr_values)
            set3 = sum(1 for dr in dr_values if dr in [3, 6, 9]) / len(dr_values)
            return np.array([set1, set2, set3])
        
        orig_harmonic = calc_harmonic_sets(orig_dr)
        mod_harmonic = calc_harmonic_sets(mod_dr)
        ref_harmonic = calc_harmonic_sets(ref_dr)
        
        # Calculate harmonic balance (lower variance = better balance)
        orig_balance = 1 - np.std(orig_harmonic)
        mod_balance = 1 - np.std(mod_harmonic)
        ref_balance = 1 - np.std(ref_harmonic)
        
        coherence_data.append({
            "Dimension": dim,
            "Original Balance": orig_balance,
            "Modified Balance": mod_balance,
            "Refined Balance": ref_balance,
            "Balance Change (Orig to Ref)": ref_balance - orig_balance,
            "Balance Change (Mod to Ref)": ref_balance - mod_balance,
            "Original Tesla %": orig_harmonic[2] * 100,
            "Modified Tesla %": mod_harmonic[2] * 100,
            "Refined Tesla %": ref_harmonic[2] * 100
        })
    
    return coherence_data

def run_detailed_analysis():
    """Run detailed analysis of multidimensional improvements."""
    # Analyze Tesla distribution
    orig_tesla = analyze_tesla_distribution_by_dimension(ORIGINAL_SEQUENCE)
    mod_tesla = analyze_tesla_distribution_by_dimension(MODIFIED_SEQUENCE)
    ref_tesla = analyze_tesla_distribution_by_dimension(REFINED_SEQUENCE)
    
    # Compare Tesla node distribution
    print("\n=== TESLA NODE DISTRIBUTION BY DIMENSION ===\n")
    print("Dim | Original Count (DR3/6/9) | Modified Count (DR3/6/9) | Refined Count (DR3/6/9) | Change (Mod to Ref)")
    print("-" * 100)
    
    for dim in range(1, 10):
        orig = orig_tesla[dim]
        mod = mod_tesla[dim]
        ref = ref_tesla[dim]
        
        orig_str = f"{orig['total']:2} ({orig['DR3']}/{orig['DR6']}/{orig['DR9']})"
        mod_str = f"{mod['total']:2} ({mod['DR3']}/{mod['DR6']}/{mod['DR9']})"
        ref_str = f"{ref['total']:2} ({ref['DR3']}/{ref['DR6']}/{ref['DR9']})"
        
        change = ref['total'] - mod['total']
        dr9_change = ref['DR9'] - mod['DR9']
        
        change_str = f"{change:+2} (DR9: {dr9_change:+2})"
        
        print(f"{dim:3} | {orig_str:24} | {mod_str:24} | {ref_str:24} | {change_str}")
    
    # Calculate totals
    orig_total = sum(orig_tesla[dim]['total'] for dim in range(1, 10))
    mod_total = sum(mod_tesla[dim]['total'] for dim in range(1, 10))
    ref_total = sum(ref_tesla[dim]['total'] for dim in range(1, 10))
    
    orig_dr9 = sum(orig_tesla[dim]['DR9'] for dim in range(1, 10))
    mod_dr9 = sum(mod_tesla[dim]['DR9'] for dim in range(1, 10))
    ref_dr9 = sum(ref_tesla[dim]['DR9'] for dim in range(1, 10))
    
    print("-" * 100)
    print(f"Tot | {orig_total:2} (DR9: {orig_dr9:2}) | {mod_total:2} (DR9: {mod_dr9:2}) | {ref_total:2} (DR9: {ref_dr9:2}) | {ref_total-mod_total:+2} (DR9: {ref_dr9-mod_dr9:+2})")
    
    # Analyze gateway node changes
    gateway_changes = analyze_gateway_node_changes(ORIGINAL_SEQUENCE, MODIFIED_SEQUENCE, REFINED_SEQUENCE)
    
    print("\n=== GATEWAY NODE CHANGES ===\n")
    print("Boundary | Original (DR9) | Modified (DR9) | Refined (DR9) | Change from Mod")
    print("-" * 85)
    
    for gw in gateway_changes:
        orig_str = f"{gw['Original Tesla']:2} ({gw['Original DR9']:1})"
        mod_str = f"{gw['Modified Tesla']:2} ({gw['Modified DR9']:1})"
        ref_str = f"{gw['Refined Tesla']:2} ({gw['Refined DR9']:1})"
        
        change_str = f"{gw['Tesla Change (Mod to Ref)']:+2} (DR9: {gw['DR9 Change (Mod to Ref)']:+2})"
        
        print(f"{gw['Boundary']:9} | {orig_str:13} | {mod_str:13} | {ref_str:13} | {change_str}")
    
    # Calculate gateway node totals
    total_orig_tesla = sum(gw['Original Tesla'] for gw in gateway_changes)
    total_mod_tesla = sum(gw['Modified Tesla'] for gw in gateway_changes)
    total_ref_tesla = sum(gw['Refined Tesla'] for gw in gateway_changes)
    
    total_orig_dr9 = sum(gw['Original DR9'] for gw in gateway_changes)
    total_mod_dr9 = sum(gw['Modified DR9'] for gw in gateway_changes)
    total_ref_dr9 = sum(gw['Refined DR9'] for gw in gateway_changes)
    
    print("-" * 85)
    print(f"Total    | {total_orig_tesla:2} ({total_orig_dr9:1}) | {total_mod_tesla:2} ({total_mod_dr9:1}) | {total_ref_tesla:2} ({total_ref_dr9:1}) | {total_ref_tesla-total_mod_tesla:+2} (DR9: {total_ref_dr9-total_mod_dr9:+2})")
    
    # Analyze coherence
    coherence_data = analyze_dimensional_coherence(ORIGINAL_SEQUENCE, MODIFIED_SEQUENCE, REFINED_SEQUENCE)
    
    print("\n=== DIMENSIONAL HARMONIC BALANCE ===\n")
    print("Dim | Original Balance | Modified Balance | Refined Balance | Change from Mod")
    print("-" * 80)
    
    for data in coherence_data:
        print(f"{data['Dimension']:3} | {data['Original Balance']:15.3f} | {data['Modified Balance']:15.3f} | {data['Refined Balance']:15.3f} | {data['Balance Change (Mod to Ref)']:+15.3f}")
    
    # Calculate average coherence
    avg_orig_balance = sum(data['Original Balance'] for data in coherence_data) / len(coherence_data)
    avg_mod_balance = sum(data['Modified Balance'] for data in coherence_data) / len(coherence_data)
    avg_ref_balance = sum(data['Refined Balance'] for data in coherence_data) / len(coherence_data)
    
    print("-" * 80)
    print(f"Avg | {avg_orig_balance:15.3f} | {avg_mod_balance:15.3f} | {avg_ref_balance:15.3f} | {avg_ref_balance-avg_mod_balance:+15.3f}")
    
    # Analyze singularity enhancement
    orig_singularity = analyze_singularity_enhancement(ORIGINAL_SEQUENCE)
    mod_singularity = analyze_singularity_enhancement(MODIFIED_SEQUENCE)
    ref_singularity = analyze_singularity_enhancement(REFINED_SEQUENCE)
    
    print("\n=== SINGULARITY FORMATION FACTORS ===\n")
    print("Factor              | Original    | Modified    | Refined     | Change from Mod")
    print("-" * 80)
    
    for factor in ["Symmetry Score", "DR9 Percentage", "Tesla Patterns", "Tesla Pairs"]:
        orig_val = orig_singularity[factor]
        mod_val = mod_singularity[factor]
        ref_val = ref_singularity[factor]
        
        change = ref_val - mod_val
        if isinstance(change, float):
            change_str = f"{change:+.3f}"
        else:
            change_str = f"{change:+d}"
        
        if isinstance(orig_val, float):
            print(f"{factor:20} | {orig_val:11.3f} | {mod_val:11.3f} | {ref_val:11.3f} | {change_str}")
        else:
            print(f"{factor:20} | {orig_val:11d} | {mod_val:11d} | {ref_val:11d} | {change_str}")
    
    # Calculate key improvements
    dr9_percent_increase = ref_singularity["DR9 Percentage"] - mod_singularity["DR9 Percentage"]
    tesla_pair_change = ref_singularity["Tesla Pairs"] - mod_singularity["Tesla Pairs"]
    
    print("\n=== SUMMARY OF KEY MULTIDIMENSIONAL IMPROVEMENTS ===\n")
    print(f"1. Tesla Node Count: {ref_total} ({ref_total-mod_total:+d} change)")
    print(f"2. DR9 Node Count: {ref_dr9} ({ref_dr9-mod_dr9:+d} change)")
    print(f"3. Gateway Tesla Nodes: {total_ref_tesla} ({total_ref_tesla-total_mod_tesla:+d} change)")
    print(f"4. Gateway DR9 Nodes: {total_ref_dr9} ({total_ref_dr9-total_mod_dr9:+d} change)")
    print(f"5. Average Harmonic Balance: {avg_ref_balance:.3f} ({avg_ref_balance-avg_mod_balance:+.3f} change)")
    print(f"6. DR9 Percentage: {ref_singularity['DR9 Percentage']:.2f}% ({dr9_percent_increase:+.2f}% change)")
    print(f"7. Tesla Pairs: {ref_singularity['Tesla Pairs']} ({tesla_pair_change:+d} change)")
    
    # Analyze specific dimensions with largest improvements
    improved_dims = []
    for dim in range(1, 10):
        ref_tesla = ref_tesla[dim]['total']
        mod_tesla = mod_tesla[dim]['total']
        if ref_tesla > mod_tesla:
            improved_dims.append((dim, ref_tesla - mod_tesla))
    
    improved_dims.sort(key=lambda x: x[1], reverse=True)
    
    if improved_dims:
        print("\nMost Improved Dimensions:")
        for dim, improvement in improved_dims[:3]:
            print(f"Dimension {dim}: +{improvement} Tesla nodes")

if __name__ == "__main__":
    run_detailed_analysis()