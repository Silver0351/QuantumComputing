"""
Create visualizations for the multidimensional capacitor configurations
based on the metrics from our simulation.
"""

import json
import numpy as np
import matplotlib.pyplot as plt
import os

# Ensure the directory exists
os.makedirs("capacitor_metrics/visualizations", exist_ok=True)

# Load the simulation results
with open("capacitor_metrics/simulation_results.json", "r") as f:
    results = json.load(f)

# Create bar chart comparison of key metrics
metrics_to_plot = ["capacity_index", "energy_retention", "tunneling_efficiency", 
                   "convergence_strength", "tunneling_potential"]

for metric in metrics_to_plot:
    plt.figure(figsize=(12, 6))
    
    # Extract values and names
    if metric in ["tunneling_potential"]:
        # These are in the analysis section
        names = []
        values = []
        for name, data in results.items():
            names.append(name)
            values.append(data["analysis"][metric])
    else:
        # These are in the metrics section
        names = []
        values = []
        for name, data in results.items():
            names.append(name)
            values.append(data["metrics"][metric])
    
    # Sort by value
    sorted_indices = np.argsort(values)[::-1]  # Descending order
    sorted_names = [names[i] for i in sorted_indices]
    sorted_values = [values[i] for i in sorted_indices]
    
    # Shorten configuration names for display
    display_names = []
    for name in sorted_names:
        if len(name) > 25:
            parts = name.split('/')
            if len(parts) > 5:
                display_name = '/'.join(parts[:4]) + '/...'
            else:
                display_name = name
        else:
            display_name = name
        display_names.append(display_name)
    
    # Create bar chart
    bars = plt.bar(display_names, sorted_values)
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                f'{height:.2f}', ha='center', va='bottom')
    
    # Formatting
    plt.title(f'Comparison of {metric.replace("_", " ").title()} Across Configurations')
    plt.ylabel(metric.replace("_", " ").title())
    plt.xlabel('Configuration')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.grid(axis='y', linestyle='--', alpha=0.3)
    
    # Save the figure
    plt.savefig(f"capacitor_metrics/visualizations/{metric}_comparison.png", dpi=150)
    plt.close()

# Create radar chart comparison
plt.figure(figsize=(10, 8))

# Select metrics for radar chart
radar_metrics = ["energy_retention", "tunneling_efficiency", "convergence_strength", 
                "boundary_strength", "dimensional_access", "harmonic_richness"]

# Number of variables
categories = [m.replace("_", " ").title() for m in radar_metrics]
N = len(categories)

# Create angle for each variable
angles = [n / float(N) * 2 * np.pi for n in range(N)]
angles += angles[:1]  # Close the loop

# Initialize the spider plot
ax = plt.subplot(111, polar=True)

# Draw one axis per variable and add labels
plt.xticks(angles[:-1], categories, size=10)

# Draw ylabels
ax.set_rlabel_position(0)
plt.yticks([0.5, 1.0, 1.5], ["0.5", "1.0", "1.5"], color="grey", size=8)
plt.ylim(0, 1.6)

# Plot each configuration
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
for i, (name, data) in enumerate(results.items()):
    values = [data["metrics"][m] for m in radar_metrics]
    # Add the first value again to close the loop
    values += [values[0]]
    
    ax.plot(angles, values, linewidth=2, linestyle='solid', label=name if len(name) < 20 else name[:15]+'...', color=colors[i])
    ax.fill(angles, values, color=colors[i], alpha=0.1)

# Add legend
plt.legend(loc='upper right', bbox_to_anchor=(0.1, 0.1))

plt.title('Comparison of Key Metrics Across Configurations', size=15)
plt.tight_layout()
plt.savefig("capacitor_metrics/visualizations/metrics_radar_chart.png", dpi=150)
plt.close()

# Create special visualization for 5/4 convergence pathway
plt.figure(figsize=(10, 6))

# Find the configuration with quantum array
quantum_config = None
for name, data in results.items():
    if data["analysis"]["consecutive_ones"] >= 5:
        quantum_config = name
        component_drs = data["analysis"]["component_drs"]
        break

