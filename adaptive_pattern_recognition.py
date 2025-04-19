"""
Adaptive Pattern Recognition System - Phase 4

This module implements the fourth phase of our harmonic pattern recognition system:
1. Real-time data stream processing with adaptive pattern recognition
2. Advanced temporal pattern detection using evolutionary algorithms
3. Integration with the main application for production use
4. Comprehensive visualization tools for system monitoring
5. Feedback mechanism for continuous system improvement

Building on our Phase 3 triple string multiplexing system, Phase 4 adds:
- Real-time processing capabilities
- Learning and adaptation through feedback
- Enhanced visualization and monitoring tools
- Integration with the main application framework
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

# Import Phase 3 system for backward compatibility
from triple_string_multiplexing import (
    TripleStringMultiplexer,
    digital_root,
    visualize_triple_strings,
    visualize_string_network,
    visualize_prediction_performance,
    TESLA_NUMBERS
)

class AdaptivePatternRecognitionSystem:
    """
    Adaptive Pattern Recognition System (Phase 4)
    
    This class extends the Phase 3 Triple String Multiplexer with:
    1. Real-time data stream processing
    2. Adaptive pattern detection
    3. Feedback learning mechanism
    4. Enhanced visualization tools
    5. System monitoring capabilities
    
    It's designed for production use with the main application.
    """
    
    def __init__(self, data_buffer_size=1000, pattern_memory_size=50):
        """
        Initialize the adaptive pattern recognition system.
        
        Args:
            data_buffer_size: Maximum size of the real-time data buffer
            pattern_memory_size: Number of patterns to store in memory
        """
        # Initialize the underlying Triple String Multiplexer
        self.multiplexer = TripleStringMultiplexer()
        
        # Data buffer for real-time streaming (circular buffer)
        self.data_buffer = {
            "energy": deque(maxlen=data_buffer_size),
            "harmonic": deque(maxlen=data_buffer_size),
            "integration": deque(maxlen=data_buffer_size),
            "timestamps": deque(maxlen=data_buffer_size)
        }
        
        # Pattern memory for adaptive learning
        self.pattern_memory = {
            "energy": [],
            "harmonic": [],
            "integration": [],
            "composite": []
        }
        self.pattern_memory_size = pattern_memory_size
        
        # Pattern confidence scores (how reliable each pattern is)
        self.pattern_confidence = {
            "energy": [],
            "harmonic": [],
            "integration": [],
            "composite": []
        }
        
        # Feedback history for learning
        self.feedback_history = []
        
        # System monitoring metrics
        self.system_metrics = {
            "processing_latency": deque(maxlen=100),
            "prediction_accuracy": deque(maxlen=100),
            "pattern_recognition_rate": deque(maxlen=100),
            "adaptation_rate": deque(maxlen=100),
            "system_health": 1.0
        }
        
        # Initialize pattern matching parameters
        self.pattern_thresholds = {
            "energy": 0.75,
            "harmonic": 0.70,
            "integration": 0.80,
            "composite": 0.85
        }
        
        # Tesla pattern emphasis factor (weight given to Tesla patterns)
        self.tesla_emphasis = 1.5
        
        # Initialize the system
        self._initialize_system()
    
    def _initialize_system(self):
        """Initialize system components and default patterns"""
        # Add basic Tesla patterns to the pattern memory
        for tesla in TESLA_NUMBERS:
            # Simple repeating Tesla patterns as default
            self._add_pattern_to_memory(
                pattern_type="energy",
                pattern=[tesla] * 3,
                confidence=0.9
            )
            self._add_pattern_to_memory(
                pattern_type="harmonic",
                pattern=[tesla] * 3,
                confidence=0.9
            )
            
            # Higher order Tesla patterns
            self._add_pattern_to_memory(
                pattern_type="integration",
                pattern=[3, 6, 9],
                confidence=0.95
            )
            
            # Alternating Tesla patterns
            for tesla2 in TESLA_NUMBERS:
                if tesla != tesla2:
                    self._add_pattern_to_memory(
                        pattern_type="composite",
                        pattern=[tesla, tesla2, tesla],
                        confidence=0.85
                    )
        
        # Add some default patterns based on digital root properties
        for i in range(1, 10):
            # A pattern that converges to digital root
            pattern = [i, i*2, digital_root(i*3)]
            if digital_root(sum(pattern)) in TESLA_NUMBERS:
                self._add_pattern_to_memory(
                    pattern_type="composite",
                    pattern=pattern,
                    confidence=0.8
                )
    
    def _add_pattern_to_memory(self, pattern_type, pattern, confidence=0.5):
        """
        Add a new pattern to the pattern memory.
        
        Args:
            pattern_type: Type of pattern (energy, harmonic, integration, composite)
            pattern: List of values that constitute the pattern
            confidence: Initial confidence score (0.0-1.0)
        """
        # Convert pattern to tuple for hashability
        pattern_tuple = tuple(pattern)
        
        # Check if pattern already exists
        for i, existing in enumerate(self.pattern_memory[pattern_type]):
            if existing == pattern_tuple:
                # Update confidence if this is a duplicate
                self.pattern_confidence[pattern_type][i] = max(
                    self.pattern_confidence[pattern_type][i], 
                    confidence
                )
                return
        
        # Add new pattern
        self.pattern_memory[pattern_type].append(pattern_tuple)
        self.pattern_confidence[pattern_type].append(confidence)
        
        # If we exceed memory size, remove lowest confidence pattern
        if len(self.pattern_memory[pattern_type]) > self.pattern_memory_size:
            min_conf_idx = self.pattern_confidence[pattern_type].index(
                min(self.pattern_confidence[pattern_type])
            )
            self.pattern_memory[pattern_type].pop(min_conf_idx)
            self.pattern_confidence[pattern_type].pop(min_conf_idx)
    
    def process_real_time_data(self, energy_value, harmonic_value, timestamp=None):
        """
        Process real-time data stream.
        
        Args:
            energy_value: New energy value from the data stream
            harmonic_value: New harmonic value from the data stream
            timestamp: Optional timestamp for the data point
            
        Returns:
            Dictionary with processed results
        """
        start_time = time.time()
        
        # Use current time if no timestamp provided
        if timestamp is None:
            timestamp = time.time()
        
        # Calculate digital roots
        energy_dr = digital_root(energy_value)
        harmonic_dr = digital_root(harmonic_value)
        
        # Determine the integration value using the multiplexer logic
        # For real-time data, we use a simplified approach
        integration_dr = self._calculate_integration_value(energy_dr, harmonic_dr)
        
        # Add values to data buffer
        self.data_buffer["energy"].append(energy_dr)
        self.data_buffer["harmonic"].append(harmonic_dr)
        self.data_buffer["integration"].append(integration_dr)
        self.data_buffer["timestamps"].append(timestamp)
        
        # Convert buffer to lists for pattern recognition
        energy_list = list(self.data_buffer["energy"])
        harmonic_list = list(self.data_buffer["harmonic"])
        integration_list = list(self.data_buffer["integration"])
        
        # Recognize patterns
        energy_patterns = self._recognize_patterns(energy_list, "energy")
        harmonic_patterns = self._recognize_patterns(harmonic_list, "harmonic")
        integration_patterns = self._recognize_patterns(integration_list, "integration")
        
        # Recognize composite patterns across all three domains
        composite_patterns = self._recognize_composite_patterns()
        
        # Calculate processing latency
        processing_time = time.time() - start_time
        self.system_metrics["processing_latency"].append(processing_time)
        
        # Update system health based on processing time
        # Higher latency reduces system health
        health_impact = max(0, 1.0 - (processing_time * 10))  # Penalize high latency
        self.system_metrics["system_health"] = (
            0.95 * self.system_metrics["system_health"] + 0.05 * health_impact
        )
        
        # Return processed results
        return {
            "timestamp": timestamp,
            "energy": {
                "value": energy_value,
                "digital_root": energy_dr,
                "patterns": energy_patterns
            },
            "harmonic": {
                "value": harmonic_value,
                "digital_root": harmonic_dr,
                "patterns": harmonic_patterns
            },
            "integration": {
                "value": None,  # No raw value for integration
                "digital_root": integration_dr,
                "patterns": integration_patterns
            },
            "composite": {
                "patterns": composite_patterns
            },
            "system": {
                "processing_time": processing_time,
                "health": self.system_metrics["system_health"]
            }
        }
    
    def _calculate_integration_value(self, energy_dr, harmonic_dr):
        """
        Calculate integration value from energy and harmonic values.
        
        Args:
            energy_dr: Digital root of energy value
            harmonic_dr: Digital root of harmonic value
            
        Returns:
            Digital root for the integration string
        """
        # Check if either is a Tesla number
        energy_tesla = energy_dr in TESLA_NUMBERS
        harmonic_tesla = harmonic_dr in TESLA_NUMBERS
        
        # Apply the same arbitration rules as Phase 3
        if energy_tesla and harmonic_tesla:
            # Both are Tesla, use the larger one
            return max(energy_dr, harmonic_dr)
        elif energy_tesla:
            # Only energy is Tesla
            return energy_dr
        elif harmonic_tesla:
            # Only harmonic is Tesla
            return harmonic_dr
        else:
            # Neither is Tesla, use a weighted blend
            # Analyze recent patterns to adjust weighting
            energy_weight = 0.5
            
            # Check if recent energy values show a strong pattern
            energy_trend = self._analyze_recent_trend("energy")
            harmonic_trend = self._analyze_recent_trend("harmonic")
            
            # Adjust weights based on trend strength
            if energy_trend > harmonic_trend:
                energy_weight = 0.6 + (energy_trend * 0.2)
            elif harmonic_trend > energy_trend:
                energy_weight = 0.4 - (harmonic_trend * 0.2)
            
            # Calculate weighted value
            weighted_value = (energy_dr * energy_weight) + (harmonic_dr * (1 - energy_weight))
            
            # Return digital root of weighted value
            return digital_root(round(weighted_value))
    
    def _analyze_recent_trend(self, domain, window_size=10):
        """
        Analyze trend strength in recent data.
        
        Args:
            domain: The domain to analyze (energy, harmonic, integration)
            window_size: Number of recent values to analyze
            
        Returns:
            Trend strength score (0.0-1.0)
        """
        if len(self.data_buffer[domain]) < window_size:
            return 0.0
        
        # Get recent values
        recent = list(self.data_buffer[domain])[-window_size:]
        
        # Check for repeating patterns
        pattern_strength = 0.0
        
        # Look for various pattern lengths
        for pattern_length in range(2, min(5, window_size // 2 + 1)):
            # Extract potential pattern from the end
            potential_pattern = recent[-pattern_length:]
            
            # Count occurrences of this pattern in the whole sequence
            count = 0
            for i in range(len(recent) - pattern_length + 1):
                if recent[i:i+pattern_length] == potential_pattern:
                    count += 1
            
            # Calculate pattern strength
            if count > 1:
                cur_strength = (count * pattern_length) / window_size
                pattern_strength = max(pattern_strength, cur_strength)
        
        return pattern_strength
    
    def _recognize_patterns(self, values, pattern_type, window_size=15):
        """
        Recognize known patterns in a sequence of values.
        
        Args:
            values: List of values to analyze
            pattern_type: Type of patterns to recognize (energy, harmonic, integration)
            window_size: Maximum window size for pattern matching
            
        Returns:
            List of recognized patterns
        """
        if len(values) < 3:
            return []
        
        # Get detection threshold
        threshold = self.pattern_thresholds[pattern_type]
        
        # Results will store detected patterns
        recognized_patterns = []
        
        # For each stored pattern
        for i, pattern in enumerate(self.pattern_memory[pattern_type]):
            pattern_length = len(pattern)
            
            # Skip if pattern is longer than available values
            if pattern_length > len(values):
                continue
            
            # Check for pattern at the end of the sequence
            end_sequence = values[-pattern_length:]
            
            # Calculate match score (higher is better)
            match_score = self._calculate_pattern_match(end_sequence, pattern)
            
            # Store if match exceeds threshold, weighted by confidence
            confidence = self.pattern_confidence[pattern_type][i]
            weighted_score = match_score * confidence
            
            if weighted_score >= threshold:
                recognized_patterns.append({
                    "pattern": pattern,
                    "match_score": match_score,
                    "confidence": confidence,
                    "weighted_score": weighted_score
                })
                
                # Update pattern confidence based on match quality
                new_confidence = confidence * 0.9 + match_score * 0.1
                self.pattern_confidence[pattern_type][i] = new_confidence
        
        # Sort by weighted score (descending)
        recognized_patterns.sort(key=lambda x: x["weighted_score"], reverse=True)
        
        # Return top patterns
        return recognized_patterns[:3]
    
    def _recognize_composite_patterns(self, window_size=5):
        """
        Recognize composite patterns across all three domains.
        
        Args:
            window_size: Size of window for composite pattern detection
            
        Returns:
            List of recognized composite patterns
        """
        if len(self.data_buffer["energy"]) < window_size:
            return []
        
        # Create composite sequence for analysis
        energy_recent = list(self.data_buffer["energy"])[-window_size:]
        harmonic_recent = list(self.data_buffer["harmonic"])[-window_size:]
        integration_recent = list(self.data_buffer["integration"])[-window_size:]
        
        # Create interleaved composite pattern
        composite_sequence = []
        for i in range(window_size):
            composite_sequence.append((
                energy_recent[i],
                harmonic_recent[i],
                integration_recent[i]
            ))
        
        # Results will store detected patterns
        recognized_patterns = []
        
        # For each stored composite pattern
        for i, pattern in enumerate(self.pattern_memory["composite"]):
            pattern_length = len(pattern)
            
            # Skip if pattern is longer than available values or composite pattern has different structure
            if pattern_length > window_size or isinstance(pattern[0], tuple) != isinstance(composite_sequence[0], tuple):
                continue
            
            # Check for flat patterns and composite patterns differently
            if isinstance(pattern[0], tuple):
                # This is a full composite pattern (tuples)
                end_sequence = composite_sequence[-pattern_length:]
                match_score = self._calculate_composite_match(end_sequence, pattern)
            else:
                # This is a simple sequence pattern
                # Check if it appears in any of the three domains
                energy_match = self._calculate_pattern_match(energy_recent[-pattern_length:], pattern)
                harmonic_match = self._calculate_pattern_match(harmonic_recent[-pattern_length:], pattern)
                integration_match = self._calculate_pattern_match(integration_recent[-pattern_length:], pattern)
                
                # Use maximum match score
                match_score = max(energy_match, harmonic_match, integration_match)
            
            # Store if match exceeds threshold, weighted by confidence
            confidence = self.pattern_confidence["composite"][i]
            threshold = self.pattern_thresholds["composite"]
            weighted_score = match_score * confidence
            
            if weighted_score >= threshold:
                recognized_patterns.append({
                    "pattern": pattern,
                    "match_score": match_score,
                    "confidence": confidence,
                    "weighted_score": weighted_score
                })
                
                # Update pattern confidence based on match quality
                new_confidence = confidence * 0.9 + match_score * 0.1
                self.pattern_confidence["composite"][i] = new_confidence
        
        # Sort by weighted score (descending)
        recognized_patterns.sort(key=lambda x: x["weighted_score"], reverse=True)
        
        # Return top patterns
        return recognized_patterns[:3]
    
    def _calculate_pattern_match(self, values, pattern):
        """
        Calculate how well a sequence matches a pattern.
        
        Args:
            values: List of values to check
            pattern: Pattern to match against
            
        Returns:
            Match score (0.0-1.0, higher is better)
        """
        if len(values) != len(pattern):
            return 0.0
        
        # Count exact matches
        exact_matches = sum(1 for v, p in zip(values, pattern) if v == p)
        exact_match_score = exact_matches / len(pattern)
        
        # Check for Tesla number matches (weighted more heavily)
        tesla_matches = sum(1 for v, p in zip(values, pattern) 
                          if v in TESLA_NUMBERS and p in TESLA_NUMBERS)
        tesla_match_score = (tesla_matches / max(1, sum(1 for p in pattern if p in TESLA_NUMBERS))) 
        
        # Calculate trend match (are the patterns moving in the same direction?)
        trend_match = 0
        for i in range(1, len(values)):
            val_trend = values[i] - values[i-1]
            pat_trend = pattern[i] - pattern[i-1]
            
            # Check if trends match in direction
            if (val_trend > 0 and pat_trend > 0) or (val_trend < 0 and pat_trend < 0) or (val_trend == 0 and pat_trend == 0):
                trend_match += 1
        
        trend_match_score = trend_match / (len(pattern) - 1) if len(pattern) > 1 else 1.0
        
        # Weighted combination of match types
        match_score = (0.6 * exact_match_score) + (0.3 * tesla_match_score) + (0.1 * trend_match_score)
        
        return match_score
    
    def _calculate_composite_match(self, composite_values, composite_pattern):
        """
        Calculate how well a composite sequence matches a composite pattern.
        
        Args:
            composite_values: List of tuples (energy, harmonic, integration)
            composite_pattern: Pattern of tuples to match against
            
        Returns:
            Match score (0.0-1.0, higher is better)
        """
        if len(composite_values) != len(composite_pattern):
            return 0.0
        
        # Calculate match for each domain
        energy_values = [v[0] for v in composite_values]
        harmonic_values = [v[1] for v in composite_values]
        integration_values = [v[2] for v in composite_values]
        
        energy_pattern = [p[0] for p in composite_pattern]
        harmonic_pattern = [p[1] for p in composite_pattern]
        integration_pattern = [p[2] for p in composite_pattern]
        
        energy_match = self._calculate_pattern_match(energy_values, energy_pattern)
        harmonic_match = self._calculate_pattern_match(harmonic_values, harmonic_pattern)
        integration_match = self._calculate_pattern_match(integration_values, integration_pattern)
        
        # Weighted combination of domain matches
        # Integration is weighted highest as it represents the arbitration result
        match_score = (0.25 * energy_match) + (0.25 * harmonic_match) + (0.5 * integration_match)
        
        return match_score
    
    def predict_next_values(self, steps=3):
        """
        Predict the next values in each domain based on recognized patterns.
        
        Args:
            steps: Number of steps to predict
            
        Returns:
            Dictionary of predictions for each domain
        """
        # Get most recent data for prediction
        energy_recent = list(self.data_buffer["energy"])
        harmonic_recent = list(self.data_buffer["harmonic"])
        integration_recent = list(self.data_buffer["integration"])
        
        if not energy_recent:
            return {"error": "Insufficient data for prediction"}
        
        # Recognize current patterns
        energy_patterns = self._recognize_patterns(energy_recent, "energy")
        harmonic_patterns = self._recognize_patterns(harmonic_recent, "harmonic")
        integration_patterns = self._recognize_patterns(integration_recent, "integration")
        composite_patterns = self._recognize_composite_patterns()
        
        # Initialize prediction arrays
        energy_predictions = []
        harmonic_predictions = []
        integration_predictions = []
        confidence_scores = []
        
        # For each step
        for step in range(steps):
            # Get best patterns for each domain
            best_energy = energy_patterns[0] if energy_patterns else None
            best_harmonic = harmonic_patterns[0] if harmonic_patterns else None
            best_integration = integration_patterns[0] if integration_patterns else None
            best_composite = composite_patterns[0] if composite_patterns else None
            
            # Calculate confidence weighted values from each domain
            energy_value = None
            energy_confidence = 0
            
            if best_energy:
                pattern = best_energy["pattern"]
                position = step % len(pattern)
                energy_value = pattern[position]
                energy_confidence = best_energy["weighted_score"]
            
            harmonic_value = None
            harmonic_confidence = 0
            
            if best_harmonic:
                pattern = best_harmonic["pattern"]
                position = step % len(pattern)
                harmonic_value = pattern[position]
                harmonic_confidence = best_harmonic["weighted_score"]
            
            integration_value = None
            integration_confidence = 0
            
            if best_integration:
                pattern = best_integration["pattern"]
                position = step % len(pattern)
                integration_value = pattern[position]
                integration_confidence = best_integration["weighted_score"]
            
            composite_energy = None
            composite_harmonic = None
            composite_integration = None
            composite_confidence = 0
            
            if best_composite:
                pattern = best_composite["pattern"]
                position = step % len(pattern)
                
                if isinstance(pattern[position], tuple):
                    # Full composite pattern
                    composite_energy = pattern[position][0]
                    composite_harmonic = pattern[position][1]
                    composite_integration = pattern[position][2]
                else:
                    # Simple pattern - apply to all domains
                    composite_energy = pattern[position]
                    composite_harmonic = pattern[position]
                    composite_integration = pattern[position]
                
                composite_confidence = best_composite["weighted_score"]
            
            # Combine predictions with confidence weighting
            final_energy = None
            final_harmonic = None
            final_integration = None
            step_confidence = 0
            
            # Energy prediction
            if energy_value is not None and composite_energy is not None:
                # Weight between domain-specific and composite prediction
                weight = energy_confidence / (energy_confidence + composite_confidence)
                if energy_value == composite_energy:
                    # Agreement increases confidence
                    final_energy = energy_value
                    energy_step_confidence = max(energy_confidence, composite_confidence) * 1.2
                else:
                    # Disagreement uses weighted value
                    final_energy = energy_value if energy_confidence > composite_confidence else composite_energy
                    energy_step_confidence = max(energy_confidence, composite_confidence) * 0.8
            elif energy_value is not None:
                final_energy = energy_value
                energy_step_confidence = energy_confidence
            elif composite_energy is not None:
                final_energy = composite_energy
                energy_step_confidence = composite_confidence * 0.7  # Reduce confidence for composite-only
            else:
                # Fallback to basic prediction
                final_energy = self._basic_prediction(energy_recent)
                energy_step_confidence = 0.3
            
            # Harmonic prediction (similar logic)
            if harmonic_value is not None and composite_harmonic is not None:
                weight = harmonic_confidence / (harmonic_confidence + composite_confidence)
                if harmonic_value == composite_harmonic:
                    final_harmonic = harmonic_value
                    harmonic_step_confidence = max(harmonic_confidence, composite_confidence) * 1.2
                else:
                    final_harmonic = harmonic_value if harmonic_confidence > composite_confidence else composite_harmonic
                    harmonic_step_confidence = max(harmonic_confidence, composite_confidence) * 0.8
            elif harmonic_value is not None:
                final_harmonic = harmonic_value
                harmonic_step_confidence = harmonic_confidence
            elif composite_harmonic is not None:
                final_harmonic = composite_harmonic
                harmonic_step_confidence = composite_confidence * 0.7
            else:
                final_harmonic = self._basic_prediction(harmonic_recent)
                harmonic_step_confidence = 0.3
            
            # Integration prediction - this should also consider Tesla patterns
            if integration_value is not None and composite_integration is not None:
                weight = integration_confidence / (integration_confidence + composite_confidence)
                if integration_value == composite_integration:
                    final_integration = integration_value
                    integration_step_confidence = max(integration_confidence, composite_confidence) * 1.2
                else:
                    # For integration, prefer Tesla numbers with high confidence
                    if integration_value in TESLA_NUMBERS and integration_confidence > 0.7:
                        final_integration = integration_value
                        integration_step_confidence = integration_confidence * 1.1
                    elif composite_integration in TESLA_NUMBERS and composite_confidence > 0.7:
                        final_integration = composite_integration
                        integration_step_confidence = composite_confidence * 1.1
                    else:
                        final_integration = integration_value if integration_confidence > composite_confidence else composite_integration
                        integration_step_confidence = max(integration_confidence, composite_confidence) * 0.8
            elif integration_value is not None:
                final_integration = integration_value
                integration_step_confidence = integration_confidence
            elif composite_integration is not None:
                final_integration = composite_integration
                integration_step_confidence = composite_confidence * 0.7
            else:
                # For integration, calculate based on energy and harmonic predictions
                final_integration = self._calculate_integration_value(final_energy, final_harmonic)
                integration_step_confidence = (energy_step_confidence + harmonic_step_confidence) / 2 * 0.8
            
            # Store predictions
            energy_predictions.append(final_energy)
            harmonic_predictions.append(final_harmonic)
            integration_predictions.append(final_integration)
            
            # Calculate overall confidence for this step
            step_confidence = (energy_step_confidence + harmonic_step_confidence + integration_step_confidence) / 3
            confidence_scores.append(step_confidence)
            
            # For the next step prediction, append these predictions to the sequences
            energy_recent.append(final_energy)
            harmonic_recent.append(final_harmonic)
            integration_recent.append(final_integration)
            
            # Re-recognize patterns with the updated sequences
            energy_patterns = self._recognize_patterns(energy_recent, "energy")
            harmonic_patterns = self._recognize_patterns(harmonic_recent, "harmonic")
            integration_patterns = self._recognize_patterns(integration_recent, "integration")
            
            # We don't update composite patterns because they're more complex
        
        return {
            "energy": energy_predictions,
            "harmonic": harmonic_predictions,
            "integration": integration_predictions,
            "confidence": confidence_scores
        }
    
    def _basic_prediction(self, values, window_size=5):
        """
        Make a basic prediction when no patterns are recognized.
        
        Args:
            values: List of values
            window_size: Size of window for trend analysis
            
        Returns:
            Predicted next value
        """
        if not values:
            return 5  # Default middle value
        
        # Get recent values
        recent = values[-min(window_size, len(values)):]
        
        # Check for repeating last value
        if len(recent) >= 3 and recent[-1] == recent[-2] and recent[-2] == recent[-3]:
            return recent[-1]  # Continue the repeat
        
        # Check for simple alternating pattern
        if len(recent) >= 4 and recent[-1] == recent[-3] and recent[-2] == recent[-4]:
            return recent[-2]  # Continue alternating
        
        # Check for Tesla numbers
        tesla_count = sum(1 for v in recent if v in TESLA_NUMBERS)
        if tesla_count > len(recent) / 2:
            # Trend toward Tesla numbers
            if recent[-1] in TESLA_NUMBERS:
                return recent[-1]  # Continue with current Tesla
            else:
                # Move to nearest Tesla
                nearest_tesla = min(TESLA_NUMBERS, key=lambda t: abs(t - recent[-1]))
                return nearest_tesla
        
        # Calculate trend
        if len(recent) >= 2:
            trend = recent[-1] - recent[-2]
            # Limit trend to reasonable range
            trend = max(-2, min(2, trend))
            
            # Project forward with trend
            projected = recent[-1] + trend
            
            # Ensure value is in range 1-9
            if projected < 1:
                return 1
            elif projected > 9:
                return 9
            else:
                return projected
        
        # Simple case - repeat last value
        return recent[-1]
    
    def provide_feedback(self, feedback_scores, timestamp=None):
        """
        Provide feedback to the system for adaptive learning.
        
        Args:
            feedback_scores: Dictionary with scores for each domain (0.0-1.0)
            timestamp: Optional timestamp for the feedback
            
        Returns:
            Dictionary with learning results
        """
        if timestamp is None:
            timestamp = time.time()
        
        # Record feedback
        self.feedback_history.append({
            "timestamp": timestamp,
            "scores": feedback_scores,
            "data_buffer_size": len(self.data_buffer["energy"])
        })
        
        # Use feedback to adjust pattern thresholds
        self._adjust_pattern_thresholds(feedback_scores)
        
        # Learn new patterns from recent history
        learned_patterns = self._learn_new_patterns(feedback_scores)
        
        # Calculate adaptation rate
        if len(self.system_metrics["adaptation_rate"]) > 0:
            prev_adaptation = self.system_metrics["adaptation_rate"][-1]
        else:
            prev_adaptation = 0.5  # Default middle value
        
        # Higher scores mean the system is adapting well
        avg_score = sum(feedback_scores.values()) / len(feedback_scores)
        
        # Adaptation rate combines previous rate with current scores
        adaptation_rate = prev_adaptation * 0.7 + avg_score * 0.3
        
        # Update system metrics
        self.system_metrics["adaptation_rate"].append(adaptation_rate)
        
        return {
            "learned_patterns": learned_patterns,
            "adapted_thresholds": self.pattern_thresholds,
            "adaptation_rate": adaptation_rate
        }
    
    def _adjust_pattern_thresholds(self, feedback_scores):
        """
        Adjust pattern recognition thresholds based on feedback.
        
        Args:
            feedback_scores: Dictionary with scores for each domain
        """
        # Adjust thresholds based on feedback scores
        # Higher scores mean our thresholds can be stricter
        # Lower scores mean we should relax thresholds
        
        for domain, score in feedback_scores.items():
            if domain in self.pattern_thresholds:
                # Calculate adjustment - positive for high scores, negative for low
                adjustment = (score - 0.5) * 0.05
                
                # Apply adjustment with limits
                current = self.pattern_thresholds[domain]
                new_threshold = max(0.5, min(0.95, current + adjustment))
                
                # Apply smoothed adjustment
                self.pattern_thresholds[domain] = current * 0.8 + new_threshold * 0.2
    
    def _learn_new_patterns(self, feedback_scores, min_score=0.7):
        """
        Learn new patterns from recent data when feedback is positive.
        
        Args:
            feedback_scores: Dictionary with scores for each domain
            min_score: Minimum score required to learn new patterns
            
        Returns:
            Dictionary with newly learned patterns
        """
        learned = {"energy": [], "harmonic": [], "integration": [], "composite": []}
        
        # Only learn when feedback scores are good
        for domain, score in feedback_scores.items():
            if domain not in self.data_buffer or score < min_score:
                continue
            
            # Get recent data for this domain
            recent_data = list(self.data_buffer[domain])
            
            if len(recent_data) < 5:
                continue
            
            # Identify potential patterns to learn
            for length in range(3, min(7, len(recent_data) - 2)):
                # Extract potential pattern from end of sequence
                potential_pattern = tuple(recent_data[-length:])
                
                # Skip if this exact pattern is already known
                if potential_pattern in self.pattern_memory[domain]:
                    continue
                
                # Check if pattern appears earlier in the data
                found_earlier = False
                for i in range(len(recent_data) - 2*length + 1):
                    if tuple(recent_data[i:i+length]) == potential_pattern:
                        found_earlier = True
                        break
                
                # Only learn patterns that appear more than once
                if found_earlier:
                    # Check how this pattern relates to Tesla numbers
                    tesla_count = sum(1 for v in potential_pattern if v in TESLA_NUMBERS)
                    
                    # Assign initial confidence based on Tesla content and feedback score
                    tesla_ratio = tesla_count / length
                    initial_confidence = score * (0.7 + 0.3 * tesla_ratio)
                    
                    # Add pattern to memory
                    self._add_pattern_to_memory(domain, potential_pattern, initial_confidence)
                    
                    # Record learned pattern
                    learned[domain].append({
                        "pattern": potential_pattern,
                        "confidence": initial_confidence
                    })
        
        # Learn composite patterns when both energy and harmonic scores are good
        if ("energy" in feedback_scores and "harmonic" in feedback_scores and
            feedback_scores["energy"] >= min_score and feedback_scores["harmonic"] >= min_score):
            
            # Get recent data
            energy_recent = list(self.data_buffer["energy"])
            harmonic_recent = list(self.data_buffer["harmonic"])
            integration_recent = list(self.data_buffer["integration"])
            
            if len(energy_recent) >= 3:
                # Create a simple composite pattern from recent values
                length = 3
                pattern = []
                
                for i in range(1, length + 1):
                    idx = -i
                    pattern.insert(0, (energy_recent[idx], harmonic_recent[idx], integration_recent[idx]))
                
                pattern_tuple = tuple(pattern)
                
                # Skip if this exact pattern is already known
                if pattern_tuple not in self.pattern_memory["composite"]:
                    # Assign confidence based on average feedback and Tesla content
                    avg_score = (feedback_scores["energy"] + feedback_scores["harmonic"]) / 2
                    
                    tesla_count = sum(1 for e, h, i in pattern if e in TESLA_NUMBERS or 
                                    h in TESLA_NUMBERS or i in TESLA_NUMBERS)
                    tesla_ratio = tesla_count / (length * 3)
                    
                    initial_confidence = avg_score * (0.7 + 0.3 * tesla_ratio)
                    
                    # Add pattern to memory
                    self._add_pattern_to_memory("composite", pattern_tuple, initial_confidence)
                    
                    # Record learned pattern
                    learned["composite"].append({
                        "pattern": pattern_tuple,
                        "confidence": initial_confidence
                    })
        
        return learned
    
    def get_system_status(self):
        """
        Get current system status metrics.
        
        Returns:
            Dictionary with system status information
        """
        avg_latency = sum(self.system_metrics["processing_latency"]) / max(1, len(self.system_metrics["processing_latency"]))
        
        status = {
            "data_buffer_size": len(self.data_buffer["energy"]),
            "patterns_stored": {
                "energy": len(self.pattern_memory["energy"]),
                "harmonic": len(self.pattern_memory["harmonic"]),
                "integration": len(self.pattern_memory["integration"]),
                "composite": len(self.pattern_memory["composite"])
            },
            "recognition_thresholds": self.pattern_thresholds,
            "system_metrics": {
                "average_latency": avg_latency,
                "adaptation_rate": (
                    self.system_metrics["adaptation_rate"][-1] 
                    if self.system_metrics["adaptation_rate"] else 0.0
                ),
                "system_health": self.system_metrics["system_health"]
            }
        }
        
        return status
    
    def visualize_real_time_data(self, window_size=100, save_path=None):
        """
        Visualize real-time data and recognized patterns.
        
        Args:
            window_size: Number of most recent data points to visualize
            save_path: Path to save the visualization, or None to display
            
        Returns:
            Figure object
        """
        # Get data from buffer
        timestamps = list(self.data_buffer["timestamps"])[-window_size:]
        energy_values = list(self.data_buffer["energy"])[-window_size:]
        harmonic_values = list(self.data_buffer["harmonic"])[-window_size:]
        integration_values = list(self.data_buffer["integration"])[-window_size:]
        
        if not timestamps:
            # No data to visualize
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.text(0.5, 0.5, "No data available for visualization", 
                   ha='center', va='center', fontsize=14)
            ax.set_axis_off()
            
            if save_path:
                plt.savefig(save_path)
            
            return fig
        
        # Create relative timestamps for better readability
        relative_times = [(t - timestamps[0]) for t in timestamps]
        
        # Create the figure
        fig, axes = plt.subplots(3, 1, figsize=(12, 10), sharex=True)
        
        # Plot energy values
        axes[0].plot(relative_times, energy_values, 'b-', linewidth=2, label='Energy Values')
        
        # Highlight Tesla numbers in the energy domain
        tesla_indices = [i for i, v in enumerate(energy_values) if v in TESLA_NUMBERS]
        tesla_times = [relative_times[i] for i in tesla_indices]
        tesla_values = [energy_values[i] for i in tesla_indices]
        
        if tesla_times:
            axes[0].scatter(tesla_times, tesla_values, c='red', s=50, alpha=0.6, label='Tesla Numbers')
        
        # Plot detected patterns in energy domain
        recent_energy = list(self.data_buffer["energy"])
        energy_patterns = self._recognize_patterns(recent_energy, "energy")
        
        for i, pattern_data in enumerate(energy_patterns[:2]):  # Show top 2 patterns
            pattern = pattern_data["pattern"]
            if len(pattern) < 2:
                continue
            
            # Plot the pattern at the end of the sequence
            pattern_length = len(pattern)
            pattern_times = relative_times[-pattern_length:]
            
            axes[0].plot(pattern_times, pattern, 'g--', linewidth=2, 
                       label=f'Pattern {i+1} ({pattern_data["match_score"]:.2f})')
        
        axes[0].set_title('Energy Domain')
        axes[0].set_ylabel('Digital Root')
        axes[0].set_ylim(0.5, 9.5)
        axes[0].grid(True, alpha=0.3)
        axes[0].legend(loc='upper right')
        
        # Plot harmonic values similarly
        axes[1].plot(relative_times, harmonic_values, 'g-', linewidth=2, label='Harmonic Values')
        
        # Highlight Tesla numbers
        tesla_indices = [i for i, v in enumerate(harmonic_values) if v in TESLA_NUMBERS]
        tesla_times = [relative_times[i] for i in tesla_indices]
        tesla_values = [harmonic_values[i] for i in tesla_indices]
        
        if tesla_times:
            axes[1].scatter(tesla_times, tesla_values, c='red', s=50, alpha=0.6, label='Tesla Numbers')
        
        # Plot detected patterns in harmonic domain
        recent_harmonic = list(self.data_buffer["harmonic"])
        harmonic_patterns = self._recognize_patterns(recent_harmonic, "harmonic")
        
        for i, pattern_data in enumerate(harmonic_patterns[:2]):
            pattern = pattern_data["pattern"]
            if len(pattern) < 2:
                continue
            
            pattern_length = len(pattern)
            pattern_times = relative_times[-pattern_length:]
            
            axes[1].plot(pattern_times, pattern, 'b--', linewidth=2, 
                       label=f'Pattern {i+1} ({pattern_data["match_score"]:.2f})')
        
        axes[1].set_title('Harmonic Domain')
        axes[1].set_ylabel('Digital Root')
        axes[1].set_ylim(0.5, 9.5)
        axes[1].grid(True, alpha=0.3)
        axes[1].legend(loc='upper right')
        
        # Plot integration values
        axes[2].plot(relative_times, integration_values, 'r-', linewidth=2, label='Integration Values')
        
        # Highlight Tesla numbers
        tesla_indices = [i for i, v in enumerate(integration_values) if v in TESLA_NUMBERS]
        tesla_times = [relative_times[i] for i in tesla_indices]
        tesla_values = [integration_values[i] for i in tesla_indices]
        
        if tesla_times:
            axes[2].scatter(tesla_times, tesla_values, c='purple', s=50, alpha=0.6, label='Tesla Numbers')
        
        # Plot detected patterns in integration domain
        recent_integration = list(self.data_buffer["integration"])
        integration_patterns = self._recognize_patterns(recent_integration, "integration")
        
        for i, pattern_data in enumerate(integration_patterns[:2]):
            pattern = pattern_data["pattern"]
            if len(pattern) < 2:
                continue
            
            pattern_length = len(pattern)
            pattern_times = relative_times[-pattern_length:]
            
            axes[2].plot(pattern_times, pattern, 'y--', linewidth=2, 
                       label=f'Pattern {i+1} ({pattern_data["match_score"]:.2f})')
        
        # Also plot predictions
        predictions = self.predict_next_values(steps=3)
        if "energy" in predictions and predictions["energy"]:
            # Create time points for predictions (extrapolated)
            if len(relative_times) > 1:
                time_step = relative_times[-1] - relative_times[-2]
            else:
                time_step = 1.0
            
            prediction_times = [relative_times[-1] + (i+1)*time_step for i in range(len(predictions["energy"]))]
            
            axes[0].plot(prediction_times, predictions["energy"], 'mo-', linewidth=2, label='Predictions')
            axes[1].plot(prediction_times, predictions["harmonic"], 'mo-', linewidth=2, label='Predictions')
            axes[2].plot(prediction_times, predictions["integration"], 'mo-', linewidth=2, label='Predictions')
        
        axes[2].set_title('Integration Domain')
        axes[2].set_ylabel('Digital Root')
        axes[2].set_ylim(0.5, 9.5)
        axes[2].set_xlabel('Time (seconds from start)')
        axes[2].grid(True, alpha=0.3)
        axes[2].legend(loc='upper right')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path)
        
        return fig
    
    def visualize_system_performance(self, save_path=None):
        """
        Visualize system performance metrics over time.
        
        Args:
            save_path: Path to save the visualization, or None to display
            
        Returns:
            Figure object
        """
        # Create the figure
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        # Plot processing latency
        latency_values = list(self.system_metrics["processing_latency"])
        if latency_values:
            times = list(range(len(latency_values)))
            axes[0, 0].plot(times, latency_values, 'b-')
            axes[0, 0].set_title('Processing Latency')
            axes[0, 0].set_xlabel('Processing Step')
            axes[0, 0].set_ylabel('Latency (seconds)')
            axes[0, 0].grid(True, alpha=0.3)
        else:
            axes[0, 0].text(0.5, 0.5, "No latency data available", 
                          ha='center', va='center', fontsize=12)
            axes[0, 0].set_axis_off()
        
        # Plot adaptation rate
        adaptation_values = list(self.system_metrics["adaptation_rate"])
        if adaptation_values:
            times = list(range(len(adaptation_values)))
            axes[0, 1].plot(times, adaptation_values, 'g-')
            axes[0, 1].set_title('System Adaptation Rate')
            axes[0, 1].set_xlabel('Feedback Event')
            axes[0, 1].set_ylabel('Adaptation Rate')
            axes[0, 1].set_ylim(0, 1)
            axes[0, 1].grid(True, alpha=0.3)
        else:
            axes[0, 1].text(0.5, 0.5, "No adaptation data available", 
                          ha='center', va='center', fontsize=12)
            axes[0, 1].set_axis_off()
        
        # Plot pattern recognition statistics
        pattern_counts = [
            len(self.pattern_memory["energy"]),
            len(self.pattern_memory["harmonic"]),
            len(self.pattern_memory["integration"]),
            len(self.pattern_memory["composite"])
        ]
        pattern_labels = ["Energy", "Harmonic", "Integration", "Composite"]
        
        axes[1, 0].bar(pattern_labels, pattern_counts, color=['blue', 'green', 'red', 'purple'])
        axes[1, 0].set_title('Pattern Memory Usage')
        axes[1, 0].set_ylabel('Number of Patterns')
        axes[1, 0].grid(True, alpha=0.3, axis='y')
        
        # Plot threshold values
        threshold_values = list(self.pattern_thresholds.values())
        threshold_labels = list(self.pattern_thresholds.keys())
        
        axes[1, 1].bar(threshold_labels, threshold_values, color=['blue', 'green', 'red', 'purple'])
        axes[1, 1].set_title('Pattern Recognition Thresholds')
        axes[1, 1].set_ylabel('Threshold Value')
        axes[1, 1].set_ylim(0, 1)
        axes[1, 1].grid(True, alpha=0.3, axis='y')
        
        # Add system health indicator
        health = self.system_metrics["system_health"]
        health_color = 'green' if health > 0.7 else 'yellow' if health > 0.4 else 'red'
        
        fig.text(0.5, 0.02, f'System Health: {health:.2f}', 
                ha='center', va='center', fontsize=14, 
                bbox=dict(facecolor=health_color, alpha=0.3))
        
        plt.tight_layout(rect=[0, 0.05, 1, 0.95])
        
        if save_path:
            plt.savefig(save_path)
        
        return fig
    
    def visualize_pattern_network(self, save_path=None):
        """
        Visualize pattern relationships as a network graph.
        
        Args:
            save_path: Path to save the visualization, or None to display
            
        Returns:
            Figure object
        """
        # Create a graph
        G = nx.DiGraph()
        
        # Add domain nodes
        G.add_node("Energy", size=2000, group=1)
        G.add_node("Harmonic", size=2000, group=2)
        G.add_node("Integration", size=2000, group=3)
        G.add_node("Composite", size=2000, group=4)
        
        # Add pattern nodes
        # We'll add top patterns from each domain
        pattern_nodes = {}
        pattern_confidence = {}
        
        # Add patterns from each domain
        for domain in ["energy", "harmonic", "integration", "composite"]:
            # Get top patterns by confidence
            top_indices = sorted(range(len(self.pattern_confidence[domain])), 
                              key=lambda i: self.pattern_confidence[domain][i],
                              reverse=True)[:5]  # Top 5 patterns
            
            for i in top_indices:
                if i < len(self.pattern_memory[domain]):
                    pattern = self.pattern_memory[domain][i]
                    confidence = self.pattern_confidence[domain][i]
                    
                    # Create a label for the pattern
                    if isinstance(pattern[0], tuple):
                        # Format composite pattern
                        label = f"{domain.capitalize()} Pattern {i+1}"
                    else:
                        # Format regular pattern
                        label = f"{domain.capitalize()} {pattern}"
                    
                    # Add node
                    G.add_node(label, size=1000 * confidence, group={"energy": 1, "harmonic": 2, 
                                                                "integration": 3, "composite": 4}[domain])
                    
                    # Connect to domain
                    G.add_edge(domain.capitalize(), label, weight=confidence * 10, relation="contains")
                    
                    # Store for later connections
                    pattern_nodes[(domain, i)] = label
                    pattern_confidence[(domain, i)] = confidence
        
        # Connect related patterns
        for (domain1, i), label1 in pattern_nodes.items():
            pattern1 = self.pattern_memory[domain1][i]
            
            for (domain2, j), label2 in pattern_nodes.items():
                if domain1 == domain2 and i == j:
                    continue  # Skip self
                
                pattern2 = self.pattern_memory[domain2][j]
                
                # Calculate similarity
                similarity = self._calculate_pattern_similarity(pattern1, pattern2)
                
                # Add edge if similar enough
                if similarity > 0.5:
                    # Weight proportional to similarity and confidence
                    conf1 = pattern_confidence[(domain1, i)]
                    conf2 = pattern_confidence[(domain2, j)]
                    weight = similarity * (conf1 + conf2) / 2 * 10
                    
                    G.add_edge(label1, label2, weight=weight, relation="similar")
        
        # Add Tesla nodes
        for tesla in TESLA_NUMBERS:
            tesla_label = f"Tesla {tesla}"
            G.add_node(tesla_label, size=1500, group=5)
            
            # Connect to patterns containing this Tesla number
            for (domain, i), label in pattern_nodes.items():
                pattern = self.pattern_memory[domain][i]
                
                # Count Tesla occurrences
                if isinstance(pattern[0], tuple):
                    # Composite pattern
                    tesla_count = sum(1 for (e, h, i) in pattern 
                                   if e == tesla or h == tesla or i == tesla)
                else:
                    # Regular pattern
                    tesla_count = sum(1 for v in pattern if v == tesla)
                
                if tesla_count > 0:
                    # Connect with weight proportional to Tesla count and confidence
                    tesla_ratio = tesla_count / len(pattern)
                    confidence = pattern_confidence[(domain, i)]
                    weight = tesla_ratio * confidence * 10
                    
                    G.add_edge(tesla_label, label, weight=weight, relation="resonates")
        
        # Create the figure
        plt.figure(figsize=(15, 12))
        
        # Position nodes using spring layout
        pos = nx.spring_layout(G, seed=42, k=0.3)
        
        # Draw nodes with different colors per group
        node_colors = [G.nodes[node].get('group', 0) for node in G.nodes()]
        node_sizes = [G.nodes[node].get('size', 500) for node in G.nodes()]
        
        nodes = nx.draw_networkx_nodes(
            G, pos,
            node_color=node_colors,
            node_size=node_sizes,
            alpha=0.8,
            cmap=plt.cm.viridis
        )
        
        # Draw edges with width proportional to weight
        # And different colors based on relationship type
        relation_colors = {
            "contains": "blue",
            "similar": "green",
            "resonates": "red"
        }
        
        for relation_type, color in relation_colors.items():
            # Get edges of this relationship type
            edges = [(u, v) for u, v, d in G.edges(data=True) if d.get('relation') == relation_type]
            
            if edges:
                # Get weights for these edges
                weights = [G[u][v]['weight'] for u, v in edges]
                
                if weights:
                    # Normalize weights for width
                    max_weight = max(weights)
                    if max_weight > 0:
                        edge_widths = [w / max_weight * 3 for w in weights]
                        
                        # Draw these edges
                        nx.draw_networkx_edges(
                            G, pos,
                            edgelist=edges,
                            width=edge_widths,
                            alpha=0.7,
                            edge_color=color,
                            arrows=True,
                            arrowstyle='-|>'
                        )
        
        # Draw labels with varying sizes
        # Adjust label positions
        label_pos = {node: (coords[0], coords[1] + 0.03) for node, coords in pos.items()}
        
        # Scale font sizes based on node sizes
        # but keep them in a reasonable range
        font_sizes = {}
        for node in G.nodes():
            size = G.nodes[node].get('size', 500)
            font_sizes[node] = max(8, min(16, size / 100))
        
        for node, font_size in font_sizes.items():
            nx.draw_networkx_labels(
                G, {node: label_pos[node]},
                labels={node: node},
                font_size=font_size,
                font_weight='bold'
            )
        
        # Add a legend for relationship types
        legend_elements = [
            plt.Line2D([0], [0], color='blue', lw=2, label='Contains'),
            plt.Line2D([0], [0], color='green', lw=2, label='Similar'),
            plt.Line2D([0], [0], color='red', lw=2, label='Resonates')
        ]
        
        plt.legend(handles=legend_elements, loc='upper right')
        plt.title("Pattern Recognition Network")
        plt.axis('off')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path)
        
        return plt.gcf()
    
    def _calculate_pattern_similarity(self, pattern1, pattern2):
        """
        Calculate similarity between two patterns.
        
        Args:
            pattern1: First pattern
            pattern2: Second pattern
            
        Returns:
            Similarity score (0.0-1.0)
        """
        # Handle different pattern types
        if isinstance(pattern1[0], tuple) != isinstance(pattern2[0], tuple):
            # Different types, low similarity
            return 0.1
        
        # If patterns are of different lengths, use the shorter one for comparison
        min_length = min(len(pattern1), len(pattern2))
        
        if isinstance(pattern1[0], tuple):
            # Composite patterns
            match_count = 0
            for i in range(min_length):
                p1 = pattern1[i]
                p2 = pattern2[i]
                
                # Count matches in each position of the tuple
                position_matches = sum(1 for j in range(len(p1)) if j < len(p2) and p1[j] == p2[j])
                match_count += position_matches / len(p1)
            
            similarity = match_count / min_length
        else:
            # Regular patterns
            exact_matches = sum(1 for i in range(min_length) if pattern1[i] == pattern2[i])
            
            # Check for Tesla matches (weighted more heavily)
            tesla_matches = sum(1 for i in range(min_length) 
                             if pattern1[i] in TESLA_NUMBERS and pattern2[i] in TESLA_NUMBERS)
            
            # Calculate trend similarity
            trend_match = 0
            for i in range(1, min_length):
                val_trend1 = pattern1[i] - pattern1[i-1]
                val_trend2 = pattern2[i] - pattern2[i-1]
                
                # Check if trends match in direction
                if (val_trend1 > 0 and val_trend2 > 0) or (val_trend1 < 0 and val_trend2 < 0) or (val_trend1 == 0 and val_trend2 == 0):
                    trend_match += 1
            
            # Combine scores
            exact_score = exact_matches / min_length
            tesla_score = tesla_matches / min_length
            trend_score = trend_match / (min_length - 1) if min_length > 1 else 0
            
            similarity = 0.6 * exact_score + 0.25 * tesla_score + 0.15 * trend_score
        
        return similarity

def run_real_time_simulation(duration=100, data_points=100):
    """
    Run a simulation of real-time data processing.
    
    Args:
        duration: Duration of simulation in seconds
        data_points: Number of data points to generate
        
    Returns:
        AdaptivePatternRecognitionSystem instance
    """
    print(f"Running real-time simulation for {duration} seconds with {data_points} data points")
    
    # Create the system
    system = AdaptivePatternRecognitionSystem()
    
    # Define some patterns to embed in the data
    energy_patterns = [
        [3, 6, 9, 3, 6],
        [1, 4, 7, 1, 4],
        [9, 8, 7, 6, 5, 4, 3, 2, 1]
    ]
    
    harmonic_patterns = [
        [6, 9, 6, 3, 6],
        [2, 4, 8, 7, 5],
        [1, 1, 2, 3, 5, 8, 4, 3]
    ]
    
    # Generate timestamps
    time_step = duration / data_points
    timestamps = [time_step * i for i in range(data_points)]
    
    # Process data points
    results = []
    
    for i in range(data_points):
        # Choose pattern or random value
        if random.random() < 0.8:  # 80% chance of using a pattern
            # Select pattern
            energy_pattern = random.choice(energy_patterns)
            harmonic_pattern = random.choice(harmonic_patterns)
            
            # Get value from pattern
            pattern_idx = i % len(energy_pattern)
            energy_value = energy_pattern[pattern_idx]
            
            pattern_idx = i % len(harmonic_pattern)
            harmonic_value = harmonic_pattern[pattern_idx]
        else:
            # Random values
            energy_value = random.randint(1, 9)
            harmonic_value = random.randint(1, 9)
        
        # Apply some noise
        if random.random() < 0.1:  # 10% chance of noise
            energy_value = random.randint(1, 9)
        if random.random() < 0.1:
            harmonic_value = random.randint(1, 9)
        
        # Process data point
        result = system.process_real_time_data(
            energy_value=energy_value,
            harmonic_value=harmonic_value,
            timestamp=timestamps[i]
        )
        
        results.append(result)
        
        # Provide feedback occasionally
        if i > 0 and i % 20 == 0:
            # Calculate accuracy for feedback
            energy_predictions = system.predict_next_values(steps=1)
            
            # Simple feedback based on prediction accuracy
            if "energy" in energy_predictions and energy_predictions["energy"]:
                # Check if prediction matches actual next value
                if i + 1 < data_points:
                    next_energy = energy_value
                    next_harmonic = harmonic_value
                    
                    pred_energy = energy_predictions["energy"][0]
                    pred_harmonic = energy_predictions["harmonic"][0]
                    
                    energy_accuracy = 1.0 if pred_energy == next_energy else 0.5
                    harmonic_accuracy = 1.0 if pred_harmonic == next_harmonic else 0.5
                    integration_accuracy = 0.7  # Default value
                    
                    system.provide_feedback({
                        "energy": energy_accuracy,
                        "harmonic": harmonic_accuracy,
                        "integration": integration_accuracy,
                        "composite": (energy_accuracy + harmonic_accuracy) / 2
                    })
    
    # Visualize the results
    print("Simulation complete")
    print("System Status:")
    status = system.get_system_status()
    
    print(f"Data buffer size: {status['data_buffer_size']}")
    print(f"Patterns stored: {status['patterns_stored']}")
    print(f"System health: {status['system_metrics']['system_health']:.2f}")
    
    # Generate visualizations
    system.visualize_real_time_data()
    system.visualize_system_performance()
    system.visualize_pattern_network()
    
    return system

def run_extended_simulation(data_points=500, batch_size=10):
    """
    Run an extended simulation with multiple data batches.
    
    Args:
        data_points: Total number of data points
        batch_size: Size of each data batch
        
    Returns:
        AdaptivePatternRecognitionSystem instance with simulation results
    """
    print(f"Running extended simulation with {data_points} data points in batches of {batch_size}")
    
    # Create the system
    system = AdaptivePatternRecognitionSystem()
    
    # Ensure we reserve enough data points for validation
    validation_points_per_batch = 3  # For validating predictions
    available_points = data_points - (batch_size * validation_points_per_batch)
    
    if available_points <= 0:
        print("Warning: Not enough data points. Reducing batch size.")
        batch_size = max(5, data_points // 10)
        available_points = data_points - (batch_size * validation_points_per_batch)
    
    # Reserve data for processing (minus validation points)
    processing_points = available_points
    batch_count = processing_points // batch_size
    
    print(f"Will run {batch_count} batches with {batch_size} points each, reserving points for validation")
    
    # Generate all the data upfront
    all_data = []
    for _ in range(data_points):
        energy_val = random.randint(1, 9)
        harmonic_val = random.randint(1, 9)
        all_data.append((energy_val, harmonic_val))
    
    # Add some patterns to the data
    patterns = [
        # Tesla patterns
        [(3, 6), (6, 3), (9, 9), (3, 6)],
        [(3, 3), (6, 6), (9, 9), (3, 6), (6, 9)],
    ]
    
    # Insert patterns at random positions
    for _ in range(batch_count):
        if random.random() < 0.7:  # 70% chance to insert a pattern
            pattern = random.choice(patterns)
            insert_pos = random.randint(0, len(all_data) - len(pattern))
            for i, (e, h) in enumerate(pattern):
                all_data[insert_pos + i] = (e, h)
    
    # Process data in batches
    data_index = 0
    
    for batch in range(batch_count):
        print(f"Processing batch {batch+1}/{batch_count}")
        
        # Process this batch
        for _ in range(batch_size):
            if data_index < len(all_data):
                energy_value, harmonic_value = all_data[data_index]
                system.process_real_time_data(energy_value, harmonic_value)
                data_index += 1
        
        # Make predictions
        predictions = system.predict_next_values(steps=3)
        
        # Generate feedback based on predictions
        next_values = []
        for i in range(3):
            if data_index + i < len(all_data):
                next_values.append(all_data[data_index + i])
        
        # Advance the data index
        data_index += len(next_values)
        
        # Handle case where we don't have enough data for validation
        if not next_values:
            print("Not enough data for validation in this batch. Skipping feedback.")
            continue
            
        # Calculate accuracy
        energy_accuracy = 0.0
        harmonic_accuracy = 0.0
        
        if "energy" in predictions and predictions["energy"] and next_values:
            energy_accuracy = sum(1 for i, (e, _) in enumerate(next_values) 
                               if i < len(predictions["energy"]) and predictions["energy"][i] == digital_root(e))
            energy_accuracy /= min(len(next_values), len(predictions["energy"]))
            
            harmonic_accuracy = sum(1 for i, (_, h) in enumerate(next_values) 
                                 if i < len(predictions["harmonic"]) and predictions["harmonic"][i] == digital_root(h))
            harmonic_accuracy /= min(len(next_values), len(predictions["harmonic"]))
        
        # Provide feedback
        system.provide_feedback({
            "energy": energy_accuracy,
            "harmonic": harmonic_accuracy,
            "integration": (energy_accuracy + harmonic_accuracy) / 2,
            "composite": (energy_accuracy + harmonic_accuracy) / 2
        })
    
    # Create visualizations
    system.visualize_real_time_data()
    system.visualize_system_performance()
    system.visualize_pattern_network()
    
    return system

def create_simulation_data_generator(total_points):
    """
    Create a generator for simulation data.
    
    Args:
        total_points: Total number of data points to generate
        
    Returns:
        Generator that yields (energy_value, harmonic_value) tuples
    """
    # Define patterns
    patterns = [
        # Simple patterns
        [(3, 6), (6, 3), (9, 9), (3, 6)],
        [(1, 2), (2, 4), (3, 8), (5, 7), (8, 5)],
        
        # Tesla-heavy patterns
        [(3, 3), (6, 6), (9, 9), (3, 6), (6, 9)],
        
        # Complex patterns
        [(i, 10-i) for i in range(1, 10)],
        [(i, digital_root(i*i)) for i in range(1, 10)]
    ]
    
    points_generated = 0
    
    while points_generated < total_points:
        # Sometimes use a pattern, sometimes random
        if random.random() < 0.7:  # 70% chance of pattern
            pattern = random.choice(patterns)
            pattern_idx = points_generated % len(pattern)
            energy_val, harmonic_val = pattern[pattern_idx]
        else:
            # Random values
            energy_val = random.randint(1, 9)
            harmonic_val = random.randint(1, 9)
        
        # Add some noise
        if random.random() < 0.1:  # 10% chance of noise
            energy_val = random.randint(1, 9)
        if random.random() < 0.1:
            harmonic_val = random.randint(1, 9)
        
        yield energy_val, harmonic_val
        points_generated += 1

def integrate_with_main_application():
    """
    Demonstrate how to integrate the system with the main application.
    
    Returns:
        Documentation string with integration steps
    """
    integration_doc = """
    Integration with Main Application:
    
    1. Setup
       - Import the AdaptivePatternRecognitionSystem class:
         `from adaptive_pattern_recognition import AdaptivePatternRecognitionSystem`
       - Create an instance at application startup:
         `pattern_system = AdaptivePatternRecognitionSystem()`
    
    2. Process Data
       - Call process_real_time_data() with each new data point:
         `result = pattern_system.process_real_time_data(energy_value, harmonic_value)`
       - Handle the results in your application:
         ```
         if result["integration"]["digital_root"] in (3, 6, 9):
             # Handle Tesla number detection
         ```
    
    3. Get Predictions
       - Call predict_next_values() to get forecasts:
         `predictions = pattern_system.predict_next_values(steps=5)`
       - Use predictions in your application:
         ```
         for i, value in enumerate(predictions["energy"]):
             # Display or use prediction
         ```
    
    4. Provide Feedback
       - After validating predictions, provide feedback:
         ```
         system.provide_feedback({
             "energy": energy_accuracy,
             "harmonic": harmonic_accuracy,
             "integration": integration_accuracy,
             "composite": overall_accuracy
         })
         ```
    
    5. Visualization
       - Call visualization methods for monitoring:
         `system.visualize_real_time_data()`
         `system.visualize_system_performance()`
         `system.visualize_pattern_network()`
    
    For production use:
    1. Use a separate thread for pattern processing to avoid blocking the main application
    2. Implement a buffering mechanism for real-time data
    3. Set up periodic system status checks and monitoring
    4. Create a feedback loop from user actions or system performance
    """
    
    return integration_doc

if __name__ == "__main__":
    # Run simulation to test the system
    system = run_real_time_simulation(duration=100, data_points=200)
    
    # Print integration documentation
    print(integrate_with_main_application())