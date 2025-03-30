"""
Generate Platonic Solids visualization for the quantum node architecture
"""
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import matplotlib.colors as mcolors

# Set colors
colors = {
    'tetrahedron': '#FF5733',  # Orange-red
    'cube': '#33A1FF',         # Light blue
    'octahedron': '#33FF57',   # Light green
    'dodecahedron': '#F033FF', # Magenta
    'icosahedron': '#FFFF33'   # Yellow
}

def plot_tetrahedron(ax, scale=1.0, pos=[0, 0, 0], color='#FF5733', alpha=0.6, edge_color='black'):
    """Plot a tetrahedron"""
    # Vertices of a tetrahedron
    v = np.array([
        [1, 0, -1/np.sqrt(2)],
        [-1, 0, -1/np.sqrt(2)],
        [0, 1, 1/np.sqrt(2)],
        [0, -1, 1/np.sqrt(2)]
    ])
    
    # Scale and position
    v = v * scale + np.array(pos)
    
    # Faces
    faces = [
        [v[0], v[1], v[2]],
        [v[0], v[1], v[3]],
        [v[0], v[2], v[3]],
        [v[1], v[2], v[3]]
    ]
    
    # Create poly collection
    poly = Poly3DCollection(faces, alpha=alpha, linewidths=1, edgecolor=edge_color)
    poly.set_facecolor(color)
    ax.add_collection3d(poly)
    
    # Plot vertices with labels
    for i, vertex in enumerate(v):
        ax.scatter(vertex[0], vertex[1], vertex[2], color='white', s=30)
        # Add vertex number
        ax.text(vertex[0], vertex[1], vertex[2], f"{i+1}", color='black', fontsize=8)

def plot_cube(ax, scale=1.0, pos=[4, 0, 0], color='#33A1FF', alpha=0.6, edge_color='black'):
    """Plot a cube"""
    # Vertices of a cube
    v = np.array([
        [1, 1, 1],
        [1, 1, -1],
        [1, -1, 1],
        [1, -1, -1],
        [-1, 1, 1],
        [-1, 1, -1],
        [-1, -1, 1],
        [-1, -1, -1]
    ])
    
    # Scale and position
    v = v * scale + np.array(pos)
    
    # Faces
    faces = [
        [v[0], v[1], v[3], v[2]],
        [v[4], v[5], v[7], v[6]],
        [v[0], v[1], v[5], v[4]],
        [v[2], v[3], v[7], v[6]],
        [v[0], v[2], v[6], v[4]],
        [v[1], v[3], v[7], v[5]]
    ]
    
    # Create poly collection
    poly = Poly3DCollection(faces, alpha=alpha, linewidths=1, edgecolor=edge_color)
    poly.set_facecolor(color)
    ax.add_collection3d(poly)
    
    # Plot vertices with labels
    for i, vertex in enumerate(v):
        ax.scatter(vertex[0], vertex[1], vertex[2], color='white', s=30)
        # Add vertex number
        ax.text(vertex[0], vertex[1], vertex[2], f"{i+1}", color='black', fontsize=8)

def plot_octahedron(ax, scale=1.0, pos=[8, 0, 0], color='#33FF57', alpha=0.6, edge_color='black'):
    """Plot an octahedron"""
    # Vertices of an octahedron
    v = np.array([
        [1, 0, 0],
        [-1, 0, 0],
        [0, 1, 0],
        [0, -1, 0],
        [0, 0, 1],
        [0, 0, -1]
    ])
    
    # Scale and position
    v = v * scale + np.array(pos)
    
    # Faces
    faces = [
        [v[0], v[2], v[4]],
        [v[0], v[3], v[4]],
        [v[1], v[2], v[4]],
        [v[1], v[3], v[4]],
        [v[0], v[2], v[5]],
        [v[0], v[3], v[5]],
        [v[1], v[2], v[5]],
        [v[1], v[3], v[5]]
    ]
    
    # Create poly collection
    poly = Poly3DCollection(faces, alpha=alpha, linewidths=1, edgecolor=edge_color)
    poly.set_facecolor(color)
    ax.add_collection3d(poly)
    
    # Plot vertices with labels
    for i, vertex in enumerate(v):
        ax.scatter(vertex[0], vertex[1], vertex[2], color='white', s=30)
        # Add vertex number
        ax.text(vertex[0], vertex[1], vertex[2], f"{i+1}", color='black', fontsize=8)

