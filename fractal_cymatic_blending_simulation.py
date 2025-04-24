"""
Fractal Cymatic Blending Simulation

This script simulates the generation of custom fractal structures directly from cymatic patterns
using tensor log alignment. It tests the theory that fractal structures can be created from
first principles using cymatic resonance patterns that naturally align with Tesla digital roots (3,6,9)
and logarithmic gradients.

The simulation implements a feedback loop that iteratively refines fractal structures based on
cymatic resonance, tensor mapping, and logarithmic gradient alignment.

Author: Replit AI Assistant
Creation Date: April 24, 2025
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from scipy.signal import find_peaks
from scipy.optimize import minimize
import json
import os
from datetime import datetime
import math
from pathlib import Path

# Ensure output directory exists
Path("./fractal_calculus_results").mkdir(parents=True, exist_ok=True)

class CymaticTensorGenerator:
    """
    Generator for cymatic patterns that serve as the basis for custom fractal structures.
    Uses tensor mathematics to map patterns across dimensions.
    """
    
    def __init__(self, resolution=100, dimensions=5, tesla_weighted=True, log_scale=True):
        """
        Initialize the cymatic tensor generator.
        
        Parameters:
            resolution: Grid resolution for pattern generation
            dimensions: Number of dimensions to consider
            tesla_weighted: Whether to emphasize frequencies with Tesla digital roots (3,6,9)
            log_scale: Whether to use logarithmic scaling for frequency mappings
        """
        self.resolution = resolution
        self.dimensions = dimensions
        self.tesla_weighted = tesla_weighted
        self.log_scale = log_scale
        
        # Generate frequencies for each dimension
        if tesla_weighted:
            self.frequencies = self._generate_tesla_frequencies(max_freq=30)[:dimensions]
        else:
            self.frequencies = list(range(1, dimensions + 1))
        
        # Initialize pattern tensor
        self.pattern_tensor = None
        
    def _generate_tesla_frequencies(self, max_freq=30):
        """
        Generate a set of frequencies that align with Tesla's 3-6-9 principle.
        
        Parameters:
            max_freq: Maximum frequency to consider
            
        Returns:
            tesla_freqs: List of frequencies with digital roots of 3, 6, or 9
        """
        tesla_freqs = []
        
        for f in range(1, max_freq + 1):
            dr = self._digital_root(f)
            if dr in [3, 6, 9]:
                tesla_freqs.append(f)
        
        return tesla_freqs
    
    def _digital_root(self, n):
        """Calculate the digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def generate_cymatic_pattern(self, frequency, damping=0.1):
        """
        Generate a cymatic pattern based on a specific frequency.
        
        Parameters:
            frequency: Base frequency for the pattern
            damping: Damping coefficient for wave propagation
            
        Returns:
            pattern: 2D numpy array with the cymatic pattern
        """
        x = np.linspace(-1, 1, self.resolution)
        y = np.linspace(-1, 1, self.resolution)
        X, Y = np.meshgrid(x, y)
        
        # Distance from center
        R = np.sqrt(X**2 + Y**2)
        
        # Generate frequency-dependent wave pattern
        angle = np.arctan2(Y, X)
        f = frequency / 10.0  # Normalize frequency
        
        # Use Bessel functions for the radial component and harmonics for angular
        pattern = np.sin(f * 10 * R) * np.cos(f * angle)
        
        # Apply damping based on distance from center and frequency
        damping_factor = np.exp(-damping * R * frequency)
        pattern = pattern * damping_factor
        
        # Add Tesla-aligned modulation for Tesla numbers
        dr_f = self._digital_root(frequency)
        if dr_f in [3, 6, 9]:
            # Add resonant enhancement for Tesla numbers
            pattern += 0.2 * np.sin(dr_f * np.pi * R) * np.cos(dr_f * angle)
        
        return pattern
    
    def identify_nodal_points(self, pattern, num_nodes=7, min_distance=0.1):
        """
        Identify nodal points in a cymatic pattern.
        
        Parameters:
            pattern: 2D cymatic pattern
            num_nodes: Target number of nodes to identify
            min_distance: Minimum distance between nodes
            
        Returns:
            nodes: List of (x,y) coordinates for nodal points
            node_values: Values at each nodal point
        """
        resolution = pattern.shape[0]
        flat_idx = np.argsort(pattern.flatten())
        
        # Get the indices of top values
        top_flat_idx = flat_idx[-num_nodes*5:]  # Get more than needed to filter by distance
        
        # Convert to 2D indices
        top_idx = np.array(np.unravel_index(top_flat_idx, pattern.shape)).T
        
        # Normalize coordinates to [-1, 1]
        coordinates = []
        for i in range(len(top_idx)):
            y, x = top_idx[i]
            x_norm = 2 * (x / resolution) - 1
            y_norm = 2 * (y / resolution) - 1
            coordinates.append((x_norm, y_norm))
        
        # Filter by minimum distance
        filtered_coordinates = []
        filtered_values = []
        
        for i, (x, y) in enumerate(coordinates):
            # Check distance from previously selected points
            too_close = False
            for x2, y2 in filtered_coordinates:
                dist = np.sqrt((x - x2)**2 + (y - y2)**2)
                if dist < min_distance:
                    too_close = True
                    break
            
            if not too_close:
                # Convert back to grid indices to get the value
                xi = int((x + 1) * resolution / 2)
                yi = int((y + 1) * resolution / 2)
                
                # Boundary check
                xi = max(0, min(xi, resolution-1))
                yi = max(0, min(yi, resolution-1))
                
                filtered_coordinates.append((x, y))
                filtered_values.append(pattern[yi, xi])
                
                if len(filtered_coordinates) >= num_nodes:
                    break
        
        return filtered_coordinates, filtered_values
    
    def generate_pattern_tensor(self):
        """
        Generate a tensor of cymatic patterns across different dimensions.
        Each dimension uses a different Tesla-aligned frequency.
        
        Returns:
            pattern_tensor: Tensor of cymatic patterns
            nodal_points: List of nodal points for each dimension
        """
        pattern_tensor = []
        nodal_points = []
        
        for freq in self.frequencies:
            pattern = self.generate_cymatic_pattern(freq)
            nodes, _ = self.identify_nodal_points(pattern)
            
            pattern_tensor.append(pattern)
            nodal_points.append(nodes)
        
        self.pattern_tensor = pattern_tensor
        return pattern_tensor, nodal_points
    
    def visualize_pattern_tensor(self, nodal_points=None):
        """
        Visualize the cymatic pattern tensor.
        
        Parameters:
            nodal_points: Optional list of nodal points to overlay
            
        Returns:
            fig: Plotly figure with visualization
        """
        if self.pattern_tensor is None:
            self.generate_pattern_tensor()
        
        # Create a grid of subplots
        rows = int(np.ceil(np.sqrt(self.dimensions)))
        cols = int(np.ceil(self.dimensions / rows))
        
        fig = make_subplots(rows=rows, cols=cols, subplot_titles=[
            f"Dim {i+1} (f={self.frequencies[i]}, DR={self._digital_root(self.frequencies[i])})" 
            for i in range(self.dimensions)
        ])
        
        for i in range(self.dimensions):
            row = i // cols + 1
            col = i % cols + 1
            
            fig.add_trace(go.Heatmap(z=self.pattern_tensor[i], colorscale="Viridis"), 
                         row=row, col=col)
            
            if nodal_points and i < len(nodal_points) and len(nodal_points[i]) > 0:
                x_coords, y_coords = zip(*nodal_points[i])
                fig.add_trace(go.Scatter(x=x_coords, y=y_coords, mode='markers', 
                                       marker=dict(color='red', size=8), 
                                       name=f'Dim {i+1} Nodes'),
                             row=row, col=col)
        
        fig.update_layout(height=300*rows, width=300*cols)
        return fig


