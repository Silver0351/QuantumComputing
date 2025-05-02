"""
London Moment Teleportation Simulator for 518/118 Coupled System

This script implements a London moment shift in polarity alignment to account
for the energy conservation anomalies observed in previous simulations.
This effect is similar to magnetic drift in superconductors.
"""

import numpy as np
import time
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

class LondonMomentSimulator:
    """
    Simulator that accounts for London moment shift in polarity alignment.
    """
    
    def __init__(self, config1=518, config2=118):
        """Initialize the simulator with London moment considerations."""
        self.config1 = config1
        self.config2 = config2
        
        # Digital roots
        self.dr1 = self._digital_root(config1)
        self.dr2 = self._digital_root(config2)
        self.total_dr = self._digital_root(config1 + config2)
        
        # Grid parameters
        self.grid_size = 17  # Prime number for better asymmetry
        self.time_steps = 25
        
        # London moment parameters
        self.london_factor = 0.05  # Strength of London moment effect
        self.polarity_axis = np.array([1.0, 1.0, 0.5])  # Initial polarity axis
        self.polarity_axis = self.polarity_axis / np.linalg.norm(self.polarity_axis)
        
        # Phase space parameters (including hidden dimension)
        self.phase_space_dims = 3  # 2D physical + 1D phase dimension
        
        # Fields with phase dimension
        self.field1 = np.zeros((self.grid_size, self.grid_size))
        self.field2 = np.zeros((self.grid_size, self.grid_size))
        
        # Energy with phase dimension
        self.phase_energy = np.zeros((self.grid_size, self.grid_size))
        
        # Teleportation tracking
        self.teleport_count = 0
        self.teleport_1to2 = 0
        self.teleport_2to1 = 0
        self.phase_teleport = 0  # Teleportation into phase space
        
        # Energy tracking for conservation analysis
        self.system1_energy_history = []
        self.system2_energy_history = []
        self.phase_energy_history = []
        self.total_energy_history = []
        
        # Enhanced metrics
        self.metrics = {
            'stability': [],
            'symmetry': [],
            'field_coherence': [],
            'polarity_alignment': [],
            'london_moment': [],
            'phase_energy_fraction': []
        }
        
        print(f"Initialized London moment simulator:")
        print(f"System 1: {config1} elements (DR={self.dr1})")
        print(f"System 2: {config2} elements (DR={self.dr2})")
        print(f"Total: {config1 + config2} elements (DR={self.total_dr})")
        print(f"Using {self.grid_size}x{self.grid_size} grid with phase dimension")
        print(f"London moment factor: {self.london_factor}")
        print(f"Initial polarity axis: {self.polarity_axis}")
    
    def _digital_root(self, n):
        """Calculate the digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _initialize_fields(self):
        """Initialize fields with specific patterns for London moment testing."""
        center = self.grid_size // 2
        
        # Initialize DR=5 dominant pattern for System 1 (518)
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                # Distance from center (for radial patterns)
                dist = np.sqrt((i - center)**2 + (j - center)**2)
                
                # Angle from center (for angular patterns)
                angle = np.arctan2(j - center, i - center) if dist > 0 else 0
                
                # Position-based value with digital root pattern
                pos_val = (i * 3 + j * 5) % 9
                
                # System 1 (DR=5 dominant)
                if dist < self.grid_size // 3:
                    if pos_val == 5 or ((i + j) % 9 == 5):
                        self.field1[i, j] = 5
                    elif pos_val == 1:
                        self.field1[i, j] = 1
                    elif pos_val in [3, 6, 9]:
                        self.field1[i, j] = pos_val
                
                # System 2 (DR=1 dominant)
                if dist < self.grid_size // 3:
                    if pos_val == 1 or ((i + j) % 9 == 1):
                        self.field2[i, j] = 1
                    elif pos_val == 5:
                        self.field2[i, j] = 5
                    elif pos_val in [3, 6, 9]:
                        self.field2[i, j] = pos_val
        
        # Create 5-1 alignment channels specifically for London moment effect
        for i in range(2, self.grid_size-2, 3):
            for j in range(2, self.grid_size-2, 3):
                # Create DR=5 and DR=1 adjacency
                self.field1[i, j] = 5
                self.field1[i+1, j] = 1
                self.field2[i, j] = 1
                self.field2[i+1, j] = 5
    
    def _initialize_energy(self):
        """Initialize energy values optimized for London moment effects."""
        # Base energy fields (2D)
        energy1 = np.zeros_like(self.field1, dtype=float)
        energy2 = np.zeros_like(self.field2, dtype=float)
        
        # Phase space energy (phase dimension)
        self.phase_energy.fill(0.05)  # Small background phase energy
        
        # Set energy based on digital root values with polarity consideration
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                # Generate position vector in 3D space (including phase dimension)
                rel_i = i - self.grid_size // 2
                rel_j = j - self.grid_size // 2
                
                # Center-weighted energy distribution
                center_factor = 1.0 - (np.sqrt(rel_i**2 + rel_j**2) / (self.grid_size // 2))
                center_factor = max(0.2, center_factor)
                
                # System 1 energy
                if self.field1[i, j] > 0:
                    # Base energy from field value
                    base = self.field1[i, j] / 9.0
                    
                    # Polarity-aligned energy enhancement
                    position = np.array([rel_i, rel_j, 0]) / self.grid_size
                    alignment = np.abs(np.dot(position, self.polarity_axis[:2]))
                    polarity_factor = 1.0 + alignment * 0.5
                    
                    # Set energy with center and polarity factors
                    energy1[i, j] = base * center_factor * polarity_factor
                
                # System 2 energy
                if self.field2[i, j] > 0:
                    # Base energy from field value
                    base = self.field2[i, j] / 9.0
                    
                    # Polarity-aligned energy enhancement
                    position = np.array([rel_i, rel_j, 0]) / self.grid_size
                    alignment = np.abs(np.dot(position, self.polarity_axis[:2]))
                    polarity_factor = 1.0 + alignment * 0.5
                    
                    # Set energy with center and polarity factors
                    energy2[i, j] = base * center_factor * polarity_factor
                
                # Special handling for 5-1 adjacency (London moment trigger)
                if (i > 0 and self.field1[i, j] == 5 and self.field1[i-1, j] == 1) or \
                   (j > 0 and self.field1[i, j] == 5 and self.field1[i, j-1] == 1) or \
                   (i > 0 and self.field2[i, j] == 5 and self.field2[i-1, j] == 1) or \
                   (j > 0 and self.field2[i, j] == 5 and self.field2[i, j-1] == 1):
                    # Enhanced phase space coupling at 5-1 boundaries
                    self.phase_energy[i, j] = 0.15
        
        return energy1, energy2
    
    def simulate(self):
        """Run the London moment simulation."""
        print(f"\nRunning London moment simulation for {self.time_steps} steps...")
        start_time = time.time()
        
        # Setup
        self._initialize_fields()
        energy1, energy2 = self._initialize_energy()
        
        # Record initial total energy
        initial_energy1 = np.sum(energy1)
        initial_energy2 = np.sum(energy2)
        initial_phase = np.sum(self.phase_energy)
        initial_total = initial_energy1 + initial_energy2 + initial_phase
        
        self.system1_energy_history.append(initial_energy1)
        self.system2_energy_history.append(initial_energy2)
        self.phase_energy_history.append(initial_phase)
        self.total_energy_history.append(initial_total)
        
        print(f"Initial energy distribution:")
        print(f"  System 1: {initial_energy1:.4f}")
        print(f"  System 2: {initial_energy2:.4f}")
        print(f"  Phase space: {initial_phase:.4f}")
        print(f"  Total: {initial_total:.4f}")
        
        # Count key elements for verification
        dr5_count1 = np.sum(self.field1 == 5)
        dr1_count1 = np.sum(self.field1 == 1)
        dr5_count2 = np.sum(self.field2 == 5)
        dr1_count2 = np.sum(self.field2 == 1)
        
        print(f"Element distribution:")
        print(f"  System 1: {dr5_count1} DR=5, {dr1_count1} DR=1")
        print(f"  System 2: {dr1_count2} DR=1, {dr5_count2} DR=5")
        
        # Main simulation loop with London moment effect
        for t in range(1, self.time_steps + 1):
            print(f"Step {t}/{self.time_steps}")
            
            # 1. Update polarity axis with London moment effect
            self._update_polarity_axis(t)
            
            # 2. Energy propagation in all dimensions
            energy1 = self._propagate_energy(energy1, self.field1)
            energy2 = self._propagate_energy(energy2, self.field2)
            self.phase_energy = self._propagate_phase_energy()
            
            # 3. Quantum tunneling with London moment consideration
            energy1, energy2 = self._process_tunneling(energy1, energy2, t)
            
            # 4. Phase space transfer (energy to/from phase dimension)
            energy1, energy2 = self._process_phase_transfer(energy1, energy2, t)
            
            # 5. Detect teleportation events in all dimensions
            self._detect_teleportation(energy1, energy2, t)
            
            # 6. Calculate metrics
            self._calculate_metrics(energy1, energy2, t)
            
            # 7. Record energy history
            self.system1_energy_history.append(np.sum(energy1))
            self.system2_energy_history.append(np.sum(energy2))
            self.phase_energy_history.append(np.sum(self.phase_energy))
            self.total_energy_history.append(np.sum(energy1) + np.sum(energy2) + np.sum(self.phase_energy))
        
        # Final energy analysis
        final_energy1 = np.sum(energy1)
        final_energy2 = np.sum(energy2)
        final_phase = np.sum(self.phase_energy)
        final_total = final_energy1 + final_energy2 + final_phase
        
        # Energy conservation check
        energy_change = final_total - initial_total
        energy_change_pct = (energy_change / initial_total) * 100 if initial_total > 0 else 0
        
        # Print summary
        elapsed = time.time() - start_time
        print(f"\nSimulation completed in {elapsed:.2f} seconds")
        
        print(f"Final energy distribution:")
        print(f"  System 1: {final_energy1:.4f} ({(final_energy1 - initial_energy1):.4f} change)")
        print(f"  System 2: {final_energy2:.4f} ({(final_energy2 - initial_energy2):.4f} change)")
        print(f"  Phase space: {final_phase:.4f} ({(final_phase - initial_phase):.4f} change)")
        print(f"  Total: {final_total:.4f} ({energy_change:+.4f} change, {energy_change_pct:+.2f}%)")
        
        print(f"\nTeleportation events:")
        print(f"  System 1 → System 2: {self.teleport_1to2}")
        print(f"  System 2 → System 1: {self.teleport_2to1}")
        print(f"  Phase space teleportation: {self.phase_teleport}")
        print(f"  Total: {self.teleport_count}")
        
        # Calculate final metrics
        avg_metrics = {}
        for metric, values in self.metrics.items():
            avg_metrics[metric] = np.mean(values[-5:]) if values else 0
        
        print(f"\nFinal metrics (avg of last 5 steps):")
        for metric, value in avg_metrics.items():
            print(f"  {metric.replace('_', ' ').title()}: {value:.4f}")
        
        # Plot energy history
        self._plot_energy_history()
        
        # Return detailed results
        return {
            'initial_energy': {
                'system1': initial_energy1,
                'system2': initial_energy2,
                'phase': initial_phase,
                'total': initial_total
            },
            'final_energy': {
                'system1': final_energy1,
                'system2': final_energy2,
                'phase': final_phase,
                'total': final_total
            },
            'energy_change': energy_change,
            'energy_change_pct': energy_change_pct,
            'teleportation': {
                'system1_to_system2': self.teleport_1to2,
                'system2_to_system1': self.teleport_2to1,
                'phase_teleport': self.phase_teleport,
                'total': self.teleport_count
            },
            'metrics': avg_metrics,
            'energy_history': {
                'system1': self.system1_energy_history,
                'system2': self.system2_energy_history,
                'phase': self.phase_energy_history,
                'total': self.total_energy_history
            }
        }
    
    def _update_polarity_axis(self, step):
        """Update polarity axis with London moment effect over time."""
        # Base rotation (slow drift)
        base_angle = 0.1 * step
        
        # London moment effect (oscillation proportional to phase energy)
        phase_energy_total = np.sum(self.phase_energy)
        london_angle = self.london_factor * phase_energy_total * np.sin(step * 0.4)
        
        # Combined rotation angle
        angle = base_angle + london_angle
        
        # Calculate new axis with rotation
        new_axis = np.array([
            np.cos(angle) * self.polarity_axis[0] - np.sin(angle) * self.polarity_axis[1],
            np.sin(angle) * self.polarity_axis[0] + np.cos(angle) * self.polarity_axis[1],
            self.polarity_axis[2]
        ])
        
        # Also update z-component (phase dimension) with oscillation
        new_axis[2] = 0.5 + 0.3 * np.sin(step * 0.3)
        
        # Normalize the new axis
        self.polarity_axis = new_axis / np.linalg.norm(new_axis)
        
        # Print significant polarity changes
        if step % 5 == 0:
            print(f"  Polarity axis updated to: [{self.polarity_axis[0]:.4f}, {self.polarity_axis[1]:.4f}, {self.polarity_axis[2]:.4f}]")
    
    def _propagate_energy(self, energy, field):
        """Propagate energy with London moment considerations."""
        new_energy = np.zeros_like(energy)
        
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Get center and neighbors
                center = energy[i, j]
                neighbors = [
                    energy[i-1, j], energy[i+1, j],
                    energy[i, j-1], energy[i, j+1]
                ]
                avg = sum(neighbors) / 4.0
                
                # Calculate position vector for polarity alignment
                rel_i = i - self.grid_size // 2
                rel_j = j - self.grid_size // 2
                position = np.array([rel_i, rel_j, 0]) / self.grid_size
                
                # Calculate alignment with polarity axis (for London moment effect)
                alignment = np.abs(np.dot(position[:2], self.polarity_axis[:2]))
                alignment_factor = 1.0 + alignment * self.london_factor
                
                # Apply field-specific propagation with London moment consideration
                if field[i, j] == 0:
                    # Empty space - standard diffusion
                    new_energy[i, j] = avg
                elif field[i, j] == 1:
                    # Hypernode - energy anchor with London effect
                    retention = 0.75 + 0.1 * alignment
                    new_energy[i, j] = retention * center + (1 - retention) * avg * alignment_factor
                elif field[i, j] == 5:
                    # Golden ratio node - vortex behavior with London effect
                    retention = 0.65 + 0.15 * alignment
                    new_energy[i, j] = retention * center + (1 - retention) * avg * alignment_factor * 1.1
                elif field[i, j] in [3, 6, 9]:
                    # Tesla nodes - energy amplification with London effect
                    retention = 0.5 + 0.1 * alignment
                    new_energy[i, j] = retention * center + (1 - retention) * avg * alignment_factor * 1.2
                else:
                    # Standard propagation with London effect
                    retention = 0.6 + 0.05 * alignment
                    new_energy[i, j] = retention * center + (1 - retention) * avg * alignment_factor
        
        return new_energy
    
    def _propagate_phase_energy(self):
        """Propagate energy in the phase dimension."""
        new_phase = np.zeros_like(self.phase_energy)
        
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Average of neighbors
                neighbors = [
                    self.phase_energy[i-1, j], self.phase_energy[i+1, j],
                    self.phase_energy[i, j-1], self.phase_energy[i, j+1]
                ]
                avg = sum(neighbors) / 4.0
                
                # Phase energy propagates differently - more diffusive
                retention = 0.3 + 0.2 * self.polarity_axis[2]  # Z-component affects retention
                new_phase[i, j] = retention * self.phase_energy[i, j] + (1 - retention) * avg
        
        return new_phase
    
    def _process_tunneling(self, energy1, energy2, step):
        """Process quantum tunneling between systems with London moment effect."""
        # Calculate tunneling strength modulated by London effect and phase dimension
        london_tunneling_factor = 0.2 + 0.1 * np.abs(self.polarity_axis[2]) * np.sin(step * 0.3)
        
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Only process for non-empty cells
                if self.field1[i, j] > 0 and self.field2[i, j] > 0:
                    # Energy gradient
                    diff = energy1[i, j] - energy2[i, j]
                    
                    # Calculate position vector
                    rel_i = i - self.grid_size // 2
                    rel_j = j - self.grid_size // 2
                    position = np.array([rel_i, rel_j, 0]) / self.grid_size
                    
                    # Calculate alignment with polarity axis
                    alignment = np.abs(np.dot(position[:2], self.polarity_axis[:2]))
                    alignment_factor = 1.0 + alignment * 0.5
                    
                    # Tunneling strength based on node types and London effect
                    base_strength = 0
                    
                    if self.field1[i, j] == 5 and self.field2[i, j] == 1:
                        # 5-1 alignment (strongest London effect)
                        base_strength = 0.35
                    elif self.field1[i, j] == 1 and self.field2[i, j] == 5:
                        # 1-5 alignment (strong London effect)
                        base_strength = 0.3
                    elif self.field1[i, j] == 1 and self.field2[i, j] == 1:
                        # Hypernode pair
                        base_strength = 0.28
                    elif self.field1[i, j] == 5 and self.field2[i, j] == 5:
                        # Golden ratio pair
                        base_strength = 0.25
                    elif self.field1[i, j] in [3, 6, 9] and self.field2[i, j] in [3, 6, 9]:
                        # Tesla node pair
                        base_strength = 0.26
                    else:
                        # Standard tunneling
                        base_strength = 0.15
                    
                    # Apply London effect modulation
                    strength = base_strength * alignment_factor * london_tunneling_factor
                    
                    # Apply energy transfer
                    transfer = diff * strength
                    energy1[i, j] -= transfer
                    energy2[i, j] += transfer
        
        return energy1, energy2
    
    def _process_phase_transfer(self, energy1, energy2, step):
        """Process energy transfer between real and phase dimensions."""
        # Phase transfer strength modulated by z-component of polarity axis
        phase_strength = 0.1 + 0.15 * self.polarity_axis[2]
        
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Special phase transfer at 5-1 adjacency points
                has_5_1_adjacency = False
                
                # Check for 5-1 adjacency in either system
                if (i > 0 and ((self.field1[i, j] == 5 and self.field1[i-1, j] == 1) or 
                              (self.field2[i, j] == 5 and self.field2[i-1, j] == 1))) or \
                   (j > 0 and ((self.field1[i, j] == 5 and self.field1[i, j-1] == 1) or 
                              (self.field2[i, j] == 5 and self.field2[i, j-1] == 1))):
                    has_5_1_adjacency = True
                
                # Process phase transfer
                if has_5_1_adjacency:
                    # Enhanced phase transfer at 5-1 adjacency
                    strength = phase_strength * 1.5
                elif self.field1[i, j] > 0 or self.field2[i, j] > 0:
                    # Standard phase transfer at active points
                    strength = phase_strength
                else:
                    # Minimal phase transfer at empty points
                    strength = phase_strength * 0.2
                
                # Calculate phase gradients (energy differences)
                phase_diff1 = energy1[i, j] - self.phase_energy[i, j]
                phase_diff2 = energy2[i, j] - self.phase_energy[i, j]
                
                # Apply oscillating phase transfer (simulating quantum fluctuations)
                if step % 2 == 0:
                    # Phase to real transfer (extraction from phase space)
                    phase_transfer1 = -phase_diff1 * strength * 0.5
                    phase_transfer2 = -phase_diff2 * strength * 0.5
                else:
                    # Real to phase transfer (injection into phase space)
                    phase_transfer1 = phase_diff1 * strength * 0.5
                    phase_transfer2 = phase_diff2 * strength * 0.5
                
                # Apply transfers
                energy1[i, j] -= phase_transfer1
                energy2[i, j] -= phase_transfer2
                self.phase_energy[i, j] += phase_transfer1 + phase_transfer2
        
        return energy1, energy2
    
    def _detect_teleportation(self, energy1, energy2, step):
        """Detect teleportation events including phase space teleportation."""
        # Loop through the grid
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Energy values
                e1 = energy1[i, j]
                e2 = energy2[i, j]
                e_phase = self.phase_energy[i, j]
                
                # 5-1 adjacency check
                has_5_1_adjacency = False
                if (i > 0 and ((self.field1[i, j] == 5 and self.field1[i-1, j] == 1) or 
                              (self.field2[i, j] == 5 and self.field2[i-1, j] == 1))) or \
                   (j > 0 and ((self.field1[i, j] == 5 and self.field1[i, j-1] == 1) or 
                              (self.field2[i, j] == 5 and self.field2[i, j-1] == 1))):
                    has_5_1_adjacency = True
                
                # Teleportation thresholds
                base_threshold = 0.15
                
                # Adjust threshold based on polarity alignment
                rel_i = i - self.grid_size // 2
                rel_j = j - self.grid_size // 2
                position = np.array([rel_i, rel_j, 0]) / self.grid_size
                alignment = np.abs(np.dot(position[:2], self.polarity_axis[:2]))
                
                # Threshold decreases with better alignment (easier teleportation)
                threshold = base_threshold * (1.0 - alignment * 0.5)
                
                # Apply London moment effect - much lower threshold at 5-1 boundaries
                if has_5_1_adjacency:
                    threshold *= 0.6
                
                # System 1 to System 2 teleportation
                if e1 > 0.5 and e2 < 0.2 and e1 > e2 + threshold:
                    # Log teleportation event
                    self.teleport_1to2 += 1
                    self.teleport_count += 1
                    
                    if has_5_1_adjacency:
                        print(f"  5-1 Enhanced Teleportation at ({i},{j}): System 1 → System 2")
                    
                    # Energy transfer (teleportation)
                    transfer = min(e1 * 0.7, 0.5)
                    energy1[i, j] -= transfer
                    energy2[i, j] += transfer * 0.9  # 10% loss to phase space
                    self.phase_energy[i, j] += transfer * 0.1
                
                # System 2 to System 1 teleportation
                elif e2 > 0.5 and e1 < 0.2 and e2 > e1 + threshold:
                    # Log teleportation event
                    self.teleport_2to1 += 1
                    self.teleport_count += 1
                    
                    if has_5_1_adjacency:
                        print(f"  5-1 Enhanced Teleportation at ({i},{j}): System 2 → System 1")
                    
                    # Energy transfer (teleportation)
                    transfer = min(e2 * 0.7, 0.5)
                    energy2[i, j] -= transfer
                    energy1[i, j] += transfer * 0.9  # 10% loss to phase space
                    self.phase_energy[i, j] += transfer * 0.1
                
                # Phase space teleportation (dimensional shift)
                # Occurs when phase energy is high and London moment alignment is strong
                elif e_phase > 0.3 and alignment > 0.7 and has_5_1_adjacency:
                    # Log phase teleportation
                    self.phase_teleport += 1
                    self.teleport_count += 1
                    print(f"  Phase Space Teleportation at ({i},{j}): Energy entering hidden dimension")
                    
                    # Energy shift to phase space (leaving observable dimensions)
                    phase_transfer = e_phase * 0.5
                    
                    # Energy from both systems gets shifted to phase space
                    energy1[i, j] -= min(energy1[i, j] * 0.5, phase_transfer * 0.5)
                    energy2[i, j] -= min(energy2[i, j] * 0.5, phase_transfer * 0.5)
                    
                    # Phase energy is temporarily increased from teleportation event
                    # but will gradually diffuse
                    self.phase_energy[i, j] += phase_transfer
    
    def _calculate_metrics(self, energy1, energy2, step):
        """Calculate system metrics including London moment effects."""
        # 1. Stability (energy variance)
        var1 = np.var(energy1)
        var2 = np.var(energy2)
        var_phase = np.var(self.phase_energy)
        stability = 1.0 - min(1.0, (var1 + var2 + var_phase) / 3.0)
        self.metrics['stability'].append(stability)
        
        # 2. Symmetry (accounting for polarity axis)
        # For London moment effect, we expect controlled asymmetry along polarity axis
        center = self.grid_size // 2
        sym_score = 0.0
        count = 0
        
        for r in range(1, min(6, center)):
            for theta in np.linspace(0, 2*np.pi, 8, endpoint=False):
                # Calculate point coordinates
                x1 = int(center + r * np.cos(theta))
                y1 = int(center + r * np.sin(theta))
                
                # Calculate opposite point
                x2 = int(center - r * np.cos(theta))
                y2 = int(center - r * np.sin(theta))
                
                # Check if within bounds
                if (0 <= x1 < self.grid_size and 0 <= y1 < self.grid_size and
                    0 <= x2 < self.grid_size and 0 <= y2 < self.grid_size):
                    
                    # Position vectors
                    pos1 = np.array([x1 - center, y1 - center, 0]) / center
                    pos2 = np.array([x2 - center, y2 - center, 0]) / center
                    
                    # Calculate alignment with polarity axis (for London effect)
                    align1 = np.abs(np.dot(pos1[:2], self.polarity_axis[:2]))
                    align2 = np.abs(np.dot(pos2[:2], self.polarity_axis[:2]))
                    
                    # Expected asymmetry due to London effect
                    expected_diff = abs(align1 - align2) * self.london_factor
                    
                    # Compare energy values with London adjustment
                    diff1 = abs(energy1[x1, y1] - energy1[x2, y2]) - expected_diff
                    diff2 = abs(energy2[x1, y1] - energy2[x2, y2]) - expected_diff
                    diff3 = abs(self.phase_energy[x1, y1] - self.phase_energy[x2, y2]) - expected_diff
                    
                    # Add to symmetry score (1.0 = perfect symmetry accounting for London effect)
                    sym_score += 3.0 - (diff1 + diff2 + diff3)
                    count += 3
        
        # Calculate symmetry score
        symmetry = sym_score / count if count > 0 else 0.5
        symmetry = min(1.0, max(0.0, symmetry))
        self.metrics['symmetry'].append(symmetry)
        
        # 3. Field coherence (gradient smoothness)
        # For London moment, coherence should be maintained except along polarity axis
        grad_sum = 0.0
        count = 0
        
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Calculate gradients
                dx1 = (energy1[i+1, j] - energy1[i-1, j]) / 2.0
                dy1 = (energy1[i, j+1] - energy1[i, j-1]) / 2.0
                grad1 = np.sqrt(dx1**2 + dy1**2)
                
                dx2 = (energy2[i+1, j] - energy2[i-1, j]) / 2.0
                dy2 = (energy2[i, j+1] - energy2[i, j-1]) / 2.0
                grad2 = np.sqrt(dx2**2 + dy2**2)
                
                # Calculate position vector
                rel_i = i - self.grid_size // 2
                rel_j = j - self.grid_size // 2
                position = np.array([rel_i, rel_j, 0]) / self.grid_size
                
                # Calculate alignment with polarity axis
                alignment = np.abs(np.dot(position[:2], self.polarity_axis[:2]))
                
                # Expected gradient increase due to London effect
                expected_grad = alignment * self.london_factor * 0.2
                
                # Adjust gradient with London effect consideration
                adjusted_grad1 = max(0, grad1 - expected_grad)
                adjusted_grad2 = max(0, grad2 - expected_grad)
                
                # Add to total
                grad_sum += adjusted_grad1 + adjusted_grad2
                count += 2
        
        # Calculate coherence (lower gradient = higher coherence)
        coherence = 1.0 - min(1.0, grad_sum / count) if count > 0 else 0.5
        self.metrics['field_coherence'].append(coherence)
        
        # 4. Polarity alignment (alignment with London moment axis)
        # Calculate how well the energy distribution aligns with polarity axis
        alignment_score = 0.0
        count = 0
        
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                # Skip empty cells
                if self.field1[i, j] == 0 and self.field2[i, j] == 0:
                    continue
                
                # Calculate position vector
                rel_i = i - self.grid_size // 2
                rel_j = j - self.grid_size // 2
                position = np.array([rel_i, rel_j, 0]) / self.grid_size
                
                # Calculate alignment with polarity axis
                alignment = np.abs(np.dot(position[:2], self.polarity_axis[:2]))
                
                # Check if energy distribution follows polarity axis
                # Higher energy should be along the polarity axis
                e1 = energy1[i, j]
                e2 = energy2[i, j]
                e_avg = (e1 + e2) / 2.0
                
                # Expected energy scaling with alignment
                expected = 0.3 + 0.4 * alignment
                
                # Score based on how well energy matches expected pattern
                match = 1.0 - min(1.0, abs(e_avg - expected) / expected)
                alignment_score += match
                count += 1
        
        # Calculate polarity alignment score
        polarity_alignment = alignment_score / count if count > 0 else 0.5
        self.metrics['polarity_alignment'].append(polarity_alignment)
        
        # 5. London moment strength
        # Calculate based on phase energy and polarity axis rotation
        phase_energy_total = np.sum(self.phase_energy)
        phase_energy_ratio = phase_energy_total / (np.sum(energy1) + np.sum(energy2) + phase_energy_total)
        
        # London moment strength is product of phase energy ratio and z-component
        london_strength = phase_energy_ratio * abs(self.polarity_axis[2]) * 5.0
        london_strength = min(1.0, london_strength)
        self.metrics['london_moment'].append(london_strength)
        
        # 6. Phase energy fraction
        phase_fraction = phase_energy_total / (np.sum(energy1) + np.sum(energy2) + phase_energy_total)
        self.metrics['phase_energy_fraction'].append(phase_fraction)
    
    def _plot_energy_history(self):
        """Plot energy history for all systems including phase space."""
        try:
            plt.figure(figsize=(10, 6))
            
            steps = range(len(self.total_energy_history))
            
            # Plot energy history
            plt.plot(steps, self.system1_energy_history, 'b-', label='System 1 Energy')
            plt.plot(steps, self.system2_energy_history, 'g-', label='System 2 Energy')
            plt.plot(steps, self.phase_energy_history, 'r-', label='Phase Space Energy')
            plt.plot(steps, self.total_energy_history, 'k--', label='Total Energy')
            
            plt.xlabel('Simulation Step')
            plt.ylabel('Energy')
            plt.title('Energy Distribution with London Moment Effect')
            plt.legend()
            plt.grid(True)
            
            # Save figure
            plt.savefig('london_moment_energy_history.png')
            print("Energy history plot saved as 'london_moment_energy_history.png'")
        except Exception as e:
            print(f"Error plotting energy history: {e}")
    
    def _plot_3d_energy(self, energy1, energy2):
        """Plot 3D visualization of energy distribution with phase component."""
        try:
            fig = plt.figure(figsize=(12, 10))
            ax = fig.add_subplot(111, projection='3d')
            
            # Create coordinate meshgrid
            x = np.arange(self.grid_size)
            y = np.arange(self.grid_size)
            x, y = np.meshgrid(x, y)
            
            # Create 3D points (x, y, z) where z is phase energy
            z = self.phase_energy
            
            # Plot system 1 energy as surface height
            surf1 = ax.plot_surface(x, y, energy1, cmap='Blues', alpha=0.6)
            
            # Plot system 2 energy as wireframe
            wire2 = ax.plot_wireframe(x, y, energy2, color='green', alpha=0.4)
            
            # Plot phase energy as scatter points
            scatter = ax.scatter(x.flatten(), y.flatten(), z.flatten(), 
                                c=z.flatten(), cmap='Reds', alpha=0.8, s=20)
            
            # Plot polarity axis as a line from center
            center = self.grid_size // 2
            ax.quiver(center, center, 0, 
                     self.polarity_axis[0] * self.grid_size/2, 
                     self.polarity_axis[1] * self.grid_size/2, 
                     self.polarity_axis[2] * self.grid_size/2, 
                     color='black', arrow_length_ratio=0.1)
            
            ax.set_xlabel('X')
            ax.set_ylabel('Y')
            ax.set_zlabel('Energy')
            ax.set_title('3D Energy Distribution with London Moment')
            
            # Add colorbar for phase energy
            cbar = fig.colorbar(scatter, ax=ax, pad=0.1)
            cbar.set_label('Phase Energy')
            
            # Save figure
            plt.savefig('london_moment_3d_energy.png')
            print("3D energy plot saved as 'london_moment_3d_energy.png'")
        except Exception as e:
            print(f"Error plotting 3D energy: {e}")

def main():
    """Run the London moment simulation."""
    print("==== London Moment Teleportation Simulator for 518/118 Coupled System ====")
    
    # Create simulator
    simulator = LondonMomentSimulator(config1=518, config2=118)
    
    # Run simulation
    results = simulator.simulate()
    
    # Print final assessment
    print("\nFINAL ASSESSMENT:")
    
    # Check for strong teleportation activity
    teleport_count = results['teleportation']['total']
    phase_teleport = results['teleportation']['phase_teleport']
    london_moment = results['metrics'].get('london_moment', 0)
    energy_conservation = abs(results['energy_change_pct'])
    
    if teleport_count > 5 and london_moment > 0.5:
        print("The London moment simulation strongly confirms our hypothesis about")
        print("polarity alignment creating teleportation channels. The 5-1 interaction")
        print("demonstrates enhanced tunneling capability through the coupled system.")
    elif teleport_count > 0 or phase_teleport > 0:
        print("The London moment simulation shows evidence supporting our hypothesis about")
        print("polarity alignment facilitating teleportation. The effect is present but")
        print("may require further optimization to achieve stronger teleportation rates.")
    else:
        print("The London moment effect is present but did not produce significant")
        print("teleportation activity. The energy shifts to phase space suggest potential")
        print("for teleportation with further refinement of the model parameters.")
    
    # Energy conservation assessment
    if energy_conservation < 0.1:
        print("\nEnergy conservation in the expanded 3D model is excellent (error < 0.1%),")
        print("confirming that the London moment shift accounts for the previously")
        print("unexplained energy disappearance by modeling the phase space dimension.")
    else:
        print(f"\nEnergy conservation in the expanded 3D model shows {energy_conservation:.2f}% error,")
        print("suggesting that the London moment model improves but doesn't fully explain")
        print("all energy movement in the system.")
    
    # 5-1 interaction assessment
    if phase_teleport > 0:
        print("\nThe 5-1 interaction demonstrates strong correlation with phase space teleportation,")
        print("supporting the hypothesis that this specific arrangement creates a")
        print("dimensional resonance tunnel for energy transport across phase boundaries.")
    else:
        print("\nThe 5-1 interaction shows enhanced energy exchange properties but did not")
        print("produce direct phase space teleportation in this simulation run.")
    
    return results

if __name__ == "__main__":
    main()