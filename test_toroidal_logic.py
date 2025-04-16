"""
Test script for the Toroidal Logic Framework

This script demonstrates the application of logic functions through toroidal mapping
with Digital Root 9 (DR9) alignment, based on the theory that logical operations
can follow paths of least resistance in a toroidal environment.

The test creates visualizations and metrics to validate whether our theory of
logic routing through energy coefficients is mathematically sound.
"""

import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import math

# Import our toroidal logic framework
from toroidal_logic_framework import ToroidalLogicSystem, run_toroidal_logic_test

# Set up output directory for visualization
output_dir = "logic_test_results"
os.makedirs(output_dir, exist_ok=True)

def compare_dr9_vs_standard_logic():
    """
    Compare the performance of DR9-aligned logic routing versus standard logic routing.
    
    Returns:
        Dictionary of comparison metrics
    """
    print("Running DR9-aligned logic test...")
    dr9_system = ToroidalLogicSystem(num_tiers=3, tier_resolution=9, use_dr9_alignment=True)
    
    print("Running standard logic test (without DR9 alignment)...")
    std_system = ToroidalLogicSystem(num_tiers=3, tier_resolution=9, use_dr9_alignment=False)
    
    # Add identical logical operations to both systems
    operations = [
        ("AND", [(0, 0), (0, 3)], [(1, 0)]),
        ("OR", [(0, 1), (0, 4)], [(1, 1)]),
        ("XOR", [(0, 2), (0, 5)], [(1, 2)]),
        ("NAND", [(0, 6), (0, 7)], [(1, 6)]),
        ("NOR", [(1, 3), (1, 4)], [(2, 0)]),
        ("XNOR", [(1, 5), (1, 7)], [(2, 1)])
    ]
    
    for op_type, inputs, outputs in operations:
        dr9_system.add_logical_operation(op_type, inputs, outputs)
        std_system.add_logical_operation(op_type, inputs, outputs)
    
    # Initialize node values - use the same pattern for both systems
    # but only the DR9 system will optimize pathways based on digital roots
    for tier in range(dr9_system.num_tiers):
        for angle_idx in range(dr9_system.tier_resolution):
            # Create a value that gives interesting digital root patterns
            value = (tier + 1) * 10 + angle_idx
            
            # Update in both systems
            dr9_system.nodes[tier][angle_idx].update_value(value)
            std_system.nodes[tier][angle_idx].update_value(value)
    
    # Generate test patterns - cover all possible 3-bit input combinations
    input_patterns = []
    for i in range(8):
        pattern = {}
        binary = bin(i)[2:].zfill(3)
        
        # Map binary digits to input nodes
        pattern[(0, 0)] = binary[0] == '1'  # First bit to first inputs
        pattern[(0, 3)] = binary[1] == '1'
        
        pattern[(0, 1)] = binary[1] == '1'  # Second bit to second inputs
        pattern[(0, 4)] = binary[2] == '1'
        
        pattern[(0, 2)] = binary[0] == '1'  # Mix of bits to remaining inputs
        pattern[(0, 5)] = binary[2] == '1'
        
        pattern[(0, 6)] = binary[0] == '1'
        pattern[(0, 7)] = binary[1] == '1'
        
        # Add the pattern
        input_patterns.append(pattern)
    
    # Run simulations
    print("Simulating DR9-aligned logic flow...")
    dr9_results = dr9_system.simulate_logic_flow(steps=8, input_patterns=input_patterns)
    dr9_system.simulation_results = dr9_results
    
    print("Simulating standard logic flow...")
    std_results = std_system.simulate_logic_flow(steps=8, input_patterns=input_patterns)
    std_system.simulation_results = std_results
    
    # Calculate comparative metrics
    comparison = analyze_comparison(dr9_system, std_system, dr9_results, std_results)
    
    # Generate visualizations
    print("Generating comparison visualizations...")
    visualize_comparison(dr9_system, std_system, comparison, output_dir)
    
    return {
        'dr9_system': dr9_system,
        'std_system': std_system,
        'dr9_results': dr9_results,
        'std_results': std_results,
        'comparison': comparison
    }

