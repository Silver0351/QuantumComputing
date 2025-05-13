"""
Digital Root Utilities

This module provides optimized implementations of Digital Root (DR) calculations
and related functions for the Quantum Harmonic Symphony framework.

Digital Root is a key mathematical foundation of our system, providing pattern
recognition and computational shortcuts across multiple domains.
"""

import numpy as np

__version__ = "1.0.0"

def digital_root(n):
    """
    Calculate the digital root of a number in O(1) time.
    
    Digital root is calculated by repeatedly summing the digits until a single digit remains.
    This implementation uses the mathematical formula: DR(n) = 1 + ((n - 1) % 9) for n > 0
    
    Args:
        n: A positive integer
        
    Returns:
        The digital root as an integer from 1-9 (or 0 if n=0)
    """
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)


def digital_root_array(arr):
    """
    Calculate digital roots for an array of numbers in vectorized form.
    
    Args:
        arr: A numpy array or list of numbers
        
    Returns:
        Numpy array of digital roots
    """
    arr = np.asarray(arr)
    zeros = arr == 0
    result = 1 + ((arr - 1) % 9)
    result[zeros] = 0
    return result


def is_tesla_node(n):
    """
    Check if a number is a Tesla node (3, 6, or 9).
    
    Tesla nodes are special values in the Digital Root system that serve as
    energy pathways and resonance points in computational processes.
    
    Args:
        n: Integer to check
        
    Returns:
        Boolean: True if the number's digital root is 3, 6, or 9
    """
    dr = digital_root(n)
    return dr in (3, 6, 9)


def dr_sum(a, b):
    """
    Calculate the digital root of the sum of two numbers without actually summing them.
    
    This is a computational shortcut that allows digital root addition without
    potential overflow issues in very large numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Digital root of a + b
    """
    return digital_root(digital_root(a) + digital_root(b))


def dr_product(a, b):
    """
    Calculate the digital root of the product of two numbers without actually multiplying them.
    
    This is a computational shortcut that allows digital root multiplication without
    potential overflow issues in very large numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        Digital root of a * b
    """
    # Special cases for 0 and 9
    if a == 0 or b == 0:
        return 0
    
    dr_a = digital_root(a)
    dr_b = digital_root(b)
    
    if dr_a == 9:
        return 9 if dr_b == 9 else dr_b
    elif dr_b == 9:
        return dr_a
    
    return digital_root(dr_a * dr_b)


