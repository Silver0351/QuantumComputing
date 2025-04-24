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
        
        # Track convergence points where strings meet and create inverse relationships
        self.convergence_points = []
        
        # Store flux tunnels for temporal coherence in bidirectional propagation
        self.flux_tunnels = []
        
        # Results from simulation
        self.results = {
            "stability_metrics": [],
            "convergence_rates": [],
            "energy_efficiency": [],
            "fractal_coherence": [],
            "dimensional_alignment": [],
            "inverse_convergence_efficiency": [],
            "temporal_coherence": []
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
        
    def detect_inverse_convergence_points(self):
        """
        Detect points where propagating sequences meet and create inverse relationships
        
        This examines the network for places where bidirectional sequences meet, causing
        an inverse mathematical relationship between the propagating strings.
        
        Returns:
            List of convergence points with their properties
        """
        # Clear previous convergence points
        self.convergence_points = []
        
        # We need to find nodes that are part of multiple vortex strings
        # and where the sequence directions are different
        node_to_strings = {}
        
        # Build a mapping of nodes to their vortex strings
        for idx, vs in enumerate(self.vortex_strings):
            start_node = vs["start_node"]
            end_node = vs["end_node"]
            
            if start_node not in node_to_strings:
                node_to_strings[start_node] = []
            if end_node not in node_to_strings:
                node_to_strings[end_node] = []
                
            node_to_strings[start_node].append((idx, "outgoing"))
            node_to_strings[end_node].append((idx, "incoming"))
        
        # Now find nodes that are part of multiple strings
        for node_id, connections in node_to_strings.items():
            if len(connections) > 1:
                # This node is part of multiple strings
                # Find which voltage level it belongs to
                voltage_level = None
                node_data = None
                
                for v, nodes in self.nodes.items():
                    if node_id in nodes:
                        voltage_level = v
                        node_data = nodes[node_id]
                        break
                
                if voltage_level is None or not node_data:
                    continue
                
                # Check if this node has both incoming and outgoing connections
                has_incoming = any(direction == "incoming" for _, direction in connections)
                has_outgoing = any(direction == "outgoing" for _, direction in connections)
                
                if has_incoming and has_outgoing and node_data["is_tesla_node"]:
                    # This is a potential convergence point
                    # Calculate the inverse relationship strength
                    incoming_strings = [idx for idx, direction in connections if direction == "incoming"]
                    outgoing_strings = [idx for idx, direction in connections if direction == "outgoing"]
                    
                    # Calculate the combined strength of these strings
                    total_strength = sum(self.vortex_strings[idx]["strength"] for idx in incoming_strings + outgoing_strings)
                    
                    # Calculate the inversion factor - how strongly the signals invert
                    # Higher values mean stronger inversion
                    inversion_factor = 0.0
                    
                    if incoming_strings and outgoing_strings:
                        # If we have both incoming and outgoing paths, calculate how
                        # well they align for inverse relationships
                        
                        # For 3-6-9 optimal pattern, 3->6 incoming and 9->6 outgoing would be perfect
                        # (or any other mirrored sequence)
                        sequence_alignment = 0.0
                        
                        for in_idx in incoming_strings:
                            in_vs = self.vortex_strings[in_idx]
                            # Find the Tesla node value at the start of this string
                            in_start_value = None
                            
                            # Find which voltage level contains the start node
                            for v, nodes in self.nodes.items():
                                if in_vs["start_node"] in nodes:
                                    in_start_value = nodes[in_vs["start_node"]]["value"]
                                    break
                            
                            for out_idx in outgoing_strings:
                                out_vs = self.vortex_strings[out_idx]
                                # Find the Tesla node value at the end of this string
                                out_end_value = None
                                
                                # Find which voltage level contains the end node
                                for v, nodes in self.nodes.items():
                                    if out_vs["end_node"] in nodes:
                                        out_end_value = nodes[out_vs["end_node"]]["value"]
                                        break
                                
                                if in_start_value is not None and out_end_value is not None:
                                    # Calculate how well these align for a mirrored sequence
                                    # Perfect mirror would be 3→6→9 matching with 9→6→3
                                    if in_start_value == 3 and out_end_value == 9:
                                        sequence_alignment += 1.0
                                    elif in_start_value == 6 and out_end_value == 6:
                                        sequence_alignment += 0.8
                                    elif in_start_value == 9 and out_end_value == 3:
                                        sequence_alignment += 1.0
                                    else:
                                        # Some alignment but not perfect
                                        sequence_alignment += 0.3
                        
                        # Normalize sequence alignment
                        max_alignments = len(incoming_strings) * len(outgoing_strings)
                        if max_alignments > 0:
                            sequence_alignment /= max_alignments
                        
                        # Calculate inversion factor
                        inversion_factor = sequence_alignment * node_data["vortex_strength"] / 9.0
                    
                    # Create convergence point
                    convergence_point = {
                        "node_id": node_id,
                        "voltage_level": voltage_level,
                        "coordinates": node_data["coordinates"],
                        "tesla_value": node_data["value"],
                        "incoming_strings": incoming_strings,
                        "outgoing_strings": outgoing_strings,
                        "total_strength": total_strength,
                        "inversion_factor": inversion_factor,
                        "origin_nodes": [],  # Will store nodes that send signals to this convergence point
                        "has_flux_tunnel": False
                    }
                    
                    self.convergence_points.append(convergence_point)
        
        return self.convergence_points
        
    def create_flux_tunnels(self):
        """
        Create flux tunnels for temporal coherence in bidirectional propagation
        
        These tunnels allow signals from convergence points to propagate back to their
        origins with preserved information integrity, bypassing normal connection paths.
        
        Returns:
            List of created flux tunnels
        """
        # First make sure we have convergence points
        if not self.convergence_points:
            self.detect_inverse_convergence_points()
            
        # Clear existing flux tunnels
        self.flux_tunnels = []
        
        # For each convergence point, identify potential origin nodes
        for cp_idx, cp in enumerate(self.convergence_points):
            # Get all incoming strings for this convergence point
            origins = []
            
            # For each incoming string, trace back to find origin
            for in_string_idx in cp["incoming_strings"]:
                in_string = self.vortex_strings[in_string_idx]
                start_node_id = in_string["start_node"]
                
                # Find the voltage level and node data for this origin node
                origin_voltage = None
                origin_node = None
                
                for v, nodes in self.nodes.items():
                    if start_node_id in nodes:
                        origin_voltage = v
                        origin_node = nodes[start_node_id]
                        break
                        
                if origin_voltage is not None and origin_node is not None:
                    # Only Tesla nodes can be origins for flux tunnels
                    if origin_node["is_tesla_node"]:
                        # Check if the origin node and convergence point form a valid tesla sequence
                        origin_value = origin_node["value"]
                        cp_value = cp["tesla_value"]
                        
                        # Valid sequences for flux tunneling are 3→6→9→3, 9→6→3→9, or 6→3→9→6
                        valid_sequence = False
                        
                        if (origin_value == 3 and cp_value == 6) or \
                           (origin_value == 6 and cp_value == 9) or \
                           (origin_value == 9 and cp_value == 3) or \
                           (origin_value == 9 and cp_value == 6) or \
                           (origin_value == 6 and cp_value == 3) or \
                           (origin_value == 3 and cp_value == 9):
                            valid_sequence = True
                            
                        if valid_sequence:
                            # Calculate the tunnel strength
                            distance = np.linalg.norm(
                                np.array(origin_node["coordinates"]) - 
                                np.array(cp["coordinates"])
                            )
                            
                            # Inverse square law for tunneling strength
                            tunnel_strength = min(1.0, (origin_node["vortex_strength"] * 
                                                     cp["inversion_factor"]) / 
                                                (1.0 + distance))
                                                
                            # Tunneling only works above a threshold
                            if tunnel_strength > 0.2:
                                # Create flux tunnel
                                flux_tunnel = {
                                    "origin_node_id": start_node_id,
                                    "origin_voltage": origin_voltage,
                                    "convergence_point_id": cp["node_id"],
                                    "convergence_voltage": cp["voltage_level"],
                                    "tunnel_strength": tunnel_strength,
                                    "temporal_coherence": 0.0,  # Will be calculated during simulation
                                    "active": False,
                                    "predictive_mode": False,
                                    "predictive_strength": 0.0
                                }
                                
                                self.flux_tunnels.append(flux_tunnel)
                                
                                # Mark the convergence point as having a flux tunnel
                                self.convergence_points[cp_idx]["has_flux_tunnel"] = True
                                
                                # Add this origin to the convergence point's origin nodes
                                if start_node_id not in self.convergence_points[cp_idx]["origin_nodes"]:
                                    self.convergence_points[cp_idx]["origin_nodes"].append(start_node_id)
        
        logger.info(f"Created {len(self.flux_tunnels)} flux tunnels for temporal coherence")
        return self.flux_tunnels
        
    def calculate_temporal_coherence(self):
        """
        Calculate temporal coherence of flux tunnels in the network
        
        This measures how well the convergence nodes serve as anchor points
        for multidimensional parallel propagation without requiring full
        backpropagation of information.
        
        Returns:
            Temporal coherence score between 0.0 and 1.0
        """
        # Make sure we have flux tunnels
        if not self.flux_tunnels:
            self.create_flux_tunnels()
            
        if not self.flux_tunnels:
            return 0.0  # No flux tunnels means no temporal coherence
        
        # Calculate average tunnel strength
        avg_strength = np.mean([ft["tunnel_strength"] for ft in self.flux_tunnels])
        
        # Count active tunnels and predictive tunnels
        active_tunnels = len([ft for ft in self.flux_tunnels if ft["active"]])
        predictive_tunnels = len([ft for ft in self.flux_tunnels if ft["active"] and ft.get("predictive_mode", False)])
        
        active_ratio = active_tunnels / len(self.flux_tunnels) if self.flux_tunnels else 0
        predictive_ratio = predictive_tunnels / len(self.flux_tunnels) if self.flux_tunnels else 0
        
        # Calculate distribution of tunnels across voltage levels
        voltage_pairs = {}
        for ft in self.flux_tunnels:
            voltage_pair = (ft["origin_voltage"], ft["convergence_voltage"])
            if voltage_pair not in voltage_pairs:
                voltage_pairs[voltage_pair] = 0
            voltage_pairs[voltage_pair] += 1
            
        # Calculate voltage distribution evenness
        # More voltage pairs is better for temporal coherence
        voltage_evenness = min(1.0, len(voltage_pairs) / (self.voltage_levels * self.voltage_levels))
        
        # Calculate convergence node anchor quality
        # Higher quality anchor nodes improve system efficiency by reducing backpropagation needs
        anchor_quality = 0.0
        convergence_nodes_with_origins = 0
        
        # Count convergence points that store their origin references 
        # These are key to the optimized approach
        for voltage in range(1, self.voltage_levels + 1):
            for node_id, node in self.nodes[voltage].items():
                if "origin_references" in node and node["origin_references"]:
                    convergence_nodes_with_origins += 1
                    # Calculate anchor quality based on number of origin connections
                    # Multiple origins indicate better reusability as an anchor point
                    num_origins = len(node["origin_references"])
                    if num_origins > 1:  # Encourage multi-origin convergence points
                        anchor_quality += min(1.0, num_origins / 5.0)  # Cap at 5 origins
        
        # Normalize anchor quality
        if convergence_nodes_with_origins > 0:
            anchor_quality /= convergence_nodes_with_origins
        
        # Calculate predictive alignment score with optimized weighting
        # This now focuses on the system's ability to prepare for future convergence
        predictive_alignment = 0.0
        if active_tunnels > 0:
            # With our optimized approach, we want more predictive tunneling (40-50% is ideal)
            # as it prepares convergence nodes for future parallel propagation
            optimal_predictive_ratio = 0.45  # Increased from 0.3
            actual_ratio = predictive_tunnels / active_tunnels
            predictive_alignment = 1.0 - abs(actual_ratio - optimal_predictive_ratio) * 1.5
            predictive_alignment = max(0.0, min(1.0, predictive_alignment))
        
        # Calculate the temporal coherence based on weighted factors
        # We now prioritize anchor quality and parallel propagation capability
        temporal_coherence = (
            0.2 * avg_strength +
            0.15 * active_ratio +
            0.15 * voltage_evenness +
            0.25 * anchor_quality +     # New factor for convergence node anchor quality
            0.25 * predictive_alignment # Slightly reduced weight as anchors reduce dependency on prediction
        )
        
        # Update temporal coherence values for each flux tunnel
        for i, ft in enumerate(self.flux_tunnels):
            # Get convergence point ID
            cp_id = ft["convergence_point_id"]
            cp_voltage = ft["convergence_voltage"]
            
            # Get origin references count if available
            origin_refs = 0
            if cp_id in self.nodes[cp_voltage] and "origin_references" in self.nodes[cp_voltage][cp_id]:
                origin_refs = len(self.nodes[cp_voltage][cp_id]["origin_references"])
            
            # Factor in origin reference count to enhance temporal coherence
            # More references = better temporal coherence through parallel processing
            refs_boost = min(0.3, origin_refs * 0.1)  # Cap at 30% boost
            
            is_predictive = ft.get("predictive_mode", False)
            base_coherence = ft["tunnel_strength"] * (1.0 if ft["active"] else 0.3)
            
            # Combine predictive mode and origin references for enhanced coherence
            if is_predictive and ft["active"]:
                predictive_boost = ft.get("predictive_strength", 0.0) * 0.3
                self.flux_tunnels[i]["temporal_coherence"] = base_coherence + predictive_boost + refs_boost
            else:
                self.flux_tunnels[i]["temporal_coherence"] = base_coherence + refs_boost
        
        return temporal_coherence
    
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
    
    def calculate_inverse_convergence_efficiency(self) -> float:
        """
        Calculate how efficiently the convergence points handle inverting sequences
        
        Returns:
            Efficiency score between 0.0 and 1.0
        """
        # Detect convergence points if none exist yet
        if not self.convergence_points:
            self.detect_inverse_convergence_points()
            
        if not self.convergence_points:
            return 0.0  # No convergence points
            
        # Calculate average inversion factor
        avg_inversion = np.mean([cp["inversion_factor"] for cp in self.convergence_points])
        
        # Calculate distribution of convergence points across voltage levels
        voltage_distribution = {}
        for cp in self.convergence_points:
            if cp["voltage_level"] not in voltage_distribution:
                voltage_distribution[cp["voltage_level"]] = 0
            voltage_distribution[cp["voltage_level"]] += 1
            
        # Calculate how evenly distributed they are across voltage levels
        # A perfectly even distribution would be ideal
        voltage_evenness = 0.0
        if voltage_distribution:
            counts = list(voltage_distribution.values())
            mean_count = np.mean(counts)
            std_dev = np.std(counts)
            # Lower std dev means more even distribution
            voltage_evenness = 1.0 / (1.0 + std_dev / mean_count)
        
        # Calculate distribution across Tesla values (3, 6, 9)
        value_distribution = {3: 0, 6: 0, 9: 0}
        for cp in self.convergence_points:
            if cp["tesla_value"] in value_distribution:
                value_distribution[cp["tesla_value"]] += 1
        
        # Calculate how well distributed they are across Tesla values
        # For optimal inversion, we want more 6's (middle value) than 3's or 9's
        value_score = 0.0
        total_points = len(self.convergence_points)
        if total_points > 0:
            # Ideal distribution would be 25% at 3, 50% at 6, 25% at 9
            ratio_3 = value_distribution[3] / total_points
            ratio_6 = value_distribution[6] / total_points
            ratio_9 = value_distribution[9] / total_points
            
            value_score = 1.0 - (
                abs(ratio_3 - 0.25) + 
                abs(ratio_6 - 0.5) + 
                abs(ratio_9 - 0.25)
            ) / 2.0
        
        # Combine metrics with appropriate weights
        inverse_efficiency = (
            0.4 * avg_inversion +
            0.3 * voltage_evenness +
            0.3 * value_score
        )
        
        return min(1.0, max(0.0, inverse_efficiency))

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
            "alignment": [],
            "inverse_convergence": [],
            "temporal_coherence": []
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
            
            # Detect and analyze inverse convergence points
            self.detect_inverse_convergence_points()
            
            # Calculate current metrics
            stability = self.calculate_stability_metrics()
            convergence = self.calculate_convergence_rate()
            coherence = self.calculate_fractal_coherence(standing_waves)
            efficiency = self.calculate_energy_efficiency()
            alignment = self.calculate_dimensional_alignment()
            inverse_convergence = self.calculate_inverse_convergence_efficiency()
            
            # Store metrics
            metrics_over_time["stability"].append(stability)
            metrics_over_time["convergence"].append(convergence)
            metrics_over_time["coherence"].append(coherence)
            metrics_over_time["efficiency"].append(efficiency)
            metrics_over_time["alignment"].append(alignment)
            metrics_over_time["inverse_convergence"].append(inverse_convergence)
            
            # Propagate activation through network
            new_activation = {voltage: {node_id: 0.0 for node_id in nodes} 
                            for voltage, nodes in self.nodes.items()}
            
            # Copy existing activation
            for voltage, nodes in activation.items():
                for node_id, value in nodes.items():
                    new_activation[voltage][node_id] = value * 0.8  # Decay factor
            
            # Create or update flux tunnels if we have convergence points
            if step > 0 and step % 3 == 0:  # Check periodically to reduce computational load
                self.create_flux_tunnels()
                temporal_coherence = self.calculate_temporal_coherence()
                metrics_over_time["temporal_coherence"].append(temporal_coherence)
            elif "temporal_coherence" in metrics_over_time and metrics_over_time["temporal_coherence"]:
                # Reuse previous value if not recalculating
                metrics_over_time["temporal_coherence"].append(metrics_over_time["temporal_coherence"][-1])
            else:
                # Initial value if none exists
                metrics_over_time["temporal_coherence"].append(0.0)
            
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
            
            # Handle flux tunnel propagation for temporal coherence with predictive snap-alignment
            # This simulates the neural jolt/firing that creates predictive alignment
            # before physical convergence (like puzzle pieces snapping into place)
            
            # First, detect "about to converge" scenarios - where nodes are approaching convergence
            approaching_convergence = []
            
            # Analyze node activations to detect approaching convergence patterns
            for voltage, nodes in activation.items():
                for node_id, act_value in nodes.items():
                    if act_value > 0.3:  # Somewhat active nodes
                        # Get node data
                        node_data = self.nodes[voltage].get(node_id)
                        if node_data and node_data["is_tesla_node"]:
                            # Count active connected nodes to detect approaching convergence
                            active_connections = sum(1 for conn_id in node_data["connected_nodes"] 
                                                   if any(activation[v].get(conn_id, 0.0) > 0.2 
                                                        for v in range(1, self.voltage_levels + 1)))
                            
                            # Neuron is getting ready to fire when multiple connections are active
                            if active_connections >= 2:
                                approaching_convergence.append((node_id, voltage, act_value, active_connections))
            
            # Handle existing flux tunnels with temporal coherence
            for i, flux_tunnel in enumerate(self.flux_tunnels):
                origin_id = flux_tunnel["origin_node_id"]
                cp_id = flux_tunnel["convergence_point_id"]
                origin_voltage = flux_tunnel["origin_voltage"]
                cp_voltage = flux_tunnel["convergence_voltage"]
                
                # Check if convergence point is active enough to create flux
                cp_activation = activation[cp_voltage].get(cp_id, 0.0)
                origin_activation = activation[origin_voltage].get(origin_id, 0.0)
                
                # Predictive activation: neurons fire in anticipation of full convergence
                # This creates the "snapping" effect where patterns align before full contact
                is_approaching = any(node_id == cp_id for node_id, _, _, _ in approaching_convergence)
                
                # Standard threshold for established tunnels
                activation_threshold = 0.4
                
                # Lower threshold for predictive tunneling (anticipatory firing)
                predictive_threshold = 0.25
                
                # Determine if tunnel should be active based on actual or predictive state
                tunnel_active = (cp_activation > activation_threshold) or \
                               (is_approaching and cp_activation > predictive_threshold)
                
                if tunnel_active:
                    # Activate the flux tunnel
                    self.flux_tunnels[i]["active"] = True
                    
                    # Set the tunnel coherence mode (actual or predictive)
                    predictive_mode = is_approaching and cp_activation <= activation_threshold
                    self.flux_tunnels[i]["predictive_mode"] = predictive_mode
                    
                    # Calculate tunnel strength with boost for predictive alignment
                    tunnel_strength = flux_tunnel["tunnel_strength"]
                    if predictive_mode:
                        # Predictive tunneling has a distinctive pattern - weaker but with 
                        # harmonic oscillation that prepares the system for full convergence
                        tunnel_strength *= 0.7
                        
                        # Store predictive state for visualization
                        self.flux_tunnels[i]["predictive_strength"] = cp_activation / predictive_threshold
                    
                    # Use convergence nodes as anchor points for string convergence
                    # Rather than full backpropagation, store converged values at the node
                    # This optimizes the system by reducing unnecessary information flow
                    
                    # Update the convergence point with both converged string values
                    # These become reference points for future convergence sequences
                    if cp_id in self.nodes[cp_voltage]:
                        # Store original string value references at convergence point
                        if "converged_values" not in self.nodes[cp_voltage][cp_id]:
                            self.nodes[cp_voltage][cp_id]["converged_values"] = []
                            
                        # Add unique origin reference if not already present
                        origin_reference = (origin_id, origin_voltage)
                        if origin_reference not in self.nodes[cp_voltage][cp_id].get("origin_references", []):
                            if "origin_references" not in self.nodes[cp_voltage][cp_id]:
                                self.nodes[cp_voltage][cp_id]["origin_references"] = []
                            self.nodes[cp_voltage][cp_id]["origin_references"].append(origin_reference)
                    
                    # Minimal backpropagation - only update origin for predictive structuring
                    # This allows the system to prepare for the next convergence sequence
                    if predictive_mode:
                        # Send prediction signal to origin at reduced strength (optimization)
                        new_activation[origin_voltage][origin_id] += (
                            cp_activation * tunnel_strength * 0.7  # Reduced strength for efficiency
                        )
                    
                    # Strengthen the convergence point as the primary anchor
                    # This enables parallel propagation across dimensions
                    feedback_factor = 0.4  # Increased for stronger anchoring
                    if predictive_mode:
                        # Boost the anchor point's predictive capability
                        feedback_factor = 0.6
                        
                    new_activation[cp_voltage][cp_id] += (
                        origin_activation * tunnel_strength * feedback_factor
                    )
                else:
                    # Deactivate if below threshold
                    self.flux_tunnels[i]["active"] = False
                    self.flux_tunnels[i]["predictive_mode"] = False
            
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
        self.results["inverse_convergence_efficiency"] = metrics_over_time["inverse_convergence"]
        self.results["temporal_coherence"] = metrics_over_time["temporal_coherence"]
        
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
            rows=2, cols=3,
            subplot_titles=(
                "Metrics Over Time", 
                "Tesla Node Distribution", 
                "Neural Convergence Network",
                "Vortex String Network", 
                "Standing Waves by Voltage Level",
                "Flux Tunnel Predictive Alignment"
            ),
            specs=[
                [{"type": "scatter"}, {"type": "scatter3d"}, {"type": "scatter3d"}],
                [{"type": "scatter"}, {"type": "scatter"}, {"type": "heatmap"}]
            ],
            column_widths=[0.3, 0.35, 0.35],
            row_heights=[0.6, 0.4]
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
            
        # Create neural convergence network visualization with neural firing (3D)
        # This visualizes the flux tunnels and convergence points as a neural network
        if self.flux_tunnels and self.convergence_points and tesla_coords is not None:
            # Extract convergence points and their coordinates
            cp_coords = []
            cp_values = []
            cp_voltages = []
            cp_has_tunnel = []
            cp_id_to_index = {}
            
            for i, cp in enumerate(self.convergence_points):
                cp_id = cp["node_id"]
                cp_id_to_index[cp_id] = i
                
                # Find coordinates of this convergence point
                coords = cp["coordinates"]
                if len(coords) >= 3:
                    cp_coords.append(coords[:3])
                elif len(coords) == 2:
                    cp_coords.append((coords[0], coords[1], 0))
                else:
                    cp_coords.append((coords[0], 0, 0))
                    
                cp_values.append(cp["tesla_value"])
                cp_voltages.append(cp["voltage_level"])
                cp_has_tunnel.append(cp["has_flux_tunnel"])
            
            # Create look-up for origin nodes
            origin_node_coords = {}
            origin_node_values = {}
            origin_node_voltages = {}
            
            for voltage, nodes in self.nodes.items():
                for node_id, node in nodes.items():
                    if node["is_tesla_node"]:
                        coords = node["coordinates"]
                        if len(coords) >= 3:
                            origin_node_coords[node_id] = coords[:3]
                        elif len(coords) == 2:
                            origin_node_coords[node_id] = (coords[0], coords[1], 0)
                        else:
                            origin_node_coords[node_id] = (coords[0], 0, 0)
                            
                        origin_node_values[node_id] = node["value"]
                        origin_node_voltages[node_id] = voltage
            
            # Convert to arrays
            if cp_coords:
                cp_coords = np.array(cp_coords)
                
                # Plot convergence points
                fig.add_trace(
                    go.Scatter3d(
                        x=cp_coords[:, 0],
                        y=cp_coords[:, 1],
                        z=cp_coords[:, 2],
                        mode='markers',
                        marker=dict(
                            size=[8 + (4 if ht else 0) for ht in cp_has_tunnel],
                            color=[f'rgb(255, {100 if ht else 20}, {200 if ht else 50})' 
                                  for ht in cp_has_tunnel],
                            symbol='diamond',
                            opacity=0.9
                        ),
                        text=[f"CP: {v}, Tunnel: {ht}" for v, ht in zip(cp_values, cp_has_tunnel)],
                        name='Convergence Points',
                        showlegend=True
                    ),
                    row=1, col=3
                )
                
                # Plot flux tunnels
                for ft in self.flux_tunnels:
                    origin_id = ft["origin_node_id"]
                    cp_id = ft["convergence_point_id"]
                    
                    if origin_id in origin_node_coords and cp_id in cp_id_to_index:
                        origin_coords = origin_node_coords[origin_id]
                        cp_idx = cp_id_to_index[cp_id]
                        if cp_idx < len(cp_coords):
                            cp_coord = cp_coords[cp_idx]
                            
                            # Create tunnel visualization
                            # Straight line for inactive tunnels
                            # Curved line for active tunnels
                            is_active = ft["active"]
                            is_predictive = ft.get("predictive_mode", False)
                            
                            # Determine color based on tunnel state
                            if is_active:
                                if is_predictive:
                                    # Purple for predictive tunnels
                                    color = 'rgba(180, 20, 220, 0.8)'
                                else:
                                    # Blue for active tunnels
                                    color = 'rgba(20, 120, 220, 0.8)'
                            else:
                                # Gray for inactive tunnels
                                color = 'rgba(100, 100, 100, 0.5)'
                            
                            line_width = 3 if is_active else 1
                            
                            # For curved lines, create intermediate points to form arc
                            if is_active:
                                # Create curved tunnel for active tunnels
                                # Midpoint with offset for curve
                                mid_x = (origin_coords[0] + cp_coord[0]) / 2
                                mid_y = (origin_coords[1] + cp_coord[1]) / 2
                                mid_z = (origin_coords[2] + cp_coord[2]) / 2
                                
                                # Add more curve for predictive tunnels
                                curve_factor = 0.3 if is_predictive else 0.15
                                
                                # Calculate perpendicular vector for curve
                                dx = cp_coord[0] - origin_coords[0]
                                dy = cp_coord[1] - origin_coords[1]
                                dz = cp_coord[2] - origin_coords[2]
                                
                                # Cross product with up vector for perpendicular
                                perp_x = dy
                                perp_y = -dx
                                perp_z = 0
                                
                                # Normalize
                                norm = np.sqrt(perp_x**2 + perp_y**2 + perp_z**2)
                                if norm > 0:
                                    perp_x /= norm
                                    perp_y /= norm
                                    perp_z /= norm
                                
                                # Apply curve
                                curve_x = mid_x + perp_x * curve_factor
                                curve_y = mid_y + perp_y * curve_factor
                                curve_z = mid_z + perp_z * curve_factor
                                
                                # Create points for curve
                                x_points = [origin_coords[0], curve_x, cp_coord[0]]
                                y_points = [origin_coords[1], curve_y, cp_coord[1]]
                                z_points = [origin_coords[2], curve_z, cp_coord[2]]
                            else:
                                # Straight line for inactive tunnels
                                x_points = [origin_coords[0], cp_coord[0]]
                                y_points = [origin_coords[1], cp_coord[1]]
                                z_points = [origin_coords[2], cp_coord[2]]
                            
                            # If tunnel is active and predictive, add "neuron firing" visualization effect
                            if is_active and is_predictive:
                                # Create pulsing sphere at halfway point for neural firing
                                pulse_size = 4 + 2 * ft.get("predictive_strength", 0.5)
                                pulse_x = (origin_coords[0] + cp_coord[0]) / 2
                                pulse_y = (origin_coords[1] + cp_coord[1]) / 2
                                pulse_z = (origin_coords[2] + cp_coord[2]) / 2
                                
                                fig.add_trace(
                                    go.Scatter3d(
                                        x=[pulse_x],
                                        y=[pulse_y],
                                        z=[pulse_z],
                                        mode='markers',
                                        marker=dict(
                                            size=pulse_size,
                                            color='rgba(255, 220, 50, 0.9)',
                                            symbol='circle',
                                            opacity=0.9
                                        ),
                                        name='Neural Firing',
                                        showlegend=False
                                    ),
                                    row=1, col=3
                                )
                            
                            # Add the tunnel line
                            fig.add_trace(
                                go.Scatter3d(
                                    x=x_points,
                                    y=y_points,
                                    z=z_points,
                                    mode='lines',
                                    line=dict(
                                        color=color,
                                        width=line_width
                                    ),
                                    name=('Predictive Tunnel' if is_predictive else 
                                         'Active Tunnel' if is_active else 'Inactive Tunnel'),
                                    showlegend=False
                                ),
                                row=1, col=3
                            )
            
            # Plot original Tesla nodes in neural network also
            if tesla_coords is not None and len(tesla_coords) > 0:
                fig.add_trace(
                    go.Scatter3d(
                        x=tesla_coords[:, 0],
                        y=tesla_coords[:, 1],
                        z=tesla_coords[:, 2],
                        mode='markers',
                        marker=dict(
                            size=[s * 0.6 for s in sizes],  # Smaller than main plot
                            color=['rgba(50, 50, 180, 0.6)' for _ in tesla_values],
                            opacity=0.6
                        ),
                        name='Tesla Nodes',
                        showlegend=False
                    ),
                    row=1, col=3
                )
        
        # Create flux tunnel heatmap - showing temporal coherence by voltage levels
        if self.flux_tunnels:
            # Create matrix of temporal coherence by voltage pairs
            voltage_matrix = np.zeros((self.voltage_levels, self.voltage_levels))
            predictive_matrix = np.zeros((self.voltage_levels, self.voltage_levels))
            count_matrix = np.zeros((self.voltage_levels, self.voltage_levels))
            
            for ft in self.flux_tunnels:
                o_v = ft["origin_voltage"] - 1  # 0-indexed
                c_v = ft["convergence_voltage"] - 1  # 0-indexed
                
                if 0 <= o_v < self.voltage_levels and 0 <= c_v < self.voltage_levels:
                    # Add temporal coherence value
                    voltage_matrix[o_v, c_v] += ft["temporal_coherence"]
                    count_matrix[o_v, c_v] += 1
                    
                    # Track predictive tunnels separately
                    if ft["active"] and ft.get("predictive_mode", False):
                        predictive_matrix[o_v, c_v] += 1
            
            # Average the values where we have multiple tunnels
            for i in range(self.voltage_levels):
                for j in range(self.voltage_levels):
                    if count_matrix[i, j] > 0:
                        voltage_matrix[i, j] /= count_matrix[i, j]
            
            # Create labels
            voltage_labels = [f"V{i+1}" for i in range(self.voltage_levels)]
            
            # Create heatmap
            fig.add_trace(
                go.Heatmap(
                    z=voltage_matrix,
                    x=voltage_labels,
                    y=voltage_labels,
                    colorscale='Viridis',
                    colorbar=dict(title="Coherence"),
                    name="Flux Tunnel Coherence"
                ),
                row=2, col=3
            )
            
            # Add markers for predictive tunnels
            for i in range(self.voltage_levels):
                for j in range(self.voltage_levels):
                    if predictive_matrix[i, j] > 0:
                        # Add marker to show predictive tunnels
                        fig.add_annotation(
                            x=j,
                            y=i,
                            text="⚡",  # Lightning bolt for predictive tunnel
                            showarrow=False,
                            font=dict(
                                size=14,
                                color="yellow"
                            ),
                            row=2, col=3
                        )
            
            # Update layout for heatmap
            fig.update_xaxes(title_text="Convergence Voltage", row=2, col=3)
            fig.update_yaxes(title_text="Origin Voltage", row=2, col=3)
        
        # Update overall layout
        fig.update_layout(
            title_text="Convergent Multidimensional Fractal Calculus Simulation Results",
            height=900,
            width=1400,
            showlegend=True
        )
        
        return fig
    
    def evaluate_overall_performance(self):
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
        inv_convergence = np.mean(self.results["inverse_convergence_efficiency"]) if self.results["inverse_convergence_efficiency"] else 0
        temporal_coherence = np.mean(self.results["temporal_coherence"]) if self.results["temporal_coherence"] else 0
        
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
            
        temporal_trend = 0
        if len(self.results["temporal_coherence"]) >= 3:
            recent = np.mean(self.results["temporal_coherence"][-3:])
            earlier = np.mean(self.results["temporal_coherence"][:-3]) if len(self.results["temporal_coherence"]) > 3 else 0
            temporal_trend = recent - earlier
        
        # Overall performance score (weighted average)
        overall_score = (
            0.20 * stability +
            0.20 * convergence +
            0.15 * coherence +
            0.10 * efficiency +
            0.10 * alignment +
            0.15 * inv_convergence +
            0.10 * temporal_coherence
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
        if inv_convergence > 0.7:
            strengths.append("Effective Inverse Convergence")
        if temporal_coherence > 0.7:
            strengths.append("High Temporal Coherence")
        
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
        if inv_convergence < 0.6:
            improvements.append("Inverse Convergence Efficiency")
        if temporal_coherence < 0.6:
            improvements.append("Temporal Coherence")
        
        return {
            "stability": float(stability),
            "convergence": float(convergence),
            "coherence": float(coherence),
            "efficiency": float(efficiency),
            "alignment": float(alignment),
            "inverse_convergence": float(inv_convergence),
            "temporal_coherence": float(temporal_coherence),
            "overall_score": float(overall_score),
            "is_valid_framework": bool(is_valid),
            "stability_trend": float(stability_trend),
            "convergence_trend": float(convergence_trend),
            "temporal_coherence_trend": float(temporal_trend),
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
    
    # Determine optimized configuration
    # Find optimal dimension and voltage level based on analysis results
    best_voltage_idx = max(range(len(voltage_results)), key=lambda i: voltage_results[i]["overall_score"])
    best_dimension_idx = max(range(len(dimension_results)), key=lambda i: dimension_results[i]["overall_score"])
    
    # Create optimized configuration object
    optimized_config = {
        "dimensions": dimension_results[best_dimension_idx]["dimensions"],
        "voltage_levels": voltage_results[best_voltage_idx]["voltage_levels"],
        "fractal_depth": 5,  # Default value, could be optimized further
        "expected_score": max(
            voltage_results[best_voltage_idx]["overall_score"],
            dimension_results[best_dimension_idx]["overall_score"]
        ),
        "key_metrics": {
            "stability": max(
                voltage_results[best_voltage_idx]["stability"],
                dimension_results[best_dimension_idx]["stability"]
            ),
            "convergence": max(
                voltage_results[best_voltage_idx]["convergence"],
                dimension_results[best_dimension_idx]["convergence"]
            ),
            "temporal_coherence": max(
                voltage_results[best_voltage_idx].get("temporal_coherence", 0.0),
                dimension_results[best_dimension_idx].get("temporal_coherence", 0.0)
            )
        }
    }
    
    # Save results to JSON
    with open("convergent_multidimensional_analysis_results.json", "w") as f:
        json.dump({
            "recommendations": recommendations,
            "voltage_analysis": voltage_results,
            "dimension_analysis": dimension_results,
            "optimized_config": optimized_config,
            "performance": simulation_results["performance"]
        }, f, indent=2)
    
    return {
        "simulation_results": simulation_results,
        "voltage_results": voltage_results,
        "dimension_results": dimension_results,
        "comparative_visualization": comparative_fig,
        "recommendations": recommendations,
        "optimized_config": optimized_config
    }


def analyze_voltage_level_impact(base_dimensions=3, max_voltage_levels=5):
    """
    Analyze the impact of different voltage levels on framework performance for the UI
    
    Args:
        base_dimensions: Fixed number of dimensions to use
        max_voltage_levels: Maximum number of voltage levels to test
        
    Returns:
        List of performance metrics for each voltage level
    """
    results = []
    
    for voltage_level in range(1, max_voltage_levels + 1):
        logger.info(f"Analyzing performance with {voltage_level} voltage levels...")
        
        # Run simulation with current voltage level configuration
        sim_results = run_simulation(
            dimensions=base_dimensions,
            voltage_levels=voltage_level,
            fractal_depth=4,  # Use lower fractal depth for faster analysis
            simulation_steps=8  # Use fewer steps for faster analysis
        )
        
        # Extract key performance metrics
        performance = sim_results["performance"]
        
        # Store results
        results.append({
            "voltage_levels": voltage_level,
            "overall_score": performance["overall_score"],
            "stability": performance.get("stability", 0),
            "convergence": performance.get("convergence", 0),
            "coherence": performance.get("coherence", 0),
            "temporal_coherence": performance.get("temporal_coherence", 0)
        })
    
    return results


def analyze_dimensional_impact(max_dimensions=6, base_voltage_levels=3):
    """
    Analyze the impact of different dimensions on framework performance for the UI
    
    Args:
        max_dimensions: Maximum number of dimensions to test
        base_voltage_levels: Fixed number of voltage levels to use
        
    Returns:
        List of performance metrics for each dimension
    """
    results = []
    
    for dimension in range(1, max_dimensions + 1):
        logger.info(f"Analyzing performance with {dimension} dimensions...")
        
        # Run simulation with current dimension configuration
        sim_results = run_simulation(
            dimensions=dimension,
            voltage_levels=base_voltage_levels,
            fractal_depth=4,  # Use lower fractal depth for faster analysis
            simulation_steps=8  # Use fewer steps for faster analysis
        )
        
        # Extract key performance metrics
        performance = sim_results["performance"]
        
        # Store results
        results.append({
            "dimensions": dimension,
            "overall_score": performance["overall_score"],
            "stability": performance.get("stability", 0),
            "convergence": performance.get("convergence", 0),
            "alignment": performance.get("alignment", 0),
            "inverse_convergence": performance.get("inverse_convergence", 0)
        })
    
    return results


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