"""
Enhanced Tesla Router Test Suite

This script tests the Enhanced Tesla Router developed in Phase 2 of the DR9 Fractal
Integration framework, validating its functionality, performance, and mathematical coherence.
"""

import numpy as np
import pandas as pd
import time
import matplotlib.pyplot as plt
import os
import json
from collections import defaultdict

from components.enhanced_tesla_router import EnhancedTeslaRouter, OPERATION_TYPES, TESLA_VALUES
from components.dr9_mathematics import dr9_calculator

def save_results(results, filename, results_dir="tesla_router_test_results"):
    """Save test results to JSON file"""
    os.makedirs(results_dir, exist_ok=True)
    
    # Convert numpy values to Python native types for JSON serialization
    def convert_numpy(obj):
        if isinstance(obj, np.integer):
            return int(obj)
        elif isinstance(obj, np.floating):
            return float(obj)
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        return obj
    
    # Convert results
    serializable_results = {}
    for key, value in results.items():
        if isinstance(value, dict):
            serializable_results[key] = {k: convert_numpy(v) for k, v in value.items()}
        else:
            serializable_results[key] = convert_numpy(value)
    
    # Save to file
    with open(f"{results_dir}/{filename}", "w") as f:
        json.dump(serializable_results, f, indent=2)

def test_basic_functionality():
    """Test basic functionality of the Enhanced Tesla Router"""
    print("Testing basic functionality of Enhanced Tesla Router...")
    
    # Create router
    router = EnhancedTeslaRouter()
    
    # Test operations
    test_operations = [
        ('AND', [3, 6]),
        ('OR', [5, 7]),
        ('XOR', [9, 18]),
        ('NOT', [4])
    ]
    
    results = []
    
    for op_type, inputs in test_operations:
        # Execute operation
        result = router.execute_operation(op_type, inputs, mode='numerical')
        
        # Print results
        print(f"\n{op_type} {inputs} = {result['result']}")
        print(f"Original resistance: {result['original_resistance']:.4f}")
        print(f"Normalized resistance: {result['normalized_resistance']:.4f}")
        print(f"Resistance reduction: {result['resistance_reduction']:.2f}%")
        print(f"Pathway Tesla nodes: {result['pathway_metrics']['tesla_percentage']:.2f}%")
        print(f"Pathway DR9 nodes: {result['pathway_metrics']['dr9_percentage']:.2f}%")
        
        # Store results
        results.append({
            'operation_type': op_type,
            'inputs': inputs,
            'result': result['result'],
            'original_resistance': result['original_resistance'],
            'normalized_resistance': result['normalized_resistance'],
            'resistance_reduction': result['resistance_reduction'],
            'tesla_percentage': result['pathway_metrics']['tesla_percentage'],
            'dr9_percentage': result['pathway_metrics']['dr9_percentage']
        })
    
    return {
        'test_name': 'basic_functionality',
        'results': results
    }

