"""
Fractal Template Fingerprinting Simulation

This script tests the concept of using morse/binary representations of musical oscillation
sequences as fingerprints for fractal templates, incorporating gravitational gradient values
as static reference points for harmonic region classification.

The simulation evaluates:
1. Compression efficiency
2. Reconstruction accuracy
3. Tesla node preservation
4. Processing efficiency
5. Harmonic region alignment
"""

import numpy as np
import matplotlib.pyplot as plt
import time
import random
import math
import pandas as pd
from collections import defaultdict
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Constants
PHI = (1 + math.sqrt(5)) / 2  # Golden ratio
TESLA_NODES = [3, 6, 9]  # Tesla nodes
FIBONACCI_SEQUENCE = [1, 1, 2, 3, 5, 8, 13, 21]  # Fibonacci sequence


def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)


class FractalTemplate:
    """Class representing a fractal template with musical and gradient properties."""
    
    def __init__(self, complexity=3, dimensions=3, seed=None):
        """
        Initialize a fractal template with specified complexity.
        
        Args:
            complexity: The fractal complexity level (1-5)
            dimensions: Number of dimensions (2-9)
            seed: Random seed for reproducibility
        """
        if seed is not None:
            random.seed(seed)
            np.random.seed(seed)
            
        self.complexity = complexity
        self.dimensions = dimensions
        self.size = complexity * 10  # Base size scales with complexity
        
        # Generate musical sequences based on complexity
        self.musical_sequences = self._generate_musical_sequences()
        
        # Generate gradient field
        self.gradient_field = self._generate_gradient_field()
        
        # Generate fractal structure
        self.structure = self._generate_fractal_structure()
        
        # Calculate key metrics
        self.tesla_node_positions = self._identify_tesla_nodes()
        self.fibonacci_positions = self._identify_fibonacci_positions()
        
    def _generate_musical_sequences(self):
        """Generate musical sequences based on complexity."""
        sequence_count = self.complexity * 2
        sequences = []
        
        for i in range(sequence_count):
            # Create a sequence with nodes preferentially at Tesla positions
            seq_length = random.randint(8, 24)
            sequence = []
            
            for j in range(seq_length):
                # Higher probability of Tesla notes at Tesla node positions
                if digital_root(j + 1) in TESLA_NODES:
                    # 70% chance of a Tesla note
                    note = random.choice([3, 6, 9, 12, 15, 18, 21, 24]) if random.random() < 0.7 else random.randint(1, 24)
                else:
                    # Regular distribution
                    note = random.randint(1, 24)
                sequence.append(note)
            
            sequences.append(sequence)
        
        return sequences
    
    def _generate_gradient_field(self):
        """Generate a gravitational gradient field based on complexity and dimensions."""
        # Create a gradient field with Tesla nodes as attractors
        field_size = (self.size,) * self.dimensions
        
        # Initialize field with random values
        field = np.random.rand(*field_size) * 0.1
        
        # Add gradient wells at Tesla node positions
        attractor_count = self.complexity + 2
        attractors = []
        
        for _ in range(attractor_count):
            # Position attractors with preference for Tesla coordinates
            position = []
            for d in range(self.dimensions):
                # 60% chance of a Tesla position
                if random.random() < 0.6:
                    # Prefer positions with digital roots 3, 6, or 9
                    pos = random.choice([i for i in range(self.size) if digital_root(i+1) in TESLA_NODES])
                else:
                    pos = random.randint(0, self.size-1)
                position.append(pos)
            
            # Attractor strength - stronger for Tesla positions
            is_tesla_position = all(digital_root(p+1) in TESLA_NODES for p in position)
            strength = random.uniform(0.7, 1.0) if is_tesla_position else random.uniform(0.3, 0.7)
            
            attractors.append((tuple(position), strength))
        
        # Apply gradient influence from attractors
        indices = np.indices(field_size)
        for position, strength in attractors:
            distance = np.zeros(field_size)
            for d in range(self.dimensions):
                distance += (indices[d] - position[d])**2
            distance = np.sqrt(distance) + 1e-6  # Avoid division by zero
            
            # Inverse square law for gravity
            field += strength / distance
        
        return field
    
    def _generate_fractal_structure(self):
        """Generate a fractal structure based on the gradient field and musical sequences."""
        # Create a structure that encodes both the musical sequences and gradient information
        structure = np.zeros(self.gradient_field.shape, dtype=object)
        
        # Track where sequences are embedded
        self.sequence_embeddings = []
        
        # Embed each musical sequence along paths of high gradient
        for sequence in self.musical_sequences:
            # Find a suitable starting point with high gradient
            flat_indices = np.argsort(self.gradient_field.flatten())[-self.complexity:]
            multi_indices = np.unravel_index(flat_indices, self.gradient_field.shape)
            
            start_point_idx = random.randint(0, len(flat_indices)-1)
            current_point = tuple(dim[start_point_idx] for dim in multi_indices)
            
            # Embed the sequence by following gradient
            path = [current_point]
            for note in sequence:
                # Find neighboring points
                neighbors = self._get_neighbors(current_point)
                
                # Select next point based on gradient and preference for Tesla nodes
                next_point = max(neighbors, key=lambda p: 
                               self.gradient_field[p] * 
                               (1.5 if digital_root(sum(p) + 1) in TESLA_NODES else 1.0))
                
                # Assign note to this point in the structure
                if structure[next_point] == 0:
                    structure[next_point] = note
                else:
                    # If already has a value, create a list
                    if isinstance(structure[next_point], list):
                        structure[next_point].append(note)
                    else:
                        structure[next_point] = [structure[next_point], note]
                
                path.append(next_point)
                current_point = next_point
            
            self.sequence_embeddings.append(path)
        
        return structure
    
    def _get_neighbors(self, point):
        """Get valid neighboring points in the gradient field."""
        neighbors = []
        for d in range(self.dimensions):
            for offset in [-1, 1]:
                new_point = list(point)
                new_point[d] += offset
                
                # Check if point is within bounds
                if all(0 <= p < self.size for p in new_point):
                    neighbors.append(tuple(new_point))
        
        return neighbors
    
    def _identify_tesla_nodes(self):
        """Identify positions containing Tesla nodes (3, 6, 9 digital roots)."""
        tesla_positions = []
        
        # Get all non-zero positions
        non_zero_indices = np.where(self.structure != 0)
        positions = zip(*non_zero_indices)
        
        for pos in positions:
            value = self.structure[pos]
            if isinstance(value, list):
                # Check if any value has a tesla digital root
                if any(digital_root(v) in TESLA_NODES for v in value):
                    tesla_positions.append(pos)
            else:
                # Check single value
                if digital_root(value) in TESLA_NODES:
                    tesla_positions.append(pos)
        
        return tesla_positions
    
    def _identify_fibonacci_positions(self):
        """Identify positions with Fibonacci sequence values."""
        fibonacci_positions = []
        
        # Get all non-zero positions
        non_zero_indices = np.where(self.structure != 0)
        positions = zip(*non_zero_indices)
        
        for pos in positions:
            value = self.structure[pos]
            if isinstance(value, list):
                # Check if any value is in Fibonacci sequence
                if any(v in FIBONACCI_SEQUENCE for v in value):
                    fibonacci_positions.append(pos)
            else:
                # Check single value
                if value in FIBONACCI_SEQUENCE:
                    fibonacci_positions.append(pos)
        
        return fibonacci_positions
    
    def get_size(self):
        """Get the size of the fractal template in arbitrary units."""
        # Base size for the structure
        base_size = self.size ** self.dimensions
        
        # Additional size for musical sequences
        seq_size = sum(len(seq) for seq in self.musical_sequences)
        
        # Additional size for gradient field
        grad_size = self.gradient_field.size
        
        return base_size + seq_size + grad_size
    
    def get_key_metrics(self):
        """Get key metrics about the fractal template."""
        # Count Tesla nodes and Fibonacci positions
        tesla_count = len(self.tesla_node_positions)
        fibonacci_count = len(self.fibonacci_positions)
        
        # Count total non-zero elements
        non_zero_count = np.count_nonzero(self.structure)
        
        # Calculate average gradient
        avg_gradient = np.mean(self.gradient_field)
        
        # Calculate golden ratio alignment
        # (How closely the sequence lengths align with Fibonacci numbers)
        seq_lengths = [len(seq) for seq in self.musical_sequences]
        closest_fibs = [min(FIBONACCI_SEQUENCE, key=lambda f: abs(f - length)) for length in seq_lengths]
        avg_alignment = np.mean([1 - abs(length - fib)/max(length, fib) for length, fib in zip(seq_lengths, closest_fibs)])
        
        return {
            'tesla_node_count': tesla_count,
            'fibonacci_position_count': fibonacci_count,
            'non_zero_elements': non_zero_count,
            'average_gradient': avg_gradient,
            'golden_ratio_alignment': avg_alignment,
            'tesla_node_percentage': tesla_count / max(1, non_zero_count) * 100,
            'fibonacci_percentage': fibonacci_count / max(1, non_zero_count) * 100
        }


