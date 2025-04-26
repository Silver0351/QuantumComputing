"""
Simplified Test for E=mc³ Framework

This script provides a simplified test of the E=mc³ framework using our enhanced 
harmonic modulation approach. It focuses on basic validation of the framework without
the full complexity of the Merkle tree structure.
"""

import numpy as np
import matplotlib.pyplot as plt
import time
from datetime import datetime

# Import key components from our framework
from harmonic_modulation_simulation_v3 import (
    MultiplexingHarmonicRepresentation,
    MultiplexedModulationOperations,
    QuantumGravitationalField
)

def digital_root(n):
    """Calculate digital root of a number (1-9)."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def calculate_emc3_relation(mass, c_value=9):
    """Calculate energy using E=mc³ relationship."""
    return mass * (c_value ** 3)

def test_harmonic_representation():
    """Test the harmonic representation of values."""
    print("Testing harmonic representation...")
    
    # Initialize harmonic representation
    harmonic_rep = MultiplexingHarmonicRepresentation(
        tesla_emphasis=3.0,
        conservation_factor=0.98,
        prime_factor_mapping=True
    )
    
    # Test conversion of values to signals and back
    test_values = [3, 6, 9, 12, 15, 18, 21, 24, 27]
    results = []
    
    for value in test_values:
        # Convert to signal
        signal = harmonic_rep.value_to_signal(value)
        
        # Convert back to value
        extracted = harmonic_rep.extract_value_from_signal(signal)
        
        # Calculate error
        error = abs(value - extracted) / value if value != 0 else 0
        
        # Calculate digital roots
        dr_original = digital_root(value)
        dr_extracted = digital_root(int(extracted))
        
        results.append({
            'value': value,
            'extracted': extracted,
            'error': error,
            'dr_original': dr_original,
            'dr_extracted': dr_extracted,
            'dr_match': dr_original == dr_extracted
        })
    
    # Print results
    print("\nHarmonic Representation Results:")
    for result in results:
        print(f"Value: {result['value']}, Extracted: {result['extracted']:.2f}, Error: {result['error']:.2%}")
        print(f"Digital Root: Original {result['dr_original']}, Extracted {result['dr_extracted']}, Match: {result['dr_match']}")
    
    # Calculate summary statistics
    mean_error = np.mean([r['error'] for r in results])
    dr_match_rate = np.mean([r['dr_match'] for r in results])
    
    print(f"\nMean Error: {mean_error:.2%}")
    print(f"Digital Root Match Rate: {dr_match_rate:.2%}")
    
    # Test Tesla node advantage
    tesla_values = [3, 6, 9, 27, 36, 63]
    non_tesla_values = [1, 2, 4, 5, 7, 8]
    
    tesla_errors = []
    non_tesla_errors = []
    
    for value in tesla_values:
        signal = harmonic_rep.value_to_signal(value)
        extracted = harmonic_rep.extract_value_from_signal(signal)
        error = abs(value - extracted) / value if value != 0 else 0
        tesla_errors.append(error)
    
    for value in non_tesla_values:
        signal = harmonic_rep.value_to_signal(value)
        extracted = harmonic_rep.extract_value_from_signal(signal)
        error = abs(value - extracted) / value if value != 0 else 0
        non_tesla_errors.append(error)
    
    tesla_mean_error = np.mean(tesla_errors)
    non_tesla_mean_error = np.mean(non_tesla_errors)
    tesla_advantage = (1 - tesla_mean_error) / (1 - non_tesla_mean_error) if non_tesla_mean_error < 1 else float('inf')
    
    print(f"\nTesla Values Mean Error: {tesla_mean_error:.2%}")
    print(f"Non-Tesla Values Mean Error: {non_tesla_mean_error:.2%}")
    print(f"Tesla Advantage: {tesla_advantage:.2f}x")
    
    return results, tesla_advantage

def test_emc3_calculations():
    """Test E=mc³ calculations using harmonic modulation."""
    print("\nTesting E=mc³ calculations...")
    
    # Initialize harmonic representation and operations
    harmonic_rep = MultiplexingHarmonicRepresentation(
        tesla_emphasis=3.0,
        conservation_factor=0.98,
        prime_factor_mapping=True
    )
    
    modulation_ops = MultiplexedModulationOperations(
        harmonic_rep,
        stability_factor=0.3,
        conservation_strength=0.98
    )
    
    # Test mass values
    mass_values = [3, 6, 9, 12, 15, 18, 21, 24, 27]
    c_value = 9  # Tesla node value for c
    
    # Calculate standard E=mc³ values
    standard_energy_values = [calculate_emc3_relation(m, c_value) for m in mass_values]
    
    # Calculate using harmonic modulation
    harmonic_energy_values = []
    
    for mass in mass_values:
        # Create signal for mass
        mass_signal = harmonic_rep.value_to_signal(mass)
        
        # Create signal for c³ (using exponentiation)
        c_signal = harmonic_rep.value_to_signal(c_value)
        c_cubed_signal = modulation_ops.exponentiation(c_signal, harmonic_rep.value_to_signal(3))
        
        # Calculate mass * c³ using multiplication
        energy_signal = modulation_ops.multiplication(mass_signal, c_cubed_signal)
        
        # Extract energy value
        energy_value = harmonic_rep.extract_value_from_signal(energy_signal)
        harmonic_energy_values.append(energy_value)
    
    # Calculate errors
    errors = [abs(harmonic_energy_values[i] - standard_energy_values[i]) / standard_energy_values[i] 
              for i in range(len(mass_values))]
    
    # Print results
    print("\nE=mc³ Calculation Results:")
    for i in range(len(mass_values)):
        print(f"Mass: {mass_values[i]}, c³: {c_value**3}, Standard Energy: {standard_energy_values[i]}")
        print(f"Harmonic Energy: {harmonic_energy_values[i]:.2f}, Error: {errors[i]:.2%}")
    
    # Calculate summary statistics
    mean_error = np.mean(errors)
    
    print(f"\nMean Error: {mean_error:.2%}")
    
    # Test E=mc³ relationship for Tesla vs non-Tesla masses
    tesla_masses = [3, 6, 9, 27, 36, 63]
    non_tesla_masses = [1, 2, 4, 5, 7, 8]
    
    tesla_errors = []
    non_tesla_errors = []
    
    for mass in tesla_masses:
        standard_energy = calculate_emc3_relation(mass, c_value)
        
        mass_signal = harmonic_rep.value_to_signal(mass)
        c_signal = harmonic_rep.value_to_signal(c_value)
        c_cubed_signal = modulation_ops.exponentiation(c_signal, harmonic_rep.value_to_signal(3))
        energy_signal = modulation_ops.multiplication(mass_signal, c_cubed_signal)
        energy_value = harmonic_rep.extract_value_from_signal(energy_signal)
        
        error = abs(energy_value - standard_energy) / standard_energy
        tesla_errors.append(error)
    
    for mass in non_tesla_masses:
        standard_energy = calculate_emc3_relation(mass, c_value)
        
        mass_signal = harmonic_rep.value_to_signal(mass)
        c_signal = harmonic_rep.value_to_signal(c_value)
        c_cubed_signal = modulation_ops.exponentiation(c_signal, harmonic_rep.value_to_signal(3))
        energy_signal = modulation_ops.multiplication(mass_signal, c_cubed_signal)
        energy_value = harmonic_rep.extract_value_from_signal(energy_signal)
        
        error = abs(energy_value - standard_energy) / standard_energy
        non_tesla_errors.append(error)
    
    tesla_mean_error = np.mean(tesla_errors)
    non_tesla_mean_error = np.mean(non_tesla_errors)
    tesla_advantage = (1 - tesla_mean_error) / (1 - non_tesla_mean_error) if non_tesla_mean_error < 1 else float('inf')
    
    print(f"\nTesla Masses Mean Error: {tesla_mean_error:.2%}")
    print(f"Non-Tesla Masses Mean Error: {non_tesla_mean_error:.2%}")
    print(f"Tesla Advantage for E=mc³: {tesla_advantage:.2f}x")
    
    return harmonic_energy_values, tesla_advantage

def test_multiplexing_capability():
    """Test the ability to process multiple values simultaneously."""
    print("\nTesting multiplexing capability...")
    
    # Initialize harmonic representation
    harmonic_rep = MultiplexingHarmonicRepresentation(
        tesla_emphasis=3.0,
        conservation_factor=0.98,
        prime_factor_mapping=True,
        multiplexing_channels=4
    )
    
    modulation_ops = MultiplexedModulationOperations(
        harmonic_rep,
        stability_factor=0.3,
        conservation_strength=0.98
    )
    
    # Test multiplex values
    mass_values = [3, 6, 9, 12]
    c_value = 9
    
    # Calculate standard E=mc³ values
    standard_energy_values = [calculate_emc3_relation(m, c_value) for m in mass_values]
    
    # Create multiplexed signals
    multiplexed_masses = harmonic_rep.multiplex_values(mass_values)
    c_tensor = harmonic_rep.value_to_energy_tensor(c_value)
    
    # Simulate multiplexed calculation
    # First calculate c³
    c_cubed = modulation_ops.exponentiation(c_tensor, harmonic_rep.value_to_energy_tensor(3))
    
    # Then multiply each mass by c³ simultaneously
    result_tensor = modulation_ops.multiplication(multiplexed_masses, c_cubed)
    
    # Extract individual results
    harmonic_energy_values = harmonic_rep.demultiplex_signal(result_tensor)
    
    # Cap length to match mass_values
    harmonic_energy_values = harmonic_energy_values[:len(mass_values)]
    
    # Calculate errors
    errors = []
    for i in range(len(harmonic_energy_values)):
        if i < len(standard_energy_values):
            error = abs(harmonic_energy_values[i] - standard_energy_values[i]) / standard_energy_values[i]
            errors.append(error)
    
    # Print results
    print("\nMultiplexed E=mc³ Calculation Results:")
    for i in range(len(harmonic_energy_values)):
        if i < len(mass_values):
            print(f"Mass: {mass_values[i]}, Standard Energy: {standard_energy_values[i]}")
            print(f"Harmonic Energy: {harmonic_energy_values[i]:.2f}, Error: {errors[i]:.2%}")
    
    # Calculate summary statistics
    if errors:
        mean_error = np.mean(errors)
        print(f"\nMean Error: {mean_error:.2%}")
        return harmonic_energy_values, mean_error
    else:
        print("\nNo results to analyze.")
        return [], 1.0

def test_quantum_gravitational_effects():
    """Test the effect of quantum gravity on calculations."""
    print("\nTesting quantum gravitational effects...")
    
    # Initialize harmonic representation with gravitational field
    harmonic_rep = MultiplexingHarmonicRepresentation(
        tesla_emphasis=3.0,
        conservation_factor=0.98,
        prime_factor_mapping=True
    )
    
    # Get the gravitational field
    gravity_field = harmonic_rep.gravitational_field
    
    # Test values
    test_values = [3, 6, 9, 12, 15, 18, 21, 24, 27]
    
    # Calculate values with and without gravitational effects
    standard_results = []
    gravity_results = []
    
    for value in test_values:
        # Create energy tensor without gravity
        tensor = harmonic_rep.value_to_energy_tensor(value)
        
        # Extract value without gravity
        standard_value = harmonic_rep.extract_value_from_energy_tensor(tensor)
        standard_results.append(standard_value)
        
        # Apply gravitational effects
        gravity_tensor = gravity_field.apply_gravitational_effects(tensor.copy())
        
        # Extract value with gravity
        gravity_value = harmonic_rep.extract_value_from_energy_tensor(gravity_tensor)
        gravity_results.append(gravity_value)
    
    # Calculate differential
    differentials = [gravity_results[i] - standard_results[i] for i in range(len(test_values))]
    rel_differentials = [differentials[i] / test_values[i] for i in range(len(test_values))]
    
    # Print results
    print("\nQuantum Gravitational Effects:")
    for i in range(len(test_values)):
        print(f"Value: {test_values[i]}, Standard: {standard_results[i]:.2f}, With Gravity: {gravity_results[i]:.2f}")
        print(f"Differential: {differentials[i]:.2f} ({rel_differentials[i]:.2%})")
    
    # Calculate for Tesla vs non-Tesla values
    tesla_values = [3, 6, 9, 27, 36, 63]
    non_tesla_values = [1, 2, 4, 5, 7, 8]
    
    tesla_diffs = []
    non_tesla_diffs = []
    
    for value in tesla_values:
        tensor = harmonic_rep.value_to_energy_tensor(value)
        standard_value = harmonic_rep.extract_value_from_energy_tensor(tensor)
        gravity_tensor = gravity_field.apply_gravitational_effects(tensor.copy())
        gravity_value = harmonic_rep.extract_value_from_energy_tensor(gravity_tensor)
        diff = abs(gravity_value - standard_value) / value
        tesla_diffs.append(diff)
    
    for value in non_tesla_values:
        tensor = harmonic_rep.value_to_energy_tensor(value)
        standard_value = harmonic_rep.extract_value_from_energy_tensor(tensor)
        gravity_tensor = gravity_field.apply_gravitational_effects(tensor.copy())
        gravity_value = harmonic_rep.extract_value_from_energy_tensor(gravity_tensor)
        diff = abs(gravity_value - standard_value) / value
        non_tesla_diffs.append(diff)
    
    tesla_mean_diff = np.mean(tesla_diffs)
    non_tesla_mean_diff = np.mean(non_tesla_diffs)
    
    print(f"\nTesla Values Mean Gravitational Effect: {tesla_mean_diff:.2%}")
    print(f"Non-Tesla Values Mean Gravitational Effect: {non_tesla_mean_diff:.2%}")
    print(f"Ratio: {tesla_mean_diff/non_tesla_mean_diff if non_tesla_mean_diff > 0 else float('inf'):.2f}x")
    
    return gravity_results, tesla_mean_diff / non_tesla_mean_diff if non_tesla_mean_diff > 0 else float('inf')

def run_all_tests():
    """Run all tests and compile results."""
    print("===== E=mc³ FRAMEWORK TESTING =====")
    
    # Track time
    start_time = time.time()
    
    # Run tests
    repr_results, repr_advantage = test_harmonic_representation()
    emc3_results, emc3_advantage = test_emc3_calculations()
    multiplex_results, multiplex_error = test_multiplexing_capability()
    gravity_results, gravity_ratio = test_quantum_gravitational_effects()
    
    # End time
    end_time = time.time()
    total_time = end_time - start_time
    
    # Print summary
    print("\n===== TEST SUMMARY =====")
    print(f"Total test time: {total_time:.2f} seconds")
    print(f"Harmonic Representation Tesla Advantage: {repr_advantage:.2f}x")
    print(f"E=mc³ Calculation Tesla Advantage: {emc3_advantage:.2f}x")
    print(f"Multiplexing Mean Error: {multiplex_error:.2%}")
    print(f"Gravitational Effect Ratio (Tesla/Non-Tesla): {gravity_ratio:.2f}x")
    
    # Determine overall validation status
    validation_metrics = [
        repr_advantage > 1.0,  # Tesla advantage in representation
        emc3_advantage > 1.0,  # Tesla advantage in E=mc³ calculations
        multiplex_error < 0.5,  # Reasonable multiplexing error
        gravity_ratio > 1.0    # Stronger gravitational effects on Tesla nodes
    ]
    
    validation_score = sum(validation_metrics) / len(validation_metrics)
    validation_status = "STRONG" if validation_score >= 0.75 else "MODERATE" if validation_score >= 0.5 else "WEAK"
    
    print(f"\nOverall Validation Score: {validation_score:.0%}")
    print(f"Validation Status: {validation_status}")
    
    return {
        'repr_results': repr_results,
        'emc3_results': emc3_results,
        'multiplex_results': multiplex_results,
        'gravity_results': gravity_results,
        'repr_advantage': repr_advantage,
        'emc3_advantage': emc3_advantage,
        'multiplex_error': multiplex_error,
        'gravity_ratio': gravity_ratio,
        'validation_score': validation_score,
        'validation_status': validation_status,
        'test_time': total_time
    }

if __name__ == "__main__":
    # Run all tests
    results = run_all_tests()