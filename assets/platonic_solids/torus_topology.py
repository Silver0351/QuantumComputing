"""
Generate Torus Topology visualization for the quantum node architecture
"""
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.colors as mcolors

def create_torus_topology_image():
    """Create and save torus topology visualization for quantum harmonic systems"""
    # Create figure with black background
    fig = plt.figure(figsize=(10, 8), facecolor='black')
    fig.patch.set_facecolor('black')
    ax = fig.add_subplot(111, projection='3d')
    ax.set_facecolor('black')
    
    # Remove axis
    ax.set_axis_off()
    
    # Parameters for the torus
    R = 3  # Major radius (chromatic scale)
    r = 1  # Minor radius (energy levels)
    n_major = 12  # Number of points around major circle (12 tones)
    n_minor = 8   # Number of points around minor circle (energy levels)
    
    # Generate the torus points
    u = np.linspace(0, 2*np.pi, 100)
    v = np.linspace(0, 2*np.pi, 20)
    u_grid, v_grid = np.meshgrid(u, v)
    
    # Calculate torus coordinates
    x = (R + r * np.cos(v_grid)) * np.cos(u_grid)
    y = (R + r * np.cos(v_grid)) * np.sin(u_grid)
    z = r * np.sin(v_grid)
    
    # Create a colormap for the torus surface
    # Use a custom colormap that transitions between musical colors
    cmap = plt.cm.viridis
    
    # Plot the torus surface
    surface = ax.plot_surface(x, y, z, cmap=cmap, alpha=0.8, 
                             linewidth=0.25, edgecolor='white',
                             antialiased=True)
    
    # Add chromatic note markers around the torus
    notes = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B']
    theta = np.linspace(0, 2*np.pi, n_major, endpoint=False)
    
    # Calculate positions for notes on the outer circle
    note_x = (R + r) * np.cos(theta)
    note_y = (R + r) * np.sin(theta)
    note_z = np.zeros_like(theta)
    
    # Plot note markers
    for i in range(n_major):
        ax.scatter(note_x[i], note_y[i], note_z[i], color='white', s=60, edgecolor='black')
        ax.text(note_x[i]*1.05, note_y[i]*1.05, note_z[i], notes[i], color='white', fontsize=10)
    
    # Add energy level markers
    energy_levels = ["E₀", "E₁", "E₂", "E₃"]
    r_values = [r * 0.25, r * 0.5, r * 0.75, r]
    
    # Plot energy level rings
    for level_idx, r_val in enumerate(r_values):
        ring_x = (R + r_val) * np.cos(np.linspace(0, 2*np.pi, 100))
        ring_y = (R + r_val) * np.sin(np.linspace(0, 2*np.pi, 100))
        ring_z = np.zeros(100)
        ax.plot(ring_x, ring_y, ring_z, color='cyan', alpha=0.5, linewidth=1)
        
        # Add energy level label
        angle = np.pi/4
        ax.text((R + r_val) * np.cos(angle), (R + r_val) * np.sin(angle), 0, 
                energy_levels[level_idx], color='cyan', fontsize=8)
    
    # Add flow paths representing quantum information flow
    # These paths spiral around the torus surface
    for start_angle in np.linspace(0, 2*np.pi, 4, endpoint=False):
        # Parameters for the spiral
        n_points = 200
        cycles = 3
        u_spiral = np.linspace(start_angle, start_angle + 2*np.pi * cycles, n_points)
        v_spiral = np.linspace(0, 2*np.pi * 2, n_points)
        
        # Slightly randomize the path to simulate quantum flow
        v_spiral += 0.2 * np.sin(3 * u_spiral) + 0.1 * np.cos(5 * u_spiral)
        
        # Calculate coordinates
        x_spiral = (R + r * np.cos(v_spiral)) * np.cos(u_spiral)
        y_spiral = (R + r * np.cos(v_spiral)) * np.sin(u_spiral)
        z_spiral = r * np.sin(v_spiral)
        
        # Plot the spiral path
        color = plt.cm.rainbow(start_angle / (2*np.pi))
        ax.plot(x_spiral, y_spiral, z_spiral, color=color, linewidth=2, alpha=0.8)
    
    # Add quantum nodes distributed across the torus
    # These represent the quantum information processing nodes
    for i in range(24):
        u_node = np.random.uniform(0, 2*np.pi)
        v_node = np.random.uniform(0, 2*np.pi)
        
        x_node = (R + r * np.cos(v_node)) * np.cos(u_node)
        y_node = (R + r * np.cos(v_node)) * np.sin(u_node)
        z_node = r * np.sin(v_node)
        
        # Color based on position to represent different quantum states
        node_color = plt.cm.viridis(v_node / (2*np.pi))
        ax.scatter(x_node, y_node, z_node, color=node_color, s=50, alpha=0.8, edgecolor='white')
    
    # Add Klein bottle extension hint (connection between opposite sides)
    # This is just a representation since a true Klein bottle is 4D
    for i in range(4):
        angle = i * np.pi/2
        
        # Draw a line connecting "opposite" sides
        x_line = [R * np.cos(angle), -R * np.cos(angle)]
        y_line = [R * np.sin(angle), -R * np.sin(angle)]
        z_line = [0, 0]
        
        ax.plot(x_line, y_line, z_line, 'white', alpha=0.3, linestyle='--')
    
    # Set view angle
    ax.view_init(elev=30, azim=45)
    
    # Add title and annotations
    ax.text2D(0.5, 0.95, "Torus Topology in Quantum Harmonic Systems", transform=ax.transAxes,
              color='white', fontsize=14, ha='center')
    
    # Add explanatory text
    ax.text2D(0.02, 0.02, "Major circle: 12 chromatic tones", transform=ax.transAxes,
              color='white', fontsize=8, ha='left')
    ax.text2D(0.02, 0.06, "Minor circle: Energy levels", transform=ax.transAxes,
              color='white', fontsize=8, ha='left')
    ax.text2D(0.02, 0.10, "Colored paths: Quantum information flow", transform=ax.transAxes,
              color='white', fontsize=8, ha='left')
    ax.text2D(0.02, 0.14, "Dotted lines: Klein bottle connections", transform=ax.transAxes,
              color='white', fontsize=8, ha='left')
    ax.text2D(0.02, 0.18, "Nodes: Quantum processing points", transform=ax.transAxes,
              color='white', fontsize=8, ha='left')
    
    # Set equal aspect ratio
    ax.set_box_aspect([1, 1, 1])
    
    # Save the figure with black background
    plt.savefig("torus_topology.png", facecolor='black', dpi=300, bbox_inches='tight')
    plt.close(fig)
    
    print("Torus topology image created successfully!")

if __name__ == "__main__":
    create_torus_topology_image()