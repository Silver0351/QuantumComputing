"""
Run DR9 Fractal Integration Validation

This script executes the DR9 fractal integration validation framework and
generates visual reports of the results.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import time
import json
from dr9_fractal_validation import (
    DR9Mathematics, 
    SpatialDR9Simulator,
    TemporalDR9Simulator,
    LogicalDR9Simulator,
    FractalDR9Compression,
    FractalDR9IntegrationValidator
)

def save_figure(fig, filename):
    """Save matplotlib figure to file"""
    fig.savefig(f"validation_results/{filename}", dpi=300, bbox_inches="tight")
    plt.close(fig)

def run_mathematics_validation():
    """Run validation of core DR9 mathematics"""
    print("Running DR9 Mathematics Validation...")
    
    dr_calculator = DR9Mathematics()
    
    # Test digital root properties
    prop_results = dr_calculator.validate_digital_root_properties(sample_size=200)
    
    # Calculate success rates
    mult_success = sum(1 for r in prop_results["multiplication_property"] if r["Equal"]) / len(prop_results["multiplication_property"]) * 100
    add_success = sum(1 for r in prop_results["addition_property"] if r["Equal"]) / len(prop_results["addition_property"]) * 100
    tesla_success = sum(1 for r in prop_results["tesla_patterns"] if r["Is DR9"]) / len(prop_results["tesla_patterns"]) * 100
    
    print(f"Multiplication Property Success: {mult_success:.2f}%")
    print(f"Addition Property Success: {add_success:.2f}%")
    print(f"Tesla Pattern Success: {tesla_success:.2f}%")
    
    # Generate and visualize digital root table
    dr_table = dr_calculator.generate_digital_root_table()
    
    fig, ax = plt.subplots(figsize=(10, 8))
    im = ax.imshow(dr_table, cmap='viridis')
    
    # Set ticks and labels
    ax.set_xticks(np.arange(9))
    ax.set_yticks(np.arange(9))
    ax.set_xticklabels(np.arange(1, 10))
    ax.set_yticklabels(np.arange(1, 10))
    
    # Add colorbar
    cbar = ax.figure.colorbar(im, ax=ax)
    cbar.ax.set_ylabel("Digital Root", rotation=-90, va="bottom")
    
    # Annotate cells with digital root values
    for i in range(9):
        for j in range(9):
            text = ax.text(j, i, dr_table[i, j],
                          ha="center", va="center", color="w")
    
    ax.set_title("Digital Root Multiplication Table")
    ax.set_xlabel("Multiplier")
    ax.set_ylabel("Multiplicand")
    
    plt.tight_layout()
    save_figure(fig, "dr_multiplication_table.png")
    
    # Test scale invariance
    scale_results = dr_calculator.calculate_scale_invariance(levels=10)
    
    # Convert to DataFrame for display
    scale_df = pd.DataFrame(scale_results)
    print("\nScale Invariance of Powers of 9:")
    print(scale_df)
    
    # Visualize scale invariance
    fig, ax = plt.subplots(figsize=(10, 6))
    
    powers = [r["Power"] for r in scale_results]
    drs = [r["Digital Root"] for r in scale_results]
    
    ax.bar(powers, drs, color='blue', alpha=0.7)
    ax.axhline(y=9, color='red', linestyle='--', label='DR9')
    
    ax.set_title("Digital Roots of Powers of 9")
    ax.set_xlabel("Power")
    ax.set_ylabel("Digital Root")
    ax.set_xticks(powers)
    ax.set_yticks(range(1, 10))
    ax.legend()
    
    plt.tight_layout()
    save_figure(fig, "scale_invariance.png")
    
    return {
        "multiplication_success": mult_success,
        "addition_success": add_success,
        "tesla_success": tesla_success,
        "dr_table": dr_table.tolist(),
        "scale_invariance": scale_results
    }

def run_spatial_validation():
    """Run validation of spatial domain with DR9 alignment"""
    print("Running Spatial Domain Validation...")
    
    # Create spatial simulator
    spatial_sim = SpatialDR9Simulator(dimensions=3, base=9)
    
    # Analyze Tesla pathways
    analysis = spatial_sim.analyze_tesla_pathways()
    
    print(f"Total Nodes: {analysis['total_nodes']}")
    print(f"Tesla Nodes: {analysis['tesla_nodes']} ({analysis['tesla_percentage']:.2f}%)")
    print(f"DR3 Nodes: {analysis['dr3_count']}")
    print(f"DR6 Nodes: {analysis['dr6_count']}")
    print(f"DR9 Nodes: {analysis['dr9_count']}")
    
    # Visualize 3D structure
    fig = spatial_sim.visualize_3d_structure(highlight_tesla=True)
    save_figure(fig, "spatial_structure.png")
    
    return analysis

def run_temporal_validation():
    """Run validation of temporal domain with DR9 alignment"""
    print("Running Temporal Domain Validation...")
    
    # Create temporal simulator with 240Hz base frequency and 72Hz chunking
    temporal_sim = TemporalDR9Simulator(base_frequency=240, chunk_frequency=72, duration=0.5)
    
    # Generate time series with digital root pattern
    temporal_sim.generate_time_series(pattern_type="digital_root")
    
    # Analyze temporal coherence
    analysis = temporal_sim.analyze_temporal_coherence()
    
    print(f"Tesla DR Percentage: {analysis['tesla_percentage']:.2f}%")
    print(f"Boundary Tesla Percentage: {analysis['boundary_tesla_percentage']:.2f}%")
    print(f"Average DR9 Interval: {analysis['avg_dr9_interval']:.2f} samples")
    
    # Visualize temporal patterns
    fig = temporal_sim.visualize_temporal_patterns()
    save_figure(fig, "temporal_patterns.png")
    
    return analysis

def run_logical_validation():
    """Run validation of logical operations with DR9 alignment"""
    print("Running Logical Operations Validation...")
    
    # Create logical simulator
    logical_sim = LogicalDR9Simulator()
    
    # Batch test operations
    results, analysis = logical_sim.batch_test_operations(num_tests=100)
    
    # Print results
    for operation, op_analysis in analysis.items():
        print(f"{operation} Operation:")
        print(f"  Average Resistance Reduction: {op_analysis['avg_reduction']:.2f}%")
        print(f"  Maximum Reduction: {op_analysis['max_reduction']:.2f}%")
        print(f"  Minimum Reduction: {op_analysis['min_reduction']:.2f}%")
    
    # Visualize resistance reduction by operation
    fig, ax = plt.subplots(figsize=(12, 6))
    
    operations = list(analysis.keys())
    avg_reductions = [analysis[op]['avg_reduction'] for op in operations]
    max_reductions = [analysis[op]['max_reduction'] for op in operations]
    min_reductions = [analysis[op]['min_reduction'] for op in operations]
    
    x = np.arange(len(operations))
    width = 0.25
    
    ax.bar(x - width, avg_reductions, width, label='Average Reduction', color='blue', alpha=0.7)
    ax.bar(x, max_reductions, width, label='Maximum Reduction', color='green', alpha=0.7)
    ax.bar(x + width, min_reductions, width, label='Minimum Reduction', color='orange', alpha=0.7)
    
    ax.set_title("Resistance Reduction by Operation Type")
    ax.set_xlabel("Operation")
    ax.set_ylabel("Resistance Reduction (%)")
    ax.set_xticks(x)
    ax.set_xticklabels(operations)
    ax.legend()
    
    plt.tight_layout()
    save_figure(fig, "logical_resistance_reduction.png")
    
    return analysis

def run_compression_validation():
    """Run validation of compression with DR9 alignment"""
    print("Running Compression Validation...")
    
    # Create compression simulator
    compression_sim = FractalDR9Compression()
    
    # Test different data sizes
    data_sizes = [100, 200, 500, 1000]
    dr9_ratios = []
    std_ratios = []
    dr9_errors = []
    std_errors = []
    
    for size in data_sizes:
        result = compression_sim.test_dr9_vs_standard(data_length=size)
        dr9_ratios.append(result["dr9_compression_ratio"])
        std_ratios.append(result["standard_compression_ratio"])
        dr9_errors.append(result["dr9_rmse"])
        std_errors.append(result["standard_rmse"])
        
        print(f"Data Size {size}:")
        print(f"  DR9 Compression Ratio: {result['dr9_compression_ratio']:.2f}")
        print(f"  Standard Compression Ratio: {result['standard_compression_ratio']:.2f}")
        print(f"  DR9 RMSE: {result['dr9_rmse']:.4f}")
        print(f"  Standard RMSE: {result['standard_rmse']:.4f}")
    
    # Visualize compression ratio comparison
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Compression ratio plot
    ax1.plot(data_sizes, dr9_ratios, 'o-', label='DR9 Aligned', color='blue')
    ax1.plot(data_sizes, std_ratios, 's-', label='Standard', color='orange')
    ax1.set_title("Compression Ratio by Data Size")
    ax1.set_xlabel("Data Size")
    ax1.set_ylabel("Compression Ratio")
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Error plot
    ax2.plot(data_sizes, dr9_errors, 'o-', label='DR9 Aligned', color='blue')
    ax2.plot(data_sizes, std_errors, 's-', label='Standard', color='orange')
    ax2.set_title("Reconstruction Error by Data Size")
    ax2.set_xlabel("Data Size")
    ax2.set_ylabel("RMSE")
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    save_figure(fig, "compression_comparison.png")
    
    return {
        "data_sizes": data_sizes,
        "dr9_ratios": dr9_ratios,
        "std_ratios": std_ratios,
        "dr9_errors": dr9_errors,
        "std_errors": std_errors
    }

def run_comprehensive_validation():
    """Run comprehensive validation of the entire DR9 fractal integration"""
    print("Running Comprehensive Validation...")
    
    # Create validator
    validator = FractalDR9IntegrationValidator()
    
    # Run comprehensive validation
    start_time = time.time()
    results = validator.run_comprehensive_validation()
    end_time = time.time()
    
    # Print summary
    print(f"Validation completed in {end_time - start_time:.2f} seconds")
    print(f"Overall Validation Score: {results['overall_validation_score']:.2f}%")
    print(f"Digital Root Persistence: {results['digital_root_persistence']['overall_success']:.2f}%")
    print(f"Temporal-Spatial Mapping Coherence: {results['temporal_spatial_mapping']['mapping_coherence']:.2f}%")
    print(f"Fractal Self-Similarity (DR9 Density): {results['fractal_self_similarity']['dr9_density']:.2f}%")
    print(f"System-Wide Coherence: {results['system_wide_coherence']['system_coherence']:.2f}%")
    
    # Save results to JSON file
    with open("validation_results/comprehensive_results.json", "w") as f:
        # Convert numpy values to Python native types for JSON serialization
        def convert_numpy(obj):
            if isinstance(obj, np.integer):
                return int(obj)
            elif isinstance(obj, np.floating):
                return float(obj)
            elif isinstance(obj, np.ndarray):
                return obj.tolist()
            return obj
        
        # Create a copy of results with numpy values converted
        serializable_results = {}
        for key, value in results.items():
            if isinstance(value, dict):
                serializable_results[key] = {k: convert_numpy(v) for k, v in value.items()}
            else:
                serializable_results[key] = convert_numpy(value)
        
        json.dump(serializable_results, f, indent=2)
    
    # Create visualization of overall results
    fig, ax = plt.subplots(figsize=(10, 8))
    
    categories = [
        "Digital Root\nPersistence",
        "Tesla Pathway\nEfficiency",
        "Temporal-Spatial\nMapping",
        "Fractal\nSelf-Similarity",
        "Compression\nEfficiency",
        "System-Wide\nCoherence"
    ]
    
    # Extract scores
    scores = [
        results["digital_root_persistence"]["overall_success"],
        # For Tesla Pathway, use logical coherence from system-wide test
        results["system_wide_coherence"]["logical_coherence"],  
        results["temporal_spatial_mapping"]["mapping_coherence"],
        results["fractal_self_similarity"]["dr9_density"],
        # For compression, use advantage ratio normalized to 100
        min(100, (results["compression_efficiency"]["avg_dr9_compression_ratio"] / 
                 results["compression_efficiency"]["avg_standard_compression_ratio"]) * 50),
        results["system_wide_coherence"]["system_coherence"]
    ]
    
    # Create bars
    bars = ax.bar(categories, scores, color='blue', alpha=0.7)
    
    # Add a horizontal line at 70% as a threshold for validation
    ax.axhline(y=70, color='red', linestyle='--', label='Validation Threshold (70%)')
    
    # Add overall score
    ax.text(len(categories)/2, 105, f"Overall Score: {results['overall_validation_score']:.1f}%", 
            ha='center', va='center', fontsize=14, fontweight='bold')
    
    ax.set_title("DR9 Fractal Integration Validation Results")
    ax.set_ylabel("Score (%)")
    ax.set_ylim(0, 110)
    ax.grid(axis='y', alpha=0.3)
    ax.legend()
    
    # Add value labels on top of bars
    for bar, score in zip(bars, scores):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 2,
                f"{score:.1f}%", ha='center', va='bottom')
    
    plt.tight_layout()
    save_figure(fig, "validation_summary.png")
    
    return results

def main():
    """Main function to run all validations"""
    import os
    
    # Create results directory if it doesn't exist
    os.makedirs("validation_results", exist_ok=True)
    
    print("Starting DR9 Fractal Integration Validation Framework")
    print("-" * 50)
    
    # Run individual validations
    math_results = run_mathematics_validation()
    spatial_results = run_spatial_validation()
    temporal_results = run_temporal_validation()
    logical_results = run_logical_validation()
    compression_results = run_compression_validation()
    
    print("\n" + "-" * 50)
    print("Running Comprehensive Validation")
    comprehensive_results = run_comprehensive_validation()
    
    print("\n" + "-" * 50)
    print("Validation Complete!")
    print("Results saved in validation_results/ directory")
    print(f"Overall Validation Score: {comprehensive_results['overall_validation_score']:.2f}%")
    
    if comprehensive_results['overall_validation_score'] >= 70:
        print("Validation PASSED! ✓")
        print("The mathematical foundation is solid. Proceed with implementation.")
    else:
        print("Validation WARNING! ⚠")
        print("Some aspects of the mathematical foundation may need refinement.")
        print("Review the detailed results before proceeding with implementation.")

if __name__ == "__main__":
    main()