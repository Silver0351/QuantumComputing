"""
Test script for the harmonic gradient simulation with various parameters.
This script runs several simulations with different configurations to demonstrate
the capabilities of the enhanced model.
"""

from harmonic_gradient_simulation import run_simulation

def run_baseline_comparison():
    """Run baseline comparison simulations."""
    print("\n===== BASELINE SIMULATION (No Tunneling, No Musical Mapping) =====")
    baseline_results = run_simulation(
        dimensions=5,
        iterations=100,
        learning_rate=0.05,
        enable_tunneling=False,
        enable_musical_mapping=False
    )
    
    print("\n===== ENHANCED SIMULATION (With Tunneling and Musical Mapping) =====")
    # Increase the tunneling threshold to make tunneling more likely
    import harmonic_gradient_simulation as hgs
    original_threshold = hgs.TUNNELING_THRESHOLD
    hgs.TUNNELING_THRESHOLD = 0.3  # Lower threshold to encourage more tunneling events
    
    enhanced_results = run_simulation(
        dimensions=5,
        iterations=100,
        learning_rate=0.05,
        enable_tunneling=True,
        enable_musical_mapping=True
    )
    
    # Restore original threshold
    hgs.TUNNELING_THRESHOLD = original_threshold
    
    # Compare key metrics
    baseline_metrics = baseline_results['metrics']
    enhanced_metrics = enhanced_results['metrics']
    
    print("\n===== COMPARATIVE METRICS =====")
    print(f"Final Distance to Target:")
    print(f"  Baseline: {baseline_metrics['final_distance']:.6f}")
    print(f"  Enhanced: {enhanced_metrics['final_distance']:.6f}")
    print(f"  Improvement: {(baseline_metrics['final_distance'] - enhanced_metrics['final_distance']) / baseline_metrics['final_distance']:.2%}")
    
    print(f"\nConvergence Speed (iterations):")
    print(f"  Baseline: {baseline_metrics['convergence_speed']}")
    print(f"  Enhanced: {enhanced_metrics['convergence_speed']}")
    print(f"  Improvement: {(baseline_metrics['convergence_speed'] - enhanced_metrics['convergence_speed']) / baseline_metrics['convergence_speed']:.2%}")
    
    print(f"\nTunneling Statistics:")
    print(f"  Count: {enhanced_metrics['tunneling_count']}")
    print(f"  Efficiency: {enhanced_metrics['tunneling_efficiency']:.2%}")
    
    print(f"\nMemory Utilization:")
    print(f"  Baseline: {baseline_metrics['memory_utilization']} patterns")
    print(f"  Enhanced: {enhanced_metrics['memory_utilization']} patterns")

if __name__ == "__main__":
    run_baseline_comparison()