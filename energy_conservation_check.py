"""
Energy Conservation Check for 518/118 Coupled System

This script specifically checks for energy conservation anomalies and
potential undetected tunneling events in the 518/118 coupled system simulation.
"""

import numpy as np
import time

class ConservationAnalyzer:
    """
    Analyzer that focuses on energy conservation and tunneling detection.
    """
    
    def __init__(self, config1=518, config2=118):
        """Initialize the analyzer."""
        self.config1 = config1
        self.config2 = config2
        
        # Digital roots
        self.dr1 = self._digital_root(config1)
        self.dr2 = self._digital_root(config2)
        
        # Use small grid for faster analysis
        self.grid_size = 15
        
        # Short simulation time
        self.time_steps = 15
        
        # Initialize fields
        self.field1 = np.zeros((self.grid_size, self.grid_size))
        self.field2 = np.zeros((self.grid_size, self.grid_size))
        
        # Energy conservation tracking
        self.total_energy_history = []
        self.system1_energy_history = []
        self.system2_energy_history = []
        
        # Anomaly tracking
        self.energy_anomalies = []
        
        print(f"Initialized conservation analyzer:")
        print(f"System 1: {config1} elements (DR={self.dr1})")
        print(f"System 2: {config2} elements (DR={self.dr2})")
        print(f"Using {self.grid_size}x{self.grid_size} grid and {self.time_steps} time steps")
    
    def _digital_root(self, n):
        """Calculate digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _initialize_fields(self):
        """Initialize fields with simple pattern."""
        # System 1 (518) - DR=5 dominant
        self.field1.fill(0)
        
        # System 2 (118) - DR=1 dominant
        self.field2.fill(0)
        
        # Add elements in simple pattern
        center = self.grid_size // 2
        
        for i in range(2, self.grid_size-2):
            for j in range(2, self.grid_size-2):
                if (i + j) % 3 == 0:
                    self.field1[i, j] = 5  # DR=5 in system 1
                    self.field2[i, j] = 1  # DR=1 in system 2
                elif (i * j) % 5 == 0:
                    self.field1[i, j] = 1  # DR=1 in system 1
                    self.field2[i, j] = 5  # DR=5 in system 2
                elif (i + j) % 4 == 0:
                    self.field1[i, j] = 3  # Tesla node
                    self.field2[i, j] = 6  # Tesla node
    
    def _initialize_energy(self):
        """Initialize energy values."""
        energy1 = np.zeros_like(self.field1, dtype=float)
        energy2 = np.zeros_like(self.field2, dtype=float)
        
        # Set initial energy based on digital roots
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if self.field1[i, j] > 0:
                    energy1[i, j] = self.field1[i, j] / 9.0
                
                if self.field2[i, j] > 0:
                    energy2[i, j] = self.field2[i, j] / 9.0
        
        return energy1, energy2
    
    def analyze(self):
        """Run the energy conservation analysis."""
        print(f"\nRunning energy conservation analysis for {self.time_steps} steps...")
        start_time = time.time()
        
        # Setup
        self._initialize_fields()
        energy1, energy2 = self._initialize_energy()
        
        # Initial total energy
        initial_energy1 = np.sum(energy1)
        initial_energy2 = np.sum(energy2)
        initial_total = initial_energy1 + initial_energy2
        
        # Record initial energy
        self.total_energy_history.append(initial_total)
        self.system1_energy_history.append(initial_energy1)
        self.system2_energy_history.append(initial_energy2)
        
        print(f"Initial energy: System 1 = {initial_energy1:.4f}, System 2 = {initial_energy2:.4f}, Total = {initial_total:.4f}")
        
        # Main analysis loop
        for t in range(1, self.time_steps + 1):
            print(f"Step {t}/{self.time_steps}")
            
            # Store pre-step energy for detailed analysis
            pre_step_energy1 = np.copy(energy1)
            pre_step_energy2 = np.copy(energy2)
            pre_step_total1 = np.sum(pre_step_energy1)
            pre_step_total2 = np.sum(pre_step_energy2)
            
            # 1. Energy propagation
            energy1 = self._propagate_energy(energy1, self.field1)
            energy2 = self._propagate_energy(energy2, self.field2)
            
            # Check conservation after propagation
            post_prop_total1 = np.sum(energy1)
            post_prop_total2 = np.sum(energy2)
            prop_diff1 = post_prop_total1 - pre_step_total1
            prop_diff2 = post_prop_total2 - pre_step_total2
            
            if abs(prop_diff1) > 0.001 or abs(prop_diff2) > 0.001:
                print(f"  Propagation energy change: System 1 = {prop_diff1:+.4f}, System 2 = {prop_diff2:+.4f}")
                self.energy_anomalies.append({
                    'step': t,
                    'stage': 'propagation',
                    'system1_diff': prop_diff1,
                    'system2_diff': prop_diff2,
                    'total_diff': prop_diff1 + prop_diff2
                })
            
            # 2. Quantum tunneling
            pre_tunnel_total1 = np.sum(energy1)
            pre_tunnel_total2 = np.sum(energy2)
            
            energy1, energy2, tunneling_metrics = self._process_tunneling(energy1, energy2)
            
            # Check conservation after tunneling
            post_tunnel_total1 = np.sum(energy1)
            post_tunnel_total2 = np.sum(energy2)
            tunnel_diff1 = post_tunnel_total1 - pre_tunnel_total1
            tunnel_diff2 = post_tunnel_total2 - pre_tunnel_total2
            tunnel_total_diff = (post_tunnel_total1 + post_tunnel_total2) - (pre_tunnel_total1 + pre_tunnel_total2)
            
            if abs(tunnel_total_diff) > 0.001:
                # Energy was lost or gained during tunneling (should be conserved)
                print(f"  Tunneling energy anomaly: {tunnel_total_diff:+.4f} units lost/gained")
                print(f"  System 1: {tunnel_diff1:+.4f}, System 2: {tunnel_diff2:+.4f}")
                self.energy_anomalies.append({
                    'step': t,
                    'stage': 'tunneling',
                    'system1_diff': tunnel_diff1,
                    'system2_diff': tunnel_diff2,
                    'total_diff': tunnel_total_diff,
                    'tunneling_count': tunneling_metrics['count'],
                    'max_transfer': tunneling_metrics['max_transfer']
                })
                
                # Look for patterns in anomalies
                self._analyze_anomaly_locations(energy1, energy2, pre_step_energy1, pre_step_energy2)
            
            # Record energy after this step
            step_energy1 = np.sum(energy1)
            step_energy2 = np.sum(energy2)
            step_total = step_energy1 + step_energy2
            
            self.total_energy_history.append(step_total)
            self.system1_energy_history.append(step_energy1)
            self.system2_energy_history.append(step_energy2)
        
        # Final energy
        final_energy1 = np.sum(energy1)
        final_energy2 = np.sum(energy2)
        final_total = final_energy1 + final_energy2
        
        # Overall conservation analysis
        energy_change = final_total - initial_total
        energy_change_pct = (energy_change / initial_total) * 100 if initial_total > 0 else 0
        
        elapsed = time.time() - start_time
        print(f"\nAnalysis completed in {elapsed:.2f} seconds")
        print(f"Final energy: System 1 = {final_energy1:.4f}, System 2 = {final_energy2:.4f}, Total = {final_total:.4f}")
        print(f"Energy change: {energy_change:+.4f} units ({energy_change_pct:+.2f}%)")
        
        # Report anomalies
        if self.energy_anomalies:
            print(f"\nDetected {len(self.energy_anomalies)} energy conservation anomalies")
            
            # Group by stage
            prop_anomalies = [a for a in self.energy_anomalies if a['stage'] == 'propagation']
            tunnel_anomalies = [a for a in self.energy_anomalies if a['stage'] == 'tunneling']
            
            print(f"- {len(prop_anomalies)} during energy propagation")
            print(f"- {len(tunnel_anomalies)} during quantum tunneling")
            
            # Calculate total energy loss/gain
            total_prop_diff = sum(a['total_diff'] for a in prop_anomalies)
            total_tunnel_diff = sum(a['total_diff'] for a in tunnel_anomalies)
            
            print(f"Total energy anomaly: {total_prop_diff + total_tunnel_diff:+.4f} units")
            print(f"- Propagation: {total_prop_diff:+.4f}")
            print(f"- Tunneling: {total_tunnel_diff:+.4f}")
            
            # Check if these anomalies correspond to potential undetected tunneling
            self._check_for_undetected_tunneling()
        else:
            print("\nNo energy conservation anomalies detected")
        
        return {
            'initial_energy': initial_total,
            'final_energy': final_total,
            'energy_change': energy_change,
            'energy_change_pct': energy_change_pct,
            'anomaly_count': len(self.energy_anomalies)
        }
    
    def _propagate_energy(self, energy, field):
        """Propagate energy within a field."""
        new_energy = np.zeros_like(energy)
        
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Average of neighbors
                neighbors = [
                    energy[i-1, j], energy[i+1, j],
                    energy[i, j-1], energy[i, j+1]
                ]
                avg = sum(neighbors) / 4.0
                
                # Field-specific propagation
                if field[i, j] == 0:
                    new_energy[i, j] = avg
                elif field[i, j] == 1:
                    new_energy[i, j] = 0.7 * energy[i, j] + 0.3 * avg
                elif field[i, j] == 5:
                    new_energy[i, j] = 0.6 * energy[i, j] + 0.4 * avg
                elif field[i, j] in [3, 6, 9]:
                    new_energy[i, j] = 0.5 * energy[i, j] + 0.5 * avg
                else:
                    new_energy[i, j] = 0.6 * energy[i, j] + 0.4 * avg
        
        return new_energy
    
    def _process_tunneling(self, energy1, energy2):
        """Process quantum tunneling between systems with detailed metrics."""
        max_transfer = 0
        tunneling_count = 0
        
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Only process for non-empty cells
                if self.field1[i, j] > 0 and self.field2[i, j] > 0:
                    # Energy gradient
                    diff = energy1[i, j] - energy2[i, j]
                    
                    # Tunneling strength
                    if self.field1[i, j] == 1 and self.field2[i, j] == 1:
                        strength = 0.3
                    elif self.field1[i, j] == 5 and self.field2[i, j] == 5:
                        strength = 0.25
                    else:
                        strength = 0.2
                    
                    # Calculate energy transfer
                    transfer = diff * strength
                    
                    # Track maximum transfer
                    if abs(transfer) > abs(max_transfer):
                        max_transfer = transfer
                    
                    # Apply transfer if significant
                    if abs(transfer) > 0.001:
                        energy1[i, j] -= transfer
                        energy2[i, j] += transfer
                        tunneling_count += 1
        
        return energy1, energy2, {
            'count': tunneling_count,
            'max_transfer': max_transfer
        }
    
    def _analyze_anomaly_locations(self, energy1, energy2, prev_energy1, prev_energy2):
        """Analyze where energy anomalies are occurring."""
        # Calculate energy changes at each location
        diff1 = energy1 - prev_energy1
        diff2 = energy2 - prev_energy2
        
        # Find locations with significant changes
        threshold = 0.05
        significant_locs1 = np.where(np.abs(diff1) > threshold)
        significant_locs2 = np.where(np.abs(diff2) > threshold)
        
        # Get field values at these locations
        if len(significant_locs1[0]) > 0:
            print("  Significant energy changes in System 1 at:")
            for i, j in zip(significant_locs1[0], significant_locs1[1]):
                field_val = self.field1[i, j]
                print(f"    ({i},{j}) : DR={field_val}, change={diff1[i,j]:+.4f}")
        
        if len(significant_locs2[0]) > 0:
            print("  Significant energy changes in System 2 at:")
            for i, j in zip(significant_locs2[0], significant_locs2[1]):
                field_val = self.field2[i, j]
                print(f"    ({i},{j}) : DR={field_val}, change={diff2[i,j]:+.4f}")
    
    def _check_for_undetected_tunneling(self):
        """Check if energy anomalies match patterns of undetected tunneling."""
        # Look for reciprocal patterns - energy loss in one system
        # matched by energy gain in the other
        tunnel_anomalies = [a for a in self.energy_anomalies if a['stage'] == 'tunneling']
        
        potential_tunneling = 0
        for anomaly in tunnel_anomalies:
            # If one system loses energy and the other gains a similar amount
            if (anomaly['system1_diff'] < -0.01 and anomaly['system2_diff'] > 0.01) or \
               (anomaly['system1_diff'] > 0.01 and anomaly['system2_diff'] < -0.01):
                # Calculate how close the magnitudes are
                ratio = min(abs(anomaly['system1_diff']), abs(anomaly['system2_diff'])) / \
                        max(abs(anomaly['system1_diff']), abs(anomaly['system2_diff']))
                
                # If at least 80% of the energy transferred between systems
                if ratio > 0.8:
                    potential_tunneling += 1
        
        if potential_tunneling > 0:
            print(f"\nDetected {potential_tunneling} potential undetected tunneling events")
            print("These represent energy transfers between systems that weren't")
            print("properly accounted for in the teleportation detection logic")
        
        # Check for non-localized energy loss
        total_diff = sum(a['total_diff'] for a in self.energy_anomalies)
        if abs(total_diff) > 0.1:
            print(f"\nTotal unexplained energy change: {total_diff:+.4f}")
            print("This may indicate dimensional tunneling to an unmodeled")
            print("third system or 'phase space tunneling' where energy temporarily")
            print("exists outside the observable simulation domain")

def main():
    """Run the energy conservation analysis."""
    print("==== Energy Conservation Analysis for 518/118 Coupled System ====")
    
    # Create analyzer
    analyzer = ConservationAnalyzer(config1=518, config2=118)
    
    # Run analysis
    results = analyzer.analyze()
    
    # Print summary
    print("\nSUMMARY:")
    print(f"Overall energy change: {results['energy_change']:+.4f} units ({results['energy_change_pct']:+.2f}%)")
    print(f"Detected anomalies: {results['anomaly_count']}")
    
    # Conclusion
    if results['anomaly_count'] > 0:
        print("\nCONCLUSION:")
        print("The analysis detected energy conservation anomalies that may indicate")
        print("undetected tunneling or dimensional teleportation events. The current")
        print("simulation algorithms may not be correctly capturing all quantum tunneling")
        print("phenomena occurring in the 518/118 coupled system. Recommend refining")
        print("the teleportation detection parameters to account for these events.")
    else:
        print("\nCONCLUSION:")
        print("No significant energy conservation anomalies detected. The simulation")
        print("appears to be correctly modeling energy transfer between the coupled systems.")

if __name__ == "__main__":
    main()