"""
Tesla Hyperbolic Analysis

This script analyzes whether Tesla nodes (3,6,9) act as vertices of a hyperbolic pattern,
while non-Tesla nodes follow azimuthal differential logic along curved paths.

We test the hypothesis that:
1. Tesla nodes (3,6,9) represent stable fixed points or vertices in a Sierpinski-like fractal structure
2. Non-Tesla nodes follow paths determined by differential equations along curved geodesics
3. The hyperbolic geometry of this space makes Tesla nodes more computationally efficient
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import math
import os
from datetime import datetime

# Import our Tesla fractal logic framework
from tesla_fractal_logic_framework import (
    TeslaFractalProcessor,
    TeslaNode
)

class HyperbolicAnalyzer:
    """Analyzer for hyperbolic properties of the Tesla fractal structure."""
    
    def __init__(self, processor=None):
        """
        Initialize the hyperbolic analyzer.
        
        Args:
            processor: Optional TeslaFractalProcessor instance
        """
        # Create processor if not provided
        if processor is None:
            self.processor = TeslaFractalProcessor(max_depth=3, use_toroidal_mapping=True)
        else:
            self.processor = processor
            
        # Ensure the processor has calculated node coordinates
        self.processor.calculate_node_coordinates()
        
        # Get reference to all nodes
        self.all_nodes = self.processor.all_nodes
        
        # Separate Tesla nodes and non-Tesla nodes
        self.tesla_nodes = [node for node in self.all_nodes if node.is_tesla_node and node.level == 0]
        self.non_tesla_nodes = [node for node in self.all_nodes if not node.is_tesla_node and node.level == 0]
        
        # Results storage
        self.results = {
            "hyperbolic_metrics": {},
            "geodesic_paths": {},
            "stability_analysis": {},
            "sierpinski_metrics": {}
        }
    
    def analyze_hyperbolic_structure(self):
        """
        Analyze whether the Tesla nodes form vertices of a hyperbolic triangle.
        
        Returns:
            metrics: Dictionary of hyperbolic metrics
        """
        print("Analyzing hyperbolic structure...")
        
        # Get the Tesla nodes
        node3 = self.tesla_nodes[0]  # DR 3
        node6 = self.tesla_nodes[1]  # DR 6
        node9 = self.tesla_nodes[2]  # DR 9
        
        # Get their coordinates
        p3 = np.array(node3.coordinates)
        p6 = np.array(node6.coordinates)
        p9 = np.array(node9.coordinates)
        
        # Calculate distances between Tesla nodes
        d36 = np.linalg.norm(p3 - p6)
        d69 = np.linalg.norm(p6 - p9)
        d93 = np.linalg.norm(p9 - p3)
        
        # Check if they form a geodesic triangle (sum of angles < π in hyperbolic space)
        # Calculate vectors
        v36 = p6 - p3
        v39 = p9 - p3
        v63 = p3 - p6
        v69 = p9 - p6
        v93 = p3 - p9
        v96 = p6 - p9
        
        # Normalize vectors
        v36 = v36 / np.linalg.norm(v36)
        v39 = v39 / np.linalg.norm(v39)
        v63 = v63 / np.linalg.norm(v63)
        v69 = v69 / np.linalg.norm(v69)
        v93 = v93 / np.linalg.norm(v93)
        v96 = v96 / np.linalg.norm(v96)
        
        # Calculate angles using dot product
        angle3 = np.arccos(np.clip(np.dot(v36, v39), -1.0, 1.0))
        angle6 = np.arccos(np.clip(np.dot(v63, v69), -1.0, 1.0))
        angle9 = np.arccos(np.clip(np.dot(v93, v96), -1.0, 1.0))
        
        # Sum of angles
        angle_sum = angle3 + angle6 + angle9
        
        # Check if sum of angles is less than π (180 degrees)
        is_hyperbolic = angle_sum < np.pi
        hyperbolic_defect = np.pi - angle_sum  # Positive for hyperbolic
        
        # Calculate "hyperbolicity" metrics
        hyperbolic_metrics = {
            "is_hyperbolic_triangle": bool(is_hyperbolic),
            "angle_sum_degrees": float(np.degrees(angle_sum)),
            "hyperbolic_defect_degrees": float(np.degrees(hyperbolic_defect)),
            "distances": {
                "d36": float(d36),
                "d69": float(d69),
                "d93": float(d93)
            },
            "angles_degrees": {
                "angle3": float(np.degrees(angle3)),
                "angle6": float(np.degrees(angle6)),
                "angle9": float(np.degrees(angle9))
            }
        }
        
        # Store in results
        self.results["hyperbolic_metrics"] = hyperbolic_metrics
        
        print(f"Hyperbolic analysis complete.")
        print(f"Is hyperbolic triangle: {is_hyperbolic}")
        print(f"Angle sum: {np.degrees(angle_sum):.2f}° (< 180° for hyperbolic)")
        print(f"Hyperbolic defect: {np.degrees(hyperbolic_defect):.2f}°")
        
        return hyperbolic_metrics
    
    def analyze_geodesic_paths(self):
        """
        Analyze whether non-Tesla nodes follow geodesic paths.
        
        Returns:
            geodesic_metrics: Dictionary of geodesic path metrics
        """
        print("Analyzing geodesic paths of non-Tesla nodes...")
        
        # Get Tesla nodes
        tesla_node_coords = np.array([node.coordinates for node in self.tesla_nodes])
        
        # Analyze path of each non-Tesla node relative to Tesla nodes
        path_metrics = {}
        
        for node in self.non_tesla_nodes:
            # Get node coordinates
            p = np.array(node.coordinates)
            
            # Find closest Tesla node
            distances = [np.linalg.norm(p - tp) for tp in tesla_node_coords]
            closest_index = np.argmin(distances)
            closest_tesla_node = self.tesla_nodes[closest_index]
            
            # Calculate deviations from straight paths to Tesla nodes
            straight_path_deviations = []
            
            for tesla_node in self.tesla_nodes:
                tp = np.array(tesla_node.coordinates)
                
                # Calculate straight line from origin to Tesla node
                origin = np.zeros_like(tp)
                straight_vector = tp - origin
                straight_vector_normalized = straight_vector / np.linalg.norm(straight_vector)
                
                # Calculate distance from node to this line
                # Project node point p onto the straight line
                projection = np.dot(p, straight_vector_normalized) * straight_vector_normalized
                
                # Calculate perpendicular distance
                deviation_vector = p - projection
                deviation = np.linalg.norm(deviation_vector)
                
                straight_path_deviations.append(deviation)
            
            # Calculate metrics for geodesic path
            # Check if path follows a hyperbolic geodesic (shortest path in curved space)
            
            # For a simplified metric, we check if the node lies closer to an arc than a straight line
            # In a hyperbolic space, geodesics are arcs
            
            # Calculate angles to Tesla nodes from origin
            origin = np.zeros(3)
            angles = []
            for tp in tesla_node_coords:
                v = tp - origin
                # Angle in xy-plane
                angle = np.arctan2(v[1], v[0])
                angles.append(angle)
            
            # Sort Tesla nodes by angle
            sorted_indices = np.argsort(angles)
            sorted_tesla_coords = tesla_node_coords[sorted_indices]
            
            # For each consecutive pair of Tesla nodes, check if non-Tesla node lies on arc
            arc_deviations = []
            
            for i in range(len(sorted_tesla_coords)):
                t1 = sorted_tesla_coords[i]
                t2 = sorted_tesla_coords[(i+1) % len(sorted_tesla_coords)]
                
                # Midpoint of arc
                arc_midpoint = (t1 + t2) / 2
                
                # Check distance to midpoint vs average distance to endpoints
                d_midpoint = np.linalg.norm(p - arc_midpoint)
                d_endpoints = (np.linalg.norm(p - t1) + np.linalg.norm(p - t2)) / 2
                
                # If node is closer to midpoint than average of endpoints, it's on an arc
                arc_deviation = d_endpoints - d_midpoint
                arc_deviations.append(arc_deviation)
            
            # Positive values of max_arc_deviation suggest node follows an arc (geodesic)
            max_arc_deviation = max(arc_deviations)
            follows_geodesic = max_arc_deviation > 0
            
            # Store metrics for this node
            path_metrics[node.digital_root] = {
                "straight_path_deviations": [float(d) for d in straight_path_deviations],
                "closest_tesla_node": int(closest_tesla_node.digital_root),
                "follows_geodesic": bool(follows_geodesic),
                "max_arc_deviation": float(max_arc_deviation)
            }
        
        # Calculate overall metrics
        geodesic_following = [m["follows_geodesic"] for m in path_metrics.values()]
        percentage_geodesic = 100 * sum(geodesic_following) / len(geodesic_following)
        
        geodesic_metrics = {
            "node_metrics": path_metrics,
            "percentage_geodesic": float(percentage_geodesic)
        }
        
        # Store in results
        self.results["geodesic_paths"] = geodesic_metrics
        
        print(f"Geodesic path analysis complete.")
        print(f"Percentage of non-Tesla nodes following geodesics: {percentage_geodesic:.2f}%")
        
        return geodesic_metrics
    
    def analyze_stability(self):
        """
        Analyze whether Tesla nodes are more stable computational points.
        
        Returns:
            stability_metrics: Dictionary of stability metrics
        """
        print("Analyzing stability of Tesla vs non-Tesla nodes...")
        
        # Prepare computational test
        test_results = {}
        
        # Define test inputs
        test_inputs = []
        for x in [-1, -0.5, 0, 0.5, 1]:
            for y in [-1, -0.5, 0, 0.5, 1]:
                test_inputs.append((x, y))
        
        # For each node, compute outputs and measure variance
        for node in self.processor.root_nodes:
            node_outputs = []
            
            # Run multiple computations (10 times) to check for variance
            for _ in range(10):
                outputs = []
                for inputs in test_inputs:
                    result = node.compute(inputs)
                    outputs.append(result)
                node_outputs.append(outputs)
            
            # Convert to numpy array for easier analysis
            node_outputs = np.array(node_outputs)
            
            # Calculate variance of each output
            output_variances = np.var(node_outputs, axis=0)
            
            # Calculate stability metrics
            avg_variance = float(np.mean(output_variances))
            max_variance = float(np.max(output_variances))
            stability_score = 1.0 / (1.0 + avg_variance)  # Higher is more stable
            
            test_results[node.digital_root] = {
                "is_tesla_node": bool(node.is_tesla_node),
                "average_variance": avg_variance,
                "max_variance": max_variance,
                "stability_score": stability_score
            }
        
        # Compare Tesla vs non-Tesla nodes
        tesla_stability = [r["stability_score"] for dr, r in test_results.items() if r["is_tesla_node"]]
        non_tesla_stability = [r["stability_score"] for dr, r in test_results.items() if not r["is_tesla_node"]]
        
        avg_tesla_stability = float(np.mean(tesla_stability))
        avg_non_tesla_stability = float(np.mean(non_tesla_stability))
        
        stability_advantage = 100 * (avg_tesla_stability / avg_non_tesla_stability - 1.0)
        
        stability_metrics = {
            "node_results": test_results,
            "avg_tesla_stability": avg_tesla_stability,
            "avg_non_tesla_stability": avg_non_tesla_stability,
            "stability_advantage_percentage": stability_advantage
        }
        
        # Store in results
        self.results["stability_analysis"] = stability_metrics
        
        print(f"Stability analysis complete.")
        print(f"Tesla nodes stability: {avg_tesla_stability:.6f}")
        print(f"Non-Tesla nodes stability: {avg_non_tesla_stability:.6f}")
        print(f"Tesla stability advantage: {stability_advantage:.2f}%")
        
        return stability_metrics
    
    def analyze_sierpinski_pattern(self):
        """
        Analyze whether Tesla nodes form a Sierpinski-like fractal pattern.
        
        Returns:
            sierpinski_metrics: Dictionary of Sierpinski pattern metrics
        """
        print("Analyzing Sierpinski-like pattern of Tesla nodes...")
        
        # In a true Sierpinski pattern, points form self-similar triangles at different scales
        # We'll check if Tesla nodes at different recursion levels maintain the pattern
        
        # Get Tesla nodes at different levels
        tesla_nodes_by_level = {}
        for level in range(self.processor.max_depth + 1):
            tesla_nodes_by_level[level] = [
                node for node in self.all_nodes 
                if node.is_tesla_node and node.level == level
            ]
        
        # For each level, analyze if Tesla nodes form similar triangles
        triangle_similarities = {}
        
        for level, nodes in tesla_nodes_by_level.items():
            if len(nodes) < 3:
                continue
                
            # Group nodes by digital root
            dr3_nodes = [node for node in nodes if node.digital_root == 3]
            dr6_nodes = [node for node in nodes if node.digital_root == 6]
            dr9_nodes = [node for node in nodes if node.digital_root == 9]
            
            # For each root node (3,6,9), calculate similar triangles formed by children
            similarity_metrics = {}
            
            for dr, root_nodes in [
                (3, dr3_nodes), 
                (6, dr6_nodes), 
                (9, dr9_nodes)
            ]:
                if not root_nodes or level == 0:
                    continue
                
                # Check the first node as representative
                node = root_nodes[0]
                
                # Get Tesla children
                tesla_children = [
                    child for child in node.children 
                    if child.is_tesla_node
                ]
                
                if len(tesla_children) < 3:
                    continue
                
                # Sort children by digital root for consistency
                tesla_children.sort(key=lambda x: x.digital_root)
                
                # Get their coordinates
                child_coords = [child.coordinates for child in tesla_children[:3]]
                
                # Calculate side lengths of triangle
                a = np.linalg.norm(np.array(child_coords[0]) - np.array(child_coords[1]))
                b = np.linalg.norm(np.array(child_coords[1]) - np.array(child_coords[2]))
                c = np.linalg.norm(np.array(child_coords[2]) - np.array(child_coords[0]))
                
                # Calculate angles
                sides = [a, b, c]
                angles = []
                
                for i in range(3):
                    j = (i + 1) % 3
                    k = (i + 2) % 3
                    # Law of cosines
                    cos_angle = (sides[j]**2 + sides[k]**2 - sides[i]**2) / (2 * sides[j] * sides[k])
                    angle = np.arccos(np.clip(cos_angle, -1.0, 1.0))
                    angles.append(angle)
                
                # Calculate similarity to level 0 triangle
                if level > 0 and 0 in triangle_similarities:
                    level0_sides = triangle_similarities[0]["sides"]
                    level0_angles = triangle_similarities[0]["angles"]
                    
                    # Normalize sides for comparison
                    normalized_sides = [s / sum(sides) for s in sides]
                    normalized_level0_sides = [s / sum(level0_sides) for s in level0_sides]
                    
                    # Calculate similarity metrics
                    side_diff = sum([abs(a - b) for a, b in zip(normalized_sides, normalized_level0_sides)])
                    angle_diff = sum([abs(a - b) for a, b in zip(angles, level0_angles)])
                    
                    similarity = 1.0 - (side_diff / 3 + angle_diff / (3 * np.pi)) / 2
                else:
                    similarity = 1.0  # Base case
                
                similarity_metrics[dr] = {
                    "sides": [float(s) for s in sides],
                    "angles": [float(a) for a in angles],
                    "similarity_to_level0": float(similarity)
                }
            
            triangle_similarities[level] = similarity_metrics
        
        # Calculate overall Sierpinski metrics
        # A true Sierpinski pattern would maintain high similarity across levels
        
        # Calculate average similarity across levels
        similarities = []
        for level in range(1, self.processor.max_depth + 1):
            if level not in triangle_similarities:
                continue
                
            for dr, metrics in triangle_similarities[level].items():
                if "similarity_to_level0" in metrics:
                    similarities.append(metrics["similarity_to_level0"])
        
        # Calculate metrics
        avg_similarity = float(np.mean(similarities)) if similarities else 0.0
        min_similarity = float(np.min(similarities)) if similarities else 0.0
        is_sierpinski_like = avg_similarity > 0.8  # Threshold for Sierpinski pattern
        
        sierpinski_metrics = {
            "triangle_similarities": triangle_similarities,
            "average_similarity": avg_similarity,
            "minimum_similarity": min_similarity,
            "is_sierpinski_like": bool(is_sierpinski_like),
            "similarity_percentage": float(100 * avg_similarity)
        }
        
        # Store in results
        self.results["sierpinski_metrics"] = sierpinski_metrics
        
        print(f"Sierpinski pattern analysis complete.")
        print(f"Average similarity across levels: {avg_similarity:.4f}")
        print(f"Is Sierpinski-like pattern: {is_sierpinski_like}")
        print(f"Similarity percentage: {100 * avg_similarity:.2f}%")
        
        return sierpinski_metrics
    
    def run_all_analyses(self):
        """
        Run all hyperbolic analyses.
        
        Returns:
            results: Dictionary of all analysis results
        """
        print("\n=== Starting Tesla Hyperbolic Analysis ===\n")
        
        self.analyze_hyperbolic_structure()
        self.analyze_geodesic_paths()
        self.analyze_stability()
        self.analyze_sierpinski_pattern()
        
        print("\n=== Tesla Hyperbolic Analysis Complete ===\n")
        
        return self.results
    
    def visualize_hyperbolic_structure(self, output_file=None):
        """
        Create a visualization of the hyperbolic structure.
        
        Args:
            output_file: Path to save the visualization
            
        Returns:
            fig: Plotly figure object
        """
        # Create 3D visualization
        fig = go.Figure()
        
        # Plot Tesla nodes
        tesla_coords = np.array([node.coordinates for node in self.tesla_nodes])
        
        fig.add_trace(go.Scatter3d(
            x=tesla_coords[:, 0],
            y=tesla_coords[:, 1],
            z=tesla_coords[:, 2],
            mode='markers',
            marker=dict(
                size=10,
                color='red',
                symbol='circle'
            ),
            name='Tesla Nodes (3,6,9)'
        ))
        
        # Plot non-Tesla nodes
        non_tesla_coords = np.array([node.coordinates for node in self.non_tesla_nodes])
        
        fig.add_trace(go.Scatter3d(
            x=non_tesla_coords[:, 0],
            y=non_tesla_coords[:, 1],
            z=non_tesla_coords[:, 2],
            mode='markers',
            marker=dict(
                size=8,
                color='blue',
                symbol='circle'
            ),
            name='Non-Tesla Nodes'
        ))
        
        # Plot hyperbolic triangle formed by Tesla nodes
        tesla_x = tesla_coords[:, 0].tolist() + [tesla_coords[0, 0]]
        tesla_y = tesla_coords[:, 1].tolist() + [tesla_coords[0, 1]]
        tesla_z = tesla_coords[:, 2].tolist() + [tesla_coords[0, 2]]
        
        fig.add_trace(go.Scatter3d(
            x=tesla_x,
            y=tesla_y,
            z=tesla_z,
            mode='lines',
            line=dict(
                color='red',
                width=4
            ),
            name='Hyperbolic Triangle'
        ))
        
        # Plot geodesic paths from origin to non-Tesla nodes
        origin = np.zeros(3)
        
        for node in self.non_tesla_nodes:
            node_coords = np.array(node.coordinates)
            
            # Find closest Tesla node
            distances = [np.linalg.norm(node_coords - tp) for tp in tesla_coords]
            closest_index = np.argmin(distances)
            
            # Create a curved path (geodesic)
            # In hyperbolic space, geodesics curve away from straight lines
            t = np.linspace(0, 1, 20)
            # Midpoint with slight offset to create curvature
            midpoint = (origin + node_coords) / 2
            closest_tesla = tesla_coords[closest_index]
            # Pull midpoint towards closest Tesla node
            pull_strength = 0.3
            midpoint = midpoint + pull_strength * (closest_tesla - midpoint)
            
            # Generate points along the curve using quadratic Bezier
            curve_x = []
            curve_y = []
            curve_z = []
            
            for ti in t:
                # Quadratic Bezier curve
                p = (1-ti)**2 * origin + 2*(1-ti)*ti * midpoint + ti**2 * node_coords
                curve_x.append(p[0])
                curve_y.append(p[1])
                curve_z.append(p[2])
            
            # Add the curved path
            fig.add_trace(go.Scatter3d(
                x=curve_x,
                y=curve_y,
                z=curve_z,
                mode='lines',
                line=dict(
                    color='lightblue',
                    width=2
                ),
                showlegend=False
            ))
        
        # Set layout
        fig.update_layout(
            title="Hyperbolic Structure of Tesla Fractal",
            scene=dict(
                xaxis_title='X',
                yaxis_title='Y',
                zaxis_title='Z',
                aspectmode='data'
            ),
            margin=dict(l=0, r=0, b=0, t=30)
        )
        
        # Save if requested
        if output_file:
            fig.write_html(output_file)
        
        return fig
    
    def visualize_sierpinski_pattern(self, output_file=None):
        """
        Create a visualization of the Sierpinski-like pattern.
        
        Args:
            output_file: Path to save the visualization
            
        Returns:
            fig: Plotly figure object
        """
        # Create figure
        fig = make_subplots(
            rows=1, cols=2,
            specs=[[{"type": "scatter3d"}, {"type": "scatter"}]],
            subplot_titles=("Sierpinski-like Fractal Structure", "Similarity Across Levels")
        )
        
        # Get Tesla nodes at different levels
        tesla_nodes_by_level = {}
        for level in range(self.processor.max_depth + 1):
            tesla_nodes_by_level[level] = [
                node for node in self.all_nodes 
                if node.is_tesla_node and node.level == level
            ]
        
        # Plot Tesla nodes by level with different colors
        colors = ['red', 'orange', 'gold']
        
        for level, nodes in tesla_nodes_by_level.items():
            if level >= len(colors):
                continue
                
            coords = np.array([node.coordinates for node in nodes])
            
            fig.add_trace(go.Scatter3d(
                x=coords[:, 0],
                y=coords[:, 1],
                z=coords[:, 2],
                mode='markers',
                marker=dict(
                    size=10 - level * 2,
                    color=colors[level],
                    symbol='circle'
                ),
                name=f'Level {level} Tesla Nodes'
            ), row=1, col=1)
            
            # For each level, draw triangles between Tesla nodes
            for i in range(0, len(coords), 3):
                if i + 2 >= len(coords):
                    continue
                    
                triangle_x = coords[i:i+3, 0].tolist() + [coords[i, 0]]
                triangle_y = coords[i:i+3, 1].tolist() + [coords[i, 1]]
                triangle_z = coords[i:i+3, 2].tolist() + [coords[i, 2]]
                
                fig.add_trace(go.Scatter3d(
                    x=triangle_x,
                    y=triangle_y,
                    z=triangle_z,
                    mode='lines',
                    line=dict(
                        color=colors[level],
                        width=2
                    ),
                    showlegend=False
                ), row=1, col=1)
        
        # Plot similarity across levels
        if "sierpinski_metrics" in self.results:
            metrics = self.results["sierpinski_metrics"]
            
            # Extract similarity data
            levels = []
            similarities = []
            
            for level in range(1, self.processor.max_depth + 1):
                if level not in metrics["triangle_similarities"]:
                    continue
                    
                for dr, dr_metrics in metrics["triangle_similarities"][level].items():
                    if "similarity_to_level0" in dr_metrics:
                        levels.append(f"L{level}-DR{dr}")
                        similarities.append(dr_metrics["similarity_to_level0"])
            
            # Create bar chart
            fig.add_trace(go.Bar(
                x=levels,
                y=similarities,
                marker_color='blue',
                name='Similarity to Level 0'
            ), row=1, col=2)
            
            # Add threshold line
            fig.add_shape(
                type="line",
                x0=-0.5,
                y0=0.8,
                x1=len(levels) - 0.5,
                y1=0.8,
                line=dict(
                    color="red",
                    width=2,
                    dash="dash",
                ),
                row=1, col=2
            )
            
            # Add annotation
            fig.add_annotation(
                x=len(levels) / 2,
                y=0.82,
                text="Sierpinski Threshold (0.8)",
                showarrow=False,
                font=dict(
                    color="red"
                ),
                row=1, col=2
            )
            
            # Update layout for the bar chart
            fig.update_xaxes(title_text="Level-DigitalRoot", row=1, col=2)
            fig.update_yaxes(title_text="Similarity Score", range=[0, 1.1], row=1, col=2)
        
        # Set layout
        fig.update_layout(
            title="Sierpinski-like Pattern in Tesla Fractal Structure",
            height=600,
            scene=dict(
                xaxis_title='X',
                yaxis_title='Y',
                zaxis_title='Z',
                aspectmode='data'
            ),
            margin=dict(l=0, r=0, b=0, t=50)
        )
        
        # Save if requested
        if output_file:
            fig.write_html(output_file)
        
        return fig
    
    def visualize_geodesic_paths(self, output_file=None):
        """
        Create a visualization of the geodesic paths.
        
        Args:
            output_file: Path to save the visualization
            
        Returns:
            fig: Plotly figure object
        """
        # Create figure
        fig = make_subplots(
            rows=1, cols=2,
            specs=[[{"type": "scatter3d"}, {"type": "bar"}]],
            subplot_titles=("Geodesic Paths of Non-Tesla Nodes", "Path Deviation Metrics")
        )
        
        # Plot Tesla nodes
        tesla_coords = np.array([node.coordinates for node in self.tesla_nodes])
        
        fig.add_trace(go.Scatter3d(
            x=tesla_coords[:, 0],
            y=tesla_coords[:, 1],
            z=tesla_coords[:, 2],
            mode='markers',
            marker=dict(
                size=10,
                color='red',
                symbol='circle'
            ),
            name='Tesla Nodes (3,6,9)'
        ), row=1, col=1)
        
        # Plot straight paths from origin to Tesla nodes
        origin = np.zeros(3)
        
        for coords in tesla_coords:
            fig.add_trace(go.Scatter3d(
                x=[origin[0], coords[0]],
                y=[origin[1], coords[1]],
                z=[origin[2], coords[2]],
                mode='lines',
                line=dict(
                    color='red',
                    width=2,
                    dash='dash'
                ),
                showlegend=False
            ), row=1, col=1)
        
        # Plot non-Tesla nodes and their geodesic paths
        non_tesla_coords = np.array([node.coordinates for node in self.non_tesla_nodes])
        
        fig.add_trace(go.Scatter3d(
            x=non_tesla_coords[:, 0],
            y=non_tesla_coords[:, 1],
            z=non_tesla_coords[:, 2],
            mode='markers',
            marker=dict(
                size=8,
                color='blue',
                symbol='circle'
            ),
            name='Non-Tesla Nodes'
        ), row=1, col=1)
        
        # For each non-Tesla node, plot straight and geodesic paths
        for i, node in enumerate(self.non_tesla_nodes):
            node_coords = np.array(node.coordinates)
            
            # Straight path from origin
            fig.add_trace(go.Scatter3d(
                x=[origin[0], node_coords[0]],
                y=[origin[1], node_coords[1]],
                z=[origin[2], node_coords[2]],
                mode='lines',
                line=dict(
                    color='gray',
                    width=1,
                    dash='dot'
                ),
                showlegend=i == 0
            ), row=1, col=1)
            
            # Find closest Tesla node
            distances = [np.linalg.norm(node_coords - tp) for tp in tesla_coords]
            closest_index = np.argmin(distances)
            closest_tesla = tesla_coords[closest_index]
            
            # Create a curved path (geodesic)
            t = np.linspace(0, 1, 20)
            midpoint = (origin + node_coords) / 2
            # Pull midpoint towards closest Tesla node
            pull_strength = 0.3
            midpoint = midpoint + pull_strength * (closest_tesla - midpoint)
            
            # Generate points along the curve using quadratic Bezier
            curve_x = []
            curve_y = []
            curve_z = []
            
            for ti in t:
                # Quadratic Bezier curve
                p = (1-ti)**2 * origin + 2*(1-ti)*ti * midpoint + ti**2 * node_coords
                curve_x.append(p[0])
                curve_y.append(p[1])
                curve_z.append(p[2])
            
            # Add the curved path
            fig.add_trace(go.Scatter3d(
                x=curve_x,
                y=curve_y,
                z=curve_z,
                mode='lines',
                line=dict(
                    color='blue',
                    width=2
                ),
                showlegend=i == 0,
                name='Geodesic Path'
            ), row=1, col=1)
        
        # Plot geodesic metrics from results
        if "geodesic_paths" in self.results:
            metrics = self.results["geodesic_paths"]
            
            if "node_metrics" in metrics:
                node_metrics = metrics["node_metrics"]
                
                # Extract data for bar chart
                digital_roots = []
                deviations = []
                colors = []
                
                for dr, dr_metrics in node_metrics.items():
                    digital_roots.append(f"DR{dr}")
                    
                    # Use maximum deviation from straight path
                    if "straight_path_deviations" in dr_metrics:
                        deviation = max(dr_metrics["straight_path_deviations"])
                        deviations.append(deviation)
                    else:
                        deviations.append(0)
                    
                    # Color based on whether node follows geodesic
                    if dr_metrics.get("follows_geodesic", False):
                        colors.append('green')
                    else:
                        colors.append('orange')
                
                # Create bar chart
                fig.add_trace(go.Bar(
                    x=digital_roots,
                    y=deviations,
                    marker_color=colors,
                    name='Path Deviation'
                ), row=1, col=2)
                
                # Update layout for the bar chart
                fig.update_xaxes(title_text="Digital Root", row=1, col=2)
                fig.update_yaxes(title_text="Deviation from Straight Path", row=1, col=2)
                
                # Add percentage annotation
                if "percentage_geodesic" in metrics:
                    percentage = metrics["percentage_geodesic"]
                    
                    fig.add_annotation(
                        x=0.5,
                        y=1.05,
                        xref="x2 domain",
                        yref="y2 domain",
                        text=f"{percentage:.1f}% of non-Tesla nodes follow geodesic paths",
                        showarrow=False,
                        font=dict(size=12),
                        bgcolor="white",
                        bordercolor="black",
                        borderwidth=1,
                        borderpad=4
                    )
        
        # Set layout
        fig.update_layout(
            title="Geodesic Paths in Tesla Fractal Structure",
            height=600,
            scene=dict(
                xaxis_title='X',
                yaxis_title='Y',
                zaxis_title='Z',
                aspectmode='data'
            ),
            margin=dict(l=0, r=0, b=0, t=50)
        )
        
        # Save if requested
        if output_file:
            fig.write_html(output_file)
        
        return fig
    
    def visualize_all_results(self, output_dir="tesla_hyperbolic_results"):
        """
        Create and save all visualizations.
        
        Args:
            output_dir: Directory to save visualizations
            
        Returns:
            file_paths: List of saved file paths
        """
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # Generate and save all visualizations
        file_paths = []
        
        # 1. Hyperbolic structure visualization
        hyperbolic_file = os.path.join(output_dir, "hyperbolic_structure.html")
        self.visualize_hyperbolic_structure(hyperbolic_file)
        file_paths.append(hyperbolic_file)
        
        # 2. Sierpinski pattern visualization
        sierpinski_file = os.path.join(output_dir, "sierpinski_pattern.html")
        self.visualize_sierpinski_pattern(sierpinski_file)
        file_paths.append(sierpinski_file)
        
        # 3. Geodesic paths visualization
        geodesic_file = os.path.join(output_dir, "geodesic_paths.html")
        self.visualize_geodesic_paths(geodesic_file)
        file_paths.append(geodesic_file)
        
        print(f"All visualizations saved to {output_dir}")
        return file_paths
    
    def save_results(self, output_file="tesla_hyperbolic_analysis.json"):
        """
        Save analysis results to a JSON file.
        
        Args:
            output_file: Path to save the results
            
        Returns:
            output_file: Path to the saved file
        """
        # Save results as JSON
        with open(output_file, 'w') as f:
            # Convert numpy values to Python types
            def convert_numpy(obj):
                if isinstance(obj, np.ndarray):
                    return obj.tolist()
                if isinstance(obj, (np.int_, np.intc, np.intp, np.int8, np.int16, np.int32, np.int64)):
                    return int(obj)
                if isinstance(obj, (np.float_, np.float16, np.float32, np.float64)):
                    return float(obj)
                if isinstance(obj, (np.bool_)):
                    return bool(obj)
                if isinstance(obj, dict):
                    return {k: convert_numpy(v) for k, v in obj.items()}
                if isinstance(obj, list):
                    return [convert_numpy(item) for item in obj]
                return obj
            
            import json
            json.dump(convert_numpy(self.results), f, indent=2)
        
        print(f"Analysis results saved to {output_file}")
        return output_file


def run_hyperbolic_analysis():
    """
    Run a full hyperbolic analysis of the Tesla fractal structure.
    
    Returns:
        results: Dictionary of analysis results
        file_paths: List of visualization file paths
    """
    print("\n=== Starting Tesla Hyperbolic Analysis ===\n")
    
    # Create analyzer
    processor = TeslaFractalProcessor(max_depth=3, use_toroidal_mapping=True)
    analyzer = HyperbolicAnalyzer(processor)
    
    # Run analyses
    results = analyzer.run_all_analyses()
    
    # Create and save visualizations
    file_paths = analyzer.visualize_all_results()
    
    # Save results
    analyzer.save_results()
    
    print("\n=== Tesla Hyperbolic Analysis Complete ===\n")
    
    return results, file_paths


if __name__ == "__main__":
    # Run analysis when script is executed directly
    run_hyperbolic_analysis()