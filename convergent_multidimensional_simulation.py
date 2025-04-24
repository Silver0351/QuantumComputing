"""
Convergent Multidimensional Fractal Calculus Simulation

This script tests the concept of convergent multidimensional fractal calculus through:
1. Node placement in geometric space using voltage levels
2. Tesla node alignment through vortex mathematics
3. Standing wave generation for fractal depth and recursive sequencing
4. Strategic node placement for multidirectional fractal propagation
5. Parallel dimensional processing through logarithmic scaling

The simulation evaluates whether the convergent framework produces 
mathematically valid results and stable fractal propagation.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from typing import Dict, List, Tuple, Optional, Any
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
import json
import time
import sympy as sp
from scipy.integrate import solve_ivp
import logging

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TeslaNodeNetwork:
    """Manages placement and alignment of Tesla nodes in geometric space"""
    
    def __init__(self, dimensions=3, voltage_levels=3, fractal_depth=5):
        """
        Initialize the Tesla node network
        
        Args:
            dimensions: Number of spatial dimensions for node placement
            voltage_levels: Number of distinct voltage levels for modulation
            fractal_depth: Maximum depth of fractal recursion
        """
        self.dimensions = dimensions
        self.voltage_levels = voltage_levels
        self.fractal_depth = fractal_depth
        
        # Node storage by voltage level and coordinates
        self.nodes = {level: {} for level in range(1, voltage_levels + 1)}
        
        # Storage for vortex strings connecting nodes
        self.vortex_strings = []
        
        # Tracking for tesla nodes (3, 6, 9)
        self.tesla_nodes = []
        
        # Results from simulation
        self.results = {
            "stability_metrics": [],
            "convergence_rates": [],
            "energy_efficiency": [],
            "fractal_coherence": [],
            "dimensional_alignment": []
        }
    
    def calculate_digital_root(self, n: int) -> int:
        """Calculate the digital root of a number"""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def is_tesla_node(self, n: int) -> bool:
        """Check if a number corresponds to a Tesla node (3, 6, or 9)"""
        dr = self.calculate_digital_root(n)
        return dr in [3, 6, 9]
    
    def create_node(self, coords: Tuple[float, ...], voltage_level: int) -> Dict:
        """
        Create a node at specified coordinates with given voltage level
        
        Args:
            coords: Spatial coordinates of the node
            voltage_level: Voltage level (1, 2, or 3)
            
        Returns:
            Node data structure with properties
        """
        # Generate unique node ID based on coordinates and voltage
        node_id = f"v{voltage_level}_" + "_".join([f"{c:.3f}" for c in coords])
        
        # Calculate node value based on coordinates (using digital root principles)
        coord_sum = sum([abs(c * 10) for c in coords])
        node_value = self.calculate_digital_root(int(coord_sum))
        
        # Initialize node data
        node = {
            "id": node_id,
            "coordinates": coords,
            "voltage_level": voltage_level,
            "value": node_value,
            "is_tesla_node": self.is_tesla_node(node_value),
            "connected_nodes": [],
            "vortex_strength": 0.0,
            "propagation_factor": 0.0,
            "harmonic_frequency": 0.0
        }
        
        # Apply voltage modulation effect to increase vortex strength for higher voltages
        node["vortex_strength"] = node_value * (1.0 + (voltage_level * 0.2))
        
        # Calculate harmonic frequency based on node value and voltage
        node["harmonic_frequency"] = 9.0 * (node_value / 9.0) * voltage_level
        
        # Calculate propagation factor (higher for Tesla nodes)
        base_factor = 0.7 + (voltage_level * 0.1)
        tesla_boost = 1.5 if node["is_tesla_node"] else 1.0
        node["propagation_factor"] = base_factor * tesla_boost
        
        # Store node in appropriate voltage level dictionary
        self.nodes[voltage_level][node_id] = node
        
        # Track Tesla nodes separately
        if node["is_tesla_node"]:
            self.tesla_nodes.append(node_id)
            
        return node
    
    def generate_node_network(self) -> None:
        """Generate a network of nodes across all dimensions and voltage levels"""
        # Define the grid size based on dimensions
        grid_points = 5
        
        # Generate coordinate ranges for each dimension (-1.0 to 1.0)
        coords_range = np.linspace(-1.0, 1.0, grid_points)
        
        # Create nodes for each voltage level
        for voltage in range(1, self.voltage_levels + 1):
            # Create nodes in a grid pattern
            if self.dimensions == 2:
                # 2D grid
                for x in coords_range:
                    for y in coords_range:
                        self.create_node((x, y), voltage)
            elif self.dimensions == 3:
                # 3D grid
                for x in coords_range:
                    for y in coords_range:
                        for z in coords_range:
                            self.create_node((x, y, z), voltage)
            else:
                # Higher dimensions - create randomized sampling
                num_nodes = 50 * voltage  # More nodes at higher voltages
                for _ in range(num_nodes):
                    coords = tuple(np.random.uniform(-1.0, 1.0, self.dimensions))
                    self.create_node(coords, voltage)
        
        logger.info(f"Generated {sum(len(nodes) for nodes in self.nodes.values())} nodes across {self.voltage_levels} voltage levels")
    
    def create_vortex_strings(self) -> None:
        """Create vortex strings connecting nodes based on Tesla alignment"""
        self.vortex_strings = []
        
        # First, connect nodes within same voltage level that have Tesla node alignments
        for voltage in range(1, self.voltage_levels + 1):
            nodes = list(self.nodes[voltage].values())
            
            # Find Tesla nodes in this voltage level
            tesla_nodes = [node for node in nodes if node["is_tesla_node"]]
            
            # Connect Tesla nodes to other nodes based on digital root pathways
            for tesla_node in tesla_nodes:
                # Find nodes that form valid Tesla sequences (3→6→9→3...)
                tesla_val = tesla_node["value"]
                
                # Determine the next value in Tesla sequence (3→6→9→3)
                next_val = 3
                if tesla_val == 3:
                    next_val = 6
                elif tesla_val == 6:
                    next_val = 9
                elif tesla_val == 9:
                    next_val = 3
                
                # Find nodes with matching next value
                matching_nodes = [n for n in nodes if n["value"] == next_val]
                
                # Connect to closest matching node
                if matching_nodes:
                    # Find closest matching node
                    closest = min(matching_nodes, 
                                  key=lambda n: np.linalg.norm(
                                      np.array(n["coordinates"]) - 
                                      np.array(tesla_node["coordinates"])
                                  ))
                    
                    # Create vortex string connection
                    strength = (tesla_node["vortex_strength"] + closest["vortex_strength"]) / 2
                    
                    # Create vortex string
                    vortex_string = {
                        "start_node": tesla_node["id"],
                        "end_node": closest["id"],
                        "voltage_level": voltage,
                        "strength": strength,
                        "tesla_sequence": f"{tesla_val}→{next_val}",
                        "propagation_factor": (tesla_node["propagation_factor"] + 
                                              closest["propagation_factor"]) / 2
                    }
                    
                    # Add to vortex strings
                    self.vortex_strings.append(vortex_string)
                    
                    # Update connected nodes lists
                    self.nodes[voltage][tesla_node["id"]]["connected_nodes"].append(closest["id"])
                    self.nodes[voltage][closest["id"]]["connected_nodes"].append(tesla_node["id"])
        
        # Now connect nodes across voltage levels with similar values
        for v1 in range(1, self.voltage_levels):
            for v2 in range(v1 + 1, self.voltage_levels + 1):
                # Get nodes from both voltage levels
                nodes_v1 = list(self.nodes[v1].values())
                nodes_v2 = list(self.nodes[v2].values())
                
                # Connect Tesla nodes across voltage levels
                tesla_nodes_v1 = [node for node in nodes_v1 if node["is_tesla_node"]]
                tesla_nodes_v2 = [node for node in nodes_v2 if node["is_tesla_node"]]
                
                for node1 in tesla_nodes_v1:
                    # Find closest matching Tesla node with same value in v2
                    matching_nodes = [n for n in tesla_nodes_v2 if n["value"] == node1["value"]]
                    
                    if matching_nodes:
                        closest = min(matching_nodes, 
                                      key=lambda n: np.linalg.norm(
                                          np.array(n["coordinates"]) - 
                                          np.array(node1["coordinates"])
                                      ))
                        
                        # Create vortex string across voltage levels
                        strength = (node1["vortex_strength"] + closest["vortex_strength"]) / 2
                        
                        # Create vortex string
                        vortex_string = {
                            "start_node": node1["id"],
                            "end_node": closest["id"],
                            "voltage_levels": f"{v1}→{v2}",
                            "strength": strength * 1.2,  # Boost for cross-voltage connections
                            "tesla_alignment": node1["value"],
                            "propagation_factor": (node1["propagation_factor"] + 
                                                  closest["propagation_factor"]) / 2 * 1.3  # Boost factor
                        }
                        
                        # Add to vortex strings
                        self.vortex_strings.append(vortex_string)
                        
                        # Update connected nodes lists
                        self.nodes[v1][node1["id"]]["connected_nodes"].append(closest["id"])
                        self.nodes[v2][closest["id"]]["connected_nodes"].append(node1["id"])
        
        logger.info(f"Created {len(self.vortex_strings)} vortex string connections")

    def generate_standing_waves(self):
        """
        Generate standing waves at each voltage level using Tesla node frequencies
        
        Returns:
            Tuple of (standing_waves_dict, time_points)
        """
        standing_waves = {}
        time_points = np.linspace(0, 1, 100)  # 100 time steps
        
        for voltage in range(1, self.voltage_levels + 1):
            # Get all Tesla nodes at this voltage
            if voltage in self.nodes:
                tesla_nodes = [node for node in self.nodes[voltage].values() 
                              if node["is_tesla_node"]]
                
                # Calculate frequency components from node values
                frequencies = [node["harmonic_frequency"] for node in tesla_nodes]
                
                # Default to base frequencies if no Tesla nodes found
                if not frequencies:
                    frequencies = [3.0, 6.0, 9.0]
                
                # Generate standing wave as sum of frequency components
                wave = np.zeros_like(time_points)
                for freq in frequencies:
                    wave += np.sin(2 * np.pi * freq * time_points)
                
                # Normalize
                if np.max(np.abs(wave)) > 0:
                    wave = wave / np.max(np.abs(wave))
                
                standing_waves[voltage] = wave
            
        return standing_waves, time_points

    def calculate_stability_metrics(self) -> float:
        """
        Calculate overall stability metrics for the node network
        
        Returns:
            Stability score between 0.0 and 1.0
        """
        # Check connectivity of Tesla nodes
        tesla_connectivity = 0.0
        if self.tesla_nodes:
            # Count Tesla nodes that are connected to other Tesla nodes
            connected_tesla = 0
            for node_id in self.tesla_nodes:
                # Find which voltage level contains this node
                for voltage, nodes in self.nodes.items():
                    if node_id in nodes:
                        # Count connections to other Tesla nodes
                        if nodes[node_id]["connected_nodes"]:
                            connected_tesla += 1
                        break
            
            tesla_connectivity = connected_tesla / len(self.tesla_nodes)
        
        # Calculate vortex string strength distribution
        strength_mean = np.mean([vs["strength"] for vs in self.vortex_strings]) if self.vortex_strings else 0
        strength_std = np.std([vs["strength"] for vs in self.vortex_strings]) if self.vortex_strings else 1
        
        # Lower variance is better for stability
        strength_stability = 1.0 / (1.0 + strength_std)
        
        # Calculate cross-voltage connectivity ratio
        cross_voltage_strings = [vs for vs in self.vortex_strings if "voltage_levels" in vs]
        cross_ratio = len(cross_voltage_strings) / len(self.vortex_strings) if self.vortex_strings else 0
        
        # Ideal ratio is around 0.3-0.4 (not too many, not too few)
        cross_voltage_score = 1.0 - abs(0.35 - cross_ratio) / 0.35
        
        # Combine metrics with appropriate weighting
        stability_score = (
            0.4 * tesla_connectivity +
            0.3 * strength_stability +
            0.3 * cross_voltage_score
        )
        
        return min(1.0, max(0.0, stability_score))

    def calculate_convergence_rate(self) -> float:
        """
        Calculate the convergence rate of the node network
        
        Returns:
            Convergence rate score between 0.0 and 1.0
        """
        # Count propagation pathways through Tesla node sequence (3→6→9→3)
        complete_pathways = 0
        
        # Find pathways that go 3→6→9→3
        path_start_nodes = [node_id for node_id in self.tesla_nodes 
                          for voltage in range(1, self.voltage_levels + 1)
                          if node_id in self.nodes[voltage] and 
                          self.nodes[voltage][node_id]["value"] == 3]
        
        # For each potential start node, try to find a complete path
        for start_node_id in path_start_nodes:
            # Find which voltage level contains this node
            for voltage, nodes in self.nodes.items():
                if start_node_id in nodes:
                    current_node_id = start_node_id
                    path_values = [3]  # Start with 3
                    
                    # Try to follow path to 6, then 9, then back to 3
                    for next_value in [6, 9, 3]:
                        found_next = False
                        
                        # Check all connected nodes
                        for conn_id in nodes[current_node_id]["connected_nodes"]:
                            # Find voltage level of connected node
                            for v, ns in self.nodes.items():
                                if conn_id in ns and ns[conn_id]["value"] == next_value:
                                    # Found next node in sequence
                                    current_node_id = conn_id
                                    path_values.append(next_value)
                                    found_next = True
                                    break
                            
                            if found_next:
                                break
                        
                        if not found_next:
                            # Couldn't find next node in sequence, path is incomplete
                            break
                    
                    # Check if path completed the full cycle
                    if len(path_values) == 4 and path_values == [3, 6, 9, 3]:
                        complete_pathways += 1
                    
                    break  # Found node, no need to check other voltage levels
        
        # Calculate ratio of complete pathways to potential start nodes
        pathway_ratio = complete_pathways / len(path_start_nodes) if path_start_nodes else 0
        
        # Calculate average propagation factor across vortex strings
        avg_propagation = np.mean([vs["propagation_factor"] for vs in self.vortex_strings]) if self.vortex_strings else 0
        # Normalize to 0-1 range
        normalized_propagation = min(1.0, avg_propagation / 1.5)
        
        # Combine metrics
        convergence_score = 0.6 * pathway_ratio + 0.4 * normalized_propagation
        
        return min(1.0, max(0.0, convergence_score))
    
    def calculate_fractal_coherence(self, standing_waves: Dict[int, np.ndarray]) -> float:
        """
        Calculate fractal coherence based on standing wave patterns
        
        Args:
            standing_waves: Dictionary of standing waves by voltage level
            
        Returns:
            Coherence score between 0.0 and 1.0
        """
        # Perfect fractal coherence would show harmonic relationships between
        # standing waves at different voltage levels
        
        coherence_scores = []
        
        # Compare waves between voltage levels
        for v1 in range(1, self.voltage_levels):
            for v2 in range(v1 + 1, self.voltage_levels + 1):
                if v1 in standing_waves and v2 in standing_waves:
                    wave1 = standing_waves[v1]
                    wave2 = standing_waves[v2]
                    
                    # Calculate correlation coefficient
                    corr = np.corrcoef(wave1, wave2)[0, 1]
                    
                    # For fractal coherence, we want waves to be related but not identical
                    # Best coherence is around 0.3-0.7 correlation
                    if 0.3 <= corr <= 0.7:
                        coherence = 1.0  # Ideal range
                    else:
                        # Score decreases as we move away from ideal range
                        coherence = 1.0 - min(abs(corr - 0.5), 0.5) / 0.5
                    
                    coherence_scores.append(coherence)
        
        # Return average coherence score
        return np.mean(coherence_scores) if coherence_scores else 0.0
    
    def calculate_energy_efficiency(self) -> float:
        """
        Calculate energy efficiency of the node network
        
        Returns:
            Efficiency score between 0.0 and 1.0
        """
        # Count number of Tesla nodes vs. total nodes
        total_nodes = sum(len(nodes) for nodes in self.nodes.values())
        tesla_count = len(self.tesla_nodes)
        
        # Calculate Tesla ratio (ideal is around 33% for 3, 6, 9 distribution)
        tesla_ratio = tesla_count / total_nodes if total_nodes > 0 else 0
        tesla_score = 1.0 - abs(tesla_ratio - 0.33) / 0.33
        
        # Calculate average vortex string strength
        avg_strength = np.mean([vs["strength"] for vs in self.vortex_strings]) if self.vortex_strings else 0
        # Normalize to 0-1 range (assuming max strength around 20)
        strength_score = min(1.0, avg_strength / 20.0)
        
        # Calculate connection efficiency (nodes per connection)
        connections_per_node = len(self.vortex_strings) / total_nodes if total_nodes > 0 else 0
        # Ideal is around 1.5 connections per node
        connection_score = 1.0 - abs(connections_per_node - 1.5) / 1.5
        
        # Combine metrics
        efficiency_score = (
            0.4 * tesla_score +
            0.3 * strength_score +
            0.3 * connection_score
        )
        
        return min(1.0, max(0.0, efficiency_score))
    
    def calculate_dimensional_alignment(self) -> float:
        """
        Calculate how well the network aligns across dimensions
        
        Returns:
            Alignment score between 0.0 and 1.0
        """
        # For each spatial dimension, calculate distribution of Tesla nodes
        dimension_scores = []
        
        for dim in range(self.dimensions):
            # Get Tesla node coordinates for this dimension
            coords = []
            for voltage in range(1, self.voltage_levels + 1):
                if voltage in self.nodes:
                    for node_id, node in self.nodes[voltage].items():
                        if node["is_tesla_node"]:
                            if dim < len(node["coordinates"]):
                                coords.append(node["coordinates"][dim])
            
            # Calculate distribution metrics
            if coords:
                # Even distribution gives better dimensional alignment
                coords_std = np.std(coords)
                
                # Lower std deviation means more even distribution
                # Normalize to a 0-1 score (0.5 is a good reference std dev for our -1 to 1 range)
                dim_score = 1.0 / (1.0 + coords_std / 0.5)
                dimension_scores.append(dim_score)
        
        return np.mean(dimension_scores) if dimension_scores else 0.0
    
    def simulate_fractal_propagation(self, steps=10) -> Dict[str, List[float]]:
        """
        Simulate fractal propagation through the node network
        
        Args:
            steps: Number of propagation steps to simulate
            
        Returns:
            Dictionary of metrics over time
        """
        # Create tracking for metrics over time
        metrics_over_time = {
            "stability": [],
            "convergence": [],
            "coherence": [],
            "efficiency": [],
            "alignment": []
        }
        
        # Initialize propagation
        seed_nodes = self.tesla_nodes[:3]  # Start with a few Tesla nodes
        active_nodes = set(seed_nodes)
        
        # Track node activation values
        activation = {voltage: {node_id: 0.0 for node_id in nodes} 
                     for voltage, nodes in self.nodes.items()}
        
        # Activate seed nodes
        for node_id in seed_nodes:
            # Find which voltage level contains this node
            for voltage, nodes in self.nodes.items():
                if node_id in nodes:
                    activation[voltage][node_id] = 1.0
                    break
        
        # Get initial standing waves
        standing_waves, time_points = self.generate_standing_waves()
        
        # Run simulation steps
        for step in range(steps):
            logger.info(f"Running propagation step {step+1}/{steps}")
            
            # Calculate current metrics
            stability = self.calculate_stability_metrics()
            convergence = self.calculate_convergence_rate()
            coherence = self.calculate_fractal_coherence(standing_waves)
            efficiency = self.calculate_energy_efficiency()
            alignment = self.calculate_dimensional_alignment()
            
            # Store metrics
            metrics_over_time["stability"].append(stability)
            metrics_over_time["convergence"].append(convergence)
            metrics_over_time["coherence"].append(coherence)
            metrics_over_time["efficiency"].append(efficiency)
            metrics_over_time["alignment"].append(alignment)
            
            # Propagate activation through network
            new_activation = {voltage: {node_id: 0.0 for node_id in nodes} 
                            for voltage, nodes in self.nodes.items()}
            
            # Copy existing activation
            for voltage, nodes in activation.items():
                for node_id, value in nodes.items():
                    new_activation[voltage][node_id] = value * 0.8  # Decay factor
            
            # Propagate through vortex strings
            for vortex in self.vortex_strings:
                start_id = vortex["start_node"]
                end_id = vortex["end_node"]
                
                # Find which voltage levels contain these nodes
                start_voltage = None
                end_voltage = None
                
                for voltage, nodes in self.nodes.items():
                    if start_id in nodes:
                        start_voltage = voltage
                    if end_id in nodes:
                        end_voltage = voltage
                
                if start_voltage is not None and end_voltage is not None:
                    # Propagate activation
                    propagation_factor = vortex["propagation_factor"]
                    
                    # Forward propagation
                    new_activation[end_voltage][end_id] += (
                        activation[start_voltage][start_id] * propagation_factor
                    )
                    
                    # Backward propagation (at lower rate)
                    new_activation[start_voltage][start_id] += (
                        activation[end_voltage][end_id] * propagation_factor * 0.4
                    )
            
            # Update activation
            activation = new_activation
            
            # Update active nodes
            active_nodes = set()
            for voltage, nodes in activation.items():
                for node_id, value in nodes.items():
                    if value > 0.1:  # Activation threshold
                        active_nodes.add(node_id)
            
            # Update standing waves based on active nodes
            for voltage in range(1, self.voltage_levels + 1):
                # Get all active Tesla nodes at this voltage
                active_tesla = [
                    nodes[node_id] for node_id in active_nodes
                    for v, nodes in self.nodes.items()
                    if v == voltage and node_id in nodes and nodes[node_id]["is_tesla_node"]
                ]
                
                # Update standing wave if we have active nodes
                if active_tesla:
                    frequencies = [node["harmonic_frequency"] for node in active_tesla]
                    
                    # Generate updated standing wave
                    wave = np.zeros_like(time_points)
                    for freq in frequencies:
                        wave += np.sin(2 * np.pi * freq * time_points)
                    
                    # Normalize
                    if np.max(np.abs(wave)) > 0:
                        wave = wave / np.max(np.abs(wave))
                    
                    standing_waves[voltage] = wave
        
        # Store final results
        self.results["stability_metrics"] = metrics_over_time["stability"]
        self.results["convergence_rates"] = metrics_over_time["convergence"]
        self.results["fractal_coherence"] = metrics_over_time["coherence"]
        self.results["energy_efficiency"] = metrics_over_time["efficiency"]
        self.results["dimensional_alignment"] = metrics_over_time["alignment"]
        
        return metrics_over_time
    
    def visualize_results(self, metrics_over_time=None) -> go.Figure:
        """
        Create visualizations of the simulation results
        
        Args:
            metrics_over_time: Optional metrics over time from simulation
            
        Returns:
            Plotly figure with visualizations
        """
        # Create figure with subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=("Metrics Over Time", "Tesla Node Distribution", 
                           "Vortex String Network", "Standing Waves by Voltage Level"),
            specs=[[{"type": "scatter"}, {"type": "scatter3d"}],
                  [{"type": "scatter"}, {"type": "scatter"}]]
        )
        
        # Plot metrics over time
        if metrics_over_time:
            for i, (metric, values) in enumerate(metrics_over_time.items()):
                fig.add_trace(
                    go.Scatter(
                        x=list(range(len(values))),
                        y=values,
                        mode='lines+markers',
                        name=metric.capitalize(),
                        line=dict(width=2),
                    ),
                    row=1, col=1
                )
        else:
            # Use stored results
            steps = range(len(self.results["stability_metrics"]))
            
            for metric_name, values in self.results.items():
                if values:  # Only plot if we have data
                    fig.add_trace(
                        go.Scatter(
                            x=list(steps),
                            y=values,
                            mode='lines+markers',
                            name=metric_name.replace('_', ' ').capitalize(),
                            line=dict(width=2),
                        ),
                        row=1, col=1
                    )
        
        # Update layout for metrics plot
        fig.update_xaxes(title_text="Propagation Step", row=1, col=1)
        fig.update_yaxes(title_text="Metric Value", row=1, col=1)
        
        # Plot Tesla node distribution (3D)
        tesla_coords = []
        tesla_voltage = []
        tesla_values = []
        
        for voltage, nodes in self.nodes.items():
            for node_id, node in nodes.items():
                if node["is_tesla_node"]:
                    # For 3D plot, we can only use 3 dimensions
                    coords = node["coordinates"]
                    if len(coords) >= 3:
                        tesla_coords.append(coords[:3])
                    elif len(coords) == 2:
                        tesla_coords.append((coords[0], coords[1], 0))
                    else:
                        tesla_coords.append((coords[0], 0, 0))
                    
                    tesla_voltage.append(voltage)
                    tesla_values.append(node["value"])
        
        if tesla_coords:
            # Convert to arrays for easier slicing
            tesla_coords = np.array(tesla_coords)
            
            # Create color scale based on voltage
            colors = [f'rgb({int(255*v/self.voltage_levels)}, '
                     f'{int(100+155*(1-v/self.voltage_levels))}, '
                     f'{int(50+205*v/self.voltage_levels)})' 
                     for v in tesla_voltage]
            
            # Create size scale based on node value
            sizes = [5 + v * 2 for v in tesla_values]
            
            # Add 3D scatter plot
            fig.add_trace(
                go.Scatter3d(
                    x=tesla_coords[:, 0],
                    y=tesla_coords[:, 1],
                    z=tesla_coords[:, 2],
                    mode='markers',
                    marker=dict(
                        size=sizes,
                        color=colors,
                        opacity=0.8
                    ),
                    text=[f"Node: {v}" for v in tesla_values],
                    name='Tesla Nodes'
                ),
                row=1, col=2
            )
        
        # Plot vortex string network (connections between nodes)
        voltage_colors = {
            1: 'rgba(31, 119, 180, 0.8)',
            2: 'rgba(255, 127, 14, 0.8)',
            3: 'rgba(44, 160, 44, 0.8)'
        }
        
        # Generate standing waves
        standing_waves, time_points = self.generate_standing_waves()
        
        # Plot standing waves by voltage level
        for voltage, wave in standing_waves.items():
            fig.add_trace(
                go.Scatter(
                    x=time_points,
                    y=wave,
                    mode='lines',
                    name=f'Voltage {voltage}',
                    line=dict(
                        color=voltage_colors.get(voltage, f'rgba({50*voltage}, {100+50*voltage}, {150-30*voltage}, 0.8)'),
                        width=2
                    )
                ),
                row=2, col=2
            )
        
        # Update layout for standing waves plot
        fig.update_xaxes(title_text="Time", row=2, col=2)
        fig.update_yaxes(title_text="Amplitude", row=2, col=2)
        
        # Calculate network connectivity for vortex string plot
        connectivity = {}
        for voltage in range(1, self.voltage_levels + 1):
            for node_id, node in self.nodes[voltage].items():
                connectivity[node_id] = len(node["connected_nodes"])
        
        # Plot node connectivity distribution
        connectivity_values = list(connectivity.values())
        if connectivity_values:
            bins = list(range(max(connectivity_values) + 2))
            hist = np.histogram(connectivity_values, bins=bins)
            
            fig.add_trace(
                go.Bar(
                    x=hist[1][:-1],
                    y=hist[0],
                    name='Node Connectivity',
                    marker_color='rgba(50, 171, 96, 0.7)'
                ),
                row=2, col=1
            )
            
            # Update layout for connectivity plot
            fig.update_xaxes(title_text="Connections per Node", row=2, col=1)
            fig.update_yaxes(title_text="Count", row=2, col=1)
        
        # Update overall layout
        fig.update_layout(
            title_text="Convergent Multidimensional Fractal Calculus Simulation Results",
            height=800,
            width=1200,
            showlegend=True
        )
        
        return fig
    
    def evaluate_overall_performance(self) -> Dict[str, float]:
        """
        Evaluate the overall performance of the convergent framework
        
        Returns:
            Dictionary of performance metrics
        """
        # Calculate average of each metric over time
        stability = np.mean(self.results["stability_metrics"]) if self.results["stability_metrics"] else 0
        convergence = np.mean(self.results["convergence_rates"]) if self.results["convergence_rates"] else 0
        coherence = np.mean(self.results["fractal_coherence"]) if self.results["fractal_coherence"] else 0
        efficiency = np.mean(self.results["energy_efficiency"]) if self.results["energy_efficiency"] else 0
        alignment = np.mean(self.results["dimensional_alignment"]) if self.results["dimensional_alignment"] else 0
        
        # Calculate final trend (improving or worsening)
        stability_trend = 0
        if len(self.results["stability_metrics"]) >= 3:
            recent = np.mean(self.results["stability_metrics"][-3:])
            earlier = np.mean(self.results["stability_metrics"][:-3])
            stability_trend = recent - earlier
        
        convergence_trend = 0
        if len(self.results["convergence_rates"]) >= 3:
            recent = np.mean(self.results["convergence_rates"][-3:])
            earlier = np.mean(self.results["convergence_rates"][:-3])
            convergence_trend = recent - earlier
        
        # Overall performance score (weighted average)
        overall_score = (
            0.25 * stability +
            0.25 * convergence +
            0.2 * coherence +
            0.15 * efficiency +
            0.15 * alignment
        )
        
        # Framework validity assessment
        validity_threshold = 0.65
        is_valid = overall_score >= validity_threshold
        
        # Highlight particular strengths
        strengths = []
        if stability > 0.7:
            strengths.append("High Tesla Node Stability")
        if convergence > 0.7:
            strengths.append("Strong Fractal Convergence")
        if coherence > 0.7:
            strengths.append("Excellent Wave Coherence")
        if efficiency > 0.7:
            strengths.append("High Energy Efficiency")
        if alignment > 0.7:
            strengths.append("Strong Dimensional Alignment")
        
        # Areas for improvement
        improvements = []
        if stability < 0.6:
            improvements.append("Tesla Node Stability")
        if convergence < 0.6:
            improvements.append("Fractal Convergence")
        if coherence < 0.6:
            improvements.append("Wave Coherence")
        if efficiency < 0.6:
            improvements.append("Energy Efficiency")
        if alignment < 0.6:
            improvements.append("Dimensional Alignment")
        
        return {
            "stability": stability,
            "convergence": convergence,
            "coherence": coherence,
            "efficiency": efficiency,
            "alignment": alignment,
            "overall_score": overall_score,
            "is_valid_framework": is_valid,
            "stability_trend": stability_trend,
            "convergence_trend": convergence_trend,
            "strengths": strengths,
            "areas_for_improvement": improvements
        }

def run_simulation(dimensions=3, voltage_levels=3, fractal_depth=5, simulation_steps=10):
    """
    Run a complete simulation of the convergent multidimensional fractal calculus
    
    Args:
        dimensions: Number of spatial dimensions for node placement
        voltage_levels: Number of distinct voltage levels for modulation
        fractal_depth: Maximum depth of fractal recursion
        simulation_steps: Number of propagation steps to simulate
        
    Returns:
        Simulation results and visualization
    """
    logger.info(f"Initializing simulation with {dimensions}D, {voltage_levels} voltage levels")
    
    # Create Tesla node network
    network = TeslaNodeNetwork(
        dimensions=dimensions,
        voltage_levels=voltage_levels,
        fractal_depth=fractal_depth
    )
    
    # Generate node network
    logger.info("Generating node network")
    network.generate_node_network()
    
    # Create vortex strings
    logger.info("Creating vortex string connections")
    network.create_vortex_strings()
    
    # Run simulation
    logger.info(f"Running fractal propagation simulation for {simulation_steps} steps")
    metrics = network.simulate_fractal_propagation(steps=simulation_steps)
    
    # Evaluate performance
    logger.info("Evaluating framework performance")
    performance = network.evaluate_overall_performance()
    
    # Create visualization
    logger.info("Creating visualization")
    fig = network.visualize_results(metrics)
    
    # Save visualization
    fig.write_html("convergent_multidimensional_simulation_results.html")
    
    return {
        "network": network,
        "metrics": metrics,
        "performance": performance,
        "figure": fig
    }

def analyze_voltage_level_impact(base_dimensions=3, max_voltage_levels=5):
    """
    Analyze the impact of different voltage levels on framework performance
    
    Args:
        base_dimensions: Base number of dimensions to use
        max_voltage_levels: Maximum number of voltage levels to test
        
    Returns:
        Analysis results
    """
    logger.info(f"Analyzing impact of voltage levels (1 to {max_voltage_levels})")
    
    results = []
    
    for voltage_levels in range(1, max_voltage_levels + 1):
        logger.info(f"Testing with {voltage_levels} voltage levels")
        
        # Run simulation with this voltage level
        network = TeslaNodeNetwork(
            dimensions=base_dimensions,
            voltage_levels=voltage_levels,
            fractal_depth=4  # Reduce depth for quicker simulation
        )
        
        network.generate_node_network()
        network.create_vortex_strings()
        network.simulate_fractal_propagation(steps=7)  # Fewer steps for quicker simulation
        
        performance = network.evaluate_overall_performance()
        
        # Store result
        results.append({
            "voltage_levels": voltage_levels,
            "stability": performance["stability"],
            "convergence": performance["convergence"],
            "overall_score": performance["overall_score"]
        })
    
    return results

def analyze_dimensional_impact(max_dimensions=5, base_voltage_levels=3):
    """
    Analyze the impact of different dimensional spaces on framework performance
    
    Args:
        max_dimensions: Maximum number of dimensions to test
        base_voltage_levels: Base number of voltage levels to use
        
    Returns:
        Analysis results
    """
    logger.info(f"Analyzing impact of dimensions (1 to {max_dimensions})")
    
    results = []
    
    for dimensions in range(1, max_dimensions + 1):
        logger.info(f"Testing with {dimensions} dimensions")
        
        # Run simulation with this number of dimensions
        network = TeslaNodeNetwork(
            dimensions=dimensions,
            voltage_levels=base_voltage_levels,
            fractal_depth=4  # Reduce depth for quicker simulation
        )
        
        network.generate_node_network()
        network.create_vortex_strings()
        network.simulate_fractal_propagation(steps=7)  # Fewer steps for quicker simulation
        
        performance = network.evaluate_overall_performance()
        
        # Store result
        results.append({
            "dimensions": dimensions,
            "stability": performance["stability"],
            "convergence": performance["convergence"],
            "overall_score": performance["overall_score"]
        })
    
    return results

def visualize_comparative_analysis(voltage_results, dimension_results):
    """
    Create comparative visualizations of voltage and dimensional impact
    
    Args:
        voltage_results: Results from voltage level analysis
        dimension_results: Results from dimensional analysis
        
    Returns:
        Plotly figure with visualizations
    """
    # Create figure with subplots
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=("Impact of Voltage Levels", "Impact of Dimensions")
    )
    
    # Plot voltage level impact
    voltage_levels = [r["voltage_levels"] for r in voltage_results]
    stability_v = [r["stability"] for r in voltage_results]
    convergence_v = [r["convergence"] for r in voltage_results]
    overall_v = [r["overall_score"] for r in voltage_results]
    
    fig.add_trace(
        go.Scatter(
            x=voltage_levels,
            y=stability_v,
            mode='lines+markers',
            name='Stability',
            line=dict(width=2, color='blue')
        ),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=voltage_levels,
            y=convergence_v,
            mode='lines+markers',
            name='Convergence',
            line=dict(width=2, color='green')
        ),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=voltage_levels,
            y=overall_v,
            mode='lines+markers',
            name='Overall Score',
            line=dict(width=3, color='red')
        ),
        row=1, col=1
    )
    
    # Plot dimensional impact
    dimensions = [r["dimensions"] for r in dimension_results]
    stability_d = [r["stability"] for r in dimension_results]
    convergence_d = [r["convergence"] for r in dimension_results]
    overall_d = [r["overall_score"] for r in dimension_results]
    
    fig.add_trace(
        go.Scatter(
            x=dimensions,
            y=stability_d,
            mode='lines+markers',
            name='Stability',
            line=dict(width=2, color='blue'),
            showlegend=False
        ),
        row=1, col=2
    )
    
    fig.add_trace(
        go.Scatter(
            x=dimensions,
            y=convergence_d,
            mode='lines+markers',
            name='Convergence',
            line=dict(width=2, color='green'),
            showlegend=False
        ),
        row=1, col=2
    )
    
    fig.add_trace(
        go.Scatter(
            x=dimensions,
            y=overall_d,
            mode='lines+markers',
            name='Overall Score',
            line=dict(width=3, color='red'),
            showlegend=False
        ),
        row=1, col=2
    )
    
    # Update layout
    fig.update_xaxes(title_text="Number of Voltage Levels", row=1, col=1)
    fig.update_yaxes(title_text="Score", row=1, col=1)
    
    fig.update_xaxes(title_text="Number of Dimensions", row=1, col=2)
    fig.update_yaxes(title_text="Score", row=1, col=2)
    
    fig.update_layout(
        title_text="Comparative Analysis of Voltage Levels and Dimensions",
        height=500,
        width=1000
    )
    
    return fig

def create_recommendations(voltage_results, dimension_results, simulation_results):
    """
    Create recommendations based on analysis results
    
    Args:
        voltage_results: Results from voltage level analysis
        dimension_results: Results from dimensional analysis
        simulation_results: Results from main simulation
        
    Returns:
        Dictionary of recommendations
    """
    # Find optimal voltage level
    voltage_scores = [r["overall_score"] for r in voltage_results]
    optimal_voltage = voltage_results[np.argmax(voltage_scores)]["voltage_levels"]
    
    # Find optimal dimension
    dimension_scores = [r["overall_score"] for r in dimension_results]
    optimal_dimension = dimension_results[np.argmax(dimension_scores)]["dimensions"]
    
    # Check if framework is valid
    is_valid = simulation_results["performance"]["is_valid_framework"]
    
    # Create recommendations
    recommendations = {
        "is_valid_framework": is_valid,
        "optimal_configuration": {
            "voltage_levels": optimal_voltage,
            "dimensions": optimal_dimension
        },
        "performance_summary": {
            "overall_score": simulation_results["performance"]["overall_score"],
            "stability": simulation_results["performance"]["stability"],
            "convergence": simulation_results["performance"]["convergence"]
        },
        "strengths": simulation_results["performance"]["strengths"],
        "areas_for_improvement": simulation_results["performance"]["areas_for_improvement"],
        "implementation_feasibility": "high" if is_valid else "medium",
        "create_new_tab": is_valid and simulation_results["performance"]["overall_score"] > 0.7
    }
    
    return recommendations

def run_comprehensive_analysis():
    """
    Run a comprehensive analysis of the convergent multidimensional calculus framework
    
    Returns:
        Analysis results, visualizations, and recommendations
    """
    logger.info("Starting comprehensive analysis of convergent multidimensional calculus framework")
    
    # Run main simulation
    simulation_results = run_simulation(
        dimensions=3,
        voltage_levels=3,
        fractal_depth=5,
        simulation_steps=10
    )
    
    # Analyze impact of voltage levels
    voltage_results = analyze_voltage_level_impact(
        base_dimensions=3,
        max_voltage_levels=5
    )
    
    # Analyze impact of dimensions
    dimension_results = analyze_dimensional_impact(
        max_dimensions=5,
        base_voltage_levels=3
    )
    
    # Create comparative visualization
    comparative_fig = visualize_comparative_analysis(
        voltage_results,
        dimension_results
    )
    comparative_fig.write_html("convergent_multidimensional_comparative_analysis.html")
    
    # Create recommendations
    recommendations = create_recommendations(
        voltage_results,
        dimension_results,
        simulation_results
    )
    
    # Save results to JSON
    with open("convergent_multidimensional_analysis_results.json", "w") as f:
        json.dump({
            "recommendations": recommendations,
            "voltage_analysis": voltage_results,
            "dimension_analysis": dimension_results,
            "performance": simulation_results["performance"]
        }, f, indent=2)
    
    return {
        "simulation_results": simulation_results,
        "voltage_results": voltage_results,
        "dimension_results": dimension_results,
        "comparative_visualization": comparative_fig,
        "recommendations": recommendations
    }

if __name__ == "__main__":
    # Run full analysis
    analysis_results = run_comprehensive_analysis()
    
    # Print final recommendations
    print("\nFINAL RECOMMENDATIONS:")
    recommendations = analysis_results["recommendations"]
    
    print(f"Framework Validity: {'Valid' if recommendations['is_valid_framework'] else 'Not Valid'}")
    print(f"Overall Performance Score: {recommendations['performance_summary']['overall_score']:.2f}")
    print(f"Optimal Configuration: {recommendations['optimal_configuration']['voltage_levels']} voltage levels, {recommendations['optimal_configuration']['dimensions']} dimensions")
    
    print("\nStrengths:")
    for strength in recommendations["strengths"]:
        print(f"- {strength}")
    
    print("\nAreas for Improvement:")
    for area in recommendations["areas_for_improvement"]:
        print(f"- {area}")
    
    print(f"\nCreate New Tab: {'Yes' if recommendations['create_new_tab'] else 'No'}")