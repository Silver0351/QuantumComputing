"""
Tensor Utilities Module

This module provides shared utilities for both gravitational and phase-polar tensor frameworks.
These utilities ensure consistent calculations and behavior across frameworks.
"""

import numpy as np

class TensorUtilities:
    """Unified utilities for both gravitational and phase-polar tensors."""
    
    @staticmethod
    def digital_root(n):
        """
        Calculate digital root of a number.
        
        Args:
            n: Number to calculate digital root for
            
        Returns:
            digital_root: Value between 1-9
        """
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    @staticmethod
    def tesla_operator(x):
        """
        Tesla operator: Returns 1 if digital root is 3, 6, or 9; otherwise 0.
        
        Args:
            x: Value to apply Tesla operator to
            
        Returns:
            result: 1.0 if digital root is a Tesla number (3, 6, 9), otherwise 0.0
        """
        dr = TensorUtilities.digital_root(x)
        return 1.0 if dr in [3, 6, 9] else 0.0
    
    @staticmethod
    def is_tesla_node(i, j):
        """
        Check if position (i,j) is a Tesla node.
        
        Args:
            i: First coordinate
            j: Second coordinate
            
        Returns:
            is_tesla: True if position is a Tesla node, False otherwise
        """
        return (TensorUtilities.digital_root(i+1) in [3, 6, 9] or 
                TensorUtilities.digital_root(j+1) in [3, 6, 9])
    
    @staticmethod
    def phase_to_tesla_alignment(phase):
        """
        Calculate alignment of phase with Tesla-harmonic values.
        
        Args:
            phase: Phase value in radians
            
        Returns:
            alignment: Alignment strength from 0 to 1
        """
        # Scale phase to [0,9] range
        scaled_phase = phase * 9 / (2 * np.pi)
        dr = TensorUtilities.digital_root(scaled_phase)
        
        # Calculate distance to nearest Tesla node (3, 6, or 9)
        dist_to_3 = min(abs(dr - 3), abs(dr - 12))
        dist_to_6 = min(abs(dr - 6), abs(dr - 15))
        dist_to_9 = min(abs(dr - 9), abs(dr - 0))
        
        min_dist = min(dist_to_3, dist_to_6, dist_to_9)
        
        # Convert distance to alignment strength (0 to 1)
        alignment = 1 - min_dist / 4.5  # 4.5 is max possible distance
        return max(0, min(1, alignment))
    
    @staticmethod
    def polarization_to_tesla_alignment(polarization):
        """
        Calculate alignment of polarization with Tesla-harmonic values.
        
        Args:
            polarization: Polarization angle in degrees
            
        Returns:
            alignment: Alignment strength from 0 to 1
        """
        # Scale polarization to [0,9] range
        scaled_pol = polarization / 40
        dr = TensorUtilities.digital_root(scaled_pol)
        
        # Similar distance calculation as phase_to_tesla_alignment
        dist_to_3 = min(abs(dr - 3), abs(dr - 12))
        dist_to_6 = min(abs(dr - 6), abs(dr - 15))
        dist_to_9 = min(abs(dr - 9), abs(dr - 0))
        
        min_dist = min(dist_to_3, dist_to_6, dist_to_9)
        
        # Convert distance to alignment strength (0 to 1)
        alignment = 1 - min_dist / 4.5
        return max(0, min(1, alignment))