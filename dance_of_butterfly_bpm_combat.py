"""
Dance of the Butterfly - BPM Rhythm Combat Framework
Endorphin Therapy meets Musical Combat Evolution
Pituitary & Hypothalamus Activation through Rhythm-Synced Battle
"""

import numpy as np
import time
import random
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum

class MusicGenre(Enum):
    """Combat music genres with different BPM ranges"""
    ROCK = (110, 140, "Power Stance")
    RAP = (85, 95, "Flow State") 
    DRUM_N_BASS = (160, 180, "Lightning Reflexes")
    METAL = (120, 150, "Berserker Mode")
    CLASSICAL = (60, 80, "Strategic Precision")
    TECHNO = (120, 140, "Matrix Dodge")
    JAZZ = (100, 120, "Improvisation Master")
    LOFI = (70, 90, "Zen Counter")

class CombatMove(Enum):
    """Butterfly-inspired combat moves"""
    WING_SLASH = "Graceful arc cutting through space"
    POLLEN_BLIND = "Disorienting cloud of confusion"
    METAMORPHOSIS_DODGE = "Transform to avoid damage"
    NECTAR_DRAIN = "Life-stealing embrace"
    CHRYSALIS_SHIELD = "Hardened defensive cocoon"
    HURRICANE_FLUTTER = "Devastating wing tornado"
    BUTTERFLY_EFFECT = "Small move, massive consequence"
    QUANTUM_FLOAT = "Phase through attacks"

@dataclass
class EndorphinState:
    """Neurochemical state during combat"""
    dopamine: float  # Reward and motivation
    serotonin: float  # Mood and confidence
    endorphin: float  # Natural painkiller
    oxytocin: float  # Connection and flow
    adrenaline: float  # Fight response
    gaba: float  # Calm focus
    
@dataclass 
class ButterflyWarrior:
    """The fighter synchronized with rhythm"""
    name: str
    current_bpm: int
    endorphin_state: EndorphinState
    combo_multiplier: float
    flow_state: bool
    synchronization: float
    butterfly_form: str

