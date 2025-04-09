"""
Resistance Flow Simulation Analysis Module

This module provides the simulation framework for analyzing resistance flow in 
quantum harmonic systems, exploring different configurations to identify optimal 
node schemas and flow patterns. This is for internal testing only and won't be 
exposed to users in the final implementation.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import networkx as nx
from scipy import signal, integrate
import math
from scipy.integrate import solve_ivp
from scipy.stats import pearsonr
from scipy.spatial.distance import pdist, squareform
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
import itertools

# Constants
PHI = (1 + np.sqrt(5)) / 2  # Golden ratio
TESLA_VALUES = [3, 6, 9]  # Tesla's key values
BASE_SYSTEMS = [3, 6, 9, 11, 12]  # Key numerical bases
WOW_DIGITAL_ROOTS = [9, 6, 9, 4, 2, 8]  # Digital roots of WOW signal intensity
WOW_FREQ_MHZ = 1420.4556  # Hydrogen line frequency in MHz
WOW_DURATION_SEC = 72  # Signal duration in seconds

# Resistance thresholds
RESISTANCE_THRESHOLD_HIGH = 0.75
RESISTANCE_THRESHOLD_MEDIUM = 0.45
RESISTANCE_THRESHOLD_LOW = 0.20

def digital_root(n):
    """Calculate the digital root of a number"""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

class ConfigurationParameter:
    """Class to represent a configuration parameter with a range of values"""
    
    def __init__(self, name, values, description=""):
        """
        Initialize a configuration parameter
        
        Args:
            name: Parameter name
            values: List of possible values
            description: Parameter description
        """
        self.name = name
        self.values = values
        self.description = description
        
    def __repr__(self):
        return f"Parameter({self.name}, {len(self.values)} values)"

class SystemConfiguration:
    """Class to represent a specific system configuration"""
    
    def __init__(self, param_dict=None):
        """
        Initialize a system configuration
        
        Args:
            param_dict: Dictionary of parameter name -> value
        """
        self.parameters = param_dict if param_dict else {}
        self.metrics = {}
        self.id = None
        
    def set_parameter(self, name, value):
        """Set a parameter value"""
        self.parameters[name] = value
        
    def get_parameter(self, name, default=None):
        """Get a parameter value"""
        return self.parameters.get(name, default)
    
    def set_metric(self, name, value):
        """Set a performance metric"""
        self.metrics[name] = value
        
    def get_metric(self, name, default=None):
        """Get a performance metric"""
        return self.metrics.get(name, default)
    
    def get_overall_score(self):
        """Calculate an overall score based on metrics"""
        # Simple weighted sum of metrics
        if not self.metrics:
            return 0
            
        weights = {
            'high_resistance_reduction': 0.25,
            'average_resistance_reduction': 0.15,
            'flow_efficiency': 0.20,
            'harmonic_coherence': 0.20,
            'channel_separation': 0.20
        }
        
        score = 0
        for metric, weight in weights.items():
            if metric in self.metrics:
                score += self.metrics[metric] * weight
                
        return score
        
    def __repr__(self):
        metrics_str = ", ".join([f"{k}={v:.2f}" for k, v in self.metrics.items()])
        return f"Config(id={self.id}, score={self.get_overall_score():.2f}, {metrics_str})"


class ResistanceFlowSimulator:
    """Main class for simulating flow and resistance in quantum harmonic systems"""
    
    def __init__(self, configuration):
        """
        Initialize the resistance flow simulator with a specific configuration
        
        Args:
            configuration: A SystemConfiguration object
        """
        self.config = configuration
        
        # Set up simulation parameters from configuration
        self.dimensions = self.config.get_parameter('dimensions', 2)
        self.resolution = self.config.get_parameter('resolution', 20)
        
        # Node distribution parameters
        self.node_distribution = self.config.get_parameter('node_distribution', 'tesla_369')
        self.tesla_weight = self.config.get_parameter('tesla_weight', 0.5)
        self.wow_weight = self.config.get_parameter('wow_weight', 0.5)
        self.fibonacci_weight = self.config.get_parameter('fibonacci_weight', 0.0)
        
        # Base transition parameters
        self.base_transition_strategy = self.config.get_parameter('base_transition_strategy', 'direct')
        self.transition_threshold = self.config.get_parameter('transition_threshold', 0.2)
        
        # Flow path parameters
        self.flow_path_algorithm = self.config.get_parameter('flow_path_algorithm', 'harmonic')
        
        # Initialize simulation components
        self.grid = self._initialize_grid()
        self.nodes = self._generate_nodes()
        self.flow_paths = self._calculate_initial_flow_paths()
        self.resistance_map = self._calculate_resistance_map()
    
    def _initialize_grid(self):
        """Initialize the simulation grid based on dimensions"""
        if self.dimensions == 2:
            return np.zeros((self.resolution, self.resolution))
        else:
            return np.zeros((self.resolution, self.resolution, self.resolution))
            
    def _generate_nodes(self):
        """Generate system nodes using various patterns"""
        nodes = []
        
        # Basic nodes based on resolution and dimensions
        if self.dimensions == 2:
            # Create a 2D grid of nodes
            for i in range(self.resolution):
                for j in range(self.resolution):
                    # Apply spacing based on harmonics
                    x = i / (self.resolution - 1)
                    y = j / (self.resolution - 1)
                    
                    # Assign values based on position and node distribution
                    value = self._calculate_node_value(x, y)
                    nodes.append(((x, y), value))
        else:
            # Create a 3D grid of nodes
            for i in range(self.resolution):
                for j in range(self.resolution):
                    for k in range(self.resolution):
                        # Apply spacing based on harmonics
                        x = i / (self.resolution - 1)
                        y = j / (self.resolution - 1)
                        z = k / (self.resolution - 1)
                        
                        # Assign values based on position
                        value = self._calculate_node_value(x, y, z)
                        nodes.append(((x, y, z), value))
        
        # Apply node distribution pattern based on configuration
        if self.node_distribution == 'tesla_369':
            nodes = self._apply_tesla_369_pattern(nodes)
        elif self.node_distribution == 'wow_signal':
            nodes = self._apply_wow_pattern(nodes)
        elif self.node_distribution == 'hybrid':
            # Apply both patterns with configurable weights
            tesla_nodes = self._apply_tesla_369_pattern(nodes)
            wow_nodes = self._apply_wow_pattern(nodes)
            
            # Blend the node values based on weights
            nodes = []
            for i in range(len(tesla_nodes)):
                pos, _ = tesla_nodes[i]
                _, tesla_val = tesla_nodes[i]
                _, wow_val = wow_nodes[i]
                
                # Blend values based on weights
                blended_val = (
                    self.tesla_weight * tesla_val + 
                    self.wow_weight * wow_val
                )
                
                # Normalize if needed
                if self.tesla_weight + self.wow_weight > 0:
                    blended_val /= (self.tesla_weight + self.wow_weight)
                
                nodes.append((pos, blended_val))
        
        # Apply Fibonacci pattern if weight > 0
        if self.fibonacci_weight > 0:
            nodes = self._apply_fibonacci_pattern(nodes, self.fibonacci_weight)
            
        return nodes
    
    def _calculate_node_value(self, x, y, z=None):
        """Calculate the initial value for a node based on position"""
        if z is None:
            # 2D node value calculation
            # Use a combination of harmonic patterns
            val = (np.sin(2 * np.pi * x) + np.sin(2 * np.pi * y)) / 2
            # Add Fibonacci-based pattern
            fib_pattern = (PHI * x) % 1 + (PHI * y) % 1
            return (val + fib_pattern) / 2
        else:
            # 3D node value calculation
            val = (np.sin(2 * np.pi * x) + np.sin(2 * np.pi * y) + np.sin(2 * np.pi * z)) / 3
            # Add Fibonacci-based pattern in 3D
            fib_pattern = (PHI * x) % 1 + (PHI * y) % 1 + (PHI * z) % 1
            return (val + fib_pattern) / 2
    
    def _apply_tesla_369_pattern(self, nodes):
        """Apply Tesla's 369 pattern to node values"""
        # Create a reference to the original nodes
        original_nodes = nodes.copy()
        
        # Calculate distance from center for each node
        modified_nodes = []
        for i, node in enumerate(original_nodes):
            pos, val = node
            
            # Calculate distance from center
            if self.dimensions == 2:
                center = (0.5, 0.5)
                dist = np.sqrt((pos[0] - center[0])**2 + (pos[1] - center[1])**2)
                max_dist = np.sqrt(0.5**2 + 0.5**2)  # Max distance in a unit square from center
            else:
                center = (0.5, 0.5, 0.5)
                dist = np.sqrt((pos[0] - center[0])**2 + (pos[1] - center[1])**2 + (pos[2] - center[2])**2)
                max_dist = np.sqrt(0.5**2 + 0.5**2 + 0.5**2)  # Max distance in a unit cube from center
            
            normalized_dist = dist / max_dist
            
            # Apply Tesla pattern based on distance from center
            if normalized_dist < 0.33:  # Inner third - use 3
                tesla_val = 3
            elif normalized_dist < 0.66:  # Middle third - use 6
                tesla_val = 6
            else:  # Outer third - use 9
                tesla_val = 9
            
            # Calculate new value with Tesla influence
            new_val = (val + tesla_val / 9) / 2  # Normalize Tesla values to [0,1]
            
            # Store modified node
            modified_nodes.append((pos, new_val))
        
        return modified_nodes
    
    def _apply_wow_pattern(self, nodes):
        """Apply WOW signal pattern for optimized resistance reduction"""
        # Create a reference to the original nodes
        original_nodes = nodes.copy()
        
        # Apply the pattern cyclically along pathways
        modified_nodes = []
        
        # For simplicity, we'll apply the pattern radially from the center
        if self.dimensions == 2:
            center = (0.5, 0.5)
        else:
            center = (0.5, 0.5, 0.5)
            
        for i, node in enumerate(original_nodes):
            pos, val = node
            
            # Calculate angle from center
            if self.dimensions == 2:
                dx, dy = pos[0] - center[0], pos[1] - center[1]
                angle = math.atan2(dy, dx)
                # Normalize angle to [0, 2π]
                if angle < 0:
                    angle += 2 * math.pi
            else:
                dx, dy, dz = pos[0] - center[0], pos[1] - center[1], pos[2] - center[2]
                # For 3D, we'll project onto the xy-plane for angle calculation
                angle = math.atan2(dy, dx)
                if angle < 0:
                    angle += 2 * math.pi
            
            # Determine which segment of the 6-part WOW pattern to use
            segment_idx = int((angle / (2 * math.pi)) * len(WOW_DIGITAL_ROOTS))
            segment_idx = min(segment_idx, len(WOW_DIGITAL_ROOTS) - 1)  # Ensure index is in range
            
            # Get the WOW value for this segment
            wow_val = WOW_DIGITAL_ROOTS[segment_idx]
            
            # Normalize to [0,1] range
            normalized_wow = wow_val / 9  # Max digital root is 9
            
            # Blend original value with WOW pattern
            # Use distance from center to determine influence strength
            if self.dimensions == 2:
                dist = np.sqrt((pos[0] - center[0])**2 + (pos[1] - center[1])**2)
                max_dist = np.sqrt(0.5**2 + 0.5**2)  # Max distance in a unit square from center
            else:
                dist = np.sqrt((pos[0] - center[0])**2 + (pos[1] - center[1])**2 + (pos[2] - center[2])**2)
                max_dist = np.sqrt(0.5**2 + 0.5**2 + 0.5**2)  # Max distance in a unit cube from center
            
            # Influence factor: stronger near center, weaker at edges
            influence = 1 - (dist / max_dist)
            
            # Blend values
            new_val = val * (1 - influence) + normalized_wow * influence
            
            # Store modified node
            modified_nodes.append((pos, new_val))
        
        return modified_nodes
    
    def _apply_fibonacci_pattern(self, nodes, weight):
        """Apply a Fibonacci-based pattern with a given weight"""
        original_nodes = nodes.copy()
        modified_nodes = []
        
        for i, node in enumerate(original_nodes):
            pos, val = node
            
            # Generate Fibonacci pattern based on position
            if self.dimensions == 2:
                fib_val = ((PHI * pos[0]) % 1 + (PHI * pos[1]) % 1) / 2
            else:
                fib_val = ((PHI * pos[0]) % 1 + (PHI * pos[1]) % 1 + (PHI * pos[2]) % 1) / 3
            
            # Blend with original value based on weight
            new_val = (1 - weight) * val + weight * fib_val
            
            # Store modified node
            modified_nodes.append((pos, new_val))
        
        return modified_nodes
    
    def _calculate_initial_flow_paths(self):
        """Calculate initial flow paths between nodes based on configured algorithm"""
        # Create a graph representation
        G = nx.Graph()
        
        # Add nodes
        for i, node in enumerate(self.nodes):
            pos, val = node
            G.add_node(i, pos=pos, value=val)
        
        # Connect nodes based on proximity
        for i, node1 in enumerate(self.nodes):
            pos1, _ = node1
            for j, node2 in enumerate(self.nodes):
                if i >= j:  # Skip self-connections and avoid duplicates
                    continue
                
                pos2, _ = node2
                
                # Calculate Euclidean distance
                if self.dimensions == 2:
                    dist = np.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)
                else:
                    dist = np.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2 + (pos1[2] - pos2[2])**2)
                
                # Connect if within threshold (adjust for density)
                proximity_threshold = 0.15  # Nodes within ~15% of the grid size are connected
                if dist < proximity_threshold:
                    G.add_edge(i, j, weight=dist)
        
        # Different flow path calculation strategies
        if self.flow_path_algorithm == 'shortest':
            # Use shortest paths
            paths = self._calculate_shortest_paths(G)
        elif self.flow_path_algorithm == 'harmonic':
            # Use harmonically weighted paths
            paths = self._calculate_harmonic_paths(G)
        elif self.flow_path_algorithm == 'multi_channel':
            # Use multi-channel paths
            paths = self._calculate_multi_channel_paths(G)
        else:
            # Default to shortest paths
            paths = self._calculate_shortest_paths(G)
        
        return {'graph': G, 'paths': paths}
    
    def _calculate_shortest_paths(self, G):
        """Calculate shortest paths between key nodes"""
        # Identify key points based on node values
        node_values = [val for _, val in self.nodes]
        sorted_indices = np.argsort(node_values)
        
        # Select a subset of high-value and low-value nodes as source/sink points
        num_key_points = max(3, len(self.nodes) // 20)  # At least 3, or 5% of nodes
        high_value_indices = sorted_indices[-num_key_points:]
        low_value_indices = sorted_indices[:num_key_points]
        
        # Calculate shortest paths between these key points
        paths = []
        for source in high_value_indices:
            for target in low_value_indices:
                try:
                    path = nx.shortest_path(G, source=source, target=target, weight='weight')
                    paths.append(path)
                except nx.NetworkXNoPath:
                    # No path exists
                    continue
        
        return paths
    
    def _calculate_harmonic_paths(self, G):
        """Calculate paths weighted by harmonic alignment"""
        # Create a copy of the graph for harmonic weighting
        H = G.copy()
        
        # Modify edge weights based on harmonic alignment
        for u, v, data in H.edges(data=True):
            node_u = self.nodes[u]
            node_v = self.nodes[v]
            
            _, val_u = node_u
            _, val_v = node_v
            
            # Calculate harmonic alignment
            # Higher values mean better alignment (lower resistance)
            harmonic_alignment = self._calculate_harmonic_alignment(val_u, val_v)
            
            # Adjust weight: original distance divided by harmonic alignment
            # This makes harmonically aligned paths "shorter"
            adjusted_weight = data['weight'] / (harmonic_alignment + 0.1)  # Add small constant to avoid division by zero
            
            # Update edge weight
            H[u][v]['weight'] = adjusted_weight
        
        # Now calculate paths using the harmonically-weighted graph
        # Identify key points based on node values
        node_values = [val for _, val in self.nodes]
        sorted_indices = np.argsort(node_values)
        
        # Select a subset of high-value and low-value nodes as source/sink points
        num_key_points = max(3, len(self.nodes) // 20)  # At least 3, or 5% of nodes
        high_value_indices = sorted_indices[-num_key_points:]
        low_value_indices = sorted_indices[:num_key_points]
        
        # Calculate paths between these key points
        paths = []
        for source in high_value_indices:
            for target in low_value_indices:
                try:
                    path = nx.shortest_path(H, source=source, target=target, weight='weight')
                    paths.append(path)
                except nx.NetworkXNoPath:
                    # No path exists
                    continue
        
        return paths
    
    def _calculate_multi_channel_paths(self, G):
        """Calculate multiple independent paths for parallel flow"""
        # Identify key points based on node values
        node_values = [val for _, val in self.nodes]
        sorted_indices = np.argsort(node_values)
        
        # Select a subset of high-value and low-value nodes as source/sink points
        num_key_points = max(3, len(self.nodes) // 20)  # At least 3, or 5% of nodes
        high_value_indices = sorted_indices[-num_key_points:]
        low_value_indices = sorted_indices[:num_key_points]
        
        # For each source-target pair, find edge-disjoint paths
        paths = []
        for source in high_value_indices:
            for target in low_value_indices:
                try:
                    # Find up to 3 edge-disjoint paths (channels)
                    disjoint_paths = list(nx.edge_disjoint_paths(G, source, target))
                    
                    # Take up to 3 paths
                    for i in range(min(3, len(disjoint_paths))):
                        paths.append(disjoint_paths[i])
                except nx.NetworkXNoPath:
                    # No path exists
                    continue
        
        return paths
    
    def _calculate_harmonic_alignment(self, val1, val2):
        """Calculate harmonic alignment between two values"""
        # Convert to digital roots for Tesla values
        dr1 = digital_root(int(val1 * 100))  # Scale up to get meaningful integer
        dr2 = digital_root(int(val2 * 100))
        
        # Check if both are in Tesla's key values
        if dr1 in TESLA_VALUES and dr2 in TESLA_VALUES:
            alignment = 1.0  # Perfect alignment
        
        # Check if either is in Tesla's values
        elif dr1 in TESLA_VALUES or dr2 in TESLA_VALUES:
            alignment = 0.7  # Strong alignment
        
        # Check harmonic relationship between values
        elif abs(dr1 - dr2) in [3, 6, 9]:
            alignment = 0.8  # Harmonic difference
        
        # Check if both are in WOW pattern
        elif dr1 in WOW_DIGITAL_ROOTS and dr2 in WOW_DIGITAL_ROOTS:
            alignment = 0.9  # Strong WOW alignment
        
        # Check fibonacci relationship
        elif dr1 in [1, 2, 3, 5, 8, 13, 21] and dr2 in [1, 2, 3, 5, 8, 13, 21]:
            alignment = 0.6  # Fibonacci alignment
        
        # Default: limited alignment
        else:
            alignment = 0.3
        
        return alignment
    
    def _calculate_resistance_map(self):
        """Calculate resistance at each point in the system"""
        # Initialize resistance map with same dimensions as grid
        resistance_map = np.zeros_like(self.grid)
        
        # Get graph from flow paths
        G = self.flow_paths['graph']
        
        # For each edge, calculate resistance based on node values and propagate to grid
        for u, v, data in G.edges(data=True):
            node_u = self.nodes[u]
            node_v = self.nodes[v]
            
            pos_u, val_u = node_u
            pos_v, val_v = node_v
            
            # Calculate resistance based on configuration parameters
            resistance = self._calculate_edge_resistance(pos_u, pos_v, val_u, val_v, data['weight'])
            
            # Propagate to grid points near this edge
            self._propagate_resistance_to_grid(pos_u, pos_v, resistance)
        
        return resistance_map
    
    def _calculate_edge_resistance(self, pos_u, pos_v, val_u, val_v, distance):
        """Calculate resistance for an edge based on configuration"""
        # Base resistance calculation
        value_diff = abs(val_u - val_v)
        
        # Calculate raw resistance (higher when values are different and distance is large)
        resistance = value_diff * distance
        
        # Apply base transition strategy
        if self.base_transition_strategy == 'direct':
            # Direct calculation without special handling
            pass
        elif self.base_transition_strategy == 'harmonic':
            # Reduce resistance when harmonic relationship exists
            dr_u = digital_root(int(val_u * 100))
            dr_v = digital_root(int(val_v * 100))
            
            # Check for harmonic relationships
            if dr_u in TESLA_VALUES and dr_v in TESLA_VALUES:
                resistance *= 0.5  # Significant reduction for Tesla values
            elif abs(dr_u - dr_v) in [3, 6, 9]:
                resistance *= 0.7  # Moderate reduction for harmonic differences
        elif self.base_transition_strategy == 'buffered':
            # Add a buffer zone for smoother transitions
            dr_u = digital_root(int(val_u * 100))
            dr_v = digital_root(int(val_v * 100))
            
            # Check if we're crossing between base systems
            base_u = None
            base_v = None
            
            for base in BASE_SYSTEMS:
                if dr_u % base == 0:
                    base_u = base
                if dr_v % base == 0:
                    base_v = base
            
            # If crossing between bases, check if we're in transition threshold
            if base_u and base_v and base_u != base_v:
                # In transition zone, reduce resistance based on configured threshold
                transition_factor = 1 - self.transition_threshold
                resistance *= transition_factor
        
        return resistance
    
    def _propagate_resistance_to_grid(self, pos1, pos2, resistance):
        """Propagate resistance value to nearby grid points"""
        # Convert normalized positions to grid indices
        if self.dimensions == 2:
            i1, j1 = int(pos1[0] * (self.resolution - 1)), int(pos1[1] * (self.resolution - 1))
            i2, j2 = int(pos2[0] * (self.resolution - 1)), int(pos2[1] * (self.resolution - 1))
            
            # Use Bresenham's line algorithm to find points along the edge
            points = self._bresenham_line_2d(i1, j1, i2, j2)
            
            # Add resistance to these points
            for i, j in points:
                if 0 <= i < self.resolution and 0 <= j < self.resolution:
                    self.resistance_map[i, j] += resistance
        else:
            i1, j1, k1 = int(pos1[0] * (self.resolution - 1)), int(pos1[1] * (self.resolution - 1)), int(pos1[2] * (self.resolution - 1))
            i2, j2, k2 = int(pos2[0] * (self.resolution - 1)), int(pos2[1] * (self.resolution - 1)), int(pos2[2] * (self.resolution - 1))
            
            # Use 3D version of Bresenham's line algorithm
            points = self._bresenham_line_3d(i1, j1, k1, i2, j2, k2)
            
            # Add resistance to these points
            for i, j, k in points:
                if 0 <= i < self.resolution and 0 <= j < self.resolution and 0 <= k < self.resolution:
                    self.resistance_map[i, j, k] += resistance
    
    def _bresenham_line_2d(self, x0, y0, x1, y1):
        """Bresenham's line algorithm for 2D"""
        points = []
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        
        while True:
            points.append((x0, y0))
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy
                
        return points
    
    def _bresenham_line_3d(self, x0, y0, z0, x1, y1, z1):
        """Bresenham's line algorithm extended to 3D"""
        points = []
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        dz = abs(z1 - z0)
        
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        sz = 1 if z0 < z1 else -1
        
        dm = max(dx, dy, dz)
        i = dm
        
        x = y = z = 0
        
        while i > 0:
            points.append((x0, y0, z0))
            
            x += dx
            y += dy
            z += dz
            
            if x >= dm:
                x -= dm
                x0 += sx
            if y >= dm:
                y -= dm
                y0 += sy
            if z >= dm:
                z -= dm
                z0 += sz
                
            i -= 1
                
        return points
    
    def get_resistance_points(self, threshold=RESISTANCE_THRESHOLD_HIGH):
        """Get points with resistance above threshold"""
        high_resistance_points = []
        
        if self.dimensions == 2:
            for i in range(self.resolution):
                for j in range(self.resolution):
                    if self.resistance_map[i, j] > threshold:
                        # Convert back to normalized coordinates
                        x = i / (self.resolution - 1)
                        y = j / (self.resolution - 1)
                        high_resistance_points.append((x, y, self.resistance_map[i, j]))
        else:
            for i in range(self.resolution):
                for j in range(self.resolution):
                    for k in range(self.resolution):
                        if self.resistance_map[i, j, k] > threshold:
                            # Convert back to normalized coordinates
                            x = i / (self.resolution - 1)
                            y = j / (self.resolution - 1)
                            z = k / (self.resolution - 1)
                            high_resistance_points.append((x, y, z, self.resistance_map[i, j, k]))
        
        return high_resistance_points
    
    def calculate_flow_efficiency(self):
        """Calculate the efficiency of flow paths"""
        efficiency = 0
        
        if not self.flow_paths['paths']:
            return 0
        
        # For each path, calculate efficiency metrics
        total_path_length = 0
        total_ideal_length = 0
        total_resistance = 0
        
        for path in self.flow_paths['paths']:
            # Calculate path length
            path_length = 0
            path_resistance = 0
            
            for i in range(len(path) - 1):
                u, v = path[i], path[i+1]
                # Get positions
                pos_u, _ = self.nodes[u]
                pos_v, _ = self.nodes[v]
                
                # Calculate Euclidean distance
                if self.dimensions == 2:
                    dist = np.sqrt((pos_u[0] - pos_v[0])**2 + (pos_u[1] - pos_v[1])**2)
                else:
                    dist = np.sqrt((pos_u[0] - pos_v[0])**2 + (pos_u[1] - pos_v[1])**2 + (pos_u[2] - pos_v[2])**2)
                
                path_length += dist
                
                # Calculate resistance along this segment
                if self.dimensions == 2:
                    i_u, j_u = int(pos_u[0] * (self.resolution - 1)), int(pos_u[1] * (self.resolution - 1))
                    i_v, j_v = int(pos_v[0] * (self.resolution - 1)), int(pos_v[1] * (self.resolution - 1))
                    
                    points = self._bresenham_line_2d(i_u, j_u, i_v, j_v)
                    segment_resistance = sum([self.resistance_map[i, j] for i, j in points if 0 <= i < self.resolution and 0 <= j < self.resolution])
                else:
                    i_u, j_u, k_u = int(pos_u[0] * (self.resolution - 1)), int(pos_u[1] * (self.resolution - 1)), int(pos_u[2] * (self.resolution - 1))
                    i_v, j_v, k_v = int(pos_v[0] * (self.resolution - 1)), int(pos_v[1] * (self.resolution - 1)), int(pos_v[2] * (self.resolution - 1))
                    
                    points = self._bresenham_line_3d(i_u, j_u, k_u, i_v, j_v, k_v)
                    segment_resistance = sum([self.resistance_map[i, j, k] for i, j, k in points 
                                             if 0 <= i < self.resolution and 0 <= j < self.resolution and 0 <= k < self.resolution])
                
                path_resistance += segment_resistance
            
            # Calculate ideal (direct) length
            start_node = path[0]
            end_node = path[-1]
            pos_start, _ = self.nodes[start_node]
            pos_end, _ = self.nodes[end_node]
            
            if self.dimensions == 2:
                ideal_length = np.sqrt((pos_start[0] - pos_end[0])**2 + (pos_start[1] - pos_end[1])**2)
            else:
                ideal_length = np.sqrt((pos_start[0] - pos_end[0])**2 + (pos_start[1] - pos_end[1])**2 + (pos_start[2] - pos_end[2])**2)
            
            # Add to totals
            total_path_length += path_length
            total_ideal_length += ideal_length
            total_resistance += path_resistance
        
        # Calculate overall efficiency metrics
        
        # Path efficiency: ratio of ideal length to actual length (closer to 1 is better)
        path_efficiency = total_ideal_length / total_path_length if total_path_length > 0 else 0
        
        # Resistance efficiency: lower resistance is better
        # Normalize to [0, 1] where 1 is perfect (zero resistance)
        max_possible_resistance = RESISTANCE_THRESHOLD_HIGH * total_path_length
        resistance_efficiency = 1 - (total_resistance / max_possible_resistance) if max_possible_resistance > 0 else 0
        resistance_efficiency = max(0, min(1, resistance_efficiency))  # Clamp to [0, 1]
        
        # Overall efficiency
        efficiency = (path_efficiency + resistance_efficiency) / 2
        
        return efficiency * 100  # Convert to percentage
    
    def calculate_harmonic_coherence(self):
        """Calculate harmonic coherence of the node distribution"""
        # For simplicity, let's calculate correlations between node values
        # that should be harmonically related
        
        coherence = 0
        
        # Get node values
        values = [val for _, val in self.nodes]
        
        # Calculate digital roots
        digital_roots = [digital_root(int(val * 100)) for val in values]
        
        # Count how many nodes have Tesla values
        tesla_count = sum(1 for dr in digital_roots if dr in TESLA_VALUES)
        tesla_ratio = tesla_count / len(digital_roots) if digital_roots else 0
        
        # Count how many nodes have WOW pattern values
        wow_count = sum(1 for dr in digital_roots if dr in WOW_DIGITAL_ROOTS)
        wow_ratio = wow_count / len(digital_roots) if digital_roots else 0
        
        # Calculate clustering of values (nodes with similar values should be close together)
        clusters = []
        
        for dr in set(digital_roots):
            # Find all nodes with this digital root
            cluster = []
            for i, node_dr in enumerate(digital_roots):
                if node_dr == dr:
                    pos, _ = self.nodes[i]
                    cluster.append(pos)
            
            if cluster:
                clusters.append(cluster)
        
        # Calculate average distance within clusters (lower is better, more coherent)
        avg_cluster_distance = 0
        cluster_count = 0
        
        for cluster in clusters:
            if len(cluster) < 2:
                continue
                
            # Calculate pairwise distances in cluster
            distances = []
            for i, pos1 in enumerate(cluster):
                for j, pos2 in enumerate(cluster):
                    if i < j:
                        if self.dimensions == 2:
                            dist = np.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)
                        else:
                            dist = np.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2 + (pos1[2] - pos2[2])**2)
                        distances.append(dist)
            
            if distances:
                avg_cluster_distance += np.mean(distances)
                cluster_count += 1
        
        avg_cluster_distance = avg_cluster_distance / cluster_count if cluster_count > 0 else 1
        
        # Convert to coherence measure (lower distance means higher coherence)
        # Normalize to [0, 1] where 1 is perfect coherence
        cluster_coherence = 1 - min(avg_cluster_distance, 1)
        
        # Calculate overall coherence
        coherence = (tesla_ratio * 0.3 + wow_ratio * 0.3 + cluster_coherence * 0.4)
        
        return coherence * 100  # Convert to percentage
    
    def calculate_channel_separation(self):
        """Calculate the degree of separation between channels"""
        # For multi-channel configurations, calculate how well-separated the paths are
        
        # If not using multi-channel algorithm, return N/A
        if self.flow_path_algorithm != 'multi_channel':
            return 50  # Neutral value
        
        # Get the paths
        paths = self.flow_paths['paths']
        
        # We need at least 2 paths for this metric
        if len(paths) < 2:
            return 50  # Neutral value
        
        # Calculate pairwise path overlaps
        overlaps = []
        
        for i, path1 in enumerate(paths):
            for j, path2 in enumerate(paths):
                if i < j:  # Only compare each pair once
                    # Convert paths to sets of nodes
                    path1_set = set(path1)
                    path2_set = set(path2)
                    
                    # Calculate overlap
                    overlap = len(path1_set.intersection(path2_set)) / min(len(path1_set), len(path2_set))
                    overlaps.append(overlap)
        
        # Calculate average overlap (lower is better - more separated)
        avg_overlap = np.mean(overlaps) if overlaps else 0
        
        # Convert to separation measure (higher is better)
        separation = (1 - avg_overlap) * 100
        
        return separation
    
    def run_harmonic_simulation(self, time_steps=20):
        """Run a harmonic oscillation simulation on the system"""
        # Set up initial conditions based on node values
        if self.dimensions == 2:
            initial_state = np.zeros((self.resolution, self.resolution))
            
            # Set initial state from node values
            for pos, val in self.nodes:
                i = int(pos[0] * (self.resolution - 1))
                j = int(pos[1] * (self.resolution - 1))
                if 0 <= i < self.resolution and 0 <= j < self.resolution:
                    initial_state[i, j] = val
                    
            # Flatten for simulation
            y0 = initial_state.flatten()
            
            # Define system of ODEs for harmonic wave propagation
            def harmonic_wave_system(t, y):
                # Reshape to 2D
                grid = y.reshape((self.resolution, self.resolution))
                
                # Initialize derivatives
                dydt = np.zeros_like(grid)
                
                # Apply wave equation with resistance
                for i in range(1, self.resolution - 1):
                    for j in range(1, self.resolution - 1):
                        # Laplacian (∇²u)
                        laplacian = (grid[i+1, j] + grid[i-1, j] + grid[i, j+1] + grid[i, j-1] - 4 * grid[i, j])
                        
                        # Resistance term
                        resistance = self.resistance_map[i, j]
                        
                        # Wave equation with damping: ∂²u/∂t² = c²∇²u - R∂u/∂t
                        # We approximate ∂u/∂t using the current value
                        dydt[i, j] = laplacian - resistance * grid[i, j]
                
                return dydt.flatten()
            
            # Time points
            t = np.linspace(0, 10, time_steps)
            
            # Solve the system
            solution = solve_ivp(
                harmonic_wave_system,
                [0, 10],
                y0,
                t_eval=t,
                method='RK45'
            )
            
            # Reshape results for visualization
            results = []
            for i in range(len(solution.t)):
                grid = solution.y[:, i].reshape((self.resolution, self.resolution))
                results.append(grid)
                
            return {'t': solution.t, 'states': results}
            
        else:
            # 3D simulation (simplified for computational efficiency)
            initial_state = np.zeros((self.resolution, self.resolution, self.resolution))
            
            # Set initial state from node values
            for pos, val in self.nodes:
                i = int(pos[0] * (self.resolution - 1))
                j = int(pos[1] * (self.resolution - 1))
                k = int(pos[2] * (self.resolution - 1))
                if 0 <= i < self.resolution and 0 <= j < self.resolution and 0 <= k < self.resolution:
                    initial_state[i, j, k] = val
            
            # For 3D, we'll do a simplified simulation
            results = [initial_state]
            
            # Simple diffusion with resistance
            current_state = initial_state.copy()
            for t in range(1, time_steps):
                next_state = current_state.copy()
                
                # Apply simplified 3D wave equation with resistance
                for i in range(1, self.resolution - 1):
                    for j in range(1, self.resolution - 1):
                        for k in range(1, self.resolution - 1):
                            # Simplified Laplacian for 3D
                            neighbors_sum = (
                                current_state[i+1, j, k] + current_state[i-1, j, k] +
                                current_state[i, j+1, k] + current_state[i, j-1, k] +
                                current_state[i, j, k+1] + current_state[i, j, k-1]
                            )
                            laplacian = neighbors_sum - 6 * current_state[i, j, k]
                            
                            # Apply resistance
                            resistance = self.resistance_map[i, j, k]
                            diffusion_rate = 0.1 * (1 - resistance * 0.5)  # Resistance reduces diffusion
                            
                            next_state[i, j, k] = current_state[i, j, k] + diffusion_rate * laplacian
                
                results.append(next_state)
                current_state = next_state
                
            return {'t': np.linspace(0, 10, time_steps), 'states': results}
    
    def calculate_metrics(self):
        """Calculate overall performance metrics for this configuration"""
        # Get high/medium/low resistance points
        high_points = self.get_resistance_points(RESISTANCE_THRESHOLD_HIGH)
        medium_points = self.get_resistance_points(RESISTANCE_THRESHOLD_MEDIUM)
        low_points = self.get_resistance_points(RESISTANCE_THRESHOLD_LOW)
        
        # Calculate flow efficiency
        flow_efficiency = self.calculate_flow_efficiency()
        
        # Calculate harmonic coherence
        harmonic_coherence = self.calculate_harmonic_coherence()
        
        # Calculate channel separation
        channel_separation = self.calculate_channel_separation()
        
        # Calculate average resistance
        if self.dimensions == 2:
            avg_resistance = np.mean(self.resistance_map)
            max_resistance = np.max(self.resistance_map)
        else:
            avg_resistance = np.mean(self.resistance_map)
            max_resistance = np.max(self.resistance_map)
        
        # Return metrics dictionary
        metrics = {
            'high_resistance_count': len(high_points),
            'medium_resistance_count': len(medium_points),
            'low_resistance_count': len(low_points),
            'average_resistance': avg_resistance,
            'max_resistance': max_resistance,
            'flow_efficiency': flow_efficiency,
            'harmonic_coherence': harmonic_coherence,
            'channel_separation': channel_separation
        }
        
        return metrics


class ConfigurationPermutationAnalysis:
    """Class for analyzing multiple system configurations"""
    
    def __init__(self):
        """Initialize the configuration analysis"""
        self.parameters = []
        self.configurations = []
        self.results = None
    
    def add_parameter(self, parameter):
        """Add a configuration parameter to analyze"""
        self.parameters.append(parameter)
        
    def generate_configurations(self, max_configs=None):
        """Generate all possible configurations from parameter combinations"""
        
        # Calculate all possible combinations
        param_values = [param.values for param in self.parameters]
        param_names = [param.name for param in self.parameters]
        
        # Get all combinations
        all_combinations = list(itertools.product(*param_values))
        
        # Limit if needed
        if max_configs and len(all_combinations) > max_configs:
            # Take a random subset
            np.random.shuffle(all_combinations)
            combinations = all_combinations[:max_configs]
        else:
            combinations = all_combinations
        
        # Create configurations
        self.configurations = []
        for i, combination in enumerate(combinations):
            config = SystemConfiguration()
            config.id = i
            
            # Set parameters
            for j, value in enumerate(combination):
                config.set_parameter(param_names[j], value)
                
            self.configurations.append(config)
            
        return self.configurations
    
    def run_simulations(self):
        """Run simulations for all configurations"""
        results = []
        
        for config in self.configurations:
            # Create simulator with this configuration
            simulator = ResistanceFlowSimulator(config)
            
            # Calculate metrics
            metrics = simulator.calculate_metrics()
            
            # Store metrics in configuration
            for metric_name, metric_value in metrics.items():
                config.set_metric(metric_name, metric_value)
                
            # Add reference to simulator
            config.simulator = simulator
            
            # Add to results
            results.append({
                'config_id': config.id,
                'parameters': config.parameters,
                'metrics': metrics,
                'score': config.get_overall_score()
            })
            
        # Store and return results
        self.results = pd.DataFrame(results)
        return self.results
    
    def analyze_patterns(self):
        """Analyze patterns in successful configurations"""
        if self.results is None:
            raise ValueError("No simulation results available. Run simulations first.")
            
        # Get top configurations by score
        top_configs = self.results.sort_values('score', ascending=False).head(10)
        
        # Extract parameter values for analysis
        param_data = []
        for param in self.parameters:
            values = [config.get_parameter(param.name) for config in self.configurations]
            param_data.append(values)
            
        # Calculate parameter importance
        importance = {}
        for i, param in enumerate(self.parameters):
            # Look at correlation between parameter values and scores
            x = param_data[i]
            y = [config.get_overall_score() for config in self.configurations]
            
            # For categorical parameters, calculate average score for each value
            if isinstance(param.values[0], str):
                value_scores = {}
                for value in param.values:
                    indices = [j for j, v in enumerate(x) if v == value]
                    if indices:
                        avg_score = np.mean([y[j] for j in indices])
                        value_scores[value] = avg_score
                
                # Calculate variance of scores across values
                importance[param.name] = np.var(list(value_scores.values())) if value_scores else 0
            else:
                # For numerical parameters, calculate Pearson correlation
                # Only if parameter has more than one unique value
                unique_values = set(x)
                if len(unique_values) > 1:
                    try:
                        corr, _ = pearsonr(x, y)
                        importance[param.name] = abs(corr)
                    except:
                        importance[param.name] = 0
                else:
                    importance[param.name] = 0
        
        # Normalize importance
        max_importance = max(importance.values()) if importance else 1
        normalized_importance = {k: v / max_importance for k, v in importance.items()}
        
        # Find common patterns in top configurations
        common_patterns = {}
        for param in self.parameters:
            # Get values from top configurations
            values = [config['parameters'][param.name] for _, config in top_configs.iterrows()]
            
            # For categorical parameters, find most common value
            if isinstance(param.values[0], str):
                value_counts = {}
                for value in values:
                    value_counts[value] = value_counts.get(value, 0) + 1
                
                # Get most common value
                most_common = max(value_counts.items(), key=lambda x: x[1]) if value_counts else (None, 0)
                common_patterns[param.name] = most_common[0]
            else:
                # For numerical parameters, calculate average
                common_patterns[param.name] = np.mean(values)
        
        # Return analysis results
        return {
            'parameter_importance': normalized_importance,
            'common_patterns': common_patterns,
            'top_configurations': top_configs
        }


class DynamicConfigurationOptimizer:
    """Class for optimizing a configuration using dynamic adjustments"""
    
    def __init__(self, base_configuration):
        """Initialize with a base configuration to optimize"""
        self.base_config = base_configuration
        self.optimization_steps = []
        self.current_config = SystemConfiguration(base_configuration.parameters.copy())
        self.best_config = None
        self.best_score = 0
    
    def optimize(self, parameters_to_optimize, steps=10):
        """
        Optimize the configuration using a mean-median-mode bracketing approach
        
        Args:
            parameters_to_optimize: List of parameter names to optimize
            steps: Number of optimization steps
            
        Returns:
            The optimized configuration
        """
        # Initialize optimization
        self.optimization_steps = []
        
        # Save initial configuration
        simulator = ResistanceFlowSimulator(self.current_config)
        metrics = simulator.calculate_metrics()
        for metric_name, metric_value in metrics.items():
            self.current_config.set_metric(metric_name, metric_value)
        
        self.optimization_steps.append(self.current_config)
        
        # Track best configuration
        self.best_config = self.current_config
        self.best_score = self.current_config.get_overall_score()
        
        # Optimization loop
        for step in range(steps):
            # Make adjustments based on mean-median-mode bracketing
            new_config = self._make_adjustments(parameters_to_optimize)
            
            # Evaluate new configuration
            simulator = ResistanceFlowSimulator(new_config)
            metrics = simulator.calculate_metrics()
            for metric_name, metric_value in metrics.items():
                new_config.set_metric(metric_name, metric_value)
            
            # Add to optimization steps
            self.optimization_steps.append(new_config)
            
            # Update current configuration
            self.current_config = new_config
            
            # Update best configuration if better
            score = new_config.get_overall_score()
            if score > self.best_score:
                self.best_config = new_config
                self.best_score = score
        
        return self.best_config
    
    def _make_adjustments(self, parameters_to_optimize):
        """Make adjustments to current configuration parameters"""
        new_config = SystemConfiguration(self.current_config.parameters.copy())
        
        # For each parameter to optimize
        for param_name in parameters_to_optimize:
            # Get current value
            current_value = self.current_config.get_parameter(param_name)
            
            # Different strategies based on parameter type
            if isinstance(current_value, str):
                # Categorical parameter - no adjustment for now
                # Could implement more sophisticated strategies
                pass
            elif isinstance(current_value, (int, float)):
                # Numerical parameter
                
                # Get historical values and their scores
                values = []
                scores = []
                
                for config in self.optimization_steps:
                    value = config.get_parameter(param_name)
                    score = config.get_overall_score()
                    values.append(value)
                    scores.append(score)
                
                # Calculate weighted average based on scores
                total_score = sum(scores)
                if total_score > 0:
                    # Normalize scores to use as weights
                    weights = [score / total_score for score in scores]
                    
                    # Calculate weighted average
                    weighted_avg = sum(v * w for v, w in zip(values, weights))
                    
                    # Move current value toward weighted average
                    step_size = abs(weighted_avg - current_value) * 0.3  # 30% of the distance
                    
                    if weighted_avg > current_value:
                        new_value = current_value + step_size
                    else:
                        new_value = current_value - step_size
                    
                    # Round to appropriate precision
                    if isinstance(current_value, int):
                        new_value = round(new_value)
                    else:
                        new_value = round(new_value, 2)
                    
                    # Set new value
                    new_config.set_parameter(param_name, new_value)
        
        return new_config
    
    def get_optimization_path(self):
        """Get the path of configurations during optimization"""
        return self.optimization_steps
    
    def analyze_optimization(self):
        """Analyze the optimization process"""
        if not self.optimization_steps:
            return None
            
        # Extract scores along the path
        steps = list(range(len(self.optimization_steps)))
        scores = [config.get_overall_score() for config in self.optimization_steps]
        
        # Extract metrics along the path
        metrics = {}
        for metric in self.optimization_steps[0].metrics:
            metrics[metric] = [config.get_metric(metric) for config in self.optimization_steps]
            
        # Calculate improvements
        initial_metrics = self.optimization_steps[0].metrics
        final_metrics = self.optimization_steps[-1].metrics
        
        improvements = {}
        for metric, initial_value in initial_metrics.items():
            if metric in final_metrics:
                # For most metrics, higher is better
                if metric in ['average_resistance', 'max_resistance', 'high_resistance_count', 
                              'medium_resistance_count', 'low_resistance_count']:
                    # For resistance metrics, lower is better
                    change = initial_value - final_metrics[metric]
                    percent_change = (initial_value - final_metrics[metric]) / initial_value * 100 if initial_value > 0 else 0
                    improvements[metric] = {
                        'initial': initial_value,
                        'final': final_metrics[metric],
                        'change': change,
                        'percent_change': percent_change
                    }
                else:
                    # For other metrics, higher is better
                    change = final_metrics[metric] - initial_value
                    percent_change = (final_metrics[metric] - initial_value) / initial_value * 100 if initial_value > 0 else 0
                    improvements[metric] = {
                        'initial': initial_value,
                        'final': final_metrics[metric],
                        'change': change,
                        'percent_change': percent_change
                    }
        
        return {
            'steps': steps,
            'scores': scores,
            'metrics': metrics,
            'improvements': improvements
        }


def run_permutation_analysis():
    """Run the permutation analysis to find optimal configurations"""
    # Define parameters to test
    parameters = [
        ConfigurationParameter('dimensions', [2], 'Number of dimensions'),
        ConfigurationParameter('resolution', [20], 'Grid resolution'),
        ConfigurationParameter('node_distribution', ['tesla_369', 'wow_signal', 'hybrid'], 'Node distribution pattern'),
        ConfigurationParameter('tesla_weight', [0.3, 0.5, 0.7], 'Weight of Tesla pattern in hybrid mode'),
        ConfigurationParameter('wow_weight', [0.3, 0.5, 0.7], 'Weight of WOW pattern in hybrid mode'),
        ConfigurationParameter('fibonacci_weight', [0.0, 0.1, 0.2], 'Weight of Fibonacci pattern'),
        ConfigurationParameter('base_transition_strategy', ['direct', 'harmonic', 'buffered'], 'Base transition strategy'),
        ConfigurationParameter('transition_threshold', [0.1, 0.2, 0.3], 'Base transition threshold'),
        ConfigurationParameter('flow_path_algorithm', ['shortest', 'harmonic', 'multi_channel'], 'Flow path algorithm')
    ]
    
    # Create analysis
    analysis = ConfigurationPermutationAnalysis()
    
    # Add parameters
    for param in parameters:
        analysis.add_parameter(param)
    
    # Generate configurations (limit to 50 for computational efficiency)
    configs = analysis.generate_configurations(max_configs=50)
    
    # Run simulations
    results = analysis.run_simulations()
    
    # Analyze patterns
    patterns = analysis.analyze_patterns()
    
    return {
        'results': results,
        'patterns': patterns,
        'configurations': configs
    }


def run_dynamic_optimization(base_config):
    """Run the dynamic optimization to refine a base configuration"""
    # Create optimizer with base configuration
    optimizer = DynamicConfigurationOptimizer(base_config)
    
    # Define parameters to optimize
    parameters_to_optimize = [
        'tesla_weight',
        'wow_weight',
        'fibonacci_weight',
        'transition_threshold'
    ]
    
    # Run optimization
    best_config = optimizer.optimize(parameters_to_optimize, steps=10)
    
    # Analyze optimization
    analysis = optimizer.analyze_optimization()
    
    return {
        'best_config': best_config,
        'optimization_path': optimizer.get_optimization_path(),
        'analysis': analysis
    }


def run_simulations():
    """Run both simulation approaches and return comprehensive results"""
    # First run permutation analysis
    print("Running permutation analysis...")
    permutation_results = run_permutation_analysis()
    
    # Get best configuration from permutation analysis
    if not permutation_results['configurations']:
        raise ValueError("No configurations generated in permutation analysis.")
        
    best_config_idx = permutation_results['results']['score'].idxmax()
    best_config_id = permutation_results['results'].loc[best_config_idx, 'config_id']
    best_config = next(c for c in permutation_results['configurations'] if c.id == best_config_id)
    
    # Run dynamic optimization with best configuration
    print("Running dynamic optimization...")
    optimization_results = run_dynamic_optimization(best_config)
    
    return {
        'permutation_results': permutation_results,
        'optimization_results': optimization_results
    }


if __name__ == "__main__":
    # Run simulations
    results = run_simulations()
    
    # Print summary results
    print("=== Permutation Analysis Results ===")
    print(f"Top configurations:")
    top_configs = results['permutation_results']['results'].sort_values('score', ascending=False).head(5)
    print(top_configs)
    
    print("\nParameter importance:")
    importance = results['permutation_results']['patterns']['parameter_importance']
    for param, value in sorted(importance.items(), key=lambda x: x[1], reverse=True):
        print(f"{param}: {value:.2f}")
    
    print("\n=== Dynamic Optimization Results ===")
    improvements = results['optimization_results']['analysis']['improvements']
    for metric, data in improvements.items():
        print(f"{metric}: {data['initial']:.2f} -> {data['final']:.2f} ({data['percent_change']:.1f}%)")
    
    print("\nFinal optimized configuration:")
    print(results['optimization_results']['best_config'])