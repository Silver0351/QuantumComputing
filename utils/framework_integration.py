"""
Framework Integration Module

This module provides integration between logarithmic gravitational and phase-polar frameworks,
ensuring consistent behavior, shared utilities, and unified calculations.
"""

import numpy as np
from utils.tensor_utilities import TensorUtilities
from utils.tensor_data import UnifiedTensorState

class FrameworkIntegration:
    """
    High-level integration between logarithmic gravitational and phase-polar frameworks.
    
    This class manages the coordination between frameworks, ensuring consistent
    behavior, shared utilities, and unified calculations.
    """
    
    def __init__(self):
        """Initialize framework integration."""
        self.tensor_utilities = TensorUtilities()
        self.integration_state = "ready"
        
    def create_unified_state(self, dimensions=9, r=3.0, rs=1.0):
        """
        Create a unified state object for both frameworks.
        
        Args:
            dimensions: Number of dimensions
            r: Radius
            rs: Schwarzschild radius
            
        Returns:
            UnifiedTensorState: A new unified state object
        """
        return UnifiedTensorState(dimensions, r, rs)
    
    def calculate_extended_coherence(self, r, rs, phase=None, polarization=None):
        """
        Calculate coherence with both frameworks.
        
        Args:
            r: Radius
            rs: Schwarzschild radius
            phase: Optional phase in radians
            polarization: Optional polarization angle in degrees
            
        Returns:
            coherence: Combined coherence value
        """
        # Base coherence from logarithmic gravitational framework
        base_coherence = np.exp(-rs/(2*r))
        window_effect = 0.2 * np.sin(2 * np.pi * r / (0.1 * rs))
        
        # Phase-polar enhancement if parameters provided
        phase_polar_enhancement = 1.0
        if phase is not None and polarization is not None:
            phase_align = self.tensor_utilities.phase_to_tesla_alignment(phase)
            pol_align = self.tensor_utilities.polarization_to_tesla_alignment(polarization)
            phase_polar_enhancement = 1.0 + 0.2 * phase_align * pol_align
        
        # Combined coherence
        coherence = base_coherence * (1.0 + window_effect) * phase_polar_enhancement
        
        return coherence
    
    def calculate_extended_rsf(self, dimension, phase=None, polarization=None):
        """
        Calculate extended RSF with both frameworks.
        
        Args:
            dimension: Dimension for RSF calculation
            phase: Optional phase in radians
            polarization: Optional polarization angle in degrees
            
        Returns:
            rsf: Extended RSF value
        """
        # Base RSF from original framework
        base_rsf = 1.0 / (dimension + 1)
        
        # Phase-polar enhancement if parameters provided
        rsf_enhancement = 1.0
        if phase is not None and polarization is not None:
            optimal_pol = self.tensor_utilities.digital_root(dimension + 1) * 40.0
            
            # Polarization alignment (how close to optimal)
            pol_diff = min(abs(polarization - optimal_pol), 
                          abs(polarization - optimal_pol + 360),
                          abs(polarization - optimal_pol - 360))
            pol_alignment = 1.0 - pol_diff / 180.0
            
            # Phase alignment
            phase_alignment = self.tensor_utilities.phase_to_tesla_alignment(phase)
            
            # Combined enhancement
            rsf_enhancement = 1.0 + 0.15 * phase_alignment * pol_alignment
        
        # Extended RSF
        extended_rsf = base_rsf * rsf_enhancement
        
        return extended_rsf
    
    def run_integration_verification(self):
        """
        Run verification tests for framework integration.
        
        Returns:
            results: Dictionary of verification results
        """
        results = {
            "tests": [],
            "overall_status": "pending"
        }
        
        # Test 1: Coherence calculation consistency
        test1 = {
            "name": "Coherence Calculation Consistency",
            "status": "pending"
        }
        
        # Create test cases
        test_cases = [
            {"r": 3.0, "rs": 1.0, "phase": None, "polarization": None},
            {"r": 3.0, "rs": 1.0, "phase": 0.0, "polarization": 0.0},
            {"r": 3.0, "rs": 1.0, "phase": np.pi/3, "polarization": 120.0},
            {"r": 3.0, "rs": 1.0, "phase": 2*np.pi/3, "polarization": 240.0},
            {"r": 3.0, "rs": 1.0, "phase": np.pi, "polarization": 0.0}
        ]
        
        # Run test cases
        test1_results = []
        for case in test_cases:
            # Original framework calculation
            original_coherence = np.exp(-case["rs"]/(2*case["r"])) * (1.0 + 0.2 * np.sin(2 * np.pi * case["r"] / (0.1 * case["rs"])))
            
            # Integrated framework calculation
            integrated_coherence = self.calculate_extended_coherence(
                case["r"], case["rs"], case["phase"], case["polarization"])
            
            # Check consistency
            if case["phase"] is None or (case["phase"] == 0.0 and case["polarization"] == 0.0):
                # Should match original almost exactly
                consistency = abs(integrated_coherence - original_coherence) < 1e-10
            else:
                # Should be enhanced by expected factor
                phase_align = self.tensor_utilities.phase_to_tesla_alignment(case["phase"]) if case["phase"] is not None else 0
                pol_align = self.tensor_utilities.polarization_to_tesla_alignment(case["polarization"]) if case["polarization"] is not None else 0
                expected_enhancement = 1.0 + 0.2 * phase_align * pol_align
                expected_coherence = original_coherence * expected_enhancement
                consistency = abs(integrated_coherence - expected_coherence) < 1e-10
            
            test1_results.append({
                "case": {k: (float(v) if isinstance(v, (int, float)) else v) for k, v in case.items()},
                "original_coherence": float(original_coherence),
                "integrated_coherence": float(integrated_coherence),
                "consistency": consistency
            })
        
        # Determine overall test status
        test1["status"] = "passed" if all(r["consistency"] for r in test1_results) else "failed"
        test1["results"] = test1_results
        results["tests"].append(test1)
        
        # Test 2: RSF calculation consistency
        test2 = {
            "name": "RSF Calculation Consistency",
            "status": "pending"
        }
        
        # Create test cases for RSF
        rsf_test_cases = [
            {"dimension": 1, "phase": None, "polarization": None},
            {"dimension": 2, "phase": None, "polarization": None},
            {"dimension": 2, "phase": np.pi/3, "polarization": 120.0},
            {"dimension": 5, "phase": 2*np.pi/3, "polarization": 240.0},
            {"dimension": 8, "phase": np.pi, "polarization": 360.0}
        ]
        
        # Run RSF test cases
        test2_results = []
        for case in rsf_test_cases:
            # Original RSF calculation
            original_rsf = 1.0 / (case["dimension"] + 1)
            
            # Integrated RSF calculation
            integrated_rsf = self.calculate_extended_rsf(
                case["dimension"], case["phase"], case["polarization"])
            
            # Check consistency
            if case["phase"] is None or (case["phase"] == 0.0 and case["polarization"] == 0.0):
                # Should match original almost exactly
                consistency = abs(integrated_rsf - original_rsf) < 1e-10
            else:
                # Should be enhanced by expected factor
                optimal_pol = self.tensor_utilities.digital_root(case["dimension"] + 1) * 40.0
                pol_diff = min(abs(case["polarization"] - optimal_pol), 
                              abs(case["polarization"] - optimal_pol + 360),
                              abs(case["polarization"] - optimal_pol - 360))
                pol_alignment = 1.0 - pol_diff / 180.0
                phase_alignment = self.tensor_utilities.phase_to_tesla_alignment(case["phase"])
                expected_enhancement = 1.0 + 0.15 * phase_alignment * pol_alignment
                expected_rsf = original_rsf * expected_enhancement
                consistency = abs(integrated_rsf - expected_rsf) < 1e-10
            
            test2_results.append({
                "case": {k: (float(v) if isinstance(v, (int, float)) else v) for k, v in case.items()},
                "original_rsf": float(original_rsf),
                "integrated_rsf": float(integrated_rsf),
                "consistency": consistency
            })
        
        # Determine RSF test status
        test2["status"] = "passed" if all(r["consistency"] for r in test2_results) else "failed"
        test2["results"] = test2_results
        results["tests"].append(test2)
        
        # Test 3: Digital root consistency across frameworks
        test3 = {
            "name": "Digital Root Conservation",
            "status": "pending"
        }
        
        # Create unified tensor state for testing
        state = self.create_unified_state()
        
        # Apply various transformations
        transformations = [
            {"type": "phase_shift", "value": np.pi/3},
            {"type": "polarization_rotation", "value": 120.0},
            {"type": "combined", "phase": 2*np.pi/3, "polarization": 240.0}
        ]
        
        # Calculate digital root sums before and after
        test3_results = []
        
        for transform in transformations:
            # Calculate initial digital root sum
            initial_state = self.create_unified_state()
            
            # Scale phases to [0,9] range for digital root calculation
            scaled_phases = initial_state.phase * 9 / (2 * np.pi)
            initial_dr_sum = 0
            for i in range(initial_state.dimensions):
                for j in range(initial_state.dimensions):
                    initial_dr_sum += self.tensor_utilities.digital_root(scaled_phases[i,j])
            
            # Apply transformation
            if transform["type"] == "phase_shift":
                initial_state.apply_phase_shift(transform["value"])
            elif transform["type"] == "polarization_rotation":
                initial_state.apply_polarization_rotation(transform["value"])
            elif transform["type"] == "combined":
                initial_state.apply_phase_shift(transform["phase"])
                initial_state.apply_polarization_rotation(transform["polarization"])
            
            # Calculate final digital root sum
            scaled_phases = initial_state.phase * 9 / (2 * np.pi)
            final_dr_sum = 0
            for i in range(initial_state.dimensions):
                for j in range(initial_state.dimensions):
                    final_dr_sum += self.tensor_utilities.digital_root(scaled_phases[i,j])
            
            # Check conservation
            conservation_error = abs(final_dr_sum - initial_dr_sum) / initial_dr_sum if initial_dr_sum > 0 else 0
            conservation = conservation_error < 0.05  # Less than 5% change
            
            test3_results.append({
                "transformation": transform,
                "initial_dr_sum": float(initial_dr_sum),
                "final_dr_sum": float(final_dr_sum),
                "conservation_error": float(conservation_error),
                "conservation": conservation
            })
        
        # Determine digital root test status
        test3["status"] = "passed" if all(r["conservation"] for r in test3_results) else "failed"
        test3["results"] = test3_results
        results["tests"].append(test3)
        
        # Overall integration status
        results["overall_status"] = "passed" if all(t["status"] == "passed" for t in results["tests"]) else "failed"
        
        return results