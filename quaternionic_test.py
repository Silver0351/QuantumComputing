"""
Simplified Quaternionic 4-Domain Theory Validation

This script provides a focused test of the quaternionic 4-domain theory
without the complexity of the full validation framework.

Key tests:
1. Energy amplification in 4D vs 2D domains
2. Probability well formation with 4-fold symmetry
3. Digital root conservation in quaternionic transforms
4. Beat sequence patterns at quaternionic power points
"""

import numpy as np
import matplotlib.pyplot as plt
import os
from pathlib import Path

# Create output directory
output_dir = Path("quaternionic_test_results")
output_dir.mkdir(exist_ok=True)

# Constants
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

# Test 1: Energy Amplification
def test_energy_amplification():
    """
    Test energy amplification in 2D vs 4D domain structures.
    """
    print("Testing Energy Amplification...")
    
    # Parameters
    time_points = 1000
    duration = 10.0
    t = np.linspace(0, duration, time_points)
    
    # Frequencies for different domains
    f1, f2 = 1.0, 1.5  # Dyadic (2D)
    f3, f4 = 2.0, 2.5  # Additional for Quaternionic (4D)
    
    # Generate 2D (dyadic) signal
    dyadic_signal = np.sin(2*np.pi*f1*t) + np.sin(2*np.pi*f2*t + np.pi/2)
    
    # Generate 4D (quaternionic) signal
    quaternionic_signal = (np.sin(2*np.pi*f1*t) + 
                          np.sin(2*np.pi*f2*t + np.pi/2) +
                          np.sin(2*np.pi*f3*t + np.pi) +
                          np.sin(2*np.pi*f4*t + 3*np.pi/2))
    
    # Calculate energy (sum of squared amplitudes)
    dyadic_energy = np.sum(dyadic_signal**2) / len(dyadic_signal)
    quaternionic_energy = np.sum(quaternionic_signal**2) / len(quaternionic_signal)
    
    # Theoretical expectation: 4× energy with 4 domains vs 2 domains
    energy_ratio = quaternionic_energy / dyadic_energy
    expected_ratio = 4.0
    
    print(f"  Dyadic energy: {dyadic_energy:.6f}")
    print(f"  Quaternionic energy: {quaternionic_energy:.6f}")
    print(f"  Energy ratio: {energy_ratio:.6f}×")
    print(f"  Expected ratio: {expected_ratio:.6f}×")
    print(f"  Test {'PASSED' if abs(energy_ratio - expected_ratio) < 0.5 else 'FAILED'}")
    
    # Visualize the signals
    plt.figure(figsize=(12, 6))
    plt.subplot(2, 1, 1)
    plt.plot(t[:100], dyadic_signal[:100], 'b-')
    plt.title('Dyadic (2D) Signal')
    plt.xlabel('Time')
    plt.ylabel('Amplitude')
    plt.grid(True)
    
    plt.subplot(2, 1, 2)
    plt.plot(t[:100], quaternionic_signal[:100], 'g-')
    plt.title('Quaternionic (4D) Signal')
    plt.xlabel('Time')
    plt.ylabel('Amplitude')
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig(output_dir / 'energy_amplification.png')
    
    return {
        'dyadic_energy': dyadic_energy,
        'quaternionic_energy': quaternionic_energy,
        'energy_ratio': energy_ratio,
        'expected_ratio': expected_ratio,
        'passed': abs(energy_ratio - expected_ratio) < 0.5
    }