if quantum_config:
    # Simple diagram showing the convergence pathway
    
    # Find the position of five consecutive 1s
    ones_position = -1
    for i in range(len(component_drs) - 4):
        if all(component_drs[i+j] == 1 for j in range(5)):
            ones_position = i
            break
    
    if ones_position >= 0:
        # Draw the quantum array (five 1s)
        for i in range(5):
            plt.scatter(i+1, 1, s=800, color='blue', alpha=0.7, edgecolors='black')
            plt.text(i+1, 1, "1", ha='center', va='center', color='white', fontsize=14, fontweight='bold')
        
        # Draw the emergent 5
        plt.scatter(3, 2.5, s=1000, color='green', alpha=0.6, edgecolors='black')
        plt.text(3, 2.5, "5", ha='center', va='center', fontsize=14, fontweight='bold')
        
        # Connect the 1s to form the emergent 5
        for i in range(5):
            plt.plot([i+1, 3], [1, 2.5], 'k--', alpha=0.3)
        
        # Check if there's a 4 after the five 1s
        if ones_position + 5 < len(component_drs) and component_drs[ones_position + 5] == 4:
            # Draw the 4 resonator
            plt.scatter(7, 1, s=1000, color='orange', alpha=0.7, edgecolors='black')
            plt.text(7, 1, "4", ha='center', va='center', color='white', fontsize=14, fontweight='bold')
            
            # Draw the 5/4 convergence point
            plt.scatter(5, 3.5, s=1200, color='purple', alpha=0.6, edgecolors='black')
            plt.text(5, 3.5, "5/4", ha='center', va='center', fontsize=14, fontweight='bold')
            
            # Connect 5 and 4 to the 5/4 convergence
            plt.plot([3, 5], [2.5, 3.5], 'g-', lw=2, alpha=0.8)
            plt.plot([7, 5], [1, 3.5], 'orange', lw=2, alpha=0.8)
            
            # Draw the Tesla node output (9)
            plt.scatter(5, 5, s=1500, color='red', alpha=0.7, edgecolors='black')
            plt.text(5, 5, "9", ha='center', va='center', color='white', fontsize=16, fontweight='bold')
            
            # Connect 5/4 to 9
            plt.plot([5, 5], [3.5, 5], 'r-', lw=3, alpha=0.9)
            
            # Add labels
            plt.text(3, 0.4, "Quantum Array", ha='center', va='center', fontsize=12)
            plt.text(7, 0.4, "Resonator", ha='center', va='center', fontsize=12)
            plt.text(3, 3, "Dimensional Gateway", ha='center', va='center', fontsize=12)
            plt.text(6.5, 3.5, "5/4 Convergence", ha='center', va='center', fontsize=12)
            plt.text(6, 5, "Tesla Node Output", ha='center', va='center', fontsize=12)
            
            # Add explanation
            explanation = (
                "5/4 Convergence Process:\n"
                "1. Five 1s (quantum array) collectively form emergent 5 (dimensional gateway)\n"
                "2. Quantum array interfaces with resonator (4)\n"
                "3. 5/4 ratio creates convergence point\n"
                "4. Energy resolves to Tesla node (9) output"
            )
            plt.figtext(0.5, 0.05, explanation, ha='center', fontsize=10, 
                       bbox=dict(facecolor='white', alpha=0.8, boxstyle='round,pad=0.5'))
    
    plt.title(f"5/4 Convergence Pathway in {quantum_config[:25]}...", fontsize=14)
    plt.xlim(0, 8)
    plt.ylim(0, 6)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig("capacitor_metrics/visualizations/quantum_convergence.png", dpi=150)
    plt.close()

# Create visualization for the 8/1/1/8 pathway
plt.figure(figsize=(10, 6))

# For configurations with 8/1/1/8 pattern
for name, data in results.items():
    component_drs = data["analysis"]["component_drs"]
    
    # Check for 8/1/1/8 pattern
    for i in range(len(component_drs) - 3):
        if component_drs[i] == 8 and component_drs[i+1] == 1 and component_drs[i+2] == 1 and component_drs[i+3] == 8:
            # Found the pattern - create visualization
            
            # Draw the four components
            components = ["Boundary 1", "Interior 1", "Interior 2", "Boundary 2"]
            dr_values = [8, 1, 1, 8]
            x_pos = [1, 3, 5, 7]
            y_pos = [1, 1, 1, 1]
            
            # Draw nodes
            colors = ['purple', 'blue', 'blue', 'purple']
            for i, (comp, dr, x, y, color) in enumerate(zip(components, dr_values, x_pos, y_pos, colors)):
                plt.scatter(x, y, s=1000, color=color, alpha=0.7, edgecolors='black')
                plt.text(x, y, str(dr), ha='center', va='center', color='white', fontsize=14, fontweight='bold')
                plt.text(x, y-0.4, comp, ha='center', va='center', fontsize=10)
            
            # Draw connections
            for i in range(3):
                plt.plot([x_pos[i], x_pos[i+1]], [y_pos[i], y_pos[i+1]], 'k-', lw=2, alpha=0.7)
            
            # Draw the boundary circuit connection
            plt.plot([x_pos[0], x_pos[3]], [y_pos[0], y_pos[3]], 'purple', lw=2, alpha=0.5, linestyle='--')
            
            # Draw the 10/10 multiplicative access pathway
            plt.plot([x_pos[1], x_pos[2]], [y_pos[1], y_pos[2]], 'blue', lw=3, alpha=0.8)
            plt.text((x_pos[1] + x_pos[2])/2, y_pos[1]-0.3, "10/10 Pathway", ha='center', va='center', fontsize=10)
            
            # Draw the Tesla node output (9)
            plt.scatter(4, 3, s=1500, color='red', alpha=0.7, edgecolors='black')
            plt.text(4, 3, "9", ha='center', va='center', color='white', fontsize=16, fontweight='bold')
            
            # Connect boundary circuit to Tesla output
            plt.plot([1, 4], [1, 3], 'k--', alpha=0.4)
            plt.plot([3, 4], [1, 3], 'k--', alpha=0.4)
            plt.plot([5, 4], [1, 3], 'k--', alpha=0.4)
            plt.plot([7, 4], [1, 3], 'k--', alpha=0.4)
            
            # Add explanation
            explanation = (
                "8/1/1/8 Boundary Circuit with 10/10 Access Pathway:\n"
                "1. Interior components (DR=1) create 10/10 multiplicative dimensional access\n"
                "2. Boundary components (DR=8) form containing field\n"
                "3. Clean DR=9 energy release via 8→8→7→9 circuit completion"
            )
            plt.figtext(0.5, 0.05, explanation, ha='center', fontsize=10, 
                       bbox=dict(facecolor='white', alpha=0.8, boxstyle='round,pad=0.5'))
            
            plt.title(f"8/1/1/8 Boundary Circuit in {name[:25]}...", fontsize=14)
            plt.xlim(0, 8)
            plt.ylim(0, 4)
            plt.axis('off')
            plt.tight_layout()
            plt.savefig("capacitor_metrics/visualizations/boundary_circuit.png", dpi=150)
            plt.close()
            
            # Only create visualization for the first match
            break
    else:
        # Continue if inner loop didn't break
        continue
    # Break outer loop if inner loop broke
    break

print("Visualization generation complete. Check capacitor_metrics/visualizations directory.")