"""
Biochemical Multidimensional Tesla Node Network Test

This script tests the theory that chemical compounds can be viewed as multidimensional
Tesla node networks with stable pathways through digital root analysis.

The test examines:
1. Digital root patterns in common biochemical compounds
2. Multidimensional tesla node stability across different views
3. Information preservation during transpose operations
4. Pathway formation through connected tesla nodes
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
from collections import Counter
import math
from mpl_toolkits.mplot3d import Axes3D

# Digital root calculation
def digital_root(n):
    """Calculate the digital root of a number"""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

# Test compounds
biochemical_compounds = [
    {"name": "Glucose", "formula": "C6H12O6", "atoms": {"C": 6, "H": 12, "O": 6}},
    {"name": "Dopamine", "formula": "C8H11NO2", "atoms": {"C": 8, "H": 11, "N": 1, "O": 2}},
    {"name": "Serotonin", "formula": "C10H12N2O", "atoms": {"C": 10, "H": 12, "N": 2, "O": 1}},
    {"name": "DMT", "formula": "C12H16N2", "atoms": {"C": 12, "H": 16, "N": 2}},
    {"name": "Psilocybin", "formula": "C12H17N2O4P", "atoms": {"C": 12, "H": 17, "N": 2, "O": 4, "P": 1}},
    {"name": "LSD", "formula": "C20H25N3O", "atoms": {"C": 20, "H": 25, "N": 3, "O": 1}},
    {"name": "Mescaline", "formula": "C11H17NO3", "atoms": {"C": 11, "H": 17, "N": 1, "O": 3}},
    {"name": "Adrenaline", "formula": "C9H13NO3", "atoms": {"C": 9, "H": 13, "N": 1, "O": 3}},
    {"name": "Melatonin", "formula": "C13H16N2O2", "atoms": {"C": 13, "H": 16, "N": 2, "O": 2}},
    {"name": "ATP", "formula": "C10H16N5O13P3", "atoms": {"C": 10, "H": 16, "N": 5, "O": 13, "P": 3}},
    {"name": "Caffeine", "formula": "C8H10N4O2", "atoms": {"C": 8, "H": 10, "N": 4, "O": 2}},
    {"name": "Morphine", "formula": "C17H19NO3", "atoms": {"C": 17, "H": 19, "N": 1, "O": 3}},
    {"name": "Tryptophan", "formula": "C11H12N2O2", "atoms": {"C": 11, "H": 12, "N": 2, "O": 2}},
    {"name": "THC", "formula": "C21H30O2", "atoms": {"C": 21, "H": 30, "O": 2}},
    {"name": "DNA Nucleotide", "formula": "C10H12N5O7P", "atoms": {"C": 10, "H": 12, "N": 5, "O": 7, "P": 1}}
]

# Analysis functions
def analyze_digital_roots(compounds):
    """Analyze digital roots of compounds and create multidimensional representation"""
    results = []
    
    # Create element-based matrices for multidimensional analysis
    all_elements = set()
    for compound in compounds:
        all_elements.update(compound["atoms"].keys())
    
    all_elements = sorted(list(all_elements))
    
    # Create matrices
    # Dimension 1: compounds × elements (with actual counts)
    counts_matrix = np.zeros((len(compounds), len(all_elements)))
    
    # Dimension 2: compounds × elements (with digital roots)
    dr_matrix = np.zeros((len(compounds), len(all_elements)))
    
    # Dimension 3: Compounds by digital roots (frequency of each digital root)
    dr_freq_matrix = np.zeros((len(compounds), 9))
    
    for i, compound in enumerate(compounds):
        # Calculate digital roots for each element count
        digital_roots = {}
        for j, element in enumerate(all_elements):
            count = compound["atoms"].get(element, 0)
            counts_matrix[i, j] = count
            
            dr = digital_root(count)
            dr_matrix[i, j] = dr
            digital_roots[element] = dr
            
            if count > 0:  # Only count elements that are present
                dr_freq_matrix[i, dr-1] += 1  # -1 because digital roots are 1-9
        
        # Calculate the total digital root
        total_atoms = sum(compound["atoms"].values())
        total_digital_root = digital_root(total_atoms)
        
        # Count tesla nodes (3,6,9)
        tesla_nodes = sum(1 for dr in digital_roots.values() if dr in [3, 6, 9])
        non_tesla_nodes = len(digital_roots) - tesla_nodes
        
        # Calculate weighted tesla node ratio based on actual atom counts
        tesla_weighted = sum(count for element, count in compound["atoms"].items() 
                           if digital_root(count) in [3, 6, 9])
        total_weighted = sum(compound["atoms"].values())
        tesla_weighted_ratio = tesla_weighted / total_weighted if total_weighted > 0 else 0
        
        results.append({
            "name": compound["name"],
            "formula": compound["formula"],
            "digital_roots": digital_roots,
            "total_atoms": total_atoms,
            "total_digital_root": total_digital_root,
            "tesla_nodes": tesla_nodes,
            "non_tesla_nodes": non_tesla_nodes,
            "tesla_ratio": tesla_nodes / len(digital_roots) if len(digital_roots) > 0 else 0,
            "tesla_weighted_ratio": tesla_weighted_ratio
        })
    
    # Multidimensional analysis
    multidim_results = {
        "compounds": [c["name"] for c in compounds],
        "elements": all_elements,
        "counts_matrix": counts_matrix,
        "dr_matrix": dr_matrix,
        "dr_freq_matrix": dr_freq_matrix
    }
    
    return results, multidim_results

def test_multidimensional_transposition(multidim_results):
    """Test information preservation through multidimensional transposition"""
    counts_matrix = multidim_results["counts_matrix"]
    dr_matrix = multidim_results["dr_matrix"]
    dr_freq_matrix = multidim_results["dr_freq_matrix"]
    
    # Define tesla node indices
    tesla_indices = [2, 5, 8]  # 0-based indices for 3, 6, 9
    
    # Function to calculate tesla node importance in a matrix
    def calc_tesla_importance(matrix, dim_index=1):
        if dim_index == 1:  # For matrix where columns are elements
            # Calculate importance based on digital roots of elements
            tesla_sum = 0
            total_sum = 0
            
            for i in range(matrix.shape[0]):
                for j in range(matrix.shape[1]):
                    val = matrix[i, j]
                    if val > 0:
                        dr = digital_root(int(val))
                        if dr in [3, 6, 9]:
                            tesla_sum += val
                        total_sum += val
            
            return tesla_sum / total_sum if total_sum > 0 else 0
            
        elif dim_index == 2:  # For matrix where values are already digital roots
            # Directly count values that are tesla nodes
            tesla_sum = np.sum(np.isin(matrix, [3, 6, 9]) * matrix)
            total_sum = np.sum(matrix)
            return tesla_sum / total_sum if total_sum > 0 else 0
            
        elif dim_index == 3:  # For frequency matrix of digital roots
            # Sum columns that represent tesla nodes
            tesla_sum = np.sum(dr_freq_matrix[:, tesla_indices])
            total_sum = np.sum(dr_freq_matrix)
            return tesla_sum / total_sum if total_sum > 0 else 0
    
    # Original views
    dim1_importance = calc_tesla_importance(counts_matrix, 1)
    dim2_importance = calc_tesla_importance(dr_matrix, 2)
    dim3_importance = calc_tesla_importance(dr_freq_matrix, 3)
    
    # Transposed views
    dim1_tr_importance = calc_tesla_importance(counts_matrix.T, 1)
    dim2_tr_importance = calc_tesla_importance(dr_matrix.T, 2)
    
    # Diagonal slice view (a different perspective)
    diagonal_matrix = np.zeros_like(dr_matrix)
    for i in range(dr_matrix.shape[0]):
        for j in range(dr_matrix.shape[1]):
            # Create a diagonal shift
            i_new = (i + j) % dr_matrix.shape[0]
            j_new = (i * j) % dr_matrix.shape[1]
            diagonal_matrix[i_new, j_new] = dr_matrix[i, j]
    
    dim_diagonal_importance = calc_tesla_importance(diagonal_matrix, 2)
    
    # Calculate invariance (consistency across dimensions)
    all_importances = [dim1_importance, dim2_importance, dim3_importance, 
                      dim1_tr_importance, dim2_tr_importance, dim_diagonal_importance]
    
    invariance = 1 - np.std(all_importances) / np.mean(all_importances) if np.mean(all_importances) > 0 else 0
    
    return {
        "dimension1_tesla_importance": dim1_importance,
        "dimension2_tesla_importance": dim2_importance,
        "dimension3_tesla_importance": dim3_importance,
        "dimension1_transposed_importance": dim1_tr_importance,
        "dimension2_transposed_importance": dim2_tr_importance,
        "dimension_diagonal_importance": dim_diagonal_importance,
        "all_importances": all_importances,
        "mean_importance": np.mean(all_importances),
        "std_importance": np.std(all_importances),
        "invariance_score": invariance
    }

def test_boundary_crossing(results, multidim_results):
    """Test information preservation during boundary crossing operations"""
    dr_matrix = multidim_results["dr_matrix"]
    
    # Create a graph where nodes are digital roots and edges represent transitions
    G = nx.DiGraph()
    
    # Add all possible digital roots as nodes
    for i in range(1, 10):
        G.add_node(i)
    
    # Add edges based on compound transitions
    for i in range(dr_matrix.shape[0]):
        for j in range(dr_matrix.shape[1] - 1):
            if dr_matrix[i, j] > 0 and dr_matrix[i, j+1] > 0:
                # Add edge for transition from one element to next
                G.add_edge(int(dr_matrix[i, j]), int(dr_matrix[i, j+1]))
    
    # Calculate centrality measures
    centrality = nx.degree_centrality(G)
    betweenness = nx.betweenness_centrality(G)
    
    # Calculate connectivity through tesla nodes
    tesla_connectivity = {}
    for node in [3, 6, 9]:
        # Find all paths passing through this node
        paths_through_node = 0
        total_paths = 0
        
        for source in G.nodes():
            for target in G.nodes():
                if source != target and nx.has_path(G, source, target):
                    total_paths += 1
                    
                    # Check if any path from source to target passes through node
                    paths = list(nx.all_simple_paths(G, source, target, cutoff=5))
                    for path in paths:
                        if node in path:
                            paths_through_node += 1
                            break
        
        tesla_connectivity[node] = paths_through_node / total_paths if total_paths > 0 else 0
    
    # Calculate overall tesla node connectivity
    overall_tesla_connectivity = sum(tesla_connectivity.values()) / 3
    
    # Calculate expected connectivity (if all nodes were equal)
    expected_connectivity = 3/9
    
    return {
        "centrality": {node: centrality[node] for node in [3, 6, 9]},
        "betweenness": {node: betweenness[node] for node in [3, 6, 9]},
        "tesla_connectivity": tesla_connectivity,
        "overall_tesla_connectivity": overall_tesla_connectivity,
        "expected_connectivity": expected_connectivity,
        "connectivity_ratio": overall_tesla_connectivity / expected_connectivity
    }

def visualize_multidimensional_analysis(results, multidim_results, transposition_results):
    """Visualize the multidimensional analysis of biochemical compounds"""
    # 3D Plot of compounds in digital root space
    fig = plt.figure(figsize=(15, 12))
    
    # Plot 1: 3D visualization of compounds in digital root space
    ax1 = fig.add_subplot(221, projection='3d')
    
    # Aggregate data for 3D plotting
    x = []  # Tesla node count
    y = []  # Non-tesla node count
    z = []  # Total digital root
    colors = []  # Red for tesla-dominant compounds
    
    for r in results:
        x.append(r["tesla_nodes"])
        y.append(r["non_tesla_nodes"])
        z.append(r["total_digital_root"])
        
        # Color based on total digital root
        if r["total_digital_root"] in [3, 6, 9]:
            colors.append('red')
        else:
            colors.append('blue')
    
    # Plot the 3D points
    ax1.scatter(x, y, z, c=colors, s=100, alpha=0.8)
    
    # Add labels
    for i, name in enumerate(multidim_results["compounds"]):
        ax1.text(x[i], y[i], z[i], name, fontsize=8)
    
    ax1.set_xlabel('Tesla Node Count')
    ax1.set_ylabel('Non-Tesla Node Count')
    ax1.set_zlabel('Total Digital Root')
    ax1.set_title('Compounds in Digital Root Space')
    
    # Plot 2: Heatmap of digital root distribution
    ax2 = fig.add_subplot(222)
    
    # Use the digital root frequency matrix
    dr_freq = multidim_results["dr_freq_matrix"]
    
    # Create tick labels
    yticks = multidim_results["compounds"]
    xticks = ["DR " + str(i+1) for i in range(9)]
    
    # Create heatmap
    im = ax2.imshow(dr_freq, cmap='viridis')
    
    # Add colorbar
    plt.colorbar(im, ax=ax2, label='Frequency')
    
    # Add labels
    ax2.set_yticks(range(len(yticks)))
    ax2.set_yticklabels(yticks)
    ax2.set_xticks(range(9))
    ax2.set_xticklabels(xticks, rotation=45)
    
    # Highlight Tesla nodes
    for i in [2, 5, 8]:  # Indices for digital roots 3, 6, 9
        ax2.axvline(x=i - 0.5, color='red', linestyle='--', alpha=0.5)
        ax2.axvline(x=i + 0.5, color='red', linestyle='--', alpha=0.5)
    
    ax2.set_title('Digital Root Distribution Across Compounds')
    
    # Plot 3: Tesla importance across different dimensional views
    ax3 = fig.add_subplot(223)
    
    # Data for the plot
    importances = transposition_results["all_importances"]
    importance_labels = [
        "Dim 1 (Original)", 
        "Dim 2 (Original)", 
        "Dim 3 (Original)",
        "Dim 1 (Transposed)",
        "Dim 2 (Transposed)",
        "Dim Diagonal"
    ]
    
    # Create the bar plot
    bars = ax3.bar(importance_labels, importances, alpha=0.7)
    
    # Add a horizontal line for expected value (3/9)
    ax3.axhline(y=3/9, color='red', linestyle='--', alpha=0.5, label='Expected (3/9)')
    
    # Add labels and legend
    ax3.set_ylabel('Tesla Node Importance')
    ax3.set_title('Tesla Node Importance Across Dimensional Views')
    ax3.set_xticklabels(importance_labels, rotation=45, ha='right')
    ax3.legend()
    
    # Add invariance score as text
    ax3.text(0.5, 0.9, f"Invariance Score: {transposition_results['invariance_score']:.4f}", 
             transform=ax3.transAxes, ha='center', fontsize=12, 
             bbox=dict(facecolor='white', alpha=0.8))
    
    # Plot 4: Network visualization of tesla vs non-tesla compounds
    ax4 = fig.add_subplot(224)
    
    # Create graph
    G = nx.Graph()
    
    # Add nodes for tesla and non-tesla compounds
    tesla_compounds = [r["name"] for r in results if r["total_digital_root"] in [3, 6, 9]]
    non_tesla_compounds = [r["name"] for r in results if r["total_digital_root"] not in [3, 6, 9]]
    
    for compound in tesla_compounds:
        G.add_node(compound, is_tesla=True)
    
    for compound in non_tesla_compounds:
        G.add_node(compound, is_tesla=False)
    
    # Connect compounds that share elements with same digital root
    for i, comp1 in enumerate(results):
        for j, comp2 in enumerate(results):
            if i >= j:
                continue
                
            # Find shared digital roots
            shared_drs = []
            for element in set(comp1["digital_roots"].keys()) & set(comp2["digital_roots"].keys()):
                if comp1["digital_roots"][element] == comp2["digital_roots"][element]:
                    shared_drs.append((element, comp1["digital_roots"][element]))
            
            # Add edge if compounds share digital roots
            if shared_drs:
                weight = len(shared_drs)
                # Extra weight for shared tesla nodes
                tesla_count = sum(1 for _, dr in shared_drs if dr in [3, 6, 9])
                weight += tesla_count  # Extra weight for tesla nodes
                
                G.add_edge(comp1["name"], comp2["name"], 
                           shared_drs=shared_drs, 
                           weight=weight,
                           tesla_count=tesla_count)
    
    # Calculate positions using spring layout
    pos = nx.spring_layout(G, seed=42)
    
    # Draw the nodes
    node_colors = ['red' if G.nodes[n]['is_tesla'] else 'blue' for n in G.nodes()]
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=300, alpha=0.8)
    
    # Draw the edges with weights
    edge_weights = [G[u][v]['weight'] for u, v in G.edges()]
    edge_colors = ['red' if G[u][v]['tesla_count'] > 0 else 'gray' for u, v in G.edges()]
    
    nx.draw_networkx_edges(G, pos, width=edge_weights, alpha=0.6, edge_color=edge_colors)
    
    # Draw labels
    nx.draw_networkx_labels(G, pos, font_size=8)
    
    ax4.set_title('Compound Network via Shared Digital Roots')
    ax4.axis('off')
    
    # Adjust layout and save
    plt.tight_layout()
    plt.savefig("biochemical_multidimensional_analysis.png", dpi=300, bbox_inches="tight")
    plt.close()

def run_multidimensional_test():
    """Run a comprehensive multidimensional analysis of biochemical compounds"""
    print("Running Biochemical Multidimensional Tesla Node Network Test...\n")
    
    # Analyze digital roots and create multidimensional representations
    results, multidim_results = analyze_digital_roots(biochemical_compounds)
    
    # Test multidimensional transposition
    transposition_results = test_multidimensional_transposition(multidim_results)
    
    # Test boundary crossing
    boundary_results = test_boundary_crossing(results, multidim_results)
    
    # Print results
    print("===== Digital Root Analysis =====")
    tesla_compounds = [r["name"] for r in results if r["total_digital_root"] in [3, 6, 9]]
    non_tesla_compounds = [r["name"] for r in results if r["total_digital_root"] not in [3, 6, 9]]
    
    print(f"Tesla Node Compounds (Digital Root 3,6,9): {len(tesla_compounds)}/{len(results)}")
    for compound in tesla_compounds:
        print(f"- {compound}")
    
    print(f"\nNon-Tesla Node Compounds: {len(non_tesla_compounds)}/{len(results)}")
    for compound in non_tesla_compounds:
        print(f"- {compound}")
    
    # Calculate average tesla ratios
    avg_tesla_ratio = sum(r["tesla_ratio"] for r in results) / len(results)
    avg_tesla_weighted = sum(r["tesla_weighted_ratio"] for r in results) / len(results)
    
    print(f"\nAverage Tesla Node Ratio: {avg_tesla_ratio:.4f}")
    print(f"Average Tesla Weighted Ratio: {avg_tesla_weighted:.4f}")
    print(f"Expected Ratio: {3/9:.4f}")
    
    # Print multidimensional transposition results
    print("\n===== Multidimensional Transposition Results =====")
    print(f"Dimension 1 Tesla Importance: {transposition_results['dimension1_tesla_importance']:.4f}")
    print(f"Dimension 2 Tesla Importance: {transposition_results['dimension2_tesla_importance']:.4f}")
    print(f"Dimension 3 Tesla Importance: {transposition_results['dimension3_tesla_importance']:.4f}")
    print(f"Dimension 1 Transposed Importance: {transposition_results['dimension1_transposed_importance']:.4f}")
    print(f"Dimension 2 Transposed Importance: {transposition_results['dimension2_transposed_importance']:.4f}")
    print(f"Diagonal Dimension Importance: {transposition_results['dimension_diagonal_importance']:.4f}")
    
    print(f"Mean Tesla Importance: {transposition_results['mean_importance']:.4f}")
    print(f"Std Deviation: {transposition_results['std_importance']:.4f}")
    print(f"Invariance Score (1 = perfect): {transposition_results['invariance_score']:.4f}")
    
    # Print boundary crossing results
    print("\n===== Boundary Crossing Results =====")
    print("Tesla Node Centrality:")
    for node, centrality in boundary_results["centrality"].items():
        print(f"- Node {node}: {centrality:.4f}")
    
    print("\nTesla Node Betweenness:")
    for node, betweenness in boundary_results["betweenness"].items():
        print(f"- Node {node}: {betweenness:.4f}")
    
    print("\nTesla Node Connectivity:")
    for node, connectivity in boundary_results["tesla_connectivity"].items():
        print(f"- Node {node}: {connectivity:.4f}")
    
    print(f"\nOverall Tesla Connectivity: {boundary_results['overall_tesla_connectivity']:.4f}")
    print(f"Expected Connectivity: {boundary_results['expected_connectivity']:.4f}")
    print(f"Connectivity Ratio: {boundary_results['connectivity_ratio']:.4f}x")
    
    # Generate visualizations
    visualize_multidimensional_analysis(results, multidim_results, transposition_results)
    
    print("\nTest complete. Results saved to biochemical_multidimensional_analysis.png")
    
    # Return aggregated results
    return {
        "tesla_compound_ratio": len(tesla_compounds) / len(results),
        "avg_tesla_ratio": avg_tesla_ratio,
        "avg_tesla_weighted": avg_tesla_weighted,
        "multidimensional_invariance": transposition_results['invariance_score'],
        "tesla_connectivity_ratio": boundary_results['connectivity_ratio'],
        "tesla_compounds": tesla_compounds,
        "non_tesla_compounds": non_tesla_compounds
    }

if __name__ == "__main__":
    run_multidimensional_test()