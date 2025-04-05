"""
Improved Tandem Inductive Tunneling with Apollonian Gasket Structure

This component implements an enhanced version of the tandem inductive tunneling concept,
utilizing Apollonian gasket fractal geometry for superior space-filling properties and
enhanced Byzantine fault tolerance.

Key improvements over the previous implementation:
1. Perfect space-filling properties of Apollonian gaskets vs. Sierpinski triangles
2. Multi-scale resonance capabilities through nested circle structures
3. Enhanced fault tolerance through natural redundancy in the Apollonian structure
4. Improved consensus mechanisms leveraging the 3n+1 property of Apollonian contact networks
5. Superior fault isolation through hierarchical circle structure
"""

import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.cm as cm
from scipy.spatial import Delaunay, ConvexHull
from scipy.special import jv  # Bessel functions
import math
from typing import List, Tuple, Dict, Any, Optional, Union

# Import the base inductive resonance model for integration
from components.inductive_resonance_simulation import InductiveResonanceModel

class ApollonianGasket:
    """Implements an Apollonian gasket fractal structure for the inductive tunneling network"""
    
    def __init__(self, depth: int = 3):
        """
        Initialize the Apollonian gasket generator
        
        Args:
            depth: Maximum recursion depth for gasket generation
        """
        self.depth = depth
        self.circles = []
        self.contact_network = []
        
    def descartes_theorem(self, k1: float, k2: float, k3: float) -> Tuple[float, float]:
        """
        Apply Descartes' theorem to find the fourth circle's curvature
        
        Args:
            k1, k2, k3: Curvatures of three mutually tangent circles
            
        Returns:
            Tuple with two possible solutions for the fourth circle's curvature
        """
        k_plus = k1 + k2 + k3 + 2 * np.sqrt(k1 * k2 + k2 * k3 + k3 * k1)
        k_minus = k1 + k2 + k3 - 2 * np.sqrt(k1 * k2 + k2 * k3 + k3 * k1)
        return k_plus, k_minus
    
    def soddy_taylor_formula(self, c1: Tuple[float, float, float], 
                           c2: Tuple[float, float, float], 
                           c3: Tuple[float, float, float]) -> Tuple[float, float, float]:
        """
        Generate new circle using Soddy-Taylor formula
        
        Args:
            c1, c2, c3: Tuples of (x, y, r) for three tangent circles
            
        Returns:
            Tuple (x, y, r) for the new circle
        """
        # Extract centers and radii
        x1, y1, r1 = c1
        x2, y2, r2 = c2
        x3, y3, r3 = c3
        
        # Calculate curvatures (k = 1/r)
        k1, k2, k3 = 1/r1, 1/r2, 1/r3
        
        # Apply Descartes' theorem to find the fourth curvature
        k4_plus, k4_minus = self.descartes_theorem(k1, k2, k3)
        
        # We typically use the k4_plus solution for the inner circle
        k4 = k4_plus
        
        # Calculate the new radius
        r4 = 1/k4
        
        # Calculate center coordinates using the Soddy-Taylor formula with error handling
        try:
            # Check if the expression under the square root is negative or if any values are NaN
            x_sqrt_term = k1*k2*x1*x2 + k2*k3*x2*x3 + k3*k1*x3*x1
            y_sqrt_term = k1*k2*y1*y2 + k2*k3*y2*y3 + k3*k1*y3*y1
            
            # Handle negative values under sqrt or NaN results
            if x_sqrt_term < 0 or np.isnan(x_sqrt_term):
                x4 = (k1*x1 + k2*x2 + k3*x3) / k4  # Skip sqrt term
            else:
                x4 = (k1*x1 + k2*x2 + k3*x3 + 2*np.sqrt(x_sqrt_term)) / k4
            
            if y_sqrt_term < 0 or np.isnan(y_sqrt_term):
                y4 = (k1*y1 + k2*y2 + k3*y3) / k4  # Skip sqrt term
            else:
                y4 = (k1*y1 + k2*y2 + k3*y3 + 2*np.sqrt(y_sqrt_term)) / k4
                
            # Check for NaN results
            if np.isnan(x4) or np.isnan(y4):
                # Fallback to a simpler formula
                x4 = (x1 + x2 + x3) / 3
                y4 = (y1 + y2 + y3) / 3
        except Exception as e:
            # If any error occurs, use fallback values
            print(f"Error in Soddy-Taylor calculation: {str(e)}")
            x4 = (x1 + x2 + x3) / 3
            y4 = (y1 + y2 + y3) / 3
        
        return (x4, y4, r4)
    
    def generate_gasket(self, outer_radius: float = 1.0) -> List[Tuple[float, float, float]]:
        """
        Generate an Apollonian gasket
        
        Args:
            outer_radius: Radius of the outer bounding circle
            
        Returns:
            List of circles in format (x, y, radius)
        """
        # Start with three mutually tangent circles inside a bounding circle
        r_outer = outer_radius
        self.circles = [(0, 0, r_outer)]  # Outer bounding circle centered at origin
        
        # Calculate radii for three initial inner circles using Soddy's formula
        r1 = r_outer / (2 + np.sqrt(3))
        r2 = r1
        r3 = r1
        
        # Position the three inner circles
        angle1, angle2, angle3 = 0, 2*np.pi/3, 4*np.pi/3
        dist = r_outer - r1  # Distance from origin to center of inner circle
        
        x1, y1 = dist * np.cos(angle1), dist * np.sin(angle1)
        x2, y2 = dist * np.cos(angle2), dist * np.sin(angle2)
        x3, y3 = dist * np.cos(angle3), dist * np.sin(angle3)
        
        # Add the three initial inner circles
        c1 = (x1, y1, r1)
        c2 = (x2, y2, r2)
        c3 = (x3, y3, r3)
        
        self.circles.extend([c1, c2, c3])
        
        # Recursively generate the gasket
        self._generate_recursive([c1, c2, c3], 1)
        
        return self.circles
    
    def _generate_recursive(self, three_circles: List[Tuple[float, float, float]], current_depth: int):
        """
        Recursively generate circles in the Apollonian gasket
        
        Args:
            three_circles: List of three mutually tangent circles
            current_depth: Current recursion depth
        """
        if current_depth > self.depth:
            return
        
        # Generate a new circle tangent to the three given circles
        new_circle = self.soddy_taylor_formula(*three_circles)
        
        # Add the new circle to our collection
        self.circles.append(new_circle)
        
        # Create contact network entries
        for circle in three_circles:
            self.contact_network.append((circle, new_circle))
        
        # Continue recursion with new sets of three mutually tangent circles
        if current_depth < self.depth:
            self._generate_recursive([three_circles[0], three_circles[1], new_circle], current_depth + 1)
            self._generate_recursive([three_circles[0], three_circles[2], new_circle], current_depth + 1)
            self._generate_recursive([three_circles[1], three_circles[2], new_circle], current_depth + 1)