def analyze_comparison(dr9_system, std_system, dr9_results, std_results):
    """Analyze the comparison between DR9-aligned and standard logic"""
    comparison = {
        'resistance_reduction': [],
        'operation_reordering': [],
        'pattern_metrics': {}
    }
    
    # Compare resistance values across steps
    for step in range(len(dr9_results['resistance_evolution'])):
        dr9_resistances = dr9_results['resistance_evolution'][step]
        std_resistances = std_results['resistance_evolution'][step]
        
        # For each operation, calculate the resistance reduction
        step_reductions = {}
        for op_idx in dr9_resistances:
            if op_idx in std_resistances:
                dr9_value = dr9_resistances[op_idx]
                std_value = std_resistances[op_idx]
                reduction = (std_value - dr9_value) / std_value * 100 if std_value > 0 else 0
                step_reductions[op_idx] = reduction
        
        # Add to comparison
        comparison['resistance_reduction'].append(step_reductions)
        
        # Compare operation ordering
        dr9_order = dr9_results['operation_sequence'][step]
        std_order = std_results['operation_sequence'][step]
        
        # Calculate the difference in operation ordering
        reorder_metric = 0
        for i, op_idx in enumerate(dr9_order):
            if op_idx in std_order:
                std_pos = std_order.index(op_idx)
                reorder_metric += abs(i - std_pos)
        
        comparison['operation_reordering'].append(reorder_metric)
    
    # Calculate pattern metrics
    # This includes analyzing the DR9 distribution and its effect on logic flow
    
    # Count Tesla numbers (3, 6, 9) and DR9 values in final states
    dr9_tesla_count = 0
    dr9_dr9_count = 0
    std_tesla_count = 0
    std_dr9_count = 0
    
    dr9_final_state = dr9_results['state_evolution'][-1]
    std_final_state = std_results['state_evolution'][-1]
    
    for tier in range(dr9_system.num_tiers):
        for angle_idx in range(dr9_system.tier_resolution):
            position = (tier, angle_idx)
            
            # Check DR9 system
            dr = dr9_final_state['digital_roots'][position]
            if dr in [3, 6, 9]:
                dr9_tesla_count += 1
            if dr == 9:
                dr9_dr9_count += 1
            
            # Check standard system
            dr = std_final_state['digital_roots'][position]
            if dr in [3, 6, 9]:
                std_tesla_count += 1
            if dr == 9:
                std_dr9_count += 1
    
    total_nodes = dr9_system.num_tiers * dr9_system.tier_resolution
    
    comparison['pattern_metrics'] = {
        'tesla_ratio_dr9': dr9_tesla_count / total_nodes,
        'tesla_ratio_std': std_tesla_count / total_nodes,
        'dr9_ratio_dr9': dr9_dr9_count / total_nodes,
        'dr9_ratio_std': std_dr9_count / total_nodes,
        'tesla_improvement': (dr9_tesla_count - std_tesla_count) / total_nodes * 100,
        'dr9_improvement': (dr9_dr9_count - std_dr9_count) / total_nodes * 100
    }
    
    # Calculate average resistance reduction across all steps
    all_reductions = []
    for step_reductions in comparison['resistance_reduction']:
        all_reductions.extend(step_reductions.values())
    
    comparison['avg_resistance_reduction'] = np.mean(all_reductions) if all_reductions else 0
    comparison['avg_operation_reordering'] = np.mean(comparison['operation_reordering'])
    
    return comparison

