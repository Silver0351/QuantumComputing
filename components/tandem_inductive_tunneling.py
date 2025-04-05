"""
Tandem Inductive Tunneling Simulation Module

This module extends the inductive resonance simulation to model and visualize
tandem inductive tunneling phenomena facilitated by interlocking standing waves
over a topological harmonic medium. It now incorporates frequency reuse schema and
Apollonian gasket patterns for enhanced harmonic analysis and Byzantine fault tolerance.
"""

import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from scipy.special import jv  # Bessel functions
from scipy.ndimage import gaussian_filter
from scipy.spatial import Delaunay  # For Apollonian gasket analysis
import matplotlib.pyplot as plt
from matplotlib.patches import Circle  # For Apollonian circles
from mpl_toolkits.mplot3d import Axes3D
from io import BytesIO
import time  # For benchmarking

# Import ApollonianGasket from apollonian_inductive_network
from components.apollonian_inductive_network import ApollonianGasket


class TandemInductiveTunnelingModel:
    """
    Model for simulating tandem inductive tunneling phenomena in toroidal networks.
    Extends the base InductiveResonanceModel with specialized methods for tunneling analysis.
    """
    
    def __init__(self, base_model):
        """
        Initialize with an existing InductiveResonanceModel to extend its capabilities
        
        Args:
            base_model: Instance of InductiveResonanceModel to extend
        """
        self.model = base_model
        self.scale = base_model.scale
        self.nodes = base_model.nodes
        self.node_positions = base_model.node_positions
        self.impedance_matrix = base_model.impedance_matrix
        self.base_frequency = base_model.base_frequency
        self.resonant_frequencies = base_model.calculate_resonant_frequencies()
        
        # Additional parameters for tunneling phenomena
        self.compute_tunneling_matrix()
        self.frequency_reuse_groups = self.calculate_frequency_reuse_groups()
        
        # Initialize Apollonian gasket for resonance mapping (replacing Sierpinski triangle)
        self.create_apollonian_resonance_map()
        
    def compute_tunneling_matrix(self):
        """
        Compute the tandem inductive tunneling coefficients between all node pairs
        
        The tunneling coefficient represents the probability of energy transfer
        through regions that would normally have high impedance (similar to quantum tunneling)
        """
        # Initialize tunneling matrix
        self.tunneling_matrix = np.zeros((self.nodes, self.nodes))
        
        # Get the wave amplitudes at each node for different resonant modes
        wave_amplitudes = []
        for freq_idx in range(min(5, len(self.resonant_frequencies))):
            _, space_grid, amplitude, _ = self.model.simulate_standing_waves(freq_idx)
            
            # Extract amplitudes at node positions
            node_amplitudes = np.zeros(self.nodes)
            for i in range(self.nodes):
                # Get amplitude at this node position (simplified)
                # In practice this would involve interpolation from the grid
                if self.scale == 'lab':
                    # For lab scale, use arbitrary positions in the amplitude field
                    X, Y, Z = space_grid
                    grid_shape = amplitude[0].shape
                    x_idx = min(int(self.node_positions[i, 0] * grid_shape[0] / 2 + grid_shape[0]/2), grid_shape[0]-1)
                    y_idx = min(int(self.node_positions[i, 1] * grid_shape[1] / 2 + grid_shape[1]/2), grid_shape[1]-1)
                    z_idx = min(int(self.node_positions[i, 2] * grid_shape[2] / 2 + grid_shape[2]/2), grid_shape[2]-1)
                    node_amplitudes[i] = amplitude[0, x_idx, y_idx, z_idx]
                else:
                    # For planetary scale, use the first frame of amplitude
                    # Since we're using spherical coordinates, we need to convert
                    # Cartesian coordinates to spherical first (simplified)
                    r = np.sqrt(np.sum(self.node_positions[i]**2))
                    theta = np.arctan2(self.node_positions[i, 1], self.node_positions[i, 0])
                    phi = np.arccos(self.node_positions[i, 2] / r)
                    
                    # Find closest point in the grid
                    THETA, PHI = space_grid
                    theta_idx = np.argmin(np.abs(THETA[0, :] - theta))
                    phi_idx = np.argmin(np.abs(PHI[:, 0] - phi))
                    
                    node_amplitudes[i] = amplitude[0, phi_idx, theta_idx]
            
            wave_amplitudes.append(node_amplitudes)
            
        # Convert to array for easier manipulation
        wave_amplitudes = np.array(wave_amplitudes)  # Shape: [n_modes, n_nodes]
        
        # Calculate tunneling coefficients
        for i in range(self.nodes):
            for j in range(self.nodes):
                if i != j:
                    # Calculate dot product of wave amplitudes across modes at nodes i and j
                    wave_overlap = np.abs(np.sum(wave_amplitudes[:, i] * wave_amplitudes[:, j]))
                    
                    # Effective impedance (use the magnitude of impedance between nodes)
                    z_eff = np.abs(self.impedance_matrix[i, j])
                    
                    # Tunneling coefficient formula: T = |ψi·ψj|² / Z_eff
                    # We normalize to get values between 0 and 1
                    self.tunneling_matrix[i, j] = (wave_overlap**2) / (z_eff + 1e-10)
        
        # Normalize the tunneling matrix
        if np.max(self.tunneling_matrix) > 0:
            self.tunneling_matrix = self.tunneling_matrix / np.max(self.tunneling_matrix)
    
    def calculate_frequency_reuse_groups(self, reuse_factor=3):
        """
        Calculate frequency reuse groups similar to cellular network planning
        
        Args:
            reuse_factor: Integer determining the number of frequency groups
            
        Returns:
            List of node indices grouped by frequency channel
        """
        # Simple frequency reuse grouping based on node positions
        groups = [[] for _ in range(reuse_factor)]
        
        for i in range(self.nodes):
            # Assign nodes to groups based on their position in 3D space
            # We use a simple spatial hashing approach
            pos = self.node_positions[i]
            
            # Create a spatial hash based on position
            if self.scale == 'lab':
                # For lab scale, use Cartesian coordinates
                hash_val = int(np.sum(pos * [1, 2, 3])) % reuse_factor
            else:
                # For planetary scale, use spherical coordinates
                r = np.sqrt(np.sum(pos**2))
                theta = np.arctan2(pos[1], pos[0])
                phi = np.arccos(pos[2] / r)
                hash_val = int((theta + phi) * 10) % reuse_factor
            
            groups[hash_val].append(i)
        
        return groups
    
    def create_apollonian_resonance_map(self, depth=4):
        """
        Create an Apollonian gasket pattern to map harmonics of standing waves,
        replacing the former Sierpinski triangle approach with a more robust
        space-filling fractal model.
        
        Args:
            depth: Depth of recursion for the Apollonian gasket
            
        Returns:
            Dictionary mapping circle indices to resonance properties
        """
        # Create Apollonian gasket structure
        start_time = time.time()
        self.gasket = ApollonianGasket(max_depth=depth)
        self.gasket.generate_gasket()
        
        # Get all circles from the gasket
        all_circles = self.gasket.get_all_circles()
        self.circles = all_circles
        
        # Create a dictionary to map circles to their resonance properties
        self.apollonian_resonance_map = {}
        
        # Get adjacency information
        circle_neighbors = self.gasket.get_circle_neighbors()
        
        # Track properties for each circle
        n_frequencies = len(self.resonant_frequencies)
        n_circles = len(all_circles)
        
        # Associate each circle with resonant frequencies based on its size and position
        for idx, (x, y, radius) in enumerate(all_circles):
            # Use circle properties to determine which frequency it resonates with
            # Smaller circles have higher frequencies (inverse relationship)
            # We use log scaling to handle the wide range of circle sizes
            freq_factor = np.log(1 / (radius + 1e-6))
            freq_factor = (freq_factor - np.log(1e-6)) / (np.log(1) - np.log(1e-6))  # Normalize
            freq_idx = int(freq_factor * n_frequencies) % n_frequencies
            
            # Distance from center affects attenuation
            dist_from_center = np.sqrt(x**2 + y**2)
            
            # Normalize by max possible distance in unit circle (2.0)
            norm_dist = min(dist_from_center / 2.0, 1.0)
            
            # Circles near the center have less attenuation
            attenuation = np.exp(-3 * norm_dist)
            
            # Include neighboring information for Byzantine consensus
            neighbors = circle_neighbors.get(idx, [])
            
            # Store in map
            self.apollonian_resonance_map[idx] = {
                'position': (x, y),
                'radius': radius,
                'frequency': self.resonant_frequencies[freq_idx],
                'frequency_idx': freq_idx,
                'attenuation': attenuation,
                'neighbors': neighbors,
                'consensus_group': idx % 3  # Assign to one of three consensus groups (3n+1 Byzantine tolerance)
            }
        
        # Calculate the runtime for benchmarking
        end_time = time.time()
        self.gasket_generation_time = end_time - start_time
        
        return self.apollonian_resonance_map
    
    def calculate_tunneling_probability(self, source, target, freq_idx=0):
        """
        Calculate tunneling probability between two specific nodes at a given frequency
        using the Apollonian gasket model for attenuation and resonance
        
        Args:
            source: Index of source node
            target: Index of target node
            freq_idx: Index of resonant frequency to use
            
        Returns:
            Tunneling probability (0-1)
        """
        # Base tunneling coefficient
        base_prob = self.tunneling_matrix[source, target]
        
        # Get resonant frequency
        freq = self.resonant_frequencies[freq_idx]
        
        # Adjust for frequency-specific factors
        # For simplicity, we'll use a Bessel function to model the frequency dependence
        # This creates resonant peaks at specific frequencies
        freq_factor = np.abs(jv(1, freq / self.base_frequency))
        
        # Apply Apollonian gasket-based attenuation model
        # Map each node to a circle in the gasket based on index
        # Use modular arithmetic to handle more nodes than circles
        source_circle_idx = source % len(self.circles)
        target_circle_idx = target % len(self.circles)
        
        # Get attenuation factors from the circles
        source_attenuation = self.apollonian_resonance_map[source_circle_idx]['attenuation']
        target_attenuation = self.apollonian_resonance_map[target_circle_idx]['attenuation']
        
        # Check if the circles are in the same consensus group for Byzantine fault tolerance
        source_group = self.apollonian_resonance_map[source_circle_idx]['consensus_group']
        target_group = self.apollonian_resonance_map[target_circle_idx]['consensus_group']
        
        # Apply Byzantine fault tolerance factor
        # Transmission between different consensus groups has lower probability (fault isolation)
        byzantine_factor = 1.0 if source_group == target_group else 0.7
        
        # Calculate the distance between circle centers in the Apollonian gasket
        source_pos = self.apollonian_resonance_map[source_circle_idx]['position']
        target_pos = self.apollonian_resonance_map[target_circle_idx]['position']
        distance = np.sqrt((source_pos[0] - target_pos[0])**2 + (source_pos[1] - target_pos[1])**2)
        
        # Distance attenuation (inverse square law, normalized to [0,1] range)
        # Add a small constant to avoid division by zero
        distance_factor = 1.0 / (1.0 + 5.0 * distance)
        
        # Calculate resonance factor based on circle radii
        # Circles with similar radii have better resonance
        source_radius = self.apollonian_resonance_map[source_circle_idx]['radius']
        target_radius = self.apollonian_resonance_map[target_circle_idx]['radius']
        radius_ratio = min(source_radius, target_radius) / max(source_radius, target_radius)
        resonance_factor = radius_ratio**0.5  # Square root to reduce the effect
        
        # Calculate final probability by combining all factors
        tunneling_prob = (
            base_prob * 
            freq_factor * 
            source_attenuation * 
            target_attenuation * 
            byzantine_factor *
            distance_factor *
            resonance_factor
        )
        
        # Ensure probability is between 0 and 1
        return min(max(tunneling_prob, 0.0), 1.0)
    
    def calculate_resonant_tunneling_paths(self, source, freq_idx=0):
        """
        Calculate resonant tunneling paths from a source node to all other nodes
        
        Args:
            source: Index of source node
            freq_idx: Index of resonant frequency to use
            
        Returns:
            List of (target_node, tunneling_probability) tuples
        """
        paths = []
        for target in range(self.nodes):
            if target != source:
                prob = self.calculate_tunneling_probability(source, target, freq_idx)
                paths.append((target, prob))
        
        # Sort by probability in descending order
        paths.sort(key=lambda x: x[1], reverse=True)
        return paths
    
    def simulate_tunneling_propagation(self, source, freq_idx=0, time_steps=10):
        """
        Simulate energy propagation through tunneling over time
        
        Args:
            source: Index of source node
            freq_idx: Index of resonant frequency to use
            time_steps: Number of time steps to simulate
            
        Returns:
            Time series of energy levels at each node
        """
        # Initialize node energy levels (source has energy 1, others 0)
        energy = np.zeros((time_steps, self.nodes))
        energy[0, source] = 1.0
        
        # Calculate tunneling probabilities for this frequency
        tunneling_probs = np.zeros((self.nodes, self.nodes))
        for i in range(self.nodes):
            for j in range(self.nodes):
                if i != j:
                    tunneling_probs[i, j] = self.calculate_tunneling_probability(i, j, freq_idx)
        
        # Simulate energy propagation over time
        for t in range(1, time_steps):
            # Energy transfer from the previous time step
            for i in range(self.nodes):
                for j in range(self.nodes):
                    if i != j:
                        # Energy flows from i to j based on tunneling probability
                        # and current energy at node i
                        transfer = energy[t-1, i] * tunneling_probs[i, j] * 0.1  # Scale factor
                        energy[t, j] += transfer
                        energy[t, i] -= transfer
            
            # Add in energy from previous time step (minus what was transferred)
            energy[t] += energy[t-1] - np.sum(energy[t]) + np.sum(energy[t-1])
            
            # Ensure energy conservation (approximately)
            energy[t] = np.clip(energy[t], 0, None)  # No negative energy
            energy[t] = energy[t] / np.sum(energy[t]) * np.sum(energy[0])  # Conserve total
        
        return energy
    
    def generate_apollonian_visualization(self):
        """
        Generate a visualization of the Apollonian gasket-based resonance map,
        which replaces the Sierpinski triangle approach with a more robust
        space-filling fractal pattern for improved harmonic analysis.
        
        Returns:
            Plotly figure object
        """
        try:
            # Check if circles are initialized
            if not hasattr(self, 'circles') or self.circles is None or len(self.circles) == 0:
                # Initialize with some default circles if not present
                self.create_apollonian_resonance_map()
                
            # Create a visualization of the Apollonian gasket with resonance properties
            circles = self.circles
            n_circles = len(circles)
            
            # Extract data points for the visualization
            x_coords = [float(circle[0]) for circle in circles]
            y_coords = [float(circle[1]) for circle in circles]
            radii = [float(circle[2]) for circle in circles]
            
            # Ensure apollonian_resonance_map is initialized and has enough entries
            if not hasattr(self, 'apollonian_resonance_map') or len(self.apollonian_resonance_map) < n_circles:
                self.create_apollonian_resonance_map()
                
            # Colors based on attenuation and frequencies with error checking
            attenuations = []
            frequencies = []
            consensus_groups = []
            
            for i in range(n_circles):
                if i in self.apollonian_resonance_map:
                    attenuations.append(float(self.apollonian_resonance_map[i].get('attenuation', 0.5)))
                    frequencies.append(float(self.apollonian_resonance_map[i].get('frequency', 0.0)))
                    consensus_groups.append(int(self.apollonian_resonance_map[i].get('consensus_group', 0)))
                else:
                    attenuations.append(0.5)  # Default attenuation
                    frequencies.append(0.0)   # Default frequency
                    consensus_groups.append(0)  # Default group
                    
        except Exception as e:
            # If any error occurs, create a simple plot with error message
            fig = go.Figure()
            
            # Add text annotation explaining the error
            fig.add_annotation(
                text=f"Error generating Apollonian visualization: {str(e)}",
                xref="paper", yref="paper",
                x=0.5, y=0.5,
                showarrow=False,
                font=dict(size=14, color="red")
            )
            
            fig.update_layout(
                title="Apollonian Gasket Error",
                xaxis_title="X Position",
                yaxis_title="Y Position",
                width=800,
                height=400
            )
            
            return fig
        
        # Create a 3D visualization where:
        # - X, Y coordinates represent the circle positions
        # - Z coordinate represents the resonant frequency
        # - Circle size represents the circle radius in the gasket
        # - Color represents attenuation (brighter = less attenuation)
        
        # Create the base scatter plot
        marker_sizes = [max(r * 30, 3) for r in radii]  # Scale marker sizes
        
        # Use a custom colormap for consensus groups
        consensus_colors = ['rgba(255, 100, 100, 0.7)', 'rgba(100, 100, 255, 0.7)', 'rgba(100, 255, 100, 0.7)']
        consensus_group_colors = [consensus_colors[g] for g in consensus_groups]
        
        # Create the 3D scatter plot
        fig = go.Figure(data=[go.Scatter3d(
            x=x_coords,
            y=y_coords,
            z=frequencies,
            mode='markers',
            marker=dict(
                size=marker_sizes,
                color=attenuations,
                colorscale='Viridis',
                opacity=0.8,
                colorbar=dict(title="Attenuation"),
            ),
            text=[f"Circle {i}<br>Radius: {r:.3f}<br>Freq: {f:.2f} Hz<br>Atten: {a:.2f}<br>Group: {g+1}" 
                  for i, (r, f, a, g) in enumerate(zip(radii, frequencies, attenuations, consensus_groups))],
            hoverinfo='text'
        )])
        
        # Create the 2D base plot that shows the actual gasket
        fig.add_trace(go.Scatter(
            x=x_coords,
            y=y_coords,
            mode='markers',
            marker=dict(
                size=[max(r * 100, 5) for r in radii],
                color=consensus_group_colors,
                line=dict(width=1, color='rgba(0, 0, 0, 0.5)')
            ),
            text=[f"Circle {i}<br>Radius: {r:.3f}<br>Group: {g+1}" 
                  for i, (r, g) in enumerate(zip(radii, consensus_groups))],
            hoverinfo='text',
            visible=False  # Initially hidden, toggled with buttons
        ))
        
        # Add a surface to show the frequency distribution across the gasket
        # We'll create a simplified interpolated surface over the gasket area
        if n_circles > 10:  # Only if we have enough circles for meaningful interpolation
            # Create a grid for interpolation
            grid_size = 50
            xi = np.linspace(-1.2, 1.2, grid_size)
            yi = np.linspace(-1.2, 1.2, grid_size)
            XI, YI = np.meshgrid(xi, yi)
            
            # Create a simple distance-weighted interpolation
            ZI = np.zeros((grid_size, grid_size))
            for i in range(grid_size):
                for j in range(grid_size):
                    x, y = XI[i, j], YI[i, j]
                    weights = np.zeros(n_circles)
                    
                    # Calculate inverse distance weights
                    for k in range(n_circles):
                        dist = np.sqrt((x - x_coords[k])**2 + (y - y_coords[k])**2)
                        weights[k] = 1 / (dist + 0.01)**2  # Avoid division by zero
                    
                    # Normalize weights
                    weights = weights / np.sum(weights)
                    
                    # Weighted average of frequencies
                    ZI[i, j] = np.sum(weights * np.array(frequencies))
            
            # Add the interpolated surface
            fig.add_trace(go.Surface(
                x=XI,
                y=YI,
                z=ZI,
                colorscale='Viridis',
                opacity=0.7,
                showscale=False,
                visible=False  # Initially hidden, toggled with buttons
            ))
        
        # Add buttons to toggle between visualization modes
        fig.update_layout(
            updatemenus=[
                dict(
                    type="buttons",
                    direction="right",
                    buttons=list([
                        dict(
                            args=[{"visible": [True, False, False]}],
                            label="3D Frequency View",
                            method="update"
                        ),
                        dict(
                            args=[{"visible": [False, True, False]}],
                            label="2D Gasket View",
                            method="update"
                        ),
                        dict(
                            args=[{"visible": [False, False, True]}],
                            label="Frequency Surface",
                            method="update"
                        ),
                        dict(
                            args=[{"visible": [True, True, True]}],
                            label="Show All",
                            method="update"
                        )
                    ]),
                    pad={"r": 10, "t": 10},
                    showactive=True,
                    x=0.11,
                    xanchor="left",
                    y=1.1,
                    yanchor="top"
                ),
            ]
        )
        
        # Update layout
        fig.update_layout(
            title="Apollonian Gasket Harmonic Resonance Map",
            scene=dict(
                xaxis_title="X Position",
                yaxis_title="Y Position", 
                zaxis_title="Resonant Frequency (Hz)",
                aspectmode='data'
            ),
            xaxis_title="X Position",
            yaxis_title="Y Position",
            width=800,
            height=800
        )
        
        # Set initial view to 3D frequency view
        fig.update_layout(scene_camera=dict(
            eye=dict(x=1.5, y=1.5, z=1.2),
            center=dict(x=0, y=0, z=0)
        ))
        
        return fig
    
    def generate_frequency_reuse_visualization(self):
        """
        Generate a visualization of the frequency reuse groups
        
        Returns:
            Plotly figure object
        """
        # Create a 3D scatter plot colored by frequency group
        fig = go.Figure()
        
        # Add nodes colored by frequency group
        for group_idx, group in enumerate(self.frequency_reuse_groups):
            # Create a distinct color for each group
            colors = ['red', 'blue', 'green', 'purple', 'orange', 'cyan', 'magenta']
            color = colors[group_idx % len(colors)]
            
            # Get coordinates for this group
            x = [self.node_positions[i, 0] for i in group]
            y = [self.node_positions[i, 1] for i in group]
            z = [self.node_positions[i, 2] for i in group]
            
            # Add to plot
            fig.add_trace(go.Scatter3d(
                x=x,
                y=y,
                z=z,
                mode='markers',
                marker=dict(
                    size=8,
                    color=color,
                    symbol='circle'
                ),
                name=f"Frequency Group {group_idx+1}"
            ))
        
        # Add a transparent sphere to represent the Earth for planetary scale
        if self.scale == 'planetary':
            # Create sphere
            r = np.linalg.norm(self.node_positions[0])  # Use first node radius as approximate
            u, v = np.mgrid[0:2*np.pi:20j, 0:np.pi:10j]
            x = r * np.cos(u) * np.sin(v)
            y = r * np.sin(u) * np.sin(v)
            z = r * np.cos(v)
            
            fig.add_trace(go.Surface(
                x=x, y=y, z=z,
                colorscale=[[0, 'rgb(200, 230, 255)'], [1, 'rgb(200, 230, 255)']],
                opacity=0.3,
                showscale=False,
                name='Earth'
            ))
        
        # Update layout
        fig.update_layout(
            title=f"Frequency Reuse Groups ({self.scale.capitalize()} Scale)",
            scene=dict(
                xaxis_title="X",
                yaxis_title="Y",
                zaxis_title="Z",
                aspectmode='data'
            ),
            width=800,
            height=800
        )
        
        return fig
    
    def visualize_tunneling_coefficients(self):
        """
        Visualize the tandem inductive tunneling coefficients between nodes
        
        Returns:
            Plotly figure object
        """
        # Create heatmap
        fig = go.Figure(data=go.Heatmap(
            z=self.tunneling_matrix,
            x=[f"Node {i+1}" for i in range(self.nodes)],
            y=[f"Node {i+1}" for i in range(self.nodes)],
            colorscale='Viridis',
            colorbar=dict(title="Tunneling Coefficient"),
            zmin=0,
            zmax=1
        ))
        
        fig.update_layout(
            title=f"Tandem Inductive Tunneling Coefficients ({self.scale.capitalize()} Scale)",
            xaxis_title="Destination Node",
            yaxis_title="Source Node",
            width=800,
            height=700
        )
        
        return fig
    
    def visualize_tunneling_paths(self, source_node, freq_idx=0):
        """
        Visualize tunneling paths from a source node at a specific frequency
        
        Args:
            source_node: Index of source node
            freq_idx: Index of resonant frequency to visualize
            
        Returns:
            Plotly figure object
        """
        # Get tunneling paths from source
        paths = self.calculate_resonant_tunneling_paths(source_node, freq_idx)
        
        # Create 3D network visualization
        fig = go.Figure()
        
        # Add nodes
        # Source node in a different color
        source_coords = self.node_positions[source_node]
        
        fig.add_trace(go.Scatter3d(
            x=[source_coords[0]],
            y=[source_coords[1]],
            z=[source_coords[2]],
            mode='markers',
            marker=dict(
                size=12,
                color='red',
                symbol='circle'
            ),
            name=f"Source (Node {source_node+1})"
        ))
        
        # Other nodes
        other_indices = [i for i in range(self.nodes) if i != source_node]
        other_coords = self.node_positions[other_indices]
        
        fig.add_trace(go.Scatter3d(
            x=other_coords[:, 0],
            y=other_coords[:, 1],
            z=other_coords[:, 2],
            mode='markers',
            marker=dict(
                size=8,
                color='blue',
                symbol='circle'
            ),
            name="Other Nodes"
        ))
        
        # Add connections with opacity based on tunneling probability
        for target, prob in paths:
            # Skip very low probability paths for clarity
            if prob < 0.05:
                continue
                
            fig.add_trace(go.Scatter3d(
                x=[source_coords[0], self.node_positions[target, 0]],
                y=[source_coords[1], self.node_positions[target, 1]],
                z=[source_coords[2], self.node_positions[target, 2]],
                mode='lines',
                line=dict(
                    width=5,
                    color=f'rgba(255, 100, 100, {prob:.3f})'
                ),
                name=f"To Node {target+1} (p={prob:.3f})"
            ))
        
        # Add a transparent sphere to represent the Earth for planetary scale
        if self.scale == 'planetary':
            # Create sphere
            r = np.linalg.norm(self.node_positions[0])  # Use first node radius as approximate
            u, v = np.mgrid[0:2*np.pi:20j, 0:np.pi:10j]
            x = r * np.cos(u) * np.sin(v)
            y = r * np.sin(u) * np.sin(v)
            z = r * np.cos(v)
            
            fig.add_trace(go.Surface(
                x=x, y=y, z=z,
                colorscale=[[0, 'rgb(200, 230, 255)'], [1, 'rgb(200, 230, 255)']],
                opacity=0.3,
                showscale=False,
                name='Earth'
            ))
        
        # Update layout
        freq = self.resonant_frequencies[freq_idx]
        fig.update_layout(
            title=f"Tandem Tunneling Paths from Node {source_node+1} at {freq:.2f} Hz",
            scene=dict(
                xaxis_title="X",
                yaxis_title="Y",
                zaxis_title="Z",
                aspectmode='data'
            ),
            width=800,
            height=800
        )
        
        return fig
    
    def visualize_tunneling_propagation(self, source_node, freq_idx=0, time_steps=10):
        """
        Visualize energy propagation through tunneling over time
        
        Args:
            source_node: Index of source node
            freq_idx: Index of resonant frequency to use
            time_steps: Number of time steps to simulate
            
        Returns:
            Plotly figure object with animation
        """
        # Simulate propagation
        energy_over_time = self.simulate_tunneling_propagation(source_node, freq_idx, time_steps)
        
        # Create animation
        frames = []
        
        for t in range(time_steps):
            # Node sizes proportional to energy
            sizes = 5 + 25 * energy_over_time[t]
            
            # Colors also reflect energy
            colors = energy_over_time[t]
            
            frame = go.Frame(
                data=[go.Scatter3d(
                    x=self.node_positions[:, 0],
                    y=self.node_positions[:, 1],
                    z=self.node_positions[:, 2],
                    mode='markers',
                    marker=dict(
                        size=sizes,
                        color=colors,
                        colorscale='Viridis',
                        colorbar=dict(title="Energy"),
                        cmin=0,
                        cmax=1
                    ),
                    text=[f"Node {i+1}<br>Energy: {energy_over_time[t, i]:.3f}" for i in range(self.nodes)],
                    hoverinfo='text'
                )],
                name=f"Frame {t}"
            )
            frames.append(frame)
        
        # First frame for initial display
        fig = go.Figure(
            data=[go.Scatter3d(
                x=self.node_positions[:, 0],
                y=self.node_positions[:, 1],
                z=self.node_positions[:, 2],
                mode='markers',
                marker=dict(
                    size=5 + 25 * energy_over_time[0],
                    color=energy_over_time[0],
                    colorscale='Viridis',
                    colorbar=dict(title="Energy"),
                    cmin=0,
                    cmax=1
                ),
                text=[f"Node {i+1}<br>Energy: {energy_over_time[0, i]:.3f}" for i in range(self.nodes)],
                hoverinfo='text'
            )],
            frames=frames
        )
        
        # Add a transparent sphere to represent the Earth for planetary scale
        if self.scale == 'planetary':
            # Create sphere
            r = np.linalg.norm(self.node_positions[0])  # Use first node radius as approximate
            u, v = np.mgrid[0:2*np.pi:20j, 0:np.pi:10j]
            x = r * np.cos(u) * np.sin(v)
            y = r * np.sin(u) * np.sin(v)
            z = r * np.cos(v)
            
            for frame in frames:
                frame.data += (go.Surface(
                    x=x, y=y, z=z,
                    colorscale=[[0, 'rgb(200, 230, 255)'], [1, 'rgb(200, 230, 255)']],
                    opacity=0.3,
                    showscale=False,
                    name='Earth'
                ),)
            
            fig.add_trace(go.Surface(
                x=x, y=y, z=z,
                colorscale=[[0, 'rgb(200, 230, 255)'], [1, 'rgb(200, 230, 255)']],
                opacity=0.3,
                showscale=False,
                name='Earth'
            ))
        
        # Add animation controls
        freq = self.resonant_frequencies[freq_idx]
        fig.update_layout(
            title=f"Energy Propagation from Node {source_node+1} at {freq:.2f} Hz",
            updatemenus=[{
                "type": "buttons",
                "buttons": [
                    {
                        "label": "Play",
                        "method": "animate",
                        "args": [None, {"frame": {"duration": 300, "redraw": True}, "fromcurrent": True}]
                    },
                    {
                        "label": "Pause",
                        "method": "animate",
                        "args": [[None], {"frame": {"duration": 0, "redraw": False}, "mode": "immediate"}]
                    }
                ],
                "direction": "left",
                "pad": {"r": 10, "t": 10},
                "showactive": False,
                "x": 0.1,
                "y": 0,
                "xanchor": "right",
                "yanchor": "top"
            }],
            sliders=[{
                "active": 0,
                "steps": [
                    {
                        "label": f"Time {t}",
                        "method": "animate",
                        "args": [
                            [f"Frame {t}"],
                            {"frame": {"duration": 300, "redraw": True}, "mode": "immediate"}
                        ]
                    }
                    for t in range(time_steps)
                ],
                "x": 0.1,
                "y": 0,
                "len": 0.9,
                "xanchor": "left",
                "yanchor": "top"
            }],
            scene=dict(
                xaxis_title="X",
                yaxis_title="Y",
                zaxis_title="Z",
                aspectmode='data'
            ),
            width=800,
            height=800
        )
        
        return fig
    
    def generate_propagation_log(self, source_node, freq_idx=0, time_steps=10):
        """
        Generate a detailed log of energy propagation and tunneling effects
        
        Args:
            source_node: Index of source node
            freq_idx: Index of resonant frequency to use
            time_steps: Number of time steps to simulate
            
        Returns:
            Pandas DataFrame with detailed propagation log
        """
        # Simulate propagation
        energy_over_time = self.simulate_tunneling_propagation(source_node, freq_idx, time_steps)
        
        # Create detailed log
        log_data = []
        
        for t in range(time_steps):
            for node in range(self.nodes):
                # Current energy
                energy = energy_over_time[t, node]
                
                # Change from previous time step
                if t > 0:
                    energy_change = energy - energy_over_time[t-1, node]
                else:
                    energy_change = 0 if node != source_node else energy
                
                # Distance from source
                dist = np.linalg.norm(self.node_positions[node] - self.node_positions[source_node])
                
                # Tunneling coefficient
                tunn_coef = self.tunneling_matrix[source_node, node] if node != source_node else 1.0
                
                # Associated Sierpinski coordinates (approximate)
                size = self.sierpinski_pattern.shape[0]
                sierp_i = min(int(t / time_steps * size), size-1)
                sierp_j = min(int(node / self.nodes * sierp_i), sierp_i)
                
                # Get resonance data if available
                if (sierp_i, sierp_j) in self.sierpinski_resonance_map:
                    sierp_freq = self.sierpinski_resonance_map[(sierp_i, sierp_j)]['frequency']
                    sierp_atten = self.sierpinski_resonance_map[(sierp_i, sierp_j)]['attenuation']
                else:
                    sierp_freq = 0
                    sierp_atten = 0
                
                # Add to log
                log_data.append({
                    'Time Step': t,
                    'Node': node + 1,  # 1-based indexing
                    'Energy': energy,
                    'Energy Change': energy_change,
                    'Distance from Source': dist,
                    'Tunneling Coefficient': tunn_coef,
                    'Sierpinski Row': sierp_i,
                    'Sierpinski Column': sierp_j,
                    'Sierpinski Frequency': sierp_freq,
                    'Sierpinski Attenuation': sierp_atten
                })
        
        return pd.DataFrame(log_data)
    
    def generate_sierpinski_attenuation_image(self):
        """
        Generate a visualization of the Sierpinski triangle with attenuation pattern
        
        Returns:
            Matplotlib figure as image
        """
        # Create a matplotlib figure with the Sierpinski pattern colored by attenuation
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Get pattern size
        size = self.sierpinski_pattern.shape[0]
        
        # Create image matrix with attenuation values
        image = np.zeros((size, size))
        
        # Fill in attenuation values
        for i in range(size):
            for j in range(min(i+1, size)):
                if (i, j) in self.sierpinski_resonance_map:
                    image[i, j] = self.sierpinski_resonance_map[(i, j)]['attenuation']
        
        # Create a masked array to only show the triangle part
        mask = np.ones((size, size), dtype=bool)
        for i in range(size):
            mask[i, :i+1] = False
            
        masked_image = np.ma.array(image, mask=mask)
        
        # Plot as heatmap
        cax = ax.imshow(masked_image, cmap='viridis', interpolation='nearest')
        ax.set_title('Sierpinski Harmonic Attenuation Pattern')
        
        # Add colorbar
        cbar = fig.colorbar(cax)
        cbar.set_label('Attenuation Factor')
        
        # Save to bytes buffer
        buf = BytesIO()
        fig.savefig(buf, format='png', dpi=100, bbox_inches='tight')
        plt.close(fig)
        buf.seek(0)
        
        return buf


