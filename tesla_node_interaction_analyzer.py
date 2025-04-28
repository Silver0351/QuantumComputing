"""
Tesla Node Interaction Analyzer

This advanced framework analyzes the interactions between the 9 digital root nodes
to discover the underlying logic that governs their interactions. It tests various
parameter configurations and measures their impact on computational accuracy and efficiency.

Key features:
1. Node interaction matrix analysis - how each node affects others
2. Parameter optimization for each node
3. Pathway efficiency analysis across varied computational tasks
4. Comparative metrics with standard computation
5. Statistical significance testing of Tesla nodal advantages

The goal is to produce empirical evidence of how the 9-node system functions
and identify optimal configurations for different computational tasks.
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.gridspec as gridspec
from matplotlib.colors import LinearSegmentedColormap
from scipy import stats, optimize, interpolate
import json
import time
import os
from datetime import datetime
from itertools import product, combinations, permutations
import pandas as pd
import seaborn as sns
from tqdm import tqdm

# Import our Tesla Vortex Logic framework
from tesla_vortex_logic_framework import (
    TeslaVortexLogicProcessor, 
    TeslaDigitalRootGate,
    CompletionGate,
    ResonanceGate,
    StructureGate
)

class NodeInteractionMatrix:
    """Analyzer for interactions between digital root nodes."""
    
    def __init__(self, processor=None):
        """
        Initialize the Node Interaction Matrix analyzer.
        
        Args:
            processor: Optional TeslaVortexLogicProcessor instance
        """
        # Create a processor if none provided
        if processor is None:
            self.processor = TeslaVortexLogicProcessor(
                use_quantum_effects=False,
                use_toroidal_pathways=True,
                optimize_tesla_nodes=True
            )
        else:
            self.processor = processor
        
        # Initialize interaction matrix
        self.interaction_matrix = np.zeros((9, 9))
        self.synergy_scores = np.zeros((9, 9))
        self.pathway_efficiency = {}
        
        # Define test cases for interaction analysis
        self.test_inputs = []
        for x in [-1, -0.5, 0, 0.5, 1]:
            for y in [-1, -0.5, 0, 0.5, 1]:
                self.test_inputs.append((x, y))
        
        # Metrics storage
        self.metrics = {
            "interaction_strength": {},
            "tesla_advantage": {},
            "pathway_efficiency": {},
            "parameter_sensitivity": {},
            "statistical_significance": {}
        }
    
    def _calculate_interaction_strength(self, node1, node2, num_samples=25):
        """
        Calculate the interaction strength between two nodes.
        
        Args:
            node1: First node digital root (1-9)
            node2: Second node digital root (1-9)
            num_samples: Number of test samples to use
            
        Returns:
            interaction_strength: Measure of how strongly these nodes interact
        """
        # When nodes are processed in sequence, interaction strength measures
        # how much the second node modifies the output of the first
        
        results_combined = []
        results_node1 = []
        
        # Sample random inputs
        np.random.seed(42)  # For reproducibility
        for _ in range(num_samples):
            x = np.random.uniform(-1, 1)
            y = np.random.uniform(-1, 1)
            inputs = (x, y)
            
            # Process with node1 only
            result_node1 = self.processor.compute(inputs, [node1])
            results_node1.append(result_node1)
            
            # Process with node1 followed by node2
            result_combined = self.processor.compute(inputs, [node1, node2])
            results_combined.append(result_combined)
        
        # Calculate correlation between the two result sets
        correlation, _ = stats.pearsonr(results_node1, results_combined)
        
        # Calculate difference magnitude
        diff_magnitude = np.mean(np.abs(np.array(results_combined) - np.array(results_node1)))
        
        # Interaction strength is based on how different the combined output is
        # from the first node's output alone (inverse of correlation)
        interaction_strength = diff_magnitude * (1.0 - abs(correlation))
        
        return interaction_strength
    
    def _calculate_synergy_score(self, node1, node2, target_operation='AND'):
        """
        Calculate how effectively two nodes work together to perform a target operation.
        
        Args:
            node1: First node digital root (1-9)
            node2: Second node digital root (1-9)
            target_operation: Target logical operation
            
        Returns:
            synergy_score: How well the nodes work together (higher is better)
        """
        correct_count = 0
        total_count = 0
        
        # Standard binary inputs for logic operations
        binary_inputs = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
        
        for inputs in binary_inputs:
            # Process with the two nodes in sequence
            result = self.processor.compute(inputs, [node1, node2])
            
            # Determine expected output for target operation
            x, y = inputs
            x_bit = 1 if x > 0 else 0
            y_bit = 1 if y > 0 else 0
            
            if target_operation == 'AND':
                expected = 1 if (x_bit and y_bit) else -1
            elif target_operation == 'OR':
                expected = 1 if (x_bit or y_bit) else -1
            elif target_operation == 'XOR':
                expected = 1 if (x_bit != y_bit) else -1
            elif target_operation == 'NAND':
                expected = 1 if not (x_bit and y_bit) else -1
            elif target_operation == 'NOR':
                expected = 1 if not (x_bit or y_bit) else -1
            elif target_operation == 'XNOR':
                expected = 1 if (x_bit == y_bit) else -1
            else:
                expected = 0  # Default
            
            # Check if result matches expected (allowing for error margin)
            if abs(result - expected) < 0.3:
                correct_count += 1
                
            total_count += 1
        
        # Synergy score is the accuracy
        synergy_score = correct_count / total_count
        
        return synergy_score
    
    def build_interaction_matrix(self):
        """
        Build the full interaction matrix between all node pairs.
        
        Returns:
            interaction_matrix: 9x9 matrix of interaction strengths
        """
        print("Building interaction matrix between all node pairs...")
        
        # For each pair of nodes, calculate interaction strength
        for i in range(1, 10):
            for j in range(1, 10):
                interaction = self._calculate_interaction_strength(i, j)
                self.interaction_matrix[i-1, j-1] = interaction
                
                # Also calculate synergy scores for basic operations
                synergy = self._calculate_synergy_score(i, j)
                self.synergy_scores[i-1, j-1] = synergy
        
        # Store in metrics
        self.metrics["interaction_strength"]["matrix"] = self.interaction_matrix.tolist()
        self.metrics["interaction_strength"]["synergy"] = self.synergy_scores.tolist()
        
        print("Interaction matrix completed.")
        return self.interaction_matrix
    
    def analyze_pathways(self, max_length=4, num_samples=50):
        """
        Analyze the efficiency of different computational pathways.
        
        Args:
            max_length: Maximum pathway length to consider
            num_samples: Number of random samples to test
            
        Returns:
            pathway_efficiency: Dictionary mapping pathways to their efficiency metrics
        """
        print(f"Analyzing pathway efficiency (max length: {max_length})...")
        
        # Define some common operations to test
        operations = ['AND', 'OR', 'XOR', 'NAND', 'NOR', 'XNOR']
        
        # For each operation, find the most efficient pathway
        for operation in operations:
            print(f"Analyzing pathways for {operation} operation...")
            
            # Generate test cases for this operation
            test_cases = []
            for x in [-1, 1]:
                for y in [-1, 1]:
                    inputs = (x, y)
                    
                    # Calculate expected output
                    x_bit = 1 if x > 0 else 0
                    y_bit = 1 if y > 0 else 0
                    
                    if operation == 'AND':
                        expected = 1 if (x_bit and y_bit) else -1
                    elif operation == 'OR':
                        expected = 1 if (x_bit or y_bit) else -1
                    elif operation == 'XOR':
                        expected = 1 if (x_bit != y_bit) else -1
                    elif operation == 'NAND':
                        expected = 1 if not (x_bit and y_bit) else -1
                    elif operation == 'NOR':
                        expected = 1 if not (x_bit or y_bit) else -1
                    elif operation == 'XNOR':
                        expected = 1 if (x_bit == y_bit) else -1
                    else:
                        expected = 0
                    
                    test_cases.append((inputs, expected))
            
            # Test different pathway lengths
            best_pathways = {}
            
            # First try Tesla-focused pathways (combinations of 3,6,9)
            tesla_nodes = [3, 6, 9]
            
            for length in range(1, max_length + 1):
                best_error = float('inf')
                best_pathway = None
                
                # Try all combinations of Tesla nodes first
                for pathway in product(tesla_nodes, repeat=length):
                    total_error = 0
                    
                    for inputs, expected in test_cases:
                        result = self.processor.compute(inputs, pathway)
                        error = abs(result - expected)
                        total_error += error
                    
                    avg_error = total_error / len(test_cases)
                    
                    if avg_error < best_error:
                        best_error = avg_error
                        best_pathway = pathway
                
                # Now try including other nodes if needed
                if best_error > 0.1:  # If Tesla-only nodes aren't accurate enough
                    # Try a subset of all possible combinations (for efficiency)
                    all_nodes = list(range(1, 10))
                    
                    # Sample random pathways
                    for _ in range(num_samples):
                        pathway = tuple(np.random.choice(all_nodes, length))
                        
                        total_error = 0
                        for inputs, expected in test_cases:
                            result = self.processor.compute(inputs, pathway)
                            error = abs(result - expected)
                            total_error += error
                        
                        avg_error = total_error / len(test_cases)
                        
                        if avg_error < best_error:
                            best_error = avg_error
                            best_pathway = pathway
                
                # Store best pathway for this length
                best_pathways[length] = {
                    "pathway": best_pathway,
                    "error": best_error,
                    "accuracy": 1.0 - (best_error / 2.0)  # Convert error to accuracy
                }
            
            # Determine overall best pathway for this operation
            best_length = min(best_pathways.items(), key=lambda x: x[1]["error"])[0]
            best_overall = best_pathways[best_length]
            
            # Store in results
            self.pathway_efficiency[operation] = {
                "best_pathway": best_overall["pathway"],
                "accuracy": best_overall["accuracy"],
                "error": best_overall["error"],
                "by_length": best_pathways
            }
        
        # Store in metrics
        self.metrics["pathway_efficiency"] = self.pathway_efficiency
        
        print("Pathway analysis completed.")
        return self.pathway_efficiency
    
    def evaluate_tesla_advantage(self, num_trials=100):
        """
        Quantify the computational advantage of Tesla nodes vs. non-Tesla nodes.
        
        Args:
            num_trials: Number of random trials to run
            
        Returns:
            tesla_advantage: Dictionary of comparative metrics
        """
        print(f"Evaluating Tesla node advantage with {num_trials} trials...")
        
        # Create test cases
        test_cases = []
        np.random.seed(42)  # For reproducibility
        
        # Generate random inputs and target outputs
        for _ in range(num_trials):
            x = np.random.uniform(-1, 1)
            y = np.random.uniform(-1, 1)
            inputs = (x, y)
            
            # Random target in [-1, 1]
            target = np.random.uniform(-1, 1)
            
            test_cases.append((inputs, target))
        
        # Test Tesla-only pathways vs. non-Tesla pathways
        tesla_nodes = [3, 6, 9]
        non_tesla_nodes = [1, 2, 4, 5, 7, 8]
        
        tesla_results = []
        non_tesla_results = []
        
        # Try different pathway lengths
        for length in range(1, 4):
            tesla_errors = []
            non_tesla_errors = []
            
            # Test Tesla-only pathways
            for case_inputs, target in test_cases:
                best_error = float('inf')
                
                # Try all combinations of Tesla nodes
                for pathway in product(tesla_nodes, repeat=length):
                    result = self.processor.compute(case_inputs, pathway)
                    error = abs(result - target)
                    
                    if error < best_error:
                        best_error = error
                
                tesla_errors.append(best_error)
            
            # Test non-Tesla pathways
            for case_inputs, target in test_cases:
                best_error = float('inf')
                
                # Try a random subset of non-Tesla combinations for efficiency
                for _ in range(10):  # Try 10 random non-Tesla pathways
                    pathway = tuple(np.random.choice(non_tesla_nodes, length))
                    result = self.processor.compute(case_inputs, pathway)
                    error = abs(result - target)
                    
                    if error < best_error:
                        best_error = error
                
                non_tesla_errors.append(best_error)
            
            # Calculate average errors
            avg_tesla_error = np.mean(tesla_errors)
            avg_non_tesla_error = np.mean(non_tesla_errors)
            
            # Calculate accuracy (inversely related to error)
            tesla_accuracy = 1.0 - (avg_tesla_error / 2.0)  # Normalize to [0,1]
            non_tesla_accuracy = 1.0 - (avg_non_tesla_error / 2.0)
            
            # Calculate advantage
            absolute_advantage = tesla_accuracy - non_tesla_accuracy
            relative_advantage = (tesla_accuracy / non_tesla_accuracy - 1.0) * 100
            
            # Store results
            tesla_results.append({
                "length": length,
                "tesla_accuracy": tesla_accuracy,
                "non_tesla_accuracy": non_tesla_accuracy,
                "absolute_advantage": absolute_advantage,
                "relative_advantage": relative_advantage
            })
        
        # Calculate statistical significance
        # Create combined arrays for t-test
        tesla_combined = []
        non_tesla_combined = []
        
        for case_inputs, target in test_cases:
            # Find best Tesla pathway (length 3)
            best_tesla_error = float('inf')
            for pathway in product(tesla_nodes, repeat=3):
                result = self.processor.compute(case_inputs, pathway)
                error = abs(result - target)
                if error < best_tesla_error:
                    best_tesla_error = error
            
            # Find best non-Tesla pathway (length 3)
            best_non_tesla_error = float('inf')
            for _ in range(10):  # Sample 10 random pathways
                pathway = tuple(np.random.choice(non_tesla_nodes, 3))
                result = self.processor.compute(case_inputs, pathway)
                error = abs(result - target)
                if error < best_non_tesla_error:
                    best_non_tesla_error = error
            
            tesla_combined.append(1.0 - (best_tesla_error / 2.0))  # Convert to accuracy
            non_tesla_combined.append(1.0 - (best_non_tesla_error / 2.0))
        
        # Perform t-test
        t_stat, p_value = stats.ttest_ind(tesla_combined, non_tesla_combined)
        
        # Store advantage metrics
        advantage_metrics = {
            "by_length": tesla_results,
            "overall_advantage": np.mean([r["relative_advantage"] for r in tesla_results]),
            "statistical_significance": {
                "t_statistic": float(t_stat),
                "p_value": float(p_value),
                "significant": float(p_value) < 0.05
            }
        }
        
        # Store in metrics
        self.metrics["tesla_advantage"] = advantage_metrics
        
        print(f"Tesla node advantage evaluation completed.")
        print(f"Overall advantage: {advantage_metrics['overall_advantage']:.2f}%")
        print(f"Statistical significance: p = {p_value:.6f}")
        
        return advantage_metrics
    
    def analyze_parameter_sensitivity(self):
        """
        Analyze how sensitive the system is to different parameter configurations.
        
        Returns:
            sensitivity_metrics: Dictionary of sensitivity metrics
        """
        print("Analyzing parameter sensitivity...")
        
        # Define parameters to test
        parameter_ranges = {
            "resistance_9": np.linspace(0.1, 0.3, 5),   # Resistance for node 9
            "resistance_6": np.linspace(0.3, 0.5, 5),   # Resistance for node 6
            "resistance_3": np.linspace(0.5, 0.7, 5)    # Resistance for node 3
        }
        
        # Define a reference computation to test
        # Use AND operation as reference
        test_inputs = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
        expected_outputs = [-1, -1, -1, 1]  # AND logic
        
        # Test different parameter combinations
        results = []
        
        # Create processor with custom parameters for testing
        test_processor = TeslaVortexLogicProcessor(
            use_quantum_effects=False,
            use_toroidal_pathways=True,
            optimize_tesla_nodes=True
        )
        
        # Get references to gate objects
        gate9 = test_processor.gates[9]  # Completion gate
        gate6 = test_processor.gates[6]  # Resonance gate
        gate3 = test_processor.gates[3]  # Structure gate
        
        # Store original values to restore later
        original_resistance = {
            9: gate9.resistance,
            6: gate6.resistance,
            3: gate3.resistance
        }
        
        # Test combinations of parameters
        for r9 in parameter_ranges["resistance_9"]:
            for r6 in parameter_ranges["resistance_6"]:
                for r3 in parameter_ranges["resistance_3"]:
                    # Set custom resistance values
                    gate9.resistance = r9
                    gate9.efficiency = 1.0 - r9
                    
                    gate6.resistance = r6
                    gate6.efficiency = 1.0 - r6
                    
                    gate3.resistance = r3
                    gate3.efficiency = 1.0 - r3
                    
                    # Test accuracy with AND operation
                    correct = 0
                    for i, inputs in enumerate(test_inputs):
                        # Use node 9 for AND
                        result = test_processor.compute(inputs, [9])
                        expected = expected_outputs[i]
                        
                        if abs(result - expected) < 0.3:
                            correct += 1
                    
                    accuracy = correct / len(test_inputs)
                    
                    # Store results
                    results.append({
                        "resistance_9": r9,
                        "resistance_6": r6,
                        "resistance_3": r3,
                        "accuracy": accuracy
                    })
        
        # Restore original values
        gate9.resistance = original_resistance[9]
        gate9.efficiency = 1.0 - original_resistance[9]
        
        gate6.resistance = original_resistance[6]
        gate6.efficiency = 1.0 - original_resistance[6]
        
        gate3.resistance = original_resistance[3]
        gate3.efficiency = 1.0 - original_resistance[3]
        
        # Find optimal parameter combination
        best_result = max(results, key=lambda x: x["accuracy"])
        
        # Calculate sensitivity metrics
        sensitivity = {
            "resistance_9": [],
            "resistance_6": [],
            "resistance_3": []
        }
        
        # Calculate sensitivity for each parameter
        for param in ["resistance_9", "resistance_6", "resistance_3"]:
            # Group results by parameter value
            param_results = {}
            for r in results:
                val = r[param]
                if val not in param_results:
                    param_results[val] = []
                param_results[val].append(r["accuracy"])
            
            # Calculate average accuracy for each parameter value
            avg_accuracy = {val: np.mean(accs) for val, accs in param_results.items()}
            
            # Calculate min and max accuracy
            min_acc = min(avg_accuracy.values())
            max_acc = max(avg_accuracy.values())
            
            # Calculate sensitivity as range of impact
            param_sensitivity = max_acc - min_acc
            
            # Store with optimal value
            optimal_val = max(avg_accuracy.items(), key=lambda x: x[1])[0]
            
            sensitivity[param] = {
                "sensitivity": param_sensitivity,
                "optimal_value": optimal_val,
                "accuracy_range": [min_acc, max_acc]
            }
        
        # Store metrics
        sensitivity_metrics = {
            "parameter_sensitivity": sensitivity,
            "optimal_parameters": best_result,
            "all_results": results[:10]  # Store just first 10 for brevity
        }
        
        # Store in metrics
        self.metrics["parameter_sensitivity"] = sensitivity_metrics
        
        print("Parameter sensitivity analysis completed.")
        print(f"Optimal parameters: r9={best_result['resistance_9']:.2f}, r6={best_result['resistance_6']:.2f}, r3={best_result['resistance_3']:.2f}")
        
        return sensitivity_metrics
    
    def run_all_analyses(self):
        """
        Run all analyses to comprehensively analyze node interactions.
        
        Returns:
            metrics: Dictionary containing all analysis results
        """
        print("\n=== Starting Tesla Node Interaction Analysis ===\n")
        
        # Run individual analyses
        self.build_interaction_matrix()
        self.analyze_pathways()
        self.evaluate_tesla_advantage()
        self.analyze_parameter_sensitivity()
        
        print("\n=== Tesla Node Interaction Analysis Completed ===\n")
        
        return self.metrics
    
    def visualize_results(self, output_dir="tesla_interaction_visualizations"):
        """
        Create visualizations of all analysis results.
        
        Args:
            output_dir: Directory to save visualizations
        """
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # 1. Interaction Matrix Visualization
        if "interaction_strength" in self.metrics:
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
            
            # Interaction strength heatmap
            interaction_matrix = np.array(self.metrics["interaction_strength"]["matrix"])
            sns.heatmap(interaction_matrix, annot=True, fmt=".2f", cmap="YlGnBu", ax=ax1)
            ax1.set_title("Node Interaction Strength")
            ax1.set_xlabel("Node 2")
            ax1.set_ylabel("Node 1")
            ax1.set_xticklabels(range(1, 10))
            ax1.set_yticklabels(range(1, 10))
            
            # Synergy score heatmap
            synergy_matrix = np.array(self.metrics["interaction_strength"]["synergy"])
            sns.heatmap(synergy_matrix, annot=True, fmt=".2f", cmap="RdYlGn", ax=ax2)
            ax2.set_title("Node Synergy Scores")
            ax2.set_xlabel("Node 2")
            ax2.set_ylabel("Node 1")
            ax2.set_xticklabels(range(1, 10))
            ax2.set_yticklabels(range(1, 10))
            
            plt.tight_layout()
            plt.savefig(os.path.join(output_dir, "interaction_matrix.png"), dpi=300)
            plt.close()
        
        # 2. Pathway Efficiency Visualization
        if "pathway_efficiency" in self.metrics:
            efficiency_data = self.metrics["pathway_efficiency"]
            
            fig, ax = plt.subplots(figsize=(12, 6))
            
            operations = list(efficiency_data.keys())
            accuracies = [efficiency_data[op]["accuracy"] for op in operations]
            
            # Bar chart
            bars = ax.bar(operations, accuracies)
            
            # Color bars based on accuracy
            for i, bar in enumerate(bars):
                if accuracies[i] > 0.9:
                    bar.set_color('green')
                elif accuracies[i] > 0.7:
                    bar.set_color('yellow')
                else:
                    bar.set_color('red')
            
            # Add best pathway annotations
            for i, op in enumerate(operations):
                pathway = efficiency_data[op]["best_pathway"]
                ax.text(i, accuracies[i] + 0.05, 
                        f"Path: {'-'.join(str(n) for n in pathway)}", 
                        ha='center', rotation=90, fontsize=9)
            
            ax.set_ylim(0, 1.2)
            ax.set_title("Optimal Pathway Accuracy by Operation")
            ax.set_ylabel("Accuracy")
            ax.grid(axis='y', alpha=0.3)
            
            plt.tight_layout()
            plt.savefig(os.path.join(output_dir, "pathway_efficiency.png"), dpi=300)
            plt.close()
        
        # 3. Tesla Advantage Visualization
        if "tesla_advantage" in self.metrics:
            advantage_data = self.metrics["tesla_advantage"]
            
            if "by_length" in advantage_data:
                length_data = advantage_data["by_length"]
                
                fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
                
                # Accuracy comparison by pathway length
                lengths = [d["length"] for d in length_data]
                tesla_acc = [d["tesla_accuracy"] for d in length_data]
                non_tesla_acc = [d["non_tesla_accuracy"] for d in length_data]
                
                width = 0.35
                ax1.bar(np.array(lengths) - width/2, tesla_acc, width, label='Tesla Nodes')
                ax1.bar(np.array(lengths) + width/2, non_tesla_acc, width, label='Non-Tesla Nodes')
                
                ax1.set_title("Accuracy Comparison")
                ax1.set_xlabel("Pathway Length")
                ax1.set_ylabel("Accuracy")
                ax1.set_xticks(lengths)
                ax1.set_ylim(0, 1.0)
                ax1.legend()
                ax1.grid(axis='y', alpha=0.3)
                
                # Advantage by pathway length
                advantages = [d["relative_advantage"] for d in length_data]
                
                ax2.bar(lengths, advantages, color='green')
                ax2.axhline(y=0, color='gray', linestyle='-', alpha=0.3)
                
                ax2.set_title("Tesla Node Advantage")
                ax2.set_xlabel("Pathway Length")
                ax2.set_ylabel("Relative Advantage (%)")
                ax2.set_xticks(lengths)
                ax2.grid(axis='y', alpha=0.3)
                
                # Add overall advantage annotation
                overall = advantage_data["overall_advantage"]
                ax2.text(0.5, 0.9, f"Overall: {overall:.1f}%", 
                         transform=ax2.transAxes, ha='center', 
                         bbox=dict(facecolor='white', alpha=0.8))
                
                plt.tight_layout()
                plt.savefig(os.path.join(output_dir, "tesla_advantage.png"), dpi=300)
                plt.close()
                
                # Statistical significance visualization
                if "statistical_significance" in advantage_data:
                    sig_data = advantage_data["statistical_significance"]
                    
                    fig, ax = plt.subplots(figsize=(8, 6))
                    
                    # Simplified visualization showing p-value
                    significance = 0.05  # Standard threshold
                    p_value = sig_data["p_value"]
                    
                    # Create background gradient
                    x = np.linspace(0, 0.1, 100)
                    y = np.ones_like(x)
                    
                    # Gradient coloring
                    colors = np.zeros((100, 4))
                    colors[:, 0] = np.where(x < significance, 0.0, 0.8)  # R
                    colors[:, 1] = np.where(x < significance, 0.7, 0.0)  # G
                    colors[:, 2] = np.where(x < significance, 0.0, 0.0)  # B
                    colors[:, 3] = 0.5  # Alpha
                    
                    # Plot gradient
                    for i in range(len(x)-1):
                        ax.fill_between([x[i], x[i+1]], [0, 0], [y[i], y[i+1]], 
                                        color=colors[i])
                    
                    # Plot threshold line
                    ax.axvline(x=significance, color='black', linestyle='--', 
                              label=f'Threshold (p={significance})')
                    
                    # Plot p-value marker
                    marker_color = 'green' if p_value < significance else 'red'
                    ax.scatter([p_value], [0.5], color=marker_color, s=100, 
                               zorder=5, label=f'p-value: {p_value:.4f}')
                    
                    # Set limits
                    ax.set_xlim(0, 0.1)
                    ax.set_ylim(0, 1)
                    
                    # Remove y-axis
                    ax.set_yticks([])
                    
                    # Add labels and legend
                    ax.set_title("Statistical Significance of Tesla Advantage")
                    ax.set_xlabel("p-value")
                    ax.legend()
                    
                    # Add significance text
                    if p_value < significance:
                        text = "Significant Advantage"
                    else:
                        text = "Non-Significant Advantage"
                    
                    ax.text(0.5, 0.8, text, ha='center', fontsize=14, 
                            bbox=dict(facecolor='white', alpha=0.8),
                            transform=ax.transAxes)
                    
                    plt.tight_layout()
                    plt.savefig(os.path.join(output_dir, "statistical_significance.png"), dpi=300)
                    plt.close()
        
        # 4. Parameter Sensitivity Visualization
        if "parameter_sensitivity" in self.metrics:
            sensitivity_data = self.metrics["parameter_sensitivity"]["parameter_sensitivity"]
            
            fig, ax = plt.subplots(figsize=(10, 6))
            
            # Prepare data
            params = list(sensitivity_data.keys())
            sensitivities = [sensitivity_data[p]["sensitivity"] for p in params]
            optimal_values = [sensitivity_data[p]["optimal_value"] for p in params]
            
            # Parameter sensitivity bars
            bars = ax.bar(params, sensitivities)
            
            # Highlight bars by sensitivity
            for i, bar in enumerate(bars):
                if sensitivities[i] > 0.2:
                    bar.set_color('red')  # High sensitivity
                elif sensitivities[i] > 0.1:
                    bar.set_color('orange')  # Medium
                else:
                    bar.set_color('green')  # Low sensitivity
            
            # Add optimal value annotations
            for i, param in enumerate(params):
                ax.text(i, sensitivities[i] + 0.01, 
                        f"Optimal: {optimal_values[i]:.2f}", 
                        ha='center', fontsize=9)
            
            ax.set_title("Parameter Sensitivity Analysis")
            ax.set_ylabel("Sensitivity (Impact on Accuracy)")
            ax.grid(axis='y', alpha=0.3)
            
            plt.tight_layout()
            plt.savefig(os.path.join(output_dir, "parameter_sensitivity.png"), dpi=300)
            plt.close()
        
        print(f"Visualizations saved to {output_dir}")
    
    def save_results(self, filename=None):
        """Save analysis results to a JSON file."""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"tesla_node_interaction_{timestamp}.json"
        
        # Clean metrics for JSON serialization
        clean_metrics = {}
        
        for category, values in self.metrics.items():
            if isinstance(values, dict):
                clean_metrics[category] = self._clean_for_json(values)
            else:
                clean_metrics[category] = self._clean_for_json(values)
        
        with open(filename, 'w') as f:
            json.dump(clean_metrics, f, indent=2)
            
        print(f"Analysis results saved to {filename}")
        
        return filename
    
    def _clean_for_json(self, obj):
        """Recursively clean objects for JSON serialization."""
        if isinstance(obj, dict):
            return {k: self._clean_for_json(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [self._clean_for_json(item) for item in obj]
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        elif isinstance(obj, (np.int_, np.intc, np.intp, np.int8, np.int16, np.int32, np.int64,
                             np.uint8, np.uint16, np.uint32, np.uint64)):
            return int(obj)
        elif isinstance(obj, (np.float_, np.float16, np.float32, np.float64)):
            return float(obj)
        elif isinstance(obj, (np.complex_, np.complex64, np.complex128)):
            return str(obj)
        elif isinstance(obj, np.bool_):
            return bool(obj)
        else:
            return obj


class OptimalParameterConfigurator:
    """
    Tool for finding optimal parameter configurations for the Tesla Vortex Logic system.
    This configurator helps identify the best resistance/efficiency values for each node
    to maximize computational accuracy and efficiency.
    """
    
    def __init__(self, processor=None):
        """
        Initialize the Parameter Configurator.
        
        Args:
            processor: Optional TeslaVortexLogicProcessor instance
        """
        # Create a processor if none provided
        if processor is None:
            self.processor = TeslaVortexLogicProcessor(
                use_quantum_effects=False,
                use_toroidal_pathways=True,
                optimize_tesla_nodes=True
            )
        else:
            self.processor = processor
        
        # Define optimization search space
        self.parameter_space = {
            # Resistance values for Tesla nodes
            "DR9_resistance": (0.1, 0.4),   # Completion Gate
            "DR6_resistance": (0.3, 0.6),   # Resonance Gate
            "DR3_resistance": (0.5, 0.8),   # Structure Gate
            
            # Resistance values for non-Tesla nodes
            "DR1_resistance": (0.7, 0.9),   # Origin Gate
            "DR2_resistance": (0.7, 0.9),   # Duality Gate
            "DR4_resistance": (0.6, 0.9),   # Stability Gate
            "DR5_resistance": (0.6, 0.9),   # Change Gate
            "DR7_resistance": (0.6, 0.9),   # Reflection Gate
            "DR8_resistance": (0.5, 0.8),   # Recursion Gate
        }
        
        # Test set for optimization
        self.test_set = self._generate_test_set()
        
        # Results storage
        self.results = {
            "optimal_parameters": {},
            "performance_metrics": {},
            "comparative_results": {}
        }
    
    def _generate_test_set(self):
        """
        Generate a test set for parameter optimization.
        
        Returns:
            test_set: List of (inputs, expected_output, operation) tuples
        """
        test_set = []
        
        # Add test cases for basic logical operations
        operations = ['AND', 'OR', 'XOR', 'NAND', 'NOR', 'XNOR']
        
        for operation in operations:
            for x in [-1, 1]:
                for y in [-1, 1]:
                    inputs = (x, y)
                    
                    # Calculate expected output
                    x_bit = 1 if x > 0 else 0
                    y_bit = 1 if y > 0 else 0
                    
                    if operation == 'AND':
                        expected = 1 if (x_bit and y_bit) else -1
                    elif operation == 'OR':
                        expected = 1 if (x_bit or y_bit) else -1
                    elif operation == 'XOR':
                        expected = 1 if (x_bit != y_bit) else -1
                    elif operation == 'NAND':
                        expected = 1 if not (x_bit and y_bit) else -1
                    elif operation == 'NOR':
                        expected = 1 if not (x_bit or y_bit) else -1
                    elif operation == 'XNOR':
                        expected = 1 if (x_bit == y_bit) else -1
                    
                    test_set.append((inputs, expected, operation))
        
        # Add test cases for multi-node pathways
        pathways = {
            'AND': [9],
            'OR': [6],
            'XOR': [5],
            'NAND': [9, 7],
            'NOR': [6, 7],
            'XNOR': [8],
            'BUFFER': [4],
            'DIGITAL_ROOT': [1, 3, 6, 9]
        }
        
        for operation, pathway in pathways.items():
            for x in [-1, -0.5, 0, 0.5, 1]:
                for y in [-1, -0.5, 0, 0.5, 1]:
                    inputs = (x, y)
                    
                    # Use standard processor to calculate "ideal" output
                    std_processor = TeslaVortexLogicProcessor()
                    expected = std_processor.compute(inputs, pathway)
                    
                    test_set.append((inputs, expected, f"{operation}_pathway"))
        
        return test_set
    
    def _objective_function(self, parameters):
        """
        Objective function for optimization.
        
        Args:
            parameters: List of parameter values in order of parameter_space keys
            
        Returns:
            error: Negative accuracy (for minimization)
        """
        # Convert parameters to dictionary
        param_dict = {}
        param_keys = list(self.parameter_space.keys())
        
        for i, key in enumerate(param_keys):
            param_dict[key] = parameters[i]
        
        # Apply parameters to processor
        for dr in range(1, 10):
            gate = self.processor.gates[dr]
            resistance = param_dict[f"DR{dr}_resistance"]
            gate.resistance = resistance
            gate.efficiency = 1.0 - resistance
        
        # Test accuracy
        total_error = 0
        
        for inputs, expected, operation in self.test_set:
            # Use appropriate pathway for the operation
            if operation in ['AND', 'OR', 'XOR', 'NAND', 'NOR', 'XNOR']:
                # Use pre-defined operation mapping
                result = self.processor.compute_logic_operation(operation, inputs)
            elif operation.endswith('_pathway'):
                # Extract base operation name
                base_op = operation.split('_')[0]
                # Use operation-specific pathway
                if base_op == 'AND':
                    pathway = [9]
                elif base_op == 'OR':
                    pathway = [6]
                elif base_op == 'XOR':
                    pathway = [5]
                elif base_op == 'NAND':
                    pathway = [9, 7]
                elif base_op == 'NOR':
                    pathway = [6, 7]
                elif base_op == 'XNOR':
                    pathway = [8]
                elif base_op == 'BUFFER':
                    pathway = [4]
                elif base_op == 'DIGITAL_ROOT':
                    pathway = [1, 3, 6, 9]
                else:
                    pathway = [9]  # Default
                
                result = self.processor.compute(inputs, pathway)
            else:
                # Default to AND
                result = self.processor.compute_logic_operation('AND', inputs)
            
            # Calculate error
            error = abs(result - expected)
            total_error += error
        
        # Average error across all test cases
        avg_error = total_error / len(self.test_set)
        
        # Return negative accuracy (for minimization)
        accuracy = 1.0 - (avg_error / 2.0)  # Normalize to [0,1]
        return -accuracy  # Negative for minimization
    
    def find_optimal_parameters(self):
        """
        Find the optimal parameter configuration.
        
        Returns:
            optimal_params: Dictionary of optimal parameter values
        """
        print("Finding optimal parameter configuration...")
        
        # Extract parameter bounds
        bounds = [self.parameter_space[key] for key in self.parameter_space]
        
        # Initial guess (middle of each range)
        initial_guess = [(b[0] + b[1]) / 2 for b in bounds]
        
        # Run optimization
        result = optimize.differential_evolution(
            self._objective_function,
            bounds,
            maxiter=20,
            popsize=10,
            mutation=(0.5, 1.0),
            recombination=0.7
        )
        
        # Extract optimal parameters
        optimal_values = result.x
        optimal_params = {}
        
        for i, key in enumerate(self.parameter_space.keys()):
            optimal_params[key] = optimal_values[i]
        
        # Calculate accuracy with optimal parameters
        for dr in range(1, 10):
            gate = self.processor.gates[dr]
            resistance = optimal_params[f"DR{dr}_resistance"]
            gate.resistance = resistance
            gate.efficiency = 1.0 - resistance
        
        # Test accuracy
        correct = 0
        total = 0
        
        for inputs, expected, operation in self.test_set:
            if operation in ['AND', 'OR', 'XOR', 'NAND', 'NOR', 'XNOR']:
                result = self.processor.compute_logic_operation(operation, inputs)
            else:
                # Default to AND
                result = self.processor.compute_logic_operation('AND', inputs)
            
            # Check accuracy
            if abs(result - expected) < 0.3:
                correct += 1
            
            total += 1
        
        accuracy = correct / total
        
        # Store results
        self.results["optimal_parameters"] = optimal_params
        self.results["performance_metrics"] = {
            "accuracy": accuracy,
            "optimization_iterations": result.nit,
            "optimization_status": result.message
        }
        
        print(f"Optimal parameter configuration found.")
        print(f"Accuracy with optimal parameters: {accuracy:.2%}")
        
        # Print optimal resistance values
        print("\nOptimal Resistance Values:")
        for dr in range(1, 10):
            resistance = optimal_params[f"DR{dr}_resistance"]
            is_tesla = dr in [3, 6, 9]
            node_type = "Tesla" if is_tesla else "Standard"
            print(f"DR {dr}: {resistance:.3f} ({node_type} Node)")
        
        return optimal_params
    
    def compare_configurations(self):
        """
        Compare optimal configuration with standard configuration.
        
        Returns:
            comparison: Dictionary of comparative results
        """
        print("\nComparing optimal configuration with standard configuration...")
        
        # Save optimal parameters
        optimal_params = self.results["optimal_parameters"]
        
        # Create standard configuration for comparison
        standard_params = {}
        for dr in range(1, 10):
            if dr == 9:
                standard_params[f"DR{dr}_resistance"] = 0.20
            elif dr == 6:
                standard_params[f"DR{dr}_resistance"] = 0.40
            elif dr == 3:
                standard_params[f"DR{dr}_resistance"] = 0.60
            else:
                standard_params[f"DR{dr}_resistance"] = 0.70 + ((dr % 3) * 0.05)
        
        # Test standard configuration
        for dr in range(1, 10):
            gate = self.processor.gates[dr]
            resistance = standard_params[f"DR{dr}_resistance"]
            gate.resistance = resistance
            gate.efficiency = 1.0 - resistance
        
        standard_correct = 0
        standard_total = 0
        
        for inputs, expected, operation in self.test_set:
            if operation in ['AND', 'OR', 'XOR', 'NAND', 'NOR', 'XNOR']:
                result = self.processor.compute_logic_operation(operation, inputs)
            else:
                # Default to AND
                result = self.processor.compute_logic_operation('AND', inputs)
            
            # Check accuracy
            if abs(result - expected) < 0.3:
                standard_correct += 1
            
            standard_total += 1
        
        standard_accuracy = standard_correct / standard_total
        
        # Test optimal configuration
        for dr in range(1, 10):
            gate = self.processor.gates[dr]
            resistance = optimal_params[f"DR{dr}_resistance"]
            gate.resistance = resistance
            gate.efficiency = 1.0 - resistance
        
        optimal_correct = 0
        optimal_total = 0
        
        for inputs, expected, operation in self.test_set:
            if operation in ['AND', 'OR', 'XOR', 'NAND', 'NOR', 'XNOR']:
                result = self.processor.compute_logic_operation(operation, inputs)
            else:
                # Default to AND
                result = self.processor.compute_logic_operation('AND', inputs)
            
            # Check accuracy
            if abs(result - expected) < 0.3:
                optimal_correct += 1
            
            optimal_total += 1
        
        optimal_accuracy = optimal_correct / optimal_total
        
        # Calculate improvement
        absolute_improvement = optimal_accuracy - standard_accuracy
        relative_improvement = ((optimal_accuracy / standard_accuracy) - 1.0) * 100
        
        # Store comparison results
        comparison = {
            "standard_parameters": standard_params,
            "optimal_parameters": optimal_params,
            "standard_accuracy": standard_accuracy,
            "optimal_accuracy": optimal_accuracy,
            "absolute_improvement": absolute_improvement,
            "relative_improvement": relative_improvement
        }
        
        self.results["comparative_results"] = comparison
        
        print(f"Standard configuration accuracy: {standard_accuracy:.2%}")
        print(f"Optimal configuration accuracy: {optimal_accuracy:.2%}")
        print(f"Absolute improvement: {absolute_improvement:.2%}")
        print(f"Relative improvement: {relative_improvement:.2f}%")
        
        return comparison
    
    def visualize_results(self, output_dir="tesla_parameter_visualizations"):
        """
        Create visualizations of optimization results.
        
        Args:
            output_dir: Directory to save visualizations
        """
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # 1. Resistance Value Comparison
        if "optimal_parameters" in self.results and "comparative_results" in self.results:
            optimal_params = self.results["optimal_parameters"]
            standard_params = self.results["comparative_results"]["standard_parameters"]
            
            # Prepare data
            digital_roots = list(range(1, 10))
            optimal_values = [optimal_params[f"DR{dr}_resistance"] for dr in digital_roots]
            standard_values = [standard_params[f"DR{dr}_resistance"] for dr in digital_roots]
            
            fig, ax = plt.subplots(figsize=(12, 6))
            
            # Set width of bars
            width = 0.35
            
            # Plot bars
            bars1 = ax.bar(np.array(digital_roots) - width/2, standard_values, width, 
                          label='Standard Configuration')
            bars2 = ax.bar(np.array(digital_roots) + width/2, optimal_values, width, 
                          label='Optimal Configuration')
            
            # Color Tesla nodes differently
            for i, dr in enumerate(digital_roots):
                if dr in [3, 6, 9]:  # Tesla nodes
                    bars1[i].set_color('red')
                    bars2[i].set_color('darkred')
            
            # Add labels and title
            ax.set_xlabel('Digital Root')
            ax.set_ylabel('Resistance Value')
            ax.set_title('Comparison of Resistance Values')
            ax.set_xticks(digital_roots)
            ax.axhline(y=0.5, color='gray', linestyle='--', alpha=0.3)
            ax.legend()
            
            # Add value labels
            for i, v in enumerate(standard_values):
                ax.text(i+1 - width/2, v + 0.02, f"{v:.2f}", ha='center', fontsize=8)
            
            for i, v in enumerate(optimal_values):
                ax.text(i+1 + width/2, v + 0.02, f"{v:.2f}", ha='center', fontsize=8)
            
            # Add Tesla node indicators
            for i, dr in enumerate(digital_roots):
                if dr in [3, 6, 9]:  # Tesla nodes
                    ax.text(dr, -0.05, "T", ha='center', fontweight='bold', color='red')
            
            plt.grid(axis='y', alpha=0.3)
            plt.tight_layout()
            plt.savefig(os.path.join(output_dir, "resistance_comparison.png"), dpi=300)
            plt.close()
        
        # 2. Accuracy Improvement Visualization
        if "comparative_results" in self.results:
            comparison = self.results["comparative_results"]
            
            fig, ax = plt.subplots(figsize=(8, 6))
            
            # Prepare data
            labels = ['Standard', 'Optimal']
            accuracies = [comparison["standard_accuracy"], comparison["optimal_accuracy"]]
            
            # Plot bars
            bars = ax.bar(labels, accuracies, color=['blue', 'green'])
            
            # Add value labels
            for i, v in enumerate(accuracies):
                ax.text(i, v + 0.02, f"{v:.2%}", ha='center')
            
            # Add improvement annotation
            improvement = comparison["relative_improvement"]
            ax.annotate(f"+{improvement:.2f}%", 
                       xy=(1, accuracies[1]), 
                       xytext=(0.5, accuracies[1] + 0.1),
                       arrowprops=dict(facecolor='black', shrink=0.05),
                       ha='center')
            
            # Add labels and title
            ax.set_ylim(0, 1.2)
            ax.set_ylabel('Accuracy')
            ax.set_title('Accuracy Improvement with Optimal Configuration')
            
            plt.grid(axis='y', alpha=0.3)
            plt.tight_layout()
            plt.savefig(os.path.join(output_dir, "accuracy_improvement.png"), dpi=300)
            plt.close()
        
        print(f"Visualizations saved to {output_dir}")
    
    def save_results(self, filename=None):
        """Save optimization results to a JSON file."""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"tesla_parameter_optimization_{timestamp}.json"
        
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=2)
            
        print(f"Optimization results saved to {filename}")
        
        return filename


def run_comprehensive_analysis():
    """Run a comprehensive analysis of Tesla node interactions and parameter optimization."""
    print("\n=== Starting Comprehensive Tesla Vortex Logic Analysis ===\n")
    
    # 1. Create shared processor
    processor = TeslaVortexLogicProcessor(
        use_quantum_effects=False,
        use_toroidal_pathways=True,
        optimize_tesla_nodes=True
    )
    
    # 2. Run node interaction analysis
    print("\n1. Analyzing Node Interactions:")
    interaction_analyzer = NodeInteractionMatrix(processor)
    interaction_metrics = interaction_analyzer.run_all_analyses()
    interaction_analyzer.save_results("tesla_node_interaction_results.json")
    interaction_analyzer.visualize_results()
    
    # 3. Run parameter optimization
    print("\n2. Optimizing Node Parameters:")
    parameter_optimizer = OptimalParameterConfigurator(processor)
    parameter_optimizer.find_optimal_parameters()
    parameter_optimizer.compare_configurations()
    parameter_optimizer.save_results("tesla_parameter_optimization_results.json")
    parameter_optimizer.visualize_results()
    
    # 4. Summarize findings
    print("\n=== Analysis Summary ===")
    
    # Extract key metrics
    tesla_advantage = interaction_metrics["tesla_advantage"]["overall_advantage"]
    parameter_improvement = parameter_optimizer.results["comparative_results"]["relative_improvement"]
    
    optimal_params = parameter_optimizer.results["optimal_parameters"]
    optimal_tesla_resistance = {
        "DR3": optimal_params["DR3_resistance"],
        "DR6": optimal_params["DR6_resistance"],
        "DR9": optimal_params["DR9_resistance"]
    }
    
    # Calculate efficiency values (inverse of resistance)
    optimal_tesla_efficiency = {
        dr: 1.0 - val for dr, val in optimal_tesla_resistance.items()
    }
    
    # Print summary
    print(f"\nTesla Node Advantage: {tesla_advantage:.2f}%")
    print(f"Parameter Optimization Improvement: {parameter_improvement:.2f}%")
    
    print("\nOptimal Tesla Node Configuration:")
    for dr, res in optimal_tesla_resistance.items():
        eff = optimal_tesla_efficiency[dr]
        print(f"{dr}: Resistance = {res:.3f}, Efficiency = {eff:.3f}")
    
    print("\nKey Interaction Patterns:")
    if "interaction_strength" in interaction_metrics:
        matrix = np.array(interaction_metrics["interaction_strength"]["matrix"])
        
        # Find strongest interactions
        strongest_indices = np.unravel_index(np.argsort(matrix, axis=None)[-5:], matrix.shape)
        strongest_interactions = [(strongest_indices[0][i]+1, strongest_indices[1][i]+1, 
                                  matrix[strongest_indices[0][i], strongest_indices[1][i]]) 
                                 for i in range(len(strongest_indices[0]))]
        
        # Sort by strength (descending)
        strongest_interactions.sort(key=lambda x: x[2], reverse=True)
        
        for i, (node1, node2, strength) in enumerate(strongest_interactions):
            print(f"{i+1}. Nodes {node1}→{node2}: Interaction Strength = {strength:.3f}")
    
    # Most efficient pathways
    if "pathway_efficiency" in interaction_metrics:
        print("\nMost Efficient Pathways for Common Operations:")
        for op, data in interaction_metrics["pathway_efficiency"].items():
            pathway = data["best_pathway"]
            accuracy = data["accuracy"]
            print(f"{op}: {' → '.join(str(n) for n in pathway)} (Accuracy: {accuracy:.2f})")
    
    print("\n=== Comprehensive Analysis Completed ===\n")
    
    return {
        "interaction_metrics": interaction_metrics,
        "optimization_results": parameter_optimizer.results
    }

if __name__ == "__main__":
    # Run the comprehensive analysis
    results = run_comprehensive_analysis()