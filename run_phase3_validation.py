"""
Phase 3 Temporal-Spatial Synchronizer Validation

This script runs validation tests for the Phase 3 Temporal-Spatial Synchronizer
to verify its effectiveness in creating coherent mappings between temporal
sequences and spatial pathways.
"""

import numpy as np
import time
import os
import json
from collections import defaultdict
import matplotlib.pyplot as plt

from components.temporal_spatial_synchronizer import TemporalSpatialSynchronizer
from components.enhanced_tesla_router import EnhancedTeslaRouter, TESLA_VALUES
from components.dr9_mathematics import dr9_calculator

def validate_temporal_spatial_synchronizer():
    """
    Run focused validation tests on the Temporal-Spatial Synchronizer
    to confirm readiness for integration into Phase 4.
    """
    print("Validating Temporal-Spatial Synchronizer")
    print("=" * 50)
    
    start_time = time.time()
    
    # Create synchronizer instance
    router = EnhancedTeslaRouter()
    synchronizer = TemporalSpatialSynchronizer(router)
    
    # Test 1: Optimal temporal sequence generation
    print("\nTest 1: Optimal Temporal Sequence Generation")
    
    test_lengths = [12, 24, 36]
    sequence_results = []
    
    for length in test_lengths:
        print(f"\nGenerating optimal sequence of length {length}:")
        
        sequence = synchronizer.generate_optimal_temporal_sequence(
            length, 
            alignment_strength=0.8,
            chunk_alignment_strength=0.6
        )
        
        # Analyze sequence
        sequence_values = [idx + 1 for idx in sequence]  # 1-indexed values
        sequence_drs = [dr9_calculator.digital_root(val) for val in sequence_values]
        
        tesla_count = sum(1 for dr in sequence_drs if dr in TESLA_VALUES)
        dr9_count = sum(1 for dr in sequence_drs if dr == 9)
        
        tesla_percentage = (tesla_count / length) * 100
        dr9_percentage = (dr9_count / length) * 100
        
        print(f"Sequence: {sequence}")
        print(f"Digital roots: {sequence_drs}")
        print(f"Tesla percentage: {tesla_percentage:.2f}%")
        print(f"DR9 percentage: {dr9_percentage:.2f}%")
        
        sequence_results.append({
            'length': length,
            'sequence': sequence,
            'tesla_percentage': tesla_percentage,
            'dr9_percentage': dr9_percentage
        })
    
    # Calculate average Tesla percentage across sequences
    avg_tesla_percentage = sum(result['tesla_percentage'] for result in sequence_results) / len(sequence_results)
    print(f"\nAverage Tesla percentage across sequences: {avg_tesla_percentage:.2f}%")
    
    # Test 2: Temporal to spatial mapping
    print("\nTest 2: Temporal to Spatial Mapping")
    
    # Use the 24-element sequence for mapping test
    sequence_24 = next(result['sequence'] for result in sequence_results if result['length'] == 24)
    
    if not sequence_24:
        sequence_24 = synchronizer.generate_optimal_temporal_sequence(24)
    
    print(f"\nMapping sequence of length {len(sequence_24)}:")
    
    spatial_pathway = synchronizer.map_temporal_to_spatial_pathway(sequence_24)
    
    print(f"Spatial pathway length: {len(spatial_pathway)}")
    print(f"First few nodes: {spatial_pathway[:5]}")
    print(f"Last few nodes: {spatial_pathway[-5:]}")
    
    # Analyze spatial pathway
    tesla_count = 0
    dr9_count = 0
    
    for coords in spatial_pathway:
        node_value = router.tesla_router.get_node_value(coords)
        node_dr = dr9_calculator.digital_root(node_value)
        
        if node_dr in TESLA_VALUES:
            tesla_count += 1
            
            if node_dr == 9:
                dr9_count += 1
    
    pathway_length = len(spatial_pathway)
    spatial_tesla_percentage = (tesla_count / pathway_length) * 100
    spatial_dr9_percentage = (dr9_count / pathway_length) * 100
    
    print(f"Spatial Tesla percentage: {spatial_tesla_percentage:.2f}%")
    print(f"Spatial DR9 percentage: {spatial_dr9_percentage:.2f}%")
    
    # Test 3: Coherence calculation
    print("\nTest 3: Temporal-Spatial Coherence")
    
    coherence_metrics = synchronizer.calculate_temporal_spatial_coherence(sequence_24, spatial_pathway)
    
    print("Coherence metrics:")
    for metric, value in coherence_metrics.items():
        print(f"  {metric}: {value:.2f}")
    
    # Test 4: Coherence optimization
    print("\nTest 4: Coherence Optimization")
    
    optimization_result = synchronizer.optimize_for_maximum_coherence(24, iterations=3)
    
    optimized_sequence = optimization_result['sequence']
    optimized_pathway = optimization_result['pathway']
    optimized_metrics = optimization_result['metrics']
    
    print(f"Optimized sequence length: {len(optimized_sequence)}")
    print(f"Optimized pathway length: {len(optimized_pathway)}")
    print("\nOptimized metrics:")
    for metric, value in optimized_metrics.items():
        print(f"  {metric}: {value:.2f}")
    
    # Compare initial vs optimized coherence
    initial_coherence = coherence_metrics['coherence']
    optimized_coherence = optimized_metrics['coherence']
    coherence_improvement = optimized_coherence - initial_coherence
    
    print(f"\nCoherence improvement: {coherence_improvement:.2f} (from {initial_coherence:.2f} to {optimized_coherence:.2f})")
    
    # Test 5: Generate and save visualization
    print("\nTest 5: Visualization Generation")
    
    vis_path = synchronizer.save_visualization(optimization_result)
    
    print(f"Visualization saved to: {vis_path}")
    
    # Validation summary
    execution_time = time.time() - start_time
    
    print("\n" + "=" * 50)
    print(f"Validation completed in {execution_time:.2f} seconds")
    
    # Determine validation success based on key metrics
    sequence_success = avg_tesla_percentage > 60  # At least 60% Tesla alignment in sequences
    mapping_success = spatial_tesla_percentage > 60  # At least 60% Tesla alignment in pathways
    coherence_success = optimized_coherence > 40  # At least 40% coherence
    optimization_success = coherence_improvement > 0  # Positive improvement from optimization
    
    overall_success = (sequence_success and mapping_success and 
                      coherence_success and optimization_success)
    
    if overall_success:
        print("\n✅ Temporal-Spatial Synchronizer validation PASSED!")
        print("The Phase 3 implementation is solid and ready for Phase 4 integration.")
    else:
        print("\n⚠️ Validation did not meet expected thresholds:")
        if not sequence_success:
            print("- Temporal sequence Tesla alignment below threshold")
        if not mapping_success:
            print("- Spatial pathway Tesla alignment below threshold")
        if not coherence_success:
            print("- Temporal-spatial coherence below threshold")
        if not optimization_success:
            print("- Coherence optimization did not show improvement")
    
    return {
        'overall_success': overall_success,
        'avg_tesla_percentage': avg_tesla_percentage,
        'spatial_tesla_percentage': spatial_tesla_percentage,
        'initial_coherence': initial_coherence,
        'optimized_coherence': optimized_coherence,
        'coherence_improvement': coherence_improvement,
        'execution_time': execution_time,
        'visualization_path': vis_path
    }

if __name__ == "__main__":
    validate_temporal_spatial_synchronizer()