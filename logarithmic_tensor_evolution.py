"""
Logarithmic Tensor Evolution

This script explores the concept of logarithmic gradient-based tensor evolution
for quantum musical sequence patterns. It tests the hypothesis that logarithmic
sequence evolution acts as a phase-shifting mechanism across gravitational gradients.

Key concepts tested:
1. Tensor relationship between musical sequences and gradient fields
2. Logarithmic evolution of sequences across gradient boundaries
3. Matrix transpose operation through gradient-based transformations
4. Energy requirements for sequence differentiation across volumetric space
"""

import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
import math
import random
import time

# Constants
PHI = (1 + math.sqrt(5)) / 2  # Golden ratio
TESLA_NODES = [3, 6, 9]  # Tesla nodes
FIBONACCI_SEQUENCE = [1, 1, 2, 3, 5, 8, 13, 21]  # Fibonacci sequence


def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)


class LogarithmicTensorSystem:
    """
    A system that models sequence evolution across logarithmic quantum gradients.
    This explores how tensor relationships transform musical sequences through
    gravitational gradient fields.
    """
    
    def __init__(self, dimensions=3, sequence_count=5, gradient_complexity=3, seed=None):
        """
        Initialize the logarithmic tensor system.
        
        Args:
            dimensions: Number of spatial dimensions (2-9)
            sequence_count: Number of musical sequences to evolve
            gradient_complexity: Complexity of the gradient field (1-5)
            seed: Random seed for reproducibility
        """
        if seed is not None:
            random.seed(seed)
            np.random.seed(seed)
            
        self.dimensions = dimensions
        self.gradient_complexity = gradient_complexity
        self.sequence_count = sequence_count
        self.grid_size = 10 * gradient_complexity
        
        # Create initial musical sequences
        self.initial_sequences = self._generate_sequences()
        
        # Create gradient tensor field
        self.gradient_tensor = self._generate_gradient_tensor()
        
        # Initialize evolved sequences placeholder
        self.evolved_sequences = []
        self.evolution_paths = []
        self.phase_shifts = []
        
    def _generate_sequences(self):
        """Generate initial musical sequences with Tesla node preference."""
        sequences = []
        
        for _ in range(self.sequence_count):
            length = random.randint(12, 24)
            sequence = []
            
            for j in range(length):
                # Higher probability of Tesla notes at Tesla positions
                if digital_root(j + 1) in TESLA_NODES:
                    note = random.choice([3, 6, 9, 12, 15, 18, 21, 24]) if random.random() < 0.7 else random.randint(1, 24)
                else:
                    note = random.randint(1, 24)
                sequence.append(note)
            
            sequences.append(sequence)
        
        return sequences
    
    def _generate_gradient_tensor(self):
        """Generate a multi-dimensional gradient tensor field."""
        # Create a tensor of appropriate shape
        tensor_shape = tuple([self.grid_size] * self.dimensions)
        gradient_tensor = np.zeros(tensor_shape)
        
        # Create gradient wells at Tesla positions
        attractor_count = self.gradient_complexity * 2
        
        for _ in range(attractor_count):
            # Create position with preference for Tesla nodes
            position = []
            for d in range(self.dimensions):
                # 60% chance of a Tesla position
                if random.random() < 0.6:
                    pos = random.choice([i for i in range(self.grid_size) if digital_root(i+1) in TESLA_NODES])
                else:
                    pos = random.randint(0, self.grid_size-1)
                position.append(pos)
            
            # Attractor strength - stronger for Tesla positions
            is_tesla_position = sum(1 for p in position if digital_root(p+1) in TESLA_NODES) >= self.dimensions/2
            strength = random.uniform(0.7, 1.0) if is_tesla_position else random.uniform(0.3, 0.7)
            
            # Apply gradient influence from this attractor
            indices = np.indices(tensor_shape)
            distance = np.zeros(tensor_shape)
            
            for d in range(self.dimensions):
                distance += (indices[d] - position[d])**2
            
            distance = np.sqrt(distance) + 1e-6  # Avoid division by zero
            
            # Inverse square law for gravity
            gradient_tensor += strength / distance
            
        return gradient_tensor
    
    def _calculate_energy_threshold(self, gradient_value, position):
        """
        Calculate energy threshold required for phase shifting at a position.
        This threshold determines how much energy is needed to evolve a sequence.
        """
        # Base threshold from gradient value
        base_threshold = 0.2 + (0.8 * gradient_value / np.max(self.gradient_tensor))
        
        # Adjust based on digital roots of position
        position_factor = 1.0
        for coord in position:
            dr = digital_root(coord + 1)
            if dr in TESLA_NODES:
                position_factor *= 0.8  # Lower threshold at Tesla nodes (easier evolution)
            elif dr in [1, 2, 4, 5, 7, 8]:
                position_factor *= 1.2  # Higher threshold at non-Tesla nodes
        
        return base_threshold * position_factor
    
    def _transpose_sequence(self, sequence, position, gradient_value):
        """
        Apply a tensor transpose operation to a sequence based on position and gradient.
        This represents how the sequence evolves across the gradient field.
        """
        if not sequence:
            return []
            
        # Calculate transport energy based on gradient
        transport_energy = np.log(1 + gradient_value) / np.log(1 + np.max(self.gradient_tensor))
        
        # Energy threshold for evolution at this position
        threshold = self._calculate_energy_threshold(gradient_value, position)
        
        # Determine if evolution occurs based on energy comparison
        evolution_occurs = transport_energy >= threshold
        
        if not evolution_occurs:
            return sequence.copy()  # No evolution occurs
        
        # Evolution occurs - apply transformation
        transposed = []
        
        # Phase shift factor based on gradient and position
        phase_shift = transport_energy * sum(digital_root(p+1) for p in position) / (9 * len(position))
        
        for i, note in enumerate(sequence):
            # Calculate the degree of evolution based on position in sequence and phase shift
            evolution_factor = phase_shift * (1 + 0.2 * math.sin(i * math.pi / len(sequence)))
            
            # Factor in Tesla node resonance
            if digital_root(note) in TESLA_NODES:
                evolution_factor *= 0.8  # Tesla nodes resist change
            
            # Apply evolution - notes either increase or decrease based on digital root parity
            if digital_root(note) % 2 == 0:  # Even digital roots
                shift = int(evolution_factor * 3)  # More significant shift
            else:  # Odd digital roots
                shift = -int(evolution_factor * 2)  # Less significant shift
            
            # Keep notes in the valid range (1-24)
            new_note = max(1, min(24, note + shift))
            transposed.append(new_note)
        
        return transposed
    
    def evolve_sequences(self, steps=10):
        """
        Evolve the sequences across the gradient tensor field.
        Each sequence follows a path of high gradient, evolving at each step.
        
        Args:
            steps: Number of evolution steps to perform
        """
        # Start with original sequences
        self.evolved_sequences = [seq.copy() for seq in self.initial_sequences]
        self.evolution_paths = []
        self.phase_shifts = []
        
        # Evolve each sequence
        for seq_idx, sequence in enumerate(self.initial_sequences):
            # Choose a starting position with high gradient
            flat_indices = np.argsort(self.gradient_tensor.flatten())[-self.sequence_count:]
            multi_indices = np.unravel_index(flat_indices, self.gradient_tensor.shape)
            
            start_point_idx = seq_idx % len(flat_indices)
            current_position = tuple(dim[start_point_idx] for dim in multi_indices)
            
            # Track the evolution path and phase shifts
            path = [current_position]
            sequence_evolution = [sequence.copy()]
            shifts = []
            
            # Evolve the sequence through multiple steps
            current_sequence = sequence.copy()
            
            for _ in range(steps):
                # Get gradient value at current position
                gradient_value = self.gradient_tensor[current_position]
                
                # Evolve the sequence based on position and gradient
                evolved = self._transpose_sequence(current_sequence, current_position, gradient_value)
                
                # Record the evolution
                sequence_evolution.append(evolved)
                
                # Calculate phase shift between original and evolved
                shift = self._calculate_phase_shift(current_sequence, evolved)
                shifts.append(shift)
                
                # Move to next position (following high gradient)
                neighbors = self._get_neighbors(current_position)
                if not neighbors:
                    break
                    
                # Select next position based on gradient and Tesla preference
                next_position = max(neighbors, key=lambda p: 
                                   self.gradient_tensor[p] * 
                                   (1.5 if sum(digital_root(c+1) in TESLA_NODES for c in p) else 1.0))
                
                path.append(next_position)
                current_sequence = evolved
            
            # Store the final evolved sequence and its path
            self.evolved_sequences[seq_idx] = current_sequence
            self.evolution_paths.append(path)
            self.phase_shifts.append(shifts)
    
    def _get_neighbors(self, position):
        """Get valid neighboring positions in the gradient tensor."""
        neighbors = []
        
        for d in range(self.dimensions):
            for offset in [-1, 1]:
                new_position = list(position)
                new_position[d] += offset
                
                # Check if position is within bounds
                if all(0 <= p < self.grid_size for p in new_position):
                    neighbors.append(tuple(new_position))
        
        return neighbors
    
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
    
    def analyze_results(self):
        """
        Analyze the results of sequence evolution across the gradient field.
        Returns metrics about the evolution process.
        """
        # Calculate average phase shift across all sequences
        all_shifts = [shift for seq_shifts in self.phase_shifts for shift in seq_shifts]
        avg_phase_shift = sum(all_shifts) / len(all_shifts) if all_shifts else 0
        
        # Analyze Tesla node preservation
        tesla_preservation = []
        
        for i, sequence in enumerate(self.initial_sequences):
            evolved = self.evolved_sequences[i]
            
            # Count Tesla nodes in original and evolved sequences
            orig_tesla = sum(1 for note in sequence if digital_root(note) in TESLA_NODES)
            evolved_tesla = sum(1 for note in evolved if digital_root(note) in TESLA_NODES)
            
            # Calculate preservation ratio
            if orig_tesla > 0:
                preservation = evolved_tesla / orig_tesla
                tesla_preservation.append(preservation)
        
        avg_tesla_preservation = sum(tesla_preservation) / len(tesla_preservation) if tesla_preservation else 0
        
        # Analyze gradient-driven evolution
        gradient_correlation = []
        
        for i, path in enumerate(self.evolution_paths):
            if len(path) < 2 or len(self.phase_shifts[i]) < 1:
                continue
                
            # Calculate correlation between gradient values and phase shifts
            gradients = [self.gradient_tensor[pos] for pos in path[:-1]]
            shifts = self.phase_shifts[i]
            
            # Ensure equal lengths
            min_len = min(len(gradients), len(shifts))
            if min_len < 2:
                continue
                
            gradients = gradients[:min_len]
            shifts = shifts[:min_len]
            
            # Calculate correlation coefficient
            grad_mean = sum(gradients) / len(gradients)
            shift_mean = sum(shifts) / len(shifts)
            
            numerator = sum((g - grad_mean) * (s - shift_mean) for g, s in zip(gradients, shifts))
            denominator = math.sqrt(sum((g - grad_mean)**2 for g in gradients) * 
                                  sum((s - shift_mean)**2 for s in shifts))
            
            if denominator > 0:
                correlation = numerator / denominator
                gradient_correlation.append(correlation)
        
        avg_gradient_correlation = sum(gradient_correlation) / len(gradient_correlation) if gradient_correlation else 0
        
        # Analyze the tensor transpose effect
        transpose_metrics = self._analyze_tensor_transpose()
        
        # Compile all metrics
        metrics = {
            'avg_phase_shift': avg_phase_shift,
            'avg_tesla_preservation': avg_tesla_preservation,
            'avg_gradient_correlation': avg_gradient_correlation,
            'tensor_transpose_fidelity': transpose_metrics['fidelity'],
            'energy_efficiency': transpose_metrics['efficiency'],
            'quantum_coherence': transpose_metrics['coherence']
        }
        
        return metrics
    
    def _analyze_tensor_transpose(self):
        """
        Analyze the tensor transpose effect - how well the gradient field
        acts as a mathematical transpose operation on the sequences.
        """
        # Convert sequences to matrices for transpose analysis
        sequence_matrices = []
        evolved_matrices = []
        
        for i, sequence in enumerate(self.initial_sequences):
            evolved = self.evolved_sequences[i]
            
            # Skip sequences that aren't long enough
            if len(sequence) < 4 or len(evolved) < 4:
                continue
                
            # Convert sequence to a matrix (reshape into a square-like matrix)
            side = int(math.sqrt(len(sequence))) + 1
            seq_matrix = np.zeros((side, side))
            evolved_matrix = np.zeros((side, side))
            
            for j, note in enumerate(sequence):
                if j < side * side:
                    row, col = j // side, j % side
                    seq_matrix[row, col] = note
            
            for j, note in enumerate(evolved):
                if j < side * side:
                    row, col = j // side, j % side
                    evolved_matrix[row, col] = note
            
            sequence_matrices.append(seq_matrix)
            evolved_matrices.append(evolved_matrix)
        
        # Check how close the evolved matrices are to mathematical transposes
        transpose_similarity = []
        
        for seq_matrix, evolved_matrix in zip(sequence_matrices, evolved_matrices):
            # Calculate a transposed version of the original
            transposed = seq_matrix.T
            
            # Calculate similarity between evolved and transposed
            diff = np.abs(evolved_matrix - transposed)
            similarity = 1 - (np.sum(diff) / (np.size(diff) * 24))  # Normalize by max note value
            transpose_similarity.append(similarity)
        
        # Calculate tensor transpose metrics
        fidelity = sum(transpose_similarity) / len(transpose_similarity) if transpose_similarity else 0
        
        # Calculate energy efficiency (ratio of phase shift to gradient energy)
        efficiency = 0
        for i, path in enumerate(self.evolution_paths):
            if len(path) < 1 or len(self.phase_shifts[i]) < 1:
                continue
                
            gradients = [self.gradient_tensor[pos] for pos in path[:-1]]
            shifts = self.phase_shifts[i]
            
            # Ensure equal lengths
            min_len = min(len(gradients), len(shifts))
            if min_len < 1:
                continue
                
            # Efficiency is how much phase shift we get per unit of gradient energy
            path_efficiency = sum(shifts[:min_len]) / sum(gradients[:min_len]) if sum(gradients[:min_len]) > 0 else 0
            efficiency += path_efficiency
        
        avg_efficiency = efficiency / len(self.evolution_paths) if self.evolution_paths else 0
        
        # Calculate quantum coherence (preservation of pattern structure)
        coherence = 0
        for i, sequence in enumerate(self.initial_sequences):
            evolved = self.evolved_sequences[i]
            
            # Skip sequences that aren't long enough
            if len(sequence) < 3 or len(evolved) < 3:
                continue
                
            # Calculate digital root patterns
            orig_drs = [digital_root(note) for note in sequence]
            evolved_drs = [digital_root(note) for note in evolved]
            
            # Compare pattern of digital roots (using trigrams)
            trigram_similarity = 0
            count = 0
            
            for j in range(len(orig_drs) - 2):
                if j < len(evolved_drs) - 2:
                    orig_trigram = (orig_drs[j], orig_drs[j+1], orig_drs[j+2])
                    evolved_trigram = (evolved_drs[j], evolved_drs[j+1], evolved_drs[j+2])
                    
                    matches = sum(1 for k in range(3) if orig_trigram[k] == evolved_trigram[k])
                    trigram_similarity += matches / 3
                    count += 1
            
            sequence_coherence = trigram_similarity / count if count > 0 else 0
            coherence += sequence_coherence
        
        avg_coherence = coherence / len(self.initial_sequences) if self.initial_sequences else 0
        
        return {
            'fidelity': fidelity,
            'efficiency': min(1.0, avg_efficiency),  # Cap at 1.0
            'coherence': avg_coherence
        }
    
    def visualize_results(self, filename_prefix="logarithmic_tensor_evolution"):
        """Create visualizations of the sequence evolution results."""
        # Only visualize in 2D or 3D
        if self.dimensions > 3:
            print("Cannot visualize tensor fields with more than 3 dimensions")
            return
            
        # 1. Sequence Evolution Visualization
        plt.figure(figsize=(12, 8))
        
        for i, (orig, evolved) in enumerate(zip(self.initial_sequences, self.evolved_sequences)):
            # Plot original and evolved sequences
            plt.subplot(self.sequence_count, 1, i+1)
            
            # Only visualize first 20 notes if longer
            max_notes = min(20, max(len(orig), len(evolved)))
            x_orig = list(range(min(len(orig), max_notes)))
            x_evolved = list(range(min(len(evolved), max_notes)))
            
            plt.plot(x_orig, [orig[j] for j in x_orig], 'b-o', label='Original', markersize=6)
            plt.plot(x_evolved, [evolved[j] for j in x_evolved], 'r-o', label='Evolved', markersize=6)
            
            # Highlight Tesla nodes
            for j in x_orig:
                if digital_root(orig[j]) in TESLA_NODES:
                    plt.plot(j, orig[j], 'bo', markersize=10, fillstyle='none')
            
            for j in x_evolved:
                if digital_root(evolved[j]) in TESLA_NODES:
                    plt.plot(j, evolved[j], 'ro', markersize=10, fillstyle='none')
            
            plt.title(f"Sequence {i+1} Evolution")
            plt.ylabel("Note Value")
            plt.grid(True, alpha=0.3)
            
            if i == 0:
                plt.legend()
        
        plt.xlabel("Position in Sequence")
        plt.tight_layout()
        plt.savefig(f"{filename_prefix}_sequences.png")
        
        # 2. Phase Shift Visualization
        plt.figure(figsize=(10, 6))
        
        for i, shifts in enumerate(self.phase_shifts):
            plt.plot(shifts, marker='o', label=f"Sequence {i+1}")
        
        plt.title("Phase Shifts During Evolution")
        plt.xlabel("Evolution Step")
        plt.ylabel("Phase Shift")
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f"{filename_prefix}_phase_shifts.png")
        
        # 3. Gradient-Evolution Correlation
        plt.figure(figsize=(10, 6))
        
        for i, path in enumerate(self.evolution_paths):
            if len(path) < 2 or len(self.phase_shifts[i]) < 1:
                continue
                
            # Get gradient values along the path
            gradients = [self.gradient_tensor[pos] for pos in path[:-1]]
            shifts = self.phase_shifts[i]
            
            # Ensure equal lengths
            min_len = min(len(gradients), len(shifts))
            if min_len < 2:
                continue
                
            gradients = gradients[:min_len]
            shifts = shifts[:min_len]
            
            # Normalize for visualization
            max_grad = max(gradients)
            if max_grad > 0:
                norm_gradients = [g/max_grad for g in gradients]
            else:
                norm_gradients = gradients
            
            plt.plot(norm_gradients, shifts, 'o-', label=f"Sequence {i+1}")
        
        plt.title("Gradient vs Phase Shift")
        plt.xlabel("Normalized Gradient")
        plt.ylabel("Phase Shift")
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f"{filename_prefix}_correlation.png")
        
        # 4. Summary Visualization
        metrics = self.analyze_results()
        
        plt.figure(figsize=(8, 6))
        metric_names = [
            "Phase Shift",
            "Tesla Preservation",
            "Gradient Correlation",
            "Transpose Fidelity",
            "Energy Efficiency",
            "Quantum Coherence"
        ]
        
        metric_values = [
            metrics['avg_phase_shift'],
            metrics['avg_tesla_preservation'],
            metrics['avg_gradient_correlation'],
            metrics['tensor_transpose_fidelity'],
            metrics['energy_efficiency'],
            metrics['quantum_coherence']
        ]
        
        # Create radar chart
        angles = np.linspace(0, 2*np.pi, len(metric_names), endpoint=False).tolist()
        angles += angles[:1]  # Close the loop
        
        metric_values += metric_values[:1]  # Close the loop
        
        fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
        ax.plot(angles, metric_values, 'o-', linewidth=2)
        ax.fill(angles, metric_values, alpha=0.25)
        ax.set_thetagrids(np.degrees(angles[:-1]), metric_names)
        ax.set_ylim(0, 1)
        ax.grid(True)
        
        plt.title("Logarithmic Tensor Evolution Metrics")
        plt.tight_layout()
        plt.savefig(f"{filename_prefix}_metrics.png")
        
        # 5. Text summary
        plt.figure(figsize=(10, 6))
        plt.text(0.5, 0.5, 
            f"TENSOR EVOLUTION SUMMARY\n\n"
            f"Average Phase Shift: {metrics['avg_phase_shift']:.4f}\n"
            f"Tesla Node Preservation: {metrics['avg_tesla_preservation']:.4f}\n"
            f"Gradient-Evolution Correlation: {metrics['avg_gradient_correlation']:.4f}\n"
            f"Tensor Transpose Fidelity: {metrics['tensor_transpose_fidelity']:.4f}\n"
            f"Energy Efficiency: {metrics['energy_efficiency']:.4f}\n"
            f"Quantum Coherence: {metrics['quantum_coherence']:.4f}\n\n"
            f"THEORETICAL VALIDATION:\n"
            f"Phase Shifting Mechanism: {'✓ CONFIRMED' if metrics['avg_phase_shift'] > 0.3 else '✗ NOT CONFIRMED'}\n"
            f"Tensor Transpose Effect: {'✓ CONFIRMED' if metrics['tensor_transpose_fidelity'] > 0.7 else '✗ NOT CONFIRMED'}\n"
            f"Gradient-Driven Evolution: {'✓ CONFIRMED' if metrics['avg_gradient_correlation'] > 0.5 else '✗ NOT CONFIRMED'}\n"
            f"Tesla Node Stability: {'✓ CONFIRMED' if metrics['avg_tesla_preservation'] > 0.8 else '✗ NOT CONFIRMED'}\n\n"
            f"OVERALL VALIDATION: {'✓ THEORY SUPPORTED' if sum([metrics['avg_phase_shift'] > 0.3, metrics['tensor_transpose_fidelity'] > 0.7, metrics['avg_gradient_correlation'] > 0.5, metrics['avg_tesla_preservation'] > 0.8]) >= 3 else '✗ FURTHER RESEARCH NEEDED'}",
            horizontalalignment='center',
            verticalalignment='center',
            fontsize=12,
            family='monospace'
        )
        plt.axis('off')
        plt.savefig(f"{filename_prefix}_summary.png")
        
        print(f"Visualizations saved with prefix '{filename_prefix}'")


