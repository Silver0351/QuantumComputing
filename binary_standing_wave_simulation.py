"""
Binary Standing Wave Optimization Simulation

This script tests the concept of standing waves represented as binary digital roots
with alignment to vortex mathematics principles through 5 systematic iterations.

Each iteration tests different frequency combinations with progressively more complex 
relationships to validate the theoretical foundations established in our initial analysis.
"""

from typing import Dict, List, Tuple, Any
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from io import BytesIO
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def calculate_digital_root(n: int) -> int:
    """Calculate the digital root of a number by summing digits until a single digit remains."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def binary_digital_root(n: int) -> int:
    """Calculate the digital root of the binary representation of a number."""
    binary = bin(n)[2:]  # Convert to binary and remove '0b' prefix
    binary_sum = sum(int(bit) for bit in binary)
    return calculate_digital_root(binary_sum)

def is_tesla_node(n: int) -> bool:
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return n in [3, 6, 9]

def generate_standing_wave(f1: float, f2: float, f3: float, 
                          time_points: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Generate a standing wave from three component waves with given frequencies.
    
    Args:
        f1, f2, f3: The frequencies of the component waves
        time_points: Array of time points for the simulation
        
    Returns:
        Tuple of (composite_wave, wave1, wave2, wave3)
    """
    amplitude = 1.0
    
    # Generate individual waves
    wave1 = amplitude * np.sin(2 * np.pi * f1 * time_points)
    wave2 = amplitude * np.sin(2 * np.pi * f2 * time_points)
    wave3 = amplitude * np.sin(2 * np.pi * f3 * time_points)
    
    # Generate composite standing wave
    composite_wave = wave1 + wave2 + wave3
    
    return composite_wave, wave1, wave2, wave3

def analyze_frequency_set(f1: float, f2: float, f3: float) -> Dict[str, Any]:
    """
    Analyze a set of three frequencies for their binary digital root properties
    and alignment with vortex mathematics principles.
    
    Args:
        f1, f2, f3: The frequencies to analyze
        
    Returns:
        Dictionary with analysis results
    """
    # Scale frequencies to integers for analysis
    scale_factor = 1000
    int_f1 = int(f1 * scale_factor)
    int_f2 = int(f2 * scale_factor)
    int_f3 = int(f3 * scale_factor)
    
    # Calculate digital roots
    dr_f1 = calculate_digital_root(int_f1)
    dr_f2 = calculate_digital_root(int_f2)
    dr_f3 = calculate_digital_root(int_f3)
    
    # Calculate binary representations
    bin_f1 = bin(int_f1)[2:]
    bin_f2 = bin(int_f2)[2:]
    bin_f3 = bin(int_f3)[2:]
    
    # Calculate binary digital roots
    bin_dr_f1 = binary_digital_root(int_f1)
    bin_dr_f2 = binary_digital_root(int_f2)
    bin_dr_f3 = binary_digital_root(int_f3)
    
    # Check Tesla node alignment
    tesla_nodes_count = sum(1 for dr in [bin_dr_f1, bin_dr_f2, bin_dr_f3] if is_tesla_node(dr))
    
    # Generate standing wave for visualization
    time_points = np.linspace(0, 2, 1000)
    composite_wave, wave1, wave2, wave3 = generate_standing_wave(f1, f2, f3, time_points)
    
    # Analyze wave properties
    wave_amplitude = np.max(np.abs(composite_wave))
    num_nodes = len(np.where(np.diff(np.signbit(composite_wave)))[0])
    
    # Calculate resonance metrics
    freq_ratio_1_2 = f1 / f2 if f2 != 0 else float('inf')
    freq_ratio_2_3 = f2 / f3 if f3 != 0 else float('inf')
    freq_ratio_1_3 = f1 / f3 if f3 != 0 else float('inf')
    
    harmonic_alignment = (
        (abs(freq_ratio_1_2 - round(freq_ratio_1_2)) < 0.01) and
        (abs(freq_ratio_2_3 - round(freq_ratio_2_3)) < 0.01) and
        (abs(freq_ratio_1_3 - round(freq_ratio_1_3)) < 0.01)
    )
    
    # Calculate binary pattern metrics
    binary_pattern_metric = (bin_f1.count('1') + bin_f2.count('1') + bin_f3.count('1')) / (len(bin_f1) + len(bin_f2) + len(bin_f3))
    
    # Calculate vortex alignment
    vortex_alignment_score = tesla_nodes_count / 3.0
    
    # Calculate overall optimization score (custom metric)
    optimization_score = (
        0.3 * vortex_alignment_score +
        0.3 * (1.0 if harmonic_alignment else 0.0) +
        0.2 * binary_pattern_metric +
        0.2 * min(1.0, num_nodes / 20)  # Normalize node count
    )
    
    return {
        'frequencies': (f1, f2, f3),
        'decimal_digital_roots': (dr_f1, dr_f2, dr_f3),
        'binary_representations': (bin_f1, bin_f2, bin_f3),
        'binary_digital_roots': (bin_dr_f1, bin_dr_f2, bin_dr_f3),
        'tesla_nodes_count': tesla_nodes_count,
        'tesla_nodes_percentage': tesla_nodes_count / 3.0 * 100,
        'wave_data': {
            'time_points': time_points,
            'composite_wave': composite_wave,
            'component_waves': (wave1, wave2, wave3),
            'amplitude': wave_amplitude,
            'node_count': num_nodes
        },
        'harmonic_metrics': {
            'frequency_ratios': (freq_ratio_1_2, freq_ratio_2_3, freq_ratio_1_3),
            'harmonic_alignment': harmonic_alignment
        },
        'binary_pattern_metric': binary_pattern_metric,
        'vortex_alignment_score': vortex_alignment_score,
        'optimization_score': optimization_score
    }

