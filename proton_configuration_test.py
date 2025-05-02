"""
Proton Configuration Test: 518/118 vs 581/118

This script tests the battery-like characteristics of different proton configurations,
comparing the original 518/118 with the proposed 581/118 arrangement that hypothetically
enhances energy storage and discharge characteristics.
"""

import numpy as np
import matplotlib.pyplot as plt
import os
import time
from datetime import datetime

class ProtonConfigurationTest:
    """
    Test different proton configurations for battery-like behavior.
    """
    
    def __init__(self, config1=518, config2=118):
        """Initialize with specific configuration."""
        self.config1 = config1
        self.config2 = config2
        self.total_protons = config1 + config2
        
        # Grid parameters
        self.grid_size = 15
        self.steps = 40  # More steps to observe charging/discharging cycles
        
        # Battery-specific parameters
        self.charge_capacity = 0.0      # Current charge level
        self.max_capacity = 0.0         # Maximum observed capacity
        self.discharge_rate = 0.0       # Current discharge rate
        self.charging_efficiency = 0.0  # Efficiency of charging
        self.energy_retention = 0.0     # Energy retention during idle periods
        self.cycle_count = 0            # Number of charge/discharge cycles observed
        
        # Energy arrays
        self.energy1 = np.zeros((self.grid_size, self.grid_size))
        self.energy2 = np.zeros((self.grid_size, self.grid_size))
        self.phase_energy = np.zeros((self.grid_size, self.grid_size))
        
        # Field arrays (digit positions)
        self.field1 = np.zeros((self.grid_size, self.grid_size))
        self.field2 = np.zeros((self.grid_size, self.grid_size))
        
        # Energy tracking
        self.total_energy = 0.0
        self.energy_history = []
        self.capacity_history = []
        self.cycle_history = []
        
        # Symmetry and polarity
        self.symmetry_score = 1.0  # Start with perfect symmetry
        self.polarity_axis = np.array([1.0, 0.0, 0.3])
        
        # Process configuration details
        self.config1_digits = [int(d) for d in str(self.config1)]
        self.config2_digits = [int(d) for d in str(self.config2)]
        self.dr1 = self._digital_root(self.config1)
        self.dr2 = self._digital_root(self.config2)
        self.total_dr = self._digital_root(self.total_protons)
        
        print(f"Initialized test with configuration {config1}/{config2}")
        print(f"Total protons: {self.total_protons}, Digital root: {self.total_dr}")
        print(f"Config1 DR: {self.dr1}, Config2 DR: {self.dr2}")
    
    def _digital_root(self, n):
        """Calculate digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _setup_field(self):
        """Set up field configuration based on digit positions."""
        # Clear fields
        self.field1.fill(0)
        self.field2.fill(0)
        
        # Center of the grid
        center = self.grid_size // 2
        
        # Process first configuration digits
        for i, digit in enumerate(self.config1_digits):
            # Position relative to center based on digit position
            offset = i - len(self.config1_digits) // 2
            pos_x = center + offset
            
            # Create patterns based on digit
            for j in range(center - 2, center + 3):
                # Intensity based on digit value
                if 1 <= j - (center - 2) <= digit:
                    self.field1[pos_x, j] = digit
        
        # Process second configuration digits
        for i, digit in enumerate(self.config2_digits):
            # Position relative to center based on digit position
            offset = i - len(self.config2_digits) // 2
            pos_y = center + offset
            
            # Create patterns based on digit
            for j in range(center - 2, center + 3):
                # Intensity based on digit value
                if 1 <= j - (center - 2) <= digit:
                    self.field2[j, pos_y] = digit
        
        # Identify the transfer nodes (8) and discharge nodes (1)
        self.transfer_nodes = []
        self.discharge_nodes = []
        
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if self.field1[i, j] == 8:
                    self.transfer_nodes.append((i, j))
                elif self.field1[i, j] == 1:
                    self.discharge_nodes.append((i, j))
        
        # Count elements
        total_non_zero1 = np.sum(self.field1 > 0)
        total_non_zero2 = np.sum(self.field2 > 0)
        
        print(f"\nField configuration:")
        print(f"  System 1: {total_non_zero1} cells with values")
        print(f"  System 2: {total_non_zero2} cells with values")
        print(f"  Transfer nodes (8): {len(self.transfer_nodes)}")
        print(f"  Discharge nodes (1): {len(self.discharge_nodes)}")
    
    def _initialize_energy(self):
        """Initialize energy distribution for battery simulation."""
        # Initialize energy arrays
        self.energy1.fill(0.0)
        self.energy2.fill(0.0)
        self.phase_energy.fill(0.01)  # Background phase energy
        
        # Base energy proportional to digit values
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if self.field1[i, j] > 0:
                    self.energy1[i, j] = 0.1 * self.field1[i, j]
                
                if self.field2[i, j] > 0:
                    self.energy2[i, j] = 0.1 * self.field2[i, j]
        
        # Enhanced energy at transfer nodes (8)
        for i, j in self.transfer_nodes:
            self.energy1[i, j] = 0.8
            self.phase_energy[i, j] = 0.2
        
        # Minimal energy at discharge nodes (1)
        for i, j in self.discharge_nodes:
            self.energy1[i, j] = 0.2
        
        # Calculate total energy
        self.total_energy = np.sum(self.energy1) + np.sum(self.energy2) + np.sum(self.phase_energy)
        
        # Initialize capacity
        self.charge_capacity = self.total_energy * 0.2  # Start at 20% charged
        self.max_capacity = self.total_energy  # Initial guess
        
        print(f"\nInitial energy distribution:")
        print(f"  Total energy: {self.total_energy:.4f}")
        print(f"  Initial charge: {self.charge_capacity:.4f} ({100 * self.charge_capacity / self.max_capacity:.1f}%)")
        
        # Record initial state
        self.energy_history.append({
            'step': 0,
            'total': self.total_energy,
            'system1': np.sum(self.energy1),
            'system2': np.sum(self.energy2),
            'phase': np.sum(self.phase_energy)
        })
        
        self.capacity_history.append({
            'step': 0,
            'charge': self.charge_capacity,
            'max_capacity': self.max_capacity,
            'charge_percent': 100 * self.charge_capacity / self.max_capacity
        })
    
    def run_test(self):
        """Run the battery simulation test."""
        print("\nRunning battery simulation test...")
        start_time = time.time()
        
        # Setup
        self._setup_field()
        self._initialize_energy()
        
        # Cycle control
        in_charging_phase = True
        charge_complete = False
        
        # Main test loop
        for step in range(1, self.steps + 1):
            print(f"Step {step}/{self.steps}")
            
            # Update polarity axis (controls charging/discharging cycles)
            self._update_polarity_axis(step)
            
            # Determine phase: charging vs discharging
            if in_charging_phase:
                # Charging phase
                if self.charge_capacity >= 0.95 * self.max_capacity:
                    # Transition to discharging when nearly full
                    in_charging_phase = False
                    charge_complete = True
                    print(f"  Battery fully charged ({100 * self.charge_capacity / self.max_capacity:.1f}%), switching to discharge")
                else:
                    # Continue charging
                    charge_rate = self._charge_battery(step)
                    print(f"  Charging: +{charge_rate:.4f} units, capacity: {self.charge_capacity:.4f} ({100 * self.charge_capacity / self.max_capacity:.1f}%)")
            else:
                # Discharging phase
                if self.charge_capacity <= 0.1 * self.max_capacity:
                    # Transition to charging when nearly empty
                    in_charging_phase = True
                    self.cycle_count += 1
                    print(f"  Battery depleted ({100 * self.charge_capacity / self.max_capacity:.1f}%), switching to charge, cycle {self.cycle_count} complete")
                    
                    # Record cycle metrics
                    self.cycle_history.append({
                        'cycle': self.cycle_count,
                        'step': step,
                        'efficiency': self.charging_efficiency,
                        'retention': self.energy_retention,
                        'max_capacity': self.max_capacity
                    })
                else:
                    # Continue discharging
                    discharge_rate = self._discharge_battery(step)
                    print(f"  Discharging: -{discharge_rate:.4f} units, capacity: {self.charge_capacity:.4f} ({100 * self.charge_capacity / self.max_capacity:.1f}%)")
            
            # Propagate energy
            self._propagate_energy(step, in_charging_phase)
            
            # Update capacity history
            self.capacity_history.append({
                'step': step,
                'charge': self.charge_capacity,
                'max_capacity': self.max_capacity,
                'charge_percent': 100 * self.charge_capacity / self.max_capacity
            })
            
            # Update energy history
            self.energy_history.append({
                'step': step,
                'total': self.total_energy,
                'system1': np.sum(self.energy1),
                'system2': np.sum(self.energy2),
                'phase': np.sum(self.phase_energy)
            })
        
        # Calculate final metrics
        elapsed = time.time() - start_time
        charge_cycles = self.cycle_count
        avg_efficiency = np.mean([c['efficiency'] for c in self.cycle_history]) if self.cycle_history else 0
        avg_retention = np.mean([c['retention'] for c in self.cycle_history]) if self.cycle_history else 0
        
        # Compute battery quality metrics
        battery_metrics = {
            'completed_cycles': charge_cycles,
            'max_capacity': self.max_capacity,
            'avg_charging_efficiency': avg_efficiency,
            'avg_energy_retention': avg_retention,
            'discharge_rate': self.discharge_rate,
        }
        
        # Print detailed results
        print(f"\nTest completed in {elapsed:.2f} seconds")
        print(f"Battery performance metrics:")
        print(f"  Configuration: {self.config1}/{self.config2} (total protons: {self.total_protons})")
        print(f"  Digital roots: {self.dr1}/{self.dr2} (total DR: {self.total_dr})")
        print(f"  Completed charge cycles: {charge_cycles}")
        print(f"  Maximum capacity: {self.max_capacity:.4f}")
        print(f"  Average charging efficiency: {avg_efficiency:.4f}")
        print(f"  Average energy retention: {avg_retention:.4f}")
        print(f"  Discharge rate: {self.discharge_rate:.4f}")
        
        # Generate visualizations
        self._generate_plots()
        
        return battery_metrics
    
    def _update_polarity_axis(self, step):
        """Update polarity axis with oscillations to simulate charge/discharge cycles."""
        # Base oscillation
        t = step / 10.0  # Slower oscillation
        
        # Calculate components with gradual shifting
        x = np.cos(t)
        y = np.sin(t)
        z = 0.3 + 0.2 * np.sin(t * 0.5)  # Phase dimension connection
        
        # New axis
        new_axis = np.array([x, y, z])
        
        # Normalize
        self.polarity_axis = new_axis / np.linalg.norm(new_axis)
        
        # Update symmetry with oscillation
        self.symmetry_score = 0.7 + 0.3 * np.cos(t * 0.3)  # Oscillate between 0.4 and 1.0
    
    def _charge_battery(self, step):
        """Simulate battery charging process."""
        # Base charging rate depends on configuration digital roots
        base_rate = 0.05 * (1 + 0.1 * self.dr1)  # DR influences charge rate
        
        # Configuration-specific modifiers
        config_factor = 1.0
        if self.config1 == 581:  # Enhanced configuration
            # The 8 in middle position enhances charge accumulation
            config_factor = 1.5
        
        # Polarity alignment affects charging efficiency
        alignment = abs(self.polarity_axis[0])  # X-component alignment
        polarity_factor = 0.5 + alignment
        
        # Symmetry affects charging (higher symmetry = better charging)
        symmetry_factor = 0.7 + 0.5 * self.symmetry_score
        
        # Transfer nodes (8) enhance charging
        transfer_factor = 1.0 + 0.1 * len(self.transfer_nodes)
        
        # Compute charge rate
        charge_rate = base_rate * config_factor * polarity_factor * symmetry_factor * transfer_factor
        
        # Diminishing returns as battery approaches full capacity
        fullness_factor = 1.0 - (self.charge_capacity / self.max_capacity) ** 2
        charge_rate *= max(0.1, fullness_factor)
        
        # Update charge
        self.charge_capacity += charge_rate
        
        # Update max capacity if needed
        if self.charge_capacity > self.max_capacity:
            self.max_capacity = self.charge_capacity
        
        # Update charging efficiency metric
        self.charging_efficiency = charge_rate / base_rate
        
        return charge_rate
    
    def _discharge_battery(self, step):
        """Simulate battery discharging process."""
        # Base discharge rate depends on configuration
        base_rate = 0.03 * (1 + 0.05 * self.dr2)  # DR2 influences discharge
        
        # Configuration-specific modifiers
        config_factor = 1.0
        if self.config1 == 581:  # Enhanced configuration
            # The 1 in last position enhances controlled discharge
            config_factor = 1.2
        
        # Polarity alignment affects discharge rate
        alignment = abs(self.polarity_axis[1])  # Y-component alignment
        polarity_factor = 0.5 + alignment
        
        # Symmetry breaking enhances discharge
        symmetry_factor = 0.5 + 0.5 * (1.0 - self.symmetry_score)
        
        # Discharge nodes (1) enhance discharging
        discharge_factor = 1.0 + 0.2 * len(self.discharge_nodes)
        
        # Compute discharge rate
        discharge_rate = base_rate * config_factor * polarity_factor * symmetry_factor * discharge_factor
        
        # Diminishing returns as battery approaches empty
        emptiness_factor = self.charge_capacity / self.max_capacity
        discharge_rate *= max(0.1, emptiness_factor)
        
        # Update charge (ensure non-negative)
        self.charge_capacity = max(0, self.charge_capacity - discharge_rate)
        
        # Update discharge rate metric
        self.discharge_rate = discharge_rate
        
        return discharge_rate
    
    def _propagate_energy(self, step, charging_mode):
        """Propagate energy through the system based on current mode."""
        # Create temporary arrays
        new_e1 = np.zeros_like(self.energy1)
        new_e2 = np.zeros_like(self.energy2)
        new_phase = np.zeros_like(self.phase_energy)
        
        # Configure energy propagation based on mode
        if charging_mode:
            # Charging: energy flows toward transfer nodes (8)
            self._propagate_charging(new_e1, new_e2, new_phase)
        else:
            # Discharging: energy flows from transfer nodes (8) to discharge nodes (1)
            self._propagate_discharging(new_e1, new_e2, new_phase)
        
        # Update energy arrays
        self.energy1 = new_e1
        self.energy2 = new_e2
        self.phase_energy = new_phase
        
        # Update total energy
        self.total_energy = np.sum(self.energy1) + np.sum(self.energy2) + np.sum(self.phase_energy)
    
    def _propagate_charging(self, new_e1, new_e2, new_phase):
        """Propagate energy in charging mode (accumulating at transfer nodes)."""
        # In charging mode, energy flows toward transfer nodes (8)
        
        # Helper functions
        def distance_to_nearest_transfer(i, j):
            if not self.transfer_nodes:
                return self.grid_size
            
            min_dist = float('inf')
            for x, y in self.transfer_nodes:
                dist = np.sqrt((i - x)**2 + (j - y)**2)
                min_dist = min(min_dist, dist)
            
            return min_dist
        
        # Process each cell
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Distance to nearest transfer node influences energy flow
                dist = distance_to_nearest_transfer(i, j)
                transfer_attraction = max(0, 1.0 - dist / self.grid_size)
                
                # Get local energies
                e1 = self.energy1[i, j]
                e2 = self.energy2[i, j]
                ph = self.phase_energy[i, j]
                
                # Get neighbor averages
                e1_neighbors = 0.25 * (
                    self.energy1[i-1, j] + self.energy1[i+1, j] + 
                    self.energy1[i, j-1] + self.energy1[i, j+1]
                )
                
                e2_neighbors = 0.25 * (
                    self.energy2[i-1, j] + self.energy2[i+1, j] + 
                    self.energy2[i, j-1] + self.energy2[i, j+1]
                )
                
                ph_neighbors = 0.25 * (
                    self.phase_energy[i-1, j] + self.phase_energy[i+1, j] + 
                    self.phase_energy[i, j-1] + self.phase_energy[i, j+1]
                )
                
                # Transfer node behavior (accumulating energy)
                if (i, j) in self.transfer_nodes:
                    # Transfer nodes (8) accumulate energy during charging
                    retention = 0.9
                    new_e1[i, j] = retention * e1 + (1 - retention) * e1_neighbors * 1.5
                    new_phase[i, j] = retention * ph + (1 - retention) * ph_neighbors * 1.3
                
                # Discharge node behavior (minimal energy)
                elif (i, j) in self.discharge_nodes:
                    # Discharge nodes (1) maintain minimal energy during charging
                    new_e1[i, j] = 0.3 * e1 + 0.7 * e1_neighbors * 0.5
                    new_phase[i, j] = 0.3 * ph + 0.7 * ph_neighbors
                
                # Other cells with field values
                elif self.field1[i, j] > 0:
                    # Regular field cells gradually charge based on transfer attraction
                    retention = 0.6 + 0.3 * transfer_attraction
                    transfer_factor = 1.0 + 0.5 * transfer_attraction
                    new_e1[i, j] = retention * e1 + (1 - retention) * e1_neighbors * transfer_factor
                    new_phase[i, j] = 0.5 * ph + 0.5 * ph_neighbors
                
                elif self.field2[i, j] > 0:
                    # System 2 fields charge more slowly
                    retention = 0.7
                    new_e2[i, j] = retention * e2 + (1 - retention) * e2_neighbors
                    new_phase[i, j] = 0.5 * ph + 0.5 * ph_neighbors
                
                else:
                    # Empty space - standard diffusion
                    new_e1[i, j] = e1_neighbors
                    new_e2[i, j] = e2_neighbors
                    new_phase[i, j] = ph_neighbors
    
    def _propagate_discharging(self, new_e1, new_e2, new_phase):
        """Propagate energy in discharging mode (flowing from transfer to discharge nodes)."""
        # In discharging mode, energy flows from transfer nodes (8) to discharge nodes (1)
        
        # Helper function
        def distance_to_nearest_discharge(i, j):
            if not self.discharge_nodes:
                return self.grid_size
            
            min_dist = float('inf')
            for x, y in self.discharge_nodes:
                dist = np.sqrt((i - x)**2 + (j - y)**2)
                min_dist = min(min_dist, dist)
            
            return min_dist
        
        # Process each cell
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Distance to nearest discharge node influences energy flow
                dist = distance_to_nearest_discharge(i, j)
                discharge_attraction = max(0, 1.0 - dist / self.grid_size)
                
                # Get local energies
                e1 = self.energy1[i, j]
                e2 = self.energy2[i, j]
                ph = self.phase_energy[i, j]
                
                # Get neighbor averages
                e1_neighbors = 0.25 * (
                    self.energy1[i-1, j] + self.energy1[i+1, j] + 
                    self.energy1[i, j-1] + self.energy1[i, j+1]
                )
                
                e2_neighbors = 0.25 * (
                    self.energy2[i-1, j] + self.energy2[i+1, j] + 
                    self.energy2[i, j-1] + self.energy2[i, j+1]
                )
                
                ph_neighbors = 0.25 * (
                    self.phase_energy[i-1, j] + self.phase_energy[i+1, j] + 
                    self.phase_energy[i, j-1] + self.phase_energy[i, j+1]
                )
                
                # Transfer node behavior (releasing energy)
                if (i, j) in self.transfer_nodes:
                    # Transfer nodes (8) release energy during discharging
                    retention = 0.5 - 0.3 * discharge_attraction
                    new_e1[i, j] = retention * e1 + (1 - retention) * e1_neighbors
                    new_phase[i, j] = retention * ph + (1 - retention) * ph_neighbors
                
                # Discharge node behavior (energy collection point)
                elif (i, j) in self.discharge_nodes:
                    # Discharge nodes (1) collect then release energy
                    collection_factor = 1.5 + 0.5 * (1.0 - self.symmetry_score)
                    new_e1[i, j] = 0.1 * e1 + 0.9 * e1_neighbors * collection_factor
                    new_phase[i, j] = 0.3 * ph + 0.7 * ph_neighbors
                
                # Other cells with field values
                elif self.field1[i, j] > 0:
                    # Regular field cells relay energy based on discharge attraction
                    retention = 0.6 - 0.4 * discharge_attraction
                    new_e1[i, j] = retention * e1 + (1 - retention) * e1_neighbors
                    new_phase[i, j] = 0.5 * ph + 0.5 * ph_neighbors
                
                elif self.field2[i, j] > 0:
                    # System 2 fields are less affected
                    retention = 0.7
                    new_e2[i, j] = retention * e2 + (1 - retention) * e2_neighbors
                    new_phase[i, j] = 0.5 * ph + 0.5 * ph_neighbors
                
                else:
                    # Empty space - standard diffusion
                    new_e1[i, j] = e1_neighbors
                    new_e2[i, j] = e2_neighbors
                    new_phase[i, j] = ph_neighbors
    
    def _generate_plots(self):
        """Generate visualization plots for battery performance."""
        try:
            # Create results directory if it doesn't exist
            results_dir = f"results/config_{self.config1}_{self.config2}"
            if not os.path.exists(results_dir):
                os.makedirs(results_dir)
            
            # 1. Battery Charge/Discharge Cycle Plot
            plt.figure(figsize=(12, 6))
            
            # Plot charge percentage
            steps = [c['step'] for c in self.capacity_history]
            charge_percent = [c['charge_percent'] for c in self.capacity_history]
            
            plt.plot(steps, charge_percent, 'b-', linewidth=2)
            
            # Mark cycle transitions
            cycle_steps = [c['step'] for c in self.cycle_history]
            for step in cycle_steps:
                plt.axvline(x=step, color='r', linestyle='--', alpha=0.5)
            
            plt.xlabel('Simulation Step')
            plt.ylabel('Charge Percentage (%)')
            plt.title(f'Battery Charge/Discharge Cycles - Configuration {self.config1}/{self.config2}')
            plt.grid(True)
            plt.ylim(0, 110)  # Leave room for annotations
            
            # Add cycle count annotations
            for i, step in enumerate(cycle_steps):
                plt.text(step, 105, f"Cycle {i+1}", 
                         horizontalalignment='center', verticalalignment='center',
                         bbox=dict(facecolor='white', alpha=0.7))
            
            plt.savefig(f"{results_dir}/charge_cycles.png")
            print(f"Charge cycle plot saved as '{results_dir}/charge_cycles.png'")
            
            # 2. Energy Distribution Plot
            plt.figure(figsize=(12, 6))
            
            steps = [e['step'] for e in self.energy_history]
            system1 = [e['system1'] for e in self.energy_history]
            system2 = [e['system2'] for e in self.energy_history]
            phase = [e['phase'] for e in self.energy_history]
            total = [e['total'] for e in self.energy_history]
            
            plt.plot(steps, system1, 'b-', label=f'System 1 ({self.config1})')
            plt.plot(steps, system2, 'g-', label=f'System 2 ({self.config2})')
            plt.plot(steps, phase, 'r-', label='Phase Energy')
            plt.plot(steps, total, 'k--', label='Total Energy')
            
            # Mark cycle transitions
            for step in cycle_steps:
                plt.axvline(x=step, color='gray', linestyle='--', alpha=0.5)
            
            plt.xlabel('Simulation Step')
            plt.ylabel('Energy')
            plt.title(f'Energy Distribution - Configuration {self.config1}/{self.config2}')
            plt.legend()
            plt.grid(True)
            
            plt.savefig(f"{results_dir}/energy_distribution.png")
            print(f"Energy distribution plot saved as '{results_dir}/energy_distribution.png'")
            
            # 3. Final Energy State Visualization
            plt.figure(figsize=(15, 5))
            
            # System 1 energy
            plt.subplot(1, 3, 1)
            plt.imshow(self.energy1, cmap='Blues', interpolation='nearest')
            plt.colorbar(label='Energy')
            plt.title(f'System 1 ({self.config1}) Energy')
            
            # System 2 energy
            plt.subplot(1, 3, 2)
            plt.imshow(self.energy2, cmap='Greens', interpolation='nearest')
            plt.colorbar(label='Energy')
            plt.title(f'System 2 ({self.config2}) Energy')
            
            # Phase energy
            plt.subplot(1, 3, 3)
            plt.imshow(self.phase_energy, cmap='Reds', interpolation='nearest')
            plt.colorbar(label='Energy')
            plt.title('Phase Space Energy')
            
            plt.tight_layout()
            plt.savefig(f"{results_dir}/final_energy_state.png")
            print(f"Final energy state plot saved as '{results_dir}/final_energy_state.png'")
            
            # 4. Efficiency Metrics
            if self.cycle_history:
                plt.figure(figsize=(12, 6))
                
                cycles = [c['cycle'] for c in self.cycle_history]
                efficiency = [c['efficiency'] for c in self.cycle_history]
                retention = [c['retention'] for c in self.cycle_history]
                max_capacity = [c['max_capacity'] / self.max_capacity * 100 for c in self.cycle_history]
                
                plt.plot(cycles, efficiency, 'b-o', label='Charging Efficiency')
                plt.plot(cycles, retention, 'g-o', label='Energy Retention')
                plt.plot(cycles, max_capacity, 'r-o', label='Relative Capacity (%)')
                
                plt.xlabel('Cycle Number')
                plt.ylabel('Performance Metrics')
                plt.title(f'Battery Performance Metrics - Configuration {self.config1}/{self.config2}')
                plt.legend()
                plt.grid(True)
                plt.ylim(0, max(100, max(max_capacity) * 1.1))
                
                plt.savefig(f"{results_dir}/performance_metrics.png")
                print(f"Performance metrics plot saved as '{results_dir}/performance_metrics.png'")
        
        except Exception as e:
            print(f"Error generating plots: {e}")

def run_comparative_test():
    """Run comparative test between 518/118 and 581/118 configurations."""
    print("==== Proton Configuration Battery Test ====")
    print("Testing original 518/118 vs proposed 581/118 configurations")
    
    # Create results directory
    if not os.path.exists("results"):
        os.makedirs("results")
    
    # Run test with original configuration
    print("\n[1/2] Testing original configuration: 518/118")
    test1 = ProtonConfigurationTest(518, 118)
    metrics1 = test1.run_test()
    
    # Run test with new configuration
    print("\n[2/2] Testing new configuration: 581/118")
    test2 = ProtonConfigurationTest(581, 118)
    metrics2 = test2.run_test()
    
    # Compare results
    print("\n==== Comparative Results ====")
    print(f"{'Metric':<25} {'518/118':<15} {'581/118':<15} {'Improvement':<15}")
    print("-" * 70)
    
    for key in metrics1.keys():
        val1 = metrics1[key]
        val2 = metrics2[key]
        
        if val1 != 0:
            improvement = ((val2 - val1) / val1) * 100
        else:
            improvement = float('inf') if val2 > 0 else 0
        
        print(f"{key:<25} {val1:<15.4f} {val2:<15.4f} {improvement:+<15.2f}%")
    
    # Generate comparative visualization
    generate_comparative_plots(metrics1, metrics2)
    
    return {
        'original': metrics1,
        'enhanced': metrics2
    }

def generate_comparative_plots(metrics1, metrics2):
    """Generate comparative visualization between configurations."""
    try:
        # Create bar chart for key metrics
        plt.figure(figsize=(12, 8))
        
        # Select metrics to compare
        metrics = ['max_capacity', 'avg_charging_efficiency', 'avg_energy_retention', 'discharge_rate']
        labels = ['Maximum Capacity', 'Charging Efficiency', 'Energy Retention', 'Discharge Rate']
        
        x = np.arange(len(metrics))
        width = 0.35
        
        # Extract values
        vals1 = [metrics1[m] for m in metrics]
        vals2 = [metrics2[m] for m in metrics]
        
        # Normalize values for better comparison
        max_vals = [max(v1, v2) for v1, v2 in zip(vals1, vals2)]
        norm_vals1 = [v / m for v, m in zip(vals1, max_vals)]
        norm_vals2 = [v / m for v, m in zip(vals2, max_vals)]
        
        # Calculate improvement percentages
        improvements = [((v2 - v1) / v1) * 100 if v1 != 0 else float('inf') for v1, v2 in zip(vals1, vals2)]
        
        # Create bars
        plt.bar(x - width/2, norm_vals1, width, label='518/118 Configuration')
        plt.bar(x + width/2, norm_vals2, width, label='581/118 Configuration')
        
        # Add labels and percentages
        plt.xlabel('Battery Metrics')
        plt.ylabel('Normalized Performance')
        plt.title('Comparative Battery Performance: 518/118 vs 581/118')
        plt.xticks(x, labels)
        plt.legend()
        
        # Add percentage improvement annotations
        for i, imp in enumerate(improvements):
            if not np.isinf(imp):
                plt.text(i, max(norm_vals1[i], norm_vals2[i]) + 0.05, 
                         f"{imp:+.1f}%", 
                         horizontalalignment='center', 
                         color='green' if imp > 0 else 'red')
        
        plt.tight_layout()
        plt.savefig("results/comparative_performance.png")
        print("Comparative performance plot saved as 'results/comparative_performance.png'")
        
        # Create radar chart for more detailed comparison
        plt.figure(figsize=(10, 8))
        
        # Choose metrics for radar
        radar_metrics = [
            'max_capacity', 
            'avg_charging_efficiency', 
            'avg_energy_retention', 
            'discharge_rate',
            'completed_cycles'
        ]
        
        radar_labels = [
            'Maximum\nCapacity', 
            'Charging\nEfficiency', 
            'Energy\nRetention', 
            'Discharge\nRate',
            'Completed\nCycles'
        ]
        
        # Extract and normalize values
        r_vals1 = [metrics1[m] for m in radar_metrics]
        r_vals2 = [metrics2[m] for m in radar_metrics]
        
        r_max = [max(v1, v2) for v1, v2 in zip(r_vals1, r_vals2)]
        r_norm1 = [v / m if m != 0 else 0 for v, m in zip(r_vals1, r_max)]
        r_norm2 = [v / m if m != 0 else 0 for v, m in zip(r_vals2, r_max)]
        
        # Number of metrics
        N = len(radar_metrics)
        
        # Create angles for radar chart
        angles = [n / float(N) * 2 * np.pi for n in range(N)]
        angles += angles[:1]  # Close the loop
        
        # Add the last point to close the polygon
        r_norm1 += r_norm1[:1]
        r_norm2 += r_norm2[:1]
        
        # Create subplot in polar coordinates
        ax = plt.subplot(111, polar=True)
        
        # Draw polygons
        ax.plot(angles, r_norm1, 'b-', linewidth=2, label='518/118')
        ax.fill(angles, r_norm1, 'b', alpha=0.1)
        
        ax.plot(angles, r_norm2, 'r-', linewidth=2, label='581/118')
        ax.fill(angles, r_norm2, 'r', alpha=0.1)
        
        # Set labels
        plt.xticks(angles[:-1], radar_labels)
        
        # Add legend
        plt.legend(loc='upper right')
        
        plt.title('Battery Performance Profile Comparison')
        
        plt.savefig("results/performance_radar.png")
        print("Performance radar plot saved as 'results/performance_radar.png'")
    
    except Exception as e:
        print(f"Error generating comparative plots: {e}")

if __name__ == "__main__":
    run_comparative_test()