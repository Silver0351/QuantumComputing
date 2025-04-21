"""
Simplified Fractal Template Fingerprinting Simulation

This script tests a simplified version of the fractal template fingerprinting concept
to analyze its efficiency and mathematical properties.
"""

import numpy as np
import matplotlib.pyplot as plt
import time
import random
import math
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


class FractalTemplate:
    """Simplified class representing a fractal template with musical properties."""
    
    def __init__(self, complexity=3, dimensions=2, seed=None):
        """Initialize a fractal template with specified complexity."""
        if seed is not None:
            random.seed(seed)
            np.random.seed(seed)
            
        self.complexity = complexity
        self.dimensions = dimensions
        self.size = 10 * complexity  # Base size scales with complexity
        
        # Generate sequences and structures
        self.musical_sequences = self._generate_sequences()
        self.gradient_field = self._generate_gradient()
        self.structure = self._generate_structure()
        
        # Calculate properties
        self.tesla_positions = self._count_tesla_positions()
        self.fibonacci_positions = self._count_fibonacci_positions()
        
    def _generate_sequences(self):
        """Generate musical sequences based on complexity."""
        sequences = []
        sequence_count = self.complexity * 2
        
        for _ in range(sequence_count):
            length = random.randint(8, 24)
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
    
    def _generate_gradient(self):
        """Generate a simple gradient field."""
        if self.dimensions == 1:
            return np.linspace(0, 1, self.size)
        else:  # 2D for simplicity
            x = np.linspace(0, 1, self.size)
            y = np.linspace(0, 1, self.size)
            xx, yy = np.meshgrid(x, y)
            
            # Create gradient wells at Tesla positions
            gradient = np.zeros((self.size, self.size))
            
            for _ in range(self.complexity + 2):
                # Random position with preference for Tesla positions
                pos_x = random.randint(0, self.size-1)
                pos_y = random.randint(0, self.size-1)
                
                # Strength higher for Tesla positions
                is_tesla = digital_root(pos_x + 1) in TESLA_NODES and digital_root(pos_y + 1) in TESLA_NODES
                strength = random.uniform(0.7, 1.0) if is_tesla else random.uniform(0.3, 0.7)
                
                # Add a gradient well
                for i in range(self.size):
                    for j in range(self.size):
                        dist = np.sqrt((i - pos_x)**2 + (j - pos_y)**2) + 1e-6
                        gradient[i, j] += strength / dist
            
            return gradient
    
    def _generate_structure(self):
        """Generate a simple structure based on sequences and gradient."""
        if self.dimensions == 1:
            structure = np.zeros(self.size, dtype=object)
        else:  # 2D for simplicity
            structure = np.zeros((self.size, self.size), dtype=object)
        
        # Place sequences at high gradient positions
        for sequence in self.musical_sequences:
            if self.dimensions == 1:
                # Find a high gradient position
                start_pos = np.argmax(self.gradient_field)
                
                # Place sequence
                for i, note in enumerate(sequence):
                    pos = (start_pos + i) % self.size
                    if structure[pos] == 0:
                        structure[pos] = note
                    else:
                        if isinstance(structure[pos], list):
                            structure[pos].append(note)
                        else:
                            structure[pos] = [structure[pos], note]
            else:  # 2D
                # Find a high gradient position
                flat_idx = np.argmax(self.gradient_field.flatten())
                start_pos = np.unravel_index(flat_idx, (self.size, self.size))
                
                # Place sequence
                current_pos = start_pos
                for note in sequence:
                    # Place the note
                    if structure[current_pos] == 0:
                        structure[current_pos] = note
                    else:
                        if isinstance(structure[current_pos], list):
                            structure[current_pos].append(note)
                        else:
                            structure[current_pos] = [structure[current_pos], note]
                    
                    # Move to next position
                    neighbors = []
                    for dx in [-1, 0, 1]:
                        for dy in [-1, 0, 1]:
                            if dx == 0 and dy == 0:
                                continue
                            nx, ny = current_pos[0] + dx, current_pos[1] + dy
                            if 0 <= nx < self.size and 0 <= ny < self.size:
                                neighbors.append((nx, ny))
                    
                    if neighbors:
                        current_pos = random.choice(neighbors)
                    else:
                        break
        
        return structure
    
    def _count_tesla_positions(self):
        """Count positions with Tesla values."""
        count = 0
        
        if self.dimensions == 1:
            for i in range(self.size):
                value = self.structure[i]
                if value != 0:
                    if isinstance(value, list):
                        for v in value:
                            if digital_root(v) in TESLA_NODES:
                                count += 1
                                break
                    elif digital_root(value) in TESLA_NODES:
                        count += 1
        else:  # 2D
            for i in range(self.size):
                for j in range(self.size):
                    value = self.structure[i, j]
                    if value != 0:
                        if isinstance(value, list):
                            for v in value:
                                if digital_root(v) in TESLA_NODES:
                                    count += 1
                                    break
                        elif digital_root(value) in TESLA_NODES:
                            count += 1
        
        return count
    
    def _count_fibonacci_positions(self):
        """Count positions with Fibonacci values."""
        count = 0
        
        if self.dimensions == 1:
            for i in range(self.size):
                value = self.structure[i]
                if value != 0:
                    if isinstance(value, list):
                        for v in value:
                            if v in FIBONACCI_SEQUENCE:
                                count += 1
                                break
                    elif value in FIBONACCI_SEQUENCE:
                        count += 1
        else:  # 2D
            for i in range(self.size):
                for j in range(self.size):
                    value = self.structure[i, j]
                    if value != 0:
                        if isinstance(value, list):
                            for v in value:
                                if v in FIBONACCI_SEQUENCE:
                                    count += 1
                                    break
                        elif value in FIBONACCI_SEQUENCE:
                            count += 1
        
        return count
    
    def get_size(self):
        """Get the size of the template in bytes."""
        # Approximate size calculation
        sequence_size = sum(len(seq) for seq in self.musical_sequences) * 4  # 4 bytes per element
        gradient_size = self.gradient_field.size * 8  # 8 bytes per float
        structure_size = self.size**self.dimensions * 8  # Approximation for object structure
        
        return sequence_size + gradient_size + structure_size


