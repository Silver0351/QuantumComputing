"""
Chebyshev Interpolation for State Space Monitoring

This module implements advanced Chebyshev polynomial-based interpolation
techniques for monitoring state spaces in holographic environments. It allows
for dynamic adjustment and monitoring of quantum and tensor states through
high-precision 3-point Chebyshev interpolation.

The interpolation system creates a topological gradient mapping that enables:
1. Robust error correction without causing quantum state collapse
2. Real-time state space monitoring with minimal computational overhead
3. Dynamic node creation for accessing any point in the state space
4. Tensor gradient convergence analysis for maintaining system coherence
"""

import numpy as np
from typing import Dict, List, Tuple, Optional, Any, Callable
import scipy.special


class ChebyshevInterpolator:
    """
    Implements Chebyshev polynomial interpolation for state space monitoring
    and error correction in tensor environments.
    """
    
    def __init__(self, dimension: int = 3, order: int = 3):
        """
        Initialize the Chebyshev interpolator.
        
        Args:
            dimension: The dimension of the state space
            order: The order of Chebyshev polynomials to use (default is 3 for three-point method)
        """
        self.dimension = dimension
        self.order = order
        self.nodes = {}  # State space nodes
        self.gradients = {}  # Cached gradients
        self.interpolation_points = {}  # Dynamic interpolation points
        
    def add_node(self, node_id: str, position: np.ndarray, state: np.ndarray) -> bool:
        """
        Add a node to the state space.
        
        Args:
            node_id: Unique identifier for the node
            position: Position coordinates in state space (n-dimensional)
            state: Quantum/tensor state at this position
            
        Returns:
            Success status
        """
        if len(position) != self.dimension:
            raise ValueError(f"Position must have {self.dimension} dimensions")
            
        self.nodes[node_id] = {
            'position': position,
            'state': state,
            'timestamp': np.datetime64('now'),
            'connections': set(),
            'coherence': self._calculate_coherence(state)
        }
        
        # Update connections with nearby nodes for gradient calculation
        self._update_connections(node_id)
        
        return True
        
    def _calculate_coherence(self, state: np.ndarray) -> float:
        """
        Calculate coherence of a quantum/tensor state.
        
        Args:
            state: Quantum state vector or tensor
            
        Returns:
            Coherence measure between 0 and 1
        """
        # For quantum states (vectors), calculate purity
        if state.ndim == 1:
            # Ensure it's normalized
            norm = np.linalg.norm(state)
            if norm > 0:
                state = state / norm
            # Create density matrix and calculate purity
            density_matrix = np.outer(state, state.conj())
            return np.real(np.trace(density_matrix @ density_matrix))
        
        # For tensor states, use tensor contraction
        elif state.ndim > 1:
            # Normalize the tensor
            norm = np.sqrt(np.sum(np.abs(state)**2))
            if norm > 0:
                state = state / norm
            # Use tensor contraction for coherence measure
            coherence = np.abs(np.tensordot(state, np.conj(state), axes=state.ndim))
            return np.real(coherence)
            
        return 0.0
        
    def _update_connections(self, node_id: str) -> None:
        """
        Update connections between nodes based on proximity in state space.
        
        Args:
            node_id: Node for which to update connections
        """
        if node_id not in self.nodes:
            return
            
        position = self.nodes[node_id]['position']
        
        # Find nearby nodes
        for other_id, other_node in self.nodes.items():
            if other_id == node_id:
                continue
                
            # Calculate distance
            distance = np.linalg.norm(position - other_node['position'])
            
            # Connect if within threshold (adaptive based on node density)
            connection_threshold = self._calculate_connection_threshold()
            if distance <= connection_threshold:
                self.nodes[node_id]['connections'].add(other_id)
                self.nodes[other_id]['connections'].add(node_id)
    
    def _calculate_connection_threshold(self) -> float:
        """
        Calculate adaptive connection threshold based on node density.
        
        Returns:
            Distance threshold for node connections
        """
        if len(self.nodes) < 2:
            return 1.0  # Default threshold
            
        # Calculate average spacing between nodes
        positions = np.array([node['position'] for node in self.nodes.values()])
        if len(positions) > 1:
            # Use k-nearest neighbors approach
            k = min(3, len(positions) - 1)
            distances = []
            for i in range(len(positions)):
                dist_i = [np.linalg.norm(positions[i] - positions[j]) 
                         for j in range(len(positions)) if i != j]
                dist_i.sort()
                distances.extend(dist_i[:k])
            
            avg_distance = np.mean(distances)
            return avg_distance * 1.5  # Use 1.5x the average as threshold
            
        return 1.0
    
    def interpolate(self, position: np.ndarray) -> Tuple[np.ndarray, float]:
        """
        Interpolate state at a given position using Chebyshev polynomials.
        
        Args:
            position: Position in state space where interpolation is needed
            
        Returns:
            Tuple of (interpolated_state, confidence)
        """
        if len(position) != self.dimension:
            raise ValueError(f"Position must have {self.dimension} dimensions")
            
        # Find nearest nodes to use for interpolation
        nearest_nodes = self._find_nearest_nodes(position, k=self.order)
        
        if len(nearest_nodes) < self.order:
            # Not enough points for proper interpolation
            if len(nearest_nodes) > 0:
                # Just return nearest state if we don't have enough points
                return (self.nodes[nearest_nodes[0]]['state'], 0.5)
            return (None, 0.0)
            
        # Generate Chebyshev interpolation
        return self._chebyshev_interpolate(position, nearest_nodes)
    
    def _find_nearest_nodes(self, position: np.ndarray, k: int = 3) -> List[str]:
        """
        Find k nearest nodes to the given position.
        
        Args:
            position: Target position
            k: Number of nearest neighbors to find
            
        Returns:
            List of node IDs
        """
        if not self.nodes:
            return []
            
        # Calculate distances to all nodes
        distances = [(node_id, np.linalg.norm(position - node['position'])) 
                    for node_id, node in self.nodes.items()]
        
        # Sort by distance and return k nearest
        distances.sort(key=lambda x: x[1])
        return [node_id for node_id, _ in distances[:k]]
        
    def _chebyshev_interpolate(self, position: np.ndarray, node_ids: List[str]) -> Tuple[np.ndarray, float]:
        """
        Perform Chebyshev polynomial interpolation.
        
        Args:
            position: Target position
            node_ids: IDs of nodes to use for interpolation
            
        Returns:
            Tuple of (interpolated_state, confidence)
        """
        # Extract positions and states
        positions = np.array([self.nodes[node_id]['position'] for node_id in node_ids])
        states = [self.nodes[node_id]['state'] for node_id in node_ids]
        
        # Check for consistent state shapes
        state_shape = states[0].shape
        if not all(state.shape == state_shape for state in states):
            # States have inconsistent shapes, can't interpolate
            return (states[0], 0.1)
            
        # Calculate distances to interpolation nodes
        distances = [np.linalg.norm(position - pos) for pos in positions]
        
        # Chebyshev nodes in [-1, 1] interval
        x_cheb = np.array([np.cos(np.pi * (2*i+1) / (2*len(node_ids))) for i in range(len(node_ids))])
        
        # Map distances to [-1, 1] for Chebyshev polynomials
        max_dist = max(distances) * 1.05  # Add 5% margin
        x_mapped = np.array([1 - 2*d/max_dist for d in distances])
        
        # Sort everything by the mapped x values
        sorted_indices = np.argsort(x_mapped)
        x_mapped = x_mapped[sorted_indices]
        states = [states[i] for i in sorted_indices]
        
        # Compute Chebyshev basis functions
        T = [np.polynomial.chebyshev.chebval(x_mapped, [0]*(i) + [1]) for i in range(len(node_ids))]
        
        # Compute interpolation coefficients
        coeffs = np.linalg.lstsq(np.array(T).T, states, rcond=None)[0]
        
        # Map target position to Chebyshev space
        # We use a simplified approach for mapping the multidimensional position
        target_distances = [np.linalg.norm(position - pos) for pos in positions]
        target_x = 1 - 2*min(target_distances)/max_dist
        
        # Evaluate Chebyshev polynomials at target position
        T_target = [np.polynomial.chebyshev.chebval(target_x, [0]*(i) + [1]) for i in range(len(node_ids))]
        
        # Compute interpolated state
        interpolated_state = np.zeros_like(states[0])
        for i in range(len(coeffs)):
            interpolated_state += coeffs[i] * T_target[i]
            
        # Calculate confidence based on distance and regularity of nodes
        distance_factor = np.exp(-min(target_distances))
        regularity_factor = self._calculate_node_regularity(positions)
        confidence = distance_factor * regularity_factor
        
        # Add this interpolation point to our cache
        point_id = f"interp_{len(self.interpolation_points)}"
        self.interpolation_points[point_id] = {
            'position': position,
            'state': interpolated_state,
            'timestamp': np.datetime64('now'),
            'confidence': confidence,
            'source_nodes': node_ids
        }
        
        return (interpolated_state, confidence)
    
    def _calculate_node_regularity(self, positions: np.ndarray) -> float:
        """
        Calculate regularity of node distribution for confidence estimation.
        
        Args:
            positions: Node positions used for interpolation
            
        Returns:
            Regularity metric between 0 and 1
        """
        if len(positions) < 2:
            return 0.5
            
        # Calculate all pairwise distances
        distances = []
        for i in range(len(positions)):
            for j in range(i+1, len(positions)):
                distances.append(np.linalg.norm(positions[i] - positions[j]))
                
        # Calculate coefficient of variation (normalized standard deviation)
        mean_dist = np.mean(distances)
        if mean_dist > 0:
            std_dist = np.std(distances)
            cv = std_dist / mean_dist
            
            # Convert to regularity measure (lower CV = more regular)
            regularity = np.exp(-2 * cv)
            return regularity
            
        return 0.5
    
    def calculate_gradient(self, position: np.ndarray) -> np.ndarray:
        """
        Calculate the gradient of the state space at a given position.
        
        Args:
            position: Position in state space
            
        Returns:
            Gradient vector (direction of steepest change)
        """
        if len(position) != self.dimension:
            raise ValueError(f"Position must have {self.dimension} dimensions")
            
        # See if we have cached gradient
        position_key = tuple(position)
        if position_key in self.gradients:
            gradient_data = self.gradients[position_key]
            # Check if gradient is fresh enough (< 1 second old)
            age = np.datetime64('now') - gradient_data['timestamp']
            if age < np.timedelta64(1, 's'):
                return gradient_data['gradient']
        
        # Find nearest nodes for gradient calculation
        nearest_nodes = self._find_nearest_nodes(position, k=self.order + 2)
        
        if len(nearest_nodes) < 2:
            # Not enough points for gradient
            return np.zeros(self.dimension)
            
        # Extract node positions and coherence values
        positions = np.array([self.nodes[node_id]['position'] for node_id in nearest_nodes])
        coherence = np.array([self.nodes[node_id]['coherence'] for node_id in nearest_nodes])
        
        # Fit a linear model to estimate the gradient
        A = np.column_stack([positions, np.ones(len(positions))])
        b = coherence
        
        try:
            # Solve for coefficients (first 'dimension' coefficients are the gradient)
            coeffs, residuals, rank, s = np.linalg.lstsq(A, b, rcond=None)
            gradient = coeffs[:self.dimension]
            
            # Cache this gradient
            self.gradients[position_key] = {
                'gradient': gradient,
                'timestamp': np.datetime64('now'),
                'residual': residuals[0] if len(residuals) > 0 else 0
            }
            
            return gradient
            
        except np.linalg.LinAlgError:
            # Fallback if linear system is singular
            return np.zeros(self.dimension)
    
    def find_convergence_points(self) -> List[Tuple[np.ndarray, float]]:
        """
        Find convergence points in the tensor gradient field.
        
        Returns:
            List of (position, convergence_strength) tuples
        """
        if len(self.nodes) < 3:
            return []
            
        # Sample positions in the state space
        positions = np.array([node['position'] for node in self.nodes.values()])
        
        # Calculate bounds of the state space
        min_pos = np.min(positions, axis=0)
        max_pos = np.max(positions, axis=0)
        
        # Generate grid points for gradient analysis
        grid_points = []
        samples_per_dim = max(3, min(5, len(self.nodes) // 2))
        
        # For 3D, this creates a grid of sample points
        ranges = [np.linspace(min_pos[i], max_pos[i], samples_per_dim) for i in range(self.dimension)]
        grid_indices = np.array(np.meshgrid(*ranges)).T.reshape(-1, self.dimension)
        
        # Calculate gradient at each grid point
        convergence_points = []
        for point in grid_indices:
            gradient = self.calculate_gradient(point)
            
            # Check gradient magnitude - small gradient suggests convergence point
            magnitude = np.linalg.norm(gradient)
            if magnitude < 0.1:  # Threshold for convergence
                # Estimate convergence strength based on divergence of nearby gradients
                convergence_strength = self._estimate_convergence_strength(point)
                convergence_points.append((point, convergence_strength))
                
        return sorted(convergence_points, key=lambda x: x[1], reverse=True)
    
    def _estimate_convergence_strength(self, position: np.ndarray) -> float:
        """
        Estimate the convergence strength at a potential convergence point.
        
        Args:
            position: Position to evaluate
            
        Returns:
            Convergence strength between 0 and 1
        """
        # Get nearest nodes
        nearest_nodes = self._find_nearest_nodes(position, k=min(6, len(self.nodes)))
        
        if len(nearest_nodes) < 3:
            return 0.0
            
        # Calculate gradients at these nodes
        gradients = []
        for node_id in nearest_nodes:
            node_pos = self.nodes[node_id]['position']
            gradients.append(self.calculate_gradient(node_pos))
            
        # Calculate average gradient magnitude
        magnitudes = [np.linalg.norm(g) for g in gradients]
        avg_magnitude = np.mean(magnitudes)
        
        # Calculate how much gradients point toward the candidate position
        inward_factors = []
        for i, node_id in enumerate(nearest_nodes):
            node_pos = self.nodes[node_id]['position']
            # Vector from node to candidate position
            direction = position - node_pos
            direction_norm = np.linalg.norm(direction)
            
            if direction_norm > 0:
                direction = direction / direction_norm
                # Dot product of gradient and direction (negative means pointing inward)
                inward = -np.dot(gradients[i], direction)
                inward_factors.append(max(0, inward))
                
        # Average inward factor
        avg_inward = np.mean(inward_factors) if inward_factors else 0
        
        # Combine factors for convergence strength
        return max(0, min(1, avg_inward * (1 - avg_magnitude)))
    
    def create_dynamic_node(self, position: np.ndarray) -> Optional[str]:
        """
        Create a dynamic node at specified position through interpolation.
        
        Args:
            position: Position for the new dynamic node
            
        Returns:
            Node ID if successful, None otherwise
        """
        # Interpolate state at this position
        interpolated_state, confidence = self.interpolate(position)
        
        if interpolated_state is None or confidence < 0.2:
            return None
            
        # Create new dynamic node
        node_id = f"dyn_{len(self.nodes)}"
        self.add_node(node_id, position, interpolated_state)
        
        # Mark as dynamic
        self.nodes[node_id]['is_dynamic'] = True
        self.nodes[node_id]['confidence'] = confidence
        
        return node_id
    
    def correct_coherence(self, node_id: str) -> Tuple[bool, float]:
        """
        Apply coherence correction to a node using three-point Chebyshev interpolation.
        
        Args:
            node_id: ID of the node to correct
            
        Returns:
            Tuple of (success_status, improvement_amount)
        """
        if node_id not in self.nodes:
            return (False, 0.0)
            
        # Get current state and coherence
        node = self.nodes[node_id]
        original_coherence = node['coherence']
        position = node['position']
        
        # Find nearest nodes excluding this one
        all_nodes = list(self.nodes.keys())
        other_nodes = [n for n in all_nodes if n != node_id]
        if len(other_nodes) < self.order:
            return (False, 0.0)
            
        # Calculate distances to other nodes
        distances = [(n, np.linalg.norm(position - self.nodes[n]['position'])) 
                   for n in other_nodes]
        distances.sort(key=lambda x: x[1])
        
        # Get nearest neighbors
        nearest_nodes = [n for n, _ in distances[:self.order]]
        
        # Interpolate to get corrected state
        corrected_state, confidence = self._chebyshev_interpolate(position, nearest_nodes)
        
        if confidence < 0.3:
            return (False, 0.0)
            
        # Blend original and corrected states based on confidence
        blend_factor = min(0.8, confidence)  # Cap at 80% to preserve some original
        blended_state = (1 - blend_factor) * node['state'] + blend_factor * corrected_state
        
        # Normalize the blended state
        norm = np.linalg.norm(blended_state)
        if norm > 0:
            blended_state = blended_state / norm
            
        # Calculate new coherence
        new_coherence = self._calculate_coherence(blended_state)
        
        # Only update if it improves coherence
        if new_coherence > original_coherence:
            improvement = new_coherence - original_coherence
            
            # Update the node
            self.nodes[node_id]['state'] = blended_state
            self.nodes[node_id]['coherence'] = new_coherence
            self.nodes[node_id]['timestamp'] = np.datetime64('now')
            self.nodes[node_id]['correction_applied'] = True
            
            return (True, improvement)
            
        return (False, 0.0)
    
    def get_state_space_metrics(self) -> Dict[str, float]:
        """
        Calculate overall metrics for the state space.
        
        Returns:
            Dictionary of metrics including coherence, stability, uniformity,
            connectivity, and interpolation quality.
        """
        if not self.nodes:
            return {
                'coherence': 0.0,
                'stability': 0.0,
                'uniformity': 0.0,
                'connectivity': 0.0,
                'interpolation_quality': 0.0
            }
            
        # Average coherence
        coherence_values = [node['coherence'] for node in self.nodes.values()]
        avg_coherence = np.mean(coherence_values)
        
        # Stability (low variance in coherence)
        # Avoid potentially unstable behavior with very small coherence value sets
        if len(coherence_values) < 2:
            stability = 0.95  # Default to high stability with insufficient data
        else:
            coherence_std = np.std(coherence_values)
            # Normalize to 0-1 range with exponential decay for better visualization
            stability = np.exp(-2.0 * coherence_std)
            # Ensure it stays in valid range
            stability = max(0.0, min(1.0, stability))
        
        # Uniformity of node distribution
        positions = np.array([node['position'] for node in self.nodes.values()])
        uniformity = self._calculate_node_regularity(positions)
        
        # Connectivity (average number of connections per node)
        avg_connections = np.mean([len(node['connections']) for node in self.nodes.values()])
        max_possible = len(self.nodes) - 1
        connectivity = avg_connections / max_possible if max_possible > 0 else 0
        
        # Interpolation quality based on confidence of interpolation points
        interp_confidences = [point['confidence'] for point in self.interpolation_points.values()]
        interp_quality = np.mean(interp_confidences) if interp_confidences else 0.5
        
        return {
            'coherence': float(avg_coherence),
            'stability': float(stability),
            'uniformity': float(uniformity),
            'connectivity': float(connectivity),
            'interpolation_quality': float(interp_quality)
        }
    
    def get_visualization_data(self) -> Dict[str, Any]:
        """
        Get data for visualizing the state space.
        
        Returns:
            Dictionary with visualization data
        """
        # Node positions and properties
        node_positions = np.array([node['position'] for node in self.nodes.values()])
        
        # Must have at least one node
        if len(node_positions) == 0:
            return {
                'nodes': [],
                'connections': [],
                'interpolation_points': [],
                'gradients': [],
                'convergence_points': []
            }
            
        # Ensure 3D visualization even if using higher dimensions
        vis_positions = node_positions[:, :min(3, self.dimension)]
        if vis_positions.shape[1] < 3:
            # Pad with zeros if dimension < 3
            padding = np.zeros((vis_positions.shape[0], 3 - vis_positions.shape[1]))
            vis_positions = np.hstack((vis_positions, padding))
            
        # Node data
        nodes = []
        node_ids = list(self.nodes.keys())
        for i, node_id in enumerate(node_ids):
            node = self.nodes[node_id]
            nodes.append({
                'id': node_id,
                'position': vis_positions[i].tolist(),
                'coherence': float(node['coherence']),
                'is_dynamic': node.get('is_dynamic', False),
                'confidence': node.get('confidence', 1.0) if node.get('is_dynamic', False) else 1.0
            })
            
        # Connection data
        connections = []
        for i, node_id in enumerate(node_ids):
            node = self.nodes[node_id]
            for connected_id in node['connections']:
                if node_id < connected_id:  # Avoid duplicates
                    j = node_ids.index(connected_id)
                    connections.append({
                        'source': i,
                        'target': j,
                        'strength': 1.0  # Could be calculated based on coherence
                    })
                    
        # Interpolation points
        interp_points = []
        for point_id, point in self.interpolation_points.items():
            # Get 3D visualization position
            pos = point['position'][:min(3, self.dimension)]
            if len(pos) < 3:
                pos = np.append(pos, np.zeros(3 - len(pos)))
                
            interp_points.append({
                'id': point_id,
                'position': pos.tolist(),
                'confidence': float(point['confidence'])
            })
            
        # Sample gradients
        gradients = []
        # Get bounds
        if len(vis_positions) > 0:
            min_pos = np.min(vis_positions, axis=0)
            max_pos = np.max(vis_positions, axis=0)
            
            # Sample points in a grid
            sample_count = min(8, max(2, len(self.nodes)))
            x_range = np.linspace(min_pos[0], max_pos[0], sample_count)
            y_range = np.linspace(min_pos[1], max_pos[1], sample_count)
            z_range = np.linspace(min_pos[2], max_pos[2], sample_count)
            
            for x in x_range[::2]:  # Skip every other for clarity
                for y in y_range[::2]:
                    for z in z_range[::2]:
                        pos = np.array([x, y, z])
                        # Pad if dimension > 3
                        if self.dimension > 3:
                            pos = np.append(pos, np.zeros(self.dimension - 3))
                            
                        # Calculate gradient
                        grad = self.calculate_gradient(pos)
                        # Use only first 3 dimensions for visualization
                        grad_vis = grad[:min(3, self.dimension)]
                        if len(grad_vis) < 3:
                            grad_vis = np.append(grad_vis, np.zeros(3 - len(grad_vis)))
                            
                        gradients.append({
                            'position': pos[:3].tolist(),
                            'direction': grad_vis.tolist(),
                            'magnitude': float(np.linalg.norm(grad))
                        })
        
        # Convergence points
        convergence_points = self.find_convergence_points()
        conv_points_data = []
        
        for pos, strength in convergence_points:
            # Get 3D visualization position
            pos_vis = pos[:min(3, self.dimension)]
            if len(pos_vis) < 3:
                pos_vis = np.append(pos_vis, np.zeros(3 - len(pos_vis)))
                
            conv_points_data.append({
                'position': pos_vis.tolist(),
                'strength': float(strength)
            })
            
        return {
            'nodes': nodes,
            'connections': connections,
            'interpolation_points': interp_points,
            'gradients': gradients[:25],  # Limit for visualization clarity
            'convergence_points': conv_points_data
        }