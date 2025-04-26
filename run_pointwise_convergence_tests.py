"""
Pointwise Convergence Test Runner

This script runs the pointwise convergence simulations and generates comprehensive
reports to evaluate the impact on our fractal string convergence framework.

Usage:
    python run_pointwise_convergence_tests.py [--full-suite] [--dimensions DIM]

Arguments:
    --full-suite    Run the full test suite (multiple configurations)
    --dimensions    Set specific dimensions for testing (default: 9)
"""

import argparse
import sys
import os
import time
from pointwise_convergence_simulation import (
    PointwiseConvergenceSimulator,
    run_test_suite,
    analyze_test_suite_results
)

def run_basic_demo(dimensions=9):
    """Run a basic demonstration with detailed output."""
    print("\n" + "="*80)
    print(" POINTWISE CONVERGENCE SIMULATION - BASIC DEMONSTRATION ")
    print("="*80 + "\n")
    
    print(f"Running simulation with {dimensions}x{dimensions} dimensional space...")
    # Use smaller epsilon and higher learning rate for easier convergence in demo
    simulator = PointwiseConvergenceSimulator(
        dimensions=dimensions,
        learning_rate=0.05,  # Higher learning rate
        epsilon=1e-4,        # More lenient convergence criteria
        max_iterations=2000  # More iterations allowed
    )
    
    # Print information about Tesla positions
    print(f"\nIdentified {len(simulator.tesla_positions)} Tesla positions in the target state:")
    for i, (x, y) in enumerate(simulator.tesla_positions[:5]):
        value = simulator.target_state[x, y]
        dr = simulator._digital_root(value)
        print(f"  Position ({x},{y}): Value = {value:.2f}, Digital Root = {dr}")
    if len(simulator.tesla_positions) > 5:
        print(f"  ... and {len(simulator.tesla_positions) - 5} more positions")
    
    # Run uniform convergence simulation
    print("\nRunning uniform convergence simulation (current approach)...")
    t_start = time.time()
    uniform_history = simulator.run_uniform_convergence_simulation()
    t_uniform = time.time() - t_start
    uniform_iterations = len(uniform_history)
    uniform_final_dr = uniform_history[-1]['dr_accuracy']
    uniform_final_tesla = uniform_history[-1]['tesla_accuracy']
    
    print(f"  Completed in {t_uniform:.2f} seconds")
    print(f"  Required {uniform_iterations} iterations to converge")
    print(f"  Final digital root accuracy: {uniform_final_dr:.2f}%")
    print(f"  Final Tesla node accuracy: {uniform_final_tesla:.2f}%")
    
    # Run pointwise convergence simulation
    print("\nRunning pointwise convergence simulation (proposed approach)...")
    t_start = time.time()
    pointwise_history = simulator.run_pointwise_convergence_simulation()
    t_pointwise = time.time() - t_start
    pointwise_iterations = len(pointwise_history)
    pointwise_final_dr = pointwise_history[-1]['dr_accuracy']
    pointwise_final_tesla = pointwise_history[-1]['tesla_accuracy']
    
    print(f"  Completed in {t_pointwise:.2f} seconds")
    print(f"  Required {pointwise_iterations} iterations to converge")
    print(f"  Final digital root accuracy: {pointwise_final_dr:.2f}%")
    print(f"  Final Tesla node accuracy: {pointwise_final_tesla:.2f}%")
    
    # Analyze and visualize
    print("\nAnalyzing and visualizing results...")
    results = simulator.analyze_results()
    simulator.visualize_results()
    simulator.save_results()
    
    # Display comparison
    print("\n" + "="*80)
    print(" COMPARATIVE ANALYSIS ")
    print("="*80 + "\n")
    
    iter_reduction = results['comparison']['iteration_reduction']
    iter_reduction_pct = results['comparison']['iteration_reduction_percent']
    dr_improvement = results['comparison']['dr_accuracy_improvement']
    tesla_improvement = results['comparison']['tesla_accuracy_improvement']
    cost_increase = results['comparison']['computational_cost_increase'] * 100
    
    print(f"1. Convergence Speed:")
    print(f"   - Uniform approach: {uniform_iterations} iterations")
    print(f"   - Pointwise approach: {pointwise_iterations} iterations")
    print(f"   - Reduction: {iter_reduction} iterations ({iter_reduction_pct:.2f}%)")
    print()
    
    print(f"2. Digital Root Preservation:")
    print(f"   - Uniform approach: {uniform_final_dr:.2f}%")
    print(f"   - Pointwise approach: {pointwise_final_dr:.2f}%")
    print(f"   - Improvement: {dr_improvement:.2f}%")
    print()
    
    print(f"3. Tesla Node Stability:")
    print(f"   - Uniform approach: {uniform_final_tesla:.2f}%")
    print(f"   - Pointwise approach: {pointwise_final_tesla:.2f}%")
    print(f"   - Improvement: {tesla_improvement:.2f}%")
    print()
    
    print(f"4. Computational Efficiency:")
    print(f"   - Uniform approach: {t_uniform:.2f} seconds")
    print(f"   - Pointwise approach: {t_pointwise:.2f} seconds")
    print(f"   - Computational overhead: {cost_increase:.2f}%")
    print()
    
    print("5. Conclusion:")
    if dr_improvement > 10 and tesla_improvement > 15:
        recommendation = "STRONGLY RECOMMENDED"
        reasoning = f"significant improvements in both digital root preservation ({dr_improvement:.2f}%) and Tesla node stability ({tesla_improvement:.2f}%)"
    elif dr_improvement > 5 or tesla_improvement > 10:
        recommendation = "RECOMMENDED"
        reasoning = f"notable improvements in {'digital root preservation' if dr_improvement > tesla_improvement else 'Tesla node stability'}"
    else:
        recommendation = "CONDITIONALLY RECOMMENDED"
        reasoning = "modest improvements that may not justify the computational overhead for all use cases"
    
    print(f"   Implementing pointwise convergence is {recommendation}")
    print(f"   Reasoning: {reasoning}")
    print()
    
    print("Detailed results and visualizations have been saved to the 'pointwise_convergence_results' directory")

def main():
    parser = argparse.ArgumentParser(description='Run pointwise convergence tests')
    parser.add_argument('--full-suite', action='store_true', help='Run the full test suite')
    parser.add_argument('--dimensions', type=int, default=9, help='Dimensions for basic test')
    args = parser.parse_args()
    
    # Create results directory if it doesn't exist
    os.makedirs('pointwise_convergence_results', exist_ok=True)
    
    if args.full_suite:
        print("\nRunning full test suite...")
        run_test_suite()
        analyze_test_suite_results()
    else:
        run_basic_demo(dimensions=args.dimensions)

if __name__ == "__main__":
    main()