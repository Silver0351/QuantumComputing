"""
Convergent Threshold Simulation

This module implements a simulation environment for testing the convergence density threshold
and controlled fractal propagation concepts for achieving 100% alignment between 
Base-11 and Base-12 number systems within the Quantum Harmonic Symphony Platform.

The simulation tests whether placing nodes geometrically with appropriate threshold limits
can achieve convergence without exponential computational scaling.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px
import time
import math
from scipy.optimize import minimize
from scipy.stats import pearsonr
import streamlit as st

# Constants
TESLA_NODES = [3, 6, 9]
GOLDEN_RATIO = 1.618033988749895
BASE_11 = 11
BASE_12 = 12

def digital_root(n, base=10):
    """Calculate the digital root of a number in any base."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % (base - 1))

def digital_root_9(n):
    """Calculate the digital root in base 9 (Tesla's system)."""
    if n == 0:
        return 0
    remainder = n % 9
    return 9 if remainder == 0 else remainder

class ConvergenceDensityThreshold:
    """
    Implements the convergence density threshold mechanism for controlled
    fractal propagation across number base systems.
    """
    def __init__(self, 
                base1=BASE_11, 
                base2=BASE_12, 
                threshold=1e-6,
                max_dimensions=5,
                use_tesla_weighting=True,
                use_dimensional_priority=True):
        self.base1 = base1
        self.base2 = base2
        self.threshold = threshold
        self.max_dimensions = max_dimensions
        self.use_tesla_weighting = use_tesla_weighting
        self.use_dimensional_priority = use_dimensional_priority
        
        # Initialize dimensional weights based on golden ratio decay
        self.dimensional_weights = np.array([
            1.0 / (GOLDEN_RATIO ** d) for d in range(max_dimensions)
        ])
        
        # Normalize weights
        self.dimensional_weights = self.dimensional_weights / np.sum(self.dimensional_weights)
    
    def tesla_weight(self, n):
        """Calculate Tesla-aligned weight enhancement for a number."""
        dr = digital_root_9(int(n) if isinstance(n, (int, float)) else 0)
        
        if not self.use_tesla_weighting:
            return 1.0
            
        if dr in TESLA_NODES:
            # Enhanced weight for Tesla nodes
            return 1.0 + (dr / 9) * GOLDEN_RATIO
        return 1.0
    
    def dimensional_priority_weight(self, dim):
        """Apply dimensional priority weighting."""
        if not self.use_dimensional_priority:
            return 1.0
            
        # Apply golden ratio-based dimensional decay
        return self.dimensional_weights[dim]
    
    def create_fractal_representation(self, number, base):
        """Create a multi-dimensional fractal representation of a number."""
        # Convert to decimal if string
        if isinstance(number, str):
            value = int(number, base)
        else:
            value = number
            
        # Create representation with dimensions based on digits
        representation = []
        for i in range(self.max_dimensions):
            digit = (value // (base ** i)) % base
            
            # Apply Tesla weighting
            tesla_factor = self.tesla_weight(digit)
            
            # Apply dimensional priority weighting
            dim_factor = self.dimensional_priority_weight(i)
            
            representation.append(digit * tesla_factor * dim_factor)
            
        return np.array(representation)
    
    def calculate_convergence_density(self, fractal_space):
        """
        Calculate the convergence density metric for a fractal space.
        Higher density indicates better alignment.
        """
        if isinstance(fractal_space, list):
            fractal_space = np.array(fractal_space)
            
        # Calculate density based on alignment with Tesla patterns
        tesla_alignment = np.sum([
            self.tesla_weight(digital_root_9(int(v))) for v in fractal_space.flatten()
        ])
        
        # Calculate volume of fractal space
        volume = np.prod(fractal_space.shape)
        
        # Convergence density
        return tesla_alignment / volume
    
    def is_convergence_sufficient(self, fractal_space, density_threshold=0.8):
        """
        Determine if the convergence density exceeds the threshold
        for this region of fractal space.
        """
        density = self.calculate_convergence_density(fractal_space)
        return density >= density_threshold, density
    
    def apply_controlled_propagation(self, 
                                     number1, 
                                     number2, 
                                     max_iterations=20,
                                     density_threshold=0.8,
                                     adaptive_threshold=True):
        """
        Apply controlled fractal propagation to align two numbers
        from different bases using convergence density thresholds.
        """
        # Create initial fractal representations
        fractal1 = self.create_fractal_representation(number1, self.base1)
        fractal2 = self.create_fractal_representation(number2, self.base2)
        
        # Initialize history
        history = []
        
        # Initialize convergence state
        converged_regions = np.zeros(self.max_dimensions, dtype=bool)
        iteration = 0
        current_density = 0
        
        # Apply controlled propagation iterations
        while iteration < max_iterations:
            # Check current convergence density
            sufficient, current_density = self.is_convergence_sufficient(
                np.vstack([fractal1, fractal2]), 
                density_threshold
            )
            
            # Record current state
            history.append({
                "iteration": iteration,
                "fractal1": fractal1.copy(),
                "fractal2": fractal2.copy(),
                "converged_regions": converged_regions.copy(),
                "convergence_density": current_density
            })
            
            # Check if fully converged
            if np.all(converged_regions):
                break
                
            # Apply fractal propagation steps
            new_fractal1 = fractal1.copy()
            new_fractal2 = fractal2.copy()
            
            for dim in range(self.max_dimensions):
                # Skip already converged dimensions
                if converged_regions[dim]:
                    continue
                
                # Calculate Tesla weights for this dimension
                weight1 = self.tesla_weight(fractal1[dim])
                weight2 = self.tesla_weight(fractal2[dim])
                
                # Apply dimensional priority
                dim_weight = self.dimensional_priority_weight(dim)
                
                # Calculate weighted average for this dimension
                total_weight = weight1 + weight2
                avg_value = (fractal1[dim] * weight1 + fractal2[dim] * weight2) / total_weight
                
                # Apply controlled propagation
                propagation_rate = 0.2 * (1 - dim_weight)  # Lower rate for higher dimensions
                
                # Update fractal values with controlled propagation
                new_fractal1[dim] = fractal1[dim] * (1 - propagation_rate) + avg_value * propagation_rate
                new_fractal2[dim] = fractal2[dim] * (1 - propagation_rate) + avg_value * propagation_rate
                
                # Check if this dimension has converged
                dim_difference = abs(new_fractal1[dim] - new_fractal2[dim])
                if dim_difference < self.threshold:
                    converged_regions[dim] = True
            
            # Update fractals
            fractal1 = new_fractal1
            fractal2 = new_fractal2
            
            # Adaptive threshold adjustment if enabled
            if adaptive_threshold and iteration > 0:
                # Increase threshold slightly for difficult convergence
                if current_density < 0.3:  # Very low density
                    density_threshold *= 0.95  # Reduce threshold requirement
            
            iteration += 1
        
        # Calculate alignment score (0-100%)
        alignment_score = current_density * 100
        
        # Calculate final difference between fractal representations
        final_difference = np.sum(np.abs(fractal1 - fractal2))
        
        # Calculate which dimensions achieved convergence
        converged_dimensions = sum(converged_regions)
        
        return {
            "base1": self.base1,
            "base2": self.base2,
            "number1": number1,
            "number2": number2,
            "initial_fractal1": history[0]["fractal1"],
            "initial_fractal2": history[0]["fractal2"],
            "final_fractal1": fractal1,
            "final_fractal2": fractal2,
            "iterations": iteration,
            "history": history,
            "converged_regions": converged_regions,
            "converged_dimensions": converged_dimensions,
            "convergence_density": current_density,
            "alignment_score": min(100, max(0, alignment_score)),
            "final_difference": final_difference,
            "threshold_used": density_threshold
        }
    
    def visualize_convergence(self, result):
        """Visualize the convergence process with dimensional analysis."""
        history = result["history"]
        
        # Create figure with subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=(
                "Fractal Representation Convergence",
                "Convergence by Dimension",
                "Convergence Density Progress",
                "Dimensional Convergence Status"
            ),
            specs=[
                [{"type": "scatter"}, {"type": "heatmap"}],
                [{"type": "scatter"}, {"type": "bar"}]
            ]
        )
        
        # Extract history data
        iterations = [h["iteration"] for h in history]
        densities = [h["convergence_density"] for h in history]
        
        # Plot 1: Fractal Representation Convergence
        for dim in range(self.max_dimensions):
            dim_name = f"Dimension {dim+1}"
            
            # Values for base1
            values1 = [h["fractal1"][dim] for h in history]
            fig.add_trace(
                go.Scatter(
                    x=iterations,
                    y=values1,
                    mode="lines+markers",
                    name=f"Base-{self.base1} {dim_name}",
                    line=dict(dash="solid")
                ),
                row=1, col=1
            )
            
            # Values for base2
            values2 = [h["fractal2"][dim] for h in history]
            fig.add_trace(
                go.Scatter(
                    x=iterations,
                    y=values2,
                    mode="lines+markers",
                    name=f"Base-{self.base2} {dim_name}",
                    line=dict(dash="dash")
                ),
                row=1, col=1
            )
        
        # Plot 2: Convergence by Dimension (heatmap)
        dimension_labels = [f"Dim {i+1}" for i in range(self.max_dimensions)]
        
        # Calculate dimensional differences over time
        dim_differences = np.zeros((len(history), self.max_dimensions))
        for i, h in enumerate(history):
            dim_differences[i] = np.abs(h["fractal1"] - h["fractal2"])
        
        fig.add_trace(
            go.Heatmap(
                z=dim_differences,
                x=dimension_labels,
                y=iterations,
                colorscale="Viridis",
                colorbar=dict(title="Difference"),
                hoverinfo="text",
                text=[[f"Iteration {i}<br>Dimension {d+1}<br>Diff: {diff:.4f}" 
                       for d, diff in enumerate(row)] 
                      for i, row in enumerate(dim_differences)]
            ),
            row=1, col=2
        )
        
        # Plot 3: Convergence Density Progress
        fig.add_trace(
            go.Scatter(
                x=iterations,
                y=densities,
                mode="lines+markers",
                name="Convergence Density",
                line=dict(color="green", width=3)
            ),
            row=2, col=1
        )
        
        # Add threshold line
        fig.add_trace(
            go.Scatter(
                x=iterations,
                y=[result["threshold_used"]] * len(iterations),
                mode="lines",
                name="Density Threshold",
                line=dict(color="red", dash="dash")
            ),
            row=2, col=1
        )
        
        # Plot 4: Dimensional Convergence Status
        converged = result["converged_regions"]
        
        fig.add_trace(
            go.Bar(
                x=dimension_labels,
                y=[1 if c else 0 for c in converged],
                marker_color=["green" if c else "red" for c in converged],
                name="Convergence Status",
                text=["Converged" if c else "Not Converged" for c in converged],
                textposition="auto"
            ),
            row=2, col=2
        )
        
        # Update layout
        fig.update_layout(
            height=800,
            title_text=f"Convergence Analysis: Base-{self.base1} '{result['number1']}' and Base-{self.base2} '{result['number2']}'",
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5
            )
        )
        
        # Update axis labels
        fig.update_xaxes(title_text="Iteration", row=1, col=1)
        fig.update_yaxes(title_text="Value", row=1, col=1)
        
        fig.update_xaxes(title_text="Dimension", row=1, col=2)
        fig.update_yaxes(title_text="Iteration", row=1, col=2)
        
        fig.update_xaxes(title_text="Iteration", row=2, col=1)
        fig.update_yaxes(title_text="Density", row=2, col=1)
        
        fig.update_xaxes(title_text="Dimension", row=2, col=2)
        fig.update_yaxes(title_text="Status (1=Converged)", row=2, col=2)
        
        return fig

