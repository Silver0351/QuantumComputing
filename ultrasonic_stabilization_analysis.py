"""
Ultrasonic Stabilization Mechanism for E3-E6-E9 Multiplex Framework

This analysis explores the integration of ultrasonic stabilization to transform
fuzzy energy patterns into smooth gradient energy profiles, similar to the
resonance characteristics of meditation bells with stable energy nests.

Key Concepts:
- Fuzzy to smooth gradient transformation
- Meditation bell resonance profiling
- Stable energy nest formation
- Harmonic convergence through ultrasonic coupling
"""

import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import scipy.signal as sig
from scipy.signal import hilbert, savgol_filter, find_peaks, butter, filtfilt
from scipy.optimize import minimize
import pandas as pd

class UltrasonicStabilizationFramework:
    """
    Framework for analyzing ultrasonic stabilization effects on energy gradients
    and comparing fuzzy vs smooth energy patterns.
    """
    
    def __init__(self, base_frequency=256.0, ultrasonic_frequency=40000.0):
        """
        Initialize ultrasonic stabilization framework.
        
        Args:
            base_frequency: Base energy frequency (Hz)
            ultrasonic_frequency: Ultrasonic stabilization frequency (Hz)
        """
        self.base_freq = base_frequency
        self.ultrasonic_freq = ultrasonic_frequency
        self.sample_rate = 96000  # High sample rate for ultrasonic analysis
        self.duration = 2.0  # Analysis duration in seconds
        self.time_points = np.linspace(0, self.duration, int(self.sample_rate * self.duration))
        
        # Bell resonance characteristics
        self.meditation_bell_params = self._initialize_bell_parameters()
        
    def _initialize_bell_parameters(self):
        """Initialize meditation bell resonance parameters."""
        return {
            'fundamental': 256.0,  # Base frequency
            'partials': [1, 2.76, 5.40, 8.93, 13.34, 18.64],  # Tibetan bell partial ratios
            'decay_rates': [0.5, 0.8, 1.2, 1.8, 2.5, 3.2],  # Exponential decay rates
            'amplitude_weights': [1.0, 0.6, 0.4, 0.25, 0.15, 0.1],  # Amplitude scaling
            'phase_offsets': [0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi, 5*np.pi/4]  # Phase relationships
        }
    
    def generate_fuzzy_energy_pattern(self):
        """Generate current fuzzy energy pattern from E3-E6-E9 multiplex."""
        t = self.time_points
        
        # E3 tetrahedral base (fuzzy characteristics)
        e3_pattern = np.random.normal(0, 0.1, len(t))  # Random noise component
        e3_pattern += np.sin(2 * np.pi * self.base_freq * t)  # Base frequency
        e3_pattern += 0.3 * np.sin(2 * np.pi * self.base_freq * 2 * t)  # Harmonic
        
        # E6 hexagonal amplification (adds complexity)
        hex_modulation = np.sin(2 * np.pi * self.base_freq * np.sqrt(3) * t)
        e6_pattern = e3_pattern * (1 + 0.5 * hex_modulation)
        
        # E9 enneagonal integration (creates interference patterns)
        enneagonal_freq = self.base_freq * 1.5
        e9_interference = np.sin(2 * np.pi * enneagonal_freq * t) * np.cos(2 * np.pi * enneagonal_freq * 0.1 * t)
        
        fuzzy_energy = e6_pattern + 0.4 * e9_interference
        
        # Add random fluctuations to simulate "fuzzy" characteristics
        fuzzy_energy += np.random.normal(0, 0.05, len(t))
        
        return fuzzy_energy
    
    def generate_meditation_bell_profile(self):
        """Generate smooth meditation bell resonance profile."""
        t = self.time_points
        bell_signal = np.zeros_like(t)
        
        params = self.meditation_bell_params
        
        # Generate each partial with proper decay and phase relationships
        for i, (partial_ratio, decay_rate, amplitude, phase) in enumerate(zip(
            params['partials'], 
            params['decay_rates'], 
            params['amplitude_weights'], 
            params['phase_offsets']
        )):
            partial_freq = params['fundamental'] * partial_ratio
            
            # Exponential decay envelope
            envelope = amplitude * np.exp(-decay_rate * t)
            
            # Sinusoidal component with phase offset
            partial_signal = envelope * np.sin(2 * np.pi * partial_freq * t + phase)
            
            bell_signal += partial_signal
        
        # Apply overall envelope for smooth onset and decay
        overall_envelope = np.exp(-0.3 * t) * (1 - np.exp(-10 * t))
        bell_signal *= overall_envelope
        
        return bell_signal
    
    def apply_ultrasonic_stabilization(self, input_signal):
        """Apply ultrasonic stabilization to transform fuzzy to smooth energy."""
        t = self.time_points
        
        # Generate ultrasonic carrier wave
        ultrasonic_carrier = np.sin(2 * np.pi * self.ultrasonic_freq * t)
        
        # Create stabilization envelope based on meditation bell characteristics
        stabilization_envelope = self._generate_stabilization_envelope(input_signal)
        
        # Apply amplitude modulation with ultrasonic frequency
        modulated_signal = input_signal * (1 + 0.1 * ultrasonic_carrier * stabilization_envelope)
        
        # Low-pass filter to smooth out high-frequency noise
        # Cutoff frequency set to preserve harmonics while removing noise
        cutoff_freq = self.base_freq * 10  # 10x base frequency
        nyquist_freq = self.sample_rate / 2
        normalized_cutoff = cutoff_freq / nyquist_freq
        
        b, a = butter(6, normalized_cutoff, btype='low')
        smoothed_signal = filtfilt(b, a, modulated_signal)
        
        # Apply harmonic reinforcement based on bell partial structure
        harmonic_enhanced = self._apply_harmonic_reinforcement(smoothed_signal)
        
        return harmonic_enhanced
    
    def _generate_stabilization_envelope(self, signal):
        """Generate dynamic stabilization envelope based on signal characteristics."""
        # Calculate instantaneous amplitude
        analytic_signal = hilbert(signal)
        instantaneous_amplitude = np.abs(analytic_signal)
        
        # Smooth the amplitude variations
        envelope = savgol_filter(instantaneous_amplitude, 101, 3)
        
        # Normalize to [0, 1] range
        envelope = (envelope - np.min(envelope)) / (np.max(envelope) - np.min(envelope))
        
        # Apply meditation bell-like decay profile
        decay_profile = np.exp(-0.5 * self.time_points)
        stabilized_envelope = envelope * decay_profile
        
        return stabilized_envelope
    
    def _apply_harmonic_reinforcement(self, signal):
        """Apply harmonic reinforcement based on meditation bell partial structure."""
        t = self.time_points
        reinforced_signal = signal.copy()
        
        # Add harmonically related components with bell-like characteristics
        for partial_ratio, amplitude in zip(
            self.meditation_bell_params['partials'][:3],  # Use first 3 partials
            self.meditation_bell_params['amplitude_weights'][:3]
        ):
            harmonic_freq = self.base_freq * partial_ratio
            harmonic_component = amplitude * 0.1 * np.sin(2 * np.pi * harmonic_freq * t)
            
            # Apply same envelope as original signal
            envelope = np.exp(-0.3 * t) * (1 - np.exp(-10 * t))
            reinforced_signal += harmonic_component * envelope
        
        return reinforced_signal
    
    def calculate_gradient_smoothness(self, signal):
        """Calculate gradient smoothness metrics."""
        # First derivative (gradient)
        gradient = np.gradient(signal)
        
        # Second derivative (curvature)
        curvature = np.gradient(gradient)
        
        # Smoothness metrics
        gradient_variance = np.var(gradient)
        curvature_variance = np.var(curvature)
        roughness = np.mean(np.abs(curvature))
        
        # Spectral smoothness (higher frequencies indicate roughness)
        fft_signal = np.fft.fft(signal)
        frequencies = np.fft.fftfreq(len(signal), 1/self.sample_rate)
        power_spectrum = np.abs(fft_signal)**2
        
        # Calculate spectral centroid (center of mass of spectrum)
        spectral_centroid = np.sum(frequencies[:len(frequencies)//2] * power_spectrum[:len(power_spectrum)//2]) / np.sum(power_spectrum[:len(power_spectrum)//2])
        
        return {
            'gradient_variance': gradient_variance,
            'curvature_variance': curvature_variance,
            'roughness': roughness,
            'spectral_centroid': spectral_centroid,
            'smoothness_score': 1 / (1 + gradient_variance + curvature_variance + roughness)
        }
    
    def calculate_energy_nest_stability(self, signal):
        """Calculate energy nest stability characteristics."""
        # Calculate instantaneous energy
        instantaneous_energy = signal**2
        
        # Find energy peaks (nests)
        peaks, properties = find_peaks(instantaneous_energy, height=np.mean(instantaneous_energy))
        
        if len(peaks) == 0:
            return {'stability_score': 0, 'nest_count': 0, 'nest_consistency': 0}
        
        # Calculate peak consistencies
        peak_heights = instantaneous_energy[peaks]
        peak_consistency = 1 - (np.std(peak_heights) / np.mean(peak_heights))
        
        # Calculate temporal stability (regularity of peak spacing)
        if len(peaks) > 1:
            peak_intervals = np.diff(peaks)
            interval_consistency = 1 - (np.std(peak_intervals) / np.mean(peak_intervals))
        else:
            interval_consistency = 1.0
        
        # Overall stability score
        stability_score = (peak_consistency + interval_consistency) / 2
        
        return {
            'stability_score': stability_score,
            'nest_count': len(peaks),
            'nest_consistency': peak_consistency,
            'interval_consistency': interval_consistency
        }
    
    def run_stabilization_analysis(self):
        """Run comprehensive ultrasonic stabilization analysis."""
        print("Running Ultrasonic Stabilization Analysis...")
        
        # Generate signals
        fuzzy_energy = self.generate_fuzzy_energy_pattern()
        bell_profile = self.generate_meditation_bell_profile()
        stabilized_energy = self.apply_ultrasonic_stabilization(fuzzy_energy)
        
        # Calculate metrics
        fuzzy_metrics = self.calculate_gradient_smoothness(fuzzy_energy)
        bell_metrics = self.calculate_gradient_smoothness(bell_profile)
        stabilized_metrics = self.calculate_gradient_smoothness(stabilized_energy)
        
        # Calculate energy nest stability
        fuzzy_stability = self.calculate_energy_nest_stability(fuzzy_energy)
        bell_stability = self.calculate_energy_nest_stability(bell_profile)
        stabilized_stability = self.calculate_energy_nest_stability(stabilized_energy)
        
        results = {
            'signals': {
                'fuzzy_energy': fuzzy_energy,
                'bell_profile': bell_profile,
                'stabilized_energy': stabilized_energy
            },
            'smoothness_metrics': {
                'fuzzy': fuzzy_metrics,
                'bell': bell_metrics,
                'stabilized': stabilized_metrics
            },
            'stability_metrics': {
                'fuzzy': fuzzy_stability,
                'bell': bell_stability,
                'stabilized': stabilized_stability
            }
        }
        
        return results
    
    def create_analysis_visualization(self, results):
        """Create comprehensive visualization of stabilization analysis."""
        fig = make_subplots(
            rows=3, cols=2,
            subplot_titles=[
                'Signal Comparison', 'Smoothness Metrics',
                'Energy Gradients', 'Stability Analysis',
                'Frequency Spectra', 'Energy Nest Patterns'
            ]
        )
        
        # Plot 1: Signal comparison
        t_display = self.time_points[:2000]  # Display first 2000 points for clarity
        
        fig.add_trace(
            go.Scatter(x=t_display, y=results['signals']['fuzzy_energy'][:2000],
                      name='Fuzzy Energy', line=dict(color='red', width=1)),
            row=1, col=1
        )
        fig.add_trace(
            go.Scatter(x=t_display, y=results['signals']['bell_profile'][:2000],
                      name='Bell Profile', line=dict(color='blue', width=2)),
            row=1, col=1
        )
        fig.add_trace(
            go.Scatter(x=t_display, y=results['signals']['stabilized_energy'][:2000],
                      name='Stabilized', line=dict(color='green', width=1.5)),
            row=1, col=1
        )
        
        # Plot 2: Smoothness metrics comparison
        smoothness_types = ['Fuzzy', 'Bell', 'Stabilized']
        smoothness_scores = [
            results['smoothness_metrics']['fuzzy']['smoothness_score'],
            results['smoothness_metrics']['bell']['smoothness_score'],
            results['smoothness_metrics']['stabilized']['smoothness_score']
        ]
        
        fig.add_trace(
            go.Bar(x=smoothness_types, y=smoothness_scores,
                   marker_color=['red', 'blue', 'green'],
                   name='Smoothness Score'),
            row=1, col=2
        )
        
        # Plot 3: Energy gradients
        fuzzy_gradient = np.gradient(results['signals']['fuzzy_energy'])
        stabilized_gradient = np.gradient(results['signals']['stabilized_energy'])
        
        fig.add_trace(
            go.Scatter(x=t_display, y=fuzzy_gradient[:2000],
                      name='Fuzzy Gradient', line=dict(color='red', dash='dash')),
            row=2, col=1
        )
        fig.add_trace(
            go.Scatter(x=t_display, y=stabilized_gradient[:2000],
                      name='Stabilized Gradient', line=dict(color='green', dash='solid')),
            row=2, col=1
        )
        
        # Plot 4: Stability analysis
        stability_types = ['Fuzzy', 'Bell', 'Stabilized']
        stability_scores = [
            results['stability_metrics']['fuzzy']['stability_score'],
            results['stability_metrics']['bell']['stability_score'],
            results['stability_metrics']['stabilized']['stability_score']
        ]
        
        fig.add_trace(
            go.Bar(x=stability_types, y=stability_scores,
                   marker_color=['red', 'blue', 'green'],
                   name='Stability Score'),
            row=2, col=2
        )
        
        # Plot 5: Frequency spectra
        for name, signal_data, color in [
            ('Fuzzy', results['signals']['fuzzy_energy'], 'red'),
            ('Stabilized', results['signals']['stabilized_energy'], 'green')
        ]:
            fft_data = np.fft.fft(signal_data)
            frequencies = np.fft.fftfreq(len(signal_data), 1/self.sample_rate)
            magnitude = np.abs(fft_data)
            
            # Display only positive frequencies up to 2 kHz
            mask = (frequencies >= 0) & (frequencies <= 2000)
            
            fig.add_trace(
                go.Scatter(x=frequencies[mask], y=magnitude[mask],
                          name=f'{name} Spectrum', line=dict(color=color)),
                row=3, col=1
            )
        
        # Plot 6: Energy nest patterns
        fuzzy_energy_squared = results['signals']['fuzzy_energy']**2
        stabilized_energy_squared = results['signals']['stabilized_energy']**2
        
        fig.add_trace(
            go.Scatter(x=t_display, y=fuzzy_energy_squared[:2000],
                      name='Fuzzy Energy²', line=dict(color='red', width=1)),
            row=3, col=2
        )
        fig.add_trace(
            go.Scatter(x=t_display, y=stabilized_energy_squared[:2000],
                      name='Stabilized Energy²', line=dict(color='green', width=1.5)),
            row=3, col=2
        )
        
        fig.update_layout(
            height=1200,
            title_text="Ultrasonic Stabilization Analysis: Fuzzy to Smooth Energy Transformation",
            showlegend=True
        )
        
        return fig

def run_comprehensive_stabilization_analysis():
    """Run comprehensive ultrasonic stabilization analysis."""
    print("=" * 80)
    print("ULTRASONIC STABILIZATION MECHANISM ANALYSIS")
    print("=" * 80)
    
    # Initialize framework
    framework = UltrasonicStabilizationFramework(
        base_frequency=256.0,
        ultrasonic_frequency=40000.0
    )
    
    # Run analysis
    results = framework.run_stabilization_analysis()
    
    # Print results
    print("\nSMOOTHNESS IMPROVEMENT ANALYSIS:")
    print("-" * 50)
    fuzzy_smooth = results['smoothness_metrics']['fuzzy']['smoothness_score']
    bell_smooth = results['smoothness_metrics']['bell']['smoothness_score']
    stabilized_smooth = results['smoothness_metrics']['stabilized']['smoothness_score']
    
    print(f"Fuzzy Energy Smoothness: {fuzzy_smooth:.4f}")
    print(f"Bell Profile Smoothness: {bell_smooth:.4f}")
    print(f"Stabilized Energy Smoothness: {stabilized_smooth:.4f}")
    print(f"Improvement Factor: {stabilized_smooth/fuzzy_smooth:.2f}×")
    
    print("\nENERGY NEST STABILITY ANALYSIS:")
    print("-" * 50)
    fuzzy_stability = results['stability_metrics']['fuzzy']['stability_score']
    bell_stability = results['stability_metrics']['bell']['stability_score']
    stabilized_stability = results['stability_metrics']['stabilized']['stability_score']
    
    print(f"Fuzzy Energy Stability: {fuzzy_stability:.4f}")
    print(f"Bell Profile Stability: {bell_stability:.4f}")
    print(f"Stabilized Energy Stability: {stabilized_stability:.4f}")
    print(f"Stability Enhancement: {stabilized_stability/fuzzy_stability:.2f}×")
    
    print("\nGRADIENT CHARACTERISTICS:")
    print("-" * 50)
    fuzzy_roughness = results['smoothness_metrics']['fuzzy']['roughness']
    stabilized_roughness = results['smoothness_metrics']['stabilized']['roughness']
    
    print(f"Fuzzy Energy Roughness: {fuzzy_roughness:.6f}")
    print(f"Stabilized Energy Roughness: {stabilized_roughness:.6f}")
    print(f"Roughness Reduction: {(1 - stabilized_roughness/fuzzy_roughness)*100:.1f}%")
    
    print("\nENERGY NEST CHARACTERISTICS:")
    print("-" * 50)
    fuzzy_nests = results['stability_metrics']['fuzzy']['nest_count']
    stabilized_nests = results['stability_metrics']['stabilized']['nest_count']
    
    print(f"Fuzzy Energy Nests: {fuzzy_nests}")
    print(f"Stabilized Energy Nests: {stabilized_nests}")
    print(f"Nest Consistency Improvement: {(results['stability_metrics']['stabilized']['nest_consistency'] - results['stability_metrics']['fuzzy']['nest_consistency'])*100:.1f}%")
    
    print("=" * 80)
    
    return framework, results

if __name__ == "__main__":
    framework, results = run_comprehensive_stabilization_analysis()
    
    # Create and display visualization
    fig = framework.create_analysis_visualization(results)
    fig.show()