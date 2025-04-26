"""
Logic Framework Test Script

This script tests the Tensor Logic Framework and demonstrates how it integrates
with our phase-polar tensor framework to provide a declarative rule-based system
for temporal modulation and state transitions.
"""

import sys
import os
import json
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

# Add project root to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.tensor_utilities import TensorUtilities
from utils.tensor_data import UnifiedTensorState
from utils.tensor_logic_framework import (
    TensorLogicFramework, PhaseCondition, PolarizationCondition, CoherenceCondition,
    TemporalCondition, DigitalRootCondition, PhaseShiftAction, PolarizationRotationAction,
    TemporalModulationAction, CompositeAction, TensorTrigger,
    create_tesla_coherence_condition, create_phase_shift_trigger,
    create_polarization_rotation_trigger, create_temporal_modulation_trigger
)

def create_example_framework():
    """
    Create an example logic framework with several triggers for testing.
    
    This demonstrates how our logic framework can be used to create
    a WeakAuras-like system of conditions and actions.
    
    Returns:
        framework: Configured TensorLogicFramework
    """
    # Create framework
    framework = TensorLogicFramework()
    
    # 1. Phase-Based Triggers
    # When phase alignment is low, shift to Tesla-harmonic values
    low_phase_alignment = PhaseCondition("<", 0.3, use_tesla=True)
    phase_shift_action = PhaseShiftAction(np.pi/9, "tesla_nodes")
    framework.add_trigger(
        TensorTrigger(
            "phase_alignment_booster",
            low_phase_alignment,
            phase_shift_action,
            "Boost phase alignment to Tesla-harmonic values when low",
            cooldown=2
        ),
        group="phase_management"
    )
    
    # 2. Polarization-Based Triggers
    # When polarization is far from optimal, rotate toward optimal
    suboptimal_polarization = PolarizationCondition("<", 0.5, use_tesla=True)
    polarization_optimization = PolarizationRotationAction(40.0, "optimal", 0.1)
    framework.add_trigger(
        TensorTrigger(
            "polarization_optimizer",
            suboptimal_polarization,
            polarization_optimization,
            "Optimize polarization angles toward Tesla-harmonic values",
            cooldown=3
        ),
        group="polarization_management"
    )
    
    # When polarization strength is too low, increase it
    weak_polarization = PolarizationCondition("<", 0.4, check_strength=True)
    increase_pol_strength = PolarizationRotationAction(0.0, "uniform", 0.2)
    framework.add_trigger(
        TensorTrigger(
            "polarization_strengthener",
            weak_polarization,
            increase_pol_strength,
            "Increase polarization strength when too weak",
            cooldown=5
        ),
        group="polarization_management"
    )
    
    # 3. Coherence-Based Triggers
    # When Tesla node coherence is high, apply temporal modulation
    high_tesla_coherence = create_tesla_coherence_condition(">", 0.7)
    temporal_modulation = TemporalModulationAction(0.3, "tesla")
    framework.add_trigger(
        TensorTrigger(
            "coherence_temporal_modulator",
            high_tesla_coherence,
            temporal_modulation,
            "Apply temporal modulation when Tesla coherence is high",
            cooldown=4
        ),
        group="temporal_management"
    )
    
    # 4. Digital Root Preservation Triggers
    # When DR9 preservation is low, apply phase shift to enhance it
    low_dr9_preservation = DigitalRootCondition("preservation", "<", 30.0, value=9)
    enhance_dr9 = PhaseShiftAction(np.pi, "tesla_nodes")
    framework.add_trigger(
        TensorTrigger(
            "dr9_preservation_enhancer",
            low_dr9_preservation,
            enhance_dr9,
            "Enhance DR9 preservation when it drops too low",
            cooldown=3
        ),
        group="digital_root_management"
    )
    
    # 5. Temporal-Based Triggers
    # When temporal shift exceeds threshold, normalize it
    high_temporal_shift = TemporalCondition("shift", ">", 1.5)
    normalize_temporal = TemporalModulationAction(-0.2, "uniform")
    framework.add_trigger(
        TensorTrigger(
            "temporal_normalizer",
            high_temporal_shift,
            normalize_temporal,
            "Normalize temporal shift when it gets too high",
            cooldown=2
        ),
        group="temporal_management"
    )
    
    # 6. Notation-Based Triggers
    # When notation becomes a flat, apply phase shift to restore natural
    flat_notation = TemporalCondition("notation", "==", "♭")
    restore_natural = CompositeAction(
        PhaseShiftAction(np.pi/9, "temporal"),
        PolarizationRotationAction(40.0, "optimal")
    )
    framework.add_trigger(
        TensorTrigger(
            "flat_notation_naturalizer",
            flat_notation,
            restore_natural,
            "Restore natural notation when it becomes flat",
            cooldown=3
        ),
        group="notation_management"
    )
    
    # 7. Complex Combined Conditions
    # When coherence is low AND temporal shift is high, apply composite action
    low_coherence = CoherenceCondition("<", 0.5)
    high_temporal = TemporalCondition("shift", ">", 1.3)
    combined_condition = low_coherence & high_temporal
    
    composite_fix = CompositeAction(
        PhaseShiftAction(np.pi/3, "gradient"),
        PolarizationRotationAction(120.0, "temporal", 0.1),
        TemporalModulationAction(0.15, "tesla")
    )
    
    framework.add_trigger(
        TensorTrigger(
            "complex_state_optimizer",
            combined_condition,
            composite_fix,
            "Apply multi-step optimization when coherence is low and temporal shift is high",
            cooldown=5
        ),
        group="advanced"
    )
    
    return framework

