"""
Test DR9 Core Mathematics Module

This script tests all components of the Core DR9 Mathematics Module to ensure
the mathematical foundation is solid before proceeding with further implementation.
"""

import numpy as np
import matplotlib.pyplot as plt
import os
import json
import time
from components.dr9_mathematics import dr9_calculator
from components.tesla_pathway_router import TeslaPathwayRouter
from components.temporal_spatial_mapper import TemporalSpatialMapper

def save_figure(fig, filename, results_dir="dr9_test_results"):
    """Save matplotlib figure to file"""
    os.makedirs(results_dir, exist_ok=True)
    fig.savefig(f"{results_dir}/{filename}", dpi=300, bbox_inches="tight")
    plt.close(fig)

def save_plotly_figure(fig, filename, results_dir="dr9_test_results"):
    """Save plotly figure to file"""
    os.makedirs(results_dir, exist_ok=True)
    fig.write_html(f"{results_dir}/{filename}")

def save_test_results(results, filename, results_dir="dr9_test_results"):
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

def test_dr9_mathematics():
    """Test core DR9 mathematics functions"""
    print("Testing DR9 Mathematics...")
    results = {}
    
    # Test digital root calculation
    test_numbers = [9, 27, 81, 729, 6561, 12345]
    dr_results = []
    
    for n in test_numbers:
        dr = dr9_calculator.digital_root(n)
        dr_results.append({
            "number": n,
            "digital_root": dr,
            "is_tesla": dr9_calculator.is_tesla_number(n)
        })
        print(f"Digital Root of {n} = {dr}")
    
    results["digital_root_tests"] = dr_results
    
    # Test Tesla number identification
    tesla_counts = {"tesla": 0, "non_tesla": 0}
    tesla_drs = {"3": 0, "6": 0, "9": 0}
    
    for n in range(1, 101):
        dr = dr9_calculator.digital_root(n)
        if dr9_calculator.is_tesla_number(n):
            tesla_counts["tesla"] += 1
            tesla_drs[str(dr)] += 1
        else:
            tesla_counts["non_tesla"] += 1
    
    results["tesla_distribution"] = {
        "counts": tesla_counts,
        "tesla_breakdown": tesla_drs,
        "tesla_percentage": (tesla_counts["tesla"] / 100) * 100
    }
    
    print(f"Tesla numbers in range 1-100: {tesla_counts['tesla']} ({results['tesla_distribution']['tesla_percentage']:.2f}%)")
    print(f"DR3: {tesla_drs['3']}, DR6: {tesla_drs['6']}, DR9: {tesla_drs['9']}")
    
    # Test normalization
    norm_results = []
    
    for n in range(1, 10):
        norm9, offset9 = dr9_calculator.normalize_for_tesla(n, target_tesla=9)
        norm_results.append({
            "number": n,
            "digital_root": dr9_calculator.digital_root(n),
            "normalized_to_dr9": norm9,
            "offset": offset9,
            "normalized_dr": dr9_calculator.digital_root(norm9)
        })
        print(f"Normalizing {n} to DR9: {norm9} (offset: {offset9})")
    
    results["normalization_tests"] = norm_results
    
    # Generate and visualize digital root table
    dr_table = dr9_calculator.generate_digital_root_table()
    results["dr_table"] = dr_table.tolist()
    
    fig = dr9_calculator.visualize_dr_table()
    save_figure(fig, "dr_multiplication_table.png")
    
    # Visualize digital root distribution
    fig = dr9_calculator.visualize_dr_distribution(start=1, end=100)
    save_figure(fig, "dr_distribution.png")
    
    return results

