"""
Comprehensive Test for Logarithmic E=mc³ Framework

This script performs comprehensive testing of the logarithmic harmonic modulation
approach for our E=mc³ framework. It tests value representation, mathematical
operations, multiplexing capability, Tesla node advantages, and more.
"""

import numpy as np
import matplotlib.pyplot as plt
import time
from datetime import datetime

# Import the logarithmic harmonic representation
from logarithmic_harmonic_representation import (
    LogarithmicHarmonicRepresentation,
    LogarithmicModulationOperations
)


def calculate_emc3_relation(mass, c_value=9):
    """Calculate energy using E=mc³ relationship."""
    return mass * (c_value ** 3)


def test_value_representation(harmonic_rep):
    """
    Test value representation across a wide range of values.
    
    Args:
        harmonic_rep: LogarithmicHarmonicRepresentation instance
        
    Returns:
        results: Dictionary of test results
    """
    print("\n=== Testing Value Representation ===")
    
    # Test values (wide range of magnitudes)
    test_values = [
        # Small values
        0.001, 0.01, 0.1, 0.333, 0.5, 0.666, 0.999,
        # Integer values
        1, 2, 3, 4, 5, 6, 7, 8, 9,
        # Tesla nodes and multiples
        3, 6, 9, 27, 36, 63, 81, 99, 108, 117, 126, 
        # Large values
        100, 500, 729, 1000, 5000, 6561, 10000, 59049, 531441
    ]
    
    # Remove duplicates
    test_values = sorted(list(set(test_values)))
    
    results = []
    errors = []
    dr_matches = []
    
    for value in test_values:
        # Convert to energy tensor
        energy_tensor = harmonic_rep.value_to_energy_tensor(value)
        
        # Extract value
        extracted = harmonic_rep.extract_value_from_energy_tensor(energy_tensor)
        
        # Calculate error
        error = abs(value - extracted) / value if value != 0 else 0
        errors.append(error)
        
        # Check digital root
        original_dr = harmonic_rep.digital_root(int(value) if value != 0 else 0)
        extracted_dr = harmonic_rep.digital_root(int(extracted) if extracted != 0 else 0)
        dr_match = original_dr == extracted_dr
        dr_matches.append(dr_match)
        
        # Store results
        results.append({
            'value': value,
            'extracted': extracted,
            'error': error,
            'original_dr': original_dr,
            'extracted_dr': extracted_dr,
            'dr_match': dr_match
        })
    
    # Calculate summary statistics
    mean_error = np.mean(errors)
    dr_match_rate = np.mean(dr_matches)
    
    print(f"Mean Error: {mean_error:.2%}")
    print(f"Digital Root Match Rate: {dr_match_rate:.2%}")
    print(f"Tested {len(test_values)} values")
    
    # Select a few results to display
    for i in [0, 8, 17, len(test_values)-1]:
        if i < len(results):
            r = results[i]
            print(f"Value: {r['value']}, Extracted: {r['extracted']}, Error: {r['error']:.2%}")
    
    return results, mean_error, dr_match_rate