def run_systematic_simulation() -> List[Dict[str, Any]]:
    """
    Run a systematic 5-iteration simulation using different frequency sets
    to validate the binary standing wave optimization concept.
    
    Returns:
        List of results for each iteration
    """
    results = []
    
    # Iteration 1: Simple harmonic relationship with one tesla node alignment (3:6:9 ratio)
    # This leverages vortex mathematics principles directly through frequency ratios
    f1, f2, f3 = 3.0, 6.0, 9.0
    results.append(analyze_frequency_set(f1, f2, f3))
    
    # Iteration 2: Fibonacci sequence-based frequencies (3:5:8 ratio)
    # This tests how golden ratio principles interact with binary digital roots
    f1, f2, f3 = 3.0, 5.0, 8.0
    results.append(analyze_frequency_set(f1, f2, f3))
    
    # Iteration 3: Prime number frequencies (3:5:7 ratio)
    # Tests how prime number frequency ratios influence binary standing waves
    f1, f2, f3 = 3.0, 5.0, 7.0
    results.append(analyze_frequency_set(f1, f2, f3))
    
    # Iteration 4: DR9 harmonic frequencies (9:18:27 ratio)
    # Advanced test with all frequencies having a digital root of 9
    f1, f2, f3 = 9.0, 18.0, 27.0
    results.append(analyze_frequency_set(f1, f2, f3))
    
    # Iteration 5: Optimized frequencies (3:9:27 ratio)
    # This uses powers of 3 to maximize binary digital root alignment with tesla nodes
    f1, f2, f3 = 3.0, 9.0, 27.0
    results.append(analyze_frequency_set(f1, f2, f3))
    
    return results