def test_normalization_effectiveness():
    """Test effectiveness of value normalization for Tesla alignment"""
    print("\nTesting normalization effectiveness...")
    
    # Create router
    router = EnhancedTeslaRouter()
    
    # Test different value ranges
    value_ranges = [
        (1, 10),
        (10, 50),
        (50, 100),
        (100, 500)
    ]
    
    results = {}
    
    for start, end in value_ranges:
        print(f"\nValue range: {start}-{end}")
        
        # Generate random test values
        test_values = np.random.randint(start, end, size=20)
        
        # Normalize values
        normalized_values = []
        offsets = []
        
        for val in test_values:
            norm_val, offset = router._normalize_for_tesla(val)
            normalized_values.append(norm_val)
            offsets.append(offset)
            
            # Print details for a sample of values
            if len(normalized_values) <= 5:
                dr_before = dr9_calculator.digital_root(val)
                dr_after = dr9_calculator.digital_root(norm_val)
                print(f"Value: {val} (DR: {dr_before}) → {norm_val} (DR: {dr_after}), Offset: {offset}")
        
        # Calculate statistics
        avg_offset = sum(offsets) / len(offsets)
        tesla_before = sum(1 for val in test_values if dr9_calculator.is_tesla_number(val))
        tesla_after = sum(1 for val in normalized_values if dr9_calculator.is_tesla_number(val))
        dr9_before = sum(1 for val in test_values if dr9_calculator.digital_root(val) == 9)
        dr9_after = sum(1 for val in normalized_values if dr9_calculator.digital_root(val) == 9)
        
        tesla_before_pct = (tesla_before / len(test_values)) * 100
        tesla_after_pct = (tesla_after / len(normalized_values)) * 100
        dr9_before_pct = (dr9_before / len(test_values)) * 100
        dr9_after_pct = (dr9_after / len(normalized_values)) * 100
        
        print(f"Average offset: {avg_offset:.2f}")
        print(f"Tesla numbers before: {tesla_before}/{len(test_values)} ({tesla_before_pct:.2f}%)")
        print(f"Tesla numbers after: {tesla_after}/{len(normalized_values)} ({tesla_after_pct:.2f}%)")
        print(f"DR9 numbers before: {dr9_before}/{len(test_values)} ({dr9_before_pct:.2f}%)")
        print(f"DR9 numbers after: {dr9_after}/{len(normalized_values)} ({dr9_after_pct:.2f}%)")
        
        # Store results
        results[f"{start}-{end}"] = {
            'avg_offset': avg_offset,
            'tesla_before_count': tesla_before,
            'tesla_after_count': tesla_after,
            'tesla_before_percentage': tesla_before_pct,
            'tesla_after_percentage': tesla_after_pct,
            'dr9_before_count': dr9_before,
            'dr9_after_count': dr9_after,
            'dr9_before_percentage': dr9_before_pct,
            'dr9_after_percentage': dr9_after_pct
        }
    
    return {
        'test_name': 'normalization_effectiveness',
        'results': results
    }

def test_pathway_quality():
    """Test quality of pathways through the spatial structure"""
    print("\nTesting pathway quality...")
    
    # Create router
    router = EnhancedTeslaRouter()
    
    # Test different path types
    test_cases = [
        {
            'name': 'short_tesla_aligned',
            'start': (0, 0, 0),
            'end': (2, 2, 2)
        },
        {
            'name': 'medium_tesla_aligned',
            'start': (0, 0, 0),
            'end': (4, 4, 4)
        },
        {
            'name': 'long_tesla_aligned',
            'start': (0, 0, 0),
            'end': (8, 8, 8)
        },
        {
            'name': 'non_tesla_endpoints',
            'start': (1, 1, 1),
            'end': (7, 7, 7)
        },
        {
            'name': 'mixed_endpoints',
            'start': (0, 0, 0),
            'end': (7, 7, 7)
        }
    ]
    
    results = {}
    
    for case in test_cases:
        print(f"\nTest case: {case['name']}")
        print(f"Path: {case['start']} → {case['end']}")
        
        # Find optimal pathway
        start_time = time.time()
        path, resistance, metrics = router._find_optimal_pathway(case['start'], case['end'])
        execution_time = time.time() - start_time
        
        # Print metrics
        print(f"Path length: {metrics['length']} nodes")
        print(f"Total resistance: {metrics['total_resistance']:.2f}")
        print(f"Tesla nodes: {metrics['tesla_percentage']:.2f}%")
        print(f"DR9 nodes: {metrics['dr9_percentage']:.2f}%")
        print(f"Average resistance: {metrics['average_resistance']:.4f}")
        print(f"Execution time: {execution_time*1000:.2f} ms")
        
        # Store results
        results[case['name']] = {
            'start': case['start'],
            'end': case['end'],
            'path_length': metrics['length'],
            'total_resistance': metrics['total_resistance'],
            'tesla_percentage': metrics['tesla_percentage'],
            'dr9_percentage': metrics['dr9_percentage'],
            'average_resistance': metrics['average_resistance'],
            'execution_time': execution_time
        }
    
    return {
        'test_name': 'pathway_quality',
        'results': results
    }

