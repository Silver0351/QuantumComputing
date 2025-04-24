"""
Binary Standing Wave Optimization Simulation

This script tests the concept of standing waves represented as binary digital roots
with alignment to vortex mathematics principles through 5 systematic iterations.

Each iteration tests different frequency combinations with progressively more complex 
relationships to validate the theoretical foundations established in our initial analysis.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from typing import List, Dict, Any, Tuple
import plotly.express as px
import plotly.graph_objects as go

def calculate_digital_root(n: int) -> int:
    """Calculate the digital root of a number by summing digits until a single digit remains."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def binary_digital_root(n: int) -> int:
    """Calculate the digital root of the binary representation of a number."""
    binary = bin(n)[2:]  # Convert to binary and remove '0b' prefix
    digit_sum = sum(int(digit) for digit in binary)
    return calculate_digital_root(digit_sum)

def is_tesla_node(n: int) -> bool:
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return calculate_digital_root(n) in [3, 6, 9]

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
    # Create individual waves
    wave1 = np.sin(2 * np.pi * f1 * time_points)
    wave2 = np.sin(2 * np.pi * f2 * time_points)
    wave3 = np.sin(2 * np.pi * f3 * time_points)
    
    # Create composite standing wave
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
    # Calculate binary representations
    binary_f1 = bin(int(f1))[2:]
    binary_f2 = bin(int(f2))[2:]
    binary_f3 = bin(int(f3))[2:]
    
    # Calculate digital roots of the original frequencies
    dr_f1 = calculate_digital_root(int(f1))
    dr_f2 = calculate_digital_root(int(f2))
    dr_f3 = calculate_digital_root(int(f3))
    
    # Calculate digital roots of the binary representations
    binary_dr_f1 = binary_digital_root(int(f1))
    binary_dr_f2 = binary_digital_root(int(f2))
    binary_dr_f3 = binary_digital_root(int(f3))
    
    # Calculate sums for pattern analysis
    decimal_dr_sum = dr_f1 + dr_f2 + dr_f3
    binary_dr_sum = binary_dr_f1 + binary_dr_f2 + binary_dr_f3
    
    # Check Tesla node alignment
    tesla_node_alignment = is_tesla_node(decimal_dr_sum) or is_tesla_node(binary_dr_sum)
    
    # Vortex mathematics alignment score (0-10 scale)
    # Higher score means better alignment with vortex mathematics principles
    vortex_alignment_score = 0
    
    # Check for 3-6-9 pattern in individual digital roots
    if any(dr in [3, 6, 9] for dr in [binary_dr_f1, binary_dr_f2, binary_dr_f3]):
        vortex_alignment_score += 3
    
    # Check if the sum of digital roots aligns with Tesla nodes
    if is_tesla_node(binary_dr_sum):
        vortex_alignment_score += 3
    
    # Check for harmonic relationships between frequencies
    if abs(f2/f1 - round(f2/f1)) < 0.01 and abs(f3/f1 - round(f3/f1)) < 0.01:
        vortex_alignment_score += 2
    
    # Check for digital root preservation across transformations
    if any(dr_f == binary_dr_f for dr_f, binary_dr_f in [
            (dr_f1, binary_dr_f1), (dr_f2, binary_dr_f2), (dr_f3, binary_dr_f3)]):
        vortex_alignment_score += 2
        
    # Generate standing wave for visualization
    time_points = np.linspace(0, 1, 1000)
    composite_wave, wave1, wave2, wave3 = generate_standing_wave(f1, f2, f3, time_points)
    
    # Calculate wave properties
    amplitude = np.max(np.abs(composite_wave))
    energy = np.sum(composite_wave**2)
    node_count = len(np.where(np.diff(np.signbit(np.diff(composite_wave))))[0])
    
    return {
        "frequencies": [f1, f2, f3],
        "binary_representations": [binary_f1, binary_f2, binary_f3],
        "decimal_digital_roots": [dr_f1, dr_f2, dr_f3],
        "binary_digital_roots": [binary_dr_f1, binary_dr_f2, binary_dr_f3],
        "decimal_dr_sum": decimal_dr_sum,
        "binary_dr_sum": binary_dr_sum,
        "tesla_node_alignment": tesla_node_alignment,
        "vortex_alignment_score": vortex_alignment_score,
        "wave_amplitude": amplitude,
        "wave_energy": energy,
        "node_count": node_count,
        "waves": {
            "time": time_points,
            "composite": composite_wave,
            "component1": wave1,
            "component2": wave2,
            "component3": wave3
        }
    }

