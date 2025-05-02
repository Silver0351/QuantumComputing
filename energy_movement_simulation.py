"""
108-Element Energy Movement Simulation

This script simulates energy movement patterns in a 108-element system with the following
digital root distribution:
- 17 elements with DR=9
- 5 elements with DR=6
- 5 elements with DR=3
- 27 elements with DR=5
- 26 elements with DR=4
- 7 elements with DR=2
- 7 elements with DR=7
- 7 elements with DR=1
- 7 elements with DR=8
Total: 108 elements

The simulation focuses on energy flow patterns, transition pathways, and OAM stabilization,
following a similar approach to our previous 84-element system.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os
from datetime import datetime

# Create results directory
os.makedirs("simulation_results", exist_ok=True)

def calculate_digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

class EnergyMovementSimulator:
    """
    Simulates energy movement in a 108-element system based on digital root properties.
    """
    
    def __init__(self):
        """Initialize the simulator with the specified element distribution."""
        # Element distribution by digital root
        # Original distribution (for comparison)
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
        
        # Verify total elements
        self.total_elements = sum(self.element_distribution.values())
        assert self.total_elements == 108, f"Total elements must be 108, got {self.total_elements}"
        
        # System parameters
        self.energy_threshold = 0.842  # Based on previous findings
        self.max_time_dilation = 16.8  # Maximum time dilation factor
        
        # Initialize system state
        self.energy_levels = {dr: 0.1 for dr in range(1, 10)}  # Initial energy by digital root
        self.oam_levels = {dr: 0.0 for dr in range(1, 10)}    # Initial OAM by digital root
        
        # Define transition pathways based on digital root properties
        self._define_transition_pathways()
        
        # Define flow rates between digital roots
        self._define_flow_rates()
        
        # Initialize tracking variables
        self.energy_history = []
        self.oam_history = []
        self.transition_activities = []
        self.teleportation_events = []
        self.convergence_events = []
        
    def _define_transition_pathways(self):
        """Define energy transition pathways between digital roots."""
        # Primary transition pathways with associated strength modifiers
        self.transition_pathways = {
            # 8→4 power-of-2 transition (2³→2²)
            (8, 4): 2.5,
            
            # 1→5 golden ratio pathway (φ⁵)
            (1, 5): 2.0,
            
            # 4,5→9 convergence
            (4, 9): 1.5,
            (5, 9): 1.5,
            
            # Tesla circuit (3→6→9)
            (3, 6): 1.8,
            (6, 9): 1.8,
            
            # Complementary digital root pairs (sum to 9)
            (1, 8): 1.3,
            (2, 7): 1.3,
            (3, 6): 1.3,
            (4, 5): 1.3,
            
            # DR=9 feedback to DR=3 (completing Tesla circuit)
            (9, 3): 1.2
        }
        
        # Add default pathways for any missing connections
        for source in range(1, 10):
            for target in range(1, 10):
                if source != target and (source, target) not in self.transition_pathways:
                    self.transition_pathways[(source, target)] = 0.5  # Default low strength
    
    def _define_flow_rates(self):
        """Define base energy flow rates for each digital root."""
        # Base flow rates (higher for Tesla nodes and key transition elements)
        self.base_flow_rates = {
            1: 0.3,  # DR=1 hypernodes
            2: 0.2,
            3: 0.6,  # Tesla node
            4: 0.5,  # 8→4 transformation target
            5: 0.5,  # 1→5 transformation target
            6: 0.7,  # Tesla node
            7: 0.4,
            8: 0.4,  # 8→4 transformation source
            9: 0.8   # Tesla node and overall convergence target
        }
    
    def _calculate_weighted_energy_flow(self, source_dr, target_dr, energy_level, current_total_energy):
        """
        Calculate energy flow from source digital root to target digital root.
        
        Args:
            source_dr: Source digital root
            target_dr: Target digital root
            energy_level: Current energy level at source
            current_total_energy: Current total system energy
            
        Returns:
            flow: Energy flow amount
        """
        # Ensure energy level is valid and positive
        if np.isnan(energy_level) or energy_level <= 0:
            return 0.0
            
        # Get base flow rate and pathway strength
        base_flow = self.base_flow_rates[source_dr]
        pathway_strength = self.transition_pathways.get((source_dr, target_dr), 0.5)
        
        # Threshold effect modifier
        threshold_modifier = 1.0
        if current_total_energy >= self.energy_threshold:
            # Enhanced flow above threshold with limit
            excess = current_total_energy - self.energy_threshold
            threshold_modifier = 3.0 + min(5.0, 7.0 * excess)
            # Further enhancement for specific pathways above threshold
            if (source_dr == 8 and target_dr == 4) or (source_dr == 1 and target_dr == 5):
                threshold_modifier *= 1.5
        elif current_total_energy >= self.energy_threshold * 0.9:
            # Approaching threshold
            approach_factor = (current_total_energy - 0.9*self.energy_threshold) / (0.1*self.energy_threshold)
            threshold_modifier = 1.0 + 2.0 * approach_factor
        
        # Destination capacity factor (less flow to already high-energy nodes)
        target_energy = self.energy_levels[target_dr]
        if np.isnan(target_energy):
            target_energy = 0.0
            
        # Avoid division by zero or NaN
        adjusted_total = max(0.1, current_total_energy) if not np.isnan(current_total_energy) else 0.1
        capacity_factor = 1.0 - 0.5 * (target_energy / adjusted_total)
        capacity_factor = max(0.2, min(1.0, capacity_factor))  # Ensure flow in valid range
        
        # Calculate flow amount with safety factor to avoid extreme values
        flow = min(0.1, base_flow * pathway_strength * threshold_modifier * capacity_factor * energy_level)
        
        # Scale by element count ratio (more flow to/from elements with higher counts)
        source_count = self.element_distribution[source_dr]
        target_count = self.element_distribution[target_dr]
        count_ratio = np.sqrt(target_count / sum(self.element_distribution.values()))
        
        flow *= count_ratio
        
        # Limit flow to prevent excessive energy transfer
        # Never transfer more than 5% of source energy in a single step
        max_flow = 0.05 * energy_level
        flow = min(flow, max_flow)
        
        return flow
    
    def _calculate_oam_interaction(self, dr, current_total_energy):
        """
        Calculate Orbital Angular Momentum interaction for a digital root.
        
        Args:
            dr: Digital root
            current_total_energy: Current total system energy
            
        Returns:
            oam: Updated OAM level
        """
        # Base OAM generation capacity depends on digital root
        base_oam = {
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
        
        # OAM contribution from connected digital roots
        # Weighted by transition pathway strength and current OAM levels
        oam_contribution = 0.0
        for other_dr in range(1, 10):
            if other_dr != dr:
                # Get pathway strengths in both directions
                in_strength = self.transition_pathways.get((other_dr, dr), 0.5)
                out_strength = self.transition_pathways.get((dr, other_dr), 0.5)
                
                # Bidirectional influence weighted by pathway strengths
                pathway_influence = 0.7 * in_strength + 0.3 * out_strength
                
                # Add contribution weighted by other DR's OAM
                oam_contribution += pathway_influence * self.oam_levels[other_dr]
        
        # Normalize contribution
        oam_contribution /= 9.0
        
        # Threshold effect on OAM generation
        threshold_factor = 1.0
        if current_total_energy >= self.energy_threshold:
            threshold_factor = 2.0
        
        # Calculate new OAM level
        # 70% from intrinsic generation, 30% from network contribution
        new_oam = 0.7 * base_oam * threshold_factor + 0.3 * oam_contribution
        
        # Scale by digital root count (more elements = more OAM generation)
        count_factor = np.sqrt(self.element_distribution[dr] / sum(self.element_distribution.values()))
        new_oam *= count_factor * 3.0  # Scale to reasonable range
        
        return new_oam
    
    def _detect_8_to_4_transition(self, flows, current_total_energy):
        """
        Detect 8→4 transition activity.
        Returns activity level (0.0-1.0) and associated energy.
        """
        # Direct 8→4 flow
        direct_flow = flows.get((8, 4), 0.0)
        if np.isnan(direct_flow): direct_flow = 0.0
        
        # Normalize by total outflows from DR=8
        total_outflow_8 = 0.0
        for target in range(1, 10):
            if target != 8:
                flow = flows.get((8, target), 0.0)
                if not np.isnan(flow):
                    total_outflow_8 += flow
        
        # Calculate transition activity
        if total_outflow_8 > 0:
            activity = direct_flow / total_outflow_8
        else:
            activity = 0.0
        
        # Threshold effect
        if current_total_energy >= self.energy_threshold:
            activity *= 3.0
        
        # Energy involved in transition
        energy = direct_flow
        
        return min(1.0, activity), energy
    
    def _detect_1_to_5_transition(self, flows, current_total_energy):
        """
        Detect 1→5 transition activity.
        Returns activity level (0.0-1.0) and associated energy.
        """
        # Direct 1→5 flow
        direct_flow = flows.get((1, 5), 0.0)
        if np.isnan(direct_flow): direct_flow = 0.0
        
        # Normalize by total outflows from DR=1
        total_outflow_1 = 0.0
        for target in range(1, 10):
            if target != 1:
                flow = flows.get((1, target), 0.0)
                if not np.isnan(flow):
                    total_outflow_1 += flow
        
        # Calculate transition activity
        if total_outflow_1 > 0:
            activity = direct_flow / total_outflow_1
        else:
            activity = 0.0
        
        # Threshold effect
        if current_total_energy >= self.energy_threshold:
            activity *= 2.5
        
        # Energy involved in transition
        energy = direct_flow
        
        return min(1.0, activity), energy
    
    def _detect_45_to_9_convergence(self, flows, current_total_energy):
        """
        Detect 4,5→9 convergence activity.
        Returns activity level (0.0-1.0) and associated energy.
        """
        # Flows from 4→9 and 5→9
        flow_4_to_9 = flows.get((4, 9), 0.0)
        flow_5_to_9 = flows.get((5, 9), 0.0)
        
        # Ensure numeric values
        if np.isnan(flow_4_to_9): flow_4_to_9 = 0.0
        if np.isnan(flow_5_to_9): flow_5_to_9 = 0.0
        
        # Total flows toward DR=9
        total_flow_to_9 = 0.0
        for source in range(1, 10):
            if source != 9:
                flow = flows.get((source, 9), 0.0)
                if not np.isnan(flow):
                    total_flow_to_9 += flow
        
        # Calculate convergence activity
        if total_flow_to_9 > 0:
            activity = (flow_4_to_9 + flow_5_to_9) / total_flow_to_9
        else:
            activity = 0.0
        
        # Threshold effect
        if current_total_energy >= self.energy_threshold:
            activity *= 2.0
        
        # Energy involved in convergence
        energy = flow_4_to_9 + flow_5_to_9
        
        return min(1.0, activity), energy
    
    def _detect_dimensional_teleportation(self, current_total_energy):
        """
        Detect dimensional teleportation between DR=1 hypernodes and
        the rest of the system, especially to DR=5 nodes.
        Returns teleportation activity level (0.0-1.0) and direction.
        """
        # Check for NaN in total energy
        if np.isnan(current_total_energy):
            return 0.0, "none"
            
        # No teleportation below 80% of threshold
        if current_total_energy < 0.8 * self.energy_threshold:
            return 0.0, "none"
        
        # Teleportation probability increases with energy
        base_probability = 0.0
        if current_total_energy >= self.energy_threshold:
            # Significant probability above threshold
            base_probability = 0.3 + 0.6 * min(1.0, current_total_energy - self.energy_threshold)
        else:
            # Small probability approaching threshold
            progress = (current_total_energy - 0.8*self.energy_threshold) / (0.2*self.energy_threshold)
            base_probability = 0.05 * progress
        
        # Modified by DR=1 and DR=5 energy levels
        dr1_energy = self.energy_levels[1]
        dr5_energy = self.energy_levels[5]
        
        # Check for NaN values
        if np.isnan(dr1_energy): dr1_energy = 0.1
        if np.isnan(dr5_energy): dr5_energy = 0.1
        
        # Ensure positive values for division
        dr1_energy = max(0.1, dr1_energy)
        dr5_energy = max(0.1, dr5_energy)
        
        # Determine teleportation direction and strength
        if dr1_energy > dr5_energy:
            # Teleportation from DR=1 to DR=5
            direction = "1→5"
            ratio = min(10.0, dr1_energy / dr5_energy)  # Cap ratio to avoid extreme values
            strength = base_probability * ratio
        else:
            # Teleportation from DR=5 to DR=1 (less common)
            direction = "5→1"
            ratio = min(10.0, dr5_energy / dr1_energy)  # Cap ratio to avoid extreme values
            strength = base_probability * 0.3 * ratio
        
        return min(1.0, strength), direction
    
    def update_system(self, energy_input=0.02):
        """
        Update the system state for one time step.
        
        Args:
            energy_input: Energy input amount
            
        Returns:
            updated_energy: New total energy
            transition_activities: Dictionary of transition activities
        """
        # Calculate current total energy, handling NaN values
        current_energy_values = [e for e in self.energy_levels.values() if not np.isnan(e)]
        current_total_energy = sum(current_energy_values) if current_energy_values else 0.0
        
        # Add input energy (weighted by element distribution)
        for dr in range(1, 10):
            weight = self.element_distribution[dr] / self.total_elements
            # Handle potential NaN values
            if np.isnan(self.energy_levels[dr]):
                self.energy_levels[dr] = energy_input * weight
            else:
                self.energy_levels[dr] += energy_input * weight
        
        # Calculate energy flows between digital roots
        flows = {}
        for source_dr in range(1, 10):
            for target_dr in range(1, 10):
                if source_dr != target_dr:
                    flow = self._calculate_weighted_energy_flow(
                        source_dr, target_dr, 
                        self.energy_levels[source_dr], 
                        current_total_energy
                    )
                    flows[(source_dr, target_dr)] = flow
        
        # Update energy levels based on flows
        new_energy_levels = self.energy_levels.copy()
        for source_dr in range(1, 10):
            for target_dr in range(1, 10):
                if source_dr != target_dr:
                    flow = flows.get((source_dr, target_dr), 0.0)
                    if not np.isnan(flow) and flow > 0:
                        # Ensure we don't overdraw energy
                        flow = min(flow, new_energy_levels[source_dr])
                        new_energy_levels[source_dr] -= flow
                        new_energy_levels[target_dr] += flow
        
        # Check for NaN values in energy levels and replace with small positive values
        for dr in range(1, 10):
            if np.isnan(new_energy_levels[dr]):
                new_energy_levels[dr] = 0.1  # Reset to small positive value
        
        # Update OAM levels
        new_oam_levels = {}
        for dr in range(1, 10):
            new_oam_levels[dr] = self._calculate_oam_interaction(dr, current_total_energy)
            # Check for NaN
            if np.isnan(new_oam_levels[dr]):
                new_oam_levels[dr] = 0.0
        
        # Detect transitions and convergence
        transitions = {}
        
        # Detect 8→4 transition
        transitions['8→4_activity'], transitions['8→4_energy'] = self._detect_8_to_4_transition(
            flows, current_total_energy)
        
        # Detect 1→5 transition
        transitions['1→5_activity'], transitions['1→5_energy'] = self._detect_1_to_5_transition(
            flows, current_total_energy)
        
        # Detect 4,5→9 convergence
        transitions['45→9_activity'], transitions['45→9_energy'] = self._detect_45_to_9_convergence(
            flows, current_total_energy)
        
        # Detect dimensional teleportation
        teleport_activity, teleport_direction = self._detect_dimensional_teleportation(current_total_energy)
        
        # Record teleportation event if significant
        if teleport_activity > 0.2:  # Only record significant events
            teleport_event = {
                'activity': teleport_activity,
                'direction': teleport_direction,
                'energy': current_total_energy,
                'time_step': len(self.energy_history)
            }
            self.teleportation_events.append(teleport_event)
            
            # Apply teleportation effect (instant energy transfer)
            if teleport_direction == "1→5" and not np.isnan(new_energy_levels[1]):
                teleport_amount = min(0.1 * teleport_activity * new_energy_levels[1], new_energy_levels[1] * 0.5)
                new_energy_levels[1] -= teleport_amount
                new_energy_levels[5] += teleport_amount
            elif teleport_direction == "5→1" and not np.isnan(new_energy_levels[5]):
                teleport_amount = min(0.1 * teleport_activity * new_energy_levels[5], new_energy_levels[5] * 0.5)
                new_energy_levels[5] -= teleport_amount
                new_energy_levels[1] += teleport_amount
        
        # Update state
        self.energy_levels = new_energy_levels
        self.oam_levels = new_oam_levels
        
        # Calculate total energy, handling potential NaN values
        valid_energies = [e for e in self.energy_levels.values() if not np.isnan(e)]
        total_energy = sum(valid_energies) if valid_energies else 0.0
        
        # Track history
        self.energy_history.append({
            'total': total_energy,
            'by_dr': self.energy_levels.copy()
        })
        
        self.oam_history.append({
            'total': sum(v for v in self.oam_levels.values() if not np.isnan(v)),
            'by_dr': self.oam_levels.copy()
        })
        
        self.transition_activities.append(transitions)
        
        # Return current state
        return total_energy, transitions
    
    def run_simulation(self, steps=100, energy_input=0.02):
        """
        Run the simulation for the specified number of steps.
        
        Args:
            steps: Number of simulation steps
            energy_input: Energy input per step
            
        Returns:
            results: Dictionary of simulation results
        """
        print(f"Running 108-Element Energy Movement Simulation")
        print(f"Threshold: {self.energy_threshold}, Steps: {steps}")
        
        # Reset tracking variables
        self.energy_history = []
        self.oam_history = []
        self.transition_activities = []
        self.teleportation_events = []
        
        # Run simulation steps
        for step in range(steps):
            current_energy, transitions = self.update_system(energy_input)
            
            # Print progress
            if step % 10 == 0 or step == steps - 1:
                print(f"Step {step}: Energy={current_energy:.3f}, " +
                      f"8→4={transitions['8→4_activity']:.2f}, " +
                      f"1→5={transitions['1→5_activity']:.2f}, " +
                      f"4,5→9={transitions['45→9_activity']:.2f}")
        
        # Analyze results
        results = self.analyze_results()
        
        # Create visualizations
        self.create_visualizations(results)
        
        return results
    
    def analyze_results(self):
        """
        Analyze simulation results and compile metrics.
        
        Returns:
            results: Dictionary of analysis results
        """
        # Find threshold crossing point
        threshold_step = None
        for i, energy_data in enumerate(self.energy_history):
            if energy_data['total'] >= self.energy_threshold and (i == 0 or self.energy_history[i-1]['total'] < self.energy_threshold):
                threshold_step = i
                break
        
        # Calculate metrics
        results = {}
        
        # Basic energy metrics
        results['final_energy'] = self.energy_history[-1]['total']
        results['threshold_energy'] = self.energy_threshold
        results['time_to_threshold'] = threshold_step
        
        # Calculate pre/post threshold metrics if threshold was crossed
        if threshold_step is not None:
            # Energy distribution before/after threshold
            energy_pre = [data['total'] for data in self.energy_history[:threshold_step]] if threshold_step > 0 else []
            energy_post = [data['total'] for data in self.energy_history[threshold_step:]]
            
            results['avg_energy_pre'] = np.mean(energy_pre) if energy_pre else 0
            results['avg_energy_post'] = np.mean(energy_post)
            
            # Transition activities before/after threshold
            activities_pre = self.transition_activities[:threshold_step] if threshold_step > 0 else []
            activities_post = self.transition_activities[threshold_step:]
            
            # 8→4 transition
            pre_84 = [a['8→4_activity'] for a in activities_pre] if activities_pre else [0]
            post_84 = [a['8→4_activity'] for a in activities_post]
            
            results['avg_84_pre'] = np.mean(pre_84)
            results['avg_84_post'] = np.mean(post_84)
            results['ratio_84'] = results['avg_84_post'] / results['avg_84_pre'] if results['avg_84_pre'] > 0 else float('inf')
            
            # 1→5 transition
            pre_15 = [a['1→5_activity'] for a in activities_pre] if activities_pre else [0]
            post_15 = [a['1→5_activity'] for a in activities_post]
            
            results['avg_15_pre'] = np.mean(pre_15)
            results['avg_15_post'] = np.mean(post_15)
            results['ratio_15'] = results['avg_15_post'] / results['avg_15_pre'] if results['avg_15_pre'] > 0 else float('inf')
            
            # 4,5→9 convergence
            pre_459 = [a['45→9_activity'] for a in activities_pre] if activities_pre else [0]
            post_459 = [a['45→9_activity'] for a in activities_post]
            
            results['avg_459_pre'] = np.mean(pre_459)
            results['avg_459_post'] = np.mean(post_459)
            results['ratio_459'] = results['avg_459_post'] / results['avg_459_pre'] if results['avg_459_pre'] > 0 else float('inf')
            
            # OAM levels before/after threshold
            oam_pre = [data['total'] for data in self.oam_history[:threshold_step]] if threshold_step > 0 else []
            oam_post = [data['total'] for data in self.oam_history[threshold_step:]]
            
            results['avg_oam_pre'] = np.mean(oam_pre) if oam_pre else 0
            results['avg_oam_post'] = np.mean(oam_post)
            results['ratio_oam'] = results['avg_oam_post'] / results['avg_oam_pre'] if results['avg_oam_pre'] > 0 else float('inf')
        
        # Teleportation metrics
        teleport_count = len(self.teleportation_events)
        results['teleportation_count'] = teleport_count
        
        if teleport_count > 0:
            # Count teleportation events by direction
            directions = [e['direction'] for e in self.teleportation_events]
            direction_counts = {}
            for direction in set(directions):
                direction_counts[direction] = directions.count(direction)
            
            results['teleportation_directions'] = direction_counts
            
            # Count pre/post threshold
            if threshold_step is not None:
                pre_teleport = sum(1 for e in self.teleportation_events if e['time_step'] < threshold_step)
                post_teleport = sum(1 for e in self.teleportation_events if e['time_step'] >= threshold_step)
                
                results['teleport_pre'] = pre_teleport
                results['teleport_post'] = post_teleport
                
                # Calculate teleportation ratio
                steps_pre = threshold_step if threshold_step > 0 else 1
                steps_post = len(self.energy_history) - threshold_step
                
                teleport_rate_pre = pre_teleport / steps_pre
                teleport_rate_post = post_teleport / steps_post
                
                results['teleport_rate_pre'] = teleport_rate_pre
                results['teleport_rate_post'] = teleport_rate_post
                results['teleport_rate_ratio'] = teleport_rate_post / teleport_rate_pre if teleport_rate_pre > 0 else float('inf')
        
        # Energy distribution by digital root (final)
        results['final_energy_by_dr'] = self.energy_levels.copy()
        
        # OAM distribution by digital root (final)
        results['final_oam_by_dr'] = self.oam_levels.copy()
        
        # Calculate energy efficiency metrics
        # How efficiently energy accumulates in key digital roots (4, 5, 9)
        key_drs = [4, 5, 9]
        final_key_energy = sum(self.energy_levels[dr] for dr in key_drs)
        final_total_energy = sum(self.energy_levels.values())
        
        results['key_dr_efficiency'] = final_key_energy / final_total_energy if final_total_energy > 0 else 0
        
        return results
    
    def create_visualizations(self, results):
        """
        Create visualizations of simulation results.
        
        Args:
            results: Dictionary of analysis results
            
        Returns:
            timestamp: Timestamp string for saved files
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Plot energy by digital root
        plt.figure(figsize=(12, 8))
        
        # Extract energy over time for each digital root
        energy_by_dr = {dr: [] for dr in range(1, 10)}
        for step_data in self.energy_history:
            for dr in range(1, 10):
                energy_by_dr[dr].append(step_data['by_dr'][dr])
        
        # Plot energy for each digital root
        for dr in range(1, 10):
            plt.plot(energy_by_dr[dr], label=f"DR={dr} ({self.element_distribution[dr]} elements)")
        
        # Mark threshold
        if results.get('time_to_threshold') is not None:
            plt.axvline(x=results['time_to_threshold'], color='r', linestyle='--', 
                       label=f"Threshold ({self.energy_threshold})")
        
        plt.xlabel('Time Step')
        plt.ylabel('Energy Level')
        plt.title('Energy Level by Digital Root')
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"simulation_results/energy_by_dr_{timestamp}.png", dpi=150)
        
        # Plot transition activities
        plt.figure(figsize=(12, 6))
        
        # Extract activities
        steps = range(len(self.transition_activities))
        activity_84 = [a['8→4_activity'] for a in self.transition_activities]
        activity_15 = [a['1→5_activity'] for a in self.transition_activities]
        activity_459 = [a['45→9_activity'] for a in self.transition_activities]
        
        plt.plot(steps, activity_84, 'b-', label='8→4 Transition')
        plt.plot(steps, activity_15, 'g-', label='1→5 Transition')
        plt.plot(steps, activity_459, 'r-', label='4,5→9 Convergence')
        
        # Mark threshold
        if results.get('time_to_threshold') is not None:
            plt.axvline(x=results['time_to_threshold'], color='k', linestyle='--', 
                       label=f"Threshold ({self.energy_threshold})")
        
        plt.xlabel('Time Step')
        plt.ylabel('Activity Level')
        plt.title('Transition and Convergence Activities')
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"simulation_results/transition_activities_{timestamp}.png", dpi=150)
        
        # Plot OAM by digital root
        plt.figure(figsize=(12, 8))
        
        # Extract OAM over time for each digital root
        oam_by_dr = {dr: [] for dr in range(1, 10)}
        for step_data in self.oam_history:
            for dr in range(1, 10):
                oam_by_dr[dr].append(step_data['by_dr'][dr])
        
        # Plot OAM for each digital root
        for dr in range(1, 10):
            plt.plot(oam_by_dr[dr], label=f"DR={dr} ({self.element_distribution[dr]} elements)")
        
        # Mark threshold
        if results.get('time_to_threshold') is not None:
            plt.axvline(x=results['time_to_threshold'], color='r', linestyle='--', 
                       label=f"Threshold ({self.energy_threshold})")
        
        plt.xlabel('Time Step')
        plt.ylabel('OAM Level')
        plt.title('Orbital Angular Momentum by Digital Root')
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"simulation_results/oam_by_dr_{timestamp}.png", dpi=150)
        
        # Plot total energy and total OAM
        plt.figure(figsize=(12, 6))
        
        total_energy = [data['total'] for data in self.energy_history]
        total_oam = [data['total'] for data in self.oam_history]
        
        plt.plot(total_energy, 'b-', label='Total Energy')
        plt.plot(total_oam, 'g-', label='Total OAM')
        plt.axhline(y=self.energy_threshold, color='r', linestyle='--', 
                   label=f"Threshold ({self.energy_threshold})")
        
        plt.xlabel('Time Step')
        plt.ylabel('Level')
        plt.title('Total Energy and OAM')
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"simulation_results/total_energy_oam_{timestamp}.png", dpi=150)
        
        # Plot teleportation events
        if self.teleportation_events:
            plt.figure(figsize=(12, 6))
            
            # Extract teleportation data
            teleport_steps = [e['time_step'] for e in self.teleportation_events]
            teleport_strengths = [e['activity'] for e in self.teleportation_events]
            teleport_directions = [e['direction'] for e in self.teleportation_events]
            
            # Create scatter plot
            colors = {'1→5': 'blue', '5→1': 'green'}
            for direction in set(teleport_directions):
                indices = [i for i, d in enumerate(teleport_directions) if d == direction]
                steps = [teleport_steps[i] for i in indices]
                strengths = [teleport_strengths[i] for i in indices]
                plt.scatter(steps, strengths, c=colors.get(direction, 'gray'), 
                           label=f"{direction} Teleportation", alpha=0.7)
            
            # Mark threshold
            if results.get('time_to_threshold') is not None:
                plt.axvline(x=results['time_to_threshold'], color='r', linestyle='--', 
                           label=f"Threshold ({self.energy_threshold})")
            
            plt.xlabel('Time Step')
            plt.ylabel('Teleportation Strength')
            plt.title('Dimensional Teleportation Events')
            plt.legend()
            plt.grid(alpha=0.3)
            plt.tight_layout()
            plt.savefig(f"simulation_results/teleportation_events_{timestamp}.png", dpi=150)
        
        # Plot final energy distribution by digital root
        plt.figure(figsize=(10, 6))
        
        dr_values = list(range(1, 10))
        energy_values = [results['final_energy_by_dr'][dr] for dr in dr_values]
        oam_values = [results['final_oam_by_dr'][dr] for dr in dr_values]
        element_counts = [self.element_distribution[dr] for dr in dr_values]
        
        # Calculate per-element values
        energy_per_element = [energy / count if count > 0 else 0 
                             for energy, count in zip(energy_values, element_counts)]
        oam_per_element = [oam / count if count > 0 else 0 
                          for oam, count in zip(oam_values, element_counts)]
        
        # Create dataframe
        df = pd.DataFrame({
            'Digital Root': dr_values,
            'Element Count': element_counts,
            'Total Energy': energy_values,
            'Total OAM': oam_values,
            'Energy per Element': energy_per_element,
            'OAM per Element': oam_per_element
        })
        
        # Plot comparison
        ax = plt.subplot(111)
        
        width = 0.35
        x = np.arange(len(dr_values))
        
        bar1 = ax.bar(x - width/2, energy_per_element, width, label='Energy per Element')
        bar2 = ax.bar(x + width/2, oam_per_element, width, label='OAM per Element')
        
        # Annotate with element counts
        for i, count in enumerate(element_counts):
            ax.annotate(f"{count}", xy=(x[i], 0), xytext=(0, -20), 
                       textcoords="offset points", ha='center', va='top')
        
        ax.set_xlabel('Digital Root')
        ax.set_ylabel('Value per Element')
        ax.set_title('Final Energy and OAM per Element')
        ax.set_xticks(x)
        ax.set_xticklabels([f"DR={dr}" for dr in dr_values])
        ax.legend()
        
        plt.tight_layout()
        plt.savefig(f"simulation_results/final_distribution_{timestamp}.png", dpi=150)
        
        # Save results summary
        with open(f"simulation_results/results_summary_{timestamp}.txt", 'w') as f:
            f.write(f"108-Element Energy Movement Simulation Results\n")
            f.write("=" * 50 + "\n\n")
            
            f.write("System Configuration:\n")
            f.write(f"- Total Elements: {self.total_elements}\n")
            f.write(f"- Energy Threshold: {self.energy_threshold}\n")
            f.write(f"- Element Distribution:\n")
            for dr in range(1, 10):
                f.write(f"  DR={dr}: {self.element_distribution[dr]} elements\n")
            f.write("\n")
            
            f.write("Simulation Results:\n")
            f.write(f"- Final Total Energy: {results['final_energy']:.3f}\n")
            
            if results.get('time_to_threshold') is not None:
                f.write(f"- Time to Threshold: {results['time_to_threshold']} steps\n")
                f.write(f"- Energy Ratio (Post/Pre): {results['avg_energy_post']/results['avg_energy_pre']:.3f}\n")
                f.write(f"- OAM Ratio (Post/Pre): {results['ratio_oam']:.3f}\n")
                f.write(f"- 8→4 Transition Ratio: {results['ratio_84']:.3f}\n")
                f.write(f"- 1→5 Transition Ratio: {results['ratio_15']:.3f}\n")
                f.write(f"- 4,5→9 Convergence Ratio: {results['ratio_459']:.3f}\n")
            
            f.write(f"- Teleportation Events: {results['teleportation_count']}\n")
            if results['teleportation_count'] > 0:
                f.write(f"- Teleportation Directions:\n")
                for direction, count in results.get('teleportation_directions', {}).items():
                    f.write(f"  {direction}: {count} events\n")
                
                if results.get('teleport_rate_ratio') is not None:
                    f.write(f"- Teleportation Rate Ratio (Post/Pre): {results['teleport_rate_ratio']:.3f}\n")
            
            f.write(f"- Key Digital Root Efficiency: {results['key_dr_efficiency']:.3f}\n")
            
            f.write("\nDigital Root Performance:\n")
            for dr in range(1, 10):
                energy = results['final_energy_by_dr'][dr]
                oam = results['final_oam_by_dr'][dr]
                count = self.element_distribution[dr]
                
                energy_per = energy / count if count > 0 else 0
                oam_per = oam / count if count > 0 else 0
                
                f.write(f"- DR={dr} ({count} elements): ")
                f.write(f"Energy={energy:.3f} ({energy_per:.3f}/element), ")
                f.write(f"OAM={oam:.3f} ({oam_per:.3f}/element)\n")
        
        print(f"\nVisualizations and results saved with timestamp: {timestamp}")
        return timestamp

