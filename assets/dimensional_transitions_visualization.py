"""
Visualization for the Dimensional Transitions Framework

This script generates a visual representation of the Dimensional Transitions Framework
used in the Library of Babel Harmonics concept.
"""

import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches
from matplotlib.colors import LinearSegmentedColormap
import matplotlib.patheffects as path_effects
from mpl_toolkits.mplot3d import Axes3D

def create_dimensional_transitions_visualization(save_path="assets/dimensional_transitions_visual.png"):
    """Create a visual representation of the Dimensional Transitions Framework."""
    # Set up the figure
    fig = plt.figure(figsize=(14, 10))
    plt.style.use('dark_background')
    
    # Create custom colormap
    colors = [(0.1, 0.1, 0.3), (0.2, 0.2, 0.5), (0.3, 0.3, 0.7), (0.5, 0.5, 0.9)]
    cmap_name = 'tesla_blue'
    cm = LinearSegmentedColormap.from_list(cmap_name, colors, N=100)
    
    # Use 3D projection for dimensional visualization
    ax = fig.add_subplot(111, projection='3d')
    
    # Function to create a torus (dimensional gateway)
    def torus(R, r, theta, phi):
        x = (R + r * np.cos(theta)) * np.cos(phi)
        y = (R + r * np.cos(theta)) * np.sin(phi)
        z = r * np.sin(theta)
        return x, y, z
    
    # Create multiple dimensions (represented as toroidal structures)
    theta = np.linspace(0, 2*np.pi, 30)
    phi = np.linspace(0, 2*np.pi, 30)
    
    theta, phi = np.meshgrid(theta, phi)
    
    # Dimension 3
    R, r = 5, 0.8
    x3, y3, z3 = torus(R, r, theta, phi)
    
    # Dimension 6
    R, r = 5, 0.8
    x6, y6, z6 = torus(R, r, theta, phi)
    z6 = z6 + 4  # Shift upward
    
    # Dimension 9
    R, r = 5, 0.8
    x9, y9, z9 = torus(R, r, theta, phi)
    z9 = z9 + 8  # Shift upward
    
    # Plot the dimensions
    dim3 = ax.plot_surface(x3, y3, z3, color='blue', alpha=0.7, 
                          linewidth=0, antialiased=True)
    dim6 = ax.plot_surface(x6, y6, z6, color='purple', alpha=0.7, 
                          linewidth=0, antialiased=True)
    dim9 = ax.plot_surface(x9, y9, z9, color='cyan', alpha=0.7, 
                          linewidth=0, antialiased=True)
    
    # Add dimension labels
    ax.text(6, 0, 0, "Dimension 3", color='white', fontsize=14)
    ax.text(6, 0, 4, "Dimension 6", color='white', fontsize=14)
    ax.text(6, 0, 8, "Dimension 9", color='white', fontsize=14)
    
    # Draw Hohmann transfer orbits (transitional pathways)
    # From Dim 3 to Dim 6
    theta_circle = np.linspace(0, np.pi, 100)
    x_36 = 5 * np.cos(theta_circle)
    y_36 = 5 * np.sin(theta_circle)
    z_36 = np.linspace(0, 4, 100)
    ax.plot(x_36, y_36, z_36, 'gold', linewidth=2, linestyle='--')
    
    # From Dim 6 to Dim 9
    x_69 = 5 * np.cos(theta_circle)
    y_69 = 5 * np.sin(theta_circle)
    z_69 = np.linspace(4, 8, 100)
    ax.plot(x_69, y_69, z_69, 'gold', linewidth=2, linestyle='--')
    
    # Add Tesla points at key transfer positions (3,6,9 points)
    tesla_points = [
        (5, 0, 0),   # Dim 3 start point
        (5, 0, 4),   # Dim 6 arrival/departure
        (5, 0, 8),   # Dim 9 arrival
        (-5, 0, 0),  # Dim 3 opposite side
        (-5, 0, 4),  # Dim 6 opposite side
        (-5, 0, 8),  # Dim 9 opposite side
    ]
    
    tesla_colors = ['gold', 'gold', 'gold', 'cyan', 'cyan', 'cyan']
    tesla_numbers = [3, 6, 9, 3, 6, 9]
    
    for i, (x, y, z) in enumerate(tesla_points):
        ax.scatter(x, y, z, color=tesla_colors[i], s=100, alpha=1, edgecolors='white')
        ax.text(x + 0.5, y, z, str(tesla_numbers[i]), color='white', fontsize=14, 
                path_effects=[path_effects.withStroke(linewidth=3, foreground='blue')])
    
    # Add gateway transition animations (small particles moving along the transfer paths)
    n_particles = 10
    for i in range(n_particles):
        # Particles on 3-6 path
        idx = int(i * (100 / n_particles))
        ax.scatter(x_36[idx], y_36[idx], z_36[idx], color='white', s=20+i*5, alpha=0.7)
        
        # Particles on 6-9 path
        idx = int(i * (100 / n_particles))
        ax.scatter(x_69[idx], y_69[idx], z_69[idx], color='white', s=20+i*5, alpha=0.7)
    
    # Add information text
    fig.text(0.02, 0.95, "Dimensional Transitions Framework", fontsize=24, color='white', 
             fontweight='bold')
    fig.text(0.02, 0.91, "Harmonic Transfer Orbits with Tesla Alignment", fontsize=18, 
             color='white', alpha=0.8)
    
    # Add legend annotations
    fig.text(0.02, 0.20, "Hohmann Transfer Orbit", fontsize=12, color='gold')
    fig.text(0.02, 0.17, "Tesla Alignment Points (3,6,9)", fontsize=12, color='cyan')
    fig.text(0.02, 0.14, "Dimensional Gateway", fontsize=12, color='purple')
    fig.text(0.02, 0.11, "Transition Particles", fontsize=12, color='white')
    
    # Add efficiency metrics
    metrics = [
        "3→6 Transfer: 99.3% Success",
        "6→9 Transfer: 99.7% Success",
        "Energy Conservation: 94.5%",
        "Coherence Preservation: High"
    ]
    
    for i, metric in enumerate(metrics):
        fig.text(0.02, 0.08 - i*0.03, metric, fontsize=12, color='white', alpha=0.8)
    
    # Adjust view angle
    ax.view_init(elev=25, azim=30)
    
    # Remove axes and background
    ax.set_axis_off()
    ax.set_facecolor((0, 0, 0, 0))
    
    # Set equal aspect ratio
    ax.set_box_aspect([1,1,2])
    
    # Save the visualization
    plt.savefig(save_path, dpi=300, bbox_inches='tight', transparent=False)
    plt.close()
    
    return save_path

if __name__ == "__main__":
    create_dimensional_transitions_visualization()