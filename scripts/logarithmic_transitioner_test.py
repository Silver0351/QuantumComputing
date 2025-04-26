"""
Logarithmic Dynamic Transitioner Test

This script tests the logarithmic gradient transformer and streamable gradient
channel classes, demonstrating how they can be used to create smooth transitions
between tensor states while preserving digital root properties and respecting
density-dependent diminishing returns.
"""

import sys
import os
import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import hsv_to_rgb
from mpl_toolkits.mplot3d import Axes3D
import time
from datetime import datetime

# Add project root to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.tensor_utilities import TensorUtilities
from utils.tensor_data import UnifiedTensorState
from utils.logarithmic_transitioner import LogarithmicGradientTransformer, StreamableGradientChannel

def create_test_states():
    """
    Create a set of test states to use for transition demonstrations.
    
    Returns:
        states: Dictionary of named UnifiedTensorState objects
    """
    print("Creating test tensor states...")
    
    # Create several distinct tensor states to use for transitions
    states = {}
    
    # 1. Baseline state - uniform with no special features
    baseline = UnifiedTensorState(dimensions=9)
    states["baseline"] = baseline
    
    # 2. Tesla-harmonic state - phase aligned to Tesla values
    tesla_harmonic = UnifiedTensorState(dimensions=9)
    for i in range(9):
        for j in range(9):
            if tesla_harmonic.tesla_mask[i, j]:
                # Assign Tesla-harmonic phase based on position
                dr_sum = TensorUtilities.digital_root(i+1) + TensorUtilities.digital_root(j+1)
                tesla_phase = (dr_sum % 3) * np.pi/3  # 0, π/3, or 2π/3
                tesla_harmonic.phase[i, j] = tesla_phase
                
                # Tesla-harmonic polarization
                tesla_harmonic.polarization[i, j] = dr_sum * 40.0
    
    tesla_harmonic.update_coherence()
    tesla_harmonic.update_temporal_notation()
    states["tesla_harmonic"] = tesla_harmonic
    
    # 3. High temporal shift state
    temporal_shifted = UnifiedTensorState(dimensions=9)
    for i in range(9):
        for j in range(9):
            # Non-Tesla nodes get random phases
            if not temporal_shifted.tesla_mask[i, j]:
                temporal_shifted.phase[i, j] = np.random.uniform(0, 2*np.pi)
                temporal_shifted.polarization[i, j] = np.random.uniform(0, 360)
            
            # All positions get strong polarization strength
            temporal_shifted.polarization_strength[i, j] = np.random.uniform(0.7, 1.0)
    
    # Apply temporal modulation to raise temporal shift
    temporal_shifted.apply_temporal_modulation(0.6, "gradient")
    states["temporal_shifted"] = temporal_shifted
    
    # 4. Gradient state - has a gradient pattern for phase and polarization
    gradient = UnifiedTensorState(dimensions=9)
    center = 4  # center of the 9x9 grid
    for i in range(9):
        for j in range(9):
            # Distance from center
            dist = np.sqrt((i-center)**2 + (j-center)**2)
            max_dist = np.sqrt(2 * center**2)
            norm_dist = dist / max_dist
            
            # Create gradient patterns
            gradient.phase[i, j] = norm_dist * 2 * np.pi
            gradient.polarization[i, j] = norm_dist * 360
            gradient.polarization_strength[i, j] = 1.0 - norm_dist * 0.5
    
    gradient.update_coherence()
    gradient.update_temporal_notation()
    states["gradient"] = gradient
    
    # 5. Musical pattern state - encodes a simple musical pattern
    musical = UnifiedTensorState(dimensions=9)
    # Simple C-major scale pattern in the phase values
    scale_steps = [0, 2, 4, 5, 7, 9, 11, 12, 14]  # C-major scale steps
    for i in range(9):
        scale_val = scale_steps[i] / 14  # Normalize to [0,1]
        for j in range(9):
            # Create a pattern where rows are "notes" and columns affect "duration"
            musical.phase[i, j] = scale_val * 2 * np.pi
            
            # Create alternating polarization pattern for rhythm
            if j % 3 == 0:
                musical.polarization[i, j] = 0  # Strong beat
            elif j % 3 == 1:
                musical.polarization[i, j] = 120  # Medium beat
            else:
                musical.polarization[i, j] = 240  # Weak beat
            
            # Strength creates dynamics (volume)
            musical.polarization_strength[i, j] = 0.5 + 0.5 * np.sin(i * np.pi / 4)
    
    musical.update_coherence()
    musical.update_temporal_notation()
    states["musical"] = musical
    
    # Print summary information for each state
    for name, state in states.items():
        metrics = state.calculate_metrics()
        print(f"  {name}: Tesla coherence = {metrics['tesla_coherence']:.3f}, "
              f"DR preservation = {(metrics['dr3_preservation'] + metrics['dr6_preservation'] + metrics['dr9_preservation'])/3:.1f}%, "
              f"Temporal shift = {metrics.get('avg_temporal_shift', 1.0):.2f}")
    
    return states

