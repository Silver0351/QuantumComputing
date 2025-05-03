"""
Nuclear-Inspired Configuration Analysis: 235/92/94/239

This script analyzes the configuration inspired by uranium-235 (235), uranium's atomic number (92),
plutonium's atomic number (94), and plutonium-239 (239) to examine its energy transformation properties 
within our quantum computational framework.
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

class NuclearInspiredConfigurationAnalyzer:
    """
    Analyzes the 235/92/94/239 configuration inspired by nuclear elements.
    """
    
    def __init__(self):
        """Initialize the configuration analyzer."""
        self.config_components = [235, 92, 94, 239]
        self.component_drs = [calculate_digital_root(c) for c in self.config_components]
        self.total_protons = sum(self.config_components)
        self.total_dr = calculate_digital_root(self.total_protons)
        
        # Simulation parameters
        self.time_points = 1000
        self.cycle_count = 100
        self.dimensionality = 3
        self.time_array = np.linspace(0, 10 * np.pi, self.time_points)
        
        # Results storage
        self.metrics = {}
        self.energy_states = []
        self.transformation_states = []
        self.resonance_patterns = []
        
        # Print configuration details
        print(f"Components: {self.config_components}")
        print(f"Digital Roots: {self.component_drs}")
        print(f"Total Protons: {self.total_protons}")
        print(f"Total Digital Root: {self.total_dr}")
        print(f"Tesla Alignment: {is_tesla_node(self.total_dr)}")
        
    def generate_base_signals(self):
        """Generate base signals for each component based on digital root properties."""
        signals = []
        
        for component, dr in zip(self.config_components, self.component_drs):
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
    
    def calculate_resonant_combination(self, signals):
        """Calculate the resonant combination of components."""
        combined = np.zeros_like(signals[0])
        
        # Apply weighting based on digital root and component size
        for i, signal in enumerate(signals):
            dr_weight = self.component_drs[i] / 9.0
            tesla_factor = 1.5 if is_tesla_node(self.component_drs[i]) else 1.0
            size_factor = np.log1p(self.config_components[i]) / np.log1p(max(self.config_components))
            
            weight = dr_weight * tesla_factor * size_factor
            combined += weight * signal
            
        return combined
    
    def apply_transformation(self, signal):
        """Apply energy transformation using Fourier methods."""
        # Get frequency domain representation
        signal_fft = fft(signal)
        
        # Modify frequency components based on nuclear configuration properties
        magnitude = np.abs(signal_fft)
        phase = np.angle(signal_fft)
        
        # Apply frequency modulation based on nuclear inspiration
        for i in range(len(magnitude)):
            freq_dr = calculate_digital_root(i + 1)
            if is_tesla_node(freq_dr):
                # Enhance Tesla frequencies
                tesla_boost = 1.0 + (freq_dr / 9.0) * 0.3
                magnitude[i] *= tesla_boost
            else:
                # Nuclear-inspired frequencies (1, 2, 4, 5) get special treatment
                if freq_dr in self.component_drs:
                    # Component frequencies get enhancement
                    component_boost = 1.0 + 0.2 * (self.component_drs.count(freq_dr) / len(self.component_drs))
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
        """Measure energy transformation metrics between original and transformed signals."""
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
    
    def measure_nuclear_resonance(self, signal):
        """Measure nuclear resonance properties in a signal."""
        # Get frequency spectrum
        signal_fft = fft(signal)
        magnitude = np.abs(signal_fft)
        
        # Calculate energy in component DR vs other frequencies
        component_energy = 0
        other_energy = 0
        
        for i in range(1, len(magnitude) // 2):
            freq_dr = calculate_digital_root(i)
            if freq_dr in self.component_drs:
                component_energy += magnitude[i]**2
            else:
                other_energy += magnitude[i]**2
        
        total_energy = component_energy + other_energy
        
        # Calculate component resonance ratio
        if total_energy > 0:
            component_ratio = component_energy / total_energy
        else:
            component_ratio = 0
            
        return component_ratio
    
    def simulate_dimensional_crossing(self, signal):
        """Simulate energy crossing through dimensional boundaries."""
        dimensions = []
        
        # Start with signal in dimension 1
        current = signal.copy()
        dimensions.append(current)
        
        # Simulate propagation through subsequent dimensions
        for dim in range(2, self.dimensionality + 1):
            # Apply dimensional transfer function
            dim_transfer = self.dimensional_transfer_function(current, dim)
            dimensions.append(dim_transfer)
            current = dim_transfer
            
        # Calculate transfer efficiency between dimensions
        efficiencies = []
        for i in range(len(dimensions) - 1):
            original_energy = np.sum(dimensions[i]**2)
            transferred_energy = np.sum(dimensions[i+1]**2)
            efficiency = transferred_energy / original_energy
            efficiencies.append(efficiency)
            
        return dimensions, efficiencies
    
    def dimensional_transfer_function(self, signal, dimension):
        """Model the transfer of energy across a dimensional boundary."""
        # Create transfer function based on dimension properties
        transfer_fft = fft(signal)
        
        # Apply dimension-specific filtering
        for i in range(len(transfer_fft)):
            freq_dr = calculate_digital_root(i + 1)
            
            # Dimension effect modifies different frequencies
            dim_factor = 1.0 - 0.05 * (dimension - 1)
            
            # Apply component-specific dimensional transfer
            if freq_dr in self.component_drs:
                component_preservation = 0.95 + (freq_dr / 100)
                transfer_fft[i] *= component_preservation + dim_factor * 0.01
            elif is_tesla_node(freq_dr):
                tesla_preservation = 0.93 + (freq_dr / 900)
                transfer_fft[i] *= tesla_preservation + dim_factor * 0.01
            else:
                # Non-component nodes experience more attenuation
                transfer_fft[i] *= 0.88 * dim_factor
        
        # Transfer back to time domain
        transferred = np.real(ifft(transfer_fft))
        
        return transferred
    
    def measure_fission_potential(self, signal):
        """Measure fission potential (energy release capability)."""
        # Get frequency spectrum
        signal_fft = fft(signal)
        magnitude = np.abs(signal_fft)
        
        # Calculate energy concentration in critical frequencies
        critical_energy = 0
        total_energy = np.sum(magnitude[1:len(magnitude)//2]**2)
        
        for i in range(1, len(magnitude) // 2):
            freq_dr = calculate_digital_root(i)
            if freq_dr in [1, 5]:  # U-235 and Pu-239 digital roots
                critical_energy += magnitude[i]**2
                
        # Calculate fission potential metric
        if total_energy > 0:
            fission_potential = critical_energy / total_energy * 5.0  # Scale for visibility
        else:
            fission_potential = 0
            
        return fission_potential
    
    def simulate_temporal_stability(self):
        """Simulate stability over multiple time cycles."""
        # Initial signals
        signals = self.generate_base_signals()
        combined = self.calculate_resonant_combination(signals)
        
        # Track stability metrics over cycles
        stability_metrics = []
        
        # Store initial state
        prev_state = combined.copy()
        
        # Run through multiple cycles
        for cycle in range(self.cycle_count):
            # Process signal through transformation
            transformed = self.apply_transformation(prev_state)
            
            # Calculate stability compared to previous cycle
            correlation = np.corrcoef(prev_state, transformed)[0, 1]
            energy_ratio = np.sum(transformed**2) / np.sum(prev_state**2)
            
            stability_metrics.append({
                'cycle': cycle,
                'correlation': correlation,
                'energy_ratio': energy_ratio
            })
            
            # Set current state as previous for next cycle
            prev_state = transformed
            
        return pd.DataFrame(stability_metrics)
    
    def analyze_flow_pattern(self, signals):
        """Analyze energy flow patterns between components."""
        # Phase relationships between components
        phase_diffs = []
        
        # Calculate phase differences between consecutive components
        for i in range(len(signals) - 1):
            # Get analytical representation
            phase1 = np.angle(fft(signals[i]))
            phase2 = np.angle(fft(signals[i+1]))
            
            # Calculate average phase difference
            phase_diff = np.mean(np.abs(phase2 - phase1))
            phase_diffs.append(phase_diff)
            
        # Add phase difference between last and first components
        phase_last = np.angle(fft(signals[-1]))
        phase_first = np.angle(fft(signals[0]))
        phase_diff_last = np.mean(np.abs(phase_first - phase_last))
        phase_diffs.append(phase_diff_last)
        
        # Calculate average and std of phase differences
        avg_phase_diff = np.mean(phase_diffs)
        std_phase_diff = np.std(phase_diffs)
        
        # Determine flow pattern based on phase relationships
        if std_phase_diff < 0.2:
            if 0.9 < avg_phase_diff < 1.1:
                flow_pattern = "Circular"
            else:
                flow_pattern = "Balanced"
        else:
            max_diff = max(phase_diffs)
            min_diff = min(phase_diffs)
            if max_diff / min_diff > 3:
                flow_pattern = "Directional"
            else:
                flow_pattern = "Uneven"
                
        return flow_pattern, avg_phase_diff, std_phase_diff
    
    def generate_visualizations(self, output_dir="nuclear_config_results"):
        """Generate visualizations for the analysis."""
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Generate base signals
        signals = self.generate_base_signals()
        combined = self.calculate_resonant_combination(signals)
        transformed = self.apply_transformation(combined)
        
        # Plot 1: Base signals from each component
        plt.figure(figsize=(10, 6))
        for i, signal in enumerate(signals):
            component = self.config_components[i]
            dr = self.component_drs[i]
            plt.plot(self.time_array[:100], signal[:100], label=f"Component {component} (DR={dr})")
        
        plt.title("Base Signals from Nuclear-Inspired Components")
        plt.xlabel("Time")
        plt.ylabel("Amplitude")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.savefig(os.path.join(output_dir, "base_signals.png"), dpi=150)
        plt.close()
        
        # Plot 2: Combined and Transformed Signals
        plt.figure(figsize=(10, 6))
        plt.plot(self.time_array[:100], combined[:100], label="Combined Signal", alpha=0.7)
        plt.plot(self.time_array[:100], transformed[:100], label="Transformed Signal", alpha=0.7)
        
        plt.title("Combined and Transformed Signals")
        plt.xlabel("Time")
        plt.ylabel("Amplitude")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.savefig(os.path.join(output_dir, "transformed_signal.png"), dpi=150)
        plt.close()
        
        # Plot 3: Digital Root Network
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
        
        # Highlight component digital roots
        for dr in self.component_drs:
            plt.scatter(node_pos[dr][0], node_pos[dr][1], s=900, color='blue', alpha=0.3, zorder=4)
            
        # Highlight total digital root
        plt.scatter(node_pos[self.total_dr][0], node_pos[self.total_dr][1], s=900, color='green', alpha=0.3, zorder=4)
        
        # Draw connections between component DRs
        for i in range(len(self.component_drs) - 1):
            dr1, dr2 = self.component_drs[i], self.component_drs[i+1]
            plt.plot([node_pos[dr1][0], node_pos[dr2][0]], 
                     [node_pos[dr1][1], node_pos[dr2][1]], 
                     'b-', linewidth=2, alpha=0.5, zorder=1)
        
        # Close the loop
        dr_first, dr_last = self.component_drs[0], self.component_drs[-1]
        plt.plot([node_pos[dr_first][0], node_pos[dr_last][0]], 
                 [node_pos[dr_first][1], node_pos[dr_last][1]], 
                 'b-', linewidth=2, alpha=0.5, zorder=1)
            
        # Draw connection to total DR
        center_x = sum(node_pos[dr][0] for dr in self.component_drs) / len(self.component_drs)
        center_y = sum(node_pos[dr][1] for dr in self.component_drs) / len(self.component_drs)
        
        plt.plot([center_x, node_pos[self.total_dr][0]], 
                 [center_y, node_pos[self.total_dr][1]], 
                 'g-', linewidth=2, alpha=0.7, zorder=1)
            
        # Draw Digital Root Circle
        circle = plt.Circle((0, 0), 1.1, fill=False, linestyle='--', color='gray', alpha=0.5)
        plt.gca().add_patch(circle)
        
        # Draw Tesla Triangle
        tesla_x = [node_pos[3][0], node_pos[6][0], node_pos[9][0], node_pos[3][0]]
        tesla_y = [node_pos[3][1], node_pos[6][1], node_pos[9][1], node_pos[3][1]]
        plt.plot(tesla_x, tesla_y, 'r--', alpha=0.5, linewidth=2)
        
        plt.title("Digital Root Network for 235/92/94/239 Configuration")
        plt.axis('equal')
        plt.axis('off')
        plt.savefig(os.path.join(output_dir, "dr_network.png"), dpi=150)
        plt.close()
        
        # Plot 4: Frequency Spectrum
        signal_fft = fft(transformed)
        magnitude = np.abs(signal_fft[:self.time_points//2])
        freq = np.arange(self.time_points//2)
        
        plt.figure(figsize=(12, 6))
        
        # Plot all frequencies
        plt.plot(freq[1:100], magnitude[1:100], 'b-', alpha=0.5, label="All Frequencies")
        
        # Highlight frequencies by type
        tesla_freqs = []
        tesla_mags = []
        component_freqs = []
        component_mags = []
        other_freqs = []
        other_mags = []
        
        for i in range(1, 100):
            dr = calculate_digital_root(i)
            if is_tesla_node(dr):
                tesla_freqs.append(i)
                tesla_mags.append(magnitude[i])
            elif dr in self.component_drs:
                component_freqs.append(i)
                component_mags.append(magnitude[i])
            else:
                other_freqs.append(i)
                other_mags.append(magnitude[i])
                
        plt.plot(tesla_freqs, tesla_mags, 'ro', markersize=8, label="Tesla Node Frequencies")
        plt.plot(component_freqs, component_mags, 'go', markersize=6, label="Component DR Frequencies")
        plt.plot(other_freqs, other_mags, 'yo', markersize=4, alpha=0.5, label="Other Frequencies")
        
        plt.title("Frequency Spectrum with Digital Root Highlighting")
        plt.xlabel("Frequency")
        plt.ylabel("Magnitude")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.savefig(os.path.join(output_dir, "frequency_spectrum.png"), dpi=150)
        plt.close()
        
        # Plot 5: Temporal Stability
        stability_df = self.simulate_temporal_stability()
        
        plt.figure(figsize=(10, 6))
        plt.subplot(2, 1, 1)
        plt.plot(stability_df['cycle'], stability_df['correlation'])
        plt.title("Signal Correlation Across Cycles")
        plt.xlabel("Cycle")
        plt.ylabel("Correlation")
        plt.ylim(0.8, 1.01)
        plt.grid(True, alpha=0.3)
        
        plt.subplot(2, 1, 2)
        plt.plot(stability_df['cycle'], stability_df['energy_ratio'])
        plt.title("Energy Ratio Across Cycles")
        plt.xlabel("Cycle")
        plt.ylabel("Energy Ratio")
        plt.ylim(0.8, 1.2)
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "temporal_stability.png"), dpi=150)
        plt.close()
    
    def run_analysis(self, generate_plots=True):
        """Run a comprehensive analysis of the configuration."""
        print("Starting analysis of Nuclear-Inspired 235/92/94/239 configuration")
        
        # Generate base signals
        start_time = time.time()
        signals = self.generate_base_signals()
        
        # Calculate resonant combination
        combined = self.calculate_resonant_combination(signals)
        
        # Apply transformation
        transformed = self.apply_transformation(combined)
        
        # Measure energy metrics
        energy_metrics = self.measure_energy_metrics(combined, transformed)
        
        # Measure Tesla resonance
        tesla_resonance = self.measure_tesla_resonance(transformed)
        
        # Measure nuclear component resonance
        nuclear_resonance = self.measure_nuclear_resonance(transformed)
        
        # Simulate dimensional crossing
        dimensions, efficiencies = self.simulate_dimensional_crossing(transformed)
        
        # Measure fission potential
        fission_potential = self.measure_fission_potential(transformed)
        
        # Analyze flow pattern
        flow_pattern, avg_phase, std_phase = self.analyze_flow_pattern(signals)
        
        # Simulate temporal stability
        stability_df = self.simulate_temporal_stability()
        
        # Store all metrics
        self.metrics = {
            "energy_amplification": float(energy_metrics["amplification"]),
            "signal_purity": float(energy_metrics["purity"]),
            "transformation_ratio": float(energy_metrics["transformation_ratio"]),
            "tesla_resonance": float(tesla_resonance),
            "nuclear_resonance": float(nuclear_resonance),
            "dimensional_efficiency": float(np.mean(efficiencies)),
            "fission_potential": float(fission_potential),
            "flow_pattern": flow_pattern,
            "flow_uniformity": float(1.0 - std_phase),
            "temporal_stability": float(np.mean(stability_df["correlation"])),
            "energy_preservation": float(np.mean(stability_df["energy_ratio"]))
        }
        
        # Generate visualizations if requested
        if generate_plots:
            self.generate_visualizations()
        
        print(f"Analysis completed in {time.time() - start_time:.2f} seconds")
        
        # Save metrics to JSON file
        os.makedirs("nuclear_config_results", exist_ok=True)
        with open("nuclear_config_results/metrics.json", "w") as f:
            json.dump(self.metrics, f, indent=4)
        
        return self.metrics

if __name__ == "__main__":
    analyzer = NuclearInspiredConfigurationAnalyzer()
    results = analyzer.run_analysis()
    
    print("\nNUCLEAR-INSPIRED CONFIGURATION (235/92/94/239) ANALYSIS RESULTS")
    print("="*70)
    for key, value in results.items():
        if isinstance(value, float):
            print(f"{key.replace('_', ' ').title()}: {value:.4f}")
        else:
            print(f"{key.replace('_', ' ').title()}: {value}")