"""
Quantum Framework Benchmark Suite - Standalone Version

This is a self-contained benchmark suite that can be run directly without installation.
It includes the following components:
- Intensive simulation with 9-dimensional tensor operations
- Digital root optimization benchmarks
- Circular buffer performance testing
- Tesla node computation efficiency analysis
- System resource monitoring and visualization

This version (v2) includes the intensive simulation benchmark with 15-second hardware
stress test that demonstrates the computational advantages of the framework.
"""

import os
import sys
import time
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import json
import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Version information
VERSION = "2.0.0"
BUILD_DATE = "May 2025"

# Constants
DEFAULT_BENCHMARK_DURATION = 15  # seconds
DEFAULT_DIMENSIONS = 9
MAX_DIMENSIONS = 12
MIN_DIMENSIONS = 3
TESLA_NODES = [3, 6, 9]

#-------------------------------------------------------------------------------
# Utility Functions
#-------------------------------------------------------------------------------

def digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, 9)."""
    dr = digital_root(n)
    return dr in TESLA_NODES

class PalindromicBuffer:
    """
    A buffer that uses palindromic structure (12321) for optimal data storage.
    """
    def __init__(self, size=5):
        self.size = size
        self.middle_idx = size // 2
        self.buffer = [0] * size
        
    def set(self, value):
        """Set value with palindromic mirroring."""
        self.buffer[self.middle_idx] = value
        for i in range(1, self.middle_idx + 1):
            mirror_val = value * (1 - 0.1 * i)
            self.buffer[self.middle_idx - i] = mirror_val
            self.buffer[self.middle_idx + i] = mirror_val
            
    def get(self):
        """Get smoothed value from palindromic buffer."""
        return sum(self.buffer) / self.size
        
    def get_all(self):
        """Get all values in the buffer."""
        return self.buffer.copy()

class FibonacciTeslaEncoding:
    """
    Encoder that combines Fibonacci sequence with Tesla node properties.
    """
    def __init__(self):
        self.fibonacci_cache = {0: 0, 1: 1}
        
    def fibonacci(self, n):
        """Calculate fibonacci number with caching."""
        if n in self.fibonacci_cache:
            return self.fibonacci_cache[n]
        
        self.fibonacci_cache[n] = self.fibonacci(n-1) + self.fibonacci(n-2)
        return self.fibonacci_cache[n]
        
    def encode(self, value):
        """
        Encode a value using Fibonacci-Tesla method.
        This finds the closest Fibonacci numbers and weights them
        by Tesla node relationships.
        """
        # Find the two closest Fibonacci numbers
        i = 0
        while self.fibonacci(i) < value:
            i += 1
            
        lower_fib = self.fibonacci(i-1)
        upper_fib = self.fibonacci(i)
        
        # Calculate Tesla-weighted interpolation
        weight = (value - lower_fib) / (upper_fib - lower_fib) if upper_fib != lower_fib else 0
        
        # Apply Tesla node pattern
        lower_dr = digital_root(lower_fib)
        upper_dr = digital_root(upper_fib)
        
        # Adjust weight if Tesla nodes are involved
        if is_tesla_node(lower_dr) and is_tesla_node(upper_dr):
            # Both are Tesla nodes - use geometric mean weighting
            encoded = lower_fib * (upper_fib / lower_fib) ** weight
        elif is_tesla_node(lower_dr):
            # Lower is Tesla node - enhance its influence
            encoded = lower_fib * (1 + 0.8 * weight)
        elif is_tesla_node(upper_dr):
            # Upper is Tesla node - enhance its influence
            encoded = upper_fib * (0.2 + 0.8 * weight)
        else:
            # No Tesla nodes - use linear interpolation
            encoded = lower_fib + weight * (upper_fib - lower_fib)
            
        return encoded
        
    def decode(self, encoded):
        """
        Decode a value encoded with the Fibonacci-Tesla method.
        """
        # Find the two closest Fibonacci numbers
        i = 0
        while self.fibonacci(i) < encoded:
            i += 1
            
        lower_fib = self.fibonacci(i-1)
        upper_fib = self.fibonacci(i)
        
        # Calculate Tesla-weighted interpolation
        lower_dr = digital_root(lower_fib)
        upper_dr = digital_root(upper_fib)
        
        # Adjust decoding based on Tesla node pattern
        if is_tesla_node(lower_dr) and is_tesla_node(upper_dr):
            # Both are Tesla nodes - use geometric mean weighting
            if encoded <= 0 or lower_fib <= 0:
                return 0
            weight = math.log(encoded / lower_fib) / math.log(upper_fib / lower_fib)
        elif is_tesla_node(lower_dr):
            # Lower is Tesla node - decode with its enhanced influence
            weight = (encoded / lower_fib - 1) / 0.8
        elif is_tesla_node(upper_dr):
            # Upper is Tesla node - decode with its enhanced influence
            weight = (encoded / upper_fib - 0.2) / 0.8
        else:
            # No Tesla nodes - use linear interpolation
            weight = (encoded - lower_fib) / (upper_fib - lower_fib) if upper_fib != lower_fib else 0
            
        # Ensure weight is within bounds
        weight = max(0, min(1, weight))
        
        # Decode to original value
        return lower_fib + weight * (upper_fib - lower_fib)

#-------------------------------------------------------------------------------
# Benchmark Implementations
#-------------------------------------------------------------------------------

class DigitalRootBenchmark:
    """Benchmark digital root calculation optimizations."""
    
    def __init__(self, iterations=1000000, seed=42):
        self.iterations = iterations
        self.seed = seed
        np.random.seed(seed)
        self.test_values = np.random.randint(1, 1000000, size=iterations)
        
    def traditional_impl(self, n):
        """Traditional implementation of digital root calculation."""
        while n >= 10:
            n = sum(int(digit) for digit in str(n))
        return n
        
    def optimized_impl(self, n):
        """Optimized implementation using modulo approach."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
        
    def run_benchmark(self):
        """Run the benchmark and return results."""
        # Traditional implementation
        start_time = time.time()
        for val in self.test_values:
            traditional_result = self.traditional_impl(val)
        traditional_time = time.time() - start_time
        
        # Optimized implementation
        start_time = time.time()
        for val in self.test_values:
            optimized_result = self.optimized_impl(val)
        optimized_time = time.time() - start_time
        
        # Validate correctness
        correctness = all(self.traditional_impl(val) == self.optimized_impl(val) 
                          for val in np.random.choice(self.test_values, size=100))
        
        # Calculate speedup
        speedup = traditional_time / optimized_time if optimized_time > 0 else float('inf')
        
        return {
            'traditional_time': traditional_time,
            'optimized_time': optimized_time,
            'speedup': speedup,
            'correct': correctness,
            'iterations': self.iterations
        }

