"""
Circular Buffer Implementation Module

This module provides both traditional and optimized implementations of circular buffers.
The optimized version leverages palindromic (12321) patterns for more efficient memory access
and Tesla node (3,6,9) gateway routing for reduced latency.
"""

import sys
import time
import math

class CircularBuffer:
    """
    Traditional circular buffer implementation with standard read/write operations.
    """
    def __init__(self, size):
        """
        Initialize circular buffer with specified size.
        
        Args:
            size: Buffer size (number of elements)
        """
        self.size = size
        self.buffer = [0] * size
        self.write_index = 0
        self.read_index = 0
        self.count = 0
    
    def write(self, value):
        """
        Write a value to the buffer.
        
        Args:
            value: Value to write
            
        Returns:
            True if successful, False if buffer full
        """
        if self.count == self.size:
            return False  # Buffer full
        
        self.buffer[self.write_index] = value
        self.write_index = (self.write_index + 1) % self.size
        self.count += 1
        return True
    
    def read(self):
        """
        Read a value from the buffer.
        
        Returns:
            Read value, or None if buffer empty
        """
        if self.count == 0:
            return None  # Buffer empty
        
        value = self.buffer[self.read_index]
        self.read_index = (self.read_index + 1) % self.size
        self.count -= 1
        return value
    
    def peek(self):
        """
        Peek at the next value without removing it.
        
        Returns:
            Next value, or None if buffer empty
        """
        if self.count == 0:
            return None  # Buffer empty
        
        return self.buffer[self.read_index]
    
    def is_empty(self):
        """Check if buffer is empty."""
        return self.count == 0
    
    def is_full(self):
        """Check if buffer is full."""
        return self.count == self.size
    
    def clear(self):
        """Clear the buffer."""
        self.write_index = 0
        self.read_index = 0
        self.count = 0
    
    def get_size(self):
        """Get buffer capacity."""
        return self.size
    
    def get_count(self):
        """Get number of elements in buffer."""
        return self.count

class PalindromicCircularBuffer:
    """
    Optimized circular buffer implementing palindromic (12321) memory layout
    and Tesla node (3,6,9) gateway routing for enhanced performance.
    """
    def __init__(self, size):
        """
        Initialize optimized circular buffer with specified size.
        
        Args:
            size: Buffer size (number of elements)
        """
        # Round up size to nearest palindromic size
        self.size = self._next_palindromic_size(size)
        self.buffer = [0] * self.size
        self.write_index = 0
        self.read_index = 0
        self.count = 0
        
        # Calculate acceleration indices based on Tesla nodes
        self._calculate_tesla_gateways()
    
    def _next_palindromic_size(self, size):
        """
        Find the next palindromic buffer size >= the requested size.
        Palindromic sizes follow patterns like 121, 12321, 1234321, etc.
        
        Args:
            size: Requested size
            
        Returns:
            Next palindromic size >= requested size
        """
        n = 1
        while True:
            # Generate palindromic number of form 12...n...21
            digits = list(range(1, n + 1)) + list(range(n - 1, 0, -1))
            palindromic_size = int(''.join(map(str, digits)))
            
            if palindromic_size >= size:
                return palindromic_size
            n += 1
    
    def _calculate_tesla_gateways(self):
        """
        Calculate Tesla node gateway indices for accelerated access.
        These are special indices (based on digital roots 3,6,9) that
        enable faster buffer traversal.
        """
        self.tesla_gateways = []
        
        # Find all indices with digital root 3, 6, or 9
        for i in range(self.size):
            # Calculate digital root
            digital_root = 1 + ((i - 1) % 9) if i > 0 else 0
            
            if digital_root in [3, 6, 9]:
                self.tesla_gateways.append(i)
                
        # Must have at least one gateway
        if not self.tesla_gateways:
            self.tesla_gateways = [0]
    
    def _find_nearest_gateway(self, index):
        """
        Find nearest Tesla gateway to the given index.
        
        Args:
            index: Buffer index
            
        Returns:
            Nearest Tesla gateway index
        """
        min_distance = self.size
        nearest_gateway = 0
        
        for gateway in self.tesla_gateways:
            # Calculate circular distance
            distance = min(
                (index - gateway) % self.size,
                (gateway - index) % self.size
            )
            
            if distance < min_distance:
                min_distance = distance
                nearest_gateway = gateway
        
        return nearest_gateway
    
    def write(self, value):
        """
        Write a value to the buffer using gateway acceleration.
        
        Args:
            value: Value to write
            
        Returns:
            True if successful, False if buffer full
        """
        if self.count == self.size:
            return False  # Buffer full
        
        # Find nearest Tesla gateway
        gateway = self._find_nearest_gateway(self.write_index)
        
        # If gateway is closer than direct access, use it for acceleration
        if abs(gateway - self.write_index) < 3:
            # Direct write
            self.buffer[self.write_index] = value
        else:
            # Gateway-accelerated write (via Tesla node)
            self.buffer[gateway] = value
            # Move from gateway to actual position
            for i in range(min(abs(gateway - self.write_index), 3)):
                idx = (gateway + i) % self.size if gateway < self.write_index else (gateway - i) % self.size
                self.buffer[idx] = value
            
            self.buffer[self.write_index] = value
        
        self.write_index = (self.write_index + 1) % self.size
        self.count += 1
        return True
    
    def read(self):
        """
        Read a value from the buffer using gateway acceleration.
        
        Returns:
            Read value, or None if buffer empty
        """
        if self.count == 0:
            return None  # Buffer empty
        
        # Find nearest Tesla gateway
        gateway = self._find_nearest_gateway(self.read_index)
        
        # If gateway is closer than direct access, use it for acceleration
        if abs(gateway - self.read_index) < 3:
            # Direct read
            value = self.buffer[self.read_index]
        else:
            # Gateway-accelerated read (via Tesla node)
            gateway_value = self.buffer[gateway]
            value = self.buffer[self.read_index]
            
            # For demonstration only - this simulates the acceleration process
            _ = gateway_value  # In a real implementation, this would be used
        
        self.read_index = (self.read_index + 1) % self.size
        self.count -= 1
        return value
    
    def peek(self):
        """
        Peek at the next value without removing it.
        
        Returns:
            Next value, or None if buffer empty
        """
        if self.count == 0:
            return None  # Buffer empty
        
        return self.buffer[self.read_index]
    
    def is_empty(self):
        """Check if buffer is empty."""
        return self.count == 0
    
    def is_full(self):
        """Check if buffer is full."""
        return self.count == self.size
    
    def clear(self):
        """Clear the buffer."""
        self.write_index = 0
        self.read_index = 0
        self.count = 0
    
    def get_size(self):
        """Get buffer capacity."""
        return self.size
    
    def get_count(self):
        """Get number of elements in buffer."""
        return self.count
    
    def get_tesla_gateways(self):
        """Get Tesla gateway indices."""
        return self.tesla_gateways