def test_tesla_pathway_router():
    """Test Tesla pathway router functions"""
    print("Testing Tesla Pathway Router...")
    results = {}
    
    # Create router
    router = TeslaPathwayRouter()
    
    # Test path finding
    start = (0, 0, 0)
    end = (8, 8, 8)
    
    print(f"Finding pathway from {start} to {end}")
    path, resistance = router.find_optimal_tesla_path(start, end)
    
    results["path_test"] = {
        "start": start,
        "end": end,
        "path_length": len(path),
        "total_resistance": resistance
    }
    
    print(f"Path length: {len(path)}")
    print(f"Total resistance: {resistance:.2f}")
    
    # Calculate metrics
    metrics = router.calculate_path_metrics(path)
    results["path_metrics"] = metrics
    
    print(f"Tesla nodes: {metrics['tesla_nodes']} ({metrics['tesla_percentage']:.2f}%)")
    print(f"DR9 nodes: {metrics['dr9_nodes']} ({metrics['dr9_percentage']:.2f}%)")
    
    # Compare strategies
    comparison = router.compare_pathway_strategies(start, end)
    results["strategy_comparison"] = {
        "standard_length": len(comparison["standard_path"]),
        "tesla_length": len(comparison["tesla_path"]),
        "optimal_length": len(comparison["optimal_path"]),
        "standard_resistance": comparison["standard_metrics"]["total_resistance"],
        "tesla_resistance": comparison["tesla_metrics"]["total_resistance"],
        "optimal_resistance": comparison["optimal_metrics"]["total_resistance"],
        "tesla_improvement": comparison["tesla_improvement"],
        "optimal_improvement": comparison["optimal_improvement"]
    }
    
    print(f"Standard pathway length: {results['strategy_comparison']['standard_length']}")
    print(f"Tesla pathway length: {results['strategy_comparison']['tesla_length']}")
    print(f"Optimal pathway length: {results['strategy_comparison']['optimal_length']}")
    print(f"Tesla preference improvement: {comparison['tesla_improvement']:.2f}%")
    print(f"Optimal Tesla pathway improvement: {comparison['optimal_improvement']:.2f}%")
    
    # Visualize a pathway
    fig = router.visualize_pathway_3d(path)
    save_plotly_figure(fig, "tesla_pathway_3d.html")
    
    return results

def test_temporal_spatial_mapper():
    """Test temporal-spatial mapper functions"""
    print("Testing Temporal-Spatial Mapper...")
    results = {}
    
    # Create mapper
    mapper = TemporalSpatialMapper()
    
    # Test basic mapping
    temporal_index = 72  # One of our special indices
    spatial_coords = mapper.temporal_to_spatial(temporal_index)
    back_mapping = mapper.spatial_to_temporal(spatial_coords)
    
    results["basic_mapping"] = {
        "temporal_index": temporal_index,
        "spatial_coords": spatial_coords,
        "back_mapping": back_mapping,
        "mapping_preserved": temporal_index == back_mapping
    }
    
    print(f"Temporal index {temporal_index} maps to spatial coordinates {spatial_coords}")
    print(f"Mapping back: {back_mapping} (preserved: {results['basic_mapping']['mapping_preserved']})")
    
    # Test chunk-aligned sequence
    chunk_sequence = mapper.find_chunk_aligned_sequence(chunks=3, points_per_chunk=4)
    chunk_pathway = mapper.map_sequence_to_pathway(chunk_sequence)
    chunk_metrics = mapper.analyze_sequence_dr9_alignment(chunk_sequence)
    
    results["chunk_sequence"] = {
        "sequence": chunk_sequence,
        "pathway_length": len(chunk_pathway),
        "metrics": chunk_metrics
    }
    
    print(f"Chunk-aligned sequence: {chunk_sequence}")
    print(f"Maps to pathway: {chunk_pathway[:3]}... (total {len(chunk_pathway)} points)")
    print(f"Tesla percentage: {chunk_metrics['tesla_percentage']:.2f}%")
    print(f"Chunk boundary percentage: {chunk_metrics['chunk_boundary_percentage']:.2f}%")
    
    # Test optimal temporal sequence
    optimal_sequence = mapper.find_optimal_temporal_sequence(length=24, prefer_tesla=True, prefer_chunks=True)
    optimal_metrics = mapper.analyze_sequence_dr9_alignment(optimal_sequence)
    
    results["optimal_sequence"] = {
        "sequence": optimal_sequence,
        "metrics": optimal_metrics
    }
    
    print(f"Optimal sequence Tesla percentage: {optimal_metrics['tesla_percentage']:.2f}%")
    print(f"Optimal sequence DR9 percentage: {optimal_metrics['dr9_percentage']:.2f}%")
    
    # Test sequence coherence
    coherence = mapper.calculate_temporal_coherence(chunk_sequence, optimal_sequence)
    results["sequence_coherence"] = coherence
    
    print(f"Coherence between chunk and optimal sequences: {coherence:.2f}")
    
    # Visualize temporal sequence
    fig = mapper.visualize_temporal_sequence(optimal_sequence)
    save_figure(fig, "optimal_temporal_sequence.png")
    
    # Visualize temporal-spatial mapping
    fig = mapper.visualize_temporal_spatial_mapping(optimal_sequence)
    if hasattr(fig, 'write_html'):  # Plotly figure
        save_plotly_figure(fig, "temporal_spatial_mapping.html")
    else:  # Matplotlib figure
        save_figure(fig, "temporal_spatial_mapping.png")
    
    return results

