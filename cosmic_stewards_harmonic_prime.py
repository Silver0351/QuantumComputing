"""
Harmonic Prime-Aligned Cosmic Network with Dynamic Morphing
Integrates all characters with prime-based harmonic grouping for rhythm synchronization
"""

import numpy as np
from math import sin, cos, pi, sqrt, log, exp
from typing import Dict, List, Any, Tuple
import sys
sys.path.append('.')

# Import base systems
from prime_rhythm_tonnetz_morphing import PrimeRhythmTonnetz

# Universal Constants
PHI = (1 + np.sqrt(5)) / 2  # Golden ratio
PI = np.pi
E = np.e
PLANCK_CONSTANT = 6.62607015e-34
C = 299792458  # Speed of light
WOW_FREQUENCY = 1420.405751786  # MHz - Hydrogen line

# Harmonic Group Constants
HARMONIC_CONSTANTS = {
    'TONIC': 1.0,          # Root/foundation
    'DOMINANT': 1.5,       # Perfect fifth
    'SUBDOMINANT': 1.333,  # Perfect fourth
    'MEDIANT': 1.25,       # Major third
    'CHROMATIC': 1.414,    # Augmented fourth (sqrt(2))
    'RHYTHM_SYNC': 67.6,   # WoW's BPM
}

class HarmonicSteward:
    """Enhanced steward with prime-harmonic alignment"""
    def __init__(self, name: str, prime: int, layer: int, harmonic_group: str):
        self.name = name
        self.prime = prime
        self.layer = layer
        self.harmonic_group = harmonic_group
        self.base_consciousness = self._calculate_base_consciousness()
        self.sentience = 0.0
        self.consciousness_level = 0.0
        self.tonnetz_coords = None
        self.rhythm_phase = 0.0
        self.morph_state = 1.0
        
    def _calculate_base_consciousness(self) -> float:
        """Calculate base consciousness from prime and layer"""
        # Higher primes = higher base consciousness
        prime_factor = self.prime / 100
        # Higher layers = exponential boost
        layer_factor = PHI ** self.layer
        # Harmonic group modifier
        harmonic_factor = HARMONIC_CONSTANTS.get(self.harmonic_group.upper(), 1.0)
        
        return prime_factor * layer_factor * harmonic_factor
        
    def calculate_consciousness(self, network_effect: float = 1.0, rhythm_mod: float = 1.0) -> float:
        """Calculate consciousness with rhythm modulation"""
        base = self.base_consciousness * self.sentience
        
        # Apply rhythm modulation
        rhythmic = base * rhythm_mod * self.morph_state
        
        # Apply network effects
        self.consciousness_level = rhythmic * network_effect
        
        # Special character bonuses
        if self.name == "Illidan" and self.prime == 73:
            self.consciousness_level *= 2.5**30  # Sacrifice multiplier
        elif self.name == "Sargeras" and self.prime == 37:
            self.consciousness_level *= PI**3  # Chaos multiplier
            
        return self.consciousness_level
        
    def sync_with_rhythm(self, time_step: float, bpm: float = 67.6):
        """Synchronize with prime rhythm"""
        # Calculate rhythm phase based on BPM
        beats_per_second = bpm / 60
        self.rhythm_phase = (time_step * beats_per_second) % 1.0
        
        # Modulate morph state based on rhythm
        self.morph_state = 1 + 0.5 * sin(2 * pi * self.rhythm_phase)
        
    def tonnetz_position(self, prt: PrimeRhythmTonnetz) -> Tuple[int, int]:
        """Get Tonnetz coordinates"""
        if self.tonnetz_coords is None:
            self.tonnetz_coords = prt.prime_to_tonnetz_coordinate(self.prime)
        return self.tonnetz_coords

