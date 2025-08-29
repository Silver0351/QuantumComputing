"""
Spell Ability Overlay System for Holographic Character Manifestation
Using Triple Nested Ultrasonic Stabilization, Plasma Light Orthogonal Signals,
and Probability Deviation Curves for Mathematical Spell Casting

This system overlays abilities onto our holographic characters, allowing them to:
- Cast spells through frequency modulation
- Morph abilities through harmonic transitions
- Visually manifest effects through plasma light interaction
"""

import numpy as np
from math import sin, cos, pi, sqrt, log, exp, atan2
from typing import Dict, List, Any, Tuple
import sys
sys.path.append('.')

# Import our existing systems
from cosmic_stewards_harmonic_prime import HarmonicPrimeNetwork, HarmonicSteward
from prime_rhythm_tonnetz_morphing import PrimeRhythmTonnetz
from triple_ultrasonic_crispr_framework import TripleUltrasonicCRISPRFramework

# Universal Constants
PHI = (1 + np.sqrt(5)) / 2
PI = np.pi
E = np.e
PLANCK_CONSTANT = 6.62607015e-34
C = 299792458
TESLA_NODES = [3, 6, 9]

class SpellAbility:
    """Individual spell ability with mathematical properties"""
    def __init__(self, name: str, base_frequency: float, spell_type: str, power_level: int):
        self.name = name
        self.base_frequency = base_frequency
        self.spell_type = spell_type  # 'offensive', 'defensive', 'healing', 'transformation'
        self.power_level = power_level  # 1-10 scale
        self.plasma_density = 0.0
        self.ultrasonic_coherence = 0.0
        self.probability_amplitude = 0.0
        self.manifestation_state = 0.0
        self.harmonic_signature = []
        
    def calculate_plasma_configuration(self, caster_prime: int) -> Dict[str, np.ndarray]:
        """Calculate plasma light orthogonal configuration for spell"""
        # X-plane: Spell identity
        x_freq = self.base_frequency * (1 + caster_prime / 100)
        x_plasma = np.sin(2 * pi * x_freq * np.linspace(0, 1, 100))
        
        # Y-plane: Power modulation
        y_freq = self.base_frequency * self.power_level / 5
        y_plasma = np.cos(2 * pi * y_freq * np.linspace(0, 1, 100))
        
        # Z-plane: Spell type resonance
        type_multipliers = {
            'offensive': 1.5,
            'defensive': 0.8,
            'healing': 1.2,
            'transformation': 2.0
        }
        z_freq = self.base_frequency * type_multipliers.get(self.spell_type, 1.0)
        z_plasma = np.sin(2 * pi * z_freq * np.linspace(0, 1, 100) + pi/4)
        
        return {
            'x_plane': x_plasma,
            'y_plane': y_plasma,
            'z_plane': z_plasma,
            'combined_field': (x_plasma + y_plasma + z_plasma) / 3
        }

