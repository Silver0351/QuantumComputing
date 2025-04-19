"""
Triple String Multiplexing System - Phase 3

This module implements the third phase of our harmonic pattern recognition system:
1. Implement a triple string architecture with energy, harmonic, and integration strings
2. Create a multiplexing system that can interweave the three strings
3. Develop a temporal arbitration mechanism to resolve conflicts between domains

The system builds on our Phase 2 bridge patterns to provide higher-level
pattern recognition and prediction across all three domains.
"""

import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict
import pandas as pd
import math
import random
from scipy.signal import find_peaks
import networkx as nx

# Import our Phase 2 implementation
from harmonic_integration import HarmonicLoggingSystem, visualize_parallel_logs

# Define Tesla numbers
TESLA_NUMBERS = [3, 6, 9]

class TripleStringMultiplexer:
    """
    Triple String Multiplexing System that maintains three parallel domains:
    1. Energy string - representing energy oscillation patterns
    2. Harmonic string - representing musical harmonic patterns
    3. Integration string - resolving conflicts and maintaining coherence
    
    The multiplexer can interweave these strings and resolve conflicts
    using temporal arbitration mechanisms.
    """
    
    def __init__(self):
        """Initialize the Triple String Multiplexer"""
        # Initialize base harmonic system from Phase 2
        self.harmonic_system = HarmonicLoggingSystem()
        
        # Initialize the three string logs
        self.energy_string = {
            "time_steps": [],
            "values": [],
            "digital_roots": [],
            "is_tesla": [],
            "segments": [],
            "patterns": []
        }
        
        self.harmonic_string = {
            "time_steps": [],
            "values": [],
            "digital_roots": [],
            "is_tesla": [],
            "segments": [],
            "patterns": []
        }
        
        self.integration_string = {
            "time_steps": [],
            "values": [],
            "digital_roots": [],
            "is_tesla": [],
            "segments": [],
            "patterns": [],
            "arbitration_sources": []  # Tracks which domain influenced each value
        }
        
        # Temporal relationships between strings
        self.temporal_relationships = {
            "alignments": [],            # Time steps where all three strings align
            "energy_harmonic_bridges": [],  # Connections between energy and harmonic strings
            "energy_influence": [],      # How energy affects integration string
            "harmonic_influence": []     # How harmonic affects integration string
        }
        
        # Performance metrics
        self.metrics = {
            "coherence": [],             # Overall system coherence over time
            "resolution_rate": [],       # Rate of successful conflict resolution
            "tesla_alignment": [],       # Alignment with Tesla numbers
            "prediction_accuracy": []    # Accuracy of triple domain predictions
        }
    
    def generate_triple_strings(self, length=100, complexity=0.3):
        """
        Generate the three strings with appropriate relationships
        
        Args:
            length: Length of the strings to generate
            complexity: Complexity factor (0-1) affecting string relationships
            
        Returns:
            Dictionary containing the three strings
        """
        # First, generate the energy and harmonic strings using the Phase 2 system
        self.harmonic_system.generate_parallel_logs(
            num_segments=int(length/20),
            segment_length=20
        )
        
        # Extract energy and harmonic logs
        energy_log = self.harmonic_system.energy_log
        harmonic_log = self.harmonic_system.harmonic_log
        
        # Transfer to energy and harmonic strings
        self.energy_string["time_steps"] = energy_log["time_steps"][:length]
        self.energy_string["values"] = energy_log["energy_values"][:length]
        self.energy_string["digital_roots"] = energy_log["digital_roots"][:length]
        self.energy_string["is_tesla"] = energy_log["is_tesla"][:length]
        self.energy_string["patterns"] = energy_log["patterns"][:length] if "patterns" in energy_log else []
        
        self.harmonic_string["time_steps"] = harmonic_log["time_steps"][:length]
        self.harmonic_string["values"] = harmonic_log["frequencies"][:length]
        self.harmonic_string["digital_roots"] = harmonic_log["digital_roots"][:length]
        self.harmonic_string["is_tesla"] = harmonic_log["is_tesla"][:length]
        self.harmonic_string["patterns"] = harmonic_log["patterns"][:length] if "patterns" in harmonic_log else []
        
        # Generate the integration string based on both energy and harmonic
        self._generate_integration_string(complexity)
        
        # Build pattern dictionaries
        self.harmonic_system.build_pattern_dictionaries(min_frequency=2)
        
        # Discover bridges between domains
        self.harmonic_system.discover_bridge_patterns()
        
        # Analyze temporal relationships
        self._analyze_temporal_relationships()
        
        return {
            "energy_string": self.energy_string,
            "harmonic_string": self.harmonic_string,
            "integration_string": self.integration_string,
            "temporal_relationships": self.temporal_relationships
        }
    
    def _generate_integration_string(self, complexity):
        """
        Generate the integration string that mediates between energy and harmonic
        
        The integration string uses temporal arbitration to resolve conflicts
        between the energy and harmonic domains, favoring Tesla patterns.
        
        Args:
            complexity: Complexity factor (0-1) affecting string relationships
        """
        # Initialize integration string time steps
        self.integration_string["time_steps"] = self.energy_string["time_steps"].copy()
        length = len(self.integration_string["time_steps"])
        
        # Initialize values, digital roots, and is_tesla arrays
        values = []
        digital_roots = []
        is_tesla = []
        arbitration_sources = []
        
        # First pass: Basic arbitration between energy and harmonic
        for i in range(length):
            # Get energy and harmonic digital roots
            e_dr = self.energy_string["digital_roots"][i]
            h_dr = self.harmonic_string["digital_roots"][i]
            
            # Determine if either is a Tesla number
            e_tesla = e_dr in TESLA_NUMBERS
            h_tesla = h_dr in TESLA_NUMBERS
            
            # Arbitration rules:
            # 1. If both are Tesla, use the larger one
            # 2. If only one is Tesla, use that one
            # 3. If neither is Tesla, use a weighted blend
            
            if e_tesla and h_tesla:
                # Both are Tesla, use the larger one
                if e_dr >= h_dr:
                    dr = e_dr
                    source = "energy"
                else:
                    dr = h_dr
                    source = "harmonic"
            elif e_tesla:
                # Only energy is Tesla
                dr = e_dr
                source = "energy"
            elif h_tesla:
                # Only harmonic is Tesla
                dr = h_dr
                source = "harmonic"
            else:
                # Neither is Tesla, use weighted blend
                # Weight shifts based on position in sequence
                position_factor = i / length
                energy_weight = 0.5 + 0.3 * math.sin(position_factor * math.pi * 2)
                harmonic_weight = 1 - energy_weight
                
                # Also incorporate complexity factor
                if random.random() < complexity:
                    # Occasionally introduce resonance effects
                    if abs(e_dr - h_dr) <= 3:
                        # When values are close, create resonant amplification
                        dr = max(e_dr, h_dr) 
                        source = "resonance"
                    else:
                        # Values far apart may cause interference
                        dr = (e_dr * energy_weight + h_dr * harmonic_weight) / (energy_weight + harmonic_weight)
                        dr = round(dr)
                        source = "interference"
                else:
                    # Standard weighted blend
                    dr = (e_dr * energy_weight + h_dr * harmonic_weight) / (energy_weight + harmonic_weight)
                    dr = round(dr)
                    source = "blend"
            
            # Store the result
            digital_roots.append(dr)
            is_tesla.append(dr in TESLA_NUMBERS)
            arbitration_sources.append(source)
            
            # Generate corresponding value
            # For integration string, use a value that will produce this digital root
            value = dr
            while digital_root(value) != dr:
                value += 9  # Adding 9 preserves the digital root
            values.append(value)
        
        # Second pass: Temporal coherence adjustment
        # Ensure that the integration string has temporal coherence
        # by adjusting sequences to follow Tesla patterns where possible
        for i in range(3, length):
            # Look for potential Tesla sequences
            if (digital_roots[i-3] == 3 and 
                digital_roots[i-2] == 6 and 
                digital_roots[i-1] == 9):
                # Found a 3-6-9 sequence, try to continue Tesla pattern
                if digital_roots[i] != 3 and arbitration_sources[i] == "blend":
                    # Adjust to continue the cycle
                    digital_roots[i] = 3
                    is_tesla[i] = True
                    arbitration_sources[i] = "tesla_pattern"
                    
                    # Adjust value to match
                    value = 3
                    while digital_root(value) != 3:
                        value += 9
                    values[i] = value
        
        # Store the generated sequences
        self.integration_string["values"] = values
        self.integration_string["digital_roots"] = digital_roots
        self.integration_string["is_tesla"] = is_tesla
        self.integration_string["arbitration_sources"] = arbitration_sources
    
    def _analyze_temporal_relationships(self):
        """
        Analyze temporal relationships between the three strings
        """
        length = len(self.energy_string["time_steps"])
        
        # Initialize arrays
        alignments = []
        energy_harmonic_bridges = []
        energy_influence = []
        harmonic_influence = []
        
        # Calculate alignments where all three strings have the same digital root
        for i in range(length):
            if (self.energy_string["digital_roots"][i] == 
                self.harmonic_string["digital_roots"][i] == 
                self.integration_string["digital_roots"][i]):
                alignments.append(i)
        
        # Energy and harmonic bridges (matching values)
        for i in range(length):
            if (self.energy_string["digital_roots"][i] == 
                self.harmonic_string["digital_roots"][i]):
                energy_harmonic_bridges.append(i)
        
        # Calculate influence metrics
        for i in range(length):
            source = self.integration_string["arbitration_sources"][i]
            if source == "energy" or source == "resonance":
                energy_influence.append(i)
            elif source == "harmonic" or source == "resonance":
                harmonic_influence.append(i)
        
        # Store the results
        self.temporal_relationships["alignments"] = alignments
        self.temporal_relationships["energy_harmonic_bridges"] = energy_harmonic_bridges
        self.temporal_relationships["energy_influence"] = energy_influence
        self.temporal_relationships["harmonic_influence"] = harmonic_influence
    
    def evaluate_performance(self):
        """
        Evaluate the performance of the triple string system
        
        Returns:
            Dictionary of performance metrics
        """
        length = len(self.energy_string["time_steps"])
        
        # Calculate coherence (percentage of time steps with at least two matching strings)
        coherence_count = 0
        if length > 0:  # Ensure we have data to analyze
            for i in range(length):
                matching_count = 0
                if self.energy_string["digital_roots"][i] == self.harmonic_string["digital_roots"][i]:
                    matching_count += 1
                if self.energy_string["digital_roots"][i] == self.integration_string["digital_roots"][i]:
                    matching_count += 1
                if self.harmonic_string["digital_roots"][i] == self.integration_string["digital_roots"][i]:
                    matching_count += 1
                
                if matching_count >= 1:  # At least two strings match
                    coherence_count += 1
            
            coherence = coherence_count / length
        else:
            coherence = 0.0  # Default value when no data is available
        
        # Calculate resolution rate (percentage of successful conflict resolutions)
        conflict_count = 0
        resolution_count = 0
        
        if length > 0:  # Only process if we have data
            for i in range(length):
                if self.energy_string["digital_roots"][i] != self.harmonic_string["digital_roots"][i]:
                    conflict_count += 1
                    
                    # Resolution is successful if integration string aligns with a Tesla number
                    if self.integration_string["is_tesla"][i]:
                        resolution_count += 1
        
        # If there are no conflicts, we consider that perfect resolution (1.0 rate)
        # If there are conflicts but no resolutions, we have a 0.0 rate
        if conflict_count == 0:
            resolution_rate = 1.0
        else:
            resolution_rate = resolution_count / conflict_count
        
        # Calculate Tesla alignment (percentage of integration string values that are Tesla numbers)
        if length > 0 and self.integration_string.get("is_tesla"):
            tesla_count = sum(1 for is_tesla in self.integration_string["is_tesla"] if is_tesla)
            tesla_alignment = tesla_count / length
        else:
            tesla_alignment = 0.0
        
        # Store metrics
        self.metrics["coherence"] = coherence
        self.metrics["resolution_rate"] = resolution_rate
        self.metrics["tesla_alignment"] = tesla_alignment
        
        return {
            "coherence": coherence,
            "resolution_rate": resolution_rate,
            "tesla_alignment": tesla_alignment
        }
    
    def predict_triple_domain(self, window_size=10, steps=5):
        """
        Predict future values in all three domains
        
        This method uses all three strings to make predictions that leverage
        the integration string's ability to resolve conflicts.
        
        Args:
            window_size: Size of the window to use for prediction
            steps: Number of steps to predict
            
        Returns:
            Dictionary with predictions for all three domains
        """
        # Get the last window_size values from each string
        energy_window = tuple(self.energy_string["digital_roots"][-window_size:])
        harmonic_window = tuple(self.harmonic_string["digital_roots"][-window_size:])
        integration_window = tuple(self.integration_string["digital_roots"][-window_size:])
        
        # Get dual domain predictions from Phase 2 system
        dual_predictions = self.harmonic_system.predict_dual_domain(
            energy_window, 
            harmonic_window, 
            steps
        )
        
        # Predict integration string values directly
        integration_predictions = []
        
        for step in range(steps):
            # Construct all possible next values
            possible_next = []
            
            # Consider energy prediction
            if dual_predictions["energy"]["refined"][step] is not None:
                possible_next.append({
                    "value": dual_predictions["energy"]["refined"][step],
                    "source": "energy",
                    "weight": 1.0 if dual_predictions["energy"]["refined"][step] in TESLA_NUMBERS else 0.5
                })
            
            # Consider harmonic prediction
            if dual_predictions["harmonic"]["refined"][step] is not None:
                possible_next.append({
                    "value": dual_predictions["harmonic"]["refined"][step],
                    "source": "harmonic",
                    "weight": 1.0 if dual_predictions["harmonic"]["refined"][step] in TESLA_NUMBERS else 0.5
                })
            
            # Add a pattern-based prediction for the integration string
            # based on its own past values
            integration_pattern = None
            
            for length in range(min(5, window_size), 2, -1):
                # Look for a repeating pattern of this length
                pattern = integration_window[-length:]
                
                # Check if this pattern appears earlier in the string
                full_string = self.integration_string["digital_roots"]
                for i in range(len(full_string) - 2*length + 1):
                    if tuple(full_string[i:i+length]) == pattern:
                        # Found a match, use the next value after this pattern as prediction
                        if i + length < len(full_string):
                            integration_pattern = full_string[i+length]
                            break
                
                if integration_pattern is not None:
                    break
            
            if integration_pattern is not None:
                possible_next.append({
                    "value": integration_pattern,
                    "source": "integration",
                    "weight": 0.8 if integration_pattern in TESLA_NUMBERS else 0.4
                })
            
            # Select the best prediction
            if possible_next:
                # Sort by weight (higher weight is better)
                possible_next.sort(key=lambda x: x["weight"], reverse=True)
                
                # Check for Tesla number tie
                tesla_options = [opt for opt in possible_next if opt["value"] in TESLA_NUMBERS]
                
                if len(tesla_options) > 1:
                    # Multiple Tesla options, prefer 9 > 6 > 3
                    tesla_options.sort(key=lambda x: x["value"], reverse=True)
                    best_prediction = tesla_options[0]["value"]
                elif tesla_options:
                    # Single Tesla option
                    best_prediction = tesla_options[0]["value"]
                else:
                    # No Tesla options, use highest weight
                    best_prediction = possible_next[0]["value"]
                
                integration_predictions.append(best_prediction)
            else:
                # Fallback: use energy prediction
                integration_predictions.append(dual_predictions["energy"]["refined"][step])
        
        # Return combined predictions
        return {
            "energy": dual_predictions["energy"]["refined"],
            "harmonic": dual_predictions["harmonic"]["refined"],
            "integration": integration_predictions
        }
    
    def analyze_multiplexing_performance(self, window_sizes=[5, 10, 15], prediction_steps=3):
        """
        Analyze the performance of the multiplexing prediction system
        
        Args:
            window_sizes: List of window sizes to test
            prediction_steps: Number of steps to predict
            
        Returns:
            Dictionary of prediction performance metrics
        """
        # We'll test prediction accuracy by hiding the last portion of the data
        test_length = max(window_sizes) + prediction_steps
        
        # Ensure we have enough data
        if len(self.energy_string["digital_roots"]) <= test_length:
            # If we don't have enough data, adjust the test length to what we have
            test_length = max(1, len(self.energy_string["digital_roots"]) - prediction_steps - 1)
            
            # If we still don't have enough data, return an error
            if test_length <= 0:
                return {"error": "Not enough data for multiplexing performance analysis"}
        
        # Prepare to record accuracy for each window size
        accuracy_metrics = {}
        
        # For each window size
        for window_size in window_sizes:
            # Get the test data (excluding the last test_length values)
            test_energy = self.energy_string["digital_roots"][:-test_length]
            test_harmonic = self.harmonic_string["digital_roots"][:-test_length]
            test_integration = self.integration_string["digital_roots"][:-test_length]
            
            # Create a temporary copy of the multiplexer with only test data
            test_multiplexer = TripleStringMultiplexer()
            test_multiplexer.energy_string["digital_roots"] = test_energy
            test_multiplexer.harmonic_string["digital_roots"] = test_harmonic
            test_multiplexer.integration_string["digital_roots"] = test_integration
            
            # Get actual values we're trying to predict
            actual_energy = self.energy_string["digital_roots"][-prediction_steps:]
            actual_harmonic = self.harmonic_string["digital_roots"][-prediction_steps:]
            actual_integration = self.integration_string["digital_roots"][-prediction_steps:]
            
            # Make predictions
            predictions = test_multiplexer.predict_triple_domain(
                window_size=window_size,
                steps=prediction_steps
            )
            
            # Calculate accuracy metrics
            energy_correct = sum(1 for i in range(min(len(actual_energy), prediction_steps)) 
                               if predictions["energy"][i] == actual_energy[i])
            harmonic_correct = sum(1 for i in range(min(len(actual_harmonic), prediction_steps)) 
                                 if predictions["harmonic"][i] == actual_harmonic[i])
            integration_correct = sum(1 for i in range(min(len(actual_integration), prediction_steps)) 
                                    if predictions["integration"][i] == actual_integration[i])
            
            # Calculate accuracy percentages
            total_predictions = min(len(actual_energy), prediction_steps)
            if total_predictions > 0:
                energy_accuracy = energy_correct / total_predictions
                harmonic_accuracy = harmonic_correct / total_predictions
                integration_accuracy = integration_correct / total_predictions
                average_accuracy = (energy_accuracy + harmonic_accuracy + integration_accuracy) / 3
            else:
                energy_accuracy = harmonic_accuracy = integration_accuracy = average_accuracy = 0
            
            # Store results
            accuracy_metrics[window_size] = {
                "energy_accuracy": energy_accuracy,
                "harmonic_accuracy": harmonic_accuracy,
                "integration_accuracy": integration_accuracy,
                "average_accuracy": average_accuracy
            }
        
        # Determine best window size
        best_window_size = max(accuracy_metrics.keys(), 
                              key=lambda ws: accuracy_metrics[ws]["average_accuracy"])
        
        # Set prediction_accuracy metric
        self.metrics["prediction_accuracy"] = accuracy_metrics[best_window_size]["average_accuracy"]
        
        return {
            "window_size_results": accuracy_metrics,
            "best_window_size": best_window_size,
            "best_accuracy": accuracy_metrics[best_window_size]["average_accuracy"]
        }

