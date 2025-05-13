"""
Create an icon for the benchmark suite executable
"""

import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patheffects as path_effects
from PIL import Image
import io
import os

def create_icon():
    """Create a simple icon for the benchmark suite"""
    # Create a figure with transparent background
    fig, ax = plt.subplots(figsize=(5, 5))
    fig.patch.set_alpha(0)
    ax.set_aspect('equal')
    
    # Remove axis
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.axis('off')
    
    # Create a quantum-like circular pattern
    theta = np.linspace(0, 2*np.pi, 100)
    
    # Create three nested circles with Tesla numbers (3,6,9)
    for r, color, lw in zip([0.5, 0.7, 0.9], ['#3498db', '#9b59b6', '#e74c3c'], [5, 4, 3]):
        x = r * np.cos(theta)
        y = r * np.sin(theta)
        ax.plot(x, y, color=color, lw=lw, alpha=0.8)
    
    # Add some quantum-like particles
    for i in range(9):
        angle = i * 2*np.pi / 9
        r = 0.6
        x = r * np.cos(angle)
        y = r * np.sin(angle)
        ax.scatter(x, y, s=100, color='#f1c40f', edgecolor='white', linewidth=1, alpha=0.9)
    
    # Add center circle
    ax.scatter(0, 0, s=300, color='#2ecc71', edgecolor='white', linewidth=2, alpha=0.9)
    
    # Add text for benchmark suite
    text = ax.text(0, 0, "QF", 
                 fontsize=24, fontweight='bold', 
                 ha='center', va='center', color='white')
    
    # Add shadow effect to make text more visible
    text.set_path_effects([path_effects.withStroke(linewidth=3, foreground='black')])
    
    # Save as PNG with transparency
    plt.tight_layout()
    
    # First save as PNG
    png_file = "quantum_framework_icon.png"
    plt.savefig(png_file, format='png', dpi=300, transparent=True)
    
    # Convert PNG to ICO format
    img = Image.open(png_file)
    img = img.resize((256, 256))
    
    # Create directory structure if it doesn't exist
    if not os.path.exists("assets"):
        os.makedirs("assets")
    
    # Save as ICO
    ico_file = "favicon.ico"
    img.save(ico_file, format='ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    
    plt.close(fig)
    
    print(f"Icon created successfully: {ico_file}")
    return ico_file

if __name__ == "__main__":
    create_icon()