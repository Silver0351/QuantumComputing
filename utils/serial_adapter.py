"""
Serial Framework Adapter for Chebyshev Interpolation

This module provides adapter functionality to apply Chebyshev interpolation techniques
from quantum state spaces to traditional serial data frameworks, enabling the benefits
of topological gradient monitoring in conventional sequential processing environments.

Key capabilities:
1. Data stream serialization with coherence preservation
2. Sequential gradient calculation for error detection
3. Interpolation-based error correction without data loss
4. Mapping between quantum state spaces and conventional data structures
5. Optimized memory access patterns for cache efficiency
"""

import numpy as np
from typing import Dict, List, Tuple, Any, Optional, Callable
import time
import json
import zlib
from dataclasses import dataclass, field

from utils.chebyshev_interpolator import ChebyshevInterpolator


@dataclass
class SerialDataPoint:
    """Represents a data point in the serial framework"""
    index: int
    timestamp: float
    data: np.ndarray
    metadata: Dict[str, Any] = field(default_factory=dict)
    coherence: float = 1.0
    confidence: float = 1.0
    is_interpolated: bool = False
    node_id: Optional[str] = None


class SerialStreamBuffer:
    """Buffer for managing serial data streams with circular array implementation"""
    
    def __init__(self, capacity: int = 100):
        """
        Initialize a circular buffer for serial data stream.
        
        Args:
            capacity: Maximum number of data points in the buffer
        """
        self.capacity = capacity
        self.buffer = [None] * capacity
        self.head = 0  # Position to write next item
        self.size = 0  # Current number of items
        self.last_index = -1  # Last data point index
        
    def append(self, data_point: SerialDataPoint) -> bool:
        """
        Add a data point to the buffer.
        
        Args:
            data_point: The data point to add
            
        Returns:
            Success status
        """
        # Update buffer
        self.buffer[self.head] = data_point
        
        # Update metadata
        self.last_index = data_point.index
        
        # Move head pointer
        self.head = (self.head + 1) % self.capacity
        
        # Update size
        if self.size < self.capacity:
            self.size += 1
            
        return True
        
    def get_last_n(self, n: int) -> List[SerialDataPoint]:
        """
        Get the last n data points from the buffer.
        
        Args:
            n: Number of data points to retrieve
            
        Returns:
            List of the last n data points
        """
        if n > self.size:
            n = self.size
            
        result = []
        for i in range(n):
            idx = (self.head - 1 - i) % self.capacity
            if self.buffer[idx] is not None:
                result.append(self.buffer[idx])
                
        return result
    
    def get_by_index(self, index: int) -> Optional[SerialDataPoint]:
        """
        Get a data point by its global index.
        
        Args:
            index: The global index to search for
            
        Returns:
            The data point or None if not found
        """
        # Start search from head (most recent)
        for i in range(self.size):
            idx = (self.head - 1 - i) % self.capacity
            if self.buffer[idx] is not None and self.buffer[idx].index == index:
                return self.buffer[idx]
                
        return None
    
    def get_at_position(self, position: int) -> Optional[SerialDataPoint]:
        """
        Get data point at a specific buffer position.
        
        Args:
            position: Buffer position (0 is most recent)
            
        Returns:
            Data point or None if position invalid
        """
        if position >= self.size:
            return None
            
        idx = (self.head - 1 - position) % self.capacity
        return self.buffer[idx]
    
    def clear(self) -> None:
        """Clear the buffer"""
        self.buffer = [None] * self.capacity
        self.head = 0
        self.size = 0
        self.last_index = -1


