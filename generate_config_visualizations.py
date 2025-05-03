"""
Generate simple visualizations for the three main configurations.
"""

import numpy as np
import matplotlib.pyplot as plt
import os

# Create output directory
os.makedirs("capacitor_metrics/visualizations", exist_ok=True)

def calculate_digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return calculate_digital_root(n) in [3, 6, 9]

# Define the configurations
configurations = {
    "1511/352/775/2681": [1511, 352, 775, 2681],  # Optimized (8/1/1/8)
    "1511/322/745/2681": [1511, 322, 745, 2681],  # Original (8/7/7/8)
    "1511/352/775/2681/1511/13/4/2": [1511, 352, 775, 2681, 1511, 13, 4, 2],  # Extended with resonance platform
    "1511/352/775/2681/1511/13/4/2/1/1/1/1/1/4": [1511, 352, 775, 2681, 1511, 13, 4, 2, 1, 1, 1, 1, 1, 4]  # Full quantum tunneling array
}

# Create visualizations for each configuration
for name, components in configurations.items():
    # Calculate digital roots
    component_drs = [calculate_digital_root(comp) for comp in components]
    
    # Create a figure
    plt.figure(figsize=(10, 8))
    
    # Create a layout based on the number of components
    if len(components) <= 4:
        # Simple square/diamond layout for 4 components
        x_pos = [0.5, 0.8, 0.5, 0.2] if len(components) == 4 else [0.5, 0.8, 0.2]
        y_pos = [0.8, 0.5, 0.2, 0.5] if len(components) == 4 else [0.8, 0.3, 0.3]
    else:
        # Core 4 in a diamond, others in an arc below
        x_pos = [0.5, 0.8, 0.5, 0.2]  # Core 4
        y_pos = [0.8, 0.5, 0.2, 0.5]  # Core 4
        
        # Additional components in an arc
        arc_count = len(components) - 4
        arc_angles = np.linspace(-0.8*np.pi, -0.2*np.pi, arc_count, endpoint=True)
        arc_x = 0.5 + 0.35 * np.cos(arc_angles)
        arc_y = 0.1 + 0.1 * np.sin(arc_angles)
        
        # Combine coordinates
        x_pos = x_pos + arc_x.tolist()
        y_pos = y_pos + arc_y.tolist()
    
    # Draw nodes
    for i, (comp, dr) in enumerate(zip(components, component_drs)):
        # Node size - larger for core components
        node_size = 3000 if i < 4 else 1500
        
        # Color based on digital root
        if dr == 1:
            color = 'blue'  # Quantum potential
        elif dr == 4:
            color = 'orange'  # Stability
        elif dr == 5:
            color = 'green'  # Gateway
        elif dr == 8:
            color = 'purple'  # Boundary
        elif is_tesla_node(dr):
            color = 'red'  # Tesla nodes
        else:
            color = 'gray'  # Others
        
        # Draw the node
        plt.scatter(x_pos[i], y_pos[i], s=node_size, color=color, alpha=0.7, edgecolors='black')
        
        # Add label
        plt.text(x_pos[i], y_pos[i], f"{comp}\n(DR={dr})", ha='center', va='center', 
                fontsize=12 if i < 4 else 9, fontweight='bold', color='white')
    
    # Draw connections - always connect adjacent components
    for i in range(len(components)-1):
        plt.plot([x_pos[i], x_pos[i+1]], [y_pos[i], y_pos[i+1]], 'k-', lw=2, alpha=0.6)
    
    # Draw special connections for 4-component system
    if len(components) == 4:
        # Connect in a diamond/square
        plt.plot([x_pos[0], x_pos[2]], [y_pos[0], y_pos[2]], 'k-', lw=1.5, alpha=0.4)
        plt.plot([x_pos[1], x_pos[3]], [y_pos[1], y_pos[3]], 'k-', lw=1.5, alpha=0.4)
        
        # Highlight special pathways
        # Check for 8/1/1/8 pattern
        if component_drs[0] == 8 and component_drs[1] == 1 and component_drs[2] == 1 and component_drs[3] == 8:
            # 10/10 pathway between interior components
            plt.plot([x_pos[1], x_pos[2]], [y_pos[1], y_pos[2]], 'blue', lw=3, alpha=0.8)
            plt.text((x_pos[1] + x_pos[2])/2, (y_pos[1] + y_pos[2])/2 + 0.05, 
                    "10/10 Pathway", ha='center', va='center', fontsize=10,
                    bbox=dict(facecolor='white', alpha=0.7))
            
            # Boundary circuit
            for i in range(3):
                plt.plot([x_pos[i], x_pos[i+1]], [y_pos[i], y_pos[i+1]], 'purple', lw=2, alpha=0.7)
            plt.plot([x_pos[3], x_pos[0]], [y_pos[3], y_pos[0]], 'purple', lw=2, alpha=0.7)
    
    # For extended configuration, highlight resonance platform and quantum tunneling array
    if len(components) > 4:
        # Check for 4-4 resonance platform
        for i in range(4, len(components)-1):
            if component_drs[i] == 4 and component_drs[i+1] == 4:
                plt.plot([x_pos[i], x_pos[i+1]], [y_pos[i], y_pos[i+1]], 'orange', lw=3, alpha=0.8)
                plt.text((x_pos[i] + x_pos[i+1])/2, (y_pos[i] + y_pos[i+1])/2 - 0.05, 
                        "4/4 Resonance", ha='center', va='center', fontsize=9,
                        bbox=dict(facecolor='white', alpha=0.7))
        
        # Check for five consecutive 1s (quantum tunneling array)
        consecutive_ones = 0
        for i in range(len(components)):
            if component_drs[i] == 1:
                consecutive_ones += 1
                if consecutive_ones >= 5:
                    # Find starting position of the five 1s
                    start_idx = i - 4
                    
                    # Highlight the five 1s array
                    for j in range(start_idx, i+1):
                        plt.scatter(x_pos[j], y_pos[j], s=2000, color='blue', alpha=0.2, edgecolors=None)
                    
                    # Add quantum tunneling array label
                    mid_idx = start_idx + 2
                    plt.text(x_pos[mid_idx], y_pos[mid_idx] - 0.08, 
                            "Quantum Tunneling Array", ha='center', va='center', fontsize=9,
                            bbox=dict(facecolor='white', alpha=0.7))
                    
                    # Check for 5/4 convergence mechanism
                    if i+1 < len(components) and component_drs[i+1] == 4:
                        # Highlight special 5/4 convergence connection
                        plt.plot([x_pos[i], x_pos[i+1]], [y_pos[i], y_pos[i+1]], 'green', lw=3, alpha=0.8)
                        plt.text((x_pos[i] + x_pos[i+1])/2, (y_pos[i] + y_pos[i+1])/2 + 0.05, 
                                "5/4 Convergence", ha='center', va='center', fontsize=9,
                                bbox=dict(facecolor='white', alpha=0.7))
                    break
            else:
                consecutive_ones = 0
    
    # Add title and configuration information
    plt.title(f"Configuration: {name}", fontsize=14)
    
    # Add digital root total
    total = sum(components)
    total_dr = calculate_digital_root(total)
    plt.figtext(0.5, 0.02, f"Total: {total} (DR={total_dr})", ha='center', fontsize=12,
               bbox=dict(facecolor='white', alpha=0.8))
    
    # Finalize the plot
    plt.xlim(0, 1)
    plt.ylim(0, 1)
    plt.axis('off')
    plt.tight_layout()
    
    # Save the visualization
    safe_name = name.replace('/', '_')
    plt.savefig(f"capacitor_metrics/visualizations/{safe_name}_config.png", dpi=150)
    plt.close()

print("Configuration visualizations created in capacitor_metrics/visualizations directory.")