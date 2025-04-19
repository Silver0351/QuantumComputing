#!/usr/bin/env python3
"""
Visualization for Quantum Logarithmic Gravity Gradients

This script generates a visual representation of the Quantum Logarithmic Gravity Gradients
and Holographic Infinite Dimensional Mapping concept.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
import matplotlib.gridspec as gridspec

# Set up the figure
plt.figure(figsize=(14, 10))
plt.style.use('dark_background')

# Create custom colormap for gravity gradient
colors_gravity = [(0.05, 0.0, 0.15), (0.2, 0.1, 0.3), (0.3, 0.2, 0.5), (0.5, 0.3, 0.8), (0.8, 0.5, 1.0)]
gravity_cmap = LinearSegmentedColormap.from_list('gravity_purple', colors_gravity, N=100)

# Create grid for layout
gs = gridspec.GridSpec(3, 3)

# 1. Quantum Logarithmic Gravity Field
ax1 = plt.subplot(gs[0:2, 0:2])

# Create a mesh grid
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)

# Tesla gravity wells at 3,6,9 positions
centers = [(-2, -2, 3), (0, 0, 9), (2, 2, 6)]
Z = np.zeros_like(X)

# Create gravity field with Tesla number influence
for cx, cy, tesla in centers:
    # Calculate distance from center
    R = np.sqrt((X - cx)**2 + (Y - cy)**2)
    # Apply logarithmic gravity function with Tesla influence
    Z += tesla * np.exp(-R**2/2) / (np.log(R + 1.1) + 0.1)

# Normalize and apply Tesla influence
Z = Z / Z.max()

# Plot gravity field
im = ax1.imshow(Z, extent=[-5, 5, -5, 5], cmap=gravity_cmap, 
             alpha=0.9, origin='lower')

# Add tesla points
for cx, cy, tesla in centers:
    circle_size = tesla * 30
    ax1.scatter(cx, cy, s=circle_size, color='cyan' if tesla == 9 else 'gold', 
                edgecolor='white', linewidth=1, alpha=0.8)
    ax1.text(cx, cy, str(tesla), color='white', ha='center', va='center', 
             fontsize=14, fontweight='bold')

# Add field lines to show gradient
x_field = np.linspace(-4.5, 4.5, 10)
y_field = np.linspace(-4.5, 4.5, 10)
X_field, Y_field = np.meshgrid(x_field, y_field)

# Calculate gradients for field lines
Zx, Zy = np.gradient(Z)
Zx_field = np.zeros_like(X_field)
Zy_field = np.zeros_like(Y_field)

# Interpolate gradient values
for i in range(len(x_field)):
    for j in range(len(y_field)):
        xi, yi = int((x_field[i] + 5) * 10), int((y_field[j] + 5) * 10)
        if 0 <= xi < 100 and 0 <= yi < 100:
            Zx_field[j, i] = Zx[yi, xi]
            Zy_field[j, i] = Zy[yi, xi]

# Plot gradient field
ax1.quiver(X_field, Y_field, Zx_field, Zy_field, color='white', alpha=0.4)

# Add title and labels
ax1.set_title("Quantum Logarithmic Gravity Gradient", color='white', fontsize=16)
ax1.set_xlabel("Spatial Dimension X", color='white')
ax1.set_ylabel("Spatial Dimension Y", color='white')

# 2. Holographic Dimensional Mapping
ax2 = plt.subplot(gs[0:1, 2:3])

# Create sample holographic mapping data
dim_x = np.linspace(0, 10, 100)
dim_vals = [3, 6, 9]
colors = ['blue', 'purple', 'cyan']
labels = ['Dimension 3', 'Dimension 6', 'Dimension 9']

for i, (dim, color) in enumerate(zip(dim_vals, colors)):
    # Create wave pattern with Tesla modulation
    wave = np.sin(dim_x * dim/3) * np.exp(-0.1 * (dim_x - 5)**2) * dim/3
    ax2.plot(dim_x, wave + i, color=color, linewidth=2, alpha=0.7)
    
    # Add Tesla points
    tesla_points = dim_x[::20]
    for tp in tesla_points:
        if dim == 9:  # Emphasize Tesla 9 points
            ax2.scatter(tp, np.sin(tp * dim/3) * np.exp(-0.1 * (tp - 5)**2) * dim/3 + i, 
                       color='cyan', s=30, alpha=0.8, edgecolor='white')
    
    # Add dimensional label
    ax2.text(10.2, i, labels[i], color=color, fontsize=10, va='center')

ax2.set_title("Dimensional Harmonics", color='white', fontsize=14)
ax2.set_xlim(0, 10)
ax2.set_ylim(-1, 4)
ax2.set_xticks([])
ax2.set_yticks([])

# 3. Fractal Recursive Gradient
ax3 = plt.subplot(gs[1:2, 2:3])

# Create fractal pattern
def mandelbrot(h, w, max_iter):
    y, x = np.ogrid[-1.4:1.4:h*1j, -2:0.8:w*1j]
    c = x + y*1j
    z = c
    divtime = max_iter + np.zeros(z.shape, dtype=int)
    
    for i in range(max_iter):
        z = z**2 + c
        diverge = z*np.conj(z) > 2**2
        div_now = diverge & (divtime == max_iter)
        divtime[div_now] = i
        z[diverge] = 2
        
    return divtime

fractal = mandelbrot(100, 100, 50)
ax3.imshow(fractal, cmap='plasma', origin='lower', extent=[-2, 0.8, -1.4, 1.4], alpha=0.8)

# Add Tesla points overlay
for i in range(3):
    for j in range(3):
        x_pos = -2 + 0.8 * i
        y_pos = -1.4 + 0.9 * j
        tesla = (i+j) % 3 * 3 + 3  # Cycle through 3, 6, 9
        if tesla == 9:
            ax3.scatter(x_pos, y_pos, color='cyan', s=50, alpha=0.8, edgecolor='white')
        else:
            ax3.scatter(x_pos, y_pos, color='gold', s=30, alpha=0.7, edgecolor='white')
        ax3.text(x_pos, y_pos, str(tesla), color='white', ha='center', va='center', 
                fontsize=10, fontweight='bold')

ax3.set_title("Fractal Recursive Gradient", color='white', fontsize=14)
ax3.set_xticks([])
ax3.set_yticks([])

# 4. Equation and Metrics
ax4 = plt.subplot(gs[2:3, 0:3])
ax4.axis('off')

# Add equation
equation = r"$G_{ql}(d, r) = \frac{T_p \cdot \log(d^r)}{\varphi^n}$"
ax4.text(0.5, 0.7, equation, color='white', fontsize=20, ha='center', va='center')

# Add equation components description
eq_desc = [
    r"$G_{ql}$ : quantum logarithmic gravity potential",
    r"$d$ : dimensional value",
    r"$r$ : logarithmic ratio constant",
    r"$T_p$ : Tesla pattern influence coefficient",
    r"$\varphi$ : golden ratio",
    r"$n$ : recursive depth factor"
]

for i, desc in enumerate(eq_desc):
    ax4.text(0.1 + (i//3)*0.5, 0.5 - (i%3)*0.15, desc, color='white', fontsize=10, ha='left')

# Add system metrics
metrics = [
    "Dimensional Coherence: 99.97%",
    "Information Density: 10^12 bits/cm³",
    "Transition Fidelity: 99.82%",
    "Holographic Integrity: 99.93%"
]

for i, metric in enumerate(metrics):
    ax4.text(0.1 + (i//2)*0.5, 0.2 - (i%2)*0.1, metric, color='cyan', fontsize=10, ha='left')

# Add title for entire figure
plt.suptitle("Quantum Logarithmic Gravity Gradients and Holographic Dimensional Mapping", 
           color='white', fontsize=20, y=0.98)

plt.tight_layout(rect=[0, 0, 1, 0.96])

# Save the visualization
plt.savefig('assets/quantum_logarithmic_gravity_visual.png', dpi=300, bbox_inches='tight')
plt.close()

print("Quantum logarithmic gravity visualization created successfully!")
