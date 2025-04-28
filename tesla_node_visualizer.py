"""
Tesla Node Visualizer

This script creates visual representations of the Tesla Nodal Hyperbolic Test results,
with particular focus on visualizing the 3,6,9 computational pathways and the
toroidal mapping of these pathways in computational space.
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.colors as mcolors
import matplotlib.cm as cm
from matplotlib.colors import LinearSegmentedColormap
import json
import os
from datetime import datetime

def create_custom_colormap():
    """Create a custom colormap for Tesla node visualization."""
    # Define custom colormap for Tesla node visualization
    # With special emphasis on Tesla node colors
    colors = [
        (0.0, (0.1, 0.1, 0.5)),    # Dark blue for low values
        (0.3, (0.2, 0.2, 0.8)),    # Blue for transitional regions
        (0.33, (0.0, 0.8, 0.0)),   # Green for 3-node regions (33%)
        (0.45, (0.5, 0.5, 1.0)),   # Light blue transition
        (0.66, (0.8, 0.4, 0.0)),   # Orange for 6-node regions (66%)
        (0.8, (1.0, 0.6, 0.6)),    # Pink transition
        (0.99, (1.0, 0.0, 0.0)),   # Red for 9-node regions (99%)
        (1.0, (1.0, 1.0, 1.0))     # White for maximum values
    ]
    
    return LinearSegmentedColormap.from_list('tesla_cmap', colors)

def plot_hyperbolic_logic_results(standard_result, tesla_result, filename=None):
    """
    Plot results from the hyperbolic logic test.
    
    Args:
        standard_result: Results from standard hyperbolic logic
        tesla_result: Results from Tesla-enhanced hyperbolic logic
        filename: Optional filename to save the plot
    """
    fig, axes = plt.subplots(1, 2, figsize=(15, 7))
    
    # Custom colormap
    tesla_cmap = create_custom_colormap()
    
    # Plot standard result
    im1 = axes[0].imshow(standard_result, cmap='viridis')
    axes[0].set_title('Standard Hyperbolic Logic')
    axes[0].set_xlabel('X Input')
    axes[0].set_ylabel('Y Input')
    fig.colorbar(im1, ax=axes[0], label='Computation Result')
    
    # Plot Tesla-enhanced result
    im2 = axes[1].imshow(tesla_result, cmap=tesla_cmap)
    axes[1].set_title('Tesla-Enhanced Hyperbolic Logic')
    axes[1].set_xlabel('X Input')
    axes[1].set_ylabel('Y Input')
    fig.colorbar(im2, ax=axes[1], label='Computation Result')
    
    plt.suptitle('Comparison of Standard vs. Tesla-Enhanced Hyperbolic Logic', fontsize=16)
    plt.tight_layout()
    
    if filename:
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Saved hyperbolic logic visualization to {filename}")
    
    return fig

def plot_differential_equation_results(standard_params, tesla_params, filename=None):
    """
    Plot results from the differential equation test.
    
    Args:
        standard_params: Parameters from standard optimization
        tesla_params: Parameters from Tesla-enhanced optimization
        filename: Optional filename to save the plot
    """
    # Create a parameter space visualization
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Parameter space boundaries
    b_range = np.linspace(0.1, 4.0, 100)
    k_range = np.linspace(0.1, 4.0, 100)
    B, K = np.meshgrid(b_range, k_range)
    
    # Color based on digital root
    digital_roots = np.zeros_like(B, dtype=int)
    for i in range(len(b_range)):
        for j in range(len(k_range)):
            # Calculate digital root of parameters (simplified)
            param_sum = int(abs(B[j, i] * 10) + abs(K[j, i] * 10))
            digital_roots[j, i] = 1 + ((param_sum - 1) % 9) if param_sum > 0 else 0
    
    # Custom colormap for digital roots with emphasis on Tesla nodes
    cmap = plt.cm.get_cmap('tab10', 10)
    tesla_colors = {
        3: 'green',
        6: 'orange',
        9: 'red'
    }
    
    # Create colored mesh by digital root
    im = ax.pcolormesh(B, K, digital_roots, cmap=cmap, alpha=0.5)
    
    # Highlight Tesla node regions
    for tesla_node in [3, 6, 9]:
        mask = digital_roots == tesla_node
        ax.contour(B, K, mask.astype(int), levels=[0.5], colors=[tesla_colors[tesla_node]], linewidths=2)
    
    # Plot the critical damping line
    critical_k = b_range**2 / 4
    ax.plot(b_range, critical_k, 'k--', label='Critical Damping')
    
    # Plot standard and Tesla optimized parameters
    ax.plot(standard_params[0], standard_params[1], 'bo', markersize=10, label='Standard Optimization')
    ax.plot(tesla_params[0], tesla_params[1], 'r*', markersize=12, label='Tesla-Enhanced Optimization')
    
    # Add annotations
    b_std, k_std = standard_params
    b_tesla, k_tesla = tesla_params
    ax.annotate(f"Standard: b={b_std:.2f}, k={k_std:.2f}",
                xy=(b_std, k_std), xytext=(b_std+0.5, k_std+0.5),
                arrowprops=dict(facecolor='blue', shrink=0.05))
    ax.annotate(f"Tesla: b={b_tesla:.2f}, k={k_tesla:.2f}",
                xy=(b_tesla, k_tesla), xytext=(b_tesla-0.5, k_tesla-0.5),
                arrowprops=dict(facecolor='red', shrink=0.05))
    
    # Colorbar for digital roots
    cbar = fig.colorbar(im, ax=ax, ticks=range(10))
    cbar.set_label('Digital Root')
    
    # Add special markers for Tesla nodes
    for i, tesla_node in enumerate([3, 6, 9]):
        y_pos = 0.7 - i * 0.1
        ax.annotate(f"Tesla Node {tesla_node}", xy=(3.5, y_pos), xycoords='data',
                    xytext=(0.85, y_pos), textcoords='axes fraction',
                    backgroundcolor=tesla_colors[tesla_node],
                    color='white', fontweight='bold', 
                    bbox=dict(boxstyle="round,pad=0.3", fc=tesla_colors[tesla_node], ec="none"))
    
    ax.set_xlabel('Damping Parameter (b)')
    ax.set_ylabel('Spring Constant (k)')
    ax.set_title('Differential Equation Parameter Space with Digital Root Mapping')
    ax.legend(loc='upper left')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if filename:
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Saved differential equation visualization to {filename}")
    
    return fig

def plot_toroidal_mapping(torus_standard, torus_tesla, filename=None):
    """
    Plot the toroidal mapping of computational results.
    
    Args:
        torus_standard: Standard toroidal mapping data
        torus_tesla: Tesla-enhanced toroidal mapping data
        filename: Optional filename to save the plot
    """
    if torus_standard is None or torus_tesla is None:
        print("Toroidal data not available. Skipping visualization.")
        return None
    
    fig = plt.figure(figsize=(15, 8))
    
    # Create custom colormap
    tesla_cmap = create_custom_colormap()
    
    # Standard torus
    ax1 = fig.add_subplot(121, projection='3d')
    n = torus_standard.shape[0]
    u = np.linspace(0, 2*np.pi, n)
    v = np.linspace(0, 2*np.pi, n)
    u, v = np.meshgrid(u, v)
    
    # Torus parametrization
    R, r = 3.0, 1.0  # Major and minor radii
    x = (R + r * np.cos(v)) * np.cos(u)
    y = (R + r * np.cos(v)) * np.sin(u)
    z = r * np.sin(v)
    
    # Plot the standard torus
    surf1 = ax1.plot_surface(x, y, z, facecolors=cm.viridis(torus_standard),
                             alpha=0.8, antialiased=True)
    ax1.set_title('Standard Toroidal Mapping')
    ax1.set_box_aspect([1, 1, 1])
    ax1.set_axis_off()
    
    # Tesla-enhanced torus
    ax2 = fig.add_subplot(122, projection='3d')
    
    # Plot the Tesla-enhanced torus
    surf2 = ax2.plot_surface(x, y, z, facecolors=tesla_cmap(torus_tesla),
                             alpha=0.8, antialiased=True)
    ax2.set_title('Tesla-Enhanced Toroidal Mapping')
    ax2.set_box_aspect([1, 1, 1])
    ax2.set_axis_off()
    
    # Mark Tesla nodes on the enhanced torus
    node_positions = {
        9: (0, 0),  # (phi, theta) for 9-node
        3: (0, 2*np.pi/3),  # (phi, theta) for 3-node
        6: (0, 4*np.pi/3)   # (phi, theta) for 6-node
    }
    
    # Convert node positions to (x,y,z) coordinates
    for node, (phi, theta) in node_positions.items():
        # Calculate 3D point
        node_x = (R + r * np.cos(phi)) * np.cos(theta)
        node_y = (R + r * np.cos(phi)) * np.sin(theta)
        node_z = r * np.sin(phi)
        
        # Plot node marker
        if node == 9:
            marker_color = 'red'
            marker_size = 100
        elif node == 6:
            marker_color = 'orange'
            marker_size = 80
        elif node == 3:
            marker_color = 'green'
            marker_size = 60
        
        ax2.scatter([node_x], [node_y], [node_z], 
                    c=marker_color, s=marker_size, label=f'Node {node}',
                    edgecolors='white')
    
    ax2.legend(loc='upper right', bbox_to_anchor=(1.0, 0.9))
    
    plt.suptitle('Toroidal Mapping of Computational Results', fontsize=16)
    plt.tight_layout()
    
    if filename:
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Saved toroidal mapping visualization to {filename}")
    
    return fig

def plot_azimuthal_dependency(azimuth_accuracy, filename=None):
    """
    Plot the azimuthal dependency of computational accuracy.
    
    Args:
        azimuth_accuracy: Array of accuracy values by azimuth
        filename: Optional filename to save the plot
    """
    if azimuth_accuracy is None:
        print("Azimuthal data not available. Skipping visualization.")
        return None
    
    # Create polar plot
    fig, ax = plt.subplots(figsize=(10, 10), subplot_kw={'projection': 'polar'})
    
    # Prepare data
    num_samples = len(azimuth_accuracy)
    theta = np.linspace(0, 2*np.pi, num_samples, endpoint=False)
    
    # Plot accuracy vs. azimuth
    ax.plot(theta, azimuth_accuracy, 'b-', linewidth=2)
    ax.fill(theta, azimuth_accuracy, 'b', alpha=0.3)
    
    # Add Tesla node positions
    tesla_azimuths = {
        9: 0,            # 0 degrees
        3: 2*np.pi/3,    # 120 degrees
        6: 4*np.pi/3     # 240 degrees
    }
    
    # Plot Tesla node positions
    for node, azimuth in tesla_azimuths.items():
        # Calculate accuracy at this azimuth (closest point)
        idx = int((azimuth / (2*np.pi)) * num_samples) % num_samples
        accuracy = azimuth_accuracy[idx]
        
        # Plot marker
        if node == 9:
            marker_color = 'red'
            marker_size = 150
        elif node == 6:
            marker_color = 'orange'
            marker_size = 120
        elif node == 3:
            marker_color = 'green'
            marker_size = 100
        
        ax.scatter([azimuth], [accuracy], c=marker_color, s=marker_size, 
                   label=f'Node {node}', edgecolors='white', zorder=5)
        
        # Add label
        ax.annotate(f"Node {node}", 
                   xy=(azimuth, accuracy),
                   xytext=(azimuth, accuracy + 0.15),
                   textcoords='data',
                   fontsize=12, fontweight='bold',
                   horizontalalignment='center',
                   verticalalignment='bottom')
    
    # Set azimuth (theta) ticks
    ax.set_xticks(np.linspace(0, 2*np.pi, 12, endpoint=False))
    ax.set_xticklabels(['0°', '30°', '60°', '90°', '120°', '150°', '180°', 
                         '210°', '240°', '270°', '300°', '330°'])
    
    # Set radial ticks and limits
    ax.set_ylim(0, 1.5)
    ax.set_yticks([0.25, 0.5, 0.75, 1.0])
    ax.set_yticklabels(['0.25', '0.50', '0.75', '1.00'])
    
    # Add grid
    ax.grid(True, alpha=0.3)
    
    # Title and legends
    ax.set_title('Computational Accuracy by Azimuthal Position', fontsize=16, pad=20)
    ax.legend(loc='upper right', bbox_to_anchor=(1.2, 1.1))
    
    # Add a note about Tesla node positions
    note = "Tesla nodes are positioned at specific\nazimuthal coordinates:\n"
    note += "• Node 9: 0° (due north)\n"
    note += "• Node 3: 120°\n"
    note += "• Node 6: 240°"
    
    plt.figtext(0.02, 0.02, note, fontsize=10, 
                bbox=dict(facecolor='white', alpha=0.8, boxstyle='round,pad=0.5'))
    
    plt.tight_layout()
    
    if filename:
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Saved azimuthal dependency visualization to {filename}")
    
    return fig

def plot_comparative_results(results, filename=None):
    """
    Create a comparative visualization of test results across configurations.
    
    Args:
        results: Dictionary of test results
        filename: Optional filename to save the plot
    """
    # Extract configuration comparison data
    configs = []
    logic_improvements = []
    diff_eq_improvements = []
    toroidal_improvements = []
    azimuthal_correlations = []
    overall_advantages = []
    
    # Process each configuration
    for config_name, config_results in results.items():
        configs.append(config_name)
        
        if "hyperbolic_logic_results" in config_results and config_results["hyperbolic_logic_results"]:
            logic_improvements.append(config_results["hyperbolic_logic_results"][-1]["improvement_percentage"])
        else:
            logic_improvements.append(0)
        
        if "differential_equation_results" in config_results and config_results["differential_equation_results"]:
            diff_eq_improvements.append(config_results["differential_equation_results"][-1]["improvement_percentage"])
        else:
            diff_eq_improvements.append(0)
        
        if "toroidal_mapping_results" in config_results and config_results["toroidal_mapping_results"]:
            toroidal_improvements.append(config_results["toroidal_mapping_results"][-1]["improvement_percentage"])
        else:
            toroidal_improvements.append(0)
        
        if "azimuthal_dependency_results" in config_results and config_results["azimuthal_dependency_results"]:
            # Convert correlation to percentage for consistency
            correlation = config_results["azimuthal_dependency_results"][-1]["tesla_node_correlation"]
            azimuthal_correlations.append(correlation * 100)
        else:
            azimuthal_correlations.append(0)
        
        if "comparative_accuracy" in config_results and "overall_tesla_advantage" in config_results["comparative_accuracy"]:
            overall_advantages.append(config_results["comparative_accuracy"]["overall_tesla_advantage"])
        else:
            overall_advantages.append(0)
    
    # Create plot
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Set width of bars
    bar_width = 0.15
    index = np.arange(len(configs))
    
    # Plot bars for each metric
    bars1 = ax.bar(index - 2*bar_width, logic_improvements, bar_width, 
                  label='Logic Improvement (%)', color='blue')
    bars2 = ax.bar(index - bar_width, diff_eq_improvements, bar_width,
                  label='Differential Equation Improvement (%)', color='green')
    bars3 = ax.bar(index, toroidal_improvements, bar_width,
                  label='Toroidal Mapping Improvement (%)', color='orange')
    bars4 = ax.bar(index + bar_width, azimuthal_correlations, bar_width,
                  label='Azimuthal Correlation (%)', color='purple')
    bars5 = ax.bar(index + 2*bar_width, overall_advantages, bar_width,
                  label='Overall Advantage (%)', color='red')
    
    # Add labels and title
    ax.set_xlabel('Configuration')
    ax.set_ylabel('Improvement / Correlation (%)')
    ax.set_title('Tesla Node Advantage Across Configurations')
    ax.set_xticks(index)
    ax.set_xticklabels(configs, rotation=45, ha='right')
    ax.legend()
    
    # Add value labels above bars
    def add_labels(bars):
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'{height:.1f}%',
                        xy=(bar.get_x() + bar.get_width()/2, height),
                        xytext=(0, 3),  # 3 points vertical offset
                        textcoords="offset points",
                        ha='center', va='bottom',
                        fontsize=8)
    
    add_labels(bars1)
    add_labels(bars2)
    add_labels(bars3)
    add_labels(bars4)
    add_labels(bars5)
    
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    
    if filename:
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Saved comparative results visualization to {filename}")
    
    return fig

def analyze_and_visualize_results():
    """
    Load test results, analyze them, and create visualizations.
    """
    print("Analyzing and visualizing Tesla Nodal Hyperbolic Test results...")
    
    # Create output directory
    output_dir = "tesla_test_visualizations"
    os.makedirs(output_dir, exist_ok=True)
    
    # Load result files
    result_files = {
        "All Features": "results_all_features.json",
        "No Tesla Nodes": "results_no_tesla.json",
        "No Toroidal Mapping": "results_no_torus.json",
        "No Azimuthal Alignment": "results_no_azimuth.json"
    }
    
    all_results = {}
    for config_name, file_path in result_files.items():
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                all_results[config_name] = json.load(f)
    
    # Check if we have the primary results file
    if "All Features" not in all_results:
        print("Primary results file 'results_all_features.json' not found.")
        return
    
    # Get primary results
    results = all_results["All Features"]
    
    # Create individual visualizations
    
    # 1. Hyperbolic Logic Test Visualization
    if results.get("_standard_logic") and results.get("_tesla_logic"):
        fig1 = plot_hyperbolic_logic_results(
            results["_standard_logic"],
            results["_tesla_logic"],
            os.path.join(output_dir, "hyperbolic_logic_visualization.png")
        )
    
    # 2. Differential Equation Test Visualization
    if results.get("differential_equation_results") and results["differential_equation_results"]:
        differential_results = results["differential_equation_results"][-1]
        fig2 = plot_differential_equation_results(
            differential_results["standard_parameters"],
            differential_results["tesla_parameters"],
            os.path.join(output_dir, "differential_equation_visualization.png")
        )
    
    # 3. Toroidal Mapping Visualization
    if results.get("_torus_standard") and results.get("_torus_tesla"):
        fig3 = plot_toroidal_mapping(
            results["_torus_standard"],
            results["_torus_tesla"],
            os.path.join(output_dir, "toroidal_mapping_visualization.png")
        )
    
    # 4. Azimuthal Dependency Visualization
    if results.get("azimuthal_dependency_results") and results["azimuthal_dependency_results"]:
        azimuth_data = results["azimuthal_dependency_results"][-1]
        if "accuracy_by_azimuth" in azimuth_data:
            # Convert dictionary to array
            azimuth_values = np.array([
                azimuth_data["accuracy_by_azimuth"].get(f"{i*10}_degrees", 0)
                for i in range(36)  # 0 to 350 degrees in 10-degree increments
            ])
            fig4 = plot_azimuthal_dependency(
                azimuth_values,
                os.path.join(output_dir, "azimuthal_dependency_visualization.png")
            )
    
    # 5. Comparative Results Visualization
    if all_results:
        fig5 = plot_comparative_results(
            all_results,
            os.path.join(output_dir, "comparative_results_visualization.png")
        )
    
    print(f"Visualizations created in {output_dir}")

if __name__ == "__main__":
    analyze_and_visualize_results()