def test_tesla_node_advantage(harmonic_rep):
    """
    Test whether Tesla nodes (3,6,9) show higher accuracy.
    
    Args:
        harmonic_rep: LogarithmicHarmonicRepresentation instance
        
    Returns:
        tesla_advantage: Accuracy advantage of Tesla nodes
    """
    print("\n=== Testing Tesla Node Advantage ===")
    
    # Define test values
    tesla_values = [3, 6, 9, 27, 36, 63, 81, 99, 108, 117, 126, 243, 729]
    non_tesla_values = [1, 2, 4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 20]
    
    # Remove duplicates and ensure same length
    tesla_values = list(set(tesla_values))[:10]
    non_tesla_values = list(set(non_tesla_values))[:len(tesla_values)]
    
    tesla_errors = []
    non_tesla_errors = []
    
    # Test Tesla values
    print("Testing Tesla nodes...")
    for value in tesla_values:
        energy_tensor = harmonic_rep.value_to_energy_tensor(value)
        extracted = harmonic_rep.extract_value_from_energy_tensor(energy_tensor)
        error = abs(value - extracted) / value if value != 0 else 0
        tesla_errors.append(error)
        print(f"Value: {value}, Extracted: {extracted}, Error: {error:.2%}")
    
    # Test non-Tesla values
    print("\nTesting non-Tesla nodes...")
    for value in non_tesla_values:
        energy_tensor = harmonic_rep.value_to_energy_tensor(value)
        extracted = harmonic_rep.extract_value_from_energy_tensor(energy_tensor)
        error = abs(value - extracted) / value if value != 0 else 0
        non_tesla_errors.append(error)
        print(f"Value: {value}, Extracted: {extracted}, Error: {error:.2%}")
    
    # Calculate statistics
    tesla_mean_error = np.mean(tesla_errors)
    non_tesla_mean_error = np.mean(non_tesla_errors)
    
    tesla_accuracy = 1 - tesla_mean_error
    non_tesla_accuracy = 1 - non_tesla_mean_error
    
    tesla_advantage = tesla_accuracy / non_tesla_accuracy if non_tesla_accuracy > 0 else float('inf')
    
    print(f"\nTesla Values Mean Error: {tesla_mean_error:.2%}")
    print(f"Non-Tesla Values Mean Error: {non_tesla_mean_error:.2%}")
    print(f"Tesla Advantage: {tesla_advantage:.2f}x")
    
    return tesla_advantage


def test_mathematical_operations(harmonic_rep):
    """
    Test mathematical operations using logarithmic harmonic modulation.
    
    Args:
        harmonic_rep: LogarithmicHarmonicRepresentation instance
        
    Returns:
        results: Dictionary of test results
    """
    print("\n=== Testing Mathematical Operations ===")
    
    # Initialize operations
    ops = LogarithmicModulationOperations(harmonic_rep)
    
    # Test pairs
    test_pairs = [
        (3, 9),
        (6, 6),
        (9, 3),
        (3, 27),
        (27, 3),
        (2, 10),
        (10, 2),
        (5, 7),
        (0.1, 0.3),
        (100, 200)
    ]
    
    operation_results = {
        'addition': [],
        'multiplication': [],
        'division': [],
        'exponentiation': []
    }
    
    # Test each operation
    for a, b in test_pairs:
        a_tensor = harmonic_rep.value_to_energy_tensor(a)
        b_tensor = harmonic_rep.value_to_energy_tensor(b)
        
        # Addition
        add_tensor = ops.addition(a_tensor, b_tensor)
        add_value = harmonic_rep.extract_value_from_energy_tensor(add_tensor)
        add_expected = a + b
        add_error = abs(add_value - add_expected) / add_expected if add_expected != 0 else 0
        operation_results['addition'].append({
            'a': a, 'b': b, 'result': add_value, 'expected': add_expected, 'error': add_error
        })
        
        # Multiplication
        mult_tensor = ops.multiplication(a_tensor, b_tensor)
        mult_value = harmonic_rep.extract_value_from_energy_tensor(mult_tensor)
        mult_expected = a * b
        mult_error = abs(mult_value - mult_expected) / mult_expected if mult_expected != 0 else 0
        operation_results['multiplication'].append({
            'a': a, 'b': b, 'result': mult_value, 'expected': mult_expected, 'error': mult_error
        })
        
        # Division
        div_tensor = ops.division(a_tensor, b_tensor)
        div_value = harmonic_rep.extract_value_from_energy_tensor(div_tensor)
        div_expected = a / b if b != 0 else float('inf')
        div_error = abs(div_value - div_expected) / div_expected if div_expected != 0 and div_expected != float('inf') else 0
        operation_results['division'].append({
            'a': a, 'b': b, 'result': div_value, 'expected': div_expected, 'error': div_error
        })
        
        # Exponentiation (limit to smaller values for b)
        if b <= 10:  # Avoid very large results
            exp_tensor = ops.exponentiation(a_tensor, b_tensor)
            exp_value = harmonic_rep.extract_value_from_energy_tensor(exp_tensor)
            exp_expected = a ** b
            exp_error = abs(exp_value - exp_expected) / exp_expected if exp_expected != 0 else 0
            operation_results['exponentiation'].append({
                'a': a, 'b': b, 'result': exp_value, 'expected': exp_expected, 'error': exp_error
            })
    
    # Calculate statistics
    operation_stats = {}
    for op_name, results in operation_results.items():
        errors = [r['error'] for r in results]
        mean_error = np.mean(errors)
        operation_stats[op_name] = {
            'mean_error': mean_error,
            'accuracy': 1 - mean_error
        }
        
        print(f"\n{op_name.capitalize()} Results:")
        print(f"Mean Error: {mean_error:.2%}")
        print(f"Accuracy: {1 - mean_error:.2%}")
        
        # Print a few examples
        for i in range(min(3, len(results))):
            r = results[i]
            print(f"{r['a']} {op_name} {r['b']} = {r['result']} (Expected: {r['expected']}, Error: {r['error']:.2%})")
    
    return operation_results, operation_stats


