"""
Generate visualization of useful knots for quantum node distribution
"""
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.colors as mcolors
from matplotlib.patches import Circle, Ellipse, Rectangle, PathPatch
import mpl_toolkits.mplot3d.art3d as art3d
from matplotlib.path import Path

def plot_reef_knot(ax, pos=(1, 1), size=0.8, color='#FF5733'):
    """Plot a reef knot"""
    # Create a stylized reef knot
    x = np.array([0, 0.2, 0.35, 0.5, 0.65, 0.8, 1, 0.8, 0.65, 0.5, 0.35, 0.2, 0])
    y = np.array([0.5, 0.4, 0.6, 0.3, 0.6, 0.4, 0.5, 0.6, 0.4, 0.7, 0.4, 0.6, 0.5])
    
    # Scale and position
    x = x * size + pos[0] - size/2
    y = y * size + pos[1] - size/2
    
    # Plot the knot
    ax.plot(x, y, color=color, linewidth=3)
    
    # Add crossing lines to create the knot effect
    ax.plot([pos[0]-0.15*size, pos[0]+0.15*size], [pos[1]-0.1*size, pos[1]+0.1*size], color=color, linewidth=3)
    ax.plot([pos[0]-0.15*size, pos[0]+0.15*size], [pos[1]+0.1*size, pos[1]-0.1*size], color=color, linewidth=3)
    
    # Add label
    ax.text(pos[0], pos[1]-0.6*size, "Reef Knot", ha='center', va='center', color=color, fontsize=10)
    ax.text(pos[0], pos[1]-0.75*size, "(Perfect Octave 2:1)", ha='center', va='center', color='white', fontsize=8)

def plot_figure_eight(ax, pos=(3, 1), size=0.8, color='#33A1FF'):
    """Plot a figure eight knot"""
    # Generate a figure eight knot
    t = np.linspace(0, 2*np.pi, 100)
    x = np.sin(t) * 0.5
    y = np.sin(2*t) * 0.5
    
    # Scale and position
    x = x * size + pos[0]
    y = y * size + pos[1]
    
    # Plot the knot
    ax.plot(x, y, color=color, linewidth=3)
    
    # Add label
    ax.text(pos[0], pos[1]-0.6*size, "Figure Eight", ha='center', va='center', color=color, fontsize=10)
    ax.text(pos[0], pos[1]-0.75*size, "(Major Third 5:4)", ha='center', va='center', color='white', fontsize=8)

def plot_bowline(ax, pos=(5, 1), size=0.8, color='#33FF57'):
    """Plot a stylized bowline knot"""
    # Create a stylized bowline
    x = np.array([0, 0.3, 0.3, 0.5, 0.7, 0.7, 0.3, 0, 0])
    y = np.array([0, 0, 0.3, 0.5, 0.3, 0, 0, 0, 0.5])
    
    # Add the loop
    loop_t = np.linspace(0, np.pi, 20)
    loop_x = 0.15 * np.cos(loop_t) + 0.15
    loop_y = 0.15 * np.sin(loop_t) + 0.3
    
    x = np.append(x, loop_x)
    y = np.append(y, loop_y)
    
    # Scale and position
    x = x * size + pos[0] - size/2
    y = y * size + pos[1] - size/2
    
    # Plot the knot
    ax.plot(x, y, color=color, linewidth=3)
    
    # Add label
    ax.text(pos[0], pos[1]-0.6*size, "Bowline", ha='center', va='center', color=color, fontsize=10)
    ax.text(pos[0], pos[1]-0.75*size, "(Perfect Fifth 3:2)", ha='center', va='center', color='white', fontsize=8)

def plot_sheet_bend(ax, pos=(1, 3), size=0.8, color='#F033FF'):
    """Plot a stylized sheet bend knot"""
    # Create a stylized sheet bend (similar to bowline but with two ropes)
    x1 = np.array([0, 0.5, 0.5, 0.7])
    y1 = np.array([0.3, 0.3, 0.5, 0.5])
    
    x2 = np.array([0, 0.3, 0.5, 0.7, 0.7])
    y2 = np.array([0.7, 0.7, 0.5, 0.3, 0])
    
    # Scale and position
    x1 = x1 * size + pos[0] - size/2
    y1 = y1 * size + pos[1] - size/2
    x2 = x2 * size + pos[0] - size/2
    y2 = y2 * size + pos[1] - size/2
    
    # Plot the knot
    ax.plot(x1, y1, color=color, linewidth=3)
    ax.plot(x2, y2, color=color, linewidth=3)
    
    # Add crossing lines
    ax.plot([pos[0]+0.1*size, pos[0]+0.3*size], [pos[1]+0.1*size, pos[1]-0.1*size], color=color, linewidth=3)
    
    # Add label
    ax.text(pos[0], pos[1]-0.6*size, "Sheet Bend", ha='center', va='center', color=color, fontsize=10)
    ax.text(pos[0], pos[1]-0.75*size, "(Minor Third 6:5)", ha='center', va='center', color='white', fontsize=8)