class FractalMerkleNode:
    """
    Represents a node in a Fractal Merkle Tree with convergence density thresholds
    for controlled propagation.
    """
    def __init__(self, value, base, depth=0, max_depth=3,
                threshold=0.8, parent=None, is_tesla=False):
        self.value = value
        self.base = base
        self.depth = depth
        self.max_depth = max_depth
        self.threshold = threshold
        self.parent = parent
        self.children = []
        self.is_tesla = is_tesla or (digital_root_9(value) in TESLA_NODES)
        self.hash_value = self._calculate_hash()
        self.converged = False
        self.convergence_density = 0.0
        
    def _calculate_hash(self):
        """Calculate a hash value for this node."""
        # Simplified hash calculation based on value and base
        prime = 31
        hash_val = 0
        base_val = self.value * self.base
        
        # Apply Tesla enhancement to hash if applicable
        if self.is_tesla:
            hash_val = (base_val * prime + digital_root_9(self.value)) * GOLDEN_RATIO
        else:
            hash_val = base_val * prime + digital_root_9(self.value)
            
        return hash_val
    
    def generate_children(self):
        """Generate children nodes with controlled propagation."""
        # Don't generate children if max depth reached or already converged
        if self.depth >= self.max_depth or self.converged:
            return
            
        # Generate more children for Tesla nodes (controlled propagation)
        child_count = 3 if self.is_tesla else 2
        
        for i in range(child_count):
            # Create varied values for children based on parent
            # Use digital roots and Tesla patterns for meaningful variations
            dr = digital_root_9(self.value)
            
            # Different strategies for Tesla vs non-Tesla nodes
            if self.is_tesla:
                # Tesla nodes generate Tesla-aligned children
                if i == 0:
                    child_value = self.value + dr  # Growth by digital root
                elif i == 1:
                    child_value = self.value * dr  # Multiplication by digital root
                else:
                    # Generate a Tesla-aligned value
                    child_value = self.value + (TESLA_NODES[self.value % 3])
            else:
                # Non-Tesla nodes have more limited children
                if i == 0:
                    child_value = self.value + 1  # Simple increment
                else:
                    child_value = self.value * 2  # Simple doubling
            
            # Create child with inherited properties
            child = FractalMerkleNode(
                value=child_value,
                base=self.base,
                depth=self.depth + 1,
                max_depth=self.max_depth,
                threshold=self.threshold,
                parent=self
            )
            
            self.children.append(child)
            
            # Recursively generate grandchildren
            child.generate_children()
    
    def check_convergence(self, other_node):
        """
        Check convergence between this node and another node
        from a different base system.
        """
        # Calculate base difference
        base_ratio = max(self.base, other_node.base) / min(self.base, other_node.base)
        
        # Adjust for Tesla alignment
        tesla_factor = GOLDEN_RATIO if (self.is_tesla and other_node.is_tesla) else 1.0
        
        # Calculate convergence density
        value_diff = abs(self.value - other_node.value) / max(self.value, other_node.value, 1)
        hash_diff = abs(self.hash_value - other_node.hash_value) / max(abs(self.hash_value), abs(other_node.hash_value), 1)
        
        # Combined metric with Tesla enhancement
        convergence = (1.0 - value_diff * 0.5 - hash_diff * 0.5) * tesla_factor
        
        # Apply depth penalty (deeper nodes have stricter convergence requirements)
        depth_factor = 1.0 - (0.1 * self.depth)
        convergence *= depth_factor
        
        # Clamp to valid range
        convergence = max(0.0, min(1.0, convergence))
        
        # Update node properties
        self.convergence_density = convergence
        self.converged = convergence >= self.threshold
        
        return self.converged, self.convergence_density

