"""
Simplified Enhanced Multidimensional Capacitor Simulation

A streamlined version of our simulation for faster execution.
"""

import numpy as np
import matplotlib.pyplot as plt
import os
import json
import pandas as pd
from scipy import signal
import time

# Create output directory
os.makedirs("enhanced_capacitor_results", exist_ok=True)

def calculate_digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return calculate_digital_root(n) in [3, 6, 9]

class SimplifiedCapacitorSimulator:
    """
    A simplified simulator for multidimensional capacitor configurations.
    """
    
    def __init__(self, configurations):
        """
        Initialize with a list of configurations to test.
        
        Args:
            configurations: Dictionary mapping configuration names to component lists
        """
        self.configurations = configurations
        self.results = {}
        
    def analyze_configuration(self, name, components):
        """
        Analyze a specific capacitor configuration.
        
        Args:
            name: Name of the configuration
            components: List of component values
        
        Returns:
            Dictionary of analysis results
        """
        # Basic properties
        component_drs = [calculate_digital_root(comp) for comp in components]
        total = sum(components)
        total_dr = calculate_digital_root(total)
        tesla_components = sum(1 for dr in component_drs if is_tesla_node(dr))
        tesla_total = is_tesla_node(total)
        
        # Advanced properties
        consecutive_ones = self._count_consecutive_values(component_drs, 1)
        dr_symmetry = self._analyze_dr_symmetry(component_drs)
        tunneling_potential = self._calculate_tunneling_potential(component_drs)
        convergence_pathways = self._identify_convergence_pathways(component_drs)
        
        # Print analysis
        print(f"\nAnalyzing configuration: {name}")
        print(f"Components: {components}")
        print(f"Digital Roots: {component_drs}")
        print(f"Total: {total} (DR={total_dr})")
        print(f"Tesla Components: {tesla_components}/{len(components)}")
        print(f"Tesla Total: {'Yes' if tesla_total else 'No'}")
        print(f"Consecutive Ones: {consecutive_ones}")
        print(f"DR Symmetry Score: {dr_symmetry:.2f}")
        print(f"Tunneling Potential: {tunneling_potential:.2f}")
        print(f"Convergence Pathways: {convergence_pathways}")
        
        return {
            "components": components,
            "component_drs": component_drs,
            "total": total,
            "total_dr": total_dr,
            "tesla_components": tesla_components,
            "tesla_total": tesla_total,
            "consecutive_ones": consecutive_ones,
            "dr_symmetry": dr_symmetry,
            "tunneling_potential": tunneling_potential,
            "convergence_pathways": convergence_pathways
        }
    
    def _count_consecutive_values(self, values, target):
        """Count the maximum consecutive occurrences of target value."""
        max_consecutive = 0
        current_consecutive = 0
        
        for val in values:
            if val == target:
                current_consecutive += 1
                max_consecutive = max(max_consecutive, current_consecutive)
            else:
                current_consecutive = 0
                
        return max_consecutive
    
    def _analyze_dr_symmetry(self, drs):
        """Analyze symmetry in digital root pattern."""
        # Simple reflection symmetry
        symmetry_score = 0
        n = len(drs)
        
        # Check for symmetry at different positions
        for i in range(1, n):
            left = drs[:i]
            right = drs[i:]
            
            # If the right side is longer, trim it
            if len(right) > len(left):
                right = right[:len(left)]
            # If the left side is longer, trim it
            elif len(left) > len(right):
                left = left[-len(right):]
                
            # Reverse the right side for comparison
            right_reversed = right[::-1]
            
            # Calculate similarity
            matches = sum(1 for a, b in zip(left, right_reversed) if a == b)
            if len(left) > 0:  # Prevent division by zero
                local_symmetry = matches / len(left)
                symmetry_score = max(symmetry_score, local_symmetry)
        
        return symmetry_score
    
    def _calculate_tunneling_potential(self, drs):
        """
        Calculate tunneling potential based on digital root patterns.
        Consecutive 1s, 8-1-1-8 patterns, and 5-4 sequences increase potential.
        """
        tunneling_score = 0
        
        # Check for consecutive 1s (quantum array)
        max_ones = self._count_consecutive_values(drs, 1)
        tunneling_score += max_ones * 0.5  # Each consecutive 1 adds 0.5
        
        # Check for 8-1-1-8 pattern (boundary-interior-interior-boundary)
        for i in range(len(drs) - 3):
            if drs[i] == 8 and drs[i+1] == 1 and drs[i+2] == 1 and drs[i+3] == 8:
                tunneling_score += 2.0  # 8-1-1-8 pattern adds 2.0
        
        # Check for 5-4 sequences (convergence pathway)
        for i in range(len(drs) - 1):
            if drs[i] == 5 and drs[i+1] == 4:
                tunneling_score += 1.5  # 5-4 sequence adds 1.5
                
            # Check for implicit 5-4 sequence (e.g., five 1s followed by 4)
            if i >= 4 and all(drs[i-j] == 1 for j in range(5)) and drs[i+1] == 4:
                tunneling_score += 2.5  # Five 1s followed by 4 adds 2.5
        
        return tunneling_score
    
    def _identify_convergence_pathways(self, drs):
        """Identify convergence pathways in the configuration."""
        pathways = []
        
        # Check for 5/4 to 9 convergence
        for i in range(len(drs) - 1):
            if drs[i] == 5 and drs[i+1] == 4:
                pathways.append("5/4→9")
                
            # Check for five 1s (sum=5) followed by 4
            if i >= 4 and all(drs[i-j] == 1 for j in range(5)) and drs[i+1] == 4:
                pathways.append("11111/4→5/4→9")
        
        # Check for 8/1/1/8 pattern (boundary circuit)
        for i in range(len(drs) - 3):
            if drs[i] == 8 and drs[i+1] == 1 and drs[i+2] == 1 and drs[i+3] == 8:
                pathways.append("8/1/1/8→9")
        
        return pathways if pathways else ["None identified"]
    
    def simulate_capacitor_metrics(self, name, components):
        """
        Calculate simplified metrics based on configuration properties.
        
        Args:
            name: Name of the configuration
            components: List of component values
        
        Returns:
            Dictionary of metrics
        """
        # Get properties from analysis
        analysis = self.analyze_configuration(name, components)
        component_drs = analysis["component_drs"]
        consecutive_ones = analysis["consecutive_ones"]
        dr_symmetry = analysis["dr_symmetry"]
        tunneling_potential = analysis["tunneling_potential"]
        
        # Calculate simplified metrics based on configuration properties
        
        # Energy retention - how well energy is stored
        # Higher with more DR=1 components (storage) and Tesla totals
        base_retention = 0.4
        dr1_count = sum(1 for dr in component_drs if dr == 1)
        retention_bonus = 0.1 * dr1_count
        tesla_bonus = 0.3 if analysis["tesla_total"] else 0
        energy_retention = base_retention + retention_bonus + tesla_bonus
        
        # Tunneling efficiency - how well energy tunnels across dimensions
        # Higher with consecutive 1s and 5-4 patterns
        base_tunneling = 0.2
        tunneling_efficiency = base_tunneling + 0.1 * consecutive_ones
        # Bonus for quantum array (five 1s) followed by 4
        for i in range(len(component_drs) - 5):
            if all(component_drs[i+j] == 1 for j in range(5)) and i+5 < len(component_drs) and component_drs[i+5] == 4:
                tunneling_efficiency += 0.4
                break
        
        # Convergence strength - how well energy focuses to coherent output
        # Higher with 5-4 patterns and Tesla node outputs
        base_convergence = 0.3
        convergence_bonus = 0.0
        for pathway in analysis["convergence_pathways"]:
            if "5/4→9" in pathway:
                convergence_bonus += 0.4
            if "11111/4→5/4→9" in pathway:
                convergence_bonus += 0.5
            if "8/1/1/8→9" in pathway:
                convergence_bonus += 0.3
        convergence_strength = base_convergence + convergence_bonus
        
        # Harmonic richness - complexity and information density of output
        # Higher with more components and more varied digital roots
        unique_drs = len(set(component_drs))
        harmonic_richness = 0.2 + 0.05 * len(components) + 0.08 * unique_drs
        
        # Boundary strength - how well energy is contained
        # Higher with more DR=8 components
        dr8_count = sum(1 for dr in component_drs if dr == 8)
        boundary_strength = 0.3 + 0.15 * dr8_count
        
        # Dimensional access - how many dimensions can be accessed
        # Higher with more diverse digital roots
        dimensional_access = 0.3 + 0.07 * unique_drs
        
        # Overall capacity index
        capacity_index = 0.3 * energy_retention + 0.2 * tunneling_efficiency + 0.2 * convergence_strength + 0.1 * harmonic_richness + 0.1 * boundary_strength + 0.1 * dimensional_access
        
        metrics = {
            "energy_retention": energy_retention,
            "tunneling_efficiency": tunneling_efficiency,
            "convergence_strength": convergence_strength,
            "harmonic_richness": harmonic_richness,
            "boundary_strength": boundary_strength,
            "dimensional_access": dimensional_access,
            "capacity_index": capacity_index
        }
        
        # Print metrics
        print(f"  Energy Retention: {energy_retention:.4f}")
        print(f"  Tunneling Efficiency: {tunneling_efficiency:.4f}")
        print(f"  Convergence Strength: {convergence_strength:.4f}")
        print(f"  Harmonic Richness: {harmonic_richness:.4f}")
        print(f"  Boundary Strength: {boundary_strength:.4f}")
        print(f"  Dimensional Access: {dimensional_access:.4f}")
        print(f"  Capacity Index: {capacity_index:.4f}")
        
        return metrics
    
    def run_simulations(self):
        """Run simulations for all configurations."""
        for name, components in self.configurations.items():
            # Start with basic analysis
            analysis = self.analyze_configuration(name, components)
            
            # Then simulate metrics
            metrics = self.simulate_capacitor_metrics(name, components)
            
            # Store combined results
            self.results[name] = {**analysis, "metrics": metrics}
            
        return self.results
    
    def create_comparison_chart(self):
        """Create comparison chart of key metrics across configurations."""
        if not self.results:
            print("No results to plot. Run simulations first.")
            return
            
        # Extract metrics for comparison
        configs = list(self.results.keys())
        
        metrics_to_compare = [
            'tunneling_potential', 
            'dr_symmetry', 
            'consecutive_ones', 
            'metrics.energy_retention',
            'metrics.tunneling_efficiency', 
            'metrics.convergence_strength',
            'metrics.harmonic_richness',
            'metrics.capacity_index'
        ]
        
        metrics_labels = {
            'tunneling_potential': 'Tunneling Potential',
            'dr_symmetry': 'DR Symmetry',
            'consecutive_ones': 'Quantum Array Size',
            'metrics.energy_retention': 'Energy Retention',
            'metrics.tunneling_efficiency': 'Tunneling Efficiency',
            'metrics.convergence_strength': 'Convergence Strength',
            'metrics.harmonic_richness': 'Harmonic Richness',
            'metrics.capacity_index': 'Capacity Index'
        }
        
        # Function to extract nested attributes
        def get_attr(obj, attr):
            if '.' in attr:
                parent, child = attr.split('.', 1)
                return get_attr(obj[parent], child)
            return obj[attr]
        
        # Create comparison dataframe
        comparison_data = []
        for config in configs:
            row = {'Configuration': config}
            for metric in metrics_to_compare:
                try:
                    value = get_attr(self.results[config], metric)
                    row[metrics_labels[metric]] = value
                except (KeyError, TypeError):
                    row[metrics_labels[metric]] = 0
            comparison_data.append(row)
            
        df = pd.DataFrame(comparison_data)
        
        # Create bar charts for individual metrics
        for metric in metrics_labels.values():
            plt.figure(figsize=(12, 6))
            
            # Sort by metric value
            sorted_df = df.sort_values(by=metric, ascending=False)
            
            # Create the bar chart
            bars = plt.bar(sorted_df['Configuration'], sorted_df[metric])
            
            # Add value labels on top of bars
            for bar in bars:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., height + 0.02,
                        f'{height:.2f}', ha='center', va='bottom')
            
            plt.title(f'Comparison of {metric} Across Configurations')
            plt.ylabel(metric)
            plt.xlabel('Configuration')
            plt.xticks(rotation=45, ha='right')
            plt.tight_layout()
            plt.grid(axis='y', linestyle='--', alpha=0.3)
            
            # Save the figure
            plt.savefig(f"enhanced_capacitor_results/{metric.replace(' ', '_').lower()}_comparison.png", dpi=150)
            plt.close()
        
        # Create radar chart comparison
        plt.figure(figsize=(10, 8))
        
        # Number of variables (excluding capacity index which is a composite)
        categories = [label for label in metrics_labels.values() if label != 'Capacity Index']
        N = len(categories)
        
        # Create angle for each variable
        angles = [n / float(N) * 2 * np.pi for n in range(N)]
        angles += angles[:1]  # Close the loop
        
        # Initialize the spider plot
        ax = plt.subplot(111, polar=True)
        
        # Draw one axis per variable and add labels
        plt.xticks(angles[:-1], categories, size=10)
        
        # Draw ylabels
        ax.set_rlabel_position(0)
        plt.yticks([0.25, 0.5, 0.75], ["0.25", "0.5", "0.75"], color="grey", size=8)
        plt.ylim(0, 1)
        
        # Normalize data for radar chart
        radar_df = df[categories].copy()
        max_values = radar_df.max()
        
        # Plot each configuration
        for i, config in enumerate(configs):
            values = radar_df.loc[df['Configuration'] == config].iloc[0].values / max_values
            values = np.append(values, values[0])
            
            # Choose color based on index
            color = plt.cm.viridis(i / len(configs))
            
            ax.plot(angles, values, linewidth=2, linestyle='solid', label=config, color=color)
            ax.fill(angles, values, color=color, alpha=0.1)
        
        # Add legend
        plt.legend(loc='upper right', bbox_to_anchor=(0.1, 0.1))
        
        plt.title('Comparison of Key Metrics Across Configurations', size=15)
        plt.tight_layout()
        plt.savefig("enhanced_capacitor_results/metrics_comparison_radar.png", dpi=150)
        plt.close()
        
        return df
        
    def generate_summary_report(self):
        """Generate a summary report of all results."""
        if not self.results:
            print("No results to generate report. Run simulations first.")
            return
            
        # Create summary dataframe
        data = []
        for config, results in self.results.items():
            row = {
                "Configuration": config,
                "Component DRs": ','.join(map(str, results["component_drs"])),
                "Total": results["total"],
                "Total DR": results["total_dr"],
                "Tesla Total": "Yes" if results["tesla_total"] else "No",
                "DR Symmetry": f"{results['dr_symmetry']:.2f}",
                "Tunneling Potential": f"{results['tunneling_potential']:.2f}",
                "Consecutive Ones": results["consecutive_ones"],
                "Energy Retention": f"{results['metrics']['energy_retention']:.2f}",
                "Tunneling Efficiency": f"{results['metrics']['tunneling_efficiency']:.2f}",
                "Convergence Strength": f"{results['metrics']['convergence_strength']:.2f}",
                "Capacity Index": f"{results['metrics']['capacity_index']:.2f}"
            }
            data.append(row)
        
        # Convert to DataFrame and save
        df = pd.DataFrame(data)
        df.to_csv("enhanced_capacitor_results/simulation_summary.csv", index=False)
        
        # Save detailed results as JSON
        with open("enhanced_capacitor_results/simulation_detailed_results.json", 'w') as f:
            json.dump(self.results, f, indent=4)
        
        return df
    
    def create_convergence_visualization(self):
        """
        Create a simplified visualization showing the 5/4 to 9 convergence process.
        """
        # Only create this for configurations with quantum arrays
        for name, results in self.results.items():
            if results["consecutive_ones"] >= 5:
                component_drs = results["component_drs"]
                
                # Find where the quantum array is
                for i in range(len(component_drs) - 4):
                    if all(component_drs[i+j] == 1 for j in range(5)):
                        # Found five consecutive 1s
                        
                        # Check if followed by 4
                        has_54_pattern = i+5 < len(component_drs) and component_drs[i+5] == 4
                        
                        plt.figure(figsize=(10, 6))
                        
                        # Draw the quantum array (five 1s)
                        for j in range(5):
                            plt.scatter(j+1, 1, s=1000, color='blue', alpha=0.7, edgecolors='black')
                            plt.text(j+1, 1, "1", ha='center', va='center', color='white', fontsize=14, fontweight='bold')
                        
                        # Draw the convergence to 5
                        plt.scatter(3, 2, s=1200, color='green', alpha=0.6, edgecolors='black')
                        plt.text(3, 2, "5", ha='center', va='center', fontsize=14, fontweight='bold')
                        
                        # Connect the 1s to 5
                        for j in range(5):
                            plt.plot([j+1, 3], [1, 2], 'k--', alpha=0.5)
                        
                        if has_54_pattern:
                            # Draw the 4 resonator
                            plt.scatter(7, 1, s=1200, color='orange', alpha=0.7, edgecolors='black')
                            plt.text(7, 1, "4", ha='center', va='center', color='white', fontsize=14, fontweight='bold')
                            
                            # Draw the 5/4 convergence
                            plt.scatter(5, 3, s=1500, color='purple', alpha=0.6, edgecolors='black')
                            plt.text(5, 3, "5/4", ha='center', va='center', fontsize=14, fontweight='bold')
                            
                            # Connect 5 and 4 to 5/4
                            plt.plot([3, 5], [2, 3], 'k-', lw=2, alpha=0.7)
                            plt.plot([7, 5], [1, 3], 'k-', lw=2, alpha=0.7)
                            
                            # Draw the final 9 output
                            plt.scatter(5, 5, s=1800, color='red', alpha=0.7, edgecolors='black')
                            plt.text(5, 5, "9", ha='center', va='center', color='white', fontsize=16, fontweight='bold')
                            
                            # Connect 5/4 to 9
                            plt.plot([5, 5], [3, 5], 'r-', lw=3, alpha=0.8)
                            
                            # Add labels
                            plt.text(3, 0.5, "Quantum Array (five 1s)", ha='center', va='center', fontsize=12)
                            plt.text(7, 0.5, "Resonator", ha='center', va='center', fontsize=12)
                            plt.text(2, 2.3, "Emergent 5", ha='center', va='center', fontsize=12)
                            plt.text(6.5, 3, "5/4 Gateway", ha='center', va='center', fontsize=12)
                            plt.text(6, 5, "Tesla Node Output", ha='center', va='center', fontsize=12)
                        else:
                            # Just show the quantum array to 5 connection
                            plt.text(3, 0.5, "Quantum Array (five 1s)", ha='center', va='center', fontsize=12)
                            plt.text(3, 2.5, "Emergent 5", ha='center', va='center', fontsize=12)
                        
                        plt.title(f"Quantum Array Convergence in {name}", fontsize=14)
                        plt.xlim(0, 8)
                        plt.ylim(0, 6)
                        plt.axis('off')
                        
                        plt.tight_layout()
                        plt.savefig(f"enhanced_capacitor_results/{name.replace('/', '_')}_convergence.png", dpi=150)
                        plt.close()
                        break
    
    def create_pathway_visualizations(self):
        """Create simplified pathway visualizations for each configuration."""
        for name, results in self.results.items():
            component_drs = results["component_drs"]
            
            plt.figure(figsize=(10, 8))
            
            # Simple layout with components in a circle
            n = len(component_drs)
            angles = np.linspace(0, 2*np.pi, n, endpoint=False)
            angles = angles + np.pi/n  # Rotate slightly for better appearance
            x = 0.5 + 0.4 * np.cos(angles)
            y = 0.5 + 0.4 * np.sin(angles)
            
            # Draw nodes
            for i, dr in enumerate(component_drs):
                # Choose color based on digital root
                if dr == 1:
                    color = 'blue'  # DR=1 (quantum potential)
                elif dr == 4:
                    color = 'orange'  # DR=4 (stability)
                elif dr == 5:
                    color = 'green'  # DR=5 (gateway)
                elif dr == 8:
                    color = 'purple'  # DR=8 (boundary)
                elif is_tesla_node(dr):
                    color = 'red'  # Tesla nodes
                else:
                    color = 'gray'  # Others
                
                plt.scatter(x[i], y[i], s=1000, color=color, alpha=0.7, edgecolors='black')
                plt.text(x[i], y[i], str(dr), ha='center', va='center', color='white', fontsize=14, fontweight='bold')
            
            # Draw connections
            for i in range(n):
                for j in range(i+1, n):
                    dr_i, dr_j = component_drs[i], component_drs[j]
                    
                    # Special connections
                    if (dr_i == 1 and dr_j == 1) or (dr_i == 5 and dr_j == 4) or (dr_i == 4 and dr_j == 5):
                        plt.plot([x[i], x[j]], [y[i], y[j]], 'r-', lw=2.5, alpha=0.7)
                    elif (dr_i == 8 and dr_j == 8):
                        plt.plot([x[i], x[j]], [y[i], y[j]], 'purple', lw=2, alpha=0.7)
                    elif abs(i - j) == 1 or abs(i - j) == n-1:  # Adjacent nodes
                        plt.plot([x[i], x[j]], [y[i], y[j]], 'k-', lw=1.5, alpha=0.5)
            
            # Highlight special pathways
            if "8/1/1/8→9" in results["convergence_pathways"]:
                # Find the 8-1-1-8 pattern
                for i in range(n - 3):
                    if component_drs[i] == 8 and component_drs[i+1] == 1 and component_drs[i+2] == 1 and component_drs[i+3] == 8:
                        # Draw the pathway
                        for j in range(3):
                            plt.plot([x[i+j], x[i+j+1]], [y[i+j], y[i+j+1]], 'red', lw=3, alpha=0.8)
                        plt.plot([x[i+3], x[i]], [y[i+3], y[i]], 'red', lw=3, alpha=0.8, linestyle='--')
                        break
            
            # Five 1s followed by 4
            for i in range(n - 5):
                if all(component_drs[i+j] == 1 for j in range(5)) and i+5 < n and component_drs[i+5] == 4:
                    # Draw the quantum array connections
                    for j in range(4):
                        plt.plot([x[i+j], x[i+j+1]], [y[i+j], y[i+j+1]], 'blue', lw=2.5, alpha=0.8)
                    # Draw the connection to 4
                    plt.plot([x[i+4], x[i+5]], [y[i+4], y[i+5]], 'green', lw=3, alpha=0.9)
                    break
            
            plt.title(f"Energy Pathways: {name}", fontsize=14)
            plt.xlim(0, 1)
            plt.ylim(0, 1)
            plt.axis('off')
            
            # Add a legend
            plt.figtext(0.5, 0.02, 
                       "Blue: DR=1 (Quantum), Orange: DR=4 (Stability), Green: DR=5 (Gateway),\n"
                       "Purple: DR=8 (Boundary), Red: Tesla Nodes (3,6,9)",
                       ha='center', fontsize=10, bbox=dict(facecolor='white', alpha=0.8))
            
            plt.tight_layout()
            plt.savefig(f"enhanced_capacitor_results/{name.replace('/', '_')}_pathways.png", dpi=150)
            plt.close()

