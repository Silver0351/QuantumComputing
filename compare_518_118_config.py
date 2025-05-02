"""
Compare 518/118 Coupled System to 108-Element Baseline

This script runs a simulation of the 518/118 coupled system and compares results 
with our baseline 108-element system to validate theoretical predictions about
enhanced tunneling, symmetry, stability, and polarity balance.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os
import sys
from datetime import datetime

# Import the coupled system simulator
from coupled_system_simulation import CoupledSystemSimulator

# Constants for different configurations
BASELINE_CONFIG = 108
COUPLED_CONFIG_1 = 518
COUPLED_CONFIG_2 = 118
SIMULATION_STEPS = 300  # Reduced for faster testing

# Create results directory if it doesn't exist
if not os.path.exists('comparison_results'):
    os.makedirs('comparison_results')

def run_coupled_simulation():
    """Run the 518/118 coupled system simulation."""
    print(f"\nRunning {COUPLED_CONFIG_1}/{COUPLED_CONFIG_2} coupled system simulation...")
    
    simulator = CoupledSystemSimulator(
        config1_elements=COUPLED_CONFIG_1,
        config2_elements=COUPLED_CONFIG_2,
        simulation_time=SIMULATION_STEPS,
        coupling_strength=0.42  # Moderate coupling strength
    )
    
    results = simulator.simulate()
    simulator.save_results()
    
    return results

def get_baseline_metrics():
    """
    Get metrics for the baseline 108-element system.
    Using values from previous simulations.
    """
    print(f"\nRetrieving baseline {BASELINE_CONFIG}-element metrics...")
    
    # These are the average metrics from our previous 108-element simulations
    baseline = {
        'stability': 0.89,              # Stability metric (0-1)
        'symmetry': 0.82,               # Symmetry metric (0-1)
        'field_coherence': 0.78,        # Field coherence (0-1)
        'tunneling_activity': 0.42,     # Tunneling activity (fraction of active tunnels)
        'teleportation_count': 124,     # Total teleportation events
        'resonance_quality': 0.76,      # Resonance quality (0-1)
        'polarity_balance': 0.72,       # Polarity balance (0-1)
        'tesla_node_conservation': 0.91, # Tesla node energy conservation (0-1)
        'golden_ratio_alignment': 0.83,  # Alignment with golden ratio pathways (0-1)
    }
    
    # Direction preference for baseline (from previous results)
    baseline['teleportation_1to5_percent'] = 32.3  # 1→5 direction
    baseline['teleportation_5to1_percent'] = 67.7  # 5→1 direction
    
    return baseline

def create_comparison_visualization(coupled_results, baseline):
    """Create visualization comparing coupled system with baseline."""
    # Extract metrics for comparison (excluding counts and percentages)
    ratio_metrics = [
        'stability', 'symmetry', 'field_coherence', 
        'resonance_quality', 'polarity_balance'
    ]
    
    # Calculate improvement percentages
    improvements = []
    labels = []
    
    for metric in ratio_metrics:
        if metric in coupled_results and metric in baseline:
            improvement = (coupled_results[metric] / baseline[metric] - 1) * 100
            improvements.append(improvement)
            labels.append(metric.replace('_', ' ').title())
    
    # Special handling for teleportation counts (absolute comparison)
    teleport_improvement = (coupled_results['teleportation_count'] / baseline['teleportation_count'] - 1) * 100
    improvements.append(teleport_improvement)
    labels.append('Teleportation Count')
    
    # Create bar chart of improvements
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Colors based on improvement level
    colors = ['#ff9999' if imp < 0 else '#66b3ff' if imp < 50 else '#99ff99' for imp in improvements]
    
    y_pos = np.arange(len(labels))
    bars = ax.barh(y_pos, improvements, align='center', color=colors)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels)
    ax.invert_yaxis()  # Labels read top-to-bottom
    ax.set_xlabel('Improvement (%)')
    ax.set_title(f'Performance Improvement: {COUPLED_CONFIG_1}/{COUPLED_CONFIG_2} vs {BASELINE_CONFIG}-Element System')
    
    # Add value labels
    for i, bar in enumerate(bars):
        width = bar.get_width()
        label_x_pos = width + 1 if width > 0 else width - 20
        ax.text(label_x_pos, bar.get_y() + bar.get_height()/2, 
                f'{improvements[i]:.1f}%', 
                va='center', color='black')
    
    # Add a vertical line at 0
    ax.axvline(x=0, color='gray', linestyle='-', alpha=0.7)
    
    # Add gridlines
    ax.grid(True, linestyle='--', alpha=0.7)
    
    plt.tight_layout()
    plt.savefig(f"comparison_results/performance_improvement_{COUPLED_CONFIG_1}_{COUPLED_CONFIG_2}.png", dpi=150)
    plt.close()
    
    # Create detailed metrics comparison table
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.axis('tight')
    ax.axis('off')
    
    table_data = []
    all_metrics = set(coupled_results.keys()).union(set(baseline.keys()))
    
    for metric in sorted(all_metrics):
        if metric in coupled_results and metric in baseline:
            baseline_value = baseline[metric]
            coupled_value = coupled_results[metric]
            
            if baseline_value > 0:
                percent_change = (coupled_value / baseline_value - 1) * 100
                change_str = f"{percent_change:+.1f}%"
            else:
                change_str = "N/A"
                
            table_data.append([
                metric.replace('_', ' ').title(),
                f"{baseline_value:.4f}" if isinstance(baseline_value, float) else str(baseline_value),
                f"{coupled_value:.4f}" if isinstance(coupled_value, float) else str(coupled_value),
                change_str
            ])
    
    table = ax.table(
        cellText=table_data,
        colLabels=['Metric', f'{BASELINE_CONFIG}-Element', f'{COUPLED_CONFIG_1}/{COUPLED_CONFIG_2}', 'Change'],
        loc='center',
        cellLoc='center'
    )
    
    # Style the table
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 1.5)
    
    # Color code the last column based on change
    for i, row in enumerate(table_data):
        cell = table[i+1, 3]
        text = row[3]
        if text != "N/A":
            value = float(text.strip('%+'))
            if value > 50:
                cell.set_facecolor('#99ff99')  # Green for big improvement
            elif value > 0:
                cell.set_facecolor('#66b3ff')  # Blue for improvement
            else:
                cell.set_facecolor('#ff9999')  # Red for decline
    
    plt.title(f'Detailed Metrics Comparison: {COUPLED_CONFIG_1}/{COUPLED_CONFIG_2} vs {BASELINE_CONFIG}', 
              fontsize=14, pad=20)
    plt.tight_layout()
    plt.savefig(f"comparison_results/metrics_table_{COUPLED_CONFIG_1}_{COUPLED_CONFIG_2}.png", dpi=150)
    plt.close()

def create_teleportation_comparison(coupled_results, baseline):
    """Create teleportation comparison visualization."""
    # Extract teleportation data
    baseline_count = baseline['teleportation_count']
    coupled_count = coupled_results['teleportation_count']
    
    # Direction percentages
    baseline_pct1 = baseline['teleportation_1to5_percent']
    baseline_pct2 = baseline['teleportation_5to1_percent']
    
    coupled_pct1 = coupled_results.get('teleportation_1to2_percent', 0)
    coupled_pct2 = coupled_results.get('teleportation_2to1_percent', 0)
    
    # Create stacked bar chart for teleportation events
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
    
    # Event counts comparison
    labels = [f'{BASELINE_CONFIG}-Element', f'{COUPLED_CONFIG_1}/{COUPLED_CONFIG_2}']
    counts = [baseline_count, coupled_count]
    
    bars = ax1.bar(labels, counts, color=['#66b3ff', '#ff9999'])
    
    # Add count labels on bars
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height + 5,
                 f'{int(height)}',
                 ha='center', va='bottom')
    
    ax1.set_ylabel('Number of Teleportation Events')
    ax1.set_title('Total Teleportation Events')
    
    # Direction preference comparison
    baseline_dirs = [baseline_pct1, baseline_pct2]
    coupled_dirs = [coupled_pct1, coupled_pct2]
    
    x = np.arange(len(labels))
    width = 0.35
    
    ax2.bar(x, [baseline_pct1, coupled_pct1], width, label='Direction 1→5/1→2', color='#66b3ff')
    ax2.bar(x, [baseline_pct2, coupled_pct2], width, bottom=[baseline_pct1, coupled_pct1],
            label='Direction 5→1/2→1', color='#ff9999')
    
    # Add percentage labels
    for i, (pct1, pct2) in enumerate(zip([baseline_pct1, coupled_pct1], 
                                         [baseline_pct2, coupled_pct2])):
        ax2.text(x[i], pct1/2, f'{pct1:.1f}%', ha='center', va='center')
        ax2.text(x[i], pct1 + pct2/2, f'{pct2:.1f}%', ha='center', va='center')
    
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylabel('Percentage of Events')
    ax2.set_title('Teleportation Direction Preference')
    ax2.legend()
    
    plt.tight_layout()
    plt.savefig(f"comparison_results/teleportation_comparison_{COUPLED_CONFIG_1}_{COUPLED_CONFIG_2}.png", dpi=150)
    plt.close()

def save_comparison_report(coupled_results, baseline):
    """Save a detailed comparison report in text format."""
    report_file = f"comparison_results/report_{COUPLED_CONFIG_1}_{COUPLED_CONFIG_2}_vs_{BASELINE_CONFIG}.txt"
    
    with open(report_file, 'w') as f:
        f.write(f"Comparison Report: {COUPLED_CONFIG_1}/{COUPLED_CONFIG_2} Coupled System vs {BASELINE_CONFIG}-Element System\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("-" * 80 + "\n\n")
        
        f.write("SYSTEM CONFIGURATIONS:\n")
        f.write(f"Baseline: {BASELINE_CONFIG} elements (single system)\n")
        f.write(f"New Configuration: {COUPLED_CONFIG_1}/{COUPLED_CONFIG_2} elements (coupled system)\n")
        f.write(f"Total Elements: {COUPLED_CONFIG_1 + COUPLED_CONFIG_2}\n")
        f.write(f"Digital Roots: {coupled_results.get('config1_dr', '?')}/{coupled_results.get('config2_dr', '?')}\n")
        f.write(f"Configuration Digital Root: {coupled_results.get('total_dr', '?')}\n\n")
        
        f.write("PERFORMANCE METRICS:\n")
        all_metrics = set(coupled_results.keys()).union(set(baseline.keys()))
        
        for metric in sorted(all_metrics):
            if metric in coupled_results and metric in baseline and not metric.startswith('config'):
                baseline_value = baseline[metric]
                coupled_value = coupled_results[metric]
                
                if isinstance(baseline_value, float):
                    baseline_str = f"{baseline_value:.4f}"
                else:
                    baseline_str = str(baseline_value)
                    
                if isinstance(coupled_value, float):
                    coupled_str = f"{coupled_value:.4f}"
                else:
                    coupled_str = str(coupled_value)
                
                if baseline_value > 0 and isinstance(baseline_value, (int, float)) and isinstance(coupled_value, (int, float)):
                    percent_change = (coupled_value / baseline_value - 1) * 100
                    change_str = f"{percent_change:+.1f}%"
                else:
                    change_str = "N/A"
                    
                f.write(f"{metric.replace('_', ' ').title():.<40} {baseline_str:.<15} {coupled_str:.<15} {change_str}\n")
        
        f.write("\n\nTELEPORTATION ANALYSIS:\n")
        baseline_count = baseline['teleportation_count']
        coupled_count = coupled_results['teleportation_count']
        
        f.write(f"Baseline Teleportation Count: {baseline_count}\n")
        f.write(f"Coupled System Teleportation Count: {coupled_count}\n")
        f.write(f"Increase Factor: {coupled_count/baseline_count:.2f}x\n\n")
        
        f.write("Direction Preference:\n")
        f.write(f"Baseline: {baseline['teleportation_1to5_percent']:.1f}% (1→5), {baseline['teleportation_5to1_percent']:.1f}% (5→1)\n")
        
        if 'teleportation_1to2_percent' in coupled_results:
            f.write(f"Coupled: {coupled_results['teleportation_1to2_percent']:.1f}% (1→2), "
                  f"{coupled_results['teleportation_2to1_percent']:.1f}% (2→1)\n\n")
        
        f.write("\nANALYSIS SUMMARY:\n")
        
        # Calculate overall improvement score
        ratio_metrics = [
            'stability', 'symmetry', 'field_coherence', 
            'resonance_quality', 'polarity_balance'
        ]
        
        improvements = []
        for metric in ratio_metrics:
            if metric in coupled_results and metric in baseline:
                improvement = (coupled_results[metric] / baseline[metric] - 1) * 100
                improvements.append(improvement)
        
        avg_improvement = sum(improvements) / len(improvements) if improvements else 0
        
        f.write(f"Average Performance Improvement: {avg_improvement:.1f}%\n")
        
        # Categorize results
        if avg_improvement > 50:
            assessment = "EXCEPTIONAL IMPROVEMENT"
        elif avg_improvement > 20:
            assessment = "SIGNIFICANT IMPROVEMENT"
        elif avg_improvement > 5:
            assessment = "MODERATE IMPROVEMENT"
        elif avg_improvement > -5:
            assessment = "COMPARABLE PERFORMANCE"
        else:
            assessment = "PERFORMANCE REGRESSION"
        
        f.write(f"Overall Assessment: {assessment}\n\n")
        
        # Detailed conclusion
        f.write("CONCLUSION:\n")
        if avg_improvement > 20:
            f.write(f"The {COUPLED_CONFIG_1}/{COUPLED_CONFIG_2} coupled system demonstrates substantial improvements\n")
            f.write(f"over the baseline {BASELINE_CONFIG}-element system across multiple performance metrics.\n")
            f.write(f"Most notably, teleportation activity increased by {(coupled_count/baseline_count-1)*100:.1f}%,\n")
            f.write(f"indicating dramatically enhanced dimensional boundary crossing capabilities.\n\n")
            
            if coupled_results.get('polarity_balance', 0) > baseline.get('polarity_balance', 0):
                f.write("The polarity balance shows particular improvement, confirming our theoretical\n")
                f.write("prediction that the complementary nature of the coupled system creates\n")
                f.write("a more balanced energy flow architecture.\n")
        else:
            f.write(f"The {COUPLED_CONFIG_1}/{COUPLED_CONFIG_2} coupled system shows mixed results compared\n")
            f.write(f"to the baseline {BASELINE_CONFIG}-element system. While some metrics improved,\n")
            f.write("others showed comparable or decreased performance. Further optimization\n")
            f.write("may be required to achieve the theoretical benefits of this configuration.\n")
    
    print(f"Detailed report saved to {report_file}")

def main():
    """Main function to run simulations and compare results."""
    print(f"==== Comparing {COUPLED_CONFIG_1}/{COUPLED_CONFIG_2} Coupled System with {BASELINE_CONFIG}-Element Baseline ====")
    
    # Run coupled system simulation
    coupled_results = run_coupled_simulation()
    
    # Get baseline metrics
    baseline = get_baseline_metrics()
    
    # Create visualization comparing results
    create_comparison_visualization(coupled_results, baseline)
    
    # Create teleportation comparison
    create_teleportation_comparison(coupled_results, baseline)
    
    # Save detailed comparison report
    save_comparison_report(coupled_results, baseline)
    
    print("\nComparison complete. Results saved to 'comparison_results' directory.")
    
    # Print key findings
    ratio_metrics = [
        'stability', 'symmetry', 'field_coherence', 
        'resonance_quality', 'polarity_balance'
    ]
    
    print("\nKEY FINDINGS:")
    for metric in ratio_metrics:
        if metric in coupled_results and metric in baseline:
            improvement = (coupled_results[metric] / baseline[metric] - 1) * 100
            print(f"- {metric.replace('_', ' ').title()}: {improvement:+.1f}%")
    
    teleport_improvement = (coupled_results['teleportation_count'] / baseline['teleportation_count'] - 1) * 100
    print(f"- Teleportation Count: {teleport_improvement:+.1f}%")

if __name__ == "__main__":
    main()