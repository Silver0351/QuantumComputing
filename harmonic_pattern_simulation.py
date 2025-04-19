"""
Harmonic Pattern Recognition Simulation - Phase 1

This script simulates the first phase of our harmonic pattern recognition system:
1. Generate sample energy oscillation log data
2. Implement pattern recognition for single string sequences
3. Build an initial pattern dictionary based on known energy states
4. Test pattern matching and prediction

This is a standalone simulation to validate our approach before implementation.
"""

import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict
import pandas as pd
import math
from scipy.signal import find_peaks
import random

# Define Tesla numbers for our system
TESLA_NUMBERS = [3, 6, 9]

class EnergyOscillationSimulator:
    """Simulates energy oscillation patterns based on Tesla number sequences"""
    
    def __init__(self, sequence_length=100, noise_level=0.05):
        """
        Initialize the simulator
        
        Args:
            sequence_length: Length of sequences to generate
            noise_level: Amount of noise to add to the sequences (0-1)
        """
        self.sequence_length = sequence_length
        self.noise_level = noise_level
        self.base_patterns = self._create_base_patterns()
        
    def _create_base_patterns(self):
        """Create base patterns for energy oscillations"""
        patterns = {
            "369_sequence": self._generate_tesla_sequence([3, 6, 9], 12),
            "696_sequence": self._generate_tesla_sequence([6, 9, 6], 12),
            "936_sequence": self._generate_tesla_sequence([9, 3, 6], 12),
            "trinity_wave": self._generate_trinity_wave(12)
        }
        return patterns
    
    def _generate_tesla_sequence(self, tesla_pattern, length):
        """Generate a sequence based on repeating Tesla patterns"""
        # Repeat the pattern to fill the required length
        repeat_count = math.ceil(length / len(tesla_pattern))
        full_sequence = tesla_pattern * repeat_count
        return full_sequence[:length]
    
    def _generate_trinity_wave(self, length):
        """Generate a trinity wave pattern based on sine waves of Tesla frequencies"""
        t = np.linspace(0, 2*np.pi, length)
        wave = (np.sin(3*t) + np.sin(6*t) + np.sin(9*t)) / 3
        # Scale to 1-9 range
        wave = 4 * wave + 5
        return [round(x) for x in wave]
    
    def _add_noise(self, sequence):
        """Add random noise to a sequence"""
        noisy_sequence = []
        for value in sequence:
            # Add random noise within the noise level range
            noise = (random.random() * 2 - 1) * self.noise_level * value
            noisy_value = value + noise
            noisy_sequence.append(noisy_value)
        return noisy_sequence
    
    def _digital_root(self, n):
        """Calculate the digital root of a number"""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def generate_oscillation_log(self, pattern_type="random", num_segments=5):
        """
        Generate a simulated energy oscillation log
        
        Args:
            pattern_type: Type of pattern to use (or "random" for mixed patterns)
            num_segments: Number of pattern segments to include
        
        Returns:
            Dictionary with time series data and pattern information
        """
        # Initialize empty log
        log_data = {
            "time_steps": [],
            "energy_values": [],
            "digital_roots": [],
            "is_tesla": [],
            "pattern_segments": [],
            "true_patterns": []  # For validation
        }
        
        # Generate the log in segments
        current_time = 0
        for i in range(num_segments):
            # Choose a pattern
            if pattern_type == "random":
                chosen_pattern = random.choice(list(self.base_patterns.keys()))
            else:
                chosen_pattern = pattern_type
            
            pattern_sequence = self.base_patterns[chosen_pattern]
            noisy_sequence = self._add_noise(pattern_sequence)
            
            # Add to log
            for value in noisy_sequence:
                log_data["time_steps"].append(current_time)
                log_data["energy_values"].append(value)
                
                # Calculate digital root
                dr = self._digital_root(round(value))
                log_data["digital_roots"].append(dr)
                
                # Check if it's a Tesla number
                log_data["is_tesla"].append(dr in TESLA_NUMBERS)
                
                # Record pattern segment and true pattern (for validation)
                log_data["pattern_segments"].append(i)
                log_data["true_patterns"].append(chosen_pattern)
                
                current_time += 1
        
        return log_data

