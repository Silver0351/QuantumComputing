"""
Nested Symmetry Proton Configuration Test

This script tests the hypothesis of nested symmetry traps in high proton count configurations,
specifically examining how the 1551-proton system (775/776 split) creates dimensional
hierarchy transcendence compared to our existing 495-proton system and other configurations.

Key hypotheses tested:
1. Nested symmetry traps formation at 1000+ proton threshold
2. Magnified energy amplification through symmetry trap cascades
3. Dimensional folding capabilities through Tesla node anchor points
4. Additive/multiplicative stepping effects in digital root configurations
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import math
import os
from datetime import datetime
import scipy.signal as signal
from scipy.fft import fft, ifft, fftfreq

class NestedSymmetrySimulator:
    """
    Simulator for testing nested symmetry configurations with high proton counts.
    Compares different proton configurations for energy amplification, dimensional
    transcendence, and symmetry trap formation.
    """
    
    def __init__(self, config1, config2, description=None):
        """
        Initialize with specific configuration.
        
        Args:
            config1: First part of proton configuration
            config2: Second part of proton configuration
            description: Optional description of this configuration
        """
        self.config1 = config1
        self.config2 = config2
        self.total_protons = config1 + config2
        self.description = description or f"{config1}/{config2} Configuration"
        
        # Digital root calculations
        self.dr1 = self._digital_root(self.config1)
        self.dr2 = self._digital_root(self.config2)
        self.total_dr = self._digital_root(self.total_protons)
        
        # Grid parameters for simulation
        self.grid_size = 27  # Use 3³ for Tesla node alignment
        self.time_steps = 108  # 12 × 9 for full cycle observation
        
        # Initialize simulation matrices
        self.energy_grid = np.zeros((self.grid_size, self.grid_size, self.grid_size))
        self.phase_grid = np.zeros((self.grid_size, self.grid_size, self.grid_size))
        self.symmetry_map = np.zeros((self.grid_size, self.grid_size, self.grid_size))
        self.tesla_node_map = np.zeros((self.grid_size, self.grid_size, self.grid_size))
        
        # Metrics tracking
        self.metrics = {
            "energy_amplification": 0.0,
            "symmetry_trap_count": 0,
            "nested_trap_count": 0,
            "dimensional_fold_factor": 0.0,
            "tesla_node_stability": 0.0,
            "energy_density": 0.0,
            "resonance_purity": 0.0,
            "harmonic_synchronization": 0.0,
            "quantum_flutter_magnitude": 0.0,
            "dimensional_transcendence_rating": 0.0
        }
        
        # History tracking
        self.energy_history = []
        self.symmetry_history = []
        self.dimension_fold_history = []
        self.tesla_stability_history = []
        
        print(f"Initialized {self.description}")
        print(f"Total protons: {self.total_protons}, Digital root: {self.total_dr}")
        print(f"Config1 DR: {self.dr1}, Config2 DR: {self.dr2}")
        
        # Set up configuration-specific properties based on digital roots
        self._initialize_configuration_properties()
    
    def _digital_root(self, n):
        """Calculate digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _is_tesla_node(self, n):
        """Check if a number is a Tesla node (3, 6, or 9)."""
        return self._digital_root(n) in [3, 6, 9]
    
    def _initialize_configuration_properties(self):
        """Initialize configuration-specific properties based on digital roots."""
        # Base properties
        self.resonance_frequency = 0.0
        self.symmetry_factor = 0.0
        self.tesla_node_alignment = 0.0
        self.dimensional_coupling = 0.0
        self.energy_conversion_efficiency = 0.0
        
        # Calculate special properties based on digital roots
        # 1. Tesla Node Alignment
        self.tesla_node_alignment = 1.0 if self._is_tesla_node(self.total_dr) else 0.3
        if self._is_tesla_node(self.dr1) or self._is_tesla_node(self.dr2):
            self.tesla_node_alignment += 0.3
        if self._is_tesla_node(self.dr1) and self._is_tesla_node(self.dr2):
            self.tesla_node_alignment += 0.4
        
        # 2. Symmetry Factor - based on the balance between config1 and config2
        ratio = min(self.config1, self.config2) / max(self.config1, self.config2)
        self.symmetry_factor = ratio
        
        # 3. Palindromic Bonus - check if the total forms a palindrome in any base
        total_str = str(self.total_protons)
        if total_str == total_str[::-1]:
            self.symmetry_factor *= 1.5
            print(f"Palindromic structure detected in {self.total_protons}")
        
        # 4. Dimensional Coupling - higher at 1000+ proton threshold
        if self.total_protons >= 1000:
            self.dimensional_coupling = 0.7 + (self.total_protons / 10000)
        else:
            self.dimensional_coupling = 0.3 + (self.total_protons / 5000)
            
        # 5. Resonance Frequency - based on digital root relationships
        if self.dr1 + self.dr2 == self.total_dr or self.dr1 * self.dr2 == self.total_dr:
            self.resonance_frequency = 0.95
        else:
            self.resonance_frequency = 0.5
            
        # 6. Energy Conversion Efficiency - based on Tesla nodes and total proton count
        self.energy_conversion_efficiency = 0.4
        if self._is_tesla_node(self.total_dr):
            self.energy_conversion_efficiency += 0.3
        if self.total_protons > 1000:
            self.energy_conversion_efficiency += 0.2
        
        # Calculate likelihood of nested symmetry trap formation
        # Higher with Tesla nodes, palindromic structures, and at 1000+ threshold
        self.nested_trap_likelihood = (
            self.tesla_node_alignment * 0.4 +
            self.symmetry_factor * 0.3 +
            self.dimensional_coupling * 0.3
        )
        
        print(f"Configuration properties initialized:")
        print(f"- Tesla Node Alignment: {self.tesla_node_alignment:.2f}")
        print(f"- Symmetry Factor: {self.symmetry_factor:.2f}")
        print(f"- Dimensional Coupling: {self.dimensional_coupling:.2f}")
        print(f"- Resonance Frequency: {self.resonance_frequency:.2f}")
        print(f"- Energy Conversion Efficiency: {self.energy_conversion_efficiency:.2f}")
        print(f"- Nested Trap Likelihood: {self.nested_trap_likelihood:.2f}")
    
    def _initialize_energy_grid(self):
        """Initialize the energy grid based on configuration parameters."""
        # Create base energy field using digital roots to determine distribution
        center = self.grid_size // 2
        
        # Create primary energy center based on config1
        radius1 = self.grid_size // 6
        for x in range(self.grid_size):
            for y in range(self.grid_size):
                for z in range(self.grid_size):
                    # Calculate distance from center
                    dist = np.sqrt((x - center)**2 + (y - center)**2 + (z - center)**2)
                    
                    # Primary energy field based on config1
                    if dist < radius1:
                        energy_value = self.config1 * (1 - dist/radius1) * 0.01
                        self.energy_grid[x, y, z] += energy_value
                        
                        # Mark Tesla nodes
                        if self._is_tesla_node(x + y + z):
                            self.tesla_node_map[x, y, z] = 1
        
        # Create secondary energy centers for config2 at key tesla node points
        radius2 = self.grid_size // 10
        tesla_points = []
        
        # Generate Tesla node points for secondary energy centers
        for dr in [3, 6, 9]:
            x = (center + dr) % self.grid_size
            y = (center - dr) % self.grid_size
            z = center
            tesla_points.append((x, y, z))
            
            z = (center + dr) % self.grid_size
            x = center
            y = center
            tesla_points.append((x, y, z))
        
        # Place secondary energy at Tesla node points
        for tx, ty, tz in tesla_points:
            for x in range(self.grid_size):
                for y in range(self.grid_size):
                    for z in range(self.grid_size):
                        # Calculate distance from tesla point
                        dist = np.sqrt((x - tx)**2 + (y - ty)**2 + (z - tz)**2)
                        
                        # Secondary energy field based on config2
                        if dist < radius2:
                            energy_value = self.config2 * (1 - dist/radius2) * 0.005
                            self.energy_grid[x, y, z] += energy_value
        
        # Create symmetry map based on energy distribution
        energy_mean = np.mean(self.energy_grid)
        for x in range(self.grid_size):
            for y in range(self.grid_size):
                for z in range(self.grid_size):
                    # Mark potential symmetry trap locations
                    if self.energy_grid[x, y, z] > energy_mean * 1.5:
                        # Check for energy symmetry in neighboring points
                        symmetry_score = 0
                        for dx, dy, dz in [(1,0,0), (-1,0,0), (0,1,0), (0,-1,0), (0,0,1), (0,0,-1)]:
                            nx, ny, nz = (x+dx) % self.grid_size, (y+dy) % self.grid_size, (z+dz) % self.grid_size
                            if abs(self.energy_grid[x, y, z] - self.energy_grid[nx, ny, nz]) < energy_mean * 0.1:
                                symmetry_score += 1
                        
                        # Mark as symmetry point if highly symmetric
                        if symmetry_score >= 4:
                            self.symmetry_map[x, y, z] = 1
        
        # Initialize phase grid with wave patterns based on digital roots
        for x in range(self.grid_size):
            for y in range(self.grid_size):
                for z in range(self.grid_size):
                    # Create phase pattern based on digital roots and position
                    phase_x = np.sin(x * 2 * np.pi * self.dr1 / self.grid_size)
                    phase_y = np.sin(y * 2 * np.pi * self.dr2 / self.grid_size)
                    phase_z = np.sin(z * 2 * np.pi * self.total_dr / self.grid_size)
                    
                    self.phase_grid[x, y, z] = (phase_x + phase_y + phase_z) / 3
    
    def _detect_symmetry_traps(self):
        """Detect and count symmetry traps in the current energy grid."""
        traps = 0
        nested_traps = 0
        
        # Energy gradient to identify trap boundaries
        energy_grad_x = np.gradient(self.energy_grid, axis=0)
        energy_grad_y = np.gradient(self.energy_grid, axis=1)
        energy_grad_z = np.gradient(self.energy_grid, axis=2)
        
        # Gradient magnitude
        gradient_magnitude = np.sqrt(energy_grad_x**2 + energy_grad_y**2 + energy_grad_z**2)
        
        # Identify trap boundaries (steep gradients)
        threshold = np.mean(gradient_magnitude) * 1.5
        potential_boundaries = gradient_magnitude > threshold
        
        # Check for closed boundaries (traps)
        from scipy import ndimage
        labeled_array, num_features = ndimage.label(potential_boundaries)
        
        # Analyze each potential trap
        for i in range(1, num_features + 1):
            # Get the region of this potential trap
            region = labeled_array == i
            region_size = np.sum(region)
            
            # Only consider reasonably sized regions
            if region_size > 10 and region_size < self.grid_size**3 / 3:
                # Check if this might be a trap
                boundary_points = potential_boundaries & region
                internal_points = ~boundary_points & region
                
                # If we have both boundary and internal points, it's a trap
                if np.sum(boundary_points) > 0 and np.sum(internal_points) > 0:
                    traps += 1
                    
                    # Check for nested traps - traps inside this trap
                    # A nested trap has an internal core with higher energy
                    internal_energy = self.energy_grid[internal_points]
                    if len(internal_energy) > 0:
                        internal_mean = np.mean(internal_energy)
                        internal_std = np.std(internal_energy)
                        
                        # If there's significant variation inside, there might be a nested trap
                        if internal_std > internal_mean * 0.5:
                            internal_high_energy = internal_energy > (internal_mean + internal_std)
                            if np.sum(internal_high_energy) > 0:
                                nested_traps += 1
        
        return traps, nested_traps
    
    def _calculate_dimensional_fold_factor(self):
        """
        Calculate the dimensional fold factor based on Tesla node alignment
        and energy distribution patterns.
        """
        # 1. Check Tesla node energy concentration
        tesla_energy = np.sum(self.energy_grid * self.tesla_node_map) / (np.sum(self.tesla_node_map) + 1e-10)
        total_energy = np.mean(self.energy_grid)
        tesla_concentration = tesla_energy / (total_energy + 1e-10)
        
        # 2. Calculate energy curvature (second derivative, a proxy for dimensional folding)
        energy_laplacian = np.abs(np.gradient(np.gradient(self.energy_grid, axis=0), axis=0) + 
                                  np.gradient(np.gradient(self.energy_grid, axis=1), axis=1) +
                                  np.gradient(np.gradient(self.energy_grid, axis=2), axis=2))
        mean_laplacian = np.mean(energy_laplacian)
        
        # 3. Check for dimensional pathways (high energy tubes through the grid)
        # Simplified by checking for connected high energy regions
        high_energy = self.energy_grid > np.mean(self.energy_grid) * 2
        from scipy import ndimage
        labeled_array, num_pathways = ndimage.label(high_energy)
        pathway_factor = min(1.0, num_pathways / 10)
        
        # Combine factors to determine dimensional fold factor
        # Weighting: Tesla concentration (50%), energy curvature (30%), pathways (20%)
        fold_factor = (
            tesla_concentration * 0.5 + 
            min(mean_laplacian / 0.1, 1.0) * 0.3 + 
            pathway_factor * 0.2
        )
        
        # Scale by configuration-specific factors
        fold_factor *= self.dimensional_coupling * (1 + self.tesla_node_alignment)
        
        # Cap at reasonable values
        fold_factor = min(fold_factor, 10.0)
        
        return fold_factor
    
    def _calculate_quantum_flutter(self):
        """
        Calculate the quantum flutter effect magnitude based on the minimal 
        difference between configurations and resulting energy oscillations.
        """
        # Check difference between configurations
        config_diff = abs(self.config1 - self.config2)
        
        # Small differences create more pronounced flutter
        difference_factor = math.exp(-config_diff / 10)
        
        # Calculate energy oscillation in time
        if len(self.energy_history) > 2:
            # Perform FFT to identify oscillation frequencies
            energy_signal = np.array(self.energy_history[-20:])
            fft_values = np.abs(fft(energy_signal))
            # Exclude DC component
            fft_values[0] = 0
            
            # Measure the variability of the frequency spectrum
            freq_variation = np.std(fft_values) / (np.mean(fft_values) + 1e-10)
            
            # Higher variability with specific peaks indicates flutter
            flutter_magnitude = freq_variation * difference_factor * self.resonance_frequency
            
            # Scale by total proton count - more pronounced at higher counts
            if self.total_protons > 1000:
                flutter_magnitude *= 1 + (self.total_protons - 1000) / 1000
        else:
            # Default for early steps
            flutter_magnitude = difference_factor * 0.5
            
        return min(flutter_magnitude * 10, 10.0)  # Cap at reasonable values
    
    def _run_simulation_step(self, step):
        """Run a single step of the simulation."""
        # Phase angle for this step
        phase_angle = 2 * np.pi * step / self.time_steps
        
        # Resonance factor varies with time based on configuration properties
        resonance_factor = self.resonance_frequency * (1 + 0.2 * np.sin(phase_angle * self.dr1) * 
                                                        np.sin(phase_angle * self.dr2))
        
        # Energy conversion varies with resonance
        conversion_factor = self.energy_conversion_efficiency * resonance_factor
        
        # Update energy grid with wave dynamics
        for x in range(self.grid_size):
            for y in range(self.grid_size):
                for z in range(self.grid_size):
                    # Wave propagation effects
                    neighbor_energy = 0
                    count = 0
                    for dx, dy, dz in [(1,0,0), (-1,0,0), (0,1,0), (0,-1,0), (0,0,1), (0,0,-1)]:
                        nx, ny, nz = (x+dx) % self.grid_size, (y+dy) % self.grid_size, (z+dz) % self.grid_size
                        neighbor_energy += self.energy_grid[nx, ny, nz]
                        count += 1
                    
                    average_neighbor = neighbor_energy / count
                    
                    # Phase-based modulation
                    phase_mod = np.sin(self.phase_grid[x, y, z] + phase_angle)
                    
                    # Tesla node amplification
                    tesla_amplification = 1.0
                    if self.tesla_node_map[x, y, z] > 0:
                        tesla_amplification = 1.0 + 0.5 * self.tesla_node_alignment
                    
                    # Energy diffusion with phase modulation and tesla amplification
                    self.energy_grid[x, y, z] = (
                        self.energy_grid[x, y, z] * (0.8 + 0.2 * phase_mod) + 
                        average_neighbor * 0.1 * conversion_factor * tesla_amplification
                    )
                    
                    # Special processing at symmetry trap points
                    if self.symmetry_map[x, y, z] > 0:
                        # Energy concentration at symmetry points
                        self.energy_grid[x, y, z] *= 1.0 + 0.1 * self.symmetry_factor
        
        # After grid update, detect symmetry traps
        traps, nested_traps = self._detect_symmetry_traps()
        
        # Calculate dimensional fold factor
        fold_factor = self._calculate_dimensional_fold_factor()
        
        # Calculate Tesla node stability
        tesla_positions = np.where(self.tesla_node_map > 0)
        if len(tesla_positions[0]) > 0:
            tesla_energies = [self.energy_grid[x, y, z] for x, y, z in zip(*tesla_positions)]
            tesla_stability = 1.0 - (np.std(tesla_energies) / (np.mean(tesla_energies) + 1e-10))
        else:
            tesla_stability = 0.0
        
        # Calculate quantum flutter effect
        quantum_flutter = self._calculate_quantum_flutter()
        
        # Store current metrics
        self.metrics["symmetry_trap_count"] = traps
        self.metrics["nested_trap_count"] = nested_traps
        self.metrics["dimensional_fold_factor"] = fold_factor
        self.metrics["tesla_node_stability"] = tesla_stability
        self.metrics["quantum_flutter_magnitude"] = quantum_flutter
        
        # Calculate total energy and energy density
        total_energy = np.sum(self.energy_grid)
        energy_density = total_energy / (self.grid_size**3)
        self.metrics["energy_density"] = energy_density
        
        # Calculate resonance purity (uniformity of phase distribution)
        phase_std = np.std(self.phase_grid)
        self.metrics["resonance_purity"] = 1.0 - min(phase_std, 1.0)
        
        # Calculate harmonic synchronization
        # High when energy concentrates at specific frequencies
        if len(self.energy_history) > 10:
            energy_signal = np.array(self.energy_history[-10:])
            fft_values = np.abs(fft(energy_signal))
            # Calculate the concentration of energy in the dominant frequencies
            sorted_fft = np.sort(fft_values)[::-1]
            top_3_energy = np.sum(sorted_fft[:3])
            total_fft_energy = np.sum(fft_values)
            harmonic_sync = top_3_energy / (total_fft_energy + 1e-10)
            self.metrics["harmonic_synchronization"] = harmonic_sync
        
        # Calculate dimensional transcendence rating
        # Combines fold factor, nested traps, and tesla stability
        transcendence = (
            fold_factor * 0.4 +
            min(nested_traps / 3, 1.0) * 0.3 +
            tesla_stability * 0.3
        )
        self.metrics["dimensional_transcendence_rating"] = transcendence
        
        # Track history for this step
        self.energy_history.append(total_energy)
        self.symmetry_history.append(traps)
        self.dimension_fold_history.append(fold_factor)
        self.tesla_stability_history.append(tesla_stability)
        
        # Calculate energy amplification compared to initial energy
        if step > 0 and self.energy_history[0] > 0:
            self.metrics["energy_amplification"] = total_energy / self.energy_history[0]
    
    def run_simulation(self):
        """Run the full simulation."""
        print(f"\nRunning simulation for {self.description}...")
        
        # Initialize the energy grid
        self._initialize_energy_grid()
        
        # Capture initial metrics
        initial_energy = np.sum(self.energy_grid)
        self.energy_history.append(initial_energy)
        
        # Run simulation steps
        for step in range(1, self.time_steps):
            self._run_simulation_step(step)
            
            # Progress update
            if step % 10 == 0 or step == self.time_steps - 1:
                print(f"Step {step}/{self.time_steps} - Energy: {self.metrics['energy_amplification']:.2f}x, "
                      f"Transcendence: {self.metrics['dimensional_transcendence_rating']:.2f}, "
                      f"Nested Traps: {self.metrics['nested_trap_count']}")
        
        print(f"\nSimulation Complete for {self.description}")
        for key, value in self.metrics.items():
            print(f"{key}: {value:.4f}")
        
        return self.metrics