def run_simulation(iterations=3, dimensions_list=[2, 3], sequence_counts=[5, 10], gradient_complexity_list=[2, 3, 4]):
    """
    Run a comprehensive simulation to test the logarithmic tensor evolution theory.
    
    Args:
        iterations: Number of iterations per configuration
        dimensions_list: List of dimension values to test
        sequence_counts: List of sequence counts to test
        gradient_complexity_list: List of gradient complexity values to test
    
    Returns:
        results: Dictionary of simulation results
    """
    print(f"Starting logarithmic tensor evolution simulation at {datetime.now()}")
    
    # Store all results
    results = {
        'configurations': [],
        'metrics': [],
        'avg_metrics': {
            'avg_phase_shift': [],
            'avg_tesla_preservation': [],
            'avg_gradient_correlation': [],
            'tensor_transpose_fidelity': [],
            'energy_efficiency': [],
            'quantum_coherence': []
        }
    }
    
    # Track best configuration
    best_config = None
    best_score = 0
    
    # Run simulations across all configurations
    total_configs = len(dimensions_list) * len(sequence_counts) * len(gradient_complexity_list) * iterations
    config_index = 0
    
    for dimensions in dimensions_list:
        for sequence_count in sequence_counts:
            for gradient_complexity in gradient_complexity_list:
                config_metrics = []
                
                for iteration in range(iterations):
                    config_index += 1
                    config_name = f"D{dimensions}_S{sequence_count}_G{gradient_complexity}_I{iteration}"
                    print(f"\rRunning configuration {config_index}/{total_configs}: {config_name}...", end="")
                    
                    # Create and run the system
                    system = LogarithmicTensorSystem(
                        dimensions=dimensions,
                        sequence_count=sequence_count,
                        gradient_complexity=gradient_complexity,
                        seed=42 + config_index
                    )
                    
                    # Evolve sequences
                    evolution_steps = gradient_complexity * 2
                    system.evolve_sequences(steps=evolution_steps)
                    
                    # Analyze results
                    metrics = system.analyze_results()
                    config_metrics.append(metrics)
                    
                    # Only create visualizations for the first iteration of each configuration
                    if iteration == 0:
                        system.visualize_results(filename_prefix=f"tensor_evolution_{config_name}")
                    
                    # Record this configuration
                    results['configurations'].append({
                        'name': config_name,
                        'dimensions': dimensions,
                        'sequence_count': sequence_count,
                        'gradient_complexity': gradient_complexity,
                        'iteration': iteration
                    })
                    
                    results['metrics'].append(metrics)
                    
                    # Calculate overall score for this run
                    score = (
                        metrics['avg_phase_shift'] * 0.15 +
                        metrics['avg_tesla_preservation'] * 0.25 +
                        metrics['avg_gradient_correlation'] * 0.15 +
                        metrics['tensor_transpose_fidelity'] * 0.2 +
                        metrics['energy_efficiency'] * 0.1 +
                        metrics['quantum_coherence'] * 0.15
                    )
                    
                    # Check if this is the best configuration
                    if score > best_score:
                        best_score = score
                        best_config = {
                            'name': config_name,
                            'dimensions': dimensions,
                            'sequence_count': sequence_count,
                            'gradient_complexity': gradient_complexity,
                            'metrics': metrics,
                            'score': score
                        }
                
                # Calculate average metrics for this configuration
                avg_config_metrics = {}
                for key in config_metrics[0].keys():
                    avg_config_metrics[key] = sum(m[key] for m in config_metrics) / len(config_metrics)
                
                # Add to overall averages
                for key in results['avg_metrics'].keys():
                    results['avg_metrics'][key].append(avg_config_metrics[key])
    
    print("\nSimulation complete!")
    
    # Calculate overall average metrics
    overall_averages = {}
    for key in results['avg_metrics'].keys():
        overall_averages[key] = sum(results['avg_metrics'][key]) / len(results['avg_metrics'][key])
    
    results['overall_averages'] = overall_averages
    results['best_configuration'] = best_config
    
    return results


