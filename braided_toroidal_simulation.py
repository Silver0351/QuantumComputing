"""
Braided Toroidal Vortex Simulation with Dzhanibekov Effect

This module simulates a time-stepped logarithmic polarization shift of spectral lines 
to induce a Dzhanibekov effect in standing waves, creating a braided toroidal structure.
The simulation explores the application of the Tennis Racket Theorem to wave functions
rather than rigid bodies, and tests different Tesla patterns (including 6,9,6) for
their effect on system coherence and stability.

Key components:
1. Time-stepped logarithmic polarization shifts
2. Dzhanibekov effect simulation for wave functions
3. Tesla pattern variations (3,6,9 vs 6,9,6)
4. Toroidal braiding visualization
5. Comparative metrics against standard Digital Root 9 alignment
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import pandas as pd
from matplotlib import animation
from matplotlib.colors import LinearSegmentedColormap
import os
import sys
import time
import math
from scipy.integrate import solve_ivp
from scipy.spatial.transform import Rotation
from scipy.signal import hilbert

# Local imports - these will use relative imports if module is imported
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from toroidal_multi_tier_model import ToroidalMultiTierModel
from temporal_serial_logging import TemporalSerialLogger

class BraidedToroidalVortex:
    """
    Implementation of the braided toroidal vortex system using the
    Dzhanibekov effect on wave functions with time-stepped logarithmic
    polarization shifts.
    """
    
    def __init__(self, num_tiers=3, tier_resolution=9, tesla_pattern=[6,9,6], 
                 use_dr9_alignment=True, polarization_rate=0.01, 
                 dzhanibekov_threshold=0.3):
        """
        Initialize the braided toroidal vortex system.
        
        Args:
            num_tiers: Number of nested tiers in the toroidal structure
            tier_resolution: Resolution (number of nodes) per tier
            tesla_pattern: Tesla number pattern to use (e.g., [3,6,9] or [6,9,6])
            use_dr9_alignment: Whether to use Digital Root 9 alignment
            polarization_rate: Rate of polarization shift per time step
            dzhanibekov_threshold: Threshold for triggering Dzhanibekov flips
        """
        self.num_tiers = num_tiers
        self.tier_resolution = tier_resolution
        self.tesla_pattern = tesla_pattern
        self.use_dr9_alignment = use_dr9_alignment
        self.polarization_rate = polarization_rate
        self.dzhanibekov_threshold = dzhanibekov_threshold
        
        # Create underlying toroidal multi-tier model
        self.toroidal_model = ToroidalMultiTierModel(
            num_tiers=num_tiers,
            tier_resolution=tier_resolution,
            use_dr9_alignment=use_dr9_alignment
        )
        
        # Create temporal logger for state tracking
        self.temporal_logger = TemporalSerialLogger(
            dimensions=3,
            tier_count=num_tiers,
            use_toroidal_compression=True
        )
        
        # Initialize state variables
        self._initialize_system()
        
    def _initialize_system(self):
        """Initialize the system state variables"""
        # Initialize arrays to track braiding state
        self.braid_paths = [[] for _ in range(self.num_tiers)]
        self.polarization_states = np.zeros((self.num_tiers, self.tier_resolution))
        self.phase_angles = np.zeros((self.num_tiers, self.tier_resolution))
        self.energy_levels = np.ones((self.num_tiers, self.tier_resolution))
        
        # Create moment of inertia tensors for each node
        # Simulate the Dzhanibekov effect by making the middle moment of inertia
        # slightly different from the others
        self.moments_of_inertia = []
        for tier in range(self.num_tiers):
            tier_moments = []
            for node in range(self.tier_resolution):
                # Create principal moments that will exhibit the Dzhanibekov effect
                # Middle moment value is between the other two
                i1 = 1.0 + 0.1 * np.sin(2 * np.pi * node / self.tier_resolution)
                i2 = 2.0 + 0.1 * np.cos(2 * np.pi * node / self.tier_resolution)
                i3 = 3.0 + 0.1 * np.sin(2 * np.pi * (node + 2) / self.tier_resolution)
                tier_moments.append(np.diag([i1, i2, i3]))
            self.moments_of_inertia.append(tier_moments)
                
        # Initialize the angular velocities for each node
        self.angular_velocities = []
        for tier in range(self.num_tiers):
            tier_velocities = []
            for node in range(self.tier_resolution):
                # Start with rotation mainly around the intermediate axis to trigger the effect
                wx = 0.1 * np.sin(2 * np.pi * node / self.tier_resolution)
                wy = 1.0  # Primary rotation around y (intermediate axis)
                wz = 0.1 * np.cos(2 * np.pi * node / self.tier_resolution)
                tier_velocities.append(np.array([wx, wy, wz]))
            self.angular_velocities.append(tier_velocities)
            
        # Initialize orientations (as rotation matrices)
        self.orientations = []
        for tier in range(self.num_tiers):
            tier_orientations = []
            for node in range(self.tier_resolution):
                # Start with identity orientation
                tier_orientations.append(np.eye(3))
            self.orientations.append(tier_orientations)
            
        # Initialize braiding parameters
        self.braid_structure = self._initialize_braid_structure()
        
        # Metrics
        self.metrics = {
            'coherence_values': [],
            'energy_stability': [],
            'braiding_complexity': [],
            'dzhanibekov_events': 0,
            'polarization_flips': 0
        }
        
    def _initialize_braid_structure(self):
        """Initialize the braiding structure between nodes based on Tesla pattern"""
        braid_structure = []
        
        # Use the Tesla pattern to determine connections between tiers
        for i in range(len(self.tesla_pattern) - 1):
            current_tier = (self.tesla_pattern[i] % 9) // 3
            next_tier = (self.tesla_pattern[i+1] % 9) // 3
            
            # Ensure tier indices are within range
            current_tier = min(current_tier, self.num_tiers - 1)
            next_tier = min(next_tier, self.num_tiers - 1)
            
            # Create connections between nodes in adjacent tiers
            for node in range(self.tier_resolution):
                # Calculate which nodes in the next tier this node connects to
                # Based on the Tesla pattern
                connection_offset = (self.tesla_pattern[i] + node) % self.tier_resolution
                connected_node = (node + connection_offset) % self.tier_resolution
                
                braid_structure.append({
                    'source_tier': current_tier,
                    'source_node': node,
                    'target_tier': next_tier,
                    'target_node': connected_node,
                    'strength': self._calculate_connection_strength(
                        current_tier, node, next_tier, connected_node)
                })
        
        return braid_structure
    
    def _calculate_connection_strength(self, tier1, node1, tier2, node2):
        """Calculate the strength of connection between two nodes based on resonance"""
        # Use Tesla values as weights
        t1 = (tier1 + 1) * 3  # 3, 6, 9 for tiers 0, 1, 2
        t2 = (tier2 + 1) * 3  # 3, 6, 9 for tiers 0, 1, 2
        
        # Nodes that are aligned in a Tesla pattern have stronger connections
        if (node1 * t1) % 9 == (node2 * t2) % 9:
            return 1.0
        else:
            digital_root1 = (node1 + 1) % 9 if (node1 + 1) % 9 != 0 else 9
            digital_root2 = (node2 + 1) % 9 if (node2 + 1) % 9 != 0 else 9
            
            # Check if their digital roots form a Tesla pattern
            if digital_root1 in [3, 6, 9] and digital_root2 in [3, 6, 9]:
                return 0.8
            else:
                return 0.5
    
    def _digital_root(self, n):
        """Calculate the digital root of a number"""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _euler_equations(self, t, state, moment_tensor):
        """
        Implement Euler's equations for rigid body rotation
        to simulate the Dzhanibekov effect
        
        Args:
            t: Time variable (not used directly in autonomous system)
            state: Current angular velocity state [wx, wy, wz]
            moment_tensor: Moment of inertia tensor (diagonal)
            
        Returns:
            Derivatives of the angular velocities
        """
        wx, wy, wz = state
        Ix, Iy, Iz = np.diag(moment_tensor)
        
        # Euler's equations for torque-free motion
        wx_dot = (Iy - Iz) / Ix * wy * wz
        wy_dot = (Iz - Ix) / Iy * wz * wx
        wz_dot = (Ix - Iy) / Iz * wx * wy
        
        return [wx_dot, wy_dot, wz_dot]
    
    def _update_angular_velocity(self, tier, node, dt):
        """Update angular velocity based on Euler's equations"""
        # Get current state
        omega = self.angular_velocities[tier][node]
        moment = self.moments_of_inertia[tier][node]
        
        # Solve Euler's equations for a small time step
        solution = solve_ivp(
            lambda t, y: self._euler_equations(t, y, moment),
            [0, dt],
            omega,
            method='RK45',
            t_eval=[dt]
        )
        
        # Update angular velocity
        self.angular_velocities[tier][node] = solution.y[:, 0]
        
        # Check for Dzhanibekov flips
        # A flip occurs when the intermediate axis rotation changes direction
        if omega[1] * self.angular_velocities[tier][node][1] < 0:
            self.metrics['dzhanibekov_events'] += 1
            return True
        
        return False
    
    def _update_orientation(self, tier, node, dt):
        """Update orientation based on angular velocity"""
        # Get current angular velocity
        omega = self.angular_velocities[tier][node]
        
        # Convert angular velocity to rotation vector
        rotation_vector = omega * dt
        
        # Create rotation object
        rot = Rotation.from_rotvec(rotation_vector)
        
        # Apply rotation to current orientation
        current_orientation = self.orientations[tier][node]
        new_orientation = rot.as_matrix() @ current_orientation
        
        # Normalize to ensure it stays a proper rotation matrix
        self.orientations[tier][node] = new_orientation
        
        # Calculate polarization change based on orientation
        # Use the z-axis of the rotated frame as polarization direction
        new_polarization = new_orientation[:, 2][2]  # z-component of z-axis
        
        # Detect polarization flips
        if (self.polarization_states[tier, node] * new_polarization < 0 and 
            abs(self.polarization_states[tier, node]) > 0.5):
            self.metrics['polarization_flips'] += 1
        
        # Update polarization state
        self.polarization_states[tier, node] = new_polarization
    
    def _apply_logarithmic_polarization_shift(self, tier, node, time_step):
        """Apply a logarithmic polarization shift based on time step"""
        # Calculate base polarization rate for this node
        base_rate = self.polarization_rate * (1 + 0.1 * np.sin(2 * np.pi * node / self.tier_resolution))
        
        # Use logarithmic scaling for time-dependent effects
        log_factor = np.log(1 + time_step) * base_rate
        
        # Calculate the polarization shift
        shift = log_factor * np.sin(2 * np.pi * time_step / (10 + tier))
        
        # Apply the shift
        self.phase_angles[tier, node] += shift
        
        # Normalize phase angle
        self.phase_angles[tier, node] = self.phase_angles[tier, node] % (2 * np.pi)
        
        # Return the amount of shift
        return shift
    
    def _simulate_dzhanibekov_effect(self, tier, node, time_step):
        """Simulate the Dzhanibekov effect for a specific node"""
        # Apply a small perturbation to trigger the effect when close to threshold
        perturbation = 0.0
        
        # Check if we're close to the Dzhanibekov threshold
        axis_ratio = abs(self.angular_velocities[tier][node][1]) / (
            np.linalg.norm(self.angular_velocities[tier][node]) + 1e-6)
        
        if abs(axis_ratio - self.dzhanibekov_threshold) < 0.1:
            # Apply perturbation to the intermediate axis
            perturbation = 0.01 * np.sin(time_step)
            self.angular_velocities[tier][node][1] += perturbation
        
        # Update angular velocity and orientation
        flip_occurred = self._update_angular_velocity(tier, node, 0.1)
        self._update_orientation(tier, node, 0.1)
        
        return flip_occurred, perturbation
    
    def _update_energy_distribution(self, tier, node, time_step, flip_occurred):
        """Update the energy distribution based on system dynamics"""
        # Base energy oscillation
        base_oscillation = 0.1 * np.sin(time_step / (tier + 1) + 
                                       2 * np.pi * node / self.tier_resolution)
        
        # Add energy spike if a flip occurred
        flip_effect = 0.5 if flip_occurred else 0.0
        
        # Energy modulation based on Tesla pattern
        tesla_value = self.tesla_pattern[tier % len(self.tesla_pattern)]
        tesla_mod = 0.1 * np.sin(tesla_value * time_step / 10)
        
        # Calculate new energy
        old_energy = self.energy_levels[tier, node]
        new_energy = old_energy + base_oscillation + flip_effect + tesla_mod
        
        # Ensure energy remains positive
        new_energy = max(0.1, new_energy)
        
        # Apply logarithmic damping to prevent runaway values
        if new_energy > 2.0:
            new_energy = 2.0 - np.log(1 + (new_energy - 2.0))
        
        # Update energy level
        self.energy_levels[tier, node] = new_energy
        
        # Return the energy change
        return new_energy - old_energy
    
    def _update_braid_paths(self, time_step):
        """Update the braided paths through the system"""
        # For each tier, calculate the current state of the braided path
        for tier in range(self.num_tiers):
            # Calculate the aggregate position of this tier's braid at this time step
            # This creates a single point that represents the "center of mass" of
            # the energy distribution in this tier
            
            # Get the x, y coordinates of each node in the tier
            theta = np.linspace(0, 2*np.pi, self.tier_resolution, endpoint=False)
            radius = (tier + 1) * 3  # Tesla value as radius
            x = radius * np.cos(theta)
            y = radius * np.sin(theta)
            
            # Weight by energy and polarization
            weights = self.energy_levels[tier] * (0.5 + 0.5 * np.sin(self.phase_angles[tier]))
            weights = weights / (np.sum(weights) + 1e-6)  # Normalize
            
            # Calculate weighted position
            center_x = np.sum(weights * x)
            center_y = np.sum(weights * y)
            
            # Z-coordinate based on time (creates the braiding effect)
            # Use the Tesla pattern to modulate the z-coordinate
            tesla_value = self.tesla_pattern[tier % len(self.tesla_pattern)]
            z = np.sin(time_step / 5 + 2 * np.pi * tier / self.num_tiers + 
                      tesla_value * np.pi / 9) * 2.0
            
            # Add this point to the braid path
            self.braid_paths[tier].append([center_x, center_y, z])
            
            # Limit the length of the path for memory efficiency
            if len(self.braid_paths[tier]) > 100:
                self.braid_paths[tier].pop(0)
    
    def _calculate_metrics(self, time_step):
        """Calculate performance metrics for the current system state"""
        # Calculate system coherence
        # Higher value means more aligned polarization states
        tier_coherence = []
        for tier in range(self.num_tiers):
            # Calculate how well-aligned the polarization states are
            pol_states = self.polarization_states[tier]
            pol_mean = np.mean(pol_states)
            pol_std = np.std(pol_states)
            
            # Coherence is higher when standard deviation is low
            # and mean is closer to ±1 (fully polarized)
            coherence = (1 - pol_std) * abs(pol_mean)
            tier_coherence.append(coherence)
        
        overall_coherence = np.mean(tier_coherence)
        self.metrics['coherence_values'].append(overall_coherence)
        
        # Calculate energy stability
        # Lower value means more stable energy distribution
        energy_changes = []
        for tier in range(self.num_tiers):
            if time_step > 0:
                # Calculate energy flux
                current_energy = np.sum(self.energy_levels[tier])
                energy_changes.append(abs(current_energy - time_step * self.num_tiers))
        
        if energy_changes:
            energy_stability = 1.0 / (1.0 + np.mean(energy_changes))
            self.metrics['energy_stability'].append(energy_stability)
        
        # Calculate braiding complexity
        # Higher values indicate more complex braiding patterns
        if time_step >= 3:
            complexity_measures = []
            for tier in range(self.num_tiers):
                if len(self.braid_paths[tier]) >= 3:
                    # Look at the last three points in the path
                    last_points = np.array(self.braid_paths[tier][-3:])
                    
                    # Calculate the torsion as a measure of complexity
                    # Use the cross product of consecutive displacement vectors
                    v1 = last_points[1] - last_points[0]
                    v2 = last_points[2] - last_points[1]
                    
                    # Cross product magnitude measures how much the path is twisting
                    cross_mag = np.linalg.norm(np.cross(v1, v2))
                    complexity_measures.append(cross_mag)
            
            if complexity_measures:
                braiding_complexity = np.mean(complexity_measures)
                self.metrics['braiding_complexity'].append(braiding_complexity)
    
    def simulate_step(self, time_step):
        """
        Simulate a single time step of the braided toroidal system.
        
        Args:
            time_step: Current simulation time step
            
        Returns:
            Dictionary of metrics for this step
        """
        step_metrics = {
            'flips': 0,
            'energy_changes': [],
            'polarization_shifts': []
        }
        
        # Update each node in each tier
        for tier in range(self.num_tiers):
            for node in range(self.tier_resolution):
                # Apply the logarithmic polarization shift
                shift = self._apply_logarithmic_polarization_shift(tier, node, time_step)
                step_metrics['polarization_shifts'].append(shift)
                
                # Simulate the Dzhanibekov effect
                flip_occurred, perturbation = self._simulate_dzhanibekov_effect(
                    tier, node, time_step)
                if flip_occurred:
                    step_metrics['flips'] += 1
                
                # Update energy distribution
                energy_change = self._update_energy_distribution(
                    tier, node, time_step, flip_occurred)
                step_metrics['energy_changes'].append(energy_change)
        
        # Update the braided paths
        self._update_braid_paths(time_step)
        
        # Log the current state
        self._log_current_state(time_step)
        
        # Calculate metrics
        self._calculate_metrics(time_step)
        
        return step_metrics
    
    def _log_current_state(self, time_step):
        """Log the current system state to the temporal logger"""
        # Create a state data structure for each dimension and tier
        state_data = {}
        
        # Time dimension (1)
        state_data[1] = {}
        for tier in range(self.num_tiers):
            state_data[1][tier] = {
                'energy_level': float(np.sum(self.energy_levels[tier])),
                'coherence': float(np.mean(np.sin(self.phase_angles[tier]))),
                'time_step': float(time_step)
            }
        
        # Frequency dimension (2)
        state_data[2] = {}
        for tier in range(self.num_tiers):
            # Calculate frequency distribution
            phases = self.phase_angles[tier]
            analytic_signal = np.exp(1j * phases)
            frequencies = np.angle(analytic_signal[1:] * np.conj(analytic_signal[:-1]))
            
            state_data[2][tier] = {
                'frequency_mean': float(np.mean(frequencies)),
                'frequency_std': float(np.std(frequencies)),
                'polarization_mean': float(np.mean(self.polarization_states[tier]))
            }
        
        # Space dimension (3)
        state_data[3] = {}
        for tier in range(self.num_tiers):
            if self.braid_paths[tier]:
                last_point = self.braid_paths[tier][-1]
                state_data[3][tier] = {
                    'x': float(last_point[0]),
                    'y': float(last_point[1]),
                    'z': float(last_point[2]),
                    'tesla_value': int(self.tesla_pattern[tier % len(self.tesla_pattern)])
                }
        
        # Log the state
        self.temporal_logger.log_state(state_data)
    
    def run_simulation(self, steps=100):
        """
        Run a complete simulation of the braided toroidal system.
        
        Args:
            steps: Number of time steps to simulate
            
        Returns:
            Dictionary of simulation results
        """
        results = {
            'coherence_over_time': [],
            'energy_stability_over_time': [],
            'braiding_complexity_over_time': [],
            'dzhanibekov_events': 0,
            'polarization_flips': 0,
            'braid_paths': [],
            'tier_metrics': []
        }
        
        for step in range(steps):
            # Simulate a single time step
            step_metrics = self.simulate_step(step)
            
            # Collect results
            if self.metrics['coherence_values']:
                results['coherence_over_time'].append(
                    self.metrics['coherence_values'][-1])
            
            if self.metrics['energy_stability']:
                results['energy_stability_over_time'].append(
                    self.metrics['energy_stability'][-1])
            
            if self.metrics['braiding_complexity']:
                results['braiding_complexity_over_time'].append(
                    self.metrics['braiding_complexity'][-1])
            
            # Every 10 steps, take a snapshot of the braid paths
            if step % 10 == 0:
                # Create a deep copy of the current paths
                paths_snapshot = []
                for tier_path in self.braid_paths:
                    paths_snapshot.append(list(tier_path))
                
                results['braid_paths'].append(paths_snapshot)
        
        # Finalize results
        results['dzhanibekov_events'] = self.metrics['dzhanibekov_events']
        results['polarization_flips'] = self.metrics['polarization_flips']
        
        # Calculate tier-specific metrics
        for tier in range(self.num_tiers):
            # Get the states logged for this tier
            tier_states = []
            for dimension in range(1, 4):
                tier_logs = self.temporal_logger.get_log_segment(dimension, tier)
                if tier_logs:
                    tier_states.extend([entry['data'] for entry in tier_logs])
            
            # Extract metrics from the states
            tier_results = self._extract_tier_metrics(tier_states)
            results['tier_metrics'].append(tier_results)
        
        return results
    
    def _extract_tier_metrics(self, tier_states):
        """Extract metrics from the logged states for a tier"""
        tier_metrics = {
            'energy_mean': None,
            'energy_std': None,
            'coherence_mean': None,
            'coherence_std': None,
            'polarization_stability': None,
            'frequency_stability': None
        }
        
        # Extract energy levels
        energy_levels = [state.get('energy_level') for state in tier_states 
                         if state and 'energy_level' in state]
        
        if energy_levels:
            tier_metrics['energy_mean'] = float(np.mean(energy_levels))
            tier_metrics['energy_std'] = float(np.std(energy_levels))
        
        # Extract coherence values
        coherence_values = [state.get('coherence') for state in tier_states 
                           if state and 'coherence' in state]
        
        if coherence_values:
            tier_metrics['coherence_mean'] = float(np.mean(coherence_values))
            tier_metrics['coherence_std'] = float(np.std(coherence_values))
        
        # Extract polarization values
        polarization_values = [state.get('polarization_mean') for state in tier_states 
                              if state and 'polarization_mean' in state]
        
        if polarization_values:
            # Calculate polarization stability as the reciprocal of standard deviation
            pol_std = np.std(polarization_values)
            tier_metrics['polarization_stability'] = float(1.0 / (pol_std + 1e-6))
        
        # Extract frequency values
        frequency_values = [state.get('frequency_mean') for state in tier_states 
                           if state and 'frequency_mean' in state]
        
        if frequency_values:
            # Calculate frequency stability as the reciprocal of standard deviation
            freq_std = np.std(frequency_values)
            tier_metrics['frequency_stability'] = float(1.0 / (freq_std + 1e-6))
        
        return tier_metrics
    
    def visualize_braided_structure(self, save_path=None):
        """
        Visualize the braided toroidal structure.
        
        Args:
            save_path: Path to save the visualization, or None to display
            
        Returns:
            The figure object
        """
        fig = plt.figure(figsize=(12, 10))
        ax = fig.add_subplot(111, projection='3d')
        
        # Set the color map
        colors = plt.cm.viridis(np.linspace(0, 1, self.num_tiers))
        
        # Plot the braided paths
        for tier in range(self.num_tiers):
            if self.braid_paths[tier]:
                # Extract x, y, z coordinates
                path = np.array(self.braid_paths[tier])
                x = path[:, 0]
                y = path[:, 1]
                z = path[:, 2]
                
                # Plot the path
                ax.plot(x, y, z, color=colors[tier], linewidth=2, 
                       label=f"Tier {tier+1} (Tesla {self.tesla_pattern[tier % len(self.tesla_pattern)]})")
                
                # Plot the current position with a larger marker
                ax.scatter(x[-1], y[-1], z[-1], color=colors[tier], s=100, 
                          edgecolor='black', zorder=10)
        
        # Plot the toroidal outline for reference
        for tier in range(self.num_tiers):
            radius = (tier + 1) * 3  # Tesla value as radius
            theta = np.linspace(0, 2*np.pi, 100)
            x = radius * np.cos(theta)
            y = radius * np.sin(theta)
            z = np.zeros_like(theta)
            
            ax.plot(x, y, z, color='gray', linestyle='--', alpha=0.3)
        
        # Set labels and title
        ax.set_xlabel('X', fontsize=12)
        ax.set_ylabel('Y', fontsize=12)
        ax.set_zlabel('Z', fontsize=12)
        
        # Determine pattern type for title
        pattern_str = '-'.join(map(str, self.tesla_pattern))
        if self.tesla_pattern == [3, 6, 9]:
            pattern_type = "Standard Tesla"
        elif self.tesla_pattern == [6, 9, 6]:
            pattern_type = "Symmetric Tesla"
        else:
            pattern_type = "Custom Tesla"
        
        ax.set_title(f"Braided Toroidal Structure with {pattern_type} Pattern ({pattern_str})",
                    fontsize=14)
        
        # Add a legend
        ax.legend(loc='upper right', fontsize=10)
        
        # Set equal aspect ratio
        ax.set_box_aspect([1, 1, 1])
        
        # Save or show
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def visualize_metrics(self, simulation_results, save_path=None):
        """
        Visualize the simulation metrics.
        
        Args:
            simulation_results: Results from the run_simulation method
            save_path: Path to save the visualization, or None to display
            
        Returns:
            The figure object
        """
        fig, axes = plt.subplots(3, 1, figsize=(12, 15), sharex=True)
        
        # Plot coherence over time
        axes[0].plot(simulation_results['coherence_over_time'], 'b-', linewidth=2)
        axes[0].set_ylabel('System Coherence', fontsize=12)
        axes[0].set_title('System Coherence Over Time', fontsize=14)
        axes[0].grid(True, linestyle='--', alpha=0.7)
        
        # Plot energy stability over time
        axes[1].plot(simulation_results['energy_stability_over_time'], 'g-', linewidth=2)
        axes[1].set_ylabel('Energy Stability', fontsize=12)
        axes[1].set_title('Energy Stability Over Time', fontsize=14)
        axes[1].grid(True, linestyle='--', alpha=0.7)
        
        # Plot braiding complexity over time
        axes[2].plot(simulation_results['braiding_complexity_over_time'], 'r-', linewidth=2)
        axes[2].set_xlabel('Time Step', fontsize=12)
        axes[2].set_ylabel('Braiding Complexity', fontsize=12)
        axes[2].set_title('Braiding Complexity Over Time', fontsize=14)
        axes[2].grid(True, linestyle='--', alpha=0.7)
        
        # Add a main title
        pattern_str = '-'.join(map(str, self.tesla_pattern))
        fig.suptitle(f"Braided Toroidal Vortex Simulation Metrics (Tesla Pattern: {pattern_str})",
                    fontsize=16)
        
        # Adjust layout
        plt.tight_layout(rect=[0, 0, 1, 0.97])
        
        # Save or show
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def create_animation(self, braid_paths, save_path=None):
        """
        Create an animation of the braided structure evolving over time.
        
        Args:
            braid_paths: List of braid path snapshots from simulation results
            save_path: Path to save the animation, or None to display
            
        Returns:
            Animation object
        """
        fig = plt.figure(figsize=(12, 10))
        ax = fig.add_subplot(111, projection='3d')
        
        # Set up the plot
        ax.set_xlabel('X', fontsize=12)
        ax.set_ylabel('Y', fontsize=12)
        ax.set_zlabel('Z', fontsize=12)
        
        # Set equal aspect ratio
        ax.set_box_aspect([1, 1, 1])
        
        # Set axis limits
        max_radius = (self.num_tiers + 1) * 3
        ax.set_xlim([-max_radius, max_radius])
        ax.set_ylim([-max_radius, max_radius])
        ax.set_zlim([-3, 3])
        
        # Create line objects for the braid paths
        lines = []
        points = []
        
        # Set the color map
        colors = plt.cm.viridis(np.linspace(0, 1, self.num_tiers))
        
        # Create initial empty lines
        for tier in range(self.num_tiers):
            line, = ax.plot([], [], [], color=colors[tier], linewidth=2,
                          label=f"Tier {tier+1} (Tesla {self.tesla_pattern[tier % len(self.tesla_pattern)]})")
            point = ax.scatter([], [], [], color=colors[tier], s=100, edgecolor='black')
            
            lines.append(line)
            points.append(point)
        
        # Plot the toroidal outline for reference
        for tier in range(self.num_tiers):
            radius = (tier + 1) * 3  # Tesla value as radius
            theta = np.linspace(0, 2*np.pi, 100)
            x = radius * np.cos(theta)
            y = radius * np.sin(theta)
            z = np.zeros_like(theta)
            
            ax.plot(x, y, z, color='gray', linestyle='--', alpha=0.3)
        
        # Determine pattern type for title
        pattern_str = '-'.join(map(str, self.tesla_pattern))
        if self.tesla_pattern == [3, 6, 9]:
            pattern_type = "Standard Tesla"
        elif self.tesla_pattern == [6, 9, 6]:
            pattern_type = "Symmetric Tesla"
        else:
            pattern_type = "Custom Tesla"
        
        ax.set_title(f"Braided Toroidal Structure Evolution ({pattern_type} Pattern)",
                    fontsize=14)
        
        # Add a legend
        ax.legend(loc='upper right', fontsize=10)
        
        # Initialization function for animation
        def init():
            for line in lines:
                line.set_data([], [])
                line.set_3d_properties([])
            
            for point in points:
                point._offsets3d = ([], [], [])
            
            return lines + points
        
        # Update function for animation
        def update(frame):
            # Get the braid paths for this frame
            frame_paths = braid_paths[frame]
            
            # Update each line and point
            for tier in range(self.num_tiers):
                if tier < len(frame_paths) and frame_paths[tier]:
                    # Extract x, y, z coordinates
                    path = np.array(frame_paths[tier])
                    x = path[:, 0]
                    y = path[:, 1]
                    z = path[:, 2]
                    
                    # Update the line
                    lines[tier].set_data(x, y)
                    lines[tier].set_3d_properties(z)
                    
                    # Update the current position point
                    points[tier]._offsets3d = ([x[-1]], [y[-1]], [z[-1]])
                else:
                    # If no data, set empty
                    lines[tier].set_data([], [])
                    lines[tier].set_3d_properties([])
                    points[tier]._offsets3d = ([], [], [])
            
            # Update title with frame number
            ax.set_title(f"Braided Toroidal Structure Evolution - Step {frame*10}")
            
            return lines + points
        
        # Create the animation
        anim = animation.FuncAnimation(fig, update, frames=len(braid_paths),
                                      init_func=init, blit=False, interval=200)
        
        # Save if requested
        if save_path:
            anim.save(save_path, writer='pillow', fps=5)
        
        return anim, fig
    
    def visualize_tier_metrics(self, simulation_results, save_path=None):
        """
        Visualize metrics for each tier.
        
        Args:
            simulation_results: Results from the run_simulation method
            save_path: Path to save the visualization, or None to display
            
        Returns:
            The figure object
        """
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        # Extract metrics for plotting
        tiers = list(range(1, self.num_tiers + 1))
        energy_means = [metrics.get('energy_mean', 0) for metrics in simulation_results['tier_metrics']]
        coherence_means = [metrics.get('coherence_mean', 0) for metrics in simulation_results['tier_metrics']]
        pol_stability = [metrics.get('polarization_stability', 0) for metrics in simulation_results['tier_metrics']]
        freq_stability = [metrics.get('frequency_stability', 0) for metrics in simulation_results['tier_metrics']]
        
        # Replace None values with 0
        energy_means = [0 if x is None else x for x in energy_means]
        coherence_means = [0 if x is None else x for x in coherence_means]
        pol_stability = [0 if x is None else x for x in pol_stability]
        freq_stability = [0 if x is None else x for x in freq_stability]
        
        # Plot energy means
        axes[0, 0].bar(tiers, energy_means, color='blue', alpha=0.7)
        axes[0, 0].set_xlabel('Tier', fontsize=12)
        axes[0, 0].set_ylabel('Mean Energy Level', fontsize=12)
        axes[0, 0].set_title('Energy Distribution by Tier', fontsize=14)
        axes[0, 0].grid(True, linestyle='--', alpha=0.5)
        
        # Plot coherence means
        axes[0, 1].bar(tiers, coherence_means, color='green', alpha=0.7)
        axes[0, 1].set_xlabel('Tier', fontsize=12)
        axes[0, 1].set_ylabel('Mean Coherence', fontsize=12)
        axes[0, 1].set_title('Coherence by Tier', fontsize=14)
        axes[0, 1].grid(True, linestyle='--', alpha=0.5)
        
        # Plot polarization stability
        axes[1, 0].bar(tiers, pol_stability, color='red', alpha=0.7)
        axes[1, 0].set_xlabel('Tier', fontsize=12)
        axes[1, 0].set_ylabel('Polarization Stability', fontsize=12)
        axes[1, 0].set_title('Polarization Stability by Tier', fontsize=14)
        axes[1, 0].grid(True, linestyle='--', alpha=0.5)
        
        # Plot frequency stability
        axes[1, 1].bar(tiers, freq_stability, color='purple', alpha=0.7)
        axes[1, 1].set_xlabel('Tier', fontsize=12)
        axes[1, 1].set_ylabel('Frequency Stability', fontsize=12)
        axes[1, 1].set_title('Frequency Stability by Tier', fontsize=14)
        axes[1, 1].grid(True, linestyle='--', alpha=0.5)
        
        # Add Tesla values as annotations
        for i, tier in enumerate(tiers):
            tesla_value = self.tesla_pattern[i % len(self.tesla_pattern)]
            for ax in axes.flat:
                ax.annotate(f'Tesla {tesla_value}', 
                           xy=(tier, 0), 
                           xytext=(0, 10),
                           textcoords='offset points',
                           ha='center')
        
        # Add a main title
        pattern_str = '-'.join(map(str, self.tesla_pattern))
        fig.suptitle(f"Tier-Specific Metrics for Braided Toroidal System (Tesla Pattern: {pattern_str})",
                    fontsize=16)
        
        # Adjust layout
        plt.tight_layout(rect=[0, 0, 1, 0.95])
        
        # Save or show
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig

