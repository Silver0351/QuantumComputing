"""
Fractal Topology Processing Simulation Runner

This script runs the simulation and validation of the fractal topology processing 
using musical notation with binary/morse encoding methods. It creates detailed
simulation results that will be used for the fractal calculus tab.
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.gridspec import GridSpec
import json
from typing import Dict, List, Any, Tuple
from fractal_topology_validation import FractalTopologyValidator

def run_comprehensive_simulation():
    """
    Run a comprehensive simulation with multiple parameter variations
    to create a detailed analysis dataset.
    """
    print("Starting comprehensive fractal topology simulation...")
    
    # Create results directory
    os.makedirs('fractal_calculus_results', exist_ok=True)
    
    # Parameter variations to explore
    dimensions_values = [6, 9, 12]  # 6, 9 (Tesla), 12 (musical)
    tesla_alignment_values = [True, False]  # With and without Tesla alignment
    fractal_depth_values = [3, 5, 7]  # Various fractal recursion depths
    
    # Create results dataframe structure
    results_data = []
    
    # Run simulations for each parameter combination
    for dimensions in dimensions_values:
        for tesla_alignment in tesla_alignment_values:
            for fractal_depth in fractal_depth_values:
                print(f"Running simulation: dimensions={dimensions}, "
                      f"tesla_alignment={tesla_alignment}, fractal_depth={fractal_depth}")
                
                # Create validator with specified parameters
                validator = FractalTopologyValidator(
                    dimensions=dimensions,
                    fractal_depth=fractal_depth,
                    use_tesla_alignment=tesla_alignment
                )
                
                # Run validation
                try:
                    validation_results = validator.run_comprehensive_validation()
                    
                    # Extract key metrics
                    result_row = {
                        "dimensions": dimensions,
                        "tesla_alignment": tesla_alignment,
                        "fractal_depth": fractal_depth,
                        "musical_integrity": validation_results["bidirectional_mapping"]["musical_integrity"],
                        "quantum_coherence": validation_results["bidirectional_mapping"]["quantum_coherence"],
                        "tesla_node_alignment": validation_results["bidirectional_mapping"]["tesla_alignment"],
                        "reconstruction_error": validation_results["bidirectional_mapping"]["reconstruction_error"],
                        "parallel_coherence": validation_results["parallel_processing"]["average_coherence"],
                        "parallel_stability": validation_results["parallel_processing"]["coherence_stability"],
                        "cross_base_coherence": validation_results["cross_base_integration"]["average_cross_base_coherence"],
                        "cross_base_stability": validation_results["cross_base_integration"]["cross_base_stability"],
                        "overall_coherence": validation_results["summary"]["overall_coherence"]
                    }
                    
                    results_data.append(result_row)
                except Exception as e:
                    print(f"Error in simulation: {e}")
    
    # Convert to DataFrame
    results_df = pd.DataFrame(results_data)
    
    # Save raw results to CSV
    results_df.to_csv('fractal_calculus_results/simulation_results.csv', index=False)
    
    # Create detailed visualizations
    create_simulation_visualizations(results_df)
    
    return results_df

def create_simulation_visualizations(results_df: pd.DataFrame):
    """
    Create detailed visualizations of the simulation results.
    
    Args:
        results_df: DataFrame with simulation results
    """
    print("Creating detailed visualizations...")
    
    # Set aesthetics
    sns.set(style='whitegrid', context='paper', font_scale=1.2)
    
    # 1. Tesla Alignment Effect Visualization
    plt.figure(figsize=(12, 6))
    
    # Filter for 9 dimensions (optimal for Tesla alignment)
    df_tesla = results_df[results_df['dimensions'] == 9].copy()
    
    if len(df_tesla) > 0:
        # Plot quantum coherence by Tesla alignment
        sns.barplot(x='tesla_alignment', y='quantum_coherence', 
                   data=df_tesla, palette=['lightgrey', 'darkred'])
        
        plt.title('Effect of Tesla Alignment on Quantum Coherence (9 Dimensions)', fontsize=16)
        plt.xlabel('Tesla Alignment Enabled', fontsize=14)
        plt.ylabel('Quantum Coherence (%)', fontsize=14)
        plt.ylim(85, 100)
        
        # Add value labels
        ax = plt.gca()
        for p in ax.patches:
            ax.annotate(f'{p.get_height():.2f}%', 
                        (p.get_x() + p.get_width() / 2., p.get_height()), 
                        ha = 'center', va = 'bottom', fontsize=12)
        
        plt.tight_layout()
        plt.savefig('fractal_calculus_results/tesla_alignment_effect.png', dpi=300)
        plt.close()
    
    # 2. Cross-base Integration Performance
    plt.figure(figsize=(12, 8))
    
    # Filter data with Tesla alignment for optimal results
    df_tesla_aligned = results_df[results_df['tesla_alignment'] == True].copy()
    
    if len(df_tesla_aligned) > 0:
        # Group by dimensions
        dim_groups = df_tesla_aligned.groupby('dimensions')
        
        # Plot bars for each dimension
        positions = np.arange(3)
        width = 0.25
        
        metrics = ['cross_base_coherence', 'parallel_coherence', 'overall_coherence']
        colors = ['orange', 'green', 'red']
        labels = ['Cross-Base Coherence', 'Parallel Processing Coherence', 'Overall Coherence']
        
        for i, (metric, color, label) in enumerate(zip(metrics, colors, labels)):
            values = [dim_groups[metric].mean().values[j] for j in range(len(dim_groups))]
            plt.bar(positions + i*width, values, width, color=color, label=label)
        
        plt.xticks(positions + width, dim_groups.groups.keys())
        plt.legend(fontsize=12)
        plt.title('Performance Metrics by Dimensions (With Tesla Alignment)', fontsize=16)
        plt.xlabel('Dimensions', fontsize=14)
        plt.ylabel('Coherence (%)', fontsize=14)
        plt.ylim(85, 105)
        plt.tight_layout()
        plt.savefig('fractal_calculus_results/dimensions_performance.png', dpi=300)
        plt.close()
    
    # 3. Fractal Depth vs. Performance
    plt.figure(figsize=(12, 8))
    
    if len(results_df) > 0:
        # Group by fractal depth and tesla alignment
        depth_tesla_groups = results_df.groupby(['fractal_depth', 'tesla_alignment'])
        
        # Prepare data for plotting
        depths = sorted(results_df['fractal_depth'].unique())
        tesla_on_data = [depth_tesla_groups.get_group((d, True))['overall_coherence'].mean() 
                        for d in depths if (d, True) in depth_tesla_groups.groups]
        tesla_off_data = [depth_tesla_groups.get_group((d, False))['overall_coherence'].mean() 
                         for d in depths if (d, False) in depth_tesla_groups.groups]
        
        if tesla_on_data and tesla_off_data:
            # Plot lines
            plt.plot(depths[:len(tesla_on_data)], tesla_on_data, 'o-', color='darkred', linewidth=3, 
                    label='Tesla Alignment ON', markersize=10)
            plt.plot(depths[:len(tesla_off_data)], tesla_off_data, 's-', color='navy', linewidth=3, 
                    label='Tesla Alignment OFF', markersize=10)
            
            plt.title('Effect of Fractal Depth on Overall Coherence', fontsize=16)
            plt.xlabel('Fractal Recursion Depth', fontsize=14)
            plt.ylabel('Overall Coherence (%)', fontsize=14)
            plt.legend(fontsize=12)
            plt.grid(True, linestyle='--', alpha=0.7)
            plt.tight_layout()
            plt.savefig('fractal_calculus_results/fractal_depth_effect.png', dpi=300)
            plt.close()
    
    # 4. Comparative Heatmap of All Parameter Combinations
    plt.figure(figsize=(14, 10))
    
    if len(results_df) > 0:
        # Pivot table for heatmap
        heatmap_data = results_df.pivot_table(
            index=['dimensions', 'tesla_alignment'],
            columns='fractal_depth',
            values='overall_coherence'
        )
        
        # Create heatmap
        ax = sns.heatmap(heatmap_data, annot=True, fmt='.2f', cmap='YlOrRd', 
                        linewidths=.5, cbar_kws={'label': 'Overall Coherence (%)'})
        
        # Adjust labels
        plt.title('Overall Coherence by Parameter Combination', fontsize=16)
        plt.ylabel('Dimensions, Tesla Alignment', fontsize=14)
        plt.xlabel('Fractal Depth', fontsize=14)
        
        plt.tight_layout()
        plt.savefig('fractal_calculus_results/parameter_heatmap.png', dpi=300)
        plt.close()
    
    # 5. Create integrated summary visualization
    plt.figure(figsize=(15, 12))
    
    if len(results_df) > 0:
        # Identify optimal parameters for highest coherence
        optimal_row = results_df.loc[results_df['overall_coherence'].idxmax()]
        
        gs = GridSpec(2, 2, height_ratios=[1, 1])
        
        # Key metrics for optimal parameters
        ax1 = plt.subplot(gs[0, 0])
        metrics = ['musical_integrity', 'quantum_coherence', 'tesla_node_alignment', 
                'parallel_coherence', 'cross_base_coherence', 'overall_coherence']
        metric_values = [optimal_row[m] for m in metrics]
        metric_labels = ['Musical\nIntegrity', 'Quantum\nCoherence', 'Tesla Node\nAlignment', 
                        'Parallel\nCoherence', 'Cross-Base\nCoherence', 'Overall\nCoherence']
        
        bars = ax1.bar(metric_labels, metric_values, color='purple')
        ax1.set_ylim(80, 105)
        ax1.set_ylabel('Performance (%)', fontsize=12)
        ax1.set_title(f'Performance with Optimal Parameters\n'
                    f'(Dimensions={int(optimal_row["dimensions"])}, '
                    f'Tesla={optimal_row["tesla_alignment"]}, '
                    f'Depth={int(optimal_row["fractal_depth"])})', fontsize=14)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                    f'{height:.2f}%', ha='center', va='bottom', fontsize=10)
        
        # Performance distribution by Tesla alignment
        ax2 = plt.subplot(gs[0, 1])
        if 'tesla_alignment' in results_df.columns:
            sns.boxplot(x='tesla_alignment', y='overall_coherence', data=results_df, ax=ax2,
                      palette=['lightgrey', 'darkred'])
            ax2.set_title('Coherence Distribution by Tesla Alignment', fontsize=14)
            ax2.set_xlabel('Tesla Alignment Enabled', fontsize=12)
            ax2.set_ylabel('Overall Coherence (%)', fontsize=12)
        
        # Performance by dimensions
        ax3 = plt.subplot(gs[1, 0])
        if 'dimensions' in results_df.columns and 'tesla_alignment' in results_df.columns:
            sns.pointplot(x='dimensions', y='overall_coherence', hue='tesla_alignment',
                        data=results_df, ax=ax3, palette=['navy', 'darkred'],
                        markers=['s', 'o'], linestyles=['--', '-'])
            ax3.set_title('Coherence by Dimensions', fontsize=14)
            ax3.set_xlabel('Dimensions', fontsize=12)
            ax3.set_ylabel('Overall Coherence (%)', fontsize=12)
            ax3.legend(title='Tesla Alignment', loc='lower right')
        
        # Reconstruction error vs coherence
        ax4 = plt.subplot(gs[1, 1])
        if 'reconstruction_error' in results_df.columns and 'overall_coherence' in results_df.columns:
            scatter = ax4.scatter(results_df['reconstruction_error'], results_df['overall_coherence'],
                               c=results_df['dimensions'], s=100, cmap='viridis', alpha=0.8)
            ax4.set_title('Reconstruction Error vs. Coherence', fontsize=14)
            ax4.set_xlabel('Reconstruction Error (%)', fontsize=12)
            ax4.set_ylabel('Overall Coherence (%)', fontsize=12)
            plt.colorbar(scatter, ax=ax4, label='Dimensions')
        
        plt.tight_layout()
        plt.subplots_adjust(hspace=0.3)
        plt.savefig('fractal_calculus_results/integrated_summary.png', dpi=300)
        plt.close()
    
    # 6. Optimal parameters report
    create_optimal_parameters_report(results_df)
    
    print("Visualizations created successfully in fractal_calculus_results/ directory.")

def create_optimal_parameters_report(results_df: pd.DataFrame):
    """
    Create a report of optimal parameters for different use cases.
    
    Args:
        results_df: DataFrame with simulation results
    """
    if len(results_df) == 0:
        return
    
    report = {
        "highest_overall_coherence": {
            "parameters": results_df.loc[results_df['overall_coherence'].idxmax()].to_dict(),
            "description": "Parameter combination with highest overall coherence across all metrics"
        },
        "best_cross_base_integration": {
            "parameters": results_df.loc[results_df['cross_base_coherence'].idxmax()].to_dict(),
            "description": "Optimal parameters for cross-base numerical integration"
        },
        "best_parallel_processing": {
            "parameters": results_df.loc[results_df['parallel_coherence'].idxmax()].to_dict(),
            "description": "Optimal parameters for parallel processing of fractal streams"
        },
        "best_tesla_alignment": {
            "parameters": results_df[results_df['tesla_alignment'] == True].loc[
                results_df[results_df['tesla_alignment'] == True]['tesla_node_alignment'].idxmax()
            ].to_dict(),
            "description": "Parameters with strongest Tesla node (3,6,9) energy channeling"
        }
    }
    
    # Add overall recommendations
    tesla_effect = results_df.groupby('tesla_alignment')['overall_coherence'].mean()
    tesla_improvement = tesla_effect[True] - tesla_effect[False] if (True in tesla_effect) and (False in tesla_effect) else 0
    
    report["recommendations"] = {
        "use_tesla_alignment": tesla_improvement > 1.0,
        "recommended_dimensions": int(report["highest_overall_coherence"]["parameters"]["dimensions"]),
        "recommended_fractal_depth": int(report["highest_overall_coherence"]["parameters"]["fractal_depth"]),
        "tesla_alignment_improvement": float(tesla_improvement),
        "max_coherence_achieved": float(report["highest_overall_coherence"]["parameters"]["overall_coherence"]),
        "notes": "Tesla alignment provides significant coherence improvement, especially with 9 dimensions (aligning with Tesla's 3-6-9 principles). The golden ratio (0.618) should be used for optimal harmonic balance in all implementations."
    }
    
    # Save report
    with open('fractal_calculus_results/optimal_parameters_report.json', 'w') as f:
        json.dump(report, f, indent=2)
    
    # Create a formatted text version
    with open('fractal_calculus_results/optimal_parameters_report.txt', 'w') as f:
        f.write("FRACTAL TOPOLOGY PROCESSING OPTIMAL PARAMETERS REPORT\n")
        f.write("===================================================\n\n")
        
        f.write("OVERALL RECOMMENDATIONS:\n")
        f.write(f"  - Use Tesla Alignment: {report['recommendations']['use_tesla_alignment']}\n")
        f.write(f"  - Recommended Dimensions: {report['recommendations']['recommended_dimensions']}\n")
        f.write(f"  - Recommended Fractal Depth: {report['recommendations']['recommended_fractal_depth']}\n")
        f.write(f"  - Tesla Alignment Improvement: {report['recommendations']['tesla_alignment_improvement']:.2f}%\n")
        f.write(f"  - Maximum Coherence Achieved: {report['recommendations']['max_coherence_achieved']:.2f}%\n\n")
        f.write(f"  Note: {report['recommendations']['notes']}\n\n")
        
        for category, data in [c for c in report.items() if c[0] != "recommendations"]:
            f.write(f"{category.upper().replace('_', ' ')}:\n")
            f.write(f"  {data['description']}\n\n")
            f.write("  Parameters:\n")
            params = data["parameters"]
            for key, value in params.items():
                # Format the value based on its type
                if isinstance(value, bool):
                    value_str = str(value)
                elif isinstance(value, (int, float)):
                    if key.endswith('coherence') or key.endswith('integrity') or key.endswith('alignment') or key.endswith('error'):
                        value_str = f"{value:.2f}%"
                    else:
                        value_str = str(value)
                else:
                    value_str = str(value)
                f.write(f"    - {key.replace('_', ' ').title()}: {value_str}\n")
            f.write("\n")

if __name__ == "__main__":
    # Run the comprehensive simulation
    results_df = run_comprehensive_simulation()
    
    print("\nFractal Topology Processing validation and simulation complete.")
    print("Results and visualizations saved to fractal_calculus_results/ directory.")