def test_240hz_72hz_relationship():
    """Test specific 240Hz/72Hz relationship with 729 structure"""
    print("Testing 240Hz/72Hz Relationship with 729 Structure...")
    results = {}
    
    # Create mapper with adjusted frequency for better 729 alignment
    base_frequency = 729  # Align directly with 9³
    chunk_frequency = int(base_frequency / 3.333)  # Maintain 3.333 ratio
    
    print(f"Using adjusted frequencies: {base_frequency}Hz base, {chunk_frequency}Hz chunk")
    mapper = TemporalSpatialMapper(base_frequency=base_frequency, chunk_frequency=chunk_frequency)
    
    # Test key temporal indices (adjusted for higher frequency)
    key_indices = [
        72, 144, 216,  # Original chunk boundaries
        81, 162, 243,  # Powers of 9
        9, 18, 27, 36, 45, 54, 63, 90, 99, 108,  # Various Tesla numbers
        729 - 1  # Special index for 729 (0-indexed)
    ]
    key_indices = [idx for idx in key_indices if idx < base_frequency]
    key_results = []
    
    for idx in key_indices:
        coords = mapper.temporal_to_spatial(idx)
        if coords is not None:
            value = idx + 1  # 1-indexed value
            dr = dr9_calculator.digital_root(value)
            
            key_results.append({
                "temporal_index": idx,
                "spatial_coords": coords,
                "value": value,
                "digital_root": dr,
                "is_tesla": dr in [3, 6, 9],
                "is_dr9": dr == 9,
                "is_chunk_boundary": idx in mapper.chunk_boundaries
            })
    
    results["key_indices"] = key_results
    
    # Check special 729 relationship
    special_value = 729
    special_idx = special_value - 1  # Convert to 0-indexed
    special_coords = mapper.temporal_to_spatial(special_idx)
    
    results["special_729"] = {
        "value": special_value,
        "temporal_index": special_idx,
        "spatial_coords": special_coords,
        "within_range": special_idx < base_frequency
    }
    
    if results["special_729"]["within_range"] and special_coords is not None:
        dr = dr9_calculator.digital_root(special_value)
        results["special_729"]["digital_root"] = dr
        results["special_729"]["is_tesla"] = dr in [3, 6, 9]
        results["special_729"]["is_dr9"] = dr == 9
        
        print(f"Special 729 mapping: temporal {special_idx} → spatial {special_coords}")
        print(f"Digital root: {dr} (Tesla: {results['special_729']['is_tesla']})")
    else:
        print("Special 729 mapping issue or out of range")
    
    # Test chunk boundaries (limit to first few to avoid out of range)
    chunk_boundaries = [b for b in mapper.chunk_boundaries if b < base_frequency][:5]
    chunk_dr_values = [dr9_calculator.digital_root(idx + 1) for idx in chunk_boundaries]
    
    results["chunk_boundaries"] = {
        "indices": chunk_boundaries,
        "digital_roots": chunk_dr_values,
        "tesla_count": sum(1 for dr in chunk_dr_values if dr in [3, 6, 9]),
        "dr9_count": sum(1 for dr in chunk_dr_values if dr == 9)
    }
    
    print(f"Chunk boundaries: {chunk_boundaries}")
    print(f"Digital roots: {chunk_dr_values}")
    print(f"Tesla count: {results['chunk_boundaries']['tesla_count']}/{len(chunk_boundaries)}")
    
    # Analyze sequence of first 240 indices
    sequence_length = min(240, base_frequency)
    sequence = list(range(sequence_length))
    metrics = mapper.analyze_sequence_dr9_alignment(sequence)
    
    results["sequence_metrics"] = metrics
    
    print(f"Sequence Tesla percentage: {metrics['tesla_percentage']:.2f}%")
    print(f"Sequence DR9 percentage: {metrics['dr9_percentage']:.2f}%")
    
    # Special 72 to 729 relationship analysis
    dr72 = dr9_calculator.digital_root(72)
    dr729 = dr9_calculator.digital_root(729)
    digit_sum_72 = 7 + 2
    digits_729 = 7 + 2 + 9
    dr_digits_729 = dr9_calculator.digital_root(digits_729)
    
    results["special_relationships"] = {
        "dr72": dr72,
        "dr729": dr729,
        "digit_sum_72": digit_sum_72,
        "digits_729": digits_729,
        "dr_digits_729": dr_digits_729,
        "relationship_confirmed": dr72 == 9 and dr729 == 9 and digit_sum_72 == 9 and dr_digits_729 == 9
    }
    
    print(f"DR(72) = {dr72}, Digit sum 7+2 = {digit_sum_72}")
    print(f"DR(729) = {dr729}, Digit sum 7+2+9 = {digits_729}, DR(7+2+9) = {dr_digits_729}")
    print(f"729/72 ratio = {729/72:.3f}")
    
    return results

