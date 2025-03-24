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
5. Predictive pre-interpolation with adaptive learning capabilities
6. Temporal pattern recognition for preemptive error correction
"""

import numpy as np
from typing import Dict, List, Tuple, Optional, Any, Callable, Set, Union
import scipy.special
import time
import json
from datetime import datetime
import os
from collections import defaultdict, deque


class ChebyshevInterpolator:
    """
    Implements Chebyshev polynomial interpolation for state space monitoring
    and error correction in tensor environments with predictive capabilities.
    
    The enhanced system includes:
    - Predictive pre-Chebyshev interpolation based on temporal flux analysis
    - Adaptive learning from historical correction data
    - Error signature recognition and classification
    - Preemptive error correction strategies
    - Self-optimizing convergence mechanisms
    """
    
    def __init__(self, dimension: int = 3, order: int = 3, enable_prediction: bool = True):
        """
        Initialize the Chebyshev interpolator with predictive capabilities.
        
        Args:
            dimension: The dimension of the state space
            order: The order of Chebyshev polynomials to use (default is 3 for three-point method)
            enable_prediction: Whether to enable predictive pre-interpolation (default: True)
        """
        self.dimension = dimension
        self.order = order
        self.nodes = {}  # State space nodes
        self.gradients = {}  # Cached gradients
        self.interpolation_points = {}  # Dynamic interpolation points
        
        # New attributes for predictive functionality
        self.enable_prediction = enable_prediction
        self.temporal_history = defaultdict(list)  # Node temporal history for prediction
        self.error_signatures = {}  # Cataloged error patterns
        self.correction_history = []  # Historical correction events
        self.flux_patterns = defaultdict(list)  # Temporal flux patterns
        self.prediction_accuracy = defaultdict(list)  # Track prediction accuracy
        self.predicted_states = {}  # Currently predicted future states
        self.prediction_horizon = 10  # How many time steps to predict ahead
        self.log_directory = "quantum_states/error_logs"
        
        # Create log directory if it doesn't exist
        os.makedirs(self.log_directory, exist_ok=True)
        
        self.confidence_thresholds = {
            'low': 0.5,
            'medium': 0.75,
            'high': 0.9
        }
        
        # Load historical data for adaptive learning if available
        if self.enable_prediction:
            self._load_historical_data()
        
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
        
        # If prediction is enabled, update node history and evaluate predictions
        if hasattr(self, 'enable_prediction') and self.enable_prediction:
            self.update_node_history(node_id)
            self.evaluate_prediction_accuracy(node_id)
        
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
        
    def _load_historical_data(self):
        """Load historical error correction data for adaptive learning"""
        log_file = os.path.join(self.log_directory, "correction_history.json")
        try:
            if os.path.exists(log_file):
                with open(log_file, 'r') as f:
                    data = json.load(f)
                    if 'correction_history' in data:
                        # Convert loaded data back to numpy arrays where needed
                        for entry in data['correction_history']:
                            if 'position' in entry:
                                entry['position'] = np.array(entry['position'])
                            if 'gradient' in entry:
                                entry['gradient'] = np.array(entry['gradient'])
                            if 'correction_vector' in entry:
                                entry['correction_vector'] = np.array(entry['correction_vector'])
                        self.correction_history = data['correction_history']
                        
                    if 'error_signatures' in data:
                        self.error_signatures = data['error_signatures']
        except (json.JSONDecodeError, OSError) as e:
            print(f"Error loading historical data: {e}")
            # Initialize with empty data rather than failing
            self.correction_history = []
            self.error_signatures = {}
    
    def _save_historical_data(self):
        """Save correction history and error signatures for future learning"""
        log_file = os.path.join(self.log_directory, "correction_history.json")
        try:
            # Convert numpy arrays to lists for JSON serialization
            serializable_history = []
            for entry in self.correction_history:
                serializable_entry = entry.copy()
                if 'position' in serializable_entry:
                    serializable_entry['position'] = serializable_entry['position'].tolist()
                if 'gradient' in serializable_entry:
                    serializable_entry['gradient'] = serializable_entry['gradient'].tolist()
                if 'correction_vector' in serializable_entry:
                    serializable_entry['correction_vector'] = serializable_entry['correction_vector'].tolist()
                serializable_history.append(serializable_entry)
            
            data = {
                'correction_history': serializable_history,
                'error_signatures': self.error_signatures
            }
            
            with open(log_file, 'w') as f:
                json.dump(data, f, indent=2)
        except (OSError, TypeError) as e:
            print(f"Error saving historical data: {e}")
    
    def predict_future_state(self, node_id: str, time_steps: int = 1) -> Tuple[Optional[np.ndarray], float]:
        """
        Predict future state of a node based on its temporal history and flux patterns.
        
        Args:
            node_id: The node ID to predict future state for
            time_steps: Number of time steps to predict into the future
            
        Returns:
            Tuple of (predicted_state, confidence)
        """
        if not self.enable_prediction or node_id not in self.nodes:
            return None, 0.0
            
        # Ensure we have enough history for this node
        if len(self.temporal_history.get(node_id, [])) < 3:
            return None, 0.0
            
        # Get temporal history for this node
        history = self.temporal_history[node_id]
        
        # Sort history by timestamp
        history.sort(key=lambda x: x['timestamp'])
        
        # Get the most recent states
        recent_states = [entry['state'] for entry in history[-3:]]
        recent_coherence = [entry['coherence'] for entry in history[-3:]]
        recent_timestamps = [entry['timestamp'] for entry in history[-3:]]
        
        # Convert timestamps to relative time deltas in seconds
        time_deltas = []
        for i in range(1, len(recent_timestamps)):
            delta = recent_timestamps[i] - recent_timestamps[i-1]
            # Convert to seconds
            delta_seconds = delta.astype('timedelta64[s]').astype(float)
            time_deltas.append(delta_seconds)
        
        # Calculate average time step
        avg_time_step = np.mean(time_deltas) if time_deltas else 1.0
        
        # Predict future state using Chebyshev extrapolation
        t_points = np.array([0, avg_time_step, 2 * avg_time_step])
        t_target = (2 + time_steps) * avg_time_step
        
        # Use Chebyshev polynomials for extrapolation
        t_cheb = np.array([np.cos(np.pi * (2*i+1) / 6) for i in range(3)])
        
        # Map time points to Chebyshev space [-1, 1]
        t_max = max(t_points) * 1.05
        t_mapped = 2 * (t_points / t_max) - 1
        t_target_mapped = 2 * (t_target / t_max) - 1
        
        # Check if target is outside valid range
        if t_target_mapped > 1.0:
            # Simple linear extrapolation for far future predictions
            slope = (recent_states[2] - recent_states[1]) / time_deltas[1]
            predicted_state = recent_states[2] + slope * (time_steps * avg_time_step)
            
            # Calculate confidence (decreases with distance into future)
            confidence = np.exp(-0.5 * time_steps)
            
            # Apply coherence trend
            coherence_trend = (recent_coherence[2] - recent_coherence[1]) / time_deltas[1]
            predicted_coherence = recent_coherence[2] + coherence_trend * (time_steps * avg_time_step)
            
            # Store prediction
            prediction_id = f"{node_id}_t{time_steps}"
            self.predicted_states[prediction_id] = {
                'node_id': node_id,
                'time_steps': time_steps,
                'state': predicted_state,
                'coherence': predicted_coherence,
                'confidence': confidence,
                'timestamp': np.datetime64('now'),
                'target_time': recent_timestamps[2] + np.timedelta64(int(time_steps * avg_time_step), 's')
            }
            
            return predicted_state, confidence
        
        # For shorter predictions, use more accurate Chebyshev extrapolation
        # Calculate Chebyshev basis
        T = [np.polynomial.chebyshev.chebval(t_mapped, [0]*(i) + [1]) for i in range(3)]
        
        # Solve for coefficients
        coeffs = np.linalg.lstsq(np.array(T).T, recent_states, rcond=None)[0]
        
        # Evaluate at target time
        T_target = [np.polynomial.chebyshev.chebval(t_target_mapped, [0]*(i) + [1]) for i in range(3)]
        predicted_state = np.zeros_like(recent_states[0])
        for i in range(len(coeffs)):
            predicted_state += coeffs[i] * T_target[i]
        
        # Calculate confidence based on extrapolation distance and coherence trend
        confidence = np.exp(-0.3 * time_steps)
        
        # Do the same for coherence
        coeffs_coherence = np.linalg.lstsq(np.array(T).T, recent_coherence, rcond=None)[0]
        predicted_coherence = np.sum([coeffs_coherence[i] * T_target[i] for i in range(len(coeffs_coherence))])
        
        # Store prediction
        prediction_id = f"{node_id}_t{time_steps}"
        self.predicted_states[prediction_id] = {
            'node_id': node_id,
            'time_steps': time_steps,
            'state': predicted_state,
            'coherence': predicted_coherence,
            'confidence': confidence,
            'timestamp': np.datetime64('now'),
            'target_time': recent_timestamps[2] + np.timedelta64(int(time_steps * avg_time_step), 's')
        }
        
        return predicted_state, confidence
    
    def adaptive_error_correction(self, node_id: str) -> Tuple[bool, float, Dict[str, Any]]:
        """
        Apply adaptive error correction using temporal pattern recognition and prediction.
        
        This enhanced correction uses both historical correction data and predicted future
        states to preemptively correct errors before they fully manifest.
        
        Args:
            node_id: ID of the node to correct
            
        Returns:
            Tuple of (success_status, improvement_amount, correction_details)
        """
        if node_id not in self.nodes:
            return False, 0.0, {'error': 'Node not found'}
            
        node = self.nodes[node_id]
        original_coherence = node['coherence']
        position = node['position']
        state = node['state']
        
        # Step 1: Calculate current gradient
        gradient = self.calculate_gradient(position)
        gradient_magnitude = np.linalg.norm(gradient)
        
        # Step 2: Check if we have a prediction for this node
        predicted_state = None
        prediction_confidence = 0.0
        prediction_id = f"{node_id}_t1"  # Look for 1-step prediction
        
        if prediction_id in self.predicted_states:
            prediction = self.predicted_states[prediction_id]
            age = np.datetime64('now') - prediction['timestamp']
            
            # Use prediction if it's fresh enough (< 5 seconds old)
            if age < np.timedelta64(5, 's'):
                predicted_state = prediction['state']
                prediction_confidence = prediction['confidence']
        
        # Step 3: Generate correction vector
        
        # Method A: Standard gradient-based correction
        grad_correction = np.zeros_like(gradient)
        if gradient_magnitude > 0.01:
            # Normalize gradient and scale by coherence gap
            normalized_gradient = gradient / gradient_magnitude
            coherence_gap = 1.0 - original_coherence
            grad_correction = normalized_gradient * coherence_gap * 0.1  # Small step
        
        # Method B: Prediction-based correction
        pred_correction = np.zeros_like(state)
        if predicted_state is not None and prediction_confidence > 0.5:
            # Check if predicted state has higher coherence
            predicted_coherence = self._calculate_coherence(predicted_state)
            if predicted_coherence > original_coherence:
                # Move toward predicted state
                pred_correction = (predicted_state - state) * 0.2  # Partial step
        
        # Method C: Historical pattern-based correction
        hist_correction = np.zeros_like(state)
        
        # Find similar past corrections
        similar_corrections = []
        for entry in self.correction_history:
            if 'error_signature' in entry and 'correction_vector' in entry:
                # Calculate signature similarity
                current_signature = self._generate_error_signature(node)
                similarity = self._calculate_signature_similarity(
                    current_signature, entry['error_signature'])
                
                if similarity > 0.7:  # High similarity threshold
                    similar_corrections.append((entry, similarity))
        
        # Use weighted average of similar historical corrections
        if similar_corrections:
            similar_corrections.sort(key=lambda x: x[1], reverse=True)
            top_corrections = similar_corrections[:3]  # Use top 3 similar corrections
            
            total_weight = sum(sim for _, sim in top_corrections)
            if total_weight > 0:
                for entry, similarity in top_corrections:
                    weight = similarity / total_weight
                    hist_correction += entry['correction_vector'] * weight
        
        # Combine correction methods with adaptive weighting
        # Initial weights
        method_weights = {
            'gradient': 0.4,
            'prediction': 0.3 * prediction_confidence,
            'historical': 0.3 * (1.0 if similar_corrections else 0.0)
        }
        
        # Normalize weights
        total_weight = sum(method_weights.values())
        if total_weight > 0:
            for key in method_weights:
                method_weights[key] /= total_weight
        
        # Apply weighted correction vector
        if isinstance(grad_correction, np.ndarray) and isinstance(state, np.ndarray):
            position_correction = grad_correction * method_weights['gradient']
        else:
            position_correction = np.zeros_like(position)
            
        state_correction = (
            pred_correction * method_weights['prediction'] +
            hist_correction * method_weights['historical']
        )
        
        # Apply position correction (in gradient direction)
        corrected_position = position + position_correction
        
        # Apply state correction
        corrected_state = state + state_correction
        
        # Normalize state if needed
        norm = np.linalg.norm(corrected_state)
        if norm > 0:
            corrected_state = corrected_state / norm
            
        # Calculate new coherence
        corrected_coherence = self._calculate_coherence(corrected_state)
        
        # Only apply if it improves coherence
        improvement = corrected_coherence - original_coherence
        success = improvement > 0.001  # Require meaningful improvement
        
        if success:
            # Update node with corrected state
            self.nodes[node_id]['state'] = corrected_state
            self.nodes[node_id]['position'] = corrected_position
            self.nodes[node_id]['coherence'] = corrected_coherence
            
            # Record this correction
            correction_entry = {
                'node_id': node_id,
                'timestamp': np.datetime64('now'),
                'position': position.copy(),
                'original_coherence': original_coherence,
                'corrected_coherence': corrected_coherence,
                'improvement': improvement,
                'gradient': gradient.copy(),
                'correction_vector': state_correction.copy(),
                'position_correction': position_correction.copy(),
                'method_weights': method_weights,
                'error_signature': self._generate_error_signature(node)
            }
            
            # Record in history
            self.correction_history.append(correction_entry)
            
            # Trim history if needed (keep last 1000 entries)
            if len(self.correction_history) > 1000:
                self.correction_history = self.correction_history[-1000:]
                
            # Update error signatures database
            self._update_error_signatures(correction_entry)
            
            # Save historical data periodically (every 10 corrections)
            if len(self.correction_history) % 10 == 0:
                self._save_historical_data()
        
        correction_details = {
            'original_coherence': original_coherence,
            'corrected_coherence': corrected_coherence,
            'improvement': improvement,
            'method_weights': method_weights,
            'success': success
        }
        
        return success, improvement, correction_details
    
    def _generate_error_signature(self, node: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate an error signature for classification and pattern matching.
        
        The signature captures essential characteristics of the error state
        to enable recognition of similar errors in the future.
        
        Args:
            node: The node data dictionary
            
        Returns:
            Error signature dictionary
        """
        # Extract key features
        coherence = node['coherence']
        state = node['state']
        
        # Calculate state statistics
        state_mean = np.mean(np.abs(state))
        state_std = np.std(np.abs(state))
        
        # Calculate spectral features using FFT if state is large enough
        spectral_features = {}
        if len(state) > 8:
            fft = np.fft.fft(state)
            # Use magnitude of frequency components
            fft_mag = np.abs(fft)
            # Get dominant frequencies
            dominant_indices = np.argsort(fft_mag)[-3:]  # Top 3 components
            
            spectral_features = {
                'dominant_freqs': dominant_indices.tolist(),
                'dominant_magnitudes': fft_mag[dominant_indices].tolist(),
                'spectral_centroid': np.average(np.arange(len(fft_mag)), weights=fft_mag)
            }
        
        # Calculate coherence trend if we have history
        coherence_trend = 0.0
        node_id = node.get('id', None)
        if node_id and node_id in self.temporal_history and len(self.temporal_history[node_id]) > 1:
            history = self.temporal_history[node_id]
            sorted_history = sorted(history, key=lambda x: x['timestamp'])
            if len(sorted_history) >= 2:
                last_coherence = sorted_history[-1]['coherence']
                prev_coherence = sorted_history[-2]['coherence']
                
                # Get timestamps and calculate time difference
                last_time = sorted_history[-1]['timestamp']
                prev_time = sorted_history[-2]['timestamp']
                time_diff = (last_time - prev_time).astype('timedelta64[s]').astype(float)
                
                if time_diff > 0:
                    coherence_trend = (last_coherence - prev_coherence) / time_diff
        
        # Assemble signature
        signature = {
            'coherence': coherence,
            'coherence_trend': coherence_trend,
            'state_mean': float(state_mean),
            'state_std': float(state_std),
            'state_entropy': float(-np.sum(np.abs(state)**2 * np.log(np.abs(state)**2 + 1e-10))),
            'timestamp': str(np.datetime64('now')),
        }
        
        # Add spectral features if available
        if spectral_features:
            signature.update(spectral_features)
            
        return signature
    
    def _update_error_signatures(self, correction_entry: Dict[str, Any]) -> None:
        """
        Update the error signatures database with a new correction entry.
        
        This builds up the system's knowledge base for pattern matching.
        
        Args:
            correction_entry: The correction data entry
        """
        if 'error_signature' not in correction_entry:
            return
            
        signature = correction_entry['error_signature']
        
        # Create a signature hash for indexing
        signature_str = json.dumps(signature, sort_keys=True)
        import hashlib
        signature_hash = hashlib.md5(signature_str.encode()).hexdigest()
        
        # Check if we already have this signature type
        if signature_hash in self.error_signatures:
            # Update existing signature record
            record = self.error_signatures[signature_hash]
            record['occurrence_count'] += 1
            record['total_improvement'] += correction_entry['improvement']
            record['avg_improvement'] = record['total_improvement'] / record['occurrence_count']
            
            # Update correction vector (rolling average)
            alpha = 0.2  # Learning rate
            record['correction_vector'] = (
                (1 - alpha) * np.array(record['correction_vector']) + 
                alpha * correction_entry['correction_vector']
            ).tolist()
            
            # Update last seen timestamp
            record['last_seen'] = str(np.datetime64('now'))
            
        else:
            # Create new signature record
            self.error_signatures[signature_hash] = {
                'signature': signature,
                'correction_vector': correction_entry['correction_vector'].tolist(),
                'occurrence_count': 1,
                'total_improvement': correction_entry['improvement'],
                'avg_improvement': correction_entry['improvement'],
                'first_seen': str(np.datetime64('now')),
                'last_seen': str(np.datetime64('now'))
            }
    
    def _calculate_signature_similarity(self, sig1: Dict[str, Any], sig2: Dict[str, Any]) -> float:
        """
        Calculate similarity between two error signatures.
        
        Args:
            sig1: First error signature
            sig2: Second error signature
            
        Returns:
            Similarity score between 0 and 1
        """
        # Common numeric features to compare
        features = ['coherence', 'state_mean', 'state_std', 'state_entropy']
        
        # Optional spectral features
        spectral_features = ['spectral_centroid']
        
        # Calculate weighted feature distance
        total_weight = 0
        weighted_similarity = 0
        
        # Feature weights
        weights = {
            'coherence': 3.0,
            'coherence_trend': 2.0,
            'state_mean': 1.0,
            'state_std': 1.0,
            'state_entropy': 1.5,
            'spectral_centroid': 2.0
        }
        
        # Compare common features
        for feature in features:
            if feature in sig1 and feature in sig2:
                # Get feature values, ensuring they're floats
                val1 = float(sig1[feature])
                val2 = float(sig2[feature])
                
                # Calculate normalized feature distance (0-1)
                if feature == 'coherence':
                    # Coherence is already in [0, 1]
                    feature_diff = abs(val1 - val2)
                    feature_sim = 1.0 - feature_diff
                else:
                    # For other features, use relative difference
                    # Avoid division by zero
                    denom = max(abs(val1), abs(val2), 1e-6)
                    feature_diff = abs(val1 - val2) / denom
                    feature_sim = np.exp(-3 * feature_diff)  # Exponential similarity
                
                weight = weights.get(feature, 1.0)
                weighted_similarity += feature_sim * weight
                total_weight += weight
        
        # Compare trend if available
        if 'coherence_trend' in sig1 and 'coherence_trend' in sig2:
            trend1 = float(sig1['coherence_trend'])
            trend2 = float(sig2['coherence_trend'])
            
            # Check if trends have same sign (direction)
            same_direction = (trend1 * trend2 > 0) or (abs(trend1) < 1e-6 and abs(trend2) < 1e-6)
            
            # Similarity based on direction and magnitude
            if same_direction:
                # For same direction, look at magnitude difference
                trend_max = max(abs(trend1), abs(trend2), 1e-6)
                trend_diff = abs(abs(trend1) - abs(trend2)) / trend_max
                trend_sim = np.exp(-2 * trend_diff)
            else:
                # Different directions are very dissimilar
                trend_sim = 0.1
                
            weighted_similarity += trend_sim * weights['coherence_trend']
            total_weight += weights['coherence_trend']
        
        # Compare spectral features if available
        for feature in spectral_features:
            if feature in sig1 and feature in sig2:
                val1 = float(sig1[feature])
                val2 = float(sig2[feature])
                
                # Normalize the difference
                denom = max(abs(val1), abs(val2), 1e-6)
                feature_diff = abs(val1 - val2) / denom
                feature_sim = np.exp(-2 * feature_diff)
                
                weight = weights.get(feature, 1.0)
                weighted_similarity += feature_sim * weight
                total_weight += weight
                
        # Special handling for dominant frequencies if available
        if ('dominant_freqs' in sig1 and 'dominant_freqs' in sig2 and
            'dominant_magnitudes' in sig1 and 'dominant_magnitudes' in sig2):
            
            # Calculate overlap in dominant frequencies
            freqs1 = set(sig1['dominant_freqs'])
            freqs2 = set(sig2['dominant_freqs'])
            
            # Jaccard similarity for frequency sets
            if freqs1 or freqs2:  # Avoid empty sets
                overlap = len(freqs1.intersection(freqs2))
                union = len(freqs1.union(freqs2))
                freq_sim = overlap / union if union > 0 else 0.0
                
                weighted_similarity += freq_sim * 2.0
                total_weight += 2.0
        
        # Calculate final similarity
        if total_weight > 0:
            return weighted_similarity / total_weight
        return 0.0
        
    def update_node_history(self, node_id: str):
        """
        Update temporal history for a node, enabling future predictions.
        
        Args:
            node_id: ID of the node to update
        """
        if node_id not in self.nodes:
            return
            
        node = self.nodes[node_id]
        
        # Create history entry
        history_entry = {
            'timestamp': node['timestamp'],
            'state': node['state'].copy(),
            'coherence': node['coherence'],
            'position': node['position'].copy()
        }
        
        # Add to history
        self.temporal_history[node_id].append(history_entry)
        
        # Limit history size (keep last 20 entries)
        if len(self.temporal_history[node_id]) > 20:
            self.temporal_history[node_id] = self.temporal_history[node_id][-20:]
            
        # Generate prediction if we have enough history
        if self.enable_prediction and len(self.temporal_history[node_id]) >= 3:
            for t in range(1, self.prediction_horizon + 1):
                self.predict_future_state(node_id, time_steps=t)
                
    def evaluate_prediction_accuracy(self, node_id: str):
        """
        Evaluate accuracy of past predictions for a node.
        
        This is used to adaptively improve the prediction system over time.
        
        Args:
            node_id: ID of the node to evaluate
        """
        if node_id not in self.nodes or node_id not in self.temporal_history:
            return
            
        # Get current state
        current_state = self.nodes[node_id]['state']
        current_timestamp = self.nodes[node_id]['timestamp']
        
        # Check if we have past predictions for this node
        predictions_to_evaluate = []
        for pred_id, prediction in list(self.predicted_states.items()):
            if prediction['node_id'] == node_id:
                # Check if this prediction's target time has passed
                time_diff = current_timestamp - prediction['target_time']
                
                # If prediction was for a time that has now passed
                if time_diff >= np.timedelta64(0, 's'):
                    predictions_to_evaluate.append((pred_id, prediction))
        
        # Evaluate each prediction
        for pred_id, prediction in predictions_to_evaluate:
            predicted_state = prediction['state']
            
            # Calculate prediction error
            if isinstance(predicted_state, np.ndarray) and isinstance(current_state, np.ndarray):
                # Use vector distance for error
                error = np.linalg.norm(predicted_state - current_state)
                
                # Calculate relative error (normalized)
                norm_current = np.linalg.norm(current_state)
                relative_error = error / norm_current if norm_current > 0 else 1.0
                
                # Convert to accuracy score (0-1)
                accuracy = np.exp(-relative_error)
                
                # Record accuracy for this time horizon
                time_steps = prediction['time_steps']
                self.prediction_accuracy[time_steps].append(accuracy)
                
                # Limit history size
                if len(self.prediction_accuracy[time_steps]) > 100:
                    self.prediction_accuracy[time_steps] = self.prediction_accuracy[time_steps][-100:]
                    
            # Remove evaluated prediction
            del self.predicted_states[pred_id]
    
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
                'convergence_points': [],
                'predicted_states': []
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
            'convergence_points': conv_points_data,
            'predicted_states': self._get_predicted_states_visualization()
        }
        
    def _get_predicted_states_visualization(self) -> List[Dict[str, Any]]:
        """
        Get visualization data for predicted states
        
        Returns:
            List of predicted state visualization data
        """
        predicted_states = []
        
        # If prediction is not enabled, return empty list
        if not hasattr(self, 'enable_prediction') or not self.enable_prediction:
            return predicted_states
            
        # Get all predictions
        for pred_id, prediction in self.predicted_states.items():
            # Skip old predictions
            age = np.datetime64('now') - prediction['timestamp']
            if age > np.timedelta64(10, 's'):  # Only show recent predictions
                continue
                
            # Get source node
            node_id = prediction['node_id']
            if node_id not in self.nodes:
                continue
                
            # Get node position for base of prediction arrow
            source_pos = self.nodes[node_id]['position']
            source_pos_3d = source_pos[:min(3, self.dimension)]
            if len(source_pos_3d) < 3:
                source_pos_3d = np.append(source_pos_3d, np.zeros(3 - len(source_pos_3d)))
                
            # Since we don't have a position for the predicted state,
            # we'll create a position slightly offset from the source
            # in a direction based on the state difference
            state_diff = prediction['state'] - self.nodes[node_id]['state']
            # Normalize and scale
            state_diff_norm = np.linalg.norm(state_diff)
            if state_diff_norm > 0:
                direction = state_diff / state_diff_norm
            else:
                # If no direction, use a random one
                direction = np.random.randn(len(state_diff))
                direction = direction / np.linalg.norm(direction)
                
            # Use first 3 dimensions for direction visualization
            direction_3d = direction[:min(3, self.dimension)]
            if len(direction_3d) < 3:
                direction_3d = np.append(direction_3d, np.zeros(3 - len(direction_3d)))
                
            # Scale based on time steps
            time_steps = prediction['time_steps']
            scale = 0.2 * time_steps  # Adjust scale factor as needed
            
            # Calculate target position
            target_pos_3d = source_pos_3d + direction_3d * scale
            
            # Add to visualization data
            predicted_states.append({
                'id': pred_id,
                'source_node': node_id,
                'source_position': source_pos_3d.tolist(),
                'target_position': target_pos_3d.tolist(),
                'confidence': float(prediction['confidence']),
                'coherence': float(prediction['coherence']),
                'time_steps': int(time_steps)
            })
            
        return predicted_states