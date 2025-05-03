"""
Enhanced Multidimensional Capacitor Simulation

This script extends our capacitor testing framework to validate advanced configurations
with tunneling, quantum arrays, and convergent pathways.
"""

import numpy as np
import matplotlib.pyplot as plt
import os
import json
import pandas as pd
from scipy import signal
import time
from matplotlib.patches import FancyArrowPatch
from mpl_toolkits.mplot3d import proj3d
import matplotlib.colors as mcolors
from matplotlib.colors import LinearSegmentedColormap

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

class EnhancedCapacitorSimulator:
    """
    Simulates enhanced multidimensional capacitor configurations with
    advanced transfer mechanisms, quantum arrays, and convergent pathways.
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
        
        # Check for 10/10 multiplicative dimensional access
        for i in range(len(drs) - 1):
            if drs[i] == 1 and drs[i+1] == 1:
                # Calculate sums to check for 10/10 pattern
                comp_sum_i = sum(int(digit) for digit in str(self.components[i]))
                comp_sum_i_plus_1 = sum(int(digit) for digit in str(self.components[i+1]))
                
                if comp_sum_i == 10 and comp_sum_i_plus_1 == 10:
                    pathways.append("10/10→1/1")
        
        return pathways if pathways else ["None identified"]
    
    def simulate_capacitor_behavior(self, name, components):
        """
        Simulate the behavior of a capacitor configuration with enhanced analysis
        of tunneling and convergence effects.
        
        Args:
            name: Name of the configuration
            components: List of component values
        
        Returns:
            Dictionary of simulation results
        """
        print(f"Simulating behavior for {name}...")
        
        # Get component digital roots
        component_drs = [calculate_digital_root(comp) for comp in components]
        
        # Generate input signal (charge phase followed by discharge phase)
        t = np.linspace(0, 10, 1000)  # Time points
        input_signal = np.zeros_like(t)
        input_signal[t < 3] = 1.0  # Charging for t < 3
        
        # Response properties based on configuration characteristics
        consecutive_ones = self._count_consecutive_values(component_drs, 1)
        dr_symmetry = self._analyze_dr_symmetry(component_drs)
        tunneling_potential = self._calculate_tunneling_potential(component_drs)
        
        # Simulate charge and discharge behavior
        charge_state = np.zeros(len(components))
        output_signal = np.zeros_like(t)
        
        # Capacitor metrics
        charge_rate = 0.3 + 0.1 * dr_symmetry
        discharge_delay = 0.5 + 0.3 * consecutive_ones  # More consecutive 1s = longer delay
        discharge_smoothness = 0.7 - 0.1 * tunneling_potential  # Higher tunneling = less smooth
        
        # Simulate time evolution
        for i, time in enumerate(t):
            input_val = input_signal[i]
            
            # Charge phase
            if input_val > 0:
                # Distribute charge across components based on digital roots
                for j, dr in enumerate(component_drs):
                    # Tesla nodes charge faster
                    charge_factor = 1.2 if is_tesla_node(dr) else 1.0
                    # Components with DR=1 have higher capacity
                    capacity_factor = 1.3 if dr == 1 else 1.0
                    
                    # Update charge
                    charge_state[j] += input_val * charge_rate * charge_factor * capacity_factor / len(components)
                    # Cap at maximum capacity (based on digital root)
                    charge_state[j] = min(charge_state[j], dr * 0.5)
            
            # Discharge phase - more complex based on configuration
            else:
                # Calculate time since charging stopped
                discharge_time = time - 3
                
                # Only start discharging after delay
                if discharge_time > discharge_delay:
                    # Generate different discharge patterns based on configuration
                    
                    # Configurations with quantum arrays (consecutive 1s) create pulsed discharge
                    if consecutive_ones >= 5:
                        # Create pulsed output
                        pulse_freq = 5 + tunneling_potential
                        pulse_effect = 0.5 * np.sin(pulse_freq * discharge_time) * np.exp(-0.2 * discharge_time)
                        output_signal[i] += pulse_effect
                    
                    # Configurations with high tunneling potential have non-linear discharge
                    if tunneling_potential > 3.0:
                        # Non-linear discharge with sudden energy bursts
                        burst_times = [1.0, 2.0, 3.0, 4.0]  # Times when energy bursts occur
                        for burst_time in burst_times:
                            if abs(discharge_time - burst_time) < 0.2:
                                output_signal[i] += 0.3 * np.exp(-5 * abs(discharge_time - burst_time))
                    
                    # Configurations with 5/4 convergence pathway have focused discharge
                    has_54_pathway = any("5/4→9" in pathway for pathway in 
                                        self._identify_convergence_pathways(component_drs))
                    if has_54_pathway:
                        # Focused discharge at specific time
                        focus_time = 2.5  # Time of focused discharge
                        focus_effect = 0.7 * np.exp(-10 * (discharge_time - focus_time)**2)
                        output_signal[i] += focus_effect
                    
                    # Standard exponential discharge component
                    discharge_rate = 0.2 + 0.05 * dr_symmetry
                    standard_discharge = sum(charge_state) * np.exp(-discharge_rate * discharge_time)
                    output_signal[i] += 0.2 * standard_discharge
                    
                    # Update charge state
                    for j in range(len(charge_state)):
                        charge_state[j] *= (1 - 0.05 * discharge_rate)
        
        # Calculate metrics
        charging_efficiency = np.max(output_signal) / np.max(input_signal)
        energy_retention = np.sum(output_signal[t >= 3]) / np.sum(input_signal[t < 3])
        discharge_duration = np.sum(output_signal[t >= 3] > 0.05) / len(t[t >= 3])
        
        # Advanced metrics
        tunneling_efficiency = 0
        if consecutive_ones >= 5:
            # Measure tunneling efficiency by pulse coherence
            tunneling_efficiency = np.max(output_signal[t >= 5]) / np.max(output_signal[t >= 3])
        
        convergence_strength = 0
        has_54_pathway = any("5/4→9" in pathway for pathway in 
                           self._identify_convergence_pathways(component_drs))
        if has_54_pathway:
            # Measure convergence strength by focus peak height
            convergence_strength = np.max(output_signal[t >= 5]) / np.mean(output_signal[t >= 3])
        
        # Harmonic analysis
        fft_output = np.abs(np.fft.rfft(output_signal))
        harmonic_richness = np.sum(fft_output[1:]) / (np.sum(fft_output) + 1e-10)
        
        # Create metrics dictionary
        metrics = {
            "charging_efficiency": charging_efficiency,
            "energy_retention": energy_retention,
            "discharge_duration": discharge_duration,
            "tunneling_efficiency": tunneling_efficiency,
            "convergence_strength": convergence_strength,
            "harmonic_richness": harmonic_richness
        }
        
        # Print metrics
        print(f"  Charging Efficiency: {charging_efficiency:.4f}")
        print(f"  Energy Retention: {energy_retention:.4f}")
        print(f"  Discharge Duration: {discharge_duration:.4f}")
        print(f"  Tunneling Efficiency: {tunneling_efficiency:.4f}")
        print(f"  Convergence Strength: {convergence_strength:.4f}")
        print(f"  Harmonic Richness: {harmonic_richness:.4f}")
        
        return {
            "input_signal": input_signal,
            "output_signal": output_signal,
            "time": t,
            "final_charge": charge_state.tolist(),
            "metrics": metrics
        }
    
    def run_simulations(self):
        """Run simulations for all configurations."""
        for name, components in self.configurations.items():
            # Start with basic analysis
            analysis = self.analyze_configuration(name, components)
            
            # Then run simulation
            simulation = self.simulate_capacitor_behavior(name, components)
            
            # Store combined results
            self.results[name] = {**analysis, **simulation}
            
        return self.results
    
    def visualize_discharge_patterns(self):
        """
        Create visualizations showing the discharge patterns of different configurations.
        """
        if not self.results:
            print("No results to visualize. Run simulations first.")
            return
            
        # Create comparison plot of all discharge patterns
        plt.figure(figsize=(12, 8))
        
        for name, results in self.results.items():
            t = results["time"]
            output = results["output_signal"]
            
            # Plot only discharge phase
            discharge_start = np.where(t >= 3)[0][0]
            plt.plot(t[discharge_start:], output[discharge_start:], label=name)
        
        plt.title("Discharge Pattern Comparison Across Configurations")
        plt.xlabel("Time")
        plt.ylabel("Output Signal Strength")
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig("enhanced_capacitor_results/discharge_comparison.png", dpi=150)
        plt.close()
        
        # Create individual detailed plots for each configuration
        for name, results in self.results.items():
            t = results["time"]
            input_signal = results["input_signal"]
            output = results["output_signal"]
            
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)
            
            # Input and output signals
            ax1.plot(t, input_signal, 'b-', label="Input Signal")
            ax1.plot(t, output, 'r-', label="Output Signal")
            ax1.set_title(f"Charge/Discharge Behavior: {name}")
            ax1.set_ylabel("Signal Strength")
            ax1.grid(True, alpha=0.3)
            ax1.legend()
            
            # Frequency analysis
            output_fft = np.abs(np.fft.rfft(output))
            freqs = np.fft.rfftfreq(len(t), t[1] - t[0])
            ax2.semilogy(freqs[1:100], output_fft[1:100], 'g-')
            ax2.set_title("Frequency Analysis")
            ax2.set_xlabel("Frequency")
            ax2.set_ylabel("Magnitude (log scale)")
            ax2.grid(True, alpha=0.3)
            
            plt.tight_layout()
            plt.savefig(f"enhanced_capacitor_results/{name.replace('/', '_')}_discharge.png", dpi=150)
            plt.close()
    
    def visualize_energy_pathways(self):
        """
        Create visualizations showing energy pathways in the configurations.
        """
        if not self.results:
            print("No results to visualize. Run simulations first.")
            return
            
        for name, results in self.results.items():
            components = results["components"]
            component_drs = results["component_drs"]
            
            # Skip if too few components
            if len(components) < 4:
                continue
                
            # Create pathway visualization
            plt.figure(figsize=(12, 10))
            
            # Different layout strategies based on configuration length
            if len(components) <= 6:
                # Simple circular layout for shorter configurations
                angles = np.linspace(0, 2*np.pi, len(components), endpoint=False)
                angles = angles + np.pi/len(components)  # Rotate slightly for better appearance
                x_pos = 0.5 + 0.4 * np.cos(angles)
                y_pos = 0.5 + 0.4 * np.sin(angles)
                
                # Draw nodes
                for i, (comp, dr) in enumerate(zip(components, component_drs)):
                    node_size = 3000 * (0.5 + 0.5 * dr / 9)
                    
                    # Choose color based on digital root
                    if dr == 1:
                        color = '#1E88E5'  # Blue for DR=1 (quantum potential)
                    elif dr == 4:
                        color = '#FFC107'  # Amber for DR=4 (stability)
                    elif dr == 5:
                        color = '#4CAF50'  # Green for DR=5 (gateway)
                    elif dr == 8:
                        color = '#9C27B0'  # Purple for DR=8 (boundary)
                    elif is_tesla_node(dr):
                        color = '#F44336'  # Red for Tesla nodes
                    else:
                        color = '#78909C'  # Gray for others
                    
                    plt.scatter(x_pos[i], y_pos[i], s=node_size, color=color, alpha=0.7, 
                                edgecolors='black', linewidth=1.5, zorder=10)
                    plt.text(x_pos[i], y_pos[i], f"{comp}\n(DR={dr})", ha='center', va='center', 
                             fontsize=10, fontweight='bold', zorder=11)
                
                # Draw pathways
                pathways = results["convergence_pathways"]
                tunneling = results["tunneling_potential"]
                
                # Simple connections for all nodes
                for i in range(len(components)):
                    for j in range(i+1, len(components)):
                        # Calculate connection properties based on DRs
                        dr_i, dr_j = component_drs[i], component_drs[j]
                        
                        # Special connection types
                        if (dr_i == 1 and dr_j == 1) or (dr_i == 4 and dr_j == 5) or (dr_i == 5 and dr_j == 4):
                            # Strong convergence pathway
                            width = 3.0
                            color = '#E91E63'  # Pink
                            style = '-'
                        elif (dr_i == 8 and dr_j == 8):
                            # Boundary connection
                            width = 2.5
                            color = '#9C27B0'  # Purple
                            style = '-'
                        elif is_tesla_node(dr_i) and is_tesla_node(dr_j):
                            # Tesla connection
                            width = 2.0
                            color = '#F44336'  # Red
                            style = '--'
                        else:
                            # Standard connection
                            width = 1.0
                            color = '#78909C'  # Gray
                            style = ':'
                        
                        plt.plot([x_pos[i], x_pos[j]], [y_pos[i], y_pos[j]], 
                                color=color, linewidth=width, linestyle=style, alpha=0.7)
                
            else:
                # Hierarchical layout for longer configurations
                # Break the components into sections
                
                # Main 4 components in a diamond
                main_x = [0.5, 0.7, 0.5, 0.3]
                main_y = [0.7, 0.5, 0.3, 0.5]
                
                # Remaining components in an arc below
                arc_count = len(components) - 4
                arc_angles = np.linspace(-0.75*np.pi, -0.25*np.pi, arc_count, endpoint=True)
                arc_x = 0.5 + 0.35 * np.cos(arc_angles)
                arc_y = 0.15 + 0.15 * np.sin(arc_angles)
                
                # Combine positions
                x_pos = np.concatenate([main_x, arc_x])
                y_pos = np.concatenate([main_y, arc_y])
                
                # Draw nodes
                for i, (comp, dr) in enumerate(zip(components, component_drs)):
                    # Choose node size based on importance
                    if i < 4:  # Main components
                        node_size = 3000 * (0.5 + 0.5 * dr / 9)
                    else:  # Secondary components
                        node_size = 1500 * (0.5 + 0.5 * dr / 9)
                    
                    # Choose color based on digital root
                    if dr == 1:
                        color = '#1E88E5'  # Blue for DR=1 (quantum potential)
                    elif dr == 4:
                        color = '#FFC107'  # Amber for DR=4 (stability)
                    elif dr == 5:
                        color = '#4CAF50'  # Green for DR=5 (gateway)
                    elif dr == 8:
                        color = '#9C27B0'  # Purple for DR=8 (boundary)
                    elif is_tesla_node(dr):
                        color = '#F44336'  # Red for Tesla nodes
                    else:
                        color = '#78909C'  # Gray for others
                    
                    plt.scatter(x_pos[i], y_pos[i], s=node_size, color=color, alpha=0.7, 
                                edgecolors='black', linewidth=1.5, zorder=10)
                    
                    # Adjust font size based on importance
                    if i < 4:  # Main components
                        fontsize = 10
                    else:  # Secondary components
                        fontsize = 8
                        
                    plt.text(x_pos[i], y_pos[i], f"{comp}\n(DR={dr})", ha='center', va='center', 
                             fontsize=fontsize, fontweight='bold', zorder=11)
                
                # Draw main pathways
                # Core 8/1/1/8 pattern
                if component_drs[0] == 8 and component_drs[1] == 1 and component_drs[2] == 1 and component_drs[3] == 8:
                    # Boundary circuit
                    for i in range(4):
                        j = (i + 1) % 4
                        plt.plot([x_pos[i], x_pos[j]], [y_pos[i], y_pos[j]], 
                                color='#9C27B0', linewidth=2.5, linestyle='-', alpha=0.7)
                
                # Draw quantum array connections (consecutive 1s)
                quantum_indices = [i for i, dr in enumerate(component_drs) if dr == 1]
                if len(quantum_indices) >= 5:  # At least 5 consecutive DRs of 1
                    # Check if consecutive
                    consecutive = True
                    for i in range(min(quantum_indices), max(quantum_indices)):
                        if i not in quantum_indices:
                            consecutive = False
                            break
                            
                    if consecutive and max(quantum_indices) - min(quantum_indices) + 1 == len(quantum_indices):
                        # Draw quantum array connections
                        for i in range(len(quantum_indices) - 1):
                            idx1 = quantum_indices[i]
                            idx2 = quantum_indices[i + 1]
                            plt.plot([x_pos[idx1], x_pos[idx2]], [y_pos[idx1], y_pos[idx2]], 
                                    color='#1E88E5', linewidth=2.0, linestyle='-', alpha=0.8)
                                    
                        # Check for 5/4 convergence (5 ones followed by 4)
                        if max(quantum_indices) + 1 < len(component_drs) and component_drs[max(quantum_indices) + 1] == 4:
                            idx1 = max(quantum_indices)
                            idx2 = max(quantum_indices) + 1
                            plt.plot([x_pos[idx1], x_pos[idx2]], [y_pos[idx1], y_pos[idx2]], 
                                    color='#E91E63', linewidth=3.0, linestyle='-', alpha=0.9)
                                    
                            # Add annotation for convergence pathway
                            mid_x = (x_pos[idx1] + x_pos[idx2]) / 2
                            mid_y = (y_pos[idx1] + y_pos[idx2]) / 2
                            plt.text(mid_x, mid_y + 0.05, "5/4→9", ha='center', va='bottom', 
                                    fontsize=9, fontweight='bold', bbox=dict(facecolor='white', alpha=0.7))
                
                # Draw boundary connections (8→8)
                boundary_indices = [i for i, dr in enumerate(component_drs) if dr == 8]
                if len(boundary_indices) >= 2:
                    for i in range(len(boundary_indices)):
                        for j in range(i+1, len(boundary_indices)):
                            idx1 = boundary_indices[i]
                            idx2 = boundary_indices[j]
                            plt.plot([x_pos[idx1], x_pos[idx2]], [y_pos[idx1], y_pos[idx2]], 
                                    color='#9C27B0', linewidth=2.0, linestyle='--', alpha=0.7)
            
            # Add title and annotations
            plt.title(f"Energy Pathways: {name}", fontsize=14)
            
            # Add legend for digital roots
            legend_elements = [
                plt.Line2D([0], [0], marker='o', color='w', label='DR=1 (Quantum)', markerfacecolor='#1E88E5', markersize=15),
                plt.Line2D([0], [0], marker='o', color='w', label='DR=4 (Stability)', markerfacecolor='#FFC107', markersize=15),
                plt.Line2D([0], [0], marker='o', color='w', label='DR=5 (Gateway)', markerfacecolor='#4CAF50', markersize=15),
                plt.Line2D([0], [0], marker='o', color='w', label='DR=8 (Boundary)', markerfacecolor='#9C27B0', markersize=15),
                plt.Line2D([0], [0], marker='o', color='w', label='Tesla Nodes (3,6,9)', markerfacecolor='#F44336', markersize=15)
            ]
            
            # Add key metrics
            metrics_text = (
                f"Tunneling Potential: {results['tunneling_potential']:.2f}\n"
                f"DR Symmetry: {results['dr_symmetry']:.2f}\n"
                f"Energy Retention: {results['metrics']['energy_retention']:.2f}\n"
                f"Convergence Strength: {results['metrics']['convergence_strength']:.2f}"
            )
            
            plt.figtext(0.02, 0.02, metrics_text, fontsize=10, 
                       bbox=dict(facecolor='white', alpha=0.8, boxstyle='round,pad=0.5'))
            
            plt.legend(handles=legend_elements, loc='upper right')
            plt.xlim(0, 1)
            plt.ylim(0, 1)
            plt.axis('off')
            
            plt.tight_layout()
            plt.savefig(f"enhanced_capacitor_results/{name.replace('/', '_')}_pathways.png", dpi=150)
            plt.close()
    
    def create_convergence_visualization(self):
        """
        Create a specialized visualization showing the 5/4 to 9 convergence process.
        """
        # Only create this visualization for configurations with 5/4 convergence
        for name, results in self.results.items():
            if not any("5/4→9" in pathway for pathway in results["convergence_pathways"]):
                continue
                
            component_drs = results["component_drs"]
            
            # Check for five 1s followed by 4
            has_5_4_pattern = False
            quantum_array_start = -1
            
            for i in range(len(component_drs) - 5):
                if all(component_drs[i+j] == 1 for j in range(5)) and i+5 < len(component_drs) and component_drs[i+5] == 4:
                    has_5_4_pattern = True
                    quantum_array_start = i
                    break
            
            if has_5_4_pattern:
                # Create visualization showing the convergence mechanism
                plt.figure(figsize=(10, 8))
                
                # Use a 3D-like diagram to show dimensional tunneling
                ax = plt.subplot(111)
                
                # Draw five 1s representing the quantum array
                quantum_x = np.linspace(0.2, 0.4, 5)
                quantum_y = [0.5] * 5
                
                # Draw the resonator at 4
                resonator_x = 0.6
                resonator_y = 0.5
                
                # Draw the 5/4 convergence
                gateway_x = 0.75
                gateway_y = 0.65
                
                # Draw the final 9 output
                output_x = 0.9
                output_y = 0.5
                
                # Draw quantum array
                for i in range(5):
                    ax.scatter(quantum_x[i], quantum_y[i], s=1000, color='#1E88E5', alpha=0.7, 
                              edgecolors='black', linewidth=1.5, zorder=10)
                    ax.text(quantum_x[i], quantum_y[i], "1", ha='center', va='center', 
                           fontsize=14, fontweight='bold', color='white', zorder=11)
                
                # Draw 4 resonator
                ax.scatter(resonator_x, resonator_y, s=1500, color='#FFC107', alpha=0.7, 
                          edgecolors='black', linewidth=1.5, zorder=10)
                ax.text(resonator_x, resonator_y, "4", ha='center', va='center', 
                       fontsize=14, fontweight='bold', color='white', zorder=11)
                
                # Draw 5 (emergent from five 1s)
                ax.scatter(quantum_x[2], quantum_y[2]+0.15, s=1200, color='#4CAF50', alpha=0.5, 
                          edgecolors='black', linewidth=1.5, zorder=9)
                ax.text(quantum_x[2], quantum_y[2]+0.15, "5", ha='center', va='center', 
                       fontsize=14, fontweight='bold', zorder=11)
                
                # Draw 5/4 gateway
                ax.scatter(gateway_x, gateway_y, s=1200, color='#9C27B0', alpha=0.5, 
                          edgecolors='black', linewidth=1.5, zorder=9)
                ax.text(gateway_x, gateway_y, "5/4", ha='center', va='center', 
                       fontsize=12, fontweight='bold', zorder=11)
                
                # Draw 9 output
                ax.scatter(output_x, output_y, s=1800, color='#F44336', alpha=0.7, 
                          edgecolors='black', linewidth=1.5, zorder=10)
                ax.text(output_x, output_y, "9", ha='center', va='center', 
                       fontsize=16, fontweight='bold', color='white', zorder=11)
                
                # Draw connections
                # Quantum array coherence
                for i in range(4):
                    ax.plot([quantum_x[i], quantum_x[i+1]], [quantum_y[i], quantum_y[i+1]], 
                           color='#1E88E5', linewidth=2.5, linestyle='-', alpha=0.7)
                
                # Quantum array to resonator
                ax.plot([quantum_x[4], resonator_x], [quantum_y[4], resonator_y], 
                       color='#2196F3', linewidth=3.0, linestyle='-', alpha=0.8)
                
                # Quantum array to emergent 5
                ax.plot([quantum_x[2], quantum_x[2]], [quantum_y[2], quantum_y[2]+0.15], 
                       color='#4CAF50', linewidth=2.0, linestyle='--', alpha=0.7)
                
                # 5 and 4 to gateway
                ax.plot([quantum_x[2], gateway_x], [quantum_y[2]+0.15, gateway_y], 
                       color='#4CAF50', linewidth=2.0, linestyle='--', alpha=0.7)
                ax.plot([resonator_x, gateway_x], [resonator_y, gateway_y], 
                       color='#FFC107', linewidth=2.0, linestyle='--', alpha=0.7)
                
                # Gateway to output
                ax.plot([gateway_x, output_x], [gateway_y, output_y], 
                       color='#E91E63', linewidth=3.5, linestyle='-', alpha=0.9)
                
                # Add labels explaining the process
                ax.text(0.3, 0.3, "Quantum Array\n(Five 1s)", ha='center', va='center', 
                       fontsize=12, fontweight='bold')
                ax.text(0.6, 0.3, "Resonator", ha='center', va='center', 
                       fontsize=12, fontweight='bold')
                ax.text(0.75, 0.8, "5/4 Gateway\nConvergence", ha='center', va='center', 
                       fontsize=12, fontweight='bold')
                ax.text(0.9, 0.3, "Tesla Node\nOutput", ha='center', va='center', 
                       fontsize=12, fontweight='bold')
                
                # Add explanation of the process
                explanation = (
                    "MULTIDIMENSIONAL TUNNELING PROCESS:\n"
                    "1. Quantum Array (five 1s) creates coherent tunneling pathway\n"
                    "2. Array collectively functions as '5' (dimensional gateway)\n"
                    "3. Resonator '4' creates stability platform\n"
                    "4. 5/4 Gateway enables convergence to '9'\n"
                    "5. Clean '9' output provides Tesla node energy release"
                )
                ax.text(0.5, 0.05, explanation, ha='center', va='center', fontsize=10, 
                       bbox=dict(facecolor='white', alpha=0.8, boxstyle='round,pad=0.5'))
                
                ax.set_title(f"5/4 to 9 Dimensional Convergence Process in {name}", fontsize=14)
                ax.set_xlim(0, 1)
                ax.set_ylim(0, 1)
                ax.axis('off')
                
                plt.tight_layout()
                plt.savefig(f"enhanced_capacitor_results/{name.replace('/', '_')}_convergence.png", dpi=150)
                plt.close()
    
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
            'metrics.harmonic_richness'
        ]
        
        metrics_labels = {
            'tunneling_potential': 'Tunneling Potential',
            'dr_symmetry': 'DR Symmetry',
            'consecutive_ones': 'Quantum Array Size',
            'metrics.energy_retention': 'Energy Retention',
            'metrics.tunneling_efficiency': 'Tunneling Efficiency',
            'metrics.convergence_strength': 'Convergence Strength',
            'metrics.harmonic_richness': 'Harmonic Richness'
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
        
        # Create radar chart comparison
        plt.figure(figsize=(10, 8))
        
        # Number of variables
        categories = list(metrics_labels.values())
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
        max_values = df.iloc[:, 1:].max()
        
        # Plot each configuration
        for i, config in enumerate(configs):
            values = df[df['Configuration'] == config].iloc[0, 1:].values / max_values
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
                "Harmonic Richness": f"{results['metrics']['harmonic_richness']:.2f}"
            }
            data.append(row)
        
        # Convert to DataFrame and save
        df = pd.DataFrame(data)
        df.to_csv("enhanced_capacitor_results/simulation_summary.csv", index=False)
        
        # Save detailed results as JSON
        json_results = {}
        for config, result in self.results.items():
            # Create a simplified version without large arrays
            config_result = {k: v for k, v in result.items() 
                            if k not in ['input_signal', 'output_signal', 'time']}
            json_results[config] = config_result
            
        with open("enhanced_capacitor_results/simulation_detailed_results.json", 'w') as f:
            json.dump(json_results, f, indent=4)
        
        return df

def main():
    """Run the enhanced capacitor simulation."""
    # Define configurations to test
    configurations = {
        "1511/352/775/2681": [1511, 352, 775, 2681],  # Original optimized config (8/1/1/8)
        "1511/322/745/2681": [1511, 322, 745, 2681],  # Previous config (8/7/7/8)
        "1511/352/775/2681/1511/13/4/2": [1511, 352, 775, 2681, 1511, 13, 4, 2],  # Extended with resonance platform (8/1/1/8/8/4/4/2)
        "1511/352/775/2681/1511/13/4/2/1/1/1/1/1/4": [1511, 352, 775, 2681, 1511, 13, 4, 2, 1, 1, 1, 1, 1, 4]  # Full quantum array (8/1/1/8/8/4/4/2/1/1/1/1/1/4)
    }
    
    # Create and run simulation
    simulator = EnhancedCapacitorSimulator(configurations)
    results = simulator.run_simulations()
    
    # Generate visualizations
    simulator.visualize_discharge_patterns()
    simulator.visualize_energy_pathways()
    simulator.create_convergence_visualization()
    simulator.create_comparison_chart()
    
    # Generate summary report
    df = simulator.generate_summary_report()
    
    print("\nSIMULATION SUMMARY:")
    print("=" * 80)
    print(df[["Configuration", "Component DRs", "Total DR", "Tunneling Potential", "Energy Retention", "Convergence Strength"]])
    print("\nCheck the enhanced_capacitor_results directory for detailed visualizations and reports.")

if __name__ == "__main__":
    main()