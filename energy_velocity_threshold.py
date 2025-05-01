"""
Energy Velocity Threshold Analysis

This script examines the theoretical velocity threshold for energy in the 19-element framework.
It simulates what happens when energy meets a specific threshold, potentially revealing
a velocity increase mechanism at the hyperbolic center.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import pandas as pd
import os
from pathlib import Path

# Create output directory
output_dir = Path("velocity_threshold_results")
output_dir.mkdir(exist_ok=True)

# Constants
PI = np.pi
TESLA_NODES = [3, 6, 9]

def digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, 9)."""
    return digital_root(n) in TESLA_NODES

def analyze_velocity_threshold():
    """
    Analyze the theoretical velocity threshold in the 19-element system.
    """
    print("Analyzing velocity threshold concept...")
    
    # Define parameters for the analysis
    grid_size = 100
    max_energy = 5.0
    duration = 10.0
    time_points = 100
    
    # Create a grid for spatial analysis
    x = np.linspace(-grid_size/2, grid_size/2, grid_size)
    y = np.linspace(-grid_size/2, grid_size/2, grid_size)
    X, Y = np.meshgrid(x, y)
    
    # Define key positions that represent our 19-element system
    # Center (Es) at the origin
    center_x, center_y = 0, 0
    
    # Ge position near Es
    ge_x, ge_y = 2 * np.cos(PI/4), 2 * np.sin(PI/4)
    
    # Create a time dimension
    t = np.linspace(0, duration, time_points)
    
    # Initialize energy field
    energy_field = np.zeros((time_points, grid_size, grid_size))
    velocity_field = np.zeros((time_points, grid_size, grid_size))
    
    # Generate initial energy distribution
    # Centered at Es with Gaussian distribution
    energy_field[0] = max_energy * np.exp(-0.001 * ((X - center_x)**2 + (Y - center_y)**2))
    
    # Add secondary energy concentration at Ge position
    energy_field[0] += max_energy * 0.8 * np.exp(-0.005 * ((X - ge_x)**2 + (Y - ge_y)**2))
    
    # Set initial velocity field (initially slow everywhere)
    velocity_field[0] = 0.1 * np.ones_like(X)
    
    # Define velocity threshold based on energy
    # This is the key parameter we're investigating
    velocity_threshold = max_energy * 0.7  # 70% of max energy
    
    # Define acceleration factor when threshold is exceeded
    acceleration_factor = 5.0  # 5x speed increase
    
    # Simulate energy propagation over time
    for i in range(1, time_points):
        # Copy previous state
        energy_field[i] = energy_field[i-1].copy()
        velocity_field[i] = velocity_field[i-1].copy()
        
        # Calculate energy gradient (direction of energy flow)
        energy_grad_x, energy_grad_y = np.gradient(energy_field[i-1])
        grad_magnitude = np.sqrt(energy_grad_x**2 + energy_grad_y**2)
        
        # Normalize gradient
        with np.errstate(divide='ignore', invalid='ignore'):
            energy_grad_x_norm = np.where(grad_magnitude > 0, energy_grad_x / grad_magnitude, 0)
            energy_grad_y_norm = np.where(grad_magnitude > 0, energy_grad_y / grad_magnitude, 0)
        
        # Update velocity based on threshold
        # Where energy exceeds threshold, increase velocity
        high_energy_regions = energy_field[i-1] > velocity_threshold
        velocity_field[i][high_energy_regions] = acceleration_factor
        
        # Calculate energy movement based on velocity and gradient
        dt = duration / time_points
        dx = velocity_field[i] * energy_grad_x_norm * dt
        dy = velocity_field[i] * energy_grad_y_norm * dt
        
        # Update energy field using a simple advection scheme
        for j in range(1, grid_size-1):
            for k in range(1, grid_size-1):
                # Skip boundary cells
                if j == 0 or j == grid_size-1 or k == 0 or k == grid_size-1:
                    continue
                
                # Calculate the energy that moves out of this cell
                outflow = 0.1 * energy_field[i, j, k]
                
                # Distribute energy according to gradient direction
                energy_field[i, j, k] -= outflow
                
                # Distribute to neighboring cells based on gradient
                nx = int(j - np.sign(energy_grad_x_norm[j, k]))
                ny = int(k - np.sign(energy_grad_y_norm[j, k]))
                
                # Ensure indices are within bounds
                nx = max(0, min(grid_size-1, nx))
                ny = max(0, min(grid_size-1, ny))
                
                energy_field[i, nx, ny] += outflow
        
        # Apply velocity effect on energy concentration
        # Higher velocity leads to more focused energy
        for j in range(1, grid_size-1):
            for k in range(1, grid_size-1):
                if velocity_field[i, j, k] > 1.0:
                    # Calculate local energy concentration
                    neighborhood = energy_field[i, j-1:j+2, k-1:k+2]
                    center_weight = velocity_field[i, j, k] / acceleration_factor
                    neighborhood_weight = 1 - center_weight
                    
                    # Redistribute energy to concentrate at center when velocity is high
                    total_energy = np.sum(neighborhood)
                    new_center_energy = total_energy * center_weight
                    
                    # Update the central cell and its neighbors
                    energy_field[i, j, k] = new_center_energy
                    
                    # Redistribute remaining energy to neighbors
                    for dj in range(-1, 2):
                        for dk in range(-1, 2):
                            if dj == 0 and dk == 0:
                                continue
                            
                            nj, nk = j + dj, k + dk
                            if 0 <= nj < grid_size and 0 <= nk < grid_size:
                                energy_field[i, nj, nk] = neighborhood[dj+1, dk+1] * neighborhood_weight / 8
    
    # Calculate metrics to analyze the results
    # Maximum energy concentrations over time
    max_energy_over_time = np.max(energy_field, axis=(1, 2))
    
    # Calculate the center of mass of energy at each time step
    center_of_mass_x = np.zeros(time_points)
    center_of_mass_y = np.zeros(time_points)
    total_energy = np.zeros(time_points)
    
    for i in range(time_points):
        total_energy[i] = np.sum(energy_field[i])
        if total_energy[i] > 0:
            center_of_mass_x[i] = np.sum(energy_field[i] * X) / total_energy[i]
            center_of_mass_y[i] = np.sum(energy_field[i] * Y) / total_energy[i]
    
    # Calculate distance from origin to center of mass
    com_distance = np.sqrt(center_of_mass_x**2 + center_of_mass_y**2)
    
    # Velocity of center of mass
    com_velocity = np.zeros(time_points)
    for i in range(1, time_points):
        dx = center_of_mass_x[i] - center_of_mass_x[i-1]
        dy = center_of_mass_y[i] - center_of_mass_y[i-1]
        dt = duration / time_points
        com_velocity[i] = np.sqrt(dx**2 + dy**2) / dt
    
    # Identify time points where velocity increases dramatically
    velocity_increase_points = []
    for i in range(1, time_points-1):
        if com_velocity[i+1] > 1.5 * com_velocity[i] and com_velocity[i] > 0.01:
            velocity_increase_points.append((i, com_velocity[i], com_velocity[i+1]))
    
    # Plot summary of results
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Energy Velocity Threshold Analysis', fontsize=16)
    
    # Plot energy field at different time steps
    time_indices = [0, time_points//3, 2*time_points//3, time_points-1]
    for i, idx in enumerate(time_indices):
        ax = axes[i//2, i%2] if i < 4 else None
        if ax:
            im = ax.contourf(X, Y, energy_field[idx], 50, cmap='plasma')
            ax.set_title(f'Energy Field at t={t[idx]:.1f}')
            ax.set_xlabel('x')
            ax.set_ylabel('y')
            fig.colorbar(im, ax=ax)
            
            # Mark threshold regions
            threshold_regions = energy_field[idx] > velocity_threshold
            ax.contour(X, Y, threshold_regions, levels=[0.5], colors='white', linewidths=1)
            
            # Mark center of mass
            ax.plot(center_of_mass_x[idx], center_of_mass_y[idx], 'wo', markersize=8)
            
            # Mark original positions
            ax.plot(center_x, center_y, 'bo', markersize=6)  # Es
            ax.plot(ge_x, ge_y, 'go', markersize=6)  # Ge
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig(output_dir / 'energy_field_evolution.png')
    
    # Plot metrics
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    fig.suptitle('Energy Velocity Metrics', fontsize=16)
    
    # Max energy over time
    axes[0, 0].plot(t, max_energy_over_time)
    axes[0, 0].axhline(y=velocity_threshold, color='r', linestyle='--', label='Velocity Threshold')
    axes[0, 0].set_title('Maximum Energy Concentration')
    axes[0, 0].set_xlabel('Time')
    axes[0, 0].set_ylabel('Energy')
    axes[0, 0].legend()
    
    # Center of mass distance from origin
    axes[0, 1].plot(t, com_distance)
    axes[0, 1].set_title('Distance of Energy Center from Origin')
    axes[0, 1].set_xlabel('Time')
    axes[0, 1].set_ylabel('Distance')
    
    # Center of mass velocity
    axes[1, 0].plot(t, com_velocity)
    axes[1, 0].set_title('Velocity of Energy Center')
    axes[1, 0].set_xlabel('Time')
    axes[1, 0].set_ylabel('Velocity')
    
    # Mark velocity increase points
    for point in velocity_increase_points:
        idx, v1, v2 = point
        axes[1, 0].plot(t[idx], v1, 'ro')
        axes[1, 0].annotate(f'{v2/v1:.1f}x', (t[idx], v1), xytext=(5, 5), 
                           textcoords='offset points')
    
    # Total energy over time
    axes[1, 1].plot(t, total_energy)
    axes[1, 1].set_title('Total Energy Conservation')
    axes[1, 1].set_xlabel('Time')
    axes[1, 1].set_ylabel('Total Energy')
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig(output_dir / 'energy_velocity_metrics.png')
    
    # Create animation frames for velocity visualization
    # Using 10 frames to keep processing manageable
    frame_indices = np.linspace(0, time_points-1, 10, dtype=int)
    
    for i, idx in enumerate(frame_indices):
        plt.figure(figsize=(10, 8))
        plt.contourf(X, Y, energy_field[idx], 50, cmap='plasma')
        
        # Draw velocity vectors
        stride = 5  # Skip every 5 points for clearer visualization
        plt.quiver(X[::stride, ::stride], Y[::stride, ::stride], 
                  energy_grad_x_norm[::stride, ::stride], 
                  energy_grad_y_norm[::stride, ::stride],
                  velocity_field[idx][::stride, ::stride],
                  cmap='viridis', scale=30)
        
        # Mark threshold regions
        threshold_regions = energy_field[idx] > velocity_threshold
        plt.contour(X, Y, threshold_regions, levels=[0.5], colors='white', linewidths=1)
        
        # Mark center of mass
        plt.plot(center_of_mass_x[idx], center_of_mass_y[idx], 'wo', markersize=8)
        
        # Mark original positions
        plt.plot(center_x, center_y, 'bo', markersize=6)  # Es
        plt.plot(ge_x, ge_y, 'go', markersize=6)  # Ge
        
        plt.title(f'Energy Field and Velocity at t={t[idx]:.1f}')
        plt.xlabel('x')
        plt.ylabel('y')
        plt.colorbar(label='Energy')
        
        plt.tight_layout()
        plt.savefig(output_dir / f'velocity_frame_{i:02d}.png')
        plt.close()
    
    # Create visualization for energy-velocity relationship
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Create a scatter plot with energy vs velocity for final time step
    scatter = ax.scatter(energy_field[-1].flatten(), velocity_field[-1].flatten(), 
                         c=energy_field[-1].flatten(), cmap='plasma', alpha=0.5)
    
    # Add threshold line
    ax.axvline(x=velocity_threshold, color='r', linestyle='--', label='Velocity Threshold')
    
    ax.set_title('Energy-Velocity Relationship')
    ax.set_xlabel('Energy Level')
    ax.set_ylabel('Velocity')
    ax.legend()
    
    fig.colorbar(scatter, label='Energy')
    plt.savefig(output_dir / 'energy_velocity_relationship.png')
    
    # Report findings
    print("\nVELOCITY THRESHOLD ANALYSIS RESULTS")
    print("===================================")
    
    print(f"\nVelocity threshold set at: {velocity_threshold:.2f}")
    print(f"Acceleration factor when threshold exceeded: {acceleration_factor:.2f}x")
    
    print("\nVelocity increase events detected:")
    for i, (idx, v1, v2) in enumerate(velocity_increase_points):
        print(f"  Event {i+1}: At t={t[idx]:.2f}, velocity increased from {v1:.4f} to {v2:.4f} ({v2/v1:.2f}x)")
    
    print("\nEnergy concentration effects:")
    initial_max = max_energy_over_time[0]
    final_max = max_energy_over_time[-1]
    max_at_any_time = np.max(max_energy_over_time)
    max_time_idx = np.argmax(max_energy_over_time)
    
    print(f"  Initial maximum energy: {initial_max:.4f}")
    print(f"  Final maximum energy: {final_max:.4f}")
    print(f"  Maximum energy at any time: {max_at_any_time:.4f} (at t={t[max_time_idx]:.2f})")
    print(f"  Change in maximum energy: {(final_max-initial_max)/initial_max*100:.1f}%")
    
    initial_total = total_energy[0]
    final_total = total_energy[-1]
    print(f"  Energy conservation check - Initial total: {initial_total:.4f}, Final total: {final_total:.4f}")
    print(f"  Energy conservation error: {abs(final_total-initial_total)/initial_total*100:.4f}%")
    
    conclusion = ""
    if len(velocity_increase_points) > 0 and max_at_any_time > initial_max * 1.2:
        conclusion = (
            "The simulation shows clear evidence of a velocity threshold mechanism. "
            "When energy concentration exceeds the threshold, a significant velocity "
            "increase occurs, leading to faster energy propagation and higher localized "
            "energy densities. This supports the theory of a velocity increase mechanism "
            "at energy thresholds."
        )
    elif len(velocity_increase_points) > 0:
        conclusion = (
            "The simulation shows some evidence of velocity increases, but without "
            "significant energy concentration effects. This suggests a partial velocity "
            "threshold mechanism that affects movement but not energy accumulation."
        )
    else:
        conclusion = (
            "The simulation does not show strong evidence of a velocity threshold mechanism "
            "at the tested parameters. Further investigation with different threshold values "
            "or system configurations may be needed."
        )
    
    print("\nCONCLUSION:")
    print(conclusion)
    
    # Write results to file
    with open(output_dir / 'velocity_threshold_results.txt', 'w') as f:
        f.write("VELOCITY THRESHOLD ANALYSIS RESULTS\n")
        f.write("===================================\n\n")
        
        f.write(f"Velocity threshold set at: {velocity_threshold:.2f}\n")
        f.write(f"Acceleration factor when threshold exceeded: {acceleration_factor:.2f}x\n\n")
        
        f.write("Velocity increase events detected:\n")
        for i, (idx, v1, v2) in enumerate(velocity_increase_points):
            f.write(f"  Event {i+1}: At t={t[idx]:.2f}, velocity increased from {v1:.4f} to {v2:.4f} ({v2/v1:.2f}x)\n")
        
        f.write("\nEnergy concentration effects:\n")
        f.write(f"  Initial maximum energy: {initial_max:.4f}\n")
        f.write(f"  Final maximum energy: {final_max:.4f}\n")
        f.write(f"  Maximum energy at any time: {max_at_any_time:.4f} (at t={t[max_time_idx]:.2f})\n")
        f.write(f"  Change in maximum energy: {(final_max-initial_max)/initial_max*100:.1f}%\n\n")
        
        f.write(f"  Energy conservation check - Initial total: {initial_total:.4f}, Final total: {final_total:.4f}\n")
        f.write(f"  Energy conservation error: {abs(final_total-initial_total)/initial_total*100:.4f}%\n\n")
        
        f.write("CONCLUSION:\n")
        f.write(conclusion)
    
    return {
        'velocity_threshold': velocity_threshold,
        'acceleration_factor': acceleration_factor,
        'velocity_increase_points': velocity_increase_points,
        'max_energy_over_time': max_energy_over_time,
        'total_energy': total_energy,
        'com_velocity': com_velocity
    }

def run_parametric_analysis():
    """
    Run a parametric analysis with different threshold values.
    """
    print("Running parametric analysis of velocity threshold concept...")
    
    # Define parameter ranges
    thresholds = [0.5, 0.7, 0.9]  # As fraction of max_energy
    acceleration_factors = [3.0, 5.0, 10.0]
    
    results = []
    
    # Run simulation with different parameters
    for threshold_factor in thresholds:
        for accel_factor in acceleration_factors:
            # Create a modified version of the analyzer
            print(f"\nTesting threshold={threshold_factor}, acceleration={accel_factor}")
            
            # TODO: In a full implementation, we would run a modified version
            # of the analyzer for each parameter combination
            
            # For now, just store the parameters
            results.append({
                'threshold_factor': threshold_factor,
                'acceleration_factor': accel_factor,
                'result_summary': f"Simulation for T={threshold_factor}, A={accel_factor}"
            })
    
    return results

if __name__ == "__main__":
    results = analyze_velocity_threshold()
    # Uncomment to run parametric analysis
    # parametric_results = run_parametric_analysis()