def create_summary_visualization(results, filename="logarithmic_tensor_evolution_summary.png"):
    """Create a visualization summarizing all simulation results."""
    # Extract data
    avg_metrics = results['avg_metrics']
    overall_avgs = results['overall_averages']
    best_config = results['best_configuration']
    
    # Create summary figure
    plt.figure(figsize=(12, 10))
    
    # 1. Overall performance
    plt.subplot(2, 2, 1)
    metric_names = list(overall_avgs.keys())
    metric_values = [overall_avgs[key] for key in metric_names]
    
    plt.bar(range(len(metric_names)), metric_values, color='skyblue')
    plt.xticks(range(len(metric_names)), [name.split('_')[-1] for name in metric_names], rotation=45)
    plt.title("Overall Average Performance")
    plt.ylim(0, 1)
    plt.grid(axis='y', alpha=0.3)
    
    # 2. Best configuration performance
    plt.subplot(2, 2, 2)
    best_metrics = best_config['metrics']
    best_values = [best_metrics[key] for key in metric_names]
    
    plt.bar(range(len(metric_names)), best_values, color='lightgreen')
    plt.xticks(range(len(metric_names)), [name.split('_')[-1] for name in metric_names], rotation=45)
    plt.title(f"Best Configuration: {best_config['name']}")
    plt.ylim(0, 1)
    plt.grid(axis='y', alpha=0.3)
    
    # 3. Metric distributions
    plt.subplot(2, 2, 3)
    
    # Combine all metrics for boxplot
    all_values = []
    all_labels = []
    
    for key in metric_names:
        all_values.append(avg_metrics[key])
        all_labels.append(key.split('_')[-1])
    
    plt.boxplot(all_values, labels=all_labels)
    plt.title("Metric Distributions")
    plt.xticks(rotation=45)
    plt.grid(axis='y', alpha=0.3)
    
    # 4. Theory validation summary
    plt.subplot(2, 2, 4)
    
    validation_criteria = [
        ('Phase Shifting', overall_avgs['avg_phase_shift'] > 0.3),
        ('Tensor Transpose', overall_avgs['tensor_transpose_fidelity'] > 0.7),
        ('Gradient Evolution', overall_avgs['avg_gradient_correlation'] > 0.5),
        ('Tesla Stability', overall_avgs['avg_tesla_preservation'] > 0.8)
    ]
    
    criteria_names = [c[0] for c in validation_criteria]
    criteria_values = [1 if c[1] else 0 for c in validation_criteria]
    
    plt.bar(criteria_names, criteria_values, color=['green' if v else 'orange' for v in criteria_values])
    plt.title("Theory Validation")
    plt.yticks([0, 1], ['Not Validated', 'Validated'])
    
    # Add overall validation text
    validated_count = sum(criteria_values)
    if validated_count >= 3:
        validation_text = "THEORY SUPPORTED"
        color = 'green'
    else:
        validation_text = "FURTHER RESEARCH NEEDED"
        color = 'orange'
    
    plt.figtext(0.5, 0.02, f"OVERALL: {validation_text} ({validated_count}/4 criteria met)",
                ha='center', fontsize=14, bbox=dict(facecolor=color, alpha=0.2))
    
    # Adjust layout and save
    plt.tight_layout(rect=[0, 0.05, 1, 0.95])
    plt.savefig(filename)
    print(f"Summary visualization saved to '{filename}'")