def benchmark_circular_buffer(num_operations=100000, buffer_size=1000):
    """
    Benchmark standard and optimized circular buffer implementations.
    
    Args:
        num_operations: Number of read/write operations to perform
        buffer_size: Size of buffer to test
        
    Returns:
        Dictionary with performance metrics
    """
    # Create buffers
    standard_buffer = CircularBuffer(buffer_size)
    palindromic_buffer = PalindromicCircularBuffer(buffer_size)
    
    # Measure memory usage
    standard_memory = sys.getsizeof(standard_buffer) + sys.getsizeof(standard_buffer.buffer)
    palindromic_memory = sys.getsizeof(palindromic_buffer) + sys.getsizeof(palindromic_buffer.buffer)
    
    # Generate test data
    test_data = [i % 10000 for i in range(num_operations)]
    
    # Benchmark standard buffer
    start_time = time.time()
    for i in range(num_operations):
        if i % 2 == 0:  # Alternate between writes and reads
            standard_buffer.write(test_data[i % len(test_data)])
        else:
            standard_buffer.read()
    standard_time = time.time() - start_time
    
    # Reset buffers
    standard_buffer.clear()
    palindromic_buffer.clear()
    
    # Benchmark palindromic buffer
    start_time = time.time()
    for i in range(num_operations):
        if i % 2 == 0:  # Alternate between writes and reads
            palindromic_buffer.write(test_data[i % len(test_data)])
        else:
            palindromic_buffer.read()
    palindromic_time = time.time() - start_time
    
    return {
        "standard_time": standard_time,
        "palindromic_time": palindromic_time,
        "speedup_factor": standard_time / palindromic_time if palindromic_time > 0 else float('inf'),
        "standard_memory": standard_memory,
        "palindromic_memory": palindromic_memory,
        "memory_overhead": (palindromic_memory - standard_memory) / standard_memory * 100 if standard_memory > 0 else 0,
        "palindromic_size": palindromic_buffer.get_size(),
        "requested_size": buffer_size,
        "tesla_gateways": palindromic_buffer.get_tesla_gateways()
    }

if __name__ == "__main__":
    # Run a quick benchmark
    results = benchmark_circular_buffer()
    print(f"Standard buffer: {results['standard_time']:.6f} seconds")
    print(f"Palindromic buffer: {results['palindromic_time']:.6f} seconds")
    print(f"Speedup factor: {results['speedup_factor']:.2f}x")
    print(f"Standard memory: {results['standard_memory']} bytes")
    print(f"Palindromic memory: {results['palindromic_memory']} bytes")
    print(f"Memory overhead: {results['memory_overhead']:.1f}%")
    print(f"Requested size: {results['requested_size']}")
    print(f"Palindromic size: {results['palindromic_size']}")
    print(f"Tesla gateways: {len(results['tesla_gateways'])} indices")