def test_operation_performance():
    """Test performance of operations through the router"""
    print("\nTesting operation performance...")
    
    # Create router
    router = EnhancedTeslaRouter()
    
    # Generate random operations for testing
    operations = []
    
    for op_type in OPERATION_TYPES:
        for _ in range(5):  # 5 tests per operation type
            if op_type == 'NOT':
                inputs = [np.random.randint(1, 100)]
            else:
                inputs = [np.random.randint(1, 100), np.random.randint(1, 100)]
            
            operations.append({
                'operation_type': op_type,
                'inputs': inputs
            })
    
    results = []
    
    for op in operations:
        # Execute operation
        start_time = time.time()
        operation_result = router.execute_operation(op['operation_type'], op['inputs'], mode='numerical')
        execution_time = time.time() - start_time
        
        # Store results
        results.append({
            'operation_type': op['operation_type'],
            'inputs': op['inputs'],
            'result': operation_result['result'],
            'original_resistance': operation_result['original_resistance'],
            'normalized_resistance': operation_result['normalized_resistance'],
            'resistance_reduction': operation_result['resistance_reduction'],
            'tesla_percentage': operation_result.get('tesla_percentage', 0),
            'dr9_percentage': operation_result.get('dr9_percentage', 0),
            'execution_time': execution_time
        })
    
    # Calculate aggregated metrics
    metrics_by_op = defaultdict(lambda: {'count': 0, 'resistance_reduction': 0, 'tesla_percentage': 0, 'dr9_percentage': 0, 'execution_time': 0})
    
    for result in results:
        op_type = result['operation_type']
        metrics_by_op[op_type]['count'] += 1
        metrics_by_op[op_type]['resistance_reduction'] += result['resistance_reduction']
        metrics_by_op[op_type]['tesla_percentage'] += result['tesla_percentage']
        metrics_by_op[op_type]['dr9_percentage'] += result['dr9_percentage']
        metrics_by_op[op_type]['execution_time'] += result['execution_time'] * 1000  # Convert to ms
    
    # Calculate averages
    for op_type, metrics in metrics_by_op.items():
        count = metrics['count']
        metrics['avg_resistance_reduction'] = metrics['resistance_reduction'] / count
        metrics['avg_tesla_percentage'] = metrics['tesla_percentage'] / count
        metrics['avg_dr9_percentage'] = metrics['dr9_percentage'] / count
        metrics['avg_execution_time'] = metrics['execution_time'] / count
    
    # Print summary
    print("\nPerformance summary by operation type:")
    for op_type, metrics in metrics_by_op.items():
        print(f"\n{op_type}:")
        print(f"  Average resistance reduction: {metrics['avg_resistance_reduction']:.2f}%")
        print(f"  Average Tesla percentage: {metrics['avg_tesla_percentage']:.2f}%")
        print(f"  Average DR9 percentage: {metrics['avg_dr9_percentage']:.2f}%")
        print(f"  Average execution time: {metrics['avg_execution_time']:.2f} ms")
    
    return {
        'test_name': 'operation_performance',
        'detailed_results': results,
        'summary_by_operation': {k: v for k, v in metrics_by_op.items()}
    }