# Test 2: Probability Well Formation
def test_probability_wells():
    """
    Test probability well formation with 2-fold vs 4-fold symmetry.
    """
    print("Testing Probability Well Formation...")
    
    # Create a grid of points
    x = np.linspace(-10, 10, 100)
    y = np.linspace(-10, 10, 100)
    X, Y = np.meshgrid(x, y)
    
    # Initialize probability distributions
    P_dyadic = np.ones_like(X)
    P_quaternionic = np.ones_like(X)
    
    # For dyadic: place two Tesla nodes at opposite positions
    tesla_positions_dyadic = [(-5, 0), (5, 0)]
    
    # For quaternionic: place four Tesla nodes in a square pattern
    tesla_positions_quaternionic = [(-5, -5), (-5, 5), (5, -5), (5, 5)]
    
    # Create probability wells for dyadic case
    for pos in tesla_positions_dyadic:
        x0, y0 = pos
        alpha = 9.0  # Base amplification factor for Tesla node
        beta = 0.1  # Spread factor
        dist_squared = (X - x0)**2 + (Y - y0)**2
        P_dyadic += alpha * np.exp(-beta * dist_squared)
    
    # Create probability wells for quaternionic case
    for pos in tesla_positions_quaternionic:
        x0, y0 = pos
        alpha = 9.0  # Same base amplification factor
        beta = 0.1  # Same spread factor
        dist_squared = (X - x0)**2 + (Y - y0)**2
        P_quaternionic += alpha * np.exp(-beta * dist_squared)
    
    # Calculate maximum amplification
    dyadic_max = np.max(P_dyadic)
    quaternionic_max = np.max(P_quaternionic)
    
    # Calculate the increase at probability well peaks
    dyadic_amplification = dyadic_max - 1.0  # Subtract baseline
    quaternionic_amplification = quaternionic_max - 1.0  # Subtract baseline
    
    # Amplification ratio - we expect a 2× ratio for max peaks
    # (Each well contributes same energy, but quaternionic has 4 wells vs 2)
    amplification_ratio = quaternionic_amplification / dyadic_amplification
    expected_ratio = 2.0  # We expect twice the probability density due to 4 wells
    
    print(f"  Dyadic amplification: {dyadic_amplification:.6f}")
    print(f"  Quaternionic amplification: {quaternionic_amplification:.6f}")
    print(f"  Amplification ratio: {amplification_ratio:.6f}×")
    print(f"  Expected ratio: {expected_ratio:.6f}×")
    print(f"  Test {'PASSED' if abs(amplification_ratio - expected_ratio) < 0.5 else 'FAILED'}")
    
    # Visualize probability wells
    plt.figure(figsize=(12, 6))
    
    plt.subplot(1, 2, 1)
    plt.contourf(X, Y, P_dyadic, 50, cmap='viridis')
    plt.colorbar(label='Probability Density')
    plt.title('Dyadic (2-fold) Probability Wells')
    plt.xlabel('x')
    plt.ylabel('y')
    
    plt.subplot(1, 2, 2)
    plt.contourf(X, Y, P_quaternionic, 50, cmap='plasma')
    plt.colorbar(label='Probability Density')
    plt.title('Quaternionic (4-fold) Probability Wells')
    plt.xlabel('x')
    plt.ylabel('y')
    
    plt.tight_layout()
    plt.savefig(output_dir / 'probability_wells.png')
    
    # Calculate total integrated probability (area under the probability density)
    dyadic_total = np.sum(P_dyadic)
    quaternionic_total = np.sum(P_quaternionic)
    total_ratio = quaternionic_total / dyadic_total
    
    print(f"  Total integrated probability ratio: {total_ratio:.6f}×")
    print(f"  Expected total ratio: 2.0× (from 4 wells vs 2 wells)")
    
    return {
        'dyadic_amplification': dyadic_amplification,
        'quaternionic_amplification': quaternionic_amplification,
        'amplification_ratio': amplification_ratio,
        'expected_ratio': expected_ratio,
        'total_ratio': total_ratio,
        'passed': abs(amplification_ratio - expected_ratio) < 0.5
    }

# Test 3: Digital Root Conservation
def test_digital_root_conservation():
    """
    Test digital root conservation across quaternionic transforms.
    """
    print("Testing Digital Root Conservation...")
    
    # Test values to examine
    test_values = [3, 6, 9, 12, 15, 18, 21, 24, 27, 36, 45, 54, 63, 72, 81]
    
    # Dyadic transform: multiply by 2 (modulo 10 for digital root effects)
    dyadic_transform = lambda x: (x * 2) % 100
    
    # Quaternionic transform: raise to power 4 (modulo 100)
    # This represents the four 90° rotations in quaternionic space
    quaternionic_transform = lambda x: (x ** 4) % 100
    
    # Count conserved digital roots
    dyadic_conserved = 0
    quaternionic_conserved = 0
    
    results = []
    
    for val in test_values:
        dr_original = digital_root(val)
        
        # Apply dyadic transform
        dyadic_result = dyadic_transform(val)
        dr_dyadic = digital_root(dyadic_result)
        
        # Apply quaternionic transform
        quaternionic_result = quaternionic_transform(val)
        dr_quaternionic = digital_root(quaternionic_result)
        
        # Check if digital roots are conserved
        dyadic_conserved += (dr_original == dr_dyadic)
        quaternionic_conserved += (dr_original == dr_quaternionic)
        
        # Save results for display
        results.append({
            'original': val,
            'dr_original': dr_original,
            'dyadic_result': dyadic_result,
            'dr_dyadic': dr_dyadic,
            'quaternionic_result': quaternionic_result,
            'dr_quaternionic': dr_quaternionic
        })
    
    # Calculate conservation rates
    dyadic_rate = dyadic_conserved / len(test_values)
    quaternionic_rate = quaternionic_conserved / len(test_values)
    
    print(f"  Dyadic conservation rate: {dyadic_rate:.4f}")
    print(f"  Quaternionic conservation rate: {quaternionic_rate:.4f}")
    print(f"  Test {'PASSED' if quaternionic_rate >= dyadic_rate else 'FAILED'}")
    
    # Display detailed results
    print("\n  Detailed Digital Root Results:")
    print("  Original -> Dyadic Transform -> Quaternionic Transform")
    print("  -------------------------------------------------------")
    
    for r in results:
        print(f"  {r['original']} (DR={r['dr_original']}) -> "
              f"{r['dyadic_result']} (DR={r['dr_dyadic']}) -> "
              f"{r['quaternionic_result']} (DR={r['dr_quaternionic']})")
    
    # Visualize conservation rates
    plt.figure(figsize=(8, 6))
    plt.bar(['Dyadic', 'Quaternionic'], [dyadic_rate, quaternionic_rate], color=['blue', 'green'])
    plt.ylim(0, 1)
    plt.ylabel('Digital Root Conservation Rate')
    plt.title('Digital Root Conservation Across Transforms')
    plt.grid(axis='y', alpha=0.3)
    plt.savefig(output_dir / 'digital_root_conservation.png')
    
    return {
        'dyadic_rate': dyadic_rate,
        'quaternionic_rate': quaternionic_rate,
        'results': results,
        'passed': quaternionic_rate >= dyadic_rate
    }