def analyze_dr_sequence(sequence):
    """
    Analyze a sequence of numbers for digital root patterns and Tesla node presence.
    
    Args:
        sequence: List or array of numbers
        
    Returns:
        dict: Analysis results including:
            - dr_sequence: Digital roots of the sequence
            - tesla_count: Number of Tesla nodes
            - tesla_positions: Positions of Tesla nodes
            - pattern_strength: Strength of patterns (0-1)
            - cyclical_pattern: Detected cycle length if applicable
    """
    dr_sequence = [digital_root(n) for n in sequence]
    tesla_positions = [i for i, dr in enumerate(dr_sequence) if dr in (3, 6, 9)]
    
    analysis = {
        'dr_sequence': dr_sequence,
        'tesla_count': len(tesla_positions),
        'tesla_positions': tesla_positions,
        'tesla_percentage': len(tesla_positions) / len(sequence) if sequence else 0
    }
    
    # Pattern detection
    if len(dr_sequence) > 3:
        # Check for cycles
        for cycle_length in range(1, len(dr_sequence) // 2 + 1):
            matches = sum(dr_sequence[i] == dr_sequence[i % cycle_length]
                         for i in range(cycle_length, len(dr_sequence)))
            match_rate = matches / (len(dr_sequence) - cycle_length)
            
            if match_rate > 0.8:  # 80% match considered a strong cycle
                analysis['cyclical_pattern'] = cycle_length
                analysis['pattern_strength'] = match_rate
                break
        
        if 'cyclical_pattern' not in analysis:
            # No strong cycle detected
            analysis['cyclical_pattern'] = None
            
            # Check for overall pattern strength using autocorrelation
            if len(dr_sequence) > 10:
                autocorr = np.correlate(dr_sequence, dr_sequence, mode='full')
                autocorr = autocorr[len(autocorr)//2:]
                peak_indices = np.where(autocorr > 0.5 * max(autocorr))[0]
                if len(peak_indices) > 1:
                    analysis['pattern_strength'] = 0.5
                else:
                    analysis['pattern_strength'] = 0.2
            else:
                analysis['pattern_strength'] = 0.3
            
    else:
        analysis['cyclical_pattern'] = None
        analysis['pattern_strength'] = 0.0
    
    # Check for palindromic patterns
    pal_check = [dr_sequence[i] == dr_sequence[len(dr_sequence) - 1 - i] 
                for i in range(len(dr_sequence) // 2)]
    analysis['palindromic_strength'] = sum(pal_check) / len(pal_check) if pal_check else 0
    
    return analysis


def find_tesla_pathway(start, end, max_steps=10):
    """
    Find an optimal pathway between numbers using Tesla nodes as connectors.
    
    This function calculates a sequence of operations (addition/multiplication)
    that transforms the start number into the end number, preferentially
    using Tesla nodes as intermediate steps.
    
    Args:
        start: Starting number
        end: Target number
        max_steps: Maximum number of operations allowed
        
    Returns:
        list: Sequence of operations and values, or None if not found
    """
    from collections import deque
    
    # Target digital root
    target_dr = digital_root(end)
    
    # BFS to find path
    queue = deque([(start, [])])
    visited = set([start])
    
    while queue and len(queue) < 10000:  # Prevent excessive exploration
        current, path = queue.popleft()
        current_dr = digital_root(current)
        
        # Check if we've reached target
        if current_dr == target_dr:
            # If exact match, or we've reached max steps
            if current == end or len(path) >= max_steps:
                return path + [(current, "result")]
        
        # Generate next possible steps if we haven't reached max depth
        if len(path) < max_steps:
            # Try operations that might lead to Tesla nodes
            operations = []
            
            # Addition operations
            for tesla in [3, 6, 9]:
                # Try to reach tesla node
                new_val = current + (tesla - current_dr) % 9
                operations.append((new_val, f"add {(tesla - current_dr) % 9}"))
                
                # Try to reach target through tesla node
                new_val = current + (tesla - current_dr) % 9 + (target_dr - tesla) % 9
                operations.append((new_val, f"add {(tesla - current_dr) % 9 + (target_dr - tesla) % 9}"))
            
            # Multiplication operations
            for tesla in [3, 6, 9]:
                if current_dr != 0:  # Avoid division by zero
                    # Try multiplicative approach to reach tesla
                    factor = tesla * pow(current_dr, -1, 9) % 9  # Modular multiplicative inverse
                    new_val = current * factor
                    operations.append((new_val, f"multiply by {factor}"))
            
            # Add valid operations to queue
            for new_val, op_desc in operations:
                if new_val not in visited:
                    visited.add(new_val)
                    queue.append((new_val, path + [(current, op_desc)]))
    
    # No path found within constraints
    return None


def find_optimal_tesla_sequence(length, target_pattern=None):
    """
    Generate an optimal sequence of numbers with maximized Tesla node presence
    and specific pattern characteristics.
    
    Args:
        length: Length of sequence to generate
        target_pattern: Optional pattern to approximate (e.g., sine wave, fibonacci)
        
    Returns:
        list: Generated sequence with optimal Tesla node distribution
    """
    # If no target pattern specified, create one that maximizes Tesla nodes
    # while maintaining mathematical beauty
    if target_pattern is None:
        # Start with fibonacci-like sequence for natural growth
        sequence = [1, 1]
        for i in range(2, length):
            # Fibonacci-like but adjusted to increase Tesla node frequency
            next_val = (sequence[i-1] + sequence[i-2]) % 19
            
            # Nudge toward Tesla nodes when beneficial
            dr = digital_root(next_val)
            if dr not in (3, 6, 9) and i % 3 == 0:
                # Adjust to nearest Tesla node
                tesla_distances = [abs(dr - tesla) for tesla in (3, 6, 9)]
                nearest_tesla = [3, 6, 9][np.argmin(tesla_distances)]
                adjustment = (nearest_tesla - dr) % 9
                next_val += adjustment
            
            sequence.append(next_val)
    else:
        # Approximate the target pattern while maximizing Tesla nodes
        sequence = list(target_pattern)
        
        # Optimize by adjusting values toward Tesla nodes where pattern allows
        for i in range(length):
            dr = digital_root(sequence[i])
            if dr not in (3, 6, 9):
                # Check if we can adjust without disrupting the pattern too much
                tesla_distances = [abs(dr - tesla) for tesla in (3, 6, 9)]
                nearest_tesla = [3, 6, 9][np.argmin(tesla_distances)]
                
                # Only adjust if we're not at a critical pattern point
                if i % 3 != 1:  # Skip adjustment at pattern-critical positions
                    adjustment = (nearest_tesla - dr) % 9
                    sequence[i] += adjustment
    
    return sequence


def verify_tesla_node_properties(sequence):
    """
    Verify that a sequence exhibits expected mathematical properties around Tesla nodes.
    
    This function checks for presence of expected phenomena in sequences with Tesla nodes:
    - Enhanced stability at Tesla positions
    - Natural resonance patterns
    - Gateway effects between sequence segments
    
    Args:
        sequence: List or array of numbers to analyze
        
    Returns:
        dict: Verification results with metrics and detection flags
    """
    dr_sequence = [digital_root(n) for n in sequence]
    tesla_positions = [i for i, dr in enumerate(dr_sequence) if dr in (3, 6, 9)]
    
    results = {
        'tesla_count': len(tesla_positions),
        'tesla_percentage': len(tesla_positions) / len(sequence) if sequence else 0,
        'properties_verified': {}
    }
    
    # Skip checks if insufficient Tesla nodes
    if len(tesla_positions) < 2:
        results['properties_verified']['insufficient_tesla_nodes'] = True
        return results
    
    # Check for stability property - Tesla nodes should have lower variation in neighboring values
    tesla_stability = 0
    non_tesla_stability = 0
    
    for i in range(1, len(sequence) - 1):
        local_variation = abs(sequence[i-1] - sequence[i+1])
        if digital_root(sequence[i]) in (3, 6, 9):
            tesla_stability += local_variation
        else:
            non_tesla_stability += local_variation
    
    tesla_stability = tesla_stability / len(tesla_positions) if tesla_positions else float('inf')
    non_tesla_positions = len(sequence) - len(tesla_positions)
    non_tesla_stability = non_tesla_stability / non_tesla_positions if non_tesla_positions else float('inf')
    
    results['properties_verified']['stability_enhancement'] = tesla_stability < non_tesla_stability
    results['stability_ratio'] = non_tesla_stability / tesla_stability if tesla_stability else float('inf')
    
    # Check for resonance patterns - Tesla nodes should appear at mathematically significant positions
    tesla_spacings = [tesla_positions[i+1] - tesla_positions[i] for i in range(len(tesla_positions)-1)]
    
    # Check if spacings follow fibonacci, geometric, or arithmetic progressions
    has_pattern = False
    
    # Check for common spacing
    if len(set(tesla_spacings)) <= 3:
        has_pattern = True
    
    # Check for arithmetic progression
    elif len(tesla_spacings) >= 3:
        diffs = [tesla_spacings[i+1] - tesla_spacings[i] for i in range(len(tesla_spacings)-1)]
        if len(set(diffs)) <= 2:  # Allow small variations
            has_pattern = True
    
    results['properties_verified']['resonance_pattern'] = has_pattern
    results['tesla_spacings'] = tesla_spacings
    
    # Check for gateway effects - regions between consecutive Tesla nodes should exhibit special properties
    gateway_regions = []
    for i in range(len(tesla_positions) - 1):
        start = tesla_positions[i]
        end = tesla_positions[i+1]
        if end - start > 1:  # There's a region between
            region = sequence[start+1:end]
            gateway_regions.append(region)
    
    # Gateway properties to check:
    # 1. Sum of digital roots in gateway often approaches a Tesla node
    gateway_dr_sums = []
    for region in gateway_regions:
        dr_sum = sum(digital_root(n) for n in region) % 9
        if dr_sum == 0:
            dr_sum = 9
        gateway_dr_sums.append(dr_sum)
    
    tesla_alignment = sum(1 for s in gateway_dr_sums if s in (3, 6, 9))
    gateway_tesla_ratio = tesla_alignment / len(gateway_dr_sums) if gateway_dr_sums else 0
    
    results['properties_verified']['gateway_effect'] = gateway_tesla_ratio >= 0.5
    results['gateway_tesla_alignment'] = gateway_tesla_ratio
    
    return results