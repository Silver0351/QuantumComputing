"""
Harmonic Integration System - Phase 2

This module implements the second phase of our harmonic pattern recognition system:
1. Create a parallel harmonic logging system based on musical structures
2. Implement pattern recognition for harmonic progressions
3. Develop bridge patterns that connect energy states to harmonic states

The system integrates energy oscillation patterns with musical theory patterns,
allowing for seamless transitions between the two domains.
"""

import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict
import pandas as pd
import math
import random
from scipy.signal import find_peaks

# Import our Phase 1 implementations
from harmonic_pattern_simulation import EnergyOscillationSimulator, PatternRecognitionSystem
from harmonic_musical_test import MusicalPatternGenerator

# Define Tesla numbers
TESLA_NUMBERS = [3, 6, 9]

class HarmonicLoggingSystem:
    """
    Parallel logging system that tracks both energy and harmonic states
    
    This system maintains two parallel logs:
    1. Energy log - tracking energy oscillations based on Tesla patterns
    2. Harmonic log - tracking musical patterns and harmonic progressions
    
    The system also maintains bridges between the two domains, allowing for
    translation between energy states and harmonic states.
    """
    
    def __init__(self):
        """Initialize the harmonic logging system"""
        # Initialize energy and harmonic logs
        self.energy_log = {
            "time_steps": [],
            "energy_values": [],
            "digital_roots": [],
            "is_tesla": [],
            "pattern_segments": [],
            "patterns": []
        }
        
        self.harmonic_log = {
            "time_steps": [],
            "notes": [],
            "frequencies": [],
            "digital_roots": [],
            "is_tesla": [],
            "pattern_segments": [],
            "patterns": []
        }
        
        # Initialize bridge patterns
        self.energy_to_harmonic_bridges = {}
        self.harmonic_to_energy_bridges = {}
        
        # Initialize pattern recognition systems
        self.energy_pattern_system = PatternRecognitionSystem()
        self.harmonic_pattern_system = PatternRecognitionSystem()
        
        # Pattern dictionaries
        self.energy_pattern_dict = {}
        self.harmonic_pattern_dict = {}
        
        # Initialize simulators
        self.energy_simulator = EnergyOscillationSimulator(sequence_length=24, noise_level=0.05)
        self.harmonic_generator = MusicalPatternGenerator()
    
    def generate_parallel_logs(self, num_segments=5, segment_length=12):
        """
        Generate parallel energy and harmonic logs
        
        Args:
            num_segments: Number of pattern segments to generate
            segment_length: Length of each segment
            
        Returns:
            Tuple of energy_log and harmonic_log
        """
        # Generate energy log
        self.energy_log = self.energy_simulator.generate_oscillation_log(
            pattern_type="random", 
            num_segments=num_segments
        )
        
        # Generate harmonic log with matching structure
        self.harmonic_log = self.harmonic_generator.generate_mixed_pattern_sequence(
            num_segments=num_segments, 
            segment_length=segment_length
        )
        
        # Ensure both logs have the same length
        min_length = min(len(self.energy_log["time_steps"]), len(self.harmonic_log["time_steps"]))
        
        for key in self.energy_log:
            self.energy_log[key] = self.energy_log[key][:min_length]
        
        for key in self.harmonic_log:
            self.harmonic_log[key] = self.harmonic_log[key][:min_length]
        
        return self.energy_log, self.harmonic_log
    
    def build_pattern_dictionaries(self, min_frequency=2):
        """
        Build pattern dictionaries for both energy and harmonic logs
        
        Args:
            min_frequency: Minimum frequency to include a pattern
            
        Returns:
            Tuple of energy_pattern_dict and harmonic_pattern_dict
        """
        # Build energy pattern dictionary
        self.energy_pattern_dict = self.energy_pattern_system.build_pattern_dictionary(
            self.energy_log,
            min_frequency=min_frequency,
            use_digital_roots=True
        )
        
        # Build harmonic pattern dictionary
        self.harmonic_pattern_dict = self.harmonic_pattern_system.build_pattern_dictionary(
            self.harmonic_log,
            min_frequency=min_frequency,
            use_digital_roots=True
        )
        
        return self.energy_pattern_dict, self.harmonic_pattern_dict
    
    def discover_bridge_patterns(self):
        """
        Discover bridge patterns that connect energy states to harmonic states
        
        Bridge patterns are connections between specific energy patterns and harmonic patterns
        that occur in parallel. These connections allow for translation between domains.
        
        Returns:
            Dictionary of bridge patterns
        """
        # Extract digital root sequences from both logs
        energy_dr = self.energy_log["digital_roots"]
        harmonic_dr = self.harmonic_log["digital_roots"]
        
        # Initialize bridges
        energy_to_harmonic = defaultdict(list)
        harmonic_to_energy = defaultdict(list)
        
        # Scan for parallel patterns of various lengths
        min_pattern_length = 3
        max_pattern_length = 8
        
        for length in range(min_pattern_length, max_pattern_length + 1):
            for i in range(len(energy_dr) - length + 1):
                # Extract parallel patterns
                energy_pattern = tuple(energy_dr[i:i+length])
                harmonic_pattern = tuple(harmonic_dr[i:i+length])
                
                # Record the connection
                energy_to_harmonic[energy_pattern].append(harmonic_pattern)
                harmonic_to_energy[harmonic_pattern].append(energy_pattern)
        
        # Convert to frequency dictionaries
        energy_to_harmonic_freq = {}
        harmonic_to_energy_freq = {}
        
        for e_pattern, h_patterns in energy_to_harmonic.items():
            # Count pattern frequencies
            pattern_counts = {}
            for pattern in h_patterns:
                if pattern in pattern_counts:
                    pattern_counts[pattern] += 1
                else:
                    pattern_counts[pattern] = 1
            
            # Sort by frequency
            sorted_patterns = sorted(pattern_counts.items(), key=lambda x: x[1], reverse=True)
            
            # Store with frequencies
            energy_to_harmonic_freq[e_pattern] = [
                {"pattern": pattern, "frequency": freq}
                for pattern, freq in sorted_patterns
            ]
        
        for h_pattern, e_patterns in harmonic_to_energy.items():
            # Count pattern frequencies
            pattern_counts = {}
            for pattern in e_patterns:
                if pattern in pattern_counts:
                    pattern_counts[pattern] += 1
                else:
                    pattern_counts[pattern] = 1
            
            # Sort by frequency
            sorted_patterns = sorted(pattern_counts.items(), key=lambda x: x[1], reverse=True)
            
            # Store with frequencies
            harmonic_to_energy_freq[h_pattern] = [
                {"pattern": pattern, "frequency": freq}
                for pattern, freq in sorted_patterns
            ]
        
        # Save bridges
        self.energy_to_harmonic_bridges = energy_to_harmonic_freq
        self.harmonic_to_energy_bridges = harmonic_to_energy_freq
        
        return {
            "energy_to_harmonic": energy_to_harmonic_freq,
            "harmonic_to_energy": harmonic_to_energy_freq
        }
    
    def translate_sequence(self, sequence, source_domain="energy", target_domain="harmonic"):
        """
        Translate a sequence from one domain to another using bridge patterns
        
        Args:
            sequence: Sequence to translate
            source_domain: Domain of the input sequence ("energy" or "harmonic")
            target_domain: Domain to translate to ("harmonic" or "energy")
            
        Returns:
            Translated sequence
        """
        # Convert sequence to tuple for dictionary lookup
        if not isinstance(sequence, tuple):
            sequence = tuple(sequence)
        
        # Choose the appropriate bridge dictionary
        if source_domain == "energy" and target_domain == "harmonic":
            bridges = self.energy_to_harmonic_bridges
        elif source_domain == "harmonic" and target_domain == "energy":
            bridges = self.harmonic_to_energy_bridges
        else:
            raise ValueError(f"Invalid domains: {source_domain} -> {target_domain}")
        
        # Check for exact match in bridges
        if sequence in bridges and bridges[sequence]:
            # Return the most frequent match
            return bridges[sequence][0]["pattern"]
        
        # If no exact match, look for partial matches
        best_match = None
        best_score = 0
        
        for bridge_sequence in bridges:
            # Skip sequences that are too long
            if len(bridge_sequence) > len(sequence):
                continue
            
            # Try different alignments
            for i in range(len(sequence) - len(bridge_sequence) + 1):
                sub_sequence = sequence[i:i+len(bridge_sequence)]
                
                # Calculate match score
                match_count = sum(1 for a, b in zip(sub_sequence, bridge_sequence) if a == b)
                match_score = match_count / len(bridge_sequence)
                
                # Update best match if better
                if match_score > best_score:
                    best_score = match_score
                    best_match = bridge_sequence
        
        # If we found a good partial match, return its translation
        if best_match and best_score > 0.5 and bridges[best_match]:
            return bridges[best_match][0]["pattern"]
        
        # If no good match, return None
        return None
    
    def predict_dual_domain(self, energy_sequence, harmonic_sequence, steps=3):
        """
        Predict future states in both domains using pattern recognition and bridges
        
        Args:
            energy_sequence: Current energy sequence
            harmonic_sequence: Current harmonic sequence
            steps: Number of steps to predict
            
        Returns:
            Dictionary with predictions for both domains
        """
        # Convert sequences to tuples
        if not isinstance(energy_sequence, tuple):
            energy_sequence = tuple(energy_sequence)
        
        if not isinstance(harmonic_sequence, tuple):
            harmonic_sequence = tuple(harmonic_sequence)
        
        # Get predictions from each domain's pattern system
        energy_predictions = self.energy_pattern_system.predict_next_values(energy_sequence, steps)
        harmonic_predictions = self.harmonic_pattern_system.predict_next_values(harmonic_sequence, steps)
        
        # Translate energy predictions to harmonic domain
        energy_to_harmonic_predictions = []
        for step in range(steps):
            # Create a sequence including the prediction
            if step == 0:
                e_sequence = energy_sequence + (energy_predictions[step],)
            else:
                e_sequence = tuple(energy_predictions[:step+1])
            
            # Translate to harmonic domain
            translated = self.translate_sequence(e_sequence, "energy", "harmonic")
            
            # Use the last element if translation succeeded
            if translated and len(translated) > 0:
                energy_to_harmonic_predictions.append(translated[-1])
            else:
                energy_to_harmonic_predictions.append(None)
        
        # Translate harmonic predictions to energy domain
        harmonic_to_energy_predictions = []
        for step in range(steps):
            # Create a sequence including the prediction
            if step == 0:
                h_sequence = harmonic_sequence + (harmonic_predictions[step],)
            else:
                h_sequence = tuple(harmonic_predictions[:step+1])
            
            # Translate to energy domain
            translated = self.translate_sequence(h_sequence, "harmonic", "energy")
            
            # Use the last element if translation succeeded
            if translated and len(translated) > 0:
                harmonic_to_energy_predictions.append(translated[-1])
            else:
                harmonic_to_energy_predictions.append(None)
        
        # Use cross-domain information to improve predictions
        refined_energy_predictions = []
        refined_harmonic_predictions = []
        
        for step in range(steps):
            # For energy predictions, blend direct and translated predictions
            if energy_predictions[step] is not None and harmonic_to_energy_predictions[step] is not None:
                # Weighted average based on confidence
                e_direct = energy_predictions[step]
                e_translated = harmonic_to_energy_predictions[step]
                
                # Use Tesla alignment as a weighting factor
                e_direct_weight = 0.7 if e_direct in TESLA_NUMBERS else 0.5
                e_translated_weight = 0.3 if e_translated in TESLA_NUMBERS else 0.5
                
                # Normalize weights
                total_weight = e_direct_weight + e_translated_weight
                e_direct_weight /= total_weight
                e_translated_weight /= total_weight
                
                # Weighted average (ensure we have numeric values)
                e_direct_val = 0 if e_direct is None else e_direct
                e_translated_val = 0 if e_translated is None else e_translated
                refined_e = round(e_direct_val * e_direct_weight + e_translated_val * e_translated_weight)
                refined_energy_predictions.append(refined_e)
            else:
                # Use direct prediction if no translation available
                refined_energy_predictions.append(energy_predictions[step])
            
            # For harmonic predictions, blend direct and translated predictions
            if harmonic_predictions[step] is not None and energy_to_harmonic_predictions[step] is not None:
                # Weighted average based on confidence
                h_direct = harmonic_predictions[step]
                h_translated = energy_to_harmonic_predictions[step]
                
                # Use Tesla alignment as a weighting factor
                h_direct_weight = 0.7 if h_direct in TESLA_NUMBERS else 0.5
                h_translated_weight = 0.3 if h_translated in TESLA_NUMBERS else 0.5
                
                # Normalize weights
                total_weight = h_direct_weight + h_translated_weight
                h_direct_weight /= total_weight
                h_translated_weight /= total_weight
                
                # Weighted average (ensure we have numeric values)
                h_direct_val = 0 if h_direct is None else h_direct
                h_translated_val = 0 if h_translated is None else h_translated
                refined_h = round(h_direct_val * h_direct_weight + h_translated_val * h_translated_weight)
                refined_harmonic_predictions.append(refined_h)
            else:
                # Use direct prediction if no translation available
                refined_harmonic_predictions.append(harmonic_predictions[step])
        
        return {
            "energy": {
                "direct": energy_predictions,
                "translated": harmonic_to_energy_predictions,
                "refined": refined_energy_predictions
            },
            "harmonic": {
                "direct": harmonic_predictions,
                "translated": energy_to_harmonic_predictions,
                "refined": refined_harmonic_predictions
            }
        }
    
    def evaluate_dual_domain_accuracy(self, window_size=10, prediction_steps=3):
        """
        Evaluate prediction accuracy across both domains
        
        Args:
            window_size: Size of the window to use for predictions
            prediction_steps: Number of steps to predict
            
        Returns:
            Dictionary with accuracy metrics
        """
        # Get digital roots from both logs
        energy_dr = self.energy_log["digital_roots"]
        harmonic_dr = self.harmonic_log["digital_roots"]
        
        # Initialize counters
        total_predictions = 0
        energy_direct_correct = 0
        energy_refined_correct = 0
        harmonic_direct_correct = 0
        harmonic_refined_correct = 0
        
        # Evaluate across the log
        for i in range(len(energy_dr) - window_size - prediction_steps + 1):
            # Get windows for both domains
            energy_window = tuple(energy_dr[i:i+window_size])
            harmonic_window = tuple(harmonic_dr[i:i+window_size])
            
            # Get actual future values
            actual_energy = energy_dr[i+window_size:i+window_size+prediction_steps]
            actual_harmonic = harmonic_dr[i+window_size:i+window_size+prediction_steps]
            
            # Make predictions
            predictions = self.predict_dual_domain(energy_window, harmonic_window, prediction_steps)
            
            # Evaluate predictions
            for step in range(prediction_steps):
                if step < len(actual_energy) and step < len(actual_harmonic):
                    total_predictions += 1
                    
                    # Energy direct
                    if predictions["energy"]["direct"][step] == actual_energy[step]:
                        energy_direct_correct += 1
                    
                    # Energy refined
                    if predictions["energy"]["refined"][step] == actual_energy[step]:
                        energy_refined_correct += 1
                    
                    # Harmonic direct
                    if predictions["harmonic"]["direct"][step] == actual_harmonic[step]:
                        harmonic_direct_correct += 1
                    
                    # Harmonic refined
                    if predictions["harmonic"]["refined"][step] == actual_harmonic[step]:
                        harmonic_refined_correct += 1
        
        # Calculate accuracy metrics
        if total_predictions > 0:
            energy_direct_accuracy = energy_direct_correct / total_predictions
            energy_refined_accuracy = energy_refined_correct / total_predictions
            harmonic_direct_accuracy = harmonic_direct_correct / total_predictions
            harmonic_refined_accuracy = harmonic_refined_correct / total_predictions
            
            # Calculate improvement
            energy_improvement = (energy_refined_accuracy - energy_direct_accuracy) / energy_direct_accuracy if energy_direct_accuracy > 0 else 0
            harmonic_improvement = (harmonic_refined_accuracy - harmonic_direct_accuracy) / harmonic_direct_accuracy if harmonic_direct_accuracy > 0 else 0
        else:
            energy_direct_accuracy = 0
            energy_refined_accuracy = 0
            harmonic_direct_accuracy = 0
            harmonic_refined_accuracy = 0
            energy_improvement = 0
            harmonic_improvement = 0
        
        return {
            "total_predictions": total_predictions,
            "energy": {
                "direct_accuracy": energy_direct_accuracy,
                "refined_accuracy": energy_refined_accuracy,
                "improvement": energy_improvement
            },
            "harmonic": {
                "direct_accuracy": harmonic_direct_accuracy,
                "refined_accuracy": harmonic_refined_accuracy,
                "improvement": harmonic_improvement
            }
        }