class PatternRecognitionSystem:
    """
    Pattern recognition system for energy oscillation logs
    
    This system implements:
    1. Pattern dictionary building
    2. Pattern matching
    3. Pattern prediction
    """
    
    def __init__(self):
        """Initialize the pattern recognition system"""
        self.pattern_dictionary = {}
        self.pattern_weights = {}
        self.min_pattern_length = 3
        self.max_pattern_length = 12
    
    def extract_patterns(self, log_data, use_digital_roots=True):
        """
        Extract patterns from log data
        
        Args:
            log_data: Dictionary with time series data
            use_digital_roots: Whether to use digital roots instead of raw values
            
        Returns:
            Dictionary of extracted patterns and their frequencies
        """
        # Choose which value series to use
        if use_digital_roots:
            values = log_data["digital_roots"]
        else:
            values = [round(v) for v in log_data["energy_values"]]
        
        patterns = defaultdict(int)
        
        # Extract patterns of different lengths
        for pattern_length in range(self.min_pattern_length, self.max_pattern_length + 1):
            for i in range(len(values) - pattern_length + 1):
                # Extract the pattern and convert to tuple for hashability
                pattern = tuple(values[i:i+pattern_length])
                patterns[pattern] += 1
        
        # Sort patterns by frequency
        sorted_patterns = {k: v for k, v in sorted(
            patterns.items(), key=lambda item: item[1], reverse=True
        )}
        
        return sorted_patterns
    
    def build_pattern_dictionary(self, log_data, min_frequency=2, use_digital_roots=True):
        """
        Build a pattern dictionary from log data
        
        Args:
            log_data: Dictionary with time series data
            min_frequency: Minimum frequency to include a pattern
            use_digital_roots: Whether to use digital roots instead of raw values
            
        Returns:
            Dictionary of patterns and their properties
        """
        extracted_patterns = self.extract_patterns(log_data, use_digital_roots)
        
        # Filter patterns by frequency and build dictionary
        self.pattern_dictionary = {}
        pattern_id = 0
        
        for pattern, frequency in extracted_patterns.items():
            if frequency >= min_frequency:
                # Calculate Tesla ratio (percentage of Tesla numbers in the pattern)
                tesla_count = sum(1 for v in pattern if v in TESLA_NUMBERS)
                tesla_ratio = tesla_count / len(pattern)
                
                # Create pattern entry
                self.pattern_dictionary[pattern_id] = {
                    "pattern": pattern,
                    "frequency": frequency,
                    "length": len(pattern),
                    "tesla_ratio": tesla_ratio
                }
                
                # Set initial weight based on frequency and Tesla ratio
                self.pattern_weights[pattern_id] = frequency * (1 + tesla_ratio)
                
                pattern_id += 1
        
        return self.pattern_dictionary
    
    def match_pattern(self, sequence, top_k=3):
        """
        Match a sequence against the pattern dictionary
        
        Args:
            sequence: Input sequence to match
            top_k: Number of top matches to return
            
        Returns:
            List of top k matching patterns and their scores
        """
        if not self.pattern_dictionary:
            return []
        
        # Convert sequence to tuple for consistency
        if not isinstance(sequence, tuple):
            sequence = tuple(sequence)
        
        matches = []
        
        for pattern_id, pattern_info in self.pattern_dictionary.items():
            pattern = pattern_info["pattern"]
            
            # Skip if pattern is longer than sequence
            if len(pattern) > len(sequence):
                continue
            
            # Calculate match scores for all possible alignments
            best_score = 0
            for i in range(len(sequence) - len(pattern) + 1):
                sub_sequence = sequence[i:i+len(pattern)]
                
                # Calculate similarity score
                matches_count = sum(1 for a, b in zip(sub_sequence, pattern) if a == b)
                similarity = matches_count / len(pattern)
                
                # Calculate weighted score
                score = similarity * self.pattern_weights[pattern_id]
                
                if score > best_score:
                    best_score = score
            
            if best_score > 0:
                matches.append({
                    "pattern_id": pattern_id,
                    "pattern": pattern,
                    "score": best_score,
                    "weight": self.pattern_weights[pattern_id]
                })
        
        # Sort by score and return top k
        matches.sort(key=lambda x: x["score"], reverse=True)
        return matches[:top_k]
    
    def predict_next_values(self, sequence, steps=3):
        """
        Predict the next values in a sequence
        
        Args:
            sequence: Input sequence to base prediction on
            steps: Number of steps to predict
            
        Returns:
            List of predicted values
        """
        # Match the sequence against our pattern dictionary
        matches = self.match_pattern(sequence)
        
        if not matches:
            return [None] * steps
        
        predictions = []
        
        for step in range(steps):
            step_predictions = []
            step_weights = []
            
            for match in matches:
                pattern = match["pattern"]
                pattern_length = len(pattern)
                
                # Calculate position in the pattern
                position = (len(sequence) + step) % pattern_length
                
                # Get predicted value
                predicted_value = pattern[position]
                
                # Add to predictions with weight
                step_predictions.append(predicted_value)
                step_weights.append(match["score"])
            
            # Calculate weighted average prediction
            total_weight = sum(step_weights)
            if total_weight > 0:
                weighted_prediction = sum(p * w for p, w in zip(step_predictions, step_weights)) / total_weight
                predictions.append(round(weighted_prediction))
            else:
                predictions.append(None)
        
        return predictions
    
    def evaluate_prediction_accuracy(self, log_data, window_size=10, prediction_steps=3, use_digital_roots=True):
        """
        Evaluate prediction accuracy on log data
        
        Args:
            log_data: Dictionary with time series data
            window_size: Size of window to use for predictions
            prediction_steps: Number of steps to predict ahead
            use_digital_roots: Whether to use digital roots instead of raw values
            
        Returns:
            Dictionary with accuracy metrics
        """
        if use_digital_roots:
            values = log_data["digital_roots"]
        else:
            values = [round(v) for v in log_data["energy_values"]]
        
        total_predictions = 0
        correct_predictions = 0
        exact_matches = 0
        
        for i in range(len(values) - window_size - prediction_steps + 1):
            # Get window and actual future values
            window = tuple(values[i:i+window_size])
            actual_future = values[i+window_size:i+window_size+prediction_steps]
            
            # Make prediction
            predictions = self.predict_next_values(window, prediction_steps)
            
            # Evaluate prediction
            for j, (pred, actual) in enumerate(zip(predictions, actual_future)):
                if pred is not None:
                    total_predictions += 1
                    
                    # Exact match
                    if pred == actual:
                        correct_predictions += 1
                        exact_matches += 1
                    # Tesla category match (both Tesla or both non-Tesla)
                    elif (pred in TESLA_NUMBERS) == (actual in TESLA_NUMBERS):
                        correct_predictions += 0.5
        
        # Calculate accuracy metrics
        if total_predictions > 0:
            exact_accuracy = exact_matches / total_predictions
            category_accuracy = correct_predictions / total_predictions
        else:
            exact_accuracy = 0
            category_accuracy = 0
        
        return {
            "total_predictions": total_predictions,
            "exact_matches": exact_matches,
            "exact_accuracy": exact_accuracy,
            "category_accuracy": category_accuracy
        }