def generate_summary_report(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Generate a summary report from the simulation results.
    
    Args:
        results: List of results from each iteration
        
    Returns:
        Dictionary with summary statistics and analysis
    """
    # Extract key metrics for comparison
    tesla_node_percentages = [result['tesla_nodes_percentage'] for result in results]
    optimization_scores = [result['optimization_score'] for result in results]
    node_counts = [result['wave_data']['node_count'] for result in results]
    binary_metrics = [result['binary_pattern_metric'] for result in results]
    
    # Find best iteration based on optimization score
    best_iteration_idx = np.argmax(optimization_scores)
    best_frequencies = results[best_iteration_idx]['frequencies']
    
    # Calculate overall statistics
    avg_tesla_alignment = np.mean(tesla_node_percentages)
    max_tesla_alignment = np.max(tesla_node_percentages)
    
    # Compare binary digital root patterns
    all_binary_roots = [result['binary_digital_roots'] for result in results]
    
    # Analyze harmonic relationships across iterations
    harmonic_alignments = [result['harmonic_metrics']['harmonic_alignment'] for result in results]
    
    # Analyze wave characteristics
    wave_amplitudes = [result['wave_data']['amplitude'] for result in results]
    
    return {
        'iteration_metrics': {
            'tesla_node_percentages': tesla_node_percentages,
            'optimization_scores': optimization_scores,
            'node_counts': node_counts,
            'binary_metrics': binary_metrics,
            'harmonic_alignments': harmonic_alignments,
            'wave_amplitudes': wave_amplitudes
        },
        'best_iteration': {
            'index': best_iteration_idx,
            'frequencies': best_frequencies,
            'optimization_score': optimization_scores[best_iteration_idx],
            'tesla_alignment': tesla_node_percentages[best_iteration_idx]
        },
        'overall_statistics': {
            'avg_tesla_alignment': avg_tesla_alignment,
            'max_tesla_alignment': max_tesla_alignment,
            'binary_digital_roots': all_binary_roots
        }
    }

def plot_standing_waves(results: List[Dict[str, Any]]) -> Dict[str, go.Figure]:
    """
    Create plotly visualizations for each standing wave iteration.
    
    Args:
        results: List of results from each iteration
        
    Returns:
        Dictionary with plotly figures for each iteration
    """
    figures = {}
    iteration_names = [
        "Iteration 1: Basic Tesla Ratio (3:6:9)",
        "Iteration 2: Fibonacci Sequence (3:5:8)",
        "Iteration 3: Prime Numbers (3:5:7)",
        "Iteration 4: DR9 Harmonics (9:18:27)",
        "Iteration 5: Optimized Powers of 3 (3:9:27)"
    ]
    
    for i, result in enumerate(results):
        # Create figure with secondary y-axis
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        
        # Extract data
        time_points = result['wave_data']['time_points']
        composite_wave = result['wave_data']['composite_wave']
        wave1, wave2, wave3 = result['wave_data']['component_waves']
        
        # Add component waves
        fig.add_trace(
            go.Scatter(x=time_points, y=wave1, name="Wave 1", 
                      line=dict(width=1, color="blue", dash="dash")),
            secondary_y=False
        )
        fig.add_trace(
            go.Scatter(x=time_points, y=wave2, name="Wave 2", 
                      line=dict(width=1, color="green", dash="dash")),
            secondary_y=False
        )
        fig.add_trace(
            go.Scatter(x=time_points, y=wave3, name="Wave 3", 
                      line=dict(width=1, color="red", dash="dash")),
            secondary_y=False
        )
        
        # Add composite wave
        fig.add_trace(
            go.Scatter(x=time_points, y=composite_wave, name="Standing Wave",
                      line=dict(width=2, color="purple")),
            secondary_y=True
        )
        
        # Add binary digital root annotations
        binary_roots = result['binary_digital_roots']
        annotations = []
        for j, br in enumerate(binary_roots):
            color = "red" if is_tesla_node(br) else "blue"
            annotations.append(
                dict(
                    x=0.1 + j*0.2, 
                    y=1.05,
                    xref="paper",
                    yref="paper",
                    text=f"BDR{j+1}: {br}",
                    showarrow=False,
                    font=dict(size=14, color=color)
                )
            )
        
        # Add optimization score annotation
        annotations.append(
            dict(
                x=0.5,
                y=1.12,
                xref="paper",
                yref="paper",
                text=f"Optimization Score: {result['optimization_score']:.2f}",
                showarrow=False,
                font=dict(size=16)
            )
        )
        
        # Update layout
        fig.update_layout(
            title=iteration_names[i],
            xaxis_title="Time",
            yaxis_title="Amplitude (Component Waves)",
            yaxis2_title="Amplitude (Standing Wave)",
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5
            ),
            annotations=annotations,
            height=600
        )
        
        figures[f"iteration_{i+1}"] = fig
    
    # Create comparison figure
    comparison_fig = go.Figure()
    
    for i, result in enumerate(results):
        comparison_fig.add_trace(
            go.Scatter(
                x=result['wave_data']['time_points'],
                y=result['wave_data']['composite_wave'],
                name=iteration_names[i].split(":")[0]
            )
        )
    
    comparison_fig.update_layout(
        title="Comparison of Standing Waves Across Iterations",
        xaxis_title="Time",
        yaxis_title="Amplitude",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.2,
            xanchor="center",
            x=0.5
        ),
        height=600
    )
    
    figures['comparison'] = comparison_fig
    
    return figures

def create_binary_visualization(results: List[Dict[str, Any]]) -> go.Figure:
    """
    Create a visualization of binary representations and their digital roots.
    
    Args:
        results: List of results from each iteration
        
    Returns:
        Plotly figure with binary visualization
    """
    iteration_names = [
        "Tesla (3:6:9)",
        "Fibonacci (3:5:8)",
        "Prime (3:5:7)",
        "DR9 (9:18:27)",
        "Powers of 3 (3:9:27)"
    ]
    
    # Prepare data for visualization
    df_rows = []
    
    for i, result in enumerate(results):
        binary_reps = result['binary_representations']
        binary_drs = result['binary_digital_roots']
        frequencies = result['frequencies']
        
        for j, (bin_rep, bin_dr, freq) in enumerate(zip(binary_reps, binary_drs, frequencies)):
            # Pad all binary representations to the same length
            bin_rep_padded = bin_rep.zfill(16)
            
            for k, bit in enumerate(bin_rep_padded):
                df_rows.append({
                    'Iteration': iteration_names[i],
                    'Frequency': f"F{j+1}: {freq}",
                    'Position': k,
                    'Bit': int(bit),
                    'Binary Digital Root': bin_dr,
                    'Is Tesla Node': is_tesla_node(bin_dr),
                    'Full Binary': bin_rep
                })
    
    # Create dataframe
    df = pd.DataFrame(df_rows)
    
    # Create binary pattern visualization
    fig = px.scatter(
        df,
        x='Position',
        y=['Iteration', 'Frequency'],
        color='Bit',
        size='Bit',
        size_max=10,
        color_discrete_map={0: 'lightgray', 1: 'darkblue'},
        hover_data=['Binary Digital Root', 'Is Tesla Node', 'Full Binary'],
        title="Binary Representations of Frequencies Across Iterations"
    )
    
    # Add binary digital root annotations
    annotations = []
    for i, iter_name in enumerate(iteration_names):
        for j in range(3):
            result = results[i]
            binary_dr = result['binary_digital_roots'][j]
            color = "red" if is_tesla_node(binary_dr) else "blue"
            
            annotations.append(
                dict(
                    x=16.5,
                    y=i*3 + j,
                    text=f"BDR: {binary_dr}",
                    showarrow=False,
                    font=dict(size=12, color=color)
                )
            )
    
    fig.update_layout(
        annotations=annotations,
        height=800,
        showlegend=True,
        xaxis_title="Binary Position (right-to-left)",
        legend_title="Bit Value"
    )
    
    return fig

def run_simulation():
    """Run the full simulation and return all results and visualizations."""
    # Run the systematic simulation
    results = run_systematic_simulation()
    
    # Generate summary report
    summary = generate_summary_report(results)
    
    # Create visualizations
    wave_figures = plot_standing_waves(results)
    binary_figure = create_binary_visualization(results)
    
    return {
        'results': results,
        'summary': summary,
        'wave_figures': wave_figures,
        'binary_figure': binary_figure
    }

if __name__ == "__main__":
    # Run the simulation directly when script is executed
    simulation_results = run_simulation()
    
    # Print some basic info about the results
    best_idx = simulation_results['summary']['best_iteration']['index']
    best_freqs = simulation_results['summary']['best_iteration']['frequencies']
    
    print(f"Simulation complete. Best result is iteration {best_idx + 1} with frequencies {best_freqs}.")