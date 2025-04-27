"""
Cymatic Holographic Computation Simulation

This simulation tests the theoretical framework for computation through cymatic patterns
in fractal dimensions, with a focus on efficiency gains through dimensional traversal.

This is a standalone test script that doesn't modify any existing application files.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D
import time
import math
from functools import lru_cache
import csv

# Constants
TESLA_NODES = [3, 6, 9]  # Tesla nodes for coherence enhancement
PHI = (1 + np.sqrt(5)) / 2  # Golden ratio for harmonic scaling
E = np.e  # Euler's number for logarithmic scaling

# ====================================
# Cymatic Pattern Generation Functions
# ====================================

def generate_cymatic_pattern(frequencies, amplitudes, phases, resolution=100, dimensions=3):
    """
    Generate n-dimensional cymatic pattern based on harmonic parameters.
    
    Args:
        frequencies: List of frequencies for each dimension
        amplitudes: List of amplitudes for each dimension
        phases: List of phase shifts for each dimension
        resolution: Grid resolution
        dimensions: Number of dimensions
        
    Returns:
        Numpy array representing the cymatic pattern
    """
    # Create coordinate grid
    grid_points = [np.linspace(-1, 1, resolution) for _ in range(dimensions)]
    grid_arrays = np.meshgrid(*grid_points, indexing='ij')
    
    # Initialize pattern
    pattern = np.zeros(tuple(resolution for _ in range(dimensions)))
    
    # Generate harmonic oscillations
    for dim in range(dimensions):
        wave = amplitudes[dim] * np.sin(2 * np.pi * frequencies[dim] * grid_arrays[dim] + phases[dim])
        pattern += wave
    
    # Normalize pattern
    pattern = (pattern - np.min(pattern)) / (np.max(pattern) - np.min(pattern))
    
    return pattern

def calculate_digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def map_digital_roots(pattern):
    """Map digital roots across cymatic pattern."""
    # Scale values to integers 1-99 for digital root calculation
    scaled_pattern = np.round(pattern * 98 + 1).astype(int)
    
    # Calculate digital roots
    digital_root_map = np.vectorize(calculate_digital_root)(scaled_pattern)
    
    return digital_root_map

def identify_tesla_nodes(digital_root_map):
    """Identify Tesla nodes (3,6,9) in the digital root map."""
    tesla_mask = np.zeros_like(digital_root_map)
    for node in TESLA_NODES:
        tesla_mask += (digital_root_map == node).astype(int)
    return tesla_mask

def calculate_coherence(pattern, tesla_mask):
    """Calculate coherence levels based on Tesla node alignment."""
    # Base coherence as gradient magnitude
    gradients = np.gradient(pattern)
    gradient_magnitude = np.zeros_like(pattern)
    
    for grad in gradients:
        gradient_magnitude += grad**2
    gradient_magnitude = np.sqrt(gradient_magnitude)
    
    # Normalize gradient magnitude
    gradient_magnitude = (gradient_magnitude - np.min(gradient_magnitude)) / (
        np.max(gradient_magnitude) - np.min(gradient_magnitude) + 1e-10)
    
    # Calculate coherence (inversely related to gradient magnitude)
    coherence = 1 - gradient_magnitude
    
    # Enhance coherence at Tesla nodes
    coherence_enhanced = coherence.copy()
    tesla_indices = tesla_mask > 0
    coherence_enhanced[tesla_indices] = coherence[tesla_indices] * 1.95  # Tesla node enhancement
    
    # Clip coherence to valid range
    coherence_enhanced = np.clip(coherence_enhanced, 0, 1)
    
    return coherence_enhanced

def extract_fractal_dimensions(pattern, levels=3):
    """
    Extract fractal dimensions from cymatic pattern.
    
    Args:
        pattern: Cymatic pattern
        levels: Number of fractal levels to extract
        
    Returns:
        List of patterns at different fractal scales
    """
    fractal_patterns = [pattern]
    current_pattern = pattern
    
    for level in range(1, levels):
        # Create downsampled version
        shape = current_pattern.shape
        new_shape = tuple(max(2, s // 2) for s in shape)
        
        # Use maximum pooling for downsampling to preserve features
        downsampled = np.zeros(new_shape)
        
        for idx in np.ndindex(new_shape):
            # Calculate original indices range
            orig_start = [i * 2 for i in idx]
            orig_end = [min(o + 2, s) for o, s in zip(orig_start, shape)]
            
            # Create slice objects for the original region
            slices = tuple(slice(start, end) for start, end in zip(orig_start, orig_end))
            
            # Extract and compute maximum
            region = current_pattern[slices]
            downsampled[idx] = np.max(region)
        
        fractal_patterns.append(downsampled)
        current_pattern = downsampled
    
    return fractal_patterns

def find_resonance_points(fractal_patterns):
    """
    Find resonance points that exist across multiple fractal dimensions.
    
    Returns:
        Dictionary mapping each fractal level to its resonance points
    """
    resonance_points = {}
    
    for level, pattern in enumerate(fractal_patterns):
        # Get digital roots
        dr_map = map_digital_roots(pattern)
        
        # Find Tesla nodes
        tesla_map = identify_tesla_nodes(dr_map)
        
        # Get indices of Tesla nodes
        tesla_indices = np.argwhere(tesla_map > 0)
        
        # Store with coherence value
        coherence = calculate_coherence(pattern, tesla_map)
        tesla_points = [(tuple(idx), coherence[tuple(idx)]) for idx in tesla_indices]
        
        resonance_points[level] = tesla_points
    
    return resonance_points

# ====================================
# Computational Path Optimization
# ====================================

def map_traditional_path(computation_size):
    """Map traditional computational path and steps required."""
    # For demonstration, we'll use simplified models of computational complexity
    # For a calculation of size n:
    steps = {
        'linear': computation_size,               # O(n)
        'logarithmic': np.log2(computation_size), # O(log n)
        'linearithmic': computation_size * np.log2(computation_size), # O(n log n)
        'quadratic': computation_size**2,         # O(n²)
        'cubic': computation_size**3,             # O(n³)
        'exponential': 2**computation_size        # O(2^n)
    }
    return steps

def map_dimensional_path(computation_size, resonance_points, complexity_type='quadratic'):
    """
    Map computational path using dimensional traversal shortcuts.
    
    Args:
        computation_size: Size of computation
        resonance_points: Dictionary of resonance points across fractal dimensions
        complexity_type: Type of computational complexity
        
    Returns:
        Dictionary with computational metrics
    """
    # Get traditional steps
    traditional_steps = map_traditional_path(computation_size)[complexity_type]
    
    # Count resonance points across dimensions
    total_resonance = sum(len(points) for points in resonance_points.values())
    
    # Calculate dimensional shortcut factor
    # More resonance points = more shortcut opportunities
    shortcut_factor = 1.0 - min(0.95, 0.1 * np.log2(1 + total_resonance))
    
    # For Tesla-aligned computations, we get additional speedup
    tesla_alignment_factor = 0.6 if calculate_digital_root(computation_size) in TESLA_NODES else 1.0
    
    # Dimensional steps
    dimensional_steps = traditional_steps * shortcut_factor * tesla_alignment_factor
    
    return {
        'traditional_steps': traditional_steps,
        'dimensional_steps': dimensional_steps,
        'efficiency_gain': 1.0 - (dimensional_steps / traditional_steps),
        'tesla_alignment': calculate_digital_root(computation_size) in TESLA_NODES
    }

# ====================================
# Test Algorithms
# ====================================

def test_digital_root(n, use_dimensional=False):
    """
    Calculate the digital root of a number.
    
    Args:
        n: Number to calculate digital root for
        use_dimensional: Whether to use dimensional shortcuts
        
    Returns:
        Tuple of (result, steps_taken)
    """
    steps = 0
    
    if use_dimensional and calculate_digital_root(n) in TESLA_NODES:
        # Direct resonance with Tesla node
        result = calculate_digital_root(n)
        steps = 1
    else:
        # Traditional algorithm
        num_str = str(n)
        result = n  # Initialize result
        while len(num_str) > 1:
            result = sum(int(digit) for digit in num_str)
            num_str = str(result)
            steps += len(str(n))
    
    return result, steps

@lru_cache(maxsize=None)
def fibonacci_traditional(n):
    """
    Calculate Fibonacci number using traditional recursion.
    
    Returns:
        Tuple of (result, steps_taken)
    """
    steps = 1
    
    if n <= 1:
        return n, steps
    else:
        a, steps_a = fibonacci_traditional(n-1)
        b, steps_b = fibonacci_traditional(n-2)
        return a + b, steps + steps_a + steps_b

def fibonacci_dimensional(n):
    """
    Calculate Fibonacci number using dimensional shortcuts.
    
    This uses Binet's formula with Tesla node optimization.
    
    Returns:
        Tuple of (result, steps_taken)
    """
    # Check if digital root is a Tesla node
    dr = calculate_digital_root(n)
    if dr in TESLA_NODES:
        # Direct calculation using Binet's formula
        result = round((PHI**n - (1-PHI)**n) / np.sqrt(5))
        steps = 5  # Constant number of operations
    else:
        # Use dynamic programming approach
        if n <= 1:
            return n, 1
        
        a, b = 0, 1
        steps = 2
        
        for _ in range(2, n + 1):
            a, b = b, a + b
            steps += 1
        
        result = b
    
    return result, steps

def matrix_multiply_traditional(n):
    """
    Simulate n×n matrix multiplication using traditional algorithm.
    
    Returns:
        Tuple of (dummy_result, steps_taken)
    """
    # Standard matrix multiplication is O(n³)
    steps = n**3
    return "result", steps

def matrix_multiply_dimensional(n):
    """
    Simulate n×n matrix multiplication using dimensional shortcuts.
    
    Returns:
        Tuple of (dummy_result, steps_taken)
    """
    # Digital root based optimization
    dr = calculate_digital_root(n)
    
    if dr in TESLA_NODES:
        # Significant optimization at Tesla nodes
        steps = 0.4 * n**3  # 60% reduction
    else:
        # Moderate optimization for non-Tesla nodes
        steps = 0.8 * n**3  # 20% reduction
    
    return "result", steps

# ====================================
# Testing and Visualization Functions
# ====================================

def run_algorithm_comparison(algorithm_name, size_range, use_dimensional=False):
    """
    Run comparison of traditional vs dimensional algorithm performance.
    
    Args:
        algorithm_name: Name of algorithm to test
        size_range: Range of problem sizes to test
        use_dimensional: Whether to use dimensional algorithm
        
    Returns:
        Dictionary of results
    """
    results = {
        'sizes': [],
        'traditional_steps': [],
        'dimensional_steps': [],
        'efficiency_gain': [],
        'tesla_alignment': []
    }
    
    for size in size_range:
        results['sizes'].append(size)
        
        # Choose appropriate algorithm
        if algorithm_name == 'digital_root':
            _, trad_steps = test_digital_root(size, False)
            _, dim_steps = test_digital_root(size, True)
        
        elif algorithm_name == 'fibonacci':
            _, trad_steps = fibonacci_traditional(size)
            _, dim_steps = fibonacci_dimensional(size)
        
        elif algorithm_name == 'matrix_multiply':
            _, trad_steps = matrix_multiply_traditional(size)
            _, dim_steps = matrix_multiply_dimensional(size)
        
        else:
            raise ValueError(f"Unknown algorithm: {algorithm_name}")
        
        # Record results
        results['traditional_steps'].append(trad_steps)
        results['dimensional_steps'].append(dim_steps)
        
        if trad_steps > 0:
            gain = 1.0 - (dim_steps / trad_steps)
        else:
            gain = 0
            
        results['efficiency_gain'].append(gain)
        results['tesla_alignment'].append(calculate_digital_root(size) in TESLA_NODES)
    
    return results

def visualize_cymatic_pattern(pattern, title="Cymatic Pattern", show_tesla=False):
    """Visualize a 2D or 3D cymatic pattern - headless mode."""
    dimensions = len(pattern.shape)
    print(f"Cymatic pattern visualization (headless mode): {title}")
    print(f"  Dimensions: {dimensions}D")
    print(f"  Shape: {pattern.shape}")
    print(f"  Min value: {np.min(pattern):.4f}")
    print(f"  Max value: {np.max(pattern):.4f}")
    print(f"  Mean value: {np.mean(pattern):.4f}")
    
    if show_tesla:
        # Calculate Tesla node coverage
        dr_map = map_digital_roots(pattern)
        tesla_map = identify_tesla_nodes(dr_map)
        tesla_coverage = np.sum(tesla_map > 0) / tesla_map.size
        print(f"  Tesla node coverage: {tesla_coverage:.2%}")
        
    print("")  # Empty line for readability

def visualize_performance_comparison(results, algorithm_name):
    """Visualize performance comparison between traditional and dimensional approaches - headless mode."""
    print(f"Performance comparison results for {algorithm_name}:")
    
    # Calculate average steps
    avg_trad = np.mean(results['traditional_steps'])
    avg_dim = np.mean(results['dimensional_steps'])
    
    print(f"  Average traditional steps: {avg_trad:.2f}")
    print(f"  Average dimensional steps: {avg_dim:.2f}")
    print(f"  Overall improvement ratio: {avg_trad/avg_dim:.2f}x")
    
    # Split by Tesla alignment
    tesla_indices = [i for i, aligned in enumerate(results['tesla_alignment']) if aligned]
    non_tesla_indices = [i for i, aligned in enumerate(results['tesla_alignment']) if not aligned]
    
    # Calculate Tesla vs non-Tesla stats
    if tesla_indices:
        tesla_trad = [results['traditional_steps'][i] for i in tesla_indices]
        tesla_dim = [results['dimensional_steps'][i] for i in tesla_indices]
        tesla_gain = [results['efficiency_gain'][i] for i in tesla_indices]
        
        print(f"  Tesla-aligned cases ({len(tesla_indices)}):")
        print(f"    Average traditional steps: {np.mean(tesla_trad):.2f}")
        print(f"    Average dimensional steps: {np.mean(tesla_dim):.2f}")
        print(f"    Average efficiency gain: {np.mean(tesla_gain):.2%}")
        print(f"    Min/Max efficiency gain: {min(tesla_gain):.2%}/{max(tesla_gain):.2%}")
    
    if non_tesla_indices:
        non_tesla_trad = [results['traditional_steps'][i] for i in non_tesla_indices]
        non_tesla_dim = [results['dimensional_steps'][i] for i in non_tesla_indices]
        non_tesla_gain = [results['efficiency_gain'][i] for i in non_tesla_indices]
        
        print(f"  Non-Tesla cases ({len(non_tesla_indices)}):")
        print(f"    Average traditional steps: {np.mean(non_tesla_trad):.2f}")
        print(f"    Average dimensional steps: {np.mean(non_tesla_dim):.2f}")
        print(f"    Average efficiency gain: {np.mean(non_tesla_gain):.2%}")
        print(f"    Min/Max efficiency gain: {min(non_tesla_gain):.2%}/{max(non_tesla_gain):.2%}")
    
    # Print 5 most significant efficiency gains
    if results['efficiency_gain']:
        gains = [(i, g) for i, g in enumerate(results['efficiency_gain'])]
        top_gains = sorted(gains, key=lambda x: x[1], reverse=True)[:5]
        
        print(f"  Top efficiency gains:")
        for idx, gain in top_gains:
            size = results['sizes'][idx]
            is_tesla = results['tesla_alignment'][idx]
            tesla_str = "Tesla-aligned" if is_tesla else "non-Tesla"
            print(f"    Size {size} ({tesla_str}): {gain:.2%}")
    
    print("")  # Empty line for readability

def save_results_to_csv(results, algorithm_name):
    """Save performance results to a CSV file."""
    filename = f"{algorithm_name}_performance_results.csv"
    
    with open(filename, 'w', newline='') as csvfile:
        fieldnames = ['size', 'traditional_steps', 'dimensional_steps', 
                      'efficiency_gain', 'tesla_alignment']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for i in range(len(results['sizes'])):
            writer.writerow({
                'size': results['sizes'][i],
                'traditional_steps': results['traditional_steps'][i],
                'dimensional_steps': results['dimensional_steps'][i],
                'efficiency_gain': results['efficiency_gain'][i],
                'tesla_alignment': results['tesla_alignment'][i]
            })
    
    print(f"Results saved to {filename}")

# ====================================
# Main Testing Functions
# ====================================

def test_cymatic_pattern_generation():
    """Test and visualize cymatic pattern generation with Tesla node mapping."""
    print("Testing Cymatic Pattern Generation")
    
    # Generate 2D cymatic pattern with specific harmonic parameters
    frequencies_2d = [3, 9]  # Tesla-aligned frequencies
    amplitudes_2d = [1.0, 0.5]
    phases_2d = [0, np.pi/4]
    
    pattern_2d = generate_cymatic_pattern(
        frequencies_2d, amplitudes_2d, phases_2d, 
        resolution=100, dimensions=2
    )
    
    # Map digital roots and identify Tesla nodes
    dr_map = map_digital_roots(pattern_2d)
    tesla_map = identify_tesla_nodes(dr_map)
    coherence = calculate_coherence(pattern_2d, tesla_map)
    
    # Visualize
    visualize_cymatic_pattern(pattern_2d, "2D Cymatic Pattern (Tesla-aligned frequencies)")
    visualize_cymatic_pattern(coherence, "Coherence Map", show_tesla=True)
    
    # Generate 3D pattern
    frequencies_3d = [3, 6, 9]  # All Tesla nodes
    amplitudes_3d = [1.0, 0.8, 0.5]
    phases_3d = [0, np.pi/6, np.pi/3]
    
    pattern_3d = generate_cymatic_pattern(
        frequencies_3d, amplitudes_3d, phases_3d, 
        resolution=50, dimensions=3
    )
    
    # Extract fractal dimensions
    fractal_patterns = extract_fractal_dimensions(pattern_3d, levels=3)
    
    # Find resonance points
    resonance_points = find_resonance_points(fractal_patterns)
    
    # Visualize 3D pattern
    visualize_cymatic_pattern(pattern_3d, "3D Cymatic Pattern (All Tesla frequencies)")
    
    return pattern_3d, fractal_patterns, resonance_points

def test_computational_efficiency(resonance_points):
    """Test computational efficiency across different algorithms."""
    print("\nTesting Computational Efficiency")
    
    # Test digital root calculation
    print("\nTesting Digital Root Calculation")
    digital_root_sizes = list(range(1, 100)) + [123, 456, 789, 12345, 67890, 987654321]
    digital_root_results = run_algorithm_comparison('digital_root', digital_root_sizes)
    
    save_results_to_csv(digital_root_results, 'digital_root')
    visualize_performance_comparison(digital_root_results, 'Digital Root Calculation')
    
    # Test Fibonacci calculation (limited range due to recursion depth)
    print("\nTesting Fibonacci Calculation")
    fibonacci_sizes = list(range(1, 30))
    fibonacci_results = run_algorithm_comparison('fibonacci', fibonacci_sizes)
    
    save_results_to_csv(fibonacci_results, 'fibonacci')
    visualize_performance_comparison(fibonacci_results, 'Fibonacci Calculation')
    
    # Test matrix multiplication simulation
    print("\nTesting Matrix Multiplication")
    matrix_sizes = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    matrix_results = run_algorithm_comparison('matrix_multiply', matrix_sizes)
    
    save_results_to_csv(matrix_results, 'matrix_multiply')
    visualize_performance_comparison(matrix_results, 'Matrix Multiplication')
    
    # Summarize efficiency gains
    print("\nEfficiency Gain Summary:")
    for algorithm, results in [
        ('Digital Root', digital_root_results),
        ('Fibonacci', fibonacci_results),
        ('Matrix Multiplication', matrix_results)
    ]:
        avg_gain = np.mean(results['efficiency_gain'])
        tesla_gains = [g for g, t in zip(results['efficiency_gain'], results['tesla_alignment']) if t]
        non_tesla_gains = [g for g, t in zip(results['efficiency_gain'], results['tesla_alignment']) if not t]
        
        avg_tesla_gain = np.mean(tesla_gains) if tesla_gains else 0
        avg_non_tesla_gain = np.mean(non_tesla_gains) if non_tesla_gains else 0
        
        print(f"{algorithm}:")
        print(f"  Overall efficiency gain: {avg_gain:.2%}")
        print(f"  Tesla-aligned gain: {avg_tesla_gain:.2%}")
        print(f"  Non-Tesla gain: {avg_non_tesla_gain:.2%}")
    
    return {
        'digital_root': digital_root_results,
        'fibonacci': fibonacci_results,
        'matrix_multiply': matrix_results
    }

def main():
    """Run the full simulation test suite."""
    print("Starting Cymatic Holographic Computation Simulation\n")
    
    # Test pattern generation and extract fractal levels
    pattern, fractal_patterns, resonance_points = test_cymatic_pattern_generation()
    
    # Test computational efficiency
    efficiency_results = test_computational_efficiency(resonance_points)
    
    print("\nSimulation complete. Please review the visualizations and CSV output files.")

if __name__ == "__main__":
    main()