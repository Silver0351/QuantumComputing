"""
Logarithmic Tracking Validation Test

This script runs a comprehensive validation of the logarithmic trajectory and
velocity tracking system, measuring improvements in accuracy, convergence speed,
and anomaly detection capabilities.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import time
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import required modules
from adaptive_temporal_resolution_test import AdaptiveTemporalSimulator, HarmonicGradientSimulator, run_comparative_analysis

def run_validation_test(dimensions_list=[9, 15, 21], iterations_list=[30, 50, 100], 
                       learning_rates=[0.01, 0.02, 0.05], time_step_densities=[0.75, 1.0, 1.5],
                       fractal_depths=[2, 3, 4], enable_musical_mapping=True):
    """
    Run a comprehensive validation test across multiple parameter combinations
    to verify the robustness of the logarithmic tracking system.
    
    Returns:
        results_df: DataFrame with validation results
        summary: Dictionary with summary statistics
    """
    # Initialize results storage
    results = []
    
    # Track total combinations and progress
    total_combinations = len(dimensions_list) * len(iterations_list) * len(learning_rates) * len(time_step_densities) * len(fractal_depths)
    completed = 0
    
    print(f"Starting validation with {total_combinations} parameter combinations...")
    
    # Loop through parameter combinations
    for dimensions in dimensions_list:
        for iterations in iterations_list:
            for learning_rate in learning_rates:
                for time_step_density in time_step_densities:
                    for fractal_depth in fractal_depths:
                        # Create parameter set
                        params = {
                            "dimensions": dimensions,
                            "iterations": iterations,
                            "learning_rate": learning_rate,
                            "enable_musical_mapping": enable_musical_mapping,
                            "time_step_density": time_step_density,
                            "fractal_depth": fractal_depth
                        }
                        
                        # Run comparison with these parameters
                        try:
                            start_time = time.time()
                            comparison_results = run_comparative_analysis(**params)
                            duration = time.time() - start_time
                            
                            # Extract key metrics
                            validation_result = {
                                **params,
                                "accuracy_improvement": comparison_results["improvement"]["final_distance"],
                                "convergence_speed_improvement": comparison_results["improvement"]["convergence_speed"],
                                "computational_efficiency": comparison_results["improvement"]["computation_efficiency"],
                                "anomalies_detected": comparison_results["improvement"]["anomalies_detected"],
                                "boundary_crossings": sum(comparison_results["adaptive"]["boundary_crossing_counts"]) if "boundary_crossing_counts" in comparison_results["adaptive"] else 0,
                                "tesla_node_interactions": len([i for i, strength in enumerate(comparison_results["adaptive"]["tesla_interaction_strengths"]) if strength > 0.5]) if "tesla_interaction_strengths" in comparison_results["adaptive"] else 0,
                                "duration": duration
                            }
                            
                            # Check if harmonic-gravitational ratios exist
                            if "harmonic_gravitational_ratios" in comparison_results["adaptive"]:
                                validation_result["avg_harmonic_gravitational_ratio"] = np.mean(comparison_results["adaptive"]["harmonic_gravitational_ratios"])
                            else:
                                validation_result["avg_harmonic_gravitational_ratio"] = None
                                
                            results.append(validation_result)
                            
                            # Update progress
                            completed += 1
                            progress = (completed / total_combinations) * 100
                            print(f"Progress: {progress:.1f}% - Completed {completed}/{total_combinations} combinations")
                            
                        except Exception as e:
                            print(f"Error running parameters {params}: {str(e)}")
    
    # Convert to DataFrame
    results_df = pd.DataFrame(results)
    
    # Generate summary statistics
    summary = {
        "average_accuracy_improvement": results_df["accuracy_improvement"].mean(),
        "average_convergence_speed_improvement": results_df["convergence_speed_improvement"].mean(),
        "average_computational_efficiency": results_df["computational_efficiency"].mean(),
        "total_anomalies_detected": results_df["anomalies_detected"].sum(),
        "total_boundary_crossings": results_df["boundary_crossings"].sum(),
        "total_tesla_node_interactions": results_df["tesla_node_interactions"].sum(),
        "optimal_parameters": find_optimal_parameters(results_df)
    }
    
    # Save results to CSV
    results_df.to_csv("logarithmic_tracking_validation_results.csv", index=False)
    
    return results_df, summary

def find_optimal_parameters(results_df):
    """
    Analyze results to find optimal parameter combinations.
    
    Args:
        results_df: DataFrame with validation results
        
    Returns:
        optimal_parameters: Dictionary with optimal parameter combinations
    """
    # Define criteria for different optimization goals
    optimal_parameters = {}
    
    # For maximum accuracy improvement
    max_accuracy_idx = results_df["accuracy_improvement"].idxmax()
    optimal_parameters["max_accuracy"] = results_df.iloc[max_accuracy_idx].to_dict()
    
    # For maximum convergence speed improvement
    max_convergence_idx = results_df["convergence_speed_improvement"].idxmax()
    optimal_parameters["max_convergence"] = results_df.iloc[max_convergence_idx].to_dict()
    
    # For maximum computational efficiency
    max_efficiency_idx = results_df["computational_efficiency"].idxmax()
    optimal_parameters["max_efficiency"] = results_df.iloc[max_efficiency_idx].to_dict()
    
    # For balanced optimization (weighted combination of metrics)
    results_df["balanced_score"] = (
        results_df["accuracy_improvement"] * 0.4 + 
        results_df["convergence_speed_improvement"] * 0.3 + 
        results_df["computational_efficiency"] * 0.3
    )
    max_balanced_idx = results_df["balanced_score"].idxmax()
    optimal_parameters["balanced"] = results_df.iloc[max_balanced_idx].to_dict()
    
    return optimal_parameters

def visualize_validation_results(results_df):
    """
    Create visualizations of validation results.
    
    Args:
        results_df: DataFrame with validation results
        
    Returns:
        fig: Figure with visualizations
    """
    # Create figure with subplots
    fig, axs = plt.subplots(2, 2, figsize=(18, 12))
    
    # 1. Parameter Impact on Accuracy Improvement
    axs[0, 0].scatter(results_df["dimensions"], results_df["accuracy_improvement"], alpha=0.7)
    axs[0, 0].set_xlabel("Dimensions")
    axs[0, 0].set_ylabel("Accuracy Improvement (%)")
    axs[0, 0].set_title("Impact of Dimensions on Accuracy Improvement")
    axs[0, 0].grid(True, alpha=0.3)
    
    # 2. Parameter Impact on Convergence Speed
    axs[0, 1].scatter(results_df["time_step_density"], results_df["convergence_speed_improvement"], alpha=0.7)
    axs[0, 1].set_xlabel("Time Step Density")
    axs[0, 1].set_ylabel("Convergence Speed Improvement (%)")
    axs[0, 1].set_title("Impact of Time Step Density on Convergence Speed")
    axs[0, 1].grid(True, alpha=0.3)
    
    # 3. Histogram of Improvements
    axs[1, 0].hist(results_df["accuracy_improvement"], bins=15, alpha=0.7, label="Accuracy")
    axs[1, 0].hist(results_df["convergence_speed_improvement"], bins=15, alpha=0.5, label="Convergence")
    axs[1, 0].set_xlabel("Improvement (%)")
    axs[1, 0].set_ylabel("Frequency")
    axs[1, 0].set_title("Distribution of Improvements")
    axs[1, 0].legend()
    axs[1, 0].grid(True, alpha=0.3)
    
    # 4. Correlation Between Metrics
    axs[1, 1].scatter(results_df["accuracy_improvement"], results_df["computational_efficiency"], alpha=0.7)
    axs[1, 1].set_xlabel("Accuracy Improvement (%)")
    axs[1, 1].set_ylabel("Computational Efficiency (%)")
    axs[1, 1].set_title("Correlation: Accuracy vs. Efficiency")
    axs[1, 1].grid(True, alpha=0.3)
    
    # Adjust layout
    plt.tight_layout()
    
    # Save figure
    plt.savefig("logarithmic_tracking_validation_results.png", dpi=150)
    
    return fig

def print_summary(summary):
    """Print a formatted summary of validation results."""
    print("\n" + "="*50)
    print("LOGARITHMIC TRACKING VALIDATION SUMMARY")
    print("="*50)
    
    print(f"\nAverage Improvements:")
    print(f"  Accuracy: {summary['average_accuracy_improvement']:.2f}%")
    print(f"  Convergence Speed: {summary['average_convergence_speed_improvement']:.2f}%")
    print(f"  Computational Efficiency: {summary['average_computational_efficiency']:.2f}%")
    
    print(f"\nDetections:")
    print(f"  Total Anomalies: {summary['total_anomalies_detected']}")
    print(f"  Total Boundary Crossings: {summary['total_boundary_crossings']}")
    print(f"  Total Tesla Node Interactions: {summary['total_tesla_node_interactions']}")
    
    print("\nOptimal Parameters:")
    
    for category, params in summary["optimal_parameters"].items():
        print(f"\n  For {category}:")
        print(f"    Dimensions: {params['dimensions']}")
        print(f"    Iterations: {params['iterations']}")
        print(f"    Learning Rate: {params['learning_rate']}")
        print(f"    Time Step Density: {params['time_step_density']}")
        print(f"    Fractal Depth: {params['fractal_depth']}")
        print(f"    Result: {params.get('accuracy_improvement', 0):.2f}% accuracy improvement")
    
    print("\n" + "="*50)

def main():
    """Main function to run validation tests."""
    # Run a smaller validation for quick results
    # For a full validation, use the default parameters
    results_df, summary = run_validation_test(
        dimensions_list=[9, 15], 
        iterations_list=[30, 50], 
        learning_rates=[0.01, 0.02],
        time_step_densities=[0.75, 1.0],
        fractal_depths=[2, 3]
    )
    
    # Visualize results
    visualize_validation_results(results_df)
    
    # Print summary
    print_summary(summary)
    
    return results_df, summary

if __name__ == "__main__":
    main()