# Test 4: Beat Sequence Patterns
def test_beat_sequence():
    """
    Test beat sequence patterns and energy at quaternionic power points.
    """
    print("Testing Beat Sequence Patterns...")
    
    # Generate extended beat sequence
    beat_count = 100
    
    # Dyadic beat sequence: extra energy at powers of 3 (3, 9, 27, 81)
    dyadic_beats = np.ones(beat_count)
    
    # Quaternionic beat sequence: extra energy at powers of 4 (4, 16, 64)
    quaternionic_beats = np.ones(beat_count)
    
    # Apply Tesla node boost (both models)
    for i in range(beat_count):
        beat_number = i + 1
        dr = digital_root(beat_number)
        
        # Calculate basic Tesla boost
        if dr == 3:
            boost = 3.0
        elif dr == 6:
            boost = 6.0
        elif dr == 9:
            boost = 9.0
        else:
            boost = 1.0
        
        # Apply boost to both models
        dyadic_beats[i] *= boost
        quaternionic_beats[i] *= boost
        
        # Dyadic model: special boost at powers of 3
        if beat_number in [3, 9, 27, 81]:
            power = int(np.log(beat_number) / np.log(3))
            dyadic_beats[i] *= 3 ** power
        
        # Quaternionic model: special boost at powers of 4
        if beat_number in [4, 16, 64]:
            power = int(np.log(beat_number) / np.log(4))
            quaternionic_beats[i] *= 4 ** power
    
    # Key beats to analyze
    key_beats = [3, 4, 9, 16, 27, 64, 81]
    key_dyadic_values = [dyadic_beats[i-1] for i in key_beats]
    key_quaternionic_values = [quaternionic_beats[i-1] for i in key_beats]
    
    # Calculate energy at critical points
    q_ratio_3vs4 = quaternionic_beats[3] / dyadic_beats[2]
    q_ratio_9vs16 = quaternionic_beats[15] / dyadic_beats[8]
    q_ratio_27vs64 = quaternionic_beats[63] / dyadic_beats[26]
    
    # Expected relationship: quaternionic beats at 4, 16, 64 should be
    # stronger than dyadic beats at 3, 9, 27
    expected_ratio_min = 1.2  # At least 20% stronger
    
    print(f"  Beat 4 ÷ Beat 3 ratio: {q_ratio_3vs4:.4f}×")
    print(f"  Beat 16 ÷ Beat 9 ratio: {q_ratio_9vs16:.4f}×")
    print(f"  Beat 64 ÷ Beat 27 ratio: {q_ratio_27vs64:.4f}×")
    print(f"  Expected ratio: > {expected_ratio_min:.1f}×")
    print(f"  Test {'PASSED' if all(r > expected_ratio_min for r in [q_ratio_3vs4, q_ratio_9vs16, q_ratio_27vs64]) else 'FAILED'}")
    
    # Visualize beat sequences
    plt.figure(figsize=(12, 8))
    
    beats = np.arange(1, beat_count + 1)
    
    # Log scale for better visualization
    plt.subplot(2, 1, 1)
    plt.plot(beats, dyadic_beats, 'b-', label='Dyadic beats')
    plt.plot(key_beats, [dyadic_beats[i-1] for i in key_beats], 'ro', markersize=8)
    
    # Annotate key beats
    for i, beat in enumerate(key_beats):
        plt.annotate(f"{beat}", (beat, dyadic_beats[beat-1]), 
                     textcoords="offset points", xytext=(0,10), ha='center')
    
    plt.title('Dyadic Beat Sequence (powers of 3)')
    plt.xlabel('Beat Number')
    plt.ylabel('Energy Factor')
    plt.grid(True)
    plt.yscale('log')
    
    plt.subplot(2, 1, 2)
    plt.plot(beats, quaternionic_beats, 'g-', label='Quaternionic beats')
    plt.plot(key_beats, [quaternionic_beats[i-1] for i in key_beats], 'ro', markersize=8)
    
    # Annotate key beats
    for i, beat in enumerate(key_beats):
        plt.annotate(f"{beat}", (beat, quaternionic_beats[beat-1]), 
                     textcoords="offset points", xytext=(0,10), ha='center')
    
    plt.title('Quaternionic Beat Sequence (powers of 4)')
    plt.xlabel('Beat Number')
    plt.ylabel('Energy Factor')
    plt.grid(True)
    plt.yscale('log')
    
    plt.tight_layout()
    plt.savefig(output_dir / 'beat_sequence.png')
    
    return {
        'q_ratio_3vs4': q_ratio_3vs4,
        'q_ratio_9vs16': q_ratio_9vs16,
        'q_ratio_27vs64': q_ratio_27vs64,
        'expected_ratio_min': expected_ratio_min,
        'key_dyadic_values': key_dyadic_values,
        'key_quaternionic_values': key_quaternionic_values,
        'passed': all(r > expected_ratio_min for r in [q_ratio_3vs4, q_ratio_9vs16, q_ratio_27vs64])
    }

