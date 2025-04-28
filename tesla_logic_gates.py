"""
Tesla Logic Gates Pattern Analysis

This script explores the relationship between digital root patterns and logic operations,
aiming to define 9 distinct logic gates based on the Tesla nodal system (3,6,9).

The framework:
1. Analyzes how digital roots affect different logical operations
2. Maps logic gate behavior to specific digital root patterns
3. Identifies unique functional properties of each of the 9 potential gates
4. Tests the gates in combination to understand pattern propagation
"""

import numpy as np
import matplotlib.pyplot as plt
from itertools import product, combinations
import json
from datetime import datetime
import os

class TeslaLogicGateAnalyzer:
    """Framework for analyzing Tesla-based logic gates"""
    
    def __init__(self, resolution=50, focus_on_tesla_nodes=False):
        """
        Initialize the Tesla Logic Gate Analyzer.
        
        Args:
            resolution: Grid resolution for numerical experiments
            focus_on_tesla_nodes: Whether to give special focus to 3,6,9 nodes
        """
        self.resolution = resolution
        self.focus_on_tesla_nodes = focus_on_tesla_nodes
        
        # Define Tesla nodes and all digital roots
        self.tesla_nodes = [3, 6, 9]
        self.all_roots = list(range(1, 10))  # Digital roots 1-9
        
        # Define input space
        self.x = np.linspace(-4, 4, resolution)
        self.y = np.linspace(-4, 4, resolution)
        self.X, self.Y = np.meshgrid(self.x, self.y)
        
        # Create storage for gate behavior analysis
        self.gate_behaviors = {i: {} for i in self.all_roots}
        self.gate_patterns = {i: {} for i in self.all_roots}
        self.pattern_propagation = {}
        
        # Store test results
        self.results = {
            "gate_characteristics": {},
            "pattern_analysis": {},
            "composite_operations": {},
            "error_rates": {}
        }
        
        print(f"Tesla Logic Gate Analyzer initialized with resolution {resolution}")
        print(f"Special focus on Tesla nodes: {focus_on_tesla_nodes}")
    
    def _digital_root(self, n):
        """Calculate the digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _coordinate_to_digital_root(self, x, y):
        """Convert coordinate pair to digital root using summing method."""
        # Use absolute values and scale to get integer coordinates
        x_scaled = abs(int(x * 10))
        y_scaled = abs(int(y * 10))
        
        # Calculate digital root
        return self._digital_root(x_scaled + y_scaled)
    
    def _generate_digital_root_map(self):
        """Generate a map of digital roots across the coordinate space."""
        root_map = np.zeros((self.resolution, self.resolution))
        
        for i in range(self.resolution):
            for j in range(self.resolution):
                x, y = self.x[j], self.y[i]
                root_map[i, j] = self._coordinate_to_digital_root(x, y)
        
        return root_map
    
    def _generate_gate_mask(self, digital_root):
        """Generate a mask for coordinates with a specific digital root."""
        root_map = self._generate_digital_root_map()
        return root_map == digital_root
    
    def _apply_standard_logic(self, operation_type):
        """
        Apply a standard logic operation across the coordinate space.
        
        Args:
            operation_type: String indicating operation ('AND', 'OR', 'XOR', etc.)
            
        Returns:
            result: 2D array of operation results
        """
        result = np.zeros((self.resolution, self.resolution))
        
        for i in range(self.resolution):
            for j in range(self.resolution):
                x, y = self.x[j], self.y[i]
                
                # Convert continuous values to binary (-1 or 1)
                x_bin = 1 if x >= 0 else -1
                y_bin = 1 if y >= 0 else -1
                
                # Apply the requested operation
                if operation_type == 'AND':
                    result[i, j] = 1 if (x_bin > 0 and y_bin > 0) else -1
                elif operation_type == 'OR':
                    result[i, j] = 1 if (x_bin > 0 or y_bin > 0) else -1
                elif operation_type == 'XOR':
                    result[i, j] = 1 if (x_bin > 0) != (y_bin > 0) else -1
                elif operation_type == 'NAND':
                    result[i, j] = -1 if (x_bin > 0 and y_bin > 0) else 1
                elif operation_type == 'NOR':
                    result[i, j] = -1 if (x_bin > 0 or y_bin > 0) else 1
                elif operation_type == 'XNOR':
                    result[i, j] = 1 if (x_bin > 0) == (y_bin > 0) else -1
                elif operation_type == 'IMPLY':
                    result[i, j] = -1 if (x_bin > 0 and y_bin < 0) else 1
                elif operation_type == 'NIMPLY':
                    result[i, j] = 1 if (x_bin > 0 and y_bin < 0) else -1
                elif operation_type == 'SELECT_FIRST':
                    result[i, j] = x_bin
                elif operation_type == 'SELECT_SECOND':
                    result[i, j] = y_bin
                else:
                    # Default to fuzzy AND with hyperbolic tangent
                    result[i, j] = np.tanh(x * y)
        
        return result
    
    def _apply_tesla_enhanced_logic(self, operation_type, digital_root_mask):
        """
        Apply Tesla-enhanced logic operation with special behavior at specified digital roots.
        
        Args:
            operation_type: String indicating operation ('AND', 'OR', 'XOR', etc.)
            digital_root_mask: Binary mask indicating where to apply Tesla enhancement
            
        Returns:
            result: 2D array of operation results with Tesla enhancement
        """
        # Get standard logic result
        standard_result = self._apply_standard_logic(operation_type)
        
        # For Tesla enhancement
        result = standard_result.copy()
        
        for i in range(self.resolution):
            for j in range(self.resolution):
                # Apply Tesla enhancement only at specified digital root positions
                if digital_root_mask[i, j]:
                    x, y = self.x[j], self.y[i]
                    
                    # Determine digital root at this position
                    dr = self._coordinate_to_digital_root(x, y)
                    
                    # Apply different enhancements based on digital root
                    if dr in self.tesla_nodes:
                        # Tesla nodes get special enhancement toward ideal result
                        if dr == 9:
                            # 9 is "completion" - moves very close to ideal result
                            ideal = np.sign(standard_result[i, j])
                            result[i, j] = 0.99 * ideal + 0.01 * standard_result[i, j]
                        elif dr == 6:
                            # 6 is "resonance" - amplifies signal while preserving direction
                            result[i, j] = 1.2 * standard_result[i, j]
                            if result[i, j] > 1: result[i, j] = 1
                            if result[i, j] < -1: result[i, j] = -1
                        elif dr == 3:
                            # 3 is "structure" - increases certainty
                            result[i, j] = 1.5 * standard_result[i, j]
                            if result[i, j] > 1: result[i, j] = 1
                            if result[i, j] < -1: result[i, j] = -1
                    else:
                        # Non-Tesla nodes get custom enhancements
                        if dr == 1:
                            # 1 is "origin" - introduces slight noise (uncertainty at beginning)
                            noise = np.random.normal(0, 0.05)
                            result[i, j] = standard_result[i, j] + noise
                        elif dr == 2:
                            # 2 is "duality" - enhances polarization
                            if standard_result[i, j] > 0:
                                result[i, j] = standard_result[i, j] * 1.1
                            else:
                                result[i, j] = standard_result[i, j] * 1.1
                        elif dr == 4:
                            # 4 is "stability" - decreases noise, increases stability
                            result[i, j] = standard_result[i, j] * 0.95
                        elif dr == 5:
                            # 5 is "change" - introduces phase shift
                            result[i, j] = -0.5 * standard_result[i, j]
                        elif dr == 7:
                            # 7 is "reflection" - flips result with scaling
                            result[i, j] = -0.7 * standard_result[i, j]
                        elif dr == 8:
                            # 8 is "recursion" - amplifies signal, preparing for completion
                            result[i, j] = 0.8 * standard_result[i, j]
        
        return result
    
    def analyze_gate_behavior(self, operations=None):
        """
        Analyze how each digital root position affects different logical operations.
        
        Args:
            operations: List of operations to test, defaults to standard set if None
        
        Returns:
            behaviors: Dictionary mapping digital roots to their behaviors
        """
        if operations is None:
            operations = ['AND', 'OR', 'XOR', 'NAND', 'NOR', 'XNOR', 'IMPLY']
        
        print(f"Analyzing gate behavior for digital roots 1-9 across {len(operations)} operations...")
        
        # Store error reduction by digital root
        error_reduction = {dr: {} for dr in self.all_roots}
        
        for operation in operations:
            print(f"Testing operation: {operation}")
            
            # Get standard logic result
            standard_result = self._apply_standard_logic(operation)
            
            # Analyze each digital root separately
            for digital_root in self.all_roots:
                # Generate mask for this digital root
                dr_mask = self._generate_gate_mask(digital_root)
                
                # Apply Tesla enhanced logic for this specific digital root
                enhanced_result = self._apply_tesla_enhanced_logic(operation, dr_mask)
                
                # Calculate error reduction (improvement in accuracy)
                # For simplicity, we measure how close to -1 or 1 (ideal binary values) the results are
                standard_error = np.mean(1 - np.abs(standard_result))
                enhanced_error = np.mean(1 - np.abs(enhanced_result))
                
                improvement = ((standard_error - enhanced_error) / standard_error) * 100
                
                # Store results
                error_reduction[digital_root][operation] = improvement
                
                # Store behavior patterns
                input_output_relation = {}
                for i in range(self.resolution):
                    for j in range(self.resolution):
                        if dr_mask[i, j]:
                            x, y = self.x[j], self.y[i]
                            input_pair = (np.sign(x), np.sign(y))
                            output = enhanced_result[i, j]
                            
                            # Convert to binary for pattern analysis
                            input_binary = (1 if input_pair[0] > 0 else 0, 1 if input_pair[1] > 0 else 0)
                            output_binary = 1 if output > 0 else 0
                            
                            # Store the most common output for each input pair
                            if input_binary not in input_output_relation:
                                input_output_relation[input_binary] = []
                            input_output_relation[input_binary].append(output_binary)
                
                # Determine the most common output for each input
                gate_truth_table = {}
                for input_pair, outputs in input_output_relation.items():
                    if outputs:  # Make sure we have outputs
                        most_common = max(set(outputs), key=outputs.count)
                        gate_truth_table[input_pair] = most_common
                
                # Store the truth table
                self.gate_patterns[digital_root][operation] = gate_truth_table
        
        # Calculate overall improvement by digital root
        overall_improvement = {}
        for dr in self.all_roots:
            if error_reduction[dr]:  # Make sure we have data
                overall_improvement[dr] = np.mean(list(error_reduction[dr].values()))
        
        # Store results
        self.results["error_rates"] = error_reduction
        self.results["gate_characteristics"]["overall_improvement"] = overall_improvement
        
        print("Gate behavior analysis completed.")
        
        return error_reduction, overall_improvement
    
    def identify_unique_gate_functions(self):
        """
        Identify unique logical functions associated with each digital root.
        This helps define what type of gate each digital root represents.
        
        Returns:
            gate_functions: Dictionary mapping digital roots to their primary functions
        """
        print("Identifying unique gate functions for each digital root...")
        
        # Check if we have gate behavior data
        if not self.results["error_rates"]:
            print("No gate behavior data. Running analysis first...")
            self.analyze_gate_behavior()
        
        # For each digital root, find which operation it enhances most
        gate_functions = {}
        
        for dr in self.all_roots:
            error_rates = self.results["error_rates"].get(dr, {})
            if error_rates:
                # Find operation with greatest improvement for this digital root
                best_operation = max(error_rates.items(), key=lambda x: x[1])
                gate_functions[dr] = {
                    "primary_operation": best_operation[0],
                    "improvement": best_operation[1]
                }
                
                # Add truth table pattern if available
                if dr in self.gate_patterns and best_operation[0] in self.gate_patterns[dr]:
                    gate_functions[dr]["truth_table"] = self.gate_patterns[dr][best_operation[0]]
        
        # Store results
        self.results["gate_characteristics"]["unique_functions"] = gate_functions
        
        print("Unique gate functions identified.")
        return gate_functions
    
    def test_gate_combinations(self, num_gates=3):
        """
        Test how gates interact when combined in sequence.
        
        Args:
            num_gates: Number of gates to combine in each test
            
        Returns:
            combination_results: Dictionary with results of gate combinations
        """
        print(f"Testing combinations of {num_gates} gates...")
        
        # Check if we have gate function data
        if "unique_functions" not in self.results["gate_characteristics"]:
            print("No gate function data. Identifying functions first...")
            self.identify_unique_gate_functions()
        
        # Get gate functions
        gate_functions = self.results["gate_characteristics"]["unique_functions"]
        
        # Test all combinations of the specified number of gates
        gate_roots = list(gate_functions.keys())
        combination_results = {}
        
        # Define test inputs
        test_inputs = list(product([-1, 1], repeat=2))  # All binary input pairs
        
        # Test each combination
        for combo in combinations(gate_roots, num_gates):
            key = "-".join(str(dr) for dr in combo)
            print(f"Testing combination: {key}")
            
            # Process inputs through the gate sequence
            results = {}
            for input_pair in test_inputs:
                # Initial input
                current_output = input_pair
                
                # Pass through each gate
                for dr in combo:
                    # Get primary operation for this gate
                    if dr not in gate_functions:
                        continue
                        
                    operation = gate_functions[dr]["primary_operation"]
                    
                    # Apply the operation
                    x, y = current_output
                    
                    # Convert to binary 1/0 for lookup
                    x_bin = 1 if x > 0 else 0
                    y_bin = 1 if y > 0 else 0
                    
                    # Check truth table
                    truth_table = gate_functions[dr].get("truth_table", {})
                    if (x_bin, y_bin) in truth_table:
                        output = truth_table[(x_bin, y_bin)]
                        # Convert back to -1/1
                        output_val = 1 if output else -1
                    else:
                        # Apply standard operation
                        if operation == 'AND':
                            output_val = 1 if (x > 0 and y > 0) else -1
                        elif operation == 'OR':
                            output_val = 1 if (x > 0 or y > 0) else -1
                        elif operation == 'XOR':
                            output_val = 1 if (x > 0) != (y > 0) else -1
                        elif operation == 'NAND':
                            output_val = -1 if (x > 0 and y > 0) else 1
                        elif operation == 'NOR':
                            output_val = -1 if (x > 0 or y > 0) else 1
                        elif operation == 'XNOR':
                            output_val = 1 if (x > 0) == (y > 0) else -1
                        elif operation == 'IMPLY':
                            output_val = -1 if (x > 0 and y < 0) else 1
                        else:
                            # Default to AND
                            output_val = 1 if (x > 0 and y > 0) else -1
                    
                    # Update current output (feed as input to next gate)
                    current_output = (output_val, y)  # Feed output as new x, keep y
                
                # Store final result
                results[input_pair] = current_output[0]
            
            combination_results[key] = results
        
        # Analyze which combinations produce meaningful logical operations
        interpretation = {}
        for combo_key, results in combination_results.items():
            # Try to match results to known logic operations
            matches = {}
            
            # Convert results to a truth table format for comparison
            truth_table = {(1 if x > 0 else 0, 1 if y > 0 else 0): 1 if val > 0 else 0 
                          for (x, y), val in results.items()}
            
            # Compare with standard operations
            for operation in ['AND', 'OR', 'XOR', 'NAND', 'NOR', 'XNOR', 'IMPLY']:
                # Generate standard truth table
                std_truth_table = {}
                for x_bin, y_bin in product([0, 1], repeat=2):
                    x, y = 1 if x_bin else -1, 1 if y_bin else -1
                    
                    if operation == 'AND':
                        output = 1 if (x > 0 and y > 0) else 0
                    elif operation == 'OR':
                        output = 1 if (x > 0 or y > 0) else 0
                    elif operation == 'XOR':
                        output = 1 if (x > 0) != (y > 0) else 0
                    elif operation == 'NAND':
                        output = 0 if (x > 0 and y > 0) else 1
                    elif operation == 'NOR':
                        output = 0 if (x > 0 or y > 0) else 1
                    elif operation == 'XNOR':
                        output = 1 if (x > 0) == (y > 0) else 0
                    elif operation == 'IMPLY':
                        output = 0 if (x > 0 and y < 0) else 1
                    else:
                        output = 1 if (x > 0 and y > 0) else 0
                    
                    std_truth_table[(x_bin, y_bin)] = output
                
                # Calculate match percentage
                match_count = sum(1 for k in std_truth_table if k in truth_table and std_truth_table[k] == truth_table[k])
                match_pct = match_count / len(std_truth_table) * 100
                
                matches[operation] = match_pct
            
            # Find best match
            best_match = max(matches.items(), key=lambda x: x[1])
            interpretation[combo_key] = {
                "best_match": best_match[0],
                "match_percentage": best_match[1],
                "truth_table": truth_table
            }
        
        # Store results
        self.results["composite_operations"] = {
            "combinations": combination_results,
            "interpretations": interpretation
        }
        
        print("Gate combination testing completed.")
        return interpretation
    
    def analyze_patterns(self):
        """
        Analyze patterns across digital roots to identify consistent behaviors.
        
        Returns:
            patterns: Dictionary of identified patterns
        """
        print("Analyzing digital root patterns...")
        
        # Check if we have necessary data
        if "unique_functions" not in self.results["gate_characteristics"]:
            print("No gate function data. Identifying functions first...")
            self.identify_unique_gate_functions()
        
        patterns = {
            "tesla_vs_non_tesla": {},
            "cyclical_patterns": {},
            "complementary_gates": {}
        }
        
        # Compare Tesla vs non-Tesla nodes
        gate_functions = self.results["gate_characteristics"]["unique_functions"]
        tesla_gates = {dr: gate_functions[dr] for dr in self.tesla_nodes if dr in gate_functions}
        non_tesla_gates = {dr: gate_functions[dr] for dr in self.all_roots if dr not in self.tesla_nodes and dr in gate_functions}
        
        # Calculate average improvement
        tesla_avg = np.mean([gate["improvement"] for gate in tesla_gates.values()]) if tesla_gates else 0
        non_tesla_avg = np.mean([gate["improvement"] for gate in non_tesla_gates.values()]) if non_tesla_gates else 0
        
        patterns["tesla_vs_non_tesla"] = {
            "tesla_avg_improvement": tesla_avg,
            "non_tesla_avg_improvement": non_tesla_avg,
            "tesla_advantage": tesla_avg - non_tesla_avg
        }
        
        # Look for cyclical patterns in gate behavior
        cycle_patterns = {}
        
        # Check if applying gates in sequence forms a cycle
        for start_dr in self.all_roots:
            if start_dr not in gate_functions:
                continue
                
            # Follow the sequence of operations
            current_dr = start_dr
            path = [current_dr]
            
            # Map from operation to the gate that best performs it
            op_to_gate = {}
            for dr, gate in gate_functions.items():
                op = gate["primary_operation"]
                if op not in op_to_gate or gate["improvement"] > gate_functions[op_to_gate[op]]["improvement"]:
                    op_to_gate[op] = dr
            
            # Maximum steps to prevent infinite loops
            for _ in range(9):
                if current_dr not in gate_functions:
                    break
                    
                operation = gate_functions[current_dr]["primary_operation"]
                if operation in op_to_gate:
                    next_dr = op_to_gate[operation]
                    path.append(next_dr)
                    
                    # Check if we've formed a cycle
                    if next_dr in path[:-1]:
                        cycle_start = path.index(next_dr)
                        cycle = path[cycle_start:]
                        cycle_patterns[start_dr] = {
                            "cycle": cycle,
                            "length": len(cycle)
                        }
                        break
                    
                    current_dr = next_dr
                else:
                    break
        
        patterns["cyclical_patterns"] = cycle_patterns
        
        # Identify complementary gates (gates that work well together)
        complementary = {}
        
        if "interpretations" in self.results.get("composite_operations", {}):
            interpretations = self.results["composite_operations"]["interpretations"]
            
            for combo, interp in interpretations.items():
                if interp["match_percentage"] > 90:  # High match percentage
                    complementary[combo] = {
                        "operation": interp["best_match"],
                        "match_percentage": interp["match_percentage"]
                    }
        
        patterns["complementary_gates"] = complementary
        
        # Store results
        self.results["pattern_analysis"] = patterns
        
        print("Pattern analysis completed.")
        return patterns
    
    def run_all_analyses(self, operations=None):
        """
        Run all analyses to fully characterize Tesla logic gates.
        
        Args:
            operations: Optional list of operations to test
            
        Returns:
            results: Complete analysis results
        """
        print("\n=== Starting Tesla Logic Gate Analysis ===\n")
        
        # Run individual analyses
        self.analyze_gate_behavior(operations)
        self.identify_unique_gate_functions()
        self.test_gate_combinations(3)  # Test combinations of 3 gates
        self.analyze_patterns()
        
        print("\n=== Tesla Logic Gate Analysis Completed ===\n")
        return self.results
    
    def save_results(self, filename=None):
        """Save test results to a JSON file."""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"tesla_logic_gates_results_{timestamp}.json"
        
        with open(filename, 'w') as f:
            json.dump(self.results, f, indent=2)
            
        print(f"Results saved to {filename}")
        
        return filename

def visualize_results(results, output_dir="tesla_logic_visualizations"):
    """
    Create visualizations of Tesla logic gate analysis results.
    
    Args:
        results: Analysis results dictionary
        output_dir: Directory to save visualizations
    """
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Check if we have gate characteristics
    if "gate_characteristics" not in results:
        print("No gate characteristics data available for visualization.")
        return
    
    # 1. Gate Improvement Visualization
    if "overall_improvement" in results["gate_characteristics"]:
        improvement_data = results["gate_characteristics"]["overall_improvement"]
        
        if improvement_data:
            # Convert to lists for plotting
            gate_drs = list(improvement_data.keys())
            improvements = [improvement_data[dr] for dr in gate_drs]
            
            plt.figure(figsize=(12, 6))
            bars = plt.bar(gate_drs, improvements)
            
            # Highlight Tesla nodes
            for i, dr in enumerate(gate_drs):
                if int(dr) in [3, 6, 9]:  # Tesla nodes
                    bars[i].set_color('red')
                else:
                    bars[i].set_color('blue')
            
            plt.axhline(y=0, color='gray', linestyle='-', alpha=0.3)
            plt.xlabel('Digital Root')
            plt.ylabel('Improvement (%)')
            plt.title('Logic Improvement by Digital Root')
            plt.grid(axis='y', alpha=0.3)
            
            # Add values on top of bars
            for i, v in enumerate(improvements):
                plt.text(i, v + 0.5, f"{v:.1f}%", ha='center')
            
            plt.savefig(os.path.join(output_dir, "gate_improvement.png"), dpi=300, bbox_inches='tight')
            plt.close()
    
    # 2. Gate Function Visualization
    if "unique_functions" in results["gate_characteristics"]:
        gate_functions = results["gate_characteristics"]["unique_functions"]
        
        if gate_functions:
            # Get primary operation for each gate
            gates = []
            operations = []
            improvements = []
            
            for dr, data in gate_functions.items():
                gates.append(dr)
                operations.append(data["primary_operation"])
                improvements.append(data["improvement"])
            
            # Create a visualization showing gate-operation mapping
            plt.figure(figsize=(14, 8))
            
            # Plot as colored grid
            cmap = plt.cm.get_cmap('tab10', len(set(operations)))
            operation_colors = {op: cmap(i) for i, op in enumerate(set(operations))}
            
            for i, (gate, op, imp) in enumerate(zip(gates, operations, improvements)):
                color = operation_colors[op]
                plt.scatter(i, imp, color=color, s=100, label=op if op not in plt.gca().get_legend_handles_labels()[1] else "")
                plt.text(i, imp + 2, op, ha='center', rotation=45)
            
            plt.xticks(range(len(gates)), gates)
            plt.xlabel('Digital Root')
            plt.ylabel('Improvement (%)')
            plt.title('Primary Operation by Digital Root')
            plt.grid(alpha=0.3)
            plt.legend(title="Operations")
            
            plt.savefig(os.path.join(output_dir, "gate_functions.png"), dpi=300, bbox_inches='tight')
            plt.close()
    
    # 3. Tesla vs Non-Tesla Comparison
    if "pattern_analysis" in results and "tesla_vs_non_tesla" in results["pattern_analysis"]:
        tesla_data = results["pattern_analysis"]["tesla_vs_non_tesla"]
        
        if tesla_data:
            labels = ['Tesla Nodes (3,6,9)', 'Non-Tesla Nodes']
            values = [tesla_data["tesla_avg_improvement"], tesla_data["non_tesla_avg_improvement"]]
            
            plt.figure(figsize=(10, 6))
            bars = plt.bar(labels, values, color=['red', 'blue'])
            
            plt.axhline(y=0, color='gray', linestyle='-', alpha=0.3)
            plt.ylabel('Average Improvement (%)')
            plt.title('Tesla vs Non-Tesla Nodes: Logic Improvement')
            
            # Add advantage text
            plt.text(0.5, max(values) + 1, f"Tesla Advantage: {tesla_data['tesla_advantage']:.1f}%", 
                    ha='center', fontsize=12, fontweight='bold')
            
            # Add values on top of bars
            for i, v in enumerate(values):
                plt.text(i, v + 0.5, f"{v:.1f}%", ha='center')
            
            plt.grid(axis='y', alpha=0.3)
            
            plt.savefig(os.path.join(output_dir, "tesla_vs_non_tesla.png"), dpi=300, bbox_inches='tight')
            plt.close()
    
    # 4. Gate Combinations Visualization
    if "composite_operations" in results and "interpretations" in results["composite_operations"]:
        interpretations = results["composite_operations"]["interpretations"]
        
        if interpretations:
            # Get top combinations by match percentage
            top_combos = sorted(interpretations.items(), key=lambda x: x[1]["match_percentage"], reverse=True)[:10]
            
            combos = [combo for combo, _ in top_combos]
            match_pcts = [interp["match_percentage"] for _, interp in top_combos]
            operations = [interp["best_match"] for _, interp in top_combos]
            
            plt.figure(figsize=(14, 8))
            bars = plt.bar(combos, match_pcts)
            
            # Color by operation
            cmap = plt.cm.get_cmap('tab10', len(set(operations)))
            operation_colors = {op: cmap(i) for i, op in enumerate(set(operations))}
            
            for i, op in enumerate(operations):
                bars[i].set_color(operation_colors[op])
            
            plt.axhline(y=90, color='red', linestyle='--', alpha=0.5, label='High Match Threshold')
            plt.xlabel('Gate Combination')
            plt.ylabel('Match Percentage (%)')
            plt.title('Top Gate Combinations')
            plt.xticks(rotation=45, ha='right')
            
            # Add operation labels
            for i, (op, pct) in enumerate(zip(operations, match_pcts)):
                plt.text(i, pct + 1, op, ha='center', rotation=45)
            
            plt.ylim(0, 105)
            plt.grid(axis='y', alpha=0.3)
            plt.legend()
            plt.tight_layout()
            
            plt.savefig(os.path.join(output_dir, "gate_combinations.png"), dpi=300, bbox_inches='tight')
            plt.close()
    
    print(f"Visualizations saved to {output_dir}")

def run_tesla_logic_gate_analysis():
    """
    Run a complete analysis of Tesla Logic Gates.
    """
    print("Starting Tesla Logic Gate Pattern Analysis")
    
    # Initialize analyzer
    analyzer = TeslaLogicGateAnalyzer(
        resolution=50,  # Lower resolution for speed
        focus_on_tesla_nodes=True
    )
    
    # Run all analyses
    results = analyzer.run_all_analyses()
    
    # Save results
    analyzer.save_results("tesla_logic_gates_results.json")
    
    # Create visualizations
    visualize_results(results)
    
    # Provide a summary of findings
    print("\n=== Summary of Tesla Logic Gate Analysis ===")
    
    # Gate characteristics
    gate_functions = results["gate_characteristics"].get("unique_functions", {})
    if gate_functions:
        print("\nGate Functions:")
        for dr, function in gate_functions.items():
            print(f"DR {dr}: Primary Operation = {function['primary_operation']}, Improvement = {function['improvement']:.1f}%")
    
    # Tesla advantage
    tesla_data = results["pattern_analysis"].get("tesla_vs_non_tesla", {})
    if tesla_data:
        print(f"\nTesla vs Non-Tesla Advantage: {tesla_data.get('tesla_advantage', 0):.1f}%")
    
    # Best gate combinations
    combinations = results["composite_operations"].get("interpretations", {})
    if combinations:
        print("\nBest Gate Combinations:")
        top_combos = sorted(combinations.items(), key=lambda x: x[1]["match_percentage"], reverse=True)[:5]
        for combo, interp in top_combos:
            print(f"Combination {combo}: {interp['best_match']} operation with {interp['match_percentage']:.1f}% match")
    
    print("\nAnalysis complete. Results saved to tesla_logic_gates_results.json")
    print("Visualizations saved to tesla_logic_visualizations directory")
    
    return results

if __name__ == "__main__":
    run_tesla_logic_gate_analysis()