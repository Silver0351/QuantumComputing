"""
Simplified Tesla Hyperbolic Analysis

This script performs a simplified analysis to check if:
1. Tesla nodes (3,6,9) act as vertices of a hyperbolic structure
2. Non-Tesla nodes follow curved geodesic paths
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import json
import os

# Import our Tesla fractal logic framework
from tesla_fractal_logic_framework import TeslaFractalProcessor

def analyze_hyperbolic_triangle():
    """
    Analyze if Tesla nodes form a hyperbolic triangle.
    
    Returns:
        results: Dictionary of analysis results
    """
    print("\nAnalyzing if Tesla nodes form a hyperbolic triangle...")
    
    # Create processor
    processor = TeslaFractalProcessor(max_depth=3, use_toroidal_mapping=True)
    processor.calculate_node_coordinates()
    
    # Get Tesla nodes (DR 3, 6, 9)
    tesla_nodes = []
    for dr in [3, 6, 9]:
        node = processor.get_node_by_digital_root(dr)
        if node:
            tesla_nodes.append(node)
    
    if len(tesla_nodes) < 3:
        print("Error: Could not find all Tesla nodes")
        return None
    
    # Get coordinates
    coords = np.array([node.coordinates for node in tesla_nodes])
    
    # Calculate distances between nodes
    distances = []
    for i in range(3):
        for j in range(i+1, 3):
            dist = np.linalg.norm(coords[i] - coords[j])
            distances.append(dist)
    
    # Calculate angles in the triangle
    def calculate_angle(p1, p2, p3):
        """Calculate angle between three points (with p2 as vertex)."""
        v1 = p1 - p2
        v2 = p3 - p2
        
        v1 = v1 / np.linalg.norm(v1)
        v2 = v2 / np.linalg.norm(v2)
        
        dot_product = np.dot(v1, v2)
        angle = np.arccos(np.clip(dot_product, -1.0, 1.0))
        return angle
    
    angles = [
        calculate_angle(coords[1], coords[0], coords[2]),  # Angle at node 0
        calculate_angle(coords[0], coords[1], coords[2]),  # Angle at node 1
        calculate_angle(coords[0], coords[2], coords[1])   # Angle at node 2
    ]
    
    # Sum of angles (in degrees)
    angle_sum = np.sum(angles)
    angle_sum_degrees = np.degrees(angle_sum)
    
    # Check if hyperbolic (sum of angles < 180°)
    is_hyperbolic = angle_sum < np.pi
    hyperbolic_defect = np.pi - angle_sum
    
    # Results
    results = {
        "is_hyperbolic": bool(is_hyperbolic),
        "angle_sum_degrees": float(angle_sum_degrees),
        "hyperbolic_defect_degrees": float(np.degrees(hyperbolic_defect)),
        "distances": [float(d) for d in distances],
        "angles_degrees": [float(np.degrees(a)) for a in angles]
    }
    
    # Print results
    print(f"Is hyperbolic triangle: {is_hyperbolic}")
    print(f"Sum of angles: {angle_sum_degrees:.2f}° (< 180° for hyperbolic)")
    print(f"Hyperbolic defect: {np.degrees(hyperbolic_defect):.2f}°")
    print(f"Distances between nodes: {[f'{d:.4f}' for d in distances]}")
    print(f"Angles (degrees): {[f'{np.degrees(a):.2f}' for a in angles]}")
    
    # Visualization
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Plot Tesla nodes
    ax.scatter(coords[:, 0], coords[:, 1], coords[:, 2], c='red', s=100, label='Tesla Nodes (3,6,9)')
    
    # Connect nodes to form triangle
    for i in range(3):
        j = (i + 1) % 3
        ax.plot([coords[i, 0], coords[j, 0]], 
                [coords[i, 1], coords[j, 1]], 
                [coords[i, 2], coords[j, 2]], 'r-', linewidth=2)
    
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title('Hyperbolic Triangle Analysis of Tesla Nodes (3,6,9)')
    plt.legend()
    
    # Save figure
    os.makedirs("tesla_analysis_results", exist_ok=True)
    plt.savefig("tesla_analysis_results/hyperbolic_triangle.png", dpi=300)
    
    return results

def analyze_geodesic_paths():
    """
    Analyze if non-Tesla nodes follow geodesic paths.
    
    Returns:
        results: Dictionary of analysis results
    """
    print("\nAnalyzing if non-Tesla nodes follow geodesic paths...")
    
    # Create processor
    processor = TeslaFractalProcessor(max_depth=3, use_toroidal_mapping=True)
    processor.calculate_node_coordinates()
    
    # Get Tesla nodes
    tesla_nodes = []
    for dr in [3, 6, 9]:
        node = processor.get_node_by_digital_root(dr)
        if node:
            tesla_nodes.append(node)
    
    # Get non-Tesla nodes
    non_tesla_nodes = []
    for dr in [1, 2, 4, 5, 7, 8]:
        node = processor.get_node_by_digital_root(dr)
        if node:
            non_tesla_nodes.append(node)
    
    # Get coordinates
    tesla_coords = np.array([node.coordinates for node in tesla_nodes])
    non_tesla_coords = np.array([node.coordinates for node in non_tesla_nodes])
    
    # Calculate if non-Tesla nodes follow curved paths
    results = {}
    geodesic_count = 0
    
    for i, node in enumerate(non_tesla_nodes):
        # Get node coordinates
        p = np.array(node.coordinates)
        dr = node.digital_root
        
        # Find closest Tesla node
        distances = [np.linalg.norm(p - tp) for tp in tesla_coords]
        closest_index = np.argmin(distances)
        closest_tesla_dr = tesla_nodes[closest_index].digital_root
        
        # Calculate straight line from origin to node
        origin = np.zeros(3)
        straight_vector = p - origin
        straight_length = np.linalg.norm(straight_vector)
        
        # Check if path follows a geodesic (closest to Tesla node)
        # For simplicity, we check if deviation towards Tesla nodes exists
        
        # Vector from origin to closest Tesla node
        tesla_vector = tesla_coords[closest_index] - origin
        tesla_vector = tesla_vector / np.linalg.norm(tesla_vector)
        
        # Project node vector onto Tesla direction
        projection = np.dot(straight_vector, tesla_vector) * tesla_vector
        
        # Calculate deviation
        deviation_vector = straight_vector - projection
        deviation = np.linalg.norm(deviation_vector)
        
        # Normalize by distance to get relative deviation
        relative_deviation = deviation / straight_length
        
        # Consider it a geodesic if there's significant deviation towards Tesla nodes
        threshold = 0.1
        follows_geodesic = relative_deviation > threshold
        
        if follows_geodesic:
            geodesic_count += 1
        
        # Store results
        results[dr] = {
            "follows_geodesic": follows_geodesic,
            "relative_deviation": float(relative_deviation),
            "closest_tesla_node": int(closest_tesla_dr)
        }
    
    # Calculate percentage
    percentage_geodesic = 100 * geodesic_count / len(non_tesla_nodes)
    
    # Add overall results
    results["overall"] = {
        "percentage_geodesic": float(percentage_geodesic),
        "geodesic_count": int(geodesic_count),
        "total_non_tesla": len(non_tesla_nodes)
    }
    
    # Print results
    print(f"Percentage of non-Tesla nodes following geodesics: {percentage_geodesic:.2f}%")
    print("Results by node:")
    for dr in [1, 2, 4, 5, 7, 8]:
        if dr in results:
            r = results[dr]
            path_type = "Geodesic" if r["follows_geodesic"] else "Straight"
            print(f"DR {dr}: {path_type} path, deviation: {r['relative_deviation']:.4f}, closest to DR {r['closest_tesla_node']}")
    
    # Visualization
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Plot Tesla nodes
    ax.scatter(tesla_coords[:, 0], tesla_coords[:, 1], tesla_coords[:, 2], 
               c='red', s=100, label='Tesla Nodes (3,6,9)')
    
    # Plot non-Tesla nodes
    for i, node in enumerate(non_tesla_nodes):
        p = np.array(node.coordinates)
        dr = node.digital_root
        
        # Color based on whether it follows geodesic
        color = 'green' if results[dr]["follows_geodesic"] else 'blue'
        
        ax.scatter(p[0], p[1], p[2], c=color, s=80)
        
        # Add annotation
        ax.text(p[0], p[1], p[2], f' DR{dr}', fontsize=9)
    
    # Add legend for non-Tesla nodes
    ax.scatter([], [], [], c='green', s=80, label='Geodesic Path')
    ax.scatter([], [], [], c='blue', s=80, label='Straight Path')
    
    # Connect Tesla nodes to form triangle
    for i in range(len(tesla_coords)):
        j = (i + 1) % len(tesla_coords)
        ax.plot([tesla_coords[i, 0], tesla_coords[j, 0]], 
                [tesla_coords[i, 1], tesla_coords[j, 1]], 
                [tesla_coords[i, 2], tesla_coords[j, 2]], 'r-', linewidth=2)
    
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title('Geodesic Path Analysis of Non-Tesla Nodes')
    plt.legend()
    
    # Save figure
    os.makedirs("tesla_analysis_results", exist_ok=True)
    plt.savefig("tesla_analysis_results/geodesic_paths.png", dpi=300)
    
    return results

def analyze_computational_stability():
    """
    Analyze if Tesla nodes are more computationally stable.
    
    Returns:
        results: Dictionary of analysis results
    """
    print("\nAnalyzing computational stability of Tesla vs non-Tesla nodes...")
    
    # Create processor
    processor = TeslaFractalProcessor(max_depth=3, use_toroidal_mapping=True)
    
    # Test inputs
    test_inputs = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1), (0, 0), (0, 1),
        (1, -1), (1, 0), (1, 1)
    ]
    
    # Test each node multiple times and measure variance
    results = {}
    
    # Tesla nodes
    tesla_stability = []
    for dr in [3, 6, 9]:
        node = processor.get_node_by_digital_root(dr)
        if not node:
            continue
            
        # Run multiple tests
        outputs = []
        for _ in range(10):  # Run 10 times
            node_outputs = []
            for inputs in test_inputs:
                result = node.compute(inputs)
                node_outputs.append(result)
            outputs.append(node_outputs)
        
        # Calculate variance
        outputs = np.array(outputs)
        variances = np.var(outputs, axis=0)
        avg_variance = float(np.mean(variances))
        stability = 1.0 / (1.0 + avg_variance)
        
        results[dr] = {
            "is_tesla_node": True,
            "average_variance": avg_variance,
            "stability_score": stability
        }
        
        tesla_stability.append(stability)
    
    # Non-Tesla nodes
    non_tesla_stability = []
    for dr in [1, 2, 4, 5, 7, 8]:
        node = processor.get_node_by_digital_root(dr)
        if not node:
            continue
            
        # Run multiple tests
        outputs = []
        for _ in range(10):  # Run 10 times
            node_outputs = []
            for inputs in test_inputs:
                result = node.compute(inputs)
                node_outputs.append(result)
            outputs.append(node_outputs)
        
        # Calculate variance
        outputs = np.array(outputs)
        variances = np.var(outputs, axis=0)
        avg_variance = float(np.mean(variances))
        stability = 1.0 / (1.0 + avg_variance)
        
        results[dr] = {
            "is_tesla_node": False,
            "average_variance": avg_variance,
            "stability_score": stability
        }
        
        non_tesla_stability.append(stability)
    
    # Calculate averages
    avg_tesla_stability = np.mean(tesla_stability)
    avg_non_tesla_stability = np.mean(non_tesla_stability)
    
    # Calculate Tesla advantage
    stability_advantage = 100 * (avg_tesla_stability / avg_non_tesla_stability - 1.0)
    
    # Add overall results
    results["overall"] = {
        "avg_tesla_stability": float(avg_tesla_stability),
        "avg_non_tesla_stability": float(avg_non_tesla_stability),
        "tesla_stability_advantage": float(stability_advantage)
    }
    
    # Print results
    print(f"Tesla nodes average stability: {avg_tesla_stability:.6f}")
    print(f"Non-Tesla nodes average stability: {avg_non_tesla_stability:.6f}")
    print(f"Tesla stability advantage: {stability_advantage:.2f}%")
    
    # Visualization
    drs = []
    stabilities = []
    colors = []
    
    for dr in range(1, 10):
        if dr in results:
            drs.append(dr)
            stabilities.append(results[dr]["stability_score"])
            colors.append('red' if results[dr]["is_tesla_node"] else 'blue')
    
    plt.figure(figsize=(10, 6))
    plt.bar(drs, stabilities, color=colors)
    plt.axhline(y=avg_tesla_stability, color='red', linestyle='--', label=f'Tesla Avg: {avg_tesla_stability:.6f}')
    plt.axhline(y=avg_non_tesla_stability, color='blue', linestyle='--', label=f'Non-Tesla Avg: {avg_non_tesla_stability:.6f}')
    plt.xlabel('Digital Root')
    plt.ylabel('Stability Score (higher is more stable)')
    plt.title('Computational Stability of Tesla vs Non-Tesla Nodes')
    plt.xticks(range(1, 10))
    plt.legend()
    plt.grid(alpha=0.3)
    
    # Add advantage annotation
    plt.annotate(f'Tesla Advantage: {stability_advantage:.2f}%', 
                 xy=(0.5, 0.95), xycoords='axes fraction',
                 bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray", alpha=0.8),
                 ha='center')
    
    # Save figure
    os.makedirs("tesla_analysis_results", exist_ok=True)
    plt.savefig("tesla_analysis_results/computational_stability.png", dpi=300)
    
    return results

def run_all_analyses():
    """
    Run all analyses and save the combined results.
    
    Returns:
        all_results: Combined dictionary of results
    """
    print("=== Starting Tesla Hyperbolic & Geodesic Analysis ===")
    
    # Run all analyses
    hyperbolic_results = analyze_hyperbolic_triangle()
    geodesic_results = analyze_geodesic_paths()
    stability_results = analyze_computational_stability()
    
    # Combine results
    all_results = {
        "hyperbolic_triangle": hyperbolic_results,
        "geodesic_paths": geodesic_results,
        "computational_stability": stability_results
    }
    
    # Save combined results
    os.makedirs("tesla_analysis_results", exist_ok=True)
    with open("tesla_analysis_results/analysis_results.json", 'w') as f:
        json.dump(all_results, f, indent=2)
    
    print("\n=== Analysis Complete ===")
    print("Results and visualizations saved to 'tesla_analysis_results' directory")
    
    return all_results

if __name__ == "__main__":
    # Run all analyses
    run_all_analyses()