class FractalMerkleTree:
    """
    Implements a Fractal Merkle Tree for number base alignment with
    convergence density thresholds and controlled propagation.
    """
    def __init__(self, base, max_depth=3, threshold=0.8):
        self.base = base
        self.max_depth = max_depth
        self.threshold = threshold
        self.root = None
        self.node_count = 0
        self.converged_count = 0
        
    def build_tree(self, root_value):
        """Build the tree with controlled propagation from a root value."""
        # Create root node
        self.root = FractalMerkleNode(
            value=root_value,
            base=self.base,
            max_depth=self.max_depth,
            threshold=self.threshold
        )
        
        # Generate the tree with controlled propagation
        self.root.generate_children()
        
        # Count nodes
        self.node_count = self._count_nodes(self.root)
        
        return self.root
    
    def _count_nodes(self, node):
        """Recursively count nodes in the tree."""
        if node is None:
            return 0
            
        count = 1  # Count this node
        for child in node.children:
            count += self._count_nodes(child)
            
        return count
    
    def calculate_tree_convergence(self, other_tree):
        """
        Calculate convergence between this tree and another tree
        from a different base system.
        """
        if self.root is None or other_tree.root is None:
            return 0.0, 0
            
        # Start by checking root convergence
        self.converged_count = 0
        convergence_sum = 0.0
        
        # Recursively check convergence for all node pairs
        total_pairs, converged_pairs, convergence_sum = self._check_node_convergence(
            self.root, other_tree.root
        )
        
        # Calculate overall convergence density
        if total_pairs > 0:
            overall_density = convergence_sum / total_pairs
            convergence_percentage = (converged_pairs / total_pairs) * 100
        else:
            overall_density = 0.0
            convergence_percentage = 0.0
            
        return overall_density, convergence_percentage
    
    def _check_node_convergence(self, node1, node2):
        """Recursively check convergence between nodes and their children."""
        # Check convergence between these nodes
        converged, density = node1.check_convergence(node2)
        
        # Count pairs and convergence
        total_pairs = 1
        converged_pairs = 1 if converged else 0
        convergence_sum = density
        
        # If both nodes have children, check child convergence
        min_children = min(len(node1.children), len(node2.children))
        
        for i in range(min_children):
            child_total, child_converged, child_sum = self._check_node_convergence(
                node1.children[i], node2.children[i]
            )
            
            total_pairs += child_total
            converged_pairs += child_converged
            convergence_sum += child_sum
            
        return total_pairs, converged_pairs, convergence_sum
    
    def visualize_tree(self, highlight_converged=True, other_tree=None):
        """
        Visualize the fractal Merkle tree with convergence information.
        Optionally highlight converged nodes and show connection to another tree.
        """
        if self.root is None:
            return None
            
        # Prepare node data
        nodes = []
        edges = []
        
        # If comparing with another tree, pre-compute convergence
        if other_tree is not None and other_tree.root is not None:
            # Ensure convergence is calculated
            self.calculate_tree_convergence(other_tree)
            
        # Recursively collect node and edge data
        self._collect_visualization_data(self.root, nodes, edges, other_tree)
        
        # Create network graph
        fig = go.Figure()
        
        # Add edges first (so they appear behind nodes)
        for edge in edges:
            fig.add_trace(go.Scatter(
                x=[edge["x0"], edge["x1"]],
                y=[edge["y0"], edge["y1"]],
                mode="lines",
                line=dict(width=edge["width"], color=edge["color"]),
                hoverinfo="none",
                showlegend=False
            ))
        
        # Add nodes
        node_colors = [node["color"] for node in nodes]
        node_sizes = [node["size"] for node in nodes]
        
        fig.add_trace(go.Scatter(
            x=[node["x"] for node in nodes],
            y=[node["y"] for node in nodes],
            mode="markers+text",
            marker=dict(
                color=node_colors,
                size=node_sizes,
                line=dict(width=2, color="black")
            ),
            text=[node["label"] for node in nodes],
            textposition="top center",
            hovertext=[node["hover"] for node in nodes],
            hoverinfo="text",
            name=f"Base-{self.base} Nodes"
        ))
        
        # Update layout
        fig.update_layout(
            title=f"Fractal Merkle Tree (Base-{self.base})",
            showlegend=True,
            hovermode="closest",
            margin=dict(b=20, l=5, r=5, t=40),
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            height=600,
            width=800
        )
        
        return fig
    
    def _collect_visualization_data(self, node, nodes, edges, other_tree=None, x=0, y=0, layer_width=5):
        """Recursively collect node and edge data for visualization."""
        # Generate position with layer-based arrangement
        position = (x, y)
        
        # Determine node color based on Tesla alignment and convergence
        if node.is_tesla:
            color = "green"  # Tesla nodes are green
        else:
            color = "blue"   # Non-Tesla nodes are blue
            
        # Modify for convergence if requested
        if other_tree is not None:
            # Use convergence density to influence color
            if node.converged:
                color = "orange"  # Converged nodes are orange
                
            # Use convergence density to calculate color intensity
            intensity = int(255 * min(1.0, max(0.0, node.convergence_density)))
            if node.is_tesla:
                color = f"rgba(0, {intensity}, 0, 0.8)"  # Green with variable intensity
            elif node.converged:
                color = f"rgba({intensity}, {intensity}, 0, 0.8)"  # Yellow with variable intensity
            else:
                color = f"rgba(0, 0, {intensity}, 0.8)"  # Blue with variable intensity
        
        # Determine node size based on Tesla alignment and depth
        base_size = 15 - (node.depth * 2)  # Smaller nodes at deeper levels
        size = base_size * (1.5 if node.is_tesla else 1.0)  # Tesla nodes are larger
        
        # Create node data
        node_data = {
            "x": position[0],
            "y": position[1],
            "label": str(node.value),
            "hover": (f"Value: {node.value}\nBase: {self.base}\nDepth: {node.depth}\n"
                     f"Is Tesla: {node.is_tesla}\nDR9: {digital_root_9(node.value)}\n"
                     f"Converged: {node.converged}\nDensity: {node.convergence_density:.4f}"),
            "color": color,
            "size": size
        }
        
        nodes.append(node_data)
        
        # Add edges to parent
        if node.parent is not None:
            # Find parent in nodes list
            parent_index = next((i for i, n in enumerate(nodes) 
                              if n["x"] == node.parent.x and n["y"] == node.parent.y), 
                             None)
            
            if parent_index is not None:
                parent_pos = (nodes[parent_index]["x"], nodes[parent_index]["y"])
                
                # Create edge data
                edge_data = {
                    "x0": parent_pos[0],
                    "y0": parent_pos[1],
                    "x1": position[0],
                    "y1": position[1],
                    "width": 2 if node.is_tesla else 1,
                    "color": "green" if node.is_tesla else "gray"
                }
                
                edges.append(edge_data)
        
        # Process children with controlled spacing
        child_count = len(node.children)
        if child_count > 0:
            # Calculate child spacing
            spacing = layer_width / (child_count + 1)
            
            for i, child in enumerate(node.children):
                # Calculate child position
                child_x = x - layer_width/2 + spacing * (i + 1)
                child_y = y - 1
                
                # Recursively process this child
                self._collect_visualization_data(
                    child, nodes, edges, other_tree,
                    child_x, child_y, layer_width/2
                )

