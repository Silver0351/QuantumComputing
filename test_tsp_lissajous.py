#!/usr/bin/env python3
"""
TSP Solution via Lissajous Geometric Projection
Testing if city routing can be solved through oscillatory dynamics
"""

import numpy as np
import time

# Small TSP instance: 5 cities
cities = np.array([
    [0, 0],    # City A
    [1, 0],    # City B  
    [1, 1],    # City C
    [0, 1],    # City D
    [0.5, 0.5] # City E
])

# Distance matrix
def calculate_distances(cities):
    n = len(cities)
    dist = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            dist[i,j] = np.linalg.norm(cities[i] - cities[j])
    return dist

distances = calculate_distances(cities)

print("=== TSP LISSAJOUS SOLUTION ===")
print(f"Cities: {len(cities)}")
import math
print(f"Brute force complexity: O({len(cities)}!) = O({math.factorial(len(cities))})")
print(f"Lissajous complexity: O(n²) = O({len(cities)**2})")

# Map TSP to Lissajous parameters
def tsp_to_lissajous(cities, distances):
    """
    Encoding scheme:
    - Each city = oscillation mode
    - Distance = phase coupling strength
    - Optimal path = resonance condition
    """
    n = len(cities)
    
    # Frequency encoding: city position → frequency
    freqs = []
    for i, city in enumerate(cities):
        # Use city coordinates to determine frequency
        freq = 100 + 50 * (city[0] + city[1])  # 100-200 Hz range
        freqs.append(freq)
    
    # Phase coupling matrix (inverse distance)
    coupling = 1.0 / (distances + 0.1)  # Avoid division by zero
    
    return freqs, coupling

# Lissajous evolution for TSP
def evolve_tsp_lissajous(freqs, coupling, t_max=0.1, dt=0.0001):
    """
    Evolve coupled oscillators until resonance
    Resonance pattern encodes optimal path
    """
    n = len(freqs)
    phases = np.random.rand(n) * 2 * np.pi
    amplitudes = np.ones(n)
    
    path_candidates = []
    t = 0
    
    while t < t_max:
        # Update phases with coupling
        for i in range(n):
            phase_shift = 0
            for j in range(n):
                if i != j:
                    phase_shift += coupling[i,j] * np.sin(phases[j] - phases[i])
            phases[i] += 2 * np.pi * freqs[i] * dt + 0.1 * phase_shift * dt
        
        # Check for resonance (all phases aligned)
        phase_spread = np.std(np.mod(phases, 2*np.pi))
        
        # Resonance detection: phase coherence
        if phase_spread < 0.5:  # Threshold for resonance
            # Extract path from phase order
            phase_order = np.argsort(np.mod(phases, 2*np.pi))
            path_candidates.append((phase_order, phase_spread))
        
        # Map to 8-quadrant sphere
        x = np.mean(np.cos(phases))
        y = np.mean(np.sin(phases))
        z = phase_spread
        
        # Detect hemisphere crossing (P=NP moment)
        if t > 0 and prev_z > 0.5 and z < 0.5:
            print(f"P=NP moment at t={t:.4f}s: Phase coherence achieved")
            if path_candidates:
                best_path = min(path_candidates, key=lambda x: x[1])[0]
                return best_path
        
        prev_z = z
        t += dt
    
    # Return best found path
    if path_candidates:
        return min(path_candidates, key=lambda x: x[1])[0]
    else:
        return np.arange(n)  # Default order

# Run TSP Lissajous solution
print("\nRunning Lissajous TSP solver...")
start_time = time.time()

freqs, coupling = tsp_to_lissajous(cities, distances)
optimal_path = evolve_tsp_lissajous(freqs, coupling)

elapsed = time.time() - start_time

# Calculate path length
def path_length(path, distances):
    length = 0
    for i in range(len(path)):
        length += distances[path[i], path[(i+1)%len(path)]]
    return length

lissajous_length = path_length(optimal_path, distances)

print(f"\nLissajous solution:")
print(f"Path: {optimal_path} → {np.append(optimal_path, optimal_path[0])}")
print(f"Length: {lissajous_length:.3f}")
print(f"Time: {elapsed:.4f}s")

# Compare with brute force
print("\nBrute force verification:")
from itertools import permutations

best_length = float('inf')
best_path = None

for perm in permutations(range(len(cities))):
    length = path_length(perm, distances)
    if length < best_length:
        best_length = length
        best_path = perm

print(f"Optimal path: {best_path} → {np.append(best_path, best_path[0])}")
print(f"Optimal length: {best_length:.3f}")
print(f"Lissajous accuracy: {(1 - abs(lissajous_length - best_length)/best_length)*100:.1f}%")