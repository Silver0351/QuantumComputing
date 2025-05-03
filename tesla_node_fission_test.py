"""
Tesla Node Fission Test

This script tests the hypothesis that configurations with non-Tesla component numbers
that sum to Tesla node totals can exhibit fission potential, while configurations with
Tesla components might not have this property.

We'll compare several configurations:
1. 235/92/94/239 (DRs: 1,2,4,5 → total DR=3)
2. 333/333/333 (DRs: 9,9,9 → total DR=9)
3. 147/258/369 (DRs: 3,6,9 → total DR=9)
4. 444/444/444 (DRs: 3,3,3 → total DR=9)
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, ifft
import os
import time
import pandas as pd
import json

def calculate_digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return calculate_digital_root(n) in [3, 6, 9]

class FissionPotentialTester:
    """Tests fission potential across different configurations."""
    
    def __init__(self, configs):
        """
        Initialize with a list of configurations to test.
        
        Args:
            configs: List of configurations, each a list of component values
        """
        self.configs = configs
        self.config_names = []
        self.time_points = 1000
        self.time_array = np.linspace(0, 10 * np.pi, self.time_points)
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
            print(f"Tesla Components: {sum(1 for dr in component_drs if is_tesla_node(dr))}/{len(component_drs)}")
            print(f"Tesla Total: {is_tesla_node(total_dr)}")
            print("-" * 40)
    
    def generate_base_signals(self, config):
        """Generate base signals for a configuration."""
        signals = []
        component_drs = [calculate_digital_root(c) for c in config]
        
        for component, dr in zip(config, component_drs):
            # Base frequency determined by digital root
            base_freq = dr / 9.0
            
            # Component size influences amplitude
            amplitude = np.log1p(component) / 10.0
            
            # Generate primary signal
            signal = amplitude * np.sin(base_freq * self.time_array)
            
            # Add harmonics based on digital root
            for harmonic in range(2, 5):
                harmonic_amplitude = amplitude * (1.0 / harmonic) * (dr / 9.0)
                signal += harmonic_amplitude * np.sin(harmonic * base_freq * self.time_array)
            
            signals.append(signal)
            
        return signals
    
    def calculate_resonant_combination(self, signals, config):
        """Calculate the resonant combination of components."""
        combined = np.zeros_like(signals[0])
        component_drs = [calculate_digital_root(c) for c in config]
        
        # Apply weighting based on digital root and component size
        for i, signal in enumerate(signals):
            dr_weight = component_drs[i] / 9.0
            tesla_factor = 1.5 if is_tesla_node(component_drs[i]) else 1.0
            size_factor = np.log1p(config[i]) / np.log1p(max(config))
            
            weight = dr_weight * tesla_factor * size_factor
            combined += weight * signal
            
        return combined
    
    def apply_transformation(self, signal, config):
        """Apply energy transformation."""
        component_drs = [calculate_digital_root(c) for c in config]
        
        # Get frequency domain representation
        signal_fft = fft(signal)
        
        # Modify frequency components based on configuration properties
        magnitude = np.abs(signal_fft)
        phase = np.angle(signal_fft)
        
        # Apply frequency modulation based on component digital roots
        for i in range(len(magnitude)):
            freq_dr = calculate_digital_root(i + 1)
            
            if is_tesla_node(freq_dr):
                # Enhance Tesla frequencies
                tesla_boost = 1.0 + (freq_dr / 9.0) * 0.3
                magnitude[i] *= tesla_boost
            else:
                # Component-specific frequencies get special treatment
                if freq_dr in component_drs:
                    # Component frequencies get enhancement
                    component_boost = 1.0 + 0.2 * (component_drs.count(freq_dr) / len(component_drs))
                    magnitude[i] *= component_boost
                else:
                    # Attenuate other frequencies
                    magnitude[i] *= 0.9
        
        # Create modified signal
        modified_fft = magnitude * np.exp(1j * phase)
        
        # Transform back to time domain
        transformed_signal = np.real(ifft(modified_fft))
        
        return transformed_signal
    
    def measure_energy_metrics(self, original, transformed):
        """Measure energy transformation metrics."""
        # Calculate energy content
        original_energy = np.sum(original**2)
        transformed_energy = np.sum(transformed**2)
        
        # Calculate amplification ratio
        amplification = transformed_energy / original_energy
        
        # Calculate signal purity (correlation)
        purity = np.abs(np.corrcoef(original, transformed)[0, 1])
        
        # Calculate transformation ratio (how much the signal changed)
        difference = np.sum((transformed - original)**2)
        transformation_ratio = difference / original_energy
        
        return {
            "amplification": amplification,
            "purity": purity,
            "transformation_ratio": transformation_ratio
        }
    
    def measure_tesla_resonance(self, signal):
        """Measure Tesla resonance properties in a signal."""
        # Get frequency spectrum
        signal_fft = fft(signal)
        magnitude = np.abs(signal_fft)
        
        # Calculate energy in Tesla vs non-Tesla frequencies
        tesla_energy = 0
        non_tesla_energy = 0
        
        for i in range(1, len(magnitude) // 2):
            freq_dr = calculate_digital_root(i)
            if is_tesla_node(freq_dr):
                tesla_energy += magnitude[i]**2
            else:
                non_tesla_energy += magnitude[i]**2
        
        total_energy = tesla_energy + non_tesla_energy
        
        # Calculate Tesla resonance ratio
        if total_energy > 0:
            tesla_ratio = tesla_energy / total_energy
        else:
            tesla_ratio = 0
            
        return tesla_ratio
    
    def measure_fission_potential(self, signal, component_drs):
        """
        Measure fission potential based on the hypothesis that non-Tesla components 
        that sum to a Tesla total can exhibit fission potential.
        """
        # Get frequency spectrum
        signal_fft = fft(signal)
        magnitude = np.abs(signal_fft)
        
        # Critical frequencies are those matching digital roots of components
        # that are not Tesla nodes
        non_tesla_drs = [dr for dr in component_drs if not is_tesla_node(dr)]
        
        # Calculate energy concentration in critical frequencies
        critical_energy = 0
        total_energy = np.sum(magnitude[1:len(magnitude)//2]**2)
        
        for i in range(1, len(magnitude) // 2):
            freq_dr = calculate_digital_root(i)
            if freq_dr in non_tesla_drs:
                critical_energy += magnitude[i]**2
                
        # Calculate fission potential metric
        if total_energy > 0 and len(non_tesla_drs) > 0:
            # Normalize by the number of non-Tesla digital roots
            fission_potential = (critical_energy / total_energy) * 5.0 * (len(non_tesla_drs) / len(component_drs))
        else:
            fission_potential = 0
            
        return fission_potential
    
    def run_tests(self):
        """Run tests on all configurations."""
        results = {}
        
        for config, name in zip(self.configs, self.config_names):
            print(f"Testing configuration: {name}")
            component_drs = [calculate_digital_root(c) for c in config]
            
            # Generate signals
            signals = self.generate_base_signals(config)
            combined = self.calculate_resonant_combination(signals, config)
            transformed = self.apply_transformation(combined, config)
            
            # Measure energy metrics
            energy_metrics = self.measure_energy_metrics(combined, transformed)
            
            # Measure Tesla resonance
            tesla_resonance = self.measure_tesla_resonance(transformed)
            
            # Measure fission potential
            fission_potential = self.measure_fission_potential(transformed, component_drs)
            
            # Store results
            config_results = {
                "components": config,
                "component_drs": component_drs,
                "total": sum(config),
                "total_dr": calculate_digital_root(sum(config)),
                "tesla_components": sum(1 for dr in component_drs if is_tesla_node(dr)),
                "tesla_total": is_tesla_node(calculate_digital_root(sum(config))),
                "energy_amplification": energy_metrics["amplification"],
                "signal_purity": energy_metrics["purity"],
                "transformation_ratio": energy_metrics["transformation_ratio"],
                "tesla_resonance": tesla_resonance,
                "fission_potential": fission_potential
            }
            
            results[name] = config_results
            print(f"  Fission Potential: {fission_potential:.4f}")
            print(f"  Tesla Resonance: {tesla_resonance:.4f}")
            print(f"  Energy Amplification: {energy_metrics['amplification']:.4f}")
            print()
            
        self.results = results
        return results
    
    def generate_comparison_chart(self, metric="fission_potential", output_dir="fission_test_results"):
        """Generate comparison chart for a specific metric."""
        if not self.results:
            print("No results to plot. Run tests first.")
            return
            
        # Create output directory if needed
        os.makedirs(output_dir, exist_ok=True)
        
        # Extract metric values for each configuration
        configs = list(self.results.keys())
        values = [self.results[config][metric] for config in configs]
        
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
    
    def generate_correlation_chart(self, output_dir="fission_test_results"):
        """Generate correlation chart between tesla components and fission potential."""
        if not self.results:
            print("No results to plot. Run tests first.")
            return
            
        # Create output directory if needed
        os.makedirs(output_dir, exist_ok=True)
        
        # Extract metrics for analysis
        configs = list(self.results.keys())
        tesla_comp_percentage = [self.results[config]["tesla_components"] / len(self.results[config]["components"]) for config in configs]
        fission_potential = [self.results[config]["fission_potential"] for config in configs]
        
        # Create scatter plot
        plt.figure(figsize=(10, 6))
        plt.scatter(tesla_comp_percentage, fission_potential, s=100, alpha=0.7)
        
        # Add labels for each point
        for i, config in enumerate(configs):
            plt.annotate(config, (tesla_comp_percentage[i], fission_potential[i]), 
                        xytext=(5, 5), textcoords='offset points')
        
        # Add trendline
        if len(configs) > 1:
            z = np.polyfit(tesla_comp_percentage, fission_potential, 1)
            p = np.poly1d(z)
            plt.plot(np.linspace(0, 1, 100), p(np.linspace(0, 1, 100)), "r--", alpha=0.8)
        
        plt.xlabel('Percentage of Tesla Components')
        plt.ylabel('Fission Potential')
        plt.title('Correlation: Tesla Components vs. Fission Potential')
        plt.grid(True, alpha=0.3)
        
        # Save the figure
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "tesla_vs_fission_correlation.png"), dpi=150)
        plt.close()
    
    def generate_summary_report(self, output_dir="fission_test_results"):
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
                "Energy Amplification": f"{results['energy_amplification']:.4f}",
                "Signal Purity": f"{results['signal_purity']:.4f}",
                "Transformation Ratio": f"{results['transformation_ratio']:.4f}",
                "Tesla Resonance": f"{results['tesla_resonance']:.4f}",
                "Fission Potential": f"{results['fission_potential']:.4f}"
            }
            data.append(row)
        
        # Convert to DataFrame and save
        df = pd.DataFrame(data)
        df.to_csv(os.path.join(output_dir, "fission_test_summary.csv"), index=False)
        
        # Save as JSON for easier programmatic access
        with open(os.path.join(output_dir, "fission_test_results.json"), 'w') as f:
            json.dump(self.results, f, indent=4)
        
        return df

def main():
    """Run the fission potential test."""
    # Test configurations
    configs = [
        [235, 92, 94, 239],    # Nuclear-inspired (DRs: 1,2,4,5 → DR=3)
        [333, 333, 333],       # All Tesla components (DRs: 9,9,9 → DR=9)
        [147, 258, 369],       # All Tesla components (DRs: 3,6,9 → DR=9)
        [444, 444, 444],       # All Tesla components (DRs: 3,3,3 → DR=9)
        [125, 134, 143, 152],  # All non-Tesla (DRs: 8,8,8,8 → DR=5)
        [171, 252, 343],       # Mixed (DRs: 9,9,1 → DR=1)
        [155, 155, 1],         # Mixed with strong non-Tesla bias (DRs: 2,2,1 → DR=5)
        [185, 194, 275, 6],    # Mixed with one Tesla component (DRs: 5,5,5,6 → DR=3)
        [151, 32, 74, 268]     # User suggested (DRs: 7,5,2,7 → DR=3)
    ]
    
    tester = FissionPotentialTester(configs)
    results = tester.run_tests()
    
    # Generate visualizations
    metrics_to_compare = [
        "fission_potential", 
        "tesla_resonance", 
        "energy_amplification",
        "signal_purity"
    ]
    
    for metric in metrics_to_compare:
        tester.generate_comparison_chart(metric)
    
    tester.generate_correlation_chart()
    df = tester.generate_summary_report()
    
    print("\nFINDINGS SUMMARY:")
    print("=" * 80)
    print(df[["Configuration", "Component DRs", "Tesla Components", "Tesla Total", "Fission Potential"]])
    print("\nCheck the fission_test_results directory for detailed visualizations and reports.")

if __name__ == "__main__":
    main()