def visualize_parallel_logs(energy_log, harmonic_log, bridge_patterns=None, title="Parallel Logs"):
    """
    Visualize energy and harmonic logs side by side
    
    Args:
        energy_log: Energy oscillation log
        harmonic_log: Harmonic progression log
        bridge_patterns: Optional dictionary of bridge patterns
        title: Plot title
    """
    plt.figure(figsize=(15, 12))
    
    # Plot energy values
    plt.subplot(4, 1, 1)
    plt.plot(energy_log["time_steps"], energy_log["energy_values"], 'b-', label='Energy Values')
    
    # Color Tesla points differently
    energy_tesla_indices = [i for i, is_tesla in enumerate(energy_log["is_tesla"]) if is_tesla]
    energy_tesla_times = [energy_log["time_steps"][i] for i in energy_tesla_indices]
    energy_tesla_values = [energy_log["energy_values"][i] for i in energy_tesla_indices]
    plt.plot(energy_tesla_times, energy_tesla_values, 'ro', label='Tesla Values')
    
    plt.title(f"{title} - Energy Values")
    plt.xlabel('Time Step')
    plt.ylabel('Energy Value')
    plt.legend()
    plt.grid(True)
    
    # Plot harmonic frequencies
    plt.subplot(4, 1, 2)
    plt.plot(harmonic_log["time_steps"], harmonic_log["frequencies"], 'g-', label='Frequencies (Hz)')
    
    # Color Tesla points differently
    harmonic_tesla_indices = [i for i, is_tesla in enumerate(harmonic_log["is_tesla"]) if is_tesla]
    harmonic_tesla_times = [harmonic_log["time_steps"][i] for i in harmonic_tesla_indices]
    harmonic_tesla_freqs = [harmonic_log["frequencies"][i] for i in harmonic_tesla_indices]
    plt.plot(harmonic_tesla_times, harmonic_tesla_freqs, 'ro', label='Tesla Values')
    
    plt.title(f"{title} - Harmonic Frequencies")
    plt.xlabel('Time Step')
    plt.ylabel('Frequency (Hz)')
    plt.legend()
    plt.grid(True)
    
    # Plot digital roots from both domains
    plt.subplot(4, 1, 3)
    plt.plot(energy_log["time_steps"], energy_log["digital_roots"], 'b-', label='Energy DR')
    plt.plot(harmonic_log["time_steps"], harmonic_log["digital_roots"], 'g-', label='Harmonic DR')
    
    # Highlight matching points
    matching_indices = [i for i in range(len(energy_log["digital_roots"])) 
                       if energy_log["digital_roots"][i] == harmonic_log["digital_roots"][i]]
    matching_times = [energy_log["time_steps"][i] for i in matching_indices]
    matching_values = [energy_log["digital_roots"][i] for i in matching_indices]
    plt.plot(matching_times, matching_values, 'ro', label='Matching DR')
    
    plt.title(f"{title} - Digital Roots Comparison")
    plt.xlabel('Time Step')
    plt.ylabel('Digital Root')
    plt.yticks(range(1, 10))
    plt.legend()
    plt.grid(True)
    
    # Plot bridge information if provided
    if bridge_patterns:
        plt.subplot(4, 1, 4)
        
        # Count bridges by length
        bridge_lengths = {}
        for pattern in bridge_patterns["energy_to_harmonic"]:
            length = len(pattern)
            if length in bridge_lengths:
                bridge_lengths[length] += 1
            else:
                bridge_lengths[length] = 1
        
        # Plot bridge count by length
        lengths = sorted(bridge_lengths.keys())
        counts = [bridge_lengths[length] for length in lengths]
        
        plt.bar(lengths, counts, color='purple', alpha=0.7)
        plt.title(f"{title} - Bridge Patterns by Length")
        plt.xlabel('Pattern Length')
        plt.ylabel('Number of Bridges')
        plt.xticks(lengths)
        plt.grid(axis='y')
    
    plt.tight_layout()
    plt.show()

