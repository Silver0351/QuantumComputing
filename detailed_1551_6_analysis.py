"""
Detailed Analysis of the 1551/6 Configuration

This script performs a comprehensive analysis of the 1551/6 configuration,
examining its properties in detail to understand the mechanisms behind its
exceptional performance.
"""

import numpy as np
import matplotlib.pyplot as plt
import math
import os
from datetime import datetime

class DetailedConfigurationAnalyzer:
    """Advanced analyzer for the 1551/6 configuration."""
    
    def __init__(self, config1=1551, config2=6):
        """Initialize the analyzer."""
        self.config1 = config1
        self.config2 = config2
        self.total_protons = config1 + config2
        self.description = f"{config1}/{config2} Configuration"
        
        # Digital root calculations
        self.dr1 = self._digital_root(self.config1)
        self.dr2 = self._digital_root(self.config2)
        self.total_dr = self._digital_root(self.total_protons)
        
        # Digital root decomposition
        self.dr_decomposition1 = self._get_dr_decomposition(self.config1)
        self.dr_decomposition2 = self._get_dr_decomposition(self.config2)
        self.dr_decomposition_total = self._get_dr_decomposition(self.total_protons)
        
        # Tesla node analysis
        self.tesla_nodes1 = self._count_tesla_digits(self.config1)
        self.tesla_nodes2 = self._count_tesla_digits(self.config2)
        self.tesla_nodes_total = self._count_tesla_digits(self.total_protons)
        
        # Special properties
        self.palindromic_total = str(self.total_protons) == str(self.total_protons)[::-1]
        self.config_difference = abs(self.config1 - self.config2)
        self.has_tesla_components = self._is_tesla_node(self.dr1) or self._is_tesla_node(self.dr2)
        self.has_tesla_total = self._is_tesla_node(self.total_dr)
        
        # Initialize metrics
        self.metrics = {
            "energy_amplification": 5.0,  # From simulation
            "tesla_resonance": 1.02,      # From simulation
            "transformation_ratio": 0.03,  # From simulation
            "routing_efficiency": 0.029,   # From simulation
            "signal_quality": 0.987,       # From simulation
            "bidirectional_flow": 0.082,   # From simulation
            "dimensional_stability": 0.989  # From simulation
        }
        
        # Mathematical properties
        self.mathematical_properties = {}
        
        print(f"Initialized Detailed Analysis for {self.description}")
        print(f"Total protons: {self.total_protons}, Digital root: {self.total_dr}")
        print(f"Config1 DR: {self.dr1}, Config2 DR: {self.dr2}")
        
        # Calculate advanced properties
        self._calculate_mathematical_properties()
    
    def _digital_root(self, n):
        """Calculate digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _is_tesla_node(self, n):
        """Check if a number is a Tesla node (3, 6, or 9)."""
        return self._digital_root(n) in [3, 6, 9]
    
    def _get_dr_decomposition(self, n):
        """Get digital root decomposition of a number."""
        digits = [int(d) for d in str(n)]
        sums = []
        current_sum = 0
        
        # Calculate progressive sums
        for d in digits:
            current_sum += d
            sums.append(current_sum)
        
        # Calculate digital roots at each step
        dr_steps = [self._digital_root(s) for s in sums]
        
        return {
            "digits": digits,
            "sums": sums,
            "dr_steps": dr_steps,
            "final_dr": self._digital_root(n)
        }
    
    def _count_tesla_digits(self, n):
        """Count Tesla digits (3, 6, 9) in a number."""
        digits = [int(d) for d in str(n)]
        tesla_count = sum(1 for d in digits if d in [3, 6, 9])
        return tesla_count
    
    def _calculate_mathematical_properties(self):
        """Calculate advanced mathematical properties."""
        # 1. Unified Digital Root Pathway analysis
        # Analyze the pathway from component digital roots to total digital root
        udp = {
            "path": f"{self.dr1} + {self.dr2} → {self.total_dr}",
            "tesla_node_path": f"{self.dr1} ({self._is_tesla_node(self.dr1)}) + {self.dr2} ({self._is_tesla_node(self.dr2)}) → {self.total_dr} ({self._is_tesla_node(self.total_dr)})",
            "tesla_completion": all(self._is_tesla_node(dr) for dr in [self.dr1, self.dr2, self.total_dr]),
            "dr_mathematical_path": f"{self.dr1} + {self.dr2} = {self.dr1 + self.dr2} → DR({self.dr1 + self.dr2}) = {self._digital_root(self.dr1 + self.dr2)}"
        }
        
        # 2. Digital Root Acceleration Analysis
        # Analyze how digital roots evolve within the numbers
        dr_acceleration = {
            "config1_dr_steps": self.dr_decomposition1["dr_steps"],
            "config2_dr_steps": self.dr_decomposition2["dr_steps"],
            "total_dr_steps": self.dr_decomposition_total["dr_steps"],
            "config1_tesla_convergence": [i for i, dr in enumerate(self.dr_decomposition1["dr_steps"]) if self._is_tesla_node(dr)],
            "config2_tesla_convergence": [i for i, dr in enumerate(self.dr_decomposition2["dr_steps"]) if self._is_tesla_node(dr)],
            "total_tesla_convergence": [i for i, dr in enumerate(self.dr_decomposition_total["dr_steps"]) if self._is_tesla_node(dr)]
        }
        
        # 3. Resonance factor analysis
        # Calculate resonance based on digital root patterns
        resonance_analysis = {
            "tesla_factor": (self.tesla_nodes1 + self.tesla_nodes2 + self.tesla_nodes_total) / (len(str(self.config1)) + len(str(self.config2)) + len(str(self.total_protons))),
            "dr_symmetry": 1.0 - abs(self.dr1 - self.dr2) / 9,
            "dr_convergence": self._is_tesla_node(self.total_dr) and (self.dr1 + self.dr2) % 9 == self.total_dr % 9,
            "digital_root_product": (self.dr1 * self.dr2) % 9,
            "is_product_tesla": self._is_tesla_node((self.dr1 * self.dr2) % 9)
        }
        
        # 4. Bidirectional flow analysis
        # Analyze properties related to bidirectional flow
        flow_analysis = {
            "size_ratio": min(self.config1, self.config2) / max(self.config1, self.config2),
            "digital_root_harmony": self._is_tesla_node(self.dr1) and self._is_tesla_node(self.dr2),
            "tesla_node_balance": abs(sum(1 for d in str(self.config1) if int(d) in [3, 6, 9]) - 
                                     sum(1 for d in str(self.config2) if int(d) in [3, 6, 9])),
            "dr_flow_potential": 1.0 if (self.dr1 in [3, 6, 9] and self.dr2 in [3, 6, 9]) else 0.5 if (self.dr1 in [3, 6, 9] or self.dr2 in [3, 6, 9]) else 0.1
        }
        
        # 5. Dimensional stability analysis
        # Analyze stability properties
        stability_analysis = {
            "tesla_component_ratio": sum(1 for dr in [self.dr1, self.dr2, self.total_dr] if self._is_tesla_node(dr)) / 3,
            "digit_pattern_stability": 1.0 - len(set(str(self.config1) + str(self.config2))) / 10,  # More unique digits = less stable
            "dr_stability_factor": 1.0 if self._is_tesla_node(self.total_dr) else 0.5,
            "structure_balance": 1.0 - abs(len(str(self.config1)) - len(str(self.config2))) / max(len(str(self.config1)), len(str(self.config2)))
        }
        
        # 6. Transformation analysis
        # Analyze energy transformation capabilities
        transformation_analysis = {
            "dr_transition_complexity": len(set(self.dr_decomposition1["dr_steps"] + self.dr_decomposition2["dr_steps"])),
            "tesla_transition_count": sum(1 for dr1, dr2 in zip(self.dr_decomposition1["dr_steps"][:-1], self.dr_decomposition1["dr_steps"][1:]) 
                                        if self._is_tesla_node(dr1) != self._is_tesla_node(dr2)) +
                                     sum(1 for dr1, dr2 in zip(self.dr_decomposition2["dr_steps"][:-1], self.dr_decomposition2["dr_steps"][1:]) 
                                        if self._is_tesla_node(dr1) != self._is_tesla_node(dr2)),
            "transformation_pattern": "".join(['T' if self._is_tesla_node(dr) else 'N' for dr in self.dr_decomposition_total["dr_steps"]]),
            "tesla_to_non_tesla_ratio": sum(1 for dr in self.dr_decomposition_total["dr_steps"] if self._is_tesla_node(dr)) / 
                                        (len(self.dr_decomposition_total["dr_steps"]) - 
                                         sum(1 for dr in self.dr_decomposition_total["dr_steps"] if self._is_tesla_node(dr)) + 1e-10)
        }
        
        # 7. 3-6-9 pattern analysis
        # Analyze the 3-6-9 patterns in the configuration
        tesla_pattern_analysis = {
            "has_3_6_9_sequence": "369" in str(self.config1) or "369" in str(self.config2) or "369" in str(self.total_protons),
            "has_9_6_3_sequence": "963" in str(self.config1) or "963" in str(self.config2) or "963" in str(self.total_protons),
            "has_3_to_6_to_9_path": self.dr1 == 3 and self.dr2 == 6 and self.total_dr == 9,
            "tesla_node_count": sum(1 for d in str(self.config1) + str(self.config2) + str(self.total_protons) if int(d) in [3, 6, 9]),
            "tesla_node_percentage": sum(1 for d in str(self.config1) + str(self.config2) + str(self.total_protons) if int(d) in [3, 6, 9]) / 
                                     (len(str(self.config1)) + len(str(self.config2)) + len(str(self.total_protons)))
        }
        
        # 8. Digital root synergy analysis
        # Analyze how digital roots work together
        synergy_analysis = {
            "dr_sum": (self.dr1 + self.dr2) % 9 or 9,
            "dr_product": (self.dr1 * self.dr2) % 9 or 9,
            "dr_sum_equals_total": (self.dr1 + self.dr2) % 9 == self.total_dr % 9,
            "dr_product_equals_total": (self.dr1 * self.dr2) % 9 == self.total_dr % 9,
            "forms_unique_dr_triad": len(set([self.dr1, self.dr2, self.total_dr])) == 3
        }
        
        # Store all the property analyses
        self.mathematical_properties = {
            "unified_dr_pathway": udp,
            "dr_acceleration": dr_acceleration,
            "resonance_analysis": resonance_analysis,
            "flow_analysis": flow_analysis,
            "stability_analysis": stability_analysis,
            "transformation_analysis": transformation_analysis,
            "tesla_pattern_analysis": tesla_pattern_analysis,
            "synergy_analysis": synergy_analysis
        }
    
    def generate_detailed_report(self, output_path="results/1551_6_detailed_analysis.txt"):
        """Generate a detailed analysis report."""
        # Create results directory if needed
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        with open(output_path, "w") as f:
            f.write("DETAILED ANALYSIS: 1551/6 CONFIGURATION\n")
            f.write("=" * 60 + "\n\n")
            f.write(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            # Basic Configuration Information
            f.write("BASIC CONFIGURATION\n")
            f.write("-" * 60 + "\n")
            f.write(f"Configuration: {self.config1}/{self.config2}\n")
            f.write(f"Total Protons: {self.total_protons}\n")
            f.write(f"Digital Roots: DR1={self.dr1}, DR2={self.dr2}, Total={self.total_dr}\n")
            f.write(f"Tesla Node Components: {self._is_tesla_node(self.dr1)}, {self._is_tesla_node(self.dr2)}\n")
            f.write(f"Tesla Node Total: {self._is_tesla_node(self.total_dr)}\n")
            f.write(f"Configuration Difference: {self.config_difference}\n")
            f.write(f"Palindromic Total: {self.palindromic_total}\n\n")
            
            # Performance Metrics Summary
            f.write("PERFORMANCE METRICS\n")
            f.write("-" * 60 + "\n")
            for key, value in self.metrics.items():
                metric_name = key.replace("_", " ").title()
                f.write(f"{metric_name}: {value:.4f}\n")
            f.write("\n")
            
            # Unified Digital Root Pathway
            udp = self.mathematical_properties["unified_dr_pathway"]
            f.write("UNIFIED DIGITAL ROOT PATHWAY\n")
            f.write("-" * 60 + "\n")
            f.write(f"DR Path: {udp['path']}\n")
            f.write(f"Tesla Node Path: {udp['tesla_node_path']}\n")
            f.write(f"Tesla Completion: {udp['tesla_completion']}\n")
            f.write(f"Mathematical Path: {udp['dr_mathematical_path']}\n\n")
            
            # Digital Root Acceleration
            dra = self.mathematical_properties["dr_acceleration"]
            f.write("DIGITAL ROOT ACCELERATION\n")
            f.write("-" * 60 + "\n")
            f.write(f"Config1 DR Steps: {dra['config1_dr_steps']}\n")
            f.write(f"Config2 DR Steps: {dra['config2_dr_steps']}\n")
            f.write(f"Total DR Steps: {dra['total_dr_steps']}\n")
            f.write(f"Config1 Tesla Convergence at positions: {dra['config1_tesla_convergence']}\n")
            f.write(f"Config2 Tesla Convergence at positions: {dra['config2_tesla_convergence']}\n")
            f.write(f"Total Tesla Convergence at positions: {dra['total_tesla_convergence']}\n\n")
            
            # Resonance Analysis
            ra = self.mathematical_properties["resonance_analysis"]
            f.write("RESONANCE ANALYSIS\n")
            f.write("-" * 60 + "\n")
            f.write(f"Tesla Factor: {ra['tesla_factor']:.4f}\n")
            f.write(f"DR Symmetry: {ra['dr_symmetry']:.4f}\n")
            f.write(f"DR Convergence: {ra['dr_convergence']}\n")
            f.write(f"Digital Root Product: {ra['digital_root_product']}\n")
            f.write(f"Is Product Tesla: {ra['is_product_tesla']}\n\n")
            
            # Flow Analysis
            fa = self.mathematical_properties["flow_analysis"]
            f.write("BIDIRECTIONAL FLOW ANALYSIS\n")
            f.write("-" * 60 + "\n")
            f.write(f"Size Ratio: {fa['size_ratio']:.6f}\n")
            f.write(f"Digital Root Harmony: {fa['digital_root_harmony']}\n")
            f.write(f"Tesla Node Balance: {fa['tesla_node_balance']}\n")
            f.write(f"DR Flow Potential: {fa['dr_flow_potential']:.2f}\n\n")
            
            # Stability Analysis
            sa = self.mathematical_properties["stability_analysis"]
            f.write("DIMENSIONAL STABILITY ANALYSIS\n")
            f.write("-" * 60 + "\n")
            f.write(f"Tesla Component Ratio: {sa['tesla_component_ratio']:.4f}\n")
            f.write(f"Digit Pattern Stability: {sa['digit_pattern_stability']:.4f}\n")
            f.write(f"DR Stability Factor: {sa['dr_stability_factor']:.4f}\n")
            f.write(f"Structure Balance: {sa['structure_balance']:.4f}\n\n")
            
            # Transformation Analysis
            ta = self.mathematical_properties["transformation_analysis"]
            f.write("TRANSFORMATION ANALYSIS\n")
            f.write("-" * 60 + "\n")
            f.write(f"DR Transition Complexity: {ta['dr_transition_complexity']}\n")
            f.write(f"Tesla Transition Count: {ta['tesla_transition_count']}\n")
            f.write(f"Transformation Pattern: {ta['transformation_pattern']}\n")
            f.write(f"Tesla to Non-Tesla Ratio: {ta['tesla_to_non_tesla_ratio']:.4f}\n\n")
            
            # Tesla Pattern Analysis
            tpa = self.mathematical_properties["tesla_pattern_analysis"]
            f.write("3-6-9 PATTERN ANALYSIS\n")
            f.write("-" * 60 + "\n")
            f.write(f"Has 3-6-9 Sequence: {tpa['has_3_6_9_sequence']}\n")
            f.write(f"Has 9-6-3 Sequence: {tpa['has_9_6_3_sequence']}\n")
            f.write(f"Has 3→6→9 Path: {tpa['has_3_to_6_to_9_path']}\n")
            f.write(f"Tesla Node Count: {tpa['tesla_node_count']}\n")
            f.write(f"Tesla Node Percentage: {tpa['tesla_node_percentage']:.4f}\n\n")
            
            # Synergy Analysis
            syn = self.mathematical_properties["synergy_analysis"]
            f.write("DIGITAL ROOT SYNERGY ANALYSIS\n")
            f.write("-" * 60 + "\n")
            f.write(f"DR Sum (mod 9): {syn['dr_sum']}\n")
            f.write(f"DR Product (mod 9): {syn['dr_product']}\n")
            f.write(f"DR Sum Equals Total: {syn['dr_sum_equals_total']}\n")
            f.write(f"DR Product Equals Total: {syn['dr_product_equals_total']}\n")
            f.write(f"Forms Unique DR Triad: {syn['forms_unique_dr_triad']}\n\n")
            
            # Key Insights
            f.write("KEY INSIGHTS\n")
            f.write("-" * 60 + "\n")
            
            # Identify key insights based on the analysis
            insights = []
            
            # 3-6-9 Pathway
            if tpa['has_3_to_6_to_9_path']:
                insights.append("The configuration forms a perfect 3→6→9 digital root pathway, completing the Tesla node progression.")
            
            # Tesla component ratio
            if sa['tesla_component_ratio'] > 0.66:
                insights.append(f"High Tesla component ratio ({sa['tesla_component_ratio']:.2f}) suggests exceptional stability and resonance.")
            
            # Bidirectional flow potential
            if fa['digital_root_harmony'] and fa['dr_flow_potential'] > 0.5:
                insights.append("Digital root harmony between components creates ideal conditions for bidirectional energy flow.")
            
            # Size ratio insight
            if fa['size_ratio'] < 0.01:
                insights.append(f"The extreme size difference ({fa['size_ratio']:.6f}) creates unique energy gradient conditions.")
            
            # Transformation pattern insight
            if 'TNT' in ta['transformation_pattern'] or 'NTN' in ta['transformation_pattern']:
                insights.append("The transformation pattern contains Tesla-NonTesla-Tesla sequences, facilitating energy state transitions.")
            
            # DR synergy insights
            if syn['dr_sum_equals_total'] and syn['dr_product_equals_total']:
                insights.append("Both the sum and product of component digital roots equal the total digital root, creating perfect synergy.")
            elif syn['dr_sum_equals_total']:
                insights.append("The sum of component digital roots equals the total digital root, indicating additive synergy.")
            elif syn['dr_product_equals_total']:
                insights.append("The product of component digital roots equals the total digital root, indicating multiplicative synergy.")
            
            # Unique DR triad
            if syn['forms_unique_dr_triad']:
                insights.append("The configuration forms a unique digital root triad, covering diverse energy states.")
            
            # Tesla Node percentage
            if tpa['tesla_node_percentage'] > 0.3:
                insights.append(f"High Tesla node percentage ({tpa['tesla_node_percentage']:.2f}) suggests enhanced resonance capabilities.")
            
            # Write all insights
            for i, insight in enumerate(insights):
                f.write(f"{i+1}. {insight}\n")
            
            if not insights:
                f.write("No exceptional insights detected based on mathematical analysis.\n")
        
        print(f"Detailed analysis report generated: {output_path}")
        return output_path
    
    def generate_visualizations(self, output_dir="results"):
        """Generate visualizations for the analysis."""
        # Create output directory if needed
        os.makedirs(output_dir, exist_ok=True)
        
        # 1. Digital Root Pathway Visualization
        self._visualize_dr_pathway(os.path.join(output_dir, "dr_pathway.png"))
        
        # 2. Tesla Node Distribution Visualization
        self._visualize_tesla_distribution(os.path.join(output_dir, "tesla_distribution.png"))
        
        # 3. Key Metrics Visualization
        self._visualize_key_metrics(os.path.join(output_dir, "key_metrics.png"))
        
        # 4. Bifurcation Diagram (conceptual)
        self._visualize_bifurcation(os.path.join(output_dir, "bifurcation.png"))
        
        # 5. Digital Root Transition Network
        self._visualize_dr_network(os.path.join(output_dir, "dr_network.png"))
        
        # 6. 3-6-9 Tesla Node Pathway
        self._visualize_369_pathway(os.path.join(output_dir, "369_pathway.png"))
        
        print(f"Visualizations generated in {output_dir}")
    
    def _visualize_dr_pathway(self, output_path):
        """Visualize the digital root pathway."""
        plt.figure(figsize=(10, 6))
        
        # Extract digital root steps
        dr_steps1 = self.mathematical_properties["dr_acceleration"]["config1_dr_steps"]
        dr_steps2 = self.mathematical_properties["dr_acceleration"]["config2_dr_steps"]
        dr_steps_total = self.mathematical_properties["dr_acceleration"]["total_dr_steps"]
        
        # Plot component 1 DR steps
        x1 = np.arange(len(dr_steps1))
        y1 = dr_steps1
        plt.plot(x1, y1, 'bo-', label=f"Component 1 ({self.config1})")
        
        # Highlight Tesla nodes
        tesla_indices1 = [i for i, dr in enumerate(dr_steps1) if self._is_tesla_node(dr)]
        plt.plot(np.array(tesla_indices1), np.array([dr_steps1[i] for i in tesla_indices1]), 'ro', markersize=10)
        
        # Plot component 2 DR steps if there are enough steps
        if len(dr_steps2) > 1:
            x2 = np.arange(len(dr_steps2))
            y2 = dr_steps2
            plt.plot(x2, y2, 'go-', label=f"Component 2 ({self.config2})")
            
            # Highlight Tesla nodes
            tesla_indices2 = [i for i, dr in enumerate(dr_steps2) if self._is_tesla_node(dr)]
            plt.plot(np.array(tesla_indices2), np.array([dr_steps2[i] for i in tesla_indices2]), 'ro', markersize=10)
        
        # Plot total DR steps
        x_total = np.arange(len(dr_steps_total))
        y_total = dr_steps_total
        plt.plot(x_total, y_total, 'ko-', label=f"Total ({self.total_protons})")
        
        # Highlight Tesla nodes
        tesla_indices_total = [i for i, dr in enumerate(dr_steps_total) if self._is_tesla_node(dr)]
        plt.plot(np.array(tesla_indices_total), np.array([dr_steps_total[i] for i in tesla_indices_total]), 'ro', markersize=10)
        
        # Highlight Tesla nodes in legend
        plt.plot([], [], 'ro', markersize=10, label="Tesla Nodes (3,6,9)")
        
        # Draw horizontal lines at Tesla nodes
        for tesla_node in [3, 6, 9]:
            plt.axhline(y=tesla_node, color='r', linestyle='--', alpha=0.3)
        
        plt.title("Digital Root Pathway Visualization")
        plt.xlabel("Digit Position")
        plt.ylabel("Digital Root Value")
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()
    
    def _visualize_tesla_distribution(self, output_path):
        """Visualize Tesla node distribution in the configuration."""
        plt.figure(figsize=(8, 6))
        
        # Count digits in each number
        digits1 = [int(d) for d in str(self.config1)]
        digits2 = [int(d) for d in str(self.config2)]
        digits_total = [int(d) for d in str(self.total_protons)]
        
        # Count occurrences of each digit
        counts1 = [0] * 10
        for d in digits1:
            counts1[d] += 1
        
        counts2 = [0] * 10
        for d in digits2:
            counts2[d] += 1
        
        counts_total = [0] * 10
        for d in digits_total:
            counts_total[d] += 1
        
        # Combined counts
        combined_counts = [counts1[i] + counts2[i] + counts_total[i] for i in range(10)]
        
        # Create bar chart with special highlighting for Tesla nodes
        bar_colors = ['gray'] * 10
        for i in [3, 6, 9]:
            bar_colors[i] = 'red'
        
        plt.bar(range(10), combined_counts, color=bar_colors)
        plt.xticks(range(10))
        plt.xlabel("Digit")
        plt.ylabel("Frequency")
        plt.title("Digit Distribution in 1551/6 Configuration")
        
        # Add annotation for Tesla nodes
        for i in [3, 6, 9]:
            plt.text(i, combined_counts[i] + 0.2, f"Tesla Node", ha='center', rotation=90, fontsize=8, color='red')
        
        # Add totals as text
        plt.text(0.5, 0.95, f"Total Digits: {len(digits1) + len(digits2) + len(digits_total)}", 
                 transform=plt.gca().transAxes, ha='center', bbox=dict(facecolor='white', alpha=0.5))
        plt.text(0.5, 0.9, f"Tesla Nodes: {sum(combined_counts[i] for i in [3, 6, 9])}", 
                 transform=plt.gca().transAxes, ha='center', bbox=dict(facecolor='lightpink', alpha=0.5))
        
        plt.grid(True, axis='y', alpha=0.3)
        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()
    
    def _visualize_key_metrics(self, output_path):
        """Visualize key metrics from the simulation."""
        plt.figure(figsize=(10, 6))
        
        # Prepare metrics
        metrics = list(self.metrics.keys())
        values = list(self.metrics.values())
        
        # Create radar chart (polar plot)
        angles = np.linspace(0, 2 * np.pi, len(metrics), endpoint=False).tolist()
        angles += angles[:1]  # Close the polygon
        
        values += values[:1]  # Close the polygon
        
        # Plot metrics
        ax = plt.subplot(111, polar=True)
        ax.plot(angles, values, 'o-', linewidth=2)
        ax.fill(angles, values, alpha=0.25)
        
        # Set labels
        plt.xticks(angles[:-1], [m.replace("_", " ").title() for m in metrics])
        
        plt.title("Key Metrics for 1551/6 Configuration")
        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()
    
    def _visualize_bifurcation(self, output_path):
        """Visualize a conceptual bifurcation diagram showing bidirectional flow."""
        plt.figure(figsize=(10, 6))
        
        # Create a model of energy flow bifurcation
        x = np.linspace(0, 10, 1000)
        
        # Forward flow
        y1 = 0.5 * np.sin(x) * np.exp(0.2 * x) + np.sin(2 * x)
        
        # Reverse flow
        y2 = -0.5 * np.sin(x + np.pi/4) * np.exp(0.2 * x) - np.sin(2 * x + np.pi/4)
        
        # Bifurcation points
        bifurcation_x = [2, 4, 6, 8]
        bifurcation_y = [y1[int(200 * x)] for x in [2, 4, 6, 8]]
        
        # Plot
        plt.plot(x, y1, 'b-', label="Forward Energy Flow", alpha=0.7)
        plt.plot(x, y2, 'g-', label="Reverse Energy Flow", alpha=0.7)
        plt.scatter(bifurcation_x, bifurcation_y, color='red', s=100, zorder=5, label="Bifurcation Points")
        
        # Mark Tesla nodes
        plt.text(2, bifurcation_y[0] + 0.5, "3", fontsize=20, ha='center', va='center', 
                 bbox=dict(facecolor='red', alpha=0.2, boxstyle='circle'))
        plt.text(4, bifurcation_y[1] + 0.5, "6", fontsize=20, ha='center', va='center',
                 bbox=dict(facecolor='red', alpha=0.2, boxstyle='circle'))
        plt.text(6, bifurcation_y[2] + 0.5, "9", fontsize=20, ha='center', va='center',
                 bbox=dict(facecolor='red', alpha=0.2, boxstyle='circle'))
        plt.text(8, bifurcation_y[3] + 0.5, "3", fontsize=20, ha='center', va='center',
                 bbox=dict(facecolor='red', alpha=0.2, boxstyle='circle'))
        
        plt.title("Conceptual Bifurcation Diagram - Bidirectional Energy Flow")
        plt.xlabel("Dimensional Axis")
        plt.ylabel("Energy State")
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()
    
    def _visualize_dr_network(self, output_path):
        """Visualize the digital root transition network."""
        plt.figure(figsize=(8, 8))
        
        # Define node positions in a circle
        angles = np.linspace(0, 2 * np.pi, 9, endpoint=False)
        node_pos = {i+1: (np.cos(angles[i]), np.sin(angles[i])) for i in range(9)}
        
        # Draw nodes
        for i in range(1, 10):
            color = 'red' if i in [3, 6, 9] else 'lightblue'
            edge_color = 'red' if i in [3, 6, 9] else 'black'
            size = 1200 if i in [3, 6, 9] else 800
            plt.scatter(node_pos[i][0], node_pos[i][1], s=size, color=color, edgecolor=edge_color, zorder=5)
            plt.text(node_pos[i][0], node_pos[i][1], str(i), ha='center', va='center', fontsize=18, zorder=10)
        
        # Draw connection between component DRs and total DR
        plt.plot([node_pos[self.dr1][0], node_pos[self.dr2][0]], 
                 [node_pos[self.dr1][1], node_pos[self.dr2][1]], 
                 'b-', linewidth=2, alpha=0.7, zorder=1, label="Component Connection")
        
        # Draw connection to total
        midpoint_x = (node_pos[self.dr1][0] + node_pos[self.dr2][0]) / 2
        midpoint_y = (node_pos[self.dr1][1] + node_pos[self.dr2][1]) / 2
        
        plt.plot([midpoint_x, node_pos[self.total_dr][0]], 
                 [midpoint_y, node_pos[self.total_dr][1]], 
                 'g-', linewidth=2, alpha=0.7, zorder=1, label="Result Connection")
        
        # Highlight special connections
        if self.dr1 in [3, 6, 9] and self.dr2 in [3, 6, 9] and self.total_dr in [3, 6, 9]:
            # Tesla node to Tesla node
            plt.plot([node_pos[self.dr1][0], node_pos[self.dr2][0]], 
                     [node_pos[self.dr1][1], node_pos[self.dr2][1]], 
                     'r-', linewidth=3, alpha=0.5, zorder=2)
            
            plt.plot([midpoint_x, node_pos[self.total_dr][0]], 
                     [midpoint_y, node_pos[self.total_dr][1]], 
                     'r-', linewidth=3, alpha=0.5, zorder=2)
        
        # Draw Digital Root Circle
        circle = plt.Circle((0, 0), 1.1, fill=False, linestyle='--', color='gray', alpha=0.5)
        plt.gca().add_patch(circle)
        
        # Draw Tesla Triangle
        tesla_x = [node_pos[3][0], node_pos[6][0], node_pos[9][0], node_pos[3][0]]
        tesla_y = [node_pos[3][1], node_pos[6][1], node_pos[9][1], node_pos[3][1]]
        plt.plot(tesla_x, tesla_y, 'r--', alpha=0.7, linewidth=2, label="Tesla Triangle")
        
        plt.title(f"Digital Root Network for {self.config1}/{self.config2} Configuration")
        plt.axis('equal')
        plt.axis('off')
        plt.legend(loc='upper center', bbox_to_anchor=(0.5, -0.05), ncol=3)
        plt.tight_layout()
        plt.savefig(output_path)
        plt.close()
    
    def _visualize_369_pathway(self, output_path):
        """Visualize the 3-6-9 Tesla node pathway."""
        plt.figure(figsize=(10, 6))
        
        # Create a Tesla node progression visualization
        x = np.arange(3)
        y = [3, 6, 9]
        
        # Plot the progression
        plt.plot(x, y, 'ro-', markersize=20, linewidth=3)
        
        # Add labels
        for i, val in enumerate(y):
            plt.text(x[i], y[i] + 0.5, str(val), fontsize=24, ha='center', va='center',
                    bbox=dict(facecolor='white', alpha=0.7))
        
        # Add configuration labels
        plt.text(0, 3 - 1, f"Component 1\nDR = {self.dr1}", fontsize=12, ha='center', va='center',
                bbox=dict(facecolor='lightblue', alpha=0.7))
        
        plt.text(1, 6 - 1, f"Component 2\nDR = {self.dr2}", fontsize=12, ha='center', va='center',
                bbox=dict(facecolor='lightblue', alpha=0.7))
        
        plt.text(2, 9 - 1, f"Total\nDR = {self.total_dr}", fontsize=12, ha='center', va='center',
                bbox=dict(facecolor='lightblue', alpha=0.7))
        
        # Add energy flow arrows
        plt.annotate("", xy=(0.9, 5.5), xytext=(0.1, 3.5),
                    arrowprops=dict(facecolor='blue', shrink=0.05, width=3, headwidth=10))
        
        plt.annotate("", xy=(1.9, 8.5), xytext=(1.1, 6.5),
                    arrowprops=dict(facecolor='blue', shrink=0.05, width=3, headwidth=10))
        
        # Add bidirectional arrows
        plt.annotate("", xy=(0.1, 3.5), xytext=(0.9, 5.5),
                    arrowprops=dict(facecolor='green', shrink=0.05, width=1.5, headwidth=7, alpha=0.7))
        
        plt.annotate("", xy=(1.1, 6.5), xytext=(1.9, 8.5),
                    arrowprops=dict(facecolor='green', shrink=0.05, width=1.5, headwidth=7, alpha=0.7))
        
        # Add explanation
        plt.figtext(0.5, 0.01, 
                   "The 1551/6 configuration creates a perfect 3→6→9 Tesla node progression,\n"
                   "enabling bidirectional energy flow and dimensional stability.", 
                   ha='center', fontsize=12, bbox=dict(facecolor='white', alpha=0.7))
        
        plt.title("Tesla Node (3-6-9) Progression Pathway")
        plt.ylim(0, 12)
        plt.xlim(-1, 3)
        plt.xticks([])
        plt.yticks([])
        plt.grid(False)
        plt.tight_layout(rect=[0, 0.05, 1, 0.95])
        plt.savefig(output_path)
        plt.close()

def run_detailed_analysis():
    """Run detailed analysis of the 1551/6 configuration."""
    print("==== Detailed 1551/6 Configuration Analysis ====")
    
    # Create results directory if needed
    if not os.path.exists("results"):
        os.makedirs("results")
    
    # Create analyzer
    analyzer = DetailedConfigurationAnalyzer(1551, 6)
    
    # Generate report
    report_path = analyzer.generate_detailed_report()
    
    # Generate visualizations
    analyzer.generate_visualizations()
    
    print(f"\nAnalysis complete. Results saved to the 'results' directory")
    print(f"Report: {report_path}")
    
    return analyzer.mathematical_properties

if __name__ == "__main__":
    # Run the detailed analysis
    properties = run_detailed_analysis()