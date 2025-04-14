"""
Simplified test for the toroidal multi-tier model.
This will run a basic test on the toroidal model only.
"""

from toroidal_multi_tier_model import ToroidalMultiTierModel, run_comparison_simulation

def run_simplified_test():
    """Run a simplified test focusing on the toroidal multi-tier model."""
    print("Running simplified toroidal multi-tier model test...")
    
    # Create the model with DR9 alignment
    model_dr9 = ToroidalMultiTierModel(
        num_tiers=3,
        tier_resolution=9,
        use_dr9_alignment=True
    )
    
    # Calculate metrics
    metrics_dr9 = model_dr9.calculate_system_metrics()
    
    # Create the model without DR9 alignment
    model_base = ToroidalMultiTierModel(
        num_tiers=3,
        tier_resolution=9,
        use_dr9_alignment=False
    )
    
    # Calculate metrics
    metrics_base = model_base.calculate_system_metrics()
    
    # Run simulations
    sim_results_dr9 = model_dr9.simulate_frequency_propagation(num_steps=10)
    sim_results_base = model_base.simulate_frequency_propagation(num_steps=10)
    
    # Calculate improvements
    improvements = {}
    for key in metrics_dr9:
        if isinstance(metrics_dr9[key], (int, float)) and isinstance(metrics_base[key], (int, float)):
            if metrics_base[key] > 0:
                improvements[key] = (metrics_dr9[key] / metrics_base[key] - 1) * 100
            else:
                improvements[key] = 0
    
    # Print results
    print("\nMetrics with DR9 Alignment:")
    for key, value in metrics_dr9.items():
        if isinstance(value, (int, float)):
            print(f"  {key}: {value:.2f}")
    
    print("\nMetrics without DR9 Alignment:")
    for key, value in metrics_base.items():
        if isinstance(value, (int, float)):
            print(f"  {key}: {value:.2f}")
    
    print("\nImprovements with DR9 Alignment:")
    for key, value in improvements.items():
        print(f"  {key}: {value:.1f}%")
    
    # Additional metric: compare energy flow efficiency
    dr9_energy_flow = max(sim_results_dr9['energy_flow'])
    base_energy_flow = max(sim_results_base['energy_flow'])
    
    energy_flow_improvement = (dr9_energy_flow / max(0.001, base_energy_flow) - 1) * 100
    
    print(f"\nEnergy Flow Efficiency Improvement: {energy_flow_improvement:.1f}%")
    
    # Compare system coherence over time
    dr9_coherence = sim_results_dr9['system_coherence']
    base_coherence = sim_results_base['system_coherence']
    
    avg_dr9_coherence = sum(dr9_coherence) / len(dr9_coherence)
    avg_base_coherence = sum(base_coherence) / len(base_coherence)
    
    coherence_improvement = (avg_dr9_coherence / max(0.001, avg_base_coherence) - 1) * 100
    
    print(f"Average System Coherence Improvement: {coherence_improvement:.1f}%")
    
    # Calculate pathway efficiency over time
    dr9_pathway = sim_results_dr9['pathway_efficiency']
    base_pathway = sim_results_base['pathway_efficiency']
    
    avg_dr9_pathway = sum(dr9_pathway) / len(dr9_pathway)
    avg_base_pathway = sum(base_pathway) / len(base_pathway)
    
    pathway_improvement = (avg_dr9_pathway / max(0.001, avg_base_pathway) - 1) * 100
    
    print(f"Average Pathway Efficiency Improvement: {pathway_improvement:.1f}%")
    
    return {
        'metrics_dr9': metrics_dr9,
        'metrics_base': metrics_base,
        'improvements': improvements,
        'energy_flow_improvement': energy_flow_improvement,
        'coherence_improvement': coherence_improvement,
        'pathway_improvement': pathway_improvement
    }

def run_comprehensive_comparison():
    """Run the comprehensive comparison from the original model."""
    print("Running comprehensive comparison simulation...")
    
    # This runs the built-in comparison from the toroidal_multi_tier_model
    comparison = run_comparison_simulation()
    
    print("\nComprehensive Comparison Results:")
    for key, value in comparison['improvements'].items():
        print(f"  {key}: {value:.1f}%")
    
    return comparison

if __name__ == "__main__":
    # Run the simplified test
    results = run_simplified_test()
    
    # Also run the comprehensive comparison
    comp_results = run_comprehensive_comparison()