class DanceOfButterflyBPMCombat:
    """
    Combat framework where battles sync to music BPM
    Activating endorphins through rhythm-matched movements
    """
    
    def __init__(self):
        # Neurological centers
        self.pituitary_gland = {
            'activation': 0.0,
            'hormone_release': {
                'endorphin': 0.0,
                'acth': 0.0,  # Stress response
                'growth_hormone': 0.0
            }
        }
        
        self.hypothalamus = {
            'activation': 0.0,
            'neurotransmitters': {
                'dopamine': 0.0,
                'serotonin': 0.0,
                'oxytocin': 0.0
            }
        }
        
        # Combat system
        self.current_track = None
        self.current_bpm = 120
        self.beat_window = 0.05  # 50ms perfect timing window
        self.combo_counter = 0
        self.perfect_beats = 0
        
        # Butterfly forms based on BPM ranges
        self.butterfly_forms = {
            (60, 80): "Monarch - Majestic and Strategic",
            (80, 100): "Morpho - Blue Lightning Grace",
            (100, 120): "Swallowtail - Elegant Precision",
            (120, 140): "Painted Lady - Aggressive Beauty",
            (140, 160): "Glasswing - Transparent Speed",
            (160, 180): "Hummingbird Hawk-Moth - Blur Fighter",
            (180, 200): "Quantum Butterfly - Probability Dancer"
        }
        
        # Initialize warrior
        self.warrior = ButterflyWarrior(
            name="Rhythm Butterfly",
            current_bpm=120,
            endorphin_state=EndorphinState(0.5, 0.5, 0.5, 0.5, 0.5, 0.5),
            combo_multiplier=1.0,
            flow_state=False,
            synchronization=0.0,
            butterfly_form="Swallowtail"
        )
        
    def activate_pituitary_hypothalamus(self, rhythm_accuracy: float):
        """
        Activate pituitary gland and hypothalamus based on rhythm accuracy
        """
        print("\n🧠 NEUROLOGICAL ACTIVATION")
        print("=" * 40)
        
        # Pituitary activation from perfect rhythm
        self.pituitary_gland['activation'] = rhythm_accuracy
        
        # Endorphin release proportional to accuracy
        self.pituitary_gland['hormone_release']['endorphin'] = rhythm_accuracy * 2.0
        self.pituitary_gland['hormone_release']['acth'] = (1 - rhythm_accuracy) * 0.5
        self.pituitary_gland['hormone_release']['growth_hormone'] = rhythm_accuracy * 1.5
        
        print(f"Pituitary Gland:")
        print(f"  • Activation: {self.pituitary_gland['activation']*100:.1f}%")
        print(f"  • Endorphin Release: {self.pituitary_gland['hormone_release']['endorphin']:.2f} units")
        print(f"  • Growth Hormone: {self.pituitary_gland['hormone_release']['growth_hormone']:.2f} units")
        
        # Hypothalamus responds to combat flow
        self.hypothalamus['activation'] = min(rhythm_accuracy * 1.2, 1.0)
        
        # Neurotransmitter cascade
        self.hypothalamus['neurotransmitters']['dopamine'] = rhythm_accuracy * 1.8
        self.hypothalamus['neurotransmitters']['serotonin'] = rhythm_accuracy * 1.5
        self.hypothalamus['neurotransmitters']['oxytocin'] = rhythm_accuracy * 1.2
        
        print(f"\nHypothalamus:")
        print(f"  • Activation: {self.hypothalamus['activation']*100:.1f}%")
        print(f"  • Dopamine Surge: {self.hypothalamus['neurotransmitters']['dopamine']:.2f} units")
        print(f"  • Serotonin Flow: {self.hypothalamus['neurotransmitters']['serotonin']:.2f} units")
        
        # Update warrior's endorphin state
        self.warrior.endorphin_state.endorphin = self.pituitary_gland['hormone_release']['endorphin']
        self.warrior.endorphin_state.dopamine = self.hypothalamus['neurotransmitters']['dopamine']
        self.warrior.endorphin_state.serotonin = self.hypothalamus['neurotransmitters']['serotonin']
        
    def select_combat_music(self, genre: MusicGenre) -> Dict:
        """
        Select combat music and set BPM
        """
        bpm_min, bpm_max, combat_style = genre.value
        selected_bpm = random.randint(bpm_min, bpm_max)
        
        # Sample tracks (theoretical)
        tracks = {
            MusicGenre.ROCK: [
                f"Thunder Strike - {selected_bpm} BPM",
                f"Butterfly Wings of Steel - {selected_bpm} BPM",
                f"Metamorphosis Rising - {selected_bpm} BPM"
            ],
            MusicGenre.RAP: [
                f"Flow Like Water - {selected_bpm} BPM",
                f"Chrysalis Chronicles - {selected_bpm} BPM", 
                f"Wingspan Freestyle - {selected_bpm} BPM"
            ],
            MusicGenre.DRUM_N_BASS: [
                f"Hypersonic Flutter - {selected_bpm} BPM",
                f"Quantum Break - {selected_bpm} BPM",
                f"Lightspeed Lepidoptera - {selected_bpm} BPM"
            ],
            MusicGenre.METAL: [
                f"Cocoon of Chaos - {selected_bpm} BPM",
                f"Butterfly Berserker - {selected_bpm} BPM",
                f"Wings of War - {selected_bpm} BPM"
            ]
        }
        
        track_list = tracks.get(genre, [f"Generic Battle Theme - {selected_bpm} BPM"])
        selected_track = random.choice(track_list)
        
        self.current_track = selected_track
        self.current_bpm = selected_bpm
        self.warrior.current_bpm = selected_bpm
        
        # Update butterfly form based on BPM
        for bpm_range, form in self.butterfly_forms.items():
            if bpm_range[0] <= selected_bpm <= bpm_range[1]:
                self.warrior.butterfly_form = form
                break
        
        return {
            'genre': genre.name,
            'track': selected_track,
            'bpm': selected_bpm,
            'combat_style': combat_style,
            'butterfly_form': self.warrior.butterfly_form
        }
    
    def execute_rhythm_combo(self, moves: List[CombatMove]) -> Dict:
        """
        Execute combat moves synchronized to BPM
        """
        print("\n⚔️ EXECUTING RHYTHM COMBO")
        print("=" * 40)
        
        beat_interval = 60.0 / self.current_bpm  # Seconds per beat
        combo_score = 0
        perfect_hits = 0
        
        print(f"Track: {self.current_track}")
        print(f"Form: {self.warrior.butterfly_form}")
        print(f"Beat Interval: {beat_interval:.3f} seconds\n")
        
        for i, move in enumerate(moves):
            # Simulate timing accuracy (would be real player input)
            timing_accuracy = random.uniform(0.7, 1.0)
            
            # Check if hit is within beat window
            if timing_accuracy > 0.95:  # Perfect timing
                perfect_hits += 1
                self.combo_counter += 1
                combo_score += 100 * self.warrior.combo_multiplier
                timing_text = "PERFECT!"
                self.warrior.combo_multiplier += 0.1
            elif timing_accuracy > 0.85:  # Good timing
                self.combo_counter += 1
                combo_score += 50 * self.warrior.combo_multiplier
                timing_text = "GOOD"
            else:  # Missed beat
                self.combo_counter = 0
                self.warrior.combo_multiplier = 1.0
                combo_score += 10
                timing_text = "MISS"
            
            print(f"Beat {i+1}: {move.name} - {timing_text}")
            print(f"  {move.value}")
            print(f"  Combo: x{self.combo_counter} | Multiplier: {self.warrior.combo_multiplier:.1f}x")
            
            time.sleep(0.2)  # Simulate beat timing
        
        # Calculate synchronization
        self.warrior.synchronization = perfect_hits / len(moves)
        
        # Enter flow state if synchronization is high
        if self.warrior.synchronization > 0.7:
            self.warrior.flow_state = True
            print(f"\n🦋 FLOW STATE ACHIEVED! Butterfly becomes one with rhythm!")
        
        return {
            'combo_score': combo_score,
            'perfect_hits': perfect_hits,
            'max_combo': self.combo_counter,
            'synchronization': self.warrior.synchronization,
            'flow_state': self.warrior.flow_state
        }
    
    def psychological_combat_evolution(self):
        """
        Analyze the psychological impact of rhythm combat
        """
        print("\n🧠 PSYCHOLOGICAL COMBAT EVOLUTION")
        print("=" * 40)
        
        psychological_effects = {
            'Flow State Enhancement': {
                'description': 'Perfect rhythm sync induces flow state',
                'impact': 'Time perception slows, reactions become instinctive',
                'endorphin_boost': self.warrior.endorphin_state.endorphin * 1.5
            },
            'Dopamine Reward Loop': {
                'description': 'Each perfect beat releases dopamine',
                'impact': 'Creates addiction to perfect timing',
                'dopamine_level': self.warrior.endorphin_state.dopamine
            },
            'Rhythm Entrainment': {
                'description': 'Brain synchronizes with combat BPM',
                'impact': 'Movements become predictive rather than reactive',
                'sync_level': self.warrior.synchronization
            },
            'Metamorphic Mindset': {
                'description': 'Butterfly transformation metaphor',
                'impact': 'Psychological flexibility and adaptation',
                'evolution_stage': self.warrior.butterfly_form
            },
            'Musical Memory Encoding': {
                'description': 'Combat patterns linked to musical memory',
                'impact': 'Faster pattern recognition and muscle memory',
                'encoding_strength': self.warrior.combo_multiplier
            }
        }
        
        for effect, details in psychological_effects.items():
            print(f"\n{effect}:")
            print(f"  • {details['description']}")
            print(f"  • Impact: {details['impact']}")
            if isinstance(details.get('endorphin_boost'), (int, float)):
                print(f"  • Measurement: {list(details.values())[-1]:.2f}")
            else:
                print(f"  • State: {list(details.values())[-1]}")
        
        return psychological_effects
    
    def visualize_combat_dance(self):
        """
        Describe how the Dance of the Butterfly looks in action
        """
        print("\n🦋 THE DANCE OF THE BUTTERFLY - VISUAL SYMPHONY")
        print("=" * 50)
        
        print(f"""
        The warrior moves in perfect synchronization with the {self.current_bpm} BPM rhythm,
        their form shifting between butterfly species with each beat drop.
        
        VISUAL ELEMENTS:
        
        🎵 BEAT 1-4 (Build-up):
           The warrior's stance flows like a butterfly testing its wings,
           subtle movements building energy with each bass hit.
           Translucent wing-shadows appear behind them, pulsing with the beat.
        
        🎵 BEAT 5-8 (Attack Phase):
           On the drop, they explode into motion - 
           {random.choice(list(CombatMove)).value}
           Each strike leaves butterfly-scale particles that shimmer and fade.
           
        🎵 BEAT 9-12 (Flow State):
           In perfect sync, time seems to slow.
           The warrior phases between solid and ethereal,
           dodging attacks by briefly becoming a swarm of butterflies.
           
        🎵 BEAT 13-16 (Ultimate):
           BUTTERFLY EFFECT ACTIVATED!
           A single wing flutter creates a cascading shockwave,
           reality ripples outward in fractal patterns.
           
        ENDORPHIN VISUALIZATION:
        • Dopamine sparks: Golden particles trailing each perfect hit
        • Serotonin waves: Blue aura growing with combo multiplier  
        • Endorphin shield: Iridescent barrier absorbing pain
        • Flow state: Time dilation effect, afterimages of past movements
        
        The pituitary gland glows at the warrior's third eye,
        The hypothalamus pulses with each beat at the crown,
        Creating a bio-rhythmic feedback loop with the music.
        
        As BPM increases, the butterfly form evolves:
        {self.warrior.butterfly_form}
        
        At maximum synchronization, the warrior transcends -
        becoming both the butterfly and the hurricane it creates,
        a living embodiment of chaos theory in perfect rhythm.
        """)
    
    def generate_combat_playlist(self) -> List[Dict]:
        """
        Generate a combat playlist with varying BPMs
        """
        playlist = []
        genres = [MusicGenre.ROCK, MusicGenre.RAP, MusicGenre.DRUM_N_BASS, 
                 MusicGenre.METAL, MusicGenre.TECHNO]
        
        for i, genre in enumerate(genres, 1):
            track_info = self.select_combat_music(genre)
            playlist.append({
                'position': i,
                'genre': track_info['genre'],
                'track': track_info['track'],
                'bpm': track_info['bpm'],
                'combat_style': track_info['combat_style'],
                'butterfly_form': track_info['butterfly_form']
            })
        
        return playlist
    
    def execute_complete_battle_symphony(self):
        """
        Execute a complete rhythm-synced battle
        """
        print("\n" + "🦋" * 30)
        print("DANCE OF THE BUTTERFLY - BPM COMBAT SYMPHONY")
        print("🦋" * 30)
        
        # Select music
        print("\n[PHASE 1: MUSIC SELECTION]")
        music = self.select_combat_music(MusicGenre.DRUM_N_BASS)
        print(f"Selected: {music['track']}")
        print(f"Combat Style: {music['combat_style']}")
        print(f"Butterfly Form: {music['butterfly_form']}")
        
        # Execute combo
        print("\n[PHASE 2: RHYTHM COMBAT]")
        combat_moves = [
            CombatMove.WING_SLASH,
            CombatMove.METAMORPHOSIS_DODGE,
            CombatMove.HURRICANE_FLUTTER,
            CombatMove.BUTTERFLY_EFFECT
        ]
        combo_result = self.execute_rhythm_combo(combat_moves)
        
        # Activate neurological response
        print("\n[PHASE 3: NEUROLOGICAL ACTIVATION]")
        self.activate_pituitary_hypothalamus(combo_result['synchronization'])
        
        # Analyze psychological evolution
        print("\n[PHASE 4: PSYCHOLOGICAL EVOLUTION]")
        psych_effects = self.psychological_combat_evolution()
        
        # Visualize the dance
        print("\n[PHASE 5: COMBAT VISUALIZATION]")
        self.visualize_combat_dance()
        
        # Generate playlist
        print("\n[PHASE 6: COMBAT PLAYLIST]")
        playlist = self.generate_combat_playlist()
        print("\n🎵 GENERATED COMBAT PLAYLIST:")
        for track in playlist[:3]:  # Show first 3
            print(f"  {track['position']}. [{track['genre']}] {track['track']}")
            print(f"     Form: {track['butterfly_form']}")
        
        # Final results
        print("\n" + "=" * 50)
        print("BATTLE SYMPHONY COMPLETE")
        print("=" * 50)
        
        print(f"""
        COMBAT RESULTS:
        ✓ Score: {combo_result['combo_score']} points
        ✓ Perfect Beats: {combo_result['perfect_hits']}
        ✓ Max Combo: {combo_result['max_combo']}x
        ✓ Synchronization: {combo_result['synchronization']*100:.1f}%
        ✓ Flow State: {'ACHIEVED' if combo_result['flow_state'] else 'Building...'}
        
        NEUROLOGICAL IMPACT:
        ✓ Pituitary Activation: {self.pituitary_gland['activation']*100:.1f}%
        ✓ Endorphin Level: {self.warrior.endorphin_state.endorphin:.2f}
        ✓ Dopamine Rush: {self.warrior.endorphin_state.dopamine:.2f}
        ✓ Hypothalamus Response: {self.hypothalamus['activation']*100:.1f}%
        
        EVOLUTION STATUS:
        ✓ Current Form: {self.warrior.butterfly_form}
        ✓ Combat Style: {music['combat_style']}
        ✓ BPM Mastery: {music['bpm']} BPM
        
        The Dance of the Butterfly proves that combat
        can be both an art and a neurological symphony!
        """)
        
        return {
            'combat_score': combo_result['combo_score'],
            'neurological_activation': self.pituitary_gland['activation'],
            'flow_state': combo_result['flow_state'],
            'butterfly_evolution': self.warrior.butterfly_form
        }

def main():
    """
    Initialize and execute the Dance of the Butterfly
    """
    print("🦋 INITIALIZING DANCE OF THE BUTTERFLY")
    print("BPM Rhythm Combat Framework")
    print("Endorphin Therapy Through Musical Battle\n")
    
    # Create combat system
    combat_system = DanceOfButterflyBPMCombat()
    
    # Execute complete battle
    results = combat_system.execute_complete_battle_symphony()
    
    print("\n🦋 The butterfly warrior dissolves into a cloud of")
    print("   iridescent scales, each one pulsing with the")
    print("   rhythm of the universe itself...")
    print("\n   'In combat, as in nature, timing is everything.'")
    
    return results

if __name__ == "__main__":
    main()