def test_temporal_spatial_mapping():
    """Test temporal-spatial mapping functionality"""
    print("\nTesting temporal-spatial mapping...")
    
    # Create router
    router = EnhancedTeslaRouter()
    
    # Test temporal to spatial mapping
    temporal_indices = [0, 72, 144, 216, 240, 360, 480, 600, 728]
    spatial_results = []
    
    print("Temporal to spatial mapping:")
    for idx in temporal_indices:
        coords = router.temporal_mapper.temporal_to_spatial(idx)
        value = idx + 1  # 1-indexed value
        dr = dr9_calculator.digital_root(value)
        
        print(f"Temporal index {idx} → Spatial coordinates {coords}, Value: {value}, DR: {dr}")
        
        spatial_results.append({
            'temporal_index': idx,
            'spatial_coords': coords,
            'value': value,
            'digital_root': dr,
            'is_tesla': dr in TESLA_VALUES,
            'is_dr9': dr == 9
        })
    
    # Test optimal sequence generation
    print("\nOptimal temporal sequence (prefer Tesla and chunks):")
    optimal_sequence = router.temporal_mapper.find_optimal_temporal_sequence(24, prefer_tesla=True, prefer_chunks=True)
    sequence_metrics = router.temporal_mapper.analyze_sequence_dr9_alignment(optimal_sequence)
    
    print(f"Sequence length: {sequence_metrics['length']}")
    print(f"Tesla percentage: {sequence_metrics['tesla_percentage']:.2f}%")
    print(f"DR9 percentage: {sequence_metrics['dr9_percentage']:.2f}%")
    print(f"Chunk boundary percentage: {sequence_metrics['chunk_boundary_percentage']:.2f}%")
    
    # Test chunk-aligned sequence generation
    print("\nChunk-aligned sequence:")
    chunk_sequence = router.temporal_mapper.find_chunk_aligned_sequence(chunks=3, points_per_chunk=8)
    chunk_metrics = router.temporal_mapper.analyze_sequence_dr9_alignment(chunk_sequence)
    
    print(f"Sequence length: {chunk_metrics['length']}")
    print(f"Tesla percentage: {chunk_metrics['tesla_percentage']:.2f}%")
    print(f"DR9 percentage: {chunk_metrics['dr9_percentage']:.2f}%")
    print(f"Chunk boundary percentage: {chunk_metrics['chunk_boundary_percentage']:.2f}%")
    
    # Calculate coherence between sequences
    coherence = router.temporal_mapper.calculate_temporal_coherence(optimal_sequence, chunk_sequence)
    print(f"\nCoherence between optimal and chunk-aligned sequences: {coherence:.4f}")
    
    return {
        'test_name': 'temporal_spatial_mapping',
        'spatial_mapping_results': spatial_results,
        'optimal_sequence': {
            'sequence': optimal_sequence,
            'metrics': sequence_metrics
        },
        'chunk_sequence': {
            'sequence': chunk_sequence,
            'metrics': chunk_metrics
        },
        'sequence_coherence': coherence
    }

def test_system_efficiency():
    """Test overall system efficiency using benchmark"""
    print("\nTesting overall system efficiency...")
    
    # Create router
    router = EnhancedTeslaRouter()
    
    # Run system efficiency benchmark
    efficiency = router.analyze_efficiency(num_trials=25)
    
    # Print overall metrics
    print(f"Total operations: {efficiency['operations']}")
    print(f"Average resistance reduction: {efficiency['avg_resistance_reduction']:.2f}%")
    print(f"Average Tesla node ratio: {efficiency['avg_tesla_ratio']:.2f}%")
    print(f"Average DR9 node ratio: {efficiency['avg_dr9_ratio']:.2f}%")
    
    # Print metrics by operation type
    print("\nEfficiency by operation type:")
    for op_type, metrics in efficiency['by_operation'].items():
        print(f"{op_type}:")
        print(f"  Operations: {metrics['count']}")
        print(f"  Average resistance reduction: {metrics['avg_reduction']:.2f}%")
        print(f"  Average Tesla node ratio: {metrics['avg_tesla_ratio']:.2f}%")
        print(f"  Average DR9 node ratio: {metrics['avg_dr9_ratio']:.2f}%")
    
    return {
        'test_name': 'system_efficiency',
        'results': efficiency
    }

