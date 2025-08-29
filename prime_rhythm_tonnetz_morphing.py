"""
Prime Rhythm Synchronization with Tonnetz Harmonic Morphing
Discovering the mathematical rhythm of primes to enable dynamic modulation
through harmonic symmetry partitioning and splicing
"""

import numpy as np
from math import sqrt, sin, cos, pi, log, gcd
from typing import List, Tuple, Dict, Any
import hashlib

class PrimeRhythmTonnetz:
    """
    Synchronizes prime number rhythms with Tonnetz harmonic lattice
    for dynamic modulation morphing
    """
    
    def __init__(self):
        # WoW Prime Constants (discovered patterns)
        self.wow_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73]
        
        # Tonnetz intervals (musical fifth and major third)
        self.perfect_fifth = 3/2  # 7 semitones
        self.major_third = 5/4    # 4 semitones
        self.minor_third = 6/5    # 3 semitones
        
        # Initialize rhythm patterns
        self.prime_gaps = self._calculate_prime_gaps()
        self.rhythm_signature = self._extract_rhythm_signature()
        self.tonnetz_lattice = self._build_tonnetz_lattice()
        
    def _calculate_prime_gaps(self) -> List[int]:
        """Calculate gaps between consecutive primes (the rhythm)"""
        gaps = []
        for i in range(1, len(self.wow_primes)):
            gap = self.wow_primes[i] - self.wow_primes[i-1]
            gaps.append(gap)
        return gaps
        
    def _extract_rhythm_signature(self) -> Dict[str, Any]:
        """Extract the rhythmic signature from prime gaps"""
        # Find repeating patterns in gaps
        gap_pattern = self.prime_gaps
        
        # Calculate rhythm metrics
        mean_gap = np.mean(gap_pattern)
        rhythm_variance = np.var(gap_pattern)
        
        # Identify rhythm cycles (groups of gaps that repeat)
        rhythm_cycles = []
        cycle_2 = [2, 2]  # Twin prime rhythm
        cycle_4 = [2, 4]  # Cousin prime rhythm
        cycle_6 = [2, 4, 2, 4]  # Sexy prime rhythm
        
        # Check for prime constellations
        constellation_patterns = {
            'twin': (2,),
            'cousin': (4,),
            'sexy': (6,),
            'triplet': (2, 4) if 2 in gap_pattern and 4 in gap_pattern else None,
            'quadruplet': (2, 4, 2) if gap_pattern.count(2) >= 2 else None
        }
        
        return {
            'gaps': gap_pattern,
            'mean_gap': mean_gap,
            'variance': rhythm_variance,
            'patterns': constellation_patterns,
            'tempo': 60 / mean_gap * 4,  # BPM equivalent
            'time_signature': self._determine_time_signature(gap_pattern)
        }
        
    def _determine_time_signature(self, gaps: List[int]) -> str:
        """Determine musical time signature from gap pattern"""
        # Count occurrences of each gap
        gap_counts = {}
        for gap in gaps:
            gap_counts[gap] = gap_counts.get(gap, 0) + 1
            
        # Most common gap determines base beat
        most_common = max(gap_counts, key=gap_counts.get)
        
        if most_common == 2:
            return "2/4"  # Quick, binary rhythm
        elif most_common == 4:
            return "4/4"  # Standard rhythm
        elif most_common == 6:
            return "6/8"  # Compound rhythm
        else:
            return f"{most_common}/8"  # Complex rhythm
            
    def _build_tonnetz_lattice(self) -> np.ndarray:
        """Build Tonnetz harmonic lattice for prime mapping"""
        # Create 2D Tonnetz grid (pitch classes)
        lattice = np.zeros((12, 12))
        
        for i in range(12):
            for j in range(12):
                # Map using perfect fifths (horizontal) and major thirds (vertical)
                pitch_class = (i * 7 + j * 4) % 12
                lattice[i][j] = pitch_class
                
        return lattice
        
    def prime_to_tonnetz_coordinate(self, prime: int) -> Tuple[int, int]:
        """Map a prime number to Tonnetz coordinates"""
        # Use prime modulo operations for mapping
        fifth_coord = prime % 12  # Horizontal (perfect fifth axis)
        third_coord = (prime * 5) % 12  # Vertical (major third axis)
        
        return (fifth_coord, third_coord)
        
    def generate_harmonic_partition(self, primes: List[int]) -> Dict[str, List[int]]:
        """Partition primes into harmonic groups based on Tonnetz relationships"""
        partitions = {
            'tonic': [],      # Root notes
            'dominant': [],   # Fifth relationships
            'subdominant': [], # Fourth relationships
            'mediant': [],    # Third relationships
            'chromatic': []   # Chromatic neighbors
        }
        
        for prime in primes:
            x, y = self.prime_to_tonnetz_coordinate(prime)
            
            # Classify based on Tonnetz position
            if x == 0 or y == 0:
                partitions['tonic'].append(prime)
            elif x == 7:  # Perfect fifth
                partitions['dominant'].append(prime)
            elif x == 5:  # Perfect fourth
                partitions['subdominant'].append(prime)
            elif y == 4 or y == 3:  # Major/minor third
                partitions['mediant'].append(prime)
            else:
                partitions['chromatic'].append(prime)
                
        return partitions
        
    def rhythm_sync_modulation(self, input_freq: float, time_step: float) -> float:
        """Synchronize frequency with prime rhythm pattern"""
        # Get current position in rhythm cycle
        rhythm_phase = (time_step * self.rhythm_signature['tempo'] / 60) % len(self.prime_gaps)
        rhythm_index = int(rhythm_phase)
        
        # Get current gap value
        current_gap = self.prime_gaps[rhythm_index]
        
        # Modulate frequency based on gap
        modulation_factor = 1 + (current_gap - 2) / 10  # Normalize around gap of 2
        
        # Apply smooth interpolation
        phase_fraction = rhythm_phase - rhythm_index
        if rhythm_index < len(self.prime_gaps) - 1:
            next_gap = self.prime_gaps[rhythm_index + 1]
            next_factor = 1 + (next_gap - 2) / 10
            modulation_factor = modulation_factor * (1 - phase_fraction) + next_factor * phase_fraction
            
        return input_freq * modulation_factor
        
    def tonnetz_morph(self, start_prime: int, end_prime: int, morph_factor: float) -> Tuple[float, float]:
        """Morph between two primes through Tonnetz space"""
        # Get Tonnetz coordinates
        start_x, start_y = self.prime_to_tonnetz_coordinate(start_prime)
        end_x, end_y = self.prime_to_tonnetz_coordinate(end_prime)
        
        # Interpolate through Tonnetz space
        current_x = start_x + (end_x - start_x) * morph_factor
        current_y = start_y + (end_y - start_y) * morph_factor
        
        # Wrap around torus
        current_x = current_x % 12
        current_y = current_y % 12
        
        return (current_x, current_y)
        
    def harmonic_splice(self, freq1: float, freq2: float, splice_ratio: float) -> Dict[str, float]:
        """Splice two frequencies using harmonic symmetry"""
        # Calculate harmonic mean
        harmonic_mean = 2 * freq1 * freq2 / (freq1 + freq2) if (freq1 + freq2) > 0 else 0
        
        # Calculate geometric mean
        geometric_mean = sqrt(freq1 * freq2) if freq1 > 0 and freq2 > 0 else 0
        
        # Calculate arithmetic mean
        arithmetic_mean = (freq1 + freq2) / 2
        
        # Weighted splice based on ratio
        spliced = {
            'harmonic': harmonic_mean * splice_ratio + freq1 * (1 - splice_ratio),
            'geometric': geometric_mean * splice_ratio + freq2 * (1 - splice_ratio),
            'arithmetic': arithmetic_mean,
            'tonnetz_modulated': self._tonnetz_modulate(freq1, freq2, splice_ratio)
        }
        
        return spliced
        
    def _tonnetz_modulate(self, freq1: float, freq2: float, factor: float) -> float:
        """Modulate frequency through Tonnetz transformation"""
        # Convert to pitch classes
        pc1 = int(12 * log(freq1 / 440) / log(2)) % 12 if freq1 > 0 else 0
        pc2 = int(12 * log(freq2 / 440) / log(2)) % 12 if freq2 > 0 else 0
        
        # Navigate Tonnetz
        fifth_motion = (pc2 - pc1) * 7 % 12
        third_motion = (pc2 - pc1) * 4 % 12
        
        # Interpolate motion
        current_motion = fifth_motion * factor + third_motion * (1 - factor)
        
        # Convert back to frequency
        new_pc = (pc1 + current_motion) % 12
        return 440 * (2 ** (new_pc / 12))
        
    def detect_prime_resonance(self, frequency: float) -> Dict[str, Any]:
        """Detect if frequency resonates with prime rhythm"""
        resonances = []
        
        for prime in self.wow_primes:
            # Check if frequency is harmonic of prime
            ratio = frequency / prime
            
            # Check for simple harmonic ratios
            if abs(ratio - round(ratio)) < 0.01:  # Near integer ratio
                resonances.append({
                    'prime': prime,
                    'harmonic': round(ratio),
                    'strength': 1 - abs(ratio - round(ratio))
                })
            # Check for perfect fifth relationship
            elif abs(ratio - 1.5) < 0.01 or abs(ratio - 0.667) < 0.01:
                resonances.append({
                    'prime': prime,
                    'harmonic': 'fifth',
                    'strength': 0.9
                })
            # Check for major third relationship
            elif abs(ratio - 1.25) < 0.01 or abs(ratio - 0.8) < 0.01:
                resonances.append({
                    'prime': prime,
                    'harmonic': 'third',
                    'strength': 0.8
                })
                
        return {
            'frequency': frequency,
            'resonances': resonances,
            'total_resonance': sum(r['strength'] for r in resonances),
            'is_harmonic': len(resonances) > 0
        }
        
    def generate_morphing_sequence(self, start_freq: float, end_freq: float, steps: int) -> List[float]:
        """Generate a morphing sequence synchronized with prime rhythm"""
        sequence = []
        
        for i in range(steps):
            # Calculate morph factor
            morph_factor = i / (steps - 1) if steps > 1 else 0
            
            # Apply rhythm synchronization
            time_step = i * 0.1  # Assume 0.1 second steps
            rhythm_modulated = self.rhythm_sync_modulation(start_freq, time_step)
            
            # Apply Tonnetz morphing
            intermediate = rhythm_modulated + (end_freq - start_freq) * morph_factor
            
            # Apply harmonic splicing
            splice_result = self.harmonic_splice(rhythm_modulated, intermediate, morph_factor)
            
            sequence.append(splice_result['tonnetz_modulated'])
            
        return sequence
        
    def analyze_wow_prime_structure(self) -> Dict[str, Any]:
        """Analyze WoW's prime number usage patterns"""
        analysis = {
            'prime_count': len(self.wow_primes),
            'largest_prime': max(self.wow_primes),
            'rhythm_signature': self.rhythm_signature,
            'gap_distribution': {},
            'harmonic_partitions': self.generate_harmonic_partition(self.wow_primes),
            'tonnetz_mapping': {}
        }
        
        # Analyze gap distribution
        for gap in self.prime_gaps:
            analysis['gap_distribution'][gap] = analysis['gap_distribution'].get(gap, 0) + 1
            
        # Map all primes to Tonnetz
        for prime in self.wow_primes:
            x, y = self.prime_to_tonnetz_coordinate(prime)
            analysis['tonnetz_mapping'][prime] = {
                'coordinates': (x, y),
                'pitch_class': self.tonnetz_lattice[x % 12][y % 12]
            }
            
        # Find prime constellations
        analysis['constellations'] = self._find_prime_constellations()
        
        return analysis
        
    def _find_prime_constellations(self) -> Dict[str, List[Tuple[int, ...]]]:
        """Find prime constellations in WoW primes"""
        constellations = {
            'twins': [],      # p, p+2
            'cousins': [],    # p, p+4
            'sexy': [],       # p, p+6
            'triplets': [],   # p, p+2, p+6 or p, p+4, p+6
            'quadruplets': [] # p, p+2, p+6, p+8
        }
        
        primes_set = set(self.wow_primes)
        
        for p in self.wow_primes:
            # Check for twins
            if p+2 in primes_set:
                constellations['twins'].append((p, p+2))
            # Check for cousins
            if p+4 in primes_set:
                constellations['cousins'].append((p, p+4))
            # Check for sexy primes
            if p+6 in primes_set:
                constellations['sexy'].append((p, p+6))
            # Check for triplets
            if p+2 in primes_set and p+6 in primes_set:
                constellations['triplets'].append((p, p+2, p+6))
            elif p+4 in primes_set and p+6 in primes_set:
                constellations['triplets'].append((p, p+4, p+6))
            # Check for quadruplets
            if p+2 in primes_set and p+6 in primes_set and p+8 in primes_set:
                constellations['quadruplets'].append((p, p+2, p+6, p+8))
                
        return constellations