def run_comparison_simulation():
    """
    Run a comparison simulation between standard Tesla pattern (3,6,9)
    and symmetric Tesla pattern (6,9,6) for the braided toroidal system.
    
    Returns:
        Dictionary containing comparison results
    """
    print("Running comparison simulation between Tesla patterns...")
    
    # Create the results directory if it doesn't exist
    os.makedirs("./simulation_results", exist_ok=True)
    
    # Parameters for the simulations
    simulation_steps = 100
    
    # Create and run the standard Tesla pattern simulation
    print("Simulating with standard Tesla pattern (3,6,9)...")
    standard_model = BraidedToroidalVortex(
        num_tiers=3,
        tier_resolution=9,
        tesla_pattern=[3, 6, 9],
        use_dr9_alignment=True
    )
    standard_results = standard_model.run_simulation(steps=simulation_steps)
    
    # Create and run the symmetric Tesla pattern simulation
    print("Simulating with symmetric Tesla pattern (6,9,6)...")
    symmetric_model = BraidedToroidalVortex(
        num_tiers=3,
        tier_resolution=9,
        tesla_pattern=[6, 9, 6],
        use_dr9_alignment=True
    )
    symmetric_results = symmetric_model.run_simulation(steps=simulation_steps)
    
    # Generate visualizations for the standard model
    print("Generating visualizations for standard Tesla pattern...")
    standard_model.visualize_braided_structure(
        save_path="./simulation_results/standard_tesla_structure.png")
    
    standard_model.visualize_metrics(
        standard_results, 
        save_path="./simulation_results/standard_tesla_metrics.png")
    
    standard_model.visualize_tier_metrics(
        standard_results,
        save_path="./simulation_results/standard_tesla_tier_metrics.png")
    
    # Generate visualizations for the symmetric model
    print("Generating visualizations for symmetric Tesla pattern...")
    symmetric_model.visualize_braided_structure(
        save_path="./simulation_results/symmetric_tesla_structure.png")
    
    symmetric_model.visualize_metrics(
        symmetric_results,
        save_path="./simulation_results/symmetric_tesla_metrics.png")
    
    symmetric_model.visualize_tier_metrics(
        symmetric_results,
        save_path="./simulation_results/symmetric_tesla_tier_metrics.png")
    
    # Create animations (optional, can be resource intensive)
    # standard_anim, _ = standard_model.create_animation(
    #     standard_results['braid_paths'],
    #     save_path="./simulation_results/standard_tesla_animation.gif")
    
    # symmetric_anim, _ = symmetric_model.create_animation(
    #     symmetric_results['braid_paths'],
    #     save_path="./simulation_results/symmetric_tesla_animation.gif")
    
    # Calculate comparison metrics
    comparison = {}
    
    # Compare coherence
    standard_coherence = np.mean(standard_results['coherence_over_time']) if standard_results['coherence_over_time'] else 0
    symmetric_coherence = np.mean(symmetric_results['coherence_over_time']) if symmetric_results['coherence_over_time'] else 0
    coherence_improvement = ((symmetric_coherence / standard_coherence) - 1) * 100 if standard_coherence > 0 else 0
    comparison['coherence_improvement'] = coherence_improvement
    
    # Compare energy stability
    standard_stability = np.mean(standard_results['energy_stability_over_time']) if standard_results['energy_stability_over_time'] else 0
    symmetric_stability = np.mean(symmetric_results['energy_stability_over_time']) if symmetric_results['energy_stability_over_time'] else 0
    stability_improvement = ((symmetric_stability / standard_stability) - 1) * 100 if standard_stability > 0 else 0
    comparison['stability_improvement'] = stability_improvement
    
    # Compare braiding complexity
    standard_complexity = np.mean(standard_results['braiding_complexity_over_time']) if standard_results['braiding_complexity_over_time'] else 0
    symmetric_complexity = np.mean(symmetric_results['braiding_complexity_over_time']) if symmetric_results['braiding_complexity_over_time'] else 0
    complexity_difference = ((symmetric_complexity / standard_complexity) - 1) * 100 if standard_complexity > 0 else 0
    comparison['complexity_difference'] = complexity_difference
    
    # Compare Dzhanibekov events
    standard_events = standard_results['dzhanibekov_events']
    symmetric_events = symmetric_results['dzhanibekov_events']
    events_difference = ((symmetric_events / standard_events) - 1) * 100 if standard_events > 0 else 0
    comparison['dzhanibekov_events_difference'] = events_difference
    
    # Compare polarization flips
    standard_flips = standard_results['polarization_flips']
    symmetric_flips = symmetric_results['polarization_flips']
    flips_difference = ((symmetric_flips / standard_flips) - 1) * 100 if standard_flips > 0 else 0
    comparison['polarization_flips_difference'] = flips_difference
    
    # Calculate tier-specific comparisons
    tier_comparisons = []
    for tier in range(len(standard_results['tier_metrics'])):
        std_metrics = standard_results['tier_metrics'][tier]
        sym_metrics = symmetric_results['tier_metrics'][tier]
        
        tier_comparison = {}
        
        # Compare energy mean
        std_energy = std_metrics.get('energy_mean', 0) or 0
        sym_energy = sym_metrics.get('energy_mean', 0) or 0
        energy_diff = ((sym_energy / std_energy) - 1) * 100 if std_energy > 0 else 0
        tier_comparison['energy_difference'] = energy_diff
        
        # Compare coherence mean
        std_coh = std_metrics.get('coherence_mean', 0) or 0
        sym_coh = sym_metrics.get('coherence_mean', 0) or 0
        coh_diff = ((sym_coh / std_coh) - 1) * 100 if std_coh > 0 else 0
        tier_comparison['coherence_difference'] = coh_diff
        
        # Compare polarization stability
        std_pol = std_metrics.get('polarization_stability', 0) or 0
        sym_pol = sym_metrics.get('polarization_stability', 0) or 0
        pol_diff = ((sym_pol / std_pol) - 1) * 100 if std_pol > 0 else 0
        tier_comparison['polarization_difference'] = pol_diff
        
        # Compare frequency stability
        std_freq = std_metrics.get('frequency_stability', 0) or 0
        sym_freq = sym_metrics.get('frequency_stability', 0) or 0
        freq_diff = ((sym_freq / std_freq) - 1) * 100 if std_freq > 0 else 0
        tier_comparison['frequency_difference'] = freq_diff
        
        tier_comparisons.append(tier_comparison)
    
    comparison['tier_comparisons'] = tier_comparisons
    
    # Create a comparison visualization
    create_comparison_visualization(standard_results, symmetric_results, comparison)
    
    print("Comparison simulation complete. Results saved to ./simulation_results/")
    
    return comparison