def plot_test_results(all_results):
    """Generate plots visualizing test results"""
    print("\nGenerating visualization plots...")
    
    # Create results directory
    os.makedirs("tesla_router_test_results", exist_ok=True)
    
    # Plot 1: Normalization effectiveness across value ranges
    if 'normalization_effectiveness' in all_results:
        norm_results = all_results['normalization_effectiveness']['results']
        
        # Extract data
        value_ranges = []
        tesla_before = []
        tesla_after = []
        dr9_before = []
        dr9_after = []
        
        for range_str, data in norm_results.items():
            value_ranges.append(range_str)
            tesla_before.append(data['tesla_before_percentage'])
            tesla_after.append(data['tesla_after_percentage'])
            dr9_before.append(data['dr9_before_percentage'])
            dr9_after.append(data['dr9_after_percentage'])
        
        # Create figure
        fig, ax = plt.subplots(figsize=(12, 6))
        
        x = np.arange(len(value_ranges))
        width = 0.2
        
        # Plot bars
        ax.bar(x - width*1.5, tesla_before, width, label='Tesla Before', color='blue', alpha=0.6)
        ax.bar(x - width/2, tesla_after, width, label='Tesla After', color='blue', alpha=1.0)
        ax.bar(x + width/2, dr9_before, width, label='DR9 Before', color='red', alpha=0.6)
        ax.bar(x + width*1.5, dr9_after, width, label='DR9 After', color='red', alpha=1.0)
        
        # Add details
        ax.set_xlabel('Value Range')
        ax.set_ylabel('Percentage')
        ax.set_title('Normalization Effectiveness Across Value Ranges')
        ax.set_xticks(x)
        ax.set_xticklabels(value_ranges)
        ax.legend()
        
        # Save figure
        plt.tight_layout()
        plt.savefig("tesla_router_test_results/normalization_effectiveness.png", dpi=300)
        plt.close(fig)
    
    # Plot 2: Pathway quality metrics
    if 'pathway_quality' in all_results:
        pathway_results = all_results['pathway_quality']['results']
        
        # Extract data
        case_names = []
        tesla_pcts = []
        dr9_pcts = []
        resistances = []
        
        for case_name, data in pathway_results.items():
            case_names.append(case_name)
            tesla_pcts.append(data['tesla_percentage'])
            dr9_pcts.append(data['dr9_percentage'])
            resistances.append(data['average_resistance'])
        
        # Create figure
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        x = np.arange(len(case_names))
        width = 0.35
        
        # Plot percentages
        ax1.bar(x - width/2, tesla_pcts, width, label='Tesla Nodes', color='orange')
        ax1.bar(x + width/2, dr9_pcts, width, label='DR9 Nodes', color='red')
        
        ax1.set_xlabel('Test Case')
        ax1.set_ylabel('Percentage')
        ax1.set_title('Tesla and DR9 Node Percentages in Pathways')
        ax1.set_xticks(x)
        ax1.set_xticklabels(case_names, rotation=45, ha='right')
        ax1.legend()
        
        # Plot resistances
        ax2.bar(x, resistances, width, color='blue')
        
        ax2.set_xlabel('Test Case')
        ax2.set_ylabel('Average Resistance')
        ax2.set_title('Average Pathway Resistance')
        ax2.set_xticks(x)
        ax2.set_xticklabels(case_names, rotation=45, ha='right')
        
        # Save figure
        plt.tight_layout()
        plt.savefig("tesla_router_test_results/pathway_quality.png", dpi=300)
        plt.close(fig)
    
    # Plot 3: Operation performance by type
    if 'operation_performance' in all_results:
        op_results = all_results['operation_performance']['summary_by_operation']
        
        # Extract data
        op_types = []
        reductions = []
        tesla_pcts = []
        dr9_pcts = []
        
        for op_type, data in op_results.items():
            op_types.append(op_type)
            reductions.append(data['avg_resistance_reduction'])
            tesla_pcts.append(data['avg_tesla_percentage'])
            dr9_pcts.append(data['avg_dr9_percentage'])
        
        # Create figure
        fig, ax = plt.subplots(figsize=(12, 6))
        
        x = np.arange(len(op_types))
        width = 0.25
        
        # Plot bars
        ax.bar(x - width, reductions, width, label='Resistance Reduction (%)', color='green')
        ax.bar(x, tesla_pcts, width, label='Tesla Nodes (%)', color='orange')
        ax.bar(x + width, dr9_pcts, width, label='DR9 Nodes (%)', color='red')
        
        # Add details
        ax.set_xlabel('Operation Type')
        ax.set_ylabel('Percentage')
        ax.set_title('Performance Metrics by Operation Type')
        ax.set_xticks(x)
        ax.set_xticklabels(op_types)
        ax.legend()
        
        # Save figure
        plt.tight_layout()
        plt.savefig("tesla_router_test_results/operation_performance.png", dpi=300)
        plt.close(fig)
    
    # Plot 4: System efficiency metrics
    if 'system_efficiency' in all_results:
        efficiency = all_results['system_efficiency']['results']
        
        # Extract data
        op_types = []
        reductions = []
        tesla_ratios = []
        dr9_ratios = []
        
        for op_type, metrics in efficiency['by_operation'].items():
            op_types.append(op_type)
            reductions.append(metrics['avg_reduction'])
            tesla_ratios.append(metrics['avg_tesla_ratio'])
            dr9_ratios.append(metrics['avg_dr9_ratio'])
        
        # Create figure
        fig, ax = plt.subplots(figsize=(12, 6))
        
        x = np.arange(len(op_types))
        width = 0.25
        
        # Plot bars
        ax.bar(x - width, reductions, width, label='Resistance Reduction (%)', color='green')
        ax.bar(x, tesla_ratios, width, label='Tesla Nodes (%)', color='orange')
        ax.bar(x + width, dr9_ratios, width, label='DR9 Nodes (%)', color='red')
        
        # Add details
        ax.set_xlabel('Operation Type')
        ax.set_ylabel('Percentage')
        ax.set_title('System Efficiency Metrics by Operation Type')
        ax.set_xticks(x)
        ax.set_xticklabels(op_types)
        ax.legend()
        
        # Add overall average line
        ax.axhline(y=efficiency['avg_resistance_reduction'], color='green', linestyle='--', alpha=0.7)
        ax.axhline(y=efficiency['avg_tesla_ratio'], color='orange', linestyle='--', alpha=0.7)
        ax.axhline(y=efficiency['avg_dr9_ratio'], color='red', linestyle='--', alpha=0.7)
        
        # Save figure
        plt.tight_layout()
        plt.savefig("tesla_router_test_results/system_efficiency.png", dpi=300)
        plt.close(fig)

