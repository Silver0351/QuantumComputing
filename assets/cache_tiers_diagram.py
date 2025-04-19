"""
Generate cache tiers diagram showing the hierarchical structure of the 
Vortex Hash Cache system with Library of Babel harmonics integration.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, FancyArrowPatch, Circle
import matplotlib.patheffects as path_effects
import matplotlib.colors as mcolors
from matplotlib.patheffects import withStroke

# Set up the figure
plt.figure(figsize=(12, 10))
ax = plt.subplot(111)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

# Define gradient colors for tiers
tier_colors = [
    mcolors.LinearSegmentedColormap.from_list("", ["#1f3a8a", "#2d4eb8"]),
    mcolors.LinearSegmentedColormap.from_list("", ["#365314", "#4d7c0f"]),
    mcolors.LinearSegmentedColormap.from_list("", ["#854d0e", "#a16207"]),
    mcolors.LinearSegmentedColormap.from_list("", ["#991b1b", "#dc2626"])
]

# Define tier dimensions and positions
tiers = [
    {"name": "Tier 1: Tesla Ratio Filter", "height": 30, "y": 60, "reduction": "90-95%", 
     "description": "Groups logs by Tesla number concentration (3,6,9)"},
    {"name": "Tier 2: Binary Group Matching", "height": 20, "y": 40, "reduction": "70-80%", 
     "description": "Matches binary group patterns from hashing process"},
    {"name": "Tier 3: Pattern Similarity", "height": 15, "y": 25, "reduction": "50-60%", 
     "description": "Evaluates pattern template alignment using tensors"},
    {"name": "Tier 4: Full Content Evaluation", "height": 10, "y": 15, "reduction": "0.1-1%", 
     "description": "Executes complete content analysis on remaining logs"}
]

# Draw tiers as gradient rectangles
for i, tier in enumerate(tiers):
    # Create gradient array
    gradient = np.linspace(0, 1, 100).reshape(1, -1)
    gradient = np.vstack((gradient, gradient))
    
    # Create rectangle with gradient
    ax.imshow(gradient, cmap=tier_colors[i], 
              extent=[10, 90, tier["y"]-tier["height"], tier["y"]], 
              aspect="auto", alpha=0.8)
    
    # Add border
    rect = Rectangle((10, tier["y"]-tier["height"]), 80, tier["height"], 
                    fill=False, ec="black", lw=1.5)
    ax.add_patch(rect)
    
    # Add tier name with shadow effect
    text = ax.text(15, tier["y"]-tier["height"]/2, tier["name"], 
            fontsize=14, fontweight="bold", va="center", color="white")
    text.set_path_effects([withStroke(linewidth=3, foreground='black')])
    
    # Add reduction percentage
    ax.text(82, tier["y"]-tier["height"]/2, tier["reduction"], 
            fontsize=12, fontweight="bold", ha="right", va="center", 
            color="white", bbox=dict(boxstyle="round,pad=0.3", fc="black", alpha=0.7))
    
    # Add description
    ax.text(50, tier["y"]-tier["height"]-3, tier["description"], 
            fontsize=10, ha="center", va="top", style="italic", color="#333")

# Add "Library of Babel Harmonics Integration" label and arrow
babel_x, babel_y = 73, 82
ax.scatter(babel_x, babel_y, s=160, marker='*', color='#6d28d9', alpha=0.9, zorder=10)
ax.text(babel_x+1, babel_y+2, "Library of Babel\nHarmonics Integration", 
        fontsize=11, fontweight="bold", ha="left", va="bottom", color="#6d28d9",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#6d28d9", alpha=0.9))

arrow = FancyArrowPatch((babel_x, babel_y), (70, 60),
                       connectionstyle="arc3,rad=0.3", 
                       arrowstyle="fancy", 
                       color="#6d28d9", 
                       lw=2,
                       alpha=0.8)
ax.add_patch(arrow)

# Add template nodes showing the harmonics concept
template_positions = [
    (30, 85, "Macro Templates", "#0c4a6e"),
    (50, 85, "Transition Patterns", "#0f766e"),
    (25, 74, "Micro Templates", "#166534")
]

for x, y, name, color in template_positions:
    circle = Circle((x, y), 2.5, fc=color, ec="black", lw=1, alpha=0.9)
    ax.add_patch(circle)
    ax.text(x, y-4, name, fontsize=8, ha="center", va="top", color=color, 
            fontweight="bold", bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=color, alpha=0.7))

# Add harmonic connections
connections = [
    ((30, 85), (25, 74), "#0c4a6e"),
    ((30, 85), (50, 85), "#0f766e"),
    ((50, 85), (25, 74), "#166534")
]

for (x1, y1), (x2, y2), color in connections:
    arrow = FancyArrowPatch((x1, y1), (x2, y2),
                          connectionstyle="arc3,rad=0.3", 
                          arrowstyle="-", 
                          color=color, 
                          lw=1.5,
                          alpha=0.7,
                          linestyle="--")
    ax.add_patch(arrow)

# Add binary/Morse hashing illustration
morse_x, morse_y = 85, 35
ax.text(morse_x, morse_y, "Binary/Morse\nHashing Method", 
        fontsize=10, fontweight="bold", ha="center", va="center", color="#1e3a8a",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#1e3a8a", alpha=0.9))

# Add example pattern
pattern_x, pattern_y = morse_x - 15, morse_y
binary_pattern = "10010110 01101001"
ax.text(pattern_x, pattern_y, binary_pattern, 
        fontsize=8, ha="center", va="center", color="#333", 
        family="monospace", fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.3", fc="#f0f0f0", ec="#666", alpha=0.9))

# Connect binary pattern to tier 2
arrow = FancyArrowPatch((pattern_x, pattern_y), (50, 40),
                       connectionstyle="arc3,rad=-0.2", 
                       arrowstyle="->", 
                       color="#365314", 
                       lw=1.5,
                       alpha=0.8)
ax.add_patch(arrow)

# Add main title
plt.suptitle("Vortex Hash Cache: Hierarchical Tiered Architecture", 
             fontsize=18, fontweight="bold", color="#1e3a8a", y=0.98)

# Add subtitle
plt.figtext(0.5, 0.93, "With Library of Babel Harmonics & Gradient Transitions", 
            ha="center", fontsize=14, style="italic", color="#666")

# Save the figure
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("assets/cache_tiers_diagram.png", dpi=150, bbox_inches="tight")
plt.close()

print("Cache tiers diagram created successfully!")