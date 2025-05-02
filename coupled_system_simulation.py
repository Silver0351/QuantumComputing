"""
Coupled System Simulation: 518/118 Configuration

This script tests the coupled 518/118 element system to validate theoretical predictions
about enhanced tunneling, symmetry, stability, and polarity balance.

The simulation extends our existing framework to handle dual-system interactions
and measure the properties of the coupled field distributions.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import pandas as pd
from scipy.fft import fft, ifft
import time
import os
from datetime import datetime

# Ensure we have directories for results
if not os.path.exists('coupled_simulation_results'):
    os.makedirs('coupled_simulation_results')

class CoupledSystemSimulator:
    """
    Simulator for testing coupled element systems with different configurations.
    Specifically designed to test 518/118 and other similar configurations.
    """
    
    def __init__(self, config1_elements=518, config2_elements=118, 
                 simulation_time=500, coupling_strength=0.42):
        """
        Initialize the coupled system simulator.
        
        Args:
            config1_elements: Number of elements in the first configuration
            config2_elements: Number of elements in the second configuration
            simulation_time: Number of time steps to simulate
            coupling_strength: Strength of coupling between the systems (0-1)
        """
        self.config1_elements = config1_elements
        self.config2_elements = config2_elements
        self.simulation_time = simulation_time
        self.coupling_strength = coupling_strength
        
        # Digital root calculations
        self.config1_dr = self._digital_root(config1_elements)
        self.config2_dr = self._digital_root(config2_elements)
        self.total_elements = config1_elements + config2_elements
        self.total_dr = self._digital_root(self.total_elements)
        
        # Track teleportation events
        self.teleportation_events = []
        
        # Initialize systems
        self._initialize_systems()
        
        # Space for results
        self.results = {
            'stability': [],
            'symmetry': [],
            'tunneling_activity': [],
            'field_coherence': [],
            'teleportation_count': [],
            'resonance_quality': [],
            'polarity_balance': []
        }
        
        print(f"Initialized coupled system simulator:")
        print(f"System 1: {config1_elements} elements (DR={self.config1_dr})")
        print(f"System 2: {config2_elements} elements (DR={self.config2_dr})")
        print(f"Total: {self.total_elements} elements (DR={self.total_dr})")
        print(f"Coupling strength: {coupling_strength}")
        
    def _digital_root(self, n):
        """Calculate the digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _is_tesla_node(self, n):
        """Check if a number is a Tesla node (3, 6, 9)."""
        return self._digital_root(n) in [3, 6, 9]
    
    def _initialize_systems(self):
        """Initialize both systems with optimized element distributions."""
        
        # For 518 configuration
        self.config1_distribution = self._generate_element_distribution(
            self.config1_elements, 
            middle_digit=1
        )
        
        # For 118 configuration
        self.config2_distribution = self._generate_element_distribution(
            self.config2_elements,
            middle_digit=1
        )
        
        # Initialize field matrices (100x100 grid for each system)
        self.grid_size = 100
        self.field1 = np.zeros((self.grid_size, self.grid_size))
        self.field2 = np.zeros((self.grid_size, self.grid_size))
        
        # Initialize element positions
        self.positions1 = self._calculate_element_positions(self.config1_elements)
        self.positions2 = self._calculate_element_positions(self.config2_elements)
        
        # Place elements in the fields
        self._place_elements()
        
        # Initialize coupling pathways
        self.coupling_pathways = self._initialize_coupling_pathways()
        
    def _generate_element_distribution(self, element_count, middle_digit):
        """
        Generate an optimal distribution of elements across digital roots.
        Customized based on whether we're using a X1Y or X5Y configuration.
        """
        distribution = {}
        
        # Define base distribution percentages by digital root
        if middle_digit == 1:
            # X1Y configuration
            percentages = {
                1: 0.07,  # Hypernodes
                2: 0.07,  # Harmonic stabilizers
                3: 0.05,  # Tesla nodes - efficiency
                4: 0.24,  # Binary pathway
                5: 0.24,  # Golden ratio pathway
                6: 0.05,  # Tesla nodes - OAM
                7: 0.07,  # Prime field generators
                8: 0.07,  # Binary initiators
                9: 0.14   # Tesla nodes - anchors
            }
        else:  # middle_digit == 5
            # X5Y configuration
            percentages = {
                1: 0.07,  # Hypernodes
                2: 0.07,  # Harmonic stabilizers
                3: 0.05,  # Tesla nodes - efficiency
                4: 0.22,  # Binary pathway (slightly reduced)
                5: 0.26,  # Golden ratio pathway (slightly increased)
                6: 0.05,  # Tesla nodes - OAM
                7: 0.07,  # Prime field generators
                8: 0.07,  # Binary initiators
                9: 0.14   # Tesla nodes - anchors
            }
        
        # Calculate element counts by digital root
        remaining = element_count
        for dr in range(1, 9):
            count = int(element_count * percentages[dr])
            distribution[dr] = count
            remaining -= count
        
        # Assign remaining elements to DR=9
        distribution[9] = remaining
        
        return distribution
        
    def _calculate_element_positions(self, element_count):
        """
        Calculate positions for elements in an optimized geometric arrangement.
        Uses a spiral pattern centered in the field.
        """
        positions = []
        center = self.grid_size // 2
        
        # Parameters for spiral
        a = 0.1  # Controls spacing
        b = 0.2  # Controls rate of spiral
        
        for i in range(element_count):
            # Spiral equation in polar coordinates
            theta = i * b
            r = a * theta
            
            # Convert to cartesian coordinates
            x = int(center + r * np.cos(theta))
            y = int(center + r * np.sin(theta))
            
            # Ensure within bounds
            x = max(0, min(self.grid_size-1, x))
            y = max(0, min(self.grid_size-1, y))
            
            positions.append((x, y))
            
        return positions
    
    def _place_elements(self):
        """Place elements in the field grids according to calculated positions."""
        # Place elements for system 1
        element_index = 0
        for dr, count in self.config1_distribution.items():
            for _ in range(count):
                if element_index < len(self.positions1):
                    x, y = self.positions1[element_index]
                    self.field1[x, y] = dr  # Set field value to digital root
                    element_index += 1
        
        # Place elements for system 2
        element_index = 0
        for dr, count in self.config2_distribution.items():
            for _ in range(count):
                if element_index < len(self.positions2):
                    x, y = self.positions2[element_index]
                    self.field2[x, y] = dr  # Set field value to digital root
                    element_index += 1
    
    def _initialize_coupling_pathways(self):
        """Initialize quantum tunneling pathways between the two systems."""
        pathways = []
        
        # Find corresponding elements in both systems (same digital root)
        for dr in range(1, 10):
            system1_positions = [(x, y) for x in range(self.grid_size) 
                               for y in range(self.grid_size) 
                               if self.field1[x, y] == dr]
            
            system2_positions = [(x, y) for x in range(self.grid_size) 
                               for y in range(self.grid_size) 
                               if self.field2[x, y] == dr]
            
            # Create pathways between elements with same digital root
            # Prioritize connecting Tesla nodes (3,6,9)
            if dr in [3, 6, 9]:
                # Connect all Tesla nodes
                for pos1 in system1_positions:
                    for pos2 in system2_positions:
                        pathways.append((pos1, pos2, 1.0))  # Full strength for Tesla nodes
            else:
                # For non-Tesla nodes, connect nearest pairs
                for pos1 in system1_positions:
                    if system2_positions:
                        # Find nearest element in system 2
                        nearest = min(system2_positions, 
                                     key=lambda pos: ((pos[0]-pos1[0])**2 + (pos[1]-pos1[1])**2)**0.5)
                        # Connection strength varies by digital root
                        strength = 0.8 if dr in [1, 5] else 0.6  # Stronger for DR=1,5
                        pathways.append((pos1, nearest, strength))
        
        return pathways
    
    def simulate(self):
        """Run the full simulation of the coupled systems."""
        print(f"Starting simulation for {self.simulation_time} time steps...")
        start_time = time.time()
        
        # Initialize energy values
        energy1 = np.zeros_like(self.field1, dtype=float)
        energy2 = np.zeros_like(self.field2, dtype=float)
        
        # Set initial energy at element positions
        for x, y in self.positions1:
            dr = self.field1[x, y]
            energy1[x, y] = dr / 9.0  # Normalize by maximum digital root
            
        for x, y in self.positions2:
            dr = self.field2[x, y]
            energy2[x, y] = dr / 9.0  # Normalize by maximum digital root
        
        # Track metrics over time
        stability_values = []
        symmetry_values = []
        tunneling_values = []
        coherence_values = []
        teleportation_counts = []
        resonance_values = []
        polarity_values = []
        
        # For visualization of field evolution
        field_snapshots1 = []
        field_snapshots2 = []
        snapshot_times = [0, self.simulation_time//4, self.simulation_time//2, 
                          3*self.simulation_time//4, self.simulation_time-1]
        
        # Main simulation loop
        for t in range(self.simulation_time):
            # Progress indicator
            if t % 50 == 0:
                print(f"Step {t}/{self.simulation_time} ({t/self.simulation_time*100:.1f}%)")
                
            # Store snapshots for visualization
            if t in snapshot_times:
                field_snapshots1.append(energy1.copy())
                field_snapshots2.append(energy2.copy())
            
            # 1. Update energy propagation within each system
            energy1 = self._propagate_energy(energy1, self.field1)
            energy2 = self._propagate_energy(energy2, self.field2)
            
            # 2. Handle quantum tunneling between systems
            energy1, energy2, tunneling_count = self._process_tunneling(energy1, energy2)
            
            # 3. Check for teleportation events
            teleport_count = self._detect_teleportation(energy1, energy2, t)
            
            # 4. Calculate metrics for this step
            stability = self._calculate_stability(energy1, energy2)
            symmetry = self._calculate_symmetry(energy1, energy2)
            coherence = self._calculate_field_coherence(energy1, energy2)
            resonance = self._calculate_resonance_quality(energy1, energy2)
            polarity = self._calculate_polarity_balance(energy1, energy2)
            
            # Store metrics
            stability_values.append(stability)
            symmetry_values.append(symmetry)
            tunneling_values.append(tunneling_count / len(self.coupling_pathways))
            coherence_values.append(coherence)
            teleportation_counts.append(teleport_count)
            resonance_values.append(resonance)
            polarity_values.append(polarity)
        
        # Calculate final results (average of last 100 steps to avoid initialization effects)
        self.results['stability'] = np.mean(stability_values[-100:])
        self.results['symmetry'] = np.mean(symmetry_values[-100:])
        self.results['tunneling_activity'] = np.mean(tunneling_values[-100:])
        self.results['field_coherence'] = np.mean(coherence_values[-100:])
        self.results['teleportation_count'] = sum(teleportation_counts)
        self.results['resonance_quality'] = np.mean(resonance_values[-100:])
        self.results['polarity_balance'] = np.mean(polarity_values[-100:])
        
        # Calculate directional preference for teleportation
        system1_to_2 = sum(1 for event in self.teleportation_events if event['direction'] == '1->2')
        system2_to_1 = sum(1 for event in self.teleportation_events if event['direction'] == '2->1')
        if self.teleportation_events:
            self.results['teleportation_1to2_percent'] = system1_to_2 / len(self.teleportation_events) * 100
            self.results['teleportation_2to1_percent'] = system2_to_1 / len(self.teleportation_events) * 100
        
        # Create and save visualizations
        self._visualize_fields(field_snapshots1, field_snapshots2, snapshot_times)
        self._visualize_metrics(stability_values, symmetry_values, tunneling_values, 
                               coherence_values, teleportation_counts, resonance_values,
                               polarity_values)
        self._visualize_teleportation()
        
        elapsed = time.time() - start_time
        print(f"Simulation completed in {elapsed:.2f} seconds")
        print(f"Total teleportation events: {self.results['teleportation_count']}")
        
        # Return key results
        return self.results
    
    def _propagate_energy(self, energy, field):
        """Propagate energy within a single system according to field values."""
        # Create energy diffusion kernel
        kernel = np.array([[0.05, 0.1, 0.05], 
                           [0.1, 0.4, 0.1], 
                           [0.05, 0.1, 0.05]])
        
        # Apply convolution for energy diffusion
        new_energy = np.zeros_like(energy)
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Extract 3x3 neighborhood
                neighborhood = energy[i-1:i+2, j-1:j+2]
                # Apply kernel
                new_energy[i, j] = np.sum(neighborhood * kernel)
                
                # Enhance propagation for Tesla nodes
                if field[i, j] in [3, 6, 9]:
                    new_energy[i, j] *= 1.2
                
                # Enhance propagation for golden ratio pathway
                if field[i, j] == 5:
                    new_energy[i, j] *= 1.15
                    
                # Dimensional anchoring effect for DR=1
                if field[i, j] == 1:
                    new_energy[i, j] *= 1.1
        
        return new_energy
    
    def _process_tunneling(self, energy1, energy2):
        """Process quantum tunneling between the two systems."""
        tunneling_count = 0
        
        # Copy energies to avoid interference during processing
        new_energy1 = energy1.copy()
        new_energy2 = energy2.copy()
        
        # Process each tunneling pathway
        for pos1, pos2, strength in self.coupling_pathways:
            x1, y1 = pos1
            x2, y2 = pos2
            
            # Calculate energy gradient
            energy_diff = energy1[x1, y1] - energy2[x2, y2]
            
            # Energy flows from higher to lower, scaled by coupling strength and pathway strength
            if abs(energy_diff) > 0.01:  # Minimum threshold for tunneling
                transfer = energy_diff * self.coupling_strength * strength * 0.2
                
                # Apply transfers
                new_energy1[x1, y1] -= transfer
                new_energy2[x2, y2] += transfer
                
                tunneling_count += 1
        
        return new_energy1, new_energy2, tunneling_count
    
    def _detect_teleportation(self, energy1, energy2, time_step):
        """Detect teleportation events between the systems."""
        teleport_count = 0
        teleport_threshold = 0.1  # Minimum energy change to qualify as teleportation
        
        # Check for energy disappearance in system 1 and appearance in system 2
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Only check cells containing hypernodes (DR=1)
                if self.field1[i, j] == 1 and self.field2[i, j] == 1:
                    # Energy decrease in system 1 and increase in system 2 (beyond normal diffusion)
                    energy_change1 = energy1[i, j] - self._local_average(energy1, i, j)
                    energy_change2 = energy2[i, j] - self._local_average(energy2, i, j)
                    
                    # Check for teleportation from system 1 to 2
                    if energy_change1 < -teleport_threshold and energy_change2 > teleport_threshold:
                        self.teleportation_events.append({
                            'time': time_step,
                            'position': (i, j),
                            'direction': '1->2',
                            'magnitude': abs(energy_change1)
                        })
                        teleport_count += 1
                    
                    # Check for teleportation from system 2 to 1
                    elif energy_change1 > teleport_threshold and energy_change2 < -teleport_threshold:
                        self.teleportation_events.append({
                            'time': time_step,
                            'position': (i, j),
                            'direction': '2->1',
                            'magnitude': abs(energy_change2)
                        })
                        teleport_count += 1
        
        return teleport_count
    
    def _local_average(self, energy, i, j):
        """Calculate local average energy excluding the center cell."""
        neighborhood = energy[i-1:i+2, j-1:j+2].copy()
        # Zero out center to exclude it
        neighborhood[1, 1] = 0
        return np.sum(neighborhood) / 8.0  # Average of 8 surrounding cells
    
    def _calculate_stability(self, energy1, energy2):
        """Calculate stability metric for the coupled system."""
        # Stability is measured by consistency of energy distribution
        energy1_std = np.std(energy1)
        energy2_std = np.std(energy2)
        
        # Lower standard deviation = higher stability
        # Normalize to 0-1 scale where 1 is most stable
        stability = 1.0 - min(1.0, (energy1_std + energy2_std) / 2.0)
        
        return stability
    
    def _calculate_symmetry(self, energy1, energy2):
        """Calculate symmetry metric for the coupled system."""
        # Check rotational symmetry around center
        center = self.grid_size // 2
        
        # Sample points at equal distances from center but different angles
        r = self.grid_size // 4  # Radius for sampling
        angles = np.linspace(0, 2*np.pi, 8, endpoint=False)  # 8 sample points
        
        # Get sample points
        samples1 = []
        samples2 = []
        for angle in angles:
            x = int(center + r * np.cos(angle))
            y = int(center + r * np.sin(angle))
            if 0 <= x < self.grid_size and 0 <= y < self.grid_size:
                samples1.append(energy1[x, y])
                samples2.append(energy2[x, y])
        
        # Calculate symmetry as inverse of standard deviation of samples
        # Higher standard deviation = lower symmetry
        if samples1 and samples2:
            sym1 = 1.0 - min(1.0, np.std(samples1))
            sym2 = 1.0 - min(1.0, np.std(samples2))
            return (sym1 + sym2) / 2.0
        else:
            return 0.0
    
    def _calculate_field_coherence(self, energy1, energy2):
        """Calculate field coherence metric."""
        # Use Fourier transform to analyze frequency components
        fft1 = fft(energy1.flatten())
        fft2 = fft(energy2.flatten())
        
        # Calculate power spectrum
        power1 = np.abs(fft1)**2
        power2 = np.abs(fft2)**2
        
        # Coherence is measured by concentration of power in lower frequencies
        # More concentration = more coherence
        total_power1 = np.sum(power1)
        total_power2 = np.sum(power2)
        
        # Avoid division by zero
        if total_power1 > 0 and total_power2 > 0:
            # Calculate percentage of power in lower 10% of frequencies
            low_freq_power1 = np.sum(power1[:len(power1)//10]) / total_power1
            low_freq_power2 = np.sum(power2[:len(power2)//10]) / total_power2
            
            # Average coherence between both systems
            coherence = (low_freq_power1 + low_freq_power2) / 2.0
            return coherence
        else:
            return 0.0
    
    def _calculate_resonance_quality(self, energy1, energy2):
        """Calculate resonance quality between the two systems."""
        # Resonance quality measures how well the energy patterns in both systems align
        # We use correlation coefficient between the two energy patterns
        flat1 = energy1.flatten()
        flat2 = energy2.flatten()
        
        # Calculate Pearson correlation coefficient
        correlation = np.corrcoef(flat1, flat2)[0, 1]
        
        # Convert to 0-1 scale where 1 is perfect resonance
        # Absolute value because negative correlation is also a form of resonance
        resonance = (abs(correlation) + 1) / 2.0
        
        return resonance
    
    def _calculate_polarity_balance(self, energy1, energy2):
        """Calculate polarity balance between the two systems."""
        # Polarity balance measures how well the systems complement each other
        # Perfect balance is when energy distribution in system 1 complements system 2
        
        # Calculate total energy in each system
        total1 = np.sum(energy1)
        total2 = np.sum(energy2)
        
        # Calculate balance ratio (should be close to golden ratio for optimal balance)
        ratio = max(total1, total2) / min(total1, total2) if min(total1, total2) > 0 else 0
        
        # Perfect balance is when ratio equals golden ratio (1.618...)
        golden_ratio = (1 + np.sqrt(5)) / 2
        
        # Convert to 0-1 scale where 1 is perfect balance
        # Balance decreases as ratio deviates from golden ratio
        balance = 1.0 - min(1.0, abs(ratio - golden_ratio) / golden_ratio)
        
        return balance
    
    def _visualize_fields(self, snapshots1, snapshots2, snapshot_times):
        """Create visualization of field evolution over time."""
        if not snapshots1 or not snapshots2:
            return
            
        fig, axes = plt.subplots(2, len(snapshots1), figsize=(4*len(snapshots1), 8))
        
        # Custom colormap that highlights Tesla nodes
        cmap = plt.cm.viridis
        
        for i, (snap1, snap2, t) in enumerate(zip(snapshots1, snapshots2, snapshot_times)):
            # System 1
            im1 = axes[0, i].imshow(snap1, cmap=cmap)
            axes[0, i].set_title(f"System 1 (t={t})")
            axes[0, i].axis('off')
            
            # System 2
            im2 = axes[1, i].imshow(snap2, cmap=cmap)
            axes[1, i].set_title(f"System 2 (t={t})")
            axes[1, i].axis('off')
        
        plt.colorbar(im1, ax=axes[0, :].ravel().tolist(), label='Energy Level')
        plt.colorbar(im2, ax=axes[1, :].ravel().tolist(), label='Energy Level')
        
        plt.tight_layout()
        plt.savefig(f"coupled_simulation_results/field_evolution_{self.config1_elements}_{self.config2_elements}.png", dpi=150)
        plt.close()
    
    def _visualize_metrics(self, stability, symmetry, tunneling, coherence, teleportation, resonance, polarity):
        """Visualize metrics evolution over time."""
        fig, axes = plt.subplots(3, 2, figsize=(12, 10))
        
        # Flatten for easier indexing
        axes = axes.flatten()
        
        time_steps = np.arange(len(stability))
        
        # Plot each metric
        axes[0].plot(time_steps, stability)
        axes[0].set_title('Stability')
        axes[0].set_xlabel('Time Step')
        axes[0].set_ylabel('Stability (0-1)')
        
        axes[1].plot(time_steps, symmetry)
        axes[1].set_title('Symmetry')
        axes[1].set_xlabel('Time Step')
        axes[1].set_ylabel('Symmetry (0-1)')
        
        axes[2].plot(time_steps, tunneling)
        axes[2].set_title('Tunneling Activity')
        axes[2].set_xlabel('Time Step')
        axes[2].set_ylabel('Active Tunnels (fraction)')
        
        axes[3].plot(time_steps, coherence)
        axes[3].set_title('Field Coherence')
        axes[3].set_xlabel('Time Step')
        axes[3].set_ylabel('Coherence (0-1)')
        
        # Teleportation counts need to be handled differently (cumulative)
        cumulative_teleport = np.cumsum(teleportation)
        axes[4].plot(time_steps, cumulative_teleport)
        axes[4].set_title('Cumulative Teleportation Events')
        axes[4].set_xlabel('Time Step')
        axes[4].set_ylabel('Number of Events')
        
        # Create a secondary axis for resonance and polarity
        ax5 = axes[5]
        ax5.plot(time_steps, resonance, 'b-', label='Resonance')
        ax5.set_xlabel('Time Step')
        ax5.set_ylabel('Resonance Quality (0-1)', color='b')
        ax5.tick_params(axis='y', labelcolor='b')
        
        ax5_twin = ax5.twinx()
        ax5_twin.plot(time_steps, polarity, 'r-', label='Polarity')
        ax5_twin.set_ylabel('Polarity Balance (0-1)', color='r')
        ax5_twin.tick_params(axis='y', labelcolor='r')
        
        ax5.set_title('Resonance & Polarity Balance')
        
        plt.tight_layout()
        plt.savefig(f"coupled_simulation_results/metrics_{self.config1_elements}_{self.config2_elements}.png", dpi=150)
        plt.close()
    
    def _visualize_teleportation(self):
        """Visualize teleportation events over time."""
        if not self.teleportation_events:
            return
            
        # Extract data
        times = [event['time'] for event in self.teleportation_events]
        magnitudes = [event['magnitude'] for event in self.teleportation_events]
        directions = [event['direction'] for event in self.teleportation_events]
        
        # Group by direction
        times_1to2 = [times[i] for i in range(len(times)) if directions[i] == '1->2']
        times_2to1 = [times[i] for i in range(len(times)) if directions[i] == '2->1']
        
        magnitudes_1to2 = [magnitudes[i] for i in range(len(times)) if directions[i] == '1->2']
        magnitudes_2to1 = [magnitudes[i] for i in range(len(times)) if directions[i] == '2->1']
        
        # Create figure
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Plot teleportation events
        ax.scatter(times_1to2, magnitudes_1to2, color='red', alpha=0.7, label='System 1 -> 2')
        ax.scatter(times_2to1, magnitudes_2to1, color='blue', alpha=0.7, label='System 2 -> 1')
        
        # Add trend lines
        if times_1to2:
            z1 = np.polyfit(times_1to2, magnitudes_1to2, 1)
            p1 = np.poly1d(z1)
            ax.plot(times_1to2, p1(times_1to2), "r--", alpha=0.7)
            
        if times_2to1:
            z2 = np.polyfit(times_2to1, magnitudes_2to1, 1)
            p2 = np.poly1d(z2)
            ax.plot(times_2to1, p2(times_2to1), "b--", alpha=0.7)
        
        # Calculate directional preference
        total = len(self.teleportation_events)
        count_1to2 = len(times_1to2)
        count_2to1 = len(times_2to1)
        
        preference_1to2 = count_1to2 / total * 100 if total > 0 else 0
        preference_2to1 = count_2to1 / total * 100 if total > 0 else 0
        
        ax.set_title(f'Teleportation Events (n={total})\n' +
                    f'System 1→2: {preference_1to2:.1f}%, System 2→1: {preference_2to1:.1f}%')
        ax.set_xlabel('Simulation Time Step')
        ax.set_ylabel('Teleportation Magnitude')
        ax.legend()
        
        plt.tight_layout()
        plt.savefig(f"coupled_simulation_results/teleportation_{self.config1_elements}_{self.config2_elements}.png", dpi=150)
        plt.close()
        
    def save_results(self):
        """Save simulation results to a CSV file."""
        # Create a DataFrame with results
        df = pd.DataFrame([self.results])
        
        # Add configuration details
        df['config1_elements'] = self.config1_elements
        df['config1_dr'] = self.config1_dr
        df['config2_elements'] = self.config2_elements
        df['config2_dr'] = self.config2_dr
        df['total_elements'] = self.total_elements
        df['total_dr'] = self.total_dr
        df['coupling_strength'] = self.coupling_strength
        df['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Save to CSV
        filename = f"coupled_simulation_results/results_{self.config1_elements}_{self.config2_elements}.csv"
        df.to_csv(filename, index=False)
        print(f"Results saved to {filename}")
        
        return df

def run_simulation():
    """Run the coupled system simulation and return results."""
    # Initialize simulator with 518/118 configuration
    simulator = CoupledSystemSimulator(
        config1_elements=518,
        config2_elements=118,
        simulation_time=500,  # Run for 500 time steps
        coupling_strength=0.42  # Moderate coupling
    )
    
    # Run simulation
    results = simulator.simulate()
    
    # Save results
    simulator.save_results()
    
    # Print summary
    print("\nSimulation Results Summary:")
    print(f"Configuration: {simulator.config1_elements}/{simulator.config2_elements} elements")
    print(f"Digital Roots: {simulator.config1_dr}/{simulator.config2_dr}")
    print("-" * 50)
    print(f"Stability: {results['stability']:.4f}")
    print(f"Symmetry: {results['symmetry']:.4f}")
    print(f"Field Coherence: {results['field_coherence']:.4f}")
    print(f"Tunneling Activity: {results['tunneling_activity']:.4f}")
    print(f"Resonance Quality: {results['resonance_quality']:.4f}")
    print(f"Polarity Balance: {results['polarity_balance']:.4f}")
    print(f"Total Teleportation Events: {results['teleportation_count']}")
    
    if 'teleportation_1to2_percent' in results:
        print(f"Teleportation Direction: {results['teleportation_1to2_percent']:.1f}% (1→2), "
              f"{results['teleportation_2to1_percent']:.1f}% (2→1)")
    
    return results

def compare_with_baseline():
    """Compare 518/118 configuration with baseline 108-element system."""
    print("Running 518/118 configuration simulation...")
    results_518_118 = run_simulation()
    
    # Compare with theoretical values for 108-element system
    baseline = {
        'stability': 0.89,
        'symmetry': 0.82,
        'field_coherence': 0.78,
        'tunneling_activity': 0.42,
        'teleportation_count': 124,
        'resonance_quality': 0.76,
        'polarity_balance': 0.72
    }
    
    print("\nComparison with 108-element baseline:")
    print("-" * 50)
    for metric in baseline:
        if metric in results_518_118:
            change = results_518_118[metric] / baseline[metric] - 1 if baseline[metric] > 0 else float('inf')
            print(f"{metric}: {results_518_118[metric]:.4f} (Baseline: {baseline[metric]:.4f}, "
                  f"Change: {change*100:+.1f}%)")
    
    # Create comparison chart
    metrics = list(baseline.keys())
    baseline_values = [baseline[m] for m in metrics]
    new_values = [results_518_118[m] for m in metrics if m in results_518_118]
    
    # Ensure equal length
    if len(new_values) < len(baseline_values):
        new_values.extend([0] * (len(baseline_values) - len(new_values)))
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    x = np.arange(len(metrics))
    width = 0.35
    
    ax.bar(x - width/2, baseline_values, width, label='108-Element Baseline')
    ax.bar(x + width/2, new_values, width, label='518/118 Configuration')
    
    ax.set_xticks(x)
    ax.set_xticklabels(metrics, rotation=45, ha='right')
    ax.legend()
    
    ax.set_title('Comparison: 518/118 vs 108-Element Baseline')
    ax.set_ylabel('Metric Value')
    
    plt.tight_layout()
    plt.savefig("coupled_simulation_results/comparison_chart.png", dpi=150)
    plt.close()
    
    return results_518_118, baseline

if __name__ == "__main__":
    # Run comparison
    compare_with_baseline()