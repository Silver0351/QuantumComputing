import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import os
from matplotlib import cm

# Create directory if it doesn't exist
os.makedirs("assets", exist_ok=True)

# Generate a 3D visualization of the phase-polar tensor
# Generate data for the 3D visualization
theta = np.linspace(0, 2*np.pi, 100)
phi = np.linspace(0, np.pi, 50)
theta_grid, phi_grid = np.meshgrid(theta, phi)

# Compute the base sphere
r = 1
x = r * np.sin(phi_grid) * np.cos(theta_grid)
y = r * np.sin(phi_grid) * np.sin(theta_grid)
z = r * np.cos(phi_grid)

# Apply phase shift and polarization
phase_shift = np.pi/9  # Tesla node value
polarization = 40  # Degrees
coherence_factor = 1.0

# Apply phase shift and polarization factors
phase_factor = 0.2 * np.sin(9 * (theta_grid + phase_shift))
polar_factor = 0.2 * np.sin(polarization * np.pi/180 + phi_grid)

# Modulate the radius with our phase and polarization factors
r_modulated = r + coherence_factor * (phase_factor + polar_factor)

x_mod = r_modulated * np.sin(phi_grid) * np.cos(theta_grid)
y_mod = r_modulated * np.sin(phi_grid) * np.sin(theta_grid)
z_mod = r_modulated * np.cos(phi_grid)

# Create figure and 3D axis
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# Plot the modulated sphere
surf = ax.plot_surface(x_mod, y_mod, z_mod, cmap=cm.viridis, 
                      linewidth=0, antialiased=True, alpha=0.8)

# Plot reference sphere (transparent)
ax.plot_surface(x, y, z, color='gray', linewidth=0, antialiased=True, alpha=0.2)

# Set axis labels and title
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Phase-Polar Tensor Visualization with Coherence Levels')

# Add a color bar to show coherence levels
fig.colorbar(surf, ax=ax, shrink=0.5, aspect=5)

# Save the figure
plt.tight_layout()
plt.savefig("assets/phase_polar_tensor_visualization.png", dpi=300, bbox_inches='tight')
print("Image saved to assets/phase_polar_tensor_visualization.png")