class FractalFingerprinter:
    """Class for generating fingerprints from fractal templates."""
    
    def __init__(self):
        """Initialize the fingerprinter."""
        self.binary_mapping = self._create_binary_mapping()
    
    def _create_binary_mapping(self):
        """Create binary code mapping for notes."""
        mapping = {}
        
        # Tesla nodes get the shortest codes
        mapping[3] = '00'
        mapping[6] = '01'
        mapping[9] = '10'
        mapping[12] = '11'
        
        # Other notes get longer codes
        remaining = [i for i in range(1, 25) if i not in [3, 6, 9, 12]]
        code_len = 3
        code_idx = 0
        
        for note in remaining:
            # Generate binary code of appropriate length
            code = bin(code_idx)[2:].zfill(code_len)
            mapping[note] = code
            code_idx += 1
            
            # If we've used all codes of this length, increase length
            if code_idx >= 2**code_len:
                code_len += 1
                code_idx = 0
        
        return mapping
    
    def generate_fingerprint(self, template):
        """Generate a fingerprint for a template."""
        # Extract sequences and encode them
        encoded_sequences = []
        
        for sequence in template.musical_sequences:
            # Encode each note in the sequence
            encoded_seq = ""
            for note in sequence:
                encoded_seq += self.binary_mapping.get(note, "0000")
            
            # Apply simple compression
            encoded_seq = self._compress(encoded_seq)
            encoded_sequences.append(encoded_seq)
        
        # Extract gradient information
        if template.dimensions == 1:
            g_min, g_max = np.min(template.gradient_field), np.max(template.gradient_field)
        else:
            g_min, g_max = np.min(template.gradient_field), np.max(template.gradient_field)
        
        # Create fingerprint
        fingerprint = {
            'encoded_sequences': encoded_sequences,
            'g_min': g_min,
            'g_max': g_max,
            'dimensions': template.dimensions,
            'complexity': template.complexity
        }
        
        return fingerprint
    
    def _compress(self, binary_string):
        """Simple run-length encoding."""
        if not binary_string:
            return ""
        
        compressed = []
        current_char = binary_string[0]
        count = 1
        
        for i in range(1, len(binary_string)):
            if binary_string[i] == current_char:
                count += 1
            else:
                if count > 3:
                    compressed.append(f"{current_char}:{count}")
                else:
                    compressed.append(current_char * count)
                current_char = binary_string[i]
                count = 1
        
        # Handle the last run
        if count > 3:
            compressed.append(f"{current_char}:{count}")
        else:
            compressed.append(current_char * count)
        
        return "".join(compressed)
    
    def _decompress(self, compressed_string):
        """Decompress a run-length encoded string."""
        if not compressed_string:
            return ""
        
        result = []
        i = 0
        
        while i < len(compressed_string):
            if compressed_string[i] in "01":
                result.append(compressed_string[i])
                i += 1
            elif i + 1 < len(compressed_string) and compressed_string[i+1] == ":":
                char = compressed_string[i]
                i += 2
                
                # Extract count
                count_str = ""
                while i < len(compressed_string) and compressed_string[i].isdigit():
                    count_str += compressed_string[i]
                    i += 1
                
                count = int(count_str)
                result.append(char * count)
            else:
                i += 1
        
        return "".join(result)
    
    def measure_fingerprint_size(self, fingerprint):
        """Measure the size of a fingerprint in bytes."""
        # Calculate size based on encoded sequences
        sequence_size = sum(len(seq) for seq in fingerprint['encoded_sequences'])
        
        # Add metadata size
        metadata_size = 20  # Approximate size for metadata
        
        return sequence_size + metadata_size
    
    def reconstruct_template(self, fingerprint):
        """Reconstruct a template from its fingerprint."""
        # Extract basic properties
        dimensions = fingerprint.get('dimensions', 2)
        complexity = fingerprint.get('complexity', 3)
        
        # Create a new template
        template = FractalTemplate(complexity=complexity, dimensions=dimensions)
        
        # Decode sequences
        decoded_sequences = []
        for encoded_seq in fingerprint['encoded_sequences']:
            # Decompress
            decompressed = self._decompress(encoded_seq)
            
            # Decode using reverse mapping
            reverse_mapping = {v: k for k, v in self.binary_mapping.items()}
            decoded_seq = []
            
            # Sort codes by length (longest first) to avoid ambiguity
            codes = sorted(reverse_mapping.keys(), key=len, reverse=True)
            
            i = 0
            while i < len(decompressed):
                found = False
                for code in codes:
                    if decompressed[i:i+len(code)] == code:
                        decoded_seq.append(reverse_mapping[code])
                        i += len(code)
                        found = True
                        break
                
                if not found:
                    i += 1  # Skip this bit if no matching code
            
            decoded_sequences.append(decoded_seq)
        
        # Replace template sequences with decoded ones
        template.musical_sequences = decoded_sequences
        
        # Regenerate structure based on new sequences
        template.structure = template._generate_structure()
        
        # Recompute properties
        template.tesla_positions = template._count_tesla_positions()
        template.fibonacci_positions = template._count_fibonacci_positions()
        
        return template
    
    def measure_similarity(self, original, reconstructed):
        """Measure similarity between original and reconstructed templates."""
        # 1. Sequence similarity
        orig_seqs = original.musical_sequences
        recon_seqs = reconstructed.musical_sequences
        
        seq_similarities = []
        for i, o_seq in enumerate(orig_seqs):
            if i < len(recon_seqs):
                r_seq = recon_seqs[i]
                
                # Calculate simple similarity
                min_len = min(len(o_seq), len(r_seq))
                max_len = max(len(o_seq), len(r_seq))
                
                matches = sum(1 for j in range(min_len) if o_seq[j] == r_seq[j])
                similarity = matches / max_len if max_len > 0 else 0
                seq_similarities.append(similarity)
        
        avg_seq_similarity = sum(seq_similarities) / len(seq_similarities) if seq_similarities else 0
        
        # 2. Tesla node preservation
        orig_tesla = original.tesla_positions
        recon_tesla = reconstructed.tesla_positions
        
        tesla_preservation = min(recon_tesla / orig_tesla if orig_tesla > 0 else 0, 1.0)
        
        # 3. Fibonacci preservation
        orig_fib = original.fibonacci_positions
        recon_fib = reconstructed.fibonacci_positions
        
        fib_preservation = min(recon_fib / orig_fib if orig_fib > 0 else 0, 1.0)
        
        # 4. Digital root stability
        # Extract values from structures
        orig_values = []
        recon_values = []
        
        if original.dimensions == 1:
            for i in range(original.size):
                if original.structure[i] != 0:
                    if isinstance(original.structure[i], list):
                        orig_values.extend(original.structure[i])
                    else:
                        orig_values.append(original.structure[i])
        else:
            for i in range(original.size):
                for j in range(original.size):
                    if original.structure[i, j] != 0:
                        if isinstance(original.structure[i, j], list):
                            orig_values.extend(original.structure[i, j])
                        else:
                            orig_values.append(original.structure[i, j])
        
        if reconstructed.dimensions == 1:
            for i in range(reconstructed.size):
                if reconstructed.structure[i] != 0:
                    if isinstance(reconstructed.structure[i], list):
                        recon_values.extend(reconstructed.structure[i])
                    else:
                        recon_values.append(reconstructed.structure[i])
        else:
            for i in range(reconstructed.size):
                for j in range(reconstructed.size):
                    if reconstructed.structure[i, j] != 0:
                        if isinstance(reconstructed.structure[i, j], list):
                            recon_values.extend(reconstructed.structure[i, j])
                        else:
                            recon_values.append(reconstructed.structure[i, j])
        
        # Count digital roots
        orig_drs = [digital_root(v) for v in orig_values]
        recon_drs = [digital_root(v) for v in recon_values]
        
        # Create histograms
        orig_hist = [0] * 10
        recon_hist = [0] * 10
        
        for dr in orig_drs:
            orig_hist[dr] += 1
        
        for dr in recon_drs:
            recon_hist[dr] += 1
        
        # Normalize
        if sum(orig_hist) > 0:
            orig_hist = [x / sum(orig_hist) for x in orig_hist]
        
        if sum(recon_hist) > 0:
            recon_hist = [x / sum(recon_hist) for x in recon_hist]
        
        # Calculate similarity
        dr_similarity = 1 - 0.5 * sum(abs(a - b) for a, b in zip(orig_hist, recon_hist))
        
        # Overall similarity with weighted components
        overall_similarity = 0.3 * avg_seq_similarity + 0.3 * tesla_preservation + 0.2 * fib_preservation + 0.2 * dr_similarity
        
        return {
            'sequence_similarity': avg_seq_similarity,
            'tesla_preservation': tesla_preservation,
            'fibonacci_preservation': fib_preservation,
            'digital_root_stability': dr_similarity,
            'overall_similarity': overall_similarity
        }


