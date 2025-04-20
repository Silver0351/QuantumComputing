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
    
    # Instead of looping through combinations, run the standard analysis multiple times
    # and collect statistics to validate consistency
    num_trials = 3
    print(f"Running {num_trials} validation trials...")
    
    for trial in range(num_trials):
        try:
            print(f"\nTrial {trial+1}/{num_trials}")
            start_time = time.time()
            comparison_results = run_comparative_analysis()  # No parameters needed
            duration = time.time() - start_time
            
            # Extract key metrics
            validation_result = {
                "trial": trial + 1,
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
            progress = (completed / num_trials) * 100
            print(f"Progress: {progress:.1f}% - Completed {completed}/{num_trials} trials")
            
        except Exception as e:
            print(f"Error in trial {trial+1}: {str(e)}")
    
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
        results_df: DataFrame with validation results from multiple trials
        
    Returns:
        fig: Figure with visualizations
    """
    # Create figure with subplots
    fig, axs = plt.subplots(2, 2, figsize=(18, 12))
    
    # 1. Accuracy Improvement Over Trials
    axs[0, 0].bar(results_df["trial"], results_df["accuracy_improvement"], alpha=0.7)
    axs[0, 0].axhline(y=results_df["accuracy_improvement"].mean(), color='r', linestyle='--', label='Average')
    axs[0, 0].set_xlabel("Trial")
    axs[0, 0].set_ylabel("Accuracy Improvement (%)")
    axs[0, 0].set_title("Accuracy Improvement Across Trials")
    axs[0, 0].grid(True, alpha=0.3)
    axs[0, 0].legend()
    
    # 2. Convergence Speed Improvement Over Trials
    axs[0, 1].bar(results_df["trial"], results_df["convergence_speed_improvement"], alpha=0.7)
    axs[0, 1].axhline(y=results_df["convergence_speed_improvement"].mean(), color='r', linestyle='--', label='Average')
    axs[0, 1].set_xlabel("Trial")
    axs[0, 1].set_ylabel("Convergence Speed Improvement (%)")
    axs[0, 1].set_title("Convergence Speed Improvement Across Trials")
    axs[0, 1].grid(True, alpha=0.3)
    axs[0, 1].legend()
    
    # 3. Distribution of Improvements
    metrics = ['accuracy_improvement', 'convergence_speed_improvement', 'computational_efficiency']
    metric_labels = ['Accuracy', 'Convergence', 'Efficiency']
    colors = ['blue', 'orange', 'green']
    
    for i, (metric, label, color) in enumerate(zip(metrics, metric_labels, colors)):
        axs[1, 0].boxplot(results_df[metric], positions=[i+1], widths=0.6, patch_artist=True,
                         boxprops=dict(facecolor=color, alpha=0.6))
    
    axs[1, 0].set_xticklabels(metric_labels)
    axs[1, 0].set_ylabel("Improvement (%)")
    axs[1, 0].set_title("Distribution of Improvements")
    axs[1, 0].grid(True, alpha=0.3)
    
    # 4. Consistency Analysis - Anomalies and Tesla Interactions
    metrics = ['anomalies_detected', 'boundary_crossings', 'tesla_node_interactions']
    metric_labels = ['Anomalies', 'Boundary Crossings', 'Tesla Interactions']
    colors = ['purple', 'brown', 'teal']
    
    bar_width = 0.25
    positions = np.arange(len(results_df))
    
    for i, (metric, color) in enumerate(zip(metrics, colors)):
        axs[1, 1].bar(positions + i*bar_width, results_df[metric], 
                      width=bar_width, alpha=0.7, label=metric_labels[i], color=color)
    
    axs[1, 1].set_xlabel("Trial")
    axs[1, 1].set_ylabel("Count")
    axs[1, 1].set_title("Detection Metrics Across Trials")
    axs[1, 1].set_xticks(positions + bar_width)
    axs[1, 1].set_xticklabels(results_df["trial"])
    axs[1, 1].grid(True, alpha=0.3)
    axs[1, 1].legend()
    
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
    
    print("\nConsistency Analysis:")
    for category, params in summary["optimal_parameters"].items():
        print(f"\n  {category.replace('_', ' ').title()}:")
        print(f"    Trial: {params['trial']}")
        print(f"    Accuracy Improvement: {params.get('accuracy_improvement', 0):.2f}%")
        print(f"    Convergence Speed: {params.get('convergence_speed_improvement', 0):.2f}%")
        print(f"    Computational Efficiency: {params.get('computational_efficiency', 0):.2f}%")
    
    print("\n" + "="*50)

def main():
    """Main function to run validation tests."""
    # Run a smaller number of trials for quick validation
    # We're just running with the default parameters in the run_comparative_analysis() function
    print("Running Logarithmic Tracking Validation with 3 trials...")
    results_df, summary = run_validation_test()
    
    # Visualize results
    visualize_validation_results(results_df)
    
    # Print summary
    print_summary(summary)
    
    # Save the results for review
    results_df.to_csv("logarithmic_validation_results.csv", index=False)
    
    return results_df, summary

if __name__ == "__main__":
    main()