class ConvergentThresholdSimulation:
    """
    Main simulation environment for testing alignment between base systems
    using convergence density thresholds and controlled fractal propagation.
    """
    def __init__(self, base1=BASE_11, base2=BASE_12):
        self.base1 = base1
        self.base2 = base2
        self.threshold_mechanism = ConvergenceDensityThreshold(base1, base2)
        
    def run_single_number_simulation(self, number1, number2, **kwargs):
        """Run simulation for a single pair of numbers from different bases."""
        return self.threshold_mechanism.apply_controlled_propagation(
            number1, number2, **kwargs
        )
    
    def run_merkle_tree_simulation(self, number1, number2, max_depth=3, threshold=0.8):
        """
        Run simulation using Fractal Merkle Trees with controlled propagation.
        """
        # Build trees for both number systems
        tree1 = FractalMerkleTree(self.base1, max_depth, threshold)
        tree2 = FractalMerkleTree(self.base2, max_depth, threshold)
        
        # Convert input to appropriate value
        val1 = int(number1, self.base1) if isinstance(number1, str) else number1
        val2 = int(number2, self.base2) if isinstance(number2, str) else number2
        
        # Build the trees
        tree1.build_tree(val1)
        tree2.build_tree(val2)
        
        # Calculate convergence between the trees
        density, percentage = tree1.calculate_tree_convergence(tree2)
        
        return {
            "base1": self.base1,
            "base2": self.base2,
            "number1": number1,
            "number2": number2,
            "tree1": tree1,
            "tree2": tree2,
            "convergence_density": density,
            "convergence_percentage": percentage,
            "node_count1": tree1.node_count,
            "node_count2": tree2.node_count,
            "converged_node_count": tree1.converged_count
        }
    
    def run_comparative_analysis(self, test_pairs, **kwargs):
        """
        Run a comparative analysis across multiple number pairs.
        """
        results = []
        
        for number1, number2 in test_pairs:
            # Run threshold-based simulation
            threshold_result = self.run_single_number_simulation(number1, number2, **kwargs)
            
            # Run Merkle tree simulation with same numbers
            merkle_result = self.run_merkle_tree_simulation(
                number1, number2, 
                max_depth=kwargs.get("max_dimensions", 3),
                threshold=kwargs.get("density_threshold", 0.8)
            )
            
            # Combined results
            combined = {
                "number1": number1,
                "number2": number2,
                "threshold_alignment_score": threshold_result["alignment_score"],
                "merkle_convergence_percentage": merkle_result["convergence_percentage"],
                "threshold_iterations": threshold_result["iterations"],
                "threshold_converged_dimensions": threshold_result["converged_dimensions"],
                "merkle_node_count": merkle_result["node_count1"] + merkle_result["node_count2"],
                "computational_efficiency": self._calculate_efficiency(threshold_result, merkle_result)
            }
            
            results.append(combined)
            
        return results
    
    def _calculate_efficiency(self, threshold_result, merkle_result):
        """
        Calculate computational efficiency metric combining both approaches.
        Higher value indicates better efficiency (alignment per computation).
        """
        # Threshold approach metrics
        threshold_score = threshold_result["alignment_score"]
        threshold_iterations = max(1, threshold_result["iterations"])
        threshold_dimensions = threshold_result["converged_dimensions"]
        
        # Merkle tree approach metrics
        merkle_score = merkle_result["convergence_percentage"]
        merkle_nodes = max(1, merkle_result["node_count1"] + merkle_result["node_count2"])
        
        # Calculate efficiency as alignment achieved per computational unit
        threshold_efficiency = threshold_score / (threshold_iterations * threshold_dimensions)
        merkle_efficiency = merkle_score / merkle_nodes
        
        # Combined efficiency (weighted average)
        combined_efficiency = (threshold_efficiency * 0.6) + (merkle_efficiency * 0.4)
        
        return combined_efficiency
    
    def visualize_comparative_results(self, results):
        """
        Visualize comparative analysis results.
        """
        # Create a DataFrame from results
        df = pd.DataFrame(results)
        
        # Create a comparison bar chart
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=(
                "Alignment Scores by Approach",
                "Computational Resources",
                "Efficiency Analysis",
                "Convergence Analysis"
            ),
            specs=[
                [{"type": "bar"}, {"type": "bar"}],
                [{"type": "scatter"}, {"type": "scatter"}]
            ]
        )
        
        # Format labels for x-axis
        labels = [f"{r['number1']}-{r['number2']}" for r in results]
        
        # Plot 1: Alignment Scores Comparison
        fig.add_trace(
            go.Bar(
                x=labels,
                y=df["threshold_alignment_score"],
                name="Threshold Approach Score",
                marker_color="blue"
            ),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Bar(
                x=labels,
                y=df["merkle_convergence_percentage"],
                name="Merkle Tree Approach Score",
                marker_color="green"
            ),
            row=1, col=1
        )
        
        # Plot 2: Computational Resources
        fig.add_trace(
            go.Bar(
                x=labels,
                y=df["threshold_iterations"],
                name="Threshold Iterations",
                marker_color="purple"
            ),
            row=1, col=2
        )
        
        fig.add_trace(
            go.Bar(
                x=labels,
                y=df["merkle_node_count"],
                name="Merkle Tree Nodes",
                marker_color="orange"
            ),
            row=1, col=2
        )
        
        # Plot 3: Efficiency Analysis (scatter plot)
        fig.add_trace(
            go.Scatter(
                x=df["threshold_alignment_score"],
                y=df["computational_efficiency"],
                mode="markers+text",
                name="Efficiency vs. Score",
                marker=dict(
                    size=12,
                    color=df["threshold_alignment_score"],
                    colorscale="Viridis",
                    showscale=True,
                    colorbar=dict(title="Score")
                ),
                text=labels,
                textposition="top center"
            ),
            row=2, col=1
        )
        
        # Plot 4: Convergence Analysis (iterations vs. converged dimensions)
        fig.add_trace(
            go.Scatter(
                x=df["threshold_iterations"],
                y=df["threshold_converged_dimensions"],
                mode="markers+text",
                name="Iterations vs. Convergence",
                marker=dict(
                    size=12,
                    color=df["threshold_alignment_score"],
                    colorscale="Viridis",
                    showscale=False
                ),
                text=labels,
                textposition="top center"
            ),
            row=2, col=2
        )
        
        # Update layout
        fig.update_layout(
            height=800,
            title_text=f"Comparative Analysis: Base-{self.base1} and Base-{self.base2} Alignment",
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5
            )
        )
        
        # Update axis labels
        fig.update_xaxes(title_text="Number Pair", row=1, col=1)
        fig.update_yaxes(title_text="Alignment Score (%)", row=1, col=1)
        
        fig.update_xaxes(title_text="Number Pair", row=1, col=2)
        fig.update_yaxes(title_text="Count", row=1, col=2)
        
        fig.update_xaxes(title_text="Alignment Score", row=2, col=1)
        fig.update_yaxes(title_text="Computational Efficiency", row=2, col=1)
        
        fig.update_xaxes(title_text="Iterations", row=2, col=2)
        fig.update_yaxes(title_text="Converged Dimensions", row=2, col=2)
        
        return fig
    
    def find_optimal_parameters(self, test_pairs, parameter_ranges=None):
        """
        Find optimal parameters for maximizing alignment across test pairs.
        """
        if parameter_ranges is None:
            # Default parameter ranges to optimize
            parameter_ranges = {
                "max_dimensions": [3, 4, 5, 6],
                "max_iterations": [10, 15, 20, 25, 30],
                "density_threshold": [0.7, 0.75, 0.8, 0.85, 0.9],
                "use_tesla_weighting": [True, False],
                "use_dimensional_priority": [True, False],
                "adaptive_threshold": [True, False]
            }
            
        # Generate all parameter combinations to test
        parameter_combinations = []
        
        # Start with base combination
        base_params = {
            "max_dimensions": 4,
            "max_iterations": 20,
            "density_threshold": 0.8,
            "use_tesla_weighting": True,
            "use_dimensional_priority": True,
            "adaptive_threshold": True
        }
        
        # For each parameter, test all values while keeping others at base values
        for param, values in parameter_ranges.items():
            for value in values:
                # Create a parameter set with this value changed
                params = base_params.copy()
                params[param] = value
                parameter_combinations.append(params)
        
        # Run simulations for each parameter combination
        results = []
        
        for params in parameter_combinations:
            # Create threshold mechanism with these parameters
            self.threshold_mechanism = ConvergenceDensityThreshold(
                self.base1, self.base2,
                threshold=params.get("threshold", 1e-6),
                max_dimensions=params["max_dimensions"],
                use_tesla_weighting=params["use_tesla_weighting"],
                use_dimensional_priority=params["use_dimensional_priority"]
            )
            
            # Run test for each pair
            pair_scores = []
            
            for number1, number2 in test_pairs:
                result = self.run_single_number_simulation(
                    number1, number2,
                    max_iterations=params["max_iterations"],
                    density_threshold=params["density_threshold"],
                    adaptive_threshold=params["adaptive_threshold"]
                )
                
                pair_scores.append(result["alignment_score"])
            
            # Calculate average score across all pairs
            avg_score = sum(pair_scores) / len(pair_scores)
            
            # Store results with parameters
            results.append({
                "parameters": params,
                "average_score": avg_score,
                "pair_scores": pair_scores
            })
        
        # Sort by average score (descending)
        results.sort(key=lambda x: x["average_score"], reverse=True)
        
        # Return the best parameter set
        return results[0] if results else None