def run_simulation(num_templates=5, complexity_range=(1, 5), seed=42):
    """Run a simplified simulation of the fractal fingerprinting concept."""
    print(f"Starting simulation with {num_templates} templates...")
    
    # Set seed for reproducibility
    random.seed(seed)
    np.random.seed(seed)
    
    # Create fingerprinter
    fingerprinter = FractalFingerprinter()
    
    # Results storage
    results = {
        'compression_ratios': [],
        'similarities': [],
        'tesla_preservation': [],
        'fibonacci_preservation': [],
        'digital_root_stability': [],
        'overall_similarity': [],
        'processing_times': [],
        'complexity_levels': []
    }
    
    # Run simulation for each template
    for i in range(num_templates):
        # Randomly select complexity
        complexity = random.randint(*complexity_range)
        print(f"\rProcessing template {i+1}/{num_templates} (complexity {complexity})...", end="")
        
        # Create template
        template = FractalTemplate(complexity=complexity, dimensions=2, seed=seed+i)
        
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
        
        # Reconstruct template
        start_time = time.time()
        reconstructed = fingerprinter.reconstruct_template(fingerprint)
        reconstruction_time = time.time() - start_time
        
        # Measure similarity
        similarity_metrics = fingerprinter.measure_similarity(template, reconstructed)
        
        # Record results
        results['compression_ratios'].append(compression_ratio)
        results['similarities'].append(similarity_metrics)
        results['tesla_preservation'].append(similarity_metrics['tesla_preservation'])
        results['fibonacci_preservation'].append(similarity_metrics['fibonacci_preservation'])
        results['digital_root_stability'].append(similarity_metrics['digital_root_stability'])
        results['overall_similarity'].append(similarity_metrics['overall_similarity'])
        results['processing_times'].append(fingerprint_time + reconstruction_time)
        results['complexity_levels'].append(complexity)
    
    print("\nSimulation complete!")
    return results