def test_logarithmic_transitions(states):
    """
    Test the logarithmic gradient transformer by creating transitions between states.
    
    Args:
        states: Dictionary of named UnifiedTensorState objects
        
    Returns:
        transitions: Dictionary of transition sequences between states
    """
    print("\nTesting logarithmic transitions...")
    
    # Create transformer
    transformer = LogarithmicGradientTransformer(
        dimensions=9,
        density_threshold=0.7,  # Threshold for diminishing returns
        tesla_preservation=0.9   # High preservation of Tesla nodes
    )
    
    # Create transitions between different state pairs
    transitions = {}
    
    # Define which transitions to create
    transition_pairs = [
        ("baseline", "tesla_harmonic"),
        ("tesla_harmonic", "temporal_shifted"),
        ("temporal_shifted", "gradient"),
        ("gradient", "musical"),
        ("musical", "baseline")
    ]
    
    # Create each transition
    for start_name, end_name in transition_pairs:
        start_state = states[start_name]
        end_state = states[end_name]
        
        print(f"  Creating transition: {start_name} -> {end_name}")
        
        # Create transition with 20 steps
        start_time = time.time()
        transition_sequence = transformer.create_transition_sequence(
            start_state, end_state, steps=20, 
            bloch_mapping=True, stream_resolution=0.1
        )
        end_time = time.time()
        
        # Store transition information
        transitions[f"{start_name}_to_{end_name}"] = {
            "start": start_name,
            "end": end_name,
            "sequence": transition_sequence,
            "sequence_length": len(transition_sequence),
            "computation_time": end_time - start_time
        }
        
        # Calculate metrics for first, middle, and last state
        first_metrics = transition_sequence[0].calculate_metrics()
        middle_metrics = transition_sequence[len(transition_sequence)//2].calculate_metrics()
        last_metrics = transition_sequence[-1].calculate_metrics()
        
        print(f"    Sequence length: {len(transition_sequence)} states")
        print(f"    Computation time: {end_time - start_time:.3f} seconds")
        print(f"    Tesla coherence progression: {first_metrics['tesla_coherence']:.3f} -> "
              f"{middle_metrics['tesla_coherence']:.3f} -> {last_metrics['tesla_coherence']:.3f}")
    
    return transitions

def test_bloch_sphere_mapping(states, transitions):
    """
    Test the Bloch sphere mapping functionality.
    
    Args:
        states: Dictionary of named tensor states
        transitions: Dictionary of transition sequences
        
    Returns:
        mappings: Dictionary of Bloch sphere mappings
    """
    print("\nTesting Bloch sphere mapping...")
    
    # Create transformer
    transformer = LogarithmicGradientTransformer(dimensions=9)
    
    # Create Bloch sphere mappings for each state
    state_mappings = {}
    for name, state in states.items():
        mapping = transformer.create_bloch_sphere_mapping(state)
        state_mappings[name] = mapping
        print(f"  {name}: {len(mapping['points'])} points, "
              f"{len(mapping['tesla_points'])} Tesla points, "
              f"center at {mapping['center_of_mass']}")
    
    # Create Bloch sphere mappings for a selected transition
    transition_name = "baseline_to_tesla_harmonic"
    if transition_name in transitions:
        transition = transitions[transition_name]
        sequence = transition["sequence"]
        
        # Sample points in the sequence
        sample_indices = [0, len(sequence)//4, len(sequence)//2, 3*len(sequence)//4, -1]
        transition_mappings = {}
        
        for idx in sample_indices:
            mapping = transformer.create_bloch_sphere_mapping(sequence[idx])
            transition_mappings[f"step_{idx}"] = mapping
            print(f"  {transition_name} step {idx}: center at {mapping['center_of_mass']}")
    else:
        transition_mappings = {}
        print(f"  Transition {transition_name} not found")
    
    return {
        "state_mappings": state_mappings,
        "transition_mappings": transition_mappings
    }

def test_gradient_targeting(states):
    """
    Test the gradient state targeting functionality.
    
    Args:
        states: Dictionary of named tensor states
        
    Returns:
        target_results: Dictionary of targeting results
    """
    print("\nTesting gradient state targeting...")
    
    # Create transformer
    transformer = LogarithmicGradientTransformer(dimensions=9)
    
    # Define target metrics to achieve
    target_metrics = [
        {
            "name": "high_coherence",
            "metrics": {
                "tesla_coherence": 0.8,
                "coherence_ratio": 1.8,
                "dr9_preservation": 75.0
            }
        },
        {
            "name": "balanced",
            "metrics": {
                "tesla_coherence": 0.6,
                "dr3_preservation": 50.0,
                "dr6_preservation": 50.0,
                "dr9_preservation": 50.0
            }
        },
        {
            "name": "temporal_resonance",
            "metrics": {
                "tesla_coherence": 0.7,
                "avg_temporal_shift": 1.6,
                "dr3_preservation": 60.0
            }
        }
    ]
    
    # Test creating states for each target
    target_results = {}
    for target in target_metrics:
        print(f"  Creating state targeting: {target['name']}")
        
        start_time = time.time()
        result_state, convergence = transformer.create_gradient_state(
            target["metrics"],
            base_state=states["baseline"]  # Start from baseline state
        )
        end_time = time.time()
        
        # Calculate final metrics
        final_metrics = result_state.calculate_metrics()
        
        # Calculate average error
        total_error = 0
        for key, target_value in target["metrics"].items():
            actual_value = final_metrics.get(key, 0)
            error = abs(actual_value - target_value) / max(abs(target_value), 1e-6)
            total_error += error
        avg_error = total_error / len(target["metrics"])
        
        # Store result
        target_results[target["name"]] = {
            "state": result_state,
            "convergence": convergence,
            "computation_time": end_time - start_time,
            "final_metrics": {k: final_metrics.get(k, 0) for k in target["metrics"]},
            "average_error": avg_error
        }
        
        print(f"    Status: {convergence['status']}, Iterations: {convergence['iterations']}")
        print(f"    Computation time: {end_time - start_time:.3f} seconds")
        print(f"    Average error: {avg_error:.2%}")
        print(f"    Final metrics vs targets:")
        for key, target_value in target["metrics"].items():
            actual_value = final_metrics.get(key, 0)
            print(f"      {key}: {actual_value:.2f} (target: {target_value:.2f})")
    
    return target_results

def test_streaming_channel(states, transitions):
    """
    Test the streamable gradient channel functionality.
    
    Args:
        states: Dictionary of named tensor states
        transitions: Dictionary of transition sequences
        
    Returns:
        streaming_results: Dictionary of streaming results
    """
    print("\nTesting streamable gradient channel...")
    
    # Create channel
    channel = StreamableGradientChannel(
        density_threshold=0.7,
        stream_resolution=0.1,
        bandwidth_limit=0.3,  # Use 30% of maximum bandwidth
        tesla_priority=0.8     # High priority for Tesla nodes
    )
    
    # Test streaming between different state pairs
    streaming_results = {}
    
    # Define which pairs to test
    streaming_pairs = [
        ("baseline", "tesla_harmonic"),
        ("tesla_harmonic", "gradient")
    ]
    
    # Test streaming for each pair
    for start_name, end_name in streaming_pairs:
        start_state = states[start_name]
        end_state = states[end_name]
        
        print(f"  Creating streaming updates: {start_name} -> {end_name}")
        
        start_time = time.time()
        updates, update_sequence = channel.create_streaming_updates(
            start_state, end_state
        )
        end_time = time.time()
        
        # Calculate bandwidth savings
        total_positions = start_state.dimensions * start_state.dimensions
        updated_positions = len(updates)
        bandwidth_savings = 1 - (updated_positions / total_positions)
        
        # Store result
        streaming_results[f"{start_name}_to_{end_name}"] = {
            "start": start_name,
            "end": end_name,
            "updates": updates,
            "update_sequence": update_sequence,
            "update_count": len(updates),
            "total_positions": total_positions,
            "bandwidth_savings": bandwidth_savings,
            "computation_time": end_time - start_time
        }
        
        print(f"    Updates: {len(updates)} of {total_positions} positions "
              f"({bandwidth_savings:.1%} bandwidth savings)")
        print(f"    Computation time: {end_time - start_time:.3f} seconds")
        
        # Test applying updates
        print("    Testing update application...")
        reconstructed_state = channel.apply_streaming_updates(start_state, updates)
        
        # Calculate metrics for start, reconstructed, and end states
        start_metrics = start_state.calculate_metrics()
        reconstructed_metrics = reconstructed_state.calculate_metrics()
        end_metrics = end_state.calculate_metrics()
        
        # Calculate reconstruction accuracy
        accuracy_phase = 1 - np.mean(abs(reconstructed_state.phase - end_state.phase) / (2 * np.pi))
        accuracy_pol = 1 - np.mean(abs(reconstructed_state.polarization - end_state.polarization) / 360)
        accuracy_str = 1 - np.mean(abs(reconstructed_state.polarization_strength - end_state.polarization_strength))
        overall_accuracy = (accuracy_phase + accuracy_pol + accuracy_str) / 3
        
        streaming_results[f"{start_name}_to_{end_name}"]["reconstruction_accuracy"] = overall_accuracy
        
        print(f"    Reconstruction accuracy: {overall_accuracy:.2%}")
        print(f"    Tesla coherence: {start_metrics['tesla_coherence']:.3f} -> "
              f"{reconstructed_metrics['tesla_coherence']:.3f} (Target: {end_metrics['tesla_coherence']:.3f})")
    
    return streaming_results

def visualize_test_results(states, transitions, mappings, target_results, streaming_results):
    """
    Create visualizations of the test results.
    
    Args:
        states: Dictionary of tensor states
        transitions: Dictionary of transitions
        mappings: Dictionary of Bloch sphere mappings
        target_results: Dictionary of targeting results
        streaming_results: Dictionary of streaming results
    """
    print("\nCreating visualizations...")
    
    # Create directory for results
    os.makedirs("logarithmic_gradient_results", exist_ok=True)
    
    # 1. Visualize state coherence comparisons
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    
    # Extract coherence values for each state
    state_names = list(states.keys())
    coherence_values = [states[name].calculate_metrics()['tesla_coherence'] for name in state_names]
    
    # Create bar chart
    bars = ax1.bar(state_names, coherence_values)
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height + 0.02,
                f'{height:.3f}', ha='center', va='bottom')
    
    ax1.set_ylabel('Tesla Coherence')
    ax1.set_title('Tesla Coherence Comparison')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('logarithmic_gradient_results/state_coherence_comparison.png')
    
    # 2. Visualize transition metrics
    if transitions:
        # Select a transition to visualize
        transition_name = list(transitions.keys())[0]
        transition = transitions[transition_name]
        sequence = transition["sequence"]
        
        # Calculate metrics for each state in sequence
        transition_metrics = []
        for state in sequence:
            metrics = state.calculate_metrics()
            transition_metrics.append({
                "tesla_coherence": metrics["tesla_coherence"],
                "dr_preservation": (metrics["dr3_preservation"] + 
                                   metrics["dr6_preservation"] + 
                                   metrics["dr9_preservation"]) / 3,
                "temporal_shift": metrics.get("avg_temporal_shift", 1.0)
            })
        
        # Create multi-metric visualization
        fig2, ax2 = plt.subplots(figsize=(12, 6))
        
        # Extract metric sequences
        steps = list(range(len(sequence)))
        coherence = [m["tesla_coherence"] for m in transition_metrics]
        dr_preservation = [m["dr_preservation"] for m in transition_metrics]
        temporal_shift = [m["temporal_shift"] for m in transition_metrics]
        
        # Plot coherence
        ax2.plot(steps, coherence, 'b-', label='Tesla Coherence')
        ax2.set_xlabel('Transition Step')
        ax2.set_ylabel('Tesla Coherence', color='b')
        ax2.tick_params(axis='y', labelcolor='b')
        
        # Plot DR preservation on shared axis
        ax3 = ax2.twinx()
        ax3.plot(steps, dr_preservation, 'g-', label='DR Preservation')
        ax3.set_ylabel('Digital Root Preservation (%)', color='g')
        ax3.tick_params(axis='y', labelcolor='g')
        
        # Plot temporal shift on third axis
        ax4 = ax2.twinx()
        ax4.spines["right"].set_position(("axes", 1.1))
        ax4.plot(steps, temporal_shift, 'r-', label='Temporal Shift')
        ax4.set_ylabel('Temporal Shift', color='r')
        ax4.tick_params(axis='y', labelcolor='r')
        
        # Add legend
        lines1, labels1 = ax2.get_legend_handles_labels()
        lines2, labels2 = ax3.get_legend_handles_labels()
        lines3, labels3 = ax4.get_legend_handles_labels()
        ax2.legend(lines1 + lines2 + lines3, labels1 + labels2 + labels3, loc='upper center')
        
        plt.title(f'Metric Evolution During Transition: {transition["start"]} to {transition["end"]}')
        plt.tight_layout()
        plt.savefig(f'logarithmic_gradient_results/transition_metrics_{transition_name}.png')
    
    # 3. Visualize Bloch sphere mapping
    if 'state_mappings' in mappings:
        # Create 3D visualization of Bloch sphere mappings
        fig3 = plt.figure(figsize=(12, 10))
        
        # Create subplots for each state
        subplot_count = min(6, len(mappings['state_mappings']))
        subplot_rows = (subplot_count + 1) // 2
        subplot_cols = min(2, subplot_count)
        
        for i, (name, mapping) in enumerate(list(mappings['state_mappings'].items())[:subplot_count]):
            ax = fig3.add_subplot(subplot_rows, subplot_cols, i+1, projection='3d')
            
            # Plot all points
            if mapping['points']:
                xs = [p[0] for p in mapping['points']]
                ys = [p[1] for p in mapping['points']]
                zs = [p[2] for p in mapping['points']]
                ax.scatter(xs, ys, zs, c='b', alpha=0.3, s=20)
            
            # Highlight Tesla points
            if mapping['tesla_points']:
                xs = [p[0] for p in mapping['tesla_points']]
                ys = [p[1] for p in mapping['tesla_points']]
                zs = [p[2] for p in mapping['tesla_points']]
                ax.scatter(xs, ys, zs, c='r', alpha=0.8, s=40)
            
            # Plot center of mass
            cx, cy, cz = mapping['center_of_mass']
            ax.scatter([cx], [cy], [cz], c='g', alpha=1.0, s=100, marker='*')
            
            # Add unit sphere wireframe for reference
            u = np.linspace(0, 2 * np.pi, 20)
            v = np.linspace(0, np.pi, 10)
            x = np.outer(np.cos(u), np.sin(v))
            y = np.outer(np.sin(u), np.sin(v))
            z = np.outer(np.ones(np.size(u)), np.cos(v))
            ax.plot_wireframe(x, y, z, color='gray', alpha=0.2)
            
            # Set labels and title
            ax.set_xlabel('X')
            ax.set_ylabel('Y')
            ax.set_zlabel('Z')
            ax.set_title(f'Bloch Sphere: {name}')
            
            # Set consistent axis limits
            ax.set_xlim([-1.1, 1.1])
            ax.set_ylim([-1.1, 1.1])
            ax.set_zlim([-1.1, 1.1])
        
        plt.tight_layout()
        plt.savefig('logarithmic_gradient_results/bloch_sphere_mappings.png')
    
    # 4. Visualize targeting results
    if target_results:
        fig4, axes = plt.subplots(1, len(target_results), figsize=(15, 5))
        if len(target_results) == 1:
            axes = [axes]
        
        for i, (name, result) in enumerate(target_results.items()):
            ax = axes[i]
            
            # Extract target and actual metrics
            metric_names = list(result["final_metrics"].keys())
            target_values = [result["convergence"]["target_metrics"][key] for key in metric_names]
            actual_values = [result["final_metrics"][key] for key in metric_names]
            
            # Create grouped bar chart
            x = np.arange(len(metric_names))
            width = 0.35
            
            bars1 = ax.bar(x - width/2, target_values, width, label='Target')
            bars2 = ax.bar(x + width/2, actual_values, width, label='Achieved')
            
            # Add labels and title
            ax.set_ylabel('Value')
            ax.set_title(f'Target Metrics: {name}')
            ax.set_xticks(x)
            ax.set_xticklabels(metric_names, rotation=45, ha='right')
            ax.legend()
            
            # Add value labels
            for bars in [bars1, bars2]:
                for bar in bars:
                    height = bar.get_height()
                    ax.text(bar.get_x() + bar.get_width()/2., height + 0.02,
                            f'{height:.2f}', ha='center', va='bottom', fontsize=8)
        
        plt.tight_layout()
        plt.savefig('logarithmic_gradient_results/targeting_results.png')
        
        # Also visualize convergence history
        fig5, axes = plt.subplots(len(target_results), 1, figsize=(10, 3*len(target_results)))
        if len(target_results) == 1:
            axes = [axes]
            
        for i, (name, result) in enumerate(target_results.items()):
            ax = axes[i]
            
            # Extract history for each metric
            history = result["convergence"]["metric_history"]
            iterations = list(range(len(history)))
            
            for metric, target in result["convergence"]["target_metrics"].items():
                values = [h.get(metric, 0) for h in history]
                ax.plot(iterations, values, marker='o', label=f'{metric}')
                ax.axhline(y=target, color='gray', linestyle='--', alpha=0.7)
                
            ax.set_xlabel('Iteration')
            ax.set_ylabel('Metric Value')
            ax.set_title(f'Convergence History: {name}')
            ax.legend()
        
        plt.tight_layout()
        plt.savefig('logarithmic_gradient_results/convergence_history.png')
    
    # 5. Visualize streaming results
    if streaming_results:
        # Create comparison of reconstruction accuracy and bandwidth savings
        fig6, ax = plt.subplots(figsize=(10, 6))
        
        # Extract data
        stream_names = list(streaming_results.keys())
        accuracy = [result["reconstruction_accuracy"] for result in streaming_results.values()]
        bandwidth_savings = [result["bandwidth_savings"] for result in streaming_results.values()]
        
        # Create grouped bar chart
        x = np.arange(len(stream_names))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, [a * 100 for a in accuracy], width, label='Accuracy (%)')
        bars2 = ax.bar(x + width/2, [b * 100 for b in bandwidth_savings], width, label='Bandwidth Savings (%)')
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 1,
                        f'{height:.1f}%', ha='center', va='bottom')
        
        # Add labels and title
        ax.set_ylabel('Percentage')
        ax.set_title('Streaming Performance')
        ax.set_xticks(x)
        ax.set_xticklabels(stream_names, rotation=45, ha='right')
        ax.legend()
        
        plt.tight_layout()
        plt.savefig('logarithmic_gradient_results/streaming_performance.png')
    
    # Save numerical results to JSON
    results_summary = {
        "states": {name: states[name].calculate_metrics() for name in states},
        "transitions": {name: {"computation_time": transition["computation_time"]} for name, transition in transitions.items()},
        "targeting": {name: {
            "convergence_status": result["convergence"]["status"],
            "iterations": result["convergence"]["iterations"],
            "computation_time": result["computation_time"],
            "average_error": result["average_error"],
            "target_metrics": result["convergence"]["target_metrics"],
            "final_metrics": result["final_metrics"]
        } for name, result in target_results.items()},
        "streaming": {name: {
            "update_count": result["update_count"],
            "total_positions": result["total_positions"],
            "bandwidth_savings": result["bandwidth_savings"],
            "reconstruction_accuracy": result["reconstruction_accuracy"],
            "computation_time": result["computation_time"]
        } for name, result in streaming_results.items()},
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    # Convert numpy values to Python native types for JSON serialization
    def convert_to_native(obj):
        if isinstance(obj, dict):
            return {k: convert_to_native(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [convert_to_native(item) for item in obj]
        elif isinstance(obj, (np.integer, np.int32, np.int64)):
            return int(obj)
        elif isinstance(obj, (np.float, np.float32, np.float64)):
            return float(obj)
        elif isinstance(obj, np.ndarray):
            return convert_to_native(obj.tolist())
        elif isinstance(obj, (datetime, np.datetime64)):
            return str(obj)
        else:
            return obj
    
    # Convert and save
    results_summary = convert_to_native(results_summary)
    with open('logarithmic_gradient_results/results_summary.json', 'w') as f:
        json.dump(results_summary, f, indent=2)
    
    print("Visualizations and results saved to logarithmic_gradient_results/ directory")

def main():
    """Main function to run the logarithmic transitioner tests."""
    print("Logarithmic Dynamic Transitioner Test")
    print("====================================")
    
    # Create test states
    states = create_test_states()
    
    # Test transitions
    transitions = test_logarithmic_transitions(states)
    
    # Test Bloch sphere mapping
    mappings = test_bloch_sphere_mapping(states, transitions)
    
    # Test gradient targeting
    target_results = test_gradient_targeting(states)
    
    # Test streaming channel
    streaming_results = test_streaming_channel(states, transitions)
    
    # Visualize results
    visualize_test_results(states, transitions, mappings, target_results, streaming_results)
    
    print("\nTest complete. Results saved to logarithmic_gradient_results/ directory")

if __name__ == "__main__":
    main()