def plot_timber_hitch(ax, pos=(3, 3), size=0.8, color='#FFFF33'):
    """Plot a stylized timber hitch knot"""
    # Create a stylized timber hitch
    x = np.array([0, 0.3, 0.3, 0.5, 0.5, 0.3, 0.3, 0.5, 0.7])
    y = np.array([0.5, 0.5, 0.3, 0.3, 0.5, 0.5, 0.7, 0.7, 0.7])
    
    # Scale and position
    x = x * size + pos[0] - size/2
    y = y * size + pos[1] - size/2
    
    # Plot the knot
    ax.plot(x, y, color=color, linewidth=3)
    
    # Add label
    ax.text(pos[0], pos[1]-0.6*size, "Timber Hitch", ha='center', va='center', color=color, fontsize=10)
    ax.text(pos[0], pos[1]-0.75*size, "(Tritone √2:1)", ha='center', va='center', color='white', fontsize=8)

def plot_turks_head(ax, pos=(5, 3), size=0.8, color='#FF00FF'):
    """Plot a stylized turk's head knot"""
    # Create a stylized turk's head (simplified as interweaving circular pattern)
    t = np.linspace(0, 2*np.pi, 100)
    
    # Outer circle
    x1 = 0.4 * np.cos(t)
    y1 = 0.4 * np.sin(t)
    
    # Inner pattern (simplified)
    x2 = 0.25 * np.cos(3*t)
    y2 = 0.25 * np.sin(3*t)
    
    # Scale and position
    x1 = x1 * size + pos[0]
    y1 = y1 * size + pos[1]
    x2 = x2 * size + pos[0]
    y2 = y2 * size + pos[1]
    
    # Plot the knot
    ax.plot(x1, y1, color=color, linewidth=3)
    ax.plot(x2, y2, color=color, linewidth=3)
    
    # Add connecting lines
    for i in range(3):
        angle = i * 2*np.pi/3
        ax.plot([pos[0]+0.25*size*np.cos(angle), pos[0]+0.4*size*np.cos(angle)],
                [pos[1]+0.25*size*np.sin(angle), pos[1]+0.4*size*np.sin(angle)],
                color=color, linewidth=3)
    
    # Add label
    ax.text(pos[0], pos[1]-0.6*size, "Turk's Head", ha='center', va='center', color=color, fontsize=10)
    ax.text(pos[0], pos[1]-0.75*size, "(Complementary Tones)", ha='center', va='center', color='white', fontsize=8)

def create_useful_knots_image():
    """Create and save image of useful knots for quantum node distribution"""
    # Create figure with black background
    fig = plt.figure(figsize=(10, 8), facecolor='black')
    fig.patch.set_facecolor('black')
    ax = fig.add_subplot(111)
    ax.set_facecolor('black')
    
    # Remove axis
    ax.set_axis_off()
    
    # Set limits
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 5)
    
    # Plot the knots
    plot_reef_knot(ax, pos=(1, 1))
    plot_figure_eight(ax, pos=(3, 1))
    plot_bowline(ax, pos=(5, 1))
    plot_sheet_bend(ax, pos=(1, 3))
    plot_timber_hitch(ax, pos=(3, 3))
    plot_turks_head(ax, pos=(5, 3))
    
    # Add title
    ax.text(3, 4.5, "Knot Patterns for Quantum Node Distribution", 
            ha='center', va='center', color='white', fontsize=14)
    
    # Add explanation
    ax.text(3, 4.1, "Each knot pattern corresponds to specific musical relationships and quantum functions", 
            ha='center', va='center', color='white', fontsize=10)
    
    # Save the figure with black background
    plt.savefig("useful_knots.png", facecolor='black', dpi=300, bbox_inches='tight')
    plt.close(fig)
    
    print("Useful knots image created successfully!")

if __name__ == "__main__":
    create_useful_knots_image()