def create_comparison_visualization(standard_results, symmetric_results, comparison):
    """Create a visualization comparing the two Tesla patterns"""
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    
    # Plot coherence comparison
    std_coherence = standard_results['coherence_over_time']
    sym_coherence = symmetric_results['coherence_over_time']
    
    axes[0, 0].plot(std_coherence, 'b-', label='Standard (3-6-9)', alpha=0.7)
    axes[0, 0].plot(sym_coherence, 'r-', label='Symmetric (6-9-6)', alpha=0.7)
    axes[0, 0].set_xlabel('Time Step', fontsize=12)
    axes[0, 0].set_ylabel('System Coherence', fontsize=12)
    axes[0, 0].set_title('System Coherence Comparison', fontsize=14)
    axes[0, 0].legend()
    axes[0, 0].grid(True, linestyle='--', alpha=0.5)
    
    # Plot energy stability comparison
    std_stability = standard_results['energy_stability_over_time']
    sym_stability = symmetric_results['energy_stability_over_time']
    
    axes[0, 1].plot(std_stability, 'b-', label='Standard (3-6-9)', alpha=0.7)
    axes[0, 1].plot(sym_stability, 'r-', label='Symmetric (6-9-6)', alpha=0.7)
    axes[0, 1].set_xlabel('Time Step', fontsize=12)
    axes[0, 1].set_ylabel('Energy Stability', fontsize=12)
    axes[0, 1].set_title('Energy Stability Comparison', fontsize=14)
    axes[0, 1].legend()
    axes[0, 1].grid(True, linestyle='--', alpha=0.5)
    
    # Plot braiding complexity comparison
    std_complexity = standard_results['braiding_complexity_over_time']
    sym_complexity = symmetric_results['braiding_complexity_over_time']
    
    axes[1, 0].plot(std_complexity, 'b-', label='Standard (3-6-9)', alpha=0.7)
    axes[1, 0].plot(sym_complexity, 'r-', label='Symmetric (6-9-6)', alpha=0.7)
    axes[1, 0].set_xlabel('Time Step', fontsize=12)
    axes[1, 0].set_ylabel('Braiding Complexity', fontsize=12)
    axes[1, 0].set_title('Braiding Complexity Comparison', fontsize=14)
    axes[1, 0].legend()
    axes[1, 0].grid(True, linestyle='--', alpha=0.5)
    
    # Plot key metrics as a bar chart
    metrics = ['Coherence', 'Stability', 'Complexity', 'Dzhanibekov', 'Polarization']
    values = [
        comparison.get('coherence_improvement', 0),
        comparison.get('stability_improvement', 0),
        comparison.get('complexity_difference', 0),
        comparison.get('dzhanibekov_events_difference', 0),
        comparison.get('polarization_flips_difference', 0)
    ]
    
    # Create colors based on whether the metric is better (green) or worse (red)
    colors = ['green' if v > 0 else 'red' for v in values]
    
    axes[1, 1].bar(metrics, values, color=colors, alpha=0.7)
    axes[1, 1].set_xlabel('Metric', fontsize=12)
    axes[1, 1].set_ylabel('% Difference (Symmetric vs Standard)', fontsize=12)
    axes[1, 1].set_title('Key Metrics Comparison', fontsize=14)
    axes[1, 1].grid(True, linestyle='--', alpha=0.5)
    
    # Add value labels
    for i, v in enumerate(values):
        axes[1, 1].text(i, v + (5 if v >= 0 else -5), 
                       f"{v:.1f}%", 
                       ha='center', 
                       va='bottom' if v >= 0 else 'top',
                       fontsize=10)
    
    # Add a main title
    improvement_msg = "Symmetric (6-9-6) pattern shows better performance" if comparison.get('coherence_improvement', 0) > 0 else "Standard (3-6-9) pattern shows better performance"
    fig.suptitle(f"Tesla Pattern Comparison: {improvement_msg}",
                fontsize=16)
    
    # Adjust layout
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    
    # Save the figure
    plt.savefig("./simulation_results/tesla_pattern_comparison.png", dpi=300, bbox_inches='tight')
    
    plt.close(fig)

