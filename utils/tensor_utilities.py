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
    
    @staticmethod
    def calculate_temporal_shift(polarization_angle, polarization_strength=1.0, dimension=0):
        """
        Calculate the temporal shift induced by polarization.
        
        Args:
            polarization_angle: Polarization angle in degrees
            polarization_strength: Strength of polarization (0.0 to 1.0)
            dimension: Dimension for calculating optimal polarization
            
        Returns:
            temporal_shift: Relative temporal shift factor (1.0 = no shift)
        """
        # Calculate optimal polarization for this dimension
        if dimension > 0:
            optimal_pol = TensorUtilities.digital_root(dimension + 1) * 40.0
        else:
            # Use nearest Tesla multiple of 40° if no dimension specified
            nearest_tesla = round(polarization_angle / 40.0 / 3) * 3
            optimal_pol = nearest_tesla * 40.0
        
        # Calculate angular distance to optimal
        pol_diff = min(abs(polarization_angle - optimal_pol), 
                      abs(polarization_angle - optimal_pol + 360),
                      abs(polarization_angle - optimal_pol - 360))
        
        # Convert to normalized distance (0 to 1)
        normalized_diff = pol_diff / 180.0
        
        # Calculate temporal shift factor
        # 1.0 = no shift, >1.0 = slowdown, <1.0 = speedup
        alpha = 0.3  # Modulation strength parameter
        temporal_shift = 1.0 + alpha * polarization_strength * (0.5 - normalized_diff)
        
        return temporal_shift
    
    @staticmethod
    def temporal_notation_mapping(polarization_angle, polarization_strength=1.0):
        """
        Map polarization properties to musical notation temporal modifiers.
        
        Args:
            polarization_angle: Polarization angle in degrees
            polarization_strength: Strength of polarization (0.0 to 1.0)
            
        Returns:
            notation: Dictionary with temporal notation information
                - accidental: String representation of temporal accidental ("♯", "♭", "♮")
                - shift_factor: Numeric shift factor
                - duration_modifier: Modifier for note duration
        """
        # Scale polarization to determine accidental
        scaled_pol = polarization_angle / 40.0
        dr = TensorUtilities.digital_root(scaled_pol)
        
        # Calculate distance from Tesla values
        tesla_alignment = TensorUtilities.polarization_to_tesla_alignment(polarization_angle)
        
        # Determine accidental based on alignment
        if tesla_alignment > 0.9:  # Very close to Tesla value
            accidental = "♮"  # Natural
            duration_modifier = 1.0
        elif dr < 4.5:  # Closer to lower Tesla value
            accidental = "♭"  # Flat
            duration_modifier = 1.0 - 0.2 * polarization_strength
        else:  # Closer to higher Tesla value
            accidental = "♯"  # Sharp
            duration_modifier = 1.0 + 0.2 * polarization_strength
        
        # Calculate shift factor based on distance from Tesla values
        shift_factor = 1.0 + (0.5 - tesla_alignment) * polarization_strength * 0.4
        
        return {
            "accidental": accidental,
            "shift_factor": shift_factor,
            "duration_modifier": duration_modifier
        }
    
    @staticmethod
    def calculate_time_signature(polarization_pattern):
        """
        Calculate musical time signature based on polarization pattern.
        
        Args:
            polarization_pattern: Array of polarization angles
            
        Returns:
            time_signature: Dictionary with time signature information
                - numerator: Top number in time signature
                - denominator: Bottom number in time signature
                - description: Text description of time signature
        """
        # Calculate digital roots of polarization angles scaled by 40°
        drs = [TensorUtilities.digital_root(p / 40.0) for p in polarization_pattern]
        
        # Count Tesla numbers
        tesla_count = sum(1 for dr in drs if dr in [3, 6, 9])
        
        # If pattern shows strong Tesla presence
        if tesla_count / len(drs) > 0.5:
            # Use most common Tesla value for numerator
            tesla_values = [dr for dr in drs if dr in [3, 6, 9]]
            most_common = max(set(tesla_values), key=tesla_values.count)
            
            # Denominator based on pattern complexity
            if len(set(drs)) <= 2:
                denominator = 4  # Simple pattern
            else:
                denominator = 8  # Complex pattern
            
            return {
                "numerator": most_common,
                "denominator": denominator,
                "description": f"{most_common}/{denominator} (Tesla-aligned)"
            }
        else:
            # Use average digital root for numerator, rounded to nearest integer
            avg_dr = round(sum(drs) / len(drs))
            
            # Use 4 or 8 for denominator based on variance
            variance = sum((dr - avg_dr)**2 for dr in drs) / len(drs)
            denominator = 8 if variance > 2.0 else 4
            
            return {
                "numerator": avg_dr,
                "denominator": denominator,
                "description": f"{avg_dr}/{denominator} (Standard)"
            }