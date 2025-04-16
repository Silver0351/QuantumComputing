"""
Phase 2 Enhanced Tesla Router Validation

This script runs a focused subset of validation tests for the Enhanced Tesla Router
to verify that the Phase 2 implementation is ready for integration into Phase 3.
"""

import numpy as np
import time
import os
import json
from collections import defaultdict

from components.enhanced_tesla_router import EnhancedTeslaRouter, OPERATION_TYPES, TESLA_VALUES
from components.dr9_mathematics import dr9_calculator

def validate_tesla_router_functionality():
    """
    Run focused validation tests on the Enhanced Tesla Router
    to confirm readiness for Phase 3 integration.
    """
    print("Validating Enhanced Tesla Router Functionality")
    print("=" * 50)
    
    start_time = time.time()
    
    # Create router instance
    router = EnhancedTeslaRouter()
    
    # Test 1: Basic operation resistance reduction
    print("\nTest 1: Basic Operation Resistance Reduction")
    
    test_operations = [
        ('AND', [3, 9]),
        ('OR', [6, 3]),
        ('XOR', [9, 3]),
        ('NOT', [6])
    ]
    
    operation_results = []
    
    for op_type, inputs in test_operations:
        result = router.execute_operation(op_type, inputs, mode='numerical')
        
        print(f"\n{op_type} {inputs} = {result['result']}")
        print(f"Original resistance: {result['original_resistance']:.4f}")
        print(f"Normalized resistance: {result['normalized_resistance']:.4f}")
        print(f"Resistance reduction: {result['resistance_reduction']:.2f}%")
        
        operation_results.append({
            'operation': op_type,
            'inputs': inputs,
            'result': result['result'],
            'resistance_reduction': result['resistance_reduction']
        })
    
    # Calculate average resistance reduction across operations
    avg_reduction = sum(r['resistance_reduction'] for r in operation_results) / len(operation_results)
    print(f"\nAverage resistance reduction: {avg_reduction:.2f}%")
    
    # Test 2: Tesla normalization
    print("\nTest 2: Tesla Normalization Effectiveness")
    
    test_values = [2, 7, 11, 16, 22, 43, 99, 101, 256, 365, 729]
    
    for val in test_values:
        dr_before = dr9_calculator.digital_root(val)
        norm_val, offset = router._normalize_for_tesla(val)
        dr_after = dr9_calculator.digital_root(norm_val)
        
        print(f"Value: {val} (DR: {dr_before}) → {norm_val} (DR: {dr_after}), Offset: {offset}")
    
    # Test 3: Pathway Tesla alignment
    print("\nTest 3: Pathway Tesla Alignment")
    
    test_paths = [
        ((0, 0, 0), (3, 3, 3)),
        ((0, 0, 0), (6, 6, 6)),
        ((0, 0, 0), (8, 8, 8))
    ]
    
    pathway_results = []
    
    for start, end in test_paths:
        path, resistance, metrics = router._find_optimal_pathway(start, end)
        
        print(f"\nPath: {start} → {end}")
        print(f"Path length: {metrics['length']} nodes")
        print(f"Tesla nodes: {metrics['tesla_percentage']:.2f}%")
        print(f"DR9 nodes: {metrics['dr9_percentage']:.2f}%")
        print(f"Average resistance: {metrics['average_resistance']:.4f}")
        
        pathway_results.append({
            'start': start,
            'end': end,
            'tesla_percentage': metrics['tesla_percentage'],
            'dr9_percentage': metrics['dr9_percentage'],
            'average_resistance': metrics['average_resistance']
        })
    
    # Calcuate average percentage of Tesla nodes in pathways
    avg_tesla_percentage = sum(p['tesla_percentage'] for p in pathway_results) / len(pathway_results)
    print(f"\nAverage Tesla node percentage: {avg_tesla_percentage:.2f}%")
    
    # Test 4: Temporal-spatial mapping coherence
    print("\nTest 4: Temporal-Spatial Mapping Coherence")
    
    # Test a few key temporal indices
    test_indices = [0, 72, 144, 216, 240, 360, 480, 600, 720, 728]
    
    print("Temporal to Spatial Mapping:")
    for idx in test_indices:
        coords = router.temporal_mapper.temporal_to_spatial(idx)
        value = idx + 1  # 1-indexed value
        dr = dr9_calculator.digital_root(value)
        is_tesla = "Yes" if dr in TESLA_VALUES else "No"
        is_dr9 = "Yes" if dr == 9 else "No"
        
        print(f"Temporal index {idx} → Spatial coordinates {coords}, Value: {value}, DR: {dr}, Tesla: {is_tesla}, DR9: {is_dr9}")
    
    # Test optimal sequence generation
    print("\nOptimal Temporal Sequence (Tesla-aligned):")
    optimal_sequence = router.temporal_mapper.find_optimal_temporal_sequence(12, prefer_tesla=True)
    sequence_metrics = router.temporal_mapper.analyze_sequence_dr9_alignment(optimal_sequence)
    
    print(f"Sequence: {optimal_sequence}")
    print(f"Tesla percentage: {sequence_metrics['tesla_percentage']:.2f}%")
    print(f"DR9 percentage: {sequence_metrics['dr9_percentage']:.2f}%")
    
    # Validation summary
    execution_time = time.time() - start_time
    
    print("\n" + "=" * 50)
    print(f"Validation completed in {execution_time:.2f} seconds")
    
    # Determine validation success
    operation_success = avg_reduction > 20  # At least 20% avg resistance reduction
    normalization_success = all(dr9_calculator.is_tesla_number(dr9_calculator.digital_root(norm_val)) 
                         for val, norm_val, _ in [(val, *router._normalize_for_tesla(val)) for val in test_values])
    pathway_success = avg_tesla_percentage > 60  # At least 60% Tesla nodes
    temporal_success = sequence_metrics['tesla_percentage'] > 50  # At least 50% Tesla positions
    
    overall_success = (operation_success and normalization_success and 
                       pathway_success and temporal_success)
    
    if overall_success:
        print("\n✅ Enhanced Tesla Router validation PASSED!")
        print("The Phase 2 implementation is solid and ready for Phase 3 integration.")
    else:
        print("\n⚠️ Validation did not meet expected thresholds:")
        if not operation_success:
            print("- Operation resistance reduction below threshold")
        if not normalization_success:
            print("- Tesla normalization not consistently working")
        if not pathway_success:
            print("- Pathway Tesla alignment below threshold")
        if not temporal_success:
            print("- Temporal sequence Tesla alignment below threshold")
    
    return {
        'overall_success': overall_success,
        'operation_results': operation_results,
        'avg_reduction': avg_reduction,
        'pathway_results': pathway_results,
        'avg_tesla_percentage': avg_tesla_percentage,
        'temporal_metrics': sequence_metrics,
        'execution_time': execution_time
    }

if __name__ == "__main__":
    validate_tesla_router_functionality()