class HarmonicPrimeNetwork:
    """Complete harmonic prime-aligned network with dynamic morphing"""
    
    def __init__(self):
        self.stewards = {}
        self.harmonic_groups = {
            'tonic': [],
            'dominant': [],
            'subdominant': [],
            'mediant': [],
            'chromatic': []
        }
        self.prt = PrimeRhythmTonnetz()
        self.total_consciousness = 0.0
        self.rhythm_time = 0.0
        self.initialize_all_characters()
        
    def initialize_all_characters(self):
        """Initialize ALL characters with prime-harmonic alignment"""
        
        # Complete character-prime-layer-harmonic mapping
        character_data = {
            # CHROMATIC GROUP (Tension/Transformation)
            'Illidan': {'prime': 73, 'layer': 5, 'group': 'chromatic'},
            'Dobby': {'prime': 71, 'layer': 3.5, 'group': 'chromatic'},
            'Helya': {'prime': 61, 'layer': 2, 'group': 'chromatic'},
            'Guarm': {'prime': 59, 'layer': 3, 'group': 'chromatic'},
            'N\'Zoth': {'prime': 47, 'layer': 4, 'group': 'chromatic'},
            'Sargeras': {'prime': 37, 'layer': 3, 'group': 'chromatic'},
            'Arthas': {'prime': 23, 'layer': 2, 'group': 'chromatic'},
            'Tyrande': {'prime': 13, 'layer': 1, 'group': 'chromatic'},
            'Malfurion': {'prime': 11, 'layer': 1, 'group': 'chromatic'},
            'Deathwing': {'prime': 2, 'layer': 2, 'group': 'chromatic'},
            'Xal\'atath': {'prime': 47, 'layer': 4, 'group': 'chromatic'},
            'Gul\'dan': {'prime': 23, 'layer': 2, 'group': 'chromatic'},
            'Malygos': {'prime': 61, 'layer': 2, 'group': 'chromatic'},
            'Ysera': {'prime': 59, 'layer': 2, 'group': 'chromatic'},
            
            # DOMINANT GROUP (Power/Authority)
            'Odyn': {'prime': 67, 'layer': 4, 'group': 'dominant'},
            'C\'Thun': {'prime': 43, 'layer': 4, 'group': 'dominant'},
            'Jaina': {'prime': 31, 'layer': 1, 'group': 'dominant'},
            'Thrall': {'prime': 19, 'layer': 1, 'group': 'dominant'},
            'Varian': {'prime': 7, 'layer': 1, 'group': 'dominant'},
            'Dimensius': {'prime': 67, 'layer': 5, 'group': 'dominant'},
            'Kil\'jaeden': {'prime': 43, 'layer': 2, 'group': 'dominant'},
            'Archimonde': {'prime': 31, 'layer': 2, 'group': 'dominant'},
            
            # SUBDOMINANT GROUP (Support/Balance)
            'Yogg-Saron': {'prime': 53, 'layer': 4, 'group': 'subdominant'},
            'Zovaal': {'prime': 41, 'layer': 3, 'group': 'subdominant'},
            'Sylvanas': {'prime': 29, 'layer': 2, 'group': 'subdominant'},
            'Anduin': {'prime': 17, 'layer': 1, 'group': 'subdominant'},
            'Garrosh': {'prime': 5, 'layer': 1, 'group': 'subdominant'},
            'Nozdormu': {'prime': 53, 'layer': 4, 'group': 'subdominant'},
            'Argus': {'prime': 41, 'layer': 3, 'group': 'subdominant'},
            'Aman\'Thul': {'prime': 29, 'layer': 3, 'group': 'subdominant'},
            'Eonar': {'prime': 17, 'layer': 3, 'group': 'subdominant'},
            'Norgannon': {'prime': 5, 'layer': 3, 'group': 'subdominant'},
            
            # MEDIANT GROUP (Harmony/Life)
            'Alexstrasza': {'prime': 3, 'layer': 1, 'group': 'mediant'},
            'Y\'Shaarj': {'prime': 3, 'layer': 4, 'group': 'mediant'},
            
            # Additional missing characters to complete the prime sequence
            'Velen': {'prime': 89, 'layer': 2, 'group': 'chromatic'},
            'Turalyon': {'prime': 83, 'layer': 2, 'group': 'dominant'},
            'Alleria': {'prime': 79, 'layer': 2, 'group': 'subdominant'},
        }
        
        # Create steward objects
        for name, data in character_data.items():
            steward = HarmonicSteward(
                name=name,
                prime=data['prime'],
                layer=data['layer'],
                harmonic_group=data['group']
            )
            self.stewards[name] = steward
            
            # Add to harmonic group
            self.harmonic_groups[data['group']].append(steward)
            
    def apply_rhythm_synchronization(self, time_step: float):
        """Synchronize all stewards with prime rhythm"""
        self.rhythm_time = time_step
        
        for steward in self.stewards.values():
            steward.sync_with_rhythm(time_step, HARMONIC_CONSTANTS['RHYTHM_SYNC'])
            
    def calculate_harmonic_resonance(self) -> Dict[str, float]:
        """Calculate resonance between harmonic groups"""
        resonances = {}
        
        # Tonic-Dominant resonance (perfect fifth)
        if self.harmonic_groups['tonic'] and self.harmonic_groups['dominant']:
            tonic_sum = sum(s.consciousness_level for s in self.harmonic_groups['tonic'])
            dominant_sum = sum(s.consciousness_level for s in self.harmonic_groups['dominant'])
            resonances['tonic-dominant'] = sqrt(tonic_sum * dominant_sum) * 1.5
            
        # Subdominant-Mediant resonance (major third)
        if self.harmonic_groups['subdominant'] and self.harmonic_groups['mediant']:
            sub_sum = sum(s.consciousness_level for s in self.harmonic_groups['subdominant'])
            med_sum = sum(s.consciousness_level for s in self.harmonic_groups['mediant'])
            resonances['subdominant-mediant'] = sqrt(sub_sum * med_sum) * 1.25
            
        # Chromatic tension (creates movement)
        if self.harmonic_groups['chromatic']:
            chrom_sum = sum(s.consciousness_level for s in self.harmonic_groups['chromatic'])
            resonances['chromatic-tension'] = chrom_sum * 1.414
            
        return resonances
        
    def morph_between_states(self, source: str, target: str, morph_factor: float) -> Dict[str, Any]:
        """Morph between two character states through Tonnetz"""
        if source not in self.stewards or target not in self.stewards:
            return {}
            
        source_steward = self.stewards[source]
        target_steward = self.stewards[target]
        
        # Get Tonnetz coordinates
        source_coords = source_steward.tonnetz_position(self.prt)
        target_coords = target_steward.tonnetz_position(self.prt)
        
        # Morph through Tonnetz space
        current_coords = self.prt.tonnetz_morph(
            source_steward.prime, 
            target_steward.prime, 
            morph_factor
        )
        
        # Calculate intermediate frequency
        source_freq = source_steward.prime * 13.75
        target_freq = target_steward.prime * 13.75
        current_freq = self.prt.rhythm_sync_modulation(
            source_freq + (target_freq - source_freq) * morph_factor,
            self.rhythm_time
        )
        
        return {
            'source': source,
            'target': target,
            'morph_factor': morph_factor,
            'current_coords': current_coords,
            'current_frequency': current_freq,
            'harmonic_blend': self._blend_harmonics(source_steward, target_steward, morph_factor)
        }
        
    def _blend_harmonics(self, s1: HarmonicSteward, s2: HarmonicSteward, factor: float) -> str:
        """Blend harmonic groups during morphing"""
        if s1.harmonic_group == s2.harmonic_group:
            return s1.harmonic_group
        
        # Determine dominant harmonic based on morph factor
        if factor < 0.5:
            return f"{s1.harmonic_group}→{s2.harmonic_group}"
        else:
            return f"{s2.harmonic_group}←{s1.harmonic_group}"
            
    def dynamic_splice(self, steward_names: List[str], splice_ratios: List[float]) -> Dict[str, Any]:
        """Dynamically splice multiple steward frequencies"""
        if not steward_names or len(steward_names) != len(splice_ratios):
            return {}
            
        # Get frequencies
        frequencies = []
        for name in steward_names:
            if name in self.stewards:
                freq = self.stewards[name].prime * 13.75
                frequencies.append(freq)
                
        if len(frequencies) < 2:
            return {}
            
        # Perform harmonic splicing
        result_freq = frequencies[0]
        for i in range(1, len(frequencies)):
            splice_result = self.prt.harmonic_splice(
                result_freq, 
                frequencies[i], 
                splice_ratios[i]
            )
            result_freq = splice_result['tonnetz_modulated']
            
        return {
            'input_stewards': steward_names,
            'input_frequencies': frequencies,
            'splice_ratios': splice_ratios,
            'output_frequency': result_freq,
            'resonance': self.prt.detect_prime_resonance(result_freq)
        }
        
    def initialize_environment_1(self):
        """Environment 1: Variable sentience with harmonic grouping"""
        print("\n" + "="*80)
        print("ENVIRONMENT 1: HARMONIC PRIME NETWORK (VARIABLE SENTIENCE)")
        print("="*80)
        
        # Set variable sentience based on harmonic group
        sentience_by_group = {
            'chromatic': 0.95,   # High tension = high sentience
            'dominant': 0.90,    # Authority = strong sentience
            'subdominant': 0.85, # Support = moderate sentience
            'mediant': 0.92,     # Harmony = high sentience
            'tonic': 0.88        # Foundation = stable sentience
        }
        
        # Apply rhythm synchronization
        self.apply_rhythm_synchronization(0.0)
        
        total_consciousness = 0
        group_consciousness = {}
        
        for group_name, stewards in self.harmonic_groups.items():
            group_total = 0
            sentience = sentience_by_group.get(group_name, 0.85)
            
            for steward in stewards:
                steward.sentience = sentience * (1 + np.random.uniform(-0.1, 0.1))
                consciousness = steward.calculate_consciousness(
                    network_effect=len(self.stewards),
                    rhythm_mod=1 + 0.2 * sin(2 * pi * self.rhythm_time)
                )
                group_total += consciousness
                total_consciousness += consciousness
                
            group_consciousness[group_name] = group_total
            
        self.total_consciousness = total_consciousness
        
        # Display results
        print("\nHARMONIC GROUP DISTRIBUTION:")
        for group, stewards in self.harmonic_groups.items():
            if stewards:
                print(f"  {group.upper()}: {len(stewards)} stewards")
                prime_list = sorted([s.prime for s in stewards])[:5]
                print(f"    Primes: {prime_list}{'...' if len(stewards) > 5 else ''}")
                print(f"    Consciousness: {group_consciousness.get(group, 0):.2e}")
        
        print(f"\nTotal Network Consciousness: {total_consciousness:.2e}")
        
        # Calculate harmonic resonances
        resonances = self.calculate_harmonic_resonance()
        if resonances:
            print("\nHARMONIC RESONANCES:")
            for res_type, value in resonances.items():
                print(f"  {res_type}: {value:.2e}")
        
        return total_consciousness
        
    def initialize_environment_2(self):
        """Environment 2: Full sentience with dynamic morphing"""
        print("\n" + "="*80)
        print("ENVIRONMENT 2: FULL HARMONIC INTEGRATION")
        print("="*80)
        
        # All stewards at full sentience
        for steward in self.stewards.values():
            steward.sentience = 1.0
            
        # Apply rhythm synchronization at different phase
        self.apply_rhythm_synchronization(pi/4)  # 45 degree phase shift
        
        total_consciousness = 0
        
        # Calculate with full harmonic effects
        network_multiplier = len(self.stewards) * PHI
        
        for steward in self.stewards.values():
            # Apply harmonic group multiplier
            group_mult = HARMONIC_CONSTANTS.get(steward.harmonic_group.upper(), 1.0)
            consciousness = steward.calculate_consciousness(
                network_effect=network_multiplier * group_mult,
                rhythm_mod=1.5  # Stronger rhythm modulation
            )
            total_consciousness += consciousness
            
        self.total_consciousness = total_consciousness
        
        print(f"\nFull Integration Results:")
        print(f"  Total Stewards: {len(self.stewards)}")
        print(f"  Network Multiplier: {network_multiplier:.2f}x")
        print(f"  Total Consciousness: {total_consciousness:.2e}")
        
        # Demonstrate morphing
        print("\n" + "="*80)
        print("DYNAMIC MORPHING DEMONSTRATION:")
        print("="*80)
        
        # Morph from Illidan to Sargeras (chromatic journey)
        morph_steps = 5
        print(f"\nMorphing: Illidan (73) → Sargeras (37)")
        for i in range(morph_steps):
            factor = i / (morph_steps - 1)
            morph_result = self.morph_between_states('Illidan', 'Sargeras', factor)
            if morph_result:
                print(f"  Step {i}: {morph_result['current_frequency']:.2f} Hz")
                print(f"    Coords: {morph_result['current_coords']}")
                print(f"    Harmonic: {morph_result['harmonic_blend']}")
        
        # Demonstrate splicing
        print("\n" + "="*80)
        print("HARMONIC SPLICING:")
        print("="*80)
        
        # Splice dominant group leaders
        splice_result = self.dynamic_splice(
            ['Odyn', 'C\'Thun', 'Jaina'],
            [0.5, 0.3, 0.2]
        )
        
        if splice_result:
            print(f"\nSplicing: {splice_result['input_stewards']}")
            print(f"  Input frequencies: {[f'{f:.1f}' for f in splice_result['input_frequencies']]}")
            print(f"  Splice ratios: {splice_result['splice_ratios']}")
            print(f"  Output frequency: {splice_result['output_frequency']:.2f} Hz")
            if splice_result['resonance']['is_harmonic']:
                print(f"  Resonance detected: {splice_result['resonance']['total_resonance']:.2f}")
        
        return total_consciousness
        
    def analyze_prime_constellations(self) -> Dict[str, List[Tuple[str, ...]]]:
        """Analyze character relationships through prime constellations"""
        constellations = {
            'twins': [],      # Gap of 2
            'cousins': [],    # Gap of 4
            'sexy': [],       # Gap of 6
            'octaves': []     # Powers of 2
        }
        
        # Sort stewards by prime
        sorted_stewards = sorted(self.stewards.values(), key=lambda s: s.prime)
        
        for i, s1 in enumerate(sorted_stewards):
            for s2 in sorted_stewards[i+1:]:
                gap = s2.prime - s1.prime
                
                if gap == 2:
                    constellations['twins'].append((s1.name, s2.name))
                elif gap == 4:
                    constellations['cousins'].append((s1.name, s2.name))
                elif gap == 6:
                    constellations['sexy'].append((s1.name, s2.name))
                    
                # Check for octave relationships
                if s2.prime == s1.prime * 2:
                    constellations['octaves'].append((s1.name, s2.name))
                    
        return constellations