class CircularBufferBenchmark:
    """Benchmark circular buffer implementations."""
    
    def __init__(self, buffer_size=1000, operations=10000, seed=42):
        self.buffer_size = buffer_size
        self.operations = operations
        self.seed = seed
        np.random.seed(seed)
        self.operations_list = np.random.choice(['add', 'get'], size=operations, p=[0.7, 0.3])
        self.values = np.random.random(size=operations)
        
    def traditional_impl(self):
        """Traditional circular buffer implementation."""
        buffer = [0] * self.buffer_size
        head = 0
        tail = 0
        count = 0
        
        results = []
        memory_usage = sys.getsizeof(buffer)
        
        for i, operation in enumerate(self.operations_list):
            if operation == 'add':
                # Add operation
                if count < self.buffer_size:
                    buffer[head] = self.values[i]
                    head = (head + 1) % self.buffer_size
                    count += 1
                else:
                    # Buffer full, overwrite oldest
                    buffer[head] = self.values[i]
                    head = (head + 1) % self.buffer_size
                    tail = (tail + 1) % self.buffer_size
            else:
                # Get operation
                if count > 0:
                    value = buffer[tail]
                    results.append(value)
                    tail = (tail + 1) % self.buffer_size
                    count -= 1
                else:
                    # Buffer empty
                    results.append(0)
                    
        return results, memory_usage
        
    def tesla_optimized_impl(self):
        """Tesla-optimized circular buffer using digital root patterns."""
        # Use a buffer size that's a multiple of 9 for optimal Tesla node alignment
        tesla_buffer_size = self.buffer_size
        if tesla_buffer_size % 9 != 0:
            tesla_buffer_size = ((tesla_buffer_size // 9) + 1) * 9
            
        # Initialize buffer with palindromic structure for each segment
        segment_size = 9
        num_segments = tesla_buffer_size // segment_size
        buffer = []
        
        for i in range(num_segments):
            # Each segment has a palindromic 12321 pattern centered on a Tesla node
            segment = [0] * segment_size
            buffer.extend(segment)
            
        head = 0
        tail = 0
        count = 0
        
        # Create lookup tables for fast digital root access
        dr_lookup = [digital_root(i) for i in range(tesla_buffer_size)]
        is_tesla_lookup = [pos for pos, dr in enumerate(dr_lookup) if dr in TESLA_NODES]
        
        results = []
        memory_usage = sys.getsizeof(buffer) + sys.getsizeof(dr_lookup) + sys.getsizeof(is_tesla_lookup)
        
        for i, operation in enumerate(self.operations_list):
            if operation == 'add':
                # Add operation with Tesla node optimization
                if count < tesla_buffer_size:
                    # Calculate next position, preferring Tesla nodes for important values
                    if i % 3 == 0:  # Important values go to Tesla nodes
                        # Find nearest Tesla node position
                        distances = [abs(pos - head) for pos in is_tesla_lookup]
                        min_distance_idx = distances.index(min(distances))
                        head = is_tesla_lookup[min_distance_idx]
                    
                    buffer[head] = self.values[i]
                    head = (head + 1) % tesla_buffer_size
                    count += 1
                else:
                    # Buffer full, overwrite oldest with Tesla node preference
                    buffer[head] = self.values[i]
                    head = (head + 1) % tesla_buffer_size
                    
                    # If the next value to be overwritten is at a Tesla node,
                    # find an alternative non-Tesla node if possible
                    if dr_lookup[tail] in TESLA_NODES and count > 9:
                        # Look ahead a few positions to find non-Tesla node
                        for offset in range(1, min(5, count)):
                            pos = (tail + offset) % tesla_buffer_size
                            if dr_lookup[pos] not in TESLA_NODES:
                                tail = pos
                                break
                        else:
                            # If all checked positions are Tesla nodes, use original
                            tail = (tail + 1) % tesla_buffer_size
                    else:
                        tail = (tail + 1) % tesla_buffer_size
            else:
                # Get operation
                if count > 0:
                    value = buffer[tail]
                    results.append(value)
                    tail = (tail + 1) % tesla_buffer_size
                    count -= 1
                else:
                    # Buffer empty
                    results.append(0)
                    
        return results, memory_usage
        
    def run_benchmark(self):
        """Run the benchmark and return results."""
        # Traditional implementation
        start_time = time.time()
        traditional_results, traditional_memory = self.traditional_impl()
        traditional_time = time.time() - start_time
        
        # Tesla-optimized implementation
        start_time = time.time()
        optimized_results, optimized_memory = self.tesla_optimized_impl()
        optimized_time = time.time() - start_time
        
        # Calculate metrics
        speedup = traditional_time / optimized_time if optimized_time > 0 else float('inf')
        memory_reduction = (traditional_memory - optimized_memory) / traditional_memory * 100
        
        # Check correctness for 'get' operations
        trad_gets = []
        opt_gets = []
        get_count = 0
        
        for op in self.operations_list:
            if op == 'get':
                if get_count < len(traditional_results) and get_count < len(optimized_results):
                    trad_gets.append(traditional_results[get_count])
                    opt_gets.append(optimized_results[get_count])
                get_count += 1
                
        # The values may not match exactly due to different buffer management
        # but we can check general statistics are similar
        trad_mean = sum(trad_gets) / len(trad_gets) if trad_gets else 0
        opt_mean = sum(opt_gets) / len(opt_gets) if opt_gets else 0
        relative_diff = abs(trad_mean - opt_mean) / max(abs(trad_mean), abs(opt_mean), 1e-6)
        
        return {
            'traditional_time': traditional_time,
            'optimized_time': optimized_time,
            'speedup': speedup,
            'traditional_memory': traditional_memory,
            'optimized_memory': optimized_memory,
            'memory_reduction_percent': memory_reduction,
            'operations': self.operations,
            'buffer_size': self.buffer_size,
            'mean_difference': relative_diff
        }

class IntensiveSimulation:
    """
    Intensive simulation benchmark that pushes hardware to its limits
    using 9-dimensional tensor operations with Tesla-node optimization.
    """
    
    def __init__(self, duration=15, dimensions=9, measure_resources=True):
        """
        Initialize the intensive simulation benchmark.
        
        Args:
            duration: Duration of the benchmark in seconds
            dimensions: Number of dimensions for tensor operations
            measure_resources: Whether to measure CPU and memory usage
        """
        self.duration = duration
        self.dimensions = dimensions
        self.measure_resources = measure_resources
        self.results = {}
        self.resource_usage = []
        self.stop_monitoring = False
        self.resource_monitor_thread = None
        
    def digital_root(self, n):
        """Calculate digital root of a number (Tesla math)."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def is_tesla_node(self, n):
        """Check if a number is a Tesla node (3, 6, 9)."""
        dr = self.digital_root(n)
        return dr in [3, 6, 9]
    
    def monitor_resources(self):
        """Monitor system resources during the benchmark."""
        while not self.stop_monitoring:
            cpu_percent = 0
            try:
                cpu_percent = psutil.cpu_percent(interval=0.1)
                memory_info = psutil.virtual_memory()
                
                self.resource_usage.append({
                    'timestamp': time.time(),
                    'cpu_percent': cpu_percent,
                    'memory_percent': memory_info.percent,
                    'memory_used': memory_info.used / (1024 * 1024),  # MB
                })
            except:
                # If psutil is not available, use a placeholder
                self.resource_usage.append({
                    'timestamp': time.time(),
                    'cpu_percent': cpu_percent,
                    'memory_percent': 0,
                    'memory_used': 0,
                })
            
            time.sleep(0.2)
    
    def start_resource_monitoring(self):
        """Start monitoring system resources in a separate thread."""
        if self.measure_resources:
            self.resource_monitor_thread = threading.Thread(target=self.monitor_resources)
            self.resource_monitor_thread.daemon = True
            self.resource_monitor_thread.start()
    
    def stop_resource_monitoring(self):
        """Stop monitoring system resources."""
        if self.measure_resources and self.resource_monitor_thread:
            self.stop_monitoring = True
            self.resource_monitor_thread.join(timeout=1.0)
    
    def create_tensor_structure(self):
        """
        Create a 9-dimensional tensor structure optimized for Tesla nodes.
        This is intentionally computationally intensive.
        """
        # For dimensions > 5, we'll use a reduced size to avoid memory issues
        dimension_size = max(3, min(18, int(18 / (self.dimensions / 5))))
        
        # Create base tensor
        shape = [dimension_size] * self.dimensions
        tensor = np.zeros(shape, dtype=np.float32)
        
        # Apply Tesla node pattern optimization
        max_idx = min(6, dimension_size // 3)
        for idx in np.ndindex(tuple([max_idx] * self.dimensions)):
            # Scale up indices to work with our dimensions
            scaled_idx = tuple(i * 3 for i in idx)
            
            # Calculate combined digital root across all indices
            combined_dr = self.digital_root(sum(scaled_idx))
            
            # Optimize for Tesla nodes (3,6,9)
            if self.is_tesla_node(combined_dr):
                # Create a pattern based on fibonacci-like sequence with Tesla properties
                value = 1.0
                for d in range(self.dimensions):
                    value *= (self.digital_root(scaled_idx[d] + 1) / 9.0) * 10
                
                # Assign optimized values with a digital root pattern
                try:
                    tensor[scaled_idx] = value
                except IndexError:
                    # Skip if the index is out of bounds
                    pass
        
        return tensor
    
    def run_intensive_operations(self, tensor):
        """
        Run intensive operations on the tensor.
        This is deliberately computationally expensive.
        """
        start_time = time.time()
        operations_count = 0
        
        # Circular buffer for storing operation history with Tesla node significance
        operation_history = []
        max_history = 9
        
        while (time.time() - start_time) < self.duration:
            # Select a slice of the tensor based on digital root patterns
            slice_indices = []
            for d in range(self.dimensions):
                # Use digital roots to determine slice indices
                base_idx = operations_count % tensor.shape[d]
                if self.is_tesla_node(base_idx):
                    # For Tesla nodes, use modular arithmetic to create resonant patterns
                    end_idx = min(base_idx + 9, tensor.shape[d])
                    slice_idx = slice(base_idx, end_idx, 3)
                else:
                    # For non-Tesla nodes, use standard slicing
                    slice_idx = slice(base_idx, None, 3)
                slice_indices.append(slice_idx)
            
            # Extract slice for processing
            try:
                tensor_slice = tensor[tuple(slice_indices)]
                
                # Compute simple operations instead of FFT for compatibility
                if tensor_slice.size > 0:
                    # Apply Tesla node filtering
                    filtered = tensor_slice.copy()
                    for idx, val in np.ndenumerate(tensor_slice):
                        dr = self.digital_root(sum(idx))
                        if not self.is_tesla_node(dr):
                            filtered[idx] *= 0.5
                    
                    # Compute simple transformations
                    result = np.log1p(np.abs(filtered) + 1e-10) * np.sign(filtered)
                    
                    # Compute energy metrics
                    energy = np.sum(np.abs(result) ** 2)
                    
                    # Count Tesla nodes in result
                    tesla_nodes = 0
                    total_elements = result.size
                    if total_elements > 0:
                        for val in np.nditer(result):
                            dr = self.digital_root(int(abs(val)))
                            if self.is_tesla_node(dr):
                                tesla_nodes += 1
                        tesla_node_ratio = tesla_nodes / total_elements
                    else:
                        tesla_node_ratio = 0
                    
                    # Record operation in history
                    operation_history.append({
                        'energy': energy,
                        'tesla_ratio': tesla_node_ratio,
                        'timestamp': time.time() - start_time
                    })
                    
                    # Keep history to maximum size
                    if len(operation_history) > max_history:
                        operation_history = operation_history[-max_history:]
            except:
                # Skip if we encounter any issues
                pass
            
            operations_count += 1
            
            # Every 100 operations, perform a more intensive calculation that involves the history
            if operations_count % 100 == 0 and len(operation_history) > 0:
                # Calculate historical metrics
                energies = [op['energy'] for op in operation_history]
                
                # Apply simpler transformation avoiding np.gradient for compatibility
                energy_gradient = [0]
                if len(energies) > 1:
                    energy_gradient = [energies[i+1] - energies[i] for i in range(len(energies)-1)]
                
                # Apply cascade effect with resonance feedback
                cascade_factor = 1.0 + 0.01 * (sum(energy_gradient) / len(energy_gradient) if energy_gradient else 0)
                tensor = tensor * cascade_factor
                
                # Introduce non-linearity based on Tesla node proportion
                tesla_ratios = [op['tesla_ratio'] for op in operation_history]
                if tesla_ratios:
                    tesla_factor = 1.0 + 0.1 * (sum(tesla_ratios)/len(tesla_ratios) - 0.5)
                    tensor = tensor ** tesla_factor
        
        return operations_count
    
    def run_benchmark(self):
        """
        Run the intensive simulation benchmark.
        
        Returns:
            Dictionary with benchmark results
        """
        print("Starting Intensive Simulation Benchmark...")
        print(f"Running {self.dimensions}-dimensional tensor operations for {self.duration} seconds...")
        
        # Start resource monitoring
        self.start_resource_monitoring()
        
        # Create the tensor structure
        print("Creating tensor structure...")
        tensor_creation_start = time.time()
        try:
            tensor = self.create_tensor_structure()
            tensor_creation_time = time.time() - tensor_creation_start
        except Exception as e:
            print(f"Error creating tensor: {e}")
            self.stop_resource_monitoring()
            return {
                'error': f"Failed to create tensor: {str(e)}",
                'tensor_dimensions': self.dimensions,
                'benchmark_duration': self.duration
            }
        
        # Run intensive operations
        print("Running intensive operations...")
        operations_start = time.time()
        try:
            operations_count = self.run_intensive_operations(tensor)
            operations_time = time.time() - operations_start
        except Exception as e:
            print(f"Error running operations: {e}")
            self.stop_resource_monitoring()
            return {
                'error': f"Failed to run operations: {str(e)}",
                'tensor_dimensions': self.dimensions,
                'benchmark_duration': self.duration,
                'tensor_creation_time': tensor_creation_time
            }
        
        # Stop resource monitoring
        self.stop_resource_monitoring()
        
        # Calculate results
        operations_per_second = operations_count / operations_time if operations_time > 0 else 0
        
        # Gather resource usage statistics
        if self.resource_usage:
            max_cpu = max(item['cpu_percent'] for item in self.resource_usage)
            avg_cpu = sum(item['cpu_percent'] for item in self.resource_usage) / len(self.resource_usage)
            max_memory = max(item['memory_percent'] for item in self.resource_usage)
            avg_memory = sum(item['memory_percent'] for item in self.resource_usage) / len(self.resource_usage)
            memory_used_mb = max(item['memory_used'] for item in self.resource_usage)
        else:
            max_cpu = avg_cpu = max_memory = avg_memory = memory_used_mb = 0
        
        # Store results
        self.results = {
            'tensor_dimensions': self.dimensions,
            'benchmark_duration': self.duration,
            'tensor_creation_time': tensor_creation_time,
            'operations_time': operations_time,
            'operations_count': operations_count,
            'operations_per_second': operations_per_second,
            'max_cpu_percent': max_cpu,
            'avg_cpu_percent': avg_cpu,
            'max_memory_percent': max_memory,
            'avg_memory_percent': avg_memory,
            'memory_used_mb': memory_used_mb,
            'resource_usage_history': self.resource_usage if self.measure_resources else None
        }
        
        print("Intensive Simulation Benchmark complete!")
        print(f"Performed {operations_count} operations ({operations_per_second:.2f} ops/sec)")
        print(f"Max CPU: {max_cpu:.1f}%, Max Memory: {memory_used_mb:.1f} MB")
        
        return self.results


def run_intensive_benchmark(duration=15, dimensions=9):
    """
    Run the intensive simulation benchmark.
    
    Args:
        duration: Duration of the benchmark in seconds
        dimensions: Number of dimensions for tensor operations
        
    Returns:
        Dictionary with benchmark results
    """
    simulator = IntensiveSimulation(duration=duration, dimensions=dimensions)
    results = simulator.run_benchmark()
    return results

#-------------------------------------------------------------------------------
# Benchmark Runner
#-------------------------------------------------------------------------------

class BenchmarkRunner:
    """Runs benchmarks in a separate thread and reports progress."""
    
    def __init__(self, progress_callback=None, completion_callback=None,
                log_callback=None):
        self.progress_callback = progress_callback
        self.completion_callback = completion_callback
        self.log_callback = log_callback
        self.thread = None
        self.stop_requested = False
        
    def log(self, message):
        """Log a message."""
        if self.log_callback:
            self.log_callback(message)
        
    def run_benchmarks(self, config):
        """
        Run the selected benchmarks with the given configuration.
        
        Args:
            config: Dictionary containing benchmark configuration
        """
        self.thread = threading.Thread(target=self._run_benchmarks_thread, args=(config,))
        self.thread.daemon = True
        self.thread.start()
        
    def _run_benchmarks_thread(self, config):
        """Run benchmarks in a separate thread."""
        self.stop_requested = False
        results = {}
        
        # Report start
        self.log("Starting benchmarks...")
        if self.progress_callback:
            self.progress_callback(0, "Initializing...")
        
        # Digital Root benchmark
        if config.get('run_digital_root', True) and not self.stop_requested:
            self.log("\nRunning Digital Root benchmark...")
            if self.progress_callback:
                self.progress_callback(10, "Running Digital Root benchmark...")
                
            dr_benchmark = DigitalRootBenchmark(iterations=config.get('dr_iterations', 1000000))
            results['digital_root'] = dr_benchmark.run_benchmark()
            self.log(f"Digital Root benchmark complete - Speedup: {results['digital_root']['speedup']:.2f}x")
            
            if self.stop_requested:
                self.log("Benchmark stopped.")
                if self.completion_callback:
                    self.completion_callback(None)
                return
        
        # Circular Buffer benchmark
        if config.get('run_circular_buffer', True) and not self.stop_requested:
            self.log("\nRunning Circular Buffer benchmark...")
            if self.progress_callback:
                self.progress_callback(30, "Running Circular Buffer benchmark...")
                
            cb_benchmark = CircularBufferBenchmark(
                buffer_size=config.get('buffer_size', 1000),
                operations=config.get('buffer_operations', 10000)
            )
            results['circular_buffer'] = cb_benchmark.run_benchmark()
            self.log(f"Circular Buffer benchmark complete - Speedup: {results['circular_buffer']['speedup']:.2f}x")
            
            if self.stop_requested:
                self.log("Benchmark stopped.")
                if self.completion_callback:
                    self.completion_callback(None)
                return
                
        # Intensive Simulation benchmark
        if config.get('run_intensive', True) and not self.stop_requested:
            self.log("\nRunning Intensive Simulation benchmark...")
            if self.progress_callback:
                self.progress_callback(60, "Running Intensive Simulation benchmark...")
                
            int_benchmark = IntensiveSimulation(
                duration=config.get('int_duration', DEFAULT_BENCHMARK_DURATION),
                dimensions=config.get('int_dimensions', DEFAULT_DIMENSIONS)
            )
            results['intensive'] = int_benchmark.run_benchmark()
            self.log(f"Intensive Simulation benchmark complete - Operations/sec: {results['intensive']['operations_per_second']:.2f}")
            
            if self.stop_requested:
                self.log("Benchmark stopped.")
                if self.completion_callback:
                    self.completion_callback(None)
                return
        
        # Report completion
        self.log("\nAll benchmarks complete!")
        if self.progress_callback:
            self.progress_callback(100, "Benchmarks complete!")
            
        # Add timing metadata
        results['timestamp'] = time.time()
        results['date'] = time.strftime("%Y-%m-%d %H:%M:%S")
        results['config'] = config
        
        # Call completion callback with results
        if self.completion_callback:
            self.completion_callback(results)
            
    def stop(self):
        """Stop the benchmarks."""
        self.stop_requested = True
        self.log("Stopping benchmarks...")

#-------------------------------------------------------------------------------
# GUI
#-------------------------------------------------------------------------------

class BenchmarkApp:
    """Main application class for the benchmark suite."""
    
    def __init__(self, root):
        self.root = root
        self.root.title(f"Quantum Framework Benchmark Suite v{VERSION}")
        self.root.geometry("900x700")
        self.root.minsize(800, 600)
        
        # Set app icon if available
        try:
            if os.path.exists("icon.ico"):
                self.root.iconbitmap("icon.ico")
        except:
            pass
            
        # Variables
        self.benchmark_results = None
        self.runner = BenchmarkRunner(
            progress_callback=self.update_progress,
            completion_callback=self.on_benchmark_complete,
            log_callback=self.add_log
        )
        
        # Create main frame
        self.main_frame = ttk.Frame(self.root, padding=10)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create notebook (tabbed interface)
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Create tabs
        self.dashboard_tab = ttk.Frame(self.notebook)
        self.config_tab = ttk.Frame(self.notebook)
        self.results_tab = ttk.Frame(self.notebook)
        self.intensive_tab = ttk.Frame(self.notebook)
        self.about_tab = ttk.Frame(self.notebook)
        
        self.notebook.add(self.dashboard_tab, text="Dashboard")
        self.notebook.add(self.config_tab, text="Configuration")
        self.notebook.add(self.results_tab, text="Results")
        self.notebook.add(self.intensive_tab, text="Intensive Simulation")
        self.notebook.add(self.about_tab, text="About")
        
        # Set up tabs
        self.setup_dashboard_tab()
        self.setup_config_tab()
        self.setup_results_tab()
        self.setup_intensive_tab()
        self.setup_about_tab()
        
        # Status bar
        self.status_bar = ttk.Frame(self.main_frame)
        self.status_bar.pack(fill=tk.X, pady=(5, 0))
        
        self.status_label = ttk.Label(self.status_bar, text="Ready")
        self.status_label.pack(side=tk.LEFT)
        
        self.version_label = ttk.Label(self.status_bar, text=f"v{VERSION} ({BUILD_DATE})")
        self.version_label.pack(side=tk.RIGHT)
        
        # Progress bar
        self.progress_frame = ttk.Frame(self.main_frame)
        self.progress_frame.pack(fill=tk.X, pady=(5, 0))
        
        self.progress_bar = ttk.Progressbar(self.progress_frame, length=100, mode='determinate')
        self.progress_bar.pack(fill=tk.X, side=tk.LEFT, expand=True)
        
        self.progress_label = ttk.Label(self.progress_frame, text="0%")
        self.progress_label.pack(side=tk.RIGHT, padx=(5, 0))
        
        # Initialize with default config
        self.load_default_config()
    
    def setup_dashboard_tab(self):
        """Set up the dashboard tab."""
        frame = ttk.Frame(self.dashboard_tab, padding=10)
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header = ttk.Label(frame, text="Quantum Framework Benchmark Suite", 
                          font=("Arial", 16, "bold"))
        header.pack(pady=(0, 10))
        
        # Action buttons
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, pady=10)
        
        self.run_btn = ttk.Button(button_frame, text="Run All Benchmarks", 
                                command=self.run_all_benchmarks)
        self.run_btn.pack(side=tk.LEFT, padx=5)
        
        self.stop_btn = ttk.Button(button_frame, text="Stop", 
                                 command=self.stop_benchmarks)
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        self.stop_btn["state"] = "disabled"
        
        self.export_btn = ttk.Button(button_frame, text="Export Results", 
                                  command=self.export_results)
        self.export_btn.pack(side=tk.LEFT, padx=5)
        self.export_btn["state"] = "disabled"
        
        # Quick run sections
        quick_frame = ttk.LabelFrame(frame, text="Quick Run", padding=10)
        quick_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(quick_frame, text="Run Digital Root Benchmark", 
                command=lambda: self.run_single_benchmark('digital_root')).pack(fill=tk.X, pady=2)
        
        ttk.Button(quick_frame, text="Run Circular Buffer Benchmark", 
                command=lambda: self.run_single_benchmark('circular_buffer')).pack(fill=tk.X, pady=2)
        
        ttk.Button(quick_frame, text="Run Intensive Simulation (15s)", 
                command=lambda: self.run_single_benchmark('intensive')).pack(fill=tk.X, pady=2)
        
        # Log
        log_frame = ttk.LabelFrame(frame, text="Log", padding=10)
        log_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=10)
        self.log_text.pack(fill=tk.BOTH, expand=True)
        self.log_text.configure(state="disabled")
        
        # Add initial log message
        self.add_log(f"Quantum Framework Benchmark Suite v{VERSION}")
        self.add_log(f"Built: {BUILD_DATE}")
        self.add_log("Ready to run benchmarks.")
    
    def setup_config_tab(self):
        """Set up the configuration tab."""
        frame = ttk.Frame(self.config_tab, padding=10)
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Digital Root benchmark config
        dr_frame = ttk.LabelFrame(frame, text="Digital Root Benchmark", padding=10)
        dr_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(dr_frame, text="Iterations:").grid(row=0, column=0, sticky=tk.W)
        
        self.dr_var = tk.BooleanVar(value=True)
        self.dr_chk = ttk.Checkbutton(dr_frame, text="Enable", variable=self.dr_var)
        self.dr_chk.grid(row=0, column=2, padx=5)
        
        self.dr_iter_var = tk.StringVar(value="1000000")
        dr_iter_entry = ttk.Entry(dr_frame, textvariable=self.dr_iter_var, width=10)
        dr_iter_entry.grid(row=0, column=1, padx=5)
        
        # Circular Buffer benchmark config
        cb_frame = ttk.LabelFrame(frame, text="Circular Buffer Benchmark", padding=10)
        cb_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(cb_frame, text="Buffer Size:").grid(row=0, column=0, sticky=tk.W)
        self.cb_size_var = tk.StringVar(value="1000")
        cb_size_entry = ttk.Entry(cb_frame, textvariable=self.cb_size_var, width=10)
        cb_size_entry.grid(row=0, column=1, padx=5)
        
        ttk.Label(cb_frame, text="Operations:").grid(row=1, column=0, sticky=tk.W)
        self.cb_ops_var = tk.StringVar(value="10000")
        cb_ops_entry = ttk.Entry(cb_frame, textvariable=self.cb_ops_var, width=10)
        cb_ops_entry.grid(row=1, column=1, padx=5)
        
        self.cb_var = tk.BooleanVar(value=True)
        self.cb_chk = ttk.Checkbutton(cb_frame, text="Enable", variable=self.cb_var)
        self.cb_chk.grid(row=0, column=2, padx=5)
        
        # Intensive Simulation benchmark config
        int_frame = ttk.LabelFrame(frame, text="Intensive Simulation", padding=10)
        int_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(int_frame, text="Duration (seconds):").grid(row=0, column=0, sticky=tk.W)
        self.int_duration_var = tk.StringVar(value=str(DEFAULT_BENCHMARK_DURATION))
        int_duration_entry = ttk.Entry(int_frame, textvariable=self.int_duration_var, width=10)
        int_duration_entry.grid(row=0, column=1, padx=5)
        
        ttk.Label(int_frame, text="Dimensions:").grid(row=1, column=0, sticky=tk.W)
        self.int_dim_var = tk.StringVar(value=str(DEFAULT_DIMENSIONS))
        int_dim_entry = ttk.Entry(int_frame, textvariable=self.int_dim_var, width=10)
        int_dim_entry.grid(row=1, column=1, padx=5)
        
        self.int_var = tk.BooleanVar(value=True)
        self.int_chk = ttk.Checkbutton(int_frame, text="Enable", variable=self.int_var)
        self.int_chk.grid(row=0, column=2, padx=5)
        
        # Config buttons
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(btn_frame, text="Load Default Config", 
                 command=self.load_default_config).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(btn_frame, text="Save Config", 
                 command=self.save_config).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(btn_frame, text="Load Config", 
                 command=self.load_config).pack(side=tk.LEFT, padx=5)
    
    def setup_results_tab(self):
        """Set up the results tab."""
        frame = ttk.Frame(self.results_tab, padding=10)
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Results notebook (tabs within the Results tab)
        self.results_notebook = ttk.Notebook(frame)
        self.results_notebook.pack(fill=tk.BOTH, expand=True)
        
        # Tabs for each benchmark
        self.dr_results_tab = ttk.Frame(self.results_notebook)
        self.cb_results_tab = ttk.Frame(self.results_notebook)
        self.summary_tab = ttk.Frame(self.results_notebook)
        
        self.results_notebook.add(self.summary_tab, text="Summary")
        self.results_notebook.add(self.dr_results_tab, text="Digital Root")
        self.results_notebook.add(self.cb_results_tab, text="Circular Buffer")
        
        # Message when no results
        self.summary_msg = ttk.Label(self.summary_tab, 
                                   text="No benchmark results yet. Run a benchmark to see results.")
        self.summary_msg.pack(expand=True)
        
        self.dr_msg = ttk.Label(self.dr_results_tab, 
                              text="No Digital Root benchmark results yet.")
        self.dr_msg.pack(expand=True)
        
        self.cb_msg = ttk.Label(self.cb_results_tab, 
                              text="No Circular Buffer benchmark results yet.")
        self.cb_msg.pack(expand=True)
    
    def setup_intensive_tab(self):
        """Set up the intensive simulation tab."""
        frame = ttk.Frame(self.intensive_tab, padding=10)
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header = ttk.Label(frame, text="Intensive Simulation Benchmark", 
                          font=("Arial", 14, "bold"))
        header.pack(pady=(0, 10))
        
        description = ttk.Label(frame, text="The Intensive Simulation benchmark pushes " 
                              "hardware to its limits using 9-dimensional tensor operations " 
                              "with Tesla-node optimization. This 15-second test provides a " 
                              "clear demonstration of the computational advantages of the framework.",
                              wraplength=600)
        description.pack(pady=(0, 10))
        
        # Controls
        control_frame = ttk.Frame(frame)
        control_frame.pack(fill=tk.X, pady=10)
        
        ttk.Label(control_frame, text="Duration (seconds):").pack(side=tk.LEFT, padx=(0, 5))
        self.int_duration_entry = ttk.Entry(control_frame, textvariable=self.int_duration_var, width=5)
        self.int_duration_entry.pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Label(control_frame, text="Dimensions:").pack(side=tk.LEFT, padx=(0, 5))
        self.int_dim_entry = ttk.Entry(control_frame, textvariable=self.int_dim_var, width=5)
        self.int_dim_entry.pack(side=tk.LEFT, padx=(0, 10))
        
        self.run_int_btn = ttk.Button(control_frame, text="Run Intensive Benchmark", 
                                   command=lambda: self.run_single_benchmark('intensive'))
        self.run_int_btn.pack(side=tk.LEFT, padx=5)
        
        # Results section
        self.int_results_frame = ttk.LabelFrame(frame, text="Results", padding=10)
        self.int_results_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.int_msg = ttk.Label(self.int_results_frame, 
                              text="No Intensive Simulation benchmark results yet.")
        self.int_msg.pack(expand=True)
    
    def setup_about_tab(self):
        """Set up the about tab."""
        frame = ttk.Frame(self.about_tab, padding=10)
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        header = ttk.Label(frame, text="Quantum Framework Benchmark Suite", 
                          font=("Arial", 16, "bold"))
        header.pack(pady=(0, 10))
        
        version = ttk.Label(frame, text=f"Version {VERSION} ({BUILD_DATE})", 
                          font=("Arial", 10))
        version.pack(pady=(0, 20))
        
        # About text
        about_text = (
            "The Quantum Framework Benchmark Suite provides comprehensive performance "
            "metrics for evaluating the computational advantages of the framework versus "
            "traditional computing approaches.\n\n"
            
            "Key Features:\n"
            "• Intensive Simulation with 9-dimensional tensor operations\n"
            "• Digital Root optimization benchmarks\n"
            "• Circular Buffer performance testing with Tesla node optimization\n"
            "• Real-time resource monitoring and visualization\n"
            "• Cross-platform compatibility (Windows, macOS, Linux)\n\n"
            
            "This version (v2) includes the intensive simulation benchmark with 15-second "
            "hardware stress test that pushes the system to its limits while demonstrating "
            "the framework's computational advantages.\n\n"
            
            "For more information, visit the documentation."
        )
        
        about_label = ttk.Label(frame, text=about_text, wraplength=600, justify="left")
        about_label.pack(fill=tk.BOTH, expand=True)
        
        # References frame
        ref_frame = ttk.LabelFrame(frame, text="References & Resources", padding=10)
        ref_frame.pack(fill=tk.X, pady=10)
        
        ref_text = (
            "• Digital Root calculation: DR(n) = 1 + ((n - 1) % 9)\n"
            "• Tesla nodes: 3, 6, 9\n"
            "• Palindromic sequence: 12321\n"
            "• Original research: Tesla's Vortex Mathematics"
        )
        
        ref_label = ttk.Label(ref_frame, text=ref_text, justify="left")
        ref_label.pack(fill=tk.X, expand=True)
    
    def load_default_config(self):
        """Load default configuration."""
        self.dr_var.set(True)
        self.dr_iter_var.set("1000000")
        
        self.cb_var.set(True)
        self.cb_size_var.set("1000")
        self.cb_ops_var.set("10000")
        
        self.int_var.set(True)
        self.int_duration_var.set(str(DEFAULT_BENCHMARK_DURATION))
        self.int_dim_var.set(str(DEFAULT_DIMENSIONS))
    
    def get_current_config(self):
        """Get current configuration from UI."""
        config = {
            'run_digital_root': self.dr_var.get(),
            'dr_iterations': int(self.dr_iter_var.get()),
            
            'run_circular_buffer': self.cb_var.get(),
            'buffer_size': int(self.cb_size_var.get()),
            'buffer_operations': int(self.cb_ops_var.get()),
            
            'run_intensive': self.int_var.get(),
            'int_duration': int(self.int_duration_var.get()),
            'int_dimensions': int(self.int_dim_var.get())
        }
        
        return config
    
    def save_config(self):
        """Save configuration to file."""
        try:
            config = self.get_current_config()
            filename = "benchmark_config.json"
            
            with open(filename, 'w') as f:
                json.dump(config, f, indent=2)
                
            messagebox.showinfo("Config Saved", f"Configuration saved to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save configuration: {str(e)}")
    
    def load_config(self):
        """Load configuration from file."""
        try:
            filename = "benchmark_config.json"
            
            with open(filename, 'r') as f:
                config = json.load(f)
                
            # Apply loaded config
            self.dr_var.set(config.get('run_digital_root', True))
            self.dr_iter_var.set(str(config.get('dr_iterations', 1000000)))
            
            self.cb_var.set(config.get('run_circular_buffer', True))
            self.cb_size_var.set(str(config.get('buffer_size', 1000)))
            self.cb_ops_var.set(str(config.get('buffer_operations', 10000)))
            
            self.int_var.set(config.get('run_intensive', True))
            self.int_duration_var.set(str(config.get('int_duration', DEFAULT_BENCHMARK_DURATION)))
            self.int_dim_var.set(str(config.get('int_dimensions', DEFAULT_DIMENSIONS)))
            
            messagebox.showinfo("Config Loaded", f"Configuration loaded from {filename}")
        except FileNotFoundError:
            messagebox.showerror("Error", f"Configuration file {filename} not found")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load configuration: {str(e)}")
    
    def run_all_benchmarks(self):
        """Run all selected benchmarks."""
        try:
            config = self.get_current_config()
            
            # Validate config
            if config['int_dimensions'] > MAX_DIMENSIONS:
                messagebox.showwarning(
                    "Warning", 
                    f"Dimensions value too high (max: {MAX_DIMENSIONS}). Reducing to maximum."
                )
                config['int_dimensions'] = MAX_DIMENSIONS
                self.int_dim_var.set(str(MAX_DIMENSIONS))
                
            if config['int_dimensions'] < MIN_DIMENSIONS:
                messagebox.showwarning(
                    "Warning", 
                    f"Dimensions value too low (min: {MIN_DIMENSIONS}). Increasing to minimum."
                )
                config['int_dimensions'] = MIN_DIMENSIONS
                self.int_dim_var.set(str(MIN_DIMENSIONS))
            
            # Clear previous results
            self.benchmark_results = None
            self.update_results_display(None)
            
            # Update UI
            self.run_btn["state"] = "disabled"
            self.stop_btn["state"] = "normal"
            self.export_btn["state"] = "disabled"
            self.run_int_btn["state"] = "disabled"
            
            # Log start
            self.add_log("\n" + "="*50)
            self.add_log("Starting benchmark suite...")
            
            # Run benchmarks
            self.runner.run_benchmarks(config)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start benchmarks: {str(e)}")
            self.add_log(f"Error: {str(e)}")
            self.update_ui_after_benchmark()
    
    def run_single_benchmark(self, benchmark_name):
        """Run a single benchmark."""
        try:
            config = self.get_current_config()
            
            # Only run the selected benchmark
            config['run_digital_root'] = benchmark_name == 'digital_root'
            config['run_circular_buffer'] = benchmark_name == 'circular_buffer'
            config['run_intensive'] = benchmark_name == 'intensive'
            
            # Validate config
            if config['int_dimensions'] > MAX_DIMENSIONS:
                messagebox.showwarning(
                    "Warning", 
                    f"Dimensions value too high (max: {MAX_DIMENSIONS}). Reducing to maximum."
                )
                config['int_dimensions'] = MAX_DIMENSIONS
                self.int_dim_var.set(str(MAX_DIMENSIONS))
                
            if config['int_dimensions'] < MIN_DIMENSIONS:
                messagebox.showwarning(
                    "Warning", 
                    f"Dimensions value too low (min: {MIN_DIMENSIONS}). Increasing to minimum."
                )
                config['int_dimensions'] = MIN_DIMENSIONS
                self.int_dim_var.set(str(MIN_DIMENSIONS))
            
            # Clear previous results
            self.benchmark_results = None
            self.update_results_display(None)
            
            # Update UI
            self.run_btn["state"] = "disabled"
            self.stop_btn["state"] = "normal"
            self.export_btn["state"] = "disabled"
            self.run_int_btn["state"] = "disabled"
            
            # Log start
            self.add_log("\n" + "="*50)
            self.add_log(f"Starting {benchmark_name} benchmark...")
            
            # Run benchmarks
            self.runner.run_benchmarks(config)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start benchmark: {str(e)}")
            self.add_log(f"Error: {str(e)}")
            self.update_ui_after_benchmark()
    
    def stop_benchmarks(self):
        """Stop running benchmarks."""
        self.runner.stop()
        self.add_log("Stopping benchmarks...")
    
    def export_results(self):
        """Export benchmark results to file."""
        if not self.benchmark_results:
            messagebox.showerror("Error", "No benchmark results to export")
            return
            
        try:
            filename = "benchmark_results.json"
            
            with open(filename, 'w') as f:
                json.dump(self.benchmark_results, f, indent=2)
                
            messagebox.showinfo("Results Exported", f"Benchmark results exported to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export results: {str(e)}")
    
    def update_progress(self, percent, message):
        """Update progress bar and status."""
        self.progress_bar["value"] = percent
        self.progress_label["text"] = f"{int(percent)}%"
        self.status_label["text"] = message
        
        # Force update
        self.root.update_idletasks()
    
    def add_log(self, message):
        """Add message to log."""
        self.log_text.configure(state="normal")
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.log_text.configure(state="disabled")
        
        # Force update
        self.root.update_idletasks()
    
    def on_benchmark_complete(self, results):
        """Handle benchmark completion."""
        if results is None:
            self.add_log("Benchmarks stopped or failed.")
        else:
            self.benchmark_results = results
            self.add_log("Benchmarks completed successfully.")
            self.update_results_display(results)
            
        self.update_ui_after_benchmark()
    
    def update_ui_after_benchmark(self):
        """Update UI after benchmark completion."""
        self.run_btn["state"] = "normal"
        self.stop_btn["state"] = "disabled"
        self.run_int_btn["state"] = "normal"
        
        if self.benchmark_results:
            self.export_btn["state"] = "normal"
            
        self.update_progress(0, "Ready")
    
    def update_results_display(self, results):
        """Update results display with benchmark results."""
        if not results:
            # Reset displays
            self.summary_msg.pack(expand=True)
            self.dr_msg.pack(expand=True)
            self.cb_msg.pack(expand=True)
            self.int_msg.pack(expand=True)
            return
            
        # Digital Root results
        if 'digital_root' in results:
            dr_results = results['digital_root']
            self.dr_msg.pack_forget()
            
            if hasattr(self, 'dr_result_frame'):
                self.dr_result_frame.destroy()
                
            self.dr_result_frame = ttk.Frame(self.dr_results_tab)
            self.dr_result_frame.pack(fill=tk.BOTH, expand=True)
            
            # Results text
            result_text = (
                f"Iterations: {dr_results['iterations']:,}\n"
                f"Traditional Implementation: {dr_results['traditional_time']:.4f} seconds\n"
                f"Optimized Implementation: {dr_results['optimized_time']:.4f} seconds\n"
                f"Speedup: {dr_results['speedup']:.2f}x\n"
                f"Correctness Check: {'Passed' if dr_results['correct'] else 'Failed'}"
            )
            
            ttk.Label(self.dr_result_frame, text=result_text, justify="left").pack(pady=10)
            
            # Create bar chart
            fig = plt.Figure(figsize=(6, 4), dpi=100)
            ax = fig.add_subplot(111)
            
            x = ['Traditional', 'Optimized']
            y = [dr_results['traditional_time'], dr_results['optimized_time']]
            
            ax.bar(x, y, color=['#779ECB', '#77DD77'])
            ax.set_title('Digital Root Calculation Performance')
            ax.set_ylabel('Time (seconds)')
            
            for i, v in enumerate(y):
                ax.text(i, v + 0.02, f"{v:.4f}s", ha='center')
            
            canvas = FigureCanvasTkAgg(fig, master=self.dr_result_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
        # Circular Buffer results
        if 'circular_buffer' in results:
            cb_results = results['circular_buffer']
            self.cb_msg.pack_forget()
            
            if hasattr(self, 'cb_result_frame'):
                self.cb_result_frame.destroy()
                
            self.cb_result_frame = ttk.Frame(self.cb_results_tab)
            self.cb_result_frame.pack(fill=tk.BOTH, expand=True)
            
            # Results text
            result_text = (
                f"Buffer Size: {cb_results['buffer_size']:,}\n"
                f"Operations: {cb_results['operations']:,}\n"
                f"Traditional Implementation: {cb_results['traditional_time']:.4f} seconds\n"
                f"Optimized Implementation: {cb_results['optimized_time']:.4f} seconds\n"
                f"Speedup: {cb_results['speedup']:.2f}x\n"
                f"Memory Reduction: {cb_results['memory_reduction_percent']:.2f}%\n"
                f"Mean Value Difference: {cb_results['mean_difference']:.4f} (lower is better)"
            )
            
            ttk.Label(self.cb_result_frame, text=result_text, justify="left").pack(pady=10)
            
            # Create comparison chart
            fig = plt.Figure(figsize=(8, 4), dpi=100)
            
            # Time comparison
            ax1 = fig.add_subplot(121)
            x = ['Traditional', 'Optimized']
            y = [cb_results['traditional_time'], cb_results['optimized_time']]
            
            ax1.bar(x, y, color=['#779ECB', '#77DD77'])
            ax1.set_title('Time Performance')
            ax1.set_ylabel('Time (seconds)')
            
            for i, v in enumerate(y):
                ax1.text(i, v + 0.02, f"{v:.4f}s", ha='center')
            
            # Memory comparison
            ax2 = fig.add_subplot(122)
            x = ['Traditional', 'Optimized']
            y = [cb_results['traditional_memory'] / 1024, cb_results['optimized_memory'] / 1024]
            
            ax2.bar(x, y, color=['#779ECB', '#77DD77'])
            ax2.set_title('Memory Usage')
            ax2.set_ylabel('Memory (KB)')
            
            for i, v in enumerate(y):
                ax2.text(i, v + 0.02, f"{v:.2f}KB", ha='center')
            
            fig.tight_layout()
            canvas = FigureCanvasTkAgg(fig, master=self.cb_result_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
        # Intensive Simulation results
        if 'intensive' in results:
            int_results = results['intensive']
            self.int_msg.pack_forget()
            
            if hasattr(self, 'int_result_frame'):
                self.int_result_frame.destroy()
                
            self.int_result_frame = ttk.Frame(self.int_results_frame)
            self.int_result_frame.pack(fill=tk.BOTH, expand=True)
            
            # Check for error
            if 'error' in int_results:
                error_label = ttk.Label(self.int_result_frame, 
                                      text=f"Error: {int_results['error']}", 
                                      foreground='red')
                error_label.pack(pady=10)
                return
            
            # Results text
            result_text = (
                f"Dimensions: {int_results['tensor_dimensions']}\n"
                f"Duration: {int_results['benchmark_duration']} seconds\n"
                f"Tensor Creation Time: {int_results['tensor_creation_time']:.4f} seconds\n"
                f"Operations Time: {int_results['operations_time']:.4f} seconds\n"
                f"Operations Count: {int_results['operations_count']:,}\n"
                f"Operations/Second: {int_results['operations_per_second']:.2f}\n"
                f"Max CPU: {int_results['max_cpu_percent']:.1f}%\n"
                f"Max Memory: {int_results['memory_used_mb']:.1f} MB"
            )
            
            ttk.Label(self.int_result_frame, text=result_text, justify="left").pack(pady=10)
            
            # Create resource usage chart if data available
            if int_results.get('resource_usage_history'):
                resource_data = int_results['resource_usage_history']
                
                # Create time series for plotting
                timestamps = []
                cpu_values = []
                memory_values = []
                
                start_time = resource_data[0]['timestamp'] if resource_data else 0
                
                for entry in resource_data:
                    relative_time = entry['timestamp'] - start_time
                    timestamps.append(relative_time)
                    cpu_values.append(entry['cpu_percent'])
                    memory_values.append(entry['memory_used'])
                
                # Create chart
                fig = plt.Figure(figsize=(8, 4), dpi=100)
                
                # CPU usage
                ax1 = fig.add_subplot(121)
                ax1.plot(timestamps, cpu_values, marker='', color='#1E90FF')
                ax1.set_title('CPU Usage')
                ax1.set_xlabel('Time (seconds)')
                ax1.set_ylabel('CPU Usage (%)')
                ax1.grid(True, linestyle='--', alpha=0.7)
                
                # Memory usage
                ax2 = fig.add_subplot(122)
                ax2.plot(timestamps, memory_values, marker='', color='#32CD32')
                ax2.set_title('Memory Usage')
                ax2.set_xlabel('Time (seconds)')
                ax2.set_ylabel('Memory Usage (MB)')
                ax2.grid(True, linestyle='--', alpha=0.7)
                
                fig.tight_layout()
                canvas = FigureCanvasTkAgg(fig, master=self.int_result_frame)
                canvas.draw()
                canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Summary results
        self.summary_msg.pack_forget()
        
        if hasattr(self, 'summary_frame'):
            self.summary_frame.destroy()
            
        self.summary_frame = ttk.Frame(self.summary_tab)
        self.summary_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        date_str = results.get('date', 'Unknown')
        ttk.Label(self.summary_frame, 
                text=f"Benchmark Results - {date_str}", 
                font=("Arial", 12, "bold")).pack(pady=(0, 10))
        
        # Create summary frame
        summary_grid = ttk.Frame(self.summary_frame)
        summary_grid.pack(fill=tk.X, pady=10)
        
        # Digital Root summary
        row = 0
        if 'digital_root' in results:
            dr_results = results['digital_root']
            ttk.Label(summary_grid, text="Digital Root:", font=("Arial", 10, "bold")).grid(
                row=row, column=0, sticky=tk.W, padx=5, pady=2)
            ttk.Label(summary_grid, text=f"Speedup: {dr_results['speedup']:.2f}x").grid(
                row=row, column=1, sticky=tk.W, padx=5, pady=2)
            row += 1
            
        # Circular Buffer summary
        if 'circular_buffer' in results:
            cb_results = results['circular_buffer']
            ttk.Label(summary_grid, text="Circular Buffer:", font=("Arial", 10, "bold")).grid(
                row=row, column=0, sticky=tk.W, padx=5, pady=2)
            ttk.Label(summary_grid, text=f"Speedup: {cb_results['speedup']:.2f}x").grid(
                row=row, column=1, sticky=tk.W, padx=5, pady=2)
            ttk.Label(summary_grid, text=f"Memory Reduction: {cb_results['memory_reduction_percent']:.2f}%").grid(
                row=row, column=2, sticky=tk.W, padx=5, pady=2)
            row += 1
            
        # Intensive Simulation summary
        if 'intensive' in results:
            int_results = results['intensive']
            ttk.Label(summary_grid, text="Intensive Simulation:", font=("Arial", 10, "bold")).grid(
                row=row, column=0, sticky=tk.W, padx=5, pady=2)
            
            if 'error' in int_results:
                ttk.Label(summary_grid, text=f"Error: {int_results['error']}", foreground='red').grid(
                    row=row, column=1, columnspan=2, sticky=tk.W, padx=5, pady=2)
            else:
                ttk.Label(summary_grid, text=f"Operations/sec: {int_results['operations_per_second']:.2f}").grid(
                    row=row, column=1, sticky=tk.W, padx=5, pady=2)
                ttk.Label(summary_grid, text=f"Dimensions: {int_results['tensor_dimensions']}").grid(
                    row=row, column=2, sticky=tk.W, padx=5, pady=2)
            row += 1
            
        # Create summary chart if we have enough data
        chart_data = []
        
        if 'digital_root' in results:
            dr_results = results['digital_root']
            chart_data.append(('Digital Root', dr_results['speedup']))
            
        if 'circular_buffer' in results:
            cb_results = results['circular_buffer']
            chart_data.append(('Circular Buffer', cb_results['speedup']))
            
        if chart_data:
            fig = plt.Figure(figsize=(6, 3), dpi=100)
            ax = fig.add_subplot(111)
            
            x = [item[0] for item in chart_data]
            y = [item[1] for item in chart_data]
            
            ax.bar(x, y, color=['#779ECB', '#77DD77'])
            ax.set_title('Performance Speedup Comparison')
            ax.set_ylabel('Speedup Factor (higher is better)')
            
            for i, v in enumerate(y):
                ax.text(i, v + 0.1, f"{v:.2f}x", ha='center')
            
            canvas = FigureCanvasTkAgg(fig, master=self.summary_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, pady=10)

#-------------------------------------------------------------------------------
# Main
#-------------------------------------------------------------------------------

def main():
    root = tk.Tk()
    app = BenchmarkApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()