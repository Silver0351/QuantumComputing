"""
Fractal Component Analysis for SHA-256 Solution Space
Analyzes the distribution of harmonic lock points for fractal patterns
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import distance
from scipy.stats import gaussian_kde
import hashlib

def sha256_to_bloch(hash_value):
    """Map SHA-256 hash to Bloch sphere coordinates"""
    # Convert hash to normalized values
    hash_int = int(hash_value, 16)
    
    # Extract components for spherical coordinates
    theta = (hash_int % (2**128)) / (2**128) * np.pi
    phi = ((hash_int >> 128) % (2**128)) / (2**128) * 2 * np.pi
    
    # Convert to Cartesian coordinates on unit sphere
    x = np.sin(theta) * np.cos(phi)
    y = np.sin(theta) * np.sin(phi)
    z = np.cos(theta)
    
    return np.array([x, y, z])

def compute_harmonic_signature(point, singularities):
    """Compute harmonic signature at a given point"""
    distances = [np.linalg.norm(point - s) for s in singularities]
    
    # Harmonic resonance based on distance to singularities
    freq_432 = 432 * np.exp(-distances[0]**2)
    freq_216 = 216 * np.exp(-distances[1]**2)
    freq_108 = 108 * np.exp(-distances[2]**2)
    
    # Complex frequency component
    complex_freq = freq_432 + 96j
    
    return freq_432, freq_216, freq_108, complex_freq

def simulate_harmonic_lock_points(n_samples=10000):
    """Simulate points that would show the harmonic lock"""
    # Define singularities
    singularities = np.array([
        [0, 0, 1],      # North pole - 432 Hz
        [0, 0, -1],     # South pole - 216 Hz
        [1, 0, 0]       # Equator - 108 Hz
    ])
    
    lock_points = []
    all_points = []
    
    for i in range(n_samples):
        # Generate random hash
        data = f"sample_{i}".encode()
        hash_value = hashlib.sha256(data).hexdigest()
        
        # Map to Bloch sphere
        point = sha256_to_bloch(hash_value)
        all_points.append(point)
        
        # Check for harmonic signature
        f432, f216, f108, complex_f = compute_harmonic_signature(point, singularities)
        
        # Simulate 81 iterations (simplified)
        trajectory = [point]
        current = point.copy()
        
        for iter in range(81):
            # Move toward nearest singularity with harmonic influence
            forces = []
            for j, s in enumerate(singularities):
                dist = np.linalg.norm(current - s)
                force = (s - current) / (dist + 1e-6) * [f432, f216, f108][j] / 432
                forces.append(force)
            
            # Update position
            current = current + 0.01 * sum(forces)
            current = current / np.linalg.norm(current)  # Stay on sphere
            trajectory.append(current)
        
        # Check for "lock" condition (simplified)
        final_harmonics = compute_harmonic_signature(current, singularities)
        
        # Lock if frequencies are synchronized (within threshold)
        if abs(final_harmonics[0] - final_harmonics[1]) < 10 and \
           abs(final_harmonics[1] - final_harmonics[2]) < 10:
            lock_points.append(point)
    
    return np.array(lock_points), np.array(all_points), singularities

def analyze_fractal_dimension(points):
    """Compute fractal dimension using box-counting method"""
    if len(points) < 10:
        return 0
    
    # Project to 2D for visualization
    projected = points[:, :2]
    
    # Box counting
    box_sizes = np.logspace(-3, 0, 20)
    counts = []
    
    for size in box_sizes:
        # Count non-empty boxes
        x_bins = np.arange(-1, 1, size)
        y_bins = np.arange(-1, 1, size)
        
        count = 0
        for i in range(len(x_bins)-1):
            for j in range(len(y_bins)-1):
                # Check if any point falls in this box
                mask = (projected[:, 0] >= x_bins[i]) & (projected[:, 0] < x_bins[i+1]) & \
                       (projected[:, 1] >= y_bins[j]) & (projected[:, 1] < y_bins[j+1])
                if np.any(mask):
                    count += 1
        
        counts.append(count)
    
    # Fit log-log relationship
    valid_indices = np.array(counts) > 0
    if np.sum(valid_indices) > 2:
        log_sizes = np.log(1/box_sizes[valid_indices])
        log_counts = np.log(np.array(counts)[valid_indices])
        
        # Linear fit
        coeffs = np.polyfit(log_sizes, log_counts, 1)
        fractal_dim = coeffs[0]
    else:
        fractal_dim = 0
    
    return fractal_dim, box_sizes, counts

# Run analysis
print("Simulating harmonic lock points...")
lock_points, all_points, singularities = simulate_harmonic_lock_points(10000)

print(f"Total points analyzed: {len(all_points)}")
print(f"Points showing harmonic lock: {len(lock_points)}")
print(f"Lock probability: {len(lock_points)/len(all_points)*100:.2f}%")

# Analyze fractal dimension
if len(lock_points) > 10:
    fractal_dim, box_sizes, counts = analyze_fractal_dimension(lock_points)
    print(f"\nFractal dimension of lock point distribution: {fractal_dim:.3f}")
else:
    print("\nNot enough lock points to compute fractal dimension")

# Create visualization
fig = plt.figure(figsize=(15, 10))

# 3D scatter plot
ax1 = fig.add_subplot(2, 3, 1, projection='3d')
ax1.scatter(all_points[::10, 0], all_points[::10, 1], all_points[::10, 2], 
            c='lightgray', alpha=0.3, s=1, label='All points')
if len(lock_points) > 0:
    ax1.scatter(lock_points[:, 0], lock_points[:, 1], lock_points[:, 2], 
                c='red', s=20, label='Lock points')
ax1.scatter(singularities[:, 0], singularities[:, 1], singularities[:, 2], 
            c='blue', s=200, marker='*', label='Singularities')
ax1.set_title('Solution Space Distribution')
ax1.legend()

# 2D projections
for i, (proj_axes, title) in enumerate([
    ([0, 1], 'XY Projection'),
    ([0, 2], 'XZ Projection'),
    ([1, 2], 'YZ Projection')
]):
    ax = fig.add_subplot(2, 3, i+2)
    ax.scatter(all_points[::10, proj_axes[0]], all_points[::10, proj_axes[1]], 
               c='lightgray', alpha=0.3, s=1)
    if len(lock_points) > 0:
        ax.scatter(lock_points[:, proj_axes[0]], lock_points[:, proj_axes[1]], 
                   c='red', s=20)
    ax.scatter([s[proj_axes[0]] for s in singularities], 
               [s[proj_axes[1]] for s in singularities], 
               c='blue', s=200, marker='*')
    ax.set_title(title)
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)

# Density plot
if len(lock_points) > 10:
    ax4 = fig.add_subplot(2, 3, 5)
    xy_points = lock_points[:, :2]
    if len(xy_points) > 1:
        try:
            kde = gaussian_kde(xy_points.T)
            x = np.linspace(-1, 1, 100)
            y = np.linspace(-1, 1, 100)
            X, Y = np.meshgrid(x, y)
            positions = np.vstack([X.ravel(), Y.ravel()])
            Z = kde(positions).reshape(X.shape)
            
            contour = ax4.contourf(X, Y, Z, levels=20, cmap='hot')
            plt.colorbar(contour, ax=ax4)
            ax4.set_title('Lock Point Density (XY)')
        except:
            ax4.text(0.5, 0.5, 'Insufficient data for density plot', 
                     ha='center', va='center', transform=ax4.transAxes)
    ax4.set_xlim(-1, 1)
    ax4.set_ylim(-1, 1)

# Fractal analysis plot
if len(lock_points) > 10 and fractal_dim > 0:
    ax5 = fig.add_subplot(2, 3, 6)
    valid_indices = np.array(counts) > 0
    ax5.loglog(1/box_sizes[valid_indices], np.array(counts)[valid_indices], 'o-')
    ax5.set_xlabel('1/Box Size')
    ax5.set_ylabel('Box Count')
    ax5.set_title(f'Fractal Analysis (D = {fractal_dim:.3f})')
    ax5.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('fractal_solution_space_analysis.png', dpi=150)
print("\nVisualization saved as 'fractal_solution_space_analysis.png'")

# Analysis summary
print("\n" + "="*60)
print("FRACTAL ANALYSIS SUMMARY:")
print("="*60)
print(f"1. Lock point occurrence rate: {len(lock_points)/len(all_points)*100:.2f}%")
if len(lock_points) > 10 and fractal_dim > 0:
    print(f"2. Fractal dimension: {fractal_dim:.3f}")
    print(f"   - Random uniform: D ≈ 2.0")
    print(f"   - Line: D = 1.0")
    print(f"   - Cantor dust: D ≈ 0.63")
    print(f"   - Our distribution: D = {fractal_dim:.3f}")
    
    if fractal_dim < 1.8:
        print("\n   SIGNIFICANT: Distribution shows fractal structure!")
        print("   Lock points are NOT randomly distributed")
        print("   They follow a self-similar pattern")
else:
    print("2. Insufficient data for fractal analysis")

# Nearest neighbor analysis
if len(lock_points) > 10:
    nn_distances = []
    for i, point in enumerate(lock_points):
        distances = [np.linalg.norm(point - lock_points[j]) 
                    for j in range(len(lock_points)) if i != j]
        if distances:
            nn_distances.append(min(distances))
    
    mean_nn = np.mean(nn_distances)
    std_nn = np.std(nn_distances)
    
    print(f"\n3. Nearest neighbor analysis:")
    print(f"   Mean distance: {mean_nn:.4f}")
    print(f"   Std deviation: {std_nn:.4f}")
    print(f"   Clustering coefficient: {std_nn/mean_nn:.3f}")
    
    if std_nn/mean_nn < 0.5:
        print("   SIGNIFICANT: Points show clustering behavior!")