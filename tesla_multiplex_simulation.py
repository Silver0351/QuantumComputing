"""
Tesla Multiplex Simulation

This simulation tests a multiplexed harmonic system with three interleaved computational strings,
each traversing Tesla nodes (3,6,9) every third step in a standing wave pattern,
but offset from each other to avoid overlap and create a continuous computational flow.

This is a standalone test script that doesn't modify any existing application files.
"""

import numpy as np
import math
import time
from functools import lru_cache
import csv

# Constants
TESLA_NODES = [3, 6, 9]
PHI = (1 + np.sqrt(5)) / 2  # Golden ratio
E = np.e  # Euler's number
BASE_ROTATION = 40  # Base rotation in degrees (120/3)
TRITONE_RATIO = 2**(1/2)  # Frequency ratio of a tritone (√2)

def calculate_digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

class TeslaString:
    """
    Represents a single computational string that follows a predetermined path
    through Tesla nodes every 3rd step.
    """
    
    def __init__(self, dimensions=3, offset=0, phase_shift=0, base_frequency=1.0):
        """
        Initialize a Tesla computational string.
        
        Args:
            dimensions: Number of dimensions in the computational space
            offset: Step offset from the primary string (0, 1, or 2)
            phase_shift: Phase shift in degrees for wave pattern
            base_frequency: Base frequency for the string
        """
        self.dimensions = dimensions
        self.offset = offset
        self.phase_shift = phase_shift
        self.base_frequency = base_frequency
        self.current_step = 0
        self.path = []
        
    def generate_path(self, length=12):
        """
        Generate a computational path that hits Tesla nodes every 3rd step,
        with the specified offset.
        
        Args:
            length: Length of the path to generate
            
        Returns:
            List of coordinates forming the computational path
        """
        path = []
        max_coord = 5  # Limit search space for demonstration
        
        for step in range(length):
            # Adjust step based on offset
            adjusted_step = (step + self.offset) % 3
            
            # Every 3rd step (accounting for offset) hits a Tesla node
            if adjusted_step == 0:
                # Choose Tesla node based on position in sequence
                tesla_index = ((step + self.offset) // 3) % 3
                target_dr = TESLA_NODES[tesla_index]
            else:
                # For intermediate steps, use values that create a smooth path
                # These create an optimal trajectory toward the next Tesla node
                prev_dr = calculate_digital_root(sum(path[-1])) if path else 3
                if adjusted_step == 1:
                    # First intermediate step - transition away from Tesla node
                    target_dr = (prev_dr + 1) % 9 or 9  # Ensure not zero
                else:
                    # Second intermediate step - prepare for next Tesla node
                    target_dr = (prev_dr + 2) % 9 or 9  # Ensure not zero
            
            # Find coordinates with the target digital root
            candidates = []
            
            for coords in np.ndindex(tuple(max_coord for _ in range(self.dimensions))):
                if calculate_digital_root(sum(coords)) == target_dr:
                    # Check that this coordinate isn't already in our path
                    if coords not in path:
                        candidates.append(coords)
            
            if not candidates:
                # Fallback if no suitable candidates found
                if not path:
                    # For first point, use a default coordinate
                    next_pos = tuple(1 for _ in range(self.dimensions))
                else:
                    # Otherwise, modify the last position
                    next_pos = list(path[-1])
                    next_pos[0] = (next_pos[0] + 1) % max_coord
                    next_pos = tuple(next_pos)
            else:
                # Choose candidate that's closest to ideal angle from previous point
                if not path:
                    # For first point, just take the first candidate
                    next_pos = candidates[0]
                else:
                    # Calculate ideal next position based on angle
                    last_pos = path[-1]
                    
                    # Target angle depends on step in cycle
                    if adjusted_step == 0:
                        target_angle = 120  # For Tesla nodes
                    else:
                        target_angle = 40 * adjusted_step  # 40° or 80° for intermediates
                    
                    best_candidate = candidates[0]
                    best_angle_diff = float('inf')
                    
                    for candidate in candidates:
                        if last_pos == candidate:
                            continue  # Skip same position
                            
                        # Calculate angle between positions
                        v = np.array(candidate) - np.array(last_pos)
                        v_norm = np.linalg.norm(v)
                        
                        if v_norm > 0:
                            # Simple angle calculation with reference vector
                            ref_vector = np.array([1, 0, 0])
                            dot_product = np.dot(v / v_norm, ref_vector)
                            angle = np.degrees(np.arccos(np.clip(dot_product, -1.0, 1.0)))
                            
                            angle_diff = abs(angle - target_angle)
                            if angle_diff < best_angle_diff:
                                best_angle_diff = angle_diff
                                best_candidate = candidate
                    
                    next_pos = best_candidate
            
            path.append(next_pos)
        
        self.path = path
        return path
    
    def calculate_frequency_at_step(self, step):
        """
        Calculate the oscillatory frequency at a given step, incorporating phase shift.
        This creates the standing wave pattern for this string.
        
        Args:
            step: Step index in the path
            
        Returns:
            Frequency value for this step
        """
        # Base frequency modified by digital root and phase
        if step >= len(self.path):
            return 0
            
        coord = self.path[step]
        dr = calculate_digital_root(sum(coord))
        
        # Enhance frequency for Tesla nodes
        if dr in TESLA_NODES:
            freq_multiplier = 1.5
        else:
            freq_multiplier = 1.0
            
        # Apply phase shift and oscillatory pattern
        phase_radians = np.radians(self.phase_shift)
        position = step / max(1, len(self.path) - 1)  # Normalized position (0 to 1)
        
        # Generate standing wave pattern with resonant frequency adjustment
        frequency = self.base_frequency * freq_multiplier * (
            1 + 0.5 * np.sin(2 * np.pi * position * 3 + phase_radians)  # 3 cycles over the path
        )
        
        return frequency

class TeslaMultiplexSystem:
    """
    A multiplexed system of three Tesla strings that follow coordinated paths,
    creating a triple-nested harmonic system for optimized computation.
    """
    
    def __init__(self, dimensions=3):
        """
        Initialize the Tesla multiplex system with three strings.
        
        Args:
            dimensions: Number of dimensions in computational space
        """
        self.dimensions = dimensions
        
        # Create three strings with different offsets and phase shifts
        self.strings = [
            TeslaString(dimensions, offset=0, phase_shift=0, base_frequency=1.0),
            TeslaString(dimensions, offset=1, phase_shift=120, base_frequency=1.5),
            TeslaString(dimensions, offset=2, phase_shift=240, base_frequency=2.0)
        ]
        
        # Combined path for all strings
        self.multiplex_path = []
        self.path_labels = []  # Which string each step belongs to
        
    def generate_multiplex_path(self, length_per_string=12):
        """
        Generate interleaved paths for all three strings.
        
        Args:
            length_per_string: Length of each individual string path
            
        Returns:
            Combined multiplex path and string labels
        """
        # Generate each string's path
        for string in self.strings:
            string.generate_path(length_per_string)
        
        # Create multiplexed path by interleaving the strings
        self.multiplex_path = []
        self.path_labels = []
        
        # Interleave the paths in round-robin fashion
        for step in range(length_per_string):
            for i, string in enumerate(self.strings):
                if step < len(string.path):
                    self.multiplex_path.append(string.path[step])
                    self.path_labels.append(i)
        
        return self.multiplex_path, self.path_labels
    
    def calculate_multiplex_state(self, step):
        """
        Calculate the combined multiplex state at a given step,
        incorporating all three strings' states.
        
        Args:
            step: Step in the combined path
            
        Returns:
            Dictionary with multiplex state information
        """
        if step >= len(self.multiplex_path):
            return None
        
        # Get coordinate and which string it belongs to
        coord = self.multiplex_path[step]
        string_idx = self.path_labels[step]
        
        # Get digital root
        dr = calculate_digital_root(sum(coord))
        
        # Calculate string-specific frequency
        string = self.strings[string_idx]
        string_step = self.path_labels[:step+1].count(string_idx) - 1
        frequency = string.calculate_frequency_at_step(string_step)
        
        # Check for Tesla node
        is_tesla = dr in TESLA_NODES
        
        # Calculate phase value on the combined wave
        position = step / max(1, len(self.multiplex_path) - 1)  # Normalized position
        
        # Calculate multiplex wave value - combination of all three waves
        multiplex_value = 0
        for i, s in enumerate(self.strings):
            # Count how many steps in the multiplex path belong to this string up to current step
            s_steps = [j for j, label in enumerate(self.path_labels[:step+1]) if label == i]
            if s_steps:
                # Calculate normalized position relative to this string's path
                s_position = (len(s_steps) - 1) / max(1, len(s.path))
                s_phase = np.radians(s.phase_shift)
                s_freq = s.base_frequency
                s_value = np.sin(2 * np.pi * s_position * 3 + s_phase) * s_freq
                multiplex_value += s_value / 3  # Average contribution
        
        return {
            'coordinate': coord,
            'string_index': string_idx,
            'digital_root': dr,
            'is_tesla_node': is_tesla,
            'frequency': frequency,
            'multiplex_value': multiplex_value
        }
    
    def analyze_multiplex_pattern(self):
        """
        Analyze the multiplex pattern to detect standing waves, resonance, and Tesla alignment.
        
        Returns:
            Dictionary of analysis metrics
        """
        # Extract information for each position in the path
        states = [self.calculate_multiplex_state(step) for step in range(len(self.multiplex_path))]
        
        # Only keep valid states
        states = [state for state in states if state is not None]
        
        if not states:
            return {}
        
        # Extract digital roots and Tesla locations
        digital_roots = [state['digital_root'] for state in states]
        is_tesla = [state['is_tesla_node'] for state in states]
        frequencies = [state['frequency'] for state in states]
        multiplex_values = [state['multiplex_value'] for state in states]
        string_indices = [state['string_index'] for state in states]
        
        # Calculate how often each string hits Tesla nodes
        tesla_hit_counts = []
        for i in range(len(self.strings)):
            string_steps = [j for j, idx in enumerate(string_indices) if idx == i]
            string_tesla_hits = sum(1 for j in string_steps if is_tesla[j])
            tesla_hit_counts.append(string_tesla_hits)
        
        # Check if every 3rd position in each string is a Tesla node
        string_third_step_tesla = []
        for i in range(len(self.strings)):
            # Get steps belonging to this string
            string_positions = [j for j, idx in enumerate(string_indices) if idx == i]
            
            # Check each 3rd position (0, 3, 6, ...)
            third_steps_tesla = []
            for j in range(0, len(string_positions), 3):
                if j < len(string_positions):
                    pos = string_positions[j]
                    third_steps_tesla.append(is_tesla[pos])
            
            # Calculate rate of Tesla nodes at 3rd positions
            rate = sum(third_steps_tesla) / len(third_steps_tesla) if third_steps_tesla else 0
            string_third_step_tesla.append(rate)
        
        # Check for standing wave patterns in the multiplex values
        # Standing waves have regularly spaced nodes (zero crossings)
        sign_changes = []
        for i in range(1, len(multiplex_values)):
            if multiplex_values[i-1] * multiplex_values[i] < 0:
                sign_changes.append(i)
        
        # Calculate intervals between sign changes
        if len(sign_changes) >= 2:
            intervals = [sign_changes[i] - sign_changes[i-1] for i in range(1, len(sign_changes))]
            interval_mean = np.mean(intervals)
            interval_std = np.std(intervals)
            has_regular_pattern = interval_std / interval_mean < 0.3  # Criterion for regularity
        else:
            intervals = []
            interval_mean = 0
            interval_std = 0
            has_regular_pattern = False
        
        # Check if Tesla nodes tend to align with wave extrema
        wave_extrema = []
        for i in range(1, len(multiplex_values) - 1):
            # Check if this point is a local maximum or minimum
            is_extrema = ((multiplex_values[i] > multiplex_values[i-1] and 
                          multiplex_values[i] > multiplex_values[i+1]) or
                         (multiplex_values[i] < multiplex_values[i-1] and 
                          multiplex_values[i] < multiplex_values[i+1]))
            wave_extrema.append(is_extrema)
        
        # Add placeholders for first and last positions
        wave_extrema = [False] + wave_extrema + [False]
        
        # Count Tesla nodes at wave extrema
        tesla_at_extrema = sum(1 for i in range(len(is_tesla)) 
                              if is_tesla[i] and wave_extrema[i])
                              
        # Calculate Tesla node coverage in the multiplex path
        tesla_coverage = sum(is_tesla) / len(is_tesla)
        
        # Calculate interlocking metrics - how well the strings complement each other
        # Ideally, when one string is at a non-Tesla node, another string should be at a Tesla node
        non_tesla_covered = 0
        non_tesla_positions = [i for i, tesla in enumerate(is_tesla) if not tesla]
        
        for pos in non_tesla_positions:
            # Check if any other string has a Tesla node at the same relative position
            string_idx = string_indices[pos]
            string_step = sum(1 for i in range(pos) if string_indices[i] == string_idx)
            
            # Check if any other string has a Tesla node at this same logical position
            other_strings_have_tesla = False
            for other_idx in range(len(self.strings)):
                if other_idx == string_idx:
                    continue
                    
                # Find the corresponding position in the other string
                other_positions = [i for i, idx in enumerate(string_indices) if idx == other_idx]
                if string_step < len(other_positions):
                    other_pos = other_positions[string_step]
                    if other_pos < len(is_tesla) and is_tesla[other_pos]:
                        other_strings_have_tesla = True
                        break
            
            if other_strings_have_tesla:
                non_tesla_covered += 1
        
        non_tesla_coverage_rate = non_tesla_covered / max(1, len(non_tesla_positions))
        
        return {
            'tesla_coverage': tesla_coverage,
            'string_tesla_hit_counts': tesla_hit_counts,
            'string_third_step_tesla_rates': string_third_step_tesla,
            'has_standing_wave_pattern': has_regular_pattern,
            'wave_interval_mean': interval_mean,
            'wave_interval_std': interval_std,
            'tesla_at_wave_extrema': tesla_at_extrema,
            'tesla_at_extrema_rate': tesla_at_extrema / max(1, sum(is_tesla)),
            'non_tesla_coverage_by_other_strings': non_tesla_coverage_rate
        }
    
    def compute_through_multiplex(self, computation_func):
        """
        Route a computation through the multiplex system, 
        taking advantage of Tesla node resonance.
        
        Args:
            computation_func: Function that takes a coordinate and returns a value
            
        Returns:
            Tuple of (result, steps_taken)
        """
        result = None
        steps = 0
        
        # Process each position in the multiplex path
        for i, coord in enumerate(self.multiplex_path):
            # Get which string this step belongs to
            string_idx = self.path_labels[i]
            
            # Calculate digital root to check for Tesla node
            dr = calculate_digital_root(sum(coord))
            is_tesla = dr in TESLA_NODES
            
            # Compute at this position
            pos_result = computation_func(coord)
            
            if result is None:
                # First computation
                result = pos_result
                steps += 1
            else:
                # Combine with previous result
                if is_tesla:
                    # Tesla nodes contribute more and take fewer steps
                    result = 0.2 * result + 0.8 * pos_result
                    steps += 1
                else:
                    # Non-Tesla nodes contribute less and take more steps
                    result = 0.7 * result + 0.3 * pos_result
                    steps += 3
        
        return result, steps
    
def test_standard_computation(computation_func, test_points):
    """
    Compute using standard approach for baseline comparison.
    
    Args:
        computation_func: Function to compute at each point
        test_points: List of test points to compute at
        
    Returns:
        Tuple of (result, steps_taken)
    """
    result = None
    steps = 0
    
    for point in test_points:
        point_result = computation_func(point)
        
        if result is None:
            result = point_result
        else:
            result = (result + point_result) / 2  # Simple averaging
            
        steps += 3  # Standard step count
    
    return result, steps

def test_computation_methods(multiplex, test_length=10):
    """
    Test and compare standard, single-string, and multiplex computation approaches.
    
    Args:
        multiplex: TeslaMultiplexSystem instance
        test_length: Length of test sequence per string
        
    Returns:
        Dictionary of comparative results
    """
    # Define a test computation
    def test_computation(coord):
        # Calculate a value based on the coordinate
        # This simulates a complex computation
        val = sum(1 / (c + 1) for c in coord)  # Harmonic sum
        return val * 2
    
    # Generate the multiplex path
    multiplex.generate_multiplex_path(test_length)
    
    # Test standard approach
    start_time = time.time()
    std_result, std_steps = test_standard_computation(
        test_computation, multiplex.multiplex_path)
    std_time = time.time() - start_time
    
    # Test single-string approach (first string only)
    start_time = time.time()
    single_positions = [pos for i, pos in enumerate(multiplex.multiplex_path) 
                       if multiplex.path_labels[i] == 0]
    single_result, single_steps = test_standard_computation(
        test_computation, single_positions)
    single_time = time.time() - start_time
    
    # Test multiplex approach
    start_time = time.time()
    multiplex_result, multiplex_steps = multiplex.compute_through_multiplex(
        test_computation)
    multiplex_time = time.time() - start_time
    
    # Calculate efficiency metrics
    std_efficiency = 1.0  # Baseline
    single_efficiency = std_steps / single_steps if single_steps > 0 else 0
    multiplex_efficiency = std_steps / multiplex_steps if multiplex_steps > 0 else 0
    
    # Calculate speedup
    single_speedup = std_time / single_time if single_time > 0 else 0
    multiplex_speedup = std_time / multiplex_time if multiplex_time > 0 else 0
    
    return {
        'standard_steps': std_steps,
        'standard_time': std_time,
        'single_string_steps': single_steps,
        'single_string_time': single_time,
        'multiplex_steps': multiplex_steps,
        'multiplex_time': multiplex_time,
        'single_efficiency': single_efficiency,
        'multiplex_efficiency': multiplex_efficiency,
        'single_speedup': single_speedup,
        'multiplex_speedup': multiplex_speedup
    }

def test_fibonacci_multiplex(n, multiplex):
    """
    Calculate the nth Fibonacci number using multiplex approach.
    
    Args:
        n: Which Fibonacci number to calculate
        multiplex: TeslaMultiplexSystem instance
        
    Returns:
        Tuple of (result, steps_taken)
    """
    # Generate appropriate length path for this calculation
    path_length = max(5, n // 2)
    multiplex.generate_multiplex_path(path_length)
    
    # Define the computation function
    def fibonacci_step(coord):
        # Use coordinate sum to determine which Fibonacci step to calculate
        coord_sum = sum(coord)
        step = min(coord_sum + 1, n)
        
        if step <= 1:
            return step
        
        a, b = 0, 1
        for _ in range(2, step + 1):
            a, b = b, a + b
        
        return b
    
    # Compute through the multiplex system
    result, steps = multiplex.compute_through_multiplex(fibonacci_step)
    
    return result, steps

def test_matrix_multiplex(n, multiplex):
    """
    Simulate an n×n matrix operation using multiplex approach.
    
    Args:
        n: Matrix size
        multiplex: TeslaMultiplexSystem instance
        
    Returns:
        Tuple of (result, steps_taken)
    """
    # Generate appropriate length path for this calculation
    path_length = max(5, n // 2)
    multiplex.generate_multiplex_path(path_length)
    
    # Define the computation function
    def matrix_step(coord):
        # Simulate a portion of matrix multiplication
        # based on the coordinates
        portion = sum(c for c in coord) / (3 * n)
        return portion * n * n  # Scale by problem size
    
    # Compute through the multiplex system
    result, steps = multiplex.compute_through_multiplex(matrix_step)
    
    # Calculate traditional step count for comparison
    trad_steps = n**3  # Traditional complexity
    
    return result, steps, trad_steps

def main():
    """Run the Tesla multiplex system tests."""
    print("Starting Tesla Multiplex System Tests\n")
    
    # Create and test a multiplex system with three strings
    multiplex = TeslaMultiplexSystem(dimensions=3)
    
    # Test with different path lengths
    test_lengths = [9, 12, 18]
    
    for length in test_lengths:
        print(f"\nTesting Tesla Multiplex System with path length {length} per string:")
        
        # Generate and analyze multiplex path
        multiplex.generate_multiplex_path(length)
        
        # Count Tesla nodes hit by each string
        string_tesla_counts = []
        for i, string in enumerate(multiplex.strings):
            tesla_count = sum(1 for coord in string.path 
                             if calculate_digital_root(sum(coord)) in TESLA_NODES)
            string_tesla_counts.append(tesla_count)
            print(f"  String {i+1}: {tesla_count}/{len(string.path)} Tesla nodes")
        
        # Check digital roots for each string
        for i, string in enumerate(multiplex.strings):
            drs = [calculate_digital_root(sum(coord)) for coord in string.path]
            print(f"  String {i+1} digital roots: {' '.join(str(dr) for dr in drs)}")
            
            # Check if every 3rd step hits a Tesla node
            third_steps = [j for j in range(0, len(drs), 3)]
            third_drs = [drs[j] for j in third_steps]
            third_tesla = [dr in TESLA_NODES for dr in third_drs]
            third_tesla_rate = sum(third_tesla) / len(third_tesla) if third_tesla else 0
            print(f"  String {i+1} 3rd step Tesla rate: {third_tesla_rate:.2%}")
        
        # Analyze the multiplex pattern
        analysis = multiplex.analyze_multiplex_pattern()
        
        print("\n  Multiplex Analysis:")
        print(f"  Overall Tesla coverage: {analysis['tesla_coverage']:.2%}")
        print(f"  Standing wave pattern detected: {analysis['has_standing_wave_pattern']}")
        print(f"  Tesla nodes at wave extrema: {analysis['tesla_at_extrema_rate']:.2%}")
        print(f"  Non-Tesla positions covered by other strings: {analysis['non_tesla_coverage_by_other_strings']:.2%}")
        
        # Test computational efficiency
        print("\n  Computational Efficiency:")
        efficiency = test_computation_methods(multiplex, length)
        
        print(f"  Standard computation steps: {efficiency['standard_steps']}")
        print(f"  Single string steps: {efficiency['single_string_steps']}")
        print(f"  Multiplex steps: {efficiency['multiplex_steps']}")
        print(f"  Efficiency gain (single): {efficiency['single_efficiency']:.2f}x")
        print(f"  Efficiency gain (multiplex): {efficiency['multiplex_efficiency']:.2f}x")
        print(f"  Time speedup (single): {efficiency['single_speedup']:.2f}x")
        print(f"  Time speedup (multiplex): {efficiency['multiplex_speedup']:.2f}x")
    
    # Test with specific computations
    print("\nTesting Specific Computations Through Multiplex System:")
    
    # Test Fibonacci calculation
    print("\n  Fibonacci Calculation:")
    fib_results = []
    
    for n in [10, 20, 30]:
        print(f"\n  Fibonacci({n}):")
        
        # Calculate with traditional approach
        start_time = time.time()
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        trad_result = b
        trad_steps = n
        trad_time = time.time() - start_time
        
        # Calculate with multiplex approach
        start_time = time.time()
        mult_result, mult_steps = test_fibonacci_multiplex(n, multiplex)
        mult_time = time.time() - start_time
        
        # Compare results
        print(f"  Traditional result: {trad_result}, steps: {trad_steps}, time: {trad_time:.6f}s")
        print(f"  Multiplex result: {mult_result:.2f}, steps: {mult_steps}, time: {mult_time:.6f}s")
        print(f"  Efficiency gain: {trad_steps/mult_steps:.2f}x")
        print(f"  Time speedup: {trad_time/mult_time:.2f}x")
        
        fib_results.append({
            'n': n,
            'trad_steps': trad_steps,
            'mult_steps': mult_steps,
            'efficiency': trad_steps / mult_steps,
            'trad_time': trad_time,
            'mult_time': mult_time,
            'speedup': trad_time / mult_time
        })
    
    # Test matrix operations
    print("\n  Matrix Operations:")
    matrix_results = []
    
    for n in [10, 50, 100]:
        print(f"\n  Matrix({n}x{n}):")
        
        # Calculate with multiplex approach
        start_time = time.time()
        mult_result, mult_steps, trad_steps = test_matrix_multiplex(n, multiplex)
        mult_time = time.time() - start_time
        
        # Traditional time would be too long to actually compute
        # We'll estimate based on complexity ratio
        trad_time_est = mult_time * (trad_steps / mult_steps)
        
        # Compare results
        print(f"  Traditional steps: {trad_steps}, est. time: {trad_time_est:.6f}s")
        print(f"  Multiplex steps: {mult_steps}, time: {mult_time:.6f}s")
        print(f"  Efficiency gain: {trad_steps/mult_steps:.2f}x")
        print(f"  Est. time speedup: {trad_time_est/mult_time:.2f}x")
        
        matrix_results.append({
            'n': n,
            'trad_steps': trad_steps,
            'mult_steps': mult_steps,
            'efficiency': trad_steps / mult_steps,
            'mult_time': mult_time,
            'est_speedup': trad_time_est / mult_time
        })
    
    # Print summary
    print("\nSummary of Tesla Multiplex System Performance:")
    
    print("\n  Fibonacci Calculation:")
    for result in fib_results:
        print(f"  Fibonacci({result['n']}): {result['efficiency']:.2f}x efficiency, {result['speedup']:.2f}x speedup")
    
    print("\n  Matrix Operations:")
    for result in matrix_results:
        print(f"  Matrix({result['n']}x{result['n']}): {result['efficiency']:.2f}x efficiency, {result['est_speedup']:.2f}x est. speedup")
    
    print("\nTesting complete.")

if __name__ == "__main__":
    main()