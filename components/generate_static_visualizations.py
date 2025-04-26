"""
Generate Static Visualizations for Cosmic Connections Tab

This script creates pre-rendered static visualizations for the Cosmic Connections tab.
These are saved as PNG files in the assets directory and loaded by the main application.
This reduces computational overhead compared to generating visualizations dynamically.
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge
import matplotlib.colors as mcolors
from matplotlib.collections import LineCollection
from matplotlib import cm
import pandas as pd

def ensure_assets_dir():
    """Ensure assets directory exists"""
    if not os.path.exists('assets'):
        os.makedirs('assets')

def generate_crystal_ball_model():
    """Generate the Crystal Ball Model visualization"""
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 8), facecolor='black')
    ax.set_facecolor('black')
    
    # Draw outer event horizon (universe boundary)
    universe_radius = 1.0
    universe_circle = Circle((0, 0), universe_radius, fill=False, 
                             color='white', linestyle='-', linewidth=2, alpha=0.7)
    ax.add_patch(universe_circle)
    
    # Draw central void
    void_radius = 0.25
    void_circle = Circle((0, 0), void_radius, 
                         color='black', edgecolor='white', linewidth=1)
    ax.add_patch(void_circle)
    
    # Create observer (green dot)
    observer_x, observer_y = 0.6, 0
    ax.plot(observer_x, observer_y, 'o', color='lime', ms=8)
    
    # Add light rays showing refraction effect
    num_rays = 16
    angles = np.linspace(0, 2*np.pi, num_rays, endpoint=False)
    
    for angle in angles:
        # Skip rays that don't demonstrate the effect well
        if -np.pi/4 < angle < np.pi/4:
            continue
            
        # Starting point on void
        x_void = void_radius * np.cos(angle)
        y_void = void_radius * np.sin(angle)
        
        # Ending point on universe boundary
        x_univ = universe_radius * np.cos(angle)
        y_univ = universe_radius * np.sin(angle)
        
        # Draw straight ray (true path in absence of refraction)
        ax.plot([x_void, x_univ], [y_void, y_univ], '--', color='red', alpha=0.5)
        
        # Calculate refracted ray with a curve
        t = np.linspace(0, 1, 100)
        x_refract = x_void + (x_univ - x_void) * t
        
        # Add curvature to simulate refraction
        bend_factor = 0.2 * np.sin(angle)  # Varies by angle
        mid_point = 0.5
        curve = bend_factor * np.sin(np.pi * (t - mid_point))
        
        # Calculate perpendicular direction to bend the ray
        perp_x = -(y_univ - y_void)
        perp_y = (x_univ - x_void)
        norm = np.sqrt(perp_x**2 + perp_y**2)
        perp_x, perp_y = perp_x/norm, perp_y/norm
        
        # Apply the curve perpendicular to the ray direction
        y_refract = y_void + (y_univ - y_void) * t + curve * perp_y
        x_refract = x_void + (x_univ - x_void) * t + curve * perp_x
        
        # Draw refracted ray
        ax.plot(x_refract, y_refract, '-', color='yellow', linewidth=2)
    
    # Add text labels
    ax.text(0, 0, "Central\nVoid", color='white', ha='center', va='center', fontsize=12)
    ax.text(0, 1.05, "Event Horizon / Universe Boundary", color='white', ha='center', va='bottom', fontsize=12)
    ax.text(observer_x, observer_y-0.08, "Observer", color='lime', ha='center', va='top', fontsize=12)
    
    # Add title
    ax.text(0, -1.15, "Crystal Ball Model: Black Hole Refractive Illusion", 
            color='white', ha='center', va='center', fontsize=14, fontweight='bold')
    
    # Add explanation
    explanation = (
        "The central void is shrinking over time, causing the refractive medium to change.\n"
        "This makes light rays bend differently, creating the illusion of cosmic expansion."
    )
    ax.text(0, -1.3, explanation, color='white', ha='center', va='center', fontsize=10)
    
    # Set equal aspect ratio and remove axes
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.5, 1.2)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Save the figure
    plt.tight_layout()
    plt.savefig('assets/crystal_ball_model.png', dpi=150, bbox_inches='tight')
    plt.close()
    
def generate_cosmic_zoom_effect():
    """Generate the Cosmic Zoom Effect visualization"""
    # Create figure with 2 subplots side by side
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7), facecolor='black')
    for ax in [ax1, ax2]:
        ax.set_facecolor('black')
        
    # Parameters for the grid of galaxies
    n = 9
    x = np.linspace(-4, 4, n)
    y = np.linspace(-4, 4, n)
    xx, yy = np.meshgrid(x, y)
    
    # Plot grid of actual galaxy positions (blue)
    ax1.scatter(xx, yy, s=60, color='blue', label='True Galaxy Positions')
    
    # Draw central void in first frame
    void_radius1 = 2.0
    void_circle1 = Circle((0, 0), void_radius1, color='black', edgecolor='white', linewidth=1)
    ax1.add_patch(void_circle1)
    
    # Plot the same galaxies in the second frame
    ax2.scatter(xx, yy, s=60, color='blue', label='True Galaxy Positions')
    
    # Draw smaller central void in second frame (shrinking over time)
    void_radius2 = 1.0
    void_circle2 = Circle((0, 0), void_radius2, color='black', edgecolor='white', linewidth=1)
    ax2.add_patch(void_circle2)
    
    # Calculate apparent positions from refractive effect in first frame
    def transform_positions(x, y, void_radius):
        # Distance from origin
        r = np.sqrt(x**2 + y**2)
        # Direction (angle)
        theta = np.arctan2(y, x)
        # Refractive effect (depends on distance from void and void radius)
        # Apparent position = true position * scaling factor
        scaling = np.sqrt(void_radius / 2.0)  # Baseline ratio for the effect
        # Apply non-linear scaling that increases with distance
        r_apparent = r * (1 + 0.1 * r * (1/scaling - 1))
        # Convert back to Cartesian coordinates
        x_apparent = r_apparent * np.cos(theta)
        y_apparent = r_apparent * np.sin(theta)
        return x_apparent, y_apparent
        
    # Calculate apparent positions for first frame
    xx_apparent1, yy_apparent1 = transform_positions(xx, yy, void_radius1)
    
    # Calculate apparent positions for second frame with smaller void
    xx_apparent2, yy_apparent2 = transform_positions(xx, yy, void_radius2)
    
    # Plot apparent positions in red
    ax1.scatter(xx_apparent1.flatten(), yy_apparent1.flatten(), s=60, color='red', 
               label='Apparent Galaxy Positions')
    ax2.scatter(xx_apparent2.flatten(), yy_apparent2.flatten(), s=60, color='red', 
               label='Apparent Galaxy Positions')
    
    # Draw connecting lines to show the shift in apparent positions
    for i in range(n):
        for j in range(n):
            # Lines in first frame
            ax1.plot([xx[i,j], xx_apparent1[i,j]], [yy[i,j], yy_apparent1[i,j]], 
                    'w-', alpha=0.3)
            # Lines in second frame
            ax2.plot([xx[i,j], xx_apparent2[i,j]], [yy[i,j], yy_apparent2[i,j]], 
                    'w-', alpha=0.3)
    
    # Set titles and labels
    ax1.set_title("Larger Void State", color='white', fontsize=14)
    ax2.set_title("Smaller Void State (Later Time)", color='white', fontsize=14)
    
    # Add legend
    for ax in [ax1, ax2]:
        ax.legend(loc='upper right', facecolor='black', edgecolor='white', labelcolor='white')
        ax.set_xlim(-5, 5)
        ax.set_ylim(-5, 5)
        ax.set_aspect('equal')
        ax.axis('off')
    
    # Add annotations
    fig.text(0.5, 0.05, 
             "As the central void shrinks over time, the refractive properties change,\n"
             "making the apparent distances between galaxies increase - creating the illusion of cosmic expansion.",
             color='white', ha='center', fontsize=12)
    
    # Add title
    fig.suptitle("Cosmic Zoom Effect: Illusion of Universal Expansion", 
                 color='white', fontsize=16, y=0.95)
    
    # Save the figure
    plt.tight_layout()
    plt.savefig('assets/cosmic_zoom_effect.png', dpi=150, bbox_inches='tight')
    plt.close()

def generate_recursive_universe_cycle():
    """Generate the Recursive Universe Cycle visualization"""
    # Create figure
    fig, ax = plt.subplots(figsize=(12, 9), facecolor='black')
    ax.set_facecolor('black')
    
    # Define hierarchical levels
    levels = 3
    branching = 3
    
    # A recursive function to draw branches
    def draw_branch(x, y, level, angle, length, parent_radius):
        if level <= 0:
            return
            
        # Calculate end point of branch
        end_x = x + length * np.cos(np.radians(angle))
        end_y = y + length * np.sin(np.radians(angle))
        
        # Draw line connecting parent to child universe
        ax.plot([x, end_x], [y, end_y], '-', color='cyan', alpha=0.7, linewidth=1.5)
        
        # Calculate radius for the universe circle (gets smaller with each level)
        radius = parent_radius * 0.6
        
        # Draw the universe circle at the end point
        universe = Circle((end_x, end_y), radius, facecolor='#03070A', 
                       edgecolor='white', alpha=0.7, linewidth=1)
        ax.add_patch(universe)
        
        # Draw black hole as a small black circle in each universe
        bh_radius = radius * 0.2
        black_hole = Circle((end_x, end_y), bh_radius, facecolor='black', 
                         edgecolor='cyan', linewidth=1)
        ax.add_patch(black_hole)
        
        # Draw the universe number if level is 1
        if level == 1:
            ax.text(end_x, end_y, str(parent_level - level + 1), color='white', 
                   ha='center', va='center')
            return
            
        # Calculate angles for branches
        angle_step = 360 / branching
        
        # Draw next level branches
        for i in range(branching):
            new_angle = angle + i * angle_step
            draw_branch(end_x, end_y, level-1, new_angle, length*0.7, radius)
    
    # Draw the parent universe
    parent_level = levels
    parent_x, parent_y = 0, 0
    parent_radius = 1.5
    
    # Draw parent universe
    parent_universe = Circle((parent_x, parent_y), parent_radius, facecolor='#03070A', 
                          edgecolor='white', alpha=0.8, linewidth=2)
    ax.add_patch(parent_universe)
    
    # Draw central black hole in parent universe
    bh_radius = parent_radius * 0.2
    black_hole = Circle((parent_x, parent_y), bh_radius, facecolor='black', 
                      edgecolor='cyan', linewidth=1.5)
    ax.add_patch(black_hole)
    
    # Label the parent universe
    ax.text(parent_x, parent_y, "P", color='white', ha='center', va='center', fontsize=14)
    
    # Initial angle and length for first level
    angle_step = 360 / branching
    initial_length = parent_radius * 2
    
    # Draw all branches starting from the parent
    for i in range(branching):
        angle = i * angle_step
        draw_branch(parent_x, parent_y, levels-1, angle, initial_length, parent_radius)
    
    # Add title and explanations
    ax.text(0, -3.5, "Recursive Universe Cycle", 
            color='white', ha='center', va='center', fontsize=16, fontweight='bold')
    
    ax.text(0, -4.0, 
            "Black holes in each universe can collapse to create new universes.\n"
            "As a void collapses, it triggers a big bang, spawning a child universe.\n"
            "This creates a recursive structure of universe generation.",
            color='white', ha='center', va='center', fontsize=12)
    
    # Add labels for symbols
    ax.text(3.5, 3.5, "Legend:", color='white', ha='left', va='center', fontsize=12)
    ax.add_patch(Circle((4, 3), 0.2, facecolor='#03070A', edgecolor='white', alpha=0.8))
    ax.text(4.3, 3, "Universe", color='white', ha='left', va='center', fontsize=10)
    
    ax.add_patch(Circle((4, 2.5), 0.08, facecolor='black', edgecolor='cyan'))
    ax.text(4.3, 2.5, "Black Hole", color='white', ha='left', va='center', fontsize=10)
    
    ax.plot([3.8, 4.2], [2, 2], '-', color='cyan', alpha=0.7, linewidth=1.5)
    ax.text(4.3, 2, "Universe Connection", color='white', ha='left', va='center', fontsize=10)
    
    # Set up axis limits and remove visible axes
    ax.set_xlim(-4, 5)
    ax.set_ylim(-4.5, 4)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Save the figure
    plt.tight_layout()
    plt.savefig('assets/recursive_universe_cycle.png', dpi=150, bbox_inches='tight')
    plt.close()

def generate_void_size_vs_distance():
    """Generate the Void Size vs Distance graph"""
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 7), facecolor='black')
    ax.set_facecolor('black')
    
    # Create data for the graph
    # Void radius values (decreasing over time)
    void_radius = np.linspace(10, 0.1, 100)
    
    # Calculate apparent distance multipliers based on our equation
    # d_apparent = d_true * n_eff * sqrt(R_initial / R_void)
    # For this visualization, we'll use R_initial = 10, n_eff = 1
    R_initial = 10
    n_eff = 1
    
    # Calculate the multiplier effect
    distance_multiplier = n_eff * np.sqrt(R_initial / void_radius)
    
    # Plot the relationship
    ax.plot(void_radius, distance_multiplier, '-', color='cyan', linewidth=3)
    
    # Fill the area under the curve
    ax.fill_between(void_radius, 0, distance_multiplier, color='blue', alpha=0.3)
    
    # Add grid
    ax.grid(color='gray', linestyle='--', alpha=0.3)
    
    # Mark the 'present time' somewhere on the curve
    present_x = 2.0
    present_y = n_eff * np.sqrt(R_initial / present_x)
    ax.plot(present_x, present_y, 'o', color='red', markersize=8)
    ax.text(present_x-0.2, present_y+1, "Present", color='white', ha='right')
    
    # Mark the near future
    future_x = 1.0
    future_y = n_eff * np.sqrt(R_initial / future_x)
    ax.plot(future_x, future_y, 'o', color='orange', markersize=8)
    ax.text(future_x-0.2, future_y+1, "Near Future", color='white', ha='right')
    
    # Mark the approaching collapse point
    collapse_x = 0.2
    collapse_y = n_eff * np.sqrt(R_initial / collapse_x)
    ax.plot(collapse_x, collapse_y, 'o', color='red', markersize=8)
    ax.text(collapse_x+0.1, collapse_y-1, "Approaching\nCollapse", color='white', ha='left')
    
    # Customize axes
    ax.set_xlabel("Void Radius (Decreasing Over Time)", color='white', fontsize=12)
    ax.set_ylabel("Apparent Distance Multiplier", color='white', fontsize=12)
    ax.tick_params(axis='both', colors='white')
    ax.spines['bottom'].set_color('white')
    ax.spines['left'].set_color('white')
    ax.spines['right'].set_color('white')
    ax.spines['top'].set_color('white')
    
    # Add annotations
    ax.text(5, 6, "As void radius decreases,\napparent distances increase\naccelerating over time", 
           color='white', ha='center', fontsize=11)
    
    ax.text(5, 4, r"$d_{apparent} = d_{true} \cdot n_{eff} \cdot \sqrt{\frac{R_{initial}}{R_{void}}}$", 
           color='yellow', ha='center', fontsize=14)
    
    # Add title
    ax.set_title("Relationship: Void Size vs. Apparent Distance", color='white', fontsize=14)
    
    # Add explanation
    fig.text(0.5, 0.02, 
              "This graph shows how the apparent distance to objects increases\n"
              "as the central void radius shrinks, creating the illusion of accelerating expansion.", 
              color='white', ha='center', fontsize=10)
    
    # Save the figure
    plt.tight_layout()
    plt.savefig('assets/void_size_vs_distance.png', dpi=150, bbox_inches='tight')
    plt.close()

def generate_tesla_frequencies():
    """Generate the Tesla Frequencies in Gravitational Domains chart"""
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 7), facecolor='black')
    ax.set_facecolor('black')
    
    # Define data for frequency distribution across gravitational domains
    domains = ['Quantum\nRealm', 'Subatomic\nBoundary', 'Planetary\nSystem', 
               'Stellar\nCluster', 'Galactic\nCore', 'Event\nHorizon', 
               'Parent\nUniverse']
    
    # The frequency of Tesla numbers (3,6,9) in each domain (conceptual data)
    tesla_frequency = [18, 27, 36, 45, 63, 81, 36]
    
    # Create bars - with a color gradient
    cmap = cm.get_cmap('viridis')
    colors = [cmap(i/len(domains)) for i in range(len(domains))]
    
    # Event Horizon should stand out
    colors[5] = 'gold'  # Highlight the Event Horizon
    
    # Create the bar chart
    bars = ax.bar(domains, tesla_frequency, color=colors, edgecolor='white', alpha=0.8, width=0.7)
    
    # Add a horizontal line at the Tesla resonance threshold
    ax.axhline(y=36, color='red', linestyle='--', linewidth=2, alpha=0.7)
    ax.text(6.2, 37, "Tesla Resonance Threshold", color='red', ha='right', fontsize=10)
    
    # Add value labels on top of each bar
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{int(height)}', ha='center', va='bottom', color='white', fontsize=10)
    
    # Customize axes
    ax.set_ylabel("Frequency Distribution (conceptual units)", color='white', fontsize=12)
    ax.set_title("Tesla Number (3-6-9) Frequency Distribution\nAcross Gravitational Domains", 
                color='white', fontsize=14)
    
    # Customize ticks and spines
    ax.tick_params(axis='both', colors='white')
    ax.spines['bottom'].set_color('white')
    ax.spines['left'].set_color('white')
    ax.spines['right'].set_color('white')
    ax.spines['top'].set_color('white')
    
    # Add annotations
    ax.text(5, 75, "Event Horizon boundary shows highest\nfrequency of Tesla pattern (3-6-9)\nsuggesting stable tunneling pathways", 
            color='white', ha='center', fontsize=11, bbox=dict(facecolor='black', alpha=0.7, edgecolor='gold'))
    
    # Add explanation
    fig.text(0.5, 0.02, 
              "The distribution of Tesla numbers (3, 6, 9) peaks at the Event Horizon boundary,\n"
              "creating stable frequency pathways for potential gravity tunneling between domains.", 
              color='white', ha='center', fontsize=10)
    
    # Save the figure
    plt.tight_layout()
    plt.savefig('assets/tesla_frequencies.png', dpi=150, bbox_inches='tight')
    plt.close()

def generate_all_visualizations():
    """Generate all static visualizations"""
    # Ensure assets directory exists
    ensure_assets_dir()
    
    # Generate each visualization
    print("Generating Crystal Ball Model visualization...")
    generate_crystal_ball_model()
    
    print("Generating Cosmic Zoom Effect visualization...")
    generate_cosmic_zoom_effect()
    
    print("Generating Recursive Universe Cycle visualization...")
    generate_recursive_universe_cycle()
    
    print("Generating Void Size vs Distance graph...")
    generate_void_size_vs_distance()
    
    print("Generating Tesla Frequencies chart...")
    generate_tesla_frequencies()
    
    print("All visualizations generated successfully!")

if __name__ == "__main__":
    generate_all_visualizations()