# Run all tests and summarize results
def run_all_tests():
    """Run all tests and summarize results."""
    print("QUATERNIONIC 4-DOMAIN THEORY VALIDATION")
    print("======================================")
    
    results = {}
    results['energy_amplification'] = test_energy_amplification()
    print("")
    results['probability_wells'] = test_probability_wells()
    print("")
    results['digital_root_conservation'] = test_digital_root_conservation()
    print("")
    results['beat_sequence'] = test_beat_sequence()
    
    # Summary of results
    print("\nSUMMARY OF RESULTS")
    print("=================")
    passed_count = sum(1 for test in results.values() if test['passed'])
    total_count = len(results)
    
    for test_name, test_results in results.items():
        status = "PASSED" if test_results['passed'] else "FAILED"
        print(f"  {test_name}: {status}")
    
    print(f"\nOverall: {passed_count}/{total_count} tests passed")
    print(f"Validation {'SUCCESSFUL' if passed_count == total_count else 'FAILED'}")
    
    # Generate summary chart
    plt.figure(figsize=(10, 6))
    test_names = list(results.keys())
    test_status = [results[name]['passed'] for name in test_names]
    colors = ['green' if status else 'red' for status in test_status]
    
    plt.bar(test_names, [1]*len(test_names), color=colors)
    plt.ylim(0, 1.5)
    plt.yticks([])
    plt.xticks(rotation=45, ha='right')
    
    for i, name in enumerate(test_names):
        status = "PASSED" if test_status[i] else "FAILED"
        plt.text(i, 0.5, status, ha='center', va='center', color='white', fontweight='bold')
    
    plt.title(f'Quaternionic 4-Domain Theory Validation: {passed_count}/{total_count} Tests Passed')
    plt.tight_layout()
    plt.savefig(output_dir / 'validation_summary.png')
    
    # Save detailed report
    with open(output_dir / 'validation_report.md', 'w') as f:
        f.write("# Quaternionic 4-Domain Theory Validation Report\n\n")
        f.write(f"## Summary: {passed_count}/{total_count} Tests Passed\n\n")
        
        for test_name, test_results in results.items():
            status = "PASSED" if test_results['passed'] else "FAILED"
            f.write(f"### {test_name.replace('_', ' ').title()}: {status}\n\n")
            
            # Write key metrics for each test
            for key, value in test_results.items():
                if key != 'passed' and key != 'results':
                    if isinstance(value, float):
                        f.write(f"- {key}: {value:.6f}\n")
                    else:
                        f.write(f"- {key}: {value}\n")
            
            f.write("\n")
        
        f.write("\n## Conclusion\n\n")
        if passed_count == total_count:
            f.write("The quaternionic 4-domain approach has been successfully validated. It resolves the "
                   "symmetry issues encountered with the triangular approach by properly aligning with "
                   "the natural 4-fold symmetry of Fourier transforms.\n\n"
                   "The key improvements include:\n"
                   "1. Proper energy amplification (4× with 4 domains)\n"
                   "2. Well-formed probability wells with 4-fold symmetry\n"
                   "3. Digital root conservation across quaternionic transforms\n"
                   "4. Enhanced beat sequence with quaternionic power points\n\n"
                   "Recommendation: Implement the quaternionic 4-domain approach in the Wave Fusion Framework.")
        else:
            f.write("The quaternionic 4-domain approach has not been fully validated. "
                   "Further refinement is needed before implementation.")
    
    return results

if __name__ == "__main__":
    run_all_tests()