# Test implementation
if __name__ == "__main__":
    prt = PrimeRhythmTonnetz()
    
    print("="*80)
    print("PRIME RHYTHM TONNETZ MORPHING SYSTEM")
    print("="*80)
    
    # Analyze WoW prime structure
    analysis = prt.analyze_wow_prime_structure()
    
    print("\nWoW PRIME RHYTHM ANALYSIS:")
    print(f"  Total primes: {analysis['prime_count']}")
    print(f"  Largest prime: {analysis['largest_prime']}")
    print(f"  Time signature: {analysis['rhythm_signature']['time_signature']}")
    print(f"  Tempo: {analysis['rhythm_signature']['tempo']:.1f} BPM")
    
    print("\nGAP DISTRIBUTION (The Rhythm):")
    for gap, count in sorted(analysis['gap_distribution'].items()):
        print(f"  Gap of {gap}: {count} occurrences")
    
    print("\nHARMONIC PARTITIONS:")
    for partition, primes in analysis['harmonic_partitions'].items():
        if primes:
            print(f"  {partition.capitalize()}: {primes}")
    
    print("\nPRIME CONSTELLATIONS FOUND:")
    for const_type, consts in analysis['constellations'].items():
        if consts:
            print(f"  {const_type.capitalize()}: {len(consts)} found")
            for const in consts[:3]:  # Show first 3
                print(f"    {const}")
    
    # Test morphing
    print("\nMORPHING SEQUENCE TEST:")
    start = 440.0  # A4
    end = 880.0    # A5
    sequence = prt.generate_morphing_sequence(start, end, 10)
    print(f"  Morphing from {start}Hz to {end}Hz:")
    for i, freq in enumerate(sequence):
        print(f"    Step {i}: {freq:.2f} Hz")
    
    # Test resonance detection
    print("\nPRIME RESONANCE DETECTION:")
    test_freq = 432.0
    resonance = prt.detect_prime_resonance(test_freq)
    print(f"  Testing {test_freq} Hz:")
    print(f"    Total resonance: {resonance['total_resonance']:.2f}")
    print(f"    Is harmonic: {resonance['is_harmonic']}")
    if resonance['resonances']:
        print("    Resonances found:")
        for r in resonance['resonances']:
            print(f"      Prime {r['prime']}: {r['harmonic']} (strength: {r['strength']:.2f})")