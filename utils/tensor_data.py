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
        coherence (ndarray): Coherence values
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
        self.coherence = np.ones((dimensions, dimensions))
        self.r = r
        self.rs = rs
        
        # Create mask of Tesla node positions
        self.tesla_mask = np.zeros((dimensions, dimensions), dtype=bool)
        for i in range(dimensions):
            for j in range(dimensions):
                if TensorUtilities.is_tesla_node(i, j):
                    self.tesla_mask[i,j] = True
    
    def update_coherence(self):
        """Update coherence based on all parameters."""
        base_coherence = np.exp(-self.rs/(2*self.r))
        
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                # Phase alignment
                phase_align = TensorUtilities.phase_to_tesla_alignment(self.phase[i,j])
                
                # Polarization alignment
                pol_align = TensorUtilities.polarization_to_tesla_alignment(self.polarization[i,j])
                
                # Window effect from original framework
                window_effect = 0.2 * np.sin(2 * np.pi * self.r / (0.1 * self.rs))
                
                # Combined coherence
                self.coherence[i,j] = base_coherence * (1.0 + window_effect) * (1.0 + 0.2 * phase_align * pol_align)
    
    def apply_phase_shift(self, shift_angle, pattern="uniform"):
        """
        Apply phase shift with specified pattern.
        
        Args:
            shift_angle: Amount to shift phase (radians)
            pattern: Pattern to apply shift
                - "uniform": Apply to all positions
                - "tesla_nodes": Apply only to Tesla nodes
                - "gradient": Apply with distance-based gradient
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
        
        # Normalize phase to [0, 2π)
        self.phase = self.phase % (2 * np.pi)
        
        # Update coherence with new phase values
        self.update_coherence()
    
    def apply_polarization_rotation(self, rotation_angle, pattern="uniform"):
        """
        Apply polarization rotation with specified pattern.
        
        Args:
            rotation_angle: Amount to rotate polarization (degrees)
            pattern: Pattern to apply rotation
                - "uniform": Apply to all positions
                - "tesla_nodes": Apply only to Tesla nodes
                - "optimal": Rotate toward optimal polarization for each position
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
        
        # Normalize polarization to [0, 360)
        self.polarization = self.polarization % 360
        
        # Update coherence with new polarization values
        self.update_coherence()
    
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
        
        return metrics