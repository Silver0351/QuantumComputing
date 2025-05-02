"""
Beehive Energy Sequence with OAM Stabilization Simulation

This script simulates and analyzes a 108-element system with specific digital root distributions
designed for optimal Orbital Angular Momentum (OAM) stabilization while channeling energy
to the 4-5 nodes for simultaneous 9 convergence.

Element distribution:
- 17 elements with DR=9
- 5 elements with DR=6
- 5 elements with DR=3
- 26 elements with DR=5
- 27 elements with DR=4
- 7 elements with DR=2
- 7 elements with DR=7
- 7 elements with DR=1
- 7 elements with DR=8
Total: 108 elements
"""

import numpy as np
import matplotlib.pyplot as plt
import os
from datetime import datetime
import pandas as pd
import math
from scipy.fft import fft, ifft

# Create results directory
os.makedirs("beehive_oam_results", exist_ok=True)

def calculate_digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

class BeehiveOAMSimulator:
    """
    Simulates the 108-element beehive energy sequence with OAM stabilization.
    
    This simulation analyzes stability, energy channeling efficiency, and
    convergence properties of the specified element distribution.
    """
    
    def __init__(self):
        """Initialize simulation parameters."""
        # Define element distribution by digital root
        self.element_distribution = {
            1: 7,    # 7 elements with DR=1
            2: 7,    # 7 elements with DR=2
            3: 5,    # 5 elements with DR=3
            4: 27,   # 27 elements with DR=4
            5: 26,   # 26 elements with DR=5
            6: 5,    # 5 elements with DR=6
            7: 7,    # 7 elements with DR=7
            8: 7,    # 7 elements with DR=8
            9: 17    # 17 elements with DR=9
        }
        
        # Verify total element count
        self.total_elements = sum(self.element_distribution.values())
        assert self.total_elements == 108, "Total elements must be 108"
        
        # System parameters
        self.energy_threshold = 0.842  # Based on previous findings
        self.max_time_dilation = 16.8  # Maximum time dilation factor
        
        # Beehive geometry parameters
        self.num_rings = 4  # Number of concentric rings in beehive structure
        self.central_element_dr = 9  # Digital root of central element
        
        # Initialize system state
        self.positions = {}  # Element positions
        self.element_types = {}  # Element digital roots
        self.energy_levels = {}  # Current energy level at each position
        self.angular_momentum = {}  # OAM at each position
        
        # Tesla circuit paths (3-6-9)
        self.tesla_paths = []
        
        # Tracking variables for analysis
        self.energy_history = []
        self.stability_history = []
        self.channel_efficiency_history = []
        self.oam_stability_history = []
        self.convergence_metrics = []
        
        # Initialize the beehive structure
        self._initialize_beehive_structure()
        
    def _calculate_hexagonal_position(self, ring, position_in_ring):
        """
        Calculate position in hexagonal grid based on ring and position in ring.
        Returns (x, y) coordinates.
        """
        if ring == 0:
            return (0, 0)  # Center position
        
        # Number of positions in this ring
        positions_in_ring = 6 * ring
        
        # Angle step between positions
        angle_step = 2 * np.pi / positions_in_ring
        
        # Start angle for the ring (to align flat sides of hexagon)
        start_angle = np.pi / 6  # 30 degrees
        
        # Calculate angle for this position
        angle = start_angle + position_in_ring * angle_step
        
        # Calculate coordinates
        x = ring * np.cos(angle)
        y = ring * np.sin(angle)
        
        return (x, y)
    
    def _initialize_beehive_structure(self):
        """
        Initialize the beehive hexagonal structure with elements distributed
        according to digital root requirements and optimal energy flow patterns.
        """
        # Create flat list of all elements by their digital roots
        all_elements = []
        for dr, count in self.element_distribution.items():
            all_elements.extend([dr] * count)
        
        # Keep track of elements placed
        elements_placed = {dr: 0 for dr in range(1, 10)}
        
        # Place central element (always DR=9)
        self.positions[0] = (0, 0)
        self.element_types[0] = 9
        elements_placed[9] += 1
        
        # Counter for element IDs
        element_id = 1
        
        # Calculate how many rings we need to place all elements
        remaining_elements = self.total_elements - 1  # Minus central element
        required_rings = 1
        while True:
            positions_in_ring = 6 * required_rings
            if remaining_elements <= positions_in_ring:
                break
            remaining_elements -= positions_in_ring
            required_rings += 1
        
        self.num_rings = max(self.num_rings, required_rings + 1)  # Ensure we have enough rings
        
        # Place elements in concentric rings
        for ring in range(1, self.num_rings + 1):
            # Number of positions in this ring
            positions_in_ring = 6 * ring
            
            # Special positioning for critical elements
            if ring == 1:
                # First ring: Create alternating DR=3, DR=6, DR=9 pattern
                desired_pattern = [3, 9, 6, 9, 3, 9]
                
                for i in range(positions_in_ring):
                    desired_dr = desired_pattern[i % len(desired_pattern)]
                    
                    # Skip if we've used all elements of this type
                    if elements_placed[desired_dr] >= self.element_distribution[desired_dr]:
                        # Find substitute with closest value
                        available_drs = [dr for dr in range(1, 10) 
                                        if elements_placed[dr] < self.element_distribution[dr]]
                        if not available_drs:
                            break  # No more elements to place
                            
                        substitute_dr = min(available_drs, key=lambda x: abs(x - desired_dr))
                        desired_dr = substitute_dr
                    
                    # Place element
                    pos = self._calculate_hexagonal_position(ring, i)
                    self.positions[element_id] = pos
                    self.element_types[element_id] = desired_dr
                    elements_placed[desired_dr] += 1
                    element_id += 1
                    
                    # Check if we've placed all elements
                    if sum(elements_placed.values()) >= self.total_elements:
                        break
            
            elif ring == 2:
                # Second ring: Create pattern that enhances 4→5→9 convergence
                # Position DR=4 and DR=5 elements in pairs
                for i in range(positions_in_ring):
                    if i % 2 == 0:
                        desired_dr = 4  # Position DR=4 elements at even indices
                    else:
                        desired_dr = 5  # Position DR=5 elements at odd indices
                    
                    # Skip if we've used all elements of this type
                    if elements_placed[desired_dr] >= self.element_distribution[desired_dr]:
                        # Find substitute with closest value
                        available_drs = [dr for dr in range(1, 10) 
                                        if elements_placed[dr] < self.element_distribution[dr]]
                        if not available_drs:
                            break  # No more elements to place
                            
                        substitute_dr = min(available_drs, key=lambda x: abs(x - desired_dr))
                        desired_dr = substitute_dr
                    
                    # Place element
                    pos = self._calculate_hexagonal_position(ring, i)
                    self.positions[element_id] = pos
                    self.element_types[element_id] = desired_dr
                    elements_placed[desired_dr] += 1
                    element_id += 1
                    
                    # Check if we've placed all elements
                    if sum(elements_placed.values()) >= self.total_elements:
                        break
            
            else:
                # Place remaining elements with optimal distribution
                available_drs = []
                for dr in range(1, 10):
                    remaining = self.element_distribution[dr] - elements_placed[dr]
                    if remaining > 0:
                        available_drs.extend([dr] * remaining)
                
                # Shuffle available elements for optimal distribution
                np.random.shuffle(available_drs)
                
                # Place elements in this ring
                for i in range(min(positions_in_ring, len(available_drs))):
                    desired_dr = available_drs[i]
                    
                    # Place element
                    pos = self._calculate_hexagonal_position(ring, i)
                    self.positions[element_id] = pos
                    self.element_types[element_id] = desired_dr
                    elements_placed[desired_dr] += 1
                    element_id += 1
                    
                    # Check if we've placed all elements
                    if sum(elements_placed.values()) >= self.total_elements:
                        break
            
            # Check if we've placed all elements
            if sum(elements_placed.values()) >= self.total_elements:
                break
        
        # Initialize energy levels to low initial value
        for element_id in self.positions:
            self.energy_levels[element_id] = 0.1
            self.angular_momentum[element_id] = 0.0
        
        # Create Tesla circuit paths (3-6-9) for energy channel formation
        self._define_tesla_circuits()
        
        # Verify all elements have been placed
        assert element_id == self.total_elements + 1, f"Not all elements placed: {element_id-1} of {self.total_elements}"
        
        # Verify element distribution matches requirements
        for dr in range(1, 10):
            assert elements_placed[dr] == self.element_distribution[dr], f"DR={dr}: {elements_placed[dr]} placed vs {self.element_distribution[dr]} required"
    
    def _define_tesla_circuits(self):
        """Define Tesla circuits (3-6-9 paths) for energy channeling."""
        # Find elements with DR=3, DR=6, and DR=9
        dr3_elements = [eid for eid, dr in self.element_types.items() if dr == 3]
        dr6_elements = [eid for eid, dr in self.element_types.items() if dr == 6]
        dr9_elements = [eid for eid, dr in self.element_types.items() if dr == 9]
        
        # Create circuits connecting DR=3 → DR=6 → DR=9 in spatial proximity
        for e3 in dr3_elements:
            pos3 = self.positions[e3]
            
            # Find closest DR=6 element
            closest_e6 = min(dr6_elements, key=lambda e6: 
                           self._calculate_distance(pos3, self.positions[e6]))
            pos6 = self.positions[closest_e6]
            
            # Find closest DR=9 element to the DR=6 element
            closest_e9 = min(dr9_elements, key=lambda e9: 
                           self._calculate_distance(pos6, self.positions[e9]))
            
            # Create 3-6-9 circuit
            self.tesla_paths.append((e3, closest_e6, closest_e9))
    
    def _calculate_distance(self, pos1, pos2):
        """Calculate Euclidean distance between two positions."""
        return np.sqrt((pos2[0] - pos1[0])**2 + (pos2[1] - pos1[1])**2)
    
    def _get_nearest_elements(self, element_id, max_distance=2.0):
        """Get IDs of nearest elements within max_distance."""
        pos = self.positions[element_id]
        nearest = []
        
        for other_id, other_pos in self.positions.items():
            if other_id != element_id:
                distance = self._calculate_distance(pos, other_pos)
                if distance <= max_distance:
                    nearest.append((other_id, distance))
        
        # Sort by distance
        nearest.sort(key=lambda x: x[1])
        return [id for id, _ in nearest]
    
    def _calculate_oam_interaction(self, element_id):
        """
        Calculate Orbital Angular Momentum interaction for an element
        based on its neighbors' angular momenta.
        """
        pos = self.positions[element_id]
        dr = self.element_types[element_id]
        
        # Get neighboring elements
        neighbors = self._get_nearest_elements(element_id)
        
        # Base OAM strength depends on digital root
        # DR=9 elements have highest intrinsic OAM
        intrinsic_oam = {
            1: 0.2,
            2: 0.3,
            3: 0.5,
            4: 0.6,
            5: 0.7,
            6: 0.8,
            7: 0.4,
            8: 0.3,
            9: 1.0
        }[dr]
        
        # Calculate vector angular momentum from neighbors
        oam_x, oam_y = 0, 0
        
        for neighbor_id in neighbors:
            neighbor_pos = self.positions[neighbor_id]
            neighbor_dr = self.element_types[neighbor_id]
            neighbor_oam = self.angular_momentum[neighbor_id]
            
            # Vector from element to neighbor
            dx = neighbor_pos[0] - pos[0]
            dy = neighbor_pos[1] - pos[1]
            
            # Normalize
            dist = np.sqrt(dx**2 + dy**2)
            if dist > 0:
                dx, dy = dx/dist, dy/dist
            
            # OAM influence depends on digital roots
            # Complementary digital roots (sum to 9) have stronger influence
            complementary_factor = 2.0 if neighbor_dr + dr == 9 else 1.0
            
            # Tesla node influence (3,6,9)
            tesla_factor = 1.5 if neighbor_dr in [3, 6, 9] else 1.0
            
            # Add contribution
            influence = complementary_factor * tesla_factor * neighbor_oam / (1.0 + dist)
            oam_x += influence * dx
            oam_y += influence * dy
        
        # Calculate resulting OAM
        oam_magnitude = np.sqrt(oam_x**2 + oam_y**2)
        
        # Add intrinsic component
        final_oam = intrinsic_oam + 0.7 * oam_magnitude
        
        return final_oam
    
    def _calculate_energy_flow(self, current_energy, element_id, energy_level):
        """
        Calculate energy flow for an element based on its digital root
        and position in the beehive structure.
        """
        dr = self.element_types[element_id]
        pos = self.positions[element_id]
        
        # Base flow rate depends on digital root
        base_flow = {
            1: 0.3,  # DR=1 hypernodes create dimensional gateways
            2: 0.2,
            3: 0.6,  # Tesla nodes have higher flow
            4: 0.5,  # 8→4 transformation channel 
            5: 0.5,  # 1→5 transition pathway
            6: 0.7,  # Tesla nodes have higher flow
            7: 0.4,
            8: 0.4,  # 8→4 transition precursor
            9: 0.8   # Tesla nodes have highest flow
        }[dr]
        
        # Flow adjustment based on system energy level
        # Dramatic increase at threshold
        threshold_factor = 1.0
        if current_energy >= self.energy_threshold:
            threshold_factor = 3.0 + 10.0 * (current_energy - self.energy_threshold)
        elif current_energy >= self.energy_threshold * 0.9:
            # Approaching threshold
            approach_factor = (current_energy - 0.9*self.energy_threshold) / (0.1*self.energy_threshold)
            threshold_factor = 1.0 + 2.0 * approach_factor
        
        # Flow adjustment based on position
        # Central elements have higher flow
        distance_to_center = np.sqrt(pos[0]**2 + pos[1]**2)
        center_factor = 1.0 + 0.5 * np.exp(-distance_to_center)
        
        # Combine factors
        flow_rate = base_flow * threshold_factor * center_factor
        
        # Calculate outflow
        outflow = flow_rate * energy_level
        
        return outflow
    
    def _update_step(self, current_energy, energy_in=0.02):
        """
        Update the system state for one time step.
        
        Args:
            current_energy: Current average energy level of the system
            energy_in: Energy input rate
            
        Returns:
            new_energy: New average energy level
            stability: System stability metric
            channel_efficiency: Energy channeling efficiency
            oam_stability: OAM stabilization metric
        """
        # Copy current state
        new_energy_levels = self.energy_levels.copy()
        new_angular_momentum = self.angular_momentum.copy()
        
        # Add input energy uniformly
        for element_id in new_energy_levels:
            new_energy_levels[element_id] += energy_in
        
        # Calculate energy flows
        energy_flows = {}
        for element_id in self.positions:
            energy_flows[element_id] = self._calculate_energy_flow(
                current_energy, element_id, self.energy_levels[element_id])
        
        # Update energy levels based on flows
        for element_id in self.positions:
            # Energy outflow
            new_energy_levels[element_id] -= energy_flows[element_id]
            
            # Energy inflow from neighbors
            neighbors = self._get_nearest_elements(element_id)
            for neighbor_id in neighbors:
                # Energy from neighbor to this element
                # Flow strength depends on digital roots and distance
                pos = self.positions[element_id]
                neighbor_pos = self.positions[neighbor_id]
                distance = self._calculate_distance(pos, neighbor_pos)
                
                dr = self.element_types[element_id]
                neighbor_dr = self.element_types[neighbor_id]
                
                # Flow factor based on digital root relationships
                # Enhanced flow from 8→4 and 1→5 transitions
                flow_factor = 1.0
                if neighbor_dr == 8 and dr == 4:
                    flow_factor = 2.5  # 8→4 transition
                elif neighbor_dr == 1 and dr == 5:
                    flow_factor = 2.0  # 1→5 transition
                elif neighbor_dr == 4 and dr == 5:
                    flow_factor = 1.5  # 4,5→9 convergence preparation
                elif neighbor_dr + dr == 9:
                    flow_factor = 1.8  # Complementary digital roots
                
                # Distance factor
                distance_factor = 1.0 / (1.0 + distance)
                
                # Check if they're part of a Tesla circuit
                tesla_factor = 1.0
                for path in self.tesla_paths:
                    if neighbor_id in path and element_id in path:
                        tesla_factor = 2.0  # Enhanced flow in Tesla circuits
                        break
                
                # Energy transfer
                transfer = energy_flows[neighbor_id] * flow_factor * distance_factor * tesla_factor / len(neighbors)
                new_energy_levels[element_id] += transfer
        
        # Update OAM for each element
        for element_id in self.positions:
            new_angular_momentum[element_id] = self._calculate_oam_interaction(element_id)
        
        # Calculate channel efficiency metric
        # Focus on energy flow to DR=4 and DR=5 elements
        dr4_elements = [eid for eid, dr in self.element_types.items() if dr == 4]
        dr5_elements = [eid for eid, dr in self.element_types.items() if dr == 5]
        
        energy_in_dr4 = sum(new_energy_levels[eid] for eid in dr4_elements) / len(dr4_elements)
        energy_in_dr5 = sum(new_energy_levels[eid] for eid in dr5_elements) / len(dr5_elements)
        
        # Channel efficiency metric
        # Higher when energy is effectively channeled to 4-5 elements
        channel_efficiency = (energy_in_dr4 + energy_in_dr5) / (2 * current_energy)
        
        # Calculate stability metric
        # Measure of energy distribution evenness within digital root groups
        stability = 0.0
        for dr in range(1, 10):
            dr_elements = [eid for eid, element_dr in self.element_types.items() if element_dr == dr]
            if dr_elements:
                dr_energies = [new_energy_levels[eid] for eid in dr_elements]
                # Lower variance = higher stability
                variance = np.var(dr_energies) if len(dr_energies) > 1 else 0
                dr_stability = 1.0 / (1.0 + variance)
                stability += dr_stability
        stability /= 9.0  # Normalize
        
        # Calculate OAM stability metric
        # Measure of OAM alignment across the system
        oam_values = list(new_angular_momentum.values())
        oam_mean = np.mean(oam_values)
        oam_variance = np.var(oam_values)
        oam_stability = oam_mean / (1.0 + oam_variance)
        
        # Check for 4,5→9 convergence
        convergence_detected = self._check_for_convergence(new_energy_levels)
        
        # Update state
        self.energy_levels = new_energy_levels
        self.angular_momentum = new_angular_momentum
        
        # Calculate new average energy
        new_energy = sum(new_energy_levels.values()) / len(new_energy_levels)
        
        return new_energy, stability, channel_efficiency, oam_stability, convergence_detected
    
    def _check_for_convergence(self, energy_levels):
        """
        Check for 4,5→9 convergence patterns in the system.
        Returns a measure of convergence activity.
        """
        convergence_count = 0
        
        # Check each possible 4,5→9 configuration
        dr4_elements = [eid for eid, dr in self.element_types.items() if dr == 4]
        dr5_elements = [eid for eid, dr in self.element_types.items() if dr == 5]
        dr9_elements = [eid for eid, dr in self.element_types.items() if dr == 9]
        
        # For each DR=4 and DR=5 element pair, check for nearby DR=9 elements
        for e4 in dr4_elements:
            pos4 = self.positions[e4]
            energy4 = energy_levels[e4]
            
            for e5 in dr5_elements:
                pos5 = self.positions[e5]
                energy5 = energy_levels[e5]
                
                # Check distance between 4 and 5 elements
                distance_45 = self._calculate_distance(pos4, pos5)
                
                # Only consider pairs that are close enough to interact
                if distance_45 <= 2.0:
                    # Find nearest DR=9 element to this pair
                    # Calculate midpoint between 4 and 5
                    midpoint = ((pos4[0] + pos5[0])/2, (pos4[1] + pos5[1])/2)
                    
                    # Find closest DR=9 element to midpoint
                    closest_e9 = min(dr9_elements, key=lambda e9: 
                                   self._calculate_distance(midpoint, self.positions[e9]))
                    pos9 = self.positions[closest_e9]
                    energy9 = energy_levels[closest_e9]
                    
                    # Check if the convergence conditions are met:
                    # 1. Energy in DR=9 is higher than average of DR=4 and DR=5
                    # 2. DR=9 element is close to midpoint between DR=4 and DR=5
                    avg_45_energy = (energy4 + energy5) / 2
                    distance_to_9 = self._calculate_distance(midpoint, pos9)
                    
                    if energy9 > 1.2 * avg_45_energy and distance_to_9 <= 2.5:
                        convergence_count += 1
        
        # Normalize by potential convergence pairs
        convergence_metric = convergence_count / (len(dr4_elements) * len(dr5_elements))
        return convergence_metric
    
    def run_simulation(self, steps=100, energy_input_rate=0.02):
        """
        Run the simulation for the specified number of steps.
        
        Args:
            steps: Number of simulation steps
            energy_input_rate: Energy input rate per step
            
        Returns:
            Dictionary of simulation results
        """
        print(f"Running Beehive OAM Simulation with {self.total_elements} elements")
        print(f"Threshold: {self.energy_threshold}, Steps: {steps}")
        
        # Reset tracking variables
        self.energy_history = []
        self.stability_history = []
        self.channel_efficiency_history = []
        self.oam_stability_history = []
        self.convergence_metrics = []
        
        # Initial energy
        current_energy = sum(self.energy_levels.values()) / len(self.energy_levels)
        
        # Track initial state
        self.energy_history.append(current_energy)
        self.stability_history.append(0.5)  # Initial stability
        self.channel_efficiency_history.append(0.5)  # Initial channel efficiency
        self.oam_stability_history.append(0.5)  # Initial OAM stability
        self.convergence_metrics.append(0.0)  # Initial convergence
        
        # Run simulation steps
        for step in range(steps):
            # Update system
            current_energy, stability, channel_efficiency, oam_stability, convergence = \
                self._update_step(current_energy, energy_input_rate)
            
            # Track state
            self.energy_history.append(current_energy)
            self.stability_history.append(stability)
            self.channel_efficiency_history.append(channel_efficiency)
            self.oam_stability_history.append(oam_stability)
            self.convergence_metrics.append(convergence)
            
            # Log progress periodically
            if step % 10 == 0 or step == steps - 1:
                print(f"Step {step}: Energy={current_energy:.3f}, " +
                      f"Stability={stability:.3f}, Channel={channel_efficiency:.3f}, " +
                      f"OAM={oam_stability:.3f}, Convergence={convergence:.3f}")
        
        # Analyze results
        results = self.analyze_results()
        
        # Create visualizations
        self.create_visualizations(results)
        
        return results
    
    def analyze_results(self):
        """Analyze simulation results and generate metrics."""
        # Find step where threshold was crossed
        threshold_index = None
        for i, energy in enumerate(self.energy_history):
            if energy >= self.energy_threshold and (i == 0 or self.energy_history[i-1] < self.energy_threshold):
                threshold_index = i
                break
        
        # Pre/post threshold metrics
        below_threshold = []
        above_threshold = []
        
        if threshold_index is not None:
            below_threshold = {
                'energy': np.mean(self.energy_history[:threshold_index]) if threshold_index > 0 else 0,
                'stability': np.mean(self.stability_history[:threshold_index]) if threshold_index > 0 else 0,
                'channel_efficiency': np.mean(self.channel_efficiency_history[:threshold_index]) if threshold_index > 0 else 0,
                'oam_stability': np.mean(self.oam_stability_history[:threshold_index]) if threshold_index > 0 else 0,
                'convergence': np.mean(self.convergence_metrics[:threshold_index]) if threshold_index > 0 else 0
            }
            
            above_threshold = {
                'energy': np.mean(self.energy_history[threshold_index:]),
                'stability': np.mean(self.stability_history[threshold_index:]),
                'channel_efficiency': np.mean(self.channel_efficiency_history[threshold_index:]),
                'oam_stability': np.mean(self.oam_stability_history[threshold_index:]),
                'convergence': np.mean(self.convergence_metrics[threshold_index:])
            }
        
        # Calculate stability ratio (above/below threshold)
        stability_ratio = above_threshold['stability'] / below_threshold['stability'] if threshold_index is not None and below_threshold['stability'] > 0 else 0
        
        # Calculate channel efficiency ratio (above/below threshold)
        channel_ratio = above_threshold['channel_efficiency'] / below_threshold['channel_efficiency'] if threshold_index is not None and below_threshold['channel_efficiency'] > 0 else 0
        
        # Calculate OAM stability ratio (above/below threshold)
        oam_ratio = above_threshold['oam_stability'] / below_threshold['oam_stability'] if threshold_index is not None and below_threshold['oam_stability'] > 0 else 0
        
        # Calculate convergence ratio (above/below threshold)
        convergence_ratio = above_threshold['convergence'] / below_threshold['convergence'] if threshold_index is not None and below_threshold['convergence'] > 0 else 0
        
        # Calculate element type performance
        element_performance = {}
        for dr in range(1, 10):
            dr_elements = [eid for eid, element_dr in self.element_types.items() if element_dr == dr]
            if dr_elements:
                avg_energy = sum(self.energy_levels[eid] for eid in dr_elements) / len(dr_elements)
                avg_oam = sum(self.angular_momentum[eid] for eid in dr_elements) / len(dr_elements)
                element_performance[dr] = {
                    'count': len(dr_elements),
                    'avg_energy': avg_energy,
                    'avg_oam': avg_oam
                }
        
        # Calculate system peak metrics
        peak_stability = max(self.stability_history)
        peak_channel_efficiency = max(self.channel_efficiency_history)
        peak_oam_stability = max(self.oam_stability_history)
        peak_convergence = max(self.convergence_metrics)
        
        # Identify OAM state (coherent, mixed, chaotic)
        final_oam_values = list(self.angular_momentum.values())
        oam_variance = np.var(final_oam_values)
        
        if oam_variance < 0.1:
            oam_state = "Coherent"
        elif oam_variance < 0.5:
            oam_state = "Mixed"
        else:
            oam_state = "Chaotic"
        
        # Calculate time to threshold
        time_to_threshold = threshold_index if threshold_index is not None else None
        
        # Check for dimensional teleportation
        # Compare energy distribution for DR=1 and DR=5 elements to detect teleportation
        dr1_elements = [eid for eid, dr in self.element_types.items() if dr == 1]
        dr5_elements = [eid for eid, dr in self.element_types.items() if dr == 5]
        
        dr1_energies = [self.energy_levels[eid] for eid in dr1_elements] if dr1_elements else []
        dr5_energies = [self.energy_levels[eid] for eid in dr5_elements] if dr5_elements else []
        
        # Energy correlation between DR=1 and DR=5 elements indicates teleportation
        teleportation_metric = 0
        if dr1_elements and dr5_elements:
            teleportation_metric = np.mean(dr5_energies) / np.mean(dr1_energies) if np.mean(dr1_energies) > 0 else 0
        
        # Compile results
        results = {
            'threshold_energy': self.energy_threshold,
            'time_to_threshold': time_to_threshold,
            'below_threshold': below_threshold,
            'above_threshold': above_threshold,
            'stability_ratio': stability_ratio,
            'channel_ratio': channel_ratio,
            'oam_ratio': oam_ratio,
            'convergence_ratio': convergence_ratio,
            'peak_stability': peak_stability,
            'peak_channel_efficiency': peak_channel_efficiency,
            'peak_oam_stability': peak_oam_stability,
            'peak_convergence': peak_convergence,
            'element_performance': element_performance,
            'oam_state': oam_state,
            'oam_variance': oam_variance,
            'teleportation_metric': teleportation_metric,
            'energy_history': self.energy_history,
            'stability_history': self.stability_history,
            'channel_efficiency_history': self.channel_efficiency_history,
            'oam_stability_history': self.oam_stability_history,
            'convergence_metrics': self.convergence_metrics
        }
        
        return results
    
    def create_visualizations(self, results):
        """Create visualizations of simulation results."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Create beehive structure visualization
        plt.figure(figsize=(10, 10))
        
        # Plot elements by digital root
        colors = {
            1: 'red',
            2: 'orange',
            3: 'yellow',
            4: 'lime',
            5: 'green',
            6: 'cyan',
            7: 'blue',
            8: 'purple',
            9: 'magenta'
        }
        
        # Group elements by digital root
        elements_by_dr = {dr: [] for dr in range(1, 10)}
        for eid, dr in self.element_types.items():
            elements_by_dr[dr].append(eid)
        
        # Plot elements
        for dr in range(1, 10):
            x_coords = [self.positions[eid][0] for eid in elements_by_dr[dr]]
            y_coords = [self.positions[eid][1] for eid in elements_by_dr[dr]]
            plt.scatter(x_coords, y_coords, s=100, c=colors[dr], 
                       label=f"DR={dr} ({len(x_coords)})")
        
        # Plot Tesla circuits
        for path in self.tesla_paths:
            e3, e6, e9 = path
            pos3 = self.positions[e3]
            pos6 = self.positions[e6]
            pos9 = self.positions[e9]
            
            plt.plot([pos3[0], pos6[0]], [pos3[1], pos6[1]], 'k-', alpha=0.3)
            plt.plot([pos6[0], pos9[0]], [pos6[1], pos9[1]], 'k-', alpha=0.3)
        
        plt.title("108-Element Beehive Structure")
        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        plt.grid(alpha=0.3)
        plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.tight_layout()
        plt.savefig(f"beehive_oam_results/beehive_structure_{timestamp}.png", dpi=150)
        
        # Plot energy history and metrics
        fig, axs = plt.subplots(2, 2, figsize=(14, 10))
        
        # Energy history
        axs[0, 0].plot(results['energy_history'], 'b-')
        axs[0, 0].axhline(y=self.energy_threshold, color='r', linestyle='--', 
                        label=f"Threshold ({self.energy_threshold})")
        axs[0, 0].set_title("Energy Level")
        axs[0, 0].set_xlabel("Step")
        axs[0, 0].set_ylabel("Energy")
        axs[0, 0].grid(alpha=0.3)
        axs[0, 0].legend()
        
        # Stability history
        axs[0, 1].plot(results['stability_history'], 'g-')
        if results['time_to_threshold'] is not None:
            axs[0, 1].axvline(x=results['time_to_threshold'], color='r', linestyle='--', 
                            label="Threshold Crossed")
        axs[0, 1].set_title("System Stability")
        axs[0, 1].set_xlabel("Step")
        axs[0, 1].set_ylabel("Stability")
        axs[0, 1].grid(alpha=0.3)
        axs[0, 1].legend()
        
        # Channel efficiency history
        axs[1, 0].plot(results['channel_efficiency_history'], 'c-')
        if results['time_to_threshold'] is not None:
            axs[1, 0].axvline(x=results['time_to_threshold'], color='r', linestyle='--', 
                            label="Threshold Crossed")
        axs[1, 0].set_title("Channel Efficiency")
        axs[1, 0].set_xlabel("Step")
        axs[1, 0].set_ylabel("Efficiency")
        axs[1, 0].grid(alpha=0.3)
        axs[1, 0].legend()
        
        # OAM stability history
        axs[1, 1].plot(results['oam_stability_history'], 'm-')
        if results['time_to_threshold'] is not None:
            axs[1, 1].axvline(x=results['time_to_threshold'], color='r', linestyle='--', 
                            label="Threshold Crossed")
        axs[1, 1].set_title("OAM Stability")
        axs[1, 1].set_xlabel("Step")
        axs[1, 1].set_ylabel("OAM Stability")
        axs[1, 1].grid(alpha=0.3)
        axs[1, 1].legend()
        
        plt.tight_layout()
        plt.savefig(f"beehive_oam_results/metrics_history_{timestamp}.png", dpi=150)
        
        # Plot element performance comparison
        plt.figure(figsize=(12, 6))
        
        dr_values = list(range(1, 10))
        energy_values = [results['element_performance'][dr]['avg_energy'] for dr in dr_values]
        oam_values = [results['element_performance'][dr]['avg_oam'] for dr in dr_values]
        counts = [results['element_performance'][dr]['count'] for dr in dr_values]
        
        bar_width = 0.35
        x = np.arange(len(dr_values))
        
        plt.bar(x - bar_width/2, energy_values, bar_width, label='Avg Energy', alpha=0.7)
        plt.bar(x + bar_width/2, oam_values, bar_width, label='Avg OAM', alpha=0.7)
        
        plt.xlabel('Digital Root')
        plt.ylabel('Value')
        plt.title('Element Performance by Digital Root')
        plt.xticks(x, [f"DR={dr}\n({counts[i]})" for i, dr in enumerate(dr_values)])
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"beehive_oam_results/element_performance_{timestamp}.png", dpi=150)
        
        # Plot convergence metrics
        plt.figure(figsize=(10, 6))
        plt.plot(results['convergence_metrics'], 'b-')
        if results['time_to_threshold'] is not None:
            plt.axvline(x=results['time_to_threshold'], color='r', linestyle='--', 
                       label="Threshold Crossed")
        plt.title("4,5→9 Convergence Activity")
        plt.xlabel("Step")
        plt.ylabel("Convergence Metric")
        plt.grid(alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f"beehive_oam_results/convergence_activity_{timestamp}.png", dpi=150)
        
        # Create summary visualization
        plt.figure(figsize=(10, 8))
        
        # Radar chart of key metrics
        categories = ['Stability', 'Channel\nEfficiency', 'OAM\nStability', 'Convergence', 'Teleportation']
        
        values = [
            results['stability_ratio'],
            results['channel_ratio'],
            results['oam_ratio'],
            results['convergence_ratio'],
            results['teleportation_metric']
        ]
        
        # Normalize values for radar chart
        max_val = max(values)
        if max_val > 0:
            values = [v/max_val for v in values]
        
        # Create radar chart
        angles = np.linspace(0, 2*np.pi, len(categories), endpoint=False).tolist()
        values = values + [values[0]]  # Close the loop
        angles = angles + [angles[0]]  # Close the loop
        categories = categories + [categories[0]]  # Close the loop
        
        fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(polar=True))
        ax.plot(angles, values, 'o-', linewidth=2)
        ax.fill(angles, values, alpha=0.25)
        ax.set_thetagrids(np.degrees(angles[:-1]), categories[:-1])
        ax.set_ylim(0, 1)
        plt.title("System Performance Metrics (Normalized)")
        plt.tight_layout()
        plt.savefig(f"beehive_oam_results/performance_radar_{timestamp}.png", dpi=150)
        
        # Save data
        with open(f"beehive_oam_results/simulation_results_{timestamp}.txt", 'w') as f:
            f.write(f"Beehive OAM Simulation Results ({timestamp})\n")
            f.write("="*50 + "\n\n")
            
            f.write("System Configuration:\n")
            f.write(f"- Total Elements: {self.total_elements}\n")
            f.write(f"- Energy Threshold: {self.energy_threshold}\n")
            f.write(f"- Element Distribution:\n")
            for dr in range(1, 10):
                f.write(f"  DR={dr}: {self.element_distribution[dr]} elements\n")
            f.write("\n")
            
            f.write("Performance Metrics:\n")
            f.write(f"- Time to Threshold: {results['time_to_threshold']} steps\n")
            f.write(f"- System Stability Ratio: {results['stability_ratio']:.3f}\n")
            f.write(f"- Channel Efficiency Ratio: {results['channel_ratio']:.3f}\n")
            f.write(f"- OAM Stability Ratio: {results['oam_ratio']:.3f}\n")
            f.write(f"- Convergence Ratio: {results['convergence_ratio']:.3f}\n")
            f.write(f"- Peak Stability: {results['peak_stability']:.3f}\n")
            f.write(f"- Peak Channel Efficiency: {results['peak_channel_efficiency']:.3f}\n")
            f.write(f"- Peak OAM Stability: {results['peak_oam_stability']:.3f}\n")
            f.write(f"- Peak Convergence: {results['peak_convergence']:.3f}\n")
            f.write(f"- OAM State: {results['oam_state']} (variance: {results['oam_variance']:.3f})\n")
            f.write(f"- Teleportation Metric: {results['teleportation_metric']:.3f}\n")
            f.write("\n")
            
            f.write("Element Performance:\n")
            for dr in range(1, 10):
                perf = results['element_performance'][dr]
                f.write(f"- DR={dr} ({perf['count']} elements): ")
                f.write(f"Energy={perf['avg_energy']:.3f}, OAM={perf['avg_oam']:.3f}\n")
        
        print(f"Visualizations saved with timestamp: {timestamp}")
        return timestamp

def run_simulation():
    """Run the beehive OAM simulation with the specified element distribution."""
    simulator = BeehiveOAMSimulator()
    results = simulator.run_simulation(steps=150, energy_input_rate=0.02)
    
    # Print key findings
    print("\nKey Findings:")
    
    print(f"Stability Performance: {results['stability_ratio']:.2f}x increase at threshold")
    print(f"4,5→9 Convergence: {results['convergence_ratio']:.2f}x increase at threshold")
    print(f"OAM Stability: {results['oam_ratio']:.2f}x increase at threshold")
    print(f"Channel Efficiency: {results['channel_ratio']:.2f}x increase at threshold")
    print(f"Dimensional Teleportation Metric: {results['teleportation_metric']:.2f}")
    print(f"OAM State: {results['oam_state']} (variance: {results['oam_variance']:.3f})")
    
    # Element performance
    dr9_perf = results['element_performance'][9]
    dr4_perf = results['element_performance'][4]
    dr5_perf = results['element_performance'][5]
    
    print(f"\nElement Performance:")
    print(f"DR=9 elements: Energy={dr9_perf['avg_energy']:.2f}, OAM={dr9_perf['avg_oam']:.2f}")
    print(f"DR=4 elements: Energy={dr4_perf['avg_energy']:.2f}, OAM={dr4_perf['avg_oam']:.2f}")
    print(f"DR=5 elements: Energy={dr5_perf['avg_energy']:.2f}, OAM={dr5_perf['avg_oam']:.2f}")
    
    return results

if __name__ == "__main__":
    results = run_simulation()