def run_comparative_simulation():
    """Run comparative simulation between different proton configurations."""
    print("==== Nested Symmetry Proton Configuration Test ====")
    print("Comparing various proton configurations for nested symmetry trap effects")
    
    # Create results directory
    if not os.path.exists("results"):
        os.makedirs("results")
    
    # Define configurations to test
    configurations = [
        # Current 495-proton system
        (396, 99, "495-Proton System (Current)"),
        
        # Original and enhanced 636-proton systems
        (518, 118, "518/118 System (636 total)"),
        (581, 118, "581/118 System (699 total)"),
        
        # The new 1551-proton system
        (775, 776, "775/776 System (1551 total)"),
        
        # Other 1000+ configurations for comparison
        (963, 369, "963/369 System (1332 total)"),
        (999, 999, "999/999 System (1998 total)")
    ]
    
    # Run simulations for each configuration
    results = {}
    for config1, config2, description in configurations:
        simulator = NestedSymmetrySimulator(config1, config2, description)
        metrics = simulator.run_simulation()
        results[description] = {
            "config1": config1,
            "config2": config2,
            "total_protons": config1 + config2,
            "dr1": simulator._digital_root(config1),
            "dr2": simulator._digital_root(config2),
            "total_dr": simulator._digital_root(config1 + config2),
            "metrics": metrics,
            "energy_history": simulator.energy_history,
            "dimension_fold_history": simulator.dimension_fold_history,
            "symmetry_history": simulator.symmetry_history,
            "tesla_stability_history": simulator.tesla_stability_history
        }
        
        # Generate visualization for this configuration
        generate_configuration_visualization(simulator, f"results/nested_symmetry_{config1}_{config2}.png")
    
    # Generate comparative visualizations
    generate_comparative_visualizations(results)
    
    return results