def test_emc3_calculations(harmonic_rep):
    """
    Test E=mc³ calculations using logarithmic harmonic modulation.
    
    Args:
        harmonic_rep: LogarithmicHarmonicRepresentation instance
        
    Returns:
        results: Dictionary of test results
    """
    print("\n=== Testing E=mc³ Calculations ===")
    
    # Initialize operations
    ops = LogarithmicModulationOperations(harmonic_rep)
    
    # Test masses and c values
    masses = [3, 6, 9, 12, 15, 18, 21, 24, 27]
    c_values = [3, 6, 9]
    
    all_results = []
    
    for c_value in c_values:
        print(f"\nTesting with c = {c_value}:")
        
        # Create c tensor
        c_tensor = harmonic_rep.value_to_energy_tensor(c_value)
        
        # Create c³ tensor
        c_cubed_tensor = ops.exponentiation(c_tensor, harmonic_rep.value_to_energy_tensor(3))
        c_cubed = harmonic_rep.extract_value_from_energy_tensor(c_cubed_tensor)
        print(f"c³ = {c_cubed} (Expected: {c_value**3})")
        
        for mass in masses:
            # Create mass tensor
            mass_tensor = harmonic_rep.value_to_energy_tensor(mass)
            
            # Calculate E = mc³
            energy_tensor = ops.multiplication(mass_tensor, c_cubed_tensor)
            energy = harmonic_rep.extract_value_from_energy_tensor(energy_tensor)
            
            # Calculate expected value
            expected = mass * (c_value ** 3)
            
            # Calculate error
            error = abs(energy - expected) / expected if expected != 0 else 0
            
            # Store result
            result = {
                'mass': mass,
                'c_value': c_value,
                'c_cubed': c_cubed,
                'energy': energy,
                'expected': expected,
                'error': error
            }
            all_results.append(result)
            
            print(f"Mass: {mass}, E = {energy} (Expected: {expected}, Error: {error:.2%})")
    
    # Calculate statistics
    errors = [r['error'] for r in all_results]
    mean_error = np.mean(errors)
    
    print(f"\nOverall E=mc³ Mean Error: {mean_error:.2%}")
    print(f"Overall E=mc³ Accuracy: {1 - mean_error:.2%}")
    
    # Test Tesla vs non-Tesla masses
    tesla_masses = [3, 6, 9, 27, 36, 63, 81, 99]
    non_tesla_masses = [1, 2, 4, 5, 7, 8, 10, 11]
    c_value = 9  # Use Tesla node for c
    
    tesla_errors = []
    non_tesla_errors = []
    
    print("\nTesting Tesla vs non-Tesla masses with c = 9:")
    
    c_tensor = harmonic_rep.value_to_energy_tensor(c_value)
    c_cubed_tensor = ops.exponentiation(c_tensor, harmonic_rep.value_to_energy_tensor(3))
    
    for mass in tesla_masses:
        mass_tensor = harmonic_rep.value_to_energy_tensor(mass)
        energy_tensor = ops.multiplication(mass_tensor, c_cubed_tensor)
        energy = harmonic_rep.extract_value_from_energy_tensor(energy_tensor)
        expected = mass * (c_value ** 3)
        error = abs(energy - expected) / expected if expected != 0 else 0
        tesla_errors.append(error)
    
    for mass in non_tesla_masses:
        mass_tensor = harmonic_rep.value_to_energy_tensor(mass)
        energy_tensor = ops.multiplication(mass_tensor, c_cubed_tensor)
        energy = harmonic_rep.extract_value_from_energy_tensor(energy_tensor)
        expected = mass * (c_value ** 3)
        error = abs(energy - expected) / expected if expected != 0 else 0
        non_tesla_errors.append(error)
    
    tesla_mean_error = np.mean(tesla_errors)
    non_tesla_mean_error = np.mean(non_tesla_errors)
    
    tesla_accuracy = 1 - tesla_mean_error
    non_tesla_accuracy = 1 - non_tesla_mean_error
    
    tesla_advantage = tesla_accuracy / non_tesla_accuracy if non_tesla_accuracy > 0 else float('inf')
    
    print(f"Tesla Masses Mean Error: {tesla_mean_error:.2%}")
    print(f"Non-Tesla Masses Mean Error: {non_tesla_mean_error:.2%}")
    print(f"Tesla Advantage for E=mc³: {tesla_advantage:.2f}x")
    
    return all_results, tesla_advantage