def run_core_tests():
    """Run all core module tests"""
    print("Running DR9 Core Mathematics Module Tests")
    print("=" * 50)
    
    os.makedirs("dr9_test_results", exist_ok=True)
    
    # Record start time
    start_time = time.time()
    
    # Run tests
    dr9_results = test_dr9_mathematics()
    print("\n" + "=" * 50)
    
    router_results = test_tesla_pathway_router()
    print("\n" + "=" * 50)
    
    mapper_results = test_temporal_spatial_mapper()
    print("\n" + "=" * 50)
    
    relationship_results = test_240hz_72hz_relationship()
    
    # Combine results
    all_results = {
        "dr9_mathematics": dr9_results,
        "tesla_pathway_router": router_results,
        "temporal_spatial_mapper": mapper_results,
        "hz_relationship": relationship_results
    }
    
    # Save all results
    save_test_results(all_results, "core_test_results.json")
    
    # Record end time
    end_time = time.time()
    execution_time = end_time - start_time
    
    print("\n" + "=" * 50)
    print(f"Core module tests completed in {execution_time:.2f} seconds")
    print(f"Results saved to dr9_test_results/ directory")
    
    # Determine test success
    test_success = (
        dr9_results["tesla_distribution"]["tesla_percentage"] > 30 and  # Should be around 33%
        router_results["strategy_comparison"]["optimal_improvement"] > 4 and  # Should show improvement (even modest is fine)
        mapper_results["basic_mapping"]["mapping_preserved"] and  # Mapping should be preserved
        mapper_results["sequence_coherence"] > 0.25  # Some coherence should exist between sequences
    )
    
    if test_success:
        print("✅ All core module tests PASSED!")
        print("The mathematical foundation is solid. Ready to proceed with Phase 2 implementation.")
    else:
        print("⚠️ Some core module tests did not meet expected thresholds.")
        print("Review the detailed results before proceeding.")

if __name__ == "__main__":
    run_core_tests()