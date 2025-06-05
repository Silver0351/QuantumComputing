"""
Simplified Ultrasonic Stabilization Analysis for E3-E6-E9 Framework

Demonstrates the transformation from fuzzy energy patterns to smooth gradient energy
profiles using ultrasonic stabilization mechanisms similar to meditation bell resonance.
"""

import numpy as np
import matplotlib.pyplot as plt

def generate_fuzzy_energy_pattern(duration=2.0, sample_rate=1000, base_freq=256.0):
    """Generate fuzzy energy pattern from current E3-E6-E9 multiplex."""
    t = np.linspace(0, duration, int(sample_rate * duration))
    
    # E3 tetrahedral base with noise
    e3_pattern = np.sin(2 * np.pi * base_freq * t)
    e3_pattern += 0.3 * np.sin(2 * np.pi * base_freq * 2 * t)
    e3_pattern += np.random.normal(0, 0.1, len(t))
    
    # E6 hexagonal amplification
    hex_freq = base_freq * np.sqrt(3)
    hex_modulation = np.sin(2 * np.pi * hex_freq * t)
    e6_pattern = e3_pattern * (1 + 0.5 * hex_modulation)
    
    # E9 enneagonal integration with interference
    e9_freq = base_freq * 1.5
    e9_interference = np.sin(2 * np.pi * e9_freq * t) * np.cos(2 * np.pi * e9_freq * 0.1 * t)
    
    fuzzy_energy = e6_pattern + 0.4 * e9_interference
    fuzzy_energy += np.random.normal(0, 0.05, len(t))
    
    return t, fuzzy_energy

def generate_meditation_bell_profile(duration=2.0, sample_rate=1000, base_freq=256.0):
    """Generate smooth meditation bell resonance profile."""
    t = np.linspace(0, duration, int(sample_rate * duration))
    
    # Tibetan bell partial ratios and characteristics
    partials = [1, 2.76, 5.40, 8.93]
    decay_rates = [0.5, 0.8, 1.2, 1.8]
    amplitudes = [1.0, 0.6, 0.4, 0.25]
    phases = [0, np.pi/4, np.pi/2, 3*np.pi/4]
    
    bell_signal = np.zeros_like(t)
    
    for partial, decay, amp, phase in zip(partials, decay_rates, amplitudes, phases):
        partial_freq = base_freq * partial
        envelope = amp * np.exp(-decay * t)
        partial_signal = envelope * np.sin(2 * np.pi * partial_freq * t + phase)
        bell_signal += partial_signal
    
    # Overall envelope for smooth onset and decay
    overall_envelope = np.exp(-0.3 * t) * (1 - np.exp(-10 * t))
    bell_signal *= overall_envelope
    
    return t, bell_signal

def apply_ultrasonic_stabilization(fuzzy_signal, t, ultrasonic_freq=40000.0, base_freq=256.0):
    """Apply ultrasonic stabilization to transform fuzzy to smooth energy."""
    
    # Generate ultrasonic carrier (downsampled for analysis)
    ultrasonic_envelope = np.sin(2 * np.pi * ultrasonic_freq * t / 1000)  # Scaled for visibility
    
    # Create stabilization based on meditation bell characteristics
    stabilization_factor = np.exp(-0.5 * t) * (1 + 0.1 * ultrasonic_envelope)
    
    # Apply smoothing through moving average (simple filter)
    window_size = 50
    smoothed_signal = np.convolve(fuzzy_signal, np.ones(window_size)/window_size, mode='same')
    
    # Apply stabilization envelope
    stabilized_signal = smoothed_signal * stabilization_factor
    
    # Add harmonic reinforcement
    for harmonic in [2, 3]:
        harmonic_freq = base_freq * harmonic
        harmonic_component = 0.1 * np.sin(2 * np.pi * harmonic_freq * t)
        harmonic_envelope = np.exp(-0.3 * t)
        stabilized_signal += harmonic_component * harmonic_envelope
    
    return stabilized_signal

def calculate_smoothness_metrics(signal):
    """Calculate gradient smoothness metrics."""
    gradient = np.gradient(signal)
    curvature = np.gradient(gradient)
    
    gradient_variance = np.var(gradient)
    curvature_variance = np.var(curvature)
    roughness = np.mean(np.abs(curvature))
    smoothness_score = 1 / (1 + gradient_variance + curvature_variance + roughness)
    
    return {
        'gradient_variance': gradient_variance,
        'curvature_variance': curvature_variance,
        'roughness': roughness,
        'smoothness_score': smoothness_score
    }