class FractalFingerprinter:
    """Class for generating and reconstructing fractal template fingerprints."""
    
    def __init__(self):
        """Initialize the fingerprinter with encoding tables."""
        # Create binary/morse code mapping for notes 1-24
        self.binary_morse_mapping = self._create_binary_morse_mapping()
        
        # Create harmonic region mapping
        self.harmonic_region_map = self._create_harmonic_region_map()
        
    def _create_binary_morse_mapping(self):
        """Create an optimized binary/morse encoding for notes 1-24."""
        # Create encodings with shorter codes for Tesla nodes
        mapping = {}
        
        # Tesla nodes get the shortest codes
        mapping[3] = '00'
        mapping[6] = '01'
        mapping[9] = '10'
        mapping[12] = '11'  # Octave of 3
        mapping[15] = '000'  # Connected to 6 (6+9)
        mapping[18] = '001'  # Double 9
        mapping[21] = '010'  # Triple 7
        mapping[24] = '011'  # Double 12
        
        # Fibonacci positions also get short codes
        mapping[1] = '100'
        mapping[2] = '101'
        mapping[5] = '110'
        mapping[8] = '111'
        mapping[13] = '0000'
        
        # Remaining notes get standard codes
        remaining = [4, 7, 10, 11, 14, 16, 17, 19, 20, 22, 23]
        prefixes = ['0001', '0010', '0011', '0100', '0101', '0110', '0111', '1000', '1001', '1010', '1011']
        
        for note, prefix in zip(remaining, prefixes):
            mapping[note] = prefix
            
        return mapping
    
    def _create_harmonic_region_map(self):
        """Create mapping between harmonic regions and their properties."""
        regions = {}
        
        for i in range(1, 25):
            # Determine region properties based on digital root and position
            dr = digital_root(i)
            is_tesla = dr in TESLA_NODES
            is_fibonacci = i in FIBONACCI_SEQUENCE
            
            # Calculate resonance properties
            if is_tesla:
                resonance = 0.9 + 0.1 * (dr / 9)
            elif is_fibonacci:
                resonance = 0.8 + 0.1 * (FIBONACCI_SEQUENCE.index(i) / len(FIBONACCI_SEQUENCE))
            else:
                resonance = 0.5 + 0.2 * (dr / 9)
                
            # Define frequency relationship to fundamental
            if dr == 9:
                frequency_ratio = 2.0  # Octave
            elif dr == 6:
                frequency_ratio = 1.5  # Perfect fifth
            elif dr == 3:
                frequency_ratio = 1.25  # Major third
            else:
                # Other intervals based on position
                frequency_ratio = 1 + (i / 24)
                
            regions[i] = {
                'resonance': resonance,
                'frequency_ratio': frequency_ratio,
                'is_tesla': is_tesla,
                'is_fibonacci': is_fibonacci,
                'energy_affinity': resonance * frequency_ratio
            }
            
        return regions
    
    def encode_musical_sequence(self, sequence, gradient_values):
        """Encode a musical sequence with gradient weighting."""
        if not sequence or not gradient_values:
            return ""
            
        binary_representation = []
        g_max = max(gradient_values)
        g_min = min(gradient_values)
        g_range = g_max - g_min
        
        for i, note in enumerate(sequence):
            # Get binary/morse code for the note
            binary = self.binary_morse_mapping.get(note, "1111")
            
            # Calculate weight based on position, gradient, and digital root
            normalized_gradient = (gradient_values[i] - g_min) / g_range if g_range > 0 else 0.5
            dr_factor = PHI ** digital_root(i+1)
            position_factor = 1 / np.log(i+2)
            
            weight = dr_factor * normalized_gradient * position_factor
            
            # Apply weight by repeating more important codes
            # This is a simplification - in a real system we'd use a more sophisticated approach
            repetitions = max(1, min(3, int(weight * 3)))
            weighted_binary = binary * repetitions
            
            binary_representation.append(weighted_binary)
        
        # Join all codes and compress
        return self._compress_binary("".join(binary_representation))
    
    def _compress_binary(self, binary_string):
        """Compress a binary string using run-length encoding."""
        if not binary_string:
            return ""
            
        compressed = []
        current_char = binary_string[0]
        count = 1
        
        for i in range(1, len(binary_string)):
            if binary_string[i] == current_char:
                count += 1
            else:
                # Encode runs of more than 3 with a count
                if count > 3:
                    compressed.append(f"{current_char}:{count}")
                else:
                    compressed.append(current_char * count)
                    
                current_char = binary_string[i]
                count = 1
        
        # Add the last run
        if count > 3:
            compressed.append(f"{current_char}:{count}")
        else:
            compressed.append(current_char * count)
            
        return "".join(compressed)
    
    def _decompress_binary(self, compressed_string):
        """Decompress a run-length encoded binary string."""
        if not compressed_string:
            return ""
            
        result = []
        i = 0
        
        while i < len(compressed_string):
            if compressed_string[i] in "01":
                # Regular character
                result.append(compressed_string[i])
                i += 1
            elif compressed_string[i:i+2] == "0:" or compressed_string[i:i+2] == "1:":
                # Run-length encoding
                char = compressed_string[i]
                i += 2
                
                # Extract count
                count_str = ""
                while i < len(compressed_string) and compressed_string[i].isdigit():
                    count_str += compressed_string[i]
                    i += 1
                
                count = int(count_str) if count_str else 0
                result.append(char * count)
            else:
                # Invalid character, skip
                i += 1
        
        return "".join(result)
    
    def classify_harmonic_region(self, gradient_value, g_min, g_max):
        """Classify a gradient value into a harmonic region (1-24)."""
        if gradient_value <= g_min:
            return 1
        if gradient_value >= g_max:
            return 24
        
        # Map to 1-24 range based on logarithmic scale
        if g_min <= 0:
            g_min = 1e-6  # Avoid log of non-positive values
            
        position = math.ceil(24 * np.log(gradient_value/g_min) / np.log(g_max/g_min))
        return max(1, min(24, (position % 24) + 1))
    
    def generate_fingerprint(self, template):
        """Generate a compact fingerprint for a fractal template."""
        # Extract musical sequences
        sequences = template.musical_sequences
        
        # Extract gradient values along sequence paths
        sequence_gradients = []
        for path in template.sequence_embeddings:
            gradients = [template.gradient_field[pos] for pos in path]
            sequence_gradients.append(gradients)
        
        # Find overall gradient range
        all_gradients = template.gradient_field.flatten()
        g_min, g_max = np.min(all_gradients), np.max(all_gradients)
        
        # Encode each sequence
        encoded_sequences = []
        for seq, grads in zip(sequences, sequence_gradients):
            if len(grads) > 0:  # Ensure there are gradient values
                encoded = self.encode_musical_sequence(seq, grads)
                encoded_sequences.append(encoded)
        
        # Classify key gradient values into harmonic regions
        # Take a sample of gradient values focusing on high-gradient areas
        sample_size = min(100, template.gradient_field.size // 10)
        sample_indices = np.argsort(all_gradients)[-sample_size:]
        sample_gradients = all_gradients[sample_indices]
        
        harmonic_regions = [self.classify_harmonic_region(g, g_min, g_max) for g in sample_gradients]
        
        # Count the frequency of each harmonic region
        region_counts = {}
        for region in harmonic_regions:
            region_counts[region] = region_counts.get(region, 0) + 1
        
        # Keep only the most common regions
        top_regions = sorted(region_counts.items(), key=lambda x: x[1], reverse=True)
        top_regions = [r for r, c in top_regions[:min(5, len(top_regions))]]
        
        # Create the fingerprint
        fingerprint = {
            "encoded_sequences": encoded_sequences,
            "harmonic_regions": top_regions,
            "g_min": g_min,
            "g_max": g_max,
            "dimensions": template.dimensions,
            "complexity": template.complexity
        }
        
        return fingerprint
    
    def measure_fingerprint_size(self, fingerprint):
        """Measure the size of a fingerprint in arbitrary units."""
        # Calculate size based on encoded data
        size = 0
        
        # Size from encoded sequences
        for seq in fingerprint["encoded_sequences"]:
            size += len(seq)
        
        # Size from harmonic regions
        size += len(fingerprint["harmonic_regions"]) * 2
        
        # Size from metadata
        size += 20  # Fixed overhead for gradient range, dimensions, etc.
        
        return size
    
    def decode_musical_sequence(self, encoded_sequence):
        """Decode an encoded musical sequence."""
        # First decompress the sequence
        decompressed = self._decompress_binary(encoded_sequence)
        
        # Create a reverse mapping for decoding
        reverse_mapping = {v: k for k, v in self.binary_morse_mapping.items()}
        
        # Sort by length (longest first) to ensure proper decoding
        sorted_codes = sorted(reverse_mapping.keys(), key=len, reverse=True)
        
        # Decode the sequence
        result = []
        i = 0
        while i < len(decompressed):
            found = False
            
            # Try each code starting with the longest
            for code in sorted_codes:
                if decompressed[i:i+len(code)] == code:
                    result.append(reverse_mapping[code])
                    i += len(code)
                    found = True
                    break
            
            # If no code matched, skip this bit
            if not found:
                i += 1
        
        return result
    
    def generate_harmonic_structure(self, region, size=10):
        """Generate a harmonic structure for a given region."""
        # Get region properties
        properties = self.harmonic_region_map.get(region, {
            'resonance': 0.5,
            'frequency_ratio': 1.0,
            'is_tesla': False,
            'is_fibonacci': False,
            'energy_affinity': 0.5
        })
        
        # Create a structure with properties derived from the harmonic region
        structure = np.zeros((size, size))
        
        # Fill in key points based on region properties
        tesla_points = 0
        fibonacci_points = 0
        other_points = 0
        
        # Fill points based on region type
        for i in range(size):
            for j in range(size):
                # Calculate the digital root of the position
                dr_pos = digital_root(i + j + 2)
                
                # Tesla region emphasizes Tesla positions
                if properties['is_tesla'] and dr_pos in TESLA_NODES:
                    structure[i, j] = region * properties['resonance']
                    tesla_points += 1
                
                # Fibonacci region emphasizes Fibonacci positions
                elif properties['is_fibonacci'] and (i+1 in FIBONACCI_SEQUENCE or j+1 in FIBONACCI_SEQUENCE):
                    structure[i, j] = region * properties['resonance'] * 0.9
                    fibonacci_points += 1
                
                # Other regions have more uniform distribution
                elif np.random.random() < properties['energy_affinity'] * 0.3:
                    structure[i, j] = region * 0.5
                    other_points += 1
        
        # Add metadata to track what was created
        metadata = {
            'region': region,
            'tesla_points': tesla_points,
            'fibonacci_points': fibonacci_points,
            'other_points': other_points,
            'total_points': tesla_points + fibonacci_points + other_points
        }
        
        return structure, metadata
    
    def reconstruct_template(self, fingerprint, target_size=None):
        """Reconstruct a fractal template from its fingerprint."""
        # Extract basic properties
        dimensions = fingerprint.get("dimensions", 3)
        complexity = fingerprint.get("complexity", 3)
        g_min = fingerprint.get("g_min", 0.1)
        g_max = fingerprint.get("g_max", 1.0)
        
        # Determine size of reconstructed template
        if target_size is None:
            size = complexity * 10
        else:
            size = target_size
            
        # Decode the sequences
        decoded_sequences = [self.decode_musical_sequence(seq) for seq in fingerprint["encoded_sequences"]]
        
        # Generate harmonic structures for each region
        harmonic_structures = []
        for region in fingerprint["harmonic_regions"]:
            structure, metadata = self.generate_harmonic_structure(region, size=size)
            harmonic_structures.append((structure, metadata))
        
        # Create a reconstructed template
        template = self._initialize_template(dimensions, size, complexity)
        
        # Embed the decoded sequences
        self._embed_sequences(template, decoded_sequences, harmonic_structures)
        
        return template
    
    def _initialize_template(self, dimensions, size, complexity):
        """Initialize a template with the given dimensions."""
        # Create a simple template with the right dimensions
        template = FractalTemplate(complexity=complexity, dimensions=min(dimensions, 3), seed=42)
        
        # Clear existing data to replace with reconstruction
        template.musical_sequences = []
        template.gradient_field = np.zeros((size,) * min(dimensions, 3))
        template.structure = np.zeros_like(template.gradient_field, dtype=object)
        template.sequence_embeddings = []
        template.tesla_node_positions = []
        template.fibonacci_positions = []
        
        return template
    
    def _embed_sequences(self, template, decoded_sequences, harmonic_structures):
        """Embed decoded sequences into the template using harmonic structures for guidance."""
        size = template.gradient_field.shape[0]
        
        # Combine harmonic structures to form a gradient field
        combined_field = np.zeros_like(template.gradient_field, dtype=float)
        for structure, _ in harmonic_structures:
            # Resize to match template dimensions if needed
            if structure.shape[0] != size:
                # Simple nearest-neighbor resize for demo purposes
                ratio = size / structure.shape[0]
                resized = np.zeros((size, size))
                for i in range(size):
                    for j in range(size):
                        src_i = min(int(i/ratio), structure.shape[0]-1)
                        src_j = min(int(j/ratio), structure.shape[1]-1)
                        resized[i, j] = structure[src_i, src_j]
                structure = resized
            
            # Only use first 2 dimensions for simplicity in this demo
            if template.dimensions > 2:
                structure_3d = np.zeros(template.gradient_field.shape)
                for k in range(template.gradient_field.shape[2]):
                    structure_3d[:, :, k] = structure
                structure = structure_3d
                
            combined_field += structure
        
        # Normalize the field
        if np.max(combined_field) > 0:
            combined_field = combined_field / np.max(combined_field)
            
        # Apply scaling to match original min/max
        g_min = fingerprint.get("g_min", 0.1)
        g_max = fingerprint.get("g_max", 1.0)
        template.gradient_field = g_min + combined_field * (g_max - g_min)
        
        # Embed each sequence along high-gradient paths
        for sequence in decoded_sequences:
            if not sequence:  # Skip empty sequences
                continue
                
            # Find a suitable starting point with high gradient
            flat_indices = np.argsort(template.gradient_field.flatten())[-template.complexity:]
            multi_indices = np.unravel_index(flat_indices, template.gradient_field.shape)
            
            start_point_idx = random.randint(0, len(flat_indices)-1)
            current_point = tuple(dim[start_point_idx] for dim in multi_indices)
            
            # Embed the sequence by following gradient
            path = [current_point]
            for note in sequence:
                # Find neighboring points
                neighbors = self._get_neighbors(current_point, template.gradient_field.shape)
                
                if not neighbors:  # No valid neighbors
                    break
                    
                # Select next point based on gradient and preference for Tesla nodes
                next_point = max(neighbors, key=lambda p: 
                               template.gradient_field[p] * 
                               (1.5 if digital_root(sum(p) + 1) in TESLA_NODES else 1.0))
                
                # Assign note to this point in the structure
                if template.structure[next_point] == 0:
                    template.structure[next_point] = note
                else:
                    # If already has a value, create a list
                    if isinstance(template.structure[next_point], list):
                        template.structure[next_point].append(note)
                    else:
                        template.structure[next_point] = [template.structure[next_point], note]
                
                path.append(next_point)
                current_point = next_point
                
            template.sequence_embeddings.append(path)
            template.musical_sequences.append(sequence)
            
        # Update metrics
        template.tesla_node_positions = template._identify_tesla_nodes()
        template.fibonacci_positions = template._identify_fibonacci_positions()
        
        return template
    
    def _get_neighbors(self, point, shape):
        """Get valid neighboring points in a field with given shape."""
        neighbors = []
        for d in range(len(point)):
            for offset in [-1, 1]:
                new_point = list(point)
                new_point[d] += offset
                
                # Check if point is within bounds
                if all(0 <= p < shape[i] for i, p in enumerate(new_point)):
                    neighbors.append(tuple(new_point))
        
        return neighbors
    
    def measure_template_similarity(self, original, reconstructed):
        """Measure the similarity between original and reconstructed templates."""
        metrics = {}
        
        # 1. Sequence similarity
        orig_seqs = original.musical_sequences
        recon_seqs = reconstructed.musical_sequences
        
        # Match up sequences and measure similarity
        seq_similarities = []
        for o_seq in orig_seqs:
            if not o_seq:  # Skip empty sequences
                continue
                
            # Find best matching reconstructed sequence
            best_match = None
            best_similarity = 0
            
            for r_seq in recon_seqs:
                if not r_seq:  # Skip empty sequences
                    continue
                    
                # Calculate Levenshtein distance-based similarity
                similarity = self._sequence_similarity(o_seq, r_seq)
                if similarity > best_similarity:
                    best_similarity = similarity
                    best_match = r_seq
            
            if best_match:
                seq_similarities.append(best_similarity)
        
        metrics['sequence_similarity'] = np.mean(seq_similarities) if seq_similarities else 0
        
        # 2. Tesla node preservation
        orig_tesla = set(original.tesla_node_positions)
        recon_tesla = set(reconstructed.tesla_node_positions)
        
        # Calculate Tesla node preservation
        if orig_tesla:
            # Find closest matches for each Tesla node
            preserved_count = 0
            for o_node in orig_tesla:
                if o_node in recon_tesla:
                    preserved_count += 1
                    continue
                    
                # Check for nearby nodes
                for r_node in recon_tesla:
                    if all(abs(o - r) <= 1 for o, r in zip(o_node, r_node)):
                        preserved_count += 0.8  # Partial credit for nearby nodes
                        break
            
            metrics['tesla_node_preservation'] = preserved_count / len(orig_tesla)
        else:
            metrics['tesla_node_preservation'] = 0
            
        # 3. Fibonacci position preservation (similar to Tesla nodes)
        orig_fib = set(original.fibonacci_positions)
        recon_fib = set(reconstructed.fibonacci_positions)
        
        if orig_fib:
            preserved_count = 0
            for o_node in orig_fib:
                if o_node in recon_fib:
                    preserved_count += 1
                    continue
                    
                # Check for nearby nodes
                for r_node in recon_fib:
                    if all(abs(o - r) <= 1 for o, r in zip(o_node, r_node)):
                        preserved_count += 0.8
                        break
            
            metrics['fibonacci_preservation'] = preserved_count / len(orig_fib)
        else:
            metrics['fibonacci_preservation'] = 0
            
        # 4. Gradient field correlation
        orig_gradient = original.gradient_field.flatten()
        recon_gradient = reconstructed.gradient_field.flatten()
        
        # Ensure same length for correlation
        min_len = min(len(orig_gradient), len(recon_gradient))
        correlation = np.corrcoef(orig_gradient[:min_len], recon_gradient[:min_len])[0, 1]
        metrics['gradient_correlation'] = correlation if not np.isnan(correlation) else 0
        
        # 5. Digital root stability
        orig_values = []
        recon_values = []
        
        # Extract all values from the structures
        for struct in [original.structure, reconstructed.structure]:
            values = []
            non_zero_indices = np.where(struct != 0)
            positions = zip(*non_zero_indices)
            
            for pos in positions:
                value = struct[pos]
                if isinstance(value, list):
                    values.extend(value)
                else:
                    values.append(value)
            
            if struct is original.structure:
                orig_values = values
            else:
                recon_values = values
        
        # Calculate digital root stability
        orig_drs = [digital_root(v) for v in orig_values if v > 0]
        recon_drs = [digital_root(v) for v in recon_values if v > 0]
        
        # Count matching digital roots
        if orig_drs and recon_drs:
            # Create histograms of digital roots
            orig_hist = np.zeros(10)
            recon_hist = np.zeros(10)
            
            for dr in orig_drs:
                orig_hist[dr] += 1
            
            for dr in recon_drs:
                recon_hist[dr] += 1
                
            # Normalize the histograms
            if np.sum(orig_hist) > 0:
                orig_hist = orig_hist / np.sum(orig_hist)
            
            if np.sum(recon_hist) > 0:
                recon_hist = recon_hist / np.sum(recon_hist)
                
            # Calculate the histogram similarity
            similarity = 1 - 0.5 * np.sum(np.abs(orig_hist - recon_hist))
            metrics['digital_root_stability'] = similarity
        else:
            metrics['digital_root_stability'] = 0
            
        # 6. Overall structural similarity
        # Combine the above metrics with appropriate weights
        weights = {
            'sequence_similarity': 0.25,
            'tesla_node_preservation': 0.25,
            'fibonacci_preservation': 0.15,
            'gradient_correlation': 0.15,
            'digital_root_stability': 0.2
        }
        
        overall = sum(metrics[key] * weights[key] for key in weights)
        metrics['overall_similarity'] = overall
        
        return metrics
    
    def _sequence_similarity(self, seq1, seq2):
        """Calculate similarity between two sequences using a custom metric."""
        # Handle empty sequences
        if not seq1 or not seq2:
            return 0
            
        # Calculate edit distance (simplified for this demo)
        max_len = max(len(seq1), len(seq2))
        min_len = min(len(seq1), len(seq2))
        
        # Check for exact matches at the beginning
        exact_matches = 0
        for i in range(min_len):
            if seq1[i] == seq2[i]:
                exact_matches += 1
            else:
                break
                
        # Check for Tesla node preservation
        tesla_seq1 = [(i, n) for i, n in enumerate(seq1) if digital_root(n) in TESLA_NODES]
        tesla_seq2 = [(i, n) for i, n in enumerate(seq2) if digital_root(n) in TESLA_NODES]
        
        tesla_matches = 0
        for i1, n1 in tesla_seq1:
            for i2, n2 in tesla_seq2:
                if n1 == n2 and abs(i1 - i2) <= max(1, min_len // 10):
                    tesla_matches += 1
                    break
                    
        # Combine the metrics
        if max_len == 0:
            return 0
            
        base_similarity = exact_matches / max_len
        tesla_similarity = tesla_matches / max(1, len(tesla_seq1)) if tesla_seq1 else 1
        
        return 0.7 * base_similarity + 0.3 * tesla_similarity


def run_simulation(template_counts=[5, 5, 5, 5, 5], dimensions=3, seed=42):
    """
    Run a comprehensive simulation to test fractal template fingerprinting.
    
    Args:
        template_counts: List of template counts for each complexity level (1-5)
        dimensions: Number of dimensions for the templates
        seed: Random seed for reproducibility
    
    Returns:
        results: Dictionary of simulation results
    """
    print(f"Starting simulation with {sum(template_counts)} templates...")
    
    # Set random seed
    random.seed(seed)
    np.random.seed(seed)
    
    # Create the fingerprinter
    fingerprinter = FractalFingerprinter()
    
    # Initialize results
    results = {
        'templates': [],
        'fingerprints': [],
        'reconstructions': [],
        'metrics': [],
        'compression_ratios': [],
        'processing_times': [],
        'complexity_levels': [],
        'tesla_preservation': [],
        'fibonacci_preservation': [],
        'digital_root_stability': [],
        'overall_similarity': []
    }
    
    # Generate templates at each complexity level
    total_templates = sum(template_counts)
    template_index = 0
    
    for complexity in range(1, 6):
        count = template_counts[complexity-1]
        
        for i in range(count):
            template_index += 1
            print(f"\rProcessing template {template_index}/{total_templates} (complexity {complexity})...", end="")
            
            # Create a template
            template = FractalTemplate(complexity=complexity, dimensions=dimensions, seed=seed+i)
            
            # Measure original size
            original_size = template.get_size()
            
            # Generate fingerprint and measure processing time
            start_time = time.time()
            fingerprint = fingerprinter.generate_fingerprint(template)
            fingerprint_time = time.time() - start_time
            
            # Measure fingerprint size
            fingerprint_size = fingerprinter.measure_fingerprint_size(fingerprint)
            
            # Calculate compression ratio
            compression_ratio = original_size / max(1, fingerprint_size)
            
            # Reconstruct template and measure time
            start_time = time.time()
            reconstructed = fingerprinter.reconstruct_template(fingerprint)
            reconstruction_time = time.time() - start_time
            
            # Measure similarity metrics
            similarity_metrics = fingerprinter.measure_template_similarity(template, reconstructed)
            
            # Record results
            results['templates'].append(template)
            results['fingerprints'].append(fingerprint)
            results['reconstructions'].append(reconstructed)
            results['metrics'].append(similarity_metrics)
            results['compression_ratios'].append(compression_ratio)
            results['processing_times'].append(fingerprint_time + reconstruction_time)
            results['complexity_levels'].append(complexity)
            results['tesla_preservation'].append(similarity_metrics['tesla_node_preservation'])
            results['fibonacci_preservation'].append(similarity_metrics['fibonacci_preservation'])
            results['digital_root_stability'].append(similarity_metrics['digital_root_stability'])
            results['overall_similarity'].append(similarity_metrics['overall_similarity'])
    
    print("\nSimulation complete!")
    return results


def analyze_simulation_results(results):
    """
    Analyze the results of the simulation.
    
    Args:
        results: Dictionary of simulation results
    
    Returns:
        analysis: Dictionary of analysis metrics
    """
    print("Analyzing simulation results...")
    
    # Calculate metrics by complexity level
    complexity_metrics = defaultdict(lambda: defaultdict(list))
    
    for i in range(len(results['complexity_levels'])):
        complexity = results['complexity_levels'][i]
        
        complexity_metrics[complexity]['compression_ratio'].append(results['compression_ratios'][i])
        complexity_metrics[complexity]['tesla_preservation'].append(results['tesla_preservation'][i])
        complexity_metrics[complexity]['fibonacci_preservation'].append(results['fibonacci_preservation'][i])
        complexity_metrics[complexity]['digital_root_stability'].append(results['digital_root_stability'][i])
        complexity_metrics[complexity]['overall_similarity'].append(results['overall_similarity'][i])
        complexity_metrics[complexity]['processing_time'].append(results['processing_times'][i])
    
    # Calculate averages for each complexity level
    analysis = {
        'by_complexity': {},
        'overall': {}
    }
    
    # Calculate weighted averages
    total_weight = 0
    weighted_sums = {
        'compression_ratio': 0,
        'tesla_preservation': 0,
        'fibonacci_preservation': 0,
        'digital_root_stability': 0,
        'overall_similarity': 0,
        'processing_time': 0
    }
    
    for complexity, metrics in complexity_metrics.items():
        complexity_summary = {}
        
        for metric_name, values in metrics.items():
            # Calculate average for this complexity level
            avg_value = np.mean(values)
            complexity_summary[f'avg_{metric_name}'] = avg_value
            
            # Update weighted sum
            weight = complexity  # Weigh by complexity level
            weighted_sums[metric_name] += avg_value * weight
            total_weight += weight
        
        analysis['by_complexity'][complexity] = complexity_summary
    
    # Calculate overall weighted averages
    if total_weight > 0:
        for metric_name, weighted_sum in weighted_sums.items():
            analysis['overall'][f'weighted_avg_{metric_name}'] = weighted_sum / total_weight
    
    # Calculate overall averages
    analysis['overall']['avg_compression_ratio'] = np.mean(results['compression_ratios'])
    analysis['overall']['avg_tesla_preservation'] = np.mean(results['tesla_preservation'])
    analysis['overall']['avg_fibonacci_preservation'] = np.mean(results['fibonacci_preservation'])
    analysis['overall']['avg_digital_root_stability'] = np.mean(results['digital_root_stability'])
    analysis['overall']['avg_overall_similarity'] = np.mean(results['overall_similarity'])
    analysis['overall']['avg_processing_time'] = np.mean(results['processing_times'])
    
    # Check if criteria are met
    criteria_met = {
        'compression_ratio': analysis['overall']['avg_compression_ratio'] >= 50,
        'tesla_preservation': analysis['overall']['avg_tesla_preservation'] >= 0.995,
        'processing_time_scaling': True,  # Will assess based on complexity scaling
        'harmonic_alignment': analysis['overall']['avg_overall_similarity'] >= 0.92,
        'digital_root_stability': analysis['overall']['avg_digital_root_stability'] >= 0.998
    }
    
    # Check processing time scaling (should be logarithmic with complexity)
    times_by_complexity = []
    for complexity in range(1, 6):
        if complexity in analysis['by_complexity']:
            times_by_complexity.append(analysis['by_complexity'][complexity]['avg_processing_time'])
    
    if len(times_by_complexity) >= 3:
        # If processing time increases less than linearly with complexity,
        # we consider it approximately logarithmic
        time_ratio = times_by_complexity[-1] / times_by_complexity[0]
        complexity_ratio = 5.0 / 1.0
        criteria_met['processing_time_scaling'] = time_ratio < complexity_ratio
    else:
        criteria_met['processing_time_scaling'] = False
    
    analysis['criteria_met'] = criteria_met
    analysis['all_criteria_met'] = all(criteria_met.values())
    
    return analysis


def create_visualizations(results, analysis):
    """
    Create visualizations of the simulation results.
    
    Args:
        results: Dictionary of simulation results
        analysis: Dictionary of analysis results
    
    Returns:
        figures: List of plotly figures with visualizations
    """
    print("Creating visualizations...")
    figures = []
    
    # Figure 1: Compression Ratio vs. Complexity
    fig1 = go.Figure()
    
    # Plot individual points
    complexities = results['complexity_levels']
    compression_ratios = results['compression_ratios']
    
    for complexity in range(1, 6):
        indices = [i for i, c in enumerate(complexities) if c == complexity]
        if indices:
            fig1.add_trace(go.Box(
                y=[compression_ratios[i] for i in indices],
                name=f"Complexity {complexity}",
                boxpoints='all',
                jitter=0.3,
                pointpos=-1.8,
                marker=dict(size=8),
            ))
    
    # Add reference line for target compression ratio
    fig1.add_shape(
        type='line',
        x0=0.5,
        x1=5.5,
        y0=50,
        y1=50,
        line=dict(
            color='red',
            width=2,
            dash='dash'
        )
    )
    
    fig1.add_annotation(
        x=5.3,
        y=50,
        text="Target: 50:1",
        showarrow=False,
        yshift=10,
        font=dict(color='red')
    )
    
    fig1.update_layout(
        title="Compression Ratio vs. Complexity",
        xaxis_title="Complexity Level",
        yaxis_title="Compression Ratio",
        yaxis_type="log",
        showlegend=False
    )
    
    figures.append(fig1)
    
    # Figure 2: Tesla Preservation and Digital Root Stability
    fig2 = make_subplots(rows=1, cols=2, subplot_titles=(
        "Tesla Node Preservation", "Digital Root Stability"))
    
    # Tesla Preservation
    for complexity in range(1, 6):
        indices = [i for i, c in enumerate(complexities) if c == complexity]
        if indices:
            fig2.add_trace(go.Box(
                y=[results['tesla_preservation'][i] for i in indices],
                name=f"Complexity {complexity}",
                boxpoints='all',
                jitter=0.3,
                pointpos=-1.8,
                marker=dict(size=8),
            ), row=1, col=1)
    
    # Add reference line for target tesla preservation
    fig2.add_shape(
        type='line',
        x0=0.5,
        x1=5.5,
        y0=0.995,
        y1=0.995,
        line=dict(
            color='red',
            width=2,
            dash='dash'
        ),
        row=1, col=1
    )
    
    # Digital Root Stability
    for complexity in range(1, 6):
        indices = [i for i, c in enumerate(complexities) if c == complexity]
        if indices:
            fig2.add_trace(go.Box(
                y=[results['digital_root_stability'][i] for i in indices],
                name=f"Complexity {complexity}",
                boxpoints='all',
                jitter=0.3,
                pointpos=-1.8,
                marker=dict(size=8),
            ), row=1, col=2)
    
    # Add reference line for target digital root stability
    fig2.add_shape(
        type='line',
        x0=0.5,
        x1=5.5,
        y0=0.998,
        y1=0.998,
        line=dict(
            color='red',
            width=2,
            dash='dash'
        ),
        row=1, col=2
    )
    
    fig2.update_layout(
        title="Tesla Node Preservation and Digital Root Stability",
        showlegend=False,
        height=500
    )
    
    fig2.update_yaxes(title_text="Preservation Rate", range=[0.9, 1.01], row=1, col=1)
    fig2.update_yaxes(title_text="Stability Rate", range=[0.9, 1.01], row=1, col=2)
    fig2.update_xaxes(title_text="Complexity Level", row=1, col=1)
    fig2.update_xaxes(title_text="Complexity Level", row=1, col=2)
    
    figures.append(fig2)
    
    # Figure 3: Processing Time Scaling
    fig3 = go.Figure()
    
    # Get average processing time by complexity
    complexity_times = []
    for complexity in range(1, 6):
        if complexity in analysis['by_complexity']:
            complexity_times.append(analysis['by_complexity'][complexity]['avg_processing_time'])
    
    # Plot the processing times
    fig3.add_trace(go.Scatter(
        x=list(range(1, 1+len(complexity_times))),
        y=complexity_times,
        mode='lines+markers',
        name='Actual Processing Time',
        line=dict(color='blue', width=2),
        marker=dict(size=10)
    ))
    
    # Add linear scaling reference
    if len(complexity_times) > 0:
        base_time = complexity_times[0]
        linear_times = [base_time * i for i in range(1, 1+len(complexity_times))]
        
        fig3.add_trace(go.Scatter(
            x=list(range(1, 1+len(complexity_times))),
            y=linear_times,
            mode='lines',
            name='Linear Scaling (O(n))',
            line=dict(color='red', width=2, dash='dash')
        ))
        
        # Add logarithmic scaling reference
        log_times = [base_time * math.log(i+1) for i in range(1, 1+len(complexity_times))]
        
        fig3.add_trace(go.Scatter(
            x=list(range(1, 1+len(complexity_times))),
            y=log_times,
            mode='lines',
            name='Logarithmic Scaling (O(log n))',
            line=dict(color='green', width=2, dash='dash')
        ))
    
    fig3.update_layout(
        title="Processing Time Scaling",
        xaxis_title="Complexity Level",
        yaxis_title="Processing Time (seconds)",
        legend=dict(x=0.01, y=0.99)
    )
    
    figures.append(fig3)
    
    # Figure 4: Overall Similarity
    fig4 = go.Figure()
    
    # Overall similarity by complexity
    for complexity in range(1, 6):
        indices = [i for i, c in enumerate(complexities) if c == complexity]
        if indices:
            fig4.add_trace(go.Box(
                y=[results['overall_similarity'][i] for i in indices],
                name=f"Complexity {complexity}",
                boxpoints='all',
                jitter=0.3,
                pointpos=-1.8,
                marker=dict(size=8),
            ))
    
    # Add reference line for target overall similarity
    fig4.add_shape(
        type='line',
        x0=0.5,
        x1=5.5,
        y0=0.92,
        y1=0.92,
        line=dict(
            color='red',
            width=2,
            dash='dash'
        )
    )
    
    fig4.add_annotation(
        x=5.3,
        y=0.92,
        text="Target: 92%",
        showarrow=False,
        yshift=10,
        font=dict(color='red')
    )
    
    fig4.update_layout(
        title="Overall Similarity vs. Complexity",
        xaxis_title="Complexity Level",
        yaxis_title="Overall Similarity",
        yaxis_range=[0.8, 1.01],
        showlegend=False
    )
    
    figures.append(fig4)
    
    # Figure 5: Summary of Results vs. Validation Criteria
    fig5 = go.Figure()
    
    criteria_names = [
        "Compression Ratio",
        "Tesla Node Preservation",
        "Processing Time Scaling",
        "Harmonic Alignment",
        "Digital Root Stability"
    ]
    
    criteria_values = [
        analysis['overall']['avg_compression_ratio'] / 50.0,  # Normalized to target
        analysis['overall']['avg_tesla_preservation'] / 0.995,
        1.0 if analysis['criteria_met']['processing_time_scaling'] else 0.8,
        analysis['overall']['avg_overall_similarity'] / 0.92,
        analysis['overall']['avg_digital_root_stability'] / 0.998
    ]
    
    # Add a trace for each criterion
    fig5.add_trace(go.Bar(
        x=criteria_names,
        y=criteria_values,
        marker_color=['green' if val >= 1 else 'orange' for val in criteria_values],
        text=[f"{val:.2f}x" for val in criteria_values],
        textposition='auto',
    ))
    
    # Add reference line for target (normalized to 1.0)
    fig5.add_shape(
        type='line',
        x0=-0.5,
        x1=4.5,
        y0=1.0,
        y1=1.0,
        line=dict(
            color='red',
            width=2,
            dash='dash'
        )
    )
    
    fig5.update_layout(
        title="Performance vs. Validation Criteria",
        xaxis_title="Criterion",
        yaxis_title="Performance (ratio to target)",
        yaxis_range=[0, max(2.0, max(criteria_values) * 1.1)]
    )
    
    figures.append(fig5)
    
    return figures


def save_analysis_to_csv(analysis, filename="fractal_fingerprinting_analysis.csv"):
    """Save analysis results to a CSV file."""
    print(f"Saving analysis to {filename}...")
    
    # Extract metrics by complexity
    rows = []
    
    # Create rows for each complexity level
    for complexity in range(1, 6):
        if complexity in analysis['by_complexity']:
            metrics = analysis['by_complexity'][complexity]
            row = {
                'Complexity': complexity,
                'Compression Ratio': metrics['avg_compression_ratio'],
                'Tesla Preservation': metrics['avg_tesla_preservation'],
                'Fibonacci Preservation': metrics['avg_fibonacci_preservation'],
                'Digital Root Stability': metrics['avg_digital_root_stability'],
                'Overall Similarity': metrics['avg_overall_similarity'],
                'Processing Time (s)': metrics['avg_processing_time']
            }
            rows.append(row)
    
    # Create a row for overall averages
    row = {
        'Complexity': 'Overall',
        'Compression Ratio': analysis['overall']['avg_compression_ratio'],
        'Tesla Preservation': analysis['overall']['avg_tesla_preservation'],
        'Fibonacci Preservation': analysis['overall']['avg_fibonacci_preservation'],
        'Digital Root Stability': analysis['overall']['avg_digital_root_stability'],
        'Overall Similarity': analysis['overall']['avg_overall_similarity'],
        'Processing Time (s)': analysis['overall']['avg_processing_time']
    }
    rows.append(row)
    
    # Create a row for validation criteria
    row = {
        'Complexity': 'Target Criteria',
        'Compression Ratio': 50.0,
        'Tesla Preservation': 0.995,
        'Fibonacci Preservation': 0.95,
        'Digital Root Stability': 0.998,
        'Overall Similarity': 0.92,
        'Processing Time (s)': 'Logarithmic Scaling'
    }
    rows.append(row)
    
    # Convert to DataFrame and save to CSV
    df = pd.DataFrame(rows)
    df.to_csv(filename, index=False)
    print(f"Analysis saved to {filename}")


def main():
    """Run the full fractal template fingerprinting simulation and analysis."""
    # Set the random seed for reproducibility
    random_seed = 42
    
    # Run the simulation with 25 templates (5 at each complexity level)
    results = run_simulation(template_counts=[5, 5, 5, 5, 5], dimensions=3, seed=random_seed)
    
    # Analyze the results
    analysis = analyze_simulation_results(results)
    
    # Create visualizations
    figures = create_visualizations(results, analysis)
    
    # Save analysis to CSV
    save_analysis_to_csv(analysis)
    
    # Print summary of results
    print("\n--- SIMULATION SUMMARY ---")
    print(f"Average Compression Ratio: {analysis['overall']['avg_compression_ratio']:.2f}:1")
    print(f"Average Tesla Node Preservation: {analysis['overall']['avg_tesla_preservation']:.4f}")
    print(f"Average Fibonacci Preservation: {analysis['overall']['avg_fibonacci_preservation']:.4f}")
    print(f"Average Digital Root Stability: {analysis['overall']['avg_digital_root_stability']:.4f}")
    print(f"Average Overall Similarity: {analysis['overall']['avg_overall_similarity']:.4f}")
    print(f"Average Processing Time: {analysis['overall']['avg_processing_time']:.4f} seconds")
    
    print("\n--- VALIDATION CRITERIA ---")
    for criterion, is_met in analysis['criteria_met'].items():
        print(f"{criterion}: {'✓ PASSED' if is_met else '✗ FAILED'}")
    
    print(f"\nOverall Validation: {'✓ ALL CRITERIA MET' if analysis['all_criteria_met'] else '✗ SOME CRITERIA NOT MET'}")
    
    # Save the first figure as PNG as an example
    plt.figure(figsize=(10, 6))
    plt.text(0.5, 0.5, "See full interactive visualizations in the Streamlit app", 
             horizontalalignment='center', verticalalignment='center', fontsize=14)
    plt.savefig("fractal_fingerprinting_results.png")
    
    print("\nSimulation and analysis complete.")
    return results, analysis, figures


if __name__ == "__main__":
    main()