def analyze_results(results):
    """Analyze the results of the simulation."""
    # Calculate averages
    avg_compression = sum(results['compression_ratios']) / len(results['compression_ratios'])
    avg_tesla = sum(results['tesla_preservation']) / len(results['tesla_preservation'])
    avg_fibonacci = sum(results['fibonacci_preservation']) / len(results['fibonacci_preservation'])
    avg_dr = sum(results['digital_root_stability']) / len(results['digital_root_stability'])
    avg_overall = sum(results['overall_similarity']) / len(results['overall_similarity'])
    avg_time = sum(results['processing_times']) / len(results['processing_times'])
    
    # Check if criteria are met
    criteria_met = {
        'compression_ratio': avg_compression >= 50,
        'tesla_preservation': avg_tesla >= 0.995,
        'digital_root_stability': avg_dr >= 0.998,
        'overall_similarity': avg_overall >= 0.92
    }
    
    # Results by complexity
    complexity_results = {}
    
    for i, complexity in enumerate(results['complexity_levels']):
        if complexity not in complexity_results:
            complexity_results[complexity] = {
                'compression_ratios': [],
                'tesla_preservation': [],
                'overall_similarity': [],
                'processing_times': []
            }
        
        complexity_results[complexity]['compression_ratios'].append(results['compression_ratios'][i])
        complexity_results[complexity]['tesla_preservation'].append(results['tesla_preservation'][i])
        complexity_results[complexity]['overall_similarity'].append(results['overall_similarity'][i])
        complexity_results[complexity]['processing_times'].append(results['processing_times'][i])
    
    # Calculate averages by complexity
    for complexity, data in complexity_results.items():
        data['avg_compression'] = sum(data['compression_ratios']) / len(data['compression_ratios'])
        data['avg_tesla'] = sum(data['tesla_preservation']) / len(data['tesla_preservation'])
        data['avg_overall'] = sum(data['overall_similarity']) / len(data['overall_similarity'])
        data['avg_time'] = sum(data['processing_times']) / len(data['processing_times'])
    
    # Compile analysis
    analysis = {
        'overall': {
            'avg_compression_ratio': avg_compression,
            'avg_tesla_preservation': avg_tesla,
            'avg_fibonacci_preservation': avg_fibonacci,
            'avg_digital_root_stability': avg_dr,
            'avg_overall_similarity': avg_overall,
            'avg_processing_time': avg_time
        },
        'by_complexity': complexity_results,
        'criteria_met': criteria_met,
        'all_criteria_met': all(criteria_met.values())
    }
    
    return analysis