class FractalGenerator:
    """
    Generator for custom fractal structures based on cymatic patterns and tensor mapping.
    """
    
    def __init__(self, cymatic_generator, max_iterations=10, threshold=0.01):
        """
        Initialize the fractal generator.
        
        Parameters:
            cymatic_generator: Instance of CymaticTensorGenerator
            max_iterations: Maximum iterations for fractal generation
            threshold: Convergence threshold
        """
        self.cymatic_generator = cymatic_generator
        self.max_iterations = max_iterations
        self.threshold = threshold
        
        # Initialize member variables
        self.fractal_tensor = None
        self.evolution_history = []
        self.metrics_history = []
        self.converged = False
        self.convergence_value = 0.0
        self.final_fractal = None
        
    def _tensor_mapping(self, pattern_tensor, nodal_points):
        """
        Map cymatic patterns to fractal structures using tensor mathematics.
        
        Parameters:
            pattern_tensor: Tensor of cymatic patterns
            nodal_points: Nodal points for each dimension
            
        Returns:
            fractal_tensor: Initial fractal tensor derived from pattern_tensor
        """
        dimensions = len(pattern_tensor)
        resolution = pattern_tensor[0].shape[0]
        
        # Initialize fractal tensor as a copy of pattern tensor
        fractal_tensor = pattern_tensor.copy()
        
        # Enhancement: Apply nodal point mapping between dimensions
        for i in range(dimensions):
            for j in range(dimensions):
                if i == j:
                    continue
                
                # Map nodal points from dimension i to dimension j
                for x, y in nodal_points[i]:
                    # Convert normalized coordinates back to grid indices
                    xi = int((x + 1) * resolution / 2)
                    yi = int((y + 1) * resolution / 2)
                    
                    # Skip if out of bounds
                    if xi < 0 or xi >= resolution or yi < 0 or yi >= resolution:
                        continue
                    
                    # Apply cross-dimensional resonance
                    dr_i = self.cymatic_generator._digital_root(self.cymatic_generator.frequencies[i])
                    dr_j = self.cymatic_generator._digital_root(self.cymatic_generator.frequencies[j])
                    
                    # Weight by Tesla alignment
                    weight = 0.1
                    if dr_i in [3, 6, 9] and dr_j in [3, 6, 9]:
                        weight = 0.2  # Stronger influence for Tesla-aligned dimensions
                    
                    # Create a small, weighted influence region
                    radius = int(resolution * 0.05)
                    for di in range(-radius, radius+1):
                        for dj in range(-radius, radius+1):
                            nx, ny = xi + di, yi + dj
                            
                            # Skip if out of bounds
                            if nx < 0 or nx >= resolution or ny < 0 or ny >= resolution:
                                continue
                            
                            # Calculate distance and decay factor
                            dist = np.sqrt(di**2 + dj**2) / radius
                            if dist > 1:
                                continue
                                
                            decay = np.exp(-3 * dist)
                            
                            # Apply cross-dimensional influence
                            fractal_tensor[j][ny, nx] += weight * decay * pattern_tensor[i][yi, xi]
        
        # Normalize each fractal
        for i in range(dimensions):
            fractal_tensor[i] = (fractal_tensor[i] - fractal_tensor[i].min()) / (fractal_tensor[i].max() - fractal_tensor[i].min() + 1e-10)
        
        return fractal_tensor
    
    def _apply_self_similarity(self, fractal_tensor, iteration):
        """
        Apply self-similarity rules to evolve the fractal structure.
        
        Parameters:
            fractal_tensor: Current fractal tensor
            iteration: Current iteration number
            
        Returns:
            evolved_tensor: Evolved fractal tensor with enhanced self-similarity
        """
        dimensions = len(fractal_tensor)
        resolution = fractal_tensor[0].shape[0]
        
        # Make a copy of the tensor
        evolved_tensor = []
        
        for dim in range(dimensions):
            # Apply self-similarity to each dimension
            pattern = fractal_tensor[dim]
            
            # Create scaled-down versions of the pattern
            scaled_pattern = np.zeros_like(pattern)
            
            # Identify nodal points in the original pattern
            nodes, _ = self.cymatic_generator.identify_nodal_points(pattern, num_nodes=7, min_distance=0.1)
            
            # For each nodal point, add a scaled version of the pattern
            for x, y in nodes:
                # Convert normalized coordinates back to grid indices
                xi = int((x + 1) * resolution / 2)
                yi = int((y + 1) * resolution / 2)
                
                # Boundary check
                if xi < 0 or xi >= resolution or yi < 0 or yi >= resolution:
                    continue
                
                # Determine region to update
                scale_factor = 0.5 / (iteration + 1)  # Scale factor decreases with iteration
                scaled_res = int(resolution * scale_factor)
                half_scaled = scaled_res // 2
                
                x_start = max(0, xi - half_scaled)
                x_end = min(resolution, xi + half_scaled)
                y_start = max(0, yi - half_scaled)
                y_end = min(resolution, yi + half_scaled)
                
                # Skip if region is too small
                if x_end - x_start < 3 or y_end - y_start < 3:
                    continue
                
                # Get the region from the original pattern
                region_width = x_end - x_start
                region_height = y_end - y_start
                
                # Resize the whole pattern to match the region size
                from scipy.ndimage import zoom
                zoom_factor = min(region_width, region_height) / resolution
                try:
                    scaled = zoom(pattern, zoom_factor)
                    
                    # If scaled is too big, crop it
                    if scaled.shape[0] > region_height or scaled.shape[1] > region_width:
                        center_y, center_x = scaled.shape[0] // 2, scaled.shape[1] // 2
                        half_h, half_w = region_height // 2, region_width // 2
                        scaled = scaled[center_y-half_h:center_y+half_h, center_x-half_w:center_x+half_w]
                    
                    # If scaled is too small, pad it
                    if scaled.shape[0] < region_height or scaled.shape[1] < region_width:
                        pad_y = max(0, (region_height - scaled.shape[0]) // 2)
                        pad_x = max(0, (region_width - scaled.shape[1]) // 2)
                        scaled = np.pad(scaled, ((pad_y, pad_y), (pad_x, pad_x)), mode='constant')
                    
                    # Trim to exact size if needed
                    scaled = scaled[:region_height, :region_width]
                    
                    # Add to the result with a scaling factor
                    scaling_weight = 0.3 / (iteration + 1)  # Weight decreases with iteration
                    scaled_pattern[y_start:y_end, x_start:x_end] += scaling_weight * scaled
                except:
                    # Skip if scaling fails
                    continue
            
            # Combine original pattern with self-similar components
            weight = 1.0 - (0.3 / (iteration + 1))  # Weight increases with iteration
            evolved = weight * pattern + scaled_pattern
            
            # Normalize
            evolved = (evolved - evolved.min()) / (evolved.max() - evolved.min() + 1e-10)
            
            evolved_tensor.append(evolved)
        
        return evolved_tensor
    
    def _apply_logarithmic_gradient(self, fractal_tensor):
        """
        Apply logarithmic gradient alignment to the fractal structure.
        
        Parameters:
            fractal_tensor: Current fractal tensor
            
        Returns:
            aligned_tensor: Fractal tensor aligned with logarithmic gradients
        """
        dimensions = len(fractal_tensor)
        resolution = fractal_tensor[0].shape[0]
        
        # Generate logarithmic gradients for each dimension
        log_gradients = []
        for i in range(dimensions):
            # Generate a logarithmic gradient
            x = np.linspace(-1, 1, resolution)
            y = np.linspace(-1, 1, resolution)
            X, Y = np.meshgrid(x, y)
            
            # Distance from center
            R = np.sqrt(X**2 + Y**2)
            
            # Digital root of dimension's frequency
            freq = self.cymatic_generator.frequencies[i]
            dr_f = self.cymatic_generator._digital_root(freq)
            
            # Create logarithmic gradient with Tesla enhancement
            def log_gradient(x, y, a=0.5, b=0.3, c=1.0):
                r = np.sqrt(x**2 + y**2)
                if r < 1e-10:
                    return 0
                
                # Base logarithmic form
                base = np.log(1 + a * r) * c
                
                # Tesla enhancement
                if dr_f in [3, 6, 9]:
                    # Add Tesla-specific modulation
                    theta = np.arctan2(y, x)
                    base += 0.2 * np.sin(dr_f * np.pi * r) * np.cos(dr_f * theta)
                
                return base
            
            gradient = np.zeros((resolution, resolution))
            for ix in range(resolution):
                for iy in range(resolution):
                    x_norm = 2 * (ix / resolution) - 1
                    y_norm = 2 * (iy / resolution) - 1
                    gradient[iy, ix] = log_gradient(x_norm, y_norm)
            
            # Normalize
            gradient = (gradient - gradient.min()) / (gradient.max() - gradient.min() + 1e-10)
            log_gradients.append(gradient)
        
        # Apply logarithmic gradient influence
        aligned_tensor = []
        
        for i in range(dimensions):
            # Weight by Tesla alignment
            dr_f = self.cymatic_generator._digital_root(self.cymatic_generator.frequencies[i])
            gradient_weight = 0.3
            if dr_f in [3, 6, 9]:
                gradient_weight = 0.4  # Stronger influence for Tesla-aligned dimensions
            
            # Apply gradient
            aligned = (1 - gradient_weight) * fractal_tensor[i] + gradient_weight * log_gradients[i]
            
            # Normalize
            aligned = (aligned - aligned.min()) / (aligned.max() - aligned.min() + 1e-10)
            
            aligned_tensor.append(aligned)
        
        return aligned_tensor
    
    def _convergence_check(self, prev_tensor, current_tensor):
        """
        Check if the fractal generation has converged.
        
        Parameters:
            prev_tensor: Previous fractal tensor
            current_tensor: Current fractal tensor
            
        Returns:
            converged: Whether the process has converged
            convergence_value: Degree of convergence
        """
        dimensions = len(current_tensor)
        
        # Calculate mean squared difference
        mse = 0.0
        for i in range(dimensions):
            mse += np.mean((current_tensor[i] - prev_tensor[i])**2)
        mse /= dimensions
        
        # Check convergence
        converged = mse < self.threshold
        
        return converged, mse
    
    def _calculate_metrics(self, fractal_tensor, iteration):
        """
        Calculate performance metrics for the current fractal structure.
        
        Parameters:
            fractal_tensor: Current fractal tensor
            iteration: Current iteration number
            
        Returns:
            metrics: Dictionary of performance metrics
        """
        dimensions = len(fractal_tensor)
        resolution = fractal_tensor[0].shape[0]
        
        # Calculate Tesla alignment score
        tesla_aligned = 0
        for f in self.cymatic_generator.frequencies:
            dr = self.cymatic_generator._digital_root(f)
            if dr in [3, 6, 9]:
                tesla_aligned += 1
        tesla_ratio = tesla_aligned / dimensions
        
        # Calculate fractal dimension estimates
        fractal_dimensions = []
        
        # Using a simplified box-counting method
        def estimate_fractal_dimension(pattern, threshold=0.5):
            # Convert to binary based on threshold
            binary = (pattern > threshold).astype(int)
            
            # Count boxes at different scales
            scales = [2, 4, 8, 16]
            counts = []
            
            for scale in scales:
                box_size = resolution // scale
                if box_size < 1:
                    continue
                    
                boxes = np.zeros((scale, scale))
                for i in range(scale):
                    for j in range(scale):
                        # Extract box
                        box = binary[i*box_size:(i+1)*box_size, j*box_size:(j+1)*box_size]
                        boxes[i, j] = np.any(box)
                
                counts.append(np.sum(boxes))
            
            # Calculate fractal dimension from log-log plot
            if len(counts) < 2:
                return np.nan
                
            log_scales = np.log(scales[:len(counts)])
            log_counts = np.log(counts)
            
            # Linear regression
            slope, _ = np.polyfit(log_scales, log_counts, 1)
            return -slope
        
        for dim in range(dimensions):
            fd = estimate_fractal_dimension(fractal_tensor[dim])
            fractal_dimensions.append(fd)
        
        # Calculate average fractal dimension
        avg_fractal_dim = np.nanmean(fractal_dimensions)
        
        # Calculate nodal point stability
        # More stable nodal points means better convergence
        nodal_stability = 0.0
        for dim in range(dimensions):
            nodes, _ = self.cymatic_generator.identify_nodal_points(fractal_tensor[dim])
            
            # Higher number of stable nodes indicates better structure
            nodal_stability += len(nodes) / 7.0  # Normalize by expected number of nodes
        
        nodal_stability /= dimensions
        
        # Combined performance metric
        performance = (tesla_ratio * 0.4 + nodal_stability * 0.3 + 
                      min(avg_fractal_dim / 2.0, 1.0) * 0.3)
        
        # Create metrics dictionary
        metrics = {
            "iteration": iteration,
            "tesla_ratio": tesla_ratio,
            "fractal_dimensions": {
                "individual": {i+1: fd for i, fd in enumerate(fractal_dimensions)},
                "average": avg_fractal_dim
            },
            "nodal_stability": nodal_stability,
            "performance": performance
        }
        
        return metrics
    
    def generate_fractal(self):
        """
        Generate a custom fractal structure through iterative refinement.
        
        Returns:
            fractal_structure: Final fractal structure
            metrics: Performance metrics during generation
        """
        # Generate initial cymatic patterns and nodal points
        pattern_tensor, nodal_points = self.cymatic_generator.generate_pattern_tensor()
        
        # Map cymatic patterns to initial fractal structures
        fractal_tensor = self._tensor_mapping(pattern_tensor, nodal_points)
        
        # Store initial state in history
        self.evolution_history = [fractal_tensor]
        
        # Calculate initial metrics
        metrics = self._calculate_metrics(fractal_tensor, 0)
        self.metrics_history = [metrics]
        
        # Iteratively refine the fractal structure
        for i in range(1, self.max_iterations + 1):
            # Previous tensor for convergence check
            prev_tensor = fractal_tensor
            
            # Apply self-similarity
            fractal_tensor = self._apply_self_similarity(fractal_tensor, i)
            
            # Apply logarithmic gradient alignment
            fractal_tensor = self._apply_logarithmic_gradient(fractal_tensor)
            
            # Store in history
            self.evolution_history.append(fractal_tensor)
            
            # Calculate metrics
            metrics = self._calculate_metrics(fractal_tensor, i)
            self.metrics_history.append(metrics)
            
            # Check convergence
            self.converged, self.convergence_value = self._convergence_check(prev_tensor, fractal_tensor)
            
            if self.converged:
                print(f"Converged after {i} iterations")
                break
        
        # Store the final fractal tensor
        self.fractal_tensor = fractal_tensor
        
        # Create a combined fractal structure as the final result
        dimensions = len(fractal_tensor)
        resolution = fractal_tensor[0].shape[0]
        
        combined_fractal = np.zeros((resolution, resolution))
        for i in range(dimensions):
            # Weight by Tesla alignment
            dr = self.cymatic_generator._digital_root(self.cymatic_generator.frequencies[i])
            weight = 1.0
            if dr in [3, 6, 9]:
                weight = 1.5  # Enhance Tesla-aligned dimensions
            
            combined_fractal += weight * fractal_tensor[i]
        
        # Normalize
        combined_fractal = (combined_fractal - combined_fractal.min()) / (combined_fractal.max() - combined_fractal.min() + 1e-10)
        
        self.final_fractal = combined_fractal
        
        return self.final_fractal, self.metrics_history
    
    def visualize_fractal(self):
        """
        Visualize the generated fractal structure.
        
        Returns:
            fig: Plotly figure with visualization
        """
        if self.final_fractal is None:
            raise ValueError("No fractal has been generated yet")
        
        fig = go.Figure(data=go.Heatmap(z=self.final_fractal, colorscale="Viridis"))
        fig.update_layout(
            title="Generated Fractal Structure",
            height=500,
            width=500
        )
        
        return fig
    
    def visualize_metrics(self):
        """
        Visualize the performance metrics during fractal generation.
        
        Returns:
            fig: Plotly figure with metrics visualization
        """
        if not self.metrics_history:
            raise ValueError("No metrics available")
        
        # Extract metrics
        iterations = [m["iteration"] for m in self.metrics_history]
        tesla_ratios = [m["tesla_ratio"] for m in self.metrics_history]
        avg_fractal_dims = [m["fractal_dimensions"]["average"] for m in self.metrics_history]
        nodal_stabilities = [m["nodal_stability"] for m in self.metrics_history]
        performances = [m["performance"] for m in self.metrics_history]
        
        # Create figure with multiple traces
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(x=iterations, y=tesla_ratios, mode='lines+markers',
                               name='Tesla Ratio'))
        
        fig.add_trace(go.Scatter(x=iterations, y=avg_fractal_dims, mode='lines+markers',
                               name='Avg Fractal Dimension'))
        
        fig.add_trace(go.Scatter(x=iterations, y=nodal_stabilities, mode='lines+markers',
                               name='Nodal Stability'))
        
        fig.add_trace(go.Scatter(x=iterations, y=performances, mode='lines+markers',
                               name='Overall Performance'))
        
        # Update layout
        fig.update_layout(
            title="Fractal Generation Metrics",
            xaxis_title="Iteration",
            yaxis_title="Metric Value",
            legend=dict(x=0, y=1, traceorder="normal"),
            height=400,
            width=700
        )
        
        return fig


class LogarithmicGradientMapper:
    """
    Maps fractal structures to logarithmic gradients for transition analysis.
    """
    
    def __init__(self, fractal_generator):
        """
        Initialize the logarithmic gradient mapper.
        
        Parameters:
            fractal_generator: Instance of FractalGenerator with generated fractal
        """
        self.fractal_generator = fractal_generator
        
        # Extract necessary data
        self.fractal_tensor = fractal_generator.fractal_tensor
        self.dimensions = len(self.fractal_tensor)
        self.resolution = self.fractal_tensor[0].shape[0]
        self.frequencies = fractal_generator.cymatic_generator.frequencies
        
        # Initialize gradient maps
        self.gradient_maps = None
        
    def _generate_logarithmic_gradient(self, dim):
        """
        Generate a logarithmic gradient for a specific dimension.
        
        Parameters:
            dim: Dimension index
            
        Returns:
            gradient_map: Logarithmic gradient map
        """
        # Generate a logarithmic gradient
        x = np.linspace(-1, 1, self.resolution)
        y = np.linspace(-1, 1, self.resolution)
        X, Y = np.meshgrid(x, y)
        
        # Distance from center
        R = np.sqrt(X**2 + Y**2)
        
        # Digital root of dimension's frequency
        freq = self.frequencies[dim]
        dr_f = self.fractal_generator.cymatic_generator._digital_root(freq)
        
        # Create logarithmic gradient with Tesla enhancement
        gradient = np.log(1 + R * dr_f)
        
        # Add Tesla-specific modulation
        if dr_f in [3, 6, 9]:
            angle = np.arctan2(Y, X)
            gradient += 0.2 * np.sin(dr_f * np.pi * R) * np.cos(dr_f * angle)
        
        # Normalize
        gradient = (gradient - gradient.min()) / (gradient.max() - gradient.min() + 1e-10)
        
        return gradient
    
    def generate_gradient_maps(self):
        """
        Generate logarithmic gradient maps for all dimensions.
        
        Returns:
            gradient_maps: Tensor of logarithmic gradient maps
        """
        gradient_maps = []
        
        for dim in range(self.dimensions):
            gradient = self._generate_logarithmic_gradient(dim)
            gradient_maps.append(gradient)
        
        self.gradient_maps = gradient_maps
        return gradient_maps
    
    def calculate_alignment(self):
        """
        Calculate the alignment between fractal structures and logarithmic gradients.
        
        Returns:
            alignment_scores: Alignment scores for each dimension
            overall_alignment: Overall alignment score
        """
        if self.gradient_maps is None:
            self.generate_gradient_maps()
        
        alignment_scores = []
        
        for dim in range(self.dimensions):
            # Calculate correlation between fractal and gradient
            fractal = self.fractal_tensor[dim]
            gradient = self.gradient_maps[dim]
            
            # Flatten arrays
            flat_fractal = fractal.flatten()
            flat_gradient = gradient.flatten()
            
            # Calculate correlation coefficient
            correlation = np.corrcoef(flat_fractal, flat_gradient)[0, 1]
            
            # Calculate weighted alignment score
            dr_f = self.fractal_generator.cymatic_generator._digital_root(self.frequencies[dim])
            weight = 1.0
            if dr_f in [3, 6, 9]:
                weight = 1.5  # Higher weight for Tesla-aligned dimensions
            
            alignment_score = (correlation + 1) / 2  # Normalize to [0, 1]
            weighted_alignment = alignment_score * weight
            
            alignment_scores.append(weighted_alignment)
        
        # Calculate overall alignment
        overall_alignment = sum(alignment_scores) / sum([
            1.0 if self.fractal_generator.cymatic_generator._digital_root(f) not in [3, 6, 9] else 1.5
            for f in self.frequencies
        ])
        
        return alignment_scores, overall_alignment
    
    def visualize_alignment(self, alignment_scores):
        """
        Visualize the alignment between fractal structures and logarithmic gradients.
        
        Parameters:
            alignment_scores: Alignment scores for each dimension
            
        Returns:
            fig: Plotly figure with alignment visualization
        """
        # Create dimension labels
        dimensions = list(range(1, self.dimensions + 1))
        
        # Create color array based on Tesla alignment
        colors = []
        for f in self.frequencies:
            dr = self.fractal_generator.cymatic_generator._digital_root(f)
            colors.append('rgb(255, 65, 54)' if dr in [3, 6, 9] else 'rgb(53, 201, 255)')
        
        # Create bar chart
        fig = go.Figure(data=go.Bar(
            x=dimensions,
            y=alignment_scores,
            marker_color=colors
        ))
        
        # Add dimension details as text
        annotations = []
        for i, score in enumerate(alignment_scores):
            f = self.frequencies[i]
            dr = self.fractal_generator.cymatic_generator._digital_root(f)
            
            annotations.append(dict(
                x=i+1,
                y=score + 0.05,
                text=f"f={f}, DR={dr}",
                showarrow=False
            ))
        
        # Update layout
        fig.update_layout(
            title="Fractal-Gradient Alignment by Dimension",
            xaxis_title="Dimension",
            yaxis_title="Alignment Score",
            yaxis=dict(range=[0, 1.2]),
            annotations=annotations,
            height=400,
            width=700
        )
        
        return fig


class BlendingLoopSimulator:
    """
    Simulates the fractal cymatic logarithmic blending loop to test its validity.
    """
    
    def __init__(self, dimensions=5, resolution=100, max_iterations=10, num_cycles=5):
        """
        Initialize the blending loop simulator.
        
        Parameters:
            dimensions: Number of dimensions to consider
            resolution: Grid resolution for pattern generation
            max_iterations: Maximum iterations for each fractal generation
            num_cycles: Number of feedback cycles to simulate
        """
        self.dimensions = dimensions
        self.resolution = resolution
        self.max_iterations = max_iterations
        self.num_cycles = num_cycles
        
        # Initialize results
        self.results = {
            "cycles": [],
            "best_fractal": None,
            "best_performance": 0.0,
            "best_cycle": 0,
            "convergence_history": []
        }
        
    def run_simulation(self):
        """
        Run the blending loop simulation.
        
        Returns:
            results: Simulation results
            final_fractal: Final fractal structure
        """
        best_performance = 0.0
        best_fractal = None
        best_cycle = 0
        
        for cycle in range(self.num_cycles):
            print(f"Running cycle {cycle+1}/{self.num_cycles}")
            
            # Create CymaticTensorGenerator with Tesla weighting
            cymatic_generator = CymaticTensorGenerator(
                resolution=self.resolution,
                dimensions=self.dimensions,
                tesla_weighted=True,
                log_scale=True
            )
            
            # Create FractalGenerator
            fractal_generator = FractalGenerator(
                cymatic_generator,
                max_iterations=self.max_iterations,
                threshold=0.01
            )
            
            # Generate fractal
            final_fractal, metrics = fractal_generator.generate_fractal()
            
            # Check if this is the best result so far
            final_performance = metrics[-1]["performance"]
            if final_performance > best_performance:
                best_performance = final_performance
                best_fractal = final_fractal.copy()
                best_cycle = cycle + 1
            
            # Create LogarithmicGradientMapper
            gradient_mapper = LogarithmicGradientMapper(fractal_generator)
            
            # Calculate alignment
            alignment_scores, overall_alignment = gradient_mapper.calculate_alignment()
            
            # Store results for this cycle
            cycle_results = {
                "cycle": cycle + 1,
                "performance": final_performance,
                "alignment": {
                    "scores": alignment_scores,
                    "overall": overall_alignment
                },
                "metrics": metrics,
                "converged": fractal_generator.converged,
                "iterations_to_converge": len(metrics) - 1,
                "tesla_ratio": metrics[-1]["tesla_ratio"],
                "final_fractal_dimension": metrics[-1]["fractal_dimensions"]["average"]
            }
            
            self.results["cycles"].append(cycle_results)
            self.results["convergence_history"].append(fractal_generator.convergence_value if fractal_generator.converged else None)
        
        # Store best results
        self.results["best_fractal"] = best_fractal
        self.results["best_performance"] = best_performance
        self.results["best_cycle"] = best_cycle
        
        return self.results, best_fractal
    
    def visualize_results(self):
        """
        Visualize the simulation results.
        
        Returns:
            fig: Plotly figure with results visualization
        """
        if not self.results["cycles"]:
            raise ValueError("No simulation results available")
        
        # Extract data from cycles
        cycles = [r["cycle"] for r in self.results["cycles"]]
        performances = [r["performance"] for r in self.results["cycles"]]
        alignments = [r["alignment"]["overall"] for r in self.results["cycles"]]
        tesla_ratios = [r["tesla_ratio"] for r in self.results["cycles"]]
        fractal_dims = [r["final_fractal_dimension"] for r in self.results["cycles"]]
        
        # Create figure with multiple traces
        fig = make_subplots(rows=2, cols=1,
                         subplot_titles=("Performance Metrics by Cycle", "Alignment and Dimensions by Cycle"))
        
        # Performance subplot
        fig.add_trace(go.Scatter(x=cycles, y=performances, mode='lines+markers',
                              name='Overall Performance'), row=1, col=1)
        
        fig.add_trace(go.Scatter(x=cycles, y=tesla_ratios, mode='lines+markers',
                              name='Tesla Ratio'), row=1, col=1)
        
        # Alignment and dimensions subplot
        fig.add_trace(go.Scatter(x=cycles, y=alignments, mode='lines+markers',
                              name='Gradient Alignment'), row=2, col=1)
        
        fig.add_trace(go.Scatter(x=cycles, y=fractal_dims, mode='lines+markers',
                              name='Fractal Dimension'), row=2, col=1)
        
        # Update layout
        fig.update_layout(
            title=f"Fractal Cymatic Blending Simulation Results ({self.num_cycles} cycles)",
            height=700,
            width=800,
            showlegend=True
        )
        
        # Update axes
        fig.update_xaxes(title_text="Cycle", row=2, col=1)
        fig.update_yaxes(title_text="Metric Value", row=1, col=1)
        fig.update_yaxes(title_text="Metric Value", row=2, col=1)
        
        return fig
    
    def save_results(self, filename="fractal_cymatic_blending_results"):
        """
        Save the simulation results to a JSON file.
        
        Parameters:
            filename: Base filename for the results
        
        Returns:
            filepath: Path to the saved file
        """
        if not self.results["cycles"]:
            raise ValueError("No simulation results available")
        
        # Create a serializable version of the results
        # (numpy arrays need to be converted to lists)
        serializable_results = self.results.copy()
        serializable_results.pop("best_fractal")  # Can't serialize 2D array easily
        
        # Add timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join("fractal_calculus_results", f"{filename}_{timestamp}.json")
        
        with open(filepath, "w") as f:
            json.dump(serializable_results, f, indent=2, default=lambda x: x.tolist() if isinstance(x, np.ndarray) else x)
        
        # Save best fractal as a separate file
        if self.results["best_fractal"] is not None:
            np.save(os.path.join("fractal_calculus_results", f"best_fractal_{timestamp}.npy"), 
                   self.results["best_fractal"])
        
        return filepath


def run_simulation_and_visualization(dimensions=5, resolution=100, max_iterations=10, num_cycles=3):
    """
    Run the full simulation and visualization.
    
    Parameters:
        dimensions: Number of dimensions to consider
        resolution: Grid resolution for pattern generation
        max_iterations: Maximum iterations for each fractal generation
        num_cycles: Number of feedback cycles to simulate
        
    Returns:
        results: Simulation results
        best_fractal: Best fractal structure found
    """
    # Create BlendingLoopSimulator
    simulator = BlendingLoopSimulator(
        dimensions=dimensions,
        resolution=resolution,
        max_iterations=max_iterations,
        num_cycles=num_cycles
    )
    
    # Run simulation
    print(f"Starting simulation with {dimensions} dimensions, {max_iterations} iterations, {num_cycles} cycles...")
    results, best_fractal = simulator.run_simulation()
    
    # Save results
    filepath = simulator.save_results()
    print(f"Results saved to {filepath}")
    
    # Create visualizations
    fig_results = simulator.visualize_results()
    
    # Create visualization for best fractal
    fig_fractal = go.Figure(data=go.Heatmap(z=best_fractal, colorscale="Viridis"))
    fig_fractal.update_layout(
        title=f"Best Fractal Structure (Cycle {results['best_cycle']})",
        height=500,
        width=500
    )
    
    # Show figures
    fig_results.show()
    fig_fractal.show()
    
    return results, best_fractal


if __name__ == "__main__":
    # Run a simple simulation
    results, best_fractal = run_simulation_and_visualization(
        dimensions=4,
        resolution=100,
        max_iterations=5,
        num_cycles=3
    )