def visualize_bridge_network(bridge_patterns, max_patterns=20, title="Bridge Pattern Network"):
    """
    Visualize the network of bridge patterns
    
    Args:
        bridge_patterns: Dictionary of bridge patterns
        max_patterns: Maximum number of patterns to show
        title: Plot title
    """
    import networkx as nx
    
    # Create a graph
    G = nx.DiGraph()
    
    # Add nodes for energy and harmonic patterns
    energy_patterns = list(bridge_patterns["energy_to_harmonic"].keys())
    
    # Sort energy patterns by number of connections
    energy_patterns_sorted = sorted(
        energy_patterns,
        key=lambda p: sum(item["frequency"] for item in bridge_patterns["energy_to_harmonic"][p]),
        reverse=True
    )
    
    # Limit to max_patterns
    energy_patterns_display = energy_patterns_sorted[:max_patterns]
    
    # Add energy pattern nodes
    for i, pattern in enumerate(energy_patterns_display):
        G.add_node(f"E{i}", domain="energy", pattern=pattern)
    
    # Add harmonic pattern nodes and edges
    harmonic_nodes = {}
    harmonic_count = 0
    
    for i, e_pattern in enumerate(energy_patterns_display):
        e_node = f"E{i}"
        
        # Get connected harmonic patterns
        h_patterns = bridge_patterns["energy_to_harmonic"][e_pattern]
        
        for h_item in h_patterns[:3]:  # Limit to top 3 connections
            h_pattern = h_item["pattern"]
            frequency = h_item["frequency"]
            
            # Check if this harmonic pattern already has a node
            if h_pattern in harmonic_nodes:
                h_node = harmonic_nodes[h_pattern]
            else:
                h_node = f"H{harmonic_count}"
                harmonic_nodes[h_pattern] = h_node
                G.add_node(h_node, domain="harmonic", pattern=h_pattern)
                harmonic_count += 1
            
            # Add edge with weight based on frequency
            G.add_edge(e_node, h_node, weight=frequency)
    
    # Create the plot
    plt.figure(figsize=(15, 10))
    
    # Set positions using spring layout
    pos = nx.spring_layout(G)
    
    # Draw nodes
    energy_node_list = [node for node in G.nodes() if node.startswith("E")]
    harmonic_node_list = [node for node in G.nodes() if node.startswith("H")]
    
    nx.draw_networkx_nodes(G, pos, nodelist=energy_node_list, node_color='blue', node_size=300, alpha=0.8)
    nx.draw_networkx_nodes(G, pos, nodelist=harmonic_node_list, node_color='green', node_size=300, alpha=0.8)
    
    # Draw edges with width proportional to weight
    edge_weights = [G[u][v]['weight'] for u, v in G.edges()]
    normalized_weights = [w / max(edge_weights) * 3 for w in edge_weights]
    
    nx.draw_networkx_edges(G, pos, width=normalized_weights, alpha=0.5, edge_color='gray', arrows=True)
    
    # Draw labels with pattern values
    labels = {}
    for node in G.nodes():
        pattern = G.nodes[node]['pattern']
        if len(pattern) > 5:
            # Truncate long patterns
            pattern_str = str(pattern[:3]) + "..." + str(pattern[-2:])
        else:
            pattern_str = str(pattern)
        labels[node] = f"{node}:\n{pattern_str}"
    
    nx.draw_networkx_labels(G, pos, labels=labels, font_size=8)
    
    plt.title(title)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def visualize_dual_domain_predictions(predictions, actual_values, title="Dual Domain Predictions"):
    """
    Visualize predictions across both domains
    
    Args:
        predictions: Dictionary with predictions for both domains
        actual_values: Dictionary with actual values for both domains
        title: Plot title
    """
    plt.figure(figsize=(15, 10))
    
    # Plot energy predictions
    plt.subplot(2, 1, 1)
    
    time_steps = list(range(len(predictions["energy"]["direct"])))
    
    # Plot direct predictions
    plt.plot(time_steps, predictions["energy"]["direct"], 'b-', label='Direct Prediction')
    
    # Plot translated predictions
    plt.plot(time_steps, predictions["energy"]["translated"], 'g--', label='Translated from Harmonic')
    
    # Plot refined predictions
    plt.plot(time_steps, predictions["energy"]["refined"], 'r-', linewidth=2, label='Refined Prediction')
    
    # Plot actual values
    plt.plot(time_steps, actual_values["energy"], 'k.', markersize=10, label='Actual Value')
    
    plt.title(f"{title} - Energy Domain")
    plt.xlabel('Prediction Step')
    plt.ylabel('Digital Root')
    plt.yticks(range(1, 10))
    plt.legend()
    plt.grid(True)
    
    # Plot harmonic predictions
    plt.subplot(2, 1, 2)
    
    # Plot direct predictions
    plt.plot(time_steps, predictions["harmonic"]["direct"], 'g-', label='Direct Prediction')
    
    # Plot translated predictions
    plt.plot(time_steps, predictions["harmonic"]["translated"], 'b--', label='Translated from Energy')
    
    # Plot refined predictions
    plt.plot(time_steps, predictions["harmonic"]["refined"], 'r-', linewidth=2, label='Refined Prediction')
    
    # Plot actual values
    plt.plot(time_steps, actual_values["harmonic"], 'k.', markersize=10, label='Actual Value')
    
    plt.title(f"{title} - Harmonic Domain")
    plt.xlabel('Prediction Step')
    plt.ylabel('Digital Root')
    plt.yticks(range(1, 10))
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.show()