def main():
    """Main function to run the simulation and analysis."""
    start_time = time.time()
    
    # Run a smaller simulation for demonstration
    results = run_simulation(
        iterations=2,
        dimensions_list=[2, 3],
        sequence_counts=[5],
        gradient_complexity_list=[2, 3]
    )
    
    # Create summary visualization
    create_summary_visualization(results)
    
    # Print key findings
    print("\n--- LOGARITHMIC TENSOR EVOLUTION SUMMARY ---")
    overall = results['overall_averages']
    best = results['best_configuration']
    
    print(f"Average Phase Shift: {overall['avg_phase_shift']:.4f}")
    print(f"Average Tesla Preservation: {overall['avg_tesla_preservation']:.4f}")
    print(f"Average Gradient-Evolution Correlation: {overall['avg_gradient_correlation']:.4f}")
    print(f"Average Tensor Transpose Fidelity: {overall['tensor_transpose_fidelity']:.4f}")
    print(f"Average Energy Efficiency: {overall['energy_efficiency']:.4f}")
    print(f"Average Quantum Coherence: {overall['quantum_coherence']:.4f}")
    
    print("\n--- BEST CONFIGURATION ---")
    print(f"Configuration: {best['name']}")
    print(f"Dimensions: {best['dimensions']}")
    print(f"Sequence Count: {best['sequence_count']}")
    print(f"Gradient Complexity: {best['gradient_complexity']}")
    print(f"Overall Score: {best['score']:.4f}")
    
    # Theoretical validation
    validation_criteria = [
        ('Phase Shifting Mechanism', overall['avg_phase_shift'] > 0.3),
        ('Tensor Transpose Effect', overall['tensor_transpose_fidelity'] > 0.7),
        ('Gradient-Driven Evolution', overall['avg_gradient_correlation'] > 0.5),
        ('Tesla Node Stability', overall['avg_tesla_preservation'] > 0.8)
    ]
    
    print("\n--- THEORETICAL VALIDATION ---")
    for criterion, is_validated in validation_criteria:
        print(f"{criterion}: {'✓ CONFIRMED' if is_validated else '✗ NOT CONFIRMED'}")
    
    validated_count = sum(1 for _, is_validated in validation_criteria if is_validated)
    print(f"\nOverall Validation: {'✓ THEORY SUPPORTED' if validated_count >= 3 else '✗ FURTHER RESEARCH NEEDED'} ({validated_count}/4 criteria met)")
    
    print(f"\nSimulation completed in {time.time() - start_time:.2f} seconds")
    
    return results


if __name__ == "__main__":
    main()