def visualize_log_data(log_data, predictions=None, title="Energy Oscillation Log"):
    """
    Visualize log data and optional predictions
    
    Args:
        log_data: Dictionary with time series data
        predictions: Optional dictionary with prediction data
        title: Plot title
    """
    plt.figure(figsize=(15, 10))
    
    # Plot energy values
    plt.subplot(3, 1, 1)
    plt.plot(log_data["time_steps"], log_data["energy_values"], 'b-', label='Energy Values')
    
    # Color Tesla points differently
    tesla_indices = [i for i, is_tesla in enumerate(log_data["is_tesla"]) if is_tesla]
    tesla_times = [log_data["time_steps"][i] for i in tesla_indices]
    tesla_values = [log_data["energy_values"][i] for i in tesla_indices]
    plt.plot(tesla_times, tesla_values, 'ro', label='Tesla Values')
    
    # Add predictions if provided
    if predictions:
        pred_times = predictions["time_steps"]
        pred_values = predictions["predicted_values"]
        plt.plot(pred_times, pred_values, 'g--', label='Predictions')
    
    plt.title(f"{title} - Energy Values")
    plt.xlabel('Time Step')
    plt.ylabel('Energy Value')
    plt.legend()
    plt.grid(True)
    
    # Plot digital roots
    plt.subplot(3, 1, 2)
    plt.plot(log_data["time_steps"], log_data["digital_roots"], 'b-', label='Digital Roots')
    
    # Add predictions if provided
    if predictions and "predicted_roots" in predictions:
        pred_roots = predictions["predicted_roots"]
        pred_times = predictions["time_steps"]
        plt.plot(pred_times, pred_roots, 'g--', label='Predicted Roots')
    
    plt.title(f"{title} - Digital Roots")
    plt.xlabel('Time Step')
    plt.ylabel('Digital Root')
    plt.yticks(range(1, 10))
    plt.legend()
    plt.grid(True)
    
    # Plot pattern segments
    plt.subplot(3, 1, 3)
    unique_patterns = sorted(set(log_data["true_patterns"]))
    pattern_indices = {pattern: i for i, pattern in enumerate(unique_patterns)}
    pattern_values = [pattern_indices[p] for p in log_data["true_patterns"]]
    
    # Plot as step function
    plt.step(log_data["time_steps"], pattern_values, 'b-', where='mid')
    
    # Add markers for pattern changes
    change_indices = [i for i in range(1, len(log_data["true_patterns"])) 
                     if log_data["true_patterns"][i] != log_data["true_patterns"][i-1]]
    change_times = [log_data["time_steps"][i] for i in change_indices]
    change_patterns = [pattern_values[i] for i in change_indices]
    plt.plot(change_times, change_patterns, 'ro')
    
    plt.title(f"{title} - Pattern Segments")
    plt.xlabel('Time Step')
    plt.ylabel('Pattern Type')
    plt.yticks(range(len(unique_patterns)), unique_patterns)
    plt.grid(True)
    
    plt.tight_layout()
    plt.show()