def visualize_results(results, analysis):
    """Create visualizations of the results."""
    # Set up the plot
    plt.figure(figsize=(12, 8))
    plt.suptitle('Fractal Template Fingerprinting Simulation Results', fontsize=16)
    
    # 1. Compression Ratio
    plt.subplot(2, 2, 1)
    complexities = sorted(set(results['complexity_levels']))
    avg_compression_by_complexity = [analysis['by_complexity'][c]['avg_compression'] for c in complexities]
    
    plt.bar(complexities, avg_compression_by_complexity)
    plt.axhline(y=50, color='r', linestyle='--', label='Target: 50:1')
    plt.xlabel('Complexity Level')
    plt.ylabel('Compression Ratio')
    plt.title('Compression Ratio vs. Complexity')
    plt.legend()
    
    # 2. Tesla Preservation
    plt.subplot(2, 2, 2)
    avg_tesla_by_complexity = [analysis['by_complexity'][c]['avg_tesla'] for c in complexities]
    
    plt.bar(complexities, avg_tesla_by_complexity)
    plt.axhline(y=0.995, color='r', linestyle='--', label='Target: 99.5%')
    plt.xlabel('Complexity Level')
    plt.ylabel('Tesla Preservation')
    plt.title('Tesla Node Preservation vs. Complexity')
    plt.ylim(0.9, 1.01)
    plt.legend()
    
    # 3. Overall Similarity
    plt.subplot(2, 2, 3)
    avg_similarity_by_complexity = [analysis['by_complexity'][c]['avg_overall'] for c in complexities]
    
    plt.bar(complexities, avg_similarity_by_complexity)
    plt.axhline(y=0.92, color='r', linestyle='--', label='Target: 92%')
    plt.xlabel('Complexity Level')
    plt.ylabel('Overall Similarity')
    plt.title('Overall Similarity vs. Complexity')
    plt.ylim(0.8, 1.01)
    plt.legend()
    
    # 4. Processing Time
    plt.subplot(2, 2, 4)
    avg_time_by_complexity = [analysis['by_complexity'][c]['avg_time'] for c in complexities]
    
    plt.plot(complexities, avg_time_by_complexity, 'o-', label='Actual')
    
    # Add reference lines for scaling
    if len(complexities) > 1:
        base_time = avg_time_by_complexity[0]
        # Avoid division by zero by ensuring complexities[0] is at least 1
        first_complexity = max(1, complexities[0])
        
        # Create scaling reference lines
        linear_scale = [base_time * (c / first_complexity) for c in complexities]
        # Ensure we don't take log of zero
        log_scale = [base_time * (math.log(max(1, c)) / math.log(first_complexity)) for c in complexities]
        
        plt.plot(complexities, linear_scale, '--', label='Linear (O(n))')
        plt.plot(complexities, log_scale, '--', label='Logarithmic (O(log n))')
    
    plt.xlabel('Complexity Level')
    plt.ylabel('Processing Time (s)')
    plt.title('Processing Time vs. Complexity')
    plt.legend()
    
    # Adjust layout and save
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig("fractal_fingerprinting_results.png")
    print("Results visualization saved to 'fractal_fingerprinting_results.png'")
    
    # Summary text visualization
    plt.figure(figsize=(10, 6))
    plt.text(0.5, 0.5, 
        f"SIMULATION SUMMARY\n\n"
        f"Average Compression Ratio: {analysis['overall']['avg_compression_ratio']:.2f}:1\n"
        f"Average Tesla Node Preservation: {analysis['overall']['avg_tesla_preservation']:.4f}\n"
        f"Average Fibonacci Preservation: {analysis['overall']['avg_fibonacci_preservation']:.4f}\n"
        f"Average Digital Root Stability: {analysis['overall']['avg_digital_root_stability']:.4f}\n"
        f"Average Overall Similarity: {analysis['overall']['avg_overall_similarity']:.4f}\n"
        f"Average Processing Time: {analysis['overall']['avg_processing_time']:.4f}s\n\n"
        f"VALIDATION CRITERIA:\n"
        f"Compression Ratio (≥50:1): {'✓' if analysis['criteria_met']['compression_ratio'] else '✗'}\n"
        f"Tesla Preservation (≥99.5%): {'✓' if analysis['criteria_met']['tesla_preservation'] else '✗'}\n"
        f"Digital Root Stability (≥99.8%): {'✓' if analysis['criteria_met']['digital_root_stability'] else '✗'}\n"
        f"Overall Similarity (≥92%): {'✓' if analysis['criteria_met']['overall_similarity'] else '✗'}\n\n"
        f"OVERALL VALIDATION: {'✓ ALL CRITERIA MET' if analysis['all_criteria_met'] else '✗ SOME CRITERIA NOT MET'}",
        horizontalalignment='center',
        verticalalignment='center',
        fontsize=12,
        family='monospace'
    )
    plt.axis('off')
    plt.savefig("fractal_fingerprinting_summary.png")
    print("Summary visualization saved to 'fractal_fingerprinting_summary.png'")


def main():
    """Main function to run the simulation."""
    print(f"Starting simulation at {datetime.now()}")
    
    # Run simulation
    results = run_simulation(num_templates=15, complexity_range=(1, 5), seed=42)
    
    # Analyze results
    analysis = analyze_results(results)
    
    # Output results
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
    
    # Create visualizations
    visualize_results(results, analysis)
    
    print(f"\nSimulation completed at {datetime.now()}")
    return results, analysis


if __name__ == "__main__":
    main()