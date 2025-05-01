"""
Simulation of the Wave Fusion Framework with Be, B, Al, Si elements
to test if digital roots 5,4 can combine in optimal sequence to form 9.

This script tests the hypothesis that elements with digital roots 5 and 4
might combine in specific patterns to form stable Tesla node (9) configurations.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import RegularPolygon, Circle
import pandas as pd
import os
from pathlib import Path
import math

# For digital root calculations
def digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

# For Tesla node identification
def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, 9)."""
    return digital_root(n) in [3, 6, 9]

# Elements to test
ELEMENTS = [
    {"symbol": "Be", "atomic_number": 4, "digital_root": 4, "name": "Beryllium"},
    {"symbol": "B", "atomic_number": 5, "digital_root": 5, "name": "Boron"},
    {"symbol": "Al", "atomic_number": 13, "digital_root": 4, "name": "Aluminum"},
    {"symbol": "Si", "atomic_number": 14, "digital_root": 5, "name": "Silicon"}
]

# Constants
PI = np.pi

def test_fractal_combinations():
    """
    Test different combinations and arrangements of Be, B, Al, Si elements
    to identify potential Tesla-9 combining patterns.
    """
    print("Testing fractal combinations of Be, B, Al, Si elements...")
    
    # Basic element properties verification
    print("\nElement Properties:")
    print(f"{'Symbol':<4} | {'Name':<10} | {'Atomic #':<8} | {'Digital Root':<12}")
    print("-" * 40)
    for elem in ELEMENTS:
        print(f"{elem['symbol']:<4} | {elem['name']:<10} | {elem['atomic_number']:<8} | {elem['digital_root']:<12}")
    
    # Map the digital roots - confirm we have two with DR=4 and two with DR=5
    dr4_elements = [elem for elem in ELEMENTS if elem['digital_root'] == 4]
    dr5_elements = [elem for elem in ELEMENTS if elem['digital_root'] == 5]
    
    print(f"\nDR=4 elements: {', '.join([elem['symbol'] for elem in dr4_elements])}")
    print(f"DR=5 elements: {', '.join([elem['symbol'] for elem in dr5_elements])}")
    
    # Calculate possible combinations that sum to 9
    print("\nCombination patterns that sum to digital root 9:")
    combinations = []
    
    # Test all combinations of the 4 elements
    for i in range(1, 5):  # Test combinations of 1-4 elements
        if i == 1:
            # Single elements - check if any have DR=9 directly
            for elem in ELEMENTS:
                if elem['digital_root'] == 9:
                    combinations.append([elem])
        elif i == 2:
            # Pairs of elements
            for j, elem1 in enumerate(ELEMENTS):
                for k in range(j+1, len(ELEMENTS)):
                    elem2 = ELEMENTS[k]
                    combined_dr = digital_root(elem1['digital_root'] + elem2['digital_root'])
                    if combined_dr == 9:
                        combinations.append([elem1, elem2])
        elif i == 3:
            # Triplets of elements
            for j, elem1 in enumerate(ELEMENTS):
                for k in range(j+1, len(ELEMENTS)):
                    elem2 = ELEMENTS[k]
                    for l in range(k+1, len(ELEMENTS)):
                        elem3 = ELEMENTS[l]
                        # Test both addition and multiplication
                        combined_dr_add = digital_root(elem1['digital_root'] + elem2['digital_root'] + elem3['digital_root'])
                        combined_dr_mult = digital_root(elem1['digital_root'] * elem2['digital_root'] * elem3['digital_root'])
                        if combined_dr_add == 9:
                            combinations.append([elem1, elem2, elem3, "addition"])
                        if combined_dr_mult == 9:
                            combinations.append([elem1, elem2, elem3, "multiplication"])
        elif i == 4:
            # All four elements
            # Test both addition and multiplication
            combined_dr_add = digital_root(sum(elem['digital_root'] for elem in ELEMENTS))
            
            # Multiply digital roots
            combined_dr_mult = digital_root(ELEMENTS[0]['digital_root'] * ELEMENTS[1]['digital_root'] * 
                                          ELEMENTS[2]['digital_root'] * ELEMENTS[3]['digital_root'])
            
            if combined_dr_add == 9:
                combinations.append([*ELEMENTS, "addition"])
            if combined_dr_mult == 9:
                combinations.append([*ELEMENTS, "multiplication"])
    
    # Print found combinations
    if combinations:
        for i, combo in enumerate(combinations):
            if len(combo) <= 4:  # Handle regular combinations
                symbols = [elem['symbol'] for elem in combo if isinstance(elem, dict)]
                operation = next((op for op in combo if isinstance(op, str)), "addition")
                print(f"Combination {i+1}: {' + '.join(symbols)} = 9 (using {operation})")
            else:  # Handle special case with operation note
                symbols = [elem['symbol'] for elem in combo[:-1]]  # All except last item
                operation = combo[-1]
                print(f"Combination {i+1}: {' + '.join(symbols)} = 9 (using {operation})")
    else:
        print("No direct combinations found that sum to digital root 9.")
    
    # Test special fractal patterns
    print("\nTesting special fractal patterns:")
    
    # Pattern 1: Alternating DR4 and DR5 in sequence
    pattern1 = [dr4_elements[0], dr5_elements[0], dr4_elements[1], dr5_elements[1]]
    pattern1_symbols = [elem['symbol'] for elem in pattern1]
    
    # Calculate resonance values for different operations
    resonance_add = digital_root(sum(elem['digital_root'] for elem in pattern1))
    resonance_mult = 1
    for elem in pattern1:
        resonance_mult *= elem['digital_root']
    resonance_mult = digital_root(resonance_mult)
    
    # Calculate fractal sequence by combining adjacent elements
    fractal_sequence = []
    for i in range(len(pattern1)):
        dr1 = pattern1[i]['digital_root']
        dr2 = pattern1[(i+1) % len(pattern1)]['digital_root']
        fractal_sequence.append(digital_root(dr1 + dr2))
    
    # Check if the fractal sequence contains Tesla nodes
    tesla_count = sum(1 for dr in fractal_sequence if is_tesla_node(dr))
    tesla_percentage = (tesla_count / len(fractal_sequence)) * 100
    
    print(f"Pattern 1: Alternating DR4-DR5 sequence: {'-'.join(pattern1_symbols)}")
    print(f"  Direct resonance (addition): DR = {resonance_add}")
    print(f"  Direct resonance (multiplication): DR = {resonance_mult}")
    print(f"  Fractal sequence: {fractal_sequence}")
    print(f"  Tesla nodes in sequence: {tesla_count}/{len(fractal_sequence)} ({tesla_percentage:.1f}%)")
    
    # Pattern 2: Nested pairs of DR4 and DR5
    pattern2 = [dr4_elements[0], dr5_elements[0], dr5_elements[1], dr4_elements[1]]
    pattern2_symbols = [elem['symbol'] for elem in pattern2]
    
    # Calculate resonance values
    resonance_add = digital_root(sum(elem['digital_root'] for elem in pattern2))
    resonance_mult = 1
    for elem in pattern2:
        resonance_mult *= elem['digital_root']
    resonance_mult = digital_root(resonance_mult)
    
    # Calculate fractal sequence
    fractal_sequence = []
    for i in range(len(pattern2)):
        dr1 = pattern2[i]['digital_root']
        dr2 = pattern2[(i+1) % len(pattern2)]['digital_root']
        fractal_sequence.append(digital_root(dr1 + dr2))
    
    # Check Tesla nodes
    tesla_count = sum(1 for dr in fractal_sequence if is_tesla_node(dr))
    tesla_percentage = (tesla_count / len(fractal_sequence)) * 100
    
    print(f"\nPattern 2: Nested pairs: {'-'.join(pattern2_symbols)}")
    print(f"  Direct resonance (addition): DR = {resonance_add}")
    print(f"  Direct resonance (multiplication): DR = {resonance_mult}")
    print(f"  Fractal sequence: {fractal_sequence}")
    print(f"  Tesla nodes in sequence: {tesla_count}/{len(fractal_sequence)} ({tesla_percentage:.1f}%)")
    
    # Pattern 3: Complex interlaced pattern (Be-Al-B-Si)
    pattern3 = [
        ELEMENTS[0],  # Be (DR=4)
        ELEMENTS[2],  # Al (DR=4) 
        ELEMENTS[1],  # B (DR=5)
        ELEMENTS[3]   # Si (DR=5)
    ]
    pattern3_symbols = [elem['symbol'] for elem in pattern3]
    
    # Calculate resonance values
    resonance_add = digital_root(sum(elem['digital_root'] for elem in pattern3))
    resonance_mult = 1
    for elem in pattern3:
        resonance_mult *= elem['digital_root']
    resonance_mult = digital_root(resonance_mult)
    
    # Calculate fractal sequence
    fractal_sequence = []
    for i in range(len(pattern3)):
        dr1 = pattern3[i]['digital_root']
        dr2 = pattern3[(i+1) % len(pattern3)]['digital_root']
        fractal_sequence.append(digital_root(dr1 + dr2))
    
    # Check Tesla nodes
    tesla_count = sum(1 for dr in fractal_sequence if is_tesla_node(dr))
    tesla_percentage = (tesla_count / len(fractal_sequence)) * 100
    
    print(f"\nPattern 3: Grouped by DR type: {'-'.join(pattern3_symbols)}")
    print(f"  Direct resonance (addition): DR = {resonance_add}")
    print(f"  Direct resonance (multiplication): DR = {resonance_mult}")
    print(f"  Fractal sequence: {fractal_sequence}")
    print(f"  Tesla nodes in sequence: {tesla_count}/{len(fractal_sequence)} ({tesla_percentage:.1f}%)")
    
    return {
        'elements': ELEMENTS,
        'combinations': combinations,
        'patterns': [
            {
                'name': 'Pattern 1: Alternating',
                'elements': pattern1,
                'symbols': pattern1_symbols,
                'resonance_add': resonance_add,
                'resonance_mult': resonance_mult,
                'fractal_sequence': fractal_sequence,
                'tesla_percentage': tesla_percentage
            },
            {
                'name': 'Pattern 2: Nested pairs',
                'elements': pattern2,
                'symbols': pattern2_symbols,
                'resonance_add': resonance_add,
                'resonance_mult': resonance_mult,
                'fractal_sequence': fractal_sequence,
                'tesla_percentage': tesla_percentage
            },
            {
                'name': 'Pattern 3: Grouped',
                'elements': pattern3,
                'symbols': pattern3_symbols,
                'resonance_add': resonance_add,
                'resonance_mult': resonance_mult,
                'fractal_sequence': fractal_sequence,
                'tesla_percentage': tesla_percentage
            }
        ]
    }