def visualize_pattern_dictionary(pattern_dict):
    """
    Visualize the pattern dictionary
    
    Args:
        pattern_dict: Dictionary of patterns and their properties
    """
    # Extract data for visualization
    pattern_ids = list(pattern_dict.keys())
    pattern_lengths = [info["length"] for info in pattern_dict.values()]
    pattern_frequencies = [info["frequency"] for info in pattern_dict.values()]
    tesla_ratios = [info["tesla_ratio"] for info in pattern_dict.values()]
    
    # Create bubble chart
    plt.figure(figsize=(12, 8))
    
    # Size bubbles by frequency
    sizes = [50 * freq for freq in pattern_frequencies]
    
    # Color bubbles by Tesla ratio
    colors = [plt.cm.viridis(ratio) for ratio in tesla_ratios]
    
    # Create scatter plot
    scatter = plt.scatter(
        pattern_ids, 
        pattern_lengths, 
        s=sizes, 
        c=tesla_ratios, 
        cmap='viridis', 
        alpha=0.7
    )
    
    # Add pattern text for top patterns
    top_indices = sorted(range(len(pattern_frequencies)), key=lambda i: pattern_frequencies[i], reverse=True)[:10]
    
    for idx in top_indices:
        pattern_id = pattern_ids[idx]
        pattern = pattern_dict[pattern_id]["pattern"]
        plt.annotate(
            str(pattern), 
            (pattern_id, pattern_lengths[idx]),
            xytext=(5, 5),
            textcoords='offset points'
        )
    
    # Add colorbar for Tesla ratio
    cbar = plt.colorbar(scatter)
    cbar.set_label('Tesla Ratio')
    
    plt.title('Pattern Dictionary Visualization')
    plt.xlabel('Pattern ID')
    plt.ylabel('Pattern Length')
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

