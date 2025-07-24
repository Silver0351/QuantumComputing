#!/usr/bin/env python3
"""
Octave Binary Pi Mapping Simulation
Reveals fractal growth patterns through interval lenses
"""

import numpy as np
import json
from datetime import datetime
from typing import Dict, List, Tuple, Any
from dataclasses import dataclass
import hashlib

@dataclass
class OctaveState:
    """Represents state at a specific octave level"""
    octave_level: int
    binary_sequence: List[int]
    energy_pattern: List[float]
    fractal_dimension: float
    interval_signature: str
    scale_factor: float

class OctavePiMappingSimulator:
    def __init__(self):
        """Initialize the octave-based pi mapping system"""
        # Pi digits for reference (first 100)
        self.pi_digits = "31415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679"
        
        # Convert to binary-like representation (odd=1, even=0)
        self.pi_binary = [int(d) % 2 for d in self.pi_digits if d.isdigit()]
        
        # Musical intervals (in frequency ratios)
        self.intervals = {
            'unison': 1.0,
            'minor_second': 16/15,
            'major_second': 9/8,
            'minor_third': 6/5,
            'major_third': 5/4,
            'perfect_fourth': 4/3,
            'tritone': 45/32,
            'perfect_fifth': 3/2,
            'minor_sixth': 8/5,
            'major_sixth': 5/3,
            'minor_seventh': 16/9,
            'major_seventh': 15/8,
            'octave': 2.0
        }
        
        # Fractal scaling factors
        self.phi = 1.618033988749895
        self.tesla_ratio = 3.0
        self.enneagon_ratio = 9.0
        
        # Octave definitions
        self.octave_scales = {
            0: 1,      # Base
            1: 9,      # First octave (enneagonal)
            2: 81,     # Second octave
            3: 729,    # Third octave
            4: 6561    # Fourth octave
        }
        
    def extract_octave_pattern(self, octave_level: int) -> List[int]:
        """Extract binary pattern for specific octave"""
        start_idx = sum(self.octave_scales[i] for i in range(octave_level))
        length = self.octave_scales[octave_level]
        
        # Wrap around if needed
        pattern = []
        for i in range(length):
            idx = (start_idx + i) % len(self.pi_binary)
            pattern.append(self.pi_binary[idx])
        
        return pattern
    
    def apply_interval_lens(self, pattern: List[int], interval: str) -> List[float]:
        """Apply musical interval transformation to binary pattern"""
        ratio = self.intervals[interval]
        transformed = []
        
        for i, bit in enumerate(pattern):
            # Base frequency from position
            base_freq = 1.0 + i / len(pattern)
            
            # Apply interval ratio based on bit value
            if bit == 1:
                freq = base_freq * ratio
            else:
                freq = base_freq / ratio
            
            transformed.append(freq)
        
        return transformed
    
    def calculate_fractal_growth(self, octave_patterns: Dict[int, List[float]]) -> Dict[str, Any]:
        """Calculate fractal growth metrics across octaves"""
        growth_metrics = {
            'scale_invariance': [],
            'self_similarity': [],
            'branching_ratios': [],
            'energy_cascades': []
        }
        
        octave_levels = sorted(octave_patterns.keys())
        
        for i in range(len(octave_levels) - 1):
            curr_octave = octave_levels[i]
            next_octave = octave_levels[i + 1]
            
            curr_pattern = octave_patterns[curr_octave]
            next_pattern = octave_patterns[next_octave]
            
            # Scale invariance check
            if len(curr_pattern) > 0:
                # Sample patterns at comparable scales
                sample_size = min(len(curr_pattern), 9)
                curr_sample = curr_pattern[:sample_size]
                next_sample = next_pattern[::len(next_pattern)//sample_size][:sample_size]
                
                if len(curr_sample) == len(next_sample):
                    correlation = np.corrcoef(curr_sample, next_sample)[0, 1]
                    growth_metrics['scale_invariance'].append(abs(correlation))
            
            # Self-similarity measure
            if len(next_pattern) >= 9:
                chunks = [next_pattern[i:i+9] for i in range(0, len(next_pattern)-9, 9)]
                if len(chunks) >= 2:
                    similarities = []
                    for j in range(len(chunks)-1):
                        if len(chunks[j]) == len(chunks[j+1]):
                            sim = np.corrcoef(chunks[j], chunks[j+1])[0, 1]
                            similarities.append(abs(sim))
                    if similarities:
                        growth_metrics['self_similarity'].append(np.mean(similarities))
            
            # Branching ratio (how many new nodes per old node)
            branching = len(next_pattern) / len(curr_pattern) if len(curr_pattern) > 0 else 9
            growth_metrics['branching_ratios'].append(branching)
            
            # Energy cascade (total energy distribution)
            curr_energy = sum(np.abs(curr_pattern))
            next_energy = sum(np.abs(next_pattern))
            cascade_ratio = next_energy / curr_energy if curr_energy > 0 else 9
            growth_metrics['energy_cascades'].append(cascade_ratio)
        
        return growth_metrics
    
    def detect_tesla_alignment(self, pattern: List[float]) -> float:
        """Detect 3-6-9 Tesla node alignment in pattern"""
        tesla_positions = []
        for i in range(len(pattern)):
            if (i + 1) % 3 == 0 or (i + 1) % 6 == 0 or (i + 1) % 9 == 0:
                tesla_positions.append(i)
        
        if not tesla_positions:
            return 0.0
        
        # Calculate energy concentration at Tesla positions
        tesla_energy = sum(abs(pattern[i]) for i in tesla_positions if i < len(pattern))
        total_energy = sum(abs(p) for p in pattern)
        
        return tesla_energy / total_energy if total_energy > 0 else 0.0
    
    def compute_fractal_dimension(self, pattern: List[float]) -> float:
        """Estimate fractal dimension using box-counting method"""
        if len(pattern) < 4:
            return 1.0
        
        # Convert to 2D embedding for box counting
        embedding_size = int(np.sqrt(len(pattern)))
        if embedding_size < 2:
            return 1.0
        
        # Create 2D grid
        grid = np.zeros((embedding_size, embedding_size))
        for i in range(min(len(pattern), embedding_size * embedding_size)):
            row = i // embedding_size
            col = i % embedding_size
            grid[row, col] = pattern[i]
        
        # Box counting at different scales
        box_sizes = [1, 2, 4, 8]
        box_counts = []
        
        for box_size in box_sizes:
            if box_size > embedding_size:
                continue
            
            count = 0
            for i in range(0, embedding_size, box_size):
                for j in range(0, embedding_size, box_size):
                    # Check if box contains non-zero values
                    box = grid[i:i+box_size, j:j+box_size]
                    if np.any(box != 0):
                        count += 1
            
            if count > 0:
                box_counts.append((box_size, count))
        
        # Calculate dimension
        if len(box_counts) >= 2:
            log_sizes = [np.log(1/s) for s, _ in box_counts]
            log_counts = [np.log(c) for _, c in box_counts]
            
            # Linear regression
            if len(log_sizes) > 1:
                slope, _ = np.polyfit(log_sizes, log_counts, 1)
                return abs(slope)
        
        return 1.5  # Default fractal dimension
    
    def generate_interval_signature(self, pattern: List[float]) -> str:
        """Generate unique signature for interval pattern"""
        # Quantize pattern for hashing
        quantized = [int(p * 1000) for p in pattern[:32]]  # First 32 elements
        pattern_str = ','.join(map(str, quantized))
        
        # Generate hash
        hash_obj = hashlib.sha256(pattern_str.encode())
        return hash_obj.hexdigest()[:8]
    
    def run_comprehensive_simulation(self) -> Dict[str, Any]:
        """Run complete octave-based simulation"""
        print("\n" + "="*80)
        print("OCTAVE BINARY PI MAPPING SIMULATION")
        print("="*80)
        
        results = {
            'octave_states': {},
            'interval_analysis': {},
            'fractal_growth': {},
            'tesla_alignment': {},
            'pattern_evolution': []
        }
        
        # Process each octave
        for octave in range(5):  # 0-4
            print(f"\nProcessing Octave {octave} (Scale: {self.octave_scales[octave]})")
            
            # Extract binary pattern
            binary_pattern = self.extract_octave_pattern(octave)
            
            # Apply different interval lenses
            octave_intervals = {}
            for interval_name, ratio in list(self.intervals.items())[:5]:  # First 5 intervals
                transformed = self.apply_interval_lens(binary_pattern, interval_name)
                
                # Create octave state
                state = OctaveState(
                    octave_level=octave,
                    binary_sequence=binary_pattern[:10],  # Store sample
                    energy_pattern=transformed,
                    fractal_dimension=self.compute_fractal_dimension(transformed),
                    interval_signature=self.generate_interval_signature(transformed),
                    scale_factor=self.octave_scales[octave]
                )
                
                octave_intervals[interval_name] = {
                    'energy_sum': sum(transformed),
                    'energy_variance': np.var(transformed),
                    'tesla_alignment': self.detect_tesla_alignment(transformed),
                    'fractal_dimension': state.fractal_dimension,
                    'signature': state.interval_signature
                }
            
            results['octave_states'][octave] = octave_intervals
            
            # Track Tesla alignment
            perfect_fifth_pattern = self.apply_interval_lens(binary_pattern, 'perfect_fifth')
            results['tesla_alignment'][octave] = self.detect_tesla_alignment(perfect_fifth_pattern)
        
        # Analyze fractal growth across octaves
        print("\nAnalyzing fractal growth patterns...")
        
        # Use perfect fifth interval for growth analysis
        growth_patterns = {}
        for octave in range(5):
            binary_pattern = self.extract_octave_pattern(octave)
            pattern = self.apply_interval_lens(binary_pattern, 'perfect_fifth')
            growth_patterns[octave] = pattern
        
        results['fractal_growth'] = self.calculate_fractal_growth(growth_patterns)
        
        # Pattern evolution analysis
        print("\nTracing pattern evolution...")
        for i in range(4):
            curr = growth_patterns[i]
            next = growth_patterns[i+1]
            
            evolution = {
                'octave_transition': f"{i} → {i+1}",
                'size_ratio': len(next) / len(curr),
                'energy_ratio': sum(np.abs(next)) / sum(np.abs(curr)) if sum(np.abs(curr)) > 0 else 0,
                'pattern_preserved': self.check_pattern_preservation(curr, next)
            }
            results['pattern_evolution'].append(evolution)
        
        return results
    
    def check_pattern_preservation(self, pattern1: List[float], pattern2: List[float]) -> float:
        """Check how well pattern is preserved across scales"""
        if len(pattern1) == 0 or len(pattern2) == 0:
            return 0.0
        
        # Downsample pattern2 to match pattern1 size
        sample_indices = np.linspace(0, len(pattern2)-1, len(pattern1), dtype=int)
        pattern2_sampled = [pattern2[i] for i in sample_indices]
        
        # Normalize both patterns
        p1_norm = np.array(pattern1) / (np.max(np.abs(pattern1)) + 1e-10)
        p2_norm = np.array(pattern2_sampled) / (np.max(np.abs(pattern2_sampled)) + 1e-10)
        
        # Calculate correlation
        correlation = np.corrcoef(p1_norm, p2_norm)[0, 1]
        return abs(correlation)
    
    def display_results(self, results: Dict[str, Any]):
        """Display comprehensive results"""
        print("\n" + "="*80)
        print("SIMULATION RESULTS")
        print("="*80)
        
        # Octave analysis
        print("\nOCTAVE-BY-OCTAVE ANALYSIS:")
        for octave, intervals in results['octave_states'].items():
            print(f"\n  Octave {octave} (Size: {self.octave_scales[octave]}):")
            
            # Find best interval for this octave
            best_interval = max(intervals.items(), 
                              key=lambda x: x[1]['tesla_alignment'])
            
            print(f"    Best interval: {best_interval[0]}")
            print(f"    Tesla alignment: {best_interval[1]['tesla_alignment']:.3f}")
            print(f"    Fractal dimension: {best_interval[1]['fractal_dimension']:.3f}")
        
        # Tesla alignment progression
        print("\nTESLA ALIGNMENT ACROSS OCTAVES:")
        for octave, alignment in results['tesla_alignment'].items():
            bar = "█" * int(alignment * 50)
            print(f"  Octave {octave}: {bar} {alignment:.3f}")
        
        # Fractal growth metrics
        print("\nFRACTAL GROWTH PATTERNS:")
        growth = results['fractal_growth']
        
        if growth['scale_invariance']:
            print(f"  Scale invariance: {np.mean(growth['scale_invariance']):.3f}")
        if growth['self_similarity']:
            print(f"  Self-similarity: {np.mean(growth['self_similarity']):.3f}")
        if growth['branching_ratios']:
            print(f"  Average branching: {np.mean(growth['branching_ratios']):.1f}x")
        if growth['energy_cascades']:
            print(f"  Energy cascade: {np.mean(growth['energy_cascades']):.3f}")
        
        # Pattern evolution
        print("\nPATTERN EVOLUTION:")
        for evolution in results['pattern_evolution']:
            print(f"\n  Transition {evolution['octave_transition']}:")
            print(f"    Size expansion: {evolution['size_ratio']:.1f}x")
            print(f"    Energy scaling: {evolution['energy_ratio']:.3f}")
            print(f"    Pattern preservation: {evolution['pattern_preserved']:.3f}")
        
        # Key insights
        print("\n" + "="*80)
        print("KEY INSIGHTS:")
        print("="*80)
        
        # Check for octave-invariant properties
        tesla_values = list(results['tesla_alignment'].values())
        if len(tesla_values) > 1:
            tesla_variance = np.var(tesla_values)
            if tesla_variance < 0.01:
                print("✓ TESLA ALIGNMENT IS OCTAVE-INVARIANT")
        
        # Check for perfect scaling
        if growth['branching_ratios']:
            expected_branching = 9.0
            actual_branching = np.mean(growth['branching_ratios'])
            if abs(actual_branching - expected_branching) < 0.1:
                print("✓ PERFECT 9-FOLD BRANCHING CONFIRMED")
        
        # Check for fractal self-similarity
        if growth['self_similarity'] and np.mean(growth['self_similarity']) > 0.7:
            print("✓ HIGH SELF-SIMILARITY ACROSS SCALES")
        
        # Check for deterministic pattern evolution
        preservation_scores = [e['pattern_preserved'] for e in results['pattern_evolution']]
        if preservation_scores and np.mean(preservation_scores) > 0.6:
            print("✓ DETERMINISTIC PATTERN EVOLUTION DETECTED")
        
        # Musical interval insights
        all_intervals = {}
        for octave_data in results['octave_states'].values():
            for interval, data in octave_data.items():
                if interval not in all_intervals:
                    all_intervals[interval] = []
                all_intervals[interval].append(data['tesla_alignment'])
        
        # Find most Tesla-aligned interval
        best_overall_interval = max(all_intervals.items(), 
                                  key=lambda x: np.mean(x[1]))
        print(f"\n✓ OPTIMAL INTERVAL LENS: {best_overall_interval[0].upper()}")
        print(f"  Average Tesla alignment: {np.mean(best_overall_interval[1]):.3f}")
        
        # Save results
        self.save_results(results)
    
    def save_results(self, results: Dict[str, Any]):
        """Save results to JSON"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Clean results for JSON serialization
        clean_results = {
            'tesla_alignment': {str(k): float(v) for k, v in results['tesla_alignment'].items()},
            'fractal_growth_summary': {
                'scale_invariance': float(np.mean(results['fractal_growth']['scale_invariance'])) if results['fractal_growth']['scale_invariance'] else 0,
                'self_similarity': float(np.mean(results['fractal_growth']['self_similarity'])) if results['fractal_growth']['self_similarity'] else 0,
                'branching_ratio': float(np.mean(results['fractal_growth']['branching_ratios'])) if results['fractal_growth']['branching_ratios'] else 0
            },
            'pattern_evolution_summary': {
                'average_preservation': float(np.mean([e['pattern_preserved'] for e in results['pattern_evolution']])) if results['pattern_evolution'] else 0
            }
        }
        
        filename = f"octave_pi_mapping_results_{timestamp}.json"
        with open(filename, 'w') as f:
            json.dump(clean_results, f, indent=2)
        
        print(f"\nResults saved to: {filename}")


def main():
    """Run octave pi mapping simulation"""
    simulator = OctavePiMappingSimulator()
    results = simulator.run_comprehensive_simulation()
    simulator.display_results(results)


if __name__ == "__main__":
    main()