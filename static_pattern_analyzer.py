"""
Static Pattern Energy Oscillation Analyzer

This module analyzes static pattern images for potential energy oscillation
pathways and cycles using our DR9 mathematics and toroidal logic framework.
The analyzer performs time-stepped logging of the pattern and identifies
potential pathways of energy oscillation through fractal self-similarity
and digital root alignment.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import cv2
from PIL import Image
import io
import os
import time
from scipy.fft import fft2, ifft2, fftshift
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

# Import our framework components
from components.dr9_mathematics import DR9Mathematics
from components.tesla_pathway_router import TeslaPathwayRouter
from components.fractal_dr9_integration import FractalDR9Integration

class StaticPatternAnalyzer:
    """
    Analyzes static pattern images for energy oscillation pathways using
    our DR9 mathematical framework and toroidal logic system.
    """
    
    def __init__(self, image_path=None, image_data=None, time_steps=9):
        """
        Initialize the analyzer with either an image path or image data.
        
        Args:
            image_path: Path to the image file
            image_data: Raw image data as numpy array
            time_steps: Number of time steps for the analysis (default: 9)
        """
        self.dr9_math = DR9Mathematics()
        self.tesla_router = TeslaPathwayRouter()
        self.fractal_integrator = FractalDR9Integration()
        self.time_steps = time_steps
        self.results = {}
        
        if image_path:
            self.load_image_from_path(image_path)
        elif image_data is not None:
            self.image_data = image_data
        else:
            self.image_data = None
            
        self.energy_pathways = None
        self.oscillation_cycles = None
        self.pathway_resistance = None
        self.digital_root_map = None
    
    def load_image_from_path(self, image_path):
        """Load image from the given path and convert to grayscale numpy array."""
        try:
            img = Image.open(image_path)
            img_gray = img.convert('L')
            self.image_data = np.array(img_gray)
            return True
        except Exception as e:
            st.error(f"Error loading image: {str(e)}")
            return False
    
    def load_image_from_bytes(self, image_bytes):
        """Load image from bytes data and convert to grayscale numpy array."""
        try:
            img = Image.open(io.BytesIO(image_bytes))
            img_gray = img.convert('L')
            self.image_data = np.array(img_gray)
            return True
        except Exception as e:
            st.error(f"Error loading image from bytes: {str(e)}")
            return False
            
    def preprocess_image(self, downsample_factor=None, normalize=True):
        """
        Preprocess the image by optional downsampling and normalization.
        
        Args:
            downsample_factor: Factor to downsample the image (None = no downsampling)
            normalize: Whether to normalize pixel values to 0-9 range for DR9 analysis
        """
        if self.image_data is None:
            st.error("No image data loaded.")
            return False
            
        # Make a copy to avoid modifying original
        processed = self.image_data.copy()
        
        # Downsample if requested
        if downsample_factor:
            h, w = processed.shape
            new_h, new_w = h // downsample_factor, w // downsample_factor
            processed = cv2.resize(processed, (new_w, new_h), interpolation=cv2.INTER_AREA)
            
        # Normalize to 0-9 range for DR9 analysis if requested
        if normalize:
            # Scale to 0-9 range for digital root mathematics
            min_val, max_val = processed.min(), processed.max()
            processed = ((processed - min_val) / (max_val - min_val) * 9).astype(int)
            
        self.processed_image = processed
        return True

    def calculate_digital_root_map(self):
        """Calculate digital root map of the processed image."""
        if not hasattr(self, 'processed_image'):
            st.error("Image not preprocessed. Call preprocess_image first.")
            return False
            
        # Calculate digital root for each pixel value
        self.digital_root_map = np.zeros_like(self.processed_image)
        for i in range(self.processed_image.shape[0]):
            for j in range(self.processed_image.shape[1]):
                self.digital_root_map[i, j] = self.dr9_math.digital_root(self.processed_image[i, j])
                
        return True
        
    def identify_tesla_nodes(self):
        """Identify Tesla nodes (3,6,9) in the digital root map."""
        if self.digital_root_map is None:
            st.error("Digital root map not calculated. Call calculate_digital_root_map first.")
            return False
            
        # Identify pixels with digital roots 3, 6, or 9
        self.tesla_nodes_3 = (self.digital_root_map == 3)
        self.tesla_nodes_6 = (self.digital_root_map == 6)
        self.tesla_nodes_9 = (self.digital_root_map == 9)
        self.all_tesla_nodes = np.logical_or(np.logical_or(self.tesla_nodes_3, self.tesla_nodes_6), self.tesla_nodes_9)
        
        # Calculate what percentage of nodes are Tesla nodes
        total_nodes = self.digital_root_map.size
        tesla_count = np.sum(self.all_tesla_nodes)
        self.tesla_node_ratio = tesla_count / total_nodes
        
        return True
        
    def calculate_energy_pathways(self):
        """Calculate energy pathways through Tesla nodes."""
        if not hasattr(self, 'all_tesla_nodes'):
            st.error("Tesla nodes not identified. Call identify_tesla_nodes first.")
            return False
            
        # Use the Tesla pathway router to identify energy pathways
        # These are routes through the image that connect Tesla nodes
        h, w = self.digital_root_map.shape
        self.pathway_resistance = np.ones((h, w)) * 100  # Initialize with high resistance
        
        # Lower resistance at Tesla nodes
        self.pathway_resistance[self.tesla_nodes_3] = 3
        self.pathway_resistance[self.tesla_nodes_6] = 2
        self.pathway_resistance[self.tesla_nodes_9] = 1  # Lowest resistance at 9
        
        # Calculate energy flow through the resistance map
        # This simulates how energy would naturally flow through the pattern
        # based on the Digital Root 9 framework
        self.energy_flow = self._simulate_energy_flow(self.pathway_resistance)
        
        return True
    
    def _simulate_energy_flow(self, resistance_map, iterations=100):
        """
        Simulate energy flow through the resistance map.
        Uses a simple diffusion model with preferential flow through low resistance.
        
        Args:
            resistance_map: 2D array of resistance values
            iterations: Number of diffusion iterations
            
        Returns:
            2D array representing energy flow intensity
        """
        h, w = resistance_map.shape
        # Initialize energy in the center
        energy = np.zeros((h, w))
        energy[h//2, w//2] = 100.0
        
        # Conductance is inverse of resistance
        conductance = 1.0 / (resistance_map + 0.1)  # Add small value to avoid division by zero
        
        # Diffusion with conservation of energy
        for _ in range(iterations):
            new_energy = energy.copy()
            
            for i in range(1, h-1):
                for j in range(1, w-1):
                    # Calculate flow to/from neighbors based on conductance
                    neighbors = [(i+1, j), (i-1, j), (i, j+1), (i, j-1)]
                    total_outflow = 0
                    inflows = []
                    
                    for ni, nj in neighbors:
                        if 0 <= ni < h and 0 <= nj < w:
                            # Calculate potential flow to this neighbor
                            if energy[i, j] > energy[ni, nj]:
                                # Energy flows from high to low
                                flow = (energy[i, j] - energy[ni, nj]) * conductance[i, j] * 0.25
                                total_outflow += flow
                            else:
                                # Potential inflow from this neighbor
                                flow = (energy[ni, nj] - energy[i, j]) * conductance[ni, nj] * 0.25
                                inflows.append((ni, nj, flow))
                    
                    # Apply outflows
                    new_energy[i, j] -= total_outflow
                    
                    # Apply inflows in the next iteration to avoid dependency issues
                    for ni, nj, flow in inflows:
                        new_energy[ni, nj] -= flow
                        new_energy[i, j] += flow
            
            energy = new_energy
            
        return energy
        
    def identify_oscillation_cycles(self):
        """Identify potential oscillation cycles in the energy pathways."""
        if not hasattr(self, 'energy_flow'):
            st.error("Energy pathways not calculated. Call calculate_energy_pathways first.")
            return False
            
        # Convert energy flow to a graph where each node is connected to neighbors
        # with energy flow above threshold
        h, w = self.energy_flow.shape
        graph = {}
        
        # Energy flow threshold for considering a connection
        threshold = np.percentile(self.energy_flow, 75)
        
        for i in range(h):
            for j in range(w):
                if self.energy_flow[i, j] > threshold:
                    node = (i, j)
                    graph[node] = []
                    
                    # Check neighbors
                    neighbors = [(i+1, j), (i-1, j), (i, j+1), (i, j-1)]
                    for ni, nj in neighbors:
                        if 0 <= ni < h and 0 <= nj < w and self.energy_flow[ni, nj] > threshold:
                            neighbor = (ni, nj)
                            graph[node].append(neighbor)
        
        # Find cycles in the graph using DFS
        self.cycles = self._find_cycles(graph)
        
        # Filter cycles based on Tesla nodes - cycles with more Tesla nodes are more significant
        self.tesla_cycles = []
        for cycle in self.cycles:
            tesla_node_count = sum(1 for i, j in cycle if self.all_tesla_nodes[i, j])
            if tesla_node_count >= len(cycle) // 3:  # At least 1/3 of nodes are Tesla nodes
                self.tesla_cycles.append(cycle)
                
        return True
    
    def _find_cycles(self, graph, min_length=3, max_length=9):
        """
        Find cycles in the graph using DFS.
        
        Args:
            graph: Dictionary mapping nodes to lists of neighbors
            min_length: Minimum cycle length to consider
            max_length: Maximum cycle length to consider
            
        Returns:
            List of cycles, where each cycle is a list of nodes
        """
        cycles = []
        visited = set()
        
        def dfs(node, path, start_node):
            if len(path) > max_length:
                return
                
            if len(path) >= min_length and node == start_node:
                # Found a cycle
                cycles.append(path.copy())
                return
                
            visited.add(node)
            
            for neighbor in graph.get(node, []):
                if neighbor == start_node and len(path) >= min_length - 1:
                    # Found a cycle back to start
                    path.append(neighbor)
                    cycles.append(path.copy())
                    path.pop()
                elif neighbor not in visited:
                    path.append(neighbor)
                    dfs(neighbor, path, start_node)
                    path.pop()
                    
            visited.remove(node)
        
        # Start DFS from each node
        for node in graph:
            dfs(node, [node], node)
            
        # Remove duplicate cycles
        unique_cycles = []
        cycle_sets = []
        
        for cycle in cycles:
            cycle_set = set(cycle)
            if cycle_set not in cycle_sets:
                cycle_sets.append(cycle_set)
                unique_cycles.append(cycle)
                
        return unique_cycles
        
    def analyze_time_steps(self):
        """
        Perform time-stepped analysis of the static pattern to reveal temporal oscillation.
        Uses our framework's temporal-spatial mapping to identify patterns over time.
        """
        if not hasattr(self, 'digital_root_map'):
            st.error("Digital root map not calculated. Call calculate_digital_root_map first.")
            return False
            
        # We'll simulate different time steps by applying various transformations
        # to the original image, mimicking how the pattern might evolve over time
        time_stepped_results = []
        
        for t in range(self.time_steps):
            # Apply a transformation based on the time step
            # We use different mathematical operations to simulate how the pattern
            # might change over time steps
            
            # Initialize with the original digital root map
            time_step_map = self.digital_root_map.copy()
            
            # Apply a transformation specific to this time step
            if t > 0:
                # Phase shift based on Tesla numbers and digital root
                shift_factor = (t * 3) % 9  # Will cycle through 3, 6, 9, 3, 6, 9, ...
                
                # Apply a transformation that preserves digital root properties
                # For Tesla nodes, apply special handling
                for i in range(time_step_map.shape[0]):
                    for j in range(time_step_map.shape[1]):
                        dr = time_step_map[i, j]
                        
                        # Special handling for Tesla nodes
                        if dr in [3, 6, 9]:
                            # Tesla nodes transform according to the cycle 3->6->9->3
                            if dr == 3:
                                time_step_map[i, j] = 6
                            elif dr == 6:
                                time_step_map[i, j] = 9
                            else:  # dr == 9
                                time_step_map[i, j] = 3
                        else:
                            # Non-Tesla nodes transform by adding the shift factor
                            # and then taking the digital root
                            time_step_map[i, j] = self.dr9_math.digital_root(dr + shift_factor)
            
            # Calculate Tesla node statistics for this time step
            tesla_3 = np.sum(time_step_map == 3)
            tesla_6 = np.sum(time_step_map == 6)
            tesla_9 = np.sum(time_step_map == 9)
            total_tesla = tesla_3 + tesla_6 + tesla_9
            total_nodes = time_step_map.size
            
            time_stepped_results.append({
                'time_step': t,
                'map': time_step_map,
                'tesla_3_count': tesla_3,
                'tesla_6_count': tesla_6,
                'tesla_9_count': tesla_9,
                'total_tesla_count': total_tesla,
                'tesla_ratio': total_tesla / total_nodes,
                'tesla_3_ratio': tesla_3 / total_nodes,
                'tesla_6_ratio': tesla_6 / total_nodes,
                'tesla_9_ratio': tesla_9 / total_nodes,
            })
        
        self.time_stepped_results = time_stepped_results
        return True
        
    def analyze_frequency_domain(self):
        """
        Analyze the pattern in the frequency domain to reveal hidden structures.
        """
        if not hasattr(self, 'digital_root_map'):
            st.error("Digital root map not calculated. Call calculate_digital_root_map first.")
            return False
            
        # Perform 2D FFT on the original image and digital root map
        self.img_fft = fftshift(fft2(self.processed_image))
        self.dr_fft = fftshift(fft2(self.digital_root_map))
        
        # Calculate magnitude spectrum (log scale for better visualization)
        self.img_fft_mag = np.log1p(np.abs(self.img_fft))
        self.dr_fft_mag = np.log1p(np.abs(self.dr_fft))
        
        # Analyze for circular/radial patterns in the frequency domain
        # These could indicate oscillatory behavior
        h, w = self.img_fft_mag.shape
        center_y, center_x = h // 2, w // 2
        
        # Create distance map from center
        y_indices, x_indices = np.ogrid[:h, :w]
        distance_map = np.sqrt((y_indices - center_y)**2 + (x_indices - center_x)**2)
        
        # Analyze energy distribution by radius
        max_radius = min(center_y, center_x)
        radius_bins = np.arange(0, max_radius, max_radius/20)  # 20 radius bins
        
        img_radial_energy = np.zeros(len(radius_bins)-1)
        dr_radial_energy = np.zeros(len(radius_bins)-1)
        
        for i in range(len(radius_bins)-1):
            r_min, r_max = radius_bins[i], radius_bins[i+1]
            mask = (distance_map >= r_min) & (distance_map < r_max)
            
            img_radial_energy[i] = np.mean(self.img_fft_mag[mask])
            dr_radial_energy[i] = np.mean(self.dr_fft_mag[mask])
        
        self.frequency_results = {
            'img_fft_mag': self.img_fft_mag,
            'dr_fft_mag': self.dr_fft_mag,
            'radius_bins': radius_bins[:-1],  # Center of each bin
            'img_radial_energy': img_radial_energy,
            'dr_radial_energy': dr_radial_energy,
        }
        
        return True
        
    def calculate_pattern_metrics(self):
        """
        Calculate various metrics about the pattern's energy oscillation characteristics.
        """
        if not hasattr(self, 'time_stepped_results'):
            st.error("Time-stepped analysis not performed. Call analyze_time_steps first.")
            return False
            
        metrics = {}
        
        # Calculate Tesla ratio variation over time
        tesla_ratios = [result['tesla_ratio'] for result in self.time_stepped_results]
        metrics['tesla_ratio_mean'] = np.mean(tesla_ratios)
        metrics['tesla_ratio_std'] = np.std(tesla_ratios)
        metrics['tesla_ratio_variation'] = metrics['tesla_ratio_std'] / metrics['tesla_ratio_mean'] if metrics['tesla_ratio_mean'] > 0 else 0
        
        # Calculate Tesla number distribution metrics
        tesla_3_ratios = [result['tesla_3_ratio'] for result in self.time_stepped_results]
        tesla_6_ratios = [result['tesla_6_ratio'] for result in self.time_stepped_results]
        tesla_9_ratios = [result['tesla_9_ratio'] for result in self.time_stepped_results]
        
        metrics['tesla_3_mean'] = np.mean(tesla_3_ratios)
        metrics['tesla_6_mean'] = np.mean(tesla_6_ratios)
        metrics['tesla_9_mean'] = np.mean(tesla_9_ratios)
        
        # Calculate the balance between Tesla numbers
        # Perfect balance would be 1:1:1 ratio between 3, 6, and 9
        total_tesla_mean = metrics['tesla_3_mean'] + metrics['tesla_6_mean'] + metrics['tesla_9_mean']
        if total_tesla_mean > 0:
            balance_3 = metrics['tesla_3_mean'] / total_tesla_mean
            balance_6 = metrics['tesla_6_mean'] / total_tesla_mean
            balance_9 = metrics['tesla_9_mean'] / total_tesla_mean
            
            # Perfect balance would give 0, complete imbalance would approach 1
            metrics['tesla_balance'] = 1 - (3 * min(balance_3, balance_6, balance_9))
        else:
            metrics['tesla_balance'] = 1.0
            
        # Oscillation metrics from cycles
        if hasattr(self, 'tesla_cycles'):
            metrics['cycle_count'] = len(self.cycles)
            metrics['tesla_cycle_count'] = len(self.tesla_cycles)
            metrics['tesla_cycle_ratio'] = metrics['tesla_cycle_count'] / metrics['cycle_count'] if metrics['cycle_count'] > 0 else 0
            
            # Average cycle length
            if metrics['cycle_count'] > 0:
                metrics['avg_cycle_length'] = np.mean([len(cycle) for cycle in self.cycles])
            else:
                metrics['avg_cycle_length'] = 0
                
            if metrics['tesla_cycle_count'] > 0:
                metrics['avg_tesla_cycle_length'] = np.mean([len(cycle) for cycle in self.tesla_cycles])
            else:
                metrics['avg_tesla_cycle_length'] = 0
        
        # DR9 alignment metrics
        dr_counts = np.zeros(10)  # 0-9
        for i in range(self.digital_root_map.shape[0]):
            for j in range(self.digital_root_map.shape[1]):
                dr = int(self.digital_root_map[i, j])
                if 0 <= dr <= 9:
                    dr_counts[dr] += 1
                    
        # Calculate digital root distribution
        total = np.sum(dr_counts)
        dr_distribution = dr_counts / total if total > 0 else np.zeros(10)
        
        # Calculate entropy of the distribution
        # Low entropy means more organized pattern
        non_zero_probs = dr_distribution[dr_distribution > 0]
        entropy = -np.sum(non_zero_probs * np.log2(non_zero_probs))
        metrics['digital_root_entropy'] = entropy
        
        # Calculate tesla dominance - what percentage of values are tesla numbers
        metrics['tesla_dominance'] = (dr_counts[3] + dr_counts[6] + dr_counts[9]) / total if total > 0 else 0
        
        self.pattern_metrics = metrics
        return True
    
    def run_full_analysis(self, downsample_factor=None):
        """
        Run the complete analysis pipeline.
        
        Args:
            downsample_factor: Factor to downsample the image (None = no downsampling)
        
        Returns:
            Dictionary with all analysis results
        """
        if self.image_data is None:
            st.error("No image data loaded.")
            return False
            
        # Run the analysis pipeline
        if not self.preprocess_image(downsample_factor):
            return False
            
        if not self.calculate_digital_root_map():
            return False
            
        if not self.identify_tesla_nodes():
            return False
            
        if not self.calculate_energy_pathways():
            return False
            
        if not self.identify_oscillation_cycles():
            return False
            
        if not self.analyze_time_steps():
            return False
            
        if not self.analyze_frequency_domain():
            return False
            
        if not self.calculate_pattern_metrics():
            return False
            
        # Compile all results
        analysis_results = {
            'image_shape': self.image_data.shape,
            'processed_shape': self.processed_image.shape,
            'digital_root_map': self.digital_root_map,
            'tesla_node_ratio': self.tesla_node_ratio,
            'tesla_cycles': self.tesla_cycles if hasattr(self, 'tesla_cycles') else [],
            'time_stepped_results': self.time_stepped_results,
            'frequency_results': self.frequency_results,
            'pattern_metrics': self.pattern_metrics,
        }
        
        self.analysis_results = analysis_results
        return analysis_results
    
    def visualize_results(self):
        """Create visualizations of the analysis results."""
        if not hasattr(self, 'analysis_results'):
            st.error("Analysis not performed yet. Call run_full_analysis first.")
            return False
            
        # Create a figure for visualizing Tesla nodes
        fig_tesla = plt.figure(figsize=(12, 10))
        plt.subplot(2, 2, 1)
        plt.imshow(self.processed_image, cmap='gray')
        plt.title('Processed Image')
        plt.colorbar()
        
        plt.subplot(2, 2, 2)
        plt.imshow(self.digital_root_map, cmap='viridis')
        plt.title('Digital Root Map')
        plt.colorbar()
        
        # Create a composite image showing Tesla nodes
        tesla_img = np.zeros((*self.digital_root_map.shape, 3), dtype=np.uint8)
        tesla_img[self.tesla_nodes_3] = [255, 0, 0]    # Red for 3
        tesla_img[self.tesla_nodes_6] = [0, 255, 0]    # Green for 6
        tesla_img[self.tesla_nodes_9] = [0, 0, 255]    # Blue for 9
        
        plt.subplot(2, 2, 3)
        plt.imshow(tesla_img)
        plt.title('Tesla Nodes (3=Red, 6=Green, 9=Blue)')
        
        plt.subplot(2, 2, 4)
        plt.imshow(self.energy_flow, cmap='hot')
        plt.title('Energy Flow')
        plt.colorbar()
        
        plt.tight_layout()
        
        # Create energy pathway visualization
        energy_pathway_fig = plt.figure(figsize=(10, 8))
        
        # Create a custom colormap
        cmap = plt.cm.viridis
        pathway_img = self.energy_flow / np.max(self.energy_flow)
        
        plt.imshow(pathway_img, cmap=cmap)
        plt.title('Energy Oscillation Pathways')
        plt.colorbar(label='Normalized Energy Flow')
        
        # Highlight the top cycles if available
        if hasattr(self, 'tesla_cycles') and len(self.tesla_cycles) > 0:
            # Show up to 5 top cycles
            for i, cycle in enumerate(self.tesla_cycles[:5]):
                cycle_y = [node[0] for node in cycle]
                cycle_x = [node[1] for node in cycle]
                plt.plot(cycle_x, cycle_y, marker='o', linewidth=2, 
                         label=f'Cycle {i+1} (Length {len(cycle)})')
        
        plt.legend()
        plt.tight_layout()
        
        # Create time step visualization
        time_step_fig = plt.figure(figsize=(15, 10))
        
        num_time_steps = len(self.time_stepped_results)
        cols = min(4, num_time_steps)
        rows = (num_time_steps + cols - 1) // cols
        
        for t, result in enumerate(self.time_stepped_results):
            plt.subplot(rows, cols, t+1)
            plt.imshow(result['map'], cmap='viridis')
            plt.title(f'Time Step {t}')
            if t % cols == 0:
                plt.ylabel('Tesla Ratio: {:.2f}'.format(result['tesla_ratio']))
            plt.xticks([])
            plt.yticks([])
        
        plt.tight_layout()
        
        # Create a frequency domain visualization
        freq_fig = plt.figure(figsize=(12, 10))
        
        plt.subplot(2, 2, 1)
        plt.imshow(self.img_fft_mag, cmap='viridis')
        plt.title('Original Image - Frequency Domain')
        plt.colorbar()
        
        plt.subplot(2, 2, 2)
        plt.imshow(self.dr_fft_mag, cmap='viridis')
        plt.title('Digital Root Map - Frequency Domain')
        plt.colorbar()
        
        plt.subplot(2, 2, 3)
        plt.plot(self.frequency_results['radius_bins'], self.frequency_results['img_radial_energy'])
        plt.title('Original Image - Radial Energy')
        plt.xlabel('Radius from Center')
        plt.ylabel('Energy')
        
        plt.subplot(2, 2, 4)
        plt.plot(self.frequency_results['radius_bins'], self.frequency_results['dr_radial_energy'])
        plt.title('Digital Root Map - Radial Energy')
        plt.xlabel('Radius from Center')
        plt.ylabel('Energy')
        
        plt.tight_layout()
        
        # Create a metrics summary visualization
        metrics_fig = plt.figure(figsize=(12, 8))
        
        # Bar chart of key metrics
        metrics = self.pattern_metrics
        metrics_to_show = [
            ('tesla_dominance', 'Tesla Dominance'),
            ('tesla_balance', 'Tesla Balance'),
            ('digital_root_entropy', 'DR Entropy'),
            ('tesla_ratio_variation', 'Tesla Ratio Variation')
        ]
        
        metric_values = [metrics[key] for key, _ in metrics_to_show]
        metric_labels = [label for _, label in metrics_to_show]
        
        plt.bar(metric_labels, metric_values)
        plt.ylim(0, 1)
        plt.title('Pattern Metrics')
        plt.ylabel('Value (0-1 scale)')
        
        for i, v in enumerate(metric_values):
            plt.text(i, v + 0.02, '{:.3f}'.format(v), ha='center')
        
        plt.tight_layout()
        
        # Return all visualization figures
        return {
            'tesla_nodes': fig_tesla,
            'energy_pathways': energy_pathway_fig,
            'time_steps': time_step_fig,
            'frequency_domain': freq_fig,
            'metrics': metrics_fig
        }
    
    def create_interactive_visualizations(self):
        """Create interactive Plotly visualizations for Streamlit."""
        if not hasattr(self, 'analysis_results'):
            st.error("Analysis not performed yet. Call run_full_analysis first.")
            return False
            
        visualizations = {}
        
        # Create interactive Tesla node visualization
        fig_tesla = make_subplots(
            rows=2, cols=2,
            subplot_titles=['Processed Image', 'Digital Root Map', 'Tesla Nodes', 'Energy Flow']
        )
        
        # Processed image
        fig_tesla.add_trace(
            go.Heatmap(z=self.processed_image, colorscale='Greys'),
            row=1, col=1
        )
        
        # Digital root map
        fig_tesla.add_trace(
            go.Heatmap(z=self.digital_root_map, colorscale='Viridis'),
            row=1, col=2
        )
        
        # Tesla nodes - create a composite image
        h, w = self.digital_root_map.shape
        tesla_img = np.zeros((h, w, 3), dtype=np.uint8)
        tesla_img[self.tesla_nodes_3] = [255, 0, 0]    # Red for 3
        tesla_img[self.tesla_nodes_6] = [0, 255, 0]    # Green for 6
        tesla_img[self.tesla_nodes_9] = [0, 0, 255]    # Blue for 9
        
        # Convert RGB to plotly format
        tesla_r = tesla_img[:, :, 0]
        tesla_g = tesla_img[:, :, 1]
        tesla_b = tesla_img[:, :, 2]
        
        fig_tesla.add_trace(
            go.Image(z=tesla_img),
            row=2, col=1
        )
        
        # Energy flow
        fig_tesla.add_trace(
            go.Heatmap(z=self.energy_flow, colorscale='Hot'),
            row=2, col=2
        )
        
        fig_tesla.update_layout(
            title='Tesla Node Analysis',
            height=800, width=1000
        )
        
        visualizations['tesla_nodes'] = fig_tesla
        
        # Create time step visualization
        time_step_results = self.time_stepped_results
        
        # First, create a visualization of Tesla ratios over time
        time_steps = [result['time_step'] for result in time_step_results]
        tesla_3_ratios = [result['tesla_3_ratio'] for result in time_step_results]
        tesla_6_ratios = [result['tesla_6_ratio'] for result in time_step_results]
        tesla_9_ratios = [result['tesla_9_ratio'] for result in time_step_results]
        total_tesla_ratios = [result['tesla_ratio'] for result in time_step_results]
        
        fig_time = go.Figure()
        
        fig_time.add_trace(go.Scatter(
            x=time_steps, y=tesla_3_ratios,
            mode='lines+markers', name='DR = 3',
            line=dict(color='red', width=2)
        ))
        
        fig_time.add_trace(go.Scatter(
            x=time_steps, y=tesla_6_ratios,
            mode='lines+markers', name='DR = 6',
            line=dict(color='green', width=2)
        ))
        
        fig_time.add_trace(go.Scatter(
            x=time_steps, y=tesla_9_ratios,
            mode='lines+markers', name='DR = 9',
            line=dict(color='blue', width=2)
        ))
        
        fig_time.add_trace(go.Scatter(
            x=time_steps, y=total_tesla_ratios,
            mode='lines+markers', name='Total Tesla',
            line=dict(color='purple', width=3, dash='dash')
        ))
        
        fig_time.update_layout(
            title='Tesla Number Ratios Over Time Steps',
            xaxis_title='Time Step',
            yaxis_title='Ratio of Nodes',
            legend_title='Digital Root',
            height=500, width=800
        )
        
        visualizations['time_step_ratios'] = fig_time
        
        # Create a radial energy visualization
        radius_bins = self.frequency_results['radius_bins']
        img_energy = self.frequency_results['img_radial_energy']
        dr_energy = self.frequency_results['dr_radial_energy']
        
        fig_radial = go.Figure()
        
        fig_radial.add_trace(go.Scatter(
            x=radius_bins, y=img_energy,
            mode='lines', name='Original Image',
            line=dict(color='blue', width=2)
        ))
        
        fig_radial.add_trace(go.Scatter(
            x=radius_bins, y=dr_energy,
            mode='lines', name='Digital Root Map',
            line=dict(color='red', width=2)
        ))
        
        fig_radial.update_layout(
            title='Radial Energy Distribution in Frequency Domain',
            xaxis_title='Radius from Center',
            yaxis_title='Energy Magnitude (log scale)',
            height=500, width=800
        )
        
        visualizations['radial_energy'] = fig_radial
        
        # Create a metrics visualization
        metrics = self.pattern_metrics
        
        # Bar chart of key metrics
        metrics_to_show = [
            ('tesla_dominance', 'Tesla Dominance'),
            ('tesla_balance', 'Tesla Balance'),
            ('digital_root_entropy', 'DR Entropy'),
            ('tesla_ratio_variation', 'Tesla Ratio Variation')
        ]
        
        metric_values = [metrics[key] for key, _ in metrics_to_show]
        metric_labels = [label for _, label in metrics_to_show]
        
        fig_metrics = go.Figure(go.Bar(
            x=metric_labels,
            y=metric_values,
            text=[f'{v:.3f}' for v in metric_values],
            textposition='auto',
            marker_color=['rgba(58, 71, 80, 0.6)' for _ in metric_values]
        ))
        
        fig_metrics.update_layout(
            title='Pattern Energy Oscillation Metrics',
            yaxis=dict(range=[0, 1]),
            height=500, width=800
        )
        
        visualizations['metrics'] = fig_metrics
        
        return visualizations


def render_static_pattern_analyzer_tab():
    """Render the static pattern analyzer tab in Streamlit."""
    st.title("Static Pattern Energy Oscillation Analyzer")
    
    st.markdown("""
    This analyzer identifies potential energy oscillation pathways and cycles in static patterns.
    Upload a static pattern image to analyze it with our DR9 mathematical framework.
    """)
    
    # File uploader for image
    uploaded_file = st.file_uploader("Upload a static pattern image", type=['png', 'jpg', 'jpeg'])
    
    # Analysis parameters
    with st.expander("Analysis Settings"):
        downsample = st.slider("Downsample Factor (1 = no downsampling)", 
                              min_value=1, max_value=8, value=2)
        time_steps = st.slider("Time Steps", min_value=3, max_value=18, value=9)
        st.info("Higher time steps allows for more detailed temporal analysis but takes longer.")
    
    if uploaded_file is not None:
        # Display the uploaded image
        image_bytes = uploaded_file.getvalue()
        st.image(image_bytes, caption="Uploaded Image", use_container_width=True)
        
        if st.button("Run Analysis"):
            with st.spinner("Analyzing static pattern..."):
                # Create analyzer and run analysis
                analyzer = StaticPatternAnalyzer(time_steps=time_steps)
                analyzer.load_image_from_bytes(image_bytes)
                
                # Run the full analysis
                downsample_factor = downsample if downsample > 1 else None
                results = analyzer.run_full_analysis(downsample_factor=downsample_factor)
                
                if results:
                    # Create visualizations
                    visualizations = analyzer.create_interactive_visualizations()
                    
                    # Display the results
                    st.subheader("Analysis Results")
                    
                    # Image summary
                    st.write(f"Original Image Shape: {results['image_shape']}")
                    st.write(f"Processed Image Shape: {results['processed_shape']}")
                    st.write(f"Tesla Node Ratio: {results['tesla_node_ratio']:.3f}")
                    
                    # Display main visualizations
                    st.plotly_chart(visualizations['tesla_nodes'], use_container_width=True)
                    
                    # Time step analysis
                    st.subheader("Temporal Analysis")
                    st.write("This shows how the pattern's energy configuration changes over time steps.")
                    st.plotly_chart(visualizations['time_step_ratios'], use_container_width=True)
                    
                    # Frequency domain analysis
                    st.subheader("Frequency Domain Analysis")
                    st.write("This reveals hidden oscillatory structures in the pattern.")
                    st.plotly_chart(visualizations['radial_energy'], use_container_width=True)
                    
                    # Metrics summary
                    st.subheader("Pattern Metrics")
                    st.write("These metrics quantify the pattern's energy oscillation characteristics.")
                    st.plotly_chart(visualizations['metrics'], use_container_width=True)
                    
                    # Detailed metrics
                    with st.expander("Detailed Metrics"):
                        metrics_df = pd.DataFrame({
                            'Metric': list(results['pattern_metrics'].keys()),
                            'Value': list(results['pattern_metrics'].values())
                        })
                        st.dataframe(metrics_df)
                    
                    # Tesla cycles
                    st.subheader("Energy Oscillation Cycles")
                    st.write(f"Found {len(results['tesla_cycles'])} significant oscillation cycles.")
                    
                    if results['tesla_cycles']:
                        for i, cycle in enumerate(results['tesla_cycles'][:5]):  # Show top 5
                            st.write(f"Cycle {i+1}: Length = {len(cycle)}")
                            
                    # Interpretation
                    st.subheader("Pattern Interpretation")
                    
                    # Generate interpretations based on the metrics
                    metrics = results['pattern_metrics']
                    
                    if metrics['tesla_dominance'] > 0.4:
                        st.success("**High Tesla Dominance**: This pattern shows strong alignment with Tesla numbers (3,6,9), indicating efficient energy pathways.")
                    else:
                        st.info("**Moderate Tesla Dominance**: This pattern shows some alignment with Tesla numbers (3,6,9).")
                    
                    if metrics['tesla_balance'] < 0.3:
                        st.success("**Excellent Tesla Balance**: The Tesla numbers (3,6,9) are well-balanced, suggesting stable energy oscillation.")
                    else:
                        st.info("**Moderate Tesla Balance**: There is some imbalance between the Tesla numbers, which may affect stability.")
                    
                    if metrics['digital_root_entropy'] < 2.0:
                        st.success("**Low Digital Root Entropy**: The pattern shows organized structure with low entropy.")
                    else:
                        st.info("**Normal Digital Root Entropy**: The pattern shows typical entropy levels.")
                    
                    if len(results['tesla_cycles']) > 10:
                        st.success("**Rich Cycle Structure**: The pattern contains many oscillation cycles, suggesting complex energy dynamics.")
                    else:
                        st.info("**Moderate Cycle Structure**: The pattern contains some oscillation cycles.")
                    
                    # Overall summary based on the metrics
                    avg_quality = (
                        (1 - metrics['tesla_balance']) +
                        metrics['tesla_dominance'] +
                        (1 - min(1, metrics['digital_root_entropy'] / 3)) +
                        min(1, len(results['tesla_cycles']) / 20)
                    ) / 4
                    
                    st.subheader("Overall Pattern Quality")
                    quality_text = "Low"
                    if avg_quality > 0.7:
                        quality_text = "Excellent"
                    elif avg_quality > 0.5:
                        quality_text = "Good"
                    elif avg_quality > 0.3:
                        quality_text = "Moderate"
                        
                    st.write(f"**Pattern Quality Score**: {avg_quality:.2f} ({quality_text})")
                    st.write(f"This static pattern would be {'highly suitable' if avg_quality > 0.6 else 'somewhat suitable'} for energy oscillation pathway analysis in our framework.")
                    
                    # Additional notes
                    st.info("""
                    **Note**: This analysis examines the pattern's potential for forming energy oscillation pathways using our Digital Root 9 mathematical framework. High scores indicate patterns that would work well with our toroidal logic system for efficient energy/information transfer.
                    """)


if __name__ == "__main__":
    # This code will run if you run this file directly
    st.set_page_config(page_title="Static Pattern Analyzer", layout="wide")
    render_static_pattern_analyzer_tab()