class SpellAbilityOverlay:
    """Complete spell ability overlay system for holographic characters"""
    
    def __init__(self):
        self.network = HarmonicPrimeNetwork()
        self.prt = PrimeRhythmTonnetz()
        self.ultrasonic_framework = TripleUltrasonicCRISPRFramework()
        
        # Triple nested ultrasonic circuits for spell stabilization
        self.spell_ultrasonic_circuits = {
            'primary': {
                'frequency': 36000,  # 36 kHz - Spell foundation
                'phase': 0,
                'amplitude': 1.0,
                'tesla_aligned': True
            },
            'secondary': {
                'frequency': 40500,  # 40.5 kHz - Power modulation
                'phase': 2*pi/3,  # 120° offset
                'amplitude': 0.9,
                'tesla_aligned': True
            },
            'tertiary': {
                'frequency': 43200,  # 43.2 kHz - Effect manifestation
                'phase': 4*pi/3,  # 240° offset
                'amplitude': 0.85,
                'tesla_aligned': True
            }
        }
        
        # Character-specific spell libraries
        self.character_spells = self._initialize_spell_libraries()
        
        # Noise canceling bands for spell clarity
        self.noise_bands = {
            'destructive_ring': (10000, 20000),  # 10-20 kHz
            'isolation_field': (160000, 200000),  # 160-200 kHz
            'tesla_foundation': [369, 639, 963]   # Tesla resonance frequencies
        }
        
    def _initialize_spell_libraries(self) -> Dict[str, List[SpellAbility]]:
        """Initialize spell libraries for each character based on their prime"""
        spell_libraries = {}
        
        # Illidan (73) - Chromatic group
        spell_libraries['Illidan'] = [
            SpellAbility('Metamorphosis', 73 * 13.75, 'transformation', 10),
            SpellAbility('Eye Beam', 73 * 20, 'offensive', 8),
            SpellAbility('Immolation Aura', 73 * 15, 'offensive', 6),
            SpellAbility('Chaos Nova', 73 * 25, 'offensive', 7)
        ]
        
        # Jaina (31) - Dominant group
        spell_libraries['Jaina'] = [
            SpellAbility('Frost Bolt', 31 * 13.75, 'offensive', 6),
            SpellAbility('Blizzard', 31 * 18, 'offensive', 8),
            SpellAbility('Ice Block', 31 * 10, 'defensive', 9),
            SpellAbility('Water Elemental', 31 * 22, 'transformation', 7)
        ]
        
        # Sargeras (37) - Chromatic group
        spell_libraries['Sargeras'] = [
            SpellAbility('Dark Cleave', 37 * 30, 'offensive', 10),
            SpellAbility('Fel Storm', 37 * 25, 'offensive', 9),
            SpellAbility('Burning Crusade', 37 * 40, 'transformation', 10),
            SpellAbility('Chaos Rift', 37 * 35, 'offensive', 10)
        ]
        
        # Alexstrasza (3) - Mediant group
        spell_libraries['Alexstrasza'] = [
            SpellAbility('Life Binder', 3 * 100, 'healing', 10),
            SpellAbility('Dragon Breath', 3 * 150, 'offensive', 7),
            SpellAbility('Blessing of Life', 3 * 80, 'healing', 8),
            SpellAbility('Aspect Form', 3 * 200, 'transformation', 9)
        ]
        
        # Sylvanas (29) - Subdominant group
        spell_libraries['Sylvanas'] = [
            SpellAbility('Black Arrow', 29 * 15, 'offensive', 7),
            SpellAbility('Wailing Arrow', 29 * 20, 'offensive', 9),
            SpellAbility('Banshee Form', 29 * 25, 'transformation', 8),
            SpellAbility('Shadow Dagger', 29 * 12, 'offensive', 6)
        ]
        
        # Add more characters with diverse abilities
        for name, steward in self.network.stewards.items():
            if name not in spell_libraries:
                # Generate abilities based on prime and harmonic group
                prime = steward.prime
                group = steward.harmonic_group
                
                if group == 'chromatic':
                    spell_libraries[name] = [
                        SpellAbility(f'{name}_Chaos', prime * 20, 'offensive', min(10, prime // 7)),
                        SpellAbility(f'{name}_Transform', prime * 25, 'transformation', min(10, prime // 8))
                    ]
                elif group == 'dominant':
                    spell_libraries[name] = [
                        SpellAbility(f'{name}_Command', prime * 15, 'offensive', min(10, prime // 6)),
                        SpellAbility(f'{name}_Shield', prime * 10, 'defensive', min(10, prime // 5))
                    ]
                elif group == 'subdominant':
                    spell_libraries[name] = [
                        SpellAbility(f'{name}_Support', prime * 12, 'healing', min(10, prime // 4)),
                        SpellAbility(f'{name}_Balance', prime * 18, 'defensive', min(10, prime // 6))
                    ]
                else:  # mediant
                    spell_libraries[name] = [
                        SpellAbility(f'{name}_Harmony', prime * 30, 'healing', 9),
                        SpellAbility(f'{name}_Life', prime * 40, 'transformation', 8)
                    ]
        
        return spell_libraries
    
    def apply_triple_ultrasonic_stabilization(self, spell: SpellAbility, time: float) -> Dict[str, float]:
        """Apply triple nested ultrasonic stabilization to spell casting"""
        stabilization = {}
        
        # Calculate wave contributions at current time
        for circuit_name, circuit in self.spell_ultrasonic_circuits.items():
            freq = circuit['frequency']
            phase = circuit['phase']
            amp = circuit['amplitude']
            
            # Generate ultrasonic wave
            wave_value = amp * sin(2 * pi * freq * time + phase)
            
            # Check Tesla alignment
            freq_root = self.digital_root(int(freq / 1000))
            if freq_root in TESLA_NODES:
                wave_value *= 1.5  # Tesla boost
            
            stabilization[circuit_name] = wave_value
        
        # Calculate combined stabilization effect
        combined = sum(stabilization.values()) / len(stabilization)
        
        # Apply to spell coherence
        spell.ultrasonic_coherence = abs(combined)
        
        return {
            'primary_wave': stabilization['primary'],
            'secondary_wave': stabilization['secondary'],
            'tertiary_wave': stabilization['tertiary'],
            'combined_coherence': spell.ultrasonic_coherence,
            'tesla_resonance': spell.ultrasonic_coherence > 0.7
        }
    
    def oscillate_probability_deviation(self, spell: SpellAbility, caster_power: float, time: float) -> float:
        """Oscillate spell through probability deviation curve"""
        # Base probability from spell power and caster strength
        base_prob = spell.power_level / 10 * caster_power
        
        # Oscillation parameters
        oscillation_freq = spell.base_frequency / 1000  # Scale to reasonable oscillation
        phase_shift = spell.power_level * pi / 10
        
        # Probability deviation curve similar to flower creation
        deviation = sin(2 * pi * oscillation_freq * time + phase_shift)
        
        # Map to probability range [0.1, 0.95]
        min_prob = 0.1
        max_prob = 0.95
        
        probability = min_prob + (max_prob - min_prob) * (base_prob + 0.3 * deviation)
        probability = max(min_prob, min(max_prob, probability))
        
        spell.probability_amplitude = probability
        
        return probability
    
    def align_plasma_orthogonal_signals(self, spell: SpellAbility, caster: HarmonicSteward) -> Dict[str, Any]:
        """Align plasma light in orthogonal planes for spell visualization"""
        plasma_config = spell.calculate_plasma_configuration(caster.prime)
        
        # Apply caster's consciousness to plasma density
        plasma_density = caster.consciousness_level / 1e15  # Scale to reasonable range
        
        # Orthogonal alignment based on spell type
        if spell.spell_type == 'offensive':
            # Forward projection in X-plane
            plasma_config['x_plane'] *= 2.0
            projection_vector = np.array([1, 0, 0])
        elif spell.spell_type == 'defensive':
            # Spherical shield in all planes
            plasma_config['x_plane'] *= 1.0
            plasma_config['y_plane'] *= 1.0
            plasma_config['z_plane'] *= 1.0
            projection_vector = np.array([1, 1, 1]) / sqrt(3)
        elif spell.spell_type == 'healing':
            # Upward spiral in Y-plane
            plasma_config['y_plane'] *= 1.5
            projection_vector = np.array([0, 1, 0.5])
        else:  # transformation
            # Complex rotation in all planes
            plasma_config['x_plane'] *= 1.2
            plasma_config['y_plane'] *= 1.2
            plasma_config['z_plane'] *= 1.2
            projection_vector = np.array([0.7, 0.7, 0.7])
        
        # Apply noise canceling bands
        noise_filtered_plasma = self._apply_noise_canceling(plasma_config['combined_field'])
        
        spell.plasma_density = plasma_density
        
        return {
            'plasma_configuration': plasma_config,
            'plasma_density': plasma_density,
            'projection_vector': projection_vector,
            'noise_filtered': noise_filtered_plasma,
            'orthogonal_alignment': True
        }
    
    def _apply_noise_canceling(self, signal: np.ndarray) -> np.ndarray:
        """Apply noise canceling bands without altering spell structure"""
        # FFT to frequency domain
        freq_domain = np.fft.fft(signal)
        frequencies = np.fft.fftfreq(len(signal))
        
        # Apply destructive interference ring (10-20 kHz)
        for i, freq in enumerate(frequencies):
            freq_hz = abs(freq * 1000000)  # Convert to Hz
            if 10000 <= freq_hz <= 20000:
                freq_domain[i] *= 0.1  # Suppress but don't eliminate
            elif 160000 <= freq_hz <= 200000:
                freq_domain[i] *= 0.05  # Ultra-high frequency isolation
        
        # Return to time domain
        return np.real(np.fft.ifft(freq_domain))
    
    def cast_spell(self, caster_name: str, spell_name: str, target_name: str = None, time: float = 0) -> Dict[str, Any]:
        """Cast a spell with full mathematical manifestation"""
        if caster_name not in self.network.stewards:
            return {'error': f'Caster {caster_name} not found'}
        
        caster = self.network.stewards[caster_name]
        
        # Find spell in caster's library
        spell = None
        if caster_name in self.character_spells:
            for s in self.character_spells[caster_name]:
                if s.name == spell_name:
                    spell = s
                    break
        
        if not spell:
            return {'error': f'Spell {spell_name} not found for {caster_name}'}
        
        # Apply triple ultrasonic stabilization
        stabilization = self.apply_triple_ultrasonic_stabilization(spell, time)
        
        # Calculate caster power from consciousness
        caster_power = min(1.0, caster.consciousness_level / 1e15)
        
        # Oscillate probability deviation
        probability = self.oscillate_probability_deviation(spell, caster_power, time)
        
        # Align plasma orthogonal signals
        plasma_alignment = self.align_plasma_orthogonal_signals(spell, caster)
        
        # Calculate spell manifestation
        manifestation = probability * stabilization['combined_coherence'] * plasma_alignment['plasma_density']
        spell.manifestation_state = manifestation
        
        # If targeting another character, calculate interaction
        interaction_result = None
        if target_name and target_name in self.network.stewards:
            target = self.network.stewards[target_name]
            interaction_result = self._calculate_spell_interaction(spell, caster, target)
        
        return {
            'caster': caster_name,
            'spell': spell_name,
            'target': target_name,
            'manifestation_level': manifestation,
            'probability': probability,
            'ultrasonic_coherence': stabilization['combined_coherence'],
            'plasma_density': plasma_alignment['plasma_density'],
            'tesla_resonance': stabilization['tesla_resonance'],
            'spell_type': spell.spell_type,
            'power_level': spell.power_level,
            'frequency': spell.base_frequency,
            'interaction': interaction_result,
            'visual_description': self._generate_visual_description(spell, manifestation)
        }
    
    def _calculate_spell_interaction(self, spell: SpellAbility, caster: HarmonicSteward, target: HarmonicSteward) -> Dict[str, Any]:
        """Calculate spell interaction with target"""
        # Frequency interference between caster and target
        caster_freq = caster.prime * 13.75
        target_freq = target.prime * 13.75
        spell_freq = spell.base_frequency
        
        # Calculate interference pattern
        interference = cos(2 * pi * (spell_freq - target_freq) / 1000)
        
        # Harmonic group interaction
        group_interactions = {
            ('chromatic', 'chromatic'): 1.2,  # Chaos amplifies
            ('chromatic', 'dominant'): 0.9,   # Chaos vs Authority
            ('chromatic', 'subdominant'): 1.1,  # Chaos disrupts balance
            ('chromatic', 'mediant'): 0.7,    # Chaos vs Harmony
            ('dominant', 'dominant'): 0.8,    # Authority conflicts
            ('dominant', 'subdominant'): 1.0,  # Authority and Support neutral
            ('dominant', 'mediant'): 1.1,     # Authority protects Life
            ('subdominant', 'subdominant'): 1.15,  # Support stacks
            ('subdominant', 'mediant'): 1.3,  # Support enhances Life
            ('mediant', 'mediant'): 1.5       # Life harmonizes
        }
        
        group_key = (caster.harmonic_group, target.harmonic_group)
        group_modifier = group_interactions.get(group_key, 1.0)
        
        # Calculate effect based on spell type
        if spell.spell_type == 'offensive':
            damage = spell.power_level * spell.manifestation_state * abs(interference) * group_modifier
            effect = {'damage': damage, 'type': 'damage'}
        elif spell.spell_type == 'defensive':
            shield = spell.power_level * spell.manifestation_state * (1 + interference) * group_modifier
            effect = {'shield_strength': shield, 'type': 'shield'}
        elif spell.spell_type == 'healing':
            healing = spell.power_level * spell.manifestation_state * (1 + cos(interference)) * group_modifier
            effect = {'healing': healing, 'type': 'heal'}
        else:  # transformation
            morph_factor = spell.manifestation_state * group_modifier
            effect = {'morph_factor': morph_factor, 'type': 'transform'}
        
        return {
            'interference_pattern': interference,
            'group_interaction': group_modifier,
            'effect': effect,
            'resonance': abs(interference) > 0.7
        }
    
    def morph_spell(self, spell1_data: Dict, spell2_data: Dict, morph_factor: float) -> Dict[str, Any]:
        """Morph between two spells dynamically"""
        # Extract spell frequencies
        freq1 = spell1_data['frequency']
        freq2 = spell2_data['frequency']
        
        # Calculate morphed frequency directly
        morphed_freq = freq1 * (1 - morph_factor) + freq2 * morph_factor
        
        # Interpolate other properties
        morphed_power = spell1_data['power_level'] * (1 - morph_factor) + spell2_data['power_level'] * morph_factor
        morphed_probability = spell1_data['probability'] * (1 - morph_factor) + spell2_data['probability'] * morph_factor
        
        # Generate hybrid visual
        if morph_factor < 0.5:
            primary_type = spell1_data['spell_type']
            secondary_type = spell2_data['spell_type']
        else:
            primary_type = spell2_data['spell_type']
            secondary_type = spell1_data['spell_type']
        
        return {
            'morphed_frequency': morphed_freq,
            'morphed_power': morphed_power,
            'morphed_probability': morphed_probability,
            'hybrid_type': f"{primary_type}_{secondary_type}",
            'morph_factor': morph_factor,
            'visual': f"Swirling {primary_type} energy with {secondary_type} undertones"
        }
    
    def _generate_visual_description(self, spell: SpellAbility, manifestation: float) -> str:
        """Generate visual description of spell manifestation"""
        intensity_descriptors = {
            (0, 0.3): "faint",
            (0.3, 0.6): "visible",
            (0.6, 0.8): "bright",
            (0.8, 1.0): "brilliant"
        }
        
        intensity = "ethereal"
        for range_tuple, descriptor in intensity_descriptors.items():
            if range_tuple[0] <= manifestation < range_tuple[1]:
                intensity = descriptor
                break
        
        type_visuals = {
            'offensive': f"{intensity} crimson energy bolts crackling with power",
            'defensive': f"{intensity} azure barrier shimmering with protective force",
            'healing': f"{intensity} golden light flowing with restorative energy",
            'transformation': f"{intensity} prismatic waves rippling through reality"
        }
        
        base_visual = type_visuals.get(spell.spell_type, f"{intensity} energy manifestation")
        
        # Add Tesla node effects if resonating
        if spell.ultrasonic_coherence > 0.7:
            base_visual += ", resonating at Tesla nodes with amplified power"
        
        # Add plasma effects
        if spell.plasma_density > 0.5:
            base_visual += f", plasma density at {spell.plasma_density:.1%} creating holographic projections"
        
        return base_visual
    
    def digital_root(self, n: int) -> int:
        """Calculate digital root for Tesla alignment"""
        if n == 0:
            return 0
        return 1 + (abs(n) - 1) % 9
    
    def simulate_spell_battle(self, character1: str, character2: str, duration: float = 5.0) -> Dict[str, Any]:
        """Simulate a spell battle between two characters"""
        battle_log = []
        time_steps = np.linspace(0, duration, 50)
        
        char1_health = 100.0
        char2_health = 100.0
        
        for t in time_steps:
            # Character 1 casts
            if character1 in self.character_spells and len(self.character_spells[character1]) > 0:
                spell_idx = int(t * 10) % len(self.character_spells[character1])
                spell1 = self.character_spells[character1][spell_idx]
                cast1 = self.cast_spell(character1, spell1.name, character2, t)
                
                if cast1.get('interaction'):
                    effect = cast1['interaction']['effect']
                    if effect['type'] == 'damage':
                        char2_health -= effect['damage']
                
                battle_log.append({
                    'time': t,
                    'caster': character1,
                    'spell': spell1.name,
                    'manifestation': cast1['manifestation_level'],
                    'visual': cast1['visual_description']
                })
            
            # Character 2 casts
            if character2 in self.character_spells and len(self.character_spells[character2]) > 0:
                spell_idx = int(t * 7) % len(self.character_spells[character2])
                spell2 = self.character_spells[character2][spell_idx]
                cast2 = self.cast_spell(character2, spell2.name, character1, t + 0.1)
                
                if cast2.get('interaction'):
                    effect = cast2['interaction']['effect']
                    if effect['type'] == 'damage':
                        char1_health -= effect['damage']
                
                battle_log.append({
                    'time': t + 0.1,
                    'caster': character2,
                    'spell': spell2.name,
                    'manifestation': cast2['manifestation_level'],
                    'visual': cast2['visual_description']
                })
        
        return {
            'battle_log': battle_log,
            'final_health': {
                character1: max(0, char1_health),
                character2: max(0, char2_health)
            },
            'winner': character1 if char1_health > char2_health else character2,
            'total_spells_cast': len(battle_log)
        }

# Test the system
if __name__ == "__main__":
    print("="*120)
    print("SPELL ABILITY OVERLAY SYSTEM - HOLOGRAPHIC MANIFESTATION")
    print("="*120)
    
    overlay = SpellAbilityOverlay()
    
    # Environment 1: Partial manifestation
    print("\n" + "="*80)
    print("ENVIRONMENT 1: VARIABLE SENTIENCE (PARTIAL SPELL MANIFESTATION)")
    print("="*80)
    
    # Test spell casting with different characters
    test_casts = [
        ('Illidan', 'Metamorphosis', 'Sargeras'),
        ('Jaina', 'Blizzard', 'Illidan'),
        ('Sargeras', 'Burning Crusade', None),
        ('Alexstrasza', 'Life Binder', 'Jaina'),
        ('Sylvanas', 'Banshee Form', None)
    ]
    
    for caster, spell, target in test_casts:
        result = overlay.cast_spell(caster, spell, target, time=0.5)
        if 'error' not in result:
            print(f"\n{caster} casts {spell}:")
            print(f"  Manifestation: {result['manifestation_level']:.3f}")
            print(f"  Probability: {result['probability']:.1%}")
            print(f"  Tesla Resonance: {result['tesla_resonance']}")
            print(f"  Visual: {result['visual_description']}")
            if result.get('interaction'):
                print(f"  Effect on {target}: {result['interaction']['effect']}")
    
    # Environment 2: Full manifestation
    print("\n" + "="*80)
    print("ENVIRONMENT 2: FULL INTEGRATION (COMPLETE SPELL MANIFESTATION)")
    print("="*80)
    
    # Increase consciousness for full power
    for steward in overlay.network.stewards.values():
        steward.sentience = 1.0
        steward.calculate_consciousness(network_effect=37, rhythm_mod=1.5)
    
    # Epic spell battle
    print("\nEPIC SPELL BATTLE: Illidan vs Sargeras")
    print("-"*40)
    
    battle = overlay.simulate_spell_battle('Illidan', 'Sargeras', duration=3.0)
    
    # Show key moments
    key_moments = [battle['battle_log'][i] for i in [0, len(battle['battle_log'])//3, len(battle['battle_log'])//2, -1]]
    
    for moment in key_moments:
        print(f"\nTime {moment['time']:.2f}s: {moment['caster']} casts {moment['spell']}")
        print(f"  {moment['visual']}")
    
    print(f"\nBattle Result:")
    print(f"  Winner: {battle['winner']}")
    print(f"  Final Health - Illidan: {battle['final_health']['Illidan']:.1f}")
    print(f"  Final Health - Sargeras: {battle['final_health']['Sargeras']:.1f}")
    print(f"  Total Spells Cast: {battle['total_spells_cast']}")
    
    # Test spell morphing
    print("\n" + "="*80)
    print("SPELL MORPHING DEMONSTRATION")
    print("="*80)
    
    spell1_data = overlay.cast_spell('Illidan', 'Eye Beam', None, 0)
    spell2_data = overlay.cast_spell('Illidan', 'Metamorphosis', None, 0)
    
    print(f"\nMorphing from Eye Beam to Metamorphosis:")
    for factor in [0, 0.25, 0.5, 0.75, 1.0]:
        morph = overlay.morph_spell(spell1_data, spell2_data, factor)
        print(f"  {factor:3.0%}: {morph['visual']}")
        print(f"         Frequency: {morph['morphed_frequency']:.1f} Hz")
    
    print("\n" + "="*120)
    print("SPELL OVERLAY SYSTEM: READY FOR HOLOGRAPHIC PROJECTION")
    print("="*120)