def visualize_comparison(dr9_system, std_system, comparison, output_dir):
    """Create visualizations comparing the two systems"""
    # Create figure for resistance comparison
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Extract operation types
    op_types = [op.operation_type for op in dr9_system.logical_operations]
    
    # Average resistance reduction by operation type
    op_reductions = {}
    for op_idx, op_type in enumerate(op_types):
        reductions = []
        for step_reductions in comparison['resistance_reduction']:
            if op_idx in step_reductions:
                reductions.append(step_reductions[op_idx])
        
        if reductions:
            op_reductions[op_type] = np.mean(reductions)
    
    # Create bar chart
    operations = list(op_reductions.keys())
    reductions = [op_reductions[op] for op in operations]
    
    bars = ax.bar(operations, reductions, color='blue', alpha=0.7)
    
    # Add labels and title
    ax.set_xlabel('Logic Operation Type')
    ax.set_ylabel('Average Resistance Reduction (%)')
    ax.set_title('DR9 Alignment Effect on Logic Operation Resistance')
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom')
    
    # Save
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'resistance_reduction.png'))
    plt.close()
    
    # Create figure for operation reordering
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plot reordering metric for each step
    steps = list(range(len(comparison['operation_reordering'])))
    ax.plot(steps, comparison['operation_reordering'], 'o-', color='green', linewidth=2)
    
    # Add labels and title
    ax.set_xlabel('Simulation Step')
    ax.set_ylabel('Operation Reordering Metric')
    ax.set_title('Effect of DR9 Alignment on Operation Execution Order')
    ax.grid(True, alpha=0.3)
    
    # Save
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'operation_reordering.png'))
    plt.close()
    
    # Create figure for tesla number and DR9 distribution
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Create bar chart for pattern metrics
    metrics = [
        ('Tesla Number Ratio', comparison['pattern_metrics']['tesla_ratio_dr9'], 
                              comparison['pattern_metrics']['tesla_ratio_std']),
        ('DR9 Value Ratio', comparison['pattern_metrics']['dr9_ratio_dr9'], 
                           comparison['pattern_metrics']['dr9_ratio_std'])
    ]
    
    x = np.arange(len(metrics))
    width = 0.35
    
    rects1 = ax.bar(x - width/2, [m[1] for m in metrics], width, label='DR9 Aligned')
    rects2 = ax.bar(x + width/2, [m[2] for m in metrics], width, label='Standard')
    
    # Add labels and title
    ax.set_xlabel('Metric')
    ax.set_ylabel('Ratio')
    ax.set_title('Pattern Distribution Comparison')
    ax.set_xticks(x)
    ax.set_xticklabels([m[0] for m in metrics])
    ax.legend()
    
    # Add value labels
    def autolabel(rects):
        for rect in rects:
            height = rect.get_height()
            ax.annotate(f'{height:.2f}',
                        xy=(rect.get_x() + rect.get_width() / 2, height),
                        xytext=(0, 3),  # 3 points vertical offset
                        textcoords="offset points",
                        ha='center', va='bottom')
    
    autolabel(rects1)
    autolabel(rects2)
    
    # Save
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'pattern_distribution.png'))
    plt.close()
    
    # Create summary figure
    fig, ax = plt.subplots(figsize=(10, 6))
    
    summary_metrics = [
        ('Avg. Resistance Reduction', comparison['avg_resistance_reduction']),
        ('Tesla Number Improvement', comparison['pattern_metrics']['tesla_improvement']),
        ('DR9 Value Improvement', comparison['pattern_metrics']['dr9_improvement'])
    ]
    
    x = np.arange(len(summary_metrics))
    
    bars = ax.bar(x, [m[1] for m in summary_metrics], color=['blue', 'green', 'purple'])
    
    # Add labels and title
    ax.set_xlabel('Improvement Metric')
    ax.set_ylabel('Percentage (%)')
    ax.set_title('DR9 Alignment Improvement Summary')
    ax.set_xticks(x)
    ax.set_xticklabels([m[0] for m in summary_metrics])
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom')
    
    # Save
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'improvement_summary.png'))
    plt.close()
    
    # Create cross-section visualizations for both systems
    dr9_cross = dr9_system.create_cross_section_pattern(dr9_system.simulation_results)
    dr9_cross.suptitle("DR9-Aligned Logic System: Temporal Cross-Section", fontsize=16, y=1.02)
    plt.savefig(os.path.join(output_dir, 'dr9_cross_section.png'))
    plt.close()
    
    std_cross = std_system.create_cross_section_pattern(std_system.simulation_results)
    std_cross.suptitle("Standard Logic System: Temporal Cross-Section", fontsize=16, y=1.02)
    plt.savefig(os.path.join(output_dir, 'std_cross_section.png'))
    plt.close()

