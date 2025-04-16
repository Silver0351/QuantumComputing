"""
Tesla Pathway Router Module

This module implements the Tesla pathway identification and routing system
for the DR9 fractal integration framework. It builds on the core DR9 mathematics
to provide efficient pathway routing through the toroidal structure.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from plotly import graph_objects as go
import logging
from components.dr9_mathematics import dr9_calculator

class TeslaPathwayRouter:
    """
    Tesla Pathway Router for efficient routing through 9³ structure
    
    This class implements the pathway identification and routing algorithms
    for navigating through the 9³ structure with optimal efficiency using
    Tesla number (DR 3, 6, 9) pathways.
    """
    
    def __init__(self, dimensions=3, base=9, resistance_scaling=0.75):
        """
        Initialize the Tesla Pathway Router
        
        Args:
            dimensions: Number of dimensions in spatial structure (default 3)
            base: Base of spatial structure (default 9)
            resistance_scaling: Scaling factor for resistance calculations (default 0.75)
        """
        self.dimensions = dimensions
        self.base = base
        self.resistance_scaling = resistance_scaling
        self.total_nodes = base ** dimensions
        self.logger = logging.getLogger("TeslaPathwayRouter")
        
        # Initialize spatial structure
        self.nodes = np.zeros([base] * dimensions)
        self.resistance_map = np.ones([base] * dimensions)
        self.tesla_node_map = np.zeros([base] * dimensions, dtype=bool)
        
        # Initialize structure
        self._initialize_node_values()
        self._initialize_resistance_map()
    
    def _initialize_node_values(self):
        """Initialize node values in the spatial structure"""
        # Create node values based on position
        indices = list(np.ndindex(tuple([self.base] * self.dimensions)))
        for i, idx in enumerate(indices):
            # 1-indexed values
            self.nodes[idx] = i + 1
            
            # Mark Tesla nodes
            dr = dr9_calculator.digital_root(i + 1)
            self.tesla_node_map[idx] = dr in [3, 6, 9]
    
    def _initialize_resistance_map(self):
        """Initialize resistance map based on digital roots"""
        indices = list(np.ndindex(tuple([self.base] * self.dimensions)))
        for idx in indices:
            value = self.nodes[idx]
            dr = dr9_calculator.digital_root(value)
            
            # Assign resistance based on digital root
            if dr == 9:
                self.resistance_map[idx] = 0.1  # Lowest resistance for DR9
            elif dr == 3:
                self.resistance_map[idx] = 0.3  # Medium-low resistance for DR3
            elif dr == 6:
                self.resistance_map[idx] = 0.2  # Low resistance for DR6
            else:
                # Non-Tesla numbers have higher resistance
                # Resistance increases with distance from nearest Tesla number
                nearest_tesla = dr9_calculator.get_nearest_tesla_number(value)
                offset, _ = dr9_calculator.get_tesla_offset(value)
                
                # Scale resistance based on offset
                self.resistance_map[idx] = 0.4 + (offset * 0.1)
                
                # Cap at maximum resistance
                self.resistance_map[idx] = min(self.resistance_map[idx], 1.0)
    
    def get_node_value(self, coords):
        """
        Get the value of a node at the specified coordinates
        
        Args:
            coords: Tuple of coordinates
            
        Returns:
            Node value
        """
        if not all(0 <= c < self.base for c in coords):
            self.logger.warning(f"Coordinates {coords} out of bounds")
            return None
            
        return self.nodes[coords]
    
    def get_node_resistance(self, coords):
        """
        Get the resistance of a node at the specified coordinates
        
        Args:
            coords: Tuple of coordinates
            
        Returns:
            Resistance value (0.0 to 1.0)
        """
        if not all(0 <= c < self.base for c in coords):
            self.logger.warning(f"Coordinates {coords} out of bounds")
            return 1.0  # Maximum resistance for out-of-bounds
            
        return self.resistance_map[coords]
    
    def is_tesla_node(self, coords):
        """
        Check if a node is a Tesla node (DR 3, 6, 9)
        
        Args:
            coords: Tuple of coordinates
            
        Returns:
            True if the node is a Tesla node
        """
        if not all(0 <= c < self.base for c in coords):
            return False
            
        return self.tesla_node_map[coords]
    
    def get_neighbors(self, coords):
        """
        Get valid neighboring nodes for the specified coordinates
        
        Args:
            coords: Tuple of coordinates
            
        Returns:
            List of neighboring coordinates
        """
        neighbors = []
        
        # For each dimension, try incrementing and decrementing
        for dim in range(self.dimensions):
            for offset in [-1, 1]:
                # Create new coordinates with the current dimension modified
                new_coords = list(coords)
                new_coords[dim] += offset
                
                # Check if the new coordinates are valid
                if 0 <= new_coords[dim] < self.base:
                    neighbors.append(tuple(new_coords))
        
        return neighbors
    
    def find_tesla_path(self, start_coords, end_coords, prefer_dr9=True):
        """
        Find a path between two nodes with preference for Tesla nodes
        
        Uses a modified Dijkstra's algorithm with resistance as edge weights
        
        Args:
            start_coords: Starting node coordinates
            end_coords: Ending node coordinates
            prefer_dr9: Whether to prefer DR9 nodes over DR3/DR6
            
        Returns:
            (path, total_resistance) tuple
        """
        if not all(0 <= c < self.base for c in start_coords + end_coords):
            self.logger.warning(f"Invalid coordinates: {start_coords} to {end_coords}")
            return [], float('inf')
        
        # Initialize Dijkstra's algorithm
        unvisited = set(np.ndindex(tuple([self.base] * self.dimensions)))
        distances = {node: float('inf') for node in unvisited}
        previous = {node: None for node in unvisited}
        
        # Set distance to start node to 0
        distances[start_coords] = 0
        
        # Process nodes
        while unvisited:
            # Find unvisited node with minimum distance
            current = min(unvisited, key=lambda node: distances[node])
            
            # If we've reached the end or there's no path
            if current == end_coords or distances[current] == float('inf'):
                break
                
            # Remove current from unvisited
            unvisited.remove(current)
            
            # Check all neighbors
            for neighbor in self.get_neighbors(current):
                if neighbor in unvisited:
                    # Calculate resistance for this step
                    resistance = self.resistance_map[neighbor]
                    
                    # For DR9 preference, reduce resistance further
                    if prefer_dr9 and dr9_calculator.digital_root(self.nodes[neighbor]) == 9:
                        resistance *= 0.8
                    
                    # Calculate new distance
                    new_distance = distances[current] + resistance
                    
                    # Update if better path found
                    if new_distance < distances[neighbor]:
                        distances[neighbor] = new_distance
                        previous[neighbor] = current
        
        # Reconstruct path
        path = []
        current = end_coords
        
        while current:
            path.append(current)
            current = previous[current]
            
        # Reverse path to go from start to end
        path.reverse()
        
        # Calculate total resistance
        total_resistance = distances[end_coords]
        
        return path, total_resistance
    
    def find_optimal_tesla_path(self, start_coords, end_coords):
        """
        Find the optimal path using Tesla nodes as waypoints
        
        This method uses Tesla nodes as intermediate waypoints to create
        a more efficient path through the structure.
        
        Args:
            start_coords: Starting node coordinates
            end_coords: Ending node coordinates
            
        Returns:
            (path, total_resistance) tuple
        """
        # If start or end is already a Tesla node, use direct path
        start_dr = dr9_calculator.digital_root(self.nodes[start_coords])
        end_dr = dr9_calculator.digital_root(self.nodes[end_coords])
        
        if start_dr in [3, 6, 9] and end_dr in [3, 6, 9]:
            return self.find_tesla_path(start_coords, end_coords, prefer_dr9=True)
        
        # Find nearest Tesla nodes to start and end
        # (For simplicity, we'll just use straight-line distance)
        tesla_nodes = [idx for idx in np.ndindex(tuple([self.base] * self.dimensions)) 
                       if self.tesla_node_map[idx]]
        
        # Calculate distances from start to all Tesla nodes
        start_distances = {node: self.calculate_distance(start_coords, node) for node in tesla_nodes}
        
        # Calculate distances from all Tesla nodes to end
        end_distances = {node: self.calculate_distance(node, end_coords) for node in tesla_nodes}
        
        # Find Tesla nodes closest to start and end
        nearest_to_start = min(tesla_nodes, key=lambda n: start_distances[n])
        nearest_to_end = min(tesla_nodes, key=lambda n: end_distances[n])
        
        # If start and end have the same nearest Tesla node, use it as single waypoint
        if nearest_to_start == nearest_to_end:
            waypoint = nearest_to_start
            
            # Find paths for each segment
            path1, res1 = self.find_tesla_path(start_coords, waypoint)
            path2, res2 = self.find_tesla_path(waypoint, end_coords)
            
            # Combine paths (removing duplicate waypoint)
            combined_path = path1 + path2[1:]
            total_resistance = res1 + res2
            
            return combined_path, total_resistance
        
        # Otherwise, use both as waypoints
        # Find paths for each segment
        path1, res1 = self.find_tesla_path(start_coords, nearest_to_start)
        
        # Check if there's a direct tesla path between nearest points
        path2, res2 = self.find_tesla_path(nearest_to_start, nearest_to_end, prefer_dr9=True)
        
        path3, res3 = self.find_tesla_path(nearest_to_end, end_coords)
        
        # Combine paths (removing duplicate waypoints)
        combined_path = path1 + path2[1:] + path3[1:]
        total_resistance = res1 + res2 + res3
        
        return combined_path, total_resistance
    
    def calculate_distance(self, coords1, coords2):
        """
        Calculate straight-line distance between two nodes
        
        Args:
            coords1: First node coordinates
            coords2: Second node coordinates
            
        Returns:
            Euclidean distance
        """
        return np.sqrt(sum((a - b) ** 2 for a, b in zip(coords1, coords2)))
    
    def calculate_path_metrics(self, path):
        """
        Calculate metrics for a path through the structure
        
        Args:
            path: List of coordinates representing the path
            
        Returns:
            Dictionary of path metrics
        """
        if not path:
            return {
                "length": 0,
                "total_resistance": 0,
                "tesla_nodes": 0,
                "tesla_percentage": 0,
                "dr9_nodes": 0,
                "dr9_percentage": 0,
                "average_resistance": 0
            }
        
        # Calculate metrics
        node_values = [self.nodes[coords] for coords in path]
        node_drs = [dr9_calculator.digital_root(val) for val in node_values]
        node_resistances = [self.resistance_map[coords] for coords in path]
        
        tesla_nodes = sum(1 for dr in node_drs if dr in [3, 6, 9])
        tesla_percentage = (tesla_nodes / len(path)) * 100
        
        dr9_nodes = sum(1 for dr in node_drs if dr == 9)
        dr9_percentage = (dr9_nodes / len(path)) * 100
        
        total_resistance = sum(node_resistances)
        average_resistance = total_resistance / len(path)
        
        return {
            "length": len(path),
            "total_resistance": total_resistance,
            "tesla_nodes": tesla_nodes,
            "tesla_percentage": tesla_percentage,
            "dr9_nodes": dr9_nodes,
            "dr9_percentage": dr9_percentage,
            "average_resistance": average_resistance
        }
    
    def map_temporal_to_pathway(self, time_indices, base_frequency=240):
        """
        Map temporal indices to a pathway through the structure
        
        Args:
            time_indices: List of temporal indices
            base_frequency: Base frequency (default 240Hz)
            
        Returns:
            List of coordinates representing the pathway
        """
        # Map each temporal index to spatial coordinates
        path = []
        
        for idx in time_indices:
            # Convert temporal index to spatial coordinates
            coords = dr9_calculator.map_temporal_to_spatial(idx, base_frequency, 
                                                           self.dimensions, self.base)
            
            # Ensure coordinates are within bounds
            if all(0 <= c < self.base for c in coords):
                path.append(coords)
        
        return path
    
    def visualize_pathway_3d(self, path, highlight_tesla=True, figsize=(12, 10)):
        """
        Visualize a pathway through the 3D structure
        
        Args:
            path: List of coordinates representing the pathway
            highlight_tesla: Whether to highlight Tesla nodes
            figsize: Figure size tuple
            
        Returns:
            Plotly figure
        """
        if self.dimensions != 3:
            self.logger.warning("3D visualization only available for 3D structure")
            return None
        
        # Create figure
        fig = go.Figure()
        
        # Add background points (all nodes)
        for x in range(self.base):
            for y in range(self.base):
                for z in range(self.base):
                    # Skip if in path (will be added separately)
                    if (x, y, z) in path:
                        continue
                        
                    # Calculate value and digital root
                    value = self.nodes[x, y, z]
                    dr = dr9_calculator.digital_root(value)
                    
                    # Determine color and size based on digital root
                    if highlight_tesla:
                        if dr == 9:
                            color = 'rgba(255, 0, 0, 0.3)'  # Red, transparent
                            size = 6
                        elif dr in [3, 6]:
                            color = 'rgba(255, 165, 0, 0.2)'  # Orange, very transparent
                            size = 4
                        else:
                            color = 'rgba(200, 200, 200, 0.1)'  # Gray, nearly transparent
                            size = 2
                    else:
                        color = 'rgba(200, 200, 200, 0.1)'  # All gray
                        size = 2
                    
                    # Add point
                    fig.add_trace(go.Scatter3d(
                        x=[x],
                        y=[y],
                        z=[z],
                        mode='markers',
                        marker=dict(
                            size=size,
                            color=color
                        ),
                        hovertext=f"Value: {value}, DR: {dr}",
                        showlegend=False
                    ))
        
        # Add path points
        path_x = [coords[0] for coords in path]
        path_y = [coords[1] for coords in path]
        path_z = [coords[2] for coords in path]
        
        path_values = [self.nodes[coords] for coords in path]
        path_drs = [dr9_calculator.digital_root(val) for val in path_values]
        path_resistances = [self.resistance_map[coords] for coords in path]
        
        # Create hover text
        hover_texts = [
            f"Node: {i+1}/{len(path)}<br>Value: {val}<br>DR: {dr}<br>Resistance: {res:.2f}"
            for i, (val, dr, res) in enumerate(zip(path_values, path_drs, path_resistances))
        ]
        
        # Add path points
        fig.add_trace(go.Scatter3d(
            x=path_x,
            y=path_y,
            z=path_z,
            mode='markers',
            marker=dict(
                size=8,
                color=path_resistances,
                colorscale='Viridis',
                reversescale=True,  # Reverse so high resistance is red, low is green
                colorbar=dict(title="Resistance"),
                opacity=0.8
            ),
            hovertext=hover_texts,
            name="Path Nodes"
        ))
        
        # Add path lines
        fig.add_trace(go.Scatter3d(
            x=path_x,
            y=path_y,
            z=path_z,
            mode='lines',
            line=dict(
                color='rgba(0, 0, 255, 0.7)',
                width=5
            ),
            name="Path"
        ))
        
        # Add labels for start and end
        if path:
            # Start point
            fig.add_trace(go.Scatter3d(
                x=[path_x[0]],
                y=[path_y[0]],
                z=[path_z[0]],
                mode='markers+text',
                marker=dict(
                    size=10,
                    color='green',
                    symbol='circle'
                ),
                text=['Start'],
                textposition='top center',
                name="Start"
            ))
            
            # End point
            fig.add_trace(go.Scatter3d(
                x=[path_x[-1]],
                y=[path_y[-1]],
                z=[path_z[-1]],
                mode='markers+text',
                marker=dict(
                    size=10,
                    color='red',
                    symbol='circle'
                ),
                text=['End'],
                textposition='top center',
                name="End"
            ))
        
        # Update layout
        fig.update_layout(
            title="Pathway Through 9³ Structure",
            scene=dict(
                xaxis_title="X",
                yaxis_title="Y",
                zaxis_title="Z",
                aspectmode='cube'
            ),
            width=figsize[0]*70,
            height=figsize[1]*70,
            margin=dict(l=0, r=0, b=0, t=30)
        )
        
        return fig
    
    def compare_pathway_strategies(self, start_coords, end_coords):
        """
        Compare different pathway strategies between two points
        
        Args:
            start_coords: Starting node coordinates
            end_coords: Ending node coordinates
            
        Returns:
            Dictionary with comparison results
        """
        # Find path with standard method (Dijkstra, no Tesla preference)
        standard_path, standard_resistance = self.find_tesla_path(
            start_coords, end_coords, prefer_dr9=False
        )
        
        # Find path with Tesla preference
        tesla_path, tesla_resistance = self.find_tesla_path(
            start_coords, end_coords, prefer_dr9=True
        )
        
        # Find path with optimal Tesla waypoints
        optimal_path, optimal_resistance = self.find_optimal_tesla_path(
            start_coords, end_coords
        )
        
        # Calculate metrics for each path
        standard_metrics = self.calculate_path_metrics(standard_path)
        tesla_metrics = self.calculate_path_metrics(tesla_path)
        optimal_metrics = self.calculate_path_metrics(optimal_path)
        
        # Calculate improvement percentages
        if standard_resistance > 0:
            tesla_improvement = ((standard_resistance - tesla_resistance) / standard_resistance) * 100
            optimal_improvement = ((standard_resistance - optimal_resistance) / standard_resistance) * 100
        else:
            tesla_improvement = 0
            optimal_improvement = 0
        
        return {
            "standard_path": standard_path,
            "standard_metrics": standard_metrics,
            "tesla_path": tesla_path,
            "tesla_metrics": tesla_metrics,
            "optimal_path": optimal_path,
            "optimal_metrics": optimal_metrics,
            "tesla_improvement": tesla_improvement,
            "optimal_improvement": optimal_improvement
        }


# Test functionality if run directly
if __name__ == "__main__":
    print("Testing Tesla Pathway Router")
    
    # Create router
    router = TeslaPathwayRouter()
    
    # Test path finding
    start = (0, 0, 0)
    end = (8, 8, 8)
    
    print(f"Finding pathway from {start} to {end}")
    path, resistance = router.find_optimal_tesla_path(start, end)
    
    print(f"Path length: {len(path)}")
    print(f"Total resistance: {resistance:.2f}")
    
    # Calculate metrics
    metrics = router.calculate_path_metrics(path)
    print(f"Tesla nodes: {metrics['tesla_nodes']} ({metrics['tesla_percentage']:.2f}%)")
    print(f"DR9 nodes: {metrics['dr9_nodes']} ({metrics['dr9_percentage']:.2f}%)")
    
    # Compare strategies
    comparison = router.compare_pathway_strategies(start, end)
    print(f"Tesla preference improvement: {comparison['tesla_improvement']:.2f}%")
    print(f"Optimal Tesla pathway improvement: {comparison['optimal_improvement']:.2f}%")