def summarize_comparison(comparison):
    """Create a textual summary of the comparison results"""
    summary = {
        'coherence_improvement': comparison.get('coherence_improvement', 0),
        'stability_improvement': comparison.get('stability_improvement', 0),
        'complexity_difference': comparison.get('complexity_difference', 0),
        'dzhanibekov_events_difference': comparison.get('dzhanibekov_events_difference', 0),
        'polarization_flips_difference': comparison.get('polarization_flips_difference', 0),
        'better_pattern': 'Symmetric (6-9-6)' if comparison.get('coherence_improvement', 0) > 0 else 'Standard (3-6-9)',
        'recommended_pattern': None,
        'key_benefits': [],
        'tradeoffs': []
    }
    
    # Determine the recommended pattern based on a weighted score
    coherence_weight = 0.4
    stability_weight = 0.3
    complexity_weight = 0.2
    events_weight = 0.05
    flips_weight = 0.05
    
    weighted_score = (
        coherence_weight * comparison.get('coherence_improvement', 0) +
        stability_weight * comparison.get('stability_improvement', 0) +
        complexity_weight * comparison.get('complexity_difference', 0) -
        events_weight * abs(comparison.get('dzhanibekov_events_difference', 0)) -
        flips_weight * abs(comparison.get('polarization_flips_difference', 0))
    )
    
    summary['weighted_score'] = weighted_score
    summary['recommended_pattern'] = 'Symmetric (6-9-6)' if weighted_score > 0 else 'Standard (3-6-9)'
    
    # Determine key benefits
    if comparison.get('coherence_improvement', 0) > 5:
        summary['key_benefits'].append(f"Improved coherence by {comparison['coherence_improvement']:.1f}%")
    
    if comparison.get('stability_improvement', 0) > 5:
        summary['key_benefits'].append(f"Improved energy stability by {comparison['stability_improvement']:.1f}%")
    
    if comparison.get('complexity_difference', 0) > 5:
        summary['key_benefits'].append(f"Increased braiding complexity by {comparison['complexity_difference']:.1f}%")
    
    if comparison.get('dzhanibekov_events_difference', 0) < -5:
        summary['key_benefits'].append(f"Reduced Dzhanibekov events by {-comparison['dzhanibekov_events_difference']:.1f}%")
    
    if comparison.get('polarization_flips_difference', 0) < -5:
        summary['key_benefits'].append(f"Reduced polarization flips by {-comparison['polarization_flips_difference']:.1f}%")
    
    # Determine tradeoffs
    if comparison.get('coherence_improvement', 0) < -5:
        summary['tradeoffs'].append(f"Decreased coherence by {-comparison['coherence_improvement']:.1f}%")
    
    if comparison.get('stability_improvement', 0) < -5:
        summary['tradeoffs'].append(f"Decreased energy stability by {-comparison['stability_improvement']:.1f}%")
    
    if comparison.get('complexity_difference', 0) < -5:
        summary['tradeoffs'].append(f"Decreased braiding complexity by {-comparison['complexity_difference']:.1f}%")
    
    if comparison.get('dzhanibekov_events_difference', 0) > 5:
        summary['tradeoffs'].append(f"Increased Dzhanibekov events by {comparison['dzhanibekov_events_difference']:.1f}%")
    
    if comparison.get('polarization_flips_difference', 0) > 5:
        summary['tradeoffs'].append(f"Increased polarization flips by {comparison['polarization_flips_difference']:.1f}%")
    
    return summary