def run_systematic_simulation() -> List[Dict[str, Any]]:
    """
    Run a systematic 5-iteration simulation using different frequency sets
    to validate the binary standing wave optimization concept.
    
    Returns:
        List of results for each iteration
    """
    results = []
    
    # Iteration 1: Basic harmonic frequencies - multiples of a fundamental
    # f1, f2, f3 = 10, 20, 30
    results.append(analyze_frequency_set(10, 20, 30))
    
    # Iteration 2: Tesla node decimal frequencies
    # f1, f2, f3 = 3, 6, 9
    results.append(analyze_frequency_set(3, 6, 9))
    
    # Iteration 3: Prime number frequencies
    # f1, f2, f3 = 7, 11, 13
    results.append(analyze_frequency_set(7, 11, 13))
    
    # Iteration 4: Fibonacci sequence frequencies
    # f1, f2, f3 = 5, 8, 13
    results.append(analyze_frequency_set(5, 8, 13))
    
    # Iteration 5: Golden ratio related frequencies
    # Golden ratio ≈ 1.618, so we use frequencies with this relationship
    # f1 = 10, f2 = f1 * phi ≈ 16.18, f3 = f2 * phi ≈ 26.18
    results.append(analyze_frequency_set(10, 16, 26))
    
    return results

def generate_summary_report(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Generate a summary report from the simulation results.
    
    Args:
        results: List of results from each iteration
        
    Returns:
        Dictionary with summary statistics and analysis
    """
    # Create a dataframe for easy analysis
    df = pd.DataFrame({
        "Iteration": range(1, len(results) + 1),
        "Frequency Set": [", ".join(map(str, r["frequencies"])) for r in results],
        "Binary DR Sum": [r["binary_dr_sum"] for r in results],
        "Decimal DR Sum": [r["decimal_dr_sum"] for r in results],
        "Tesla Node Alignment": [r["tesla_node_alignment"] for r in results],
        "Vortex Alignment Score": [r["vortex_alignment_score"] for r in results],
        "Wave Energy": [r["wave_energy"] for r in results],
        "Node Count": [r["node_count"] for r in results]
    })
    
    # Calculate correlation between vortex alignment and wave properties
    corr_energy = np.corrcoef(df["Vortex Alignment Score"], df["Wave Energy"])[0, 1]
    corr_nodes = np.corrcoef(df["Vortex Alignment Score"], df["Node Count"])[0, 1]
    
    # Calculate average alignment score for Tesla vs non-Tesla aligned frequencies
    tesla_scores = df[df["Tesla Node Alignment"] == True]["Vortex Alignment Score"].mean()
    non_tesla_scores = df[df["Tesla Node Alignment"] == False]["Vortex Alignment Score"].mean()
    
    # Find the best performing frequency set
    best_idx = df["Vortex Alignment Score"].idxmax()
    best_set = df.loc[best_idx, "Frequency Set"]
    
    # Theoretical validation percentage based on alignment scores
    validation_pct = sum(r["vortex_alignment_score"] for r in results) / (len(results) * 10) * 100
    
    return {
        "data_table": df,
        "correlation_energy_alignment": corr_energy,
        "correlation_nodes_alignment": corr_nodes,
        "tesla_avg_score": tesla_scores,
        "non_tesla_avg_score": non_tesla_scores,
        "best_frequency_set": best_set,
        "theoretical_validation_percentage": validation_pct,
        "detailed_results": results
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
    
    for i, result in enumerate(results):
        # Create figure for the standing wave
        waves = result["waves"]
        time = waves["time"]
        
        # Create figure with subplots
        fig = go.Figure()
        
        # Add composite wave
        fig.add_trace(go.Scatter(
            x=time, 
            y=waves["composite"],
            mode='lines',
            name='Composite Wave',
            line=dict(color='purple', width=2)
        ))
        
        # Add component waves
        fig.add_trace(go.Scatter(
            x=time, 
            y=waves["component1"],
            mode='lines',
            name=f'Component 1 (f={result["frequencies"][0]})',
            line=dict(color='blue', width=1, dash='dash')
        ))
        
        fig.add_trace(go.Scatter(
            x=time, 
            y=waves["component2"],
            mode='lines',
            name=f'Component 2 (f={result["frequencies"][1]})',
            line=dict(color='green', width=1, dash='dash')
        ))
        
        fig.add_trace(go.Scatter(
            x=time, 
            y=waves["component3"],
            mode='lines',
            name=f'Component 3 (f={result["frequencies"][2]})',
            line=dict(color='red', width=1, dash='dash')
        ))
        
        # Update layout
        fig.update_layout(
            title=f'Iteration {i+1}: Standing Wave from Frequencies {result["frequencies"]}',
            xaxis_title='Time',
            yaxis_title='Amplitude',
            legend_title='Waves',
            height=500
        )
        
        figures[f"iteration_{i+1}"] = fig
    
    # Create summary visualization
    summary_fig = go.Figure()
    
    # Plot vortex alignment scores
    summary_fig.add_trace(go.Bar(
        x=[f"Iteration {i+1}" for i in range(len(results))],
        y=[r["vortex_alignment_score"] for r in results],
        name='Vortex Alignment Score',
        marker_color='blue'
    ))
    
    # Plot binary digital root sums
    summary_fig.add_trace(go.Scatter(
        x=[f"Iteration {i+1}" for i in range(len(results))],
        y=[r["binary_dr_sum"] for r in results],
        mode='lines+markers',
        name='Binary DR Sum',
        marker=dict(size=10),
        line=dict(color='red', width=2)
    ))
    
    # Update layout
    summary_fig.update_layout(
        title='Summary of Simulation Iterations',
        xaxis_title='Iteration',
        yaxis_title='Score / Value',
        legend_title='Metrics',
        height=500
    )
    
    figures["summary"] = summary_fig
    
    return figures

def create_binary_visualization(results: List[Dict[str, Any]]) -> go.Figure:
    """
    Create a visualization of binary representations and their digital roots.
    
    Args:
        results: List of results from each iteration
        
    Returns:
        Plotly figure with binary visualization
    """
    # Prepare data for visualization
    iteration_labels = []
    binary_strings = []
    digital_roots = []
    frequencies = []
    
    for i, result in enumerate(results):
        for j, (freq, binary, dr) in enumerate(zip(
            result["frequencies"],
            result["binary_representations"],
            result["binary_digital_roots"]
        )):
            iteration_labels.append(f"Iteration {i+1}")
            frequencies.append(freq)
            binary_strings.append(binary)
            digital_roots.append(dr)
    
    # Create figure
    fig = go.Figure()
    
    # Create a heatmap representation of binary strings
    for i, binary in enumerate(binary_strings):
        for j, bit in enumerate(binary):
            if bit == '1':
                fig.add_trace(go.Scatter(
                    x=[j], 
                    y=[i],
                    mode='markers',
                    marker=dict(
                        size=15,
                        color='black'
                    ),
                    showlegend=False,
                    hoverinfo='text',
                    hovertext=f"Frequency: {frequencies[i]}, Binary: {binary}, Digital Root: {digital_roots[i]}"
                ))
    
    # Add digital root as text on the right
    max_len = max(len(binary) for binary in binary_strings)
    for i, dr in enumerate(digital_roots):
        color = 'red' if dr in [3, 6, 9] else 'black'
        fig.add_trace(go.Scatter(
            x=[max_len + 1], 
            y=[i],
            mode='text',
            text=f"DR: {dr}",
            textfont=dict(
                color=color,
                size=14
            ),
            showlegend=False
        ))
    
    # Add frequency and iteration labels
    for i, (freq, iteration) in enumerate(zip(frequencies, iteration_labels)):
        fig.add_trace(go.Scatter(
            x=[-2], 
            y=[i],
            mode='text',
            text=f"{iteration}, f={freq}",
            textfont=dict(
                size=12
            ),
            showlegend=False
        ))
    
    # Update layout
    fig.update_layout(
        title='Binary Representation of Frequencies and Their Digital Roots',
        xaxis=dict(
            title='Bit Position',
            range=[-3, max_len + 5]
        ),
        yaxis=dict(
            title='Frequency Index',
            range=[-1, len(binary_strings)]
        ),
        height=800,
        width=1000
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
        "results": results,
        "summary": summary,
        "wave_figures": wave_figures,
        "binary_figure": binary_figure
    }

if __name__ == "__main__":
    # This code runs when the script is executed directly
    simulation_results = run_simulation()
    print("Simulation completed successfully.")
    print(f"Theoretical validation: {simulation_results['summary']['theoretical_validation_percentage']:.1f}%")