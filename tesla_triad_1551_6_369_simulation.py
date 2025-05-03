"""
Perfect Tesla Triad Configuration (1551/6/369) Simulation

This script simulates the 1551/6/369 configuration to test its energy transformation,
containment, and resonance properties. All components have Tesla digital roots (3,6,9).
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

class TeslaPerfectTriadSimulator:
    """
    Simulates the 1551/6/369 Perfect Tesla Triad configuration.
    """
    
    def __init__(self):
        """Initialize the simulator with the 1551/6/369 configuration."""
        self.config_components = [1551, 6, 369]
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
        """Calculate the resonant combination of components using Tesla weighting."""
        combined = np.zeros_like(signals[0])
        
        # Apply Tesla node weighting
        for i, signal in enumerate(signals):
            dr_weight = self.component_drs[i] / 9.0
            tesla_factor = 1.5 if is_tesla_node(self.component_drs[i]) else 1.0
            size_factor = np.log1p(self.config_components[i]) / np.log1p(max(self.config_components))
            
            weight = dr_weight * tesla_factor * size_factor
            combined += weight * signal
            
        return combined
    
    def apply_transformation(self, signal):
        """Apply energy transformation using Tesla-aligned Fourier methods."""
        # Get frequency domain representation
        signal_fft = fft(signal)
        
        # Modify frequency components based on Tesla alignment
        magnitude = np.abs(signal_fft)
        phase = np.angle(signal_fft)
        
        # Apply Tesla resonance enhancement
        for i in range(len(magnitude)):
            freq_dr = calculate_digital_root(i + 1)
            if is_tesla_node(freq_dr):
                # Enhance Tesla frequencies
                tesla_boost = 1.0 + (freq_dr / 9.0) * 0.5
                magnitude[i] *= tesla_boost
            else:
                # Attenuate non-Tesla frequencies
                magnitude[i] *= 0.85
        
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
            
            # Tesla nodes transfer better across dimensions
            if is_tesla_node(freq_dr):
                tesla_preservation = 0.98 + (freq_dr / 900)  # High preservation for Tesla nodes
                transfer_fft[i] *= tesla_preservation + dim_factor * 0.01
            else:
                # Non-Tesla nodes experience more attenuation
                transfer_fft[i] *= 0.90 * dim_factor
        
        # Transfer back to time domain
        transferred = np.real(ifft(transfer_fft))
        
        return transferred
    
    def measure_circular_flow(self, signals):
        """Measure the circular flow properties between Tesla components."""
        # Phase relationships between components
        phase_diffs = []
        
        # Calculate phase differences between consecutive components
        for i in range(len(signals) - 1):
            # Get analytical signal using Hilbert transform
            analytical1 = signals[i] + 1j * signals[i]  # Simplified version to avoid needing scipy
            analytical2 = signals[i+1] + 1j * signals[i+1]
            
            # Calculate average phase difference (simplified)
            phase_diff = np.mean(np.abs(np.angle(fft(signals[i+1])) - np.angle(fft(signals[i]))))
            phase_diffs.append(phase_diff)
            
        # Add phase difference between last and first components to complete the circle
        phase_diff_last = np.mean(np.abs(np.angle(fft(signals[0])) - np.angle(fft(signals[-1]))))
        phase_diffs.append(phase_diff_last)
        
        # Calculate circular flow metric (how evenly the phase differences are distributed)
        phase_stddev = np.std(phase_diffs)
        circular_flow = 1.0 / (1.0 + phase_stddev)
        
        return circular_flow, phase_diffs
    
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
    
    def generate_visualizations(self, output_dir="tesla_triad_results"):
        """Generate visualizations for the simulations."""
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
        
        plt.title("Base Signals from Tesla Triad Components")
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
        
        # Plot 3: Dimensional Boundary Crossing
        dimensions, efficiencies = self.simulate_dimensional_crossing(transformed)
        
        plt.figure(figsize=(10, 6))
        for i, dim_signal in enumerate(dimensions):
            plt.plot(self.time_array[:100], dim_signal[:100], label=f"Dimension {i+1}")
        
        plt.title("Signal Propagation Across Dimensional Boundaries")
        plt.xlabel("Time")
        plt.ylabel("Amplitude")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.savefig(os.path.join(output_dir, "dimensional_crossing.png"), dpi=150)
        plt.close()
        
        # Plot 4: Tesla Node Circular Flow
        plt.figure(figsize=(10, 10))
        
        # Plot in polar coordinates to show circular flow
        theta = np.linspace(0, 2*np.pi, 4, endpoint=True)  # 3 components + closing the loop
        labels = [f"Component {c}\nDR={d}" for c, d in zip(self.config_components, self.component_drs)]
        labels.append(labels[0])  # Close the loop
        
        r = [1, 1, 1, 1]  # Uniform radius
        
        ax = plt.subplot(111, polar=True)
        ax.plot(theta, r, 'o-', linewidth=2)
        
        # Add component labels
        for i, (angle, radius, label) in enumerate(zip(theta, r, labels)):
            ax.text(angle, radius + 0.1, label, 
                   horizontalalignment='center', verticalalignment='center')
        
        # Add Tesla node highlights
        tesla_theta = theta[:3]  # Only the 3 components
        tesla_r = r[:3]
        ax.plot(tesla_theta, tesla_r, 'ro', markersize=15, alpha=0.3)
        
        # Add flow arrows
        arrow_radius = 0.8
        for i in range(len(tesla_theta) - 1):
            angle1 = tesla_theta[i]
            angle2 = tesla_theta[i+1]
            mid_angle = (angle1 + angle2) / 2
            
            # Direction components
            dx = 0.2 * np.cos(mid_angle)
            dy = 0.2 * np.sin(mid_angle)
            
            # Add curved arrow
            ax.annotate("", 
                       xy=(angle2, arrow_radius), 
                       xytext=(angle1, arrow_radius),
                       arrowprops=dict(arrowstyle="->", color="blue", lw=2, alpha=0.7))
        
        # Complete the circle
        ax.annotate("", 
                   xy=(tesla_theta[0], arrow_radius), 
                   xytext=(tesla_theta[-1], arrow_radius),
                   arrowprops=dict(arrowstyle="->", color="blue", lw=2, alpha=0.7))
        
        plt.title("Tesla Node Circular Flow (3→6→9→3)")
        plt.grid(True, alpha=0.3)
        plt.savefig(os.path.join(output_dir, "circular_flow.png"), dpi=150)
        plt.close()
        
        # Plot 5: Temporal Stability
        stability_df = self.simulate_temporal_stability()
        
        plt.figure(figsize=(10, 6))
        plt.subplot(2, 1, 1)
        plt.plot(stability_df['cycle'], stability_df['correlation'])
        plt.title("Signal Correlation Across Cycles")
        plt.xlabel("Cycle")
        plt.ylabel("Correlation")
        plt.ylim(0.9, 1.01)
        plt.grid(True, alpha=0.3)
        
        plt.subplot(2, 1, 2)
        plt.plot(stability_df['cycle'], stability_df['energy_ratio'])
        plt.title("Energy Ratio Across Cycles")
        plt.xlabel("Cycle")
        plt.ylabel("Energy Ratio")
        plt.ylim(0.9, 1.1)
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(os.path.join(output_dir, "temporal_stability.png"), dpi=150)
        plt.close()
        
        # Plot 6: Tesla Resonance Spectrum
        signal_fft = fft(transformed)
        magnitude = np.abs(signal_fft[:self.time_points//2])
        freq = np.arange(self.time_points//2)
        
        plt.figure(figsize=(12, 6))
        
        # Plot all frequencies
        plt.plot(freq[1:100], magnitude[1:100], 'b-', alpha=0.5, label="All Frequencies")
        
        # Highlight Tesla frequencies
        tesla_freqs = []
        tesla_mags = []
        non_tesla_freqs = []
        non_tesla_mags = []
        
        for i in range(1, 100):
            dr = calculate_digital_root(i)
            if is_tesla_node(dr):
                tesla_freqs.append(i)
                tesla_mags.append(magnitude[i])
            else:
                non_tesla_freqs.append(i)
                non_tesla_mags.append(magnitude[i])
                
        plt.plot(tesla_freqs, tesla_mags, 'ro', markersize=8, label="Tesla Node Frequencies")
        plt.plot(non_tesla_freqs, non_tesla_mags, 'go', markersize=4, alpha=0.5, label="Non-Tesla Frequencies")
        
        plt.title("Frequency Spectrum with Tesla Node Highlighting")
        plt.xlabel("Frequency")
        plt.ylabel("Magnitude")
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.savefig(os.path.join(output_dir, "tesla_spectrum.png"), dpi=150)
        plt.close()
        
    def run_simulation(self, generate_plots=True):
        """Run the full simulation for the 1551/6/369 configuration."""
        print("Starting simulation of 1551/6/369 Perfect Tesla Triad configuration")
        print(f"Total protons: {self.total_protons}, Digital Root: {self.total_dr}")
        print(f"Component DRs: {self.component_drs}")
        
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
        
        # Simulate dimensional crossing
        dimensions, efficiencies = self.simulate_dimensional_crossing(transformed)
        
        # Measure circular flow
        circular_flow, phase_diffs = self.measure_circular_flow(signals)
        
        # Simulate temporal stability
        stability_df = self.simulate_temporal_stability()
        
        # Store all metrics
        self.metrics = {
            "energy_amplification": float(energy_metrics["amplification"]),
            "signal_purity": float(energy_metrics["purity"]),
            "transformation_ratio": float(energy_metrics["transformation_ratio"]),
            "tesla_resonance": float(tesla_resonance),
            "dimensional_efficiency": float(np.mean(efficiencies)),
            "circular_flow": float(circular_flow),
            "temporal_stability": float(np.mean(stability_df["correlation"])),
            "energy_preservation": float(np.mean(stability_df["energy_ratio"]))
        }
        
        # Generate visualizations if requested
        if generate_plots:
            self.generate_visualizations()
        
        print(f"Simulation completed in {time.time() - start_time:.2f} seconds")
        
        # Save metrics to JSON file
        with open("tesla_triad_results/metrics.json", "w") as f:
            json.dump(self.metrics, f, indent=4)
        
        return self.metrics

if __name__ == "__main__":
    simulator = TeslaPerfectTriadSimulator()
    results = simulator.run_simulation()
    
    print("\nPERFECT TESLA TRIAD (1551/6/369) SIMULATION RESULTS")
    print("="*60)
    for key, value in results.items():
        print(f"{key.replace('_', ' ').title()}: {value:.4f}")