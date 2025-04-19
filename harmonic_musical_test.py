"""
Harmonic Musical Test - Phase 1 

This script tests our pattern recognition system using actual musical theory data,
specifically focusing on tritone relationships and Tesla number patterns.
"""

import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict
import pandas as pd
import math
from scipy.signal import find_peaks
import random

# Import our simulation framework
from harmonic_pattern_simulation import PatternRecognitionSystem, visualize_log_data, visualize_pattern_dictionary

# Define Tesla numbers
TESLA_NUMBERS = [3, 6, 9]

class MusicalPatternGenerator:
    """Generates musical patterns based on music theory and tritone relationships"""
    
    def __init__(self):
        """Initialize the musical pattern generator"""
        # Define base frequencies for C4 (middle C) = 261.63 Hz
        self.base_frequency = 261.63
        
        # Define note frequencies based on equal temperament (12-TET)
        self.notes = {
            'C': 0,
            'C#': 1, 'Db': 1,
            'D': 2,
            'D#': 3, 'Eb': 3,
            'E': 4,
            'F': 5,
            'F#': 6, 'Gb': 6,
            'G': 7,
            'G#': 8, 'Ab': 8,
            'A': 9,
            'A#': 10, 'Bb': 10,
            'B': 11
        }
        
        # Pythagorean just intervals from the image (729:512, 1024:729, etc.)
        self.pythagorean_ratios = {
            'tritone_aug4': 729/512,  # Augmented fourth 
            'tritone_dim5': 1024/729,  # Diminished fifth
            'perfect_fifth': 3/2,     # Perfect fifth
            'perfect_fourth': 4/3     # Perfect fourth
        }
        
        # Circle of fifths sequence
        self.circle_of_fifths = [
            'C', 'G', 'D', 'A', 'E', 'B', 'F#', 
            'C#', 'G#', 'D#', 'A#', 'F'
        ]
        
        # Whole tone scales
        self.whole_tone_scale_1 = ['C', 'D', 'E', 'F#', 'G#', 'A#']
        self.whole_tone_scale_2 = ['C#', 'D#', 'F', 'G', 'A', 'B']
    
    def get_frequency(self, note, octave=4):
        """
        Get the frequency of a note in a specific octave
        
        Args:
            note: Note name (e.g., 'C', 'F#')
            octave: Octave number (default is 4 for middle octave)
            
        Returns:
            Frequency in Hz
        """
        if note not in self.notes:
            raise ValueError(f"Unknown note: {note}")
        
        # Calculate semitones from A4 (440 Hz)
        semitones_from_a4 = self.notes[note] - self.notes['A'] + (octave - 4) * 12
        
        # Calculate frequency: f = 440 * 2^(n/12)
        frequency = 440 * (2 ** (semitones_from_a4 / 12))
        
        return frequency
    
    def get_digital_root(self, value):
        """Calculate the digital root of a value"""
        # Convert to integer and take absolute value
        n = abs(int(value))
        
        if n == 0:
            return 0
        
        # Digital root calculation: 1 + ((n-1) mod 9)
        return 1 + ((n - 1) % 9)
    
    def generate_circle_of_fifths_sequence(self, start_note='C', num_steps=12):
        """
        Generate a sequence following the circle of fifths
        
        Args:
            start_note: Starting note
            num_steps: Number of steps to take around the circle
            
        Returns:
            List of frequencies and digital roots
        """
        if start_note not in self.notes:
            raise ValueError(f"Unknown note: {start_note}")
        
        # Find starting position in circle of fifths
        start_pos = self.circle_of_fifths.index(start_note)
        
        # Generate sequence
        sequence = []
        for i in range(num_steps):
            note = self.circle_of_fifths[(start_pos + i) % 12]
            frequency = self.get_frequency(note)
            digital_root = self.get_digital_root(frequency)
            
            sequence.append({
                'note': note,
                'frequency': frequency,
                'digital_root': digital_root,
                'is_tesla': digital_root in TESLA_NUMBERS
            })
        
        return sequence
    
    def generate_tritone_sequence(self, num_pairs=6):
        """
        Generate a sequence of tritone pairs
        
        Args:
            num_pairs: Number of tritone pairs to generate
            
        Returns:
            List of frequencies and digital roots
        """
        sequence = []
        
        for i in range(num_pairs):
            # Select a starting note from the circle of fifths
            start_note = self.circle_of_fifths[i % 12]
            
            # Find its tritone (6 semitones away)
            tritone_idx = (self.notes[start_note] + 6) % 12
            tritone_note = [note for note, idx in self.notes.items() if idx == tritone_idx][0]
            
            # Add the note and its tritone to the sequence
            for note in [start_note, tritone_note]:
                frequency = self.get_frequency(note)
                digital_root = self.get_digital_root(frequency)
                
                sequence.append({
                    'note': note,
                    'frequency': frequency,
                    'digital_root': digital_root,
                    'is_tesla': digital_root in TESLA_NUMBERS,
                    'pair_id': i
                })
        
        return sequence
    
    def generate_whole_tone_sequence(self, version=1, repeats=2):
        """
        Generate a sequence following a whole tone scale
        
        Args:
            version: Which whole tone scale to use (1 or 2)
            repeats: Number of times to repeat the scale
            
        Returns:
            List of frequencies and digital roots
        """
        if version == 1:
            scale = self.whole_tone_scale_1
        else:
            scale = self.whole_tone_scale_2
        
        sequence = []
        
        for _ in range(repeats):
            for note in scale:
                frequency = self.get_frequency(note)
                digital_root = self.get_digital_root(frequency)
                
                sequence.append({
                    'note': note,
                    'frequency': frequency,
                    'digital_root': digital_root,
                    'is_tesla': digital_root in TESLA_NUMBERS
                })
        
        return sequence
    
    def generate_pythagorean_just_intervals(self, base_note='C', num_steps=12):
        """
        Generate a sequence of notes using Pythagorean just intervals
        
        Args:
            base_note: Starting note
            num_steps: Number of intervals to generate
            
        Returns:
            List of frequencies and digital roots
        """
        base_frequency = self.get_frequency(base_note)
        sequence = []
        
        # Start with the base note
        sequence.append({
            'note': base_note,
            'frequency': base_frequency,
            'digital_root': self.get_digital_root(base_frequency),
            'is_tesla': self.get_digital_root(base_frequency) in TESLA_NUMBERS,
            'interval_type': 'base'
        })
        
        # Interval patterns to follow
        interval_pattern = [
            'perfect_fifth', 'perfect_fourth', 
            'tritone_aug4', 'tritone_dim5',
            'perfect_fifth', 'perfect_fourth'
        ] * 2  # Repeat to get enough intervals
        
        current_frequency = base_frequency
        
        for i in range(num_steps - 1):
            interval = interval_pattern[i % len(interval_pattern)]
            ratio = self.pythagorean_ratios[interval]
            
            # Apply the interval ratio
            current_frequency = current_frequency * ratio
            
            # Bring back to the base octave if needed
            while current_frequency > 2 * base_frequency:
                current_frequency /= 2
            
            digital_root = self.get_digital_root(current_frequency)
            
            # Find the closest note name for this frequency
            closest_note = None
            min_diff = float('inf')
            for note in self.notes:
                note_freq = self.get_frequency(note)
                diff = abs(current_frequency - note_freq)
                if diff < min_diff:
                    min_diff = diff
                    closest_note = note
            
            sequence.append({
                'note': closest_note,
                'frequency': current_frequency,
                'digital_root': digital_root,
                'is_tesla': digital_root in TESLA_NUMBERS,
                'interval_type': interval
            })
        
        return sequence
    
    def generate_mixed_pattern_sequence(self, num_segments=4, segment_length=12):
        """
        Generate a sequence mixing different musical patterns
        
        Args:
            num_segments: Number of different pattern segments
            segment_length: Length of each segment
            
        Returns:
            Dictionary with sequence data
        """
        patterns = [
            'circle_of_fifths',
            'tritone',
            'whole_tone_1',
            'whole_tone_2',
            'pythagorean'
        ]
        
        # Initialize log dictionary
        log_data = {
            "time_steps": [],
            "notes": [],
            "frequencies": [],
            "digital_roots": [],
            "is_tesla": [],
            "pattern_segments": [],
            "true_patterns": []
        }
        
        current_time = 0
        
        for segment in range(num_segments):
            # Choose a pattern
            pattern_type = patterns[segment % len(patterns)]
            
            # Generate the pattern sequence
            if pattern_type == 'circle_of_fifths':
                sequence = self.generate_circle_of_fifths_sequence(num_steps=segment_length)
            elif pattern_type == 'tritone':
                sequence = self.generate_tritone_sequence(num_pairs=segment_length // 2)
            elif pattern_type == 'whole_tone_1':
                sequence = self.generate_whole_tone_sequence(version=1, repeats=2)[:segment_length]
            elif pattern_type == 'whole_tone_2':
                sequence = self.generate_whole_tone_sequence(version=2, repeats=2)[:segment_length]
            else:  # pythagorean
                sequence = self.generate_pythagorean_just_intervals(num_steps=segment_length)
            
            # Add to log data
            for i, item in enumerate(sequence):
                log_data["time_steps"].append(current_time)
                log_data["notes"].append(item['note'])
                log_data["frequencies"].append(item['frequency'])
                log_data["digital_roots"].append(item['digital_root'])
                log_data["is_tesla"].append(item['is_tesla'])
                log_data["pattern_segments"].append(segment)
                log_data["true_patterns"].append(pattern_type)
                
                current_time += 1
        
        return log_data

def visualize_musical_log(log_data, predictions=None, title="Musical Pattern Sequence"):
    """
    Visualize musical log data with specialized displays for music
    
    Args:
        log_data: Dictionary with sequence data
        predictions: Optional prediction data
        title: Plot title
    """
    plt.figure(figsize=(15, 12))
    
    # Plot frequencies
    plt.subplot(4, 1, 1)
    plt.plot(log_data["time_steps"], log_data["frequencies"], 'b-', label='Frequencies (Hz)')
    
    # Color Tesla points differently
    tesla_indices = [i for i, is_tesla in enumerate(log_data["is_tesla"]) if is_tesla]
    tesla_times = [log_data["time_steps"][i] for i in tesla_indices]
    tesla_freqs = [log_data["frequencies"][i] for i in tesla_indices]
    plt.plot(tesla_times, tesla_freqs, 'ro', label='Tesla Values')
    
    # Add predictions if provided
    if predictions and "predicted_frequencies" in predictions:
        pred_times = predictions["time_steps"]
        pred_freqs = predictions["predicted_frequencies"]
        plt.plot(pred_times, pred_freqs, 'g--', label='Predictions')
    
    plt.title(f"{title} - Frequencies")
    plt.xlabel('Time Step')
    plt.ylabel('Frequency (Hz)')
    plt.legend()
    plt.grid(True)
    
    # Plot digital roots
    plt.subplot(4, 1, 2)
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
    
    # Plot note values as categorical
    plt.subplot(4, 1, 3)
    
    # Convert notes to numeric for plotting
    unique_notes = sorted(set(log_data["notes"]), key=lambda x: len(x) * 100 + ord(x[0]))
    note_indices = {note: i for i, note in enumerate(unique_notes)}
    note_values = [note_indices[note] for note in log_data["notes"]]
    
    plt.plot(log_data["time_steps"], note_values, 'bo-')
    
    plt.title(f"{title} - Notes")
    plt.xlabel('Time Step')
    plt.ylabel('Note')
    plt.yticks(range(len(unique_notes)), unique_notes)
    plt.grid(True)
    
    # Plot pattern segments
    plt.subplot(4, 1, 4)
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
    
    plt.title(f"{title} - Pattern Type")
    plt.xlabel('Time Step')
    plt.ylabel('Pattern Type')
    plt.yticks(range(len(unique_patterns)), unique_patterns)
    plt.grid(True)
    
    plt.tight_layout()
    plt.show()

def analyze_tesla_distribution(log_data):
    """
    Analyze the distribution of Tesla numbers in different musical patterns
    
    Args:
        log_data: Dictionary with musical sequence data
    """
    # Group data by pattern type
    pattern_tesla_counts = defaultdict(int)
    pattern_total_counts = defaultdict(int)
    
    for i, pattern in enumerate(log_data["true_patterns"]):
        pattern_total_counts[pattern] += 1
        if log_data["is_tesla"][i]:
            pattern_tesla_counts[pattern] += 1
    
    # Calculate Tesla ratios
    pattern_tesla_ratios = {}
    for pattern in pattern_total_counts:
        ratio = pattern_tesla_counts[pattern] / pattern_total_counts[pattern]
        pattern_tesla_ratios[pattern] = ratio
    
    # Print results
    print("Tesla Number Distribution by Musical Pattern:")
    print("-" * 50)
    for pattern, ratio in sorted(pattern_tesla_ratios.items(), key=lambda x: x[1], reverse=True):
        count = pattern_tesla_counts[pattern]
        total = pattern_total_counts[pattern]
        print(f"{pattern.ljust(20)}: {count}/{total} notes are Tesla numbers ({ratio:.2%})")
    
    # Visualize
    plt.figure(figsize=(10, 6))
    
    patterns = list(pattern_tesla_ratios.keys())
    ratios = [pattern_tesla_ratios[p] for p in patterns]
    
    bars = plt.bar(patterns, ratios, color='skyblue')
    
    # Highlight the pattern with the highest Tesla ratio
    max_pattern = max(pattern_tesla_ratios.items(), key=lambda x: x[1])
    max_idx = patterns.index(max_pattern[0])
    bars[max_idx].set_color('red')
    
    plt.title('Tesla Number Distribution by Musical Pattern')
    plt.xlabel('Pattern Type')
    plt.ylabel('Tesla Ratio')
    plt.ylim(0, 1)
    plt.grid(axis='y', alpha=0.3)
    plt.xticks(rotation=45)
    
    # Add percentage labels
    for i, ratio in enumerate(ratios):
        plt.text(i, ratio + 0.02, f"{ratio:.1%}", ha='center')
    
    plt.tight_layout()
    plt.show()

def run_musical_test():
    """Run the musical theory test for our pattern recognition system"""
    print("Starting Musical Theory Test for Pattern Recognition")
    print("-" * 70)
    
    # Create musical pattern generator
    print("Generating musical pattern sequences...")
    generator = MusicalPatternGenerator()
    
    # Generate mixed pattern sequence
    log_data = generator.generate_mixed_pattern_sequence(num_segments=5, segment_length=12)
    
    print(f"Generated sequence with {len(log_data['time_steps'])} time steps")
    print(f"Sequence contains {len(set(log_data['true_patterns']))} different pattern types")
    print("-" * 70)
    
    # Analyze Tesla distribution in the patterns
    print("Analyzing Tesla number distribution in musical patterns...")
    analyze_tesla_distribution(log_data)
    print("-" * 70)
    
    # Create pattern recognition system
    print("Implementing pattern recognition system...")
    pattern_system = PatternRecognitionSystem()
    
    # Build pattern dictionary from musical data
    print("Building pattern dictionary from musical sequence...")
    pattern_dict = pattern_system.build_pattern_dictionary(
        log_data, 
        min_frequency=2,
        use_digital_roots=True
    )
    
    print(f"Built pattern dictionary with {len(pattern_dict)} distinct patterns")
    print("-" * 70)
    
    # Test pattern matching on a musical sequence
    print("Testing pattern matching on a musical sequence...")
    
    # Use a section of the log as a test sequence
    test_start = 20
    test_length = 8
    
    test_sequence = tuple(log_data["digital_roots"][test_start:test_start+test_length])
    
    print(f"Test sequence (digital roots): {test_sequence}")
    print(f"Corresponding notes: {log_data['notes'][test_start:test_start+test_length]}")
    
    matches = pattern_system.match_pattern(test_sequence, top_k=3)
    
    print("Top matching patterns:")
    for i, match in enumerate(matches):
        print(f"  {i+1}. Pattern: {match['pattern']}, Score: {match['score']:.4f}")
    
    print("-" * 70)
    
    # Test prediction on musical sequence
    print("Testing prediction on musical sequence...")
    
    prediction_steps = 5
    predicted_roots = pattern_system.predict_next_values(test_sequence, steps=prediction_steps)
    
    print(f"Predicted next {prediction_steps} digital roots: {predicted_roots}")
    
    # Get actual values for comparison
    actual_roots = log_data["digital_roots"][test_start+test_length:test_start+test_length+prediction_steps]
    actual_notes = log_data["notes"][test_start+test_length:test_start+test_length+prediction_steps]
    
    print(f"Actual next {prediction_steps} digital roots: {actual_roots}")
    print(f"Actual next {prediction_steps} notes: {actual_notes}")
    
    # Calculate accuracy
    matches = sum(1 for p, a in zip(predicted_roots, actual_roots) if p == a)
    accuracy = matches / prediction_steps if prediction_steps > 0 else 0
    
    print(f"Prediction accuracy: {accuracy:.2%}")
    print("-" * 70)
    
    # Evaluate overall prediction accuracy
    print("Evaluating overall prediction accuracy...")
    
    accuracy_metrics = pattern_system.evaluate_prediction_accuracy(
        log_data, 
        window_size=8, 
        prediction_steps=3,
        use_digital_roots=True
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
        "predicted_roots": predicted_roots
    }
    
    # Visualize musical log data with predictions
    visualize_musical_log(log_data, predictions=prediction_data, title="Musical Pattern Sequence with Predictions")
    
    # Visualize pattern dictionary
    visualize_pattern_dictionary(pattern_dict)
    
    print("Musical test complete!")
    return log_data, pattern_system, pattern_dict

if __name__ == "__main__":
    # Run the musical test
    log_data, pattern_system, pattern_dict = run_musical_test()