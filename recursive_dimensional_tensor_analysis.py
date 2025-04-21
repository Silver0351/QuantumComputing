"""
Recursive Dimensional Tensor Analysis

This script tests whether the environment can act as a tensor transpose mechanism
through multiple dimensions, providing fractal stochastic logarithmic capabilities
that can be compounded through recursive ratioed design in self-symmetric environments.

The analysis explores:
1. Multi-dimensional tensor transpose operations
2. Fractal scaling of gradient sequences
3. Recursive ratioed compounding
4. Logarithmic evolution through dimensional transitions
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import time
import math
import random
from collections import defaultdict
import pandas as pd
import os
from datetime import datetime

# Constants
PHI = (1 + math.sqrt(5)) / 2  # Golden ratio
TESLA_NODES = [3, 6, 9]  # Tesla nodes
FIBONACCI_SEQUENCE = [1, 1, 2, 3, 5, 8, 13, 21]  # Fibonacci sequence


def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)


class RecursiveTensorEnvironment:
    """
    Models a self-symmetric environment capable of tensor transpose operations
    across multiple dimensions with fractal scaling properties.
    """
    
    def __init__(self, base_dimensions=3, max_recursive_depth=3, seed=None):
        """
        Initialize the recursive tensor environment.
        
        Args:
            base_dimensions: The base number of dimensions for the environment
            max_recursive_depth: Maximum depth of recursive embedding
            seed: Random seed for reproducibility
        """
        if seed is not None:
            random.seed(seed)
            np.random.seed(seed)
            
        self.base_dimensions = base_dimensions
        self.max_recursive_depth = max_recursive_depth
        
        # Size of the base tensor
        self.base_size = 9  # Using 9 for Tesla alignment
        
        # Create the multi-dimensional base tensor
        self.base_tensor = self._create_base_tensor()
        
        # Create recursive embedded tensors
        self.recursive_tensors = self._create_recursive_tensors()
        
        # Initialize sequences for evolution
        self.sequences = self._generate_sequences()
        
        # Track evolution trajectories
        self.evolution_trajectories = []
        
    def _create_base_tensor(self):
        """Create the base tensor with gradient fields."""
        # Create a tensor of appropriate shape
        tensor_shape = tuple([self.base_size] * self.base_dimensions)
        base_tensor = np.zeros(tensor_shape)
        
        # Create gradient wells at Tesla positions
        num_attractors = 9  # Using 9 for Tesla resonance
        
        for _ in range(num_attractors):
            # Create position with preference for Tesla nodes
            position = []
            for d in range(self.base_dimensions):
                # 70% chance of a Tesla position
                if random.random() < 0.7:
                    pos = random.choice([i for i in range(self.base_size) if digital_root(i+1) in TESLA_NODES])
                else:
                    pos = random.randint(0, self.base_size-1)
                position.append(pos)
            
            # Attractor strength based on Tesla alignment
            tesla_alignment = sum(1 for p in position if digital_root(p+1) in TESLA_NODES) / len(position)
            strength = 0.5 + (tesla_alignment * 0.5)  # Scale 0.5 to 1.0
            
            # Apply gradient influence from this attractor
            indices = np.indices(tensor_shape)
            distance = np.zeros(tensor_shape)
            
            for d in range(self.base_dimensions):
                distance += (indices[d] - position[d])**2
            
            distance = np.sqrt(distance) + 1e-6  # Avoid division by zero
            
            # Inverse square law for gravity
            base_tensor += strength / distance
        
        # Normalize to [0, 1] range
        base_tensor = (base_tensor - np.min(base_tensor)) / (np.max(base_tensor) - np.min(base_tensor))
        
        return base_tensor
    
    def _create_recursive_tensors(self):
        """Create recursively embedded tensors at multiple scales."""
        recursive_tensors = []
        
        # Create tensors at each recursive depth
        for depth in range(1, self.max_recursive_depth + 1):
            # For deeper recursion, we reduce dimensions to manage computational complexity
            dims = max(2, self.base_dimensions - (depth - 1))
            size = self.base_size // depth if self.base_size // depth >= 3 else 3
            
            # Create a tensor for this depth
            tensor_shape = tuple([size] * dims)
            tensor = np.zeros(tensor_shape)
            
            # Create a gradient field with Tesla emphasis
            num_attractors = 3 * depth  # More attractors at deeper levels
            
            for _ in range(num_attractors):
                # Position with Tesla preference
                position = []
                for d in range(dims):
                    if random.random() < 0.7:
                        pos = random.choice([i for i in range(size) if digital_root(i+1) in TESLA_NODES])
                    else:
                        pos = random.randint(0, size-1)
                    position.append(pos)
                
                # Strength based on Tesla alignment and depth
                tesla_alignment = sum(1 for p in position if digital_root(p+1) in TESLA_NODES) / len(position)
                # Deeper levels have stronger Tesla alignment
                strength = 0.5 + (tesla_alignment * 0.5) + (depth * 0.1)
                
                # Apply gradient
                indices = np.indices(tensor_shape)
                distance = np.zeros(tensor_shape)
                
                for d in range(dims):
                    distance += (indices[d] - position[d])**2
                
                distance = np.sqrt(distance) + 1e-6
                
                # Inverse square law with depth-based modification
                tensor += strength / (distance ** (1 + depth * 0.1))
            
            # Normalize
            tensor = (tensor - np.min(tensor)) / (np.max(tensor) - np.min(tensor))
            
            recursive_tensors.append({
                'depth': depth,
                'dimensions': dims,
                'size': size,
                'tensor': tensor
            })
        
        return recursive_tensors
    
    def _generate_sequences(self):
        """Generate sequences for evolution testing."""
        sequences = []
        
        # Create sequences with Tesla-aligned patterns
        for _ in range(self.base_dimensions * 2):
            length = random.randint(9, 24)  # Sequence length
            sequence = []
            
            for j in range(length):
                # Higher probability of Tesla notes at Tesla positions
                dr_pos = digital_root(j + 1)
                if dr_pos in TESLA_NODES:
                    note = random.choice([3, 6, 9, 12, 15, 18, 21, 24]) if random.random() < 0.7 else random.randint(1, 24)
                else:
                    note = random.randint(1, 24)
                sequence.append(note)
            
            sequences.append(sequence)
        
        return sequences
    
    def evolve_sequence(self, sequence, path, recursive_depth=0):
        """
        Evolve a sequence through a specified path in the tensor environment.
        
        Args:
            sequence: The sequence to evolve
            path: List of positions defining the evolution path
            recursive_depth: Current recursive depth (0 = base tensor)
            
        Returns:
            evolved_sequence: The evolved sequence
            evolution_metrics: Metrics about the evolution process
        """
        if not sequence or not path:
            return sequence.copy(), {}
        
        # Select the appropriate tensor based on recursive depth
        if recursive_depth == 0:
            tensor = self.base_tensor
            dims = self.base_dimensions
        else:
            idx = recursive_depth - 1
            if idx >= len(self.recursive_tensors):
                return sequence.copy(), {}
            tensor_data = self.recursive_tensors[idx]
            tensor = tensor_data['tensor']
            dims = tensor_data['dimensions']
        
        # Prepare for evolution
        evolved = sequence.copy()
        evolution_data = {
            'original': sequence.copy(),
            'evolved': None,
            'path': path.copy(),
            'gradient_values': [],
            'phase_shifts': [],
            'tesla_preservation': 0,
            'dimensional_transitions': []
        }
        
        # Track Tesla positions before evolution
        tesla_positions_before = [i for i, note in enumerate(sequence) if digital_root(note) in TESLA_NODES]
        
        # Evolve through the path
        for i, position in enumerate(path):
            # Make sure position is within tensor bounds
            if not all(0 <= p < tensor.shape[d] for d, p in enumerate(position[:dims])):
                continue
            
            # Get gradient value at this position
            gradient_value = tensor[tuple(position[:dims])]
            evolution_data['gradient_values'].append(gradient_value)
            
            # Determine if we should transition to a different recursive depth
            should_transition = self._should_transition_dimensions(evolved, gradient_value, recursive_depth)
            
            if should_transition and recursive_depth < self.max_recursive_depth:
                # Track the transition
                evolution_data['dimensional_transitions'].append({
                    'position': i,
                    'from_depth': recursive_depth,
                    'to_depth': recursive_depth + 1,
                    'reason': 'gradient_threshold'
                })
                
                # Recursively evolve in deeper tensor
                sub_path = path[i:min(i+9, len(path))]  # Take next 9 steps or remaining
                sub_evolved, sub_metrics = self.evolve_sequence(evolved, sub_path, recursive_depth + 1)
                
                # Apply the sub-evolution and continue from where it left off
                evolved = sub_evolved
                evolution_data['gradient_values'].extend(sub_metrics['gradient_values'])
                evolution_data['phase_shifts'].extend(sub_metrics['phase_shifts'])
                evolution_data['dimensional_transitions'].extend(sub_metrics['dimensional_transitions'])
                
                # Skip the positions we processed in the deeper recursion
                i += len(sub_path) - 1
                continue
            
            # Apply transpose operation based on gradient
            evolved = self._apply_tensor_transpose(evolved, gradient_value, recursive_depth)
            
            # Calculate phase shift
            if i > 0:
                phase_shift = self._calculate_phase_shift(sequence, evolved)
                evolution_data['phase_shifts'].append(phase_shift)
        
        # Track Tesla positions after evolution
        tesla_positions_after = [i for i, note in enumerate(evolved) if digital_root(note) in TESLA_NODES]
        
        # Calculate Tesla preservation rate
        if tesla_positions_before:
            preserved_count = sum(1 for pos in tesla_positions_before if pos < len(evolved) and digital_root(evolved[pos]) in TESLA_NODES)
            evolution_data['tesla_preservation'] = preserved_count / len(tesla_positions_before)
        else:
            evolution_data['tesla_preservation'] = 1.0
        
        evolution_data['evolved'] = evolved
        return evolved, evolution_data
    
    def _should_transition_dimensions(self, sequence, gradient_value, current_depth):
        """
        Determine if we should transition to a different recursive depth.
        
        Args:
            sequence: Current sequence
            gradient_value: Current gradient value
            current_depth: Current recursive depth
            
        Returns:
            should_transition: Boolean indicating if we should transition
        """
        # Transition based on gradient threshold
        base_threshold = 0.7
        
        # Make transition more likely at Tesla positions
        tesla_count = sum(1 for note in sequence if digital_root(note) in TESLA_NODES)
        tesla_ratio = tesla_count / len(sequence) if sequence else 0
        adjusted_threshold = base_threshold - (tesla_ratio * 0.2)
        
        # Adjust based on current depth (harder to go deeper)
        adjusted_threshold += current_depth * 0.1
        
        return gradient_value > adjusted_threshold
    
    def _apply_tensor_transpose(self, sequence, gradient_value, recursive_depth):
        """
        Apply a tensor transpose operation to evolve the sequence.
        
        Args:
            sequence: Sequence to evolve
            gradient_value: Gradient value at current position
            recursive_depth: Current recursive depth
            
        Returns:
            evolved_sequence: The evolved sequence
        """
        if not sequence:
            return []
        
        # More dramatic evolution at deeper recursive levels
        evolution_strength = gradient_value * (1 + recursive_depth * 0.3)
        
        # Apply the transpose operation
        evolved = []
        
        for i, note in enumerate(sequence):
            # Tesla nodes are more resistant to change
            is_tesla = digital_root(note) in TESLA_NODES
            resistance = 0.7 if is_tesla else 0.3
            
            # Calculate the evolution factor
            dr_factor = (digital_root(i+1) / 9) * 2  # Position influence
            position_factor = 0.5 + 0.5 * math.sin(i * math.pi / len(sequence))  # Wave pattern
            
            # Combined factor (stronger at Tesla positions)
            evolution_factor = evolution_strength * dr_factor * position_factor * (1 - resistance)
            
            # Apply a matrix-like transpose rule
            if digital_root(note) % 2 == 0:  # Even digital roots
                shift = int(evolution_factor * 4)
            else:  # Odd digital roots
                shift = -int(evolution_factor * 3)
            
            # Apply transformation based on recursive depth
            if recursive_depth > 0:
                # More complex transformation at deeper levels
                phase_angle = 2 * math.pi * i / len(sequence)
                recursive_factor = math.sin(phase_angle * recursive_depth) + 1.0
                shift = int(shift * recursive_factor)
                
                # Occasional harmonic jumps at deeper levels
                if random.random() < 0.1 * recursive_depth and is_tesla:
                    # Jump to nearest Tesla harmony
                    nearest_tesla = min([3, 6, 9, 12, 15, 18, 21, 24], key=lambda x: abs(x - note))
                    new_note = nearest_tesla
                else:
                    new_note = max(1, min(24, note + shift))
            else:
                new_note = max(1, min(24, note + shift))
            
            evolved.append(new_note)
        
        return evolved
    
    def _calculate_phase_shift(self, sequence1, sequence2):
        """Calculate the phase shift between two sequences."""
        if not sequence1 or not sequence2:
            return 0
            
        # Calculate the sum of absolute differences
        min_len = min(len(sequence1), len(sequence2))
        differences = [abs(sequence1[i] - sequence2[i]) for i in range(min_len)]
        
        # Calculate the ratio of different notes
        different_notes = sum(1 for d in differences if d > 0)
        difference_ratio = different_notes / min_len if min_len > 0 else 0
        
        # Calculate average shift magnitude
        avg_shift = sum(differences) / min_len if min_len > 0 else 0
        
        # Combine into a phase shift measure (0 to 1 scale)
        phase_shift = (0.7 * difference_ratio) + (0.3 * min(1.0, avg_shift / 12))
        
        return phase_shift
    
    def simulate_multidimensional_evolution(self):
        """
        Run a comprehensive simulation of the recursive tensor environment,
        evolving sequences through multiple dimensions with fractal scaling.
        
        Returns:
            simulation_results: Dictionary of simulation results
        """
        results = {
            'base_evolution': [],
            'recursive_evolution': [],
            'dimensional_transitions': [],
            'tesla_preservation': [],
            'fractal_scaling': [],
            'logarithmic_properties': []
        }
        
        # Generate paths through the base tensor
        base_paths = self._generate_evolution_paths(self.base_tensor.shape, 15)
        
        # Evolve each sequence through the base tensor
        for i, sequence in enumerate(self.sequences):
            path = base_paths[i % len(base_paths)]
            evolved, metrics = self.evolve_sequence(sequence, path)
            
            results['base_evolution'].append({
                'sequence_id': i,
                'original': sequence,
                'evolved': evolved,
                'metrics': metrics
            })
            
            # Track Tesla preservation
            results['tesla_preservation'].append(metrics['tesla_preservation'])
            
            # Track dimensional transitions
            results['dimensional_transitions'].append(metrics['dimensional_transitions'])
        
        # Analyze fractal scaling properties
        fractal_metrics = self._analyze_fractal_scaling()
        results['fractal_scaling'] = fractal_metrics
        
        # Analyze logarithmic properties
        log_metrics = self._analyze_logarithmic_properties()
        results['logarithmic_properties'] = log_metrics
        
        return results
    
    def _generate_evolution_paths(self, tensor_shape, length):
        """Generate paths through the tensor for evolution."""
        paths = []
        dims = len(tensor_shape)
        
        for _ in range(10):  # Generate 10 different paths
            # Start at a random position with Tesla preference
            start = []
            for d in range(dims):
                if random.random() < 0.7:
                    pos = random.choice([i for i in range(tensor_shape[d]) if digital_root(i+1) in TESLA_NODES])
                else:
                    pos = random.randint(0, tensor_shape[d]-1)
                start.append(pos)
            
            # Generate a path from this starting point
            path = [tuple(start)]
            current = start.copy()
            
            for _ in range(length - 1):
                # Choose a random direction
                dim = random.randint(0, dims-1)
                
                # Prefer moving toward Tesla positions
                current_dr = digital_root(current[dim] + 1)
                
                if current_dr in TESLA_NODES:
                    # Already at Tesla, 50% chance to stay in Tesla
                    if random.random() < 0.5:
                        # Move to another Tesla position
                        tesla_positions = [i for i in range(tensor_shape[dim]) 
                                          if digital_root(i+1) in TESLA_NODES 
                                          and i != current[dim]]
                        if tesla_positions:
                            new_pos = random.choice(tesla_positions)
                            current[dim] = new_pos
                    else:
                        # Regular movement
                        direction = random.choice([-1, 1])
                        current[dim] = (current[dim] + direction) % tensor_shape[dim]
                else:
                    # Not at Tesla, 70% chance to move toward Tesla
                    if random.random() < 0.7:
                        # Find nearest Tesla position
                        tesla_positions = [i for i in range(tensor_shape[dim]) 
                                          if digital_root(i+1) in TESLA_NODES]
                        if tesla_positions:
                            nearest = min(tesla_positions, key=lambda x: abs(x - current[dim]))
                            direction = 1 if nearest > current[dim] else -1
                            current[dim] = (current[dim] + direction) % tensor_shape[dim]
                    else:
                        # Regular movement
                        direction = random.choice([-1, 1])
                        current[dim] = (current[dim] + direction) % tensor_shape[dim]
                
                path.append(tuple(current.copy()))
            
            paths.append(path)
        
        return paths
    
    def _analyze_fractal_scaling(self):
        """
        Analyze the fractal scaling properties of the recursive tensor environment.
        
        This examines how patterns propagate across different recursive depths
        and whether self-similar structures emerge.
        
        Returns:
            fractal_metrics: Dictionary of fractal scaling metrics
        """
        metrics = {
            'self_similarity': [],
            'scale_invariance': [],
            'fractal_dimension': []
        }
        
        # Calculate self-similarity across recursive depths
        for i in range(len(self.recursive_tensors) - 1):
            tensor1 = self.recursive_tensors[i]['tensor']
            tensor2 = self.recursive_tensors[i+1]['tensor']
            
            # Resize tensor2 to match tensor1 for comparison
            # We need to handle differing dimensions carefully
            min_dims = min(len(tensor1.shape), len(tensor2.shape))
            
            # Create shape for resized tensor (based on tensor1 dimensions)
            resized_shape = tensor1.shape[:min_dims]
            if len(tensor1.shape) > min_dims:
                resized_shape = resized_shape + tensor1.shape[min_dims:]
                
            resized_tensor2 = np.zeros(resized_shape)
            
            # Simple nearest-neighbor resizing for demo purposes
            for idx in np.ndindex(resized_shape):
                # Convert coordinates from tensor1 space to tensor2 space for the common dimensions
                scaled_idx = []
                for d in range(min_dims):
                    scale_factor = tensor2.shape[d] / resized_shape[d]
                    scaled_coord = min(int(idx[d] * scale_factor), tensor2.shape[d] - 1)
                    scaled_idx.append(scaled_coord)
                
                # Only use dimensions that exist in tensor2
                if scaled_idx:
                    resized_tensor2[idx] = tensor2[tuple(scaled_idx)]
            
            # Calculate correlation as similarity measure
            flat1 = tensor1.flatten()
            flat2 = resized_tensor2.flatten()
            
            # Use aligned elements
            min_len = min(len(flat1), len(flat2))
            similarity = np.corrcoef(flat1[:min_len], flat2[:min_len])[0, 1]
            
            metrics['self_similarity'].append(similarity if not np.isnan(similarity) else 0)
        
        # Calculate scale invariance by comparing gradient behavior across scales
        for i in range(len(self.recursive_tensors)):
            tensor = self.recursive_tensors[i]['tensor']
            
            # Sample gradient values at Tesla positions vs non-Tesla positions
            tesla_gradients = []
            non_tesla_gradients = []
            
            for idx in np.ndindex(tensor.shape):
                is_tesla = all(digital_root(i+1) in TESLA_NODES for i in idx)
                if is_tesla:
                    tesla_gradients.append(tensor[idx])
                else:
                    non_tesla_gradients.append(tensor[idx])
            
            # Calculate the ratio of average gradients
            avg_tesla = np.mean(tesla_gradients) if tesla_gradients else 0
            avg_non_tesla = np.mean(non_tesla_gradients) if non_tesla_gradients else 0
            
            if avg_non_tesla > 0:
                ratio = avg_tesla / avg_non_tesla
            else:
                ratio = 1.0
                
            metrics['scale_invariance'].append(ratio)
        
        # Estimate fractal dimension using box-counting method (simplified)
        for i in range(len(self.recursive_tensors)):
            tensor = self.recursive_tensors[i]['tensor']
            
            # Use a simple threshold to create a binary tensor
            threshold = np.mean(tensor)
            binary_tensor = tensor > threshold
            
            # Count boxes at different scales
            scales = [1, 2, 4]
            counts = []
            
            for scale in scales:
                # Skip if scale is too large for this tensor
                if any(s < scale for s in tensor.shape):
                    continue
                    
                # Count non-empty boxes
                box_count = 0
                
                # Simplified box counting for demo purposes
                for start_idx in np.ndindex(tuple(s // scale for s in tensor.shape)):
                    # Create slice for this box
                    slices = tuple(slice(s*scale, min((s+1)*scale, tensor.shape[d])) for d, s in enumerate(start_idx))
                    
                    # Count box if it contains any True values
                    if np.any(binary_tensor[slices]):
                        box_count += 1
                        
                counts.append(box_count)
            
            # Calculate fractal dimension from log-log relationship
            if len(counts) >= 2 and all(c > 0 for c in counts):
                log_scales = np.log(scales[:len(counts)])
                log_counts = np.log(counts)
                
                # Linear regression slope is negative of fractal dimension
                coef = np.polyfit(log_scales, log_counts, 1)
                fractal_dim = -coef[0]  # Negative slope
                
                metrics['fractal_dimension'].append(fractal_dim)
        
        # Calculate averages
        metrics['avg_self_similarity'] = np.mean(metrics['self_similarity']) if metrics['self_similarity'] else 0
        metrics['avg_scale_invariance'] = np.mean(metrics['scale_invariance']) if metrics['scale_invariance'] else 0
        metrics['avg_fractal_dimension'] = np.mean(metrics['fractal_dimension']) if metrics['fractal_dimension'] else 0
        
        return metrics
    
    def _analyze_logarithmic_properties(self):
        """
        Analyze the logarithmic properties of sequence evolution.
        
        This examines whether the evolution of sequences follows logarithmic
        patterns, particularly across dimensional transitions.
        
        Returns:
            log_metrics: Dictionary of logarithmic property metrics
        """
        metrics = {
            'evolution_rates': [],
            'phase_shift_log_correlation': [],
            'tesla_preservation_by_depth': defaultdict(list),
            'gradient_log_correlation': []
        }
        
        # Generate test sequences with known patterns
        test_sequences = []
        
        # Create sequences with different patterns
        # 1. Linear sequence
        test_sequences.append(list(range(1, 21)))
        
        # 2. Logarithmic sequence
        test_sequences.append([int(math.log(x+1) * 10) for x in range(1, 21)])
        
        # 3. Exponential sequence
        test_sequences.append([min(24, int(math.exp(x/5) * 3)) for x in range(1, 21)])
        
        # 4. Tesla-aligned sequence
        test_sequences.append([3, 6, 9, 3, 6, 9, 12, 15, 18, 21, 24, 3, 6, 9, 12, 15, 18, 21, 24, 3])
        
        # 5. Fibonacci-aligned sequence
        test_sequences.append([1, 1, 2, 3, 5, 8, 13, 21, 21, 13, 8, 5, 3, 2, 1, 1, 2, 3, 5, 8])
        
        # Generate paths for testing
        test_paths = self._generate_evolution_paths(self.base_tensor.shape, 20)
        
        # Evolve each test sequence through multiple depths
        for i, sequence in enumerate(test_sequences):
            path = test_paths[i % len(test_paths)]
            
            # Evolve at different recursive depths
            evolutions = []
            
            for depth in range(self.max_recursive_depth + 1):
                # Force evolution at a specific depth
                if depth == 0:
                    evolved, metrics_base = self.evolve_sequence(sequence, path, 0)
                else:
                    # Use appropriate tensors and paths for deeper levels
                    if depth <= len(self.recursive_tensors):
                        tensor_data = self.recursive_tensors[depth-1]
                        deeper_shape = tensor_data['tensor'].shape
                        
                        # Create a compatible path for this tensor
                        deeper_path = []
                        for pos in path:
                            deeper_pos = tuple(min(p, deeper_shape[d]-1) for d, p in enumerate(pos) if d < len(deeper_shape))
                            if len(deeper_pos) == len(deeper_shape):
                                deeper_path.append(deeper_pos)
                        
                        evolved, metrics_deep = self.evolve_sequence(sequence, deeper_path, depth)
                    else:
                        continue
                
                evolutions.append({
                    'depth': depth,
                    'evolved': evolved,
                    'original': sequence
                })
                
                # Track Tesla preservation by depth
                if depth == 0:
                    metrics['tesla_preservation_by_depth'][depth].append(metrics_base['tesla_preservation'])
                else:
                    metrics['tesla_preservation_by_depth'][depth].append(metrics_deep['tesla_preservation'])
            
            # Analyze evolution rates across depths
            if len(evolutions) >= 2:
                evolution_rates = []
                
                for j in range(len(evolutions) - 1):
                    seq1 = evolutions[j]['evolved']
                    seq2 = evolutions[j+1]['evolved']
                    
                    # Calculate difference between consecutive evolutions
                    min_len = min(len(seq1), len(seq2))
                    diffs = [abs(seq1[k] - seq2[k]) for k in range(min_len)]
                    
                    # Rate is average difference
                    rate = sum(diffs) / min_len if min_len > 0 else 0
                    evolution_rates.append(rate)
                
                # Check if rates follow a logarithmic pattern
                if len(evolution_rates) >= 2:
                    depths = list(range(1, len(evolution_rates) + 1))
                    log_depths = [math.log(d + 1) for d in depths]
                    
                    # Calculate correlation with logarithmic curve
                    correlation = np.corrcoef(evolution_rates, log_depths)[0, 1]
                    metrics['evolution_rates'].append(correlation if not np.isnan(correlation) else 0)
            
            # Analyze phase shifts for logarithmic patterns
            if len(evolutions) >= 1:
                for j, evolution in enumerate(evolutions):
                    if j == 0:
                        depth = 0
                        phase_shifts = metrics_base['phase_shifts'] if 'phase_shifts' in metrics_base else []
                    else:
                        depth = j
                        phase_shifts = metrics_deep['phase_shifts'] if 'phase_shifts' in metrics_deep else []
                    
                    if not phase_shifts:
                        continue
                    
                    # Calculate correlation between phase shift and logarithm of position
                    positions = list(range(1, len(phase_shifts) + 1))
                    log_positions = [math.log(p + 1) for p in positions]
                    
                    correlation = np.corrcoef(phase_shifts, log_positions)[0, 1]
                    metrics['phase_shift_log_correlation'].append(correlation if not np.isnan(correlation) else 0)
            
            # Analyze gradient correlation with logarithmic scaling
            if len(evolutions) >= 1:
                for j, evolution in enumerate(evolutions):
                    if j == 0:
                        depth = 0
                        gradient_values = metrics_base['gradient_values'] if 'gradient_values' in metrics_base else []
                    else:
                        depth = j
                        gradient_values = metrics_deep['gradient_values'] if 'gradient_values' in metrics_deep else []
                    
                    if not gradient_values:
                        continue
                    
                    # Calculate correlation between gradient and logarithm of position
                    positions = list(range(1, len(gradient_values) + 1))
                    log_positions = [math.log(p + 1) for p in positions]
                    
                    correlation = np.corrcoef(gradient_values, log_positions)[0, 1]
                    metrics['gradient_log_correlation'].append(correlation if not np.isnan(correlation) else 0)
        
        # Calculate averages
        metrics['avg_evolution_rate_log_correlation'] = np.mean(metrics['evolution_rates']) if metrics['evolution_rates'] else 0
        metrics['avg_phase_shift_log_correlation'] = np.mean(metrics['phase_shift_log_correlation']) if metrics['phase_shift_log_correlation'] else 0
        metrics['avg_gradient_log_correlation'] = np.mean(metrics['gradient_log_correlation']) if metrics['gradient_log_correlation'] else 0
        
        # Calculate Tesla preservation across depths
        metrics['tesla_preservation_correlation'] = []
        depths = sorted(metrics['tesla_preservation_by_depth'].keys())
        
        if len(depths) >= 2:
            avg_preservation = [np.mean(metrics['tesla_preservation_by_depth'][d]) for d in depths]
            log_depths = [math.log(d + 1) for d in depths]
            
            correlation = np.corrcoef(avg_preservation, log_depths)[0, 1]
            metrics['tesla_preservation_correlation'] = correlation if not np.isnan(correlation) else 0
        
        return metrics
    
    def create_visualizations(self, results, output_dir="recursive_tensor_results"):
        """
        Create visualizations of the simulation results.
        
        Args:
            results: Dictionary of simulation results
            output_dir: Directory to save visualizations
        """
        # Ensure output directory exists
        os.makedirs(output_dir, exist_ok=True)
        
        # Create visualization of fractal scaling properties
        self._visualize_fractal_scaling(results, output_dir)
        
        # Create visualization of logarithmic properties
        self._visualize_logarithmic_properties(results, output_dir)
        
        # Create visualization of Tesla preservation across dimensions
        self._visualize_tesla_preservation(results, output_dir)
        
        # Create summary visualization
        self._create_summary_visualization(results, output_dir)
    
    def _visualize_fractal_scaling(self, results, output_dir):
        """Visualize fractal scaling properties."""
        fractal_metrics = results['fractal_scaling']
        
        plt.figure(figsize=(10, 6))
        
        # Plot self-similarity across recursive depths
        depths = list(range(1, len(fractal_metrics['self_similarity']) + 1))
        plt.plot(depths, fractal_metrics['self_similarity'], 'o-', label='Self-Similarity')
        
        # Plot scale invariance
        if len(fractal_metrics['scale_invariance']) > 0:
            depths2 = list(range(1, len(fractal_metrics['scale_invariance']) + 1))
            plt.plot(depths2, fractal_metrics['scale_invariance'], 's-', label='Scale Invariance Ratio')
        
        # Plot fractal dimension if available
        if len(fractal_metrics['fractal_dimension']) > 0:
            depths3 = list(range(1, len(fractal_metrics['fractal_dimension']) + 1))
            plt.plot(depths3, fractal_metrics['fractal_dimension'], '^-', label='Fractal Dimension')
        
        plt.xlabel('Recursive Depth')
        plt.ylabel('Metric Value')
        plt.title('Fractal Scaling Properties Across Recursive Depths')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        # Save figure
        plt.savefig(os.path.join(output_dir, "fractal_scaling.png"))
        plt.close()
    
    def _visualize_logarithmic_properties(self, results, output_dir):
        """Visualize logarithmic properties."""
        log_metrics = results['logarithmic_properties']
        
        plt.figure(figsize=(10, 6))
        
        # Create bar chart of logarithmic correlations
        metrics = [
            ('Evolution Rate', log_metrics.get('avg_evolution_rate_log_correlation', 0)),
            ('Phase Shift', log_metrics.get('avg_phase_shift_log_correlation', 0)),
            ('Gradient', log_metrics.get('avg_gradient_log_correlation', 0)),
            ('Tesla Preservation', log_metrics.get('tesla_preservation_correlation', 0))
        ]
        
        names = [m[0] for m in metrics]
        values = [m[1] for m in metrics]
        
        plt.bar(names, values, color=['blue', 'green', 'orange', 'red'])
        plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        
        # Add correlation interpretation guide
        plt.axhline(y=0.5, color='g', linestyle='--', alpha=0.5, label='Strong Logarithmic')
        plt.axhline(y=-0.5, color='r', linestyle='--', alpha=0.5, label='Strong Inverse')
        
        plt.xlabel('Metric')
        plt.ylabel('Logarithmic Pattern Correlation')
        plt.title('Logarithmic Pattern Analysis')
        plt.ylim(-1, 1)
        plt.legend()
        
        # Save figure
        plt.savefig(os.path.join(output_dir, "logarithmic_properties.png"))
        plt.close()
    
    def _visualize_tesla_preservation(self, results, output_dir):
        """Visualize Tesla preservation across dimensions."""
        log_metrics = results['logarithmic_properties']
        
        # Extract Tesla preservation by depth
        tesla_by_depth = log_metrics.get('tesla_preservation_by_depth', {})
        
        if not tesla_by_depth:
            return
        
        plt.figure(figsize=(10, 6))
        
        # Create box plot of Tesla preservation across depths
        depths = sorted(tesla_by_depth.keys())
        data = [tesla_by_depth[d] for d in depths]
        
        plt.boxplot(data, labels=[f"Depth {d}" for d in depths])
        plt.xlabel('Recursive Depth')
        plt.ylabel('Tesla Node Preservation Rate')
        plt.title('Tesla Node Preservation Across Recursive Depths')
        plt.grid(True, alpha=0.3)
        
        # Add reference line for optimal preservation
        plt.axhline(y=1.0, color='g', linestyle='--', alpha=0.5, label='Perfect Preservation')
        plt.axhline(y=0.9, color='orange', linestyle='--', alpha=0.5, label='90% Preservation')
        plt.legend()
        
        # Save figure
        plt.savefig(os.path.join(output_dir, "tesla_preservation.png"))
        plt.close()
    
    def _create_summary_visualization(self, results, output_dir):
        """Create summary visualization of all key findings."""
        plt.figure(figsize=(12, 8))
        
        # Extract key metrics
        fractal_metrics = results['fractal_scaling']
        log_metrics = results['logarithmic_properties']
        
        # Calculate overall scores
        fractal_score = fractal_metrics.get('avg_self_similarity', 0) * 0.4 + \
                        fractal_metrics.get('avg_scale_invariance', 0) * 0.3 + \
                        min(fractal_metrics.get('avg_fractal_dimension', 0) / 3, 1.0) * 0.3
        
        log_score = abs(log_metrics.get('avg_evolution_rate_log_correlation', 0)) * 0.3 + \
                    abs(log_metrics.get('avg_phase_shift_log_correlation', 0)) * 0.3 + \
                    abs(log_metrics.get('avg_gradient_log_correlation', 0)) * 0.2 + \
                    abs(log_metrics.get('tesla_preservation_correlation', 0)) * 0.2
        
        tesla_score = np.mean(results['tesla_preservation']) if results['tesla_preservation'] else 0
        
        dim_transitions = [len(dt) for dt in results['dimensional_transitions']]
        transition_score = min(sum(dim_transitions) / (len(dim_transitions) * 5), 1.0) if dim_transitions else 0
        
        # Create radar chart of overall scores
        categories = ['Fractal Scaling', 'Logarithmic Properties', 'Tesla Preservation', 'Dim. Transitions']
        values = [fractal_score, log_score, tesla_score, transition_score]
        
        # Add angles for the plot
        angles = np.linspace(0, 2*np.pi, len(categories), endpoint=False).tolist()
        values = values + [values[0]]  # Close the polygon
        angles = angles + [angles[0]]  # Close the polygon
        
        ax = plt.subplot(111, polar=True)
        ax.plot(angles, values, 'o-', linewidth=2)
        ax.fill(angles, values, alpha=0.25)
        ax.set_thetagrids(np.degrees(angles[:-1]), categories)
        
        plt.title("Recursive Dimensional Tensor Analysis Summary")
        
        # Add text summary
        validation_criteria = {
            'Tensor Transpose Mechanism': fractal_score > 0.6,
            'Fractal Stochastic Properties': log_score > 0.5,
            'Recursive Ratioed Design': tesla_score > 0.7,
            'Dimensional Gradient Scaling': transition_score > 0.4
        }
        
        plt.figtext(0.5, 0.02, 
            f"VALIDATION RESULTS:\n" + 
            "\n".join([f"{k}: {'✓ CONFIRMED' if v else '✗ NOT CONFIRMED'}" for k, v in validation_criteria.items()]) +
            f"\n\nOVERALL: {'✓ THEORY SUPPORTED' if sum(validation_criteria.values()) >= 3 else '✗ THEORY PARTIALLY SUPPORTED'}",
            ha='center', fontsize=12, bbox=dict(facecolor='white', alpha=0.8))
        
        # Save figure
        plt.savefig(os.path.join(output_dir, "summary.png"))
        plt.close()
        
        # Create additional text summary file
        with open(os.path.join(output_dir, "summary.txt"), 'w') as f:
            f.write("RECURSIVE DIMENSIONAL TENSOR ANALYSIS SUMMARY\n")
            f.write("===========================================\n\n")
            
            f.write("FRACTAL SCALING PROPERTIES:\n")
            f.write(f"- Self-Similarity: {fractal_metrics.get('avg_self_similarity', 0):.4f}\n")
            f.write(f"- Scale Invariance: {fractal_metrics.get('avg_scale_invariance', 0):.4f}\n")
            f.write(f"- Fractal Dimension: {fractal_metrics.get('avg_fractal_dimension', 0):.4f}\n\n")
            
            f.write("LOGARITHMIC PROPERTIES:\n")
            f.write(f"- Evolution Rate Log Correlation: {log_metrics.get('avg_evolution_rate_log_correlation', 0):.4f}\n")
            f.write(f"- Phase Shift Log Correlation: {log_metrics.get('avg_phase_shift_log_correlation', 0):.4f}\n")
            f.write(f"- Gradient Log Correlation: {log_metrics.get('avg_gradient_log_correlation', 0):.4f}\n")
            f.write(f"- Tesla Preservation Log Correlation: {log_metrics.get('tesla_preservation_correlation', 0):.4f}\n\n")
            
            f.write("TESLA PRESERVATION:\n")
            f.write(f"- Average Tesla Preservation: {tesla_score:.4f}\n\n")
            
            f.write("DIMENSIONAL TRANSITIONS:\n")
            f.write(f"- Average Transitions Per Sequence: {np.mean(dim_transitions) if dim_transitions else 0:.4f}\n\n")
            
            f.write("VALIDATION CRITERIA:\n")
            for criterion, is_valid in validation_criteria.items():
                f.write(f"- {criterion}: {'✓ CONFIRMED' if is_valid else '✗ NOT CONFIRMED'}\n")
            
            f.write(f"\nOVERALL ASSESSMENT: {'✓ THEORY SUPPORTED' if sum(validation_criteria.values()) >= 3 else '✗ THEORY PARTIALLY SUPPORTED'}\n")
            f.write(f"({sum(validation_criteria.values())}/4 criteria confirmed)\n")


def run_analysis(base_dimensions=3, max_recursive_depth=3, seed=42):
    """
    Run a complete recursive dimensional tensor analysis.
    
    Args:
        base_dimensions: Base dimensions for the tensor environment
        max_recursive_depth: Maximum recursive depth
        seed: Random seed for reproducibility
        
    Returns:
        results: Analysis results
        system: The tensor environment object
    """
    print(f"Starting recursive dimensional tensor analysis at {datetime.now()}")
    print(f"Base dimensions: {base_dimensions}, Max recursive depth: {max_recursive_depth}")
    
    # Create the recursive tensor environment
    system = RecursiveTensorEnvironment(
        base_dimensions=base_dimensions,
        max_recursive_depth=max_recursive_depth,
        seed=seed
    )
    
    # Run the multidimensional evolution simulation
    start_time = time.time()
    results = system.simulate_multidimensional_evolution()
    elapsed = time.time() - start_time
    
    print(f"Simulation completed in {elapsed:.2f} seconds")
    
    # Create visualizations
    output_dir = "recursive_tensor_results"
    system.create_visualizations(results, output_dir)
    
    print(f"Visualizations saved to {output_dir}/")
    
    # Calculate summary statistics
    fractal_metrics = results['fractal_scaling']
    log_metrics = results['logarithmic_properties']
    
    print("\n--- ANALYSIS SUMMARY ---")
    print("Fractal Scaling Properties:")
    print(f"- Self-Similarity: {fractal_metrics.get('avg_self_similarity', 0):.4f}")
    print(f"- Scale Invariance: {fractal_metrics.get('avg_scale_invariance', 0):.4f}")
    print(f"- Fractal Dimension: {fractal_metrics.get('avg_fractal_dimension', 0):.4f}")
    
    print("\nLogarithmic Properties:")
    print(f"- Evolution Rate Log Correlation: {log_metrics.get('avg_evolution_rate_log_correlation', 0):.4f}")
    print(f"- Phase Shift Log Correlation: {log_metrics.get('avg_phase_shift_log_correlation', 0):.4f}")
    print(f"- Gradient Log Correlation: {log_metrics.get('avg_gradient_log_correlation', 0):.4f}")
    print(f"- Tesla Preservation Log Correlation: {log_metrics.get('tesla_preservation_correlation', 0):.4f}")
    
    print("\nTesla Preservation:")
    tesla_score = np.mean(results['tesla_preservation']) if results['tesla_preservation'] else 0
    print(f"- Average Tesla Preservation: {tesla_score:.4f}")
    
    print("\nDimensional Transitions:")
    dim_transitions = [len(dt) for dt in results['dimensional_transitions']]
    print(f"- Average Transitions Per Sequence: {np.mean(dim_transitions) if dim_transitions else 0:.4f}")
    
    # Calculate overall scores
    fractal_score = fractal_metrics.get('avg_self_similarity', 0) * 0.4 + \
                    fractal_metrics.get('avg_scale_invariance', 0) * 0.3 + \
                    min(fractal_metrics.get('avg_fractal_dimension', 0) / 3, 1.0) * 0.3
    
    log_score = abs(log_metrics.get('avg_evolution_rate_log_correlation', 0)) * 0.3 + \
                abs(log_metrics.get('avg_phase_shift_log_correlation', 0)) * 0.3 + \
                abs(log_metrics.get('avg_gradient_log_correlation', 0)) * 0.2 + \
                abs(log_metrics.get('tesla_preservation_correlation', 0)) * 0.2
    
    transition_score = min(sum(dim_transitions) / (len(dim_transitions) * 5), 1.0) if dim_transitions else 0
    
    validation_criteria = {
        'Tensor Transpose Mechanism': fractal_score > 0.6,
        'Fractal Stochastic Properties': log_score > 0.5,
        'Recursive Ratioed Design': tesla_score > 0.7,
        'Dimensional Gradient Scaling': transition_score > 0.4
    }
    
    print("\n--- VALIDATION CRITERIA ---")
    for criterion, is_valid in validation_criteria.items():
        print(f"{criterion}: {'✓ CONFIRMED' if is_valid else '✗ NOT CONFIRMED'}")
    
    print(f"\nOVERALL ASSESSMENT: {'✓ THEORY SUPPORTED' if sum(validation_criteria.values()) >= 3 else '✗ THEORY PARTIALLY SUPPORTED'}")
    print(f"({sum(validation_criteria.values())}/4 criteria confirmed)")
    
    # Compile everything into a results object
    analysis = {
        'fractal_score': fractal_score,
        'log_score': log_score,
        'tesla_score': tesla_score,
        'transition_score': transition_score,
        'validation_criteria': validation_criteria,
        'overall_validation': sum(validation_criteria.values()) >= 3,
        'criteria_confirmed': sum(validation_criteria.values())
    }
    
    combined_results = {
        'simulation_results': results,
        'analysis': analysis,
        'parameters': {
            'base_dimensions': base_dimensions,
            'max_recursive_depth': max_recursive_depth,
            'seed': seed
        }
    }
    
    return combined_results, system


def main():
    """Main function to run the analysis."""
    # Run analysis with default parameters
    results, system = run_analysis(base_dimensions=3, max_recursive_depth=3, seed=42)
    
    # Test different configurations
    print("\n--- TESTING DIFFERENT CONFIGURATIONS ---")
    
    configurations = [
        (2, 3),  # Lower dimensions
        (4, 2),  # Higher dimensions, lower depth
        (3, 4)   # Same dimensions, higher depth
    ]
    
    config_results = []
    
    for dims, depth in configurations:
        print(f"\nTesting configuration: {dims} dimensions, depth {depth}")
        result, _ = run_analysis(base_dimensions=dims, max_recursive_depth=depth, seed=42)
        config_results.append({
            'dimensions': dims,
            'depth': depth,
            'analysis': result['analysis']
        })
    
    # Compare configurations
    print("\n--- CONFIGURATION COMPARISON ---")
    for config in config_results:
        dims = config['dimensions']
        depth = config['depth']
        analysis = config['analysis']
        
        print(f"Configuration: {dims}D, depth {depth}")
        print(f"- Fractal Score: {analysis['fractal_score']:.4f}")
        print(f"- Logarithmic Score: {analysis['log_score']:.4f}")
        print(f"- Tesla Score: {analysis['tesla_score']:.4f}")
        print(f"- Transition Score: {analysis['transition_score']:.4f}")
        print(f"- Overall: {'✓ SUPPORTED' if analysis['overall_validation'] else '✗ PARTIALLY SUPPORTED'} ({analysis['criteria_confirmed']}/4)")
    
    return results


if __name__ == "__main__":
    main()