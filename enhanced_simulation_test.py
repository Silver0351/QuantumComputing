"""
Enhanced test script for the harmonic gradient simulation with focus on tunneling.
This script specifically demonstrates the time-step tunneling capability with
highly favorable conditions for tunneling to occur.
"""

import numpy as np
import harmonic_gradient_simulation as hgs
from harmonic_gradient_simulation import run_simulation

def run_tunneling_focused_test():
    """Run a tunneling-focused simulation test with special conditions."""
    print("\n===== PREPARING SPECIAL TUNNELING SIMULATION =====")
    
    # Temporarily modify constants to heavily favor tunneling
    original_threshold = hgs.TUNNELING_THRESHOLD
    original_max_steps = hgs.MAX_TUNNELING_STEPS
    
    # Make tunneling much more likely
    hgs.TUNNELING_THRESHOLD = 0.05  # Very low threshold to almost guarantee tunneling
    hgs.MAX_TUNNELING_STEPS = 10    # More sub-steps for visualization
    
    print("\n===== RUNNING TUNNELING-FOCUSED SIMULATION =====")
    print("Using special parameters to showcase tunneling capability")
    
    # Create a custom HarmonicGradientSimulator instance with special parameters
    simulator = hgs.HarmonicGradientSimulator(
        dimensions=5,
        learning_rate=0.1,  # Higher learning rate
        enable_tunneling=True,
        enable_musical_mapping=True,
        time_step_density=2.0,  # Higher time step density
        fractal_depth=3
    )
    
    # Adjust the target state to have even more pronounced Tesla patterns
    for i in range(simulator.dimensions):
        for j in range(simulator.dimensions):
            if hgs.digital_root(i*j) in [3, 6, 9]:
                simulator.target_state[i, j] = 0.9  # Very high values at Tesla points
            else:
                simulator.target_state[i, j] = 0.1  # Very low values elsewhere
    
    # Initialize current state to have fairly good Tesla alignment already
    for i in range(simulator.dimensions):
        for j in range(simulator.dimensions):
            if hgs.digital_root(i*j) in [3, 6, 9]:
                simulator.current_state[i, j] = 0.7  # Fairly high but not quite target
            else:
                simulator.current_state[i, j] = 0.2  # Slightly higher than target
    
    # Record initial metrics
    initial_metrics = simulator._calculate_harmonic_metrics(simulator.current_state)
    initial_distance = simulator._calculate_state_distance(simulator.current_state, simulator.target_state)
    print(f"Initial Tesla concentration: {initial_metrics['tesla_concentration']:.4f}")
    print(f"Initial distance to target: {initial_distance:.4f}")
    
    # Run for just 20 iterations to focus on the tunneling events
    iterations = 20
    print(f"\nRunning for {iterations} iterations...")
    
    simulation_metrics = simulator.run_simulation(iterations=iterations)
    
    # Generate metrics report
    metrics = simulator.generate_metrics_report()
    
    # Create visualizations
    results_fig = simulator.visualize_simulation_results()
    
    # Print tunneling statistics
    tunneling_events = simulation_metrics['tunneling_count']
    tunneling_efficiency = simulation_metrics['tunneling_efficiency']
    
    print("\n===== TUNNELING SIMULATION RESULTS =====")
    print(f"Total iterations: {iterations}")
    print(f"Tunneling events: {tunneling_events}")
    print(f"Tunneling efficiency: {tunneling_efficiency:.2%}")
    print(f"Final distance to target: {metrics['final_distance']:.6f}")
    
    # Find a tunneling event and visualize it if one occurred
    if tunneling_events > 0:
        # Find the first tunneling event
        first_tunneling_idx = next(
            (i for i, event in enumerate(simulator.history['tunneling_events']) if event),
            None
        )
        
        if first_tunneling_idx is not None:
            print(f"\nFound tunneling event at iteration {first_tunneling_idx}")
            print("Visualizing tunneling event...")
            tunneling_event_fig = simulator.visualize_tunneling_event(first_tunneling_idx)
    
    # Restore original constants
    hgs.TUNNELING_THRESHOLD = original_threshold
    hgs.MAX_TUNNELING_STEPS = original_max_steps
    
    return simulator, metrics, results_fig

if __name__ == "__main__":
    simulator, metrics, results_fig = run_tunneling_focused_test()