def analyze_logical_operations_in_dr9_space():
    """
    Analyze how logical operations map to Digital Root 9 space.
    This validates the theory that logical operations have natural
    patterns in DR9 space that can be exploited for routing.
    """
    # Define the operations to analyze
    operations = ["AND", "OR", "XOR", "NAND", "NOR", "XNOR"]
    
    # Create a system for analysis
    system = ToroidalLogicSystem(num_tiers=3, tier_resolution=9, use_dr9_alignment=True)
    
    # Create a figure for the operation alignments
    fig, axes = plt.subplots(2, 3, figsize=(15, 10), subplot_kw={'projection': 'polar'})
    axes = axes.flatten()
    
    # For each operation, visualize its mapping to the toroidal space
    for i, op_type in enumerate(operations):
        # Simulate Karnaugh map alignment for this operation
        k_map = system._create_karnaugh_map(op_type)
        alignment = system._map_kmap_to_toroid(k_map, op_type)
        
        # Plot in this axis
        ax = axes[i]
        
        # Plot each tier as a circle
        for tier in range(system.num_tiers):
            # Calculate radius for this tier
            radius = 1.0 + tier * 0.5
            
            # Plot nodes around the circle
            for angle_idx in range(system.tier_resolution):
                # Calculate angle in radians
                angle = (2 * np.pi * angle_idx) / system.tier_resolution
                
                # Get node
                node = system.nodes[tier][angle_idx]
                position = (tier, angle_idx)
                
                # Determine if this position is part of the K-map alignment
                is_kmap_cell = False
                kmap_pos = None
                
                for kpos, pos in alignment.items():
                    if pos == position:
                        is_kmap_cell = True
                        kmap_pos = kpos
                        break
                
                # Choose color based on whether this is a K-map cell
                if is_kmap_cell:
                    # Color based on K-map value (true or false output)
                    color = 'blue' if k_map[kmap_pos] else 'red'
                    markersize = 15
                    marker = 's'  # Square for K-map cells
                else:
                    # Normal node, color based on digital root
                    if node.digital_root == 9:
                        color = 'green'
                    elif node.digital_root in [3, 6]:
                        color = 'orange'
                    else:
                        color = 'gray'
                    markersize = 8
                    marker = 'o'
                
                # Plot node
                ax.plot(angle, radius, marker=marker, markersize=markersize, color=color)
                
                # Add label for K-map cells
                if is_kmap_cell:
                    # Show K-map coordinates and value
                    text = f"({kmap_pos[0]},{kmap_pos[1]}): {1 if k_map[kmap_pos] else 0}"
                    ax.text(angle, radius, text, 
                            ha='center', va='center', fontsize=8, color='white')
        
        ax.set_title(f'{op_type} Operation')
        ax.grid(True, alpha=0.3)
        ax.set_rticks([])  # Remove radial ticks
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'logical_operations_dr9_mapping.png'))
    plt.close()
    
    # Create a table of the digital root patterns for each logical operation
    # This analyzes whether logical operations have consistent DR patterns
    
    # Create a new figure for the table visualization
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.axis('off')
    
    # Define input combinations (2 inputs)
    input_combinations = [(0,0), (0,1), (1,0), (1,1)]
    
    # Create table data
    data = []
    
    # Header row
    header = ["Operation", "Input A", "Input B", "Output", "Digital Root Pattern"]
    data.append(header)
    
    # For each operation and input combination
    for op_type in operations:
        # Create Karnaugh map for the operation
        k_map = system._create_karnaugh_map(op_type)
        
        for in_a, in_b in input_combinations:
            # Calculate output
            output = k_map[in_a, in_b]
            
            # Calculate digital roots
            dr_a = system._calculate_digital_root(in_a * 10)  # Scale for clearer patterns
            dr_b = system._calculate_digital_root(in_b * 10)
            dr_out = system._calculate_digital_root(int(output) * 10)
            
            # Create pattern string
            pattern = f"{dr_a}-{dr_b} → {dr_out}"
            
            # Add to data
            data.append([op_type, in_a, in_b, int(output), pattern])
    
    # Create table
    ax.table(cellText=data[1:], colLabels=data[0], loc='center', cellLoc='center')
    
    plt.title("Digital Root Patterns in Logical Operations")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'dr9_logic_patterns.png'))
    plt.close()

def main():
    """Run the test program"""
    print("\n============= Toroidal Logic Framework Test =============")
    print("This test validates the theory of using DR9 alignment for logical operations")
    print("in a toroidal environment where logic follows pathways of least resistance.")
    print("===========================================================\n")
    
    # First, run the basic toroidal logic test
    print("Running basic toroidal logic test...")
    test_results = run_toroidal_logic_test()
    
    # Save the visualizations
    for name, fig in test_results['visualizations'].items():
        plt.figure(fig.number)
        plt.savefig(os.path.join(output_dir, f"basic_test_{name}.png"))
        plt.close(fig)
    
    # Run comparison test
    print("\nRunning comparison between DR9-aligned and standard logic...")
    comparison_results = compare_dr9_vs_standard_logic()
    
    # Analyze logical operations in DR9 space
    print("\nAnalyzing logical operations in DR9 space...")
    analyze_logical_operations_in_dr9_space()
    
    # Print summary of findings
    print("\n============= Test Results Summary =============")
    
    comparison = comparison_results['comparison']
    print(f"Average resistance reduction: {comparison['avg_resistance_reduction']:.2f}%")
    print(f"Tesla number ratio improvement: {comparison['pattern_metrics']['tesla_improvement']:.2f}%")
    print(f"DR9 value ratio improvement: {comparison['pattern_metrics']['dr9_improvement']:.2f}%")
    
    print("\nThe test results suggest that:")
    if comparison['avg_resistance_reduction'] > 10:
        print("✓ DR9 alignment significantly reduces the resistance of logical pathways")
    else:
        print("✗ DR9 alignment has minimal effect on logical pathway resistance")
    
    if comparison['avg_operation_reordering'] > 1:
        print("✓ DR9 alignment changes the execution order of logical operations")
    else:
        print("✗ DR9 alignment has minimal effect on logical operation ordering")
    
    if comparison['pattern_metrics']['tesla_improvement'] > 5:
        print("✓ DR9 alignment increases the prevalence of Tesla numbers (3,6,9) in the system")
    else:
        print("✗ DR9 alignment has minimal effect on Tesla number prevalence")
    
    print("\nResults saved to directory:", output_dir)
    print("==================================================")


if __name__ == "__main__":
    main()