def run_simulation():
    """Run the complete Phase 1 simulation"""
    print("Starting Phase 1 Simulation: Single String Pattern Recognition")
    print("-" * 70)
    
    # Create simulator
    print("Generating sample energy oscillation log data...")
    simulator = EnergyOscillationSimulator(sequence_length=120, noise_level=0.1)
    log_data = simulator.generate_oscillation_log(pattern_type="random", num_segments=5)
    
    print(f"Generated log with {len(log_data['time_steps'])} time steps")
    print(f"Log contains {len(set(log_data['true_patterns']))} different pattern types")
    print("-" * 70)
    
    # Create pattern recognition system
    print("Implementing pattern recognition system...")
    pattern_system = PatternRecognitionSystem()
    
    # Build pattern dictionary
    print("Building initial pattern dictionary based on known energy states...")
    use_digital_roots = True  # Whether to use digital roots instead of raw values
    pattern_dict = pattern_system.build_pattern_dictionary(
        log_data, 
        min_frequency=2,
        use_digital_roots=use_digital_roots
    )
    
    print(f"Built pattern dictionary with {len(pattern_dict)} distinct patterns")
    print("-" * 70)
    
    # Test pattern matching
    print("Testing pattern matching capabilities...")
    
    # Use a section of the log as a test sequence
    test_start = 30
    test_length = 10
    
    if use_digital_roots:
        test_sequence = tuple(log_data["digital_roots"][test_start:test_start+test_length])
    else:
        test_sequence = tuple(round(v) for v in log_data["energy_values"][test_start:test_start+test_length])
    
    print(f"Test sequence: {test_sequence}")
    
    matches = pattern_system.match_pattern(test_sequence, top_k=3)
    
    print("Top matching patterns:")
    for i, match in enumerate(matches):
        print(f"  {i+1}. Pattern: {match['pattern']}, Score: {match['score']:.4f}")
    
    print("-" * 70)
    
    # Test prediction
    print("Testing prediction capabilities...")
    
    prediction_steps = 5
    predictions = pattern_system.predict_next_values(test_sequence, steps=prediction_steps)
    
    print(f"Predicted next {prediction_steps} values: {predictions}")
    
    # Get actual values for comparison
    if use_digital_roots:
        actual_next = log_data["digital_roots"][test_start+test_length:test_start+test_length+prediction_steps]
    else:
        actual_next = [round(v) for v in log_data["energy_values"][test_start+test_length:test_start+test_length+prediction_steps]]
    
    print(f"Actual next {prediction_steps} values: {actual_next}")
    
    # Calculate accuracy
    matches = sum(1 for p, a in zip(predictions, actual_next) if p == a)
    accuracy = matches / prediction_steps if prediction_steps > 0 else 0
    
    print(f"Prediction accuracy: {accuracy:.2%}")
    print("-" * 70)
    
    # Evaluate overall prediction accuracy
    print("Evaluating overall prediction accuracy...")
    
    accuracy_metrics = pattern_system.evaluate_prediction_accuracy(
        log_data, 
        window_size=10, 
        prediction_steps=3
    )
    
    print(f"Total predictions: {accuracy_metrics['total_predictions']}")
    print(f"Exact match accuracy: {accuracy_metrics['exact_accuracy']:.2%}")
    print(f"Category match accuracy: {accuracy_metrics['category_accuracy']:.2%}")
    print("-" * 70)
    
    # Visualize results
    print("Visualizing results...")
    
    # Create prediction data for visualization
    prediction_data = {
        "time_steps": list(range(test_start+test_length, test_start+test_length+prediction_steps)),
        "predicted_values": [float(p) if p is not None else None for p in predictions],
        "predicted_roots": predictions
    }
    
    # Visualize log data with predictions
    visualize_log_data(log_data, predictions=prediction_data, title="Energy Oscillation Log with Predictions")
    
    # Visualize pattern dictionary
    visualize_pattern_dictionary(pattern_dict)
    
    print("Simulation complete!")
    return log_data, pattern_system, pattern_dict

if __name__ == "__main__":
    # Run the simulation
    log_data, pattern_system, pattern_dict = run_simulation()