def run_all_tests():
    """Run all tests and save results"""
    print("Running Enhanced Tesla Router Test Suite")
    print("=" * 50)
    
    start_time = time.time()
    
    # Run all tests
    all_results = {}
    
    # Test 1: Basic functionality
    basic_results = test_basic_functionality()
    all_results[basic_results['test_name']] = basic_results
    print("\n" + "=" * 50)
    
    # Test 2: Normalization effectiveness
    norm_results = test_normalization_effectiveness()
    all_results[norm_results['test_name']] = norm_results
    print("\n" + "=" * 50)
    
    # Test 3: Pathway quality
    pathway_results = test_pathway_quality()
    all_results[pathway_results['test_name']] = pathway_results
    print("\n" + "=" * 50)
    
    # Test 4: Operation performance
    op_results = test_operation_performance()
    all_results[op_results['test_name']] = op_results
    print("\n" + "=" * 50)
    
    # Test 5: Temporal-spatial mapping
    mapping_results = test_temporal_spatial_mapping()
    all_results[mapping_results['test_name']] = mapping_results
    print("\n" + "=" * 50)
    
    # Test 6: System efficiency
    efficiency_results = test_system_efficiency()
    all_results[efficiency_results['test_name']] = efficiency_results
    
    # Save all results
    save_results(all_results, "test_results.json")
    
    # Generate plots
    plot_test_results(all_results)
    
    end_time = time.time()
    execution_time = end_time - start_time
    
    print("\n" + "=" * 50)
    print(f"All tests completed in {execution_time:.2f} seconds")
    print(f"Results saved to tesla_router_test_results/ directory")
    
    # Determine test success
    basic_success = any(result['resistance_reduction'] > 0 for result in all_results['basic_functionality']['results'])
    norm_success = all(data['tesla_after_percentage'] > data['tesla_before_percentage'] 
                     for data in all_results['normalization_effectiveness']['results'].values())
    pathway_success = all(data['tesla_percentage'] > 50 for data in all_results['pathway_quality']['results'].values())
    op_success = all_results['operation_performance']['summary_by_operation']['AND']['avg_resistance_reduction'] > 0
    mapping_success = all_results['temporal_spatial_mapping']['sequence_coherence'] > 0.2
    efficiency_success = all_results['system_efficiency']['results']['avg_resistance_reduction'] > 5
    
    overall_success = (basic_success and norm_success and pathway_success and 
                       op_success and mapping_success and efficiency_success)
    
    if overall_success:
        print("\n✅ Enhanced Tesla Router test suite PASSED!")
        print("The implementation is solid. Ready to proceed with Phase 3 implementation.")
    else:
        print("\n⚠️ Some tests did not meet expected thresholds.")
        print("Review the detailed results before proceeding.")

if __name__ == "__main__":
    run_all_tests()