def run_example_simulation(framework, steps=20):
    """
    Run a simulation using the logic framework to demonstrate its capabilities.
    
    Args:
        framework: Configured TensorLogicFramework
        steps: Number of simulation steps to run
        
    Returns:
        results: Dictionary with simulation results
    """
    print(f"Running logic framework simulation for {steps} steps...")
    
    # Create initial tensor state
    state = UnifiedTensorState(dimensions=9)
    
    # Apply initial modest phase shift to create some variance
    state.apply_phase_shift(np.pi/18, "gradient")
    
    # Store step history
    history = {
        "steps": [],
        "metrics": [],
        "triggers_fired": [],
        "coherence": [],
        "phase_alignment": [],
        "polarization_alignment": [],
        "temporal_shift": [],
        "digital_root_preservation": []
    }
    
    # Run simulation steps
    for step in range(steps):
        print(f"\nStep {step}:")
        
        # Calculate current metrics
        metrics = state.calculate_metrics()
        
        # Store metrics in history
        history["steps"].append(step)
        history["metrics"].append(metrics)
        history["coherence"].append(metrics["tesla_coherence"])
        history["phase_alignment"].append(metrics.get("avg_phase_alignment", 0.5))  # Placeholder
        history["polarization_alignment"].append(metrics.get("avg_pol_alignment", 0.5))  # Placeholder
        history["temporal_shift"].append(metrics.get("avg_temporal_shift", 1.0))
        
        # Store digital root preservation as average of DR3, DR6, DR9
        dr_preservation = (metrics["dr3_preservation"] + 
                          metrics["dr6_preservation"] + 
                          metrics["dr9_preservation"]) / 3
        history["digital_root_preservation"].append(dr_preservation)
        
        # Print key metrics
        print(f"  Tesla Coherence: {metrics['tesla_coherence']:.3f}")
        print(f"  Digital Root Preservation: {dr_preservation:.1f}%")
        print(f"  Temporal Shift: {metrics.get('avg_temporal_shift', 1.0):.2f}")
        print(f"  Temporal Notation: {metrics.get('temporal_musical_notation', '♮')}")
        
        # Apply framework to current state
        results = framework.apply_to_state(state)
        
        # Track triggers that fired
        fired_triggers = [detail["name"] for detail in results["details"] 
                          if detail.get("triggered", False)]
        history["triggers_fired"].append(fired_triggers)
        
        # Print fired triggers
        if fired_triggers:
            print(f"  Triggers Fired: {', '.join(fired_triggers)}")
        else:
            print("  No triggers fired")
            
        # Add some small random changes to prevent stagnation if no triggers fired
        if not fired_triggers:
            state.apply_phase_shift(np.random.uniform(-0.1, 0.1), "uniform")
            state.apply_polarization_rotation(np.random.uniform(-5, 5), "uniform")
    
    # Generate musical notation timeline
    timeline = framework.get_musical_notation_timeline()
    score = framework.construct_musical_score(timeline)
    
    # Return simulation results
    return {
        "history": history,
        "timeline": timeline,
        "score": score,
        "execution_log": framework.execution_log
    }

