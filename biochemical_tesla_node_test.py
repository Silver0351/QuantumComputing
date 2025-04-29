"""
Biochemical Tesla Node Network Test

This script tests the theory that chemical compounds can be viewed as multidimensional
Tesla node networks with stable pathways through digital root analysis.

The test examines:
1. Digital root patterns in common biochemical compounds
2. Distribution of Tesla nodes (3,6,9) vs other nodes
3. Network connectivity through Tesla nodes
4. Multidimensional information transposition
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
from collections import Counter
import math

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
    {"name": "Oxytocin", "formula": "C43H66N12O12S2", "atoms": {"C": 43, "H": 66, "N": 12, "O": 12, "S": 2}},
    {"name": "Insulin", "formula": "C257H383N65O77S6", "atoms": {"C": 257, "H": 383, "N": 65, "O": 77, "S": 6}},
    {"name": "DNA Nucleotide", "formula": "C10H12N5O7P", "atoms": {"C": 10, "H": 12, "N": 5, "O": 7, "P": 1}}
]

# Analysis functions
def analyze_digital_roots(compounds):
    """Analyze digital roots of compounds"""
    results = []
    
    for compound in compounds:
        # Calculate digital roots for each element count
        digital_roots = {element: digital_root(count) for element, count in compound["atoms"].items()}
        
        # Calculate the total digital root
        total_atoms = sum(compound["atoms"].values())
        total_digital_root = digital_root(total_atoms)
        
        # Count tesla nodes (3,6,9)
        tesla_nodes = sum(1 for dr in digital_roots.values() if dr in [3, 6, 9])
        non_tesla_nodes = len(digital_roots) - tesla_nodes
        
        results.append({
            "name": compound["name"],
            "formula": compound["formula"],
            "digital_roots": digital_roots,
            "total_atoms": total_atoms,
            "total_digital_root": total_digital_root,
            "tesla_nodes": tesla_nodes,
            "non_tesla_nodes": non_tesla_nodes,
            "tesla_ratio": tesla_nodes / len(digital_roots) if len(digital_roots) > 0 else 0
        })
    
    return results

def create_compound_network(compounds_data):
    """Create a network of compounds based on digital root connections"""
    G = nx.Graph()
    
    # Add nodes for each compound
    for compound in compounds_data:
        G.add_node(compound["name"], 
                   formula=compound["formula"],
                   digital_roots=compound["digital_roots"],
                   total_digital_root=compound["total_digital_root"],
                   tesla_ratio=compound["tesla_ratio"])
    
    # Connect compounds that share tesla nodes (3,6,9)
    for i, compound1 in enumerate(compounds_data):
        for j, compound2 in enumerate(compounds_data):
            if i >= j:
                continue
                
            # Find shared tesla nodes
            shared_tesla_nodes = []
            
            for element1, dr1 in compound1["digital_roots"].items():
                if dr1 in [3, 6, 9]:
                    for element2, dr2 in compound2["digital_roots"].items():
                        if element1 == element2 and dr2 == dr1:
                            shared_tesla_nodes.append((element1, dr1))
            
            # Connect if they share tesla nodes
            if shared_tesla_nodes:
                G.add_edge(compound1["name"], compound2["name"], 
                           shared_tesla_nodes=shared_tesla_nodes,
                           weight=len(shared_tesla_nodes))
    
    return G

def visualize_dimensions(compounds_data):
    """Visualize multidimensional tesla node structure"""
    
    # Create a matrix where each row is a compound and each column is a potential digital root (1-9)
    matrix = np.zeros((len(compounds_data), 9))
    
    for i, compound in enumerate(compounds_data):
        # Count occurrences of each digital root
        root_counts = Counter(compound["digital_roots"].values())
        
        # Fill in the matrix
        for root, count in root_counts.items():
            if 1 <= root <= 9:  # Ensure root is in valid range
                matrix[i, root-1] = count
    
    # Analyze tesla nodes vs other nodes across dimensions
    tesla_indices = [2, 5, 8]  # 0-based indices for 3, 6, 9
    other_indices = [0, 1, 3, 4, 6, 7]  # Indices for non-tesla nodes
    
    # Calculate dimensional properties
    tesla_presence = np.sum(matrix[:, tesla_indices] > 0) / (len(compounds_data) * 3)
    other_presence = np.sum(matrix[:, other_indices] > 0) / (len(compounds_data) * 6)
    
    tesla_connectivity = np.sum(matrix[:, tesla_indices]) / (np.sum(matrix) or 1)
    theoretical_tesla_connectivity = 3/9  # Expected if evenly distributed
    
    return {
        "matrix": matrix,
        "tesla_presence": tesla_presence,
        "other_presence": other_presence,
        "tesla_connectivity": tesla_connectivity,
        "theoretical_tesla_connectivity": theoretical_tesla_connectivity,
        "tesla_overrepresentation": tesla_connectivity / theoretical_tesla_connectivity
    }

def test_multidimensional_transposition(matrix):
    """Test if the matrix can be viewed from multiple dimensions while maintaining tesla node structure"""
    # Original dimension (compounds × digital roots)
    original = matrix.copy()
    
    # Transpose dimension (digital roots × compounds)
    transpose1 = matrix.T
    
    # Create additional dimensional views
    # Dimension 3: Diagonal slices
    diagonal_view = np.zeros((9, min(9, len(matrix))))
    for i in range(9):
        for j in range(min(9, len(matrix))):
            if i + j < len(matrix):
                diagonal_view[i, j] = matrix[i + j, i] if i < 9 else 0
    
    # Test invariance of tesla nodes across dimensions
    def tesla_node_importance(m):
        tesla_indices = [2, 5, 8]  # 0-based indices for 3, 6, 9
        tesla_sum = np.sum(m[tesla_indices, :]) if m.shape[0] > 8 else np.sum(m[:, tesla_indices])
        total_sum = np.sum(m)
        return tesla_sum / total_sum if total_sum else 0
    
    original_importance = tesla_node_importance(original)
    transpose_importance = tesla_node_importance(transpose1)
    diagonal_importance = tesla_node_importance(diagonal_view)
    
    return {
        "original_importance": original_importance,
        "transpose_importance": transpose_importance,
        "diagonal_importance": diagonal_importance,
        "variance": np.var([original_importance, transpose_importance, diagonal_importance]),
        "invariance_score": 1 - np.var([original_importance, transpose_importance, diagonal_importance])
    }

def run_test():
    """Run the full biochemical tesla node test"""
    print("Running Biochemical Tesla Node Network Test...")
    
    # Analyze digital roots
    results = analyze_digital_roots(biochemical_compounds)
    
    # Analyze tesla node distribution
    tesla_ratios = [r["tesla_ratio"] for r in results]
    avg_tesla_ratio = sum(tesla_ratios) / len(tesla_ratios)
    expected_tesla_ratio = 3/9  # Expected if evenly distributed
    
    print(f"\nTesla Node Analysis Results:")
    print(f"Average Tesla Node Ratio: {avg_tesla_ratio:.4f}")
    print(f"Expected Tesla Node Ratio: {expected_tesla_ratio:.4f}")
    print(f"Tesla Node Overrepresentation: {avg_tesla_ratio/expected_tesla_ratio:.4f}x\n")
    
    # Create network
    G = create_compound_network(results)
    
    # Network metrics
    tesla_connected_compounds = sum(1 for n, d in G.degree() if d > 0)
    avg_connections = sum(d for n, d in G.degree()) / len(G.nodes())
    
    print(f"Network Analysis Results:")
    print(f"Total Compounds: {len(G.nodes())}")
    print(f"Connected via Tesla Nodes: {tesla_connected_compounds}")
    print(f"Average Connections: {avg_connections:.2f}\n")
    
    # Multidimensional analysis
    dim_results = visualize_dimensions(results)
    
    print(f"Multidimensional Analysis Results:")
    print(f"Tesla Node Presence: {dim_results['tesla_presence']:.4f}")
    print(f"Non-Tesla Node Presence: {dim_results['other_presence']:.4f}")
    print(f"Tesla Node Connectivity: {dim_results['tesla_connectivity']:.4f}")
    print(f"Expected Tesla Node Connectivity: {dim_results['theoretical_tesla_connectivity']:.4f}")
    print(f"Tesla Node Overrepresentation: {dim_results['tesla_overrepresentation']:.4f}x\n")
    
    # Test transposition
    transposition = test_multidimensional_transposition(dim_results["matrix"])
    
    print(f"Multidimensional Transposition Test:")
    print(f"Original Dimension Tesla Importance: {transposition['original_importance']:.4f}")
    print(f"Transpose Dimension Tesla Importance: {transposition['transpose_importance']:.4f}")
    print(f"Diagonal Dimension Tesla Importance: {transposition['diagonal_importance']:.4f}")
    print(f"Variance Across Dimensions: {transposition['variance']:.6f}")
    print(f"Invariance Score (1 = perfect): {transposition['invariance_score']:.4f}\n")
    
    # Visualization
    plt.figure(figsize=(12, 10))
    pos = nx.spring_layout(G, seed=42)
    
    # Node colors based on total digital root
    node_colors = []
    for node in G.nodes():
        dr = G.nodes[node]["total_digital_root"]
        if dr in [3, 6, 9]:
            node_colors.append("red")  # Tesla nodes
        else:
            node_colors.append("blue")  # Non-Tesla nodes
    
    # Edge weights based on number of shared tesla nodes
    edge_weights = [G[u][v]["weight"] * 2 for u, v in G.edges()]
    
    # Draw the network
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=700, alpha=0.8)
    nx.draw_networkx_edges(G, pos, width=edge_weights, alpha=0.5)
    nx.draw_networkx_labels(G, pos, font_size=10, font_family="sans-serif")
    
    plt.title("Biochemical Compound Network via Tesla Nodes (3,6,9)", fontsize=16)
    plt.axis("off")
    
    # Save figure
    plt.savefig("biochemical_tesla_network.png", dpi=300, bbox_inches="tight")
    plt.close()
    
    # Create a summary of tesla vs non-tesla node compounds
    tesla_compounds = [r["name"] for r in results if r["total_digital_root"] in [3, 6, 9]]
    non_tesla_compounds = [r["name"] for r in results if r["total_digital_root"] not in [3, 6, 9]]
    
    print(f"Tesla Node Compounds (Digital Root 3,6,9):")
    for compound in tesla_compounds:
        print(f"- {compound}")
    
    print(f"\nNon-Tesla Node Compounds:")
    for compound in non_tesla_compounds:
        print(f"- {compound}")
    
    print("\nTest complete. Results saved to biochemical_tesla_network.png")
    
    # Return aggregated results
    return {
        "tesla_ratio": avg_tesla_ratio,
        "tesla_overrepresentation": avg_tesla_ratio/expected_tesla_ratio,
        "tesla_connected_ratio": tesla_connected_compounds / len(G.nodes()),
        "avg_connections": avg_connections,
        "multidimensional_tesla_overrepresentation": dim_results["tesla_overrepresentation"],
        "multidimensional_invariance": transposition["invariance_score"],
        "tesla_compounds": tesla_compounds,
        "non_tesla_compounds": non_tesla_compounds
    }

if __name__ == "__main__":
    run_test()