"""
Hybrid Dual-Pattern Braided Toroidal Simulation

This module simulates a hybrid approach to the braided toroidal structure,
combining:
- Local optimization within tiers using the symmetric Tesla pattern (6-9-6)
- Non-local pathways between tiers using the standard Tesla pattern (3-6-9)

The simulation tests whether this dual-pattern architecture provides
superior performance compared to either pattern alone.

Key components:
1. Dual-pattern connection framework
2. Local vs. non-local energy transfer mechanisms
3. Comparative metrics against single-pattern approaches
4. Visualization of the hybrid braided structure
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
from scipy.stats import entropy
from scipy.ndimage import gaussian_filter1d

# Local imports
try:
    from temporal_serial_logging import TemporalSerialLogger
except ImportError:
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from temporal_serial_logging import TemporalSerialLogger

class HybridBraidedToroidalSystem:
    """
    Implementation of a hybrid dual-pattern braided toroidal system that uses:
    - Symmetric Tesla pattern (6-9-6) for local tier optimization
    - Standard Tesla pattern (3-6-9) for inter-tier pathways
    """
    
    def __init__(self, num_tiers=3, tier_resolution=9, 
                 local_pattern=[6, 9, 6], nonlocal_pattern=[3, 6, 9],
                 use_dr9_alignment=True, polarization_rate=0.01, 
                 dzhanibekov_threshold=0.3):
        """
        Initialize the hybrid braided toroidal system.
        
        Args:
            num_tiers: Number of nested tiers in the toroidal structure
            tier_resolution: Resolution (number of nodes) per tier
            local_pattern: Tesla pattern for intra-tier connections (default: [6,9,6])
            nonlocal_pattern: Tesla pattern for inter-tier connections (default: [3,6,9])
            use_dr9_alignment: Whether to use Digital Root 9 alignment
            polarization_rate: Rate of polarization shift per time step
            dzhanibekov_threshold: Threshold for triggering Dzhanibekov flips
        """
        self.num_tiers = num_tiers
        self.tier_resolution = tier_resolution
        self.local_pattern = local_pattern
        self.nonlocal_pattern = nonlocal_pattern
        self.use_dr9_alignment = use_dr9_alignment
        self.polarization_rate = polarization_rate
        self.dzhanibekov_threshold = dzhanibekov_threshold
        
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
        
        # Initialize connection strengths (adjacency matrices)
        # For intra-tier connections (local)
        self.local_connections = np.zeros(
            (self.num_tiers, self.tier_resolution, self.tier_resolution))
        
        # For inter-tier connections (non-local)
        self.nonlocal_connections = np.zeros(
            (self.num_tiers, self.num_tiers, self.tier_resolution, self.tier_resolution))
        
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
            
        # Initialize the connection structures
        self._initialize_local_connections()
        self._initialize_nonlocal_connections()
        
        # Metrics
        self.metrics = {
            'coherence_values': [],
            'energy_stability': [],
            'braiding_complexity': [],
            'information_flow_efficiency': [],
            'pattern_separation_quality': [],
            'dzhanibekov_events': 0,
            'polarization_flips': 0,
            'local_resonance': [],
            'nonlocal_resonance': []
        }
        
    def _initialize_local_connections(self):
        """Initialize the intra-tier connections using the symmetric pattern (6-9-6)"""
        for tier in range(self.num_tiers):
            for i in range(self.tier_resolution):
                for j in range(self.tier_resolution):
                    if i != j:  # No self-connections
                        # Calculate the connection strength based on the local pattern
                        pattern_position = (i + j) % len(self.local_pattern)
                        pattern_value = self.local_pattern[pattern_position]
                        
                        # Connection strength based on pattern value
                        # Higher Tesla values = stronger connections
                        base_strength = pattern_value / 9.0
                        
                        # Apply Digital Root 9 alignment if enabled
                        if self.use_dr9_alignment:
                            dr_i = self._digital_root(i + 1)
                            dr_j = self._digital_root(j + 1)
                            
                            # Boost connections between Tesla values
                            if dr_i in [3, 6, 9] and dr_j in [3, 6, 9]:
                                base_strength *= 1.2
                                
                            # Boost connections within the local pattern
                            if abs(i - j) <= len(self.local_pattern):
                                phase_alignment = np.cos(2 * np.pi * (i - j) / self.tier_resolution)
                                base_strength *= (0.8 + 0.4 * phase_alignment)
                        
                        # Store the connection strength
                        self.local_connections[tier, i, j] = base_strength
                        
            # Normalize connections for this tier
            if np.sum(self.local_connections[tier]) > 0:
                self.local_connections[tier] /= np.max(self.local_connections[tier])
                
    def _initialize_nonlocal_connections(self):
        """Initialize the inter-tier connections using the standard pattern (3-6-9)"""
        for tier1 in range(self.num_tiers):
            for tier2 in range(self.num_tiers):
                if tier1 != tier2:  # Only connect different tiers
                    # Determine the tier distance (affects connection strength)
                    tier_distance = abs(tier1 - tier2)
                    
                    # Use the nonlocal pattern values based on tier distance
                    pattern_index = min(tier_distance - 1, len(self.nonlocal_pattern) - 1)
                    pattern_value = self.nonlocal_pattern[pattern_index]
                    
                    # Connection strength diminishes with tier distance
                    distance_factor = 1.0 / (1.0 + 0.5 * tier_distance)
                    
                    for i in range(self.tier_resolution):
                        for j in range(self.tier_resolution):
                            # Calculate the connection strength
                            # This creates a spiral-like pattern for inter-tier connections
                            phase_difference = 2 * np.pi * (i - j) / self.tier_resolution
                            spiral_factor = 0.5 + 0.5 * np.cos(phase_difference + tier_distance * np.pi/2)
                            
                            # Base connection strength
                            base_strength = (pattern_value / 9.0) * distance_factor * spiral_factor
                            
                            # Apply Digital Root 9 alignment if enabled
                            if self.use_dr9_alignment:
                                dr_i = self._digital_root(i + 1)
                                dr_j = self._digital_root(j + 1)
                                
                                # Boost connections between Tesla values
                                if dr_i in [3, 6, 9] and dr_j in [3, 6, 9]:
                                    base_strength *= 1.2
                                    
                                # Directional boost based on tier order
                                if tier1 < tier2:  # Ascending between tiers
                                    if dr_i < dr_j:  # Ascending digital roots
                                        base_strength *= 1.1
                                else:  # Descending between tiers
                                    if dr_i > dr_j:  # Descending digital roots
                                        base_strength *= 1.1
                            
                            # Store the connection strength
                            self.nonlocal_connections[tier1, tier2, i, j] = base_strength
                            
        # Normalize the nonlocal connections
        if np.sum(self.nonlocal_connections) > 0:
            self.nonlocal_connections /= np.max(self.nonlocal_connections)
    
    def _digital_root(self, n):
        """Calculate the digital root of a number"""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _euler_equations(self, t, state, moment_tensor):
        """
        Implement Euler's equations for rigid body rotation
        to simulate the Dzhanibekov effect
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
        # Using SVD for numerical stability
        u, _, vh = np.linalg.svd(new_orientation)
        self.orientations[tier][node] = u @ vh
        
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
        # Use local or nonlocal pattern based on position to create different frequencies
        pattern_value = 0
        if tier % 2 == 0:  # Even tiers use local pattern
            pattern_index = time_step % len(self.local_pattern)
            pattern_value = self.local_pattern[pattern_index]
        else:  # Odd tiers use nonlocal pattern
            pattern_index = time_step % len(self.nonlocal_pattern)
            pattern_value = self.nonlocal_pattern[pattern_index]
            
        # Calculate shift with pattern-dependent frequency
        pattern_frequency = pattern_value / 9.0
        shift = log_factor * np.sin(2 * np.pi * time_step * pattern_frequency / (10 + tier))
        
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
    
    def _calculate_local_energy_transfer(self, tier, node, time_step):
        """Calculate energy transfer within a tier using the local pattern"""
        # Energy exchange with other nodes in the same tier
        energy_change = 0.0
        
        for other_node in range(self.tier_resolution):
            if other_node != node:
                # Get connection strength
                connection = self.local_connections[tier, node, other_node]
                
                # Energy flows from higher to lower energy nodes
                energy_diff = self.energy_levels[tier, other_node] - self.energy_levels[tier, node]
                
                # Phase alignment affects energy transfer
                phase_diff = self.phase_angles[tier, other_node] - self.phase_angles[tier, node]
                phase_factor = 0.5 + 0.5 * np.cos(phase_diff)
                
                # Calculate energy transfer rate (symmetric pattern influences)
                # Use local pattern to modulate the transfer rate
                pattern_index = (node + other_node) % len(self.local_pattern)
                pattern_value = self.local_pattern[pattern_index]
                pattern_factor = pattern_value / 9.0
                
                # Combined energy transfer
                transfer = connection * energy_diff * phase_factor * pattern_factor * 0.05
                
                # Apply the transfer
                energy_change += transfer
        
        return energy_change
    
    def _calculate_nonlocal_energy_transfer(self, tier, node, time_step):
        """Calculate energy transfer between tiers using the nonlocal pattern"""
        # Energy exchange with nodes in other tiers
        energy_change = 0.0
        
        for other_tier in range(self.num_tiers):
            if other_tier != tier:
                # Connection strength in nonlocal connections
                for other_node in range(self.tier_resolution):
                    connection = self.nonlocal_connections[tier, other_tier, node, other_node]
                    
                    # Energy flows from higher to lower energy nodes
                    energy_diff = self.energy_levels[other_tier, other_node] - self.energy_levels[tier, node]
                    
                    # Phase alignment affects energy transfer
                    phase_diff = self.phase_angles[other_tier, other_node] - self.phase_angles[tier, node]
                    phase_factor = 0.5 + 0.5 * np.cos(phase_diff)
                    
                    # Calculate energy transfer rate (standard pattern influences)
                    # Use nonlocal pattern to modulate the transfer rate
                    pattern_index = abs(other_tier - tier) % len(self.nonlocal_pattern)
                    pattern_value = self.nonlocal_pattern[pattern_index]
                    pattern_factor = pattern_value / 9.0
                    
                    # Directional bias (3-6-9 creates preferred direction)
                    direction_bias = 1.0
                    if tier < other_tier:  # Upward flow preference
                        direction_bias = 1.2
                    
                    # Combined energy transfer (weaker than local transfer to prioritize local operations)
                    transfer = connection * energy_diff * phase_factor * pattern_factor * direction_bias * 0.03
                    
                    # Apply the transfer
                    energy_change += transfer
        
        return energy_change
    
    def _update_energy_distribution(self, tier, node, time_step, flip_occurred):
        """Update the energy distribution based on system dynamics"""
        # Base energy oscillation
        base_oscillation = 0.1 * np.sin(time_step / (tier + 1) + 
                                       2 * np.pi * node / self.tier_resolution)
        
        # Add energy spike if a flip occurred
        flip_effect = 0.5 if flip_occurred else 0.0
        
        # Local pattern for intra-tier effects
        local_pattern_index = time_step % len(self.local_pattern)
        local_tesla_value = self.local_pattern[local_pattern_index]
        local_mod = 0.1 * np.sin(local_tesla_value * time_step / 10)
        
        # Nonlocal pattern for inter-tier effects
        nonlocal_pattern_index = time_step % len(self.nonlocal_pattern)
        nonlocal_tesla_value = self.nonlocal_pattern[nonlocal_pattern_index]
        nonlocal_mod = 0.05 * np.sin(nonlocal_tesla_value * time_step / 15)
        
        # Digital root effect (DR9 alignment)
        dr_node = self._digital_root(node + 1)
        dr_effect = 0.0
        if dr_node in [3, 6, 9]:  # Tesla values have resonance
            dr_effect = 0.1 * np.sin(dr_node * time_step / 9)
        
        # Calculate new energy components
        old_energy = self.energy_levels[tier, node]
        
        # Local energy transfer (intra-tier using local pattern)
        local_transfer = self._calculate_local_energy_transfer(tier, node, time_step)
        
        # Non-local energy transfer (inter-tier using nonlocal pattern)
        nonlocal_transfer = self._calculate_nonlocal_energy_transfer(tier, node, time_step)
        
        # Combined energy change
        energy_change = base_oscillation + flip_effect + local_mod + nonlocal_mod + dr_effect + local_transfer + nonlocal_transfer
        
        # Calculate new energy
        new_energy = old_energy + energy_change
        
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
            radius = (tier + 1) * 3  # Tesla value as radius (3, 6, 9)
            x = radius * np.cos(theta)
            y = radius * np.sin(theta)
            
            # Weight by energy and polarization
            weights = self.energy_levels[tier] * (0.5 + 0.5 * np.sin(self.phase_angles[tier]))
            weights = weights / (np.sum(weights) + 1e-6)  # Normalize
            
            # Calculate weighted position
            center_x = np.sum(weights * x)
            center_y = np.sum(weights * y)
            
            # Z-coordinate based on time and tier patterns
            # Use the appropriate pattern for z-modulation
            if tier % 2 == 0:  # Even tiers use local pattern
                pattern_value = self.local_pattern[tier % len(self.local_pattern)]
                z_factor = 0.8  # Local pattern has less vertical spread
            else:  # Odd tiers use nonlocal pattern
                pattern_value = self.nonlocal_pattern[tier % len(self.nonlocal_pattern)]
                z_factor = 1.2  # Nonlocal pattern has more vertical spread
                
            # Calculate z position with appropriate pattern
            z = z_factor * np.sin(time_step / 5 + 2 * np.pi * tier / self.num_tiers + 
                      pattern_value * np.pi / 9)
            
            # Add this point to the braid path
            self.braid_paths[tier].append([center_x, center_y, z])
            
            # Limit the length of the path for memory efficiency
            if len(self.braid_paths[tier]) > 100:
                self.braid_paths[tier].pop(0)
    
    def _calculate_information_flow_efficiency(self):
        """Calculate the efficiency of information flow through the system"""
        # Analyze how well information would flow through the current state
        
        # 1. Calculate energy gradients within and between tiers
        local_gradients = []
        for tier in range(self.num_tiers):
            # Calculate average energy gradient within this tier
            energy = self.energy_levels[tier]
            gradient = np.abs(np.diff(energy, append=energy[0]))
            local_gradients.append(np.mean(gradient))
        
        nonlocal_gradients = []
        for t1 in range(self.num_tiers - 1):
            for t2 in range(t1 + 1, self.num_tiers):
                # Calculate average energy difference between tiers
                e1 = np.mean(self.energy_levels[t1])
                e2 = np.mean(self.energy_levels[t2])
                nonlocal_gradients.append(abs(e2 - e1))
        
        # 2. Calculate phase coherence within and between tiers
        local_coherence = []
        for tier in range(self.num_tiers):
            # Calculate phase coherence within this tier
            phases = self.phase_angles[tier]
            complex_phases = np.exp(1j * phases)
            coherence = abs(np.mean(complex_phases))
            local_coherence.append(coherence)
        
        nonlocal_coherence = []
        for t1 in range(self.num_tiers - 1):
            for t2 in range(t1 + 1, self.num_tiers):
                # Calculate phase coherence between tiers
                phases1 = self.phase_angles[t1]
                phases2 = self.phase_angles[t2]
                complex_phases1 = np.exp(1j * phases1)
                complex_phases2 = np.exp(1j * phases2)
                coherence = abs(np.mean(complex_phases1) - np.mean(complex_phases2))
                nonlocal_coherence.append(coherence)
        
        # 3. Combine metrics to calculate overall efficiency
        
        # Local efficiency (higher is better for local processing)
        if local_gradients:
            local_efficiency = np.mean(local_coherence) / (np.mean(local_gradients) + 1e-6)
        else:
            local_efficiency = 0
            
        # Nonlocal efficiency (higher gradients are better for directed flow)
        if nonlocal_gradients and nonlocal_coherence:
            nonlocal_efficiency = np.mean(nonlocal_gradients) * (1 - 0.5 * np.mean(nonlocal_coherence))
        else:
            nonlocal_efficiency = 0
            
        # Overall efficiency is a weighted combination
        # Prioritize both local and nonlocal efficiency for dual-pattern system
        overall_efficiency = 0.5 * local_efficiency + 0.5 * nonlocal_efficiency
        
        return overall_efficiency
        
    def _calculate_pattern_separation_quality(self):
        """Calculate how well the system separates local and nonlocal patterns"""
        # This measures how well the system maintains the distinction between
        # local (intra-tier) and nonlocal (inter-tier) processes
        
        # 1. Measure local resonance in each tier
        local_resonance = []
        for tier in range(self.num_tiers):
            # Local resonance is characterized by energy distribution matching local pattern
            local_pattern_energy = []
            for pattern_value in self.local_pattern:
                # Count how much energy is in nodes that resonate with this pattern value
                pattern_index = pattern_value % 9
                if pattern_index == 0:
                    pattern_index = 9
                    
                energy_sum = 0
                count = 0
                for node in range(self.tier_resolution):
                    dr_node = self._digital_root(node + 1)
                    if dr_node == pattern_index or dr_node % 3 == pattern_index % 3:
                        energy_sum += self.energy_levels[tier, node]
                        count += 1
                
                if count > 0:
                    local_pattern_energy.append(energy_sum / count)
                else:
                    local_pattern_energy.append(0)
            
            # Calculate how well the energy distribution matches the local pattern
            # Higher variance means better pattern matching
            if local_pattern_energy:
                local_resonance.append(np.std(local_pattern_energy))
            
        # 2. Measure nonlocal alignment between tiers
        nonlocal_resonance = []
        for pattern_index, pattern_value in enumerate(self.nonlocal_pattern):
            # For each component of the nonlocal pattern
            tier_resonance = []
            
            for tier in range(self.num_tiers):
                # Calculate resonance with this pattern component
                next_tier = (tier + pattern_index + 1) % self.num_tiers
                
                # Calculate phase difference between corresponding nodes
                phase_diffs = []
                for node in range(self.tier_resolution):
                    phase1 = self.phase_angles[tier, node]
                    phase2 = self.phase_angles[next_tier, node]
                    phase_diff = abs(np.cos(phase1 - phase2))
                    phase_diffs.append(phase_diff)
                
                if phase_diffs:
                    # Higher mean phase difference indicates better nonlocal resonance
                    tier_resonance.append(np.mean(phase_diffs))
            
            if tier_resonance:
                nonlocal_resonance.append(np.mean(tier_resonance))
        
        # 3. Calculate separation quality
        # Higher values mean better separation between local and nonlocal patterns
        if local_resonance and nonlocal_resonance:
            local_quality = np.mean(local_resonance)
            nonlocal_quality = np.mean(nonlocal_resonance)
            
            # Separation quality increases when both local and nonlocal patterns are strong
            # but operating independently
            separation_quality = local_quality * nonlocal_quality
            
            # Store the individual resonance values for analysis
            self.metrics['local_resonance'].append(local_quality)
            self.metrics['nonlocal_resonance'].append(nonlocal_quality)
            
            return separation_quality
        
        return 0
    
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
                
        # Calculate information flow efficiency
        flow_efficiency = self._calculate_information_flow_efficiency()
        self.metrics['information_flow_efficiency'].append(flow_efficiency)
        
        # Calculate pattern separation quality
        separation_quality = self._calculate_pattern_separation_quality()
        self.metrics['pattern_separation_quality'].append(separation_quality)
    
    def simulate_step(self, time_step):
        """
        Simulate a single time step of the hybrid braided toroidal system.
        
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
                
                # Update energy distribution using the dual pattern approach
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
                
                # Use the appropriate pattern value based on tier
                if tier % 2 == 0:  # Even tiers use local pattern
                    pattern_value = self.local_pattern[tier % len(self.local_pattern)]
                else:  # Odd tiers use nonlocal pattern
                    pattern_value = self.nonlocal_pattern[tier % len(self.nonlocal_pattern)]
                    
                state_data[3][tier] = {
                    'x': float(last_point[0]),
                    'y': float(last_point[1]),
                    'z': float(last_point[2]),
                    'tesla_value': int(pattern_value)
                }
        
        # Log the state
        self.temporal_logger.log_state(state_data)
    
    def run_simulation(self, steps=100):
        """
        Run a complete simulation of the hybrid braided toroidal system.
        
        Args:
            steps: Number of time steps to simulate
            
        Returns:
            Dictionary of simulation results
        """
        results = {
            'coherence_over_time': [],
            'energy_stability_over_time': [],
            'braiding_complexity_over_time': [],
            'information_flow_efficiency_over_time': [],
            'pattern_separation_quality_over_time': [],
            'local_resonance_over_time': [],
            'nonlocal_resonance_over_time': [],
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
                
            if self.metrics['information_flow_efficiency']:
                results['information_flow_efficiency_over_time'].append(
                    self.metrics['information_flow_efficiency'][-1])
                
            if self.metrics['pattern_separation_quality']:
                results['pattern_separation_quality_over_time'].append(
                    self.metrics['pattern_separation_quality'][-1])
                
            if self.metrics['local_resonance']:
                results['local_resonance_over_time'].append(
                    self.metrics['local_resonance'][-1])
                
            if self.metrics['nonlocal_resonance']:
                results['nonlocal_resonance_over_time'].append(
                    self.metrics['nonlocal_resonance'][-1])
            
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
    
    def visualize_hybrid_braided_structure(self, save_path=None):
        """
        Visualize the hybrid braided toroidal structure.
        
        Args:
            save_path: Path to save the visualization, or None to display
            
        Returns:
            The figure object
        """
        fig = plt.figure(figsize=(12, 10))
        ax = fig.add_subplot(111, projection='3d')
        
        # Set the color map based on tier and pattern
        colors = []
        for tier in range(self.num_tiers):
            if tier % 2 == 0:  # Even tiers use local pattern
                # Blue-green palette for local pattern
                colors.append(plt.cm.viridis(0.3 + 0.3 * tier / self.num_tiers))
            else:  # Odd tiers use nonlocal pattern
                # Yellow-red palette for nonlocal pattern
                colors.append(plt.cm.plasma(0.3 + 0.3 * tier / self.num_tiers))
        
        # Plot the braided paths
        for tier in range(self.num_tiers):
            if self.braid_paths[tier]:
                # Extract x, y, z coordinates
                path = np.array(self.braid_paths[tier])
                x = path[:, 0]
                y = path[:, 1]
                z = path[:, 2]
                
                # Get the pattern for this tier
                if tier % 2 == 0:  # Even tiers use local pattern
                    pattern_str = '-'.join(map(str, self.local_pattern))
                    pattern_type = "Local (6-9-6)"
                else:  # Odd tiers use nonlocal pattern
                    pattern_str = '-'.join(map(str, self.nonlocal_pattern))
                    pattern_type = "Nonlocal (3-6-9)"
                
                # Plot the path
                ax.plot(x, y, z, color=colors[tier], linewidth=2, 
                       label=f"Tier {tier+1} ({pattern_type})")
                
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
        
        local_pattern_str = '-'.join(map(str, self.local_pattern))
        nonlocal_pattern_str = '-'.join(map(str, self.nonlocal_pattern))
        
        ax.set_title(f"Hybrid Braided Toroidal Structure\nLocal: {local_pattern_str}, Nonlocal: {nonlocal_pattern_str}",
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
        fig, axes = plt.subplots(3, 2, figsize=(15, 18), sharex=True)
        
        # Plot coherence over time
        axes[0, 0].plot(simulation_results['coherence_over_time'], 'b-', linewidth=2)
        axes[0, 0].set_ylabel('System Coherence', fontsize=12)
        axes[0, 0].set_title('System Coherence Over Time', fontsize=14)
        axes[0, 0].grid(True, linestyle='--', alpha=0.7)
        
        # Plot energy stability over time
        axes[0, 1].plot(simulation_results['energy_stability_over_time'], 'g-', linewidth=2)
        axes[0, 1].set_ylabel('Energy Stability', fontsize=12)
        axes[0, 1].set_title('Energy Stability Over Time', fontsize=14)
        axes[0, 1].grid(True, linestyle='--', alpha=0.7)
        
        # Plot braiding complexity over time
        axes[1, 0].plot(simulation_results['braiding_complexity_over_time'], 'r-', linewidth=2)
        axes[1, 0].set_ylabel('Braiding Complexity', fontsize=12)
        axes[1, 0].set_title('Braiding Complexity Over Time', fontsize=14)
        axes[1, 0].grid(True, linestyle='--', alpha=0.7)
        
        # Plot information flow efficiency over time
        axes[1, 1].plot(simulation_results['information_flow_efficiency_over_time'], 'c-', linewidth=2)
        axes[1, 1].set_ylabel('Information Flow Efficiency', fontsize=12)
        axes[1, 1].set_title('Information Flow Efficiency Over Time', fontsize=14)
        axes[1, 1].grid(True, linestyle='--', alpha=0.7)
        
        # Plot pattern separation quality over time
        axes[2, 0].plot(simulation_results['pattern_separation_quality_over_time'], 'm-', linewidth=2)
        axes[2, 0].set_xlabel('Time Step', fontsize=12)
        axes[2, 0].set_ylabel('Pattern Separation Quality', fontsize=12)
        axes[2, 0].set_title('Pattern Separation Quality Over Time', fontsize=14)
        axes[2, 0].grid(True, linestyle='--', alpha=0.7)
        
        # Plot local and nonlocal resonance over time
        axes[2, 1].plot(simulation_results['local_resonance_over_time'], 'b-', linewidth=2, label='Local Resonance')
        axes[2, 1].plot(simulation_results['nonlocal_resonance_over_time'], 'r-', linewidth=2, label='Nonlocal Resonance')
        axes[2, 1].set_xlabel('Time Step', fontsize=12)
        axes[2, 1].set_ylabel('Resonance Strength', fontsize=12)
        axes[2, 1].set_title('Local vs. Nonlocal Resonance Over Time', fontsize=14)
        axes[2, 1].grid(True, linestyle='--', alpha=0.7)
        axes[2, 1].legend()
        
        # Add a main title
        local_pattern_str = '-'.join(map(str, self.local_pattern))
        nonlocal_pattern_str = '-'.join(map(str, self.nonlocal_pattern))
        
        fig.suptitle(f"Hybrid Braided Toroidal System Metrics\nLocal: {local_pattern_str}, Nonlocal: {nonlocal_pattern_str}",
                    fontsize=16)
        
        # Adjust layout
        plt.tight_layout(rect=[0, 0, 1, 0.97])
        
        # Save or show
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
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
        
        # Create color mapping based on tier pattern type
        bar_colors = []
        for tier in range(self.num_tiers):
            if tier % 2 == 0:  # Even tiers use local pattern (6-9-6)
                bar_colors.append('skyblue')
            else:  # Odd tiers use nonlocal pattern (3-6-9)
                bar_colors.append('salmon')
        
        # Plot energy means
        axes[0, 0].bar(tiers, energy_means, color=bar_colors, alpha=0.8)
        axes[0, 0].set_xlabel('Tier', fontsize=12)
        axes[0, 0].set_ylabel('Mean Energy Level', fontsize=12)
        axes[0, 0].set_title('Energy Distribution by Tier', fontsize=14)
        axes[0, 0].grid(True, linestyle='--', alpha=0.5, axis='y')
        
        # Plot coherence means
        axes[0, 1].bar(tiers, coherence_means, color=bar_colors, alpha=0.8)
        axes[0, 1].set_xlabel('Tier', fontsize=12)
        axes[0, 1].set_ylabel('Mean Coherence', fontsize=12)
        axes[0, 1].set_title('Coherence by Tier', fontsize=14)
        axes[0, 1].grid(True, linestyle='--', alpha=0.5, axis='y')
        
        # Plot polarization stability
        axes[1, 0].bar(tiers, pol_stability, color=bar_colors, alpha=0.8)
        axes[1, 0].set_xlabel('Tier', fontsize=12)
        axes[1, 0].set_ylabel('Polarization Stability', fontsize=12)
        axes[1, 0].set_title('Polarization Stability by Tier', fontsize=14)
        axes[1, 0].grid(True, linestyle='--', alpha=0.5, axis='y')
        
        # Plot frequency stability
        axes[1, 1].bar(tiers, freq_stability, color=bar_colors, alpha=0.8)
        axes[1, 1].set_xlabel('Tier', fontsize=12)
        axes[1, 1].set_ylabel('Frequency Stability', fontsize=12)
        axes[1, 1].set_title('Frequency Stability by Tier', fontsize=14)
        axes[1, 1].grid(True, linestyle='--', alpha=0.5, axis='y')
        
        # Add pattern type annotations
        for i, tier in enumerate(tiers):
            pattern_type = "Local (6-9-6)" if (i % 2 == 0) else "Nonlocal (3-6-9)"
            for ax in axes.flat:
                ax.annotate(f'{pattern_type}', 
                           xy=(tier, 0), 
                           xytext=(0, 10),
                           textcoords='offset points',
                           ha='center')
        
        # Add a main title
        local_pattern_str = '-'.join(map(str, self.local_pattern))
        nonlocal_pattern_str = '-'.join(map(str, self.nonlocal_pattern))
        
        fig.suptitle(f"Tier-Specific Metrics for Hybrid Braided Toroidal System\nLocal: {local_pattern_str}, Nonlocal: {nonlocal_pattern_str}",
                    fontsize=16)
        
        # Add a legend
        import matplotlib.patches as mpatches
        local_patch = mpatches.Patch(color='skyblue', label='Local Pattern Tier (6-9-6)')
        nonlocal_patch = mpatches.Patch(color='salmon', label='Nonlocal Pattern Tier (3-6-9)')
        fig.legend(handles=[local_patch, nonlocal_patch], loc='lower center', ncol=2, fontsize=12)
        
        # Adjust layout
        plt.tight_layout(rect=[0, 0, 1, 0.92])
        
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
        
        # Set the color map based on tier and pattern
        colors = []
        for tier in range(self.num_tiers):
            if tier % 2 == 0:  # Even tiers use local pattern
                # Blue-green palette for local pattern
                colors.append(plt.cm.viridis(0.3 + 0.3 * tier / self.num_tiers))
            else:  # Odd tiers use nonlocal pattern
                # Yellow-red palette for nonlocal pattern
                colors.append(plt.cm.plasma(0.3 + 0.3 * tier / self.num_tiers))
        
        # Create initial empty lines
        for tier in range(self.num_tiers):
            # Get the pattern for this tier
            if tier % 2 == 0:  # Even tiers use local pattern
                pattern_str = '-'.join(map(str, self.local_pattern))
                pattern_type = "Local"
            else:  # Odd tiers use nonlocal pattern
                pattern_str = '-'.join(map(str, self.nonlocal_pattern))
                pattern_type = "Nonlocal"
                
            line, = ax.plot([], [], [], color=colors[tier], linewidth=2,
                          label=f"Tier {tier+1} ({pattern_type})")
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
        
        # Add title
        local_pattern_str = '-'.join(map(str, self.local_pattern))
        nonlocal_pattern_str = '-'.join(map(str, self.nonlocal_pattern))
        
        ax.set_title(f"Hybrid Braided Toroidal Structure Evolution\nLocal: {local_pattern_str}, Nonlocal: {nonlocal_pattern_str}",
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
            ax.set_title(f"Hybrid Braided Toroidal Structure Evolution - Step {frame*10}")
            
            return lines + points
        
        # Create the animation
        anim = animation.FuncAnimation(fig, update, frames=len(braid_paths),
                                      init_func=init, blit=False, interval=200)
        
        # Save if requested
        if save_path:
            anim.save(save_path, writer='pillow', fps=5)
        
        return anim, fig
    
    def compare_with_single_patterns(self, simulation_steps=100):
        """
        Run comparison simulations to compare hybrid model with single-pattern models.
        
        Args:
            simulation_steps: Number of steps for each simulation
            
        Returns:
            Dictionary containing comparison metrics
        """
        print("Running comparative simulations between hybrid and single-pattern models...")
        
        # Create the results directory if it doesn't exist
        os.makedirs("./simulation_results", exist_ok=True)
        
        # 1. Run hybrid model simulation (already set up in the current instance)
        print("Simulating with hybrid model (local: 6-9-6, nonlocal: 3-6-9)...")
        hybrid_results = self.run_simulation(steps=simulation_steps)
        
        # Save hybrid model visualization
        self.visualize_hybrid_braided_structure(
            save_path="./simulation_results/hybrid_structure.png")
        
        self.visualize_metrics(
            hybrid_results, 
            save_path="./simulation_results/hybrid_metrics.png")
        
        self.visualize_tier_metrics(
            hybrid_results,
            save_path="./simulation_results/hybrid_tier_metrics.png")
        
        # 2. Create and run pure symmetric (6-9-6) model
        print("Simulating with pure symmetric model (6-9-6)...")
        # Create another instance using only symmetric pattern for both local and nonlocal
        symmetric_model = HybridBraidedToroidalSystem(
            num_tiers=self.num_tiers,
            tier_resolution=self.tier_resolution,
            local_pattern=[6, 9, 6],
            nonlocal_pattern=[6, 9, 6],
            use_dr9_alignment=self.use_dr9_alignment
        )
        
        symmetric_results = symmetric_model.run_simulation(steps=simulation_steps)
        
        # Save symmetric model visualization
        symmetric_model.visualize_hybrid_braided_structure(
            save_path="./simulation_results/symmetric_only_structure.png")
        
        symmetric_model.visualize_metrics(
            symmetric_results, 
            save_path="./simulation_results/symmetric_only_metrics.png")
        
        # 3. Create and run pure standard (3-6-9) model
        print("Simulating with pure standard model (3-6-9)...")
        # Create another instance using only standard pattern for both local and nonlocal
        standard_model = HybridBraidedToroidalSystem(
            num_tiers=self.num_tiers,
            tier_resolution=self.tier_resolution,
            local_pattern=[3, 6, 9],
            nonlocal_pattern=[3, 6, 9],
            use_dr9_alignment=self.use_dr9_alignment
        )
        
        standard_results = standard_model.run_simulation(steps=simulation_steps)
        
        # Save standard model visualization
        standard_model.visualize_hybrid_braided_structure(
            save_path="./simulation_results/standard_only_structure.png")
        
        standard_model.visualize_metrics(
            standard_results, 
            save_path="./simulation_results/standard_only_metrics.png")
        
        # 4. Calculate and compare metrics
        comparison = self._calculate_comparative_metrics(
            hybrid_results, symmetric_results, standard_results
        )
        
        # 5. Create visualization comparing all models
        self._create_comparison_visualization(
            hybrid_results, symmetric_results, standard_results, comparison
        )
        
        # 6. Save summary
        self._save_comparison_summary(comparison)
        
        print("Comparative simulation complete. Results saved to ./simulation_results/")
        
        return comparison
    
    def _calculate_comparative_metrics(self, hybrid_results, symmetric_results, standard_results):
        """Calculate comparison metrics between hybrid and single-pattern models"""
        comparison = {
            'coherence': {},
            'energy_stability': {},
            'braiding_complexity': {},
            'information_flow': {},
            'pattern_separation': {},
            'overall_score': {}
        }
        
        # Calculate average metrics
        # Coherence
        hybrid_coherence = np.mean(hybrid_results['coherence_over_time']) if hybrid_results['coherence_over_time'] else 0
        symmetric_coherence = np.mean(symmetric_results['coherence_over_time']) if symmetric_results['coherence_over_time'] else 0
        standard_coherence = np.mean(standard_results['coherence_over_time']) if standard_results['coherence_over_time'] else 0
        
        # Calculate percentage differences
        comparison['coherence']['hybrid_vs_symmetric'] = ((hybrid_coherence / symmetric_coherence) - 1) * 100 if symmetric_coherence > 0 else 0
        comparison['coherence']['hybrid_vs_standard'] = ((hybrid_coherence / standard_coherence) - 1) * 100 if standard_coherence > 0 else 0
        comparison['coherence']['best_model'] = 'Hybrid' if hybrid_coherence > max(symmetric_coherence, standard_coherence) else ('Symmetric' if symmetric_coherence > standard_coherence else 'Standard')
        
        # Energy stability
        hybrid_stability = np.mean(hybrid_results['energy_stability_over_time']) if hybrid_results['energy_stability_over_time'] else 0
        symmetric_stability = np.mean(symmetric_results['energy_stability_over_time']) if symmetric_results['energy_stability_over_time'] else 0
        standard_stability = np.mean(standard_results['energy_stability_over_time']) if standard_results['energy_stability_over_time'] else 0
        
        comparison['energy_stability']['hybrid_vs_symmetric'] = ((hybrid_stability / symmetric_stability) - 1) * 100 if symmetric_stability > 0 else 0
        comparison['energy_stability']['hybrid_vs_standard'] = ((hybrid_stability / standard_stability) - 1) * 100 if standard_stability > 0 else 0
        comparison['energy_stability']['best_model'] = 'Hybrid' if hybrid_stability > max(symmetric_stability, standard_stability) else ('Symmetric' if symmetric_stability > standard_stability else 'Standard')
        
        # Braiding complexity
        hybrid_complexity = np.mean(hybrid_results['braiding_complexity_over_time']) if hybrid_results['braiding_complexity_over_time'] else 0
        symmetric_complexity = np.mean(symmetric_results['braiding_complexity_over_time']) if symmetric_results['braiding_complexity_over_time'] else 0
        standard_complexity = np.mean(standard_results['braiding_complexity_over_time']) if standard_results['braiding_complexity_over_time'] else 0
        
        comparison['braiding_complexity']['hybrid_vs_symmetric'] = ((hybrid_complexity / symmetric_complexity) - 1) * 100 if symmetric_complexity > 0 else 0
        comparison['braiding_complexity']['hybrid_vs_standard'] = ((hybrid_complexity / standard_complexity) - 1) * 100 if standard_complexity > 0 else 0
        comparison['braiding_complexity']['best_model'] = 'Hybrid' if hybrid_complexity > max(symmetric_complexity, standard_complexity) else ('Symmetric' if symmetric_complexity > standard_complexity else 'Standard')
        
        # Information flow efficiency
        hybrid_flow = np.mean(hybrid_results['information_flow_efficiency_over_time']) if hybrid_results['information_flow_efficiency_over_time'] else 0
        symmetric_flow = np.mean(symmetric_results['information_flow_efficiency_over_time']) if symmetric_results['information_flow_efficiency_over_time'] else 0
        standard_flow = np.mean(standard_results['information_flow_efficiency_over_time']) if standard_results['information_flow_efficiency_over_time'] else 0
        
        comparison['information_flow']['hybrid_vs_symmetric'] = ((hybrid_flow / symmetric_flow) - 1) * 100 if symmetric_flow > 0 else 0
        comparison['information_flow']['hybrid_vs_standard'] = ((hybrid_flow / standard_flow) - 1) * 100 if standard_flow > 0 else 0
        comparison['information_flow']['best_model'] = 'Hybrid' if hybrid_flow > max(symmetric_flow, standard_flow) else ('Symmetric' if symmetric_flow > standard_flow else 'Standard')
        
        # Pattern separation quality
        hybrid_separation = np.mean(hybrid_results['pattern_separation_quality_over_time']) if hybrid_results['pattern_separation_quality_over_time'] else 0
        symmetric_separation = np.mean(symmetric_results['pattern_separation_quality_over_time']) if symmetric_results['pattern_separation_quality_over_time'] else 0
        standard_separation = np.mean(standard_results['pattern_separation_quality_over_time']) if standard_results['pattern_separation_quality_over_time'] else 0
        
        comparison['pattern_separation']['hybrid_vs_symmetric'] = ((hybrid_separation / symmetric_separation) - 1) * 100 if symmetric_separation > 0 else 0
        comparison['pattern_separation']['hybrid_vs_standard'] = ((hybrid_separation / standard_separation) - 1) * 100 if standard_separation > 0 else 0
        comparison['pattern_separation']['best_model'] = 'Hybrid' if hybrid_separation > max(symmetric_separation, standard_separation) else ('Symmetric' if symmetric_separation > standard_separation else 'Standard')
        
        # Calculate overall weighted score
        # Weights for each metric
        weights = {
            'coherence': 0.25,
            'energy_stability': 0.20,
            'braiding_complexity': 0.15,
            'information_flow': 0.25,
            'pattern_separation': 0.15
        }
        
        # Calculate weighted scores
        hybrid_score = (
            weights['coherence'] * hybrid_coherence + 
            weights['energy_stability'] * hybrid_stability +
            weights['braiding_complexity'] * hybrid_complexity +
            weights['information_flow'] * hybrid_flow +
            weights['pattern_separation'] * hybrid_separation
        )
        
        symmetric_score = (
            weights['coherence'] * symmetric_coherence + 
            weights['energy_stability'] * symmetric_stability +
            weights['braiding_complexity'] * symmetric_complexity +
            weights['information_flow'] * symmetric_flow +
            weights['pattern_separation'] * symmetric_separation
        )
        
        standard_score = (
            weights['coherence'] * standard_coherence + 
            weights['energy_stability'] * standard_stability +
            weights['braiding_complexity'] * standard_complexity +
            weights['information_flow'] * standard_flow +
            weights['pattern_separation'] * standard_separation
        )
        
        # Store overall scores
        comparison['overall_score']['hybrid'] = hybrid_score
        comparison['overall_score']['symmetric'] = symmetric_score
        comparison['overall_score']['standard'] = standard_score
        comparison['overall_score']['hybrid_vs_symmetric'] = ((hybrid_score / symmetric_score) - 1) * 100 if symmetric_score > 0 else 0
        comparison['overall_score']['hybrid_vs_standard'] = ((hybrid_score / standard_score) - 1) * 100 if standard_score > 0 else 0
        comparison['overall_score']['best_model'] = 'Hybrid' if hybrid_score > max(symmetric_score, standard_score) else ('Symmetric' if symmetric_score > standard_score else 'Standard')
        
        # Store raw values for reference
        comparison['raw_values'] = {
            'coherence': {
                'hybrid': hybrid_coherence,
                'symmetric': symmetric_coherence,
                'standard': standard_coherence
            },
            'energy_stability': {
                'hybrid': hybrid_stability,
                'symmetric': symmetric_stability,
                'standard': standard_stability
            },
            'braiding_complexity': {
                'hybrid': hybrid_complexity,
                'symmetric': symmetric_complexity,
                'standard': standard_complexity
            },
            'information_flow': {
                'hybrid': hybrid_flow,
                'symmetric': symmetric_flow,
                'standard': standard_flow
            },
            'pattern_separation': {
                'hybrid': hybrid_separation,
                'symmetric': symmetric_separation,
                'standard': standard_separation
            }
        }
        
        return comparison
        
    def _create_comparison_visualization(self, hybrid_results, symmetric_results, standard_results, comparison):
        """Create visualization comparing hybrid vs single-pattern models"""
        # 1. Create a bar chart comparing key metrics
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        
        # Metrics to compare
        metrics = [
            ('coherence', 'System Coherence'),
            ('energy_stability', 'Energy Stability'),
            ('braiding_complexity', 'Braiding Complexity'),
            ('information_flow', 'Information Flow'),
            ('pattern_separation', 'Pattern Separation'),
            ('overall_score', 'Overall Score')
        ]
        
        # Prepare data for plotting
        model_names = ['Hybrid', 'Symmetric', 'Standard']
        
        # Define colors
        colors = ['purple', 'blue', 'green']
        
        # Plot each metric
        for i, (metric_key, metric_name) in enumerate(metrics):
            row, col = i // 3, i % 3
            
            # Get values for this metric
            if metric_key == 'overall_score':
                values = [
                    comparison['overall_score']['hybrid'],
                    comparison['overall_score']['symmetric'],
                    comparison['overall_score']['standard']
                ]
            else:
                values = [
                    comparison['raw_values'][metric_key]['hybrid'],
                    comparison['raw_values'][metric_key]['symmetric'],
                    comparison['raw_values'][metric_key]['standard']
                ]
            
            # Create bar plot
            bars = axes[row, col].bar(model_names, values, color=colors, alpha=0.8)
            axes[row, col].set_title(metric_name, fontsize=14)
            axes[row, col].grid(True, linestyle='--', alpha=0.5, axis='y')
            
            # Highlight the best model
            best_model = comparison[metric_key]['best_model']
            best_index = model_names.index(best_model)
            bars[best_index].set_edgecolor('red')
            bars[best_index].set_linewidth(2)
            
            # Add value labels
            for bar in bars:
                height = bar.get_height()
                axes[row, col].text(
                    bar.get_x() + bar.get_width()/2.,
                    height + 0.02 * max(values),
                    f'{height:.3f}',
                    ha='center', va='bottom', fontsize=10
                )
        
        # Add improvement percentage annotations
        fig.text(0.5, 0.01, 
                f"Hybrid vs Symmetric: {comparison['overall_score']['hybrid_vs_symmetric']:.1f}% improvement | "
                f"Hybrid vs Standard: {comparison['overall_score']['hybrid_vs_standard']:.1f}% improvement",
                ha='center', fontsize=12)
        
        # Add a main title
        local_pattern_str = '-'.join(map(str, self.local_pattern))
        nonlocal_pattern_str = '-'.join(map(str, self.nonlocal_pattern))
        
        fig.suptitle(f"Model Comparison: Hybrid Dual-Pattern vs. Single-Pattern Approaches\n"
                    f"Hybrid uses Local: {local_pattern_str}, Nonlocal: {nonlocal_pattern_str}",
                    fontsize=16)
        
        # Adjust layout
        plt.tight_layout(rect=[0, 0.03, 1, 0.95])
        
        # Save the figure
        plt.savefig("./simulation_results/model_comparison.png", dpi=300, bbox_inches='tight')
        
        # 2. Create line plots comparing time series metrics
        fig, axes = plt.subplots(2, 2, figsize=(15, 12), sharex=True)
        
        # Time series to compare
        time_series = [
            ('coherence_over_time', 'System Coherence Over Time'),
            ('energy_stability_over_time', 'Energy Stability Over Time'),
            ('information_flow_efficiency_over_time', 'Information Flow Efficiency Over Time'),
            ('pattern_separation_quality_over_time', 'Pattern Separation Quality Over Time')
        ]
        
        # Plot each time series
        for i, (ts_key, ts_name) in enumerate(time_series):
            row, col = i // 2, i % 2
            
            # Plot hybrid model
            if hybrid_results[ts_key]:
                axes[row, col].plot(hybrid_results[ts_key], 'purple', label='Hybrid', linewidth=2)
            
            # Plot symmetric model
            if symmetric_results[ts_key]:
                axes[row, col].plot(symmetric_results[ts_key], 'blue', label='Symmetric', linewidth=2)
            
            # Plot standard model
            if standard_results[ts_key]:
                axes[row, col].plot(standard_results[ts_key], 'green', label='Standard', linewidth=2)
            
            axes[row, col].set_title(ts_name, fontsize=14)
            axes[row, col].grid(True, linestyle='--', alpha=0.7)
            axes[row, col].legend()
            
            # Add x-label to bottom plots
            if row == 1:
                axes[row, col].set_xlabel('Time Step', fontsize=12)
        
        # Add a main title
        fig.suptitle(f"Time Series Comparison: Hybrid Dual-Pattern vs. Single-Pattern Approaches\n"
                    f"Hybrid uses Local: {local_pattern_str}, Nonlocal: {nonlocal_pattern_str}",
                    fontsize=16)
        
        # Adjust layout
        plt.tight_layout(rect=[0, 0, 1, 0.95])
        
        # Save the figure
        plt.savefig("./simulation_results/time_series_comparison.png", dpi=300, bbox_inches='tight')
        
        plt.close(fig)
    
    def _save_comparison_summary(self, comparison):
        """Save a text summary of the model comparison"""
        with open("./simulation_results/hybrid_model_summary.txt", "w") as f:
            f.write("Hybrid Dual-Pattern Braided Toroidal System Simulation Summary\n")
            f.write("==========================================================\n\n")
            
            f.write("MODEL DESCRIPTION:\n")
            f.write(f"Local Pattern (intra-tier): {'-'.join(map(str, self.local_pattern))}\n")
            f.write(f"Nonlocal Pattern (inter-tier): {'-'.join(map(str, self.nonlocal_pattern))}\n\n")
            
            f.write("PERFORMANCE COMPARISON:\n")
            
            # Write coherence comparison
            f.write("1. System Coherence\n")
            f.write(f"   Hybrid Model: {comparison['raw_values']['coherence']['hybrid']:.4f}\n")
            f.write(f"   Symmetric Model: {comparison['raw_values']['coherence']['symmetric']:.4f}\n")
            f.write(f"   Standard Model: {comparison['raw_values']['coherence']['standard']:.4f}\n")
            f.write(f"   Improvement vs Symmetric: {comparison['coherence']['hybrid_vs_symmetric']:.2f}%\n")
            f.write(f"   Improvement vs Standard: {comparison['coherence']['hybrid_vs_standard']:.2f}%\n")
            f.write(f"   Best Model: {comparison['coherence']['best_model']}\n\n")
            
            # Write energy stability comparison
            f.write("2. Energy Stability\n")
            f.write(f"   Hybrid Model: {comparison['raw_values']['energy_stability']['hybrid']:.4f}\n")
            f.write(f"   Symmetric Model: {comparison['raw_values']['energy_stability']['symmetric']:.4f}\n")
            f.write(f"   Standard Model: {comparison['raw_values']['energy_stability']['standard']:.4f}\n")
            f.write(f"   Improvement vs Symmetric: {comparison['energy_stability']['hybrid_vs_symmetric']:.2f}%\n")
            f.write(f"   Improvement vs Standard: {comparison['energy_stability']['hybrid_vs_standard']:.2f}%\n")
            f.write(f"   Best Model: {comparison['energy_stability']['best_model']}\n\n")
            
            # Write braiding complexity comparison
            f.write("3. Braiding Complexity\n")
            f.write(f"   Hybrid Model: {comparison['raw_values']['braiding_complexity']['hybrid']:.4f}\n")
            f.write(f"   Symmetric Model: {comparison['raw_values']['braiding_complexity']['symmetric']:.4f}\n")
            f.write(f"   Standard Model: {comparison['raw_values']['braiding_complexity']['standard']:.4f}\n")
            f.write(f"   Improvement vs Symmetric: {comparison['braiding_complexity']['hybrid_vs_symmetric']:.2f}%\n")
            f.write(f"   Improvement vs Standard: {comparison['braiding_complexity']['hybrid_vs_standard']:.2f}%\n")
            f.write(f"   Best Model: {comparison['braiding_complexity']['best_model']}\n\n")
            
            # Write information flow comparison
            f.write("4. Information Flow Efficiency\n")
            f.write(f"   Hybrid Model: {comparison['raw_values']['information_flow']['hybrid']:.4f}\n")
            f.write(f"   Symmetric Model: {comparison['raw_values']['information_flow']['symmetric']:.4f}\n")
            f.write(f"   Standard Model: {comparison['raw_values']['information_flow']['standard']:.4f}\n")
            f.write(f"   Improvement vs Symmetric: {comparison['information_flow']['hybrid_vs_symmetric']:.2f}%\n")
            f.write(f"   Improvement vs Standard: {comparison['information_flow']['hybrid_vs_standard']:.2f}%\n")
            f.write(f"   Best Model: {comparison['information_flow']['best_model']}\n\n")
            
            # Write pattern separation comparison
            f.write("5. Pattern Separation Quality\n")
            f.write(f"   Hybrid Model: {comparison['raw_values']['pattern_separation']['hybrid']:.4f}\n")
            f.write(f"   Symmetric Model: {comparison['raw_values']['pattern_separation']['symmetric']:.4f}\n")
            f.write(f"   Standard Model: {comparison['raw_values']['pattern_separation']['standard']:.4f}\n")
            f.write(f"   Improvement vs Symmetric: {comparison['pattern_separation']['hybrid_vs_symmetric']:.2f}%\n")
            f.write(f"   Improvement vs Standard: {comparison['pattern_separation']['hybrid_vs_standard']:.2f}%\n")
            f.write(f"   Best Model: {comparison['pattern_separation']['best_model']}\n\n")
            
            # Write overall score comparison
            f.write("OVERALL SCORE:\n")
            f.write(f"Hybrid Model: {comparison['overall_score']['hybrid']:.4f}\n")
            f.write(f"Symmetric Model: {comparison['overall_score']['symmetric']:.4f}\n")
            f.write(f"Standard Model: {comparison['overall_score']['standard']:.4f}\n")
            f.write(f"Improvement vs Symmetric: {comparison['overall_score']['hybrid_vs_symmetric']:.2f}%\n")
            f.write(f"Improvement vs Standard: {comparison['overall_score']['hybrid_vs_standard']:.2f}%\n")
            f.write(f"Best Overall Model: {comparison['overall_score']['best_model']}\n\n")
            
            # Write conclusions
            f.write("CONCLUSIONS:\n")
            best_overall = comparison['overall_score']['best_model']
            strengths = []
            
            for metric in ['coherence', 'energy_stability', 'braiding_complexity', 'information_flow', 'pattern_separation']:
                if comparison[metric]['best_model'] == 'Hybrid':
                    strengths.append(metric.replace('_', ' '))
            
            if best_overall == 'Hybrid':
                f.write("The hybrid dual-pattern approach outperforms single-pattern models overall,\n")
                f.write(f"with particular strengths in: {', '.join(strengths)}.\n\n")
                
                f.write("The hybrid approach successfully leverages the benefits of both patterns:\n")
                f.write("- Symmetric Tesla pattern (6-9-6) for local tier optimization\n")
                f.write("- Standard Tesla pattern (3-6-9) for inter-tier pathways\n\n")
                
                f.write("This confirms the theoretical hypothesis that a dual-pattern architecture\n")
                f.write("creates a more efficient system by optimizing different aspects of the\n")
                f.write("toroidal structure using the most appropriate pattern for each domain.\n")
            else:
                f.write(f"The {best_overall.lower()} pattern approach showed better overall performance,\n")
                f.write("however the hybrid model still demonstrated strengths in specific metrics.\n\n")
                
                if strengths:
                    f.write(f"Hybrid model strengths: {', '.join(strengths)}\n\n")
                
                f.write("Further tuning of the hybrid model parameters may improve its performance.\n")

def run_hybrid_braided_toroidal_test():
    """
    Run a comprehensive test of the hybrid braided toroidal system and
    compare it with single-pattern models.
    
    Returns:
        Dictionary containing test results
    """
    # Make sure the results directory exists
    os.makedirs("./simulation_results", exist_ok=True)
    
    print("Running hybrid braided toroidal simulation test...")
    
    # Create hybrid model
    hybrid_model = HybridBraidedToroidalSystem(
        num_tiers=3,
        tier_resolution=9,
        local_pattern=[6, 9, 6],  # Symmetric pattern for local optimization
        nonlocal_pattern=[3, 6, 9],  # Standard pattern for inter-tier pathways
        use_dr9_alignment=True
    )
    
    # Run comparative simulation
    comparison = hybrid_model.compare_with_single_patterns(simulation_steps=100)
    
    # Print summary
    print("\nHybrid Braided Toroidal System Simulation Summary:")
    print("=================================================")
    print(f"Best Overall Model: {comparison['overall_score']['best_model']}")
    print(f"Hybrid vs Symmetric: {comparison['overall_score']['hybrid_vs_symmetric']:.2f}% improvement")
    print(f"Hybrid vs Standard: {comparison['overall_score']['hybrid_vs_standard']:.2f}% improvement")
    print("\nMetric-by-metric comparison:")
    
    metrics = [
        ('coherence', 'System Coherence'),
        ('energy_stability', 'Energy Stability'),
        ('braiding_complexity', 'Braiding Complexity'),
        ('information_flow', 'Information Flow'),
        ('pattern_separation', 'Pattern Separation')
    ]
    
    for metric_key, metric_name in metrics:
        print(f"- {metric_name}:")
        print(f"  Best Model: {comparison[metric_key]['best_model']}")
        print(f"  Hybrid vs Symmetric: {comparison[metric_key]['hybrid_vs_symmetric']:.2f}%")
        print(f"  Hybrid vs Standard: {comparison[metric_key]['hybrid_vs_standard']:.2f}%")
    
    return {
        'comparison': comparison,
        'model': hybrid_model
    }

if __name__ == "__main__":
    run_hybrid_braided_toroidal_test()