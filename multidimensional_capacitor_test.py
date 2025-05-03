"""
Multidimensional Capacitor Test

This script tests whether certain configurations (such as 1511/322/745/2681) 
exhibit multidimensional capacitor properties, storing energy across different 
dimensional boundaries and releasing it in controlled discharge patterns.

Key capacitor metrics analyzed:
1. Charge capacity - the ability to store energy from input signals
2. Discharge control - regulated release of stored energy
3. Cross-dimensional charging - energy storage across different dimensional boundaries
4. Capacitive resonance - resonant behavior during charge/discharge cycles
5. Energy retention - efficiency of energy storage over time
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, ifft
import os
import time
import pandas as pd
import json
from scipy.signal import find_peaks

def calculate_digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return calculate_digital_root(n) in [3, 6, 9]

class MultidimensionalCapacitorTester:
    """Tests multidimensional capacitor properties of configurations with a focus on
    interdimensional energy transfer and hierarchical dispersion."""
    
    def __init__(self, configs):
        """
        Initialize with a list of configurations to test.
        
        Args:
            configs: List of configurations, each a list of component values
        """
        self.configs = configs
        self.config_names = []
        self.time_points = 1000  # Reduced resolution for faster computation
        self.time_array = np.linspace(0, 10 * np.pi, self.time_points)  # Shorter time series for faster computation
        self.results = {}
        
        # Generate config names and print details
        for config in configs:
            component_drs = [calculate_digital_root(c) for c in config]
            total = sum(config)
            total_dr = calculate_digital_root(total)
            
            config_name = '/'.join([str(c) for c in config])
            self.config_names.append(config_name)
            
            print(f"Configuration: {config_name}")
            print(f"Component DRs: {component_drs}")
            print(f"Total: {total} (DR={total_dr})")
            print(f"Number sum principle: {self.analyze_number_sum_principle(config)}")
            print(f"Digit frequencies: {self.analyze_digit_frequencies(config)}")
            print("-" * 60)
    
    def analyze_number_sum_principle(self, config):
        """Analyze if configuration follows special number sum principles."""
        # Check if each number has a complementary relationship with others
        component_drs = [calculate_digital_root(c) for c in config]
        paired_sum = []
        
        for i in range(len(config) - 1):
            for j in range(i+1, len(config)):
                pair_sum = config[i] + config[j]
                pair_dr = calculate_digital_root(pair_sum)
                paired_sum.append((f"{config[i]}+{config[j]}", pair_sum, pair_dr))
        
        # Analyze the pattern of pairs
        paired_dr_counts = {}
        for _, _, dr in paired_sum:
            paired_dr_counts[dr] = paired_dr_counts.get(dr, 0) + 1
            
        return paired_dr_counts
    
    def analyze_digit_frequencies(self, config):
        """Analyze the frequency of each digit across all numbers in the configuration."""
        # Convert all numbers to strings and count digit frequencies
        all_digits = ''.join([str(c) for c in config])
        digit_counts = {}
        
        for digit in all_digits:
            digit_counts[digit] = digit_counts.get(digit, 0) + 1
            
        # Sort by frequency
        sorted_counts = {k: v for k, v in sorted(digit_counts.items(), key=lambda item: item[1], reverse=True)}
        return sorted_counts
    
    def generate_input_signal(self, duration_percentage=0.3):
        """
        Generate an input signal for testing capacitor charging.
        Signal is active for duration_percentage of the total time.
        """
        # Create a signal that's active only for part of the time
        cutoff_point = int(duration_percentage * self.time_points)
        
        # Complex input signal with multiple frequencies
        signal = np.zeros(self.time_points)
        
        # Charging phase - multi-frequency input
        for freq in [1, 3, 7, 9]:
            signal[:cutoff_point] += np.sin(freq * self.time_array[:cutoff_point])
            
        # Add some noise
        signal[:cutoff_point] += np.random.normal(0, 0.05, cutoff_point)
        
        return signal
    
    def process_through_capacitor(self, config, input_signal):
        """
        Process an input signal through a multidimensional capacitor configuration.
        
        Args:
            config: The capacitor configuration (component values)
            input_signal: The input signal to process
            
        Returns:
            output_signal: The capacitor output response
        """
        # Calculate component digital roots
        component_drs = [calculate_digital_root(c) for c in config]
        
        # Initialize array for charge storage across "dimensions"
        # Each component represents a dimension that can store charge
        charge_storage = np.zeros(len(config))
        output_signal = np.zeros_like(input_signal)
        
        # Capacitor charging/discharging constants for each component
        # Based on digital root and magnitude of component
        charging_constants = [min(0.9, 0.1 + 0.1 * dr) for dr in component_drs]
        discharging_constants = [max(0.1, 0.05 * dr / 9) for dr in component_drs]
        
        # Cross-dimensional charge transfer coefficients
        # How charge moves between dimensions
        cross_dim_factors = np.zeros((len(config), len(config)))
        for i in range(len(config)):
            for j in range(len(config)):
                if i != j:
                    # Formula: Based on digital roots and their relationship
                    dr_i, dr_j = component_drs[i], component_drs[j]
                    relation = abs(dr_i - dr_j) / 9
                    cross_factor = 0.01 + (0.05 * relation)
                    
                    # Tesla nodes have special cross-dimensional properties
                    if is_tesla_node(dr_i) and is_tesla_node(dr_j):
                        cross_factor *= 2.0
                    elif is_tesla_node(dr_i) or is_tesla_node(dr_j):
                        cross_factor *= 1.5
                        
                    cross_dim_factors[i, j] = cross_factor
        
        # Simulate capacitor behavior over time
        for t in range(1, len(input_signal)):
            input_value = input_signal[t]
            
            # Update charge in each component dimension
            for i in range(len(config)):
                # Charge from input
                if input_value != 0:
                    charge_delta = charging_constants[i] * input_value
                    charge_storage[i] += charge_delta
                
                # Cross-dimensional charge transfer
                for j in range(len(config)):
                    if i != j:
                        transfer = cross_dim_factors[i, j] * charge_storage[i]
                        charge_storage[i] -= transfer
                        charge_storage[j] += transfer
                        
                # Natural discharge
                discharge = discharging_constants[i] * charge_storage[i]
                charge_storage[i] -= discharge
                output_signal[t] += discharge
                        
        return output_signal, charge_storage
    
    def measure_capacitor_metrics(self, input_signal, output_signal, final_charge):
        """
        Measure various metrics that characterize capacitor performance.
        
        Args:
            input_signal: The input signal
            output_signal: The output signal
            final_charge: Final charge state across dimensions
            
        Returns:
            metrics: Dictionary of capacitor performance metrics
        """
        # Charging efficiency: ratio of max charge to max input
        input_energy = np.sum(input_signal**2)
        output_energy = np.sum(output_signal**2)
        stored_energy = np.sum(final_charge)
        
        # Find non-zero parts of the signals
        active_input = input_signal[input_signal != 0]
        active_output = output_signal[output_signal > 0.01]
        
        # Calculate metrics
        charging_efficiency = stored_energy / (input_energy + 1e-10)
        
        # Discharge control - how smooth is the output
        if len(active_output) > 0:
            output_smoothness = 1.0 - (np.std(active_output) / (np.mean(active_output) + 1e-10))
        else:
            output_smoothness = 0
            
        # Delay between input cutoff and output peaks
        # Find last non-zero input 
        input_cutoff = np.max(np.where(input_signal != 0)[0]) if np.any(input_signal != 0) else 0
        
        # Find peaks in output after input cutoff
        peaks, _ = find_peaks(output_signal[input_cutoff:], height=0.01)
        if len(peaks) > 0:
            discharge_delay = peaks[0] / self.time_points  # Normalize to [0,1]
        else:
            discharge_delay = 0
            
        # Capacitive resonance - simplified calculation without FFT
        if len(active_output) > 10:
            # Calculate zero crossings as a simple measure of oscillation
            zero_crossings = np.where(np.diff(np.signbit(active_output)))[0]
            resonance_strength = len(zero_crossings) / len(active_output)
        else:
            resonance_strength = 0
            
        # Energy retention - how much of input energy is retained or appears in output
        energy_retention = (stored_energy + output_energy) / (input_energy + 1e-10)
        
        # Cross-dimensional charge balance - how evenly charge is distributed
        charge_balance = 1.0 - (np.std(final_charge) / (np.mean(final_charge) + 1e-10)) if np.sum(final_charge) > 0 else 0
        
        # Calculate an overall capacity index
        capacity_index = (charging_efficiency * 2 + output_smoothness + 
                          energy_retention * 2 + charge_balance + 
                          (1.0 - discharge_delay) + resonance_strength) / 7
        
        return {
            "charging_efficiency": charging_efficiency,
            "output_smoothness": output_smoothness,
            "discharge_delay": discharge_delay,
            "resonance_strength": resonance_strength,
            "energy_retention": energy_retention,
            "charge_balance": charge_balance,
            "capacity_index": capacity_index
        }
    
    def run_tests(self):
        """Run tests on all configurations."""
        results = {}
        
        # Generate input signal once for all tests
        input_signal = self.generate_input_signal(duration_percentage=0.3)
        
        for config, name in zip(self.configs, self.config_names):
            print(f"Testing configuration: {name}")
            component_drs = [calculate_digital_root(c) for c in config]
            
            # Process through capacitor model
            output_signal, final_charge = self.process_through_capacitor(config, input_signal)
            
            # Measure capacitor metrics
            capacitor_metrics = self.measure_capacitor_metrics(input_signal, output_signal, final_charge)
            
            # Store results
            config_results = {
                "components": config,
                "component_drs": component_drs,
                "total": sum(config),
                "total_dr": calculate_digital_root(sum(config)),
                "tesla_components": sum(1 for dr in component_drs if is_tesla_node(dr)),
                "tesla_total": is_tesla_node(calculate_digital_root(sum(config))),
                "final_charge": final_charge.tolist(),
                "capacitor_metrics": capacitor_metrics,
                "input_signal": input_signal.tolist(),
                "output_signal": output_signal.tolist()
            }
            
            results[name] = config_results
            print(f"  Capacity Index: {capacitor_metrics['capacity_index']:.4f}")
            print(f"  Charging Efficiency: {capacitor_metrics['charging_efficiency']:.4f}")
            print(f"  Energy Retention: {capacitor_metrics['energy_retention']:.4f}")
            print(f"  Charge Balance: {capacitor_metrics['charge_balance']:.4f}")
            print()
            
        self.results = results
        return results
    
    def generate_charge_discharge_visualization(self, config_name, output_dir="capacitor_test_results"):
        """
        Generate visualization of charge/discharge behavior.
        
        Args:
            config_name: Name of the configuration to visualize
            output_dir: Directory to save the visualization
        """
        if not self.results or config_name not in self.results:
            print(f"No results for {config_name}. Run tests first.")
            return
            
        # Create output directory if needed
        os.makedirs(output_dir, exist_ok=True)
        
        # Extract signals
        result = self.results[config_name]
        input_signal = np.array(result["input_signal"])
        output_signal = np.array(result["output_signal"])
        
        # Create the visualization
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10), sharex=True)
        
        # Input signal (charging phase)
        ax1.plot(self.time_array, input_signal, 'b-', label="Input Signal (Charging)")
        ax1.set_title(f"Multidimensional Capacitor Behavior: {config_name}", fontsize=14)
        ax1.set_ylabel("Signal Amplitude", fontsize=12)
        ax1.grid(True, alpha=0.3)
        ax1.legend(loc="upper right")
        
        # Output signal (response/discharge phase)
        ax2.plot(self.time_array, output_signal, 'r-', label="Output Signal (Capacitive Response)")
        
        # Add a vertical line where input ends to visualize the charging/discharging transition
        cutoff_idx = np.max(np.where(input_signal != 0)[0]) if np.any(input_signal != 0) else 0
        if cutoff_idx > 0:
            ax1.axvline(x=self.time_array[cutoff_idx], color='g', linestyle='--', 
                       label="End of Charging Phase")
            ax2.axvline(x=self.time_array[cutoff_idx], color='g', linestyle='--')
            
        ax2.set_xlabel("Time", fontsize=12)
        ax2.set_ylabel("Signal Amplitude", fontsize=12)
        ax2.grid(True, alpha=0.3)
        ax2.legend(loc="upper right")
        
        # Add capacitor metrics as text
        metrics = result["capacitor_metrics"]
        metrics_text = (
            f"Capacity Index: {metrics['capacity_index']:.4f}\n"
            f"Charging Efficiency: {metrics['charging_efficiency']:.4f}\n"
            f"Output Smoothness: {metrics['output_smoothness']:.4f}\n"
            f"Discharge Delay: {metrics['discharge_delay']:.4f}\n"
            f"Resonance Strength: {metrics['resonance_strength']:.4f}\n"
            f"Energy Retention: {metrics['energy_retention']:.4f}\n"
            f"Charge Balance: {metrics['charge_balance']:.4f}"
        )
        
        # Place text box in upper left
        props = dict(boxstyle='round', facecolor='wheat', alpha=0.5)
        ax1.text(0.02, 0.97, metrics_text, transform=ax1.transAxes, fontsize=10,
                verticalalignment='top', bbox=props)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, f"{config_name.replace('/', '_')}_charge_discharge.png"), dpi=150)
        plt.close()
    
    def generate_charge_distribution_visualization(self, config_name, output_dir="capacitor_test_results"):
        """
        Visualize the charge distribution across components/dimensions.
        
        Args:
            config_name: Name of the configuration to visualize
            output_dir: Directory to save the visualization
        """
        if not self.results or config_name not in self.results:
            print(f"No results for {config_name}. Run tests first.")
            return
            
        # Create output directory if needed
        os.makedirs(output_dir, exist_ok=True)
        
        # Extract charge distribution
        result = self.results[config_name]
        components = result["components"]
        component_drs = result["component_drs"]
        final_charge = np.array(result["final_charge"])
        
        # Create labels with component value and digital root
        labels = [f"{comp}\n(DR={dr})" for comp, dr in zip(components, component_drs)]
        
        # Create the visualization
        plt.figure(figsize=(10, 6))
        bars = plt.bar(range(len(components)), final_charge, color='skyblue')
        
        # Add value labels on top of bars
        for i, bar in enumerate(bars):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                    f'{final_charge[i]:.3f}', ha='center', va='bottom')
        
        plt.xticks(range(len(components)), labels)
        plt.xlabel('Component (Digital Root)')
        plt.ylabel('Charge Storage')
        plt.title(f'Charge Distribution Across Components: {config_name}')
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # Add overall metrics as text
        total_charge = np.sum(final_charge)
        balance = result["capacitor_metrics"]["charge_balance"]
        capacity = result["capacitor_metrics"]["capacity_index"]
        
        info_text = (
            f"Total Charge: {total_charge:.4f}\n"
            f"Balance: {balance:.4f}\n"
            f"Capacity Index: {capacity:.4f}"
        )
        
        # Place text box in upper right
        props = dict(boxstyle='round', facecolor='wheat', alpha=0.5)
        plt.text(0.98, 0.95, info_text, transform=plt.gca().transAxes, fontsize=10,
                horizontalalignment='right', verticalalignment='top', bbox=props)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, f"{config_name.replace('/', '_')}_charge_distribution.png"), dpi=150)
        plt.close()
    
    def generate_comparison_chart(self, metric="capacity_index", output_dir="capacitor_test_results"):
        """Generate comparison chart for a specific metric."""
        if not self.results:
            print("No results to plot. Run tests first.")
            return
            
        # Create output directory if needed
        os.makedirs(output_dir, exist_ok=True)
        
        # Extract metric values for each configuration
        configs = list(self.results.keys())
        values = [self.results[config]["capacitor_metrics"][metric] for config in configs]
        
        # Generate component information for display
        labels = []
        for config in configs:
            component_drs = self.results[config]["component_drs"]
            dr_str = ','.join(map(str, component_drs))
            tesla_comp = self.results[config]["tesla_components"]
            total_comp = len(component_drs)
            tesla_total = "✓" if self.results[config]["tesla_total"] else "✗"
            
            label = f"{config}\nDRs: {dr_str}\nTesla: {tesla_comp}/{total_comp}\nTesla Total: {tesla_total}"
            labels.append(label)
        
        # Create the chart
        plt.figure(figsize=(12, 6))
        bars = plt.bar(range(len(configs)), values, color='skyblue')
        
        # Add value labels on top of bars
        for i, bar in enumerate(bars):
            plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                    f'{values[i]:.3f}', ha='center', va='bottom')
        
        plt.xticks(range(len(configs)), labels, rotation=0)
        plt.xlabel('Configuration')
        plt.ylabel(metric.replace('_', ' ').title())
        plt.title(f'Comparison of {metric.replace("_", " ").title()} Across Configurations')
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        
        # Save the figure
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, f"{metric}_comparison.png"), dpi=150)
        plt.close()
    
    def generate_summary_report(self, output_dir="capacitor_test_results"):
        """Generate a summary report of all results."""
        if not self.results:
            print("No results to generate report. Run tests first.")
            return
            
        # Create output directory if needed
        os.makedirs(output_dir, exist_ok=True)
        
        # Create summary dataframe
        data = []
        for config, results in self.results.items():
            row = {
                "Configuration": config,
                "Component DRs": ','.join(map(str, results["component_drs"])),
                "Total": results["total"],
                "Total DR": results["total_dr"],
                "Tesla Components": f"{results['tesla_components']}/{len(results['components'])}",
                "Tesla Total": "Yes" if results["tesla_total"] else "No",
                "Capacity Index": f"{results['capacitor_metrics']['capacity_index']:.4f}",
                "Charging Efficiency": f"{results['capacitor_metrics']['charging_efficiency']:.4f}",
                "Output Smoothness": f"{results['capacitor_metrics']['output_smoothness']:.4f}",
                "Energy Retention": f"{results['capacitor_metrics']['energy_retention']:.4f}",
                "Charge Balance": f"{results['capacitor_metrics']['charge_balance']:.4f}",
                "Resonance Strength": f"{results['capacitor_metrics']['resonance_strength']:.4f}"
            }
            data.append(row)
        
        # Convert to DataFrame and save
        df = pd.DataFrame(data)
        df.to_csv(os.path.join(output_dir, "capacitor_test_summary.csv"), index=False)
        
        # Save detailed results as JSON for easier programmatic access
        # but remove large signal arrays to keep file size manageable
        json_results = {}
        for config, result in self.results.items():
            json_results[config] = {
                "components": result["components"],
                "component_drs": result["component_drs"],
                "total": result["total"],
                "total_dr": result["total_dr"],
                "tesla_components": result["tesla_components"],
                "tesla_total": result["tesla_total"],
                "final_charge": result["final_charge"],
                "capacitor_metrics": result["capacitor_metrics"]
            }
            
        with open(os.path.join(output_dir, "capacitor_test_results.json"), 'w') as f:
            json.dump(json_results, f, indent=4)
        
        return df

def main():
    """Run the multidimensional capacitor test."""
    # Test configurations - focusing on the user's suggested configuration and a few key comparisons
    configs = [
        [1511, 322, 745, 2681],   # User suggested large-scale configuration
        [151, 32, 74, 268],       # Original configuration (smaller scale) 
        [235, 92, 94, 239]        # Nuclear-inspired config with good fission potential
    ]
    
    tester = MultidimensionalCapacitorTester(configs)
    results = tester.run_tests()
    
    # Generate visualizations just for the main configuration
    tester.generate_charge_discharge_visualization(tester.config_names[0])
    tester.generate_charge_distribution_visualization(tester.config_names[0])
    
    # Generate just capacity_index comparison chart
    tester.generate_comparison_chart("capacity_index")
    
    df = tester.generate_summary_report()
    
    print("\nCAPACITOR TEST FINDINGS SUMMARY:")
    print("=" * 80)
    print(df[["Configuration", "Component DRs", "Tesla Components", "Tesla Total", "Capacity Index"]])
    print("\nCheck the capacitor_test_results directory for detailed visualizations and reports.")

if __name__ == "__main__":
    main()