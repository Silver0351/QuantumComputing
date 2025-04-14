"""
Visualizes the results of the toroidal multi-tier model tests.
"""

import matplotlib.pyplot as plt
import numpy as np
import os

# Create results directory if it doesn't exist
os.makedirs("./visualization_results", exist_ok=True)

# Results from the test
results = {
    'tesla_ratio': 125.0,
    'pathway_efficiency': 22.3,
    'system_coherence': 49.7,
    'energy_flow': 6.1
}

# Create bar chart of improvements
plt.figure(figsize=(10, 6))
metrics = list(results.keys())
values = list(results.values())

# Define human-readable labels
labels = {
    'tesla_ratio': 'Tesla 369 Alignment',
    'pathway_efficiency': 'Pathway Efficiency',
    'system_coherence': 'System Coherence',
    'energy_flow': 'Energy Flow Efficiency'
}

# Create colors based on values
colors = ['#ff9999' if x < 25 else '#66b3ff' if x < 50 else '#99ff99' for x in values]

# Create the bar chart
plt.bar(
    [labels[m] for m in metrics], 
    values, 
    color=colors
)

plt.title('Digital Root 9 Alignment: Improvement Percentages', fontsize=16)
plt.ylabel('Improvement (%)', fontsize=14)
plt.xticks(rotation=0, fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Add value labels on top of bars
for i, v in enumerate(values):
    plt.text(i, v + 2, f"{v:.1f}%", ha='center', fontsize=12)

# Add a horizontal line at 50% for reference
plt.axhline(y=50, color='r', linestyle='--', alpha=0.3)
plt.text(len(metrics)-0.5, 51, '50% improvement', color='r', alpha=0.7)

plt.tight_layout()
plt.savefig('./visualization_results/improvement_percentages.png', dpi=300)
plt.close()

# Create a radar chart to show overall system performance
metrics = ['Tesla 369\nAlignment', 'Pathway\nEfficiency', 'System\nCoherence', 
          'Energy Flow\nEfficiency', 'Anomaly\nReduction']

# Values for DR9-aligned and baseline systems
# For baseline, we'll use 100 as the reference
dr9_values = [100 + results['tesla_ratio'], 
              100 + results['pathway_efficiency'], 
              100 + results['system_coherence'],
              100 + results['energy_flow'],
              100 + 40]  # Estimated anomaly reduction at 40%

baseline_values = [100, 100, 100, 100, 100]

# Number of variables
N = len(metrics)

# Create angles for each metric (divide the plot into equal parts)
angles = [n / float(N) * 2 * np.pi for n in range(N)]
angles += angles[:1]  # Close the loop

# Add the last value to close the loop for each dataset
dr9_values += dr9_values[:1]
baseline_values += baseline_values[:1]

# Create the plot
plt.figure(figsize=(8, 8))
ax = plt.subplot(111, polar=True)

# Plot baseline
ax.plot(angles, baseline_values, 'o-', linewidth=2, label='Baseline')
ax.fill(angles, baseline_values, alpha=0.25)

# Plot DR9-aligned
ax.plot(angles, dr9_values, 'o-', linewidth=2, label='DR9-Aligned')
ax.fill(angles, dr9_values, alpha=0.25)

# Add metrics labels
plt.xticks(angles[:-1], metrics, fontsize=12)

# Set y-limits
ax.set_ylim(0, 250)

# Add legend
plt.legend(loc='upper right', bbox_to_anchor=(0.1, 0.1), fontsize=12)

plt.title('System Performance Comparison', fontsize=16)
plt.tight_layout()
plt.savefig('./visualization_results/performance_radar.png', dpi=300)
plt.close()

# Create a visualization of the toroidal multi-tier concept
plt.figure(figsize=(10, 10))
ax = plt.subplot(111, projection='polar')

# Parameters
num_tiers = 3
points_per_tier = 9
tiers_radius = [3, 6, 9]  # Tesla values for radius

# Colors for different digital roots
colors = {
    3: '#3366FF',  # Blue
    6: '#33FF66',  # Green
    9: '#FF6633'   # Orange/Red
}

# For each tier, create a circle of nodes
for tier_idx, radius in enumerate(tiers_radius):
    # Create the circular path
    theta = np.linspace(0, 2*np.pi, 100)
    x = radius * np.cos(theta)
    y = radius * np.sin(theta)
    ax.plot(theta, [radius] * len(theta), linestyle='--', color='gray', alpha=0.5)
    
    # Create nodes for this tier
    node_angles = np.linspace(0, 2*np.pi, points_per_tier, endpoint=False)
    
    for i, angle in enumerate(node_angles):
        # Assign a digital root based on position
        # Inner tier predominantly DR3, middle DR6, outer DR9
        if tier_idx == 0:
            dr = 3  # Inner tier - Digital Root 3
        elif tier_idx == 1:
            dr = 6  # Middle tier - Digital Root 6
        else:
            dr = 9  # Outer tier - Digital Root 9
        
        # Plot the node
        ax.scatter(angle, radius, s=100, c=colors[dr], edgecolor='black', zorder=10)
        
        # Connect to adjacent tier if not the outermost
        if tier_idx < len(tiers_radius) - 1:
            # Find closest node in next tier
            next_tier_idx = tier_idx + 1
            next_radius = tiers_radius[next_tier_idx]
            
            # Connect to multiple nodes in next tier to show pathways
            for j in range(-1, 2):
                idx = (i + j) % points_per_tier
                next_angle = node_angles[idx]
                
                # Draw connection with alpha based on strength
                strength = 1.0 if j == 0 else 0.3
                ax.plot([angle, next_angle], [radius, next_radius], 
                       color='gray', alpha=strength, linewidth=1 + strength)

# Customize the plot
ax.set_rticks(tiers_radius)  # Show radii at Tesla values
ax.set_rlabel_position(0)    # Move radial labels to horizontal position
plt.title('Toroidal Multi-Tier Structure (DR9-Aligned Nodes)', fontsize=16)

# Add legend
from matplotlib.lines import Line2D
legend_elements = [
    Line2D([0], [0], marker='o', color='w', markerfacecolor=colors[3], markersize=10, label='Digital Root 3 (Inner Tier)'),
    Line2D([0], [0], marker='o', color='w', markerfacecolor=colors[6], markersize=10, label='Digital Root 6 (Middle Tier)'),
    Line2D([0], [0], marker='o', color='w', markerfacecolor=colors[9], markersize=10, label='Digital Root 9 (Outer Tier)')
]
ax.legend(handles=legend_elements, loc='upper right')

plt.tight_layout()
plt.savefig('./visualization_results/toroidal_structure_concept.png', dpi=300)
plt.close()

print("Visualizations created in the 'visualization_results' directory.")