"""
Logarithmic Dynamic Transitioner Module

This module provides tools for smooth transitioning between states in our
phase-polar tensor framework using logarithmic gradient blending with
density-dependent diminishing returns.

The module implements a Bloch sphere analogy where multiple variables can be
combined into a unified gradient with streamable capabilities controlled by
density thresholds.
"""

import numpy as np
from utils.tensor_utilities import TensorUtilities
from utils.tensor_data import UnifiedTensorState

class LogarithmicGradientTransformer:
    """
    Transformer that applies logarithmic transitions between tensor states.
    
    This class handles multivariable blending using logarithmic gradients with
    density-dependent diminishing returns, creating smooth transitions that
    preserve digital root properties and Tesla-harmonic alignments.
    """
    
    def __init__(self, dimensions=9, density_threshold=0.7, tesla_preservation=0.9):
        """
        Initialize a logarithmic gradient transformer.
        
        Args:
            dimensions: Number of dimensions in state space
            density_threshold: Threshold controlling diminishing returns (0.0-1.0)
            tesla_preservation: Factor controlling preservation of Tesla nodes (0.0-1.0)
        """
        self.dimensions = dimensions
        self.density_threshold = density_threshold
        self.tesla_preservation = tesla_preservation
        
        # Create Tesla node mask
        self.tesla_mask = np.zeros((dimensions, dimensions), dtype=bool)
        for i in range(dimensions):
            for j in range(dimensions):
                if TensorUtilities.is_tesla_node(i, j):
                    self.tesla_mask[i,j] = True
    
    def _logarithmic_blend(self, start_value, end_value, alpha, density):
        """
        Blend two values using logarithmic scaling with density-dependent diminishing returns.
        
        Args:
            start_value: Starting value
            end_value: Target value
            alpha: Blend factor (0.0-1.0)
            density: Local density factor affecting blend curve (0.0-1.0)
            
        Returns:
            blended_value: The logarithmically blended value
        """
        # Apply density-dependent diminishing returns
        if density > self.density_threshold:
            # Apply logarithmic dampening as density exceeds threshold
            excess_density = density - self.density_threshold
            dampening = 1.0 - np.log1p(excess_density * 9) / np.log(10)  # Log base 10 scaling
            effective_alpha = alpha * dampening
        else:
            effective_alpha = alpha
        
        # Use log scaling for smoother transitions near endpoints
        if effective_alpha < 0.5:
            # Scale first half of transition logarithmically
            blend_factor = np.log1p(effective_alpha * 2) / np.log(3)
        else:
            # Scale second half of transition logarithmically (inverse)
            blend_factor = 1.0 - np.log1p((1.0 - effective_alpha) * 2) / np.log(3)
        
        # Calculate blended value
        blended_value = start_value + (end_value - start_value) * blend_factor
        
        return blended_value
    
    def _calculate_density_field(self, state):
        """
        Calculate density field representing information density across the tensor state.
        
        Args:
            state: UnifiedTensorState to analyze
            
        Returns:
            density: 2D array of density values (0.0-1.0)
        """
        # Initialize density field
        density = np.zeros((self.dimensions, self.dimensions))
        
        # Calculate coherence contribution to density
        coherence_factor = 0.4
        density += state.coherence * coherence_factor
        
        # Calculate phase alignment contribution
        phase_factor = 0.3
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                phase_alignment = TensorUtilities.phase_to_tesla_alignment(state.phase[i,j])
                density[i,j] += phase_alignment * phase_factor
        
        # Calculate polarization alignment contribution
        polarization_factor = 0.3
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                pol_alignment = TensorUtilities.polarization_to_tesla_alignment(state.polarization[i,j])
                density[i,j] += pol_alignment * polarization_factor * state.polarization_strength[i,j]
        
        # Normalize density to 0.0-1.0 range
        density = np.clip(density, 0.0, 1.0)
        
        return density
    
    def _blend_phase_values(self, start_phase, end_phase, alpha, density):
        """
        Blend phase values using circular interpolation with logarithmic scaling.
        
        Args:
            start_phase: Starting phase (radians)
            end_phase: Target phase (radians)
            alpha: Blend factor (0.0-1.0)
            density: Local density affecting blend curve
            
        Returns:
            blended_phase: Blended phase value (radians)
        """
        # Normalize to [0, 2π)
        start_phase = start_phase % (2 * np.pi)
        end_phase = end_phase % (2 * np.pi)
        
        # Calculate shortest path (clockwise or counterclockwise)
        diff = end_phase - start_phase
        if diff > np.pi:
            diff -= 2 * np.pi
        elif diff < -np.pi:
            diff += 2 * np.pi
        
        # Check if either value is Tesla-aligned
        start_alignment = TensorUtilities.phase_to_tesla_alignment(start_phase)
        end_alignment = TensorUtilities.phase_to_tesla_alignment(end_phase)
        
        # Adjust path to preserve Tesla-alignment if needed
        if start_alignment > 0.9 and self.tesla_preservation > 0.5:
            # Calculate how much to preserve Tesla-alignment
            preserve_factor = (start_alignment - 0.9) * 10 * self.tesla_preservation
            # Adjust end phase to maintain alignment
            tesla_phase = np.round(start_phase * 9 / (2 * np.pi)) * (2 * np.pi) / 9
            adjusted_diff = diff * (1 - preserve_factor)
            blended_phase = (start_phase + adjusted_diff) % (2 * np.pi)
            
        elif end_alignment > 0.9 and self.tesla_preservation > 0.5:
            # Calculate how much to preserve Tesla-alignment
            preserve_factor = (end_alignment - 0.9) * 10 * self.tesla_preservation
            # Adjust transition to maintain alignment
            tesla_phase = np.round(end_phase * 9 / (2 * np.pi)) * (2 * np.pi) / 9
            adjusted_diff = diff * (1 + preserve_factor)
            blended_phase = (start_phase + adjusted_diff) % (2 * np.pi)
            
        else:
            # Normal logarithmic blend when no preservation needed
            blend_factor = self._logarithmic_blend(0.0, 1.0, alpha, density)
            blended_phase = (start_phase + diff * blend_factor) % (2 * np.pi)
        
        return blended_phase
    
    def _blend_polarization_values(self, start_pol, end_pol, alpha, density):
        """
        Blend polarization values using circular interpolation with logarithmic scaling.
        
        Args:
            start_pol: Starting polarization (degrees)
            end_pol: Target polarization (degrees)
            alpha: Blend factor (0.0-1.0)
            density: Local density affecting blend curve
            
        Returns:
            blended_pol: Blended polarization value (degrees)
        """
        # Normalize to [0, 360)
        start_pol = start_pol % 360
        end_pol = end_pol % 360
        
        # Calculate shortest path (clockwise or counterclockwise)
        diff = end_pol - start_pol
        if diff > 180:
            diff -= 360
        elif diff < -180:
            diff += 360
        
        # Check if either value is Tesla-aligned
        start_alignment = TensorUtilities.polarization_to_tesla_alignment(start_pol)
        end_alignment = TensorUtilities.polarization_to_tesla_alignment(end_pol)
        
        # Adjust path to preserve Tesla-alignment if needed
        if start_alignment > 0.9 and self.tesla_preservation > 0.5:
            # Calculate how much to preserve Tesla-alignment
            preserve_factor = (start_alignment - 0.9) * 10 * self.tesla_preservation
            # Adjust end polarization to maintain alignment
            tesla_pol = np.round(start_pol / 40) * 40
            adjusted_diff = diff * (1 - preserve_factor)
            blended_pol = (start_pol + adjusted_diff) % 360
            
        elif end_alignment > 0.9 and self.tesla_preservation > 0.5:
            # Calculate how much to preserve Tesla-alignment
            preserve_factor = (end_alignment - 0.9) * 10 * self.tesla_preservation
            # Adjust transition to maintain alignment
            tesla_pol = np.round(end_pol / 40) * 40
            adjusted_diff = diff * (1 + preserve_factor)
            blended_pol = (start_pol + adjusted_diff) % 360
            
        else:
            # Normal logarithmic blend when no preservation needed
            blend_factor = self._logarithmic_blend(0.0, 1.0, alpha, density)
            blended_pol = (start_pol + diff * blend_factor) % 360
        
        return blended_pol
    
    def _blend_strength_and_scalar_values(self, start_value, end_value, alpha, density):
        """
        Blend scalar values (strength, coherence, etc.) with logarithmic scaling.
        
        Args:
            start_value: Starting value
            end_value: Target value
            alpha: Blend factor (0.0-1.0)
            density: Local density affecting blend curve
            
        Returns:
            blended_value: Blended scalar value
        """
        # Use standard logarithmic blend
        return self._logarithmic_blend(start_value, end_value, alpha, density)
    
    def create_transition_sequence(self, start_state, end_state, steps=10, 
                                   bloch_mapping=True, stream_resolution=0.1):
        """
        Create a sequence of transition states between start and end states.
        
        This function creates a smooth transition that follows logarithmic
        scaling with density-dependent diminishing returns, preserving
        digital root properties and Tesla-harmonic alignments.
        
        Args:
            start_state: Starting UnifiedTensorState
            end_state: Target UnifiedTensorState
            steps: Number of transition steps to generate
            bloch_mapping: If True, use Bloch sphere mapping for phase/polarization
            stream_resolution: Controls streaming threshold for variable updates
            
        Returns:
            transition_states: List of UnifiedTensorState objects forming transition
        """
        # Ensure dimensions match
        if start_state.dimensions != self.dimensions or end_state.dimensions != self.dimensions:
            raise ValueError("State dimensions must match transformer dimensions")
        
        # Calculate density field for start and end states
        start_density = self._calculate_density_field(start_state)
        end_density = self._calculate_density_field(end_state)
        
        # Create transition sequence
        transition_states = []
        
        for step in range(steps + 1):
            # Calculate transition alpha (0.0-1.0)
            alpha = step / steps if steps > 0 else 1.0
            
            # Create new state for this step
            new_state = UnifiedTensorState(dimensions=self.dimensions)
            
            # Blend density field for this step
            transition_density = start_density * (1 - alpha) + end_density * alpha
            
            # Blend all tensor components with logarithmic scaling
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    local_density = transition_density[i, j]
                    
                    # Determine if this position is a Tesla node
                    is_tesla_node = self.tesla_mask[i, j]
                    
                    # Calculate value differences for streaming threshold
                    phase_diff = abs(end_state.phase[i, j] - start_state.phase[i, j]) / (2 * np.pi)
                    pol_diff = abs(end_state.polarization[i, j] - start_state.polarization[i, j]) / 360
                    str_diff = abs(end_state.polarization_strength[i, j] - start_state.polarization_strength[i, j])
                    
                    # Only update values that change significantly (streaming optimization)
                    if phase_diff > stream_resolution:
                        if bloch_mapping and is_tesla_node:
                            # Use special Tesla-preserving blend for Tesla nodes
                            new_state.phase[i, j] = self._blend_phase_values(
                                start_state.phase[i, j],
                                end_state.phase[i, j],
                                alpha,
                                local_density
                            )
                        else:
                            # Standard phase blend for non-Tesla nodes
                            new_state.phase[i, j] = self._blend_phase_values(
                                start_state.phase[i, j],
                                end_state.phase[i, j],
                                alpha,
                                local_density
                            )
                    else:
                        # Use starting phase if difference is small
                        new_state.phase[i, j] = start_state.phase[i, j]
                    
                    # Blend polarization angles
                    if pol_diff > stream_resolution:
                        if bloch_mapping and is_tesla_node:
                            # Use special Tesla-preserving blend for Tesla nodes
                            new_state.polarization[i, j] = self._blend_polarization_values(
                                start_state.polarization[i, j],
                                end_state.polarization[i, j],
                                alpha,
                                local_density
                            )
                        else:
                            # Standard polarization blend for non-Tesla nodes
                            new_state.polarization[i, j] = self._blend_polarization_values(
                                start_state.polarization[i, j],
                                end_state.polarization[i, j],
                                alpha,
                                local_density
                            )
                    else:
                        # Use starting polarization if difference is small
                        new_state.polarization[i, j] = start_state.polarization[i, j]
                    
                    # Blend polarization strength
                    if str_diff > stream_resolution:
                        new_state.polarization_strength[i, j] = self._blend_strength_and_scalar_values(
                            start_state.polarization_strength[i, j],
                            end_state.polarization_strength[i, j],
                            alpha,
                            local_density
                        )
                    else:
                        # Use starting strength if difference is small
                        new_state.polarization_strength[i, j] = start_state.polarization_strength[i, j]
            
            # Update coherence and temporal values for new state
            new_state.update_coherence()
            new_state.update_temporal_notation()
            
            # Add to transition sequence
            transition_states.append(new_state)
        
        return transition_states
    
    def create_bloch_sphere_mapping(self, state, target_point=None):
        """
        Create a Bloch sphere representation of the tensor state.
        
        This maps phase and polarization values to points on a Bloch sphere,
        allowing for visualization and geometric operations in this space.
        
        Args:
            state: UnifiedTensorState to map
            target_point: Optional target point on the Bloch sphere for distance calculations
            
        Returns:
            bloch_mapping: Dictionary with Bloch sphere representation
                - points: List of (x,y,z) coordinates for each position
                - tesla_points: Subset of points that are Tesla nodes
                - center_of_mass: Average position on the Bloch sphere
                - target_distance: Distance to target point if provided
        """
        # Initialize lists for Bloch sphere points
        all_points = []
        tesla_points = []
        
        # Map each position to a point on the Bloch sphere
        for i in range(state.dimensions):
            for j in range(state.dimensions):
                # Get phase and polarization for this position
                phase = state.phase[i, j]
                polarization_rad = np.radians(state.polarization[i, j])
                strength = state.polarization_strength[i, j]
                
                # Map to Bloch sphere coordinates
                # (using phase for longitude, polarization for latitude)
                x = np.sin(phase) * np.cos(polarization_rad) * strength
                y = np.sin(phase) * np.sin(polarization_rad) * strength
                z = np.cos(phase) * strength
                
                # Store point
                point = (x, y, z)
                all_points.append(point)
                
                # Check if this is a Tesla node
                if state.tesla_mask[i, j]:
                    tesla_points.append(point)
        
        # Calculate center of mass
        if all_points:
            center_x = np.mean([p[0] for p in all_points])
            center_y = np.mean([p[1] for p in all_points])
            center_z = np.mean([p[2] for p in all_points])
            center_of_mass = (center_x, center_y, center_z)
        else:
            center_of_mass = (0, 0, 0)
        
        # Calculate distance to target if provided
        target_distance = None
        if target_point:
            tx, ty, tz = target_point
            cx, cy, cz = center_of_mass
            target_distance = np.sqrt((tx-cx)**2 + (ty-cy)**2 + (tz-cz)**2)
        
        return {
            "points": all_points,
            "tesla_points": tesla_points,
            "center_of_mass": center_of_mass,
            "target_distance": target_distance
        }
    
    def create_gradient_state(self, target_metrics, base_state=None):
        """
        Create a tensor state with specific target metrics using logarithmic gradients.
        
        This uses gradient descent with logarithmic scaling to find a state
        that approximately matches the target metrics.
        
        Args:
            target_metrics: Dictionary of target metrics for the state
            base_state: Optional starting state (creates new if None)
            
        Returns:
            result_state: UnifiedTensorState matching target metrics
            convergence: Dictionary with convergence information
        """
        # Create starting state
        if base_state:
            current_state = UnifiedTensorState(
                dimensions=base_state.dimensions,
                r=base_state.r,
                rs=base_state.rs
            )
            
            # Copy non-calculated values from base state
            current_state.phase = base_state.phase.copy()
            current_state.polarization = base_state.polarization.copy()
            current_state.polarization_strength = base_state.polarization_strength.copy()
        else:
            current_state = UnifiedTensorState(dimensions=self.dimensions)
            
            # Initialize with some variation
            phase_variation = np.random.uniform(0, np.pi/9, (self.dimensions, self.dimensions))
            pol_variation = np.random.uniform(0, 40, (self.dimensions, self.dimensions))
            
            current_state.phase = phase_variation
            current_state.polarization = pol_variation
        
        # Update state to initialize derived values
        current_state.update_coherence()
        current_state.update_temporal_notation()
        
        # Target metric keys that we can optimize for
        optimizable_metrics = [
            "tesla_coherence", 
            "coherence_ratio",
            "dr3_preservation", 
            "dr6_preservation", 
            "dr9_preservation",
            "avg_temporal_shift"
        ]
        
        # Filter target metrics to only include optimizable ones
        target_metrics = {k: v for k, v in target_metrics.items() if k in optimizable_metrics}
        
        if not target_metrics:
            # No valid optimization targets
            return current_state, {"status": "error", "reason": "No optimizable metrics provided"}
        
        # Optimization parameters
        max_iterations = 50
        learning_rate = 0.1
        convergence_threshold = 0.05
        
        # Tracking convergence
        iterations = 0
        converged = False
        metric_history = []
        
        # Optimization loop
        while iterations < max_iterations and not converged:
            # Calculate current metrics
            current_metrics = current_state.calculate_metrics()
            metric_history.append({k: current_metrics.get(k, 0) for k in target_metrics})
            
            # Calculate total error
            total_error = 0
            for key, target_value in target_metrics.items():
                current_value = current_metrics.get(key, 0)
                # Normalize error based on typical range for this metric
                if key in ["tesla_coherence", "coherence_ratio"]:
                    # These typically range from 0 to ~2
                    error = abs(current_value - target_value) / 2.0
                elif key in ["dr3_preservation", "dr6_preservation", "dr9_preservation"]:
                    # These range from 0 to 100
                    error = abs(current_value - target_value) / 100.0
                elif key == "avg_temporal_shift":
                    # This typically ranges from 0.5 to 2.0
                    error = abs(current_value - target_value) / 1.5
                else:
                    # Default normalization
                    error = abs(current_value - target_value) / max(abs(target_value), 1e-6)
                
                total_error += error
            
            total_error /= len(target_metrics)
            
            # Check convergence
            if total_error < convergence_threshold:
                converged = True
                break
            
            # Prepare for gradient updates
            phase_update = np.zeros((self.dimensions, self.dimensions))
            pol_update = np.zeros((self.dimensions, self.dimensions))
            strength_update = np.zeros((self.dimensions, self.dimensions))
            
            # For each target metric, apply appropriate updates
            for key, target_value in target_metrics.items():
                current_value = current_metrics.get(key, 0)
                error = target_value - current_value
                
                if key == "tesla_coherence":
                    # Increase phase alignment with Tesla values
                    for i in range(self.dimensions):
                        for j in range(self.dimensions):
                            if current_state.tesla_mask[i, j]:
                                # Find nearest Tesla-harmonic phase
                                current_phase = current_state.phase[i, j]
                                phase_scaled = current_phase * 9 / (2 * np.pi)
                                nearest_tesla = np.round(phase_scaled / 3) * 3
                                nearest_phase = nearest_tesla * (2 * np.pi) / 9
                                
                                # Move toward nearest Tesla-harmonic phase
                                phase_diff = nearest_phase - current_phase
                                if phase_diff > np.pi:
                                    phase_diff -= 2 * np.pi
                                elif phase_diff < -np.pi:
                                    phase_diff += 2 * np.pi
                                
                                phase_update[i, j] += phase_diff * learning_rate * np.sign(error)
                                
                                # Also align polarization to Tesla values
                                current_pol = current_state.polarization[i, j]
                                nearest_tesla_pol = np.round(current_pol / 40) * 40
                                
                                pol_diff = nearest_tesla_pol - current_pol
                                if pol_diff > 180:
                                    pol_diff -= 360
                                elif pol_diff < -180:
                                    pol_diff += 360
                                
                                pol_update[i, j] += pol_diff * learning_rate * np.sign(error)
                                
                                # Adjust strength based on error direction
                                strength_update[i, j] += 0.1 * learning_rate * np.sign(error)
                
                elif key in ["dr3_preservation", "dr6_preservation", "dr9_preservation"]:
                    # Determine which digital root we're optimizing for
                    target_dr = int(key[2])
                    
                    # Enhance digital root preservation for this value
                    for i in range(self.dimensions):
                        for j in range(self.dimensions):
                            if current_state.tesla_mask[i, j]:
                                # Calculate current phase's digital root
                                phase_scaled = current_state.phase[i, j] * 9 / (2 * np.pi)
                                current_dr = TensorUtilities.digital_root(phase_scaled)
                                
                                # If not the target DR, move toward it
                                if current_dr != target_dr:
                                    target_phase = target_dr * (2 * np.pi) / 9
                                    
                                    # Find shortest path to target phase
                                    phase_diff = target_phase - current_state.phase[i, j]
                                    if phase_diff > np.pi:
                                        phase_diff -= 2 * np.pi
                                    elif phase_diff < -np.pi:
                                        phase_diff += 2 * np.pi
                                    
                                    # Apply update with logarithmic scaling for smoother transitions
                                    update_magnitude = np.log1p(abs(error) / 10) / np.log(2) * learning_rate
                                    phase_update[i, j] += phase_diff * update_magnitude * np.sign(error)
                
                elif key == "avg_temporal_shift":
                    # Adjust polarization to affect temporal shift
                    pol_strength_factor = 0.1 * learning_rate * np.sign(error)
                    for i in range(self.dimensions):
                        for j in range(self.dimensions):
                            if current_state.tesla_mask[i, j]:
                                # Tesla nodes get more adjustment
                                strength_update[i, j] += pol_strength_factor * 2
                            else:
                                strength_update[i, j] += pol_strength_factor
            
            # Apply updates with logarithmic dampening for stability
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    # Calculate local density
                    phase_alignment = TensorUtilities.phase_to_tesla_alignment(current_state.phase[i, j])
                    pol_alignment = TensorUtilities.polarization_to_tesla_alignment(current_state.polarization[i, j])
                    local_density = (phase_alignment + pol_alignment) / 2
                    
                    # Apply logarithmic dampening based on density
                    if local_density > self.density_threshold:
                        dampening = 1.0 - np.log1p((local_density - self.density_threshold) * 9) / np.log(10)
                    else:
                        dampening = 1.0
                    
                    # Update phase with dampening
                    current_state.phase[i, j] += phase_update[i, j] * dampening
                    
                    # Update polarization with dampening
                    current_state.polarization[i, j] += pol_update[i, j] * dampening
                    
                    # Update strength with dampening and bounds
                    current_state.polarization_strength[i, j] += strength_update[i, j] * dampening
                    current_state.polarization_strength[i, j] = np.clip(
                        current_state.polarization_strength[i, j], 0.0, 1.0)
            
            # Normalize phases and polarizations to valid ranges
            current_state.phase = current_state.phase % (2 * np.pi)
            current_state.polarization = current_state.polarization % 360
            
            # Update coherence and temporal notation
            current_state.update_coherence()
            current_state.update_temporal_notation()
            
            iterations += 1
        
        # Final metrics after optimization
        final_metrics = current_state.calculate_metrics()
        
        # Convergence information
        convergence = {
            "status": "converged" if converged else "max_iterations",
            "iterations": iterations,
            "final_error": total_error,
            "target_metrics": target_metrics,
            "final_metrics": {k: final_metrics.get(k, 0) for k in target_metrics},
            "metric_history": metric_history
        }
        
        return current_state, convergence


