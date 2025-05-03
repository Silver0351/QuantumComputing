"""
Simple Configuration Test Script

This script performs a basic simulation to compare the 775/776 and 999/999
proton configurations, focusing on their different behaviors without
complex visualizations.
"""

import numpy as np
import math

class ConfigurationTester:
    """Simple tester for comparing proton configurations."""
    
    def __init__(self, config1, config2, description=None):
        """Initialize with specific configuration."""
        self.config1 = config1
        self.config2 = config2
        self.total_protons = config1 + config2
        self.description = description or f"{config1}/{config2} Configuration"
        
        # Digital root calculations
        self.dr1 = self._digital_root(self.config1)
        self.dr2 = self._digital_root(self.config2)
        self.total_dr = self._digital_root(self.total_protons)
        
        # Special properties
        self.palindromic_total = str(self.total_protons) == str(self.total_protons)[::-1]
        self.config_difference = abs(self.config1 - self.config2)
        self.has_tesla_total = self._is_tesla_node(self.total_dr)
        self.has_dr_progression = (
            (self.dr1 == 1 and self.dr2 == 2 and self.total_dr == 3) or
            (self.dr2 == 1 and self.dr1 == 2 and self.total_dr == 3)
        )
        
        # Initialize metrics
        self.metrics = {
            "energy_amplification": 0.0,
            "tesla_resonance": 0.0,
            "quantum_flutter": 0.0,
            "transformation_ratio": 0.0,
            "routing_efficiency": 0.0,
            "signal_quality": 0.0
        }
        
        # History tracking
        self.energy_history = []
        self.transformation_history = []
        self.routing_history = []
        
        print(f"Initialized {self.description}")
        print(f"Total protons: {self.total_protons}, Digital root: {self.total_dr}")
        print(f"Config1 DR: {self.dr1}, Config2 DR: {self.dr2}")
        
        # Calculate base properties
        self._calculate_base_properties()
    
    def _digital_root(self, n):
        """Calculate digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _is_tesla_node(self, n):
        """Check if a number is a Tesla node (3, 6, or 9)."""
        return self._digital_root(n) in [3, 6, 9]
    
    def _calculate_base_properties(self):
        """Calculate base properties from configuration."""
        # Tesla alignment score
        tesla_score = 0.0
        if self._is_tesla_node(self.total_dr):
            tesla_score += 0.5
        if self._is_tesla_node(self.dr1):
            tesla_score += 0.25
        if self._is_tesla_node(self.dr2):
            tesla_score += 0.25
        
        self.tesla_alignment = tesla_score
        
        # Symmetry factor
        self.symmetry_factor = min(self.config1, self.config2) / max(self.config1, self.config2)
        
        # Quantum flutter
        if self.config_difference <= 10:
            self.quantum_flutter = math.exp(-self.config_difference / 5) * 10
        else:
            self.quantum_flutter = math.exp(-self.config_difference / 50)
        
        # Transformation potential
        if self.has_dr_progression:
            self.transformation_potential = 0.9
        else:
            # Some transformation potential based on digital root difference
            dr_diff = abs(self.dr1 - self.dr2)
            self.transformation_potential = 0.3 + (dr_diff / 9) * 0.3
        
        # Routing potential
        self.routing_potential = (tesla_score * 0.6) + (self.symmetry_factor * 0.4)
        
        print(f"Base properties calculated:")
        print(f"- Tesla Alignment: {self.tesla_alignment:.2f}")
        print(f"- Symmetry Factor: {self.symmetry_factor:.4f}")
        print(f"- Quantum Flutter: {self.quantum_flutter:.4f}")
        print(f"- Transformation Potential: {self.transformation_potential:.4f}")
        print(f"- Routing Potential: {self.routing_potential:.4f}")
    
    def run_simulation(self, time_steps=50):
        """Run a simplified simulation."""
        print(f"\nRunning simulation for {self.description}...")
        
        # Initialize energy
        energy = 100.0
        self.energy_history.append(energy)
        
        # Run time steps
        for step in range(1, time_steps):
            # Energy evolution factors
            
            # 1. Tesla resonance boost
            tesla_boost = 0.0
            if step % 3 == 0:  # At Tesla node steps (3, 6, 9...)
                tesla_boost = 0.05 * self.tesla_alignment
            
            # 2. Quantum flutter effect
            flutter_effect = 0.0
            if self.quantum_flutter > 1.0:
                flutter_effect = 0.02 * np.sin(step * 0.5) * self.quantum_flutter
            
            # 3. Base growth/decay
            base_change = 0.01 * (1 + tesla_boost)
            
            # 4. Transformation effect (changes energy form)
            transformation = 0.0
            if step % 5 == 0:  # Transformation events
                transformation = 0.1 * self.transformation_potential
            
            # 5. Routing efficiency (preserves energy)
            routing = 0.0
            if step % 4 == 0:  # Routing events
                routing = 0.05 * self.routing_potential
            
            # Calculate new energy
            energy_change = (base_change + flutter_effect + routing - 0.03)
            energy = energy * (1 + energy_change)
            
            # Apply transformation effect
            if transformation > 0:
                energy *= (1 + transformation * 0.2)
            
            # Limit energy to reasonable values
            energy = max(0.0, min(energy, 1000.0))
            
            # Store history
            self.energy_history.append(energy)
            self.transformation_history.append(transformation)
            self.routing_history.append(routing)
            
            # Print progress
            if step % 10 == 0 or step == time_steps - 1:
                amplification = energy / self.energy_history[0]
                print(f"Step {step}/{time_steps} - Energy: {energy:.2f}, "
                      f"Amplification: {amplification:.2f}x")
        
        # Calculate final metrics
        self._calculate_metrics()
        
        # Print final metrics
        print(f"\nFinal metrics for {self.description}:")
        for key, value in self.metrics.items():
            print(f"- {key}: {value:.4f}")
        
        return self.metrics, {
            "energy_history": self.energy_history,
            "transformation_history": self.transformation_history,
            "routing_history": self.routing_history
        }
    
    def _calculate_metrics(self):
        """Calculate final metrics based on simulation results."""
        # Energy amplification
        if len(self.energy_history) > 0 and self.energy_history[0] > 0:
            self.metrics["energy_amplification"] = self.energy_history[-1] / self.energy_history[0]
        
        # Tesla resonance - calculated from energy at Tesla node steps
        tesla_steps = [i for i in range(len(self.energy_history)) if i % 3 == 0 and i > 0]
        non_tesla_steps = [i for i in range(len(self.energy_history)) if i % 3 != 0 and i > 0]
        
        if tesla_steps and non_tesla_steps:
            tesla_energies = [self.energy_history[i] for i in tesla_steps]
            non_tesla_energies = [self.energy_history[i] for i in non_tesla_steps]
            
            avg_tesla = sum(tesla_energies) / len(tesla_energies)
            avg_non_tesla = sum(non_tesla_energies) / len(non_tesla_energies)
            
            if avg_non_tesla > 0:
                self.metrics["tesla_resonance"] = avg_tesla / avg_non_tesla
            else:
                self.metrics["tesla_resonance"] = 1.0
        
        # Quantum flutter - measured by energy oscillation
        if len(self.energy_history) > 5:
            # Calculate standard deviation of energy changes
            energy_changes = np.diff(self.energy_history[-5:])
            if len(energy_changes) > 0:
                std_changes = np.std(energy_changes)
                mean_energy = np.mean(self.energy_history[-5:])
                
                if mean_energy > 0:
                    self.metrics["quantum_flutter"] = (std_changes / mean_energy) * 10
        
        # Transformation ratio - average transformation effect
        if self.transformation_history:
            self.metrics["transformation_ratio"] = sum(self.transformation_history) / len(self.transformation_history)
        
        # Routing efficiency - average routing effect
        if self.routing_history:
            self.metrics["routing_efficiency"] = sum(self.routing_history) / len(self.routing_history)
        
        # Signal quality - inverse of energy volatility (higher is better)
        if len(self.energy_history) > 10:
            # Calculate energy smoothness
            energy_changes = np.diff(self.energy_history[-10:])
            volatility = np.std(energy_changes) / (np.mean(self.energy_history[-10:]) + 1e-10)
            
            self.metrics["signal_quality"] = 1.0 - min(volatility, 1.0)

def compare_configurations():
    """Compare the 775/776 and 999/999 configurations."""
    print("==== Advanced Configuration Comparison ====")
    
    # Test 775/776 configuration
    config1 = ConfigurationTester(775, 776, "775/776 Configuration")
    metrics1, history1 = config1.run_simulation(50)
    
    print("\n" + "="*50 + "\n")
    
    # Test 999/999 configuration
    config2 = ConfigurationTester(999, 999, "999/999 Configuration")
    metrics2, history2 = config2.run_simulation(50)
    
    # Display comparison
    print("\n" + "="*50)
    print("CONFIGURATION COMPARISON")
    print("="*50)
    
    # Compare key metrics
    print("\nKey Metrics Comparison:")
    print(f"{'Metric':<25} {'775/776':<15} {'999/999':<15} {'Difference':<15}")
    print("-" * 70)
    
    for key in metrics1.keys():
        val1 = metrics1[key]
        val2 = metrics2[key]
        
        if val1 > 0:
            diff_pct = ((val2 / val1) - 1) * 100
            diff_str = f"{diff_pct:+.2f}%"
        else:
            diff_str = "N/A"
        
        metric_name = key.replace("_", " ").title()
        print(f"{metric_name:<25} {val1:<15.4f} {val2:<15.4f} {diff_str:<15}")
    
    # Display key findings
    print("\nKey Findings:")
    
    # Energy amplification
    if metrics1["energy_amplification"] > metrics2["energy_amplification"]:
        print(f"1. The 775/776 configuration shows {(metrics1['energy_amplification']/metrics2['energy_amplification']-1)*100:.1f}% higher energy amplification")
    else:
        print(f"1. The 999/999 configuration shows {(metrics2['energy_amplification']/metrics1['energy_amplification']-1)*100:.1f}% higher energy amplification")
    
    # Transformation vs routing
    if metrics1["transformation_ratio"] > metrics2["transformation_ratio"]:
        print(f"2. The 775/776 configuration excels at energy transformation ({metrics1['transformation_ratio']:.4f} vs {metrics2['transformation_ratio']:.4f})")
    else:
        print(f"2. The 999/999 configuration excels at energy transformation ({metrics2['transformation_ratio']:.4f} vs {metrics1['transformation_ratio']:.4f})")
    
    if metrics1["routing_efficiency"] > metrics2["routing_efficiency"]:
        print(f"3. The 775/776 configuration shows higher routing efficiency ({metrics1['routing_efficiency']:.4f} vs {metrics2['routing_efficiency']:.4f})")
    else:
        print(f"3. The 999/999 configuration shows higher routing efficiency ({metrics2['routing_efficiency']:.4f} vs {metrics1['routing_efficiency']:.4f})")
    
    # Signal quality
    if metrics1["signal_quality"] > metrics2["signal_quality"]:
        print(f"4. The 775/776 configuration produces higher quality signals ({metrics1['signal_quality']:.4f} vs {metrics2['signal_quality']:.4f})")
    else:
        print(f"4. The 999/999 configuration produces higher quality signals ({metrics2['signal_quality']:.4f} vs {metrics1['signal_quality']:.4f})")
    
    # Flutter effect
    if metrics1["quantum_flutter"] > metrics2["quantum_flutter"]:
        print(f"5. The 775/776 configuration shows stronger quantum flutter effects ({metrics1['quantum_flutter']:.4f} vs {metrics2['quantum_flutter']:.4f})")
    else:
        print(f"5. The 999/999 configuration shows stronger quantum flutter effects ({metrics2['quantum_flutter']:.4f} vs {metrics1['quantum_flutter']:.4f})")
    
    # Summarize specializations
    print("\nSpecialization Summary:")
    
    # Determine specialization based on transformation/routing ratio
    trans_routing_ratio1 = metrics1["transformation_ratio"] / metrics1["routing_efficiency"] if metrics1["routing_efficiency"] > 0 else float('inf')
    trans_routing_ratio2 = metrics2["transformation_ratio"] / metrics2["routing_efficiency"] if metrics2["routing_efficiency"] > 0 else float('inf')
    
    if trans_routing_ratio1 > trans_routing_ratio2:
        print("- The 775/776 configuration specializes in energy transformation/tunneling")
        print("- The 999/999 configuration specializes in energy routing/stability")
    else:
        print("- The 999/999 configuration specializes in energy transformation/tunneling")
        print("- The 775/776 configuration specializes in energy routing/stability")
    
    print("\nSimulation complete.")

if __name__ == "__main__":
    # Run the comparison
    compare_configurations()