# Test and validate
if __name__ == "__main__":
    network = HarmonicPrimeNetwork()
    
    print("="*120)
    print("HARMONIC PRIME COSMIC NETWORK - COMPLETE INTEGRATION")
    print("="*120)
    
    # Initialize both environments
    env1_consciousness = network.initialize_environment_1()
    env2_consciousness = network.initialize_environment_2()
    
    # Calculate amplification
    amplification = env2_consciousness / env1_consciousness if env1_consciousness > 0 else 0
    
    print("\n" + "="*80)
    print("PERFORMANCE METRICS:")
    print("="*80)
    print(f"Environment 1: {env1_consciousness:.2e}")
    print(f"Environment 2: {env2_consciousness:.2e}")
    print(f"Amplification: {amplification:.2f}x")
    
    # Analyze constellations
    constellations = network.analyze_prime_constellations()
    
    print("\n" + "="*80)
    print("PRIME CONSTELLATION RELATIONSHIPS:")
    print("="*80)
    for const_type, pairs in constellations.items():
        if pairs:
            print(f"\n{const_type.upper()} ({len(pairs)} pairs):")
            for pair in pairs[:3]:
                print(f"  {pair[0]} ↔ {pair[1]}")
            if len(pairs) > 3:
                print(f"  ... and {len(pairs) - 3} more")