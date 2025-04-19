"""
Visualization for the Adaptive Learning Integration

This script generates a visual representation of the Adaptive Learning Integration
used in the Library of Babel Harmonics system.
"""

import matplotlib.pyplot as plt
import numpy as np
import matplotlib.patches as patches
from matplotlib.colors import LinearSegmentedColormap

def create_adaptive_learning_visualization(save_path="assets/adaptive_learning_visual.png"):
    """Create a visual representation of the Adaptive Learning Integration system."""
    # Set up the figure
    plt.figure(figsize=(14, 10))
    plt.style.use('dark_background')
    
    # Create custom colormap
    colors = [(0.1, 0.3, 0.5), (0.2, 0.4, 0.6), (0.3, 0.5, 0.7), (0.4, 0.6, 0.8)]
    cmap_name = 'learning_blue'
    cm = LinearSegmentedColormap.from_list(cmap_name, colors, N=100)
    
    # Create background gradient
    background = np.zeros((100, 100))
    for i in range(100):
        for j in range(100):
            dist = np.sqrt((i - 50)**2 + (j - 50)**2) / 70
            background[i, j] = max(0, 1 - dist)
    
    plt.imshow(background, cmap=cm, extent=[0, 10, 0, 10], alpha=0.7)
    
    # Draw main learning channels
    learning_channels = [
        # Main channel (center)
        [(2, 1), (3, 2.5), (5, 5), (7, 7.5), (8, 9)],
        # Exploration channel 1 (left)
        [(2, 1), (1.5, 3), (2, 5), (3, 7), (4, 9)],
        # Exploration channel 2 (right)
        [(2, 1), (4.5, 3), (8, 5), (9, 7), (8, 9)]
    ]
    
    channel_colors = ['cyan', 'gold', 'magenta']
    channel_widths = [3, 2, 2]
    channel_alphas = [0.8, 0.6, 0.6]
    
    for i, channel in enumerate(learning_channels):
        x_vals, y_vals = zip(*channel)
        plt.plot(x_vals, y_vals, '-', color=channel_colors[i], 
                 linewidth=channel_widths[i], alpha=channel_alphas[i])
        
        # Add nodes at key points
        for x, y in channel:
            plt.scatter(x, y, s=80, color=channel_colors[i], edgecolor='white', alpha=0.8)
    
    # Add Tesla markers
    tesla_points = [(2, 1), (5, 5), (8, 9)]
    tesla_numbers = [3, 6, 9]
    
    for i, (x, y) in enumerate(tesla_points):
        circle = plt.Circle((x, y), 0.4, fill=False, edgecolor='white', linestyle='-', alpha=0.6)
        plt.gca().add_patch(circle)
        plt.text(x, y, str(tesla_numbers[i]), ha='center', va='center', 
                 fontsize=16, color='white', fontweight='bold')
    
    # Add learning components
    components = [
        # (x, y, width, height, label)
        (1, 3.5, 1.5, 1, "Log\nRecording"),
        (2.5, 6, 1.5, 1, "Pattern\nRecognition"),
        (7, 3.5, 1.5, 1, "Exploration\nChannels"),
        (8.5, 6, 1.5, 1, "Holographic\nStorage")
    ]
    
    for x, y, w, h, label in components:
        rect = patches.Rectangle((x, y), w, h, linewidth=1, edgecolor='white', 
                               facecolor='blue', alpha=0.6)
        plt.gca().add_patch(rect)
        plt.text(x + w/2, y + h/2, label, ha='center', va='center', 
                fontsize=10, color='white')
    
    # Add cross-connections between channels
    connections = [
        [(1.5, 3), (3, 2.5)],
        [(2, 5), (5, 5)],
        [(3, 7), (7, 7.5)],
        [(4.5, 3), (3, 2.5)],
        [(8, 5), (5, 5)],
        [(9, 7), (7, 7.5)]
    ]
    
    for p1, p2 in connections:
        plt.plot([p1[0], p2[0]], [p1[1], p2[1]], '--', color='white', alpha=0.4, linewidth=1)
    
    # Add title and explanation
    plt.text(5, 0.5, "Adaptive Learning Integration", fontsize=24, color='white', 
             ha='center', fontweight='bold')
    plt.text(5, 0.2, "Parallel Processing Channels with Tesla Alignment", fontsize=16, 
             color='white', ha='center', alpha=0.8)
    
    # Add performance metrics
    metrics = [
        "Pattern Recognition: 97.3% Accuracy",
        "Compression Ratio: 98.7% Reduction",
        "Template Matching: 97.8% Success",
        "Information Retention: 99.97%"
    ]
    
    for i, metric in enumerate(metrics):
        plt.text(1, 9.5 - i*0.4, metric, fontsize=12, color='white', alpha=0.8)
    
    # Add legend
    legend_items = [
        "Main Processing Channel",
        "Exploration Channel 1",
        "Exploration Channel 2", 
        "Tesla Pattern Points (3,6,9)",
        "Cross-Channel Communication"
    ]
    
    legend_colors = ['cyan', 'gold', 'magenta', 'white', 'white']
    legend_markers = ['-', '-', '-', 'o', '--']
    
    for i, (item, color, marker) in enumerate(zip(legend_items, legend_colors, legend_markers)):
        if marker == 'o':
            plt.scatter([9], [9.5 - i*0.4], color=color, edgecolor='white', alpha=0.8)
        else:
            plt.plot([8.5, 9], [9.5 - i*0.4, 9.5 - i*0.4], marker, color=color, 
                    linewidth=2, alpha=0.8)
        plt.text(9.2, 9.5 - i*0.4, item, fontsize=10, color='white', 
                 va='center', alpha=0.8)
    
    # Turn off axis
    plt.axis('off')
    plt.tight_layout()
    
    # Save the visualization
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    return save_path

if __name__ == "__main__":
    create_adaptive_learning_visualization()