"""
Multi-Simulation Analysis of 518/118 Coupled System

This script runs multiple smaller simulations with varying parameters to build a
comprehensive understanding of the 518/118 coupled system's behavior and properties.
Results are aggregated to provide statistical confidence in our findings.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import pandas as pd
import time
import os
from datetime import datetime
import random
from quick_validation_test import QuickValidationSimulator

# Ensure results directory exists
if not os.path.exists('aggregated_results'):
    os.makedirs('aggregated_results')

# Define simulation parameters
NUM_SIMULATIONS = 10  # Number of simulations to run
MIN_GRID_SIZE = 20    # Minimum grid size
MAX_GRID_SIZE = 30    # Maximum grid size
MIN_TIME_STEPS = 25   # Minimum time steps
MAX_TIME_STEPS = 40   # Maximum time steps

# Configuration variations to test
CONFIG_VARIATIONS = [
    # Primary configuration
    (518, 118),
    
    # Small variations to test robustness
    (517, 119),
    (519, 117),
    
    # Different scale, same DR values
    (455, 118),
    (508, 108),
]

def run_simulations():
    """Run multiple simulations with varying parameters."""
    print(f"Running {NUM_SIMULATIONS} simulations per configuration...")
    
    all_results = []
    
    for config in CONFIG_VARIATIONS:
        config1, config2 = config
        
        print(f"\n{'='*50}")
        print(f"Testing configuration: {config1}/{config2}")
        print(f"{'='*50}")
        
        config_results = []
        
        for i in range(NUM_SIMULATIONS):
            # Vary parameters slightly for each run
            grid_size = random.randint(MIN_GRID_SIZE, MAX_GRID_SIZE)
            time_steps = random.randint(MIN_TIME_STEPS, MAX_TIME_STEPS)
            
            print(f"\nSimulation {i+1}/{NUM_SIMULATIONS}:")
            print(f"Grid Size: {grid_size}, Time Steps: {time_steps}")
            
            # Run simulation
            simulator = QuickValidationSimulator(
                config1=config1, 
                config2=config2, 
                grid_size=grid_size,
                time_steps=time_steps
            )
            
            results = simulator.simulate()
            
            # Add configuration identifiers
            results['config1'] = config1
            results['config2'] = config2
            results['config1_dr'] = simulator.dr1
            results['config2_dr'] = simulator.dr2
            results['total_dr'] = simulator.total_dr
            results['grid_size'] = grid_size
            results['time_steps'] = time_steps
            results['run_id'] = i+1
            
            config_results.append(results)
        
        # Aggregate results for this configuration
        aggregated = aggregate_results(config_results)
        aggregated['config1'] = config1
        aggregated['config2'] = config2
        
        # Store in overall results
        all_results.append(aggregated)
    
    return all_results

def aggregate_results(config_results):
    """Aggregate results from multiple runs of the same configuration."""
    # Convert to DataFrame for easier analysis
    df = pd.DataFrame(config_results)
    
    # Calculate mean and standard deviation for each metric
    aggregated = {}
    
    # Numeric metrics
    numeric_metrics = [
        'stability', 'symmetry', 'field_coherence', 'polarity_balance',
        'teleportation_count', 'teleportation_1to2_percent', 'teleportation_2to1_percent'
    ]
    
    for metric in numeric_metrics:
        if metric in df.columns:
            aggregated[f'{metric}_mean'] = df[metric].mean()
            aggregated[f'{metric}_std'] = df[metric].std()
            aggregated[f'{metric}_min'] = df[metric].min()
            aggregated[f'{metric}_max'] = df[metric].max()
    
    # Store the original configuration
    if len(df) > 0:
        aggregated['config1_dr'] = df['config1_dr'].iloc[0]
        aggregated['config2_dr'] = df['config2_dr'].iloc[0]
        aggregated['total_dr'] = df['total_dr'].iloc[0]
    
    return aggregated

def compare_with_baseline(all_results):
    """Compare aggregated results with baseline 108-element system."""
    # Baseline metrics from previous simulations
    baseline = {
        'stability': 0.89,
        'symmetry': 0.82,
        'field_coherence': 0.78,
        'polarity_balance': 0.72,
        'teleportation_count': 40  # Scaled down for comparison with smaller simulations
    }
    
    # Create DataFrame for easy comparison
    comparison_data = []
    
    for result in all_results:
        config1 = result['config1']
        config2 = result['config2']
        config_name = f"{config1}/{config2}"
        
        row = {
            'Configuration': config_name,
            'Total Elements': config1 + config2,
            'System 1 DR': result['config1_dr'],
            'System 2 DR': result['config2_dr'],
            'Total DR': result['total_dr']
        }
        
        # Calculate improvements for each metric
        for metric in baseline:
            metric_mean = f"{metric}_mean"
            if metric_mean in result:
                improvement = (result[metric_mean] / baseline[metric] - 1) * 100
                row[f'{metric} Improvement'] = improvement
        
        comparison_data.append(row)
    
    comparison_df = pd.DataFrame(comparison_data)
    
    # Sort by average improvement
    improvement_columns = [col for col in comparison_df.columns if 'Improvement' in col]
    comparison_df['Average Improvement'] = comparison_df[improvement_columns].mean(axis=1)
    comparison_df = comparison_df.sort_values('Average Improvement', ascending=False)
    
    # Save comparison to CSV
    comparison_df.to_csv('aggregated_results/configuration_comparison.csv', index=False)
    
    # Create visualization of improvements
    visualize_improvements(comparison_df, baseline)
    
    return comparison_df

def visualize_improvements(comparison_df, baseline):
    """Create visualizations of the improvement metrics."""
    # Extract improvement metrics
    improvement_columns = [col for col in comparison_df.columns if 'Improvement' in col and 'Average' not in col]
    
    # Prepare data for grouped bar chart
    configurations = comparison_df['Configuration'].tolist()
    
    # Create grouped bar chart
    fig, ax = plt.subplots(figsize=(14, 8))
    
    x = np.arange(len(configurations))
    width = 0.15  # Width of bars
    num_metrics = len(improvement_columns)
    offsets = np.linspace(-(num_metrics-1)*width/2, (num_metrics-1)*width/2, num_metrics)
    
    colors = plt.cm.viridis(np.linspace(0, 1, num_metrics))
    
    # Plot each metric as a group of bars
    for i, metric in enumerate(improvement_columns):
        values = comparison_df[metric].tolist()
        ax.bar(x + offsets[i], values, width, label=metric.replace(' Improvement', ''),
               color=colors[i], alpha=0.8)
    
    # Add a horizontal line at 0
    ax.axhline(y=0, color='gray', linestyle='-', alpha=0.7)
    
    # Customize the chart
    ax.set_xlabel('Configuration')
    ax.set_ylabel('Improvement over Baseline (%)')
    ax.set_title('Performance Improvement by Configuration and Metric')
    ax.set_xticks(x)
    ax.set_xticklabels(configurations)
    ax.legend()
    
    plt.grid(True, axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig('aggregated_results/all_improvements_by_config.png', dpi=150)
    plt.close()
    
    # Create radar chart for the best configuration
    best_config = comparison_df.iloc[0]
    
    # Prepare data for radar chart
    metrics = [col.replace(' Improvement', '') for col in improvement_columns]
    values = [best_config[col] for col in improvement_columns]
    
    # Create radar chart
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, polar=True)
    
    # Plot the data
    angles = np.linspace(0, 2*np.pi, len(metrics), endpoint=False).tolist()
    values.append(values[0])  # Close the polygon
    angles.append(angles[0])  # Close the polygon
    metrics.append(metrics[0])  # Close the labels
    
    ax.plot(angles, values, 'o-', linewidth=2)
    ax.fill(angles, values, alpha=0.25)
    
    # Set the labels
    ax.set_thetagrids(np.degrees(angles[:-1]), metrics[:-1])
    
    # Add axis labels
    plt.figtext(0.5, 0.02, f'Best Configuration: {best_config["Configuration"]}', 
                ha='center', fontsize=14)
    
    plt.tight_layout()
    plt.savefig('aggregated_results/best_config_radar.png', dpi=150)
    plt.close()
    
    # Create table of statistical confidence
    visualize_statistical_confidence(comparison_df)

def visualize_statistical_confidence(comparison_df):
    """Create visualization of statistical confidence in results."""
    # Get the best configuration
    best_config = comparison_df.iloc[0]['Configuration']
    
    # Extract all results for the best configuration
    best_results = [r for r in all_results if r['config1'] == int(best_config.split('/')[0]) 
                   and r['config2'] == int(best_config.split('/')[1])][0]
    
    # Prepare data for confidence visualization
    metrics = ['stability', 'symmetry', 'field_coherence', 'polarity_balance']
    means = [best_results[f'{m}_mean'] for m in metrics]
    std_devs = [best_results[f'{m}_std'] for m in metrics]
    mins = [best_results[f'{m}_min'] for m in metrics]
    maxs = [best_results[f'{m}_max'] for m in metrics]
    
    # Create error bar chart
    fig, ax = plt.subplots(figsize=(10, 6))
    
    x = np.arange(len(metrics))
    ax.bar(x, means, yerr=std_devs, align='center', alpha=0.7, ecolor='black', capsize=10,
          label='Mean with Std Dev')
    
    # Add min-max range
    for i, (min_val, max_val) in enumerate(zip(mins, maxs)):
        ax.plot([i, i], [min_val, max_val], 'r-', linewidth=2)
        ax.plot([i-0.1, i+0.1], [min_val, min_val], 'r-', linewidth=2)
        ax.plot([i-0.1, i+0.1], [max_val, max_val], 'r-', linewidth=2)
    
    ax.set_xlabel('Metric')
    ax.set_ylabel('Value')
    ax.set_title(f'Statistical Confidence in Metrics for {best_config}')
    ax.set_xticks(x)
    ax.set_xticklabels([m.replace('_', ' ').title() for m in metrics])
    
    plt.tight_layout()
    plt.savefig('aggregated_results/statistical_confidence.png', dpi=150)
    plt.close()
    
    # Create teleportation statistics visualization
    teleport_mean = best_results.get('teleportation_count_mean', 0)
    teleport_std = best_results.get('teleportation_count_std', 0)
    
    dir1_mean = best_results.get('teleportation_1to2_percent_mean', 0)
    dir1_std = best_results.get('teleportation_1to2_percent_std', 0)
    
    dir2_mean = best_results.get('teleportation_2to1_percent_mean', 0)
    dir2_std = best_results.get('teleportation_2to1_percent_std', 0)
    
    # Create teleportation chart
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # Teleportation count
    ax1.bar(['Teleportation Count'], [teleport_mean], yerr=[teleport_std], 
           alpha=0.7, ecolor='black', capsize=10)
    ax1.set_ylabel('Count')
    ax1.set_title('Teleportation Events')
    
    # Direction preference
    x = np.arange(2)
    ax2.bar(x, [dir1_mean, dir2_mean], yerr=[dir1_std, dir2_std], 
           alpha=0.7, ecolor='black', capsize=10)
    ax2.set_ylabel('Percentage')
    ax2.set_title('Teleportation Direction Preference')
    ax2.set_xticks(x)
    ax2.set_xticklabels(['System 1 → 2', 'System 2 → 1'])
    
    plt.tight_layout()
    plt.savefig('aggregated_results/teleportation_statistics.png', dpi=150)
    plt.close()

def save_aggregated_report(all_results, comparison_df):
    """Save a comprehensive report of the aggregated simulation results."""
    report_file = 'aggregated_results/comprehensive_report.txt'
    
    with open(report_file, 'w') as f:
        f.write("COMPREHENSIVE MULTI-SIMULATION ANALYSIS REPORT\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*80 + "\n\n")
        
        f.write(f"Configurations Tested: {len(CONFIG_VARIATIONS)}\n")
        f.write(f"Simulations per Configuration: {NUM_SIMULATIONS}\n")
        f.write(f"Total Simulations Run: {len(CONFIG_VARIATIONS) * NUM_SIMULATIONS}\n\n")
        
        f.write("CONFIGURATION RANKINGS\n")
        f.write("-"*80 + "\n")
        
        # Print ranking table
        headers = ['Rank', 'Configuration', 'Total Elements', 'DR Values', 'Avg Improvement']
        f.write(f"{headers[0]:<6} {headers[1]:<15} {headers[2]:<15} {headers[3]:<15} {headers[4]:<15}\n")
        f.write("-"*80 + "\n")
        
        for i, (_, row) in enumerate(comparison_df.iterrows()):
            config = row['Configuration']
            elements = row['Total Elements']
            dr_values = f"{row['System 1 DR']}-{row['System 2 DR']} → {row['Total DR']}"
            avg_imp = row['Average Improvement']
            
            f.write(f"{i+1:<6} {config:<15} {elements:<15} {dr_values:<15} {avg_imp:+.2f}%\n")
        
        f.write("\n\nBEST CONFIGURATION DETAILED ANALYSIS\n")
        f.write("-"*80 + "\n")
        
        # Get best configuration
        best_config = comparison_df.iloc[0]['Configuration']
        best_results = [r for r in all_results if r['config1'] == int(best_config.split('/')[0]) 
                       and r['config2'] == int(best_config.split('/')[1])][0]
        
        f.write(f"Configuration: {best_config}\n")
        f.write(f"Digital Roots: {best_results['config1_dr']}/{best_results['config2_dr']} → {best_results['total_dr']}\n\n")
        
        # Print detailed metrics
        f.write("Performance Metrics (Mean ± Std Dev):\n")
        metrics = ['stability', 'symmetry', 'field_coherence', 'polarity_balance', 
                  'teleportation_count', 'teleportation_1to2_percent', 'teleportation_2to1_percent']
        
        for metric in metrics:
            mean_key = f"{metric}_mean"
            std_key = f"{metric}_std"
            min_key = f"{metric}_min"
            max_key = f"{metric}_max"
            
            if mean_key in best_results and std_key in best_results:
                mean_val = best_results[mean_key]
                std_val = best_results[std_key]
                min_val = best_results[min_key]
                max_val = best_results[max_key]
                
                f.write(f"- {metric.replace('_', ' ').title()}: {mean_val:.4f} ± {std_val:.4f} ")
                f.write(f"[Range: {min_val:.4f} - {max_val:.4f}]\n")
        
        # Baseline comparison
        f.write("\nComparison with 108-Element Baseline:\n")
        baseline = {
            'stability': 0.89,
            'symmetry': 0.82,
            'field_coherence': 0.78,
            'polarity_balance': 0.72,
            'teleportation_count': 40
        }
        
        for metric, baseline_val in baseline.items():
            mean_key = f"{metric}_mean"
            if mean_key in best_results:
                mean_val = best_results[mean_key]
                improvement = (mean_val / baseline_val - 1) * 100
                f.write(f"- {metric.replace('_', ' ').title()}: {improvement:+.2f}%\n")
        
        # Overall conclusion
        avg_improvement = comparison_df.iloc[0]['Average Improvement']
        
        f.write("\nOVERALL CONCLUSION:\n")
        if avg_improvement > 40:
            f.write("The simulations strongly validate our theoretical predictions about the\n")
            f.write(f"enhanced capabilities of the {best_config} coupled system. With an average\n")
            f.write(f"improvement of {avg_improvement:.2f}% across all metrics, this configuration\n")
            f.write("demonstrates exceptional performance advantages over the baseline system.\n")
            f.write("The results show particular strength in dimensional teleportation and field coherence.\n")
        elif avg_improvement > 20:
            f.write("The simulations confirm our theoretical predictions about the improved\n")
            f.write(f"capabilities of the {best_config} coupled system. With an average improvement\n")
            f.write(f"of {avg_improvement:.2f}% across all metrics, this configuration shows\n")
            f.write("significant advantages over the baseline system, particularly in stability and\n")
            f.write("teleportation metrics.\n")
        elif avg_improvement > 0:
            f.write("The simulations partially support our theoretical predictions about the\n")
            f.write(f"{best_config} coupled system. With a modest average improvement of\n")
            f.write(f"{avg_improvement:.2f}%, this configuration shows some advantages over the\n")
            f.write("baseline system, but falls short of the dramatic improvements predicted in our\n")
            f.write("theoretical analysis.\n")
        else:
            f.write("The simulations do not support our theoretical predictions about the\n")
            f.write(f"{best_config} coupled system. With an average change of {avg_improvement:.2f}%,\n")
            f.write("this configuration does not demonstrate clear advantages over the baseline system.\n")
            f.write("Further refinement of both the theoretical model and simulation approach is recommended.\n")
    
    print(f"Comprehensive report saved to {report_file}")

if __name__ == "__main__":
    print("==== Multi-Simulation Analysis of Coupled System Configurations ====")
    print(f"Running {NUM_SIMULATIONS} simulations for each of {len(CONFIG_VARIATIONS)} configurations")
    print(f"Total simulations: {NUM_SIMULATIONS * len(CONFIG_VARIATIONS)}")
    
    start_time = time.time()
    
    # Run all simulations
    all_results = run_simulations()
    
    # Compare with baseline
    comparison_df = compare_with_baseline(all_results)
    
    # Save comprehensive report
    save_aggregated_report(all_results, comparison_df)
    
    elapsed = time.time() - start_time
    print(f"\nAll simulations completed in {elapsed:.2f} seconds")
    
    # Print top configurations
    print("\nTop Configurations by Average Improvement:")
    for i in range(min(3, len(comparison_df))):
        row = comparison_df.iloc[i]
        print(f"{i+1}. {row['Configuration']}: {row['Average Improvement']:+.2f}%")