"""
Phase 4 Fractal Compression Validation

This script runs validation tests for the Phase 4 Fractal Compression
to verify its effectiveness in creating compressed representations
of data using fractal self-similarity principles and the mathematical
properties of Digital Root 9 (DR9) systems.
"""

import numpy as np
import matplotlib.pyplot as plt
import time
import os
import json
import random
import math

from components.fractal_compression import FractalCompression
from components.enhanced_tesla_router import EnhancedTeslaRouter, TESLA_VALUES
from components.temporal_spatial_synchronizer import TemporalSpatialSynchronizer
from components.dr9_mathematics import dr9_calculator

def generate_test_data():
    """
    Generate test data for compression validation.
    """
    # Test Case 1: Sine wave with Tesla frequencies
    length = 500
    sin_wave = []
    # Using Tesla frequencies (3, 6, 9 Hz)
    for i in range(length):
        # Combine sine waves at different Tesla frequencies
        val = int(100 * math.sin(2 * math.pi * 3 * i / length) + 
                  50 * math.sin(2 * math.pi * 6 * i / length) +
                  25 * math.sin(2 * math.pi * 9 * i / length))
        sin_wave.append(val)
    
    # Test Case 2: Repeating patterns with Tesla values
    repeating = []
    base_pattern = [3, 6, 9, 18, 27, 36, 45, 54, 63]  # All Tesla values
    for _ in range(50):
        # Add some variation to the pattern
        variation = [val + random.randint(-2, 2) for val in base_pattern]
        repeating.extend(variation)
    
    # Test Case 3: Random data with some structure
    random_data = []
    for i in range(500):
        if i % 9 == 0:  # Every 9th element (DR9) has a special pattern
            random_data.append(i * 3)  # Multiple of 3 (Tesla)
        else:
            random_data.append(random.randint(0, 100))
    
    return {
        'sine_wave': sin_wave,
        'repeating_pattern': repeating,
        'random_with_structure': random_data
    }