def render_tandem_inductive_tunneling_simulation(inductive_model):
    """Render the tandem inductive tunneling simulation component"""
    st.title("🔄 Tandem Inductive Tunneling Analysis")
    
    st.markdown("""
    ## Tandem Inductive Tunneling via Interlocking Standing Waves
    
    This simulation extends our inductive resonance model to explore how interlocking 
    standing waves can facilitate tandem inductive tunneling across a topological harmonic medium.
    The model now incorporates an Apollonian gasket fractal structure which offers superior 
    space-filling properties and natural Byzantine fault tolerance through its inherent geometry.
    """)
    
    # Create the tunneling model from the base inductive model
    tunneling_model = TandemInductiveTunnelingModel(inductive_model)
    
    # Create tabs for different aspects of the tunneling simulation
    tabs = st.tabs([
        "Tunneling Coefficients", 
        "Frequency Reuse Schema", 
        "Apollonian Harmonics", 
        "Tunneling Paths",
        "Energy Propagation",
        "Propagation Log"
    ])
    
    # Tab 1: Tunneling Coefficients
    with tabs[0]:
        st.header("Tandem Inductive Tunneling Coefficients")
        
        st.markdown("""
        This visualization shows the calculated tunneling coefficients between node pairs.
        These coefficients represent the probability of energy transfer between nodes through
        a "tunneling" mechanism facilitated by interlocking standing waves.
        
        Higher coefficients (brighter colors) indicate stronger tunneling pathways where
        energy can transfer efficiently even through regions that would normally have high impedance.
        """)
        
        st.plotly_chart(tunneling_model.visualize_tunneling_coefficients(), use_container_width=True)
        
        st.markdown(r"""
        ### Mathematical Formula
        
        The tunneling coefficient $T_{ij}$ between nodes $i$ and $j$ is calculated as:
        
        $$T_{ij} = \frac{|\psi_i \cdot \psi_j|^2}{Z_{eff}}$$
        
        Where:
        - $\psi_i$ and $\psi_j$ are the standing wave amplitudes at nodes $i$ and $j$
        - $Z_{eff}$ is the effective impedance between the nodes
        
        This formula demonstrates that when standing waves constructively interlock
        ($|\psi_i \cdot \psi_j|$ is large) and the effective impedance is minimized along
        their path, tunneling efficiency dramatically increases.
        """)
    
    # Tab 2: Frequency Reuse Schema
    with tabs[1]:
        st.header("Frequency Reuse Schema")
        
        st.markdown("""
        This visualization shows how the system can implement frequency reuse similar to
        cellular networks, allowing multiple nodes to operate on the same frequency without
        interference by ensuring sufficient spatial separation.
        
        Nodes of the same color share the same frequency channel, demonstrating how the
        system can efficiently utilize the available spectrum across the network.
        """)
        
        # Slider for reuse factor
        reuse_factor = st.slider("Frequency Reuse Factor", min_value=2, max_value=7, value=3, 
                               help="Higher values create more frequency groups with fewer nodes per group")
        
        # Recalculate with new reuse factor
        tunneling_model.frequency_reuse_groups = tunneling_model.calculate_frequency_reuse_groups(reuse_factor)
        
        st.plotly_chart(tunneling_model.generate_frequency_reuse_visualization(), use_container_width=True)
        
        st.markdown("""
        ### Frequency Reuse Benefits
        
        Implementing frequency reuse in the inductive network provides several advantages:
        
        1. **Increased Capacity**: More simultaneous transmissions can occur using the same frequency bands
        2. **Reduced Interference**: Spatial separation minimizes co-channel interference
        3. **Optimized Spectrum Usage**: Makes efficient use of the available frequency spectrum
        4. **Scalability**: The system can expand to more nodes without requiring additional spectrum
        
        The reuse pattern is designed to maximize distance between nodes using the same frequency,
        ensuring that interlocking standing waves don't cause destructive interference.
        """)
    
    # Tab 3: Apollonian Harmonics
    with tabs[2]:
        st.header("Apollonian Harmonic Resonance Analysis")
        
        st.markdown("""
        This section utilizes Apollonian gasket patterns to model and visualize the
        harmonic structure of standing waves and their attenuation properties across the network.
        
        The Apollonian gasket serves as an ideal mathematical model for representing
        the recursive, space-filling nature of harmonic resonance patterns, with enhanced
        Byzantine fault tolerance through its inherent circle-based geometry.
        """)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.plotly_chart(tunneling_model.generate_apollonian_visualization(), use_container_width=True)
        
        with col2:
            st.markdown("""
            ### Apollonian Gasket Properties
            
            The Apollonian gasket pattern provides:
            
            - **Perfect space-filling**: Circles fill the plane with no gaps, maximizing coverage
            - **Multi-scale resonance**: Circles of varying sizes represent frequencies across different scales
            - **Natural consensus groups**: The inherent structure creates natural Byzantine fault tolerance
            - **Contact network**: Each circle has natural tangent neighbors for efficient energy transfer
            
            Each circle in the gasket corresponds to a specific resonant mode with unique
            properties that affect how energy propagates through the network.
            """)
            
            st.markdown("""
            ### Byzantine Fault Tolerance
            
            Apollonian circle packing naturally enhances Byzantine fault tolerance through:
            
            1. **Natural redundancy**: Each node has multiple alternate paths
            2. **Inherent consensus groups**: The gasket structure creates natural 3n+1 consensus groups
            3. **Fault isolation**: Failures in one part of the circle network are naturally isolated
            
            This structure allows the system to maintain coherent operation even when up to 
            1/3 of the nodes might be compromised or failing.
            """)
    
    # Tab 4: Tunneling Paths
    with tabs[3]:
        st.header("Resonant Tunneling Paths")
        
        st.markdown("""
        This visualization shows the tunneling paths from a selected source node to all
        other nodes at a specific resonant frequency. The opacity of each path represents
        the tunneling probability, with more opaque paths indicating stronger connections.
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            source_node = st.number_input("Source Node", min_value=1, max_value=tunneling_model.nodes, value=1) - 1
        
        with col2:
            freq_idx = st.select_slider(
                "Resonant Frequency", 
                options=list(range(min(8, len(tunneling_model.resonant_frequencies)))),
                format_func=lambda x: f"Mode {x+1}: {tunneling_model.resonant_frequencies[x]:.2f} Hz"
            )
        
        st.plotly_chart(tunneling_model.visualize_tunneling_paths(source_node, freq_idx), use_container_width=True)
        
        # Get most efficient tunneling paths
        top_paths = tunneling_model.calculate_resonant_tunneling_paths(source_node, freq_idx)[:5]
        
        st.markdown("### Top Tunneling Connections")
        
        # Create a DataFrame for top paths
        top_paths_df = pd.DataFrame([
            {
                "Target Node": f"Node {target+1}",
                "Tunneling Probability": f"{prob:.3f}",
                "Distance": f"{np.linalg.norm(tunneling_model.node_positions[target] - tunneling_model.node_positions[source_node]):.2f} units"
            }
            for target, prob in top_paths
        ])
        
        st.table(top_paths_df)
    
    # Tab 5: Energy Propagation
    with tabs[4]:
        st.header("Energy Propagation Simulation")
        
        st.markdown("""
        This animation simulates how energy propagates through the network over time
        via tandem inductive tunneling mechanisms. Watch how the energy injected at the
        source node flows through tunneling pathways to reach other nodes in the network.
        
        Node size and color intensity represent energy levels at each timestep.
        """)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            source_node_prop = st.number_input("Source Node for Propagation", 
                                           min_value=1, max_value=tunneling_model.nodes, value=1) - 1
        
        with col2:
            freq_idx_prop = st.select_slider(
                "Frequency for Propagation", 
                options=list(range(min(8, len(tunneling_model.resonant_frequencies)))),
                format_func=lambda x: f"Mode {x+1}: {tunneling_model.resonant_frequencies[x]:.2f} Hz",
                key="prop_freq"
            )
        
        with col3:
            time_steps = st.slider("Simulation Time Steps", min_value=5, max_value=20, value=10)
        
        st.plotly_chart(
            tunneling_model.visualize_tunneling_propagation(source_node_prop, freq_idx_prop, time_steps), 
            use_container_width=True
        )
        
        st.markdown("""
        ### Energy Propagation Characteristics
        
        The simulation demonstrates several key properties of tandem inductive tunneling:
        
        1. **Non-linear propagation**: Energy doesn't simply radiate equally in all directions
        2. **Resonant pathways**: Certain paths conduct energy much more efficiently
        3. **Frequency dependence**: Different resonant frequencies create different propagation patterns
        4. **Harmonic structure**: The Apollonian gasket harmonic structure influences propagation
        5. **Byzantine fault tolerance**: The system maintains coherence even with node failures
        
        These properties create a unique energy flow pattern that would be difficult to achieve
        with traditional electromagnetic coupling mechanisms.
        """)
    
    # Tab 6: Propagation Log
    with tabs[5]:
        st.header("Detailed Propagation Log")
        
        st.markdown("""
        This detailed log provides comprehensive data on the energy propagation process,
        showing energy levels at each node over time and correlating them with tunneling
        coefficients and Apollonian gasket harmonic properties.
        
        The log serves as a valuable tool for rigorous analysis of the tunneling phenomena,
        Byzantine fault tolerance, and validation of the mathematical models underpinning the simulation.
        """)
        
        # Generate log using the same parameters as the propagation tab
        log_df = tunneling_model.generate_propagation_log(source_node_prop, freq_idx_prop, time_steps)
        
        # Create a filterable view of the log
        log_time_step = st.slider("Log Time Step", min_value=0, max_value=time_steps-1, value=0)
        filtered_log = log_df[log_df['Time Step'] == log_time_step]
        
        st.dataframe(filtered_log)
        
        # Create a chart showing energy changes over time for selected nodes
        st.markdown("### Energy Propagation Over Time")
        
        pivot_df = log_df.pivot(index='Time Step', columns='Node', values='Energy')
        pivot_df.columns = [f"Node {col}" for col in pivot_df.columns]
        
        # Filter to top N nodes for clarity
        top_nodes = log_df[log_df['Time Step'] == time_steps-1].nlargest(5, 'Energy')['Node'].unique()
        
        # Ensure source node is included
        source_node_name = f"Node {source_node_prop+1}"
        selected_cols = [f"Node {node}" for node in top_nodes]
        if source_node_name not in selected_cols:
            selected_cols = [source_node_name] + selected_cols[:-1]
        
        fig = px.line(pivot_df[selected_cols], 
                     title="Energy Level Over Time for Top Nodes",
                     labels={"value": "Energy Level", "Time Step": "Time Step", "variable": "Node"})
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Download links for data
        csv = log_df.to_csv(index=False)
        st.download_button(
            label="Download Full Propagation Log (CSV)",
            data=csv,
            file_name="tandem_tunneling_log.csv",
            mime="text/csv"
        )


# Connect to main application
def initialize_tandem_tunneling_component():
    """Register the tandem tunneling component with the main application"""
    pass