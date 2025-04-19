"""
Visualization for the Binary/Morse Hashing Method

This script generates a visual representation of the Binary/Morse Hashing Method
used in the Library of Babel Harmonics concept.
"""

import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches
from matplotlib.colors import LinearSegmentedColormap
import matplotlib.patheffects as path_effects

def create_binary_morse_hash_visualization(save_path="assets/binary_morse_hash_visual.png"):
    """Create a visual representation of the Binary/Morse Hashing process."""
    # Set up the figure
    plt.figure(figsize=(14, 10))
    plt.style.use('dark_background')
    
    # Create custom colormap
    colors = [(0.1, 0.1, 0.3), (0.2, 0.2, 0.5), (0.3, 0.3, 0.7), (0.5, 0.5, 0.9)]
    cmap_name = 'tesla_blue'
    cm = LinearSegmentedColormap.from_list(cmap_name, colors, N=100)
    
    # Background gradient
    background = np.zeros((100, 100))
    for i in range(100):
        for j in range(100):
            # Create a radial gradient
            dist = np.sqrt((i - 50)**2 + (j - 50)**2) / 50
            background[i, j] = max(0, 1 - dist)
    
    plt.imshow(background, cmap=cm, extent=[-1, 11, -1, 11], alpha=0.7)
    
    # Draw the binary pattern as a series of blocks
    binary_pattern = "10011010010110"
    morse_pattern = ".-.. .. -... .-. .- .-. -.--"
    
    # Binary visualization (top)
    for i, bit in enumerate(binary_pattern):
        color = 'gold' if bit == '1' else 'darkblue'
        rect = patches.Rectangle((i*0.7, 8), 0.6, 0.6, linewidth=1, 
                                 edgecolor='white', facecolor=color, alpha=0.8)
        plt.gca().add_patch(rect)
    
    # Morse visualization (middle)
    morse_x = 0
    for i, symbol in enumerate(morse_pattern):
        if symbol == '.':
            rect = patches.Rectangle((morse_x, 6), 0.3, 0.3, linewidth=1, 
                                     edgecolor='white', facecolor='gold', alpha=0.8)
            plt.gca().add_patch(rect)
            morse_x += 0.5
        elif symbol == '-':
            rect = patches.Rectangle((morse_x, 6), 0.9, 0.3, linewidth=1, 
                                     edgecolor='white', facecolor='gold', alpha=0.8)
            plt.gca().add_patch(rect)
            morse_x += 1.1
        elif symbol == ' ':
            morse_x += 0.5
    
    # Tesla number pattern (bottom)
    tesla_numbers = [3, 6, 9, 3, 6, 9]
    for i, num in enumerate(tesla_numbers):
        circle = plt.Circle((i*1.8 + 1, 3), 0.7, color='none', 
                            edgecolor='cyan' if num == 9 else 'gold', 
                            linewidth=2, alpha=0.9)
        plt.gca().add_patch(circle)
        
        # Add number
        txt = plt.text(i*1.8 + 1, 3, str(num), ha='center', va='center', 
                       fontsize=20, color='white', fontweight='bold')
        txt.set_path_effects([path_effects.withStroke(linewidth=3, foreground='blue')])
    
    # Draw transformation arrows
    plt.arrow(5, 7.5, 0, -0.8, head_width=0.3, head_length=0.3, 
              fc='white', ec='white', alpha=0.7)
    plt.arrow(5, 5.5, 0, -1.5, head_width=0.3, head_length=0.3, 
              fc='white', ec='white', alpha=0.7)
    
    # Add vortex cache tiers on the right
    cache_tiers = ["Tier 1: Tesla Ratio Filter", 
                   "Tier 2: Binary Group Matching",
                   "Tier 3: Pattern Similarity",
                   "Tier 4: Full Content Evaluation"]
    
    for i, tier in enumerate(cache_tiers):
        rect = patches.Rectangle((9, 7.5-i*1.5), 1.8, 1, linewidth=1, 
                                 edgecolor='white', facecolor='navy', alpha=0.7)
        plt.gca().add_patch(rect)
        plt.text(10, 7.5-i*1.5+0.5, f"T{i+1}", ha='center', va='center', 
                 fontsize=16, color='white')
    
    # Draw connection lines to tiers
    for i in range(4):
        plt.plot([7.5, 9], [3 + i*0.5, 7.5-i*1.5+0.5], 'white', alpha=0.4, linestyle='--')
    
    # Labels
    plt.text(3.5, 9, "Binary Representation", fontsize=14, color='white', ha='center')
    plt.text(5, 6.8, "Morse Pattern", fontsize=14, color='white', ha='center')
    plt.text(4, 4, "Tesla Alignment", fontsize=14, color='white', ha='center')
    plt.text(10, 9, "Cache Tiers", fontsize=14, color='white', ha='center')
    
    # Title
    plt.text(5, 10, "Binary/Morse Hashing Method", fontsize=24, color='white', 
             ha='center', fontweight='bold')
    plt.text(5, 9.5, "Library of Babel Harmonics", fontsize=18, color='white', 
             ha='center', fontweight='bold', alpha=0.8)
    
    # Add harmonic connections
    circle1 = plt.Circle((1, 1), 4, fill=False, edgecolor='white', linestyle='--', alpha=0.2)
    circle2 = plt.Circle((9, 1), 4, fill=False, edgecolor='white', linestyle='--', alpha=0.2)
    plt.gca().add_patch(circle1)
    plt.gca().add_patch(circle2)
    
    # Turn off axis
    plt.axis('off')
    plt.tight_layout()
    
    # Save the visualization
    plt.savefig(save_path, dpi=300, bbox_inches='tight', transparent=False)
    plt.close()
    
    return save_path

if __name__ == "__main__":
    create_binary_morse_hash_visualization()