def digital_root(n):
    """Calculate the digital root of a number"""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def visualize_triple_strings(multiplexer, title="Triple String Multiplexing"):
    """
    Visualize the three strings and their relationships
    
    Args:
        multiplexer: TripleStringMultiplexer instance
        title: Plot title
    """
    plt.figure(figsize=(15, 12))
    
    # Plot digital roots of all three strings
    plt.subplot(3, 1, 1)
    
    time_steps = multiplexer.energy_string["time_steps"]
    energy_dr = multiplexer.energy_string["digital_roots"]
    harmonic_dr = multiplexer.harmonic_string["digital_roots"]
    integration_dr = multiplexer.integration_string["digital_roots"]
    
    plt.plot(time_steps, energy_dr, 'b-', label='Energy String')
    plt.plot(time_steps, harmonic_dr, 'g-', label='Harmonic String')
    plt.plot(time_steps, integration_dr, 'r-', label='Integration String')
    
    # Highlight Tesla values in the integration string if is_tesla is available
    if "is_tesla" in multiplexer.integration_string:
        tesla_indices = [i for i, is_tesla in enumerate(multiplexer.integration_string["is_tesla"]) if is_tesla]
        if tesla_indices:  # Only plot if we have any Tesla values
            tesla_times = [time_steps[i] for i in tesla_indices]
            tesla_values = [integration_dr[i] for i in tesla_indices]
            plt.plot(tesla_times, tesla_values, 'ro', markersize=8, alpha=0.5, label='Tesla Numbers')
    
    # Highlight complete alignments if available
    if hasattr(multiplexer, 'temporal_relationships') and 'alignments' in multiplexer.temporal_relationships:
        alignment_indices = multiplexer.temporal_relationships["alignments"]
        if alignment_indices:  # Only plot if we have any alignments
            alignment_times = [time_steps[i] for i in alignment_indices]
            alignment_values = [integration_dr[i] for i in alignment_indices]
            plt.plot(alignment_times, alignment_values, 'ko', markersize=10, label='Complete Alignments')
    
    plt.title(f"{title} - Digital Roots")
    plt.xlabel('Time Step')
    plt.ylabel('Digital Root')
    plt.yticks(range(1, 10))
    plt.legend()
    plt.grid(True)
    
    # Plot arbitration sources for the integration string
    plt.subplot(3, 1, 2)
    
    # Convert arbitration sources to numeric values for plotting
    source_map = {
        "energy": 1,
        "harmonic": 2,
        "blend": 3,
        "resonance": 4,
        "interference": 5,
        "tesla_pattern": 6
    }
    
    source_values = [source_map[source] for source in multiplexer.integration_string["arbitration_sources"]]
    
    # Use a colormap to differentiate sources
    scatter = plt.scatter(
        time_steps, 
        [1] * len(time_steps),  # All at same y-level for visibility
        c=source_values, 
        cmap='viridis', 
        s=50,
        alpha=0.7
    )
    
    # Add colorbar with source labels
    cbar = plt.colorbar(scatter)
    cbar.set_ticks([1, 2, 3, 4, 5, 6])
    cbar.set_ticklabels(['Energy', 'Harmonic', 'Blend', 'Resonance', 'Interference', 'Tesla Pattern'])
    
    plt.title(f"{title} - Integration String Arbitration Sources")
    plt.xlabel('Time Step')
    plt.yticks([])  # Hide y-axis
    plt.grid(False)
    
    # Plot performance metrics
    plt.subplot(3, 1, 3)
    
    # Calculate metrics for each window of the data
    window_size = 20
    coherence_values = []
    resolution_values = []
    tesla_values = []
    
    for i in range(window_size, len(time_steps), window_size//2):
        # Create a temporary multiplexer with just this window
        temp_multiplexer = TripleStringMultiplexer()
        
        # Copy just the required data for metrics calculation
        end_idx = min(i, len(time_steps))
        start_idx = max(0, end_idx - window_size)
        
        temp_multiplexer.energy_string["digital_roots"] = multiplexer.energy_string["digital_roots"][start_idx:end_idx]
        temp_multiplexer.harmonic_string["digital_roots"] = multiplexer.harmonic_string["digital_roots"][start_idx:end_idx]
        temp_multiplexer.integration_string["digital_roots"] = multiplexer.integration_string["digital_roots"][start_idx:end_idx]
        temp_multiplexer.integration_string["is_tesla"] = multiplexer.integration_string["is_tesla"][start_idx:end_idx]
        temp_multiplexer.integration_string["arbitration_sources"] = multiplexer.integration_string["arbitration_sources"][start_idx:end_idx]
        
        # Evaluate metrics
        metrics = temp_multiplexer.evaluate_performance()
        
        # Store results
        coherence_values.append(metrics["coherence"])
        resolution_values.append(metrics["resolution_rate"])
        tesla_values.append(metrics["tesla_alignment"])
    
    # Generate x values for metrics (midpoint of each window)
    metric_x = [time_steps[min(i, len(time_steps)-1)] for i in range(window_size//2, len(time_steps), window_size//2)]
    
    # Ensure all arrays are the same length
    min_len = min(len(metric_x), len(coherence_values), len(resolution_values), len(tesla_values))
    metric_x = metric_x[:min_len]
    coherence_values = coherence_values[:min_len]
    resolution_values = resolution_values[:min_len]
    tesla_values = tesla_values[:min_len]
    
    # Plot the metrics
    plt.plot(metric_x, coherence_values, 'b-', label='Coherence')
    plt.plot(metric_x, resolution_values, 'g-', label='Resolution Rate')
    plt.plot(metric_x, tesla_values, 'r-', label='Tesla Alignment')
    
    plt.title(f"{title} - Performance Metrics (Sliding Window)")
    plt.xlabel('Time Step')
    plt.ylabel('Metric Value')
    plt.ylim(0, 1)
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.show()

def visualize_string_network(multiplexer, title="Triple String Network"):
    """
    Visualize the relationship network between the three strings
    
    Args:
        multiplexer: TripleStringMultiplexer instance
        title: Plot title
    """
    # Create a directed graph
    G = nx.DiGraph()
    
    # Add the three main nodes (strings)
    G.add_node("Energy", size=1500, group=1)
    G.add_node("Harmonic", size=1500, group=2)
    G.add_node("Integration", size=1500, group=3)
    
    # Count the influence and relationships (safely)
    if hasattr(multiplexer, 'temporal_relationships'):
        energy_to_harmonic = len(multiplexer.temporal_relationships.get("energy_harmonic_bridges", []))
        energy_to_integration = len(multiplexer.temporal_relationships.get("energy_influence", []))
        harmonic_to_integration = len(multiplexer.temporal_relationships.get("harmonic_influence", []))
    else:
        # Default values if temporal_relationships isn't available
        energy_to_harmonic = 1
        energy_to_integration = 1
        harmonic_to_integration = 1
    
    # Add edges with weights proportional to influence
    G.add_edge("Energy", "Harmonic", weight=energy_to_harmonic, relation="bridge")
    G.add_edge("Energy", "Integration", weight=energy_to_integration, relation="influence")
    G.add_edge("Harmonic", "Integration", weight=harmonic_to_integration, relation="influence")
    
    # Calculate a reverse influence based on integration driving prediction
    # This is a conceptual relationship rather than directly measured
    integration_influence = (energy_to_integration + harmonic_to_integration) // 3
    G.add_edge("Integration", "Energy", weight=integration_influence, relation="feedback")
    G.add_edge("Integration", "Harmonic", weight=integration_influence, relation="feedback")
    
    # Add Tesla number nodes
    for tesla in TESLA_NUMBERS:
        G.add_node(f"Tesla {tesla}", size=1000, group=4)
    
    # Count Tesla occurrences
    energy_tesla_count = {
        3: 0, 6: 0, 9: 0
    }
    harmonic_tesla_count = {
        3: 0, 6: 0, 9: 0
    }
    integration_tesla_count = {
        3: 0, 6: 0, 9: 0
    }
    
    for dr in multiplexer.energy_string["digital_roots"]:
        if dr in TESLA_NUMBERS:
            energy_tesla_count[dr] += 1
    
    for dr in multiplexer.harmonic_string["digital_roots"]:
        if dr in TESLA_NUMBERS:
            harmonic_tesla_count[dr] += 1
    
    for dr in multiplexer.integration_string["digital_roots"]:
        if dr in TESLA_NUMBERS:
            integration_tesla_count[dr] += 1
    
    # Add edges from Tesla numbers to strings
    for tesla in TESLA_NUMBERS:
        G.add_edge(f"Tesla {tesla}", "Energy", weight=energy_tesla_count[tesla], relation="resonance")
        G.add_edge(f"Tesla {tesla}", "Harmonic", weight=harmonic_tesla_count[tesla], relation="resonance")
        G.add_edge(f"Tesla {tesla}", "Integration", weight=integration_tesla_count[tesla], relation="resonance")
    
    # Create the plot
    plt.figure(figsize=(12, 10))
    
    # Position nodes using spring layout
    pos = nx.spring_layout(G, seed=42)
    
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
        "bridge": "blue",
        "influence": "green",
        "resonance": "red",
        "feedback": "purple"
    }
    
    for relation_type, color in relation_colors.items():
        # Get edges of this relationship type
        edges = [(u, v) for u, v, d in G.edges(data=True) if d.get('relation') == relation_type]
        
        if edges:
            # Get weights for these edges
            weights = [G[u][v]['weight'] for u, v in edges]
            
            # Normalize weights for width
            if not weights:
                # No edges to draw, skip this relation type
                continue
                
            max_weight = max(weights)
            if max_weight <= 0:
                # Avoid division by zero
                edge_widths = [1.0 for _ in weights]
            else:
                edge_widths = [w / max_weight * 3 for w in weights]
            
            # Draw these edges
            nx.draw_networkx_edges(
                G, pos,
                edgelist=edges,
                width=edge_widths,
                alpha=0.7,
                edge_color=color,
                arrows=True,
                arrowsize=15,
                arrowstyle='-|>'
            )
    
    # Draw labels
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')
    
    # Add a legend for relationship types
    legend_elements = [
        plt.Line2D([0], [0], color='blue', lw=2, label='Bridge'),
        plt.Line2D([0], [0], color='green', lw=2, label='Influence'),
        plt.Line2D([0], [0], color='red', lw=2, label='Resonance'),
        plt.Line2D([0], [0], color='purple', lw=2, label='Feedback')
    ]
    
    plt.legend(handles=legend_elements, loc='upper right')
    plt.title(title)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def visualize_prediction_performance(multiplexer, window_sizes=[5, 10, 15], title="Triple Domain Prediction Performance"):
    """
    Visualize prediction performance across different window sizes
    
    Args:
        multiplexer: TripleStringMultiplexer instance
        window_sizes: List of window sizes to test
        title: Plot title
    """
    # Analyze prediction performance
    performance = multiplexer.analyze_multiplexing_performance(
        window_sizes=window_sizes,
        prediction_steps=3
    )
    
    if "error" in performance:
        print(f"Error: {performance['error']}")
        return
    
    # Extract data for plotting
    window_accuracies = performance["window_size_results"]
    
    energy_accuracy = [window_accuracies[ws]["energy_accuracy"] for ws in window_sizes]
    harmonic_accuracy = [window_accuracies[ws]["harmonic_accuracy"] for ws in window_sizes]
    integration_accuracy = [window_accuracies[ws]["integration_accuracy"] for ws in window_sizes]
    average_accuracy = [window_accuracies[ws]["average_accuracy"] for ws in window_sizes]
    
    # Create the plot
    plt.figure(figsize=(12, 8))
    
    # Plot accuracy per domain
    plt.plot(window_sizes, energy_accuracy, 'b-o', label='Energy Accuracy')
    plt.plot(window_sizes, harmonic_accuracy, 'g-o', label='Harmonic Accuracy')
    plt.plot(window_sizes, integration_accuracy, 'r-o', label='Integration Accuracy')
    plt.plot(window_sizes, average_accuracy, 'k-o', linewidth=2, label='Average Accuracy')
    
    # Highlight best window size
    best_ws = performance["best_window_size"]
    best_acc = performance["best_accuracy"]
    plt.axvline(x=best_ws, color='gray', linestyle='--', alpha=0.7)
    plt.scatter([best_ws], [best_acc], s=200, c='yellow', edgecolor='k', zorder=5,
              label=f'Best Window Size ({best_ws})')
    
    plt.title(title)
    plt.xlabel('Window Size')
    plt.ylabel('Prediction Accuracy')
    plt.xticks(window_sizes)
    plt.ylim(0, 1)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()

def run_phase3_simulation(complexity=0.3, string_length=100):
    """
    Run the Phase 3 simulation: Triple String Multiplexing
    
    Args:
        complexity: Complexity factor (0-1) affecting string relationships
        string_length: Length of strings to generate
        
    Returns:
        Multiplexer instance with simulation results
    """
    print("Starting Phase 3 Simulation: Triple String Multiplexing")
    print("-" * 70)
    
    # Create the multiplexer
    multiplexer = TripleStringMultiplexer()
    
    # Generate the three strings
    print(f"Generating triple strings (length={string_length}, complexity={complexity})...")
    strings = multiplexer.generate_triple_strings(length=string_length, complexity=complexity)
    
    print(f"Generated energy string with {len(strings['energy_string']['time_steps'])} time steps")
    print(f"Generated harmonic string with {len(strings['harmonic_string']['time_steps'])} time steps")
    print(f"Generated integration string with {len(strings['integration_string']['time_steps'])} time steps")
    print("-" * 70)
    
    # Evaluate performance
    print("Evaluating system performance...")
    metrics = multiplexer.evaluate_performance()
    
    print(f"Coherence: {metrics['coherence']:.2%}")
    print(f"Resolution Rate: {metrics['resolution_rate']:.2%}")
    print(f"Tesla Alignment: {metrics['tesla_alignment']:.2%}")
    print("-" * 70)
    
    # Analyze temporal relationships
    relationships = multiplexer.temporal_relationships
    
    print("Temporal Relationship Analysis:")
    print(f"Complete Alignments: {len(relationships['alignments'])} time steps")
    print(f"Energy-Harmonic Bridges: {len(relationships['energy_harmonic_bridges'])} time steps")
    print(f"Energy Influence on Integration: {len(relationships['energy_influence'])} time steps")
    print(f"Harmonic Influence on Integration: {len(relationships['harmonic_influence'])} time steps")
    print("-" * 70)
    
    # Test prediction capabilities
    print("Testing prediction capabilities...")
    predictions = multiplexer.predict_triple_domain(window_size=10, steps=5)
    
    print("Predictions for next 5 time steps:")
    print("Energy string:", predictions["energy"])
    print("Harmonic string:", predictions["harmonic"])
    print("Integration string:", predictions["integration"])
    print("-" * 70)
    
    # Analyze prediction performance
    print("Analyzing prediction performance across window sizes...")
    window_sizes = [5, 8, 10, 15]
    performance = multiplexer.analyze_multiplexing_performance(window_sizes=window_sizes)
    
    if "error" not in performance:
        print(f"Best window size: {performance['best_window_size']}")
        print(f"Best average accuracy: {performance['best_accuracy']:.2%}")
        
        print("\nAccuracy by domain (best window size):")
        best_ws = performance['best_window_size']
        ws_results = performance['window_size_results'][best_ws]
        
        print(f"Energy accuracy: {ws_results['energy_accuracy']:.2%}")
        print(f"Harmonic accuracy: {ws_results['harmonic_accuracy']:.2%}")
        print(f"Integration accuracy: {ws_results['integration_accuracy']:.2%}")
    else:
        print(f"Warning: {performance['error']}")
    
    print("-" * 70)
    
    # Visualize the results
    print("Visualizing results...")
    
    # Visualize the three strings
    visualize_triple_strings(multiplexer, title="Triple String Multiplexing")
    
    # Visualize the relationship network
    visualize_string_network(multiplexer, title="Triple String Network")
    
    # Visualize prediction performance
    visualize_prediction_performance(multiplexer, window_sizes=window_sizes)
    
    print("Simulation complete!")
    
    return multiplexer

if __name__ == "__main__":
    # Run the simulation
    multiplexer = run_phase3_simulation(complexity=0.3, string_length=100)