def visualize_simulation_results(results):
    """
    Create visualizations of the simulation results.
    
    Args:
        results: Results from run_example_simulation
        
    Returns:
        figs: List of generated matplotlib figures
    """
    print("\nCreating visualizations...")
    
    history = results["history"]
    timeline = results["timeline"]
    
    # Create directory for plots
    os.makedirs("logic_test_results", exist_ok=True)
    
    # 1. Create coherence and temporal shift plot
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    ax1.plot(history["steps"], history["coherence"], 'b-', label='Tesla Coherence')
    ax1.set_xlabel('Simulation Step')
    ax1.set_ylabel('Tesla Coherence', color='b')
    ax1.tick_params(axis='y', labelcolor='b')
    ax1.set_ylim(0, max(history["coherence"]) * 1.1)
    
    ax2 = ax1.twinx()
    ax2.plot(history["steps"], history["temporal_shift"], 'r-', label='Temporal Shift')
    ax2.set_ylabel('Temporal Shift', color='r')
    ax2.tick_params(axis='y', labelcolor='r')
    ax2.set_ylim(0, max(history["temporal_shift"]) * 1.1)
    
    # Add trigger markers
    for i, triggers in enumerate(history["triggers_fired"]):
        if triggers:
            ax1.axvline(x=i, color='gray', linestyle='--', alpha=0.5)
            # Add trigger names
            y_pos = max(history["coherence"]) * 0.9
            ax1.text(i, y_pos, ', '.join(triggers), rotation=90, 
                     fontsize=8, alpha=0.7, ha='center', va='top')
    
    plt.title('Coherence and Temporal Shift Evolution')
    fig1.tight_layout()
    fig1.savefig('logic_test_results/coherence_temporal_evolution.png')
    
    # 2. Create digital root preservation plot
    fig2, ax = plt.subplots(figsize=(10, 6))
    ax.plot(history["steps"], history["digital_root_preservation"], 'g-', label='Digital Root Preservation')
    ax.set_xlabel('Simulation Step')
    ax.set_ylabel('Digital Root Preservation (%)')
    ax.set_ylim(0, 100)
    
    # Add trigger markers
    for i, triggers in enumerate(history["triggers_fired"]):
        if triggers:
            ax.axvline(x=i, color='gray', linestyle='--', alpha=0.5)
            
    plt.title('Digital Root Preservation Evolution')
    plt.tight_layout()
    fig2.savefig('logic_test_results/digital_root_preservation.png')
    
    # 3. Create musical notation timeline visualization
    fig3, ax = plt.subplots(figsize=(12, 6))
    
    # Draw time signature track
    time_sigs = []
    for sig in timeline["time_signatures"]:
        if sig and not sig.startswith("None"):
            time_sigs.append(sig)
        else:
            time_sigs.append("4/4")  # Default
    
    unique_sigs = list(set(time_sigs))
    sig_colors = plt.cm.tab10(np.linspace(0, 1, len(unique_sigs)))
    sig_color_map = dict(zip(unique_sigs, sig_colors))
    
    for i, sig in enumerate(time_sigs):
        ax.fill_between([i, i+1], [0, 0], [0.5, 0.5], color=sig_color_map[sig], alpha=0.5)
        if i == 0 or time_sigs[i-1] != sig:
            ax.text(i + 0.5, 0.25, sig, ha='center', va='center', fontsize=8)
    
    # Draw accidental track
    accidentals = []
    for acc in timeline["accidentals"]:
        if acc:
            accidentals.append(acc)
        else:
            accidentals.append("♮")  # Default to natural
    
    accidental_colors = {"♮": "green", "♯": "red", "♭": "blue"}
    for i, acc in enumerate(accidentals):
        ax.fill_between([i, i+1], [0.5, 0.5], [1.0, 1.0], 
                        color=accidental_colors.get(acc, "gray"), alpha=0.5)
        ax.text(i + 0.5, 0.75, acc, ha='center', va='center', fontsize=12)
    
    # Add trigger markers
    for i, triggers in enumerate(timeline["trigger_events"]):
        if triggers:
            trigger_names = ', '.join(triggers)
            ax.axvline(x=i, color='black', linestyle='--', alpha=0.5)
            ax.text(i, 1.1, trigger_names, rotation=90, fontsize=8, ha='center', va='bottom')
    
    ax.set_xlim(0, len(timeline["steps"]))
    ax.set_ylim(0, 1.2)
    ax.set_yticks([0.25, 0.75])
    ax.set_yticklabels(['Time Signature', 'Accidental'])
    ax.set_xlabel('Simulation Step')
    plt.title('Musical Notation Timeline')
    plt.tight_layout()
    fig3.savefig('logic_test_results/musical_notation_timeline.png')
    
    # Save JSON results
    with open('logic_test_results/simulation_results.json', 'w') as f:
        # Convert numpy values to Python native types for JSON serialization
        json_results = {
            "history": {
                "steps": history["steps"],
                "coherence": [float(c) for c in history["coherence"]],
                "temporal_shift": [float(t) for t in history["temporal_shift"]],
                "digital_root_preservation": [float(d) for d in history["digital_root_preservation"]],
                "triggers_fired": history["triggers_fired"]
            },
            "timeline": {
                "steps": timeline["steps"],
                "time_signatures": timeline["time_signatures"],
                "accidentals": timeline["accidentals"],
                "tempo_modifiers": timeline["tempo_modifiers"] and [float(t) if t else None for t in timeline["tempo_modifiers"]],
                "trigger_events": timeline["trigger_events"]
            },
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        json.dump(json_results, f, indent=2)
    
    print("Visualizations created in logic_test_results/ directory")
    return [fig1, fig2, fig3]

def main():
    """Main function to run the logic framework test."""
    print("Tensor Logic Framework Test")
    print("==========================")
    
    # Create example framework
    framework = create_example_framework()
    print(f"Created framework with {len(framework.triggers)} triggers in {len(framework.trigger_groups)} groups")
    
    # Run simulation
    results = run_example_simulation(framework, steps=30)
    
    # Visualize results
    figs = visualize_simulation_results(results)
    
    print("\nTest complete. Results saved to logic_test_results/ directory")
    
    return results

if __name__ == "__main__":
    main()