def run_simulation():
    """Run the 108-element energy movement simulation."""
    simulator = EnergyMovementSimulator()
    results = simulator.run_simulation(steps=150, energy_input=0.02)
    
    # Print key findings
    print("\nKey Findings:")
    
    if results.get('time_to_threshold') is not None:
        print(f"Time to Threshold: {results['time_to_threshold']} steps")
        
        print(f"\nTransition Activity Increases at Threshold:")
        print(f"- 8→4 Transition: {results['ratio_84']:.2f}x")
        print(f"- 1→5 Transition: {results['ratio_15']:.2f}x")
        print(f"- 4,5→9 Convergence: {results['ratio_459']:.2f}x")
        print(f"- OAM Generation: {results['ratio_oam']:.2f}x")
        
        if results.get('teleport_rate_ratio') is not None:
            print(f"- Dimensional Teleportation: {results['teleport_rate_ratio']:.2f}x")
    
    print(f"\nElement Efficiency (Energy per Element):")
    drs = list(range(1, 10))
    energy_values = [results['final_energy_by_dr'][dr] for dr in drs]
    element_counts = [simulator.element_distribution[dr] for dr in drs]
    energy_per_element = [e/c if c > 0 else 0 for e, c in zip(energy_values, element_counts)]
    
    # Find top 3 most efficient and their digital roots
    efficient_drs = sorted(zip(drs, energy_per_element), key=lambda x: x[1], reverse=True)
    
    for i, (dr, efficiency) in enumerate(efficient_drs[:3], 1):
        print(f"#{i}: DR={dr} ({simulator.element_distribution[dr]} elements): {efficiency:.3f}/element")
    
    return results

if __name__ == "__main__":
    results = run_simulation()