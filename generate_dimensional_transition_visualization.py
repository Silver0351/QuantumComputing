"""
Generate visualization for the dimensional transition capacitor configuration.
"""

import matplotlib.pyplot as plt
import numpy as np
import os
import matplotlib.patches as patches

# Create sequential dimensional visualization for the configuration
components = [1511, 28, 992, 813693, 1, 1, 1, 1, 4, 4, 4, 4, 8, 1, 1, 1]
dr_values = [8, 1, 2, 3, 1, 1, 1, 1, 4, 4, 4, 4, 8, 1, 1, 1]
config_name = "1511_28_992_813693_1_1_1_1_4_4_4_4_8_1_1_1_config"

# Make sure visualizations directory exists
os.makedirs("capacitor_metrics/visualizations", exist_ok=True)

colors = {
    1: '#3498db',  # Blue
    2: '#2ecc71',  # Green
    3: '#9b59b6',  # Purple
    4: '#e74c3c',  # Red
    5: '#f39c12',  # Orange
    6: '#1abc9c',  # Turquoise
    7: '#d35400',  # Pumpkin
    8: '#34495e',  # Dark blue/gray
    9: '#f1c40f'   # Yellow
}

plt.figure(figsize=(14, 7))

# Draw components
for i, (value, dr) in enumerate(zip(components, dr_values)):
    x = i * 0.7
    color = colors[dr]
    
    # Draw circles for each component with different sizes based on value magnitude
    size = np.log10(max(value, 10)) * 0.2  # Scale size logarithmically
    circle = plt.Circle((x, 0), size, color=color, alpha=0.7)
    plt.gca().add_patch(circle)
    
    # Add component value and DR
    plt.text(x, -0.4, str(value), ha='center', fontsize=8)
    plt.text(x, 0, str(dr), ha='center', color='white', fontweight='bold')

# Draw phase dividers
phases = [(0, 4, "Phase 1: Dimensional Ramp"), 
          (4, 8, "Phase 2: Primary Quantum Tunnel"),
          (8, 12, "Phase 3: Quaternary Pulse Array"),
          (12, 13, "Phase 4: Boundary Transfer"),
          (13, 16, "Phase 5: Release Tunnel")]

for i, (start, end, label) in enumerate(phases):
    x_start = start * 0.7 - 0.3
    x_end = end * 0.7 - 0.3
    y = 0.6 + i * 0.2
    
    # Draw horizontal line
    plt.plot([x_start, x_end], [y, y], 'k-', alpha=0.5)
    
    # Add vertical connectors
    plt.plot([x_start, x_start], [0.2, y], 'k--', alpha=0.3)
    plt.plot([x_end, x_end], [0.2, y], 'k--', alpha=0.3)
    
    # Add phase label
    plt.text((x_start + x_end)/2, y + 0.1, label, ha='center', fontsize=9)

# Draw key transitions and energy flow
arrows = [(3, 7, "Energy Load"), 
          (7, 11, "Amp & Stabilize"),
          (11, 12, "Energy Focus"),
          (12, 15, "Controlled Release")]

for i, (start, end, label) in enumerate(arrows):
    x_start = start * 0.7
    x_end = end * 0.7
    y = -0.8
    
    # Draw arrow
    plt.arrow(x_start, y, x_end-x_start, 0, head_width=0.1, head_length=0.1, 
              fc='k', ec='k', alpha=0.7)
    
    # Add label
    plt.text((x_start + x_end)/2, y - 0.2, label, ha='center', fontsize=8)

# Add special annotations
highlights = [(1, 3, "Dimensional\nAscension (1→2→3)"),
              (5, 6.5, "Primary Quantum Tunnel\n(four consecutive DR=1)"),
              (9, 10.5, "Quaternary Pulse\n(four consecutive DR=4)"),
              (14, 15, "Secondary Tunnel\n(three consecutive DR=1)")]

for x, y, text in highlights:
    plt.annotate(text, xy=(x * 0.7, 0), xytext=(x * 0.7, y * 0.2),
                arrowprops=dict(arrowstyle="->", color='k', alpha=0.6),
                ha='center', fontsize=8)

# Add digital root pathways
pathways = [((0, 3), "8→1→2→3 = DR 5"),
            ((4, 7), "1×1×1×1 = DR 1"),
            ((8, 11), "4+4+4+4 = 16 → DR 7"),
            ((13, 15), "1+1+1 = 3")]

for i, ((start, end), text) in enumerate(pathways):
    x_start = start * 0.7
    x_end = end * 0.7
    y = -1.2 - i * 0.2
    
    plt.plot([x_start, x_end], [y, y], 'k-', alpha=0.5)
    plt.text((x_start + x_end)/2, y - 0.1, text, ha='center', fontsize=8)

# Configure plot 
plt.axis('equal')
plt.axis('off')
plt.title("Sequential Dimensional Transition Configuration\n(1511/28/992/813693/1/1/1/1/4/4/4/4/8/1/1/1)", fontsize=12)

plt.xlim(-0.5, 11)
plt.ylim(-2, 2)

# Add legend for Digital Roots
legend_elements = [patches.Patch(color=colors[dr], label=f'DR={dr}') for dr in sorted(set(dr_values))]
plt.legend(handles=legend_elements, loc='upper right', title="Digital Roots")

# Add key performance metrics
plt.figtext(0.02, 0.02, "Tunneling Potential: 9.8 | Convergence Strength: 2.4 | Total DR: 6 (Tesla Node)", 
           fontsize=10, bbox=dict(facecolor='white', alpha=0.8))

# Save figure
plt.tight_layout()
plt.savefig(f"capacitor_metrics/visualizations/{config_name}.png", dpi=150, bbox_inches='tight')
plt.close()

print(f"Created visualization for {config_name}")