class SerialAdapter:
    """
    Adapter for applying Chebyshev interpolation to serial data streams.
    
    This class serves as the bridge between quantum state space monitoring
    techniques and conventional serial data processing frameworks. It enables
    the application of advanced error detection and correction through 
    topological gradient analysis in traditional sequential environments.
    """
    
    def __init__(self, dimension: int = 3, buffer_size: int = 100):
        """
        Initialize the serial adapter.
        
        Args:
            dimension: Dimension of data vectors (default: 3)
            buffer_size: Size of circular buffer for data points
        """
        self.dimension = dimension
        self.buffer = SerialStreamBuffer(capacity=buffer_size)
        self.interpolator = ChebyshevInterpolator(dimension=dimension)
        self.last_coherence_check = time.time()
        self.coherence_threshold = 0.8
        self.metadata = {
            "total_points_processed": 0,
            "total_points_corrected": 0,
            "total_interpolations": 0,
            "average_coherence": 1.0,
            "current_confidence": 1.0
        }
        
    def add_data_point(self, 
                       data: np.ndarray, 
                       metadata: Dict[str, Any] = None) -> int:
        """
        Add a data point to the serial stream.
        
        Args:
            data: The data vector
            metadata: Optional metadata dictionary
            
        Returns:
            Index of the added data point
        """
        # Check data dimension
        if len(data) != self.dimension:
            # Resize data to match dimension
            if len(data) < self.dimension:
                # Pad with zeros
                data = np.pad(data, (0, self.dimension - len(data)))
            else:
                # Truncate
                data = data[:self.dimension]
                
        # Create data point
        data_point = SerialDataPoint(
            index=self.buffer.last_index + 1,
            timestamp=time.time(),
            data=data,
            metadata=metadata or {},
            coherence=1.0,  # Initial coherence
            confidence=1.0  # Initial confidence
        )
        
        # Add to buffer
        self.buffer.append(data_point)
        
        # Add corresponding node to interpolator
        node_id = f"serial_{data_point.index}"
        self.interpolator.add_node(
            node_id=node_id,
            position=data,
            state=data  # For serial data, position and state are the same
        )
        
        # Update data point with node ID
        data_point.node_id = node_id
        
        # Update metadata
        self.metadata["total_points_processed"] += 1
        
        # Check coherence periodically
        current_time = time.time()
        if current_time - self.last_coherence_check > 1.0:  # Check every second
            self._update_coherence()
            self.last_coherence_check = current_time
            
        return data_point.index
    
    def get_data_point(self, index: int) -> Optional[SerialDataPoint]:
        """
        Get a data point by index.
        
        Args:
            index: Global index of data point
            
        Returns:
            The data point or None if not found
        """
        return self.buffer.get_by_index(index)
    
    def get_latest_data(self, n: int = 1) -> List[SerialDataPoint]:
        """
        Get the n most recent data points.
        
        Args:
            n: Number of points to retrieve
            
        Returns:
            List of data points
        """
        return self.buffer.get_last_n(n)
    
    def interpolate_at_index(self, index: int) -> Optional[SerialDataPoint]:
        """
        Interpolate a data point at a specific index.
        
        Args:
            index: Index to interpolate at
            
        Returns:
            Interpolated data point or None if impossible
        """
        # Get surrounding points
        prev_point = self.buffer.get_by_index(index - 1)
        next_point = self.buffer.get_by_index(index + 1)
        
        if prev_point is None or next_point is None:
            return None
            
        # Calculate position for interpolation (midpoint by default)
        interp_position = (prev_point.data + next_point.data) / 2
        
        # Use interpolator to get state at this position
        interpolated_state, confidence = self.interpolator.interpolate(interp_position)
        
        # Create interpolated data point
        data_point = SerialDataPoint(
            index=index,
            timestamp=(prev_point.timestamp + next_point.timestamp) / 2,
            data=interpolated_state,
            metadata={"interpolated": True, "confidence": confidence},
            coherence=self._calculate_coherence(interpolated_state),
            confidence=confidence,
            is_interpolated=True
        )
        
        # Update metadata
        self.metadata["total_interpolations"] += 1
        
        return data_point
    
    def detect_anomalies(self, window_size: int = 5, threshold: float = 0.2) -> List[int]:
        """
        Detect anomalies in recent data points using gradient analysis.
        
        Args:
            window_size: Number of recent points to analyze
            threshold: Coherence threshold for anomaly detection
            
        Returns:
            List of indices with detected anomalies
        """
        recent_points = self.buffer.get_last_n(window_size)
        anomalies = []
        
        if len(recent_points) < 3:
            return anomalies
            
        # Calculate average coherence
        coherence_values = [p.coherence for p in recent_points]
        avg_coherence = np.mean(coherence_values)
        
        # Find points with coherence significantly below average
        for point in recent_points:
            if point.coherence < avg_coherence - threshold:
                anomalies.append(point.index)
                
        return anomalies
    
    def correct_data_point(self, index: int) -> Optional[bool]:
        """
        Apply Chebyshev-based correction to a data point.
        
        Args:
            index: Index of point to correct
            
        Returns:
            Success status or None if point not found
        """
        # Get the point to correct
        point = self.buffer.get_by_index(index)
        if point is None or point.node_id is None:
            return None
            
        # Apply coherence correction through interpolator
        success, improvement = self.interpolator.correct_coherence(point.node_id)
        
        if success:
            # Get updated state from interpolator
            corrected_state = self.interpolator.nodes[point.node_id]['state']
            
            # Update data point
            point.data = corrected_state
            point.coherence = self.interpolator.nodes[point.node_id]['coherence']
            point.metadata["corrected"] = True
            point.metadata["improvement"] = improvement
            
            # Update metadata
            self.metadata["total_points_corrected"] += 1
            
        return success
    
    def calculate_gradient_at_index(self, index: int) -> Optional[np.ndarray]:
        """
        Calculate gradient at a specific index.
        
        Args:
            index: Index to calculate gradient at
            
        Returns:
            Gradient vector or None if impossible
        """
        point = self.buffer.get_by_index(index)
        if point is None:
            return None
            
        # Use interpolator to calculate gradient
        gradient = self.interpolator.calculate_gradient(point.data)
        
        return gradient
    
    def get_metrics(self) -> Dict[str, float]:
        """
        Get performance metrics.
        
        Returns:
            Dictionary of metrics
        """
        # Get system metrics from interpolator
        interp_metrics = self.interpolator.get_state_space_metrics()
        
        # Combine with adapter metrics
        metrics = {
            "coherence": interp_metrics["coherence"],
            "stability": interp_metrics["stability"],
            "uniformity": interp_metrics["uniformity"],
            "connectivity": interp_metrics["connectivity"],
            "interpolation_quality": interp_metrics["interpolation_quality"],
            "points_processed": self.metadata["total_points_processed"],
            "points_corrected": self.metadata["total_points_corrected"],
            "correction_ratio": (self.metadata["total_points_corrected"] / 
                                max(1, self.metadata["total_points_processed"])),
            "average_coherence": self.metadata["average_coherence"]
        }
        
        return metrics
    
    def _update_coherence(self) -> None:
        """Update coherence values for all points in buffer"""
        recent_points = self.buffer.get_last_n(min(50, self.buffer.size))
        
        if not recent_points:
            return
            
        # Calculate coherence for each point
        coherence_sum = 0
        for point in recent_points:
            if point.node_id and point.node_id in self.interpolator.nodes:
                # Update from interpolator
                point.coherence = self.interpolator.nodes[point.node_id]['coherence']
                coherence_sum += point.coherence
                
        # Update average coherence
        self.metadata["average_coherence"] = coherence_sum / len(recent_points)
    
    def _calculate_coherence(self, data: np.ndarray) -> float:
        """
        Calculate coherence for a data point.
        
        Args:
            data: Data vector
            
        Returns:
            Coherence value
        """
        # For serial data, coherence is represented by consistency with recent points
        recent_points = self.buffer.get_last_n(3)
        if not recent_points:
            return 1.0
            
        # Calculate average distance to recent points
        distances = []
        for point in recent_points:
            dist = np.linalg.norm(data - point.data)
            distances.append(dist)
            
        avg_distance = np.mean(distances)
        
        # Convert to coherence (closer = higher coherence)
        coherence = np.exp(-avg_distance)
        
        return coherence
    
    def get_convergence_points(self) -> List[Tuple[np.ndarray, float]]:
        """
        Find convergence points in recent data.
        
        Returns:
            List of (position, strength) tuples
        """
        return self.interpolator.find_convergence_points()
    
    def serialize_data(self, indices: List[int]) -> bytes:
        """
        Serialize data points for storage or transmission.
        
        Args:
            indices: List of indices to serialize
            
        Returns:
            Compressed binary data
        """
        # Collect data points
        points = []
        for idx in indices:
            point = self.buffer.get_by_index(idx)
            if point is not None:
                points.append({
                    "index": point.index,
                    "timestamp": point.timestamp,
                    "data": point.data.tolist(),
                    "metadata": point.metadata,
                    "coherence": point.coherence,
                    "confidence": point.confidence,
                    "is_interpolated": point.is_interpolated
                })
                
        # Serialize to JSON
        serialized = json.dumps(points)
        
        # Compress
        compressed = zlib.compress(serialized.encode('utf-8'))
        
        return compressed
    
    def deserialize_data(self, data: bytes) -> List[SerialDataPoint]:
        """
        Deserialize data from binary format.
        
        Args:
            data: Compressed binary data
            
        Returns:
            List of deserialized data points
        """
        # Decompress
        decompressed = zlib.decompress(data)
        
        # Parse JSON
        parsed = json.loads(decompressed.decode('utf-8'))
        
        # Convert to data points
        points = []
        for point_data in parsed:
            point = SerialDataPoint(
                index=point_data["index"],
                timestamp=point_data["timestamp"],
                data=np.array(point_data["data"]),
                metadata=point_data["metadata"],
                coherence=point_data["coherence"],
                confidence=point_data["confidence"],
                is_interpolated=point_data["is_interpolated"]
            )
            points.append(point)
            
        return points


