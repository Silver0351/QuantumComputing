"""
String Convergence Simulation in Multidimensional Fractal Calculus

This module tests the theory of string convergence division unity in
multidimensional fractal calculus. It simulates how strings converge
in our fractal system and examines whether arithmetic means at
convergence points create dimensionally coherent blending.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import json
import os
import time
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from scipy.stats import pearsonr
from typing import Dict, List, Tuple, Union, Any, Optional

# Import the TeslaNodeNetwork class from our system
from convergent_multidimensional_simulation import TeslaNodeNetwork

# Utility functions that we'll need for our simulation
def generate_dimensional_network(dimensions, connection_density, edge_weight_range):
    """
    Generate a network of dimensional connections with specified density
    
    Args:
        dimensions: Number of dimensions in the network
        connection_density: Probability of connection between dimensions
        edge_weight_range: Tuple of (min, max) weights for connections
        
    Returns:
        Matrix representing connection strengths between dimensions
    """
    network = np.zeros((dimensions, dimensions))
    
    for i in range(dimensions):
        for j in range(i+1, dimensions):
            if np.random.random() < connection_density:
                weight = edge_weight_range[0] + np.random.random() * (edge_weight_range[1] - edge_weight_range[0])
                network[i, j] = weight
                network[j, i] = weight  # Symmetric connections
    
    return network

def compute_node_voltage_distributions(node_network, voltage_levels):
    """
    Compute voltage distributions across nodes in the network
    
    Args:
        node_network: Network of nodes with connections
        voltage_levels: Number of voltage levels to distribute
    
    Returns:
        Array of voltage values for each node
    """
    num_nodes = len(node_network)
    voltages = np.zeros(num_nodes)
    
    # Assign voltages based on network connectivity and digital root properties
    for i in range(num_nodes):
        # Count connections
        connections = sum(1 for j in range(num_nodes) if node_network[i, j] > 0)
        
        # Base voltage on number of connections and position
        base_voltage = (connections / (num_nodes - 1)) * voltage_levels
        
        # Add some variance
        voltages[i] = base_voltage * (0.8 + 0.4 * np.random.random())
        
    return voltages

def calculate_harmonic_resonance(network, frequencies):
    """
    Calculate harmonic resonance between nodes in network
    
    Args:
        network: Connection network between nodes
        frequencies: Natural frequencies of nodes
        
    Returns:
        Matrix of resonance values between nodes
    """
    num_nodes = len(network)
    resonance = np.zeros((num_nodes, num_nodes))
    
    for i in range(num_nodes):
        for j in range(i+1, num_nodes):
            if network[i, j] > 0:
                # Calculate resonance based on frequency ratio
                freq_ratio = min(frequencies[i], frequencies[j]) / max(frequencies[i], frequencies[j])
                
                # Higher resonance when frequencies are in harmonic relationship
                harmonic_factor = 0
                for harmonic in [1.0, 2.0, 3.0, 1/2, 1/3, 2/3, 3/2]:
                    harmonic_factor += np.exp(-5 * abs(freq_ratio - harmonic))
                
                resonance[i, j] = network[i, j] * harmonic_factor
                resonance[j, i] = resonance[i, j]  # Symmetric
    
    return resonance

def compute_fractal_dimension(points, dimensions):
    """
    Estimate fractal dimension of a set of points
    
    Args:
        points: Set of points in n-dimensional space
        dimensions: Number of dimensions
        
    Returns:
        Estimated fractal dimension
    """
    if len(points) < 10:
        # Not enough points for reliable estimate
        return dimensions / 2
    
    # Use box-counting method with multiple scales
    scales = np.logspace(-3, 0, 10)
    counts = []
    
    for scale in scales:
        # Count number of boxes needed at this scale
        # For simplicity, just divide space into a grid with cells of size 'scale'
        scaled_points = points / scale
        grid_points = np.floor(scaled_points).astype(int)
        unique_cells = set(tuple(point) for point in grid_points)
        counts.append(len(unique_cells))
    
    # Fractal dimension is the slope of log(count) vs log(1/scale)
    if any(count == 0 for count in counts):
        return dimensions / 2
    
    log_counts = np.log(counts)
    log_scales = np.log(1/scales)
    
    # Calculate slope using least squares
    slope, _, _, _ = np.linalg.lstsq(log_scales.reshape(-1, 1), log_counts, rcond=None)
    
    return float(slope[0])

# Constants for simulation
MAX_DIMENSIONS = 11  # Up to 11 dimensions to include higher-dimensional effects
BASE_FRACTAL_ITERATIONS = 7  # Standard fractal depth
CONVERGENCE_THRESHOLD = 1e-5  # Threshold for determining convergence
STRING_TENSION_FACTOR = 0.85  # Factor for string tension in the system
HARMONIC_DAMPENING = 0.12  # Dampening factor for harmonic oscillation

class StringConvergenceValidator:
    """Validator for testing string convergence division unity theory"""
    
    def __init__(self, 
                 dimensions: int = 7, 
                 iterations: int = 5,
                 use_arithmetic_mean: bool = True):
        """
        Initialize the validator
        
        Args:
            dimensions: Number of dimensions to simulate
            iterations: Number of iterations for validation
            use_arithmetic_mean: Whether to use arithmetic mean (True) or alternative (False)
        """
        self.dimensions = min(dimensions, MAX_DIMENSIONS)
        self.iterations = iterations
        self.use_arithmetic_mean = use_arithmetic_mean
        self.results = {
            "stability_scores": [],
            "coherence_metrics": [],
            "dimensional_symmetry": [],
            "harmonic_resonance": [],
            "recursive_consistency": []
        }
        self.dimensional_network = None
        self.convergence_points = []
        
    def generate_string_network(self) -> np.ndarray:
        """
        Generate a network of dimensional strings with varying tensions
        
        Returns:
            Network matrix representing string connections and tensions
        """
        # Create a base dimensional network using system's generator
        base_network = generate_dimensional_network(
            dimensions=self.dimensions,
            connection_density=0.75,
            edge_weight_range=(0.2, 0.9)
        )
        
        # Enhance with string properties
        string_network = np.zeros((self.dimensions, self.dimensions, 3))
        
        # First two dimensions are connection strengths from base network
        string_network[:,:,0] = base_network
        
        # Add string tension as an additional property
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                if base_network[i,j] > 0:
                    # Assign string tension based on connection strength and factor
                    string_network[i,j,1] = base_network[i,j] * STRING_TENSION_FACTOR
                    
                    # Assign harmonic frequency for string oscillation
                    base_freq = 1.0 / (i+1 + j+1)  # Harmonic relationship
                    string_network[i,j,2] = base_freq * (1 + 0.1 * np.random.random())
        
        self.dimensional_network = string_network
        return string_network
    
    def identify_convergence_points(self) -> List[Tuple[int, int, np.ndarray]]:
        """
        Identify convergence points in the string network
        
        Returns:
            List of tuples (dim1, dim2, properties) representing convergence points
        """
        if self.dimensional_network is None:
            self.generate_string_network()
            
        convergence_points = []
        
        # Find points where multiple dimensions converge with high connectivity
        for i in range(self.dimensions):
            # Find dimensions that connect strongly to dimension i
            connected_dims = []
            for j in range(self.dimensions):
                if i != j and self.dimensional_network[i,j,0] > 0.6:
                    connected_dims.append(j)
            
            # Check if we have potential convergence between pairs of dimensions
            for idx1, j in enumerate(connected_dims):
                for idx2, k in enumerate(connected_dims[idx1+1:], idx1+1):
                    # Check if these dimensions also connect to each other
                    if self.dimensional_network[j,k,0] > 0.5:
                        # We have a triangular connectivity pattern - likely convergence point
                        properties = np.zeros(3)
                        properties[0] = (self.dimensional_network[i,j,0] + 
                                        self.dimensional_network[i,k,0] + 
                                        self.dimensional_network[j,k,0]) / 3  # Average connection strength
                        
                        properties[1] = (self.dimensional_network[i,j,1] + 
                                        self.dimensional_network[i,k,1] + 
                                        self.dimensional_network[j,k,1]) / 3  # Average string tension
                        
                        properties[2] = (self.dimensional_network[i,j,2] + 
                                        self.dimensional_network[i,k,2] + 
                                        self.dimensional_network[j,k,2]) / 3  # Average harmonic frequency
                        
                        convergence_points.append((i, j, k, properties))
        
        self.convergence_points = convergence_points
        return convergence_points
    
    def simulate_string_convergence(self, 
                                    time_steps: int = 100, 
                                    perturbation: float = 0.1) -> Dict[str, np.ndarray]:
        """
        Simulate string convergence over time with small perturbations
        
        Args:
            time_steps: Number of time steps to simulate
            perturbation: Size of perturbation to apply
            
        Returns:
            Dictionary with simulation results
        """
        if not self.convergence_points:
            self.identify_convergence_points()
            
        # Results containers
        stability_values = np.zeros((len(self.convergence_points), time_steps))
        coherence_values = np.zeros((len(self.convergence_points), time_steps))
        string_values = np.zeros((len(self.convergence_points), 2, time_steps))
        convergence_values = np.zeros((len(self.convergence_points), time_steps))
        
        # Simulate each convergence point
        for cp_idx, (i, j, k, properties) in enumerate(self.convergence_points):
            # Initial string values with small random values
            string1_val = 0.5 + perturbation * (np.random.random() - 0.5)
            string2_val = 0.5 + perturbation * (np.random.random() - 0.5)
            
            # Record initial values
            string_values[cp_idx, 0, 0] = string1_val
            string_values[cp_idx, 1, 0] = string2_val
            
            # Compute initial convergence value
            if self.use_arithmetic_mean:
                convergence_values[cp_idx, 0] = (string1_val + string2_val) / 2
            else:
                # Alternative: weighted by dimensions
                convergence_values[cp_idx, 0] = (i * string1_val + j * string2_val) / (i + j)
            
            # Simulate over time
            for t in range(1, time_steps):
                # Apply string dynamics with tension and harmonic oscillation
                string1_dynamics = properties[1] * (0.5 - string1_val) + \
                                  properties[2] * np.sin(t * 0.1) * np.exp(-HARMONIC_DAMPENING * t)
                string2_dynamics = properties[1] * (0.5 - string2_val) + \
                                  properties[2] * np.sin(t * 0.1 + np.pi/4) * np.exp(-HARMONIC_DAMPENING * t)
                
                # Update string values with dynamics
                string1_val += 0.1 * string1_dynamics
                string2_val += 0.1 * string2_dynamics
                
                # Record string values
                string_values[cp_idx, 0, t] = string1_val
                string_values[cp_idx, 1, t] = string2_val
                
                # Compute convergence value based on method
                if self.use_arithmetic_mean:
                    convergence_values[cp_idx, t] = (string1_val + string2_val) / 2
                else:
                    # Alternative: weighted by dimensions
                    convergence_values[cp_idx, t] = (i * string1_val + j * string2_val) / (i + j)
                
                # Compute stability metric
                stability_values[cp_idx, t] = 1.0 - min(
                    abs(convergence_values[cp_idx, t] - convergence_values[cp_idx, t-1]) / 0.1,
                    1.0
                )
                
                # Compute coherence metric (how well convergence maintains consistency)
                target = 0.5  # Ideal attractor position
                coherence_values[cp_idx, t] = 1.0 - min(
                    abs(convergence_values[cp_idx, t] - target) / 0.5,
                    1.0
                )
        
        return {
            "stability": stability_values,
            "coherence": coherence_values,
            "string_values": string_values,
            "convergence": convergence_values
        }
    
    def compute_dimensional_symmetry(self, 
                                     simulation_results: Dict[str, np.ndarray]) -> np.ndarray:
        """
        Compute the dimensional symmetry metric for convergence points
        
        Args:
            simulation_results: Results from string convergence simulation
            
        Returns:
            Array of dimensional symmetry scores for each convergence point
        """
        if not self.convergence_points:
            return np.array([])
            
        stability = simulation_results["stability"]
        coherence = simulation_results["coherence"]
        convergence = simulation_results["convergence"]
        
        # Last 20% of time steps represent steady state
        steady_state_idx = int(0.8 * stability.shape[1])
        
        symmetry_scores = np.zeros(len(self.convergence_points))
        
        for cp_idx, (i, j, k, properties) in enumerate(self.convergence_points):
            # Average stability and coherence in steady state
            avg_stability = np.mean(stability[cp_idx, steady_state_idx:])
            avg_coherence = np.mean(coherence[cp_idx, steady_state_idx:])
            
            # Measure steadiness of convergence in steady state
            conv_variance = np.var(convergence[cp_idx, steady_state_idx:])
            steadiness = 1.0 - min(conv_variance / 0.01, 1.0)
            
            # Combined symmetry score weighted by dimensional properties
            symmetry_scores[cp_idx] = (
                0.4 * avg_stability + 
                0.4 * avg_coherence + 
                0.2 * steadiness
            )
        
        return symmetry_scores
    
    def analyze_harmonic_resonance(self, 
                                   simulation_results: Dict[str, np.ndarray]) -> np.ndarray:
        """
        Analyze the harmonic resonance characteristics of convergence points
        
        Args:
            simulation_results: Results from string convergence simulation
            
        Returns:
            Array of harmonic resonance scores for each convergence point
        """
        if not self.convergence_points:
            return np.array([])
            
        string_values = simulation_results["string_values"]
        convergence = simulation_results["convergence"]
        
        # Compute frequency domain characteristics
        harmonic_scores = np.zeros(len(self.convergence_points))
        
        for cp_idx, (i, j, k, properties) in enumerate(self.convergence_points):
            # Get string values and convergence for this point
            string1 = string_values[cp_idx, 0, :]
            string2 = string_values[cp_idx, 1, :]
            conv = convergence[cp_idx, :]
            
            # Compute Fourier transforms (ignore initial transients)
            start_idx = int(0.2 * len(string1))
            string1_fft = np.abs(np.fft.fft(string1[start_idx:]))
            string2_fft = np.abs(np.fft.fft(string2[start_idx:]))
            conv_fft = np.abs(np.fft.fft(conv[start_idx:]))
            
            # Normalize and take first half (due to symmetry)
            half_len = len(string1_fft) // 2
            string1_fft = string1_fft[:half_len] / np.max(string1_fft[:half_len])
            string2_fft = string2_fft[:half_len] / np.max(string2_fft[:half_len])
            conv_fft = conv_fft[:half_len] / np.max(conv_fft[:half_len])
            
            # Check if convergence harmonics align with string harmonics
            # True harmonic resonance would show peaks at similar frequencies
            harmonic_alignment = 0.0
            for freq_idx in range(1, min(10, half_len)):  # Check first few harmonics
                # Find peaks near this frequency
                s1_peak = np.max(string1_fft[max(0, freq_idx-1):min(half_len, freq_idx+2)])
                s2_peak = np.max(string2_fft[max(0, freq_idx-1):min(half_len, freq_idx+2)])
                conv_peak = np.max(conv_fft[max(0, freq_idx-1):min(half_len, freq_idx+2)])
                
                # Ideal harmonic: convergence peak is average of string peaks
                ideal_peak = (s1_peak + s2_peak) / 2
                peak_error = abs(conv_peak - ideal_peak) / max(0.01, ideal_peak)
                peak_score = 1.0 - min(peak_error, 1.0)
                
                # Higher weight for fundamental frequencies, less for higher harmonics
                harmonic_alignment += peak_score * (1.0 / freq_idx)
            
            # Normalize the score
            harmonic_scores[cp_idx] = min(harmonic_alignment / 3.0, 1.0)
        
        return harmonic_scores
    
    def evaluate_recursive_consistency(self, 
                                       simulation_results: Dict[str, np.ndarray]) -> np.ndarray:
        """
        Evaluate the recursive consistency of the convergence method
        
        Args:
            simulation_results: Results from string convergence simulation
            
        Returns:
            Array of recursive consistency scores for each convergence point
        """
        if not self.convergence_points or len(self.convergence_points) < 2:
            return np.array([])
        
        convergence = simulation_results["convergence"]
        
        # Last 30% of time steps represent steady state
        steady_state_idx = int(0.7 * convergence.shape[1])
        
        # Compute steady state convergence values
        steady_convergence = np.mean(convergence[:, steady_state_idx:], axis=1)
        
        # For each pair of convergence points, simulate higher-order convergence
        consistency_scores = np.zeros(len(self.convergence_points))
        
        for i in range(len(self.convergence_points)):
            meta_convergence_errors = []
            
            # Pair this convergence point with each other point
            for j in range(len(self.convergence_points)):
                if i != j:
                    # Get steady state values
                    val_i = steady_convergence[i]
                    val_j = steady_convergence[j]
                    
                    # Compute meta-convergence using same method
                    if self.use_arithmetic_mean:
                        meta_conv = (val_i + val_j) / 2
                    else:
                        # Alternative method
                        i_dim = sum(self.convergence_points[i][:3]) / 3  # Avg dimension
                        j_dim = sum(self.convergence_points[j][:3]) / 3  # Avg dimension
                        meta_conv = (i_dim * val_i + j_dim * val_j) / (i_dim + j_dim)
                    
                    # Expected meta-convergence for perfect recursion would be 0.5
                    meta_error = abs(meta_conv - 0.5) / 0.5
                    meta_convergence_errors.append(meta_error)
            
            # Average error across all pairings
            if meta_convergence_errors:
                avg_error = sum(meta_convergence_errors) / len(meta_convergence_errors)
                consistency_scores[i] = 1.0 - min(avg_error, 1.0)
            else:
                consistency_scores[i] = 0.0
        
        return consistency_scores
    
    def run_validation(self) -> Dict[str, Any]:
        """
        Run a full validation of the string convergence division unity theory
        
        Returns:
            Dictionary with validation results
        """
        iteration_results = []
        
        for iteration in range(self.iterations):
            # Generate new network for each iteration
            self.generate_string_network()
            self.identify_convergence_points()
            
            # Skip iteration if no convergence points found
            if not self.convergence_points:
                continue
                
            # Run simulation
            simulation_results = self.simulate_string_convergence()
            
            # Compute metrics
            stability = np.mean(simulation_results["stability"][:, -20:], axis=1)  # Last 20 timesteps
            coherence = np.mean(simulation_results["coherence"][:, -20:], axis=1)
            symmetry = self.compute_dimensional_symmetry(simulation_results)
            resonance = self.analyze_harmonic_resonance(simulation_results)
            consistency = self.evaluate_recursive_consistency(simulation_results)
            
            # Store results for this iteration
            iteration_results.append({
                "iteration": iteration,
                "num_convergence_points": len(self.convergence_points),
                "stability": stability.tolist(),
                "coherence": coherence.tolist(),
                "dimensional_symmetry": symmetry.tolist(),
                "harmonic_resonance": resonance.tolist(),
                "recursive_consistency": consistency.tolist(),
                "avg_stability": float(np.mean(stability)),
                "avg_coherence": float(np.mean(coherence)),
                "avg_symmetry": float(np.mean(symmetry)),
                "avg_resonance": float(np.mean(resonance)),
                "avg_consistency": float(np.mean(consistency))
            })
            
            # Track overall results
            self.results["stability_scores"].append(float(np.mean(stability)))
            self.results["coherence_metrics"].append(float(np.mean(coherence)))
            self.results["dimensional_symmetry"].append(float(np.mean(symmetry)))
            self.results["harmonic_resonance"].append(float(np.mean(resonance)))
            self.results["recursive_consistency"].append(float(np.mean(consistency)))
        
        # Compile final results
        final_results = {
            "method": "arithmetic_mean" if self.use_arithmetic_mean else "alternative",
            "dimensions": self.dimensions,
            "iterations": self.iterations,
            "avg_stability": float(np.mean(self.results["stability_scores"])),
            "avg_coherence": float(np.mean(self.results["coherence_metrics"])),
            "avg_symmetry": float(np.mean(self.results["dimensional_symmetry"])),
            "avg_resonance": float(np.mean(self.results["harmonic_resonance"])),
            "avg_consistency": float(np.mean(self.results["recursive_consistency"])),
            "overall_score": float(np.mean([
                np.mean(self.results["stability_scores"]),
                np.mean(self.results["coherence_metrics"]),
                np.mean(self.results["dimensional_symmetry"]),
                np.mean(self.results["harmonic_resonance"]),
                np.mean(self.results["recursive_consistency"])
            ])),
            "iteration_details": iteration_results
        }
        
        return final_results

    def visualize_results(self, results: Dict[str, Any]):
        """
        Create visualization for validation results
        
        Args:
            results: Dictionary with validation results
        """
        if not results["iteration_details"]:
            print("No valid iterations to visualize")
            return
            
        # Extract key metrics
        metrics = ["avg_stability", "avg_coherence", "avg_symmetry", 
                  "avg_resonance", "avg_consistency"]
        values = [results[m] for m in metrics]
        
        # Create radar chart
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=values + [values[0]],  # Close the loop
            theta=metrics + [metrics[0]],  # Close the loop
            fill='toself',
            name=f"Method: {results['method']}"
        ))
        
        fig.update_layout(
            title=f"String Convergence Validation Results ({results['method']})",
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 1]
                )
            ),
            showlegend=True
        )
        
        # Save the figure
        if not os.path.exists("./fractal_calculus_results"):
            os.makedirs("./fractal_calculus_results")
            
        timestamp = int(time.time())
        fig.write_html(f"./fractal_calculus_results/string_convergence_{results['method']}_{timestamp}.html")
        
        # Also create a bar chart comparing the metrics
        bar_fig = go.Figure()
        
        bar_fig.add_trace(go.Bar(
            x=metrics,
            y=values,
            marker_color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd'],
            text=[f"{v:.2f}" for v in values],
            textposition='auto'
        ))
        
        bar_fig.update_layout(
            title=f"String Convergence Metrics ({results['method']})",
            xaxis_title="Metric",
            yaxis_title="Score (0-1)",
            yaxis=dict(range=[0, 1])
        )
        
        bar_fig.write_html(f"./fractal_calculus_results/string_convergence_bar_{results['method']}_{timestamp}.html")
        
        return fig, bar_fig

def compare_methods():
    """
    Compare arithmetic mean method with alternative approaches
    
    Returns:
        Comparison results and visualizations
    """
    # Run validation with arithmetic mean method
    print("Running validation with arithmetic mean method...")
    validator_mean = StringConvergenceValidator(
        dimensions=7,
        iterations=5,
        use_arithmetic_mean=True
    )
    results_mean = validator_mean.run_validation()
    
    # Run validation with alternative method
    print("Running validation with alternative method...")
    validator_alt = StringConvergenceValidator(
        dimensions=7,
        iterations=5,
        use_arithmetic_mean=False
    )
    results_alt = results_alt = validator_alt.run_validation()
    
    # Create comparison visualization
    metrics = ["avg_stability", "avg_coherence", "avg_symmetry", 
              "avg_resonance", "avg_consistency", "overall_score"]
    
    # Prepare data for bar chart
    method_names = ["Arithmetic Mean", "Alternative"]
    metric_values = {}
    
    for metric in metrics:
        metric_values[metric] = [results_mean[metric], results_alt[metric]]
    
    # Create comparison bar chart
    fig = go.Figure()
    
    # Add one trace per metric
    for i, metric in enumerate(metrics):
        fig.add_trace(go.Bar(
            x=method_names,
            y=metric_values[metric],
            name=metric,
            marker_color=px.colors.qualitative.Plotly[i % len(px.colors.qualitative.Plotly)]
        ))
    
    fig.update_layout(
        title="Comparison of String Convergence Methods",
        xaxis_title="Method",
        yaxis_title="Score (0-1)",
        yaxis=dict(range=[0, 1]),
        barmode='group'
    )
    
    # Save the figure
    if not os.path.exists("./fractal_calculus_results"):
        os.makedirs("./fractal_calculus_results")
        
    timestamp = int(time.time())
    fig.write_html(f"./fractal_calculus_results/string_convergence_comparison_{timestamp}.html")
    
    # Save raw data as JSON
    comparison_data = {
        "arithmetic_mean": results_mean,
        "alternative": results_alt,
        "comparison_metrics": {
            metric: {
                "arithmetic_mean": results_mean[metric],
                "alternative": results_alt[metric],
                "difference": results_mean[metric] - results_alt[metric],
                "percent_difference": (
                    (results_mean[metric] - results_alt[metric]) / 
                    max(0.001, results_alt[metric]) * 100
                )
            }
            for metric in metrics
        }
    }
    
    with open(f"./fractal_calculus_results/string_convergence_comparison_{timestamp}.json", "w") as f:
        json.dump(comparison_data, f, indent=2)
    
    return comparison_data, fig

def run_simulation():
    """
    Run a full simulation to test string convergence theory
    
    Returns:
        Simulation results
    """
    print("Starting string convergence simulation...")
    
    # Compare methods
    comparison_data, comparison_fig = compare_methods()
    
    # Run extended validation with best method
    if comparison_data["comparison_metrics"]["overall_score"]["arithmetic_mean"] >= \
       comparison_data["comparison_metrics"]["overall_score"]["alternative"]:
        print("Arithmetic mean performs better, running extended validation...")
        use_arithmetic_mean = True
    else:
        print("Alternative method performs better, running extended validation...")
        use_arithmetic_mean = False
    
    # Run extended validation with more dimensions and iterations
    extended_validator = StringConvergenceValidator(
        dimensions=9,  # More dimensions
        iterations=7,  # More iterations
        use_arithmetic_mean=use_arithmetic_mean
    )
    
    extended_results = extended_validator.run_validation()
    extended_validator.visualize_results(extended_results)
    
    # Save overall analysis
    overall_analysis = {
        "comparison": comparison_data,
        "extended_validation": extended_results,
        "conclusion": {
            "best_method": "arithmetic_mean" if use_arithmetic_mean else "alternative",
            "performance_score": extended_results["overall_score"],
            "validity": "high" if extended_results["overall_score"] > 0.7 else 
                        "medium" if extended_results["overall_score"] > 0.5 else "low",
            "recommendation": (
                "Implement string convergence division unity" 
                if extended_results["overall_score"] > 0.7 else
                "Consider implementing with modifications"
                if extended_results["overall_score"] > 0.5 else
                "Theory requires refinement before implementation"
            )
        }
    }
    
    timestamp = int(time.time())
    with open(f"./fractal_calculus_results/string_convergence_analysis_{timestamp}.json", "w") as f:
        json.dump(overall_analysis, f, indent=2)
        
    print(f"Simulation complete. Results saved to fractal_calculus_results/string_convergence_analysis_{timestamp}.json")
    
    return overall_analysis

if __name__ == "__main__":
    analysis = run_simulation()
    print("\nString Convergence Division Unity Analysis:")
    print(f"Best method: {analysis['conclusion']['best_method']}")
    print(f"Overall performance score: {analysis['conclusion']['performance_score']:.4f}")
    print(f"Validity assessment: {analysis['conclusion']['validity']}")
    print(f"Recommendation: {analysis['conclusion']['recommendation']}")