def main():
    """Run the simplified capacitor simulation."""
    # Define configurations to test
    configurations = {
        "1511/352/775/2681": [1511, 352, 775, 2681],  # Original optimized config (8/1/1/8)
        "1511/322/745/2681": [1511, 322, 745, 2681],  # Previous config (8/7/7/8)
        "1511/352/775/2681/1511/13/4/2": [1511, 352, 775, 2681, 1511, 13, 4, 2],  # Extended with resonance platform (8/1/1/8/8/4/4/2)
        "1511/352/775/2681/1511/13/4/2/1/1/1/1/1/4": [1511, 352, 775, 2681, 1511, 13, 4, 2, 1, 1, 1, 1, 1, 4]  # Full quantum array (8/1/1/8/8/4/4/2/1/1/1/1/1/4)
    }
    
    # Create and run simulation
    simulator = SimplifiedCapacitorSimulator(configurations)
    results = simulator.run_simulations()
    
    # Generate visualizations
    simulator.create_pathway_visualizations()
    simulator.create_convergence_visualization()
    simulator.create_comparison_chart()
    
    # Generate summary report
    df = simulator.generate_summary_report()
    
    print("\nSIMULATION SUMMARY:")
    print("=" * 80)
    print(df[["Configuration", "Component DRs", "Total DR", "Tunneling Potential", "Energy Retention", "Convergence Strength", "Capacity Index"]])
    print("\nCheck the enhanced_capacitor_results directory for detailed visualizations and reports.")

if __name__ == "__main__":
    main()