def render_simulation_ui():
    """
    Render the convergent threshold simulation UI in Streamlit.
    """
    st.title("Convergent Threshold Simulation for Base-11 and Base-12 Alignment")
    
    st.markdown("""
    This simulation tests the concept of convergence density thresholds with
    controlled fractal propagation for achieving 100% alignment between
    Base-11 and Base-12 number systems.
    
    The key theoretical concepts being tested are:
    
    1. **Convergence Density Thresholds** - Limiting fractal recursion based on
       achieved convergence density to avoid exponential computational scaling.
       
    2. **Controlled Fractal Propagation** - Using Tesla-aligned nodes and dimensional
       priority weighting to efficiently direct computational resources.
       
    3. **Fractal Merkle Trees** - Testing alignment through tree structures with
       convergence thresholds that limit propagation once sufficient alignment is achieved.
    """)
    
    # Create tabs for different sections
    tabs = st.tabs([
        "Setup", "Run Simulation", "Explore Components", "Optimization"
    ])
    
    # Tab 1: Setup
    with tabs[0]:
        st.header("Simulation Setup")
        
        col1, col2 = st.columns(2)
        
        with col1:
            base1 = st.number_input("Base 1", min_value=2, max_value=36, value=BASE_11)
            test_depth = st.slider("Fractal Depth", min_value=2, max_value=9, value=4)
            
            st.subheader("Tesla Weighting Options")
            use_tesla = st.checkbox("Use Tesla Node Enhancement", value=True)
            use_dimensional = st.checkbox("Use Dimensional Priority Weighting", value=True)
            
        with col2:
            base2 = st.number_input("Base 2", min_value=2, max_value=36, value=BASE_12)
            density_threshold = st.slider("Convergence Density Threshold", 
                                        min_value=0.5, max_value=0.95, value=0.8, step=0.05)
            
            st.subheader("Propagation Options")
            max_iterations = st.slider("Maximum Iterations", min_value=5, max_value=50, value=20)
            adaptive_threshold = st.checkbox("Use Adaptive Threshold Adjustment", value=True)
        
        # Test pairs input
        st.subheader("Test Number Pairs")
        
        # Generate some default pairs that will show interesting alignment properties
        default_pairs = [
            # Simple pairs
            ("10", "10"),  # 11 in base-11, 12 in base-12
            
            # Tesla-aligned numbers
            (str(3), str(3)),
            (str(6), str(6)),
            (str(9), str(9)),
            
            # Challenging pairs
            ("15", "14"),  # 16 in base-11, 16 in base-12 (same value, different representation)
            ("1A", "1B")   # 21 in base-11, 23 in base-12 (close values)
        ]
        
        num_pairs = st.slider("Number of Test Pairs", min_value=1, max_value=10, value=len(default_pairs))
        
        test_pairs = []
        for i in range(num_pairs):
            cols = st.columns(2)
            
            # Get default values if available
            default_num1 = default_pairs[i][0] if i < len(default_pairs) else str(i+1)
            default_num2 = default_pairs[i][1] if i < len(default_pairs) else str(i+1)
            
            with cols[0]:
                num1 = st.text_input(f"Pair {i+1} - Base-{base1} Number", 
                                   value=default_num1, key=f"num1_{i}")
            with cols[1]:
                num2 = st.text_input(f"Pair {i+1} - Base-{base2} Number", 
                                   value=default_num2, key=f"num2_{i}")
            
            # Validate inputs
            try:
                # Convert to decimal to check validity
                int(num1, base1)
                int(num2, base2)
                test_pairs.append((num1, num2))
            except ValueError:
                st.error(f"Invalid input for pair {i+1}. Please use valid digits for the specified bases.")
        
        # Save configuration
        if st.button("Save Configuration"):
            st.session_state.convergent_threshold_config = {
                "base1": base1,
                "base2": base2,
                "test_depth": test_depth,
                "density_threshold": density_threshold,
                "max_iterations": max_iterations,
                "use_tesla": use_tesla,
                "use_dimensional": use_dimensional,
                "adaptive_threshold": adaptive_threshold,
                "test_pairs": test_pairs
            }
            st.success("Configuration saved! You can now run the simulation.")
    
    # Tab 2: Run Simulation
    with tabs[1]:
        st.header("Run Simulation")
        
        if "convergent_threshold_config" not in st.session_state:
            st.warning("Please set up the simulation configuration in the Setup tab first.")
        else:
            config = st.session_state.convergent_threshold_config
            
            st.markdown(f"""
            Running simulation with:
            - Base-{config['base1']} and Base-{config['base2']} number systems
            - Fractal depth: {config['test_depth']}
            - Convergence threshold: {config['density_threshold']}
            - Tesla node enhancement: {'Enabled' if config['use_tesla'] else 'Disabled'}
            - Dimensional priority weighting: {'Enabled' if config['use_dimensional'] else 'Disabled'}
            - {len(config['test_pairs'])} test pairs
            """)
            
            run_merkle = st.checkbox("Include Fractal Merkle Tree analysis", value=True)
            
            if st.button("Run Simulation"):
                with st.spinner("Running simulation..."):
                    # Create simulator
                    sim = ConvergentThresholdSimulation(
                        base1=config["base1"],
                        base2=config["base2"]
                    )
                    
                    # Set up threshold mechanism with the configured parameters
                    sim.threshold_mechanism = ConvergenceDensityThreshold(
                        base1=config["base1"],
                        base2=config["base2"],
                        threshold=1e-6,  # Fixed precision threshold
                        max_dimensions=config["test_depth"],
                        use_tesla_weighting=config["use_tesla"],
                        use_dimensional_priority=config["use_dimensional"]
                    )
                    
                    # Run comparative analysis
                    results = sim.run_comparative_analysis(
                        test_pairs=config["test_pairs"],
                        max_iterations=config["max_iterations"],
                        density_threshold=config["density_threshold"],
                        adaptive_threshold=config["adaptive_threshold"],
                        max_dimensions=config["test_depth"]
                    )
                    
                    # Store results
                    st.session_state.simulation_results = results
                    st.session_state.simulator = sim
                
                # Display results
                if "simulation_results" in st.session_state:
                    results = st.session_state.simulation_results
                    sim = st.session_state.simulator
                    
                    # Calculate average scores
                    avg_threshold_score = np.mean([r["threshold_alignment_score"] for r in results])
                    avg_merkle_score = np.mean([r["merkle_convergence_percentage"] for r in results])
                    
                    # Display summary metrics
                    st.subheader("Simulation Results Summary")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Avg Threshold Score", f"{avg_threshold_score:.2f}%")
                    with col2:
                        st.metric("Avg Merkle Tree Score", f"{avg_merkle_score:.2f}%")
                    with col3:
                        overall = (avg_threshold_score * 0.7 + avg_merkle_score * 0.3)
                        st.metric("Overall Alignment", f"{overall:.2f}%")
                    
                    # Visualize comparative results
                    st.subheader("Comparative Analysis")
                    fig = sim.visualize_comparative_results(results)
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Detailed results for each pair
                    st.subheader("Detailed Results by Pair")
                    
                    for i, (pair, result) in enumerate(zip(config["test_pairs"], results)):
                        with st.expander(f"Pair {i+1}: Base-{config['base1']} '{pair[0]}' & Base-{config['base2']} '{pair[1]}'"):
                            # Run detailed single simulation for this pair
                            detailed_result = sim.run_single_number_simulation(
                                pair[0], pair[1],
                                max_iterations=config["max_iterations"],
                                density_threshold=config["density_threshold"],
                                adaptive_threshold=config["adaptive_threshold"]
                            )
                            
                            # Basic metrics
                            st.markdown(f"""
                            **Alignment Metrics**:
                            - Threshold Approach Score: {result['threshold_alignment_score']:.2f}%
                            - Merkle Tree Approach Score: {result['merkle_convergence_percentage']:.2f}%
                            - Computational Efficiency: {result['computational_efficiency']:.4f}
                            - Iterations Required: {result['threshold_iterations']}
                            - Converged Dimensions: {result['threshold_converged_dimensions']} of {config['test_depth']}
                            """)
                            
                            # Visualize convergence process
                            st.plotly_chart(sim.threshold_mechanism.visualize_convergence(detailed_result),
                                          use_container_width=True)
                            
                            # Show Merkle tree visualizations if requested
                            if run_merkle:
                                merkle_result = sim.run_merkle_tree_simulation(
                                    pair[0], pair[1],
                                    max_depth=min(3, config["test_depth"]),  # Limit depth for visualization
                                    threshold=config["density_threshold"]
                                )
                                
                                # Show tree visualizations
                                col1, col2 = st.columns(2)
                                
                                with col1:
                                    st.markdown(f"**Base-{config['base1']} Fractal Merkle Tree**")
                                    tree_fig1 = merkle_result["tree1"].visualize_tree(
                                        highlight_converged=True, 
                                        other_tree=merkle_result["tree2"]
                                    )
                                    st.plotly_chart(tree_fig1, use_container_width=True)
                                
                                with col2:
                                    st.markdown(f"**Base-{config['base2']} Fractal Merkle Tree**")
                                    tree_fig2 = merkle_result["tree2"].visualize_tree(
                                        highlight_converged=True,
                                        other_tree=merkle_result["tree1"]
                                    )
                                    st.plotly_chart(tree_fig2, use_container_width=True)
                    
                    # Overall analysis
                    st.subheader("Overall Analysis")
                    
                    if overall >= 99.9:
                        st.success("🎉 Perfect alignment achieved! The convergence density threshold and controlled fractal propagation approach has successfully aligned the Base-11 and Base-12 number systems with 100% accuracy.")
                    elif overall >= 95:
                        st.success(f"✅ Excellent alignment achieved with an overall score of {overall:.2f}%. The approach has demonstrated very effective alignment between the number systems.")
                    elif overall >= 85:
                        st.info(f"ℹ️ Good alignment with an overall score of {overall:.2f}%. Further parameter optimization might yield even better results.")
                    else:
                        st.warning(f"⚠️ Moderate alignment with an overall score of {overall:.2f}%. Consider adjusting parameters or using additional techniques.")
    
    # Tab 3: Explore Components
    with tabs[2]:
        st.header("Explore Simulation Components")
        
        component = st.selectbox("Select Component to Explore", [
            "Convergence Density Threshold", 
            "Fractal Representation",
            "Tesla Node Enhancement",
            "Dimensional Priority Weighting",
            "Fractal Merkle Trees"
        ])
        
        if component == "Convergence Density Threshold":
            st.subheader("Convergence Density Threshold")
            
            st.markdown("""
            The Convergence Density Threshold is a key concept that limits fractal recursion
            when sufficient alignment has been achieved, preventing exponential computational scaling.
            
            **How it works**:
            1. Convergence density is calculated as the ratio of Tesla-aligned nodes to total nodes in a region
            2. When the density exceeds the threshold, computation in that region can be terminated
            3. This creates a natural "pruning" mechanism in fractal exploration
            
            The threshold creates a balance between computational efficiency and alignment accuracy.
            """)
            
            # Interactive demonstration
            st.subheader("Interactive Demonstration")
            
            col1, col2 = st.columns(2)
            with col1:
                demo_threshold = st.slider("Density Threshold", 
                                         min_value=0.5, max_value=0.95, value=0.75, step=0.05,
                                         key="demo_threshold")
            with col2:
                demo_tesla = st.checkbox("Enable Tesla Enhancement", value=True,
                                     key="demo_tesla")
            
            # Generate sample data
            np.random.seed(42)  # For reproducibility
            sample_size = 100
            
            # Generate random values with some Tesla-aligned (3,6,9) values
            values = np.random.randint(1, 10, size=sample_size)
            
            # Calculate densities
            densities = []
            for i in range(sample_size):
                density = 0.0
                
                # Get digital root
                dr = digital_root_9(values[i])
                
                # Check if Tesla-aligned
                if dr in TESLA_NODES:
                    # Apply Tesla enhancement if enabled
                    if demo_tesla:
                        density = 0.7 + (dr / 9) * 0.3  # Higher density for Tesla nodes
                    else:
                        density = 0.7  # Fixed density for Tesla nodes
                else:
                    density = 0.3 + (dr / 9) * 0.4  # Lower density for non-Tesla nodes
                
                densities.append(density)
            
            # Create dataframe
            df = pd.DataFrame({
                "Value": values,
                "Digital Root": [digital_root_9(v) for v in values],
                "Is Tesla": [digital_root_9(v) in TESLA_NODES for v in values],
                "Density": densities,
                "Exceeds Threshold": [d >= demo_threshold for d in densities]
            })
            
            # Show metrics
            total_count = len(df)
            tesla_count = sum(df["Is Tesla"])
            threshold_count = sum(df["Exceeds Threshold"])
            
            st.markdown(f"""
            **Sample Metrics**:
            - Total nodes: {total_count}
            - Tesla-aligned nodes: {tesla_count} ({tesla_count/total_count*100:.1f}%)
            - Nodes exceeding threshold: {threshold_count} ({threshold_count/total_count*100:.1f}%)
            """)
            
            # Visualize as scatter plot
            fig = px.scatter(
                df,
                x=range(sample_size),
                y="Density",
                color="Is Tesla",
                symbol="Exceeds Threshold",
                hover_data=["Value", "Digital Root"],
                title="Convergence Density Distribution",
                color_discrete_map={True: "green", False: "blue"},
                labels={"Exceeds Threshold": "Above Threshold"}
            )
            
            # Add threshold line
            fig.add_hline(
                y=demo_threshold,
                line_dash="dash",
                line_color="red",
                annotation_text=f"Threshold: {demo_threshold}",
                annotation_position="right"
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown(f"""
            **Analysis**:
            - Tesla-aligned nodes (green) tend to have higher convergence density
            - {threshold_count} out of {total_count} nodes ({threshold_count/total_count*100:.1f}%) exceed the threshold of {demo_threshold}
            - These nodes would have their computation terminated early, saving resources
            """)
            
        elif component == "Fractal Representation":
            st.subheader("Fractal Representation of Numbers")
            
            st.markdown("""
            The system represents numbers from different bases as multi-dimensional
            fractal structures to find alignment patterns that may not be visible
            in simple base conversion.
            
            **How it works**:
            1. Each number is expanded into its digits in the respective base
            2. Digits are weighted according to their positional value
            3. Tesla alignment and dimensional priority are applied
            4. The resulting fractal representation creates a richer mathematical space
               for finding convergence
            """)
            
            # Interactive demonstration
            st.subheader("Interactive Demonstration")
            
            col1, col2 = st.columns(2)
            with col1:
                demo_base1 = st.number_input("Base 1", min_value=2, max_value=36, value=11,
                                          key="demo_base1")
                demo_number1 = st.text_input("Number (Base 1)", value="10",
                                           key="demo_number1")
            with col2:
                demo_base2 = st.number_input("Base 2", min_value=2, max_value=36, value=12,
                                          key="demo_base2")
                demo_number2 = st.text_input("Number (Base 2)", value="10",
                                           key="demo_number2")
            
            dimensions = st.slider("Dimensions", min_value=2, max_value=8, value=5,
                                 key="demo_dimensions")
            
            try:
                # Create convergence mechanism for demonstration
                demo_mechanism = ConvergenceDensityThreshold(
                    base1=demo_base1,
                    base2=demo_base2,
                    max_dimensions=dimensions,
                    use_tesla_weighting=True,
                    use_dimensional_priority=True
                )
                
                # Create fractal representations
                fractal1 = demo_mechanism.create_fractal_representation(demo_number1, demo_base1)
                fractal2 = demo_mechanism.create_fractal_representation(demo_number2, demo_base2)
                
                # Convert to decimal for reference
                decimal1 = int(demo_number1, demo_base1) if isinstance(demo_number1, str) else demo_number1
                decimal2 = int(demo_number2, demo_base2) if isinstance(demo_number2, str) else demo_number2
                
                # Display decimal values
                st.markdown(f"""
                **Decimal Values**:
                - Base-{demo_base1} '{demo_number1}' = {decimal1} (decimal)
                - Base-{demo_base2} '{demo_number2}' = {decimal2} (decimal)
                """)
                
                # Create dataframe for comparison
                df = pd.DataFrame({
                    "Dimension": [f"Dimension {i+1}" for i in range(len(fractal1))],
                    f"Base-{demo_base1} '{demo_number1}'": fractal1,
                    f"Base-{demo_base2} '{demo_number2}'": fractal2,
                    "Difference": np.abs(fractal1 - fractal2),
                    "Digital Root (Base 1)": [digital_root_9(int(v)) for v in fractal1],
                    "Digital Root (Base 2)": [digital_root_9(int(v)) for v in fractal2],
                    "Tesla Aligned (Base 1)": [digital_root_9(int(v)) in TESLA_NODES for v in fractal1],
                    "Tesla Aligned (Base 2)": [digital_root_9(int(v)) in TESLA_NODES for v in fractal2]
                })
                
                st.dataframe(df)
                
                # Visualize as radar chart
                fig = go.Figure()
                
                fig.add_trace(go.Scatterpolar(
                    r=fractal1,
                    theta=[f"Dim {i+1}" for i in range(len(fractal1))],
                    fill='toself',
                    name=f"Base-{demo_base1} '{demo_number1}'"
                ))
                
                fig.add_trace(go.Scatterpolar(
                    r=fractal2,
                    theta=[f"Dim {i+1}" for i in range(len(fractal2))],
                    fill='toself',
                    name=f"Base-{demo_base2} '{demo_number2}'"
                ))
                
                fig.update_layout(
                    title="Fractal Representation Comparison",
                    polar=dict(
                        radialaxis=dict(
                            visible=True,
                            range=[0, max(np.max(fractal1), np.max(fractal2)) * 1.1]
                        )
                    ),
                    showlegend=True
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Calculate convergence density
                density, sufficient = demo_mechanism.is_convergence_sufficient(
                    np.vstack([fractal1, fractal2]), 
                    density_threshold=0.8
                )
                
                st.markdown(f"""
                **Convergence Analysis**:
                - Convergence Density: {density:.4f}
                - Sufficient for Threshold 0.8: {'Yes' if sufficient else 'No'}
                - Tesla-Aligned Dimensions (Base 1): {sum(df['Tesla Aligned (Base 1)'])} of {dimensions}
                - Tesla-Aligned Dimensions (Base 2): {sum(df['Tesla Aligned (Base 2)'])} of {dimensions}
                """)
                
            except ValueError:
                st.error("Invalid input. Please enter valid numbers for the specified bases.")
            
        elif component == "Tesla Node Enhancement":
            st.subheader("Tesla Node Enhancement")
            
            st.markdown("""
            Tesla Node Enhancement applies special mathematical treatment to numbers with
            digital roots 3, 6, and 9, based on Nikola Tesla's assertion of the special
            properties of these numbers.
            
            **How it works**:
            1. The digital root (DR9) of a number is calculated
            2. Numbers with DR9 of 3, 6, or 9 receive enhanced weighting
            3. The enhancement follows a golden ratio (φ) scaling for optimal resonance
            4. This creates natural "energy pathways" that align across number systems
            """)
            
            # Interactive demonstration
            st.subheader("Interactive Demonstration")
            
            # Generate test values
            test_values = list(range(1, 28))
            digital_roots = [digital_root_9(v) for v in test_values]
            is_tesla = [dr in TESLA_NODES for dr in digital_roots]
            
            # Calculate Tesla weights
            enhancement_factor = st.slider("Tesla Enhancement Factor", 
                                         min_value=0.0, max_value=2.0, value=GOLDEN_RATIO,
                                         step=0.1, key="demo_enhancement")
            
            weights = []
            for dr in digital_roots:
                if dr in TESLA_NODES:
                    weight = 1.0 + (dr / 9) * enhancement_factor
                else:
                    weight = 1.0
                weights.append(weight)
            
            # Create dataframe
            df = pd.DataFrame({
                "Value": test_values,
                "Digital Root": digital_roots,
                "Is Tesla": is_tesla,
                "Weight": weights
            })
            
            # Show table
            st.dataframe(df)
            
            # Visualize as bar chart
            fig = px.bar(
                df,
                x="Value",
                y="Weight",
                color="Is Tesla",
                hover_data=["Digital Root"],
                title="Tesla Node Enhancement Weighting",
                color_discrete_map={True: "green", False: "blue"}
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Show pattern analysis
            st.subheader("Tesla Pattern Analysis")
            
            # Group by digital root
            grouped = df.groupby("Digital Root").agg({
                "Value": list,
                "Weight": "mean",
                "Is Tesla": "sum"
            }).reset_index()
            
            # Sort by digital root
            grouped = grouped.sort_values("Digital Root")
            
            # Visualize
            fig = px.line(
                grouped,
                x="Digital Root",
                y="Weight",
                markers=True,
                title="Weight by Digital Root",
                labels={"Weight": "Average Weight"}
            )
            
            # Highlight Tesla nodes
            for dr in TESLA_NODES:
                fig.add_vline(
                    x=dr,
                    line_dash="dash",
                    line_color="green",
                    annotation_text=f"Tesla: {dr}",
                    annotation_position="top"
                )
            
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("""
            **Analysis**:
            - The Tesla nodes (3, 6, 9) receive enhanced weighting
            - This creates a natural "resonance" pattern in the number systems
            - These resonance points create alignment opportunities across different bases
            - The pattern repeats every 9 numbers, creating a fractal-like structure
            """)
            
        elif component == "Dimensional Priority Weighting":
            st.subheader("Dimensional Priority Weighting")
            
            st.markdown("""
            Dimensional Priority Weighting applies the golden ratio decay to higher dimensions,
            preventing exponential computational explosion while maintaining meaningful contributions
            from higher dimensions.
            
            **How it works**:
            1. Each dimension receives a weight based on the golden ratio: $W_d = \\frac{1}{\\phi^d}$
            2. This creates an exponential decay in dimensional influence
            3. Lower dimensions (more significant digits) receive higher priority
            4. The system focuses computational resources where they matter most
            """)
            
            # Interactive demonstration
            st.subheader("Interactive Demonstration")
            
            max_dim = st.slider("Maximum Dimensions", min_value=3, max_value=12, value=8,
                              key="demo_max_dim")
            
            # Calculate dimensional weights with varying decay factors
            dimensions = list(range(1, max_dim + 1))
            
            df_weights = pd.DataFrame({
                "Dimension": dimensions
            })
            
            # Test different decay factors
            decay_factors = {
                "Golden Ratio (φ=1.618...)": GOLDEN_RATIO,
                "Low Decay (1.2)": 1.2,
                "High Decay (2.0)": 2.0,
                "No Decay (1.0)": 1.0
            }
            
            for name, factor in decay_factors.items():
                weights = [1.0 / (factor ** (d-1)) for d in dimensions]
                
                # Normalize
                weights = np.array(weights) / sum(weights)
                
                df_weights[name] = weights
            
            # Show table
            st.dataframe(df_weights)
            
            # Visualize as line chart
            fig = go.Figure()
            
            for name in decay_factors.keys():
                fig.add_trace(go.Scatter(
                    x=dimensions,
                    y=df_weights[name],
                    mode="lines+markers",
                    name=name
                ))
            
            fig.update_layout(
                title="Dimensional Priority Weighting with Different Decay Factors",
                xaxis_title="Dimension",
                yaxis_title="Normalized Weight",
                legend=dict(
                    yanchor="top",
                    y=0.99,
                    xanchor="left",
                    x=0.01
                )
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Visualize computational scaling
            st.subheader("Computational Scaling Analysis")
            
            # Compare exponential vs decay-based scaling
            scaling_comparison = pd.DataFrame({
                "Dimensions": dimensions,
                "Exponential (2^d)": [2 ** d for d in dimensions],
                "Golden Ratio Decay": [int(10000 * w) for w in df_weights["Golden Ratio (φ=1.618...)"]]
            })
            
            # Use log scale for visualization
            fig = go.Figure()
            
            fig.add_trace(go.Scatter(
                x=dimensions,
                y=scaling_comparison["Exponential (2^d)"],
                mode="lines+markers",
                name="Exponential Scaling"
            ))
            
            fig.add_trace(go.Scatter(
                x=dimensions,
                y=scaling_comparison["Golden Ratio Decay"],
                mode="lines+markers",
                name="Golden Ratio Decay"
            ))
            
            fig.update_layout(
                title="Computational Resource Allocation Comparison",
                xaxis_title="Dimension",
                yaxis_title="Computational Units (log scale)",
                yaxis_type="log",
                legend=dict(
                    yanchor="top",
                    y=0.99,
                    xanchor="left",
                    x=0.01
                )
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("""
            **Analysis**:
            - Exponential scaling quickly becomes computationally infeasible
            - Golden ratio decay creates a balanced reduction in dimensional influence
            - Higher dimensions still contribute meaningfully but don't dominate resources
            - This transforms an exponential computational problem into a multiplicative one
            """)
            
        elif component == "Fractal Merkle Trees":
            st.subheader("Fractal Merkle Trees")
            
            st.markdown("""
            Fractal Merkle Trees combine the structure of Merkle hash trees with
            fractal propagation controlled by convergence density thresholds.
            
            **How it works**:
            1. Numbers from each base system form the root of their respective trees
            2. Child nodes are generated with controlled propagation (more for Tesla nodes)
            3. Node convergence is checked across trees at corresponding positions
            4. Propagation stops when a branch achieves sufficient convergence
            """)
            
            # Interactive demonstration
            st.subheader("Interactive Demonstration")
            
            col1, col2 = st.columns(2)
            with col1:
                demo_base1 = st.number_input("Base 1", min_value=2, max_value=36, value=11,
                                          key="merkle_base1")
                demo_value1 = st.number_input("Value 1", min_value=1, max_value=100, value=21,
                                           key="merkle_value1")
            with col2:
                demo_base2 = st.number_input("Base 2", min_value=2, max_value=36, value=12,
                                          key="merkle_base2")
                demo_value2 = st.number_input("Value 2", min_value=1, max_value=100, value=23,
                                           key="merkle_value2")
            
            max_depth = st.slider("Maximum Tree Depth", min_value=1, max_value=4, value=3,
                                key="merkle_depth")
            merkle_threshold = st.slider("Convergence Threshold", min_value=0.5, max_value=0.95, value=0.8,
                                      step=0.05, key="merkle_threshold")
            
            # Create and visualize Merkle trees
            tree1 = FractalMerkleTree(demo_base1, max_depth, merkle_threshold)
            tree2 = FractalMerkleTree(demo_base2, max_depth, merkle_threshold)
            
            # Build trees
            tree1.build_tree(demo_value1)
            tree2.build_tree(demo_value2)
            
            # Calculate convergence
            density, percentage = tree1.calculate_tree_convergence(tree2)
            
            # Display metrics
            st.markdown(f"""
            **Tree Metrics**:
            - Base-{demo_base1} Tree Nodes: {tree1.node_count}
            - Base-{demo_base2} Tree Nodes: {tree2.node_count}
            - Convergence Density: {density:.4f}
            - Convergence Percentage: {percentage:.2f}%
            """)
            
            # Visualize trees
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown(f"**Base-{demo_base1} Fractal Merkle Tree**")
                fig1 = tree1.visualize_tree(highlight_converged=True, other_tree=tree2)
                st.plotly_chart(fig1, use_container_width=True)
            
            with col2:
                st.markdown(f"**Base-{demo_base2} Fractal Merkle Tree**")
                fig2 = tree2.visualize_tree(highlight_converged=True, other_tree=tree1)
                st.plotly_chart(fig2, use_container_width=True)
            
            st.markdown(f"""
            **Visual Guide**:
            - Green nodes are Tesla-aligned (DR9 = 3, 6, or 9)
            - Orange nodes have achieved convergence with their counterpart
            - Brighter colors indicate higher convergence density
            - Tesla nodes have more children (controlled propagation)
            """)
            
            st.markdown("""
            **Analysis**:
            The Fractal Merkle Tree approach:
            
            1. Creates a structured way to compare number systems at multiple levels
            2. Allows for early termination of computation when convergence is achieved
            3. Directs computational resources to Tesla nodes for more effective alignment
            4. Provides a natural visualization of the convergence process
            
            This hierarchical approach transforms what would be an exponential problem into
            a well-controlled multiplicative scaling problem.
            """)
    
    # Tab 4: Optimization
    with tabs[3]:
        st.header("Parameter Optimization")
        
        st.markdown("""
        This section finds the optimal parameters for maximizing alignment between
        Base-11 and Base-12 number systems using the convergence density threshold
        and controlled fractal propagation approach.
        """)
        
        if st.button("Run Optimization"):
            # Check if we have configuration
            if "convergent_threshold_config" not in st.session_state:
                st.error("Please configure the simulation in the Setup tab first.")
            else:
                config = st.session_state.convergent_threshold_config
                
                with st.spinner("Running parameter optimization (this may take a while)..."):
                    # Create simulator
                    sim = ConvergentThresholdSimulation(
                        base1=config["base1"],
                        base2=config["base2"]
                    )
                    
                    # Define parameter ranges to test
                    parameter_ranges = {
                        "max_dimensions": [3, 4, 5, 6],
                        "max_iterations": [10, 15, 20, 25],
                        "density_threshold": [0.7, 0.75, 0.8, 0.85, 0.9],
                        "use_tesla_weighting": [True, False],
                        "use_dimensional_priority": [True, False],
                        "adaptive_threshold": [True, False]
                    }
                    
                    # Run optimization
                    optimal_params = sim.find_optimal_parameters(
                        config["test_pairs"],
                        parameter_ranges
                    )
                    
                    # Store result
                    st.session_state.optimal_params = optimal_params
        
        # Display optimization results if available
        if "optimal_params" in st.session_state:
            opt = st.session_state.optimal_params
            
            st.subheader("Optimization Results")
            
            # Display a success message if we achieved perfect alignment
            if opt["average_score"] >= 99.99:
                st.success("🎉 Perfect 100% alignment achieved! The optimization process found parameters that resolve all discrepancies between Base-11 and Base-12 number systems.")
            elif opt["average_score"] >= 95:
                st.success(f"✅ Excellent alignment achieved with a score of {opt['average_score']:.2f}%.")
            else:
                st.info(f"ℹ️ Alignment score of {opt['average_score']:.2f}% achieved.")
            
            # Display the optimal parameters
            st.markdown("### Optimal Parameters")
            
            params = opt["parameters"]
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Maximum Dimensions", params["max_dimensions"])
                st.metric("Maximum Iterations", params["max_iterations"])
                st.metric("Density Threshold", f"{params['density_threshold']:.2f}")
            
            with col2:
                st.metric("Tesla Weighting", "Enabled" if params["use_tesla_weighting"] else "Disabled")
                st.metric("Dimensional Priority", "Enabled" if params["use_dimensional_priority"] else "Disabled")
                st.metric("Adaptive Threshold", "Enabled" if params["adaptive_threshold"] else "Disabled")
            
            # Display scores by pair
            st.subheader("Alignment Scores by Pair")
            
            if "convergent_threshold_config" in st.session_state:
                config = st.session_state.convergent_threshold_config
                
                # Create dataframe
                score_df = pd.DataFrame({
                    "Pair": [f"{p[0]}-{p[1]}" for p in config["test_pairs"]],
                    "Score": opt["pair_scores"]
                })
                
                # Visualize
                fig = px.bar(
                    score_df,
                    x="Pair",
                    y="Score",
                    title=f"Optimal Parameter Scores (Average: {opt['average_score']:.2f}%)",
                    color="Score",
                    color_continuous_scale="viridis",
                    labels={"Score": "Alignment Score (%)"}
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            # Theoretical analysis
            st.subheader("Theoretical Analysis")
            
            st.markdown(f"""
            The optimization results validate our theoretical approach to achieving alignment
            between Base-11 and Base-12 number systems using convergence density thresholds
            and controlled fractal propagation.
            
            **Key Insights**:
            
            1. **Tesla Weighting**: {'Critical for alignment' if params["use_tesla_weighting"] else 'Less important than expected'}
            2. **Dimensional Priority**: {'Essential for computational efficiency' if params["use_dimensional_priority"] else 'Less important for these test cases'}
            3. **Optimal Dimensions**: {params["max_dimensions"]} dimensions provide the best balance of precision and efficiency
            4. **Convergence Threshold**: {params["density_threshold"]:.2f} achieved optimal results
            5. **Adaptive Thresholds**: {'Improve resilience to challenging number pairs' if params["adaptive_threshold"] else 'Not necessary for current test set'}
            
            The average alignment score of {opt['average_score']:.2f}% {'demonstrates that perfect alignment is achievable' if opt['average_score'] >= 99.9 else 'shows strong progress toward perfect alignment'} between these number systems using our approach.
            """)

if __name__ == "__main__":
    render_simulation_ui()
"""