def plot_dodecahedron(ax, scale=1.0, pos=[0, 5, 0], color='#F033FF', alpha=0.6, edge_color='black'):
    """Plot a simplified dodecahedron (with fewer vertices for clarity)"""
    # Simplified dodecahedron - using fewer vertices for clarity
    phi = (1 + np.sqrt(5)) / 2
    v = np.array([
        [1, 1, 1],
        [1, 1, -1],
        [1, -1, 1],
        [1, -1, -1],
        [-1, 1, 1],
        [-1, 1, -1],
        [-1, -1, 1],
        [-1, -1, -1],
        [0, phi, 1/phi],
        [0, phi, -1/phi],
        [0, -phi, 1/phi],
        [0, -phi, -1/phi],
        [1/phi, 0, phi],
        [-1/phi, 0, phi],
        [1/phi, 0, -phi],
        [-1/phi, 0, -phi],
        [phi, 1/phi, 0],
        [phi, -1/phi, 0],
        [-phi, 1/phi, 0],
        [-phi, -1/phi, 0]
    ])
    
    # Scale and position
    v = v * scale + np.array(pos)
    
    # Simplified faces (pentagonal)
    faces = [
        [v[0], v[8], v[9], v[1], v[16]],
        [v[0], v[16], v[17], v[2], v[12]],
        [v[0], v[12], v[13], v[4], v[8]],
        [v[1], v[9], v[5], v[15], v[14]],
        [v[1], v[14], v[3], v[17], v[16]],
        [v[2], v[17], v[3], v[11], v[10]],
        [v[2], v[10], v[6], v[13], v[12]],
        [v[3], v[14], v[15], v[7], v[11]],
        [v[4], v[13], v[6], v[19], v[18]],
        [v[4], v[18], v[5], v[9], v[8]],
        [v[5], v[18], v[19], v[7], v[15]],
        [v[6], v[10], v[11], v[7], v[19]]
    ]
    
    # Create poly collection
    poly = Poly3DCollection(faces, alpha=alpha, linewidths=1, edgecolor=edge_color)
    poly.set_facecolor(color)
    ax.add_collection3d(poly)
    
    # Plot only a subset of vertices for clarity
    for i, vertex in enumerate(v[:8]):
        ax.scatter(vertex[0], vertex[1], vertex[2], color='white', s=30)
        # Add vertex number
        ax.text(vertex[0], vertex[1], vertex[2], f"{i+1}", color='black', fontsize=8)

def plot_icosahedron(ax, scale=1.0, pos=[8, 5, 0], color='#FFFF33', alpha=0.6, edge_color='black'):
    """Plot an icosahedron"""
    # Icosahedron vertices
    phi = (1 + np.sqrt(5)) / 2
    v = np.array([
        [0, 1, phi],
        [0, -1, phi],
        [0, 1, -phi],
        [0, -1, -phi],
        [1, phi, 0],
        [-1, phi, 0],
        [1, -phi, 0],
        [-1, -phi, 0],
        [phi, 0, 1],
        [phi, 0, -1],
        [-phi, 0, 1],
        [-phi, 0, -1]
    ])
    
    # Scale and position
    v = v * scale + np.array(pos)
    
    # Faces (triangles)
    faces = [
        [v[0], v[1], v[8]],
        [v[0], v[1], v[10]],
        [v[0], v[4], v[5]],
        [v[0], v[4], v[8]],
        [v[0], v[5], v[10]],
        [v[1], v[6], v[7]],
        [v[1], v[6], v[8]],
        [v[1], v[7], v[10]],
        [v[2], v[3], v[9]],
        [v[2], v[3], v[11]],
        [v[2], v[4], v[5]],
        [v[2], v[4], v[9]],
        [v[2], v[5], v[11]],
        [v[3], v[6], v[7]],
        [v[3], v[6], v[9]],
        [v[3], v[7], v[11]],
        [v[4], v[8], v[9]],
        [v[5], v[10], v[11]],
        [v[6], v[8], v[9]],
        [v[7], v[10], v[11]]
    ]
    
    # Create poly collection
    poly = Poly3DCollection(faces, alpha=alpha, linewidths=1, edgecolor=edge_color)
    poly.set_facecolor(color)
    ax.add_collection3d(poly)
    
    # Plot vertices with labels for the first 12 notes (chromatic scale)
    note_names = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B']
    for i, vertex in enumerate(v):
        ax.scatter(vertex[0], vertex[1], vertex[2], color='white', s=30)
        # Add note name for the icosahedron (12 vertices = 12 tones)
        ax.text(vertex[0], vertex[1], vertex[2], note_names[i], color='black', fontsize=8)

