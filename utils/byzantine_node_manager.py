"""
Byzantine Fault Tolerant Node Manager for Distributed Chebyshev Interpolation

This module implements Byzantine fault tolerance mechanisms for distributed
state space monitoring using Chebyshev interpolation across multiple nodes.
The system enables parallel processing of gradient calculations with built-in
consensus mechanisms to ensure accuracy and resilience.

Key features:
1. Node chunking for distributed state space monitoring
2. Byzantine consensus for gradient calculation verification
3. Redundancy management for fault tolerance
4. Parallel interpolation with consolidated results
5. Integration with existing Chebyshev interpolator and gradient cache
"""

import numpy as np
import time
import uuid
import random
import hashlib
from typing import Dict, List, Tuple, Set, Optional, Any, Callable
from dataclasses import dataclass, field
from enum import Enum
import threading
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, 
                   format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class NodeStatus(Enum):
    """Status of a Byzantine node"""
    ACTIVE = "active"
    SUSPECT = "suspect"
    FAULTY = "faulty"
    DISCONNECTED = "disconnected"


@dataclass
class ByzantineNode:
    """Represents a node in the Byzantine fault-tolerant network"""
    node_id: str
    state_space_region: Tuple[np.ndarray, np.ndarray]  # (min_bounds, max_bounds)
    neighbors: Set[str] = field(default_factory=set)
    status: NodeStatus = NodeStatus.ACTIVE
    error_count: int = 0
    last_active: float = field(default_factory=time.time)
    calculation_times: List[float] = field(default_factory=list)
    consensus_contributions: int = 0
    trust_score: float = 1.0
    responsibility_level: int = 1  # Higher means more critical calculations
    
    # Byzantine fault simulation parameters (for testing)
    simulate_byzantine: bool = False
    failure_probability: float = 0.0
    
    def generate_error(self) -> bool:
        """
        Determine if this node should generate an erroneous result
        based on simulation settings.
        
        Returns:
            True if the node should produce an error, False otherwise
        """
        if self.simulate_byzantine and random.random() < self.failure_probability:
            return True
        return False
    
    def update_trust_score(self, consensus_matched: bool):
        """
        Update trust score based on consensus participation
        
        Args:
            consensus_matched: Whether this node's result matched consensus
        """
        if consensus_matched:
            # Increase trust score but cap at 1.0
            self.trust_score = min(1.0, self.trust_score + 0.05)
            self.error_count = max(0, self.error_count - 1)  # Reduce error count
        else:
            # Decrease trust score but maintain a minimum
            self.trust_score = max(0.1, self.trust_score - 0.2)
            self.error_count += 1
            
            # Update status based on error patterns
            if self.error_count > 5:
                self.status = NodeStatus.FAULTY
            elif self.error_count > 2:
                self.status = NodeStatus.SUSPECT
                
        # Update last active timestamp
        self.last_active = time.time()


class ByzantineResult:
    """Encapsulates the result of a Byzantine consensus process"""
    def __init__(self, 
                calculation_id: str,
                original_results: Dict[str, Any],
                consensus_result: Any,
                consensus_reached: bool,
                participating_nodes: List[str],
                dissenting_nodes: List[str],
                confidence: float):
        """
        Initialize a Byzantine result container
        
        Args:
            calculation_id: Unique identifier for this calculation
            original_results: Map of node_id to their calculated results
            consensus_result: The final result after consensus
            consensus_reached: Whether consensus was successfully reached
            participating_nodes: List of nodes that participated
            dissenting_nodes: List of nodes that disagreed with consensus
            confidence: Confidence level in the result (0-1)
        """
        self.calculation_id = calculation_id
        self.original_results = original_results
        self.consensus_result = consensus_result
        self.consensus_reached = consensus_reached
        self.participating_nodes = participating_nodes
        self.dissenting_nodes = dissenting_nodes
        self.confidence = confidence
        self.timestamp = time.time()
        
    def generate_report(self) -> Dict[str, Any]:
        """Generate a detailed report of the consensus process"""
        return {
            "calculation_id": self.calculation_id,
            "consensus_reached": self.consensus_reached,
            "confidence": self.confidence,
            "participating_node_count": len(self.participating_nodes),
            "dissenting_node_count": len(self.dissenting_nodes),
            "timestamp": self.timestamp
        }


