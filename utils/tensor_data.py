"""
Tensor Data Module

This module provides unified data structures for representing tensor states
in both gravitational and phase-polar frameworks.
"""

import numpy as np
from utils.tensor_utilities import TensorUtilities

class UnifiedTensorState:
    """
    Unified data structure for representing states in both frameworks.
    
    Attributes:
        dimensions (int): Number of dimensions in state space
        amplitude (ndarray): Amplitude values
        phase (ndarray): Phase values (radians)
        polarization (ndarray): Polarization angles (degrees)
        polarization_strength (ndarray): Polarization strength values (0-1)
        coherence (ndarray): Coherence values
        temporal_shift (ndarray): Temporal shift factors
        r (float): Observation radius
        rs (float): Schwarzschild radius
    """
    
    def __init__(self, dimensions=9, r=3.0, rs=1.0):
        """
        Initialize a new unified tensor state.
        
        Args:
            dimensions: Number of dimensions in state space
            r: Observation radius
            rs: Schwarzschild radius
        """
        self.dimensions = dimensions
        self.amplitude = np.ones((dimensions, dimensions))
        self.phase = np.zeros((dimensions, dimensions))
        self.polarization = np.zeros((dimensions, dimensions))
        self.polarization_strength = np.ones((dimensions, dimensions))
        self.coherence = np.ones((dimensions, dimensions))
        self.temporal_shift = np.ones((dimensions, dimensions))
        self.r = r
        self.rs = rs
        
        # Create mask of Tesla node positions
        self.tesla_mask = np.zeros((dimensions, dimensions), dtype=bool)
        for i in range(dimensions):
            for j in range(dimensions):
                if TensorUtilities.is_tesla_node(i, j):
                    self.tesla_mask[i,j] = True
        
        # Initialize temporal notation data
        self.temporal_notation = {}
        self.update_temporal_notation()
    
    def update_coherence(self):
        """Update coherence based on all parameters."""
        base_coherence = np.exp(-self.rs/(2*self.r))
        
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                # Phase alignment
                phase_align = TensorUtilities.phase_to_tesla_alignment(self.phase[i,j])
                
                # Polarization alignment
                pol_align = TensorUtilities.polarization_to_tesla_alignment(self.polarization[i,j])
                
                # Polarization strength factor
                pol_strength_factor = self.polarization_strength[i,j]
                
                # Window effect from original framework
                window_effect = 0.2 * np.sin(2 * np.pi * self.r / (0.1 * self.rs))
                
                # Combined coherence
                self.coherence[i,j] = base_coherence * (1.0 + window_effect) * (1.0 + 0.2 * phase_align * pol_align * pol_strength_factor)
                
                # Update temporal shift factor
                self.temporal_shift[i,j] = TensorUtilities.calculate_temporal_shift(
                    self.polarization[i,j], 
                    self.polarization_strength[i,j], 
                    i  # Use row index as dimension reference
                )
    
    def update_temporal_notation(self):
        """Update the temporal notation mapping based on current polarization values."""
        # For simplicity, we'll use the average polarization and strength values
        avg_polarization = np.mean(self.polarization)
        avg_pol_strength = np.mean(self.polarization_strength)
        
        # Get the temporal notation mapping
        self.temporal_notation = TensorUtilities.temporal_notation_mapping(
            avg_polarization, avg_pol_strength
        )
        
        # Calculate the time signature based on polarization pattern
        # Use a sample of polarization values along diagonal for pattern
        sample_pattern = [self.polarization[i,i] for i in range(min(9, self.dimensions))]
        self.time_signature = TensorUtilities.calculate_time_signature(sample_pattern)
    
    def apply_phase_shift(self, shift_angle, pattern="uniform"):
        """
        Apply phase shift with specified pattern.
        
        Args:
            shift_angle: Amount to shift phase (radians)
            pattern: Pattern to apply shift
                - "uniform": Apply to all positions
                - "tesla_nodes": Apply only to Tesla nodes
                - "gradient": Apply with distance-based gradient
                - "temporal": Apply with temporal modulation based on polarization
        """
        if pattern == "uniform":
            self.phase += shift_angle
        elif pattern == "tesla_nodes":
            self.phase[self.tesla_mask] += shift_angle
        elif pattern == "gradient":
            center = self.dimensions // 2
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    distance = np.sqrt((i-center)**2 + (j-center)**2)
                    self.phase[i,j] += shift_angle * (1 - distance/(self.dimensions))
        elif pattern == "temporal":
            # Apply shift modulated by temporal shifts
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    # Temporal modulation by polarization
                    temp_shift = self.temporal_shift[i,j]
                    self.phase[i,j] += shift_angle * temp_shift
        
        # Normalize phase to [0, 2π)
        self.phase = self.phase % (2 * np.pi)
        
        # Update coherence with new phase values
        self.update_coherence()
        self.update_temporal_notation()
    
    def apply_polarization_rotation(self, rotation_angle, pattern="uniform", strength_adjustment=0.0):
        """
        Apply polarization rotation with specified pattern.
        
        Args:
            rotation_angle: Amount to rotate polarization (degrees)
            pattern: Pattern to apply rotation
                - "uniform": Apply to all positions
                - "tesla_nodes": Apply only to Tesla nodes
                - "optimal": Rotate toward optimal polarization for each position
                - "temporal": Apply with modulation to create temporal effects
            strength_adjustment: Optional adjustment to polarization strength (-1.0 to 1.0)
        """
        if pattern == "uniform":
            self.polarization += rotation_angle
        elif pattern == "tesla_nodes":
            self.polarization[self.tesla_mask] += rotation_angle
        elif pattern == "optimal":
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    # Rotate toward optimal polarization for position
                    i_optimal = TensorUtilities.digital_root(i+1) * 40.0
                    j_optimal = TensorUtilities.digital_root(j+1) * 40.0
                    optimal = (i_optimal + j_optimal) / 2
                    current = self.polarization[i,j]
                    
                    # Calculate shortest rotation to optimal
                    diff = optimal - current
                    if diff > 180:
                        diff -= 360
                    elif diff < -180:
                        diff += 360
                    
                    # Apply partial rotation toward optimal
                    self.polarization[i,j] += diff * rotation_angle / 180.0
        elif pattern == "temporal":
            # Create a temporal pattern that varies across the state
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    # Temporal factor based on digital root
                    temporal_factor = TensorUtilities.digital_root(i+j+2) / 5.0
                    self.polarization[i,j] += rotation_angle * temporal_factor
        
        # Normalize polarization to [0, 360)
        self.polarization = self.polarization % 360
        
        # Adjust polarization strength if specified
        if strength_adjustment != 0.0:
            self.polarization_strength += strength_adjustment
            # Clamp strength to [0, 1] range
            self.polarization_strength = np.clip(self.polarization_strength, 0.0, 1.0)
        
        # Update coherence with new polarization values
        self.update_coherence()
        self.update_temporal_notation()
    
    def apply_temporal_modulation(self, modulation_strength=0.2, pattern="tesla"):
        """
        Apply temporal modulation to create time-varying phase-polarization effects.
        
        Args:
            modulation_strength: Strength of temporal modulation (0.0 to 1.0)
            pattern: Pattern of temporal modulation
                - "tesla": Enhance temporal effects at Tesla nodes
                - "uniform": Apply uniform temporal modulation
                - "gradient": Apply gradient-based temporal modulation
        """
        if pattern == "tesla":
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    if self.tesla_mask[i,j]:
                        # At Tesla nodes, enhance temporal effects
                        self.temporal_shift[i,j] += modulation_strength
                        
                        # Also increase polarization strength for these positions
                        self.polarization_strength[i,j] = min(1.0, self.polarization_strength[i,j] + modulation_strength * 0.5)
        elif pattern == "uniform":
            # Apply uniform modulation
            self.temporal_shift += modulation_strength
        elif pattern == "gradient":
            center = self.dimensions // 2
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    distance = np.sqrt((i-center)**2 + (j-center)**2)
                    distance_factor = 1 - distance/(self.dimensions * np.sqrt(2)/2)
                    self.temporal_shift[i,j] += modulation_strength * distance_factor
        
        # Clamp temporal shift to reasonable range [0.5, 2.0]
        self.temporal_shift = np.clip(self.temporal_shift, 0.5, 2.0)
        
        # Update coherence and temporal notation
        self.update_coherence()
        self.update_temporal_notation()
    
    def calculate_metrics(self):
        """
        Calculate comprehensive metrics for the current state.
        
        Returns:
            metrics: Dictionary of calculated metrics
        """
        # Update coherence before calculating metrics
        self.update_coherence()
        
        metrics = {}
        
        # Digital root metrics
        scaled_phases = self.phase * 9 / (2 * np.pi)
        dr_phases = np.zeros_like(scaled_phases)
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                dr_phases[i,j] = TensorUtilities.digital_root(scaled_phases[i,j])
        
        # Count Tesla node alignments
        aligned_dr3 = np.sum((dr_phases == 3) & self.tesla_mask)
        aligned_dr6 = np.sum((dr_phases == 6) & self.tesla_mask)
        aligned_dr9 = np.sum((dr_phases == 9) & self.tesla_mask)
        total_tesla = np.sum(self.tesla_mask)
        
        # Calculate preservation percentages
        metrics["dr3_preservation"] = float(aligned_dr3) / total_tesla * 100 if total_tesla > 0 else 0
        metrics["dr6_preservation"] = float(aligned_dr6) / total_tesla * 100 if total_tesla > 0 else 0
        metrics["dr9_preservation"] = float(aligned_dr9) / total_tesla * 100 if total_tesla > 0 else 0
        
        # Coherence metrics
        metrics["tesla_coherence"] = float(np.mean(self.coherence[self.tesla_mask])) if np.sum(self.tesla_mask) > 0 else 0
        metrics["non_tesla_coherence"] = float(np.mean(self.coherence[~self.tesla_mask])) if np.sum(~self.tesla_mask) > 0 else 0
        metrics["coherence_ratio"] = metrics["tesla_coherence"] / metrics["non_tesla_coherence"] if metrics["non_tesla_coherence"] > 0 else 1.0
        
        # Base coherence for comparison
        base_coherence = np.exp(-self.rs/(2*self.r))
        metrics["enhancement_factor"] = metrics["tesla_coherence"] / base_coherence if base_coherence > 0 else 1.0
        
        # Temporal metrics
        metrics["avg_temporal_shift"] = float(np.mean(self.temporal_shift))
        metrics["temporal_shift_variance"] = float(np.var(self.temporal_shift))
        metrics["temporal_musical_notation"] = self.temporal_notation["accidental"]
        metrics["time_signature"] = self.time_signature["description"]
        
        # Calculate temporal coherence enhancement
        metrics["temporal_coherence_boost"] = float(np.mean(self.coherence * self.temporal_shift)) / base_coherence
        
        return metrics
    
    def get_musical_notation_representation(self):
        """
        Get a musical notation representation of the current state.
        
        Returns:
            notation: Dictionary with musical notation information
        """
        # Update temporal notation first
        self.update_temporal_notation()
        
        # Sample of phase values converted to "notes" (for simplified representation)
        phase_notes = []
        for i in range(min(9, self.dimensions)):
            for j in range(min(9, self.dimensions)):
                # Convert phase to note in C major scale (C, D, E, F, G, A, B)
                scaled_phase = self.phase[i,j] * 7 / (2 * np.pi)
                note_idx = int(scaled_phase) % 7
                notes = ["C", "D", "E", "F", "G", "A", "B"]
                note = notes[note_idx]
                
                # Apply temporal accidental
                if not self.tesla_mask[i,j]:  # Non-Tesla nodes get accidentals
                    pol_notation = TensorUtilities.temporal_notation_mapping(
                        self.polarization[i,j],
                        self.polarization_strength[i,j]
                    )
                    note += pol_notation["accidental"]
                
                # Calculate "octave" based on coherence
                octave = 3 + int(self.coherence[i,j] * 2)
                
                # Add note to sequence
                phase_notes.append({
                    "note": note,
                    "octave": octave,
                    "duration": 1.0 / self.temporal_shift[i,j]  # Duration is inversely related to temporal shift
                })
        
        return {
            "notes": phase_notes,
            "time_signature": self.time_signature,
            "tempo_modifier": float(np.mean(self.temporal_shift)),
            "accidental": self.temporal_notation["accidental"],
            "average_duration": float(np.mean([n["duration"] for n in phase_notes]))
        }
        
    def copy(self):
        """
        Create a deep copy of this tensor state.
        
        Returns:
            copy: A new UnifiedTensorState with copied data
        """
        new_state = UnifiedTensorState(
            dimensions=self.dimensions,
            r=self.r,
            rs=self.rs
        )
        
        # Copy all arrays
        new_state.amplitude = self.amplitude.copy()
        new_state.phase = self.phase.copy()
        new_state.polarization = self.polarization.copy()
        new_state.polarization_strength = self.polarization_strength.copy()
        new_state.coherence = self.coherence.copy()
        new_state.temporal_shift = self.temporal_shift.copy()
        new_state.tesla_mask = self.tesla_mask.copy()
        
        # Copy calculated values
        new_state.temporal_notation = self.temporal_notation.copy()
        new_state.time_signature = self.time_signature.copy() if hasattr(self.time_signature, "copy") else self.time_signature
        
        return new_state