def demo_serial_adapter():
    """Demonstration of serial adapter functionality"""
    # Create adapter
    adapter = SerialAdapter(dimension=3, buffer_size=100)
    
    # Add some test data points
    for i in range(20):
        # Create smooth sine wave pattern
        t = i / 10.0
        data = np.array([
            np.sin(t),
            np.cos(t),
            np.sin(t) * np.cos(t)
        ])
        adapter.add_data_point(data)
        
    # Introduce an anomaly
    anomaly_data = np.array([0.5, -0.5, 2.0])
    anomaly_idx = adapter.add_data_point(anomaly_data)
    
    # Continue with normal data
    for i in range(20, 40):
        t = i / 10.0
        data = np.array([
            np.sin(t),
            np.cos(t),
            np.sin(t) * np.cos(t)
        ])
        adapter.add_data_point(data)
        
    # Detect anomalies
    anomalies = adapter.detect_anomalies(window_size=10)
    print(f"Detected anomalies at indices: {anomalies}")
    
    # Correct anomaly
    if anomaly_idx in anomalies:
        success = adapter.correct_data_point(anomaly_idx)
        print(f"Corrected anomaly at index {anomaly_idx}: {success}")
        
        # Show corrected data
        corrected_point = adapter.get_data_point(anomaly_idx)
        print(f"Corrected data: {corrected_point.data}")
        print(f"Coherence: {corrected_point.coherence:.3f}")
        
    # Find convergence points
    convergence_points = adapter.get_convergence_points()
    print(f"Found {len(convergence_points)} convergence points")
    
    # Get metrics
    metrics = adapter.get_metrics()
    print("\nSystem Metrics:")
    for key, value in metrics.items():
        print(f"{key}: {value:.3f}")
        
    # Serialize and deserialize
    indices = list(range(adapter.buffer.last_index + 1))
    serialized = adapter.serialize_data(indices)
    deserialized = adapter.deserialize_data(serialized)
    print(f"\nSerialized {len(deserialized)} data points")
    print(f"Compression ratio: {len(indices) * 24 / len(serialized):.2f}x")
    
    return adapter


if __name__ == "__main__":
    demo_serial_adapter()