def run_all_tests():
    """Run all tests and compile results."""
    start_time = time.time()
    
    print("=== LOGARITHMIC E=MC³ FRAMEWORK TESTING ===")
    print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Initialize harmonic representation
    harmonic_rep = LogarithmicHarmonicRepresentation(
        tesla_emphasis=3.0,
        log_base=9
    )
    
    # Run tests
    value_results, value_error, dr_match_rate = test_value_representation(harmonic_rep)
    tesla_advantage = test_tesla_node_advantage(harmonic_rep)
    op_results, op_stats = test_mathematical_operations(harmonic_rep)
    emc3_results, emc3_advantage = test_emc3_calculations(harmonic_rep)
    
    # Calculate test time
    end_time = time.time()
    test_time = end_time - start_time
    
    # Compile results
    results = {
        'value_results': value_results,
        'value_error': value_error,
        'dr_match_rate': dr_match_rate,
        'tesla_advantage': tesla_advantage,
        'operation_results': op_results,
        'operation_stats': op_stats,
        'emc3_results': emc3_results,
        'emc3_advantage': emc3_advantage,
        'test_time': test_time
    }
    
    # Print summary
    print("\n=== TEST SUMMARY ===")
    print(f"Test completed in {test_time:.2f} seconds")
    print(f"Value Representation Error: {value_error:.2%}")
    print(f"Digital Root Match Rate: {dr_match_rate:.2%}")
    print(f"Tesla Node Advantage: {tesla_advantage:.2f}x")
    print("\nOperation Accuracies:")
    for op_name, stats in op_stats.items():
        print(f"  {op_name.capitalize()}: {stats['accuracy']:.2%}")
    print(f"E=mc³ Tesla Advantage: {emc3_advantage:.2f}x")
    
    # Calculate overall validation
    validation_metrics = [
        value_error < 0.01,  # Less than 1% error in value representation
        dr_match_rate > 0.9,  # Over 90% digital root preservation
        tesla_advantage > 1.0,  # Tesla nodes show advantage
        op_stats['addition']['accuracy'] > 0.9,  # Addition accuracy over 90%
        op_stats['multiplication']['accuracy'] > 0.9,  # Multiplication accuracy over 90%
        emc3_advantage > 1.0  # Tesla advantage in E=mc³ calculations
    ]
    
    validation_score = sum(validation_metrics) / len(validation_metrics)
    validation_status = "STRONG" if validation_score >= 0.8 else "MODERATE" if validation_score >= 0.5 else "WEAK"
    
    print(f"\nOverall Validation Score: {validation_score:.0%}")
    print(f"Validation Status: {validation_status}")
    
    return results, validation_score, validation_status


if __name__ == "__main__":
    results, score, status = run_all_tests()