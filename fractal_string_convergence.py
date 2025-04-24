"""
Fractal String Convergence - Core implementation for string-based dimensional convergence

This module implements the weighted string convergence mechanism that preserves
fractal boundary conditions and maintains depth proportionality.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import networkx as nx
from typing import Dict, List, Tuple, Any, Optional, Union
import json
import os
import time
from convergent_multidimensional_simulation import TeslaNodeNetwork

class FractalStringConvergence:
    """
    Implements fractal string convergence with weighted dimensional blending
    that preserves boundary conditions and maintains depth proportionality.
    """
    
    def __init__(self, 
                 dimensions: int = 7,
                 voltage_levels: int = 5,
                 fractal_depth: int = 5,
                 use_weighted: bool = True,
                 connection_density: float = 0.75,
                 tesla_pattern_factor: float = 1.5):
        """
        Initialize the fractal string convergence engine
        
        Args:
            dimensions: Number of dimensions in the system
            voltage_levels: Number of discrete voltage levels
            fractal_depth: Recursion depth of the fractal
            use_weighted: Whether to use weighted dimensional convergence
            connection_density: Density of connections in the dimensional network
            tesla_pattern_factor: Extra weighting for Tesla 3-6-9 pattern dimensions
        """
        self.dimensions = dimensions
        self.voltage_levels = voltage_levels
        self.fractal_depth = fractal_depth
        self.use_weighted = use_weighted
        self.connection_density = connection_density
        self.tesla_pattern_factor = tesla_pattern_factor
        
        # Initialize core structures
        self.dimensional_network = None
        self.node_properties = None
        self.strings = None
        self.convergence_points = None
        self.metrics = {}
        
        # Use Tesla Node Network for base calculations
        self.tesla_network = TeslaNodeNetwork(
            dimensions=dimensions,
            voltage_levels=voltage_levels,
            fractal_depth=fractal_depth
        )
        self.tesla_network.generate_node_network()
        
    def calculate_digital_root(self, n: int) -> int:
        """
        Calculate the digital root of a number by summing its digits 
        repeatedly until a single digit is obtained
        
        Args:
            n: Input number
            
        Returns:
            Digital root (1-9)
        """
        if n <= 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def is_tesla_number(self, n: int) -> bool:
        """
        Check if a number's digital root is 3, 6, or 9 (Tesla pattern)
        
        Args:
            n: Input number
            
        Returns:
            True if number is part of Tesla pattern
        """
        root = self.calculate_digital_root(n)
        return root in (3, 6, 9)
    
    def generate_dimensional_network(self) -> np.ndarray:
        """
        Generate the dimensional network with connection strengths
        
        Returns:
            Matrix of connection strengths between dimensions
        """
        # Create base network
        network = np.zeros((self.dimensions, self.dimensions))
        
        for i in range(self.dimensions):
            for j in range(i+1, self.dimensions):
                if np.random.random() < self.connection_density:
                    # Base connection strength
                    weight = 0.2 + 0.7 * np.random.random()
                    
                    # Adjust for Tesla pattern nodes
                    if self.is_tesla_number(i+1) and self.is_tesla_number(j+1):
                        # Both nodes in Tesla pattern - stronger connection
                        weight *= 1.2
                    elif self.is_tesla_number(i+1) or self.is_tesla_number(j+1):
                        # One node in Tesla pattern
                        weight *= 1.1
                    
                    # Stronger connections between numerically related dimensions
                    if self.calculate_digital_root(i+1) == self.calculate_digital_root(j+1):
                        weight *= 1.15
                    
                    network[i, j] = weight
                    network[j, i] = weight  # Symmetric connections
        
        self.dimensional_network = network
        return network
    
    def generate_node_properties(self) -> Dict[str, np.ndarray]:
        """
        Generate properties for each dimensional node
        
        Returns:
            Dictionary with arrays of node properties
        """
        num_nodes = self.dimensions * self.voltage_levels
        
        # Create base properties
        properties = {
            "dimension": np.array([i % self.dimensions for i in range(num_nodes)]),
            "voltage": np.array([i // self.dimensions for i in range(num_nodes)]),
            "position": np.zeros((num_nodes, 3)),  # 3D positions
            "resonance": np.zeros(num_nodes),
            "flux_capacity": np.zeros(num_nodes),
            "harmonic_frequency": np.zeros(num_nodes)
        }
        
        # Place nodes in 3D space with pattern-based positioning
        for i in range(num_nodes):
            dim = properties["dimension"][i]
            volt = properties["voltage"][i]
            
            # Position based on dimension and voltage
            theta = 2 * np.pi * dim / self.dimensions
            phi = np.pi * volt / (self.voltage_levels - 1) if self.voltage_levels > 1 else 0
            radius = 3 + volt * 0.5
            
            # Convert to Cartesian coordinates
            properties["position"][i, 0] = radius * np.sin(phi) * np.cos(theta)  # x
            properties["position"][i, 1] = radius * np.sin(phi) * np.sin(theta)  # y
            properties["position"][i, 2] = radius * np.cos(phi)  # z
            
            # Resonance based on digital root pattern
            dim_root = self.calculate_digital_root(dim + 1)
            volt_root = self.calculate_digital_root(volt + 1)
            properties["resonance"][i] = 0.3 + 0.7 * (dim_root / 9) * (volt_root / 9)
            
            # Add Tesla pattern boost
            if self.is_tesla_number(dim + 1):
                properties["resonance"][i] *= 1.3
            
            # Harmonic frequency - related to dimension
            properties["harmonic_frequency"][i] = 1.0 / (dim + 1) * (1 + 0.1 * np.random.random())
            
            # Flux capacity - related to voltage
            properties["flux_capacity"][i] = 0.2 + 0.8 * (volt / (self.voltage_levels - 1)) if self.voltage_levels > 1 else 1.0
        
        self.node_properties = properties
        return properties
    
    def generate_strings(self) -> List[Dict[str, Any]]:
        """
        Generate strings connecting dimensional nodes
        
        Returns:
            List of string dictionaries with properties
        """
        if self.dimensional_network is None:
            self.generate_dimensional_network()
            
        if self.node_properties is None:
            self.generate_node_properties()
            
        strings = []
        
        # Create strings based on dimensional connections
        for i in range(self.dimensions):
            for j in range(i+1, self.dimensions):
                if self.dimensional_network[i, j] > 0:
                    # For each dimensional connection, create strings between all voltage levels
                    for vi in range(self.voltage_levels):
                        for vj in range(self.voltage_levels):
                            # Node indices
                            node_i = i + vi * self.dimensions
                            node_j = j + vj * self.dimensions
                            
                            # Base connection strength from dimensional network
                            connection_strength = self.dimensional_network[i, j]
                            
                            # Adjust for voltage difference - closer voltages have stronger connections
                            voltage_factor = 1.0 - 0.7 * (abs(vi - vj) / (self.voltage_levels - 1)) if self.voltage_levels > 1 else 1.0
                            
                            # Create string
                            string = {
                                "start_node": node_i,
                                "end_node": node_j,
                                "connection_strength": connection_strength * voltage_factor,
                                "tension": 0.3 + 0.7 * connection_strength * voltage_factor,
                                "harmonic_ratio": (self.node_properties["harmonic_frequency"][node_i] / 
                                                  self.node_properties["harmonic_frequency"][node_j]),
                                "resonance": (self.node_properties["resonance"][node_i] + 
                                             self.node_properties["resonance"][node_j]) / 2,
                                "flux_capacity": min(self.node_properties["flux_capacity"][node_i],
                                                   self.node_properties["flux_capacity"][node_j])
                            }
                            
                            strings.append(string)
        
        self.strings = strings
        return strings
    
    def identify_convergence_points(self) -> List[Dict[str, Any]]:
        """
        Identify convergence points where multiple strings meet
        
        Returns:
            List of convergence point dictionaries with properties
        """
        if self.strings is None:
            self.generate_strings()
            
        # Create graph representation to find convergence points
        G = nx.Graph()
        
        # Add all node connections from strings
        for string in self.strings:
            start = string["start_node"]
            end = string["end_node"]
            G.add_edge(start, end, **string)
        
        # Find all triangles (simplest convergence structures)
        triangles = list(nx.algorithms.cycle_basis(G, root=None))
        
        convergence_points = []
        
        for triangle in triangles:
            if len(triangle) == 3:  # Make sure it's a triangle
                nodes = sorted(triangle)
                
                # Get node properties
                node_dimensions = [self.node_properties["dimension"][n] for n in nodes]
                node_voltages = [self.node_properties["voltage"][n] for n in nodes]
                node_positions = [self.node_properties["position"][n] for n in nodes]
                
                # Calculate dimensional weights for convergence
                weights = []
                for i, node in enumerate(nodes):
                    dim = node_dimensions[i] + 1  # Convert to 1-based
                    # Base weight is dimension value
                    weight = dim
                    
                    # Apply Tesla pattern factor if applicable
                    if self.is_tesla_number(dim):
                        weight *= self.tesla_pattern_factor
                        
                    weights.append(weight)
                
                # Calculate convergence position
                if self.use_weighted:
                    # Weighted by dimension (and Tesla pattern)
                    total_weight = sum(weights)
                    position = np.zeros(3)
                    
                    for i in range(3):
                        for j in range(3):
                            position[j] += weights[i] * node_positions[i][j]
                            
                    position /= total_weight
                else:
                    # Simple arithmetic mean
                    position = np.mean(node_positions, axis=0)
                
                # Get string properties for the three edges of the triangle
                edges = []
                for i in range(3):
                    for j in range(i+1, 3):
                        edge_data = G.get_edge_data(nodes[i], nodes[j])
                        if edge_data:
                            edges.append(edge_data)
                
                # Calculate convergence properties
                avg_connection = np.mean([e["connection_strength"] for e in edges])
                avg_tension = np.mean([e["tension"] for e in edges])
                avg_harmonic = np.mean([e["harmonic_ratio"] for e in edges])
                
                # Create convergence point
                convergence_point = {
                    "nodes": nodes,
                    "position": position,
                    "dimensions": node_dimensions,
                    "voltages": node_voltages,
                    "weights": weights,
                    "connection_strength": avg_connection,
                    "tension": avg_tension,
                    "harmonic_ratio": avg_harmonic,
                    "resonance": (self.node_properties["resonance"][nodes[0]] + 
                                 self.node_properties["resonance"][nodes[1]] + 
                                 self.node_properties["resonance"][nodes[2]]) / 3
                }
                
                # Calculate blended values at convergence point
                node_values = np.random.rand(3)  # Placeholder for actual node values
                
                if self.use_weighted:
                    # Weighted approach using dimensional weights
                    conv_value = sum(weights[i] * node_values[i] for i in range(3)) / sum(weights)
                else:
                    # Arithmetic mean
                    conv_value = np.mean(node_values)
                    
                convergence_point["value"] = conv_value
                convergence_points.append(convergence_point)
        
        self.convergence_points = convergence_points
        return convergence_points
    
    def compute_weighted_convergence(self, node_values: np.ndarray) -> np.ndarray:
        """
        Compute weighted convergence values for all convergence points
        
        Args:
            node_values: Values at each node (e.g., potentials, fields)
            
        Returns:
            Array of convergence values
        """
        if self.convergence_points is None:
            self.identify_convergence_points()
            
        convergence_values = np.zeros(len(self.convergence_points))
        
        for i, cp in enumerate(self.convergence_points):
            nodes = cp["nodes"]
            weights = cp["weights"]
            
            if self.use_weighted:
                # Weighted by dimension
                weighted_sum = sum(weights[j] * node_values[nodes[j]] for j in range(len(nodes)))
                convergence_values[i] = weighted_sum / sum(weights)
            else:
                # Arithmetic mean
                convergence_values[i] = np.mean([node_values[n] for n in nodes])
        
        return convergence_values
    
    def run_convergence_simulation(self, time_steps: int = 100,
                                  perturbation: float = 0.1) -> Dict[str, np.ndarray]:
        """
        Run a time-based simulation of string convergence dynamics
        
        Args:
            time_steps: Number of time steps to simulate
            perturbation: Initial perturbation magnitude
            
        Returns:
            Dictionary with simulation results
        """
        if self.convergence_points is None:
            self.identify_convergence_points()
            
        # Initialize node values
        num_nodes = self.dimensions * self.voltage_levels
        node_values = np.ones(num_nodes) * 0.5
        
        # Add random perturbation
        node_values += perturbation * (np.random.rand(num_nodes) - 0.5)
        
        # Track values over time
        node_values_history = np.zeros((num_nodes, time_steps))
        node_values_history[:, 0] = node_values
        
        convergence_values_history = np.zeros((len(self.convergence_points), time_steps))
        convergence_values_history[:, 0] = self.compute_weighted_convergence(node_values)
        
        # Run simulation over time
        for t in range(1, time_steps):
            # Create copy of previous values
            prev_values = node_values.copy()
            
            # Update each node based on its connections
            for i in range(num_nodes):
                connected_nodes = []
                
                # Find connected nodes from strings
                for string in self.strings:
                    if string["start_node"] == i:
                        connected_nodes.append((string["end_node"], string["connection_strength"]))
                    elif string["end_node"] == i:
                        connected_nodes.append((string["start_node"], string["connection_strength"]))
                
                if connected_nodes:
                    # Calculate influence from connected nodes
                    influence = 0
                    total_strength = 0
                    
                    for node, strength in connected_nodes:
                        influence += strength * (prev_values[node] - prev_values[i])
                        total_strength += strength
                    
                    # Apply influence with damping factor
                    if total_strength > 0:
                        node_values[i] += 0.1 * (influence / total_strength)
                    
                    # Apply Tesla pattern resonance
                    dim = self.node_properties["dimension"][i]
                    if self.is_tesla_number(dim + 1):
                        # Tesla nodes have special oscillation pattern
                        tesla_factor = 0.05 * np.sin(2 * np.pi * t / 20)
                        node_values[i] += tesla_factor
                
                # Apply boundary constraints
                node_values[i] = max(0, min(1, node_values[i]))
            
            # Store values for this time step
            node_values_history[:, t] = node_values
            
            # Compute convergence values
            convergence_values_history[:, t] = self.compute_weighted_convergence(node_values)
        
        # Calculate stability and coherence metrics
        stability = np.zeros(len(self.convergence_points))
        coherence = np.zeros(len(self.convergence_points))
        
        # Analyze steady state (last 20% of time steps)
        steady_state_idx = int(0.8 * time_steps)
        
        for i in range(len(self.convergence_points)):
            # Stability: low variance in convergence values
            stability[i] = 1.0 - min(np.var(convergence_values_history[i, steady_state_idx:]) * 10, 1.0)
            
            # Coherence: proximity to target value (0.5)
            steady_avg = np.mean(convergence_values_history[i, steady_state_idx:])
            coherence[i] = 1.0 - min(abs(steady_avg - 0.5) * 2, 1.0)
        
        self.metrics["stability"] = stability
        self.metrics["coherence"] = coherence
        self.metrics["overall_score"] = np.mean([np.mean(stability), np.mean(coherence)])
        
        return {
            "node_values": node_values_history,
            "convergence_values": convergence_values_history,
            "stability": stability,
            "coherence": coherence,
            "overall_score": self.metrics["overall_score"]
        }
    
    def visualize_convergence_network(self, node_values=None, 
                                     convergence_values=None) -> go.Figure:
        """
        Create 3D visualization of the convergence network
        
        Args:
            node_values: Optional values for coloring nodes
            convergence_values: Optional values for coloring convergence points
            
        Returns:
            Plotly figure with network visualization
        """
        if self.node_properties is None:
            self.generate_node_properties()
            
        if self.strings is None:
            self.generate_strings()
            
        if self.convergence_points is None:
            self.identify_convergence_points()
        
        # Extract node positions
        node_positions = self.node_properties["position"]
        
        # Create figure
        fig = go.Figure()
        
        # Add strings as lines
        for string in self.strings:
            start_idx = string["start_node"]
            end_idx = string["end_node"]
            
            start_pos = node_positions[start_idx]
            end_pos = node_positions[end_idx]
            
            # Width based on connection strength
            width = 3 * string["connection_strength"]
            
            fig.add_trace(go.Scatter3d(
                x=[start_pos[0], end_pos[0]],
                y=[start_pos[1], end_pos[1]],
                z=[start_pos[2], end_pos[2]],
                mode='lines',
                line=dict(width=width, color='rgba(150,150,150,0.5)'),
                hoverinfo='none',
                showlegend=False
            ))
        
        # Add convergence points
        if convergence_values is None:
            # Use default values if none provided
            convergence_values = np.random.rand(len(self.convergence_points))
        
        conv_x = [cp["position"][0] for cp in self.convergence_points]
        conv_y = [cp["position"][1] for cp in self.convergence_points]
        conv_z = [cp["position"][2] for cp in self.convergence_points]
        
        fig.add_trace(go.Scatter3d(
            x=conv_x,
            y=conv_y,
            z=conv_z,
            mode='markers',
            marker=dict(
                size=10,
                color=convergence_values,
                colorscale='Viridis',
                opacity=0.8,
                colorbar=dict(title="Convergence Value"),
                line=dict(width=1, color='darkred')
            ),
            name='Convergence Points',
            text=[f"Convergence {i}<br>Nodes: {cp['nodes']}<br>Value: {convergence_values[i]:.3f}" 
                 for i, cp in enumerate(self.convergence_points)],
            hoverinfo='text'
        ))
        
        # Add convergence connections
        for i, cp in enumerate(self.convergence_points):
            nodes = cp["nodes"]
            position = cp["position"]
            
            # Connect each node to the convergence point
            for node in nodes:
                node_pos = node_positions[node]
                
                fig.add_trace(go.Scatter3d(
                    x=[node_pos[0], position[0]],
                    y=[node_pos[1], position[1]],
                    z=[node_pos[2], position[2]],
                    mode='lines',
                    line=dict(width=2, color='rgba(255,100,100,0.6)'),
                    hoverinfo='none',
                    showlegend=False
                ))
        
        # Add nodes
        if node_values is None:
            # Color by dimension
            node_values = self.node_properties["dimension"]
            colorscale = 'Viridis'
            colorbar_title = "Dimension"
        else:
            colorscale = 'Turbo'
            colorbar_title = "Node Value"
        
        fig.add_trace(go.Scatter3d(
            x=node_positions[:, 0],
            y=node_positions[:, 1],
            z=node_positions[:, 2],
            mode='markers',
            marker=dict(
                size=6,
                color=node_values,
                colorscale=colorscale,
                opacity=0.7,
                line=dict(width=0.5, color='darkslategray')
            ),
            name='Dimensional Nodes',
            text=[f"Node {i}<br>Dimension: {self.node_properties['dimension'][i] + 1}<br>"
                 f"Voltage: {self.node_properties['voltage'][i] + 1}<br>"
                 f"Value: {node_values[i]:.3f}" 
                 for i in range(len(node_positions))],
            hoverinfo='text'
        ))
        
        # Update layout
        fig.update_layout(
            title=f"Fractal String Convergence Network<br>"
                 f"Method: {'Weighted' if self.use_weighted else 'Arithmetic Mean'}",
            scene=dict(
                xaxis=dict(showticklabels=False, title=''),
                yaxis=dict(showticklabels=False, title=''),
                zaxis=dict(showticklabels=False, title=''),
                aspectratio=dict(x=1, y=1, z=0.8)
            ),
            margin=dict(l=0, r=0, b=0, t=50)
        )
        
        return fig
    
    def compare_convergence_methods(self, time_steps: int = 100) -> Dict[str, Any]:
        """
        Compare weighted vs arithmetic mean convergence approaches
        
        Args:
            time_steps: Number of time steps to simulate
            
        Returns:
            Dictionary with comparison results
        """
        # Save current state
        current_weighted = self.use_weighted
        
        # Run with weighted approach
        self.use_weighted = True
        weighted_results = self.run_convergence_simulation(time_steps=time_steps)
        
        # Run with arithmetic mean approach
        self.use_weighted = False
        arithmetic_results = self.run_convergence_simulation(time_steps=time_steps)
        
        # Restore original state
        self.use_weighted = current_weighted
        
        # Compare metrics
        comparison = {
            "weighted": {
                "stability": float(np.mean(weighted_results["stability"])),
                "coherence": float(np.mean(weighted_results["coherence"])),
                "overall_score": float(weighted_results["overall_score"])
            },
            "arithmetic": {
                "stability": float(np.mean(arithmetic_results["stability"])),
                "coherence": float(np.mean(arithmetic_results["coherence"])),
                "overall_score": float(arithmetic_results["overall_score"])
            },
            "difference": {
                "stability": float(np.mean(weighted_results["stability"]) - np.mean(arithmetic_results["stability"])),
                "coherence": float(np.mean(weighted_results["coherence"]) - np.mean(arithmetic_results["coherence"])),
                "overall_score": float(weighted_results["overall_score"] - arithmetic_results["overall_score"])
            },
            "percent_improvement": {
                "stability": float((np.mean(weighted_results["stability"]) / max(0.001, np.mean(arithmetic_results["stability"])) - 1) * 100),
                "coherence": float((np.mean(weighted_results["coherence"]) / max(0.001, np.mean(arithmetic_results["coherence"])) - 1) * 100),
                "overall_score": float((weighted_results["overall_score"] / max(0.001, arithmetic_results["overall_score"]) - 1) * 100)
            },
            "conclusion": {
                "better_method": "weighted" if weighted_results["overall_score"] > arithmetic_results["overall_score"] else "arithmetic",
                "improvement_percentage": float(abs(weighted_results["overall_score"] - arithmetic_results["overall_score"]) / 
                                             max(0.001, min(weighted_results["overall_score"], arithmetic_results["overall_score"])) * 100)
            }
        }
        
        return comparison
    
    def generate_visualizations(self) -> Dict[str, go.Figure]:
        """
        Generate a set of visualizations for the fractal string convergence system
        
        Returns:
            Dictionary of visualization figures
        """
        # Initialize if needed
        if self.convergence_points is None:
            self.identify_convergence_points()
            
        # Run simulation for visualization
        simulation_results = self.run_convergence_simulation()
        
        # Generate network visualization
        node_values = simulation_results["node_values"][:, -1]  # Final values
        convergence_values = simulation_results["convergence_values"][:, -1]  # Final values
        
        network_fig = self.visualize_convergence_network(
            node_values=node_values,
            convergence_values=convergence_values
        )
        
        # Create time-series visualization
        time_fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=("Node Values Over Time", "Convergence Values Over Time"),
            vertical_spacing=0.15
        )
        
        # Plot 5 random nodes for clarity
        num_nodes = self.dimensions * self.voltage_levels
        random_nodes = np.random.choice(num_nodes, min(5, num_nodes), replace=False)
        
        for node in random_nodes:
            time_fig.add_trace(
                go.Scatter(
                    y=simulation_results["node_values"][node, :],
                    name=f"Node {node}",
                    mode="lines"
                ),
                row=1, col=1
            )
        
        # Plot 5 random convergence points
        num_conv = len(self.convergence_points)
        random_conv = np.random.choice(num_conv, min(5, num_conv), replace=False)
        
        for conv in random_conv:
            time_fig.add_trace(
                go.Scatter(
                    y=simulation_results["convergence_values"][conv, :],
                    name=f"Conv {conv}",
                    mode="lines"
                ),
                row=2, col=1
            )
        
        time_fig.update_layout(
            title="Fractal String Convergence Dynamics",
            height=600
        )
        
        # Create stability/coherence visualization
        metrics_fig = go.Figure()
        
        metrics_fig.add_trace(go.Bar(
            x=list(range(len(self.convergence_points))),
            y=simulation_results["stability"],
            name="Stability",
            marker_color="blue"
        ))
        
        metrics_fig.add_trace(go.Bar(
            x=list(range(len(self.convergence_points))),
            y=simulation_results["coherence"],
            name="Coherence",
            marker_color="green"
        ))
        
        metrics_fig.update_layout(
            title="Convergence Point Metrics",
            xaxis_title="Convergence Point",
            yaxis_title="Score",
            barmode="group",
            yaxis=dict(range=[0, 1])
        )
        
        # Create method comparison visualization if needed
        comparison_results = self.compare_convergence_methods()
        
        comparison_fig = go.Figure()
        
        metrics = ["stability", "coherence", "overall_score"]
        
        comparison_fig.add_trace(go.Bar(
            x=metrics,
            y=[comparison_results["weighted"][m] for m in metrics],
            name="Weighted Approach",
            marker_color="rgba(0,100,200,0.7)"
        ))
        
        comparison_fig.add_trace(go.Bar(
            x=metrics,
            y=[comparison_results["arithmetic"][m] for m in metrics],
            name="Arithmetic Mean",
            marker_color="rgba(200,0,0,0.7)"
        ))
        
        comparison_fig.update_layout(
            title=f"Weighted vs Arithmetic Comparison<br>"
                 f"Better Method: {comparison_results['conclusion']['better_method'].title()} "
                 f"({comparison_results['conclusion']['improvement_percentage']:.1f}% improvement)",
            xaxis_title="Metric",
            yaxis_title="Score",
            barmode="group",
            yaxis=dict(range=[0, 1])
        )
        
        return {
            "network": network_fig,
            "time_series": time_fig,
            "metrics": metrics_fig,
            "comparison": comparison_fig
        }

def compute_weighted_convergence(values1, values2, dimensions1, dimensions2, use_weighted=True):
    """
    Compute the weighted convergence of two value sets
    
    Args:
        values1: First set of values
        values2: Second set of values
        dimensions1: Dimensions of first set
        dimensions2: Dimensions of second set
        use_weighted: Whether to use dimensional weighting
        
    Returns:
        Array of convergence values
    """
    if use_weighted:
        # Use dimensions as weights
        return (dimensions1 * values1 + dimensions2 * values2) / (dimensions1 + dimensions2)
    else:
        # Simple arithmetic mean
        return (values1 + values2) / 2

def generate_fractal_strings(dimensions=7, voltage_levels=5, connection_density=0.75):
    """
    Generate fractal strings for testing
    
    Args:
        dimensions: Number of dimensions
        voltage_levels: Number of voltage levels
        connection_density: Density of connections
        
    Returns:
        Dictionary with string network
    """
    fsc = FractalStringConvergence(
        dimensions=dimensions,
        voltage_levels=voltage_levels,
        connection_density=connection_density
    )
    
    fsc.generate_dimensional_network()
    fsc.generate_node_properties()
    strings = fsc.generate_strings()
    convergence_points = fsc.identify_convergence_points()
    
    return {
        "strings": strings,
        "nodes": fsc.node_properties,
        "convergence_points": convergence_points
    }

def visualize_convergence_networks(dimensions=7, voltage_levels=5, use_weighted=True):
    """
    Visualize string convergence networks
    
    Args:
        dimensions: Number of dimensions
        voltage_levels: Number of voltage levels
        use_weighted: Whether to use weighted convergence
        
    Returns:
        Dictionary with visualization figures
    """
    fsc = FractalStringConvergence(
        dimensions=dimensions,
        voltage_levels=voltage_levels,
        use_weighted=use_weighted
    )
    
    return fsc.generate_visualizations()

def run_string_convergence_simulation(dimensions=7, voltage_levels=5, 
                                    fractal_depth=5, time_steps=100,
                                    run_comparison=True):
    """
    Run a full string convergence simulation
    
    Args:
        dimensions: Number of dimensions
        voltage_levels: Number of voltage levels
        fractal_depth: Fractal depth
        time_steps: Number of time steps
        run_comparison: Whether to run comparison of methods
        
    Returns:
        Dictionary with simulation results
    """
    # Create fractal string convergence system
    fsc = FractalStringConvergence(
        dimensions=dimensions,
        voltage_levels=voltage_levels,
        fractal_depth=fractal_depth
    )
    
    # Run simulation
    simulation_results = fsc.run_convergence_simulation(time_steps=time_steps)
    
    # Run comparison if requested
    if run_comparison:
        comparison_results = fsc.compare_convergence_methods(time_steps=time_steps)
        simulation_results["comparison"] = comparison_results
    
    # Generate visualizations
    visualizations = fsc.generate_visualizations()
    
    # Convert to JSON-serializable format
    results = {
        "config": {
            "dimensions": dimensions,
            "voltage_levels": voltage_levels,
            "fractal_depth": fractal_depth,
            "use_weighted": fsc.use_weighted
        },
        "metrics": {
            "stability": float(np.mean(simulation_results["stability"])),
            "coherence": float(np.mean(simulation_results["coherence"])),
            "overall_score": float(simulation_results["overall_score"])
        }
    }
    
    if run_comparison:
        results["comparison"] = comparison_results
    
    # Save visualizations if directory exists
    if not os.path.exists("./fractal_calculus_results"):
        os.makedirs("./fractal_calculus_results")
    
    timestamp = int(time.time())
    
    for name, fig in visualizations.items():
        fig.write_html(f"./fractal_calculus_results/fractal_string_{name}_{timestamp}.html")
    
    # Save results
    with open(f"./fractal_calculus_results/fractal_string_results_{timestamp}.json", "w") as f:
        json.dump(results, f, indent=2)
    
    return results

if __name__ == "__main__":
    # Run a simulation when executed directly
    results = run_string_convergence_simulation(
        dimensions=7,
        voltage_levels=5,
        fractal_depth=5,
        time_steps=100
    )
    
    print(f"Simulation complete. Overall score: {results['metrics']['overall_score']:.4f}")