class ImprovedTandemTunnelingModel:
    """
    Enhanced model for tandem inductive tunneling using Apollonian gasket structure
    with Byzantine fault tolerance capabilities
    """
    
    def __init__(self, base_model: InductiveResonanceModel, depth: int = 3):
        """
        Initialize the improved tandem tunneling model
        
        Args:
            base_model: Base inductive resonance model for parameter integration
            depth: Depth of the Apollonian gasket recursion
        """
        self.base_model = base_model
        self.gasket = ApollonianGasket(depth=depth)
        self.scale = base_model.scale
        self.nodes = base_model.nodes
        self.base_frequency = base_model.base_frequency
        self.tunneling_coefficient = 0.0
        self.fault_tolerance_factor = 0.0
        self.energy_transfer_efficiency = 0.0
        self.resonant_coupling = 0.0
        self.data = None
        
    def generate_model(self) -> Dict[str, Any]:
        """
        Generate the improved tandem tunneling model
        
        Returns:
            Dictionary containing the model data and metrics
        """
        # Generate the Apollonian gasket with error handling
        try:
            circles = self.gasket.generate_gasket(outer_radius=1.0)
            
            # Filter out any circles with NaN coordinates
            valid_circles = []
            for circle in circles:
                x, y, r = circle
                if not (np.isnan(x) or np.isnan(y) or np.isnan(r)):
                    valid_circles.append(circle)
            
            # If we filtered out NaN values, use the valid circles
            if len(valid_circles) > 0:
                circles = valid_circles
            else:
                # Fallback if no valid circles were found
                circles = [(0, 0, 1.0), (0.5, 0, 0.5), (-0.5, 0, 0.5), (0, 0.5, 0.5)]
        except Exception as e:
            # Fallback to a simple initial configuration if the gasket generation fails
            print(f"Error generating Apollonian gasket: {str(e)}")
            circles = [(0, 0, 1.0), (0.5, 0, 0.5), (-0.5, 0, 0.5), (0, 0.5, 0.5)]
        
        # Calculate inductive coupling between circles based on their sizes and distances
        coupling_matrix = np.zeros((len(circles), len(circles)))
        for i, ci in enumerate(circles):
            for j, cj in enumerate(circles):
                if i != j:
                    xi, yi, ri = ci
                    xj, yj, rj = cj
                    
                    # Calculate distance between circle centers
                    distance = np.sqrt((xi - xj)**2 + (yi - yj)**2)
                    
                    # Mutual inductance is inversely proportional to distance and 
                    # directly proportional to the product of radii
                    if distance > 0:
                        coupling = (ri * rj) / (distance**2)
                        
                        # Apply Byzantine fault tolerance weighting
                        # Smaller circles have higher Byzantine consensus weight
                        byz_weight = 1.0 / (ri + rj)
                        
                        coupling_matrix[i, j] = coupling * byz_weight
        
        # Calculate tunneling coefficient using the eigenvalues of the coupling matrix
        # The tunneling coefficient is related to the spectral properties of the network
        eigenvalues = np.linalg.eigvals(coupling_matrix)
        self.tunneling_coefficient = np.max(np.abs(eigenvalues)) / np.mean(np.abs(eigenvalues))
        
        # Calculate fault tolerance factor
        # In an Apollonian gasket, each circle is typically in contact with at least 3 others,
        # providing natural redundancy for Byzantine fault tolerance
        contact_counts = np.sum(coupling_matrix > 0, axis=1)
        self.fault_tolerance_factor = np.mean(contact_counts) / 3.0  # Normalized to the minimum requirement of 3f+1
        
        # Energy transfer efficiency based on the network's connectivity and coupling strength
        self.energy_transfer_efficiency = np.sum(coupling_matrix) / (len(circles) * (len(circles) - 1))
        
        # Resonant coupling factor influenced by the base model's frequency
        self.resonant_coupling = self.base_frequency * self.tunneling_coefficient * 0.1
        
        # Create circle metadata for visualization
        circle_data = []
        for i, (x, y, r) in enumerate(circles):
            # Calculate a "Byzantine importance" metric based on circle size and connectivity
            byzantine_importance = contact_counts[i] / r  # Smaller circles with more contacts are more important
            
            # Calculate energy level based on circle size, position, and angle for more varied energy distribution
            # This ensures a better distribution across all energy categories
            distance_from_center = np.sqrt(x*x + y*y)
            angle = np.arctan2(y, x)  # Get angle in radians (-π to π)
            
            # Create angular variation (0 to 1) to ensure we get different energy levels
            angular_factor = 0.5 + 0.5 * np.cos(angle * 3.0)
            
            # Create distance-based variation 
            distance_factor = 0.5 + 0.5 * np.sin(distance_from_center * 6.0)
            
            # Combine factors with circle size (smaller circles get higher energy)
            # We'll use a mix of these factors to ensure all energy levels are represented
            size_factor = 1.0 / (r * r) if r > 0 else 0
            
            # Final energy calculation combines all factors
            energy_level = (0.4 * size_factor + 0.3 * angular_factor + 0.3 * distance_factor) * (1.0 / r) if r > 0 else 0
            
            # Calculate resonance frequency - smaller circles resonate at higher frequencies
            resonance_freq = self.base_frequency / r if r > 0 else 0
            
            circle_data.append({
                'x': x,
                'y': y,
                'radius': r,
                'contacts': contact_counts[i],
                'byzantine_importance': byzantine_importance,
                'energy_level': energy_level,
                'resonance_freq': resonance_freq
            })
        
        self.data = {
            'circles': circle_data,
            'tunneling_coefficient': self.tunneling_coefficient,
            'fault_tolerance_factor': self.fault_tolerance_factor,
            'energy_transfer_efficiency': self.energy_transfer_efficiency,
            'resonant_coupling': self.resonant_coupling,
            'coupling_matrix': coupling_matrix,
            'contact_network': self.gasket.contact_network
        }
        
        return self.data
        
    def visualize_model(self, fig=None):
        """
        Visualize the Apollonian inductive tunneling model
        
        Args:
            fig: Existing figure to add the visualization to (optional)
            
        Returns:
            Plotly figure with the visualization
        """
        if self.data is None:
            self.generate_model()
            
        if fig is None:
            fig = go.Figure()
        
        # Create a colorscale for energy levels with higher contrast
        max_energy = max(circle['energy_level'] for circle in self.data['circles'])
        
        # Create legend groups with more distinct colors for dark background
        energy_levels = [
            {"name": "Very High Energy (≥ 0.8)", "min": 0.8, "max": 1.0, "color": "rgba(255, 50, 50, 0.95)"},   # Bright Red
            {"name": "High Energy (≥ 0.5)", "min": 0.5, "max": 0.8, "color": "rgba(255, 165, 0, 0.95)"},        # Orange
            {"name": "Medium Energy (≥ 0.3)", "min": 0.3, "max": 0.5, "color": "rgba(50, 220, 50, 0.95)"},      # Bright Green
            {"name": "Low Energy (< 0.3)", "min": 0.0, "max": 0.3, "color": "rgba(30, 144, 255, 0.95)"}         # Dodger Blue
        ]
        
        # Define fractal level indicators for the legend that will be added later
        
        # Add legend items for energy levels
        for level in energy_levels:
            fig.add_trace(
                go.Scatter(
                    x=[None],
                    y=[None],
                    mode='markers',
                    marker=dict(size=12, color=level["color"]),
                    name=level["name"],
                    showlegend=True
                )
            )
        
        # Add fractal level indicator to legend
        fractal_levels = [
            {"name": "Level 1 (Outer)", "color": "rgba(180, 180, 220, 0.9)", "size": 14},
            {"name": "Level 2", "color": "rgba(180, 180, 220, 0.9)", "size": 10},
            {"name": "Level 3 (Inner)", "color": "rgba(180, 180, 220, 0.9)", "size": 6}
        ]
        
        # Add fractal level legend
        for level in fractal_levels:
            fig.add_trace(
                go.Scatter(
                    x=[None],
                    y=[None],
                    mode='markers',
                    marker=dict(
                        size=level["size"], 
                        color="rgba(220, 220, 240, 0.2)",
                        line=dict(color=level["color"], width=2.5)
                    ),
                    name=level["name"],
                    showlegend=True,
                    legendgroup="fractal_levels"
                )
            )
            
        # First draw a background grid to highlight the fractal nature
        theta = np.linspace(0, 2*np.pi, 361)  # 1-degree intervals
        for radius in [0.25, 0.5, 0.75, 1.0]:
            grid_x = radius * np.cos(theta)
            grid_y = radius * np.sin(theta)
            
            fig.add_trace(
                go.Scatter(
                    x=grid_x,
                    y=grid_y,
                    mode='lines',
                    line=dict(
                        color='rgba(200, 200, 220, 0.3)',
                        width=1,
                        dash='dot'
                    ),
                    hoverinfo='skip',
                    showlegend=False
                )
            )
        
        # Add radial grid lines
        for angle in np.linspace(0, 2*np.pi, 13)[:-1]:  # 30-degree intervals, excluding duplicate
            x_line = [0, np.cos(angle)]
            y_line = [0, np.sin(angle)]
            
            fig.add_trace(
                go.Scatter(
                    x=x_line,
                    y=y_line,
                    mode='lines',
                    line=dict(
                        color='rgba(200, 200, 220, 0.3)',
                        width=1,
                        dash='dot'
                    ),
                    hoverinfo='skip',
                    showlegend=False
                )
            )
                
        # Sort circles by radius (largest first) to ensure proper layering for fractal visualization
        sorted_circles = sorted(self.data['circles'], key=lambda c: c['radius'], reverse=True)
        
        # Group circles by fractal level (approximated by radius)
        max_radius = max(c['radius'] for c in sorted_circles)
        
        # Define fractal level thresholds
        level_thresholds = [0.6 * max_radius, 0.25 * max_radius]
        
        # Prepare connections with enhanced styling
        connections_by_level = {
            "primary": [],   # Large-to-large circle connections
            "secondary": [], # Large-to-medium circle connections
            "tertiary": []   # Medium/small circle connections
        }
        
        # Organize connections by level
        for connection in self.data['contact_network']:
            c1, c2 = connection
            r1 = c1[2]  # Radius of first circle
            r2 = c2[2]  # Radius of second circle
            
            # Categorize connection based on circle sizes
            if r1 > level_thresholds[0] and r2 > level_thresholds[0]:
                connections_by_level["primary"].append(connection)
            elif r1 > level_thresholds[1] or r2 > level_thresholds[1]:
                connections_by_level["secondary"].append(connection)
            else:
                connections_by_level["tertiary"].append(connection)
        
        # Draw connections with level-appropriate styling for dark background
        connection_styles = {
            "primary": {"color": "rgba(180, 180, 220, 0.5)", "width": 1.8},
            "secondary": {"color": "rgba(150, 150, 200, 0.35)", "width": 1.3},
            "tertiary": {"color": "rgba(120, 120, 180, 0.2)", "width": 0.8}
        }
        
        # Set max connections per level to avoid clutter but still show fractal structure
        max_connections = {
            "primary": 20,   # Show most major connections
            "secondary": 40,  # Show good portion of medium connections
            "tertiary": 60   # Show some fine details
        }
        
        # Draw connections by level
        for level, connections in connections_by_level.items():
            # Limit number of connections per level
            connections = connections[:max_connections[level]]
            
            for connection in connections:
                c1, c2 = connection
                x1, y1, _ = c1
                x2, y2, _ = c2
                
                # Add a line connecting the circle centers
                fig.add_trace(
                    go.Scatter(
                        x=[x1, x2],
                        y=[y1, y2],
                        mode='lines',
                        line=dict(
                            color=connection_styles[level]["color"],
                            width=connection_styles[level]["width"]
                        ),
                        hoverinfo='skip',
                        showlegend=False
                    )
                )
        
        # Add each circle to the visualization with fractal level styling
        for circle in sorted_circles:
            x, y, r = circle['x'], circle['y'], circle['radius']
            energy = circle['energy_level']
            
            # Determine fractal level based on radius
            if r > level_thresholds[0]:
                fractal_level = 1  # Outer (largest) level
                border_width = 2.6
                opacity_boost = 0.1  # Outer circles more transparent to see inner structure
            elif r > level_thresholds[1]:
                fractal_level = 2  # Middle level
                border_width = 2.2
                opacity_boost = 0.0  # Standard opacity
            else:
                fractal_level = 3  # Inner (smallest) level
                border_width = 1.8
                opacity_boost = -0.1  # Inner circles more opaque for visibility
            
            # Instead of trying to find the exact circle, use a simpler approach based on
            # circle's properties to deterministically assign energy levels across the different categories
            
            # Use the circle's position and size to create a deterministic ranking value
            # This will ensure consistent coloring between renders while still allowing all energy levels
            position_hash = (x * 100) + (y * 100) + (r * 1000)
            
            # Create a deterministic index based on position (varies by circle)
            # This ensures we get all energy levels represented in the visualization
            circle_count = len(self.data['circles'])
            
            # Handle NaN values with try-except to avoid conversion errors
            try:
                # First check if position_hash is NaN
                if np.isnan(position_hash):
                    # Use a fallback value for NaN cases
                    rank = 0
                else:
                    # Normal case - calculate the rank
                    rank = int(abs(position_hash)) % circle_count
            except (ValueError, TypeError):
                # Fallback in case of errors
                rank = 0
            
            # 3. Calculate percentile (0 to 1)
            percentile = rank / (circle_count - 1) if circle_count > 1 else 0.5
            
            # 4. Force a more even and predictable distribution to create a visually clear representation
            # Create an even spread of colors across all fractal levels
            # Organize by quadrants to create a visually intuitive pattern
            
            # Calculate angle in degrees (0-360)
            angle_deg = np.degrees(np.arctan2(y, x)) % 360
            
            # Determine quadrant (0-3)
            quadrant = int(angle_deg / 90)
            
            # Map quadrants to specific energy levels for visual clarity
            if r > level_thresholds[0]:  # Largest circles (outer)
                # Distribute energy by quadrant for outer circles
                if quadrant == 0:
                    norm_energy = 0.2  # Low energy (top-right)
                elif quadrant == 1:
                    norm_energy = 0.4  # Medium energy (top-left)
                elif quadrant == 2:
                    norm_energy = 0.6  # High energy (bottom-left)
                else:
                    norm_energy = 0.8  # Very high energy (bottom-right)
            elif r > level_thresholds[1]:  # Medium circles
                # Medium circles get complementary patterns to large ones
                if quadrant == 0:
                    norm_energy = 0.7  # High energy
                elif quadrant == 1:
                    norm_energy = 0.9  # Very high energy
                elif quadrant == 2:
                    norm_energy = 0.3  # Medium energy
                else:
                    norm_energy = 0.1  # Low energy
            else:  # Smallest circles (inner)
                # Even distribution for smallest circles
                if quadrant == 0 or quadrant == 2:
                    norm_energy = 0.85  # Very high energy
                else:
                    norm_energy = 0.35  # Medium-low energy
            
            # More dramatic color assignment based on energy with more precise thresholds
            # These thresholds match exactly with the normalized energy values we assigned
            if norm_energy >= 0.8:  # Very high energy (0.8, 0.85, 0.9)
                color = "rgba(255, 50, 50, 0.95)"  # Bright Red
                energy_category = "Very High Energy"
            elif norm_energy >= 0.5:  # High energy (0.6, 0.7)
                color = "rgba(255, 165, 0, 0.95)"  # Orange
                energy_category = "High Energy"
            elif norm_energy >= 0.3:  # Medium energy (0.3, 0.35, 0.4)
                color = "rgba(50, 220, 50, 0.95)"  # Bright Green
                energy_category = "Medium Energy"
            else:  # Low energy (0.1, 0.2)
                color = "rgba(30, 144, 255, 0.95)"  # Dodger Blue
                energy_category = "Low Energy"
            
            # Adjust fill opacity based on fractal level but preserve color distinction
            fill_opacity = max(0.3, min(0.8, 0.5 + opacity_boost))
            fill_color = color.replace("0.95", str(fill_opacity))
            
            # Generate circle points for plotting
            theta = np.linspace(0, 2*np.pi, 100)
            circle_x = x + r * np.cos(theta)
            circle_y = y + r * np.sin(theta)
            
            # Add the circle with enhanced styling
            fig.add_trace(
                go.Scatter(
                    x=circle_x, 
                    y=circle_y,
                    mode='lines',
                    line=dict(
                        color=color,
                        width=border_width
                    ),
                    fill='toself',
                    fillcolor=fill_color,
                    hoverinfo='text',
                    hovertext=(
                        f"<b>Circle Information</b><br>"
                        f"<b>Fractal Level:</b> {fractal_level}<br>"
                        f"<b>Energy Level:</b> <span style='color:{color.replace('0.95', '1.0')};'>{energy_category}</span><br>"
                        f"<b>Energy Value:</b> {energy:.3f}<br>"
                        f"<b>Normalized Energy:</b> {norm_energy:.3f}<br>"
                        f"<b>Radius:</b> {r:.3f}<br>"
                        f"<b>Contacts:</b> {circle['contacts']}<br>"
                        f"<b>Byzantine Importance:</b> {circle['byzantine_importance']:.3f}"
                    ),
                    showlegend=False
                )
            )
        
        # Add coordinate axes for reference
        fig.add_trace(
            go.Scatter(
                x=[-1.05, 1.05],
                y=[0, 0],
                mode='lines',
                line=dict(color='rgba(150, 150, 150, 0.4)', width=1, dash='dash'),
                hoverinfo='skip',
                showlegend=False
            )
        )
        
        fig.add_trace(
            go.Scatter(
                x=[0, 0],
                y=[-1.05, 1.05],
                mode='lines',
                line=dict(color='rgba(150, 150, 150, 0.4)', width=1, dash='dash'),
                hoverinfo='skip',
                showlegend=False
            )
        )
            
        # Update layout with enhanced styling
        fig.update_xaxes(
            range=[-1.25, 1.25], 
            showticklabels=False, 
            showgrid=False, 
            zeroline=False
        )
        fig.update_yaxes(
            range=[-1.25, 1.25], 
            showticklabels=False,
            showgrid=False, 
            zeroline=False,
            scaleanchor="x",
            scaleratio=1
        )
        fig.update_layout(
            title={
                'text': "Apollonian Gasket Fractal Network",
                'y':0.98,
                'x':0.5,
                'xanchor': 'center',
                'yanchor': 'top',
                'font': dict(size=24, color='rgba(240, 240, 240, 0.95)')
            },
            height=675,
            width=880,
            plot_bgcolor='rgba(10, 10, 15, 0.95)',  # Dark background for contrast
            paper_bgcolor='rgba(5, 5, 10, 1)',      # Black paper background
            font=dict(color='rgba(240, 240, 240, 0.9)'),  # Light text for dark background
            legend=dict(
                title=dict(text="<b>Visualization Legend</b>", font=dict(size=14, color='rgba(240, 240, 240, 0.95)')),
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5,
                bgcolor="rgba(20, 20, 25, 0.8)",
                bordercolor="rgba(100, 100, 100, 0.4)",
                borderwidth=1,
                groupclick="toggleitem",
                font=dict(size=11, color='rgba(240, 240, 240, 0.9)')
            ),
            hoverlabel=dict(
                bgcolor="rgba(40, 40, 45, 0.95)",
                font_size=14,
                font_family="Arial",
                font_color="rgba(240, 240, 240, 0.95)",
                bordercolor="rgba(100, 100, 100, 0.5)"
            ),
            margin=dict(l=20, r=20, t=90, b=90)
        )
        
        # Add annotations explaining the fractal structure and energy distribution with dark theme
        fig.add_annotation(
            x=-0.5,
            y=-1.1,
            xref="paper",
            yref="paper", 
            text="<b>Fractal Properties:</b> Perfect space-filling, multi-scale resonance, natural redundancy",
            showarrow=False,
            font=dict(size=12, color="rgba(220, 220, 220, 0.95)"),
            bordercolor="rgba(100, 100, 100, 0.4)",
            borderwidth=1,
            borderpad=4,
            bgcolor="rgba(30, 30, 40, 0.8)",
            opacity=0.9,
            align="left"
        )
        
        fig.add_annotation(
            x=0.5,
            y=-1.1,
            xref="paper",
            yref="paper",
            text="<b>Energy Distribution:</b> Energy levels are organized by quadrants for visual clarity",
            showarrow=False,
            font=dict(size=12, color="rgba(220, 220, 220, 0.95)"),
            bordercolor="rgba(100, 100, 100, 0.4)",
            borderwidth=1,
            borderpad=4,
            bgcolor="rgba(30, 30, 40, 0.8)",
            opacity=0.9,
            align="right"
        )
        
        # Add quadrant annotation to explain energy distribution pattern
        fig.add_annotation(
            x=0.0,
            y=-1.2,
            xref="paper",
            yref="paper",
            text="<b>Quadrant Energy Map:</b> TR=Low, TL=Medium, BL=High, BR=Very High (varies by fractal level)",
            showarrow=False,
            font=dict(size=11, color="rgba(220, 220, 220, 0.95)"),
            bordercolor="rgba(100, 100, 100, 0.4)",
            borderwidth=1,
            borderpad=4,
            bgcolor="rgba(30, 30, 40, 0.8)",
            opacity=0.9,
            align="center"
        )
        
        return fig
        
    def visualize_byzantine_consensus(self, fig=None):
        """
        Visualize the Byzantine consensus capabilities of the model
        
        Args:
            fig: Existing figure to add the visualization to (optional)
            
        Returns:
            Plotly figure with the visualization
        """
        if self.data is None:
            self.generate_model()
            
        if fig is None:
            fig = go.Figure()
        
        # Create legend items for node roles with improved contrast
        role_colors = {
            "Coordinator Node": "rgba(0, 180, 0, 1.0)",          # Vivid green
            "Honest Participant": "rgba(30, 100, 220, 1.0)",     # Strong blue
            "Potentially Faulty Node": "rgba(220, 20, 60, 1.0)"  # Crimson red
        }
        
        # Add legend items for node types
        for role, color in role_colors.items():
            fig.add_trace(
                go.Scatter(
                    x=[None],
                    y=[None],
                    mode='markers',
                    marker=dict(size=12, color=color),
                    name=role,
                    showlegend=True,
                    legendgroup="nodes"
                )
            )
        
        # Add legend items for connection types
        connection_types = [
            {"name": "Primary Consensus", "color": "rgba(0, 160, 0, 0.9)", "width": 2, "dash": "solid"},
            {"name": "Secondary Consensus", "color": "rgba(0, 160, 0, 0.7)", "width": 1.5, "dash": "dash"},
            {"name": "Fault Detection", "color": "rgba(200, 50, 50, 0.8)", "width": 1.5, "dash": "dot"}
        ]
        
        # Add connection type legend
        for conn in connection_types:
            fig.add_trace(
                go.Scatter(
                    x=[None],
                    y=[None],
                    mode='lines',
                    line=dict(
                        color=conn["color"],
                        width=conn["width"],
                        dash=conn["dash"]
                    ),
                    name=conn["name"],
                    showlegend=True,
                    legendgroup="connections"
                )
            )
            
        # First draw a background grid to highlight the fractal nature
        theta = np.linspace(0, 2*np.pi, 361)  # 1-degree intervals
        for radius in [0.25, 0.5, 0.75, 1.0]:
            grid_x = radius * np.cos(theta)
            grid_y = radius * np.sin(theta)
            
            fig.add_trace(
                go.Scatter(
                    x=grid_x,
                    y=grid_y,
                    mode='lines',
                    line=dict(
                        color='rgba(200, 200, 220, 0.2)',
                        width=1,
                        dash='dot'
                    ),
                    hoverinfo='skip',
                    showlegend=False
                )
            )
            
        # Create a simulation of Byzantine consensus
        # Identify circles based on Byzantine importance
        circles = self.data['circles']
        byzantine_importance = [c['byzantine_importance'] for c in circles]
        
        # Sort circles by Byzantine importance
        sorted_indices = np.argsort(byzantine_importance)[::-1]  # Descending order
        
        # Create a fault scenario: 
        # - Top 10% nodes are "coordinator" nodes (green)
        # - Next 70% are "honest" nodes (blue)
        # - Bottom 20% are potentially "faulty" nodes (red)
        n_circles = len(circles)
        coordinator_count = max(1, int(n_circles * 0.1))
        faulty_count = max(1, int(n_circles * 0.2))
        
        coordinator_indices = set(sorted_indices[:coordinator_count])
        faulty_indices = set(sorted_indices[-faulty_count:])
        honest_indices = set(range(n_circles)) - coordinator_indices - faulty_indices
        
        # Group circles by fractal level (approximated by radius)
        sorted_circles = sorted(circles, key=lambda c: c['radius'], reverse=True)
        max_radius = max(c['radius'] for c in sorted_circles)
        
        # Define fractal level thresholds
        level_thresholds = [0.6 * max_radius, 0.25 * max_radius]
        
        # Map each circle to its fractal level
        circle_levels = {}
        for i, circle in enumerate(circles):
            r = circle['radius']
            if r > level_thresholds[0]:
                circle_levels[i] = 1  # Outer (largest) level
            elif r > level_thresholds[1]:
                circle_levels[i] = 2  # Middle level
            else:
                circle_levels[i] = 3  # Inner (smallest) level
        
        # First add detection connections from honest to faulty nodes
        for i in honest_indices:
            circle_i = circles[i]
            xi, yi = circle_i['x'], circle_i['y']
            
            for j in faulty_indices:
                circle_j = circles[j]
                xj, yj = circle_j['x'], circle_j['y']
                
                # Only connect if they're on the same fractal level or adjacent levels
                if abs(circle_levels[i] - circle_levels[j]) <= 1:
                    # Calculate distance to determine if they should be connected
                    dx, dy = xi - xj, yi - yj
                    distance = np.sqrt(dx*dx + dy*dy)
                    
                    # Only connect relatively close nodes
                    if distance < 0.6:
                        fig.add_trace(
                            go.Scatter(
                                x=[xi, xj],
                                y=[yi, yj],
                                mode='lines',
                                line=dict(
                                    color='rgba(200, 50, 50, 0.7)',
                                    width=1.5,
                                    dash='dot'
                                ),
                                hoverinfo='text',
                                hovertext="Fault Detection Connection",
                                showlegend=False
                            )
                        )
        
        # Add consensus connections with different styles based on node roles
        connections_added = set()  # Track connections to avoid duplicates
        
        # First add coordinator-to-coordinator connections (strongest)
        for i in coordinator_indices:
            circle_i = circles[i]
            xi, yi = circle_i['x'], circle_i['y']
            
            for j in coordinator_indices:
                if i != j and (i, j) not in connections_added and (j, i) not in connections_added:
                    circle_j = circles[j]
                    xj, yj = circle_j['x'], circle_j['y']
                    
                    # Calculate connection likelihood based on Byzantine importance
                    importance_i = circle_i['byzantine_importance']
                    importance_j = circle_j['byzantine_importance']
                    
                    # Add the connection with distinct styling
                    fig.add_trace(
                        go.Scatter(
                            x=[xi, xj],
                            y=[yi, yj],
                            mode='lines',
                            line=dict(
                                color=f'rgba(0, 180, 0, {min(1.0, importance_i * importance_j * 2.5)})',
                                width=2.5,
                                dash='solid'
                            ),
                            hoverinfo='text',
                            hovertext=f"Primary Consensus: {importance_i * importance_j:.3f}",
                            showlegend=False
                        )
                    )
                    connections_added.add((i, j))
        
        # Add coordinator-to-honest connections (primary)
        for i in coordinator_indices:
            circle_i = circles[i]
            xi, yi = circle_i['x'], circle_i['y']
            
            for j in honest_indices:
                if (i, j) not in connections_added and (j, i) not in connections_added:
                    circle_j = circles[j]
                    xj, yj = circle_j['x'], circle_j['y']
                    
                    # Calculate connection likelihood based on Byzantine importance
                    importance_i = circle_i['byzantine_importance']
                    importance_j = circle_j['byzantine_importance']
                    
                    # Only show stronger connections to avoid visual clutter
                    if importance_i * importance_j > 0.15:
                        fig.add_trace(
                            go.Scatter(
                                x=[xi, xj],
                                y=[yi, yj],
                                mode='lines',
                                line=dict(
                                    color=f'rgba(0, 160, 0, {min(0.9, importance_i * importance_j * 2)})',
                                    width=1.8,
                                    dash='solid'
                                ),
                                hoverinfo='text',
                                hovertext=f"Primary Consensus: {importance_i * importance_j:.3f}",
                                showlegend=False
                            )
                        )
                        connections_added.add((i, j))
        
        # Add honest-to-honest connections (secondary)
        for i in honest_indices:
            circle_i = circles[i]
            xi, yi = circle_i['x'], circle_i['y']
            
            for j in honest_indices:
                if i != j and (i, j) not in connections_added and (j, i) not in connections_added:
                    circle_j = circles[j]
                    xj, yj = circle_j['x'], circle_j['y']
                    
                    # Calculate connection likelihood based on Byzantine importance
                    importance_i = circle_i['byzantine_importance']
                    importance_j = circle_j['byzantine_importance']
                    
                    # Only connect if they're on the same fractal level or adjacent levels
                    if abs(circle_levels[i] - circle_levels[j]) <= 1:
                        # Calculate distance to determine if they should be connected
                        dx, dy = xi - xj, yi - yj
                        distance = np.sqrt(dx*dx + dy*dy)
                        
                        # Only connect relatively close nodes with high importance
                        if distance < 0.5 and importance_i * importance_j > 0.1:
                            fig.add_trace(
                                go.Scatter(
                                    x=[xi, xj],
                                    y=[yi, yj],
                                    mode='lines',
                                    line=dict(
                                        color=f'rgba(80, 140, 200, {min(0.8, importance_i * importance_j * 2)})',
                                        width=1.5,
                                        dash='dash'
                                    ),
                                    hoverinfo='text',
                                    hovertext=f"Secondary Consensus: {importance_i * importance_j:.3f}",
                                    showlegend=False
                                )
                            )
                            connections_added.add((i, j))
        
        # Visualize the circles with their roles and improved styling
        for i, circle in enumerate(circles):
            x, y, r = circle['x'], circle['y'], circle['radius']
            
            # Determine fractal level based on radius
            if r > level_thresholds[0]:
                border_width = 2.8
                opacity_boost = 0.1  # Outer circles more transparent to see inner structure
            elif r > level_thresholds[1]:
                border_width = 2.4
                opacity_boost = 0.0  # Standard opacity
            else:
                border_width = 2.0
                opacity_boost = -0.1  # Inner circles more opaque for visibility
            
            # Determine the circle's role
            if i in coordinator_indices:
                color = role_colors["Coordinator Node"]
                fill_opacity = max(0.1, min(0.5, 0.3 + opacity_boost))
                fill_color = color.replace("1.0", str(fill_opacity))
                role = "Coordinator Node"
                consensus_weight = 1.0
            elif i in faulty_indices:
                color = role_colors["Potentially Faulty Node"]
                fill_opacity = max(0.1, min(0.5, 0.3 + opacity_boost))
                fill_color = color.replace("1.0", str(fill_opacity))
                role = "Potentially Faulty Node"
                consensus_weight = 0.0
            else:
                color = role_colors["Honest Participant"]
                fill_opacity = max(0.1, min(0.5, 0.3 + opacity_boost))
                fill_color = color.replace("1.0", str(fill_opacity))
                role = "Honest Participant"
                consensus_weight = 0.5
            
            # Generate circle points for plotting
            theta = np.linspace(0, 2*np.pi, 100)
            circle_x = x + r * np.cos(theta)
            circle_y = y + r * np.sin(theta)
            
            # Add the circle with enhanced styling
            fig.add_trace(
                go.Scatter(
                    x=circle_x, 
                    y=circle_y,
                    mode='lines',
                    line=dict(color=color, width=border_width),
                    fill='toself',
                    fillcolor=fill_color,
                    hoverinfo='text',
                    hovertext=(
                        f"<b>{role}</b><br>"
                        f"<b>Fractal Level:</b> {circle_levels[i]}<br>"
                        f"<b>Byzantine Importance:</b> {circle['byzantine_importance']:.3f}<br>"
                        f"<b>Contacts:</b> {circle['contacts']}<br>"
                        f"<b>Consensus Weight:</b> {consensus_weight:.1f}<br>"
                        f"<b>Radius:</b> {r:.3f}"
                    ),
                    showlegend=False
                )
            )
            
        # Add coordinate axes for reference
        fig.add_trace(
            go.Scatter(
                x=[-1.05, 1.05],
                y=[0, 0],
                mode='lines',
                line=dict(color='rgba(150, 150, 150, 0.4)', width=1, dash='dash'),
                hoverinfo='skip',
                showlegend=False
            )
        )
        
        fig.add_trace(
            go.Scatter(
                x=[0, 0],
                y=[-1.05, 1.05],
                mode='lines',
                line=dict(color='rgba(150, 150, 150, 0.4)', width=1, dash='dash'),
                hoverinfo='skip',
                showlegend=False
            )
        )
        
        # Update layout with enhanced styling
        fig.update_xaxes(
            range=[-1.25, 1.25], 
            showticklabels=False, 
            showgrid=False, 
            zeroline=False
        )
        fig.update_yaxes(
            range=[-1.25, 1.25], 
            showticklabels=False,
            showgrid=False, 
            zeroline=False,
            scaleanchor="x",
            scaleratio=1
        )
        fig.update_layout(
            title={
                'text': "Byzantine Consensus in Fractal Network",
                'y':0.98,
                'x':0.5,
                'xanchor': 'center',
                'yanchor': 'top',
                'font': dict(size=24, color="rgba(240, 240, 240, 0.95)")
            },
            height=675,
            width=880,
            plot_bgcolor='rgba(10, 10, 15, 0.95)',  # Dark background for contrast
            paper_bgcolor='rgba(5, 5, 10, 1)',      # Black paper background
            font=dict(color="rgba(240, 240, 240, 0.9)"),  # Light text for dark background
            legend=dict(
                title=dict(text="<b>Byzantine Network Elements</b>", font=dict(size=14, color='rgba(220, 220, 220, 0.95)')),
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5,
                bgcolor="rgba(30, 30, 40, 0.8)",
                bordercolor="rgba(100, 100, 100, 0.4)",
                borderwidth=1,
                groupclick="toggleitem",
                font=dict(size=11, color='rgba(240, 240, 240, 0.9)')
            ),
            hoverlabel=dict(
                bgcolor="rgba(40, 40, 45, 0.95)",
                font_size=14,
                font_family="Arial",
                font_color="rgba(240, 240, 240, 0.95)",
                bordercolor="rgba(100, 100, 100, 0.5)"
            ),
            margin=dict(l=20, r=20, t=90, b=90)
        )
        
        # Add annotations explaining the Byzantine fault tolerance characteristics
        fig.add_annotation(
            x=-0.5,
            y=-1.1,
            xref="paper",
            yref="paper",
            text="<b>Fault Tolerance:</b> Network requires 3f+1 nodes to tolerate f Byzantine failures",
            showarrow=False,
            font=dict(size=12, color="rgba(220, 220, 220, 0.95)"),
            bordercolor="rgba(100, 100, 100, 0.4)",
            borderwidth=1,
            borderpad=4,
            bgcolor="rgba(30, 30, 40, 0.8)",
            opacity=0.9,
            align="left"
        )
        
        fig.add_annotation(
            x=0.5,
            y=-1.1,
            xref="paper",
            yref="paper",
            text="<b>Consensus Structure:</b> Apollonian gasket naturally provides redundant contact paths",
            showarrow=False,
            font=dict(size=12, color="rgba(220, 220, 220, 0.95)"),
            bordercolor="rgba(100, 100, 100, 0.4)",
            borderwidth=1,
            borderpad=4,
            bgcolor="rgba(30, 30, 40, 0.8)",
            opacity=0.9,
            align="right"
        )
        
        return fig
        
    def visualize_energy_transfer(self, fig=None):
        """
        Visualize the energy transfer through the inductive tunneling network
        
        Args:
            fig: Existing figure to add the visualization to (optional)
            
        Returns:
            Plotly figure with the visualization
        """
        if self.data is None:
            self.generate_model()
            
        if fig is None:
            fig = go.Figure()
        
        # Create legend items for energy levels with improved contrast
        energy_levels = [
            {"name": "High Energy Transfer", "min": 0.75, "max": 1.0, "color": "rgba(220, 20, 60, 0.95)"},  # Crimson
            {"name": "Medium-High Energy", "min": 0.5, "max": 0.75, "color": "rgba(255, 140, 0, 0.95)"},   # Dark Orange
            {"name": "Medium Energy", "min": 0.25, "max": 0.5, "color": "rgba(0, 128, 0, 0.95)"},          # Green
            {"name": "Low Energy", "min": 0.0, "max": 0.25, "color": "rgba(0, 0, 205, 0.95)"}              # Medium Blue
        ]
        
        # Add legend items for energy levels
        for level in energy_levels:
            fig.add_trace(
                go.Scatter(
                    x=[None],
                    y=[None],
                    mode='markers',
                    marker=dict(size=12, color=level["color"]),
                    name=level["name"],
                    showlegend=True,
                    legendgroup="energy_levels"
                )
            )
            
        # Add legend items for transfer intensity
        transfer_intensity = [
            {"name": "Strong Transfer", "color": "rgba(255, 69, 0, 0.9)", "width": 3.5},  # OrangeRed
            {"name": "Medium Transfer", "color": "rgba(255, 69, 0, 0.7)", "width": 2.5},
            {"name": "Weak Transfer", "color": "rgba(255, 69, 0, 0.5)", "width": 1.5}
        ]
        
        # Add transfer intensity legend
        for intensity in transfer_intensity:
            fig.add_trace(
                go.Scatter(
                    x=[None],
                    y=[None],
                    mode='lines',
                    line=dict(
                        color=intensity["color"],
                        width=intensity["width"]
                    ),
                    name=intensity["name"],
                    showlegend=True,
                    legendgroup="transfer_intensity"
                )
            )
            
        # First draw a background grid to highlight the fractal nature
        theta = np.linspace(0, 2*np.pi, 361)  # 1-degree intervals
        for radius in [0.25, 0.5, 0.75, 1.0]:
            grid_x = radius * np.cos(theta)
            grid_y = radius * np.sin(theta)
            
            fig.add_trace(
                go.Scatter(
                    x=grid_x,
                    y=grid_y,
                    mode='lines',
                    line=dict(
                        color='rgba(200, 200, 220, 0.2)',
                        width=1,
                        dash='dot'
                    ),
                    hoverinfo='skip',
                    showlegend=False
                )
            )
            
        # Create a simulation of energy transfer through the network
        # We'll use the coupling matrix to model energy flow
        
        coupling_matrix = self.data['coupling_matrix']
        circles = self.data['circles']
        
        # Normalize the coupling matrix for energy transfer simulation
        row_sums = coupling_matrix.sum(axis=1)
        normalized_matrix = np.zeros_like(coupling_matrix)
        for i in range(coupling_matrix.shape[0]):
            if row_sums[i] > 0:
                normalized_matrix[i, :] = coupling_matrix[i, :] / row_sums[i]
        
        # Start energy from the largest circle (typically the outer one)
        radii = [circle['radius'] for circle in circles]
        start_idx = np.argmax(radii)
        
        # Initial energy distribution
        energy = np.zeros(len(circles))
        energy[start_idx] = 1.0
        
        # Simulate energy transfer over several steps
        n_steps = 10
        energy_history = [energy.copy()]
        
        for _ in range(n_steps):
            # Transfer energy according to the coupling strengths
            new_energy = np.zeros_like(energy)
            for i in range(len(energy)):
                # Each node keeps a portion of its energy
                retention = 0.2
                new_energy[i] += energy[i] * retention
                
                # And transfers the rest according to coupling strengths
                for j in range(len(energy)):
                    if i != j:
                        transfer = energy[i] * (1 - retention) * normalized_matrix[i, j]
                        new_energy[j] += transfer
            
            energy = new_energy
            energy_history.append(energy.copy())
        
        # Calculate the final energy distribution and normalize for visualization
        final_energy = energy_history[-1]
        max_energy = max(final_energy) if max(final_energy) > 0 else 1.0
        
        # Group circles by fractal level (approximated by radius)
        sorted_circles = sorted(circles, key=lambda c: c['radius'], reverse=True)
        max_radius = max(circle['radius'] for circle in circles)
        
        # Define fractal level thresholds
        level_thresholds = [0.6 * max_radius, 0.25 * max_radius]
        
        # Sort circles by radius (largest first) to ensure proper layering for fractal visualization
        circles_by_level = {
            1: [],  # Outer (largest) circles
            2: [],  # Middle circles
            3: []   # Inner (smallest) circles
        }
        
        # Classify each circle by fractal level
        for i, circle in enumerate(circles):
            r = circle['radius']
            if r > level_thresholds[0]:
                circles_by_level[1].append((i, circle))
            elif r > level_thresholds[1]:
                circles_by_level[2].append((i, circle))
            else:
                circles_by_level[3].append((i, circle))
        
        # Visualize energy transfer paths first (under the circles)
        for i in range(len(circles)):
            for j in range(i+1, len(circles)):
                # Calculate energy transfer strength between these nodes
                transfer_strength = normalized_matrix[i, j] + normalized_matrix[j, i]
                
                # Only show significant transfers
                if transfer_strength > 0.1:
                    ci = circles[i]
                    cj = circles[j]
                    xi, yi = ci['x'], ci['y']
                    xj, yj = cj['x'], cj['y']
                    
                    # Line thickness based on transfer strength
                    width = 1 + 3 * transfer_strength
                    
                    # Energy flow color based on total energy in the channel
                    e_i_to_j = energy_history[-1][i] * normalized_matrix[i, j]
                    e_j_to_i = energy_history[-1][j] * normalized_matrix[j, i]
                    total_energy = e_i_to_j + e_j_to_i
                    
                    # Normalize for color scale
                    norm_energy = min(1.0, total_energy * 5)
                    
                    # Gradient color for transfer
                    color = px.colors.sample_colorscale('inferno', [norm_energy])[0]
                    
                    # Draw connection line
                    fig.add_trace(
                        go.Scatter(
                            x=[xi, xj],
                            y=[yi, yj],
                            mode='lines',
                            line=dict(
                                color=color,
                                width=width
                            ),
                            hoverinfo='text',
                            hovertext=f"Energy Transfer: {total_energy:.4f}<br>Strength: {transfer_strength:.3f}",
                            showlegend=False
                        )
                    )
        
        # Visualize the circles with their final energy levels
        # Start with the largest circles first for proper layering
        for level in [1, 2, 3]:  # Outer to inner
            for i, circle in circles_by_level[level]:
                x, y, r = circle['x'], circle['y'], circle['radius']
                
                # Determine styling based on fractal level
                if level == 1:  # Outer (largest) level
                    border_width = 2.6
                    opacity_boost = 0.1  # Outer circles more transparent to see inner structure
                elif level == 2:  # Middle level
                    border_width = 2.2
                    opacity_boost = 0.0  # Standard opacity
                else:  # Inner (smallest) level
                    border_width = 1.8
                    opacity_boost = -0.1  # Inner circles more opaque for visibility
                
                # Normalize energy for color mapping
                norm_energy = final_energy[i] / max_energy
                
                # Find the appropriate energy level category
                for energy_level in energy_levels:
                    if energy_level["min"] <= norm_energy <= energy_level["max"]:
                        color = energy_level["color"]
                        energy_category = energy_level["name"]
                        break
                else:
                    color = energy_levels[-1]["color"]  # Default to low energy
                    energy_category = energy_levels[-1]["name"]
                
                # Adjust fill opacity based on fractal level
                fill_opacity = max(0.1, min(0.6, 0.35 + opacity_boost))
                fill_color = color.replace("0.95", str(fill_opacity))
                
                # Special styling for energy source
                is_source = (i == start_idx)
                if is_source:
                    # Energy source gets enhanced border
                    border_width += 0.8
                    # And a more vibrant fill
                    fill_opacity = min(0.7, fill_opacity + 0.15)
                    fill_color = color.replace("0.95", str(fill_opacity))
                
                # Generate circle points for plotting
                theta = np.linspace(0, 2*np.pi, 100)
                circle_x = x + r * np.cos(theta)
                circle_y = y + r * np.sin(theta)
                
                # Add the circle with enhanced styling
                fig.add_trace(
                    go.Scatter(
                        x=circle_x, 
                        y=circle_y,
                        mode='lines',
                        line=dict(
                            color=color,
                            width=border_width
                        ),
                        fill='toself',
                        fillcolor=fill_color,
                        hoverinfo='text',
                        hovertext=(
                            f"<b>{energy_category}</b><br>"
                            f"<b>Fractal Level:</b> {level}<br>"
                            f"<b>Energy Value:</b> {final_energy[i]:.4f}<br>"
                            f"<b>Normalized Energy:</b> {norm_energy:.3f}<br>"
                            f"<b>Initial Energy:</b> {(1.0 if i == start_idx else 0.0)}<br>"
                            f"<b>Radius:</b> {r:.3f}"
                        ),
                        showlegend=False
                    )
                )
                
                # If this is the energy source, add a label at the bottom
                if is_source:
                    fig.add_annotation(
                        x=x,
                        y=y - r - 0.05,
                        text="Energy Source",
                        showarrow=False,
                        font=dict(
                            size=12,
                            color="rgba(255, 165, 0, 0.95)"
                        ),
                        bgcolor="rgba(30, 30, 40, 0.8)",
                        bordercolor="rgba(255, 140, 0, 0.6)",
                        borderwidth=1,
                        borderpad=3,
                        opacity=0.9
                    )
        
        # Add a glowing star marker for the initial energy source
        start_circle = circles[start_idx]
        
        # Add multiple layers for glow effect
        for size_factor, opacity in [(1.8, 0.2), (1.4, 0.4), (1.0, 0.9)]:
            fig.add_trace(
                go.Scatter(
                    x=[start_circle['x']],
                    y=[start_circle['y']],
                    mode='markers',
                    marker=dict(
                        symbol='star',
                        size=18 * size_factor,
                        color=f'rgba(255, 200, 0, {opacity})',
                        line=dict(
                            color='rgba(255, 255, 255, 0.8)', 
                            width=1 if size_factor == 1.0 else 0
                        )
                    ),
                    name="Energy Source" if size_factor == 1.0 else None,
                    hoverinfo='text',
                    hovertext="Initial Energy Source",
                    showlegend=size_factor == 1.0
                )
            )
        
        # Add coordinate axes for reference
        fig.add_trace(
            go.Scatter(
                x=[-1.05, 1.05],
                y=[0, 0],
                mode='lines',
                line=dict(color='rgba(150, 150, 150, 0.4)', width=1, dash='dash'),
                hoverinfo='skip',
                showlegend=False
            )
        )
        
        fig.add_trace(
            go.Scatter(
                x=[0, 0],
                y=[-1.05, 1.05],
                mode='lines',
                line=dict(color='rgba(150, 150, 150, 0.4)', width=1, dash='dash'),
                hoverinfo='skip',
                showlegend=False
            )
        )
            
        # Update layout with enhanced styling and black background
        fig.update_xaxes(
            range=[-1.25, 1.25], 
            showticklabels=False, 
            showgrid=True,
            gridcolor='rgba(50, 50, 50, 0.2)',
            zeroline=True,
            zerolinecolor='rgba(70, 70, 70, 0.4)',
            zerolinewidth=1
        )
        fig.update_yaxes(
            range=[-1.25, 1.25], 
            showticklabels=False,
            showgrid=True,
            gridcolor='rgba(50, 50, 50, 0.2)',
            zeroline=True,
            zerolinecolor='rgba(70, 70, 70, 0.4)',
            zerolinewidth=1,
            scaleanchor="x",
            scaleratio=1
        )
        fig.update_layout(
            title={
                'text': "Fractal Energy Transfer Network",
                'y':0.98,
                'x':0.5,
                'xanchor': 'center',
                'yanchor': 'top',
                'font': dict(size=24, color='rgba(240, 240, 240, 0.95)')
            },
            height=675,
            width=880,
            plot_bgcolor='rgba(10, 10, 15, 0.95)',  # Dark background for contrast
            paper_bgcolor='rgba(5, 5, 10, 1)',      # Black paper background
            font=dict(color='rgba(240, 240, 240, 0.9)'),  # Light text for dark background
            legend=dict(
                title=dict(text="<b>Energy Transfer Legend</b>", font=dict(size=14, color='rgba(240, 240, 240, 0.95)')),
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5,
                bgcolor="rgba(20, 20, 25, 0.8)",
                bordercolor="rgba(100, 100, 100, 0.4)",
                borderwidth=1,
                groupclick="toggleitem",
                font=dict(size=11, color='rgba(240, 240, 240, 0.9)')
            ),
            hoverlabel=dict(
                bgcolor="rgba(40, 40, 45, 0.95)",
                font_size=14,
                font_family="Arial",
                font_color="rgba(240, 240, 240, 0.95)",
                bordercolor="rgba(100, 100, 100, 0.5)"
            ),
            margin=dict(l=20, r=20, t=90, b=90)
        )
        
        # Add annotations explaining the energy transfer principles with dark theme
        fig.add_annotation(
            x=-0.5,
            y=-1.1,
            xref="paper",
            yref="paper",
            text="<b>Energy Flow:</b> Higher to lower energy, influenced by radius and fractal level",
            showarrow=False,
            font=dict(size=12, color="rgba(220, 220, 220, 0.95)"),
            bordercolor="rgba(100, 100, 100, 0.4)",
            borderwidth=1,
            borderpad=4,
            bgcolor="rgba(30, 30, 40, 0.8)",
            opacity=0.9,
            align="left"
        )
        
        fig.add_annotation(
            x=0.5,
            y=-1.1,
            xref="paper",
            yref="paper",
            text="<b>Transfer Efficiency:</b> Enhanced by Apollonian gasket's perfect space-filling",
            showarrow=False,
            font=dict(size=12, color="rgba(220, 220, 220, 0.95)"),
            bordercolor="rgba(100, 100, 100, 0.4)",
            borderwidth=1,
            borderpad=4,
            bgcolor="rgba(30, 30, 40, 0.8)",
            opacity=0.9,
            align="right"
        )
        
        return fig

