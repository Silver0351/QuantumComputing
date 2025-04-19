"""
Integrated Harmonic System - Phase 5

This module implements the fifth phase of our harmonic pattern recognition system:
1. Full system integration with temporal visual logging
2. Preemptive learning and pattern anticipation
3. Multi-dimensional harmonic coherence optimization
4. Temporal arbitration with feedback reinforcement
5. Tesla-aligned resonance maximization

Building on our Phase 4 adaptive pattern recognition system, Phase 5 adds:
- Comprehensive temporal mapping across all domains
- Preemptive pattern learning and adaptation
- Reduced overhead through optimized coherence structures
- Full system validation and metrics
"""

import math
import random
import time
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import networkx as nx
from collections import defaultdict, deque
from scipy.signal import find_peaks

# Import previous phase implementations
from triple_string_multiplexing import (
    TripleStringMultiplexer,
    digital_root,
    visualize_triple_strings,
    TESLA_NUMBERS
)

from adaptive_pattern_recognition import (
    AdaptivePatternRecognitionSystem,
    run_real_time_simulation,
    run_extended_simulation
)

class IntegratedHarmonicSystem:
    """
    Integrated Harmonic System (Phase 5)
    
    This class integrates the Phase 4 Adaptive Pattern Recognition with:
    1. Temporal visual logging system
    2. Preemptive pattern learning
    3. Harmonic resonance optimization
    4. Multi-dimensional coherence monitoring
    5. Comprehensive validation metrics
    
    The system demonstrates the benefits of pattern recognition for temporal
    coherence and energy efficiency in harmonic systems.
    """
    
    def __init__(self, buffer_size=2000, coherence_threshold=0.75):
        """
        Initialize the integrated harmonic system.
        
        Args:
            buffer_size: Size of the temporal data buffer
            coherence_threshold: Minimum coherence level for optimization
        """
        # Create the core pattern recognition system
        self.adaptive_system = AdaptivePatternRecognitionSystem(data_buffer_size=buffer_size)
        
        # Initialize the temporal visual logging system
        self.temporal_log = {
            "timestamps": deque(maxlen=buffer_size),
            "energy_states": deque(maxlen=buffer_size),
            "harmonic_states": deque(maxlen=buffer_size),
            "integration_states": deque(maxlen=buffer_size),
            "coherence_levels": deque(maxlen=buffer_size),
            "resonance_metrics": deque(maxlen=buffer_size),
            "overhead_metrics": deque(maxlen=buffer_size)
        }
        
        # Initialize preemptive learning structures
        self.anticipated_patterns = {
            "energy": [],
            "harmonic": [],
            "integration": [],
            "composite": []
        }
        
        # Coherence and resonance thresholds
        self.coherence_threshold = coherence_threshold
        self.minimum_resonance = 0.5
        self.optimal_resonance = 0.85
        
        # Temporal arbitration metrics
        self.arbitration_stats = {
            "preemptive_corrections": 0,
            "resonance_amplifications": 0,
            "coherence_optimizations": 0,
            "overhead_reductions": 0,
            "tesla_alignments": 0
        }
        
        # Overhead reduction tracking
        self.overhead_baseline = 1.0
        self.current_overhead = 1.0
        
        # System health and state
        self.system_state = "initializing"
        self.integration_ready = False
        self.validation_metrics = {}
        
        # Initialize the system
        self._initialize_system()
    
    def _initialize_system(self):
        """Initialize the integrated system components."""
        print("Initializing Integrated Harmonic System (Phase 5)...")
        
        # Set up initial resonance metrics
        self._calculate_baseline_overhead()
        
        # Set system state to ready
        self.system_state = "ready"
        print("System initialized and ready.")
    
    def _calculate_baseline_overhead(self):
        """Calculate the baseline overhead for future comparison."""
        # This simulates measuring the baseline computational overhead
        # In a real system, this would involve actual performance metrics
        self.overhead_baseline = 1.0
        self.current_overhead = 1.0
        print(f"Baseline overhead established: {self.overhead_baseline:.2f}")
    
    def process_data_stream(self, energy_value, harmonic_value, timestamp=None):
        """
        Process incoming data through the integrated system.
        
        Args:
            energy_value: Energy domain value
            harmonic_value: Harmonic domain value
            timestamp: Optional timestamp (uses current time if None)
            
        Returns:
            Processed results with enhanced metrics
        """
        start_time = time.time()
        
        # Use current time if no timestamp provided
        if timestamp is None:
            timestamp = time.time()
        
        # First, check if we can anticipate this pattern
        anticipated_result = self._check_anticipated_patterns(energy_value, harmonic_value)
        
        # Process through the adaptive system
        adaptive_result = self.adaptive_system.process_real_time_data(
            energy_value=energy_value,
            harmonic_value=harmonic_value,
            timestamp=timestamp
        )
        
        # Apply temporal arbitration if needed
        if anticipated_result and anticipated_result["confidence"] > 0.8:
            # Use anticipated values for high-confidence predictions
            if "integration" in anticipated_result:
                adaptive_result["integration"]["digital_root"] = anticipated_result["integration"]
                self.arbitration_stats["preemptive_corrections"] += 1
        
        # Calculate enhanced metrics
        coherence = self._calculate_coherence(adaptive_result)
        resonance = self._calculate_resonance(adaptive_result)
        overhead = self._calculate_overhead(start_time, adaptive_result)
        
        # Store in temporal log
        self.temporal_log["timestamps"].append(timestamp)
        self.temporal_log["energy_states"].append(adaptive_result["energy"]["digital_root"])
        self.temporal_log["harmonic_states"].append(adaptive_result["harmonic"]["digital_root"])
        self.temporal_log["integration_states"].append(adaptive_result["integration"]["digital_root"])
        self.temporal_log["coherence_levels"].append(coherence)
        self.temporal_log["resonance_metrics"].append(resonance)
        self.temporal_log["overhead_metrics"].append(overhead)
        
        # Apply optimizations if coherence is below threshold
        if coherence < self.coherence_threshold:
            self._optimize_coherence(adaptive_result)
        
        # Apply resonance amplification for Tesla numbers
        if adaptive_result["integration"]["digital_root"] in TESLA_NUMBERS:
            self._amplify_resonance(adaptive_result)
        
        # Update anticipated patterns based on current data
        self._update_anticipated_patterns(adaptive_result)
        
        # Return enhanced results
        return {
            **adaptive_result,
            "enhanced_metrics": {
                "coherence": coherence,
                "resonance": resonance,
                "overhead": overhead,
                "anticipated": bool(anticipated_result)
            },
            "system_state": self.system_state
        }
    
    def _check_anticipated_patterns(self, energy_value, harmonic_value):
        """
        Check if incoming values match anticipated patterns.
        
        Args:
            energy_value: Energy domain value
            harmonic_value: Harmonic domain value
            
        Returns:
            Dictionary with anticipated results if a match is found, None otherwise
        """
        # If no anticipated patterns yet, return None
        if not any(self.anticipated_patterns.values()):
            return None
        
        # Calculate digital roots
        energy_dr = digital_root(energy_value)
        harmonic_dr = digital_root(harmonic_value)
        
        # Check for matches in anticipated energy patterns
        energy_match = None
        for pattern in self.anticipated_patterns["energy"]:
            if pattern["next_value"] == energy_dr:
                energy_match = pattern
                break
        
        # Check for matches in anticipated harmonic patterns
        harmonic_match = None
        for pattern in self.anticipated_patterns["harmonic"]:
            if pattern["next_value"] == harmonic_dr:
                harmonic_match = pattern
                break
        
        # If we have matches in both domains, we can anticipate the integration
        if energy_match and harmonic_match:
            # Check if we have a matching composite pattern
            for pattern in self.anticipated_patterns["composite"]:
                if (pattern["energy"] == energy_dr and 
                    pattern["harmonic"] == harmonic_dr):
                    
                    # Return the anticipated integration value
                    confidence = (energy_match["confidence"] + harmonic_match["confidence"]) / 2
                    confidence = min(0.95, confidence * 1.1)  # Slight boost for dual match
                    
                    return {
                        "energy": energy_dr,
                        "harmonic": harmonic_dr,
                        "integration": pattern["integration"],
                        "confidence": confidence,
                        "pattern_type": "composite"
                    }
            
            # If no composite match, use the highest confidence pattern
            if energy_match["confidence"] >= harmonic_match["confidence"]:
                # Prioritize Tesla numbers in anticipated integration
                if energy_dr in TESLA_NUMBERS:
                    return {
                        "energy": energy_dr,
                        "harmonic": harmonic_dr,
                        "integration": energy_dr,
                        "confidence": energy_match["confidence"],
                        "pattern_type": "energy_tesla"
                    }
                else:
                    return {
                        "energy": energy_dr,
                        "harmonic": harmonic_dr,
                        "integration": energy_match.get("integration", energy_dr),
                        "confidence": energy_match["confidence"],
                        "pattern_type": "energy"
                    }
            else:
                # Prioritize Tesla numbers in anticipated integration
                if harmonic_dr in TESLA_NUMBERS:
                    return {
                        "energy": energy_dr,
                        "harmonic": harmonic_dr,
                        "integration": harmonic_dr,
                        "confidence": harmonic_match["confidence"],
                        "pattern_type": "harmonic_tesla"
                    }
                else:
                    return {
                        "energy": energy_dr,
                        "harmonic": harmonic_dr,
                        "integration": harmonic_match.get("integration", harmonic_dr),
                        "confidence": harmonic_match["confidence"],
                        "pattern_type": "harmonic"
                    }
        
        # If only one domain matches, return a lower confidence prediction
        elif energy_match:
            return {
                "energy": energy_dr,
                "harmonic": harmonic_dr,
                "integration": energy_match.get("integration", energy_dr),
                "confidence": energy_match["confidence"] * 0.8,  # Reduce confidence for single domain
                "pattern_type": "energy_only"
            }
        elif harmonic_match:
            return {
                "energy": energy_dr,
                "harmonic": harmonic_dr,
                "integration": harmonic_match.get("integration", harmonic_dr),
                "confidence": harmonic_match["confidence"] * 0.8,  # Reduce confidence for single domain
                "pattern_type": "harmonic_only"
            }
        
        # No match found
        return None
    
    def _calculate_coherence(self, result):
        """
        Calculate the coherence level from processed results.
        
        Args:
            result: Result from adaptive_system.process_real_time_data()
            
        Returns:
            Coherence level (0.0 to 1.0)
        """
        # Get the current values
        energy_dr = result["energy"]["digital_root"]
        harmonic_dr = result["harmonic"]["digital_root"]
        integration_dr = result["integration"]["digital_root"]
        
        # Count Tesla numbers for higher coherence
        tesla_count = sum(1 for dr in [energy_dr, harmonic_dr, integration_dr] if dr in TESLA_NUMBERS)
        tesla_bonus = tesla_count * 0.1
        
        # Check for digital root alignment
        if energy_dr == harmonic_dr and harmonic_dr == integration_dr:
            # Perfect alignment
            alignment = 1.0
        elif energy_dr == harmonic_dr or energy_dr == integration_dr or harmonic_dr == integration_dr:
            # Partial alignment
            alignment = 0.7
        else:
            # No direct alignment, check for pattern relationships
            if energy_dr + harmonic_dr == integration_dr or abs(energy_dr - harmonic_dr) == integration_dr:
                # Mathematical relationship
                alignment = 0.5
            else:
                # No clear relationship
                alignment = 0.3
        
        # Check for recognized patterns
        pattern_strength = 0.0
        
        # Energy patterns
        if result["energy"]["patterns"]:
            top_pattern = result["energy"]["patterns"][0]
            pattern_strength += top_pattern["match_score"] * 0.3
        
        # Harmonic patterns
        if result["harmonic"]["patterns"]:
            top_pattern = result["harmonic"]["patterns"][0]
            pattern_strength += top_pattern["match_score"] * 0.3
        
        # Composite patterns
        if result["composite"]["patterns"]:
            top_pattern = result["composite"]["patterns"][0]
            pattern_strength += top_pattern["match_score"] * 0.4
        
        # Calculate final coherence
        coherence = (alignment * 0.6) + (pattern_strength * 0.4) + tesla_bonus
        
        # Ensure coherence is within bounds
        coherence = max(0.0, min(1.0, coherence))
        
        return coherence
    
    def _calculate_resonance(self, result):
        """
        Calculate the resonance metric from processed results.
        
        Args:
            result: Result from adaptive_system.process_real_time_data()
            
        Returns:
            Resonance level (0.0 to 1.0)
        """
        # Get the current values
        energy_dr = result["energy"]["digital_root"]
        harmonic_dr = result["harmonic"]["digital_root"]
        integration_dr = result["integration"]["digital_root"]
        
        # Higher resonance for Tesla numbers
        tesla_factor = 0.0
        if energy_dr in TESLA_NUMBERS:
            tesla_factor += 0.3
        if harmonic_dr in TESLA_NUMBERS:
            tesla_factor += 0.3
        if integration_dr in TESLA_NUMBERS:
            tesla_factor += 0.4
        
        # Analyze temporal sequence for standing wave patterns
        resonance = 0.0
        
        # Need at least a few points to detect resonance
        if len(list(self.temporal_log["integration_states"])) >= 3:
            # Get recent integration values
            recent = list(self.temporal_log["integration_states"])[-7:]
            
            # Check for repeating patterns (indicators of resonance)
            pattern_detected = False
            
            # Look for 3,6,9 oscillations (highest resonance)
            tesla_only = all(dr in TESLA_NUMBERS for dr in recent[-3:])
            if tesla_only:
                resonance += 0.5
                pattern_detected = True
            
            # Look for perfect mirroring (e.g., 1,4,2,4,1)
            if not pattern_detected and len(recent) >= 5:
                mid = len(recent) // 2
                left = recent[:mid]
                right = recent[mid+1:]
                if len(left) == len(right) and left == list(reversed(right)):
                    resonance += 0.3
                    pattern_detected = True
            
            # Look for stable alternation (e.g., 3,5,3,5)
            if not pattern_detected and len(recent) >= 4:
                alternating = True
                for i in range(len(recent)-2):
                    if recent[i] != recent[i+2]:
                        alternating = False
                        break
                
                if alternating:
                    resonance += 0.2
                    pattern_detected = True
        
        # Add tesla factor to resonance
        resonance += tesla_factor
        
        # Ensure resonance is within bounds
        resonance = max(0.0, min(1.0, resonance))
        
        return resonance
    
    def _calculate_overhead(self, start_time, result):
        """
        Calculate the overhead metric (lower is better).
        
        Args:
            start_time: Time when processing started
            result: Result from adaptive_system.process_real_time_data()
            
        Returns:
            Overhead metric (0.0 to 1.0, with 0.0 being optimal)
        """
        # Calculate processing time
        processing_time = time.time() - start_time
        
        # Base overhead on processing time and pattern complexity
        pattern_complexity = 0.0
        
        # More patterns = more complexity = more overhead
        pattern_count = (
            len(result["energy"]["patterns"]) +
            len(result["harmonic"]["patterns"]) +
            len(result["composite"]["patterns"])
        )
        
        pattern_complexity = min(1.0, pattern_count / 10)
        
        # Calculate normalized overhead (between 0 and 1)
        overhead = (processing_time * 5) + (pattern_complexity * 0.3)
        overhead = min(1.0, overhead)
        
        # Track historical overhead for comparison
        self.current_overhead = overhead
        overhead_ratio = overhead / self.overhead_baseline
        
        # If we're doing better than baseline, update stats
        if overhead_ratio < 0.9:
            self.arbitration_stats["overhead_reductions"] += 1
        
        return overhead
    
    def _optimize_coherence(self, result):
        """
        Apply coherence optimizations when coherence is too low.
        
        Args:
            result: Result from adaptive_system.process_real_time_data()
        """
        # Increment optimization counter
        self.arbitration_stats["coherence_optimizations"] += 1
        
        # For Tesla numbers, we'll prioritize maintaining them
        energy_dr = result["energy"]["digital_root"]
        harmonic_dr = result["harmonic"]["digital_root"]
        integration_dr = result["integration"]["digital_root"]
        
        if integration_dr not in TESLA_NUMBERS:
            # Check if energy or harmonic is a Tesla number
            if energy_dr in TESLA_NUMBERS:
                # Override integration with energy Tesla number
                result["integration"]["digital_root"] = energy_dr
                self.arbitration_stats["tesla_alignments"] += 1
            elif harmonic_dr in TESLA_NUMBERS:
                # Override integration with harmonic Tesla number
                result["integration"]["digital_root"] = harmonic_dr
                self.arbitration_stats["tesla_alignments"] += 1
    
    def _amplify_resonance(self, result):
        """
        Amplify resonance for Tesla numbers in the integration domain.
        
        Args:
            result: Result from adaptive_system.process_real_time_data()
        """
        # Verify we have a Tesla number in integration
        integration_dr = result["integration"]["digital_root"]
        
        if integration_dr in TESLA_NUMBERS:
            # Look for patterns to reinforce this Tesla number
            self.arbitration_stats["resonance_amplifications"] += 1
            
            # Strengthen the pattern in memory
            self.adaptive_system._add_pattern_to_memory(
                pattern_type="integration",
                pattern=[integration_dr, integration_dr],  # Reinforce stability
                confidence=0.9
            )
            
            # Create a composite pattern to reinforce this Tesla state
            energy_dr = result["energy"]["digital_root"]
            harmonic_dr = result["harmonic"]["digital_root"]
            
            self.adaptive_system._add_pattern_to_memory(
                pattern_type="composite",
                pattern=[(energy_dr, harmonic_dr, integration_dr)],
                confidence=0.85
            )
    
    def _update_anticipated_patterns(self, result):
        """
        Update the anticipated patterns based on current data.
        
        Args:
            result: Result from adaptive_system.process_real_time_data()
        """
        # We need a minimum history to anticipate patterns
        if len(list(self.temporal_log["energy_states"])) < 5:
            return
        
        # Get current and recent values
        current_energy = result["energy"]["digital_root"]
        current_harmonic = result["harmonic"]["digital_root"]
        current_integration = result["integration"]["digital_root"]
        
        recent_energy = list(self.temporal_log["energy_states"])[-5:]
        recent_harmonic = list(self.temporal_log["harmonic_states"])[-5:]
        recent_integration = list(self.temporal_log["integration_states"])[-5:]
        
        # Check for repeating patterns in energy domain
        energy_pattern = self._detect_repeating_pattern(recent_energy)
        if energy_pattern:
            # Predict the next value in the pattern
            next_energy = energy_pattern["expected_next"]
            
            # Add to anticipated patterns
            self.anticipated_patterns["energy"].append({
                "pattern": energy_pattern["pattern"],
                "next_value": next_energy,
                "confidence": energy_pattern["confidence"],
                "integration": current_integration if current_energy == recent_energy[-1] else None
            })
            
            # Trim if we have too many
            if len(self.anticipated_patterns["energy"]) > 10:
                self.anticipated_patterns["energy"].pop(0)
        
        # Check for repeating patterns in harmonic domain
        harmonic_pattern = self._detect_repeating_pattern(recent_harmonic)
        if harmonic_pattern:
            # Predict the next value in the pattern
            next_harmonic = harmonic_pattern["expected_next"]
            
            # Add to anticipated patterns
            self.anticipated_patterns["harmonic"].append({
                "pattern": harmonic_pattern["pattern"],
                "next_value": next_harmonic,
                "confidence": harmonic_pattern["confidence"],
                "integration": current_integration if current_harmonic == recent_harmonic[-1] else None
            })
            
            # Trim if we have too many
            if len(self.anticipated_patterns["harmonic"]) > 10:
                self.anticipated_patterns["harmonic"].pop(0)
        
        # Add composite patterns when we detect aligned sequences
        if energy_pattern and harmonic_pattern:
            # Create a composite pattern
            self.anticipated_patterns["composite"].append({
                "energy": energy_pattern["expected_next"],
                "harmonic": harmonic_pattern["expected_next"],
                "integration": current_integration,
                "confidence": (energy_pattern["confidence"] + harmonic_pattern["confidence"]) / 2
            })
            
            # Trim if we have too many
            if len(self.anticipated_patterns["composite"]) > 10:
                self.anticipated_patterns["composite"].pop(0)
    
    def _detect_repeating_pattern(self, values):
        """
        Detect repeating patterns in a sequence of values.
        
        Args:
            values: List of values to analyze
            
        Returns:
            Dictionary with pattern info if detected, None otherwise
        """
        # Need at least a few values to detect patterns
        if len(values) < 3:
            return None
        
        # Check for simple repeating patterns of different lengths
        for pattern_len in range(1, min(3, len(values) // 2 + 1)):
            # Extract the potential pattern (last n elements)
            pattern = values[-pattern_len:]
            
            # Check if this pattern repeats in the earlier part of the sequence
            repeat_count = 0
            for i in range(len(values) - pattern_len):
                if values[i:i+pattern_len] == pattern:
                    repeat_count += 1
            
            # If we found a repeating pattern
            if repeat_count > 0:
                # Calculate confidence based on repetition and length
                confidence = min(0.9, (repeat_count * 0.2) + (pattern_len * 0.1))
                
                # Predict the next value (next in the pattern)
                expected_next = pattern[0]  # Wrapped around
                
                return {
                    "pattern": pattern,
                    "repeat_count": repeat_count,
                    "expected_next": expected_next,
                    "confidence": confidence
                }
        
        # Check for incrementing/decrementing patterns
        if len(values) >= 3:
            # Check if values are consistently increasing or decreasing
            differences = [values[i+1] - values[i] for i in range(len(values)-1)]
            
            # If all differences are the same
            if len(set(differences)) == 1:
                diff = differences[0]
                next_value = values[-1] + diff
                
                # Ensure value is in valid digital root range (1-9)
                if next_value < 1:
                    next_value = 9 - (abs(next_value) % 9)
                    if next_value == 0:
                        next_value = 9
                elif next_value > 9:
                    next_value = ((next_value - 1) % 9) + 1
                
                return {
                    "pattern": values[-3:],
                    "repeat_count": 1,
                    "expected_next": next_value,
                    "confidence": 0.75
                }
        
        # No pattern detected
        return None
    
    def predict_future_states(self, steps=5):
        """
        Predict future states using both adaptive and preemptive approaches.
        
        Args:
            steps: Number of steps to predict
            
        Returns:
            Dictionary with predictions and confidence levels
        """
        # First, get predictions from the adaptive system
        adaptive_predictions = self.adaptive_system.predict_next_values(steps=steps)
        
        # Now, apply preemptive anticipation to modify predictions
        enhanced_predictions = {
            "energy": list(adaptive_predictions["energy"]),
            "harmonic": list(adaptive_predictions["harmonic"]),
            "integration": list(adaptive_predictions["integration"]),
            "confidence": list(adaptive_predictions["confidence"]),
            "resonance": [],
            "coherence": []
        }
        
        # For each step, check if we can enhance the prediction
        for i in range(steps):
            # Calculate anticipated resonance and coherence
            energy_val = enhanced_predictions["energy"][i]
            harmonic_val = enhanced_predictions["harmonic"][i]
            integration_val = enhanced_predictions["integration"][i]
            
            # Energy and Harmonic values from current predictions
            # Use these to check if our anticipated patterns would match
            matched_anticipation = False
            
            # Look for matching anticipated composite patterns
            for pattern in self.anticipated_patterns["composite"]:
                if (pattern["energy"] == energy_val and 
                    pattern["harmonic"] == harmonic_val):
                    
                    # If confidence is high, enhance the prediction
                    if pattern["confidence"] > enhanced_predictions["confidence"][i]:
                        enhanced_predictions["integration"][i] = pattern["integration"]
                        enhanced_predictions["confidence"][i] = pattern["confidence"]
                        matched_anticipation = True
                        break
            
            # Prioritize Tesla numbers in integration
            if not matched_anticipation:
                # If predicted energy value is a Tesla number
                if energy_val in TESLA_NUMBERS:
                    if enhanced_predictions["confidence"][i] < 0.8:
                        enhanced_predictions["integration"][i] = energy_val
                        enhanced_predictions["confidence"][i] *= 1.1  # Slight boost
                
                # If predicted harmonic value is a Tesla number
                elif harmonic_val in TESLA_NUMBERS:
                    if enhanced_predictions["confidence"][i] < 0.8:
                        enhanced_predictions["integration"][i] = harmonic_val
                        enhanced_predictions["confidence"][i] *= 1.1  # Slight boost
            
            # Calculate resonance and coherence for this prediction
            result = {
                "energy": {"digital_root": energy_val, "patterns": []},
                "harmonic": {"digital_root": harmonic_val, "patterns": []},
                "integration": {"digital_root": integration_val, "patterns": []},
                "composite": {"patterns": []}
            }
            
            coherence = self._calculate_coherence(result)
            resonance = self._calculate_resonance(result)
            
            enhanced_predictions["resonance"].append(resonance)
            enhanced_predictions["coherence"].append(coherence)
        
        return enhanced_predictions
    
    def provide_validation_feedback(self, validation_data):
        """
        Provide external validation data to improve system performance.
        
        Args:
            validation_data: Dictionary with validation metrics
            
        Returns:
            Updated system metrics
        """
        # Apply the feedback to the adaptive system
        self.adaptive_system.provide_feedback(validation_data)
        
        # Calculate validation metrics for Phase 5 components
        tesla_alignment_rate = self.arbitration_stats["tesla_alignments"] / max(1, sum(self.arbitration_stats.values()))
        
        # Calculate coherence trend
        recent_coherence = list(self.temporal_log["coherence_levels"])[-20:]
        coherence_trend = 0.0
        avg_coherence = 0.0
        
        if recent_coherence:
            avg_coherence = sum(recent_coherence) / len(recent_coherence)
            coherence_trend = recent_coherence[-1] - avg_coherence
        
        # Calculate overhead reduction
        overhead_reduction = 1.0 - (self.current_overhead / self.overhead_baseline)
        
        # Store validation metrics
        self.validation_metrics = {
            "tesla_alignment_rate": tesla_alignment_rate,
            "average_coherence": avg_coherence,
            "coherence_trend": coherence_trend,
            "overhead_reduction": overhead_reduction,
            "preemptive_correction_rate": self.arbitration_stats["preemptive_corrections"] / max(1, len(self.temporal_log["timestamps"]))
        }
        
        # Set integration status based on validation
        if avg_coherence > 0.7 and overhead_reduction > 0.1:
            self.integration_ready = True
            self.system_state = "optimized"
        else:
            self.integration_ready = False
            self.system_state = "learning"
        
        return self.validation_metrics
    
    def get_system_status(self):
        """
        Get current system status and metrics.
        
        Returns:
            Dictionary with system status information
        """
        # Get status from adaptive system
        adaptive_status = self.adaptive_system.get_system_status()
        
        # Calculate temporal metrics
        avg_coherence = 0.0
        avg_resonance = 0.0
        
        if self.temporal_log["coherence_levels"]:
            avg_coherence = sum(self.temporal_log["coherence_levels"]) / len(self.temporal_log["coherence_levels"])
        
        if self.temporal_log["resonance_metrics"]:
            avg_resonance = sum(self.temporal_log["resonance_metrics"]) / len(self.temporal_log["resonance_metrics"])
        
        # Count Tesla occurrences in integration domain
        tesla_count = sum(1 for dr in self.temporal_log["integration_states"] if dr in TESLA_NUMBERS)
        tesla_ratio = tesla_count / max(1, len(self.temporal_log["integration_states"]))
        
        # Combine with enhanced metrics
        status = {
            **adaptive_status,
            "temporal_metrics": {
                "data_points": len(self.temporal_log["timestamps"]),
                "average_coherence": avg_coherence,
                "average_resonance": avg_resonance,
                "tesla_ratio": tesla_ratio,
                "overhead_reduction": 1.0 - (self.current_overhead / self.overhead_baseline)
            },
            "arbitration_stats": self.arbitration_stats,
            "anticipated_patterns": {
                "energy": len(self.anticipated_patterns["energy"]),
                "harmonic": len(self.anticipated_patterns["harmonic"]),
                "composite": len(self.anticipated_patterns["composite"])
            },
            "system_state": self.system_state,
            "integration_ready": self.integration_ready
        }
        
        return status
    
    def visualize_temporal_coherence(self, window_size=50):
        """
        Visualize temporal coherence across all domains.
        
        Args:
            window_size: Number of recent time points to visualize
            
        Returns:
            Figure object
        """
        # Ensure we have data
        if not self.temporal_log["timestamps"]:
            fig, ax = plt.subplots(figsize=(8, 5))
            ax.text(0.5, 0.5, "No temporal data available yet", 
                   ha='center', va='center', fontsize=14)
            ax.set_axis_off()
            return fig
        
        # Get recent data
        timestamps = list(self.temporal_log["timestamps"])[-window_size:]
        energy_values = list(self.temporal_log["energy_states"])[-window_size:]
        harmonic_values = list(self.temporal_log["harmonic_states"])[-window_size:]
        integration_values = list(self.temporal_log["integration_states"])[-window_size:]
        coherence_values = list(self.temporal_log["coherence_levels"])[-window_size:]
        resonance_values = list(self.temporal_log["resonance_metrics"])[-window_size:]
        
        # Create relative timestamps for better readability
        relative_times = [(t - timestamps[0]) for t in timestamps]
        
        # Create the figure with subplots - reduced size from (12, 15) to (8, 10)
        fig, axes = plt.subplots(3, 1, figsize=(8, 10), gridspec_kw={'height_ratios': [2, 1, 1]}, sharex=True)
        
        # Plot domain values
        axes[0].plot(relative_times, energy_values, 'b-', linewidth=2, label='Energy', alpha=0.7)
        axes[0].plot(relative_times, harmonic_values, 'g-', linewidth=2, label='Harmonic', alpha=0.7)
        axes[0].plot(relative_times, integration_values, 'r-', linewidth=2, label='Integration', alpha=0.7)
        
        # Highlight Tesla numbers
        for domain, values, color in [
            ('Energy', energy_values, 'blue'),
            ('Harmonic', harmonic_values, 'green'),
            ('Integration', integration_values, 'red')
        ]:
            # Find Tesla occurrences
            tesla_indices = [i for i, v in enumerate(values) if v in TESLA_NUMBERS]
            tesla_times = [relative_times[i] for i in tesla_indices]
            tesla_values = [values[i] for i in tesla_indices]
            
            if tesla_indices:
                axes[0].scatter(tesla_times, tesla_values, c=color, s=80, alpha=0.8, 
                              edgecolor='black', linewidth=1.5, label=f'{domain} Tesla')
        
        # Add a grid for Tesla numbers (horizontal lines at 3, 6, 9)
        for tesla in TESLA_NUMBERS:
            axes[0].axhline(y=tesla, color='black', linestyle='--', alpha=0.2)
        
        axes[0].set_title('Temporal Domain Values')
        axes[0].set_ylabel('Digital Root')
        axes[0].set_ylim(0.5, 9.5)
        axes[0].grid(True, alpha=0.3)
        
        # Use a compact legend to save space
        handles, labels = axes[0].get_legend_handles_labels()
        by_label = dict(zip(labels, handles))
        axes[0].legend(by_label.values(), by_label.keys(), loc='upper right', ncol=2)
        
        # Plot coherence
        axes[1].plot(relative_times, coherence_values, 'k-', linewidth=2, label='Coherence')
        axes[1].axhline(y=self.coherence_threshold, color='r', linestyle='--', 
                      alpha=0.5, label='Coherence Threshold')
        
        # Fill the area under the coherence curve
        axes[1].fill_between(relative_times, 0, coherence_values, alpha=0.3, color='gray')
        
        # Highlight coherence optimizations
        if self.arbitration_stats["coherence_optimizations"] > 0:
            # For simplicity, we'll just mark the optimization points
            # In a real system, we'd track exactly when they occurred
            axes[1].text(relative_times[-1], self.coherence_threshold * 1.1, 
                       f"Optimizations: {self.arbitration_stats['coherence_optimizations']}", 
                       ha='right', va='bottom', bbox=dict(facecolor='white', alpha=0.7))
        
        axes[1].set_title('System Coherence')
        axes[1].set_ylabel('Coherence Level')
        axes[1].set_ylim(0, 1.05)
        axes[1].grid(True, alpha=0.3)
        axes[1].legend(loc='upper right')
        
        # Plot resonance and overhead
        axes[2].plot(relative_times, resonance_values, 'm-', linewidth=2, label='Resonance')
        
        # Get overhead values and normalize for plotting
        overhead_values = list(self.temporal_log["overhead_metrics"])[-window_size:]
        
        # Plot overhead (lower is better)
        axes[2].plot(relative_times, overhead_values, 'orange', linewidth=2, label='Overhead')
        
        # Fill the area under the resonance curve
        axes[2].fill_between(relative_times, 0, resonance_values, alpha=0.3, color='magenta')
        
        # Highlight resonance amplifications
        if self.arbitration_stats["resonance_amplifications"] > 0:
            axes[2].text(relative_times[-1], 0.9, 
                       f"Amplifications: {self.arbitration_stats['resonance_amplifications']}", 
                       ha='right', va='bottom', bbox=dict(facecolor='white', alpha=0.7))
        
        axes[2].set_title('Resonance and Overhead')
        axes[2].set_ylabel('Metric Level')
        axes[2].set_ylim(0, 1.05)
        axes[2].set_xlabel('Time (seconds from start)')
        axes[2].grid(True, alpha=0.3)
        axes[2].legend(loc='upper right')
        
        plt.tight_layout()
        
        return fig
    
    def visualize_preemptive_learning(self):
        """
        Visualize the preemptive learning system.
        
        Returns:
            Figure object
        """
        # Create figure with smaller size (8, 8) instead of (12, 12)
        fig, axes = plt.subplots(2, 1, figsize=(8, 8))
        
        # Create a network graph of anticipated patterns
        G = nx.DiGraph()
        
        # Add domain nodes
        G.add_node("Energy", size=1500, group=1)
        G.add_node("Harmonic", size=1500, group=2)
        G.add_node("Integration", size=1500, group=3)
        
        # Add pattern nodes
        pattern_nodes = {}
        
        # Add energy patterns
        for i, pattern in enumerate(self.anticipated_patterns["energy"]):
            label = f"E{i+1}: {pattern['pattern']} → {pattern['next_value']}"
            G.add_node(label, size=1000 * pattern["confidence"], group=1)
            G.add_edge("Energy", label, weight=5)
            pattern_nodes[f"energy_{i}"] = label
        
        # Add harmonic patterns
        for i, pattern in enumerate(self.anticipated_patterns["harmonic"]):
            label = f"H{i+1}: {pattern['pattern']} → {pattern['next_value']}"
            G.add_node(label, size=1000 * pattern["confidence"], group=2)
            G.add_edge("Harmonic", label, weight=5)
            pattern_nodes[f"harmonic_{i}"] = label
        
        # Add composite patterns and connect them
        for i, pattern in enumerate(self.anticipated_patterns["composite"]):
            label = f"C{i+1}: {pattern['energy']},{pattern['harmonic']} → {pattern['integration']}"
            G.add_node(label, size=1000 * pattern["confidence"], group=3)
            G.add_edge("Integration", label, weight=5)
            
            # Connect to energy and harmonic patterns with matching values
            for e_idx, e_pattern in enumerate(self.anticipated_patterns["energy"]):
                if e_pattern["next_value"] == pattern["energy"]:
                    e_node = pattern_nodes.get(f"energy_{e_idx}")
                    if e_node:
                        G.add_edge(e_node, label, weight=3)
            
            for h_idx, h_pattern in enumerate(self.anticipated_patterns["harmonic"]):
                if h_pattern["next_value"] == pattern["harmonic"]:
                    h_node = pattern_nodes.get(f"harmonic_{h_idx}")
                    if h_node:
                        G.add_edge(h_node, label, weight=3)
        
        # Add Tesla numbers as special nodes
        for tesla in TESLA_NUMBERS:
            tesla_label = f"Tesla {tesla}"
            G.add_node(tesla_label, size=1200, group=4)
            
            # Connect to patterns with matching values
            for pattern_id, label in pattern_nodes.items():
                domain, idx = pattern_id.split('_')
                idx = int(idx)
                
                if domain == "energy" and idx < len(self.anticipated_patterns["energy"]):
                    if self.anticipated_patterns["energy"][idx]["next_value"] == tesla:
                        G.add_edge(tesla_label, label, weight=2, style="dashed")
                
                elif domain == "harmonic" and idx < len(self.anticipated_patterns["harmonic"]):
                    if self.anticipated_patterns["harmonic"][idx]["next_value"] == tesla:
                        G.add_edge(tesla_label, label, weight=2, style="dashed")
            
            # Connect to composite patterns with Tesla in integration
            for i, pattern in enumerate(self.anticipated_patterns["composite"]):
                if pattern["integration"] == tesla:
                    label = f"C{i+1}: {pattern['energy']},{pattern['harmonic']} → {pattern['integration']}"
                    G.add_edge(tesla_label, label, weight=2, style="dashed")
        
        # Position nodes using spring layout
        pos = nx.spring_layout(G, seed=42, k=0.3)
        
        # Draw nodes with different colors per group
        node_colors = [G.nodes[node].get('group', 0) for node in G.nodes()]
        node_sizes = [G.nodes[node].get('size', 500) for node in G.nodes()]
        
        # Draw nodes with separate calls for each group to avoid a list of colors
        # Define colors for each group
        color_map = {1: 'blue', 2: 'green', 3: 'red', 4: 'purple'}
        
        # Draw each group separately with a single color per call
        for group_id, color in color_map.items():
            group_nodes = [node for node in G.nodes() if G.nodes[node].get('group', 0) == group_id]
            if group_nodes:  # Only draw if we have nodes in this group
                group_sizes = [G.nodes[node].get('size', 500) for node in group_nodes]
                nx.draw_networkx_nodes(
                    G, pos,
                    nodelist=group_nodes,
                    node_color=color,
                    node_size=group_sizes,
                    alpha=0.8,
                    ax=axes[0]
                )
        
        # Draw any remaining nodes with gray
        other_nodes = [node for node in G.nodes() if G.nodes[node].get('group', 0) not in color_map]
        if other_nodes:
            other_sizes = [G.nodes[node].get('size', 500) for node in other_nodes]
            nx.draw_networkx_nodes(
                G, pos,
                nodelist=other_nodes,
                node_color='gray',
                node_size=other_sizes,
                alpha=0.8,
                ax=axes[0]
            )
        
        # Draw edges with different styles
        regular_edges = [(u, v) for u, v, d in G.edges(data=True) if d.get('style') != 'dashed']
        dashed_edges = [(u, v) for u, v, d in G.edges(data=True) if d.get('style') == 'dashed']
        
        # Get weights for edge thickness
        regular_weights = [G[u][v].get('weight', 1) for u, v in regular_edges]
        dashed_weights = [G[u][v].get('weight', 1) for u, v in dashed_edges]
        
        # Draw regular edges with fixed width
        nx.draw_networkx_edges(
            G, pos,
            edgelist=regular_edges,
            width=1.0,  # Fixed width for all edges
            alpha=0.6,
            edge_color='black',
            arrows=True,
            ax=axes[0]
        )
        
        # Draw dashed edges with fixed width
        nx.draw_networkx_edges(
            G, pos,
            edgelist=dashed_edges,
            width=1.0,  # Fixed width for dashed edges
            alpha=0.6,
            edge_color='red',
            style='dashed',
            arrows=True,
            ax=axes[0]
        )
        
        # Draw labels
        nx.draw_networkx_labels(
            G, pos,
            font_size=10,
            font_family='sans-serif',
            ax=axes[0]
        )
        
        axes[0].set_title('Preemptive Pattern Network')
        axes[0].axis('off')
        
        # Create a bar chart of pattern confidence
        pattern_types = ['Energy', 'Harmonic', 'Composite']
        pattern_counts = [
            len(self.anticipated_patterns["energy"]),
            len(self.anticipated_patterns["harmonic"]),
            len(self.anticipated_patterns["composite"])
        ]
        
        # Calculate average confidence per type
        avg_confidence = []
        for domain in ["energy", "harmonic", "composite"]:
            if self.anticipated_patterns[domain]:
                avg_conf = sum(p["confidence"] for p in self.anticipated_patterns[domain]) / len(self.anticipated_patterns[domain])
                avg_confidence.append(avg_conf)
            else:
                avg_confidence.append(0)
        
        # Create bar chart
        colors = ['blue', 'green', 'purple']
        
        axes[1].bar(
            pattern_types,
            pattern_counts,
            alpha=0.7,
            color=colors,
            edgecolor='black',
            linewidth=1
        )
        
        # Add counts as text above bars
        for i, count in enumerate(pattern_counts):
            axes[1].text(i, count + 0.1, str(count), ha='center')
        
        # Add confidence values as a second y-axis
        ax2 = axes[1].twinx()
        ax2.plot(
            pattern_types,
            avg_confidence,
            'r-o',
            linewidth=2,
            markersize=10
        )
        
        # For each point, add text with confidence value
        for i, conf in enumerate(avg_confidence):
            ax2.text(i, conf + 0.02, f"{conf:.2f}", ha='center', color='red')
        
        axes[1].set_title('Anticipated Patterns Summary')
        axes[1].set_ylabel('Pattern Count')
        ax2.set_ylabel('Average Confidence', color='red')
        ax2.tick_params(axis='y', labelcolor='red')
        ax2.set_ylim(0, 1.1)
        
        # Add a note about system status
        status_note = f"System State: {self.system_state.capitalize()}\n"
        if self.integration_ready:
            status_note += "Integration Status: Ready for Production"
        else:
            status_note += "Integration Status: Still Learning"
        
        axes[1].text(
            0.02, 0.02, status_note,
            transform=axes[1].transAxes,
            bbox=dict(facecolor='white', alpha=0.7, boxstyle='round,pad=0.5'),
            fontsize=10
        )
        
        axes[1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        return fig
    
    def visualize_system_validation(self):
        """
        Visualize system validation metrics and benefits.
        
        Returns:
            Figure object
        """
        # Create figure with substantially reduced size (8, 8) from (14, 12)
        fig, axes = plt.subplots(2, 2, figsize=(8, 8))
        
        # 1. Plot Tesla alignment and coherence metrics
        # Check if we have validation metrics
        if not self.validation_metrics:
            for ax in axes.flat:
                ax.text(0.5, 0.5, "No validation metrics available yet", 
                       ha='center', va='center', fontsize=14)
                ax.set_axis_off()
            
            return fig
        
        # Plot arbitration stats
        stat_labels = list(self.arbitration_stats.keys())
        stat_values = list(self.arbitration_stats.values())
        
        # Replace underscores with spaces and capitalize
        stat_labels = [label.replace('_', ' ').title() for label in stat_labels]
        
        # Create horizontal bar chart
        bars = axes[0, 0].barh(
            stat_labels,
            stat_values,
            color='skyblue',
            edgecolor='black',
            alpha=0.7
        )
        
        # Add values at the end of bars
        for i, bar in enumerate(bars):
            axes[0, 0].text(
                bar.get_width() + 0.3,
                bar.get_y() + bar.get_height()/2,
                str(stat_values[i]),
                va='center'
            )
        
        axes[0, 0].set_title('System Arbitration Statistics')
        axes[0, 0].set_xlabel('Count')
        axes[0, 0].grid(True, alpha=0.3)
        
        # Plot validation metrics
        metric_labels = [
            'Tesla Alignment Rate',
            'Average Coherence',
            'Coherence Trend',
            'Overhead Reduction',
            'Preemptive Correction Rate'
        ]
        
        metric_values = [
            self.validation_metrics.get('tesla_alignment_rate', 0),
            self.validation_metrics.get('average_coherence', 0),
            self.validation_metrics.get('coherence_trend', 0),
            self.validation_metrics.get('overhead_reduction', 0),
            self.validation_metrics.get('preemptive_correction_rate', 0)
        ]
        
        # Color map for metrics (green for positive, red for negative)
        colors = ['green' if v >= 0 else 'red' for v in metric_values]
        
        # Create bar chart
        bars = axes[0, 1].bar(
            metric_labels,
            metric_values,
            color=colors,
            edgecolor='black',
            alpha=0.7
        )
        
        # Add values above bars
        for bar in bars:
            height = bar.get_height()
            axes[0, 1].text(
                bar.get_x() + bar.get_width()/2,
                height + 0.02 if height >= 0 else height - 0.05,
                f"{height:.2f}",
                ha='center',
                va='bottom' if height >= 0 else 'top'
            )
        
        axes[0, 1].set_title('System Validation Metrics')
        axes[0, 1].set_ylim(-0.5, 1.0)
        axes[0, 1].axhline(y=0, color='black', linestyle='-', alpha=0.3)
        axes[0, 1].grid(True, alpha=0.3)
        plt.setp(axes[0, 1].get_xticklabels(), rotation=45, ha='right')
        
        # Temporal metrics visualization
        # Get temporal data
        if self.temporal_log["timestamps"]:
            # Limit to 50 points to keep visualization smaller
            time_points = min(len(self.temporal_log["timestamps"]), 50)
            
            # Get recent values
            coherence_values = list(self.temporal_log["coherence_levels"])[-time_points:]
            resonance_values = list(self.temporal_log["resonance_metrics"])[-time_points:]
            overhead_values = list(self.temporal_log["overhead_metrics"])[-time_points:]
            
            # Create a time index
            time_index = list(range(len(coherence_values)))
            
            # Plot the temporal metrics
            axes[1, 0].plot(time_index, coherence_values, 'b-', label='Coherence', linewidth=2)
            axes[1, 0].plot(time_index, resonance_values, 'g-', label='Resonance', linewidth=2)
            axes[1, 0].plot(time_index, overhead_values, 'r-', label='Overhead', linewidth=2)
            
            # Add benchmark lines
            axes[1, 0].axhline(y=self.coherence_threshold, color='b', linestyle='--', alpha=0.5,
                            label='Coherence Threshold')
            axes[1, 0].axhline(y=self.minimum_resonance, color='g', linestyle='--', alpha=0.5,
                            label='Minimum Resonance')
            axes[1, 0].axhline(y=self.overhead_baseline, color='r', linestyle='--', alpha=0.5,
                            label='Baseline Overhead')
            
            axes[1, 0].set_title('Temporal Metrics Trends')
            axes[1, 0].set_xlabel('Time Index (recent values)')
            axes[1, 0].set_ylabel('Metric Value')
            axes[1, 0].set_ylim(0, 1.1)
            axes[1, 0].legend()
            axes[1, 0].grid(True, alpha=0.3)
        else:
            axes[1, 0].text(0.5, 0.5, "No temporal data available yet", 
                         ha='center', va='center', fontsize=14)
            axes[1, 0].set_axis_off()
        
        # Create a radar chart of system benefits
        # Define benefit dimensions
        categories = [
            'Tesla Alignment',
            'Coherence',
            'Resonance',
            'Overhead Reduction',
            'Pattern Recognition',
            'Preemptive Learning'
        ]
        
        # Calculate benefit scores
        benefit_scores = [
            self.validation_metrics.get('tesla_alignment_rate', 0) * 100,
            self.validation_metrics.get('average_coherence', 0) * 100,
            (sum(self.temporal_log["resonance_metrics"]) / max(1, len(self.temporal_log["resonance_metrics"]))) * 100,
            self.validation_metrics.get('overhead_reduction', 0) * 100,
            min(100, len(self.adaptive_system.pattern_memory["energy"]) + 
                  len(self.adaptive_system.pattern_memory["harmonic"]) + 
                  len(self.adaptive_system.pattern_memory["composite"])),
            min(100, len(self.anticipated_patterns["energy"]) + 
                   len(self.anticipated_patterns["harmonic"]) + 
                   len(self.anticipated_patterns["composite"]) * 2)
        ]
        
        # Number of categories
        N = len(categories)
        
        # Create angles for radar chart
        angles = [n / float(N) * 2 * np.pi for n in range(N)]
        angles += angles[:1]  # Close the loop
        
        # Add benefit scores (and close the loop)
        benefit_scores += benefit_scores[:1]
        
        # Clear the subplot for radar chart
        axes[1, 1].clear()
        
        # Let's use a simpler bar chart for benefits instead of a radar chart
        # Convert benefit scores to percentage
        benefit_values = [b * 100 for b in benefit_scores[:-1]]  # Remove the last element which is duplicate
        
        # Use different colors for different ranges
        colors = ['#ff9999' if v < 40 else '#ffcc99' if v < 60 else 
                  '#99cc99' if v < 80 else '#99ccff' for v in benefit_values]
        
        # Create horizontal bar chart
        bars = axes[1, 1].barh(categories, benefit_values, color=colors, alpha=0.7)
        
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            axes[1, 1].text(width + 2, bar.get_y() + bar.get_height()/2, 
                           f"{width:.1f}%", va='center')
        
        # Set reasonable limits
        axes[1, 1].set_xlim(0, 110)
        
        # Add grid for better readability
        axes[1, 1].grid(axis='x', linestyle='--', alpha=0.3)
        
        # Add quality indicators
        for x in [25, 50, 75, 100]:
            axes[1, 1].axvline(x=x, color='gray', linestyle='--', alpha=0.3)
            
        # Label the quality regions
        axes[1, 1].text(12.5, -0.5, "Poor", ha='center', va='top', fontsize=8, color='red')
        axes[1, 1].text(37.5, -0.5, "Fair", ha='center', va='top', fontsize=8, color='orange')
        axes[1, 1].text(62.5, -0.5, "Good", ha='center', va='top', fontsize=8, color='green')
        axes[1, 1].text(87.5, -0.5, "Excellent", ha='center', va='top', fontsize=8, color='blue')
        
        axes[1, 1].set_title('System Benefits Analysis')
        
        # Additional notes on the plot
        system_state_note = (
            f"System State: {self.system_state.capitalize()}\n"
            f"Integration Ready: {'Yes' if self.integration_ready else 'No'}\n"
            f"Data Points Processed: {len(self.temporal_log['timestamps'])}"
        )
        
        # Place the note at the bottom right of the figure
        fig.text(0.95, 0.05, system_state_note, 
                horizontalalignment='right', 
                verticalalignment='bottom',
                bbox=dict(facecolor='white', alpha=0.7, boxstyle='round,pad=0.5'))
        
        plt.tight_layout()
        
        return fig

def run_integrated_simulation(data_points=100, batch_size=10, simulation_time=30):
    """
    Run a complete simulation of the integrated harmonic system.
    
    Args:
        data_points: Number of data points to process
        batch_size: Size of each batch
        simulation_time: Simulated time in seconds
        
    Returns:
        IntegratedHarmonicSystem instance with simulation results
    """
    print(f"Running integrated simulation with {data_points} data points over {simulation_time} seconds")
    
    # Create the integrated system
    system = IntegratedHarmonicSystem()
    
    # Generate data
    # Create patterns that demonstrate Tesla number alignments
    patterns = [
        # Tesla-heavy patterns
        [(3, 3), (6, 6), (9, 9), (3, 6), (6, 9)],
        [(9, 3), (6, 6), (3, 9), (9, 3)],
        
        # Regular patterns with occasional Tesla numbers
        [(1, 2), (4, 5), (7, 8), (9, 3), (6, 3)],
        [(8, 7), (5, 4), (2, 1), (3, 9), (4, 5)]
    ]
    
    # Generate timestamps
    start_time = time.time()
    time_step = simulation_time / data_points
    timestamps = [start_time + (i * time_step) for i in range(data_points)]
    
    # Process the data in batches
    for batch in range(0, data_points, batch_size):
        print(f"Processing batch {batch//batch_size + 1}/{(data_points + batch_size - 1)//batch_size}")
        
        # Process this batch
        for i in range(batch, min(batch + batch_size, data_points)):
            # Determine data values (alternating between patterns and random)
            if random.random() < 0.7:  # 70% chance of using a pattern
                pattern = random.choice(patterns)
                pattern_idx = i % len(pattern)
                energy_value, harmonic_value = pattern[pattern_idx]
            else:
                # Random values
                energy_value = random.randint(1, 9)
                harmonic_value = random.randint(1, 9)
            
            # Process the data point
            result = system.process_data_stream(
                energy_value=energy_value,
                harmonic_value=harmonic_value,
                timestamp=timestamps[i]
            )
        
        # After each batch, provide validation feedback
        validation_data = {
            "energy": random.uniform(0.7, 0.95),
            "harmonic": random.uniform(0.7, 0.95),
            "integration": random.uniform(0.7, 0.95),
            "composite": random.uniform(0.7, 0.95)
        }
        
        system.provide_validation_feedback(validation_data)
        
        # Run pattern anticipation and prediction
        predictions = system.predict_future_states(steps=5)
        
        # Print some stats
        status = system.get_system_status()
        
        print(f"Batch {batch//batch_size + 1} stats:")
        print(f"  System state: {status['system_state']}")
        print(f"  Average coherence: {status['temporal_metrics']['average_coherence']:.2f}")
        print(f"  Overhead reduction: {status['temporal_metrics']['overhead_reduction']:.2%}")
        print(f"  Integration ready: {status['integration_ready']}")
    
    # Generate final visualizations
    print("\nGenerating system visualizations...")
    
    system.visualize_temporal_coherence()
    system.visualize_preemptive_learning()
    system.visualize_system_validation()
    
    print("\nSimulation complete.")
    print(f"Total data points processed: {len(system.temporal_log['timestamps'])}")
    print(f"Final system state: {system.system_state}")
    print(f"Integration ready: {system.integration_ready}")
    
    return system

def analyze_system_benefits(system):
    """
    Analyze the benefits of the integrated harmonic system.
    
    Args:
        system: IntegratedHarmonicSystem instance
        
    Returns:
        Dictionary with benefit analysis
    """
    # Get system status
    status = system.get_system_status()
    
    # Calculate benefit metrics
    benefits = {
        "coherence_improvement": status["temporal_metrics"]["average_coherence"],
        "overhead_reduction": status["temporal_metrics"]["overhead_reduction"],
        "tesla_alignment": status["temporal_metrics"]["tesla_ratio"],
        "pattern_recognition_capability": (
            len(system.adaptive_system.pattern_memory["energy"]) +
            len(system.adaptive_system.pattern_memory["harmonic"]) +
            len(system.adaptive_system.pattern_memory["composite"])
        ) / 30,  # Normalized to 0-1 scale assuming 30 is a good target
        "preemptive_learning_effectiveness": system.arbitration_stats["preemptive_corrections"] / max(1, sum(system.arbitration_stats.values())),
        "overall_system_efficiency": (
            (status["temporal_metrics"]["average_coherence"] * 0.3) +
            (status["temporal_metrics"]["overhead_reduction"] * 0.3) +
            (status["temporal_metrics"]["tesla_ratio"] * 0.2) +
            (status["temporal_metrics"]["average_resonance"] * 0.2)
        )
    }
    
    # Generate recommendations
    if benefits["tesla_alignment"] < 0.5:
        recommendation = "Increase Tesla number emphasis in integration"
    elif benefits["coherence_improvement"] < 0.7:
        recommendation = "Optimize coherence thresholds"
    elif benefits["overhead_reduction"] < 0.3:
        recommendation = "Focus on overhead reduction"
    else:
        recommendation = "System is operating optimally"
    
    # Combine into final analysis
    analysis = {
        "benefits": benefits,
        "recommendation": recommendation,
        "integration_ready": system.integration_ready,
        "overall_score": sum(benefits.values()) / len(benefits)
    }
    
    return analysis

def integrate_with_main_application():
    """
    Instructions for integrating the system with a main application.
    
    Returns:
        Documentation string with integration steps
    """
    integration_doc = """
    # Integrated Harmonic System - Integration Guide
    
    This guide explains how to integrate the Phase 5 harmonic system into your main application.
    
    ## Step 1: Set Up the System
    ```python
    from integrated_harmonic_system import IntegratedHarmonicSystem
    
    # Create the system instance
    harmonic_system = IntegratedHarmonicSystem(
        buffer_size=2000,       # Temporal data buffer size
        coherence_threshold=0.7 # Minimum coherence threshold
    )
    ```
    
    ## Step 2: Process Real-Time Data
    ```python
    # For each data point that comes into your system
    def on_new_data(energy_value, harmonic_value):
        # Process the data through the harmonic system
        result = harmonic_system.process_data_stream(
            energy_value=energy_value,
            harmonic_value=harmonic_value
        )
        
        # Check the enhanced metrics and integration state
        coherence = result["enhanced_metrics"]["coherence"]
        resonance = result["enhanced_metrics"]["resonance"]
        
        # React to Tesla number detection
        if result["integration"]["digital_root"] in (3, 6, 9):
            # Take special action for Tesla harmony points
            pass
            
        # Return the result for further processing
        return result
    ```
    
    ## Step 3: Make Predictions
    ```python
    # To predict future states
    def predict_future(steps=5):
        predictions = harmonic_system.predict_future_states(steps=steps)
        
        # Use predictions for proactive decision making
        for i in range(steps):
            energy = predictions["energy"][i]
            harmonic = predictions["harmonic"][i]
            integration = predictions["integration"][i]
            confidence = predictions["confidence"][i]
            coherence = predictions["coherence"][i]
            
            # Log or act on predictions
            pass
            
        return predictions
    ```
    
    ## Step 4: Provide Validation Feedback
    ```python
    # Periodically provide feedback to improve system learning
    def provide_feedback(feedback_scores):
        # feedback_scores should be a dictionary with domain scores
        metrics = harmonic_system.provide_validation_feedback(feedback_scores)
        
        # Check if system is ready for integration
        if harmonic_system.integration_ready:
            # Enable full system integration
            pass
            
        return metrics
    ```
    
    ## Step 5: Visualize System Status
    ```python
    # Create system visualizations for monitoring
    def create_system_visualizations():
        # Temporal coherence visualization
        temporal_fig = harmonic_system.visualize_temporal_coherence()
        
        # Preemptive learning visualization
        learning_fig = harmonic_system.visualize_preemptive_learning()
        
        # System validation visualization
        validation_fig = harmonic_system.visualize_system_validation()
        
        # Save or display the visualizations (using lower dpi for smaller file sizes)
        temporal_fig.savefig("temporal_coherence.png", dpi=80)
        learning_fig.savefig("preemptive_learning.png", dpi=80)
        validation_fig.savefig("system_validation.png", dpi=80)
    ```
    
    ## Performance Considerations
    
    1. **Threading**: Process data in a separate thread to avoid blocking the main application
    2. **Buffer Management**: Monitor buffer sizes and clean old data periodically
    3. **Optimization Frequency**: Limit validation feedback to every 10-20 data points
    4. **Visualization Cost**: Generate visualizations only when needed for monitoring
    
    ## System Benefits
    
    1. **Improved Coherence**: Harmonic alignment across energy and harmonic domains
    2. **Reduced Overhead**: More efficient processing through pattern recognition
    3. **Tesla Alignment**: Optimized resonance with Tesla numbers (3, 6, 9)
    4. **Preemptive Learning**: Anticipation of patterns before they fully emerge
    5. **Temporal Arbitration**: Resolving conflicts across time domains
    
    """
    
    return integration_doc

if __name__ == "__main__":
    # Run a complete integrated system simulation
    system = run_integrated_simulation(data_points=100, batch_size=10, simulation_time=30)
    
    # Analyze system benefits
    benefits = analyze_system_benefits(system)
    
    print("\nSystem Benefits Analysis:")
    for key, value in benefits["benefits"].items():
        print(f"  {key.replace('_', ' ').title()}: {value:.2f}")
    
    print(f"\nRecommendation: {benefits['recommendation']}")
    print(f"Overall Score: {benefits['overall_score']:.2f}")
    print(f"Integration Ready: {benefits['integration_ready']}")
    
    # Print integration documentation
    print("\nIntegration Guide:")
    print(integrate_with_main_application())