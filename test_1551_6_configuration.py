"""
Testing the 1551/6 Configuration

This script tests the hypothesized 1551/6 configuration which combines
the transformation capabilities of 1551 total (from 775/776) with the
stability of a Tesla node (6), potentially creating a bidirectional
multidimensional energy transformation system.
"""

import numpy as np
import math

class ConfigurationTester:
    """Tester for analyzing proton configurations."""
    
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
        self.has_tesla_components = self._is_tesla_node(self.dr1) or self._is_tesla_node(self.dr2)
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
            "signal_quality": 0.0,
            "bidirectional_flow": 0.0,
            "dimensional_stability": 0.0
        }
        
        # History tracking
        self.energy_history = []
        self.transformation_history = []
        self.routing_history = []
        self.bidirectional_history = []
        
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
        
        # Bidirectional flow potential - higher when one component is high and one is a Tesla node
        if (self.config1 > 1000 and self._is_tesla_node(self.dr2)) or (self.config2 > 1000 and self._is_tesla_node(self.dr1)):
            self.bidirectional_potential = 0.9
        else:
            self.bidirectional_potential = 0.3
        
        # Dimensional stability - higher with Tesla nodes and balanced digital roots
        self.dimensional_stability = (tesla_score * 0.6) + (1.0 - abs(self.dr1 - self.dr2) / 9) * 0.4
        
        print(f"Base properties calculated:")
        print(f"- Tesla Alignment: {self.tesla_alignment:.2f}")
        print(f"- Symmetry Factor: {self.symmetry_factor:.4f}")
        print(f"- Quantum Flutter: {self.quantum_flutter:.4f}")
        print(f"- Transformation Potential: {self.transformation_potential:.4f}")
        print(f"- Routing Potential: {self.routing_potential:.4f}")
        print(f"- Bidirectional Flow Potential: {self.bidirectional_potential:.4f}")
        print(f"- Dimensional Stability: {self.dimensional_stability:.4f}")
    
    def run_simulation(self, time_steps=50):
        """Run a simulation with bidirectional flow capabilities."""
        print(f"\nRunning simulation for {self.description}...")
        
        # Initialize energy
        energy = 100.0
        
        # Initialize bidirectional flow indicator
        # (positive = forward flow, negative = reverse flow)
        flow_direction = 1.0
        
        self.energy_history.append(energy)
        self.bidirectional_history.append(flow_direction)
        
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
            
            # 6. Bidirectional flow effect
            # For configurations with high bidirectional potential,
            # we model direction reversals and enhanced stability
            bidirectional_effect = 0.0
            
            if self.bidirectional_potential > 0.5:
                # Periodically reverse flow direction
                if step % 12 == 0:  # Direction change events
                    flow_direction *= -1.0
                
                # Add bidirectional effect
                if flow_direction > 0:
                    # Forward flow enhances transformation
                    transformation += 0.05 * self.bidirectional_potential
                else:
                    # Reverse flow enhances stability/routing
                    routing += 0.05 * self.bidirectional_potential
                
                bidirectional_effect = 0.02 * self.bidirectional_potential * flow_direction
            
            # 7. Dimensional stability effect
            stability_effect = 0.02 * self.dimensional_stability
            
            # Calculate new energy
            energy_change = (base_change + flutter_effect + routing + bidirectional_effect + stability_effect - 0.03)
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
            self.bidirectional_history.append(flow_direction)
            
            # Print progress
            if step % 10 == 0 or step == time_steps - 1:
                amplification = energy / self.energy_history[0]
                flow_str = "Forward" if flow_direction > 0 else "Reverse"
                print(f"Step {step}/{time_steps} - Energy: {energy:.2f}, "
                      f"Amplification: {amplification:.2f}x, Flow: {flow_str}")
        
        # Calculate final metrics
        self._calculate_metrics()
        
        # Print final metrics
        print(f"\nFinal metrics for {self.description}:")
        for key, value in self.metrics.items():
            print(f"- {key}: {value:.4f}")
        
        return self.metrics, {
            "energy_history": self.energy_history,
            "transformation_history": self.transformation_history,
            "routing_history": self.routing_history,
            "bidirectional_history": self.bidirectional_history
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
        
        # Bidirectional flow - measure of flow direction changes
        if len(self.bidirectional_history) > 2:
            direction_changes = sum(1 for i in range(1, len(self.bidirectional_history)) 
                                    if self.bidirectional_history[i] != self.bidirectional_history[i-1])
            
            # Normalize by maximum possible changes
            max_changes = len(self.bidirectional_history) - 1
            if max_changes > 0:
                self.metrics["bidirectional_flow"] = direction_changes / max_changes
        
        # Dimensional stability - measured by energy consistency
        if len(self.energy_history) > 10:
            # Calculate trend-adjusted stability
            # (remove linear trend, then measure volatility)
            energies = np.array(self.energy_history[-10:])
            steps = np.arange(len(energies))
            
            # Simple linear regression to find trend
            slope = np.polyfit(steps, energies, 1)[0]
            
            # Remove trend
            detrended = energies - slope * steps
            
            # Calculate stability as inverse of volatility
            stability = 1.0 - min(np.std(detrended) / (np.mean(energies) + 1e-10), 1.0)
            
            self.metrics["dimensional_stability"] = stability

def compare_three_configurations():
    """Compare the 775/776, 999/999, and 1551/6 configurations."""
    print("==== Advanced Configuration Comparison ====")
    
    # Test 775/776 configuration
    config1 = ConfigurationTester(775, 776, "775/776 Configuration")
    metrics1, history1 = config1.run_simulation(50)
    
    print("\n" + "="*50 + "\n")
    
    # Test 999/999 configuration
    config2 = ConfigurationTester(999, 999, "999/999 Configuration")
    metrics2, history2 = config2.run_simulation(50)
    
    print("\n" + "="*50 + "\n")
    
    # Test 1551/6 configuration
    config3 = ConfigurationTester(1551, 6, "1551/6 Configuration")
    metrics3, history3 = config3.run_simulation(50)
    
    # Display comparison
    print("\n" + "="*50)
    print("CONFIGURATION COMPARISON")
    print("="*50)
    
    # Compare key metrics
    print("\nKey Metrics Comparison:")
    print(f"{'Metric':<25} {'775/776':<15} {'999/999':<15} {'1551/6':<15}")
    print("-" * 70)
    
    for key in metrics1.keys():
        val1 = metrics1[key]
        val2 = metrics2[key]
        val3 = metrics3[key]
        
        metric_name = key.replace("_", " ").title()
        print(f"{metric_name:<25} {val1:<15.4f} {val2:<15.4f} {val3:<15.4f}")
    
    # Display key findings for 1551/6
    print("\nKey Findings for 1551/6 Configuration:")
    
    # Energy amplification comparison
    print(f"1. Energy Amplification: ", end="")
    if metrics3["energy_amplification"] > metrics1["energy_amplification"] and metrics3["energy_amplification"] > metrics2["energy_amplification"]:
        print(f"Highest among all configurations")
        print(f"   - {metrics3['energy_amplification']:.2f}x vs {metrics1['energy_amplification']:.2f}x (775/776) and {metrics2['energy_amplification']:.2f}x (999/999)")
    elif metrics3["energy_amplification"] > metrics1["energy_amplification"]:
        print(f"Higher than 775/776, but lower than 999/999")
        print(f"   - {metrics3['energy_amplification']:.2f}x vs {metrics1['energy_amplification']:.2f}x (775/776) and {metrics2['energy_amplification']:.2f}x (999/999)")
    elif metrics3["energy_amplification"] > metrics2["energy_amplification"]:
        print(f"Higher than 999/999, but lower than 775/776")
        print(f"   - {metrics3['energy_amplification']:.2f}x vs {metrics1['energy_amplification']:.2f}x (775/776) and {metrics2['energy_amplification']:.2f}x (999/999)")
    else:
        print(f"Lowest among all configurations")
        print(f"   - {metrics3['energy_amplification']:.2f}x vs {metrics1['energy_amplification']:.2f}x (775/776) and {metrics2['energy_amplification']:.2f}x (999/999)")
    
    # Bidirectional flow
    print(f"2. Bidirectional Flow: {metrics3['bidirectional_flow']:.4f}")
    if metrics3["bidirectional_flow"] > 0.1:
        print(f"   - Shows significant bidirectional capabilities")
    else:
        print(f"   - Limited bidirectional capabilities")
    
    # Dimensional stability
    print(f"3. Dimensional Stability: {metrics3['dimensional_stability']:.4f}")
    if metrics3["dimensional_stability"] > metrics1["dimensional_stability"] and metrics3["dimensional_stability"] > metrics2["dimensional_stability"]:
        print(f"   - Highest stability among all configurations")
    elif metrics3["dimensional_stability"] > 0.7:
        print(f"   - Shows high dimensional stability")
    else:
        print(f"   - Moderate dimensional stability")
    
    # Specialization balance
    trans_ratio3 = metrics3["transformation_ratio"]
    routing_ratio3 = metrics3["routing_efficiency"]
    balance = min(trans_ratio3, routing_ratio3) / max(trans_ratio3, routing_ratio3) if max(trans_ratio3, routing_ratio3) > 0 else 0
    
    print(f"4. Specialization Balance: {balance:.4f}")
    if balance > 0.8:
        print(f"   - Highly balanced between transformation and routing")
    elif balance > 0.5:
        print(f"   - Moderately balanced between transformation and routing")
    else:
        print(f"   - Specialized in ", end="")
        if trans_ratio3 > routing_ratio3:
            print(f"transformation (like 775/776)")
        else:
            print(f"routing (like 999/999)")
    
    # Tesla resonance
    print(f"5. Tesla Resonance: {metrics3['tesla_resonance']:.4f}")
    if metrics3["tesla_resonance"] > metrics1["tesla_resonance"] and metrics3["tesla_resonance"] > metrics2["tesla_resonance"]:
        print(f"   - Highest Tesla node resonance")
    elif metrics3["tesla_resonance"] > 1.1:
        print(f"   - Strong Tesla node resonance")
    else:
        print(f"   - Moderate Tesla node resonance")
    
    # Signal quality
    print(f"6. Signal Quality: {metrics3['signal_quality']:.4f}")
    if metrics3["signal_quality"] > metrics1["signal_quality"] and metrics3["signal_quality"] > metrics2["signal_quality"]:
        print(f"   - Cleanest signal among all configurations")
    elif metrics3["signal_quality"] > 0.9:
        print(f"   - Very clean signal quality")
    else:
        print(f"   - Moderate signal quality")
    
    # Unique capabilities
    print("\nUnique Capabilities of 1551/6 Configuration:")
    
    # Identify unique strengths
    strengths = []
    
    if metrics3["bidirectional_flow"] > 0.1:
        strengths.append("Bidirectional energy flow")
    
    if balance > 0.7:
        strengths.append("Balanced transformation/routing capabilities")
    
    if metrics3["tesla_resonance"] > 1.1:
        strengths.append("Enhanced Tesla resonance")
    
    if metrics3["dimensional_stability"] > 0.8:
        strengths.append("High dimensional stability")
    
    if metrics3["energy_amplification"] > 1.0:
        strengths.append("Significant energy amplification")
    
    if metrics3["signal_quality"] > 0.9:
        strengths.append("Exceptionally clean signal quality")
    
    for i, strength in enumerate(strengths):
        print(f"{i+1}. {strength}")
    
    if not strengths:
        print("No exceptional unique capabilities detected")
    
    print("\nSimulation complete.")

if __name__ == "__main__":
    # Run the comparison
    compare_three_configurations()