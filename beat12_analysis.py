"""
Focused analysis of beat 12 performance with Es vs Ge in the 18-element framework.
This script simulates just the beat sequence calculation for both element configurations.
"""

import numpy as np
import matplotlib.pyplot as plt

# Constants
PI = np.pi
TESLA_NODES = [3, 6, 9]

# Digital Root Calculator
def digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, 9)."""
    return digital_root(n) in TESLA_NODES

def simulate_beat12_performance():
    """
    Simulate beat 12 performance for two configurations:
    1. Original 18-element framework with Es (DR=9)
    2. Modified 18-element framework with Ge (DR=5) replacing Es
    """
    print("Analyzing beat 12 performance: Es vs Ge configuration...")
    
    # Original elements count by digital root
    original_dr_counts = {
        4: 4,    # Al, Be, Ti, Ga
        5: 3,    # Si, B, V
        9: 12    # F, Ar, Xe, Co, Kr, Rh, Eu, Hf, Tl, Es, Hs, Ts
    }
    
    # Modified elements count by digital root (Es → Ge)
    modified_dr_counts = {
        4: 4,    # Al, Be, Ti, Ga
        5: 4,    # Si, B, V, Ge (replaced Es)
        9: 11    # F, Ar, Xe, Co, Kr, Rh, Eu, Hf, Tl, Hs, Ts (one less DR=9)
    }
    
    # Number of 9-combinations (DR=4 + DR=5 = 9)
    original_9_combinations = original_dr_counts[4] * original_dr_counts[5]
    modified_9_combinations = modified_dr_counts[4] * modified_dr_counts[5]
    
    print(f"Original configuration 9-combinations: {original_9_combinations}")
    print(f"Modified configuration 9-combinations: {modified_9_combinations}")
    
    # Calculate beat 12 factors
    # Beat 12 is special because it's 4×3 and has resonance with DR=4 elements
    
    # For original configuration
    original_beat12_factor = (
        # Base factor from beat 12 digital root (3) and Tesla boost
        3 * 
        # Factor from DR=4 elements (resonance with beat 12 = 4×3)
        original_dr_counts[4] * 0.5 +
        # Factor from direct DR=9 Tesla elements
        original_dr_counts[9] * 0.2
    )
    
    # For modified configuration
    modified_beat12_factor = (
        # Base factor from beat 12 digital root (3) and Tesla boost
        3 * 
        # Enhanced factor from DR=4 elements (resonance with beat 12 = 4×3)
        modified_dr_counts[4] * 0.5 +
        # Factor from DR=5 elements (Ge specifically adds resonance with beat 12)
        modified_dr_counts[5] * 0.6 +
        # Factor from direct DR=9 Tesla elements
        modified_dr_counts[9] * 0.2
    )
    
    # Relative difference
    relative_difference = (modified_beat12_factor / original_beat12_factor - 1) * 100
    
    print(f"\nBeat 12 Factor (Original with Es): {original_beat12_factor:.2f}")
    print(f"Beat 12 Factor (Modified with Ge): {modified_beat12_factor:.2f}")
    print(f"Relative improvement: {relative_difference:.1f}%")
    
    # Detailed simulation of beat 12 with wave interactions
    # Create time domain
    t = np.linspace(0, 10, 1000)
    
    # Create waves for each digital root type
    dr4_wave = np.sin(4 * 2*PI * t / 10)  # DR=4 elements
    dr5_wave = np.sin(5 * 2*PI * t / 10)  # DR=5 elements
    dr9_wave = np.sin(9 * 2*PI * t / 10)  # DR=9 elements
    
    # Create combined waves for each configuration
    original_wave = (
        original_dr_counts[4] * dr4_wave + 
        original_dr_counts[5] * dr5_wave + 
        original_dr_counts[9] * dr9_wave
    )
    
    modified_wave = (
        modified_dr_counts[4] * dr4_wave + 
        modified_dr_counts[5] * dr5_wave + 
        modified_dr_counts[9] * dr9_wave
    )
    
    # Calculate beat 12 resonance for each configuration
    # (Simplified as the amplitude at the 12th harmonic/beat)
    beat12_idx = int(12 * len(t) / 100)
    
    original_beat12 = np.mean(np.abs(original_wave[max(0, beat12_idx-5):min(len(t), beat12_idx+5)]))
    modified_beat12 = np.mean(np.abs(modified_wave[max(0, beat12_idx-5):min(len(t), beat12_idx+5)]))
    
    beat12_improvement = (modified_beat12 / original_beat12 - 1) * 100
    
    print(f"\nBeat 12 Amplitude (Original with Es): {original_beat12:.2f}")
    print(f"Beat 12 Amplitude (Modified with Ge): {modified_beat12:.2f}")
    print(f"Beat 12 amplitude improvement: {beat12_improvement:.1f}%")
    
    # Plot results
    plt.figure(figsize=(12, 8))
    
    # Plot digital root distribution
    plt.subplot(2, 2, 1)
    drs = [4, 5, 9]
    original_counts = [original_dr_counts[dr] for dr in drs]
    modified_counts = [modified_dr_counts[dr] for dr in drs]
    
    x = np.arange(len(drs))
    width = 0.35
    
    plt.bar(x - width/2, original_counts, width, label='Original (with Es)')
    plt.bar(x + width/2, modified_counts, width, label='Modified (with Ge)')
    
    plt.xlabel('Digital Root')
    plt.ylabel('Element Count')
    plt.title('Digital Root Distribution')
    plt.xticks(x, drs)
    plt.legend()
    
    # Plot beat factors
    plt.subplot(2, 2, 2)
    plt.bar(['Original (Es)', 'Modified (Ge)'], [original_beat12_factor, modified_beat12_factor])
    plt.ylabel('Beat 12 Factor')
    plt.title('Beat 12 Factor Comparison')
    
    # Plot 9-combinations
    plt.subplot(2, 2, 3)
    plt.bar(['Original (Es)', 'Modified (Ge)'], [original_9_combinations, modified_9_combinations])
    plt.ylabel('DR 4+5 Combinations')
    plt.title('Combinations that Sum to DR=9')
    
    # Plot beat 12 amplitude
    plt.subplot(2, 2, 4)
    plt.bar(['Original (Es)', 'Modified (Ge)'], [original_beat12, modified_beat12])
    plt.ylabel('Beat 12 Amplitude')
    plt.title(f'Beat 12 Amplitude Comparison: {beat12_improvement:.1f}% Improvement')
    
    plt.tight_layout()
    plt.savefig('beat12_comparison.png')
    
    return {
        'original_dr_counts': original_dr_counts,
        'modified_dr_counts': modified_dr_counts,
        'original_9_combinations': original_9_combinations,
        'modified_9_combinations': modified_9_combinations,
        'original_beat12_factor': original_beat12_factor,
        'modified_beat12_factor': modified_beat12_factor,
        'original_beat12': original_beat12,
        'modified_beat12': modified_beat12,
        'beat12_improvement': beat12_improvement
    }

def analyze_dr_combinations():
    """
    Analyze digital root combinations and their impact on various beats.
    """
    print("\nAnalyzing digital root combinations and their impact...")
    
    # Digital roots and their resonance with different beats
    dr_beat_resonance = {
        # Digital root: {beat: resonance_factor}
        4: {
            12: 1.5,  # Strong resonance with beat 12 (4×3)
            36: 1.2,  # Resonance with beat 36 (4×9)
            72: 1.0   # Moderate resonance with beat 72 (4×18)
        },
        5: {
            15: 1.5,  # Strong resonance with beat 15 (5×3)
            45: 1.2,  # Resonance with beat 45 (5×9)
            90: 1.0   # Moderate resonance with beat 90 (5×18)
        },
        9: {
            9: 2.0,   # Very strong resonance with beat 9
            27: 1.8,  # Strong resonance with beat 27 (9×3)
            81: 1.6   # Strong resonance with beat 81 (9×9)
        }
    }
    
    # Original config with 12 DR=9, 4 DR=4, 3 DR=5
    original_config = {
        4: 4,
        5: 3,
        9: 12
    }
    
    # Modified config with 11 DR=9, 4 DR=4, 4 DR=5
    modified_config = {
        4: 4,
        5: 4,
        9: 11
    }
    
    # Calculate beat scores for specific beats
    beats_to_analyze = [9, 12, 27, 36, 63, 81, 99]
    
    original_scores = {}
    modified_scores = {}
    
    for beat in beats_to_analyze:
        original_score = 0
        modified_score = 0
        
        # Base score from beat's digital root
        beat_dr = digital_root(beat)
        if is_tesla_node(beat_dr):
            base_score = beat_dr  # Tesla nodes get their own value as base
        else:
            base_score = 1  # Non-Tesla nodes get base score of 1
        
        # Add resonance scores from each digital root
        for dr, count in original_config.items():
            # Look for specific beat resonance
            if beat in dr_beat_resonance.get(dr, {}):
                original_score += count * dr_beat_resonance[dr][beat]
            # Add general resonance from digital root
            elif dr == beat_dr:
                original_score += count * 0.5
            elif is_tesla_node(dr):
                original_score += count * 0.3
        
        # Same for modified config
        for dr, count in modified_config.items():
            # Look for specific beat resonance
            if beat in dr_beat_resonance.get(dr, {}):
                modified_score += count * dr_beat_resonance[dr][beat]
            # Add general resonance from digital root
            elif dr == beat_dr:
                modified_score += count * 0.5
            elif is_tesla_node(dr):
                modified_score += count * 0.3
        
        # Multiply by base score
        original_score *= base_score
        modified_score *= base_score
        
        # Store scores
        original_scores[beat] = original_score
        modified_scores[beat] = modified_score
    
    # Print comparative results
    print("\nPredicted Beat Performance:")
    print("Beat | Original (Es) | Modified (Ge) | Change")
    print("----|--------------|--------------|-------")
    
    for beat in beats_to_analyze:
        orig_score = original_scores[beat]
        mod_score = modified_scores[beat]
        percent_change = (mod_score / orig_score - 1) * 100 if orig_score > 0 else float('inf')
        
        print(f"{beat:4d} | {orig_score:12.2f} | {mod_score:12.2f} | {percent_change:+6.1f}%")
    
    # Plot comparative results
    plt.figure(figsize=(12, 6))
    
    x = np.arange(len(beats_to_analyze))
    width = 0.35
    
    plt.bar(x - width/2, [original_scores[beat] for beat in beats_to_analyze], width, label='Original (with Es)')
    plt.bar(x + width/2, [modified_scores[beat] for beat in beats_to_analyze], width, label='Modified (with Ge)')
    
    plt.xlabel('Beat Number')
    plt.ylabel('Resonance Score')
    plt.title('Predicted Beat Performance')
    plt.xticks(x, beats_to_analyze)
    plt.legend()
    
    # Add percent change annotations
    for i, beat in enumerate(beats_to_analyze):
        orig_score = original_scores[beat]
        mod_score = modified_scores[beat]
        percent_change = (mod_score / orig_score - 1) * 100 if orig_score > 0 else float('inf')
        
        plt.text(i, max(orig_score, mod_score) + 1, f"{percent_change:+.1f}%", 
                ha='center', va='bottom', fontweight='bold',
                color='green' if percent_change > 0 else 'red')
    
    plt.tight_layout()
    plt.savefig('beat_comparative_analysis.png')
    
    return {
        'original_scores': original_scores,
        'modified_scores': modified_scores,
        'beats_analyzed': beats_to_analyze
    }

if __name__ == "__main__":
    beat12_results = simulate_beat12_performance()
    beat_analysis = analyze_dr_combinations()
    
    # Print final conclusion
    print("\nFINAL CONCLUSION:")
    print("The replacement of Es (DR=9) with Ge (DR=5) is predicted to:")
    print(f"1. Improve beat 12 performance by approximately {beat12_results['beat12_improvement']:.1f}%")
    
    # Count improved beats
    improved_beats = []
    for beat in beat_analysis['beats_analyzed']:
        orig = beat_analysis['original_scores'][beat]
        mod = beat_analysis['modified_scores'][beat]
        
        if mod > orig:
            improved_beats.append(beat)
    
    print(f"2. Improve performance on {len(improved_beats)}/{len(beat_analysis['beats_analyzed'])} analyzed beats")
    print(f"3. Specifically improve beats: {', '.join(map(str, improved_beats))}")
    
    # Check if beat 12 is the most improved
    improvements = {}
    for beat in beat_analysis['beats_analyzed']:
        orig = beat_analysis['original_scores'][beat]
        mod = beat_analysis['modified_scores'][beat]
        
        if orig > 0:
            improvements[beat] = (mod / orig - 1) * 100
    
    max_improved_beat = max(improvements.items(), key=lambda x: x[1])[0]
    print(f"4. The most improved beat is beat {max_improved_beat}")
    
    # Final recommendation
    print("\nRECOMMENDATION:")
    if beat12_results['beat12_improvement'] > 10 and len(improved_beats) >= len(beat_analysis['beats_analyzed'])//2:
        print("The replacement of Es with Ge is RECOMMENDED as it improves beat 12 performance")
        print("while maintaining good performance across the majority of important beats.")
    elif beat12_results['beat12_improvement'] > 0:
        print("The replacement of Es with Ge shows MIXED BENEFITS with some improvement in beat 12")
        print("but potential trade-offs in other beat performances.")
    else:
        print("The replacement of Es with Ge is NOT RECOMMENDED as it does not improve beat 12 performance")