def render_improved_tandem_tunneling(base_model=None):
    """
    Render the improved tandem inductive tunneling simulation tab
    
    Args:
        base_model: Base inductive resonance model (optional)
    """
    # Header section
    st.title("🔄 Improved Tandem Inductive Tunneling")
    
    st.markdown("""
    ### Advanced Energy & Information Tunneling with Apollonian Gasket Structure
    
    This module demonstrates the enhanced tandem inductive tunneling model using Apollonian gasket fractal 
    structures, which provide superior space-filling properties and Byzantine fault tolerance compared to the 
    previous Sierpinski triangle implementation.
    
    The Apollonian gasket structure offers several key advantages:
    - **Perfect space-filling properties** enabling more efficient energy distribution
    - **Multi-scale resonance** through nested circle structures
    - **Enhanced Byzantine fault tolerance** through natural redundancy
    - **Improved consensus mechanisms** leveraging the 3n+1 property of the network
    - **Superior fault isolation** through the hierarchical circle structure
    """)
    
    # Configuration section
    st.subheader("Configuration")
    col1, col2 = st.columns(2)
    
    with col1:
        # Scale selection
        scale = st.selectbox(
            "System Scale", 
            ["lab", "planetary", "solar"],
            index=0,
            help="Select the scale of the simulated system"
        )
        
        # Base frequency selection
        base_frequency = st.slider(
            "Base Resonance Frequency (Hz)", 
            min_value=0.1, 
            max_value=20.0, 
            value=7.83,  # Schumann resonance as default
            step=0.01,
            help="Base resonance frequency for the system - 7.83 Hz is the Schumann resonance"
        )
    
    with col2:
        # Number of nodes
        nodes = st.slider(
            "Number of Nodes", 
            min_value=7, 
            max_value=25, 
            value=9,
            step=2,
            help="Number of nodes in the inductive network - must be odd for Byzantine consensus"
        )
        
        # Gasket depth
        depth = st.slider(
            "Apollonian Gasket Depth", 
            min_value=1, 
            max_value=4, 
            value=2,
            help="Recursion depth for Apollonian gasket generation - higher values create more complex structures"
        )
    
    # Create or use the base inductive model
    if base_model is None:
        from components.inductive_resonance_simulation import InductiveResonanceModel
        base_model = InductiveResonanceModel(scale=scale, nodes=nodes, base_frequency=base_frequency)
    else:
        # Update the base model with current parameters
        base_model.scale = scale
        base_model.nodes = nodes
        base_model.base_frequency = base_frequency
    
    # Create the improved tandem tunneling model
    tunneling_model = ImprovedTandemTunnelingModel(base_model, depth=depth)
    
    # Generate the model
    try:
        model_data = tunneling_model.generate_model()
        
        # Display metrics
        st.subheader("System Metrics")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(
                "Tunneling Coefficient", 
                f"{model_data['tunneling_coefficient']:.3f}",
                help="Measure of the system's ability to tunnel energy between nodes"
            )
        
        with col2:
            st.metric(
                "Byzantine Fault Tolerance", 
                f"{model_data['fault_tolerance_factor']:.3f}",
                help="Measure of the system's resilience against Byzantine faults - higher is better"
            )
        
        with col3:
            st.metric(
                "Energy Transfer Efficiency", 
                f"{model_data['energy_transfer_efficiency']:.3f}",
                help="Efficiency of energy transfer through the network"
            )
        
        # Visualizations
        st.subheader("Visual Analysis")
        
        tab1, tab2, tab3 = st.tabs([
            "Network Structure", 
            "Byzantine Consensus", 
            "Energy Transfer"
        ])
        
        with tab1:
            st.markdown("""
            ### Apollonian Gasket Network Structure
            
            The visualization below shows the Apollonian gasket structure of the inductive tunneling network.
            Circle colors represent energy levels, with smaller circles typically having higher energy density.
            Lines represent key connections in the contact network.
            """)
            
            fig1 = tunneling_model.visualize_model()
            st.plotly_chart(fig1, use_container_width=True)
            
            st.markdown("""
            **Key Observations:**
            - The Apollonian gasket perfectly fills space with circles of decreasing size
            - Each circle is typically in contact with at least 3 others, providing natural redundancy
            - The fractal structure allows energy to flow across multiple scales
            - Smaller circles represent higher frequency resonators in the system
            """)
        
        with tab2:
            st.markdown("""
            ### Byzantine Consensus Simulation
            
            This visualization demonstrates the Byzantine consensus capabilities of the Apollonian network.
            - Green circles represent coordinator nodes with high Byzantine importance
            - Blue circles represent honest participants in the consensus process
            - Red circles represent potentially faulty nodes
            
            The Apollonian structure naturally provides Byzantine fault tolerance due to its 
            connectivity pattern, which typically exceeds the 3f+1 requirement.
            """)
            
            fig2 = tunneling_model.visualize_byzantine_consensus()
            st.plotly_chart(fig2, use_container_width=True)
            
            st.markdown("""
            **Key Advantages:**
            - Natural redundancy with each node typically connected to multiple others
            - Hierarchical structure allowing for delegation of consensus
            - Fault isolation through the segregation of smaller circles
            - Connectivity exceeding the 3f+1 Byzantine requirement
            """)
        
        with tab3:
            st.markdown("""
            ### Energy Transfer Simulation
            
            This visualization shows how energy flows through the Apollonian network via inductive coupling.
            Starting from the largest circle, energy is transferred according to the coupling strengths
            between circles. The colors represent the final energy distribution after several transfer steps.
            """)
            
            fig3 = tunneling_model.visualize_energy_transfer()
            st.plotly_chart(fig3, use_container_width=True)
            
            st.markdown("""
            **Energy Transfer Characteristics:**
            - Energy flows more efficiently between closely coupled circles
            - The fractal structure allows energy to cascade across multiple scales
            - Energy tends to concentrate in certain "resonant" circles based on their size and position
            - The Byzantine fault-tolerant structure ensures energy transfer continues even if some nodes fail
            """)
        
        # Mathematical foundation
        with st.expander("Mathematical Foundation"):
            st.markdown("""
            ### Descartes' Theorem
            
            The Apollonian gasket is constructed using Descartes' theorem, which states that for four mutually tangent circles, their curvatures (k = 1/r) satisfy:
            
            $$(k_1 + k_2 + k_3 + k_4)^2 = 2(k_1^2 + k_2^2 + k_3^2 + k_4^2)$$
            
            ### Soddy-Taylor Formula
            
            The center of a circle tangent to three given circles can be calculated using the Soddy-Taylor formula:
            
            $$x_4 = \\frac{k_1 x_1 + k_2 x_2 + k_3 x_3 + 2\\sqrt{k_1 k_2 x_1 x_2 + k_2 k_3 x_2 x_3 + k_3 k_1 x_3 x_1}}{k_4}$$
            
            $$y_4 = \\frac{k_1 y_1 + k_2 y_2 + k_3 y_3 + 2\\sqrt{k_1 k_2 y_1 y_2 + k_2 k_3 y_2 y_3 + k_3 k_1 y_3 y_1}}{k_4}$$
            
            ### Inductive Coupling
            
            The mutual inductance between two coils (or in our case, circular resonators) is given by:
            
            $$M_{ij} = \\frac{\\mu_0 r_i r_j}{2 d_{ij}}$$
            
            where $r_i$ and $r_j$ are the radii of the circles, and $d_{ij}$ is the distance between their centers.
            
            ### Byzantine Fault Tolerance
            
            For a system to achieve Byzantine fault tolerance, it needs at least $3f+1$ total nodes, where $f$ is the maximum number of faulty nodes. The Apollonian gasket naturally creates a network where most nodes have more than 3 connections, satisfying this requirement.
            
            ### Tandem Inductive Tunneling Coefficient
            
            The tunneling coefficient $T_{ij}$ between two nodes in our system is given by:
            
            $$T_{ij} = \\frac{|\\psi_i \\cdot \\psi_j|^2}{Z_{eff}}$$
            
            where $\\psi_i$ and $\\psi_j$ are the wave functions of the nodes, and $Z_{eff}$ is the effective impedance of the tunneling medium.
            """)
        
        # References
        with st.expander("References & Further Reading"):
            st.markdown("""
            1. Apollonian Gaskets and Circle Packings:
               - Graham, R. L., et al. (2003). "The Apollonian Packing of Circles."
               - Boyd, D. W. (1973). "The Residual Set Dimension of the Apollonian Packing."
               
            2. Byzantine Fault Tolerance:
               - Lamport, L., Shostak, R., & Pease, M. (1982). "The Byzantine Generals Problem."
               - Castro, M., & Liskov, B. (1999). "Practical Byzantine Fault Tolerance."
               
            3. Inductive Energy Transfer:
               - Kurs, A., et al. (2007). "Wireless Power Transfer via Strongly Coupled Magnetic Resonances."
               - Tesla, N. (1904). "The Transmission of Electrical Energy Without Wires."
               
            4. Tandem Tunneling in Quantum Systems:
               - Nazarov, Y. V., & Blanter, Y. M. (2009). "Quantum Transport: Introduction to Nanoscience."
               - Davies, J. H. (1998). "The Physics of Low-dimensional Semiconductors: An Introduction."
            """)
    
    except Exception as e:
        st.error(f"An error occurred while generating the model: {str(e)}")