class ByzantineNodeManager:
    """
    Manages a network of nodes that collaborate on Chebyshev interpolation
    with Byzantine fault tolerance.
    
    This class coordinates distributed processing of the state space,
    dividing it into chunks and assigning them to different nodes.
    It implements consensus mechanisms to detect and handle Byzantine
    faults (nodes that produce incorrect results).
    """
    
    def __init__(self, 
                dimension: int = 3,
                node_count: int = 5,
                redundancy_factor: int = 3,
                consensus_threshold: float = 0.67,
                state_space_bounds: Optional[Tuple[np.ndarray, np.ndarray]] = None):
        """
        Initialize the Byzantine node manager
        
        Args:
            dimension: Dimensionality of the state space
            node_count: Number of nodes in the network
            redundancy_factor: How many nodes should verify each calculation
            consensus_threshold: Fraction of nodes required for consensus
            state_space_bounds: Optional bounds of the state space as (min, max)
                                tuples of arrays. If None, uses [-1,1] in each dimension.
        """
        self.dimension = dimension
        self.node_count = node_count
        self.redundancy_factor = min(redundancy_factor, node_count)
        self.consensus_threshold = consensus_threshold
        
        # Initialize state space bounds if not provided
        if state_space_bounds is None:
            min_bounds = np.ones(dimension) * -1
            max_bounds = np.ones(dimension)
            self.state_space_bounds = (min_bounds, max_bounds)
        else:
            self.state_space_bounds = state_space_bounds
            
        # Node management
        self.nodes: Dict[str, ByzantineNode] = {}
        self.node_regions: Dict[str, List[str]] = {}  # Maps region hash to node IDs
        
        # Results storage
        self.calculation_results: Dict[str, ByzantineResult] = {}
        self.result_history: List[str] = []  # Calculation IDs in temporal order
        
        # Performance metrics
        self.consensus_times: List[float] = []
        self.success_rate: float = 1.0
        
        # Initialize the node network
        self._initialize_nodes()
        self._establish_connections()
        
    def _initialize_nodes(self):
        """Initialize the nodes and divide the state space among them"""
        # Create regions using recursive bisection of the state space
        regions = self._divide_state_space(self.state_space_bounds, self.node_count)
        
        # Create nodes for each region
        for i, region in enumerate(regions):
            node_id = f"node_{i:03d}"
            self.nodes[node_id] = ByzantineNode(
                node_id=node_id,
                state_space_region=region
            )
            
            # Track which nodes are responsible for which regions
            region_hash = self._hash_region(region)
            if region_hash not in self.node_regions:
                self.node_regions[region_hash] = []
            self.node_regions[region_hash].append(node_id)
            
    def _divide_state_space(self, 
                           bounds: Tuple[np.ndarray, np.ndarray], 
                           count: int) -> List[Tuple[np.ndarray, np.ndarray]]:
        """
        Recursively divide the state space into approximately equal regions
        
        Args:
            bounds: (min_bounds, max_bounds) of the space to divide
            count: Number of regions to create
            
        Returns:
            List of (min_bounds, max_bounds) tuples for each region
        """
        if count <= 1:
            return [bounds]
            
        min_bounds, max_bounds = bounds
        regions = []
        
        # Find the dimension with the largest span
        spans = max_bounds - min_bounds
        split_dim = np.argmax(spans)
        
        # Calculate the split point
        split_value = min_bounds[split_dim] + spans[split_dim] / 2
        
        # Create the two sub-bounds
        left_max = max_bounds.copy()
        left_max[split_dim] = split_value
        left_bounds = (min_bounds, left_max)
        
        right_min = min_bounds.copy()
        right_min[split_dim] = split_value
        right_bounds = (right_min, max_bounds)
        
        # Calculate how many regions to allocate to each side
        left_count = count // 2
        right_count = count - left_count
        
        # Recursively divide each sub-region
        regions.extend(self._divide_state_space(left_bounds, left_count))
        regions.extend(self._divide_state_space(right_bounds, right_count))
        
        return regions
    
    def _hash_region(self, region: Tuple[np.ndarray, np.ndarray]) -> str:
        """
        Generate a hash to identify a region
        
        Args:
            region: (min_bounds, max_bounds) tuple
            
        Returns:
            String hash of the region
        """
        min_bounds, max_bounds = region
        region_str = f"{min_bounds.tobytes()}{max_bounds.tobytes()}"
        return hashlib.md5(region_str.encode()).hexdigest()
    
    def _establish_connections(self):
        """Establish connections between nodes based on region proximity"""
        # Calculate centroids for each node's region
        centroids = {}
        for node_id, node in self.nodes.items():
            min_bounds, max_bounds = node.state_space_region
            centroids[node_id] = (min_bounds + max_bounds) / 2
            
        # For each node, connect to the k closest nodes
        k = min(3, self.node_count - 1)  # Connect to at most 3 neighbors
        for node_id, centroid in centroids.items():
            # Calculate distances to all other nodes
            distances = {}
            for other_id, other_centroid in centroids.items():
                if other_id != node_id:
                    distance = np.linalg.norm(centroid - other_centroid)
                    distances[other_id] = distance
                    
            # Connect to k closest nodes
            closest = sorted(distances.items(), key=lambda x: x[1])[:k]
            node = self.nodes[node_id]
            for other_id, _ in closest:
                node.neighbors.add(other_id)
                self.nodes[other_id].neighbors.add(node_id)
    
    def find_responsible_nodes(self, position: np.ndarray) -> List[str]:
        """
        Find nodes responsible for a position in state space
        
        Args:
            position: Coordinates in state space
            
        Returns:
            List of node IDs responsible for this position
        """
        # Find the region containing this position
        containing_nodes = []
        for node_id, node in self.nodes.items():
            min_bounds, max_bounds = node.state_space_region
            if np.all(position >= min_bounds) and np.all(position <= max_bounds):
                containing_nodes.append(node_id)
                
        # If no nodes contain this position, find the closest ones
        if not containing_nodes:
            distances = {}
            for node_id, node in self.nodes.items():
                min_bounds, max_bounds = node.state_space_region
                centroid = (min_bounds + max_bounds) / 2
                distance = np.linalg.norm(position - centroid)
                distances[node_id] = distance
                
            # Get the closest nodes
            closest_nodes = sorted(distances.items(), key=lambda x: x[1])
            containing_nodes = [node_id for node_id, _ in closest_nodes[:self.redundancy_factor]]
            
        return containing_nodes
    
    def perform_calculation(self, 
                           calculation_type: str,
                           position: np.ndarray,
                           calculation_function: Callable[[np.ndarray], Any]) -> ByzantineResult:
        """
        Perform a calculation with Byzantine fault tolerance
        
        Args:
            calculation_type: Type of calculation (for identification)
            position: Position in state space
            calculation_function: Function that performs the actual calculation
                                  given a position
            
        Returns:
            ByzantineResult with consensus information
        """
        # Generate a unique ID for this calculation
        calculation_id = f"{calculation_type}_{uuid.uuid4().hex}"
        
        # Find nodes responsible for this position
        primary_nodes = self.find_responsible_nodes(position)
        
        # Add additional nodes for redundancy
        verifier_nodes = []
        all_node_ids = list(self.nodes.keys())
        random.shuffle(all_node_ids)
        for node_id in all_node_ids:
            if node_id not in primary_nodes and len(verifier_nodes) < self.redundancy_factor:
                verifier_nodes.append(node_id)
                
        # Combine primary and verifier nodes
        participating_nodes = primary_nodes + verifier_nodes
        
        # Record calculation start time
        start_time = time.time()
        
        # Perform the calculation on each node
        results = {}
        for node_id in participating_nodes:
            node = self.nodes[node_id]
            
            # Check if node is faulty or should simulate Byzantine behavior
            if node.status == NodeStatus.FAULTY or node.generate_error():
                # Generate an incorrect result (adding noise)
                valid_result = calculation_function(position)
                if isinstance(valid_result, np.ndarray):
                    # Add noise proportional to the magnitude
                    magnitude = np.linalg.norm(valid_result)
                    noise = np.random.normal(0, magnitude * 0.2, valid_result.shape)
                    results[node_id] = valid_result + noise
                elif isinstance(valid_result, (int, float)):
                    # Add numerical noise
                    noise = random.uniform(-abs(valid_result) * 0.2, abs(valid_result) * 0.2)
                    results[node_id] = valid_result + noise
                else:
                    # For other types, just use the valid result
                    # (byzantine behavior simulation limited for complex types)
                    results[node_id] = valid_result
            else:
                # Normal calculation
                try:
                    # Record calculation time for this node
                    node_start_time = time.time()
                    results[node_id] = calculation_function(position)
                    node_calculation_time = time.time() - node_start_time
                    
                    # Update node statistics
                    node.calculation_times.append(node_calculation_time)
                    if len(node.calculation_times) > 100:
                        node.calculation_times.pop(0)  # Keep only the most recent 100
                except Exception as e:
                    logger.warning(f"Node {node_id} failed calculation: {str(e)}")
                    results[node_id] = None
                    node.error_count += 1
                    
        # Determine consensus
        consensus_result, confidence, dissenting_nodes = self._determine_consensus(results)
        
        # Update node trust scores based on consensus
        for node_id in participating_nodes:
            if node_id in results and results[node_id] is not None:
                node = self.nodes[node_id]
                consensus_matched = node_id not in dissenting_nodes
                node.update_trust_score(consensus_matched)
                node.consensus_contributions += 1
                
        # Calculate consensus time
        consensus_time = time.time() - start_time
        self.consensus_times.append(consensus_time)
        if len(self.consensus_times) > 100:
            self.consensus_times.pop(0)  # Keep only the most recent 100
            
        # Create and store the result
        consensus_reached = confidence >= self.consensus_threshold
        result = ByzantineResult(
            calculation_id=calculation_id,
            original_results=results,
            consensus_result=consensus_result,
            consensus_reached=consensus_reached,
            participating_nodes=participating_nodes,
            dissenting_nodes=dissenting_nodes,
            confidence=confidence
        )
        
        self.calculation_results[calculation_id] = result
        self.result_history.append(calculation_id)
        
        # Limit history size
        if len(self.result_history) > 1000:
            old_id = self.result_history.pop(0)
            if old_id in self.calculation_results:
                del self.calculation_results[old_id]
                
        # Update success rate
        self.success_rate = 0.9 * self.success_rate + 0.1 * (1.0 if consensus_reached else 0.0)
                
        return result
    
    def _determine_consensus(self, 
                            results: Dict[str, Any]) -> Tuple[Any, float, List[str]]:
        """
        Determine consensus among the results using a Byzantine-tolerant approach
        
        Args:
            results: Dictionary mapping node_id to calculation results
            
        Returns:
            Tuple of (consensus_result, confidence, dissenting_nodes)
        """
        # Filter out None results
        valid_results = {k: v for k, v in results.items() if v is not None}
        if not valid_results:
            return None, 0.0, []
            
        # For numerical results, we can use median and distance-based consensus
        if all(isinstance(r, (int, float, np.ndarray)) for r in valid_results.values()):
            return self._numerical_consensus(valid_results)
            
        # For other types, use frequency-based consensus
        return self._frequency_consensus(valid_results)
    
    def _numerical_consensus(self, 
                            results: Dict[str, Any]) -> Tuple[Any, float, List[str]]:
        """
        Determine consensus for numerical results
        
        Args:
            results: Dictionary mapping node_id to numerical results
            
        Returns:
            Tuple of (consensus_result, confidence, dissenting_nodes)
        """
        if not results:
            return None, 0.0, []
            
        # Convert all results to numpy arrays for consistent processing
        node_ids = list(results.keys())
        values = []
        for node_id in node_ids:
            result = results[node_id]
            if isinstance(result, (int, float)):
                values.append(np.array([result]))
            else:
                values.append(result)
                
        # Ensure all arrays have the same shape
        shapes = [v.shape for v in values]
        if not all(s == shapes[0] for s in shapes):
            # Incompatible shapes - fall back to frequency consensus
            return self._frequency_consensus(results)
            
        # Calculate median result (robust to outliers)
        stacked = np.stack(values)
        median_result = np.median(stacked, axis=0)
        
        # Calculate distances from the median
        distances = []
        for value in values:
            if isinstance(value, np.ndarray):
                distance = np.linalg.norm(value - median_result)
            else:
                distance = abs(value - median_result)
            distances.append(distance)
            
        # Calculate threshold for outlier detection
        # Using median absolute deviation (MAD) which is robust to outliers
        mad = np.median(np.abs(distances - np.median(distances)))
        threshold = np.median(distances) + 3 * 1.4826 * mad  # 3 sigma equivalent
        
        # Identify dissenting nodes (outliers)
        dissenting_nodes = []
        for i, distance in enumerate(distances):
            if distance > threshold:
                dissenting_nodes.append(node_ids[i])
                
        # Calculate confidence based on agreement rate
        agreement_count = len(results) - len(dissenting_nodes)
        confidence = agreement_count / len(results)
        
        return median_result, confidence, dissenting_nodes
    
    def _frequency_consensus(self, 
                            results: Dict[str, Any]) -> Tuple[Any, float, List[str]]:
        """
        Determine consensus using frequency analysis (for non-numerical types)
        
        Args:
            results: Dictionary mapping node_id to results
            
        Returns:
            Tuple of (consensus_result, confidence, dissenting_nodes)
        """
        if not results:
            return None, 0.0, []
            
        # Count frequencies of each unique result
        # For complex types, convert to string representation
        frequencies = {}
        string_to_value = {}
        node_to_string = {}
        
        for node_id, value in results.items():
            # Convert to string for comparison
            if isinstance(value, np.ndarray):
                value_str = value.tobytes()
            else:
                value_str = str(value)
                
            if value_str not in frequencies:
                frequencies[value_str] = 0
                string_to_value[value_str] = value
                
            frequencies[value_str] += 1
            node_to_string[node_id] = value_str
            
        # Find the most frequent result
        most_common = max(frequencies.items(), key=lambda x: x[1])
        consensus_str, count = most_common
        consensus_result = string_to_value[consensus_str]
        
        # Calculate confidence
        confidence = count / len(results)
        
        # Identify dissenting nodes
        dissenting_nodes = [node_id for node_id, value_str in node_to_string.items() 
                          if value_str != consensus_str]
        
        return consensus_result, confidence, dissenting_nodes
    
    def get_node_performance_metrics(self) -> Dict[str, Dict[str, Any]]:
        """
        Get performance metrics for all nodes
        
        Returns:
            Dictionary mapping node_id to performance metrics
        """
        metrics = {}
        for node_id, node in self.nodes.items():
            avg_calc_time = np.mean(node.calculation_times) if node.calculation_times else 0
            
            metrics[node_id] = {
                "status": node.status.value,
                "trust_score": node.trust_score,
                "error_count": node.error_count,
                "contributions": node.consensus_contributions,
                "avg_calculation_time": avg_calc_time,
                "responsibility_level": node.responsibility_level
            }
            
        return metrics
    
    def get_system_metrics(self) -> Dict[str, Any]:
        """
        Get overall system performance metrics
        
        Returns:
            Dictionary of system metrics
        """
        avg_consensus_time = np.mean(self.consensus_times) if self.consensus_times else 0
        active_nodes = sum(1 for node in self.nodes.values() 
                         if node.status == NodeStatus.ACTIVE)
        
        return {
            "node_count": self.node_count,
            "active_nodes": active_nodes,
            "faulty_nodes": sum(1 for node in self.nodes.values() 
                              if node.status == NodeStatus.FAULTY),
            "success_rate": self.success_rate,
            "avg_consensus_time": avg_consensus_time,
            "redundancy_factor": self.redundancy_factor,
            "consensus_threshold": self.consensus_threshold
        }
    
    def visualize_node_network(self) -> Dict[str, Any]:
        """
        Generate visualization data for the node network
        
        Returns:
            Dictionary with node positions and connections for visualization
        """
        # Generate positions for nodes based on their region centroids
        positions = {}
        for node_id, node in self.nodes.items():
            min_bounds, max_bounds = node.state_space_region
            centroid = (min_bounds + max_bounds) / 2
            positions[node_id] = centroid.tolist()
            
        # Generate connections data
        connections = []
        for node_id, node in self.nodes.items():
            for neighbor_id in node.neighbors:
                # Avoid duplicates by only adding connections where node_id < neighbor_id
                if node_id < neighbor_id:
                    connections.append((node_id, neighbor_id))
                    
        # Generate node status data
        node_status = {node_id: node.status.value for node_id, node in self.nodes.items()}
        trust_scores = {node_id: node.trust_score for node_id, node in self.nodes.items()}
        
        return {
            "positions": positions,
            "connections": connections,
            "node_status": node_status,
            "trust_scores": trust_scores
        }
        
    def reset_statistics(self):
        """Reset performance statistics"""
        self.consensus_times = []
        self.success_rate = 1.0
        for node in self.nodes.values():
            node.calculation_times = []
            node.error_count = 0
            node.consensus_contributions = 0
            node.trust_score = 1.0
            node.status = NodeStatus.ACTIVE