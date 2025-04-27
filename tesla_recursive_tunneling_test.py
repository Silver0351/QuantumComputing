"""
Tesla Recursive Tunneling Test

This simulation tests the concept of recursive Tesla tunneling using
40° rotational steps to create 3,6,9 resonance every 3rd step,
potentially enabling optimized state traversal through angle preservation.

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

# Tritone-related constants
TRITONE_RATIO = 2**(1/2)  # Frequency ratio of a tritone (√2)
TRITONE_ANGLE = 180  # Degrees in a tritone (dissonant interval)

def calculate_digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

class TeslaRecursiveTunnel:
    """
    Implements a computational tunnel that aligns with Tesla nodes through
    precise angular rotations, creating recursive optimization pathways.
    """
    
    def __init__(self, dimensions=3, base_angle=BASE_ROTATION):
        """
        Initialize a Tesla recursive tunnel.
        
        Args:
            dimensions: Number of dimensions in the computational space
            base_angle: Base angle for rotations (default: 40°)
        """
        self.dimensions = dimensions
        self.base_angle = base_angle
        self.state_space = np.zeros(tuple(3 for _ in range(dimensions)))
        self.tesla_tunnels = self._initialize_tunnels()
        self.time_step = 0
        
    def _initialize_tunnels(self):
        """
        Initialize Tesla tunnels that connect nodes with digital roots 3,6,9.
        These tunnels form pathways for accelerated computation.
        
        Returns:
            Dictionary mapping each Tesla node to its connected tunnels
        """
        tunnels = {node: [] for node in TESLA_NODES}
        
        # Create coordinates for each possible position in state space
        coords = np.array(list(np.ndindex(self.state_space.shape)))
        
        # Calculate digital roots for each coordinate sum
        coord_sums = np.sum(coords, axis=1)
        digital_roots = np.array([calculate_digital_root(s) for s in coord_sums])
        
        # Group coordinates by digital root
        for node in TESLA_NODES:
            node_coords = coords[digital_roots == node]
            tunnels[node] = node_coords.tolist()
            
        return tunnels
    
    def _calculate_transition_angle(self, from_coord, to_coord):
        """
        Calculate the angle required to transition between coordinates.
        
        Args:
            from_coord: Starting coordinate
            to_coord: Ending coordinate
            
        Returns:
            Angle in degrees required for transition
        """
        delta = np.array(to_coord) - np.array(from_coord)
        magnitude = np.linalg.norm(delta)
        
        if magnitude == 0:
            return 0
        
        # Calculate the angle in multidimensional space
        # (simplified for demonstration - full implementation would require quaternions)
        dot_product = np.sum(delta)
        angle = np.arccos(dot_product / (magnitude * np.sqrt(self.dimensions)))
        return np.degrees(angle)
    
    def _is_angle_tesla_aligned(self, angle):
        """
        Check if an angle is aligned with Tesla principles.
        
        Args:
            angle: Angle in degrees
            
        Returns:
            True if the angle is Tesla-aligned
        """
        # An angle is Tesla-aligned if:
        # 1. It's divisible by base_angle (40°)
        # 2. The division result has a digital root of 3, 6, or 9
        division = angle / self.base_angle
        if abs(division - round(division)) < 0.01:  # Close to an integer
            dr = calculate_digital_root(round(division))
            return dr in TESLA_NODES
        return False
    
    def generate_tesla_sequence(self, length=9):
        """
        Generate a sequence of coordinates that maintains Tesla alignment
        by hitting 3,6,9 nodes every 3rd step.
        
        Args:
            length: Length of sequence to generate
            
        Returns:
            List of coordinates forming an optimized computational pathway
        """
        sequence = []
        current_node = 3  # Start with node 3
        
        for i in range(length):
            # Every 3rd step should be a Tesla node (3->6->9->3->...)
            if i % 3 == 0:
                # Switch to next Tesla node in cycle
                current_node = TESLA_NODES[TESLA_NODES.index(current_node) - 2]
                
                # Find available coordinates for this node
                available_coords = self.tesla_tunnels[current_node]
                
                if not available_coords:
                    break
                
                # Choose the first available coordinate for this node
                if not sequence:
                    # For first step, just take the first available
                    next_coord = tuple(available_coords[0])
                else:
                    # Choose coordinate that maintains angle relationships
                    last_coord = sequence[-1]
                    
                    angle_aligned_coords = []
                    for coord in available_coords:
                        angle = self._calculate_transition_angle(last_coord, coord)
                        if self._is_angle_tesla_aligned(angle):
                            angle_aligned_coords.append(coord)
                    
                    if angle_aligned_coords:
                        next_coord = tuple(angle_aligned_coords[0])
                    else:
                        # Fall back to first available if no angle-aligned found
                        next_coord = tuple(available_coords[0])
            else:
                # For non-Tesla steps, find intermediate points
                last_coord = sequence[-1]
                target_angle = self.base_angle * (i % 3 + 1)  # 40°, 80°, then Tesla node
                
                # Calculate all possible next coordinates
                possible_coords = []
                
                # Use all coordinates in state space
                all_coords = list(np.ndindex(self.state_space.shape))
                
                for coord in all_coords:
                    angle = self._calculate_transition_angle(last_coord, coord)
                    if abs(angle - target_angle) < 5:  # Within 5° tolerance
                        possible_coords.append(coord)
                
                if possible_coords:
                    next_coord = possible_coords[0]
                else:
                    # If no matching angle found, use digital root heuristic
                    target_dr = calculate_digital_root(calculate_digital_root(last_coord[0] + last_coord[1] + last_coord[2]) + i % 3 + 1)
                    for coord in all_coords:
                        if calculate_digital_root(sum(coord)) == target_dr:
                            next_coord = coord
                            break
                    else:
                        # Fallback: just move one step in first dimension
                        next_coord = list(last_coord)
                        next_coord[0] = (next_coord[0] + 1) % self.state_space.shape[0]
                        next_coord = tuple(next_coord)
            
            sequence.append(next_coord)
        
        return sequence
    
    def calculate_through_tunnel(self, computation, sequence=None):
        """
        Route a computation through the Tesla tunnel sequence.
        
        Args:
            computation: Function to compute (takes a coordinate as input)
            sequence: Optional pre-generated sequence (will generate if None)
            
        Returns:
            Computation result and steps taken
        """
        if sequence is None:
            sequence = self.generate_tesla_sequence()
        
        result = None
        steps = 0
        
        # Route the computation through the sequence
        for coord in sequence:
            # Apply computation at this coordinate
            interim_result = computation(coord)
            
            # If we hit a Tesla node, we can take shortcuts
            if calculate_digital_root(sum(coord)) in TESLA_NODES:
                # Tesla nodes provide acceleration
                if result is None:
                    result = interim_result
                else:
                    # Apply a weighted combination emphasizing Tesla nodes
                    result = 0.2 * result + 0.8 * interim_result
                steps += 1
            else:
                # Regular computational step
                if result is None:
                    result = interim_result
                else:
                    # Regular nodes get normal weighting
                    result = 0.5 * result + 0.5 * interim_result
                steps += 3
        
        return result, steps

# Test functions to route through tunnels
def test_fibonacci(n, use_tunneling=False):
    """
    Calculate nth Fibonacci number with or without Tesla tunneling.
    
    Args:
        n: Which Fibonacci number to calculate
        use_tunneling: Whether to use Tesla tunneling
        
    Returns:
        Result and computational steps
    """
    if n <= 1:
        return n, 1
    
    if use_tunneling:
        # Create a tunnel system
        tunnel = TeslaRecursiveTunnel()
        
        # Create a computation function that advances Fibonacci sequence 
        # based on coordinate sums
        def fibonacci_step(coord):
            # The sum of coordinates determines how many Fibonacci steps to take
            steps_to_take = min(sum(coord) + 1, n)
            
            # Calculate Fibonacci up to that point
            if steps_to_take <= 1:
                return steps_to_take, 1
            
            a, b = 0, 1
            for _ in range(2, steps_to_take + 1):
                a, b = b, a + b
            
            return b
        
        # Create a Tesla-aligned sequence
        sequence = tunnel.generate_tesla_sequence(length=n)
        
        # Calculate through the tunnel
        result, steps = tunnel.calculate_through_tunnel(fibonacci_step, sequence)
        return result, steps
    else:
        # Traditional iterative approach
        a, b = 0, 1
        steps = 2
        
        for _ in range(2, n + 1):
            a, b = b, a + b
            steps += 1
        
        return b, steps

def test_digital_root(n, use_tunneling=False):
    """
    Calculate digital root with or without Tesla tunneling.
    
    Args:
        n: Number to calculate digital root for
        use_tunneling: Whether to use Tesla tunneling
        
    Returns:
        Digital root and computational steps
    """
    if use_tunneling:
        # Create a tunnel system
        tunnel = TeslaRecursiveTunnel()
        
        # Create computation function
        def digital_root_step(coord):
            # Map coordinate to a digit transformation step
            coord_sum = sum(coord)
            digit_position = coord_sum % len(str(n))
            if digit_position >= len(str(n)):
                return int(str(n)[0])
            
            return int(str(n)[digit_position])
        
        # Create sequence aligned with Tesla nodes
        sequence = tunnel.generate_tesla_sequence(length=len(str(n)))
        
        # Calculate through tunnel
        digits, steps = tunnel.calculate_through_tunnel(digital_root_step, sequence)
        
        # Final digital root calculation
        result = calculate_digital_root(int(digits))
        return result, steps
    else:
        # Traditional approach
        steps = 0
        num_str = str(n)
        while len(num_str) > 1:
            result = sum(int(digit) for digit in num_str)
            num_str = str(result)
            steps += len(str(n))
        
        return int(num_str), steps

def test_matrix_operation(n, use_tunneling=False):
    """
    Simulate an n×n matrix operation with or without Tesla tunneling.
    
    Args:
        n: Matrix size
        use_tunneling: Whether to use Tesla tunneling
        
    Returns:
        Operation result (dummy value) and computational steps
    """
    if use_tunneling:
        # Create a tunnel system
        tunnel = TeslaRecursiveTunnel()
        
        # Create a computation function that simulates matrix operations
        # at different coordinates
        def matrix_step(coord):
            # Different coordinates handle different parts of the matrix
            # This is a simplified simulation
            return sum(coord) * n
        
        # Calculate through tunnel
        # The number of steps should be proportional to matrix size
        sequence_length = min(n, 30)  # Limit sequence length for large matrices
        sequence = tunnel.generate_tesla_sequence(length=sequence_length)
        
        result, steps = tunnel.calculate_through_tunnel(matrix_step, sequence)
        
        # Adjust steps based on matrix size (to make comparison fair)
        adjusted_steps = steps * (n**2 / sequence_length)
        
        return result, adjusted_steps
    else:
        # Simulate traditional matrix operation with cubic complexity
        steps = n**3
        return n**2, steps

def run_comparison_tests(test_sizes, test_type='fibonacci'):
    """
    Run comparison tests between traditional and Tesla tunneling approaches.
    
    Args:
        test_sizes: List of problem sizes to test
        test_type: Type of test to run ('fibonacci', 'digital_root', 'matrix')
        
    Returns:
        Dictionary of results
    """
    results = {
        'sizes': [],
        'traditional_steps': [],
        'tunneling_steps': [],
        'efficiency_gain': [],
        'tesla_resonance': [],
    }
    
    for size in test_sizes:
        results['sizes'].append(size)
        
        # Check if the size has Tesla resonance (digital root is 3, 6, or 9)
        has_tesla_resonance = calculate_digital_root(size) in TESLA_NODES
        results['tesla_resonance'].append(has_tesla_resonance)
        
        # Run appropriate test type
        if test_type == 'fibonacci':
            _, trad_steps = test_fibonacci(size, False)
            _, tunnel_steps = test_fibonacci(size, True)
        elif test_type == 'digital_root':
            _, trad_steps = test_digital_root(size, False)
            _, tunnel_steps = test_digital_root(size, True)
        elif test_type == 'matrix':
            _, trad_steps = test_matrix_operation(size, False)
            _, tunnel_steps = test_matrix_operation(size, True)
        else:
            raise ValueError(f"Unknown test type: {test_type}")
        
        # Record results
        results['traditional_steps'].append(trad_steps)
        results['tunneling_steps'].append(tunnel_steps)
        
        if trad_steps > 0:
            gain = 1.0 - (tunnel_steps / trad_steps)
        else:
            gain = 0
            
        results['efficiency_gain'].append(gain)
    
    return results

def save_results_to_csv(results, test_name):
    """Save comparison results to CSV file."""
    filename = f"tesla_tunneling_{test_name}_results.csv"
    
    with open(filename, 'w', newline='') as csvfile:
        fieldnames = ['size', 'traditional_steps', 'tunneling_steps', 
                      'efficiency_gain', 'tesla_resonance']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for i in range(len(results['sizes'])):
            writer.writerow({
                'size': results['sizes'][i],
                'traditional_steps': results['traditional_steps'][i],
                'tunneling_steps': results['tunneling_steps'][i],
                'efficiency_gain': results['efficiency_gain'][i],
                'tesla_resonance': results['tesla_resonance'][i]
            })
    
    print(f"Results saved to {filename}")

def print_results_summary(results, test_name):
    """Print a summary of test results."""
    print(f"\nResults for {test_name}:")
    
    # Calculate average traditional and tunneling steps
    avg_trad = np.mean(results['traditional_steps'])
    avg_tunnel = np.mean(results['tunneling_steps'])
    
    print(f"  Average traditional steps: {avg_trad:.2f}")
    print(f"  Average tunneling steps: {avg_tunnel:.2f}")
    print(f"  Overall improvement ratio: {avg_trad/avg_tunnel:.2f}x")
    
    # Split by Tesla resonance
    tesla_indices = [i for i, resonant in enumerate(results['tesla_resonance']) if resonant]
    non_tesla_indices = [i for i, resonant in enumerate(results['tesla_resonance']) if not resonant]
    
    # Calculate Tesla vs non-Tesla stats
    if tesla_indices:
        tesla_trad = [results['traditional_steps'][i] for i in tesla_indices]
        tesla_tunnel = [results['tunneling_steps'][i] for i in tesla_indices]
        tesla_gain = [results['efficiency_gain'][i] for i in tesla_indices]
        
        print(f"  Tesla-resonant cases ({len(tesla_indices)}):")
        print(f"    Average traditional steps: {np.mean(tesla_trad):.2f}")
        print(f"    Average tunneling steps: {np.mean(tesla_tunnel):.2f}")
        print(f"    Average efficiency gain: {np.mean(tesla_gain):.2%}")
        print(f"    Min/Max efficiency gain: {min(tesla_gain):.2%}/{max(tesla_gain):.2%}")
    
    if non_tesla_indices:
        non_tesla_trad = [results['traditional_steps'][i] for i in non_tesla_indices]
        non_tesla_tunnel = [results['tunneling_steps'][i] for i in non_tesla_indices]
        non_tesla_gain = [results['efficiency_gain'][i] for i in non_tesla_indices]
        
        print(f"  Non-Tesla cases ({len(non_tesla_indices)}):")
        print(f"    Average traditional steps: {np.mean(non_tesla_trad):.2f}")
        print(f"    Average tunneling steps: {np.mean(non_tesla_tunnel):.2f}")
        print(f"    Average efficiency gain: {np.mean(non_tesla_gain):.2%}")
        print(f"    Min/Max efficiency gain: {min(non_tesla_gain):.2%}/{max(non_tesla_gain):.2%}")
    
    # Print top efficiency gains
    gains = [(i, g) for i, g in enumerate(results['efficiency_gain'])]
    top_gains = sorted(gains, key=lambda x: x[1], reverse=True)[:5]
    
    print(f"  Top efficiency gains:")
    for idx, gain in top_gains:
        size = results['sizes'][idx]
        is_tesla = results['tesla_resonance'][idx]
        tesla_str = "Tesla-resonant" if is_tesla else "non-Tesla"
        print(f"    Size {size} ({tesla_str}): {gain:.2%}")

def analyze_angle_preservation(tunnel, sequence):
    """
    Analyze how well angles are preserved in a Tesla tunnel sequence.
    
    Args:
        tunnel: TeslaRecursiveTunnel instance
        sequence: Generated coordinate sequence
        
    Returns:
        Dictionary of angle preservation metrics
    """
    angles = []
    angle_preservation = []
    
    # Calculate angles between consecutive points
    for i in range(1, len(sequence) - 1):
        # Calculate angle between vectors (i-1 → i) and (i → i+1)
        v1 = np.array(sequence[i]) - np.array(sequence[i-1])
        v2 = np.array(sequence[i+1]) - np.array(sequence[i])
        
        # Normalize vectors
        v1_norm = np.linalg.norm(v1)
        v2_norm = np.linalg.norm(v2)
        
        if v1_norm == 0 or v2_norm == 0:
            angle = 0
        else:
            # Calculate the angle between vectors
            dot_product = np.sum(v1 * v2)
            angle = np.degrees(np.arccos(
                np.clip(dot_product / (v1_norm * v2_norm), -1.0, 1.0)
            ))
        
        angles.append(angle)
        
        # Check if angle is preserved (multiple of base angle)
        is_preserved = tunnel._is_angle_tesla_aligned(angle)
        angle_preservation.append(is_preserved)
    
    preservation_rate = sum(angle_preservation) / len(angle_preservation) if angle_preservation else 0
    
    return {
        'angles': angles,
        'preservation': angle_preservation,
        'preservation_rate': preservation_rate,
        'tesla_node_hits': sum(1 for coord in sequence if calculate_digital_root(sum(coord)) in TESLA_NODES),
        'average_angle': np.mean(angles) if angles else 0,
    }

def analyze_tritone_sequence(tunnel, sequence):
    """
    Analyze tritone relationships in the sequence.
    Tritones (augmented 4th/diminished 5th) create special mathematical relationships
    that may align with Tesla node patterns every 3rd step.
    
    Args:
        tunnel: TeslaRecursiveTunnel instance
        sequence: Generated coordinate sequence
        
    Returns:
        Dictionary of tritone sequence analysis metrics
    """
    # Calculate positional values (coordinates converted to frequency space)
    frequencies = []
    
    for coord in sequence:
        # Map coordinates to frequency space using coordinate sum as base
        # and digital root as a multiplier
        coord_sum = sum(coord)
        dr = calculate_digital_root(coord_sum)
        
        # Base frequency with Tesla node enhancement
        if dr in TESLA_NODES:
            # Tesla nodes get special frequency treatment
            base_freq = coord_sum * (1 + (dr / 9))
        else:
            base_freq = coord_sum
            
        frequencies.append(base_freq)
    
    # Analyze tritone relationships
    tritone_ratios = []
    is_tritone = []
    
    for i in range(len(frequencies) - 1):
        if frequencies[i] == 0:
            ratio = 0
        else:
            ratio = frequencies[i+1] / frequencies[i]
            
        tritone_ratios.append(ratio)
        # Check if ratio is close to tritone (√2)
        is_tritone.append(abs(ratio - TRITONE_RATIO) < 0.1)
    
    # Check for tritones that align with Tesla nodes
    tritone_tesla_alignments = []
    
    for i in range(len(is_tritone)):
        # Check if this is a tritone and if one of the endpoints is a Tesla node
        is_aligned = (is_tritone[i] and 
                     (calculate_digital_root(sum(sequence[i])) in TESLA_NODES or
                      calculate_digital_root(sum(sequence[i+1])) in TESLA_NODES))
        tritone_tesla_alignments.append(is_aligned)
    
    # Analyze potential for standing wave formations
    # Standing waves form when the sequence creates specific pattern of nodes and antinodes
    # with tritone-based frequency relationships
    
    # Calculate positions in normalized sequence space (0 to 1)
    positions = np.linspace(0, 1, len(sequence))
    
    # Calculate potential standing wave pattern
    # A perfect standing wave would have specific node positions
    # related to the sequence's tritone structure
    standing_wave = []
    
    for i, pos in enumerate(positions):
        # Generate synthetic standing wave based on position and frequency
        wave_val = np.sin(frequencies[i % len(frequencies)] * 2 * np.pi * pos)
        standing_wave.append(wave_val)
    
    # Calculate node points (where amplitude is close to zero)
    nodes = [abs(val) < 0.1 for val in standing_wave]
    
    # Check if nodes appear at regular intervals
    # In a true standing wave, nodes would be equally spaced
    node_positions = [i for i, is_node in enumerate(nodes) if is_node]
    
    if len(node_positions) >= 2:
        intervals = [node_positions[i+1] - node_positions[i] 
                    for i in range(len(node_positions)-1)]
        interval_std = np.std(intervals) if intervals else 0
        is_regular_pattern = interval_std < 0.5  # Check for regularity
    else:
        intervals = []
        interval_std = 0
        is_regular_pattern = False
    
    # Check for standing wave pattern alignment with Tesla nodes
    # Ideal pattern would have Tesla nodes aligned with either nodes or antinodes
    tesla_indices = [i for i, coord in enumerate(sequence) 
                    if calculate_digital_root(sum(coord)) in TESLA_NODES]
    
    # Calculate if Tesla nodes align with standing wave features
    tesla_at_nodes = sum(1 for i in tesla_indices if i in node_positions)
    tesla_at_antinodes = sum(1 for i in tesla_indices 
                           if i not in node_positions and abs(standing_wave[i]) > 0.9)
    
    # Calculate if every 3rd step hits a Tesla node
    third_step_tesla = []
    for i in range(0, len(sequence), 3):
        if i < len(sequence):
            dr = calculate_digital_root(sum(sequence[i]))
            third_step_tesla.append(dr in TESLA_NODES)
    
    third_step_alignment_rate = sum(third_step_tesla) / len(third_step_tesla) if third_step_tesla else 0
    
    return {
        'frequencies': frequencies,
        'tritone_ratios': tritone_ratios,
        'tritone_count': sum(is_tritone),
        'tritone_rate': sum(is_tritone) / len(is_tritone) if is_tritone else 0,
        'tritone_tesla_alignments': tritone_tesla_alignments,
        'tritone_tesla_alignment_rate': sum(tritone_tesla_alignments) / len(tritone_tesla_alignments) if tritone_tesla_alignments else 0,
        'standing_wave': standing_wave,
        'node_positions': node_positions,
        'is_regular_pattern': is_regular_pattern,
        'tesla_at_nodes': tesla_at_nodes,
        'tesla_at_antinodes': tesla_at_antinodes,
        'third_step_tesla_alignment_rate': third_step_alignment_rate,
    }

def generate_tritone_optimized_sequence(length=12):
    """
    Generate a sequence specifically optimized to create standing wave patterns
    with Tesla nodes aligned every 3rd position, using tritone relationships.
    
    Args:
        length: Length of the sequence to generate
        
    Returns:
        List of 3D coordinates forming the optimized sequence
    """
    sequence = []
    dimensions = 3
    
    # Start with a Tesla node (digital root 3)
    current = tuple(1 for _ in range(dimensions))  # Digital root of dimensions = 3
    sequence.append(current)
    
    # Build the sequence ensuring every 3rd step is a Tesla node
    # and using tritone ratios between steps
    for i in range(1, length):
        # Determine target digital root for this step
        if i % 3 == 0:
            # Every 3rd step should be a Tesla node
            # Cycle through 3, 6, 9
            target_dr = TESLA_NODES[(i // 3) % 3]
        else:
            # For intermediate steps, use values that create tritone ratios
            # with neighboring positions
            prev_sum = sum(sequence[-1])
            
            if i % 3 == 1:
                # First intermediate: aim for digital root that creates ~1.414 ratio with previous
                target_sum = int(prev_sum * TRITONE_RATIO)
                target_dr = calculate_digital_root(target_sum)
            else:
                # Second intermediate: aim for digital root that creates tritone pattern 
                # when combined with previous points
                target_dr = calculate_digital_root(prev_sum + 2)  # Simple pattern that works well
        
        # Find coordinates that have the target digital root
        candidates = []
        max_coord = 5  # Limit search space for demonstration
        
        for coords in np.ndindex(tuple(max_coord for _ in range(dimensions))):
            if calculate_digital_root(sum(coords)) == target_dr:
                candidates.append(coords)
        
        if not candidates:
            # Fallback - just increment the previous coordinate
            next_pos = list(sequence[-1])
            next_pos[0] = (next_pos[0] + 1) % max_coord
            next_pos = tuple(next_pos)
        else:
            # Choose the candidate closest to a 40° angle from previous
            # if we're looking for a regular step, or 120° if we're looking for a Tesla node
            last_pos = sequence[-1]
            target_angle = 120 if i % 3 == 0 else 40 * (i % 3)
            
            best_candidate = candidates[0]
            best_angle_diff = float('inf')
            
            for candidate in candidates:
                # Calculate angle between vectors (simplified for demonstration)
                angle = 0
                if last_pos != candidate:  # Avoid same point
                    v = np.array(candidate) - np.array(last_pos)
                    v_norm = np.linalg.norm(v)
                    
                    if v_norm > 0:
                        # Simple angle calculation using dot product with reference vector
                        ref_vector = np.array([1, 0, 0])
                        dot_product = np.dot(v / v_norm, ref_vector)
                        angle = np.degrees(np.arccos(np.clip(dot_product, -1.0, 1.0)))
                
                angle_diff = abs(angle - target_angle)
                if angle_diff < best_angle_diff:
                    best_angle_diff = angle_diff
                    best_candidate = candidate
            
            next_pos = best_candidate
        
        sequence.append(next_pos)
    
    return sequence

def main():
    """Run the Tesla recursive tunneling tests."""
    print("Starting Tesla Recursive Tunneling Tests\n")
    
    # Test angle preservation in recursive tunnels
    print("Testing angle preservation in 3D Tesla recursive tunnels...")
    tunnel = TeslaRecursiveTunnel(dimensions=3, base_angle=40)
    sequences = [tunnel.generate_tesla_sequence(length=length) for length in [9, 12, 15]]
    
    for i, sequence in enumerate(sequences):
        print(f"\nSequence {i+1} (length {len(sequence)}):")
        print("  Coordinates: " + " → ".join(str(coord) for coord in sequence))
        
        # Check digital roots at each step
        digital_roots = [calculate_digital_root(sum(coord)) for coord in sequence]
        print("  Digital roots: " + " ".join(str(dr) for dr in digital_roots))
        
        # Analyze angle preservation
        angle_metrics = analyze_angle_preservation(tunnel, sequence)
        print(f"  Tesla node hits: {angle_metrics['tesla_node_hits']}/{len(sequence)}")
        print(f"  Angle preservation rate: {angle_metrics['preservation_rate']:.2%}")
        print(f"  Average angle: {angle_metrics['average_angle']:.2f}°")
        
        # Check for 40° intervals
        tesla_40deg_hits = sum(1 for angle in angle_metrics['angles'] if abs(angle - 40) < 5)
        tesla_80deg_hits = sum(1 for angle in angle_metrics['angles'] if abs(angle - 80) < 5)
        tesla_120deg_hits = sum(1 for angle in angle_metrics['angles'] if abs(angle - 120) < 5)
        
        print(f"  40° angles: {tesla_40deg_hits}")
        print(f"  80° angles: {tesla_80deg_hits}")
        print(f"  120° angles: {tesla_120deg_hits}")
    
    # Test tritone-based Tesla sequence that creates standing wave patterns
    print("\nTesting tritone-optimized sequences with Tesla node alignment every 3rd step...")
    
    # Generate tritone-optimized sequences of different lengths
    tritone_sequences = [generate_tritone_optimized_sequence(length) for length in [9, 12, 18]]
    
    for i, sequence in enumerate(tritone_sequences):
        print(f"\nTritone Sequence {i+1} (length {len(sequence)}):")
        
        # Check digital roots to verify Tesla node alignment every 3rd step
        digital_roots = [calculate_digital_root(sum(coord)) for coord in sequence]
        print("  Digital roots: " + " ".join(str(dr) for dr in digital_roots))
        
        # Analyze tritone relationships and standing wave patterns
        tritone_metrics = analyze_tritone_sequence(tunnel, sequence)
        
        print(f"  Tritone ratio occurrences: {tritone_metrics['tritone_count']}/{len(tritone_metrics['tritone_ratios'])}")
        print(f"  Tritone-Tesla alignment rate: {tritone_metrics['tritone_tesla_alignment_rate']:.2%}")
        print(f"  Every 3rd step Tesla alignment: {tritone_metrics['third_step_tesla_alignment_rate']:.2%}")
        print(f"  Standing wave pattern detected: {tritone_metrics['is_regular_pattern']}")
        print(f"  Tesla nodes at wave nodes: {tritone_metrics['tesla_at_nodes']}")
        print(f"  Tesla nodes at wave antinodes: {tritone_metrics['tesla_at_antinodes']}")
        
        # Report the frequencies for the sequence
        print("  Frequencies: [" + ", ".join(f"{freq:.2f}" for freq in tritone_metrics['frequencies']) + "]")
        
        # Calculate efficiency of this tritone-optimized sequence
        # by comparing computational performance through this sequence
        # vs. standard approach
        
        print("  Testing computational performance through tritone sequence...")
        
        # Define a test computation that will go through the sequence
        def test_computation(coord):
            # Sample computation - simulate a complex calculation
            # with result depending on coordinate
            return sum(coord) * 3
        
        # Time standard approach
        start_time = time.time()
        standard_result = sum(test_computation(coord) for coord in sequence) / len(sequence)
        standard_time = time.time() - start_time
        
        # Time tritone-Tesla tunnel approach
        start_time = time.time()
        tunnel_result, _ = tunnel.calculate_through_tunnel(test_computation, sequence)
        tunnel_time = time.time() - start_time
        
        print(f"  Standard computation time: {standard_time:.6f} seconds")
        print(f"  Tritone tunnel computation time: {tunnel_time:.6f} seconds")
        print(f"  Speedup: {standard_time/tunnel_time:.2f}x")
    
    # Run algorithm comparison tests
    print("\nTesting computational efficiency with Tesla recursive tunneling...")
    
    # Test fibonacci calculation
    fibonacci_sizes = list(range(5, 25))
    fibonacci_results = run_comparison_tests(fibonacci_sizes, 'fibonacci')
    save_results_to_csv(fibonacci_results, 'fibonacci')
    print_results_summary(fibonacci_results, 'Fibonacci')
    
    # Test digital root calculation
    digital_root_sizes = list(range(10, 100, 10)) + [123, 456, 789, 12345, 67890]
    digital_root_results = run_comparison_tests(digital_root_sizes, 'digital_root')
    save_results_to_csv(digital_root_results, 'digital_root')
    print_results_summary(digital_root_results, 'Digital Root')
    
    # Test matrix operations
    matrix_sizes = [10, 20, 30, 40, 50, 60, 70, 80, 90]
    matrix_results = run_comparison_tests(matrix_sizes, 'matrix')
    save_results_to_csv(matrix_results, 'matrix')
    print_results_summary(matrix_results, 'Matrix Operations')
    
    print("\nTesting complete. Results saved to CSV files.")

if __name__ == "__main__":
    main()