def validate_fractal_compression():
    """
    Run validation tests on the Fractal Compression system.
    """
    print("Validating Fractal Compression System")
    print("=" * 50)
    
    start_time = time.time()
    
    # Create compression system
    router = EnhancedTeslaRouter()
    synchronizer = TemporalSpatialSynchronizer(router)
    compression = FractalCompression(synchronizer)
    
    # Generate test data
    test_data = generate_test_data()
    
    # Test 1: Basic Compression and Decompression
    print("\nTest 1: Basic Compression and Decompression")
    
    results = {}
    for data_name, sequence in test_data.items():
        print(f"\nCompressing {data_name} (length: {len(sequence)}):")
        
        # Compress the sequence
        compressed = compression.compress_sequence(sequence)
        
        # Get metrics
        compression_ratio = compression.compression_metrics['compression_ratio']
        tesla_alignment = compression.compression_metrics['tesla_alignment']
        dr9_alignment = compression.compression_metrics['dr9_alignment']
        execution_time = compression.compression_metrics['execution_time']
        
        print(f"Compression Ratio: {compression_ratio:.2f}x")
        print(f"Tesla Alignment: {tesla_alignment:.2f}%")
        print(f"DR9 Alignment: {dr9_alignment:.2f}%")
        print(f"Execution Time: {execution_time:.4f} seconds")
        
        # Decompress and verify
        reconstructed = compression.decompress(compressed)
        accuracy = 100.0 * (1.0 - sum(abs(a - b) for a, b in zip(sequence, reconstructed[:len(sequence)])) / 
                            sum(abs(val) for val in sequence))
        
        print(f"Reconstruction Accuracy: {accuracy:.2f}%")
        
        # Visualize and save
        vis_path = f"visualization_results/fractal_compression_{data_name}.png"
        compression.visualize_compression(sequence, compressed, vis_path)
        print(f"Visualization saved to {vis_path}")
        
        results[data_name] = {
            'compression_ratio': compression_ratio,
            'tesla_alignment': tesla_alignment,
            'dr9_alignment': dr9_alignment,
            'execution_time': execution_time,
            'accuracy': accuracy,
            'visualization_path': vis_path
        }
    
    # Test 2: Comparison with Standard Compression
    print("\nTest 2: Comparison with Standard Compression")
    
    comparison_results = {}
    for data_name, sequence in test_data.items():
        print(f"\nComparing compression for {data_name}:")
        
        comparison = compression.compare_with_standard_compression(sequence)
        
        print(f"Our Method: {comparison['our_compression_ratio']:.2f}x in {comparison['our_execution_time']:.4f}s")
        print(f"Standard Method: {comparison['std_compression_ratio']:.2f}x in {comparison['std_execution_time']:.4f}s")
        print(f"Relative Performance: {comparison['relative_performance']:.2f}x")
        
        comparison_results[data_name] = comparison
    
    # Test 3: Tesla Alignment Impact
    print("\nTest 3: Tesla Alignment Impact")
    
    # Use the sine wave for this test
    sine_wave = test_data['sine_wave']
    
    print("Comparing compression with and without Tesla alignment:")
    
    # With Tesla alignment
    with_tesla = compression.compress_sequence(sine_wave, tesla_alignment=True, dr9_refinement=False)
    with_tesla_ratio = compression.compression_metrics['compression_ratio']
    with_tesla_tesla = compression.compression_metrics['tesla_alignment']
    
    # Without Tesla alignment
    without_tesla = compression.compress_sequence(sine_wave, tesla_alignment=False, dr9_refinement=False)
    without_tesla_ratio = compression.compression_metrics['compression_ratio']
    without_tesla_tesla = compression.compression_metrics['tesla_alignment']
    
    tesla_impact = (with_tesla_ratio / without_tesla_ratio if without_tesla_ratio > 0 else 0) - 1
    
    print(f"With Tesla Alignment: {with_tesla_ratio:.2f}x compression, {with_tesla_tesla:.2f}% Tesla aligned")
    print(f"Without Tesla Alignment: {without_tesla_ratio:.2f}x compression, {without_tesla_tesla:.2f}% Tesla aligned")
    print(f"Tesla Alignment Impact: {tesla_impact*100:.2f}% improvement in compression ratio")
    
    # Test 4: DR9 Refinement Impact
    print("\nTest 4: DR9 Refinement Impact")
    
    print("Comparing compression with and without DR9 refinement:")
    
    # With DR9 refinement
    with_dr9 = compression.compress_sequence(sine_wave, tesla_alignment=True, dr9_refinement=True)
    with_dr9_ratio = compression.compression_metrics['compression_ratio']
    with_dr9_dr9 = compression.compression_metrics['dr9_alignment']
    
    # Without DR9 refinement
    without_dr9 = compression.compress_sequence(sine_wave, tesla_alignment=True, dr9_refinement=False)
    without_dr9_ratio = compression.compression_metrics['compression_ratio']
    without_dr9_dr9 = compression.compression_metrics['dr9_alignment']
    
    dr9_impact = (with_dr9_ratio / without_dr9_ratio if without_dr9_ratio > 0 else 0) - 1
    
    print(f"With DR9 Refinement: {with_dr9_ratio:.2f}x compression, {with_dr9_dr9:.2f}% DR9 aligned")
    print(f"Without DR9 Refinement: {without_dr9_ratio:.2f}x compression, {without_dr9_dr9:.2f}% DR9 aligned")
    print(f"DR9 Refinement Impact: {dr9_impact*100:.2f}% improvement in compression ratio")
    
    # Test 5: Benchmark
    print("\nTest 5: Compression Benchmark")
    
    benchmark_results = compression.run_benchmark(sequence_lengths=[100, 300, 500], iterations=2)
    
    for length, metrics in benchmark_results.items():
        print(f"\nSequence Length: {length}")
        print(f"Compression Ratio: {metrics['avg_compression_ratio']:.2f}x")
        print(f"Tesla Alignment: {metrics['avg_tesla_alignment']:.2f}%")
        print(f"DR9 Alignment: {metrics['avg_dr9_alignment']:.2f}%")
        print(f"Execution Time: {metrics['avg_execution_time']:.4f}s")
        print(f"Relative Performance: {metrics['avg_relative_performance']:.2f}x")
    
    # Validation summary
    execution_time = time.time() - start_time
    
    print("\n" + "=" * 50)
    print(f"Validation completed in {execution_time:.2f} seconds")
    
    # Determine validation success based on key metrics
    avg_compression_ratio = sum(r['compression_ratio'] for r in results.values()) / len(results)
    avg_tesla_alignment = sum(r['tesla_alignment'] for r in results.values()) / len(results)
    avg_dr9_alignment = sum(r['dr9_alignment'] for r in results.values()) / len(results)
    avg_accuracy = sum(r['accuracy'] for r in results.values()) / len(results)
    
    compression_success = avg_compression_ratio > 1.5  # At least 1.5x compression
    tesla_success = avg_tesla_alignment > 60  # At least 60% Tesla alignment
    dr9_success = avg_dr9_alignment > 20  # At least 20% DR9 alignment
    accuracy_success = avg_accuracy > 90  # At least 90% reconstruction accuracy
    
    overall_success = (compression_success and tesla_success and 
                      dr9_success and accuracy_success)
    
    if overall_success:
        print("\n✅ Fractal Compression validation PASSED!")
        print("The Phase 4 implementation is solid and ready for Phase 5 integration.")
    else:
        print("\n⚠️ Validation did not meet expected thresholds:")
        if not compression_success:
            print("- Compression ratio below threshold")
        if not tesla_success:
            print("- Tesla alignment below threshold")
        if not dr9_success:
            print("- DR9 alignment below threshold")
        if not accuracy_success:
            print("- Reconstruction accuracy below threshold")
    
    overall_results = {
        'overall_success': overall_success,
        'avg_compression_ratio': avg_compression_ratio,
        'avg_tesla_alignment': avg_tesla_alignment,
        'avg_dr9_alignment': avg_dr9_alignment,
        'avg_accuracy': avg_accuracy,
        'execution_time': execution_time,
        'detailed_results': results,
        'comparison_results': comparison_results,
        'tesla_impact': tesla_impact * 100,
        'dr9_impact': dr9_impact * 100,
        'benchmark_results': benchmark_results
    }
    
    # Save results
    os.makedirs("validation_results", exist_ok=True)
    with open("validation_results/phase4_results.json", "w") as f:
        json.dump(overall_results, f, indent=2)
    
    return overall_results

if __name__ == "__main__":
    import random
    random.seed(42)  # For reproducible validation
    validate_fractal_compression()