def run_braided_toroidal_test():
    """
    Run a comprehensive test of the braided toroidal vortex system and
    generate visualizations of the results.
    
    Returns:
        Dictionary containing test results
    """
    # Make sure the results directory exists
    os.makedirs("./simulation_results", exist_ok=True)
    
    print("Running comprehensive braided toroidal vortex test...")
    
    # Run the comparison simulation
    comparison = run_comparison_simulation()
    
    # Create summary
    summary = summarize_comparison(comparison)
    
    # Save the summary
    with open("./simulation_results/braided_toroidal_summary.txt", "w") as f:
        f.write("Braided Toroidal Vortex Simulation Summary\n")
        f.write("==========================================\n\n")
        
        f.write(f"Coherence Improvement: {summary['coherence_improvement']:.1f}%\n")
        f.write(f"Stability Improvement: {summary['stability_improvement']:.1f}%\n")
        f.write(f"Complexity Difference: {summary['complexity_difference']:.1f}%\n")
        f.write(f"Dzhanibekov Events Difference: {summary['dzhanibekov_events_difference']:.1f}%\n")
        f.write(f"Polarization Flips Difference: {summary['polarization_flips_difference']:.1f}%\n\n")
        
        f.write(f"Weighted Score: {summary['weighted_score']:.1f}\n")
        f.write(f"Better Pattern: {summary['better_pattern']}\n")
        f.write(f"Recommended Pattern: {summary['recommended_pattern']}\n\n")
        
        f.write("Key Benefits:\n")
        for benefit in summary['key_benefits']:
            f.write(f"- {benefit}\n")
        f.write("\n")
        
        f.write("Tradeoffs:\n")
        for tradeoff in summary['tradeoffs']:
            f.write(f"- {tradeoff}\n")
    
    # Print the summary
    print("\nBraided Toroidal Vortex Simulation Summary:")
    print("==========================================")
    print(f"Coherence Improvement: {summary['coherence_improvement']:.1f}%")
    print(f"Stability Improvement: {summary['stability_improvement']:.1f}%")
    print(f"Complexity Difference: {summary['complexity_difference']:.1f}%")
    print(f"Dzhanibekov Events Difference: {summary['dzhanibekov_events_difference']:.1f}%")
    print(f"Polarization Flips Difference: {summary['polarization_flips_difference']:.1f}%")
    print()
    print(f"Weighted Score: {summary['weighted_score']:.1f}")
    print(f"Better Pattern: {summary['better_pattern']}")
    print(f"Recommended Pattern: {summary['recommended_pattern']}")
    print()
    print("Key Benefits:")
    for benefit in summary['key_benefits']:
        print(f"- {benefit}")
    print()
    print("Tradeoffs:")
    for tradeoff in summary['tradeoffs']:
        print(f"- {tradeoff}")
    
    return {
        'comparison': comparison,
        'summary': summary
    }

if __name__ == "__main__":
    run_braided_toroidal_test()