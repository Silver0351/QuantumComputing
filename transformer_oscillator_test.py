"""
Transformer/Oscillator Test for Tesla-Node Configurations

This script tests the transformer and oscillator properties of configurations based on
Tesla nodes (3-6-9), specifically analyzing:
1. 327/369 configuration (derived from 696)
2. 369/600 configuration (derived from 969)
"""

import numpy as np
import matplotlib.pyplot as plt
import os
import time

class TeslaConfigurationTest:
    """
    Test configurations derived from Tesla nodes for transformer/oscillator behavior.
    """
    
    def __init__(self, config1, config2, mode="transformer"):
        """Initialize with specific configuration."""
        self.config1 = config1
        self.config2 = config2
        self.total_protons = config1 + config2
        self.mode = mode  # "transformer" or "oscillator"
        
        # Test parameters
        self.steps = 50  # More steps to observe oscillations
        
        # Digital roots and configuration details
        self.dr1 = self._digital_root(self.config1)
        self.dr2 = self._digital_root(self.config2)
        self.total_dr = self._digital_root(self.total_protons)
        self.config1_digits = [int(d) for d in str(self.config1)]
        self.config2_digits = [int(d) for d in str(self.config2)]
        
        # Energy tracking
        self.primary_energy = 20.0  # Initial primary side energy
        self.secondary_energy = 5.0  # Initial secondary side energy
        self.coupling_factor = 0.0   # How well primary couples to secondary
        self.resonance_quality = 0.0 # Quality of resonant oscillation
        self.power_transfer = 0.0    # Power transfer efficiency
        
        # History tracking
        self.energy_history = []
        self.transfer_history = []
        self.oscillation_history = []
        
        print(f"Initialized {self.mode} test with configuration {config1}/{config2}")
        print(f"Total protons: {self.total_protons}, Digital root: {self.total_dr}")
        print(f"Config1 DR: {self.dr1}, Config2 DR: {self.dr2}")
        
        # Set up configuration-specific modifiers
        self._setup_configuration_modifiers()
    
    def _digital_root(self, n):
        """Calculate digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _setup_configuration_modifiers(self):
        """Set up modifiers based on specific configuration and test mode."""
        # Initialize base parameters
        self.coupling_coefficient = 0.0  # How efficiently energy transfers
        self.resonance_frequency = 0.0   # Base frequency of oscillation
        self.phase_shift = 0.0           # Phase shift between primary and secondary
        self.impedance_ratio = 1.0       # Step-up/down ratio for transformer
        self.damping_factor = 0.0        # Energy loss in oscillation
        self.symmetry_factor = 0.0       # Symmetry in energy transfer
        
        # Check presence of Tesla nodes (3,6,9)
        self.tesla_nodes_primary = sum(1 for d in self.config1_digits if d in [3, 6, 9])
        self.tesla_nodes_secondary = sum(1 for d in self.config2_digits if d in [3, 6, 9])
        self.total_tesla_nodes = self.tesla_nodes_primary + self.tesla_nodes_secondary
        
        # Check for special digit combinations
        has_3_6_9_sequence = False
        if '369' in str(self.config1) or '369' in str(self.config2):
            has_3_6_9_sequence = True
        
        has_9_6_3_sequence = False
        if '963' in str(self.config1) or '963' in str(self.config2):
            has_9_6_3_sequence = True
        
        # === 327/369 Configuration (derived from 696) ===
        if self.config1 == 327 and self.config2 == 369:
            # Characteristic: High current step-up transformer
            self.coupling_coefficient = 0.85  # Very strong coupling
            self.impedance_ratio = 3.69 / 3.27  # Step-up ratio
            self.resonance_frequency = 6.96   # Resonant at Tesla node frequencies
            self.phase_shift = 0.0             # Minimal phase shift
            self.damping_factor = 0.15         # Low energy loss
            self.symmetry_factor = 0.9         # High symmetry
        
        # === 369/600 Configuration (derived from 969) ===
        elif self.config1 == 369 and self.config2 == 600:
            # Characteristic: High frequency oscillator
            self.coupling_coefficient = 0.72  # Strong coupling
            self.impedance_ratio = 1.0        # Unity ratio (pure oscillator)
            self.resonance_frequency = 9.69   # Higher frequency
            self.phase_shift = np.pi/2        # 90-degree phase shift (oscillation)
            self.damping_factor = 0.05        # Very low loss
            self.symmetry_factor = 0.95       # Very high symmetry
        
        # === 963/33 Configuration (derived from 996) ===
        elif self.config1 == 963 and self.config2 == 33:
            # Characteristic: Amplifier configuration
            self.coupling_coefficient = 0.78  # Strong coupling
            self.impedance_ratio = 9.63 / 0.33  # Very high step-up ratio
            self.resonance_frequency = 9.96   # High frequency
            self.phase_shift = np.pi          # 180-degree phase shift (amplifier)
            self.damping_factor = 0.2         # Moderate loss
            self.symmetry_factor = 0.75       # Moderate symmetry
        
        # === 396/300 Configuration (derived from 696) ===
        elif self.config1 == 396 and self.config2 == 300:
            # Characteristic: Stable oscillator with feedback
            self.coupling_coefficient = 0.82  # Strong coupling
            self.impedance_ratio = 1.32       # Slight step-up
            self.resonance_frequency = 6.96   # Standard resonance
            self.phase_shift = 2*np.pi/3      # 120-degree phase shift
            self.damping_factor = 0.1         # Low loss
            self.symmetry_factor = 0.85       # High symmetry
        
        # Base configuration modifiers on Tesla nodes and digital roots
        else:
            # Default calculations based on configuration properties
            self.coupling_coefficient = 0.4 + 0.1 * self.total_tesla_nodes
            
            # Higher impedance ratio with more Tesla nodes in secondary
            ratio_base = 1.0
            if self.tesla_nodes_secondary > 0 and self.tesla_nodes_primary > 0:
                ratio_base = self.tesla_nodes_secondary / self.tesla_nodes_primary
            self.impedance_ratio = max(0.1, min(10.0, ratio_base))
            
            # Resonance based on total digital root
            self.resonance_frequency = self.total_dr
            
            # Phase shift based on difference in digital roots
            self.phase_shift = abs(self.dr1 - self.dr2) * np.pi / 9
            
            # Damping improves (decreases) with Tesla nodes
            self.damping_factor = 0.5 - 0.05 * self.total_tesla_nodes
            self.damping_factor = max(0.05, min(0.5, self.damping_factor))
            
            # Symmetry improves with matching digital roots
            dr_diff = abs(self.dr1 - self.dr2)
            self.symmetry_factor = 1.0 - 0.1 * dr_diff
            self.symmetry_factor = max(0.1, min(0.95, self.symmetry_factor))
        
        # Special case modifiers
        if has_3_6_9_sequence:
            self.coupling_coefficient += 0.2
            self.damping_factor -= 0.1
            
        if has_9_6_3_sequence:
            self.resonance_frequency *= 1.2
            self.phase_shift += np.pi/4
        
        # Ensure values are in reasonable ranges
        self.coupling_coefficient = max(0.1, min(0.95, self.coupling_coefficient))
        self.damping_factor = max(0.01, min(0.5, self.damping_factor))
        
        # Print configuration details
        print(f"\nConfiguration modifiers:")
        print(f"  Coupling coefficient: {self.coupling_coefficient:.2f}")
        print(f"  Impedance ratio: {self.impedance_ratio:.2f}")
        print(f"  Resonance frequency: {self.resonance_frequency:.2f}")
        print(f"  Phase shift: {self.phase_shift:.2f} radians")
        print(f"  Damping factor: {self.damping_factor:.2f}")
        print(f"  Symmetry factor: {self.symmetry_factor:.2f}")
        print(f"  Tesla nodes: {self.tesla_nodes_primary} (primary), {self.tesla_nodes_secondary} (secondary)")
    
    def run_test(self):
        """Run the transformer/oscillator test."""
        print(f"\nRunning {self.mode} test for {self.config1}/{self.config2}...")
        start_time = time.time()
        
        # Record initial state
        self.energy_history.append({
            'step': 0,
            'primary': self.primary_energy,
            'secondary': self.secondary_energy,
            'total': self.primary_energy + self.secondary_energy
        })
        
        # Main simulation loop
        for step in range(1, self.steps + 1):
            if step % 10 == 0:
                print(f"Step {step}/{self.steps}")
            
            # Process step based on mode
            if self.mode == "transformer":
                self._simulate_transformer_step(step)
            else:  # oscillator
                self._simulate_oscillator_step(step)
            
            # Record energy history
            self.energy_history.append({
                'step': step,
                'primary': self.primary_energy,
                'secondary': self.secondary_energy,
                'total': self.primary_energy + self.secondary_energy
            })
        
        # Calculate final metrics
        elapsed = time.time() - start_time
        avg_power_transfer = np.mean([t['power_transfer'] for t in self.transfer_history]) if self.transfer_history else 0
        
        # Generate reports and visualizations
        if self.mode == "transformer":
            efficiency = avg_power_transfer * 100
            print(f"\nTransformer test results:")
            print(f"  Average power transfer efficiency: {efficiency:.2f}%")
            print(f"  Impedance ratio (step-up/down): {self.impedance_ratio:.2f}")
            print(f"  Coupling coefficient: {self.coupling_coefficient:.2f}")
            
            result_metrics = {
                'efficiency': efficiency,
                'impedance_ratio': self.impedance_ratio,
                'coupling': self.coupling_coefficient
            }
            
        else:  # oscillator
            frequency = self.resonance_frequency
            stability = 100 * (1 - self.damping_factor)
            print(f"\nOscillator test results:")
            print(f"  Resonance frequency: {frequency:.2f}")
            print(f"  Oscillation stability: {stability:.2f}%")
            print(f"  Phase shift: {self.phase_shift:.2f} radians")
            
            result_metrics = {
                'frequency': frequency,
                'stability': stability,
                'phase_shift': self.phase_shift
            }
        
        # Generate plots
        self._generate_plots()
        
        return result_metrics
    
    def _simulate_transformer_step(self, step):
        """Simulate one step of transformer operation."""
        # Primary circuit energy - apply periodic input if needed
        if step % 5 == 0:
            # Periodically boost primary circuit energy
            self.primary_energy += 5.0
        
        # Calculate energy transfer based on coupling
        transfer_energy = self.primary_energy * self.coupling_coefficient
        
        # Apply impedance ratio - converts to different voltage/current in secondary
        converted_energy = transfer_energy * self.impedance_ratio
        
        # Account for losses
        efficiency = max(0.5, 1.0 - self.damping_factor)
        output_energy = converted_energy * efficiency
        
        # Update energies
        self.primary_energy -= transfer_energy
        self.secondary_energy += output_energy
        
        # Apply self-discharge to both sides
        self.primary_energy *= (1.0 - 0.02)
        self.secondary_energy *= (1.0 - 0.02)
        
        # Ensure non-negative energy
        self.primary_energy = max(0, self.primary_energy)
        self.secondary_energy = max(0, self.secondary_energy)
        
        # Calculate metrics
        power_transfer = output_energy / transfer_energy if transfer_energy > 0 else 0
        
        # Record transfer metrics
        self.transfer_history.append({
            'step': step,
            'input': transfer_energy,
            'output': output_energy,
            'power_transfer': power_transfer
        })
    
    def _simulate_oscillator_step(self, step):
        """Simulate one step of oscillator operation."""
        # Time-varying components
        t = step / self.resonance_frequency
        
        # Calculate oscillating components with phase shift
        primary_oscillation = np.cos(t)
        secondary_oscillation = np.cos(t + self.phase_shift)
        
        # Apply oscillation effects with damping
        damping = np.exp(-self.damping_factor * t)
        
        # Initial energy from which oscillation occurs
        total_energy = self.primary_energy + self.secondary_energy
        
        # Energy oscillates between primary and secondary
        energy_ratio = (1 + self.symmetry_factor * primary_oscillation) / 2
        
        # Recalculate energies with damping
        new_total = total_energy * damping
        
        # Redistribute energy based on oscillation
        self.primary_energy = new_total * energy_ratio
        self.secondary_energy = new_total * (1 - energy_ratio)
        
        # Add a small energy input to counteract damping
        if step % 10 == 0:
            input_energy = total_energy * self.damping_factor * 2  # Compensate for losses
            self.primary_energy += input_energy
        
        # Record oscillation metrics
        self.oscillation_history.append({
            'step': step,
            'primary_phase': primary_oscillation,
            'secondary_phase': secondary_oscillation,
            'total_energy': new_total,
            'damping': damping
        })
    
    def _generate_plots(self):
        """Generate visualization plots for transformer/oscillator behavior."""
        try:
            # Create results directory
            results_dir = f"results/config_{self.config1}_{self.config2}_{self.mode}"
            if not os.path.exists(results_dir):
                os.makedirs(results_dir)
            
            # Energy history plot
            plt.figure(figsize=(12, 6))
            
            steps = [e['step'] for e in self.energy_history]
            primary = [e['primary'] for e in self.energy_history]
            secondary = [e['secondary'] for e in self.energy_history]
            total = [e['total'] for e in self.energy_history]
            
            plt.plot(steps, primary, 'b-', label='Primary Energy')
            plt.plot(steps, secondary, 'r-', label='Secondary Energy')
            plt.plot(steps, total, 'k--', label='Total Energy')
            
            plt.xlabel('Simulation Step')
            plt.ylabel('Energy')
            plt.title(f'{self.mode.capitalize()} Energy Dynamics - {self.config1}/{self.config2}')
            plt.grid(True)
            plt.legend()
            
            # Add configuration details text box
            text_box = (
                f"Configuration: {self.config1}/{self.config2}\n"
                f"Total protons: {self.total_protons}\n"
                f"Digital roots: {self.dr1}/{self.dr2}\n"
                f"Tesla nodes: {self.tesla_nodes_primary}/{self.tesla_nodes_secondary}"
            )
            
            plt.figtext(0.02, 0.02, text_box, fontsize=9, 
                       bbox=dict(facecolor='white', alpha=0.7))
            
            if self.mode == "transformer":
                # Add transformer-specific metrics
                metrics_text = (
                    f"Coupling: {self.coupling_coefficient:.2f}\n"
                    f"Impedance ratio: {self.impedance_ratio:.2f}\n"
                    f"Efficiency: {100 * self.coupling_coefficient * (1 - self.damping_factor):.1f}%"
                )
            else:
                # Add oscillator-specific metrics
                metrics_text = (
                    f"Resonance: {self.resonance_frequency:.2f}\n"
                    f"Phase shift: {self.phase_shift:.2f} rad\n"
                    f"Stability: {100 * (1 - self.damping_factor):.1f}%"
                )
            
            plt.figtext(0.85, 0.85, metrics_text, fontsize=9,
                       bbox=dict(facecolor='white', alpha=0.7))
            
            plt.tight_layout()
            plt.savefig(f"{results_dir}/energy_dynamics.png")
            print(f"Energy dynamics plot saved as '{results_dir}/energy_dynamics.png'")
            
            # Mode-specific plots
            if self.mode == "transformer":
                # Power transfer efficiency plot
                if self.transfer_history:
                    plt.figure(figsize=(12, 6))
                    
                    transfer_steps = [t['step'] for t in self.transfer_history]
                    efficiency = [100 * t['power_transfer'] for t in self.transfer_history]
                    
                    plt.plot(transfer_steps, efficiency, 'g-')
                    plt.xlabel('Simulation Step')
                    plt.ylabel('Power Transfer Efficiency (%)')
                    plt.title(f'Transformer Efficiency - {self.config1}/{self.config2}')
                    plt.grid(True)
                    plt.ylim(0, 110)
                    
                    plt.savefig(f"{results_dir}/transfer_efficiency.png")
                    print(f"Transfer efficiency plot saved as '{results_dir}/transfer_efficiency.png'")
            
            else:  # oscillator
                # Phase plot
                if self.oscillation_history:
                    plt.figure(figsize=(12, 6))
                    
                    osc_steps = [o['step'] for o in self.oscillation_history]
                    primary_phase = [o['primary_phase'] for o in self.oscillation_history]
                    secondary_phase = [o['secondary_phase'] for o in self.oscillation_history]
                    energy_envelope = [o['damping'] * max(primary) for o in self.oscillation_history]
                    
                    plt.plot(osc_steps, primary_phase, 'b-', label='Primary Phase')
                    plt.plot(osc_steps, secondary_phase, 'r-', label='Secondary Phase')
                    plt.plot(osc_steps, energy_envelope, 'k--', label='Energy Envelope')
                    
                    plt.xlabel('Simulation Step')
                    plt.ylabel('Normalized Amplitude')
                    plt.title(f'Oscillator Phase Dynamics - {self.config1}/{self.config2}')
                    plt.grid(True)
                    plt.legend()
                    
                    plt.savefig(f"{results_dir}/phase_dynamics.png")
                    print(f"Phase dynamics plot saved as '{results_dir}/phase_dynamics.png'")
            
        except Exception as e:
            print(f"Error generating plots: {e}")

def run_configuration_tests():
    """Run tests on multiple Tesla-derived configurations."""
    print("==== Tesla Configuration Test ====")
    
    # Create results directory
    if not os.path.exists("results"):
        os.makedirs("results")
    
    # Test configurations
    configurations = [
        # Format: (config1, config2, mode)
        (327, 369, "transformer"),  # Derived from 696
        (369, 600, "oscillator"),   # Derived from 969
        (963, 33, "transformer"),   # Derived from 996
        (396, 300, "oscillator")    # Alternative 696 derivation
    ]
    
    results = {}
    
    # Run each test
    for config1, config2, mode in configurations:
        print(f"\n[Testing {config1}/{config2} as {mode}]")
        test = TeslaConfigurationTest(config1, config2, mode)
        metrics = test.run_test()
        
        # Store results
        config_key = f"{config1}/{config2}"
        results[config_key] = {
            'mode': mode,
            'metrics': metrics
        }
    
    # Generate comparative visualization
    generate_comparison_plot(results)
    
    return results

def generate_comparison_plot(results):
    """Generate comparative visualization of configuration performance."""
    try:
        # Separate transformer and oscillator configurations
        transformer_configs = {k: v for k, v in results.items() if v['mode'] == 'transformer'}
        oscillator_configs = {k: v for k, v in results.items() if v['mode'] == 'oscillator'}
        
        # Create plots
        plt.figure(figsize=(14, 10))
        plt.suptitle('Tesla Node Configuration Performance Comparison', fontsize=16)
        
        # Transformer comparison
        if transformer_configs:
            plt.subplot(2, 1, 1)
            
            # Extract metrics for comparison
            configs = list(transformer_configs.keys())
            efficiencies = [transformer_configs[c]['metrics']['efficiency'] for c in configs]
            impedances = [transformer_configs[c]['metrics']['impedance_ratio'] for c in configs]
            couplings = [transformer_configs[c]['metrics']['coupling'] for c in configs]
            
            # Create positions for grouped bars
            x = np.arange(len(configs))
            width = 0.25
            
            # Plot bars
            plt.bar(x - width, efficiencies, width, label='Efficiency (%)')
            plt.bar(x, impedances, width, label='Impedance Ratio')
            plt.bar(x + width, couplings, width, label='Coupling')
            
            plt.xlabel('Configuration')
            plt.ylabel('Value')
            plt.title('Transformer Configurations')
            plt.xticks(x, configs)
            plt.legend()
            plt.grid(True, alpha=0.3)
            
            # Add value labels
            for i, v in enumerate(efficiencies):
                plt.text(i - width, v + 1, f"{v:.1f}", ha='center')
            
            for i, v in enumerate(impedances):
                plt.text(i, v + 0.1, f"{v:.1f}", ha='center')
            
            for i, v in enumerate(couplings):
                plt.text(i + width, v + 0.1, f"{v:.2f}", ha='center')
        
        # Oscillator comparison
        if oscillator_configs:
            plt.subplot(2, 1, 2)
            
            # Extract metrics for comparison
            configs = list(oscillator_configs.keys())
            frequencies = [oscillator_configs[c]['metrics']['frequency'] for c in configs]
            stabilities = [oscillator_configs[c]['metrics']['stability'] for c in configs]
            phase_shifts = [oscillator_configs[c]['metrics']['phase_shift'] * 180 / np.pi for c in configs]  # Convert to degrees
            
            # Create positions for grouped bars
            x = np.arange(len(configs))
            width = 0.25
            
            # Plot bars
            plt.bar(x - width, frequencies, width, label='Resonance Frequency')
            plt.bar(x, stabilities, width, label='Stability (%)')
            plt.bar(x + width, phase_shifts, width, label='Phase Shift (deg)')
            
            plt.xlabel('Configuration')
            plt.ylabel('Value')
            plt.title('Oscillator Configurations')
            plt.xticks(x, configs)
            plt.legend()
            plt.grid(True, alpha=0.3)
            
            # Add value labels
            for i, v in enumerate(frequencies):
                plt.text(i - width, v + 0.2, f"{v:.1f}", ha='center')
            
            for i, v in enumerate(stabilities):
                plt.text(i, v + 1, f"{v:.1f}", ha='center')
            
            for i, v in enumerate(phase_shifts):
                plt.text(i + width, v + 5, f"{v:.1f}°", ha='center')
        
        plt.tight_layout(rect=[0, 0, 1, 0.95])
        plt.savefig("results/tesla_configuration_comparison.png")
        print("Comparative plot saved as 'results/tesla_configuration_comparison.png'")
    
    except Exception as e:
        print(f"Error generating comparison plot: {e}")

if __name__ == "__main__":
    run_configuration_tests()