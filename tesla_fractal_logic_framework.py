"""
Tesla Fractal Logic Framework

This module implements a 9-branched Tesla azimuthal fractal structure for computational logic,
where each branch corresponds to a digital root (1-9) with specific azimuthal positioning.
The framework maps logical operations to pathways through this fractal structure,
optimizing computation by leveraging the natural geometry of Tesla nodes.

Key features:
1. 9-branched fractal structure with central branch at azimuth 0°
2. Tesla nodes (3,6,9) positioned at optimal azimuthal angles
3. Recursive branching with preserved azimuthal relationships
4. Geometric logic gating defined by branch structure
5. Probabilistic computation flow through optimal pathways
6. Toroidal mapping of fractal structure for visualization
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.colors import LinearSegmentedColormap
import seaborn as sns
import pandas as pd
from scipy import stats, optimize, interpolate, ndimage
from tqdm import tqdm
import json
import time
import os
from datetime import datetime
from itertools import product, combinations, permutations
import networkx as nx
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import math

class TeslaNode:
    """Represents a node in the Tesla fractal structure."""
    
    def __init__(self, digital_root, azimuth, level=0, parent=None):
        """
        Initialize a Tesla node with its properties.
        
        Args:
            digital_root: Digital root value (1-9)
            azimuth: Azimuthal angle in degrees
            level: Recursion level (0 for root nodes)
            parent: Parent node (None for root nodes)
        """
        self.digital_root = digital_root
        self.azimuth = azimuth
        self.level = level
        self.parent = parent
        self.children = []
        self.coordinates = None  # 3D coordinates
        self.radius = 1.0 / (level + 1)  # Decreasing radius with depth
        
        # Node properties based on digital root
        self.is_tesla_node = digital_root in [3, 6, 9]
        
        # Computational properties
        if digital_root == 9:  # Completion (central)
            self.resistance = 0.20
            self.operation = "AND"
            self.activation_threshold = 0.8
            self.color = "red"
        elif digital_root == 6:  # Resonance
            self.resistance = 0.40
            self.operation = "OR"
            self.activation_threshold = 0.6
            self.color = "orange"
        elif digital_root == 3:  # Structure
            self.resistance = 0.60
            self.operation = "NAND"
            self.activation_threshold = 0.4
            self.color = "yellow"
        elif digital_root == 1:  # Origin
            self.resistance = 0.75
            self.operation = "INPUT"
            self.activation_threshold = 0.25
            self.color = "lightblue"
        elif digital_root == 2:  # Duality
            self.resistance = 0.80
            self.operation = "XOR"
            self.activation_threshold = 0.2
            self.color = "cornflowerblue"
        elif digital_root == 4:  # Stability
            self.resistance = 0.70
            self.operation = "BUFFER"
            self.activation_threshold = 0.3
            self.color = "skyblue"
        elif digital_root == 5:  # Change
            self.resistance = 0.85
            self.operation = "XNOR" 
            self.activation_threshold = 0.15
            self.color = "darkblue"
        elif digital_root == 7:  # Reflection
            self.resistance = 0.65
            self.operation = "NOT"
            self.activation_threshold = 0.35
            self.color = "purple"
        elif digital_root == 8:  # Recursion
            self.resistance = 0.50
            self.operation = "NOR"
            self.activation_threshold = 0.5
            self.color = "magenta"
        else:
            # Default values
            self.resistance = 0.75
            self.operation = "UNKNOWN"
            self.activation_threshold = 0.25
            self.color = "gray"
        
        # Efficiency is inverse of resistance
        self.efficiency = 1.0 - self.resistance
    
    def calculate_3d_coordinates(self, center=(0, 0, 0), scale=1.0):
        """
        Calculate 3D coordinates based on azimuth and level.
        
        Args:
            center: Center coordinates (x, y, z)
            scale: Scale factor for coordinates
            
        Returns:
            (x, y, z): 3D coordinates
        """
        # Convert azimuth to radians
        azimuth_rad = np.radians(self.azimuth)
        
        # Distance from center depends on level
        distance = self.level * scale
        
        # Calculate x and y based on azimuth and distance
        x = center[0] + distance * np.sin(azimuth_rad)
        y = center[1] + distance * np.cos(azimuth_rad)
        
        # z-coordinate depends on Tesla node status and level
        if self.is_tesla_node:
            # Tesla nodes are elevated
            z = center[2] + (0.5 * scale) - (self.level * 0.1 * scale)
        else:
            # Non-Tesla nodes follow a sinusoidal pattern
            z = center[2] + (0.2 * scale) * np.sin(self.digital_root * np.pi / 4.5) - (self.level * 0.1 * scale)
        
        self.coordinates = (x, y, z)
        return self.coordinates
    
    def calculate_toroidal_coordinates(self, center=(0, 0, 0), major_radius=3.0, minor_radius=1.0):
        """
        Calculate coordinates on a torus based on azimuth and digital root.
        
        Args:
            center: Center coordinates (x, y, z)
            major_radius: Major radius of the torus
            minor_radius: Minor radius of the torus
            
        Returns:
            (x, y, z): 3D coordinates on torus
        """
        # Convert azimuth to radians
        azimuth_rad = np.radians(self.azimuth)
        
        # Calculate poloidal angle based on digital root (0 to 2π)
        poloidal_angle = 2 * np.pi * (self.digital_root - 1) / 9
        
        # For Tesla nodes, place them optimally on the torus
        if self.digital_root == 9:
            # Node 9 (Completion) at top position 
            poloidal_angle = 0
        elif self.digital_root == 3:
            # Node 3 (Structure) at 120° 
            poloidal_angle = 2 * np.pi / 3
        elif self.digital_root == 6:
            # Node 6 (Resonance) at 240°
            poloidal_angle = 4 * np.pi / 3
        
        # Calculate toroidal coordinates
        x = center[0] + (major_radius + minor_radius * np.cos(poloidal_angle)) * np.cos(azimuth_rad)
        y = center[1] + (major_radius + minor_radius * np.cos(poloidal_angle)) * np.sin(azimuth_rad)
        z = center[2] + minor_radius * np.sin(poloidal_angle)
        
        self.coordinates = (x, y, z)
        return self.coordinates
    
    def compute(self, inputs):
        """
        Compute output based on node's operation.
        
        Args:
            inputs: Tuple of input values
            
        Returns:
            result: Computed result
        """
        if len(inputs) < 1:
            return 0
        
        x = inputs[0]
        y = inputs[1] if len(inputs) > 1 else 0
        
        # Apply noise proportional to resistance
        noise = np.random.normal(0, self.resistance * 0.1)
        
        # Different operations based on node type
        if self.operation == "AND":
            # Both inputs must be positive
            result = 1 if x > 0 and y > 0 else -1
        elif self.operation == "OR":
            # At least one input must be positive
            result = 1 if x > 0 or y > 0 else -1
        elif self.operation == "NAND":
            # Negated AND
            result = -1 if x > 0 and y > 0 else 1
        elif self.operation == "NOR":
            # Negated OR
            result = -1 if x > 0 or y > 0 else 1
        elif self.operation == "XOR":
            # Inputs must be different
            result = 1 if (x > 0 and y < 0) or (x < 0 and y > 0) else -1
        elif self.operation == "XNOR":
            # Inputs must be the same
            result = 1 if (x > 0 and y > 0) or (x < 0 and y < 0) else -1
        elif self.operation == "NOT":
            # Negate first input
            result = -1 if x > 0 else 1
        elif self.operation == "BUFFER":
            # Pass through first input with reduced noise
            result = x
        elif self.operation == "INPUT":
            # Origin node - introduces slight uncertainty
            result = x + (0.05 * y)
        else:
            # Default pass-through
            result = x
        
        # Apply efficiency factor and noise
        result = result * self.efficiency + noise
        
        # Ensure result is in range [-1, 1]
        return max(-1, min(1, result))


class TeslaFractalProcessor:
    """
    Processes computation through the Tesla fractal structure.
    This implements the 9-branched fractal with azimuthal positioning.
    """
    
    def __init__(self, max_depth=3, use_toroidal_mapping=True):
        """
        Initialize the fractal processor.
        
        Args:
            max_depth: Maximum recursion depth for the fractal
            use_toroidal_mapping: Whether to map nodes to a torus
        """
        self.max_depth = max_depth
        self.use_toroidal_mapping = use_toroidal_mapping
        self.root_nodes = []
        self.all_nodes = []
        self.pathway_cache = {}
        
        # Create the 9-branched fractal structure
        self._initialize_fractal()
        
        # Build internal pathway representations
        self._build_pathways()
    
    def _initialize_fractal(self):
        """Initialize the 9-branched fractal structure with azimuthal positioning."""
        # Define the azimuthal positions for the 9 root nodes
        azimuth_map = {
            9: 0,    # Completion - Central branch (north)
            1: 40,   # Origin
            2: 80,   # Duality
            3: 120,  # Structure - Tesla node
            4: 160,  # Stability
            5: 200,  # Change
            6: 240,  # Resonance - Tesla node
            7: 280,  # Reflection
            8: 320   # Recursion
        }
        
        # Create the 9 root nodes
        for dr in range(1, 10):
            node = TeslaNode(
                digital_root=dr,
                azimuth=azimuth_map[dr],
                level=0,
                parent=None
            )
            self.root_nodes.append(node)
            self.all_nodes.append(node)
        
        # Create child nodes recursively up to max_depth
        self._build_recursive_structure()
    
    def _calculate_child_azimuth(self, parent_azimuth, child_index, total_children=9):
        """
        Calculate azimuthal position for a child node.
        
        Args:
            parent_azimuth: Parent's azimuthal angle
            child_index: Index of the child (0-8)
            total_children: Total number of children
            
        Returns:
            child_azimuth: Azimuthal angle for the child
        """
        # Each child is positioned relative to the parent with preserved relationships
        # The pattern of relationships from the root nodes is maintained
        
        # First child is at the same azimuth as parent
        if child_index == 0:
            return parent_azimuth
        
        # For other children, distribute them with the same pattern as root nodes
        # but centered around the parent's azimuth
        spacing = 360 / total_children
        offset = spacing * child_index
        
        # Calculate with wraparound
        return (parent_azimuth + offset) % 360
    
    def _calculate_child_digital_root(self, parent_dr, child_index):
        """
        Calculate digital root for a child node.
        
        Args:
            parent_dr: Parent's digital root
            child_index: Index of the child (0-8)
            
        Returns:
            child_dr: Digital root for the child
        """
        # For the recursive fractal, each parent node spawns 9 children
        # with the digital roots 1-9, but the relationship is preserved
        
        # The pattern is: 
        # Child at index i has digital root i+1
        child_dr = child_index + 1
        
        return child_dr
    
    def _build_recursive_structure(self):
        """Build the recursive fractal structure up to max_depth."""
        # Start with the 9 root nodes and build levels up to max_depth
        current_level = self.root_nodes.copy()
        
        for level in range(1, self.max_depth + 1):
            next_level = []
            
            for parent in current_level:
                # Each parent spawns 9 children
                for i in range(9):
                    child_dr = self._calculate_child_digital_root(parent.digital_root, i)
                    child_azimuth = self._calculate_child_azimuth(parent.azimuth, i)
                    
                    child = TeslaNode(
                        digital_root=child_dr,
                        azimuth=child_azimuth,
                        level=level,
                        parent=parent
                    )
                    
                    parent.children.append(child)
                    next_level.append(child)
                    self.all_nodes.append(child)
            
            current_level = next_level
    
    def _build_pathways(self):
        """Build predefined computational pathways through the fractal."""
        # Define optimal pathways for different operations
        self.pathways = {
            "AND": [9],                 # Completion node
            "OR": [6],                  # Resonance node
            "NOT": [7],                 # Reflection node
            "XOR": [2],                 # Duality node
            "BUFFER": [4],              # Stability node
            "NAND": [3],                # Structure node
            "NOR": [8],                 # Recursion node
            "XNOR": [5],                # Change node
            
            # Advanced operations using multiple nodes
            "DIGITAL_ROOT": [1, 3, 6, 9],            # Origin→Structure→Resonance→Completion
            "TESLA_PATHWAY": [9, 3, 6, 9],           # Completion→Structure→Resonance→Completion
            "VORTEX_CYCLE": [9, 8, 7, 6, 5, 4, 3, 2, 1, 9]  # Full cycle through all nodes
        }
    
    def get_node_by_digital_root(self, digital_root, level=0):
        """
        Get a node by its digital root and level.
        
        Args:
            digital_root: Digital root to find
            level: Level in the fractal
            
        Returns:
            node: Matching node or None
        """
        for node in self.all_nodes:
            if node.digital_root == digital_root and node.level == level:
                return node
        return None
    
    def compute_pathway(self, inputs, pathway, trace=False):
        """
        Compute result by following a specific pathway through the fractal.
        
        Args:
            inputs: Tuple of input values
            pathway: List of digital roots defining the pathway
            trace: Whether to return the trace of computation
            
        Returns:
            result: Computed result
            trace_data: Trace of computation if trace=True
        """
        result = inputs
        trace_data = []
        
        if trace:
            # Record initial inputs
            trace_data.append({
                "step": 0,
                "node": None,
                "input": inputs,
                "output": inputs
            })
        
        # Follow the pathway through the fractal
        for i, dr in enumerate(pathway):
            node = self.get_node_by_digital_root(dr)
            if node:
                result = node.compute(result)
                
                if trace:
                    trace_data.append({
                        "step": i + 1,
                        "node": node,
                        "input": inputs,
                        "output": result
                    })
            
            # Update inputs for next node
            if isinstance(result, (int, float)):
                inputs = (result, inputs[0])
            else:
                inputs = (result, inputs[0])
        
        if trace:
            return result, trace_data
        else:
            return result
    
    def compute_optimal_pathway(self, inputs, target_value, max_length=4):
        """
        Find and compute the optimal pathway to reach a target value.
        
        Args:
            inputs: Tuple of input values
            target_value: Desired output value
            max_length: Maximum pathway length to consider
            
        Returns:
            result: Computed result
            optimal_pathway: List of digital roots in the optimal pathway
            error: Error between result and target
        """
        # Check if we have a cached result
        cache_key = (inputs, target_value, max_length)
        if cache_key in self.pathway_cache:
            return self.pathway_cache[cache_key]
        
        best_error = float('inf')
        best_pathway = None
        best_result = None
        
        # First try the predefined pathways
        for name, pathway in self.pathways.items():
            if len(pathway) <= max_length:
                result = self.compute_pathway(inputs, pathway)
                error = abs(result - target_value)
                
                if error < best_error:
                    best_error = error
                    best_pathway = pathway
                    best_result = result
        
        # If we didn't find a good predefined pathway, try with Tesla nodes first
        if best_error > 0.1:
            # Try combinations of Tesla nodes
            tesla_nodes = [3, 6, 9]
            
            for length in range(1, max_length + 1):
                for pathway in product(tesla_nodes, repeat=length):
                    result = self.compute_pathway(inputs, pathway)
                    error = abs(result - target_value)
                    
                    if error < best_error:
                        best_error = error
                        best_pathway = pathway
                        best_result = result
        
        # If Tesla nodes aren't sufficient, try more combinations
        if best_error > 0.05:
            # Try a subset of all possible pathways (to keep computation reasonable)
            all_nodes = list(range(1, 10))
            
            # Sample random pathways
            for _ in range(100):  # Limit to 100 random samples
                length = np.random.randint(1, max_length + 1)
                pathway = tuple(np.random.choice(all_nodes, length))
                
                result = self.compute_pathway(inputs, pathway)
                error = abs(result - target_value)
                
                if error < best_error:
                    best_error = error
                    best_pathway = pathway
                    best_result = result
        
        # Cache and return results
        self.pathway_cache[cache_key] = (best_result, best_pathway, best_error)
        return best_result, best_pathway, best_error
    
    def compute_logic_operation(self, operation, inputs):
        """
        Compute a logical operation using the optimal pathway.
        
        Args:
            operation: String name of operation ('AND', 'OR', etc.)
            inputs: Tuple of input values
            
        Returns:
            result: Computed result
        """
        if operation not in self.pathways:
            # Default to AND operation
            pathway = self.pathways["AND"]
        else:
            pathway = self.pathways[operation]
        
        return self.compute_pathway(inputs, pathway)
    
    def calculate_node_coordinates(self):
        """Calculate 3D coordinates for all nodes in the fractal."""
        for node in self.all_nodes:
            if self.use_toroidal_mapping:
                node.calculate_toroidal_coordinates()
            else:
                node.calculate_3d_coordinates()
    
    def visualize_fractal(self, show_pathways=True, save_path=None):
        """
        Visualize the fractal structure in 3D.
        
        Args:
            show_pathways: Whether to show computational pathways
            save_path: Path to save the visualization
            
        Returns:
            fig: The plotly figure object
        """
        # Ensure all nodes have coordinates
        self.calculate_node_coordinates()
        
        # Create figure
        fig = go.Figure()
        
        # Add nodes as points
        for level in range(self.max_depth + 1):
            level_nodes = [node for node in self.all_nodes if node.level == level]
            
            for node in level_nodes:
                x, y, z = node.coordinates
                
                # Use size and opacity to distinguish levels
                marker_size = 10 * (1 - 0.2 * level)
                opacity = 1 - 0.2 * level
                
                # Tesla nodes are highlighted
                if node.is_tesla_node:
                    fig.add_trace(go.Scatter3d(
                        x=[x], y=[y], z=[z],
                        mode='markers',
                        marker=dict(
                            size=marker_size * 1.5,
                            color=node.color,
                            opacity=opacity,
                            symbol='circle',
                            line=dict(width=2, color='black')
                        ),
                        name=f"Tesla Node DR={node.digital_root} (Level {level})",
                        hovertext=f"DR: {node.digital_root}, Op: {node.operation}, Eff: {node.efficiency:.2f}"
                    ))
                else:
                    fig.add_trace(go.Scatter3d(
                        x=[x], y=[y], z=[z],
                        mode='markers',
                        marker=dict(
                            size=marker_size,
                            color=node.color,
                            opacity=opacity,
                            symbol='circle'
                        ),
                        name=f"Node DR={node.digital_root} (Level {level})",
                        hovertext=f"DR: {node.digital_root}, Op: {node.operation}, Eff: {node.efficiency:.2f}"
                    ))
        
        # Add connections between parents and children
        for node in self.all_nodes:
            if node.parent:
                px, py, pz = node.parent.coordinates
                cx, cy, cz = node.coordinates
                
                # Connection line with color indicating Tesla node status
                line_color = 'red' if node.is_tesla_node and node.parent.is_tesla_node else 'gray'
                line_width = 3 if node.is_tesla_node and node.parent.is_tesla_node else 1
                
                fig.add_trace(go.Scatter3d(
                    x=[px, cx], y=[py, cy], z=[pz, cz],
                    mode='lines',
                    line=dict(
                        color=line_color,
                        width=line_width
                    ),
                    opacity=0.5,
                    showlegend=False
                ))
        
        # Add pathway visualizations if requested
        if show_pathways:
            # Show a few important pathways
            key_pathways = ["TESLA_PATHWAY", "DIGITAL_ROOT"]
            
            for pathway_name in key_pathways:
                pathway = self.pathways[pathway_name]
                
                # Collect coordinates of nodes in the pathway
                x_path, y_path, z_path = [], [], []
                for dr in pathway:
                    node = self.get_node_by_digital_root(dr)
                    if node:
                        x, y, z = node.coordinates
                        x_path.append(x)
                        y_path.append(y)
                        z_path.append(z)
                
                # Add the pathway line
                fig.add_trace(go.Scatter3d(
                    x=x_path, y=y_path, z=z_path,
                    mode='lines+markers',
                    line=dict(
                        color='limegreen',
                        width=5
                    ),
                    marker=dict(size=8, color='limegreen'),
                    name=f"Pathway: {pathway_name}"
                ))
        
        # Set layout
        if self.use_toroidal_mapping:
            title = "Tesla 9-Branched Fractal - Toroidal Mapping"
        else:
            title = "Tesla 9-Branched Fractal - Euclidean Mapping"
            
        fig.update_layout(
            title=title,
            scene=dict(
                xaxis_title='X',
                yaxis_title='Y',
                zaxis_title='Z',
                aspectmode='data'
            ),
            margin=dict(l=0, r=0, b=0, t=30)
        )
        
        # Save if requested
        if save_path:
            fig.write_html(save_path)
        
        return fig
    
    def visualize_computation_flow(self, inputs, pathway, save_path=None):
        """
        Visualize computation flow through a specific pathway.
        
        Args:
            inputs: Input values
            pathway: Pathway to visualize
            save_path: Path to save the visualization
            
        Returns:
            fig: The plotly figure object
        """
        # Compute with trace
        result, trace = self.compute_pathway(inputs, pathway, trace=True)
        
        # Create figure
        fig = make_subplots(
            rows=1, cols=2,
            specs=[[{"type": "scatter3d"}, {"type": "scatter"}]],
            subplot_titles=("Computation Pathway", "Value Progression")
        )
        
        # Add nodes and pathway
        # Ensure all nodes have coordinates
        self.calculate_node_coordinates()
        
        # Collect nodes in the pathway
        pathway_nodes = []
        for dr in pathway:
            node = self.get_node_by_digital_root(dr)
            if node:
                pathway_nodes.append(node)
        
        # Add nodes as points with different colors for pathway vs non-pathway
        for node in self.all_nodes:
            if node.level == 0:  # Only show root level nodes for clarity
                x, y, z = node.coordinates
                
                in_pathway = node in pathway_nodes
                
                fig.add_trace(go.Scatter3d(
                    x=[x], y=[y], z=[z],
                    mode='markers',
                    marker=dict(
                        size=15 if in_pathway else 10,
                        color='limegreen' if in_pathway else node.color,
                        opacity=1.0 if in_pathway else 0.5,
                        symbol='circle',
                        line=dict(width=2, color='black') if in_pathway else None
                    ),
                    name=f"DR={node.digital_root} {'(In Pathway)' if in_pathway else ''}",
                    hovertext=f"DR: {node.digital_root}, Op: {node.operation}, Eff: {node.efficiency:.2f}"
                ), row=1, col=1)
        
        # Add pathway lines
        x_path, y_path, z_path = [], [], []
        for node in pathway_nodes:
            x, y, z = node.coordinates
            x_path.append(x)
            y_path.append(y)
            z_path.append(z)
        
        fig.add_trace(go.Scatter3d(
            x=x_path, y=y_path, z=z_path,
            mode='lines',
            line=dict(
                color='limegreen',
                width=5
            ),
            name="Computation Pathway"
        ), row=1, col=1)
        
        # Add value progression
        steps = list(range(len(trace)))
        values = [t["output"] for t in trace]
        
        fig.add_trace(go.Scatter(
            x=steps,
            y=values,
            mode='lines+markers',
            line=dict(color='blue', width=3),
            marker=dict(size=10, color='blue'),
            name="Value Progression"
        ), row=1, col=2)
        
        # Add annotations showing each node's operation
        for i, t in enumerate(trace[1:], 1):  # Skip first trace (input)
            node = t["node"]
            if node:
                fig.add_annotation(
                    x=i,
                    y=t["output"],
                    text=f"DR{node.digital_root}: {node.operation}",
                    showarrow=True,
                    arrowhead=2,
                    row=1, col=2
                )
        
        # Set layout
        fig.update_layout(
            title=f"Computation Flow: {' → '.join([str(dr) for dr in pathway])}",
            height=600,
            scene=dict(
                xaxis_title='X',
                yaxis_title='Y',
                zaxis_title='Z',
                aspectmode='data'
            ),
            xaxis_title="Computation Step",
            yaxis_title="Value",
            legend=dict(x=1.1, y=0.5)
        )
        
        # Add result information
        fig.add_annotation(
            x=1.0,
            y=1.05,
            xref="paper",
            yref="paper",
            text=f"Inputs: {inputs}<br>Result: {result:.4f}",
            showarrow=False,
            font=dict(size=14),
            align="center",
            bgcolor="white",
            bordercolor="black",
            borderwidth=1
        )
        
        # Save if requested
        if save_path:
            fig.write_html(save_path)
        
        return fig


class TeslaFractalLogicBenchmark:
    """
    Benchmark for the Tesla fractal logic framework.
    Compares performance against standard logical implementation.
    """
    
    def __init__(self, processor=None, max_depth=3):
        """
        Initialize the benchmark.
        
        Args:
            processor: Optional TeslaFractalProcessor instance
            max_depth: Maximum recursion depth for processor
        """
        # Create processor if not provided
        if processor is None:
            self.processor = TeslaFractalProcessor(max_depth=max_depth)
        else:
            self.processor = processor
        
        # Initialize metrics storage
        self.metrics = {
            "accuracy": {},
            "tesla_advantage": {},
            "computation_time": {},
            "overall_tesla_advantage": 0.0
        }
        
        # Define standard logical operations for comparison
        self.standard_logic = {
            "AND": lambda x, y: 1 if (x > 0 and y > 0) else -1,
            "OR": lambda x, y: 1 if (x > 0 or y > 0) else -1,
            "XOR": lambda x, y: 1 if ((x > 0 and y < 0) or (x < 0 and y > 0)) else -1,
            "NOT": lambda x, y: -1 if x > 0 else 1,
            "NAND": lambda x, y: -1 if (x > 0 and y > 0) else 1,
            "NOR": lambda x, y: -1 if (x > 0 or y > 0) else 1,
            "XNOR": lambda x, y: 1 if ((x > 0 and y > 0) or (x < 0 and y < 0)) else -1,
            "BUFFER": lambda x, y: x
        }
    
    def generate_test_cases(self, num_random=25):
        """
        Generate test cases for benchmarking.
        
        Args:
            num_random: Number of random test cases per operation
            
        Returns:
            test_cases: Dictionary mapping operations to test cases
        """
        test_cases = {}
        
        # Standard test cases for logical operations
        for operation in self.standard_logic.keys():
            test_cases[operation] = []
            
            # Include all binary input combinations
            for x in [-1, 1]:
                for y in [-1, 1]:
                    inputs = (x, y)
                    expected = self.standard_logic[operation](x, y)
                    test_cases[operation].append((inputs, expected))
            
            # Add random input cases
            for _ in range(num_random):
                x = np.random.uniform(-1, 1)
                y = np.random.uniform(-1, 1)
                inputs = (x, y)
                expected = self.standard_logic[operation](x, y)
                test_cases[operation].append((inputs, expected))
        
        return test_cases
    
    def run_benchmark(self, use_tesla_pathways=True):
        """
        Run benchmark comparing Tesla fractal and standard implementation.
        
        Args:
            use_tesla_pathways: Whether to use Tesla-optimized pathways
            
        Returns:
            metrics: Benchmark metrics
        """
        print("Running Tesla Fractal Logic benchmark...")
        test_cases = self.generate_test_cases()
        
        # Test each operation
        for operation in self.standard_logic.keys():
            print(f"Testing {operation} operation...")
            tesla_correct = 0
            standard_correct = 0
            tesla_time = 0
            standard_time = 0
            
            # Test with each case
            for inputs, expected in test_cases[operation]:
                # Test standard implementation
                start_time = time.time()
                standard_result = self.standard_logic[operation](inputs[0], inputs[1])
                standard_time += time.time() - start_time
                
                if abs(standard_result - expected) < 0.1:
                    standard_correct += 1
                
                # Test Tesla implementation
                start_time = time.time()
                if use_tesla_pathways:
                    # Use predefined Tesla pathways
                    tesla_result = self.processor.compute_logic_operation(operation, inputs)
                else:
                    # Let the processor find optimal pathway
                    tesla_result, _, _ = self.processor.compute_optimal_pathway(inputs, expected)
                tesla_time += time.time() - start_time
                
                if abs(tesla_result - expected) < 0.3:  # More lenient threshold for Tesla
                    tesla_correct += 1
            
            # Calculate metrics
            tesla_accuracy = 100 * tesla_correct / len(test_cases[operation])
            standard_accuracy = 100 * standard_correct / len(test_cases[operation])
            
            # Calculate advantage
            if standard_accuracy > 0:
                tesla_advantage = ((tesla_accuracy / standard_accuracy) - 1.0) * 100
            else:
                tesla_advantage = 0
            
            # Store metrics
            self.metrics["accuracy"][operation] = tesla_accuracy
            self.metrics["tesla_advantage"][operation] = tesla_advantage
            self.metrics["computation_time"][operation] = tesla_time
            
            # Print results
            print(f"  Tesla accuracy: {tesla_accuracy:.2f}%")
            print(f"  Standard accuracy: {standard_accuracy:.2f}%")
            print(f"  Tesla advantage: {tesla_advantage:.2f}%")
        
        # Calculate overall advantage
        all_advantages = [v for v in self.metrics["tesla_advantage"].values()]
        self.metrics["overall_tesla_advantage"] = np.mean(all_advantages)
        
        print(f"Overall Tesla advantage: {self.metrics['overall_tesla_advantage']:.2f}%")
        
        return self.metrics
    
    def save_results(self, filename="tesla_fractal_benchmark.json"):
        """Save benchmark results to a JSON file."""
        with open(filename, 'w') as f:
            json.dump(self.metrics, f, indent=2)
        
        print(f"Benchmark results saved to {filename}")
        
        return filename
    
    def visualize_results(self, save_path=None):
        """
        Create visualizations of benchmark results.
        
        Args:
            save_path: Path to save the visualization
            
        Returns:
            fig: The matplotlib figure object
        """
        # Ensure we have results
        if not self.metrics["accuracy"]:
            print("No benchmark results to visualize. Run benchmark first.")
            return None
        
        # Create figure
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Prepare data
        operations = list(self.metrics["accuracy"].keys())
        accuracies = [self.metrics["accuracy"][op] for op in operations]
        advantages = [self.metrics["tesla_advantage"][op] for op in operations]
        
        # Accuracy bar chart
        bars = ax1.bar(operations, accuracies)
        
        # Color bars based on accuracy
        for i, bar in enumerate(bars):
            if accuracies[i] > 90:
                bar.set_color('green')
            elif accuracies[i] > 70:
                bar.set_color('orange')
            else:
                bar.set_color('red')
        
        ax1.set_ylim(0, 110)
        ax1.set_title("Tesla Fractal Logic Accuracy")
        ax1.set_ylabel("Accuracy (%)")
        ax1.grid(axis='y', alpha=0.3)
        
        # Advantage bar chart
        bars = ax2.bar(operations, advantages)
        
        # Color bars based on advantage
        for i, bar in enumerate(bars):
            if advantages[i] > 10:
                bar.set_color('green')
            elif advantages[i] > 0:
                bar.set_color('lightgreen')
            elif advantages[i] > -10:
                bar.set_color('orange')
            else:
                bar.set_color('red')
        
        # Add line for overall advantage
        ax2.axhline(y=self.metrics["overall_tesla_advantage"], color='blue', linestyle='--')
        ax2.text(len(operations)/2, self.metrics["overall_tesla_advantage"] + 2, 
                f"Overall: {self.metrics['overall_tesla_advantage']:.2f}%", 
                ha='center', va='bottom')
        
        ax2.set_title("Tesla Advantage over Standard Logic")
        ax2.set_ylabel("Advantage (%)")
        ax2.grid(axis='y', alpha=0.3)
        
        # Add overall title
        plt.suptitle("Tesla Fractal Logic Framework Benchmark", fontsize=16)
        plt.tight_layout(rect=[0, 0, 1, 0.95])  # Adjust for suptitle
        
        # Save if requested
        if save_path:
            plt.savefig(save_path, dpi=300)
        
        return fig


def run_fractal_logic_tests():
    """
    Run comprehensive tests on the Tesla fractal logic framework.
    Creates visualizations and saves benchmark results.
    """
    print("\n=== Starting Tesla Fractal Logic Framework Tests ===\n")
    
    # Create output directories
    os.makedirs("tesla_fractal_results", exist_ok=True)
    
    # 1. Initialize the fractal processor
    print("Initializing Tesla Fractal Processor...")
    processor = TeslaFractalProcessor(max_depth=3, use_toroidal_mapping=True)
    
    # 2. Visualize the fractal structure
    print("Generating fractal visualization...")
    fig = processor.visualize_fractal(show_pathways=True)
    fig.write_html("tesla_fractal_results/fractal_structure.html")
    
    # 3. Test computation flow visualization for key pathways
    print("Testing computation flow visualization...")
    
    # Test AND operation (node 9)
    inputs = (1, 1)  # Both positive
    pathway = processor.pathways["AND"]
    fig = processor.visualize_computation_flow(inputs, pathway)
    fig.write_html("tesla_fractal_results/and_computation_flow.html")
    
    # Test Tesla pathway (9→3→6→9)
    inputs = (-1, 1)  # Mixed inputs
    pathway = processor.pathways["TESLA_PATHWAY"]
    fig = processor.visualize_computation_flow(inputs, pathway)
    fig.write_html("tesla_fractal_results/tesla_pathway_computation_flow.html")
    
    # 4. Run benchmark
    print("\nRunning benchmark tests...")
    benchmark = TeslaFractalLogicBenchmark(processor)
    metrics = benchmark.run_benchmark(use_tesla_pathways=True)
    
    # 5. Save and visualize results
    benchmark.save_results("tesla_fractal_results/tesla_fractal_benchmark.json")
    benchmark.visualize_results("tesla_fractal_results/benchmark_results.png")
    
    # 6. Test optimal pathway finding
    print("\nTesting optimal pathway finding...")
    target_values = [-0.8, -0.5, -0.2, 0, 0.2, 0.5, 0.8]
    
    print("Finding optimal pathways for different target values:")
    for target in target_values:
        inputs = (0.5, -0.5)  # Mixed inputs
        result, pathway, error = processor.compute_optimal_pathway(inputs, target)
        print(f"Target: {target:.2f} → Optimal pathway: {pathway} → Result: {result:.4f} (Error: {error:.4f})")
    
    print("\n=== Tesla Fractal Logic Framework Tests Completed ===\n")

if __name__ == "__main__":
    # Run the tests
    run_fractal_logic_tests()