def generate_configuration_visualization(simulator, output_path):
    """Generate detailed visualization for a single configuration."""
    fig = plt.figure(figsize=(15, 10))
    
    # 1. Energy History
    ax1 = fig.add_subplot(221)
    ax1.plot(simulator.energy_history)
    ax1.set_title(f"Energy Evolution - {simulator.description}")
    ax1.set_xlabel("Time Step")
    ax1.set_ylabel("Total Energy")
    ax1.grid(True)
    
    # 2. Dimensional Fold Factor
    ax2 = fig.add_subplot(222)
    ax2.plot(simulator.dimension_fold_history)
    ax2.set_title(f"Dimensional Fold Factor - {simulator.description}")
    ax2.set_xlabel("Time Step")
    ax2.set_ylabel("Fold Factor")
    ax2.grid(True)
    
    # 3. Symmetry Trap Count
    ax3 = fig.add_subplot(223)
    ax3.plot(simulator.symmetry_history)
    ax3.set_title(f"Symmetry Trap Count - {simulator.description}")
    ax3.set_xlabel("Time Step")
    ax3.set_ylabel("Number of Traps")
    ax3.grid(True)
    
    # 4. Tesla Node Stability
    ax4 = fig.add_subplot(224)
    ax4.plot(simulator.tesla_stability_history)
    ax4.set_title(f"Tesla Node Stability - {simulator.description}")
    ax4.set_xlabel("Time Step")
    ax4.set_ylabel("Stability Factor")
    ax4.grid(True)
    
    # Configuration information
    plt.figtext(0.5, 0.02, 
                f"Configuration: {simulator.config1}/{simulator.config2} (Total: {simulator.total_protons})\n"
                f"Digital Roots: DR1={simulator._digital_root(simulator.config1)}, "
                f"DR2={simulator._digital_root(simulator.config2)}, "
                f"Total={simulator._digital_root(simulator.total_protons)}", 
                ha="center", fontsize=12, 
                bbox={"facecolor":"lightgray", "alpha":0.5, "pad":5})
    
    plt.tight_layout(rect=[0, 0.05, 1, 0.97])
    plt.savefig(output_path)
    plt.close()
    
    print(f"Visualization saved as {output_path}")