def run_phase2_simulation():
    """Run the complete Phase 2 simulation"""
    print("Starting Phase 2 Simulation: Harmonic String Integration")
    print("-" * 70)
    
    # Create the harmonic integration system
    print("Creating harmonic integration system...")
    integration_system = HarmonicLoggingSystem()
    
    # Generate parallel logs
    print("Generating parallel energy and harmonic logs...")
    energy_log, harmonic_log = integration_system.generate_parallel_logs(
        num_segments=5,
        segment_length=12
    )
    
    print(f"Generated logs with {len(energy_log['time_steps'])} time steps")
    print("-" * 70)
    
    # Build pattern dictionaries
    print("Building pattern dictionaries for both domains...")
    energy_patterns, harmonic_patterns = integration_system.build_pattern_dictionaries(
        min_frequency=2
    )
    
    print(f"Built energy pattern dictionary with {len(energy_patterns)} patterns")
    print(f"Built harmonic pattern dictionary with {len(harmonic_patterns)} patterns")
    print("-" * 70)
    
    # Discover bridge patterns
    print("Discovering bridge patterns between domains...")
    bridge_patterns = integration_system.discover_bridge_patterns()
    
    e_to_h_count = sum(1 for patterns in bridge_patterns["energy_to_harmonic"].values() if patterns)
    h_to_e_count = sum(1 for patterns in bridge_patterns["harmonic_to_energy"].values() if patterns)
    
    print(f"Discovered {e_to_h_count} energy->harmonic bridges")
    print(f"Discovered {h_to_e_count} harmonic->energy bridges")
    print("-" * 70)
    
    # Test translation
    print("Testing translation between domains...")
    
    # Choose a test sequence from the energy log
    test_start = 30
    test_length = 5
    
    energy_sequence = tuple(energy_log["digital_roots"][test_start:test_start+test_length])
    harmonic_sequence = tuple(harmonic_log["digital_roots"][test_start:test_start+test_length])
    
    print(f"Energy sequence: {energy_sequence}")
    print(f"Harmonic sequence: {harmonic_sequence}")
    
    # Translate from energy to harmonic
    translated_harmonic = integration_system.translate_sequence(
        energy_sequence, 
        source_domain="energy", 
        target_domain="harmonic"
    )
    
    print(f"Translated to harmonic: {translated_harmonic}")
    
    # Translate from harmonic to energy
    translated_energy = integration_system.translate_sequence(
        harmonic_sequence, 
        source_domain="harmonic", 
        target_domain="energy"
    )
    
    print(f"Translated to energy: {translated_energy}")
    print("-" * 70)
    
    # Test dual domain prediction
    print("Testing dual domain prediction...")
    
    prediction_steps = 5
    
    predictions = integration_system.predict_dual_domain(
        energy_sequence,
        harmonic_sequence,
        steps=prediction_steps
    )
    
    # Get actual values for comparison
    actual_energy = energy_log["digital_roots"][test_start+test_length:test_start+test_length+prediction_steps]
    actual_harmonic = harmonic_log["digital_roots"][test_start+test_length:test_start+test_length+prediction_steps]
    
    # Print energy predictions
    print("Energy domain predictions:")
    print(f"  Direct:     {predictions['energy']['direct']}")
    print(f"  Translated: {predictions['energy']['translated']}")
    print(f"  Refined:    {predictions['energy']['refined']}")
    print(f"  Actual:     {actual_energy}")
    
    # Print harmonic predictions
    print("Harmonic domain predictions:")
    print(f"  Direct:     {predictions['harmonic']['direct']}")
    print(f"  Translated: {predictions['harmonic']['translated']}")
    print(f"  Refined:    {predictions['harmonic']['refined']}")
    print(f"  Actual:     {actual_harmonic}")
    print("-" * 70)
    
    # Evaluate prediction accuracy
    print("Evaluating dual domain prediction accuracy...")
    
    accuracy_metrics = integration_system.evaluate_dual_domain_accuracy(
        window_size=8,
        prediction_steps=3
    )
    
    print(f"Total predictions: {accuracy_metrics['total_predictions']}")
    print("Energy domain accuracy:")
    print(f"  Direct:     {accuracy_metrics['energy']['direct_accuracy']:.2%}")
    print(f"  Refined:    {accuracy_metrics['energy']['refined_accuracy']:.2%}")
    print(f"  Improvement: {accuracy_metrics['energy']['improvement']:.2%}")
    
    print("Harmonic domain accuracy:")
    print(f"  Direct:     {accuracy_metrics['harmonic']['direct_accuracy']:.2%}")
    print(f"  Refined:    {accuracy_metrics['harmonic']['refined_accuracy']:.2%}")
    print(f"  Improvement: {accuracy_metrics['harmonic']['improvement']:.2%}")
    print("-" * 70)
    
    # Visualize results
    print("Visualizing results...")
    
    # Visualize parallel logs
    visualize_parallel_logs(
        energy_log, 
        harmonic_log, 
        bridge_patterns=bridge_patterns,
        title="Energy and Harmonic Parallel Logs"
    )
    
    # Visualize bridge network
    try:
        import networkx
        visualize_bridge_network(
            bridge_patterns,
            max_patterns=15,
            title="Bridge Pattern Network"
        )
    except ImportError:
        print("NetworkX not available, skipping bridge network visualization")
    
    # Visualize predictions
    visualize_dual_domain_predictions(
        predictions,
        {
            "energy": actual_energy,
            "harmonic": actual_harmonic
        },
        title="Dual Domain Predictions"
    )
    
    print("Simulation complete!")
    return integration_system, energy_log, harmonic_log, bridge_patterns, predictions

if __name__ == "__main__":
    # Run the simulation
    integration_system, energy_log, harmonic_log, bridge_patterns, predictions = run_phase2_simulation()