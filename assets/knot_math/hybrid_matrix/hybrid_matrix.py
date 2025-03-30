"""
Generate a Shape Hybrid Matrix visualization for the quantum node architecture
showing Pierre Baudin's 162 Shape Hybrid Matrix
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import matplotlib.patches as patches

def create_hybrid_matrix_image():
    """Create and save the hybrid matrix image showing 162 possible combinations"""
    # Create figure with black background
    plt.figure(figsize=(12, 12), facecolor='black')
    ax = plt.subplot(111, facecolor='black')
    
    # Define grid dimensions
    rows, cols = 9, 18
    
    # Create custom colormap for the matrix cells
    colors = [(0.2, 0, 0.4), (0.4, 0, 0.8), (0, 0.4, 0.8), (0, 0.8, 0.8),
             (0, 0.8, 0.4), (0.4, 0.8, 0), (0.8, 0.8, 0), (0.8, 0.4, 0)]
    cmap = LinearSegmentedColormap.from_list("hybrid_cmap", colors, N=rows*cols)
    
    # Draw the main grid
    for i in range(rows):
        ratio_1 = i + 1  # First ratio (1 to 9)
        
        for j in range(cols):
            ratio_2 = j + 1  # Second ratio (1 to 18)
            
            # Calculate color index
            color_idx = i * cols + j
            
            # Create rectangle for this hybrid shape
            rect = patches.Rectangle(
                (j, i), 0.9, 0.9, 
                linewidth=1, 
                edgecolor='white', 
                facecolor=cmap(color_idx/(rows*cols)),
                alpha=0.8,
                zorder=2
            )
            ax.add_patch(rect)
            
            # Draw node circles for visual patterns
            num_nodes = min(ratio_1 + ratio_2, 12)  # Limit nodes to 12 per cell
            radius = 0.03
            
            for n in range(num_nodes):
                # Arrange nodes in a circular pattern within each cell
                theta = 2 * np.pi * n / num_nodes
                x = j + 0.45 + 0.3 * np.cos(theta)
                y = i + 0.45 + 0.3 * np.sin(theta)
                
                circle = plt.Circle(
                    (x, y), 
                    radius,
                    color='white', 
                    alpha=0.9, 
                    zorder=3
                )
                ax.add_patch(circle)
            
            # Add connecting lines between nodes
            for n1 in range(num_nodes):
                # Connect based on ratios - more complex patterns for higher ratios
                connections = max(1, min((ratio_1 * ratio_2) % 7, 5))
                
                for c in range(connections):
                    n2 = (n1 + ratio_1 + c) % num_nodes
                    
                    theta1 = 2 * np.pi * n1 / num_nodes
                    theta2 = 2 * np.pi * n2 / num_nodes
                    
                    x1 = j +.45 + 0.3 * np.cos(theta1)
                    y1 = i + .45 + 0.3 * np.sin(theta1)
                    x2 = j + .45 + 0.3 * np.cos(theta2)
                    y2 = i + .45 + 0.3 * np.sin(theta2)
                    
                    plt.plot([x1, x2], [y1, y2], 
                            color='white', 
                            alpha=0.5, 
                            linewidth=0.7,
                            zorder=2)
                    
            # Add ratio text
            plt.text(j + 0.45, i + 0.45, f"{ratio_1}:{ratio_2}", 
                    ha='center', va='center', 
                    color='black',
                    fontsize=7, 
                    fontweight='bold',
                    zorder=4)
    
    # Add title and labels
    plt.title("Pierre Baudin's 162 Shape Hybrid Matrix", color='white', fontsize=16, y=1.02)
    plt.text(cols/2, -0.5, "Ratio combinations create different knot patterns for quantum node distribution",
            ha='center', color='white', fontsize=12)
    
    plt.xlim(-0.5, cols+0.5)
    plt.ylim(-1, rows+0.5)
    
    # Hide axes
    plt.axis('off')
    
    # Save the figure
    plt.savefig("hybrid_matrix.png", dpi=300, bbox_inches='tight', facecolor='black')
    plt.close()
    
    print("Hybrid Matrix image created successfully!")

if __name__ == "__main__":
    create_hybrid_matrix_image()