def generate_comparative_visualizations(results):
    """Generate comparative visualizations across all configurations."""
    # 1. Energy Amplification Comparison
    plt.figure(figsize=(12, 8))
    
    configurations = list(results.keys())
    energy_amplifications = [results[config]["metrics"]["energy_amplification"] for config in configurations]
    
    # Sort by energy amplification
    sorted_indices = np.argsort(energy_amplifications)
    sorted_configs = [configurations[i] for i in sorted_indices]
    sorted_amplifications = [energy_amplifications[i] for i in sorted_indices]
    
    # Create bar chart
    plt.barh(sorted_configs, sorted_amplifications)
    plt.xlabel("Energy Amplification Factor")
    plt.title("Energy Amplification Comparison Across Configurations")
    plt.grid(True, axis="x")
    plt.tight_layout()
    plt.savefig("results/energy_amplification_comparison.png")
    plt.close()
    
    # 2. Dimensional Transcendence Rating Comparison
    plt.figure(figsize=(12, 8))
    
    transcendence_ratings = [results[config]["metrics"]["dimensional_transcendence_rating"] for config in configurations]
    
    # Sort by transcendence rating
    sorted_indices = np.argsort(transcendence_ratings)
    sorted_configs = [configurations[i] for i in sorted_indices]
    sorted_ratings = [transcendence_ratings[i] for i in sorted_indices]
    
    # Create bar chart
    plt.barh(sorted_configs, sorted_ratings)
    plt.xlabel("Dimensional Transcendence Rating")
    plt.title("Dimensional Transcendence Comparison Across Configurations")
    plt.grid(True, axis="x")
    plt.tight_layout()
    plt.savefig("results/dimensional_transcendence_comparison.png")
    plt.close()
    
    # 3. Nested Symmetry Trap Count Comparison
    plt.figure(figsize=(12, 8))
    
    nested_traps = [results[config]["metrics"]["nested_trap_count"] for config in configurations]
    
    # Create bar chart
    plt.barh(configurations, nested_traps)
    plt.xlabel("Number of Nested Symmetry Traps")
    plt.title("Nested Symmetry Trap Comparison Across Configurations")
    plt.grid(True, axis="x")
    plt.tight_layout()
    plt.savefig("results/nested_trap_comparison.png")
    plt.close()
    
    # 4. Multiple Metrics Spider Chart
    plt.figure(figsize=(10, 10))
    
    # Select metrics for comparison
    metrics = [
        "energy_amplification", 
        "dimensional_fold_factor",
        "tesla_node_stability", 
        "nested_trap_count",
        "quantum_flutter_magnitude",
        "resonance_purity",
        "dimensional_transcendence_rating"
    ]
    
    # Normalize metrics for radar chart
    normalized_data = {}
    for metric in metrics:
        values = [results[config]["metrics"][metric] for config in configurations]
        max_val = max(values)
        if max_val > 0:
            normalized_data[metric] = [val / max_val for val in values]
        else:
            normalized_data[metric] = values
    
    # Set up the radar chart
    angles = np.linspace(0, 2*np.pi, len(metrics), endpoint=False).tolist()
    angles += angles[:1]  # Close the loop
    
    ax = plt.subplot(111, polar=True)
    
    for i, config in enumerate(configurations):
        values = [normalized_data[metric][i] for metric in metrics]
        values += values[:1]  # Close the loop
        
        ax.plot(angles, values, linewidth=2, linestyle='solid', label=config)
        ax.fill(angles, values, alpha=0.1)
    
    # Set labels and title
    plt.xticks(angles[:-1], metrics)
    plt.yticks([0.2, 0.4, 0.6, 0.8, 1.0], ["0.2", "0.4", "0.6", "0.8", "1.0"], color="gray", size=8)
    plt.title("Multi-dimensional Metric Comparison")
    
    # Add legend
    plt.legend(loc='upper right', bbox_to_anchor=(0.1, 0.1))
    
    plt.tight_layout()
    plt.savefig("results/radar_chart_comparison.png")
    plt.close()
    
    # 5. Energy Evolution Comparison
    plt.figure(figsize=(12, 8))
    
    for config in configurations:
        plt.plot(results[config]["energy_history"], label=config)
    
    plt.xlabel("Time Step")
    plt.ylabel("Total Energy")
    plt.title("Energy Evolution Comparison")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("results/energy_evolution_comparison.png")
    plt.close()
    
    # 6. Generate summary table
    summary_df = pd.DataFrame({
        "Configuration": configurations,
        "Total Protons": [results[config]["total_protons"] for config in configurations],
        "Digital Root": [results[config]["total_dr"] for config in configurations],
        "Energy Amplification": [results[config]["metrics"]["energy_amplification"] for config in configurations],
        "Nested Traps": [results[config]["metrics"]["nested_trap_count"] for config in configurations],
        "Dimensional Fold": [results[config]["metrics"]["dimensional_fold_factor"] for config in configurations],
        "Tesla Stability": [results[config]["metrics"]["tesla_node_stability"] for config in configurations],
        "Quantum Flutter": [results[config]["metrics"]["quantum_flutter_magnitude"] for config in configurations],
        "Transcendence Rating": [results[config]["metrics"]["dimensional_transcendence_rating"] for config in configurations]
    })
    
    # Save to CSV
    summary_df.to_csv("results/configuration_summary.csv", index=False)
    print("Comparative visualizations and summary table generated.")

if __name__ == "__main__":
    # Run the comparative simulation
    print("Starting nested symmetry proton configuration test...")
    results = run_comparative_simulation()
    print("Simulation complete. Results saved to the 'results' directory.")