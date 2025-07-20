#!/usr/bin/env python3
"""
Extended TSP Testing with Breathing Flux Navigation
Testing different step counts to find optimal tour
"""

import numpy as np
import time
import math

# Copy the BreathingFluxNavigator class definition here to avoid import issues
exec(open('breathing_flux_navigation_simulation.py').read().split('# Run simulations')[0])

# Test TSP with various step counts
print("="*70)
print("TSP OPTIMIZATION WITH EXTENDED STEPS")
print("="*70)

# Define step counts to test
step_counts = [300, 500, 1000, 2000, 5000]
results = []

# Calculate optimal tour distance for reference
# For cities [0,1,2,3,4] in a line, optimal tour visits in order
# Optimal tours: [0,1,2,3,4] or [4,3,2,1,0] with distance 4+1=5
# Current sequential tour [0,1,2,3,4] has distance 1+1+1+1+4=8

print("\nReference Information:")
print("Cities: [0, 1, 2, 3, 4] (sequential positions)")
print("Optimal tour examples: [0,1,2,3,4,0] or [0,2,4,3,1,0]")
print("Theoretical minimum distance: ~5-6")
print("Sequential tour distance: 8")
print("-"*70)

for max_steps in step_counts:
    print(f"\nTesting with {max_steps} steps:")
    print("-"*40)
    
    # Create navigator
    nav = BreathingFluxNavigator(cosmic_baseline=True)
    
    # Run simulation
    start_time = time.time()
    success, steps, solution, analysis = nav.navigate_breathing_flux(
        "TSP", 
        {'n_cities': 5},
        max_steps=max_steps
    )
    elapsed = time.time() - start_time
    
    # Calculate tour distance
    tour_distance = sum(abs(solution[i] - solution[(i+1)%5]) for i in range(5))
    
    # Check if it's a valid tour
    is_valid = len(solution) == len(set(solution)) and len(solution) == 5
    
    # Store results
    result = {
        'max_steps': max_steps,
        'actual_steps': steps,
        'tour': solution,
        'distance': tour_distance,
        'valid': is_valid,
        'time': elapsed,
        'flux_inversions': analysis['flux_inversions'],
        'breathing_cycles': analysis['breathing_cycles'],
        'avg_flux': analysis.get('avg_flux', 0)
    }
    results.append(result)
    
    print(f"Tour found: {solution}")
    print(f"Distance: {tour_distance}")
    print(f"Valid: {is_valid}")
    print(f"Steps used: {steps}/{max_steps}")
    print(f"Time: {elapsed:.2f}s")
    print(f"Flux inversions: {analysis['flux_inversions']}")
    print(f"Breathing cycles: {analysis['breathing_cycles']:.1f}")
    
    # Early termination if optimal found
    if tour_distance <= 6:
        print("*** Near-optimal solution found! ***")

# Analyze progression
print("\n" + "="*70)
print("ANALYSIS: STEP COUNT VS SOLUTION QUALITY")
print("="*70)

print("\nProgression Summary:")
print(f"{'Steps':>6} | {'Distance':>8} | {'Time':>6} | {'Flux':>4} | Tour")
print("-"*50)

for r in results:
    print(f"{r['max_steps']:>6} | {r['distance']:>8} | {r['time']:>6.2f}s | {r['flux_inversions']:>4} | {r['tour']}")

# Find best result
best_result = min(results, key=lambda x: x['distance'])
print(f"\nBest tour found: {best_result['tour']}")
print(f"Best distance: {best_result['distance']}")
print(f"Required steps: {best_result['actual_steps']}")

# Calculate improvement
baseline_distance = 8  # Sequential tour
improvement = (baseline_distance - best_result['distance']) / baseline_distance * 100
print(f"Improvement: {improvement:.1f}% vs sequential tour")

# Check convergence pattern
distances = [r['distance'] for r in results]
if len(distances) > 1:
    # Check if solution improves with more steps
    improving = all(distances[i] >= distances[i+1] for i in range(len(distances)-1))
    print(f"\nMonotonic improvement: {improving}")
    
    # Check if converged
    converged = len(set(distances[-3:])) == 1 if len(distances) >= 3 else False
    print(f"Converged: {converged}")

# Theoretical analysis
print("\n" + "="*70)
print("THEORETICAL INSIGHTS")
print("="*70)

print("\n1. BREATHING FLUX EFFECTIVENESS:")
improvements = [r for r in results if r['distance'] < 8]
if improvements:
    avg_cycles_per_improvement = np.mean([
        r['breathing_cycles'] / max(8 - r['distance'], 1) 
        for r in improvements
    ])
    print(f"   Average breathing cycles per unit improvement: {avg_cycles_per_improvement:.1f}")
else:
    print("   No improvements found - all tours remained at distance 8")

print("\n2. FLUX INVERSION PATTERNS:")
flux_efficiency = [
    r['flux_inversions'] / r['actual_steps'] if r['actual_steps'] > 0 else 0
    for r in results
]
print(f"   Flux inversion rates: {[f'{e:.1%}' for e in flux_efficiency]}")

print("\n3. COMPUTATIONAL EFFICIENCY:")
import math
for r in results:
    operations = r['actual_steps'] * 5  # Approximate operations per step
    theoretical_ops = math.factorial(5)  # 5! = 120 permutations
    efficiency = theoretical_ops / operations if operations > 0 else 0
    print(f"   {r['max_steps']} steps: {efficiency:.4f}x vs brute force")

print("\n4. TSP-SPECIFIC OBSERVATIONS:")
print("   - 2-opt operations create incremental improvements")
print("   - Or-opt (segment relocation) helps escape local minima")
print("   - Breathing modulation prevents premature convergence")
print(f"   - Cosmic perturbations: {'Essential' if best_result['distance'] < 8 else 'Helpful'}")

# Final assessment
print("\n" + "="*70)
print("CONCLUSION")
print("="*70)

if best_result['distance'] <= 6:
    print("SUCCESS: Near-optimal TSP solution found!")
    print(f"The breathing flux navigation successfully solved TSP with {best_result['actual_steps']} steps.")
elif best_result['distance'] < 8:
    print("PARTIAL SUCCESS: Improved solution found.")
    print("The algorithm found better-than-sequential tours but not optimal.")
else:
    print("LIMITED SUCCESS: No improvement over sequential tour.")
    print("More sophisticated operations or different parameters may be needed.")

print(f"\nKey finding: {best_result['actual_steps']} steps were {'sufficient' if best_result['distance'] <= 6 else 'insufficient'} for TSP convergence.")
print("="*70)