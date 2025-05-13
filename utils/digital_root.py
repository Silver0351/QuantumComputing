"""
Digital Root Calculation Module

This module provides traditional and optimized methods for calculating digital roots,
which are the recursive sum of digits in a number reduced to a single digit.

The optimized method leverages Tesla node properties for significantly faster processing.
"""

import time

def digital_root(n):
    """
    Calculate the digital root of a number using the traditional recursive method.
    
    Args:
        n: The input number
        
    Returns:
        The digital root (single digit)
    """
    # Base case: if n is a single digit, return it
    if n < 10:
        return n
    
    # Calculate sum of digits
    digit_sum = 0
    while n > 0:
        digit_sum += n % 10
        n //= 10
    
    # Recursively calculate digital root of the sum
    return digital_root(digit_sum)

def optimized_digital_root(n):
    """
    Calculate the digital root using the optimized mathematical formula.
    This leverages the Tesla node properties (3, 6, 9) for significantly faster processing.
    
    Args:
        n: The input number
        
    Returns:
        The digital root (single digit)
    """
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def benchmark_digital_root(iterations=10000):
    """
    Benchmark the performance of traditional vs. optimized digital root calculations.
    
    Args:
        iterations: Number of calculations to perform
        
    Returns:
        Dictionary with performance metrics
    """
    # Prepare test values
    test_values = list(range(1, iterations + 1))
    
    # Benchmark traditional method
    start_time = time.time()
    traditional_results = []
    for val in test_values:
        traditional_results.append(digital_root(val))
    traditional_time = time.time() - start_time
    
    # Benchmark optimized method
    start_time = time.time()
    optimized_results = []
    for val in test_values:
        optimized_results.append(optimized_digital_root(val))
    optimized_time = time.time() - start_time
    
    # Verify results match
    results_match = traditional_results == optimized_results
    
    return {
        "traditional_time": traditional_time,
        "optimized_time": optimized_time,
        "speedup_factor": traditional_time / optimized_time if optimized_time > 0 else float('inf'),
        "results_match": results_match
    }

def analyze_tesla_node_patterns():
    """
    Analyze how digital roots interact with Tesla nodes (3, 6, 9).
    
    Returns:
        Dictionary with analysis metrics
    """
    # Count how many numbers from 1-1000 have digital roots that are Tesla nodes
    tesla_count = 0
    for i in range(1, 1001):
        if optimized_digital_root(i) in [3, 6, 9]:
            tesla_count += 1
    
    # Calculate percentages and patterns
    tesla_percentage = tesla_count / 1000 * 100
    
    # Digital root cycle analysis (pattern of digital roots from 1 to 100)
    pattern_length = 9  # Digital roots cycle every 9 numbers
    
    return {
        "tesla_node_count": tesla_count,
        "tesla_node_percentage": tesla_percentage,
        "pattern_length": pattern_length,
        "pattern": [optimized_digital_root(i) for i in range(1, pattern_length + 1)]
    }

if __name__ == "__main__":
    # Run a quick benchmark
    results = benchmark_digital_root(100000)
    print(f"Traditional method: {results['traditional_time']:.6f} seconds")
    print(f"Optimized method: {results['optimized_time']:.6f} seconds")
    print(f"Speedup factor: {results['speedup_factor']:.2f}x")
    print(f"Results match: {results['results_match']}")
    
    # Analyze Tesla node patterns
    patterns = analyze_tesla_node_patterns()
    print(f"\nTesla node (3,6,9) patterns:")
    print(f"Numbers with digital roots that are Tesla nodes: {patterns['tesla_node_count']}/1000 ({patterns['tesla_node_percentage']:.1f}%)")
    print(f"Digital root pattern: {patterns['pattern']}")