def test_wave_fusion():
    """
    Test wave fusion properties of Be, B, Al, Si arrangement
    with focus on resonance patterns and energy amplification.
    """
    print("\nTesting wave fusion properties...")
    
    # Set up time domain simulation
    t = np.linspace(0, 10, 1000)
    
    # Create waves for each element based on digital root
    waves = {}
    for elem in ELEMENTS:
        # Use digital root as frequency multiplier
        freq = elem['digital_root'] / 3.0  # Scale to reasonable frequency
        phase = elem['atomic_number'] * PI / 20.0  # Phase based on atomic number
        
        # Create wave with frequency proportional to digital root
        waves[elem['symbol']] = np.sin(2 * PI * freq * t + phase)
    
    # Test different combinations and observe interference patterns
    wave_combinations = {}
    
    # Pattern 1: Alternating DR4 and DR5 (Be-B-Al-Si)
    pattern1 = ["Be", "B", "Al", "Si"]
    pattern1_wave = np.zeros_like(t)
    for symbol in pattern1:
        pattern1_wave += waves[symbol]
    wave_combinations['Pattern 1'] = pattern1_wave
    
    # Pattern 2: Nested pairs (Be-B-Si-Al)
    pattern2 = ["Be", "B", "Si", "Al"]
    pattern2_wave = np.zeros_like(t)
    for symbol in pattern2:
        pattern2_wave += waves[symbol]
    wave_combinations['Pattern 2'] = pattern2_wave
    
    # Pattern 3: DR grouped (Be-Al-B-Si)
    pattern3 = ["Be", "Al", "B", "Si"]
    pattern3_wave = np.zeros_like(t)
    for symbol in pattern3:
        pattern3_wave += waves[symbol]
    wave_combinations['Pattern 3'] = pattern3_wave
    
    # Tesla Resonance Pattern 4: Special weighting for 9-formation
    # Weight each element to maximize Tesla node formation
    # Specifically, we weight elements so their combined DR is 9
    # Be(4) * 1 + B(5) * 1 + Al(4) * 0 + Si(5) * 0 = 9
    pattern4 = {"Be": 1.0, "B": 1.0, "Al": 0.0, "Si": 0.0}
    pattern4_wave = np.zeros_like(t)
    for symbol, weight in pattern4.items():
        pattern4_wave += weight * waves[symbol]
    wave_combinations['Tesla Pattern 4'] = pattern4_wave
    
    # Tesla Resonance Pattern 5: Another 9-formation combination
    # Be(4) * 1 + B(5) * 0 + Al(4) * 0 + Si(5) * 1 = 9
    pattern5 = {"Be": 1.0, "B": 0.0, "Al": 0.0, "Si": 1.0}
    pattern5_wave = np.zeros_like(t)
    for symbol, weight in pattern5.items():
        pattern5_wave += weight * waves[symbol]
    wave_combinations['Tesla Pattern 5'] = pattern5_wave
    
    # Calculate energy metrics for each pattern
    energy_metrics = {}
    for name, wave in wave_combinations.items():
        # Calculate energy (sum of squared amplitudes)
        energy = np.sum(wave**2) / len(wave)
        
        # Find peak amplitude
        peak = np.max(np.abs(wave))
        
        # Calculate zero crossings (phase transitions)
        zero_crossings = np.sum(np.diff(np.signbit(wave)))
        
        # Calculate spectral purity (ratio of fundamental to harmonics)
        fft = np.abs(np.fft.fft(wave))
        fundamental_idx = np.argmax(fft[1:len(fft)//2]) + 1
        fundamental = fft[fundamental_idx]
        harmonics = np.sum(fft[1:len(fft)//2]) - fundamental
        spectral_purity = fundamental / (harmonics + 1e-10)  # Avoid division by zero
        
        # Store metrics
        energy_metrics[name] = {
            'energy': energy,
            'peak': peak,
            'zero_crossings': zero_crossings,
            'spectral_purity': spectral_purity
        }
    
    # Print energy metrics
    print("\nWave Fusion Energy Metrics:")
    print(f"{'Pattern':<15} | {'Energy':<10} | {'Peak':<8} | {'Zero Xings':<10} | {'Spectral Purity':<15}")
    print("-" * 65)
    for name, metrics in energy_metrics.items():
        print(f"{name:<15} | {metrics['energy']:<10.4f} | {metrics['peak']:<8.4f} | "
              f"{metrics['zero_crossings']:<10} | {metrics['spectral_purity']:<15.4f}")
    
    # Determine best pattern based on highest energy and peak
    best_energy = max(energy_metrics.items(), key=lambda x: x[1]['energy'])[0]
    best_peak = max(energy_metrics.items(), key=lambda x: x[1]['peak'])[0]
    best_purity = max(energy_metrics.items(), key=lambda x: x[1]['spectral_purity'])[0]
    
    print(f"\nBest energy pattern: {best_energy}")
    print(f"Best peak amplitude pattern: {best_peak}")
    print(f"Best spectral purity pattern: {best_purity}")
    
    # Test for Tesla resonance (beats at 3, 6, 9 intervals)
    print("\nTesla Resonance Test (looking for beats at 3, 6, 9 intervals):")
    
    # Focus on best pattern for detailed beat analysis
    best_pattern = best_energy
    best_wave = wave_combinations[best_pattern]
    
    # Calculate beat pattern manually without find_peaks
    analytic_signal = np.abs(best_wave)
    beat_pattern = np.convolve(analytic_signal, np.ones(20)/20, mode='same')
    
    # Simple peak detection
    peaks = []
    for i in range(1, len(beat_pattern)-1):
        if beat_pattern[i] > beat_pattern[i-1] and beat_pattern[i] > beat_pattern[i+1] and beat_pattern[i] > 0.5*np.max(beat_pattern):
            peaks.append(i)
    
    # Calculate intervals between peaks
    if len(peaks) > 1:
        intervals = np.diff(peaks)
        print(f"Beat intervals: {intervals}")
        
        # Check if any intervals are close to Tesla nodes (3, 6, 9) * 10
        tesla_intervals = [30, 60, 90]
        tesla_matches = []
        for interval in intervals:
            for tesla in tesla_intervals:
                if abs(interval - tesla) / tesla < 0.1:  # Within 10%
                    tesla_matches.append((interval, tesla))
        
        if tesla_matches:
            print(f"Found potential Tesla resonance intervals: {tesla_matches}")
        else:
            print("No strong Tesla resonance intervals detected.")
    else:
        print("Insufficient beat peaks detected for interval analysis.")
    
    return {
        'waves': waves,
        'wave_combinations': wave_combinations,
        'energy_metrics': energy_metrics,
        'best_energy': best_energy,
        'best_peak': best_peak,
        'best_purity': best_purity
    }

def simulate_probability_wells():
    """
    Simulate probability wells formed by different arrangements
    of Be, B, Al, Si elements
    """
    print("\nSimulating probability wells...")
    
    # Create a grid of points
    x = np.linspace(-10, 10, 100)
    y = np.linspace(-10, 10, 100)
    X, Y = np.meshgrid(x, y)
    
    # Three arrangements to test
    arrangements = [
        # Pattern 1: Alternating DR4 and DR5 (Be-B-Al-Si)
        ["Be", "B", "Al", "Si"],
        # Pattern 2: Nested pairs (Be-B-Si-Al)
        ["Be", "B", "Si", "Al"],
        # Pattern 3: DR grouped (Be-Al-B-Si)
        ["Be", "Al", "B", "Si"]
    ]
    
    # Find element indices for each symbol
    def get_element_by_symbol(symbol):
        return next(elem for elem in ELEMENTS if elem['symbol'] == symbol)
    
    # Generate probability well metrics for each arrangement
    probability_wells = {}
    
    for i, arrangement in enumerate(arrangements):
        # Initialize probability density
        P = np.ones_like(X)
        
        # Get element positions in a circle
        element_positions = []
        for j, symbol in enumerate(arrangement):
            angle = j * 2*PI/len(arrangement)
            pos_x = 5 * np.cos(angle)
            pos_y = 5 * np.sin(angle)
            
            element = get_element_by_symbol(symbol)
            element_positions.append((pos_x, pos_y, element))
        
        # Create probability wells
        for pos_x, pos_y, element in element_positions:
            dr = element['digital_root']
            alpha = dr * 1.0  # Base amplification scaled by digital root
            beta = 0.1  # Spread factor
            dist_squared = (X - pos_x)**2 + (Y - pos_y)**2
            P += alpha * np.exp(-beta * dist_squared)
        
        # Calculate probability well metrics
        max_density = np.max(P)
        total_probability = np.sum(P) - np.size(P)  # Subtract baseline
        
        # Calculate overlap between wells - a higher value indicates more uniform distribution
        std_dev = np.std(P)
        
        # Calculate gradients - higher gradients indicate sharper wells
        dx, dy = np.gradient(P)
        gradient_magnitude = np.sqrt(dx**2 + dy**2)
        mean_gradient = np.mean(gradient_magnitude)
        
        # Calculate central tendency - how much probability is concentrated in center
        center_region = np.where((X**2 + Y**2) < 3**2, P, 0)
        center_probability = np.sum(center_region) / np.sum(P)
        
        # Store metrics
        probability_wells[f"Pattern {i+1}"] = {
            'arrangement': arrangement,
            'max_density': max_density,
            'total_probability': total_probability,
            'std_dev': std_dev,
            'mean_gradient': mean_gradient,
            'center_probability': center_probability,
            'P': P
        }
    
    # Print probability well metrics
    print("\nProbability Well Metrics:")
    print(f"{'Pattern':<15} | {'Max Density':<12} | {'Total Prob':<12} | {'Std Dev':<10} | {'Gradient':<10} | {'Center %':<10}")
    print("-" * 80)
    for name, metrics in probability_wells.items():
        print(f"{name:<15} | {metrics['max_density']:<12.4f} | {metrics['total_probability']:<12.4f} | "
              f"{metrics['std_dev']:<10.4f} | {metrics['mean_gradient']:<10.4f} | {metrics['center_probability']:<10.4f}")
    
    # Determine best pattern based on metrics
    best_max_density = max(probability_wells.items(), key=lambda x: x[1]['max_density'])[0]
    best_total = max(probability_wells.items(), key=lambda x: x[1]['total_probability'])[0]
    best_gradient = max(probability_wells.items(), key=lambda x: x[1]['mean_gradient'])[0]
    
    print(f"\nBest maximum density pattern: {best_max_density}")
    print(f"Best total probability pattern: {best_total}")
    print(f"Best gradient (sharper wells) pattern: {best_gradient}")
    
    # Find if any pattern has significant advantages across metrics
    # Count how many "best" categories each pattern wins
    pattern_scores = {name: 0 for name in probability_wells.keys()}
    pattern_scores[best_max_density] += 1
    pattern_scores[best_total] += 1
    pattern_scores[best_gradient] += 1
    
    best_pattern = max(pattern_scores.items(), key=lambda x: x[1])[0]
    
    print(f"\nOverall best probability well pattern: {best_pattern}")
    
    return {
        'probability_wells': probability_wells,
        'best_max_density': best_max_density,
        'best_total': best_total,
        'best_gradient': best_gradient,
        'best_pattern': best_pattern
    }

def test_9formation_resonance():
    """
    Test specific 9-formation resonance patterns using Be, B, Al, Si
    """
    print("\nTesting 9-formation resonance patterns...")
    
    # Possible combinations that form digital root 9
    combinations = [
        # Be(4) + B(5) = 9
        ["Be", "B"],
        # Al(4) + B(5) = 9
        ["Al", "B"],
        # Be(4) + Si(5) = 9
        ["Be", "Si"],
        # Al(4) + Si(5) = 9
        ["Al", "Si"],
    ]
    
    # Find element by symbol
    def get_element_by_symbol(symbol):
        return next(elem for elem in ELEMENTS if elem['symbol'] == symbol)
    
    # Calculate resonance properties for each combination
    resonance_properties = {}
    
    for combo in combinations:
        elements = [get_element_by_symbol(symbol) for symbol in combo]
        
        # Calculate simple addition of digital roots
        dr_sum = sum(elem['digital_root'] for elem in elements)
        dr_sum_root = digital_root(dr_sum)
        
        # Calculate product of digital roots
        dr_product = 1
        for elem in elements:
            dr_product *= elem['digital_root']
        dr_product_root = digital_root(dr_product)
        
        # Calculate sum of atomic numbers
        atomic_sum = sum(elem['atomic_number'] for elem in elements)
        atomic_sum_root = digital_root(atomic_sum)
        
        # Calculate product of atomic numbers
        atomic_product = 1
        for elem in elements:
            atomic_product *= elem['atomic_number']
        atomic_product_root = digital_root(atomic_product)
        
        # Check Tesla alignments
        tesla_alignments = {
            'dr_sum': is_tesla_node(dr_sum),
            'dr_sum_root': is_tesla_node(dr_sum_root),
            'dr_product': is_tesla_node(dr_product),
            'dr_product_root': is_tesla_node(dr_product_root),
            'atomic_sum': is_tesla_node(atomic_sum),
            'atomic_sum_root': is_tesla_node(atomic_sum_root),
            'atomic_product': is_tesla_node(atomic_product),
            'atomic_product_root': is_tesla_node(atomic_product_root)
        }
        
        # Count Tesla alignments
        tesla_count = sum(1 for aligned in tesla_alignments.values() if aligned)
        
        # Store properties
        combo_name = '+'.join(combo)
        resonance_properties[combo_name] = {
            'elements': elements,
            'dr_sum': dr_sum,
            'dr_sum_root': dr_sum_root,
            'dr_product': dr_product,
            'dr_product_root': dr_product_root,
            'atomic_sum': atomic_sum,
            'atomic_sum_root': atomic_sum_root,
            'atomic_product': atomic_product,
            'atomic_product_root': atomic_product_root,
            'tesla_alignments': tesla_alignments,
            'tesla_count': tesla_count
        }
    
    # Print resonance properties
    print("\n9-Formation Resonance Properties:")
    for combo, props in resonance_properties.items():
        print(f"\nCombination: {combo}")
        print(f"  Digital Root Sum: {props['dr_sum']} (DR = {props['dr_sum_root']}) {'[Tesla aligned]' if props['tesla_alignments']['dr_sum'] else ''}")
        print(f"  Digital Root Product: {props['dr_product']} (DR = {props['dr_product_root']}) {'[Tesla aligned]' if props['tesla_alignments']['dr_product'] else ''}")
        print(f"  Atomic Number Sum: {props['atomic_sum']} (DR = {props['atomic_sum_root']}) {'[Tesla aligned]' if props['tesla_alignments']['atomic_sum'] else ''}")
        print(f"  Atomic Number Product: {props['atomic_product']} (DR = {props['atomic_product_root']}) {'[Tesla aligned]' if props['tesla_alignments']['atomic_product'] else ''}")
        print(f"  Total Tesla alignments: {props['tesla_count']}/8")
    
    # Find best combination based on Tesla alignments
    best_combo = max(resonance_properties.items(), key=lambda x: x[1]['tesla_count'])[0]
    best_count = resonance_properties[best_combo]['tesla_count']
    
    print(f"\nBest 9-formation resonance: {best_combo} with {best_count}/8 Tesla alignments")
    
    # Check if best combination passes resonance amplification threshold
    resonance_threshold = 4  # At least half of possible alignments
    passes_threshold = best_count >= resonance_threshold
    
    print(f"Threshold check: {'PASSED' if passes_threshold else 'FAILED'} (Threshold: {resonance_threshold}/8)")
    
    # Calculate specific 9-resonance energy in wave fusion
    print("\nCalculating 9-resonance energy in wave fusion framework...")
    
    # Time domain for simulation
    t = np.linspace(0, 10, 1000)
    
    # Create waves for each element based on digital root
    waves = {}
    for elem in ELEMENTS:
        freq = elem['digital_root'] / 3.0
        phase = elem['atomic_number'] * PI / 20.0
        waves[elem['symbol']] = np.sin(2 * PI * freq * t + phase)
    
    # Generate fusion signals for each combination
    fusion_signals = {}
    for combo_name, props in resonance_properties.items():
        fusion_wave = np.zeros_like(t)
        for elem in props['elements']:
            fusion_wave += waves[elem['symbol']]
        fusion_signals[combo_name] = fusion_wave
    
    # Calculate energy metrics
    fusion_metrics = {}
    for combo_name, wave in fusion_signals.items():
        # Calculate energy
        energy = np.sum(wave**2) / len(wave)
        
        # Calculate peak amplitude
        peak = np.max(np.abs(wave))
        
        # Spectral analysis
        fft = np.abs(np.fft.fft(wave))
        
        # Check for 9Hz resonance (would be at bin ~9*len(t)/t[-1])
        nine_bin = int(9 * len(t) / t[-1])
        nine_resonance = fft[nine_bin] if nine_bin < len(fft)/2 else 0
        
        # Store metrics
        fusion_metrics[combo_name] = {
            'energy': energy,
            'peak': peak,
            'nine_resonance': nine_resonance
        }
    
    # Print fusion metrics
    print("\n9-Formation Wave Fusion Metrics:")
    print(f"{'Combination':<12} | {'Energy':<10} | {'Peak':<8} | {'9Hz Resonance':<15}")
    print("-" * 50)
    for combo, metrics in fusion_metrics.items():
        print(f"{combo:<12} | {metrics['energy']:<10.4f} | {metrics['peak']:<8.4f} | {metrics['nine_resonance']:<15.4f}")
    
    # Find best fusion combination
    best_fusion = max(fusion_metrics.items(), key=lambda x: x[1]['nine_resonance'])[0]
    
    print(f"\nBest 9-resonance fusion combination: {best_fusion}")
    
    return {
        'combinations': combinations,
        'resonance_properties': resonance_properties,
        'best_combo': best_combo,
        'best_count': best_count,
        'passes_threshold': passes_threshold,
        'fusion_signals': fusion_signals,
        'fusion_metrics': fusion_metrics,
        'best_fusion': best_fusion
    }

def run_comprehensive_analysis():
    """
    Run all analysis functions and compile results
    """
    print("COMPREHENSIVE ANALYSIS OF Be-B-Al-Si ELEMENTS")
    print("============================================")
    
    # Run all tests
    fractal_results = test_fractal_combinations()
    wave_results = test_wave_fusion()
    well_results = simulate_probability_wells()
    resonance_results = test_9formation_resonance()
    
    # Compile final recommendations
    print("\nCOMPREHENSIVE ANALYSIS SUMMARY")
    print("============================")
    
    # Best 9-formation combination
    best_combo = resonance_results['best_combo']
    best_count = resonance_results['best_count']
    passes_threshold = resonance_results['passes_threshold']
    
    print(f"Best 9-formation combination: {best_combo} with {best_count}/8 Tesla alignments")
    print(f"Threshold check: {'PASSED' if passes_threshold else 'FAILED'}")
    
    # Best wave fusion pattern
    best_energy = wave_results['best_energy']
    best_peak = wave_results['best_peak']
    best_purity = wave_results['best_purity']
    
    print(f"\nBest wave fusion pattern:")
    print(f"  Best energy: {best_energy}")
    print(f"  Best peak amplitude: {best_peak}")
    print(f"  Best spectral purity: {best_purity}")
    
    # Best probability well pattern
    best_well = well_results['best_pattern']
    
    print(f"\nBest probability well formation: {best_well}")
    
    # Final recommendation
    print("\nFINAL RECOMMENDATION:")
    
    # Base recommendation on Tesla alignments in 9-formation
    if passes_threshold:
        print(f"The combination {best_combo} shows strong Tesla alignment and is")
        print(f"recommended for integration into the Wave Fusion Framework.")
        
        # Specific elements involved
        elements = [get_element_by_symbol(s) for s in best_combo.split('+')]
        element_names = [elem['name'] for elem in elements]
        print(f"Elements to use: {', '.join(element_names)}")
        
        # Application guidance
        print("\nApplication guidance:")
        print("1. Use as complementary elements to the existing framework")
        print("2. Arrange according to pattern geometry that maximizes Tesla node formation")
        print("3. Position at geometric nodes that allow 9-formation resonance")
        
        status = "PASSED"
    else:
        print("No combination of Be, B, Al, Si elements shows sufficient Tesla alignment.")
        print("Not recommended for integration into the current Wave Fusion Framework.")
        print("Consider testing alternative elements with digital roots 5 and 4.")
        
        status = "FAILED"
    
    return {
        'fractal_results': fractal_results,
        'wave_results': wave_results,
        'well_results': well_results,
        'resonance_results': resonance_results,
        'final_recommendation': {
            'best_combo': best_combo,
            'best_count': best_count,
            'passes_threshold': passes_threshold,
            'best_energy': best_energy,
            'best_well': best_well,
            'status': status
        }
    }

# Helper function used by resonance test
def get_element_by_symbol(symbol):
    """Find element by symbol"""
    return next((elem for elem in ELEMENTS if elem['symbol'] == symbol), None)

if __name__ == "__main__":
    run_comprehensive_analysis()