class StreamableGradientChannel:
    """
    A communication channel for streaming tensor state transitions.
    
    This class provides a bandwidth-efficient way to stream tensor state
    transitions by only transmitting significant changes based on
    density-dependent thresholds.
    """
    
    def __init__(self, density_threshold=0.7, stream_resolution=0.1, 
                 bandwidth_limit=0.5, tesla_priority=0.8):
        """
        Initialize a streamable gradient channel.
        
        Args:
            density_threshold: Density threshold for diminishing returns (0.0-1.0)
            stream_resolution: Resolution threshold for streaming updates (0.0-1.0)
            bandwidth_limit: Fraction of maximum possible bandwidth to use (0.0-1.0)
            tesla_priority: Priority factor for Tesla nodes (0.0-1.0)
        """
        self.density_threshold = density_threshold
        self.stream_resolution = stream_resolution
        self.bandwidth_limit = bandwidth_limit
        self.tesla_priority = tesla_priority
        self.transformer = LogarithmicGradientTransformer(density_threshold=density_threshold)
    
    def _calculate_update_priority(self, start_state, end_state):
        """
        Calculate update priority for each position based on change magnitude and Tesla alignment.
        
        Args:
            start_state: Starting UnifiedTensorState
            end_state: Target UnifiedTensorState
            
        Returns:
            priorities: 2D array of priority values for each position
        """
        dimensions = start_state.dimensions
        priorities = np.zeros((dimensions, dimensions))
        
        for i in range(dimensions):
            for j in range(dimensions):
                # Calculate change magnitude for different attributes
                phase_change = abs(end_state.phase[i, j] - start_state.phase[i, j]) / (2 * np.pi)
                pol_change = abs(end_state.polarization[i, j] - start_state.polarization[i, j]) / 360
                strength_change = abs(end_state.polarization_strength[i, j] - start_state.polarization_strength[i, j])
                
                # Combined change magnitude
                change_magnitude = phase_change + pol_change + strength_change
                
                # Calculate Tesla alignment priority boost
                tesla_boost = 0.0
                if start_state.tesla_mask[i, j]:
                    # Higher priority for Tesla nodes
                    tesla_boost = self.tesla_priority
                
                # Final priority is change magnitude plus Tesla boost
                priorities[i, j] = change_magnitude + tesla_boost
        
        return priorities
    
    def create_streaming_updates(self, start_state, end_state, max_updates=None):
        """
        Create a sequence of streaming updates between states.
        
        This creates a bandwidth-efficient update sequence by:
        1. Prioritizing updates based on change magnitude and Tesla alignment
        2. Only updating positions that change by more than stream_resolution
        3. Respecting bandwidth_limit constraint
        
        Args:
            start_state: Starting UnifiedTensorState
            end_state: Target UnifiedTensorState
            max_updates: Maximum updates to include (None = auto based on bandwidth)
            
        Returns:
            updates: List of position updates in priority order
            update_sequence: List of intermediate states after each update
        """
        dimensions = start_state.dimensions
        
        # Calculate update priorities
        priorities = self._calculate_update_priority(start_state, end_state)
        
        # Create list of all positions with their priorities
        all_positions = []
        for i in range(dimensions):
            for j in range(dimensions):
                # Check if change exceeds resolution threshold
                phase_change = abs(end_state.phase[i, j] - start_state.phase[i, j]) / (2 * np.pi)
                pol_change = abs(end_state.polarization[i, j] - start_state.polarization[i, j]) / 360
                strength_change = abs(end_state.polarization_strength[i, j] - start_state.polarization_strength[i, j])
                
                if phase_change > self.stream_resolution or pol_change > self.stream_resolution or strength_change > self.stream_resolution:
                    all_positions.append((i, j, priorities[i, j]))
        
        # Sort positions by priority (highest first)
        all_positions.sort(key=lambda x: x[2], reverse=True)
        
        # Determine how many updates to include
        total_positions = dimensions * dimensions
        if max_updates is None:
            # Auto-calculate based on bandwidth limit
            max_updates = int(total_positions * self.bandwidth_limit)
        else:
            # Ensure max_updates is within bounds
            max_updates = min(max_updates, total_positions)
        
        # Limit to max_updates
        update_positions = all_positions[:max_updates]
        
        # Generate update sequence
        updates = []
        update_sequence = [start_state]
        current_state = UnifiedTensorState(
            dimensions=dimensions,
            r=start_state.r,
            rs=start_state.rs
        )
        
        # Initialize current state as copy of start state
        current_state.phase = start_state.phase.copy()
        current_state.polarization = start_state.polarization.copy()
        current_state.polarization_strength = start_state.polarization_strength.copy()
        current_state.update_coherence()
        current_state.update_temporal_notation()
        
        # Apply updates one by one in priority order
        for i, j, priority in update_positions:
            # Create update information
            update = {
                "position": (i, j),
                "phase": {
                    "from": float(current_state.phase[i, j]),
                    "to": float(end_state.phase[i, j])
                },
                "polarization": {
                    "from": float(current_state.polarization[i, j]),
                    "to": float(end_state.polarization[i, j])
                },
                "strength": {
                    "from": float(current_state.polarization_strength[i, j]),
                    "to": float(end_state.polarization_strength[i, j])
                },
                "priority": float(priority)
            }
            
            # Apply update to current state
            current_state.phase[i, j] = end_state.phase[i, j]
            current_state.polarization[i, j] = end_state.polarization[i, j]
            current_state.polarization_strength[i, j] = end_state.polarization_strength[i, j]
            
            # Update coherence and temporal notation
            current_state.update_coherence()
            current_state.update_temporal_notation()
            
            # Add update to list
            updates.append(update)
            
            # Add updated state to sequence
            update_sequence.append(current_state.copy() if hasattr(current_state, "copy") else current_state)
        
        return updates, update_sequence
    
    def apply_streaming_updates(self, base_state, updates):
        """
        Apply a sequence of streaming updates to a base state.
        
        Args:
            base_state: Starting UnifiedTensorState
            updates: List of position updates from create_streaming_updates
            
        Returns:
            result_state: UnifiedTensorState after all updates applied
        """
        # Create copy of base state
        result_state = UnifiedTensorState(
            dimensions=base_state.dimensions,
            r=base_state.r,
            rs=base_state.rs
        )
        
        # Initialize with base state values
        result_state.phase = base_state.phase.copy()
        result_state.polarization = base_state.polarization.copy()
        result_state.polarization_strength = base_state.polarization_strength.copy()
        
        # Apply each update
        for update in updates:
            i, j = update["position"]
            result_state.phase[i, j] = update["phase"]["to"]
            result_state.polarization[i, j] = update["polarization"]["to"]
            result_state.polarization_strength[i, j] = update["strength"]["to"]
        
        # Update coherence and temporal notation
        result_state.update_coherence()
        result_state.update_temporal_notation()
        
        return result_state