def create_platonic_solids_image():
    """Create and save image of Platonic solids for the quantum node architecture"""
    # Create figure with black background
    fig = plt.figure(figsize=(12, 8), facecolor='black')
    fig.patch.set_facecolor('black')
    ax = fig.add_subplot(111, projection='3d')
    ax.set_facecolor('black')
    
    # Remove axis
    ax.set_axis_off()
    
    # Plot the platonic solids
    plot_tetrahedron(ax, scale=1.0, pos=[0, 0, 0], color=colors['tetrahedron'])
    plot_cube(ax, scale=0.8, pos=[4, 0, 0], color=colors['cube'])
    plot_octahedron(ax, scale=1.0, pos=[8, 0, 0], color=colors['octahedron'])
    plot_dodecahedron(ax, scale=0.7, pos=[0, 5, 0], color=colors['dodecahedron'])
    plot_icosahedron(ax, scale=0.7, pos=[8, 5, 0], color=colors['icosahedron'])
    
    # Set equal aspect ratio
    ax.set_box_aspect([1, 1, 1])
    
    # Set view angle
    ax.view_init(elev=30, azim=45)
    
    # Add title and annotations
    ax.text2D(0.5, 0.95, "Platonic Solids in Quantum Node Architecture", transform=ax.transAxes,
             color='white', fontsize=14, ha='center')
    
    # Add labels for each solid
    ax.text2D(0.15, 0.2, "Tetrahedron\n(4 vertices)", transform=ax.transAxes,
             color=colors['tetrahedron'], fontsize=10, ha='center')
    ax.text2D(0.38, 0.2, "Cube\n(8 vertices)", transform=ax.transAxes,
             color=colors['cube'], fontsize=10, ha='center')
    ax.text2D(0.62, 0.2, "Octahedron\n(6 vertices)", transform=ax.transAxes,
             color=colors['octahedron'], fontsize=10, ha='center')
    ax.text2D(0.15, 0.8, "Dodecahedron\n(20 vertices)", transform=ax.transAxes,
             color=colors['dodecahedron'], fontsize=10, ha='center')
    ax.text2D(0.62, 0.8, "Icosahedron\n(12 vertices)", transform=ax.transAxes,
             color=colors['icosahedron'], fontsize=10, ha='center')
    
    # Add quantum music mapping explanation
    ax.text2D(0.38, 0.5, "Quantum Harmonic Mapping", transform=ax.transAxes,
             color='white', fontsize=12, ha='center')
    
    ax.text2D(0.38, 0.45, "Tetrahedron: Perfect fourths/fifths", transform=ax.transAxes,
             color='white', fontsize=8, ha='center')
    ax.text2D(0.38, 0.42, "Cube: Whole tone scale", transform=ax.transAxes,
             color='white', fontsize=8, ha='center')
    ax.text2D(0.38, 0.39, "Octahedron: Tritone relationships", transform=ax.transAxes,
             color='white', fontsize=8, ha='center')
    ax.text2D(0.38, 0.36, "Dodecahedron: Chromatic extensions", transform=ax.transAxes,
             color='white', fontsize=8, ha='center')
    ax.text2D(0.38, 0.33, "Icosahedron: Complete chromatic scale", transform=ax.transAxes,
             color='white', fontsize=8, ha='center')
    
    # Save the figure with transparent background
    plt.savefig("platonic_solids.png", facecolor='black', dpi=300, bbox_inches='tight')
    plt.close(fig)
    
    print("Platonic solids image created successfully!")

if __name__ == "__main__":
    create_platonic_solids_image()