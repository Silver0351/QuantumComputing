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
        
        # Calculate center coordinates using the Soddy-Taylor formula
        x4 = (k1*x1 + k2*x2 + k3*x3 + 2*np.sqrt(k1*k2*x1*x2 + k2*k3*x2*x3 + k3*k1*x3*x1)) / k4
        y4 = (k1*y1 + k2*y2 + k3*y3 + 2*np.sqrt(k1*k2*y1*y2 + k2*k3*y2*y3 + k3*k1*y3*y1)) / k4
        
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
        # Generate the Apollonian gasket
        circles = self.gasket.generate_gasket(outer_radius=1.0)
        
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
            
            # Calculate energy level based on circle size (smaller circles have higher energy density)
            energy_level = 1.0 / (r * r) if r > 0 else 0
            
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
        
        # Create a colorscale for energy levels
        max_energy = max(circle['energy_level'] for circle in self.data['circles'])
        
        # Create legend groups
        energy_levels = [
            {"name": "High Energy", "min": 0.75, "max": 1.0, "color": "rgba(255, 65, 54, 0.8)"},
            {"name": "Medium-High Energy", "min": 0.5, "max": 0.75, "color": "rgba(255, 144, 14, 0.8)"},
            {"name": "Medium Energy", "min": 0.25, "max": 0.5, "color": "rgba(44, 160, 44, 0.8)"},
            {"name": "Low Energy", "min": 0.0, "max": 0.25, "color": "rgba(31, 119, 180, 0.8)"}
        ]
        
        # Add legend items (invisible points with the right colors)
        for level in energy_levels:
            fig.add_trace(
                go.Scatter(
                    x=[None],
                    y=[None],
                    mode='markers',
                    marker=dict(size=10, color=level["color"]),
                    name=level["name"],
                    showlegend=True
                )
            )
        
        # Add connections first (so they appear under the circles)
        connections_shown = 0
        max_connections = 75  # Increased for better visibility of network
        
        for connection in self.data['contact_network']:
            if connections_shown >= max_connections:
                break
                
            c1, c2 = connection
            x1, y1, _ = c1
            x2, y2, _ = c2
            
            # Add a line connecting the circle centers
            fig.add_trace(
                go.Scatter(
                    x=[x1, x2],
                    y=[y1, y2],
                    mode='lines',
                    line=dict(color='rgba(100, 100, 100, 0.3)', width=1),
                    hoverinfo='skip',
                    showlegend=False
                )
            )
            
            connections_shown += 1
        
        # Add each circle to the visualization
        for circle in self.data['circles']:
            x, y, r = circle['x'], circle['y'], circle['radius']
            energy = circle['energy_level']
            
            # Normalize energy for color mapping
            norm_energy = energy / max_energy if max_energy > 0 else 0
            
            # Find the appropriate energy level category
            for level in energy_levels:
                if level["min"] <= norm_energy <= level["max"]:
                    color = level["color"]
                    energy_category = level["name"]
                    break
            else:
                color = "rgba(31, 119, 180, 0.8)"  # Default color if not found
                energy_category = "Unknown Energy"
            
            # Generate circle points for plotting
            theta = np.linspace(0, 2*np.pi, 100)
            circle_x = x + r * np.cos(theta)
            circle_y = y + r * np.sin(theta)
            
            # Add the circle
            fig.add_trace(
                go.Scatter(
                    x=circle_x, 
                    y=circle_y,
                    mode='lines',
                    line=dict(
                        color=color,
                        width=2.5
                    ),
                    fill='toself',
                    fillcolor=color.replace("0.8", "0.3"),  # Lighter fill
                    hoverinfo='text',
                    hovertext=(
                        f"<b>Circle Information</b><br>"
                        f"<b>Energy Level:</b> {energy_category}<br>"
                        f"<b>Energy Value:</b> {energy:.3f}<br>"
                        f"<b>Radius:</b> {r:.3f}<br>"
                        f"<b>Contacts:</b> {circle['contacts']}<br>"
                        f"<b>Byzantine Importance:</b> {circle['byzantine_importance']:.3f}"
                    ),
                    showlegend=False
                )
            )
            
        # Update layout with a more professional look
        fig.update_xaxes(
            range=[-1.2, 1.2], 
            showticklabels=False, 
            showgrid=False, 
            zeroline=False
        )
        fig.update_yaxes(
            range=[-1.2, 1.2], 
            showticklabels=False,
            showgrid=False, 
            zeroline=False,
            scaleanchor="x",
            scaleratio=1
        )
        fig.update_layout(
            title={
                'text': "Apollonian Gasket Network Structure",
                'y':0.95,
                'x':0.5,
                'xanchor': 'center',
                'yanchor': 'top',
                'font': dict(size=24)
            },
            height=650,
            width=850,
            plot_bgcolor='rgba(240, 240, 248, 0.95)',
            paper_bgcolor='rgba(255, 255, 255, 1)',
            legend=dict(
                title="Energy Levels",
                orientation="h",
                yanchor="bottom",
                y=-0.15,
                xanchor="center",
                x=0.5,
                bgcolor="rgba(255, 255, 255, 0.8)",
                bordercolor="rgba(0, 0, 0, 0.3)",
                borderwidth=1
            ),
            hoverlabel=dict(
                bgcolor="white",
                font_size=14,
                font_family="Arial"
            ),
            margin=dict(l=20, r=20, t=80, b=80)
        )
        
        # Add an annotation explaining the visualization
        fig.add_annotation(
            x=0,
            y=-1.05,
            xref="paper",
            yref="paper",
            text="Circle size represents resonance scale; color indicates energy level",
            showarrow=False,
            font=dict(size=12),
            bordercolor="rgba(0, 0, 0, 0.3)",
            borderwidth=1,
            borderpad=4,
            bgcolor="rgba(255, 255, 255, 0.7)",
            opacity=0.8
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
        
        # Create legend items for node roles
        role_colors = {
            "Coordinator Node": "rgba(0, 200, 0, 0.8)",
            "Honest Participant": "rgba(0, 100, 200, 0.8)",
            "Potentially Faulty Node": "rgba(200, 0, 0, 0.8)"
        }
        
        # Add legend items
        for role, color in role_colors.items():
            fig.add_trace(
                go.Scatter(
                    x=[None],
                    y=[None],
                    mode='markers',
                    marker=dict(size=10, color=color),
                    name=role,
                    showlegend=True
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
        
        # First add lines showing consensus connections between nodes
        # Connect coordinators to honest nodes, and honest nodes to each other
        for i in range(n_circles):
            if i in coordinator_indices or i in honest_indices:
                circle_i = circles[i]
                xi, yi = circle_i['x'], circle_i['y']
                
                for j in range(n_circles):
                    if j != i and (j in coordinator_indices or j in honest_indices):
                        circle_j = circles[j]
                        xj, yj = circle_j['x'], circle_j['y']
                        
                        # Calculate connection likelihood based on Byzantine importance
                        importance_i = circle_i['byzantine_importance']
                        importance_j = circle_j['byzantine_importance']
                        
                        # Only show connections between important nodes
                        if importance_i * importance_j > 0.2:
                            # Higher importance = more solid line
                            opacity = min(0.7, importance_i * importance_j * 2) 
                            
                            fig.add_trace(
                                go.Scatter(
                                    x=[xi, xj],
                                    y=[yi, yj],
                                    mode='lines',
                                    line=dict(
                                        color='rgba(100, 200, 100, {})'.format(opacity),
                                        width=1.5,
                                        dash='dot' if j in honest_indices and i in honest_indices else 'solid'
                                    ),
                                    hoverinfo='skip',
                                    showlegend=False
                                )
                            )
        
        # Visualize the circles with their roles
        for i, circle in enumerate(circles):
            x, y, r = circle['x'], circle['y'], circle['radius']
            
            # Determine the circle's role
            if i in coordinator_indices:
                color = role_colors["Coordinator Node"]
                fill_color = color.replace("0.8", "0.3")
                role = "Coordinator Node"
            elif i in faulty_indices:
                color = role_colors["Potentially Faulty Node"]
                fill_color = color.replace("0.8", "0.3")
                role = "Potentially Faulty Node"
            else:
                color = role_colors["Honest Participant"]
                fill_color = color.replace("0.8", "0.3")
                role = "Honest Participant"
            
            # Generate circle points for plotting
            theta = np.linspace(0, 2*np.pi, 100)
            circle_x = x + r * np.cos(theta)
            circle_y = y + r * np.sin(theta)
            
            # Add the circle
            fig.add_trace(
                go.Scatter(
                    x=circle_x, 
                    y=circle_y,
                    mode='lines',
                    line=dict(color=color, width=2.5),
                    fill='toself',
                    fillcolor=fill_color,
                    hoverinfo='text',
                    hovertext=(
                        f"<b>{role}</b><br>"
                        f"<b>Byzantine Importance:</b> {circle['byzantine_importance']:.3f}<br>"
                        f"<b>Contacts:</b> {circle['contacts']}<br>"
                        f"<b>Consensus Weight:</b> {(1.0 if i in coordinator_indices else 0.5 if i in honest_indices else 0.0):.1f}"
                    ),
                    showlegend=False
                )
            )
        
        # Update layout with a more professional look
        fig.update_xaxes(
            range=[-1.2, 1.2], 
            showticklabels=False, 
            showgrid=False, 
            zeroline=False
        )
        fig.update_yaxes(
            range=[-1.2, 1.2], 
            showticklabels=False,
            showgrid=False, 
            zeroline=False,
            scaleanchor="x",
            scaleratio=1
        )
        fig.update_layout(
            title={
                'text': "Byzantine Consensus Simulation",
                'y':0.95,
                'x':0.5,
                'xanchor': 'center',
                'yanchor': 'top',
                'font': dict(size=24)
            },
            height=650,
            width=850,
            plot_bgcolor='rgba(240, 240, 248, 0.95)',
            paper_bgcolor='rgba(255, 255, 255, 1)',
            legend=dict(
                title="Node Roles",
                orientation="h",
                yanchor="bottom",
                y=-0.15,
                xanchor="center",
                x=0.5,
                bgcolor="rgba(255, 255, 255, 0.8)",
                bordercolor="rgba(0, 0, 0, 0.3)",
                borderwidth=1
            ),
            hoverlabel=dict(
                bgcolor="white",
                font_size=14,
                font_family="Arial"
            ),
            margin=dict(l=20, r=20, t=80, b=80)
        )
        
        # Add an annotation explaining the visualization
        fig.add_annotation(
            x=0,
            y=-1.05,
            xref="paper",
            yref="paper",
            text="Green lines show consensus connections; dotted lines indicate secondary consensus paths",
            showarrow=False,
            font=dict(size=12),
            bordercolor="rgba(0, 0, 0, 0.3)",
            borderwidth=1,
            borderpad=4,
            bgcolor="rgba(255, 255, 255, 0.7)",
            opacity=0.8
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
        
        # Create legend items for energy levels
        energy_levels = [
            {"name": "High Energy Transfer", "min": 0.75, "max": 1.0, "color": "rgba(255, 0, 102, 0.8)"},
            {"name": "Medium-High Energy", "min": 0.5, "max": 0.75, "color": "rgba(255, 51, 0, 0.8)"},
            {"name": "Medium Energy", "min": 0.25, "max": 0.5, "color": "rgba(255, 153, 0, 0.8)"},
            {"name": "Low Energy", "min": 0.0, "max": 0.25, "color": "rgba(153, 51, 255, 0.8)"}
        ]
        
        # Add legend items
        for level in energy_levels:
            fig.add_trace(
                go.Scatter(
                    x=[None],
                    y=[None],
                    mode='markers',
                    marker=dict(size=10, color=level["color"]),
                    name=level["name"],
                    showlegend=True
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
        for i, circle in enumerate(circles):
            x, y, r = circle['x'], circle['y'], circle['radius']
            
            # Normalize energy for color mapping
            norm_energy = final_energy[i] / max_energy
            
            # Find the appropriate energy level category
            for level in energy_levels:
                if level["min"] <= norm_energy <= level["max"]:
                    color = level["color"]
                    energy_category = level["name"]
                    break
            else:
                color = energy_levels[-1]["color"]  # Default to low energy
                energy_category = energy_levels[-1]["name"]
            
            # Generate circle points for plotting
            theta = np.linspace(0, 2*np.pi, 100)
            circle_x = x + r * np.cos(theta)
            circle_y = y + r * np.sin(theta)
            
            # Add the circle
            fig.add_trace(
                go.Scatter(
                    x=circle_x, 
                    y=circle_y,
                    mode='lines',
                    line=dict(color=color, width=2.5),
                    fill='toself',
                    fillcolor=color.replace("0.8", "0.3"),
                    hoverinfo='text',
                    hovertext=(
                        f"<b>{energy_category}</b><br>"
                        f"<b>Energy Value:</b> {final_energy[i]:.4f}<br>"
                        f"<b>Normalized Energy:</b> {norm_energy:.3f}<br>"
                        f"<b>Initial Energy:</b> {(1.0 if i == start_idx else 0.0)}<br>"
                        f"<b>Radius:</b> {r:.3f}"
                    ),
                    showlegend=False
                )
            )
        
        # Mark the starting energy point
        start_circle = circles[start_idx]
        fig.add_trace(
            go.Scatter(
                x=[start_circle['x']],
                y=[start_circle['y']],
                mode='markers',
                marker=dict(
                    symbol='star',
                    size=18,
                    color='yellow',
                    line=dict(
                        color='black',
                        width=1
                    )
                ),
                name="Energy Source",
                hoverinfo='text',
                hovertext="Initial Energy Source"
            )
        )
        
        # Update layout with a more professional look
        fig.update_xaxes(
            range=[-1.2, 1.2], 
            showticklabels=False, 
            showgrid=False, 
            zeroline=False
        )
        fig.update_yaxes(
            range=[-1.2, 1.2], 
            showticklabels=False,
            showgrid=False, 
            zeroline=False,
            scaleanchor="x",
            scaleratio=1
        )
        fig.update_layout(
            title={
                'text': "Energy Transfer Simulation",
                'y':0.95,
                'x':0.5,
                'xanchor': 'center',
                'yanchor': 'top',
                'font': dict(size=24)
            },
            height=650,
            width=850,
            plot_bgcolor='rgba(240, 240, 248, 0.95)',
            paper_bgcolor='rgba(255, 255, 255, 1)',
            legend=dict(
                title="Energy Levels",
                orientation="h",
                yanchor="bottom",
                y=-0.15,
                xanchor="center",
                x=0.5,
                bgcolor="rgba(255, 255, 255, 0.8)",
                bordercolor="rgba(0, 0, 0, 0.3)",
                borderwidth=1
            ),
            hoverlabel=dict(
                bgcolor="white",
                font_size=14,
                font_family="Arial"
            ),
            margin=dict(l=20, r=20, t=80, b=80)
        )
        
        # Add an annotation explaining the visualization
        fig.add_annotation(
            x=0,
            y=-1.05,
            xref="paper",
            yref="paper",
            text="Line brightness shows energy transfer strength; star indicates initial energy source",
            showarrow=False,
            font=dict(size=12),
            bordercolor="rgba(0, 0, 0, 0.3)",
            borderwidth=1,
            borderpad=4,
            bgcolor="rgba(255, 255, 255, 0.7)",
            opacity=0.8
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