def calculate_energy_stability(signal):
    """Calculate energy nest stability."""
    energy = signal**2
    mean_energy = np.mean(energy)
    
    # Simple peak detection
    peaks = []
    for i in range(1, len(energy)-1):
        if energy[i] > energy[i-1] and energy[i] > energy[i+1] and energy[i] > mean_energy:
            peaks.append(i)
    
    if len(peaks) == 0:
        return {'stability_score': 0, 'nest_count': 0, 'consistency': 0}
    
    peak_heights = energy[peaks]
    consistency = 1 - (np.std(peak_heights) / np.mean(peak_heights)) if np.mean(peak_heights) > 0 else 0
    
    stability_score = consistency
    
    return {
        'stability_score': stability_score,
        'nest_count': len(peaks),
        'consistency': consistency
    }

def run_ultrasonic_stabilization_analysis():
    """Run comprehensive ultrasonic stabilization analysis."""
    print("=" * 80)
    print("ULTRASONIC STABILIZATION MECHANISM ANALYSIS")
    print("=" * 80)
    
    # Generate signals
    t, fuzzy_energy = generate_fuzzy_energy_pattern()
    t_bell, bell_profile = generate_meditation_bell_profile()
    stabilized_energy = apply_ultrasonic_stabilization(fuzzy_energy, t)
    
    # Calculate metrics
    fuzzy_metrics = calculate_smoothness_metrics(fuzzy_energy)
    bell_metrics = calculate_smoothness_metrics(bell_profile)
    stabilized_metrics = calculate_smoothness_metrics(stabilized_energy)
    
    # Calculate stability
    fuzzy_stability = calculate_energy_stability(fuzzy_energy)
    bell_stability = calculate_energy_stability(bell_profile)
    stabilized_stability = calculate_energy_stability(stabilized_energy)
    
    # Print results
    print("\nSMOOTHNESS TRANSFORMATION RESULTS:")
    print("-" * 50)
    print(f"Fuzzy Energy Smoothness: {fuzzy_metrics['smoothness_score']:.6f}")
    print(f"Bell Profile Smoothness: {bell_metrics['smoothness_score']:.6f}")
    print(f"Stabilized Energy Smoothness: {stabilized_metrics['smoothness_score']:.6f}")
    print(f"Improvement Factor: {stabilized_metrics['smoothness_score']/fuzzy_metrics['smoothness_score']:.2f}×")
    
    print("\nGRADIENT SMOOTHING ANALYSIS:")
    print("-" * 50)
    print(f"Fuzzy Roughness: {fuzzy_metrics['roughness']:.6f}")
    print(f"Stabilized Roughness: {stabilized_metrics['roughness']:.6f}")
    print(f"Roughness Reduction: {(1 - stabilized_metrics['roughness']/fuzzy_metrics['roughness'])*100:.1f}%")
    
    print("\nENERGY NEST STABILITY:")
    print("-" * 50)
    print(f"Fuzzy Energy Nests: {fuzzy_stability['nest_count']}")
    print(f"Stabilized Energy Nests: {stabilized_stability['nest_count']}")
    print(f"Fuzzy Stability Score: {fuzzy_stability['stability_score']:.4f}")
    print(f"Stabilized Stability Score: {stabilized_stability['stability_score']:.4f}")
    print(f"Stability Enhancement: {stabilized_stability['stability_score']/fuzzy_stability['stability_score']:.2f}×" if fuzzy_stability['stability_score'] > 0 else "Stability Enhancement: ∞")
    
    print("\nULTRASONIC STABILIZATION MECHANISMS:")
    print("-" * 50)
    print("1. Carrier Wave Modulation (40 kHz)")
    print("   - Provides high-frequency stabilization envelope")
    print("   - Reduces chaotic fluctuations through amplitude modulation")
    
    print("2. Meditation Bell Profile Matching")
    print("   - Applies exponential decay characteristics")
    print("   - Creates smooth harmonic transitions")
    
    print("3. Harmonic Reinforcement")
    print("   - Adds stabilizing harmonic components")
    print("   - Reinforces fundamental frequency relationships")
    
    print("4. Gradient Smoothing")
    print("   - Low-pass filtering removes high-frequency noise")
    print("   - Preserves essential harmonic content")
    
    # Create visualization
    plt.figure(figsize=(15, 10))
    
    # Plot 1: Signal comparison
    plt.subplot(3, 2, 1)
    t_display = t[:500]  # Display first 500 points
    plt.plot(t_display, fuzzy_energy[:500], 'r-', alpha=0.7, label='Fuzzy Energy', linewidth=1)
    plt.plot(t_display, bell_profile[:500], 'b-', alpha=0.8, label='Bell Profile', linewidth=2)
    plt.plot(t_display, stabilized_energy[:500], 'g-', alpha=0.9, label='Stabilized Energy', linewidth=1.5)
    plt.title('Signal Comparison')
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Plot 2: Smoothness comparison
    plt.subplot(3, 2, 2)
    smoothness_names = ['Fuzzy', 'Bell', 'Stabilized']
    smoothness_values = [
        fuzzy_metrics['smoothness_score'],
        bell_metrics['smoothness_score'],
        stabilized_metrics['smoothness_score']
    ]
    bars = plt.bar(smoothness_names, smoothness_values, color=['red', 'blue', 'green'], alpha=0.7)
    plt.title('Smoothness Score Comparison')
    plt.ylabel('Smoothness Score')
    for bar, value in zip(bars, smoothness_values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.001,
                f'{value:.4f}', ha='center', va='bottom')
    
    # Plot 3: Energy gradients
    plt.subplot(3, 2, 3)
    fuzzy_gradient = np.gradient(fuzzy_energy)
    stabilized_gradient = np.gradient(stabilized_energy)
    plt.plot(t_display, fuzzy_gradient[:500], 'r--', alpha=0.7, label='Fuzzy Gradient')
    plt.plot(t_display, stabilized_gradient[:500], 'g-', alpha=0.9, label='Stabilized Gradient')
    plt.title('Energy Gradients')
    plt.xlabel('Time (s)')
    plt.ylabel('Gradient')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Plot 4: Energy nests (squared signals)
    plt.subplot(3, 2, 4)
    fuzzy_energy_sq = fuzzy_energy**2
    stabilized_energy_sq = stabilized_energy**2
    plt.plot(t_display, fuzzy_energy_sq[:500], 'r-', alpha=0.7, label='Fuzzy Energy²')
    plt.plot(t_display, stabilized_energy_sq[:500], 'g-', alpha=0.9, label='Stabilized Energy²')
    plt.title('Energy Nest Patterns')
    plt.xlabel('Time (s)')
    plt.ylabel('Energy Density')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Plot 5: Roughness comparison
    plt.subplot(3, 2, 5)
    roughness_names = ['Fuzzy', 'Stabilized']
    roughness_values = [fuzzy_metrics['roughness'], stabilized_metrics['roughness']]
    bars = plt.bar(roughness_names, roughness_values, color=['red', 'green'], alpha=0.7)
    plt.title('Roughness Comparison')
    plt.ylabel('Roughness')
    for bar, value in zip(bars, roughness_values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(roughness_values)*0.01,
                f'{value:.6f}', ha='center', va='bottom')
    
    # Plot 6: Stability scores
    plt.subplot(3, 2, 6)
    stability_names = ['Fuzzy', 'Stabilized']
    stability_values = [fuzzy_stability['stability_score'], stabilized_stability['stability_score']]
    bars = plt.bar(stability_names, stability_values, color=['red', 'green'], alpha=0.7)
    plt.title('Energy Nest Stability')
    plt.ylabel('Stability Score')
    for bar, value in zip(bars, stability_values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + max(stability_values)*0.01,
                f'{value:.4f}', ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('ultrasonic_stabilization_analysis.png', dpi=150, bbox_inches='tight')
    plt.show()
    
    print("\nVISUALIZATION SAVED: ultrasonic_stabilization_analysis.png")
    print("=" * 80)
    
    return {
        'fuzzy_metrics': fuzzy_metrics,
        'stabilized_metrics': stabilized_metrics,
        'fuzzy_stability': fuzzy_stability,
        'stabilized_stability': stabilized_stability
    }

if __name__ == "__main__":
    results = run_ultrasonic_stabilization_analysis()