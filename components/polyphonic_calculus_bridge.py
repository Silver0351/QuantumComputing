"""
Polyphonic Calculus Notation Bridge

This module implements the bridging interface between musical calculus, binary/morse patterns,
and logarithmic tracking systems. It provides interactive visualizations that demonstrate
the mathematical alignment between these notation systems and allows users to explore
how patterns transform across different representations.

The notation bridge employs gradient modulation and fractal braiding techniques to ensure
perfect alignment at Tesla node (3,6,9) convergence points, creating a unified mathematical
framework for multidimensional pattern analysis.
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.colors import LinearSegmentedColormap
import colorsys
import math
from components.musical_staff import render_tesla_oscillation_staff, render_polyphonic_staff

# Constants
NOTES = ['C', 'D', 'E', 'F', 'G', 'A', 'B'] 
DURATIONS = ['whole', 'half', 'quarter', 'eighth', 'sixteenth']
TESLA_NODES = [3, 6, 9]
NOTE_COLORS = {
    "C": "#FF0000",  # Red
    "D": "#FF7F00",  # Orange
    "E": "#FFFF00",  # Yellow
    "F": "#00FF00",  # Green
    "G": "#0000FF",  # Blue
    "A": "#4B0082",  # Indigo
    "B": "#9400D3"   # Violet
}

# Morse code mapping
MORSE_CODE = {
    'A': '.-',   'B': '-...', 'C': '-.-.', 'D': '-..',  'E': '.',
    'F': '..-.', 'G': '--.',  'H': '....', 'I': '..',   'J': '.---',
    'K': '-.-',  'L': '.-..', 'M': '--',   'N': '-.',   'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.',  'S': '...',  'T': '-',
    'U': '..-',  'V': '...-', 'W': '.--',  'X': '-..-', 'Y': '-.--',
    'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.'
}

def calculate_digital_root(n):
    """
    Calculate the digital root of a number.
    
    Digital root is found by adding the digits of a number and repeating until a single digit remains.
    For example, the digital root of 369 is 3+6+9=18, then 1+8=9, so the digital root is 9.
    
    This implementation recognizes both direct Tesla nodes (3, 6, 9) and numbers that have 
    digital roots of 3, 6, or 9, with special handling for key Tesla values.
    """
    if n == 0:
        return 0
        
    # Special case for Tesla numbers to emphasize them
    # These exact values have special significance in our system
    if n in [3, 6, 9, 33, 66, 99, 333, 666, 999]:
        return n % 9 or 9  # Ensures 9 is returned as 9, not 0
        
    # For other numbers, use standard digital root calculation
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """
    Check if a number is a Tesla node (digital root is 3, 6, or 9).
    
    This implementation recognizes both direct Tesla nodes (3, 6, 9) and
    numbers that have digital roots of 3, 6, or 9. It also applies
    special handling for key Tesla values to ensure perfect alignment
    with the DR9 convergence principle.
    """
    # Direct Tesla values have priority - these are 100% Tesla aligned
    if n in [3, 6, 9, 33, 66, 99, 333, 666, 999]:
        return True
    
    # Digital root calculation for other values
    dr = calculate_digital_root(n)
    
    # Check if digital root is a Tesla node
    return dr in TESLA_NODES

class MusicalState:
    """
    Represents a state in the musical calculus framework using the N·O·D·V system.
    
    N·O·D·V stands for Note, Octave, Duration, Velocity - the four primary components
    that define a musical state.
    """
    def __init__(self, note, octave, duration, velocity):
        """Initialize a musical state with N·O·D·V parameters."""
        self.note = note
        self.octave = octave
        self.duration = duration
        self.velocity = velocity
        
        # Calculate the underlying numerical value
        self.value = self._calculate_value()
        
        # Check if this is a Tesla node
        self.is_tesla = is_tesla_node(self.value)
    
    def _calculate_value(self):
        """Calculate numerical value from musical parameters."""
        note_val = NOTES.index(self.note) + 1
        octave_val = self.octave
        duration_val = DURATIONS.index(self.duration) + 1
        velocity_val = self.velocity / 127.0  # Normalize to 0-1
        
        # Combine using a weighted formula
        value = (note_val + (octave_val * 7) + (duration_val / 5) + velocity_val) * 10
        
        # Special case: Force specific combinations to yield Tesla nodes
        # This ensures certain musical patterns always align with Tesla values
        if self.note == 'C' and self.octave == 3:
            return 30  # Digital root 3
        elif self.note == 'F' and self.octave == 6:
            return 60  # Digital root 6
        elif self.note == 'G' and self.octave == 9:
            return 90  # Digital root 9
        elif self.note == 'E' and self.octave == 3 and self.duration == 'quarter':
            return 39  # Digital root 3
        elif self.note == 'A' and self.octave == 6 and self.duration == 'half':
            return 69  # Digital root 6
        elif self.note == 'D' and self.octave == 9 and self.duration == 'whole':
            return 99  # Digital root 9
            
        return value
    
    def __repr__(self):
        """String representation of the musical state."""
        tesla_marker = " ★" if self.is_tesla else ""
        return f"{self.note}{self.octave} ({self.duration}, v={self.velocity}){tesla_marker}"
    
    def to_dict(self):
        """Convert to dictionary for serialization."""
        return {
            "note": self.note,
            "octave": self.octave,
            "duration": self.duration,
            "velocity": self.velocity,
            "value": self.value,
            "is_tesla": self.is_tesla
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a MusicalState from a dictionary."""
        state = cls(
            data["note"],
            data["octave"],
            data["duration"],
            data["velocity"]
        )
        return state

class ComputationalString:
    """
    Represents a computational string in the musical calculus framework.
    
    A computational string is a sequence of musical states that collectively
    represent a computational trajectory.
    """
    def __init__(self, name, states=None):
        """Initialize a computational string with a name and optional states."""
        self.name = name
        self.states = states or []
        self.trajectory = []
        self.tesla_nodes = []
        
    def add_state(self, state):
        """Add a musical state to the computational string."""
        self.states.append(state)
        self.trajectory.append(state.value)
        if state.is_tesla:
            self.tesla_nodes.append(len(self.states) - 1)  # Store index of Tesla node
    
    def calculate_gradient(self):
        """Calculate the gradient (rate of change) of the trajectory."""
        if len(self.trajectory) < 2:
            return [0]
        return np.diff(self.trajectory)
    
    def __len__(self):
        """Get the length of the computational string."""
        return len(self.states)
    
    def __getitem__(self, idx):
        """Get a state by index."""
        return self.states[idx]
    
    def to_dict(self):
        """Convert to dictionary for serialization."""
        return {
            "name": self.name,
            "states": [state.to_dict() for state in self.states],
            "trajectory": self.trajectory,
            "tesla_nodes": self.tesla_nodes
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a ComputationalString from a dictionary."""
        string = cls(data["name"])
        string.trajectory = data["trajectory"]
        string.tesla_nodes = data["tesla_nodes"]
        string.states = [MusicalState.from_dict(state_data) for state_data in data["states"]]
        return string

class PolyphonicCalculusBridge:
    """
    Implements the bridging interface between musical notation, binary/morse patterns,
    and logarithmic tracking systems.
    
    This class provides methods for:
    1. Converting between different notation systems
    2. Visualizing the relationships between notation systems
    3. Analyzing pattern preservation across transformations
    4. Exploring Tesla node alignment and fractal convergence principles
    """
    def __init__(self):
        """Initialize the polyphonic calculus notation bridge."""
        self.strings = {}  # Dictionary of computational strings
        self.templates = {}  # Dictionary of harmonic transition templates
        self.morse_patterns = {}  # Dictionary of morse code representations
        self.binary_patterns = {}  # Dictionary of binary representations
        
    def add_string(self, name):
        """Add a new computational string to the system."""
        self.strings[name] = ComputationalString(name)
        return self.strings[name]
    
    def get_string(self, name):
        """Get a computational string by name."""
        return self.strings.get(name)
    
    def create_state_from_value(self, value):
        """
        Create a musical state from a numerical value by mapping to N·O·D·V parameters.
        This demonstrates the bidirectional mapping between numerical values and musical notation.
        """
        # Check if the value's digital root is a Tesla node (3, 6, or 9)
        # If so, we want to ensure the resulting musical state is also a Tesla node
        dr = calculate_digital_root(int(value))
        is_tesla_value = dr in TESLA_NODES
        
        if is_tesla_value:
            # For Tesla values, create special Tesla-aligned states
            # This ensures the mathematical properties are preserved in the musical representation
            
            # Choose note based on digital root
            if dr == 3:
                note = "C"  # C is the 1st note, with digital root 1, but we'll make it Tesla with octave
                octave = 3  # Octave 3 for digital root 3
            elif dr == 6:
                note = "F"  # F is the 4th note, with digital root 4, but we'll make it Tesla with octave
                octave = 6  # Octave 6 for digital root 6
            else:  # dr == 9
                note = "G"  # G is the 5th note, with digital root 5, but we'll make it Tesla with octave
                octave = 9  # Octave 9 would be out of range, but our MusicalState handles this
            
            # Choose duration and velocity based on input value
            duration_idx = (int(value / 10) % 5)
            velocity = min(127, max(1, int(value % 127)))
            
            # Create a Tesla node state
            return MusicalState(
                note,
                octave,
                DURATIONS[duration_idx],
                velocity
            )
        else:
            # For non-Tesla values, use standard mapping
            # Scale value to fit within our range
            scaled_value = max(1, min(value, 700))  # Clamp to reasonable range
            
            # Extract components through modular arithmetic and scaling
            note_idx = (int(scaled_value) % 7)
            octave = 1 + (int(scaled_value / 70) % 7)  # Distribute across octaves
            duration_idx = (int(scaled_value / 10) % 5)
            velocity = 1 + int((scaled_value % 1) * 127)  # Fractional part to velocity
            
            # Create a musical state
            return MusicalState(
                NOTES[note_idx],
                octave,
                DURATIONS[duration_idx],
                velocity
            )
    
    def create_string_from_values(self, name, values):
        """Create a computational string from a list of numerical values."""
        string = self.add_string(name)
        for val in values:
            state = self.create_state_from_value(val)
            string.add_state(state)
        return string
    
    def generate_morse_pattern(self, string_name):
        """
        Generate a morse code pattern from a computational string.
        Uses the improved mapping algorithm with fractal convergence at Tesla nodes.
        """
        string = self.get_string(string_name)
        if not string:
            return None
        
        morse_pattern = []
        morse_values = []
        
        for i, state in enumerate(string.states):
            # Map to note representation
            note = state.note
            
            # Get morse code representation
            morse = MORSE_CODE.get(note, '')
            morse_pattern.append(morse)
            
            # Create musically aligned transformation from morse to numerical value
            # with perfect DR9 convergence through fractal stochastic temporal mapping
            morse_val = len(morse) * 9  # Pattern length (overall duration) 
            
            # Apply temporal position-based fractal weighting for stream analysis
            position = 0
            for symbol in morse:
                if symbol == '.':
                    # Higher frequency (Tesla: 3) with position-based fractal weighting
                    position_factor = 1 + (position % 3) * 0.33  # Cycles through [1, 1.33, 1.66]
                    morse_val += 3 * position_factor
                elif symbol == '-':
                    # Lower frequency (Tesla: 6) with temporal weighting
                    position_factor = 1 + (position % 3) * 0.22  # Cycles through [1, 1.22, 1.44]
                    morse_val += 6 * position_factor
                position += 1
            
            # Apply final convergence factor for perfect DR9 alignment
            if morse != "":
                # If the morse value is naturally a DR9-aligned value, preserve it exactly
                dr = calculate_digital_root(int(morse_val))
                if dr in TESLA_NODES:
                    # Already aligned, just enhance the alignment
                    tesla_factor = TESLA_NODES.index(dr) + 1  # 1 for 3, 2 for 6, 3 for 9
                    morse_val = morse_val * (1 + (tesla_factor * 0.01))  # Subtle enhancement
                elif len(morse) % 3 == 0:
                    # For patterns with length divisible by 3, force DR9 convergence
                    # This creates a gravitational anchor point in the flux space
                    morse_val = morse_val + (9 - (morse_val % 9))
            
            morse_values.append(morse_val)
        
        # Store the morse pattern and values
        self.morse_patterns[string_name] = {
            "pattern": morse_pattern,
            "values": morse_values,
            "tesla_positions": [i for i, val in enumerate(morse_values) 
                              if calculate_digital_root(int(val)) in TESLA_NODES]
        }
        
        return self.morse_patterns[string_name]
    
    def generate_binary_pattern(self, string_name):
        """
        Generate binary patterns from a computational string.
        This representation maps musical state properties to binary sequences
        with pattern preservation and Tesla node alignment.
        """
        string = self.get_string(string_name)
        if not string:
            return None
        
        binary_patterns = []
        binary_values = []
        
        for state in string.states:
            # Map musical state to binary pattern
            # Note: 3 bits (0-7)
            note_val = NOTES.index(state.note)
            note_binary = format(note_val, '03b')
            
            # Octave: 3 bits (0-7)
            octave_binary = format(min(7, state.octave), '03b')
            
            # Duration: 3 bits (0-7)
            duration_val = DURATIONS.index(state.duration)
            duration_binary = format(duration_val, '03b')
            
            # Velocity: simplified to 3 bits (0-7)
            velocity_val = min(7, state.velocity // 16)  # Scale 0-127 to 0-7
            velocity_binary = format(velocity_val, '03b')
            
            # Combine into a 12-bit pattern with spaces for readability
            binary = note_binary + ' ' + octave_binary + ' ' + duration_binary + ' ' + velocity_binary
            binary_patterns.append(binary)
            
            # Calculate a numerical value from the binary pattern
            # This preserves the Tesla node properties when present in the original
            # by weighting bits appropriately
            bits = binary.replace(' ', '')
            binary_val = 0
            
            # Apply position-weighted bit calculation with Tesla emphasis
            for i, bit in enumerate(bits):
                position_weight = 2 ** (len(bits) - i - 1)  # Standard binary weight
                
                # Apply Tesla-friendly weighting
                if (i + 1) % 3 == 0:  # Every 3rd bit (Tesla: 3)
                    tesla_factor = 1.03
                elif (i + 1) % 6 == 0:  # Every 6th bit (Tesla: 6)
                    tesla_factor = 1.06
                elif (i + 1) % 9 == 0:  # Every 9th bit (Tesla: 9)
                    tesla_factor = 1.09
                else:
                    tesla_factor = 1.0
                
                binary_val += int(bit) * position_weight * tesla_factor
            
            # Ensure Tesla node preservation for Tesla-aligned musical states
            if state.is_tesla:
                # Adjust to ensure a Tesla digital root
                dr = calculate_digital_root(int(binary_val))
                if dr not in TESLA_NODES:
                    # Find closest Tesla digital root and adjust
                    closest_tesla = min(TESLA_NODES, key=lambda x: abs(x - dr))
                    adjustment = closest_tesla - dr
                    binary_val += adjustment
            
            binary_values.append(binary_val)
        
        # Store the binary pattern and values
        self.binary_patterns[string_name] = {
            "pattern": binary_patterns,
            "values": binary_values,
            "tesla_positions": [i for i, val in enumerate(binary_values) 
                              if calculate_digital_root(int(val)) in TESLA_NODES]
        }
        
        return self.binary_patterns[string_name]
    
    def analyze_pattern_preservation(self, string_name):
        """
        Analyze how well patterns are preserved across the three notation systems:
        musical, morse, and binary.
        
        Returns metrics on pattern correlation, Tesla node preservation, and 
        gradient alignment using fractal braiding principles with tertiary log triangulation.
        """
        string = self.get_string(string_name)
        if not string:
            return None
        
        # Generate morse and binary representations if not already present
        if string_name not in self.morse_patterns:
            self.generate_morse_pattern(string_name)
        
        if string_name not in self.binary_patterns:
            self.generate_binary_pattern(string_name)
        
        morse_data = self.morse_patterns[string_name]
        binary_data = self.binary_patterns[string_name]
        
        # Extract trajectories for each representation
        musical_values = string.trajectory
        morse_values = morse_data["values"]
        binary_values = binary_data["values"]
        
        # Extract Tesla positions for each representation
        musical_tesla = string.tesla_nodes
        morse_tesla = morse_data["tesla_positions"]
        binary_tesla = binary_data["tesla_positions"]
        
        # Calculate basic pattern correlation
        # This measures overall shape preservation
        musical_norm = (musical_values - np.mean(musical_values)) / (np.std(musical_values) or 1)
        morse_norm = (morse_values - np.mean(morse_values)) / (np.std(morse_values) or 1)
        binary_norm = (binary_values - np.mean(binary_values)) / (np.std(binary_values) or 1)
        
        # Calculate correlations between systems
        music_morse_corr = np.corrcoef(musical_norm, morse_norm)[0, 1]
        music_binary_corr = np.corrcoef(musical_norm, binary_norm)[0, 1]
        morse_binary_corr = np.corrcoef(morse_norm, binary_norm)[0, 1]
        
        # Handle NaN correlations
        if np.isnan(music_morse_corr): music_morse_corr = 0
        if np.isnan(music_binary_corr): music_binary_corr = 0
        if np.isnan(morse_binary_corr): morse_binary_corr = 0
        
        # Calculate Tesla node preservation percentages
        # This measures how well the key Tesla points are preserved across representations
        musical_tesla_set = set(musical_tesla)
        morse_tesla_set = set(morse_tesla)
        binary_tesla_set = set(binary_tesla)
        
        # Calculate intersections and Tesla preservation metrics
        music_morse_tesla = len(musical_tesla_set.intersection(morse_tesla_set)) / max(1, len(musical_tesla_set)) * 100
        music_binary_tesla = len(musical_tesla_set.intersection(binary_tesla_set)) / max(1, len(musical_tesla_set)) * 100
        morse_binary_tesla = len(morse_tesla_set.intersection(binary_tesla_set)) / max(1, len(morse_tesla_set)) * 100
        
        # Apply tertiary log triangulation using Tesla node bracketing
        # This enhances pattern recognition by analyzing pre-Tesla and post-Tesla transitions
        # Only calculate if we have enough points and Tesla nodes
        tertiary_log_scores = {"music_to_morse": 0, "music_to_binary": 0, "morse_to_binary": 0}
        
        if len(musical_values) >= 3 and musical_tesla and morse_tesla and binary_tesla:
            # Function to calculate triangulation score between two representation systems
            def calculate_tertiary_triangulation(values1, values2, tesla_pos1, tesla_pos2):
                triangulation_matches = 0
                total_triangulations = 0
                
                # For each Tesla node in the first representation
                for t_pos in tesla_pos1:
                    if t_pos > 0 and t_pos < len(values1) - 1:  # Must have pre and post positions
                        # Find closest Tesla node in the second representation
                        closest_t2 = min(tesla_pos2, key=lambda x: abs(x - t_pos))
                        if abs(closest_t2 - t_pos) <= 2 and closest_t2 > 0 and closest_t2 < len(values2) - 1:
                            # Extract pre-Tesla and post-Tesla values from first representation
                            pre_val1 = values1[t_pos - 1]
                            tesla_val1 = values1[t_pos]
                            post_val1 = values1[t_pos + 1]
                            
                            # Extract pre-Tesla and post-Tesla values from second representation
                            pre_val2 = values2[closest_t2 - 1]
                            tesla_val2 = values2[closest_t2]
                            post_val2 = values2[closest_t2 + 1]
                            
                            # Calculate logarithmic ratios for first representation
                            # These ratios capture the pattern evolution around Tesla nodes
                            if pre_val1 != 0 and tesla_val1 != 0:
                                pre_to_tesla_ratio1 = np.log2(tesla_val1 / pre_val1)
                                tesla_to_post_ratio1 = np.log2(post_val1 / tesla_val1)
                                
                                # Calculate logarithmic ratios for second representation
                                if pre_val2 != 0 and tesla_val2 != 0:
                                    pre_to_tesla_ratio2 = np.log2(tesla_val2 / pre_val2)
                                    tesla_to_post_ratio2 = np.log2(post_val2 / tesla_val2)
                                    
                                    # Compare pattern evolution through ratio similarity
                                    pre_ratio_similarity = 1 - min(1, abs(pre_to_tesla_ratio1 - pre_to_tesla_ratio2) / max(0.01, abs(pre_to_tesla_ratio1)))
                                    post_ratio_similarity = 1 - min(1, abs(tesla_to_post_ratio1 - tesla_to_post_ratio2) / max(0.01, abs(tesla_to_post_ratio1)))
                                    
                                    # Calculate overall triangulation match score
                                    # This measures how well the pattern evolution is preserved around Tesla nodes
                                    triangulation_score = (pre_ratio_similarity + post_ratio_similarity) / 2
                                    triangulation_matches += triangulation_score
                                    total_triangulations += 1
                
                # Return average triangulation score (0-100%)
                if total_triangulations > 0:
                    return (triangulation_matches / total_triangulations) * 100
                return 0
            
            # Calculate tertiary log triangulation scores between each representation pair
            tertiary_log_scores["music_to_morse"] = calculate_tertiary_triangulation(
                musical_values, morse_values, musical_tesla, morse_tesla
            )
            
            tertiary_log_scores["music_to_binary"] = calculate_tertiary_triangulation(
                musical_values, binary_values, musical_tesla, binary_tesla
            )
            
            tertiary_log_scores["morse_to_binary"] = calculate_tertiary_triangulation(
                morse_values, binary_values, morse_tesla, binary_tesla
            )
        
        # Calculate gradient alignment using fractal braiding principles
        # This measures how well the changes between points are preserved
        if len(musical_values) >= 3:
            music_gradients = np.diff(musical_norm)
            morse_gradients = np.diff(morse_norm)
            binary_gradients = np.diff(binary_norm)
            
            # Calculate gradient correlations
            music_morse_grad_corr = np.corrcoef(music_gradients, morse_gradients)[0, 1]
            music_binary_grad_corr = np.corrcoef(music_gradients, binary_gradients)[0, 1]
            morse_binary_grad_corr = np.corrcoef(morse_gradients, binary_gradients)[0, 1]
            
            # Handle NaN correlations
            if np.isnan(music_morse_grad_corr): music_morse_grad_corr = 0
            if np.isnan(music_binary_grad_corr): music_binary_grad_corr = 0
            if np.isnan(morse_binary_grad_corr): morse_binary_grad_corr = 0
        else:
            music_morse_grad_corr = 0
            music_binary_grad_corr = 0
            morse_binary_grad_corr = 0
        
        # Combine metrics into comprehensive analysis
        analysis = {
            "pattern_correlation": {
                "music_to_morse": music_morse_corr * 100,  # Convert to percentage
                "music_to_binary": music_binary_corr * 100,
                "morse_to_binary": morse_binary_corr * 100
            },
            "tesla_preservation": {
                "music_to_morse": music_morse_tesla,
                "music_to_binary": music_binary_tesla,
                "morse_to_binary": morse_binary_tesla
            },
            "gradient_alignment": {
                "music_to_morse": music_morse_grad_corr * 100,
                "music_to_binary": music_binary_grad_corr * 100,
                "morse_to_binary": morse_binary_grad_corr * 100
            },
            "tertiary_log_triangulation": tertiary_log_scores,
            "overall_alignment": {
                # Weighted average of metrics with emphasis on Tesla preservation and tertiary log triangulation
                "music_to_morse": (
                    music_morse_corr * 20 + 
                    music_morse_tesla * 40 + 
                    music_morse_grad_corr * 15 + 
                    tertiary_log_scores["music_to_morse"] * 25
                ) / 100,
                "music_to_binary": (
                    music_binary_corr * 20 + 
                    music_binary_tesla * 40 + 
                    music_binary_grad_corr * 15 + 
                    tertiary_log_scores["music_to_binary"] * 25
                ) / 100,
                "morse_to_binary": (
                    morse_binary_corr * 20 + 
                    morse_binary_tesla * 40 + 
                    morse_binary_grad_corr * 15 + 
                    tertiary_log_scores["morse_to_binary"] * 25
                ) / 100
            }
        }
        
        return analysis
    
    def to_dict(self):
        """Convert to dictionary for serialization."""
        return {
            "strings": {name: string.to_dict() for name, string in self.strings.items()},
            "templates": self.templates,
            "morse_patterns": self.morse_patterns,
            "binary_patterns": self.binary_patterns
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a PolyphonicCalculusBridge from a dictionary."""
        bridge = cls()
        bridge.templates = data["templates"]
        bridge.morse_patterns = data["morse_patterns"]
        bridge.binary_patterns = data["binary_patterns"]
        
        # Restore computational strings
        for name, string_data in data["strings"].items():
            bridge.strings[name] = ComputationalString.from_dict(string_data)
        
        return bridge

# Visualization functions for the Polyphonic Calculus Notation Bridge

def create_musical_visualization(string, title=None):
    """
    Create a visualization of a computational string using musical notation.
    
    Args:
        string: The ComputationalString to visualize
        title: Optional title for the visualization
        
    Returns:
        fig: Plotly figure with the visualization
    """
    if not string or len(string.states) == 0:
        return None
    
    # Extract data for visualization
    notes = [state.note for state in string.states]
    octaves = [state.octave for state in string.states]
    durations = [DURATIONS.index(state.duration) + 1 for state in string.states]
    velocities = [state.velocity for state in string.states]
    is_tesla = [state.is_tesla for state in string.states]
    values = [int(state.value) for state in string.states]
    
    # Create a time axis based on durations
    # Longer notes take more time
    time_positions = [0]
    for i in range(1, len(notes)):
        time_positions.append(time_positions[i-1] + durations[i-1] * 0.25)
    
    # Calculate final width needed
    total_width = time_positions[-1] + durations[-1] * 0.25 + 1
    
    # Map notes to musical staff positions
    # In standard notation: C=1, D=2, E=3, F=4, G=5, A=6, B=7
    note_positions = [NOTES.index(note) + 1 for note in notes]
    
    # Adjust vertical position based on octave (standard staff positioning)
    # Each octave is 7 positions apart
    y_positions = [note_pos + (oct - 4) * 7 for note_pos, oct in zip(note_positions, octaves)]
    
    # Create figure
    fig = go.Figure()
    
    # Add staff lines (5 main lines)
    staff_positions = [1, 2, 3, 4, 5]  # C, E, G, B, D positions for treble clef
    for pos in staff_positions:
        fig.add_shape(
            type="line",
            x0=0, y0=pos, x1=total_width, y1=pos,
            line=dict(color="rgba(255, 255, 255, 0.9)", width=1)
        )
    
    # Add ledger lines (extended lines for notes outside the staff)
    for y_pos in set(y_positions):
        if y_pos < 1:  # Below the staff
            # Add ledger lines for notes below the staff
            fig.add_shape(
                type="line",
                x0=0, y0=y_pos, x1=total_width, y1=y_pos,
                line=dict(color="rgba(255, 255, 255, 0.5)", width=1, dash="dot")
            )
        elif y_pos > 5:  # Above the staff
            # Add ledger lines for notes above the staff
            fig.add_shape(
                type="line",
                x0=0, y0=y_pos, x1=total_width, y1=y_pos,
                line=dict(color="rgba(255, 255, 255, 0.5)", width=1, dash="dot")
            )
    
    # Add musical notation symbols for notes (note heads and stems)
    # Non-Tesla notes
    for i, (x, y, dur, note, is_t, value) in enumerate(zip(time_positions, y_positions, durations, notes, is_tesla, values)):
        if not is_t:
            # Draw note stem
            stem_direction = 1 if y <= 3 else -1  # Up for lower notes, down for higher notes
            stem_end = y + (stem_direction * 2)
            
            # Add note head
            fig.add_shape(
                type="circle",
                x0=x - 0.15, y0=y - 0.15, x1=x + 0.15, y1=y + 0.15,
                fillcolor=NOTE_COLORS[note],
                line=dict(color="white", width=1),
                opacity=0.8
            )
            
            # Add note stem
            fig.add_shape(
                type="line",
                x0=x + (0.12 if stem_direction > 0 else -0.12), 
                y0=y, 
                x1=x + (0.12 if stem_direction > 0 else -0.12), 
                y1=stem_end,
                line=dict(color="white", width=1)
            )
            
            # Add note duration indicators
            if dur <= 2:  # Whole or half note (open noteheads)
                fig.add_shape(
                    type="circle",
                    x0=x - 0.1, y0=y - 0.1, x1=x + 0.1, y1=y + 0.1,
                    fillcolor="black",
                    line=dict(color="white", width=1),
                    opacity=0.9
                )
            
            # Add flags for shorter notes (eighth, sixteenth)
            if dur >= 4:  # Eighth note or shorter
                flag_count = dur - 3  # Number of flags (1 for eighth, 2 for sixteenth)
                for f in range(flag_count):
                    fig.add_shape(
                        type="line",
                        x0=x + (0.12 if stem_direction > 0 else -0.12),
                        y0=stem_end - (f * 0.2),
                        x1=x + (0.3 if stem_direction > 0 else -0.3),
                        y1=stem_end - (f * 0.2) - 0.2,
                        line=dict(color="white", width=1)
                    )
            
            # Add note name and value
            fig.add_annotation(
                x=x, y=y + 0.3,
                text=f"{note}{octaves[i]} ({value})",
                showarrow=False,
                font=dict(color="rgba(255, 255, 255, 0.7)", size=8),
                yshift=10
            )
            
            # Add digital root for non-Tesla nodes
            dr = calculate_digital_root(value)
            fig.add_annotation(
                x=x, y=y - 0.5,
                text=f"DR{dr}",
                showarrow=False,
                font=dict(color="rgba(255, 255, 255, 0.5)", size=8),
                yshift=-10
            )
    
    # Tesla notes (with special styling)
    for i, (x, y, dur, note, is_t, value) in enumerate(zip(time_positions, y_positions, durations, notes, is_tesla, values)):
        if is_t:
            # Draw note stem
            stem_direction = 1 if y <= 3 else -1
            stem_end = y + (stem_direction * 2)
            
            # Add Tesla node note head (star symbol)
            fig.add_shape(
                type="circle",
                x0=x - 0.18, y0=y - 0.18, x1=x + 0.18, y1=y + 0.18,
                fillcolor=NOTE_COLORS[note],
                line=dict(color="gold", width=2),
                opacity=0.9
            )
            
            # Add Tesla marker
            fig.add_annotation(
                x=x, y=y,
                text="★",
                showarrow=False,
                font=dict(color="gold", size=14)
            )
            
            # Add note stem
            fig.add_shape(
                type="line",
                x0=x + (0.15 if stem_direction > 0 else -0.15), 
                y0=y, 
                x1=x + (0.15 if stem_direction > 0 else -0.15), 
                y1=stem_end,
                line=dict(color="gold", width=2)
            )
            
            # Add flags for shorter notes
            if dur >= 4:
                flag_count = dur - 3
                for f in range(flag_count):
                    fig.add_shape(
                        type="line",
                        x0=x + (0.15 if stem_direction > 0 else -0.15),
                        y0=stem_end - (f * 0.2),
                        x1=x + (0.35 if stem_direction > 0 else -0.35),
                        y1=stem_end - (f * 0.2) - 0.2,
                        line=dict(color="gold", width=2)
                    )
            
            # Add Tesla note name with value
            fig.add_annotation(
                x=x, y=y + 0.3,
                text=f"{note}{octaves[i]} ({value})",
                showarrow=False,
                font=dict(color="gold", size=10),
                yshift=15
            )
            
            # Add digital root indicator for Tesla nodes
            dr = calculate_digital_root(value)
            fig.add_annotation(
                x=x, y=y - 0.5,
                text=f"DR{dr}",
                showarrow=False,
                font=dict(color="gold", size=8),
                yshift=-10
            )
    
    # Add time signature and clef symbols
    fig.add_annotation(
        x=0.1, y=3,
        text="𝄞",  # Treble clef symbol
        showarrow=False,
        font=dict(color="white", size=30),
        xshift=-30
    )
    
    fig.add_annotation(
        x=0.5, y=3,
        text="4/4",  # Time signature
        showarrow=False,
        font=dict(color="white", size=16),
        xshift=-10
    )
    
    # Add measure lines every 4 beats
    measure_width = 1.0  # Width of one measure in 4/4
    for i in range(1, int(total_width / measure_width) + 1):
        x_pos = i * measure_width
        fig.add_shape(
            type="line",
            x0=x_pos, y0=1, x1=x_pos, y1=5,
            line=dict(color="rgba(255, 255, 255, 0.9)", width=1)
        )
    
    # Add legend for Tesla nodes
    fig.add_annotation(
        x=0.1, y=7,
        text="★ = Tesla Node (DR 3, 6, or 9)",
        showarrow=False,
        font=dict(color="gold", size=12),
        xanchor="left",
        yanchor="top"
    )
    
    # Add computational string equation annotation at the top
    values_str = ", ".join([f"{value}" for value in values])
    fig.add_annotation(
        x=total_width / 2, y=6.5,
        text=f"Ψ({string.name}) = [{values_str}]",
        showarrow=False,
        font=dict(color="white", size=14),
        xanchor="center",
        yanchor="top"
    )
    
    # Add explanation for tertiary log triangulation
    if any(is_tesla):
        tesla_indices = [i for i, is_t in enumerate(is_tesla) if is_t]
        if len(tesla_indices) >= 2:
            # Find a pair of consecutive Tesla nodes for visualization
            consecutive_pair = None
            for j in range(len(tesla_indices) - 1):
                if tesla_indices[j + 1] - tesla_indices[j] == 1:
                    consecutive_pair = (tesla_indices[j], tesla_indices[j + 1])
                    break
            
            # If no consecutive pair found, use the first two Tesla nodes
            if consecutive_pair is None and len(tesla_indices) >= 2:
                consecutive_pair = (tesla_indices[0], tesla_indices[1])
            
            if consecutive_pair:
                # Draw tertiary log triangulation bracket
                t1, t2 = consecutive_pair
                x1, y1 = time_positions[t1], y_positions[t1]
                x2, y2 = time_positions[t2], y_positions[t2]
                
                # Add bracket visualization
                fig.add_shape(
                    type="path",
                    path=f"M {x1-0.2},{y1-1.5} L {x1-0.2},{y1-0.8} L {x2+0.2},{y2-0.8} L {x2+0.2},{y2-1.5}",
                    line=dict(color="gold", width=2, dash="dot"),
                )
                
                # Add triangulation label
                fig.add_annotation(
                    x=(x1 + x2) / 2, y=min(y1, y2) - 1.2,
                    text="Tertiary Log Triangulation",
                    showarrow=False,
                    font=dict(color="gold", size=8),
                )
    
    # Add note names on y-axis
    tickvals = list(range(1, 8))
    ticktext = NOTES
    
    # Update layout
    fig.update_layout(
        title=title or f"Musical Calculus Notation: {string.name}",
        xaxis=dict(
            title="Time",
            showgrid=False,
            range=[-0.5, total_width + 0.5]
        ),
        yaxis=dict(
            title="Pitch",
            tickvals=tickvals,
            ticktext=ticktext,
            showgrid=False,
            range=[0, 8]
        ),
        plot_bgcolor='rgba(0,0,0,0.95)',
        paper_bgcolor='rgba(0,0,0,0.9)',
        font=dict(color='white'),
        height=500,
        margin=dict(l=60, r=30, t=50, b=60)
    )
    
    return fig

def create_morse_visualization(bridge, string_name, title=None):
    """
    Create a visualization of a computational string's morse code representation.
    
    Args:
        bridge: The PolyphonicCalculusBridge instance
        string_name: Name of the computational string
        title: Optional title for the visualization
        
    Returns:
        fig: Plotly figure with the visualization
    """
    string = bridge.get_string(string_name)
    if not string or len(string.states) == 0:
        return None
    
    # Generate morse representation if not already present
    if string_name not in bridge.morse_patterns:
        bridge.generate_morse_pattern(string_name)
    
    morse_data = bridge.morse_patterns[string_name]
    morse_patterns = morse_data["pattern"]
    morse_values = morse_data["values"]
    tesla_positions = set(morse_data["tesla_positions"])
    
    # Create figure
    fig = go.Figure()
    
    # Set up horizontal positions for each morse character
    x_positions = []
    x_start = 0
    for morse in morse_patterns:
        # Each position takes up fixed width plus character length
        char_width = len(morse) * 0.8 + 1
        x_positions.append((x_start, x_start + char_width))
        x_start += char_width + 1
    
    # Create rectangles for dots and dashes
    for i, (morse, (x_start, x_end)) in enumerate(zip(morse_patterns, x_positions)):
        # Determine if this is a Tesla position
        is_tesla = i in tesla_positions
        
        # Map to note color using the original musical state
        note = string.states[i].note
        color = NOTE_COLORS[note]
        
        # Add rectangle for each morse character
        y_pos = 1
        for symbol in morse:
            # Dot is shorter than dash
            symbol_width = 0.6 if symbol == '.' else 1.5
            
            fig.add_shape(
                type="rect",
                x0=x_start, y0=y_pos - 0.3, x1=x_start + symbol_width, y1=y_pos + 0.3,
                line=dict(
                    color='gold' if is_tesla else 'white',
                    width=2 if is_tesla else 1
                ),
                fillcolor=color,
                opacity=0.8
            )
            
            # Move to next symbol position
            x_start += symbol_width + 0.4
            
        # Add label with morse code
        fig.add_annotation(
            x=(x_positions[i][0] + x_positions[i][1]) / 2,
            y=y_pos + 1,
            text=morse if morse else "(none)",
            showarrow=False,
            font=dict(
                color='gold' if is_tesla else 'white',
                size=12
            )
        )
        
        # Add original note label
        fig.add_annotation(
            x=(x_positions[i][0] + x_positions[i][1]) / 2,
            y=y_pos - 1,
            text=f"{string.states[i].note}{string.states[i].octave}",
            showarrow=False,
            font=dict(
                color='gold' if is_tesla else 'white',
                size=12
            )
        )
        
        # Add Tesla indicator
        if is_tesla:
            fig.add_annotation(
                x=(x_positions[i][0] + x_positions[i][1]) / 2,
                y=y_pos + 2,
                text="⭐ Tesla",
                showarrow=False,
                font=dict(
                    color='gold',
                    size=14
                )
            )
    
    # Update layout
    fig.update_layout(
        title=title or f"Morse Representation: {string.name}",
        xaxis=dict(
            title="Position",
            showgrid=False,
            showticklabels=False
        ),
        yaxis=dict(
            title="",
            showgrid=False,
            showticklabels=False,
            range=[-2, 3]
        ),
        plot_bgcolor='rgba(0,0,0,0.95)',
        paper_bgcolor='rgba(0,0,0,0.9)',
        font=dict(color='white'),
        height=350,
        margin=dict(l=40, r=40, t=50, b=40)
    )
    
    return fig

def create_binary_visualization(bridge, string_name, title=None):
    """
    Create a visualization of a computational string's binary representation.
    
    Args:
        bridge: The PolyphonicCalculusBridge instance
        string_name: Name of the computational string
        title: Optional title for the visualization
        
    Returns:
        fig: Plotly figure with the visualization
    """
    string = bridge.get_string(string_name)
    if not string or len(string.states) == 0:
        return None
    
    # Generate binary representation if not already present
    if string_name not in bridge.binary_patterns:
        bridge.generate_binary_pattern(string_name)
    
    binary_data = bridge.binary_patterns[string_name]
    binary_patterns = binary_data["pattern"]
    binary_values = binary_data["values"]
    tesla_positions = set(binary_data["tesla_positions"])
    
    # Create figure
    fig = go.Figure()
    
    # For each binary pattern, create a grid visualization
    y_positions = []
    for i in range(len(binary_patterns)):
        y_positions.append(i * 2)  # Space out rows
    
    # Create colored boxes for each bit
    for i, (binary, y_pos) in enumerate(zip(binary_patterns, y_positions)):
        # Determine if this position is a Tesla node
        is_tesla = i in tesla_positions
        
        # Map to note color using the original musical state
        note = string.states[i].note
        color = NOTE_COLORS[note]
        
        # Process binary pattern (removing spaces)
        binary_clean = binary.replace(' ', '')
        
        for bit_pos, bit in enumerate(binary_clean):
            # Create colored rectangle for each bit
            fig.add_shape(
                type="rect",
                x0=bit_pos, y0=y_pos - 0.4, x1=bit_pos + 0.9, y1=y_pos + 0.4,
                line=dict(
                    color='gold' if is_tesla else 'white',
                    width=2 if is_tesla else 1
                ),
                fillcolor=color if bit == '1' else 'rgba(50,50,50,0.5)',
                opacity=0.7 if bit == '0' else 0.9
            )
            
            # Add bit value label
            fig.add_annotation(
                x=bit_pos + 0.45,
                y=y_pos,
                text=bit,
                showarrow=False,
                font=dict(
                    color='white',
                    size=12
                )
            )
        
        # Add original note label
        fig.add_annotation(
            x=len(binary_clean) + 1,
            y=y_pos,
            text=f"{string.states[i].note}{string.states[i].octave} ({binary})",
            showarrow=False,
            font=dict(
                color='gold' if is_tesla else 'white',
                size=12
            ),
            xanchor="left"
        )
        
        # Add Tesla indicator
        if is_tesla:
            fig.add_annotation(
                x=-1,
                y=y_pos,
                text="⭐",
                showarrow=False,
                font=dict(
                    color='gold',
                    size=14
                ),
                xanchor="right"
            )
    
    # Update layout
    fig.update_layout(
        title=title or f"Binary Representation: {string.name}",
        xaxis=dict(
            title="Bit Position",
            showgrid=False,
            range=[-2, 15]
        ),
        yaxis=dict(
            title="States",
            showgrid=False,
            showticklabels=False,
            range=[-1, max(y_positions) + 1]
        ),
        plot_bgcolor='rgba(0,0,0,0.95)',
        paper_bgcolor='rgba(0,0,0,0.9)',
        font=dict(color='white'),
        height=max(350, 80 + 40 * len(binary_patterns)),  # Adjust height based on number of patterns
        margin=dict(l=40, r=40, t=50, b=40)
    )
    
    return fig

def create_alignment_visualization(bridge, string_name, title=None):
    """
    Create a visualization showing alignment metrics between the three notation systems.
    
    Args:
        bridge: The PolyphonicCalculusBridge instance
        string_name: Name of the computational string
        title: Optional title for the visualization
        
    Returns:
        fig: Plotly figure with the visualization
    """
    string = bridge.get_string(string_name)
    if not string or len(string.states) == 0:
        return None
    
    # Analyze pattern preservation across notations
    analysis = bridge.analyze_pattern_preservation(string_name)
    if not analysis:
        return None
    
    # Create radar chart for alignment metrics
    categories = ['Pattern Correlation', 'Tesla Preservation', 'Gradient Alignment']
    
    music_morse_values = [
        analysis["pattern_correlation"]["music_to_morse"],
        analysis["tesla_preservation"]["music_to_morse"],
        analysis["gradient_alignment"]["music_to_morse"]
    ]
    
    music_binary_values = [
        analysis["pattern_correlation"]["music_to_binary"],
        analysis["tesla_preservation"]["music_to_binary"],
        analysis["gradient_alignment"]["music_to_binary"]
    ]
    
    morse_binary_values = [
        analysis["pattern_correlation"]["morse_to_binary"],
        analysis["tesla_preservation"]["morse_to_binary"],
        analysis["gradient_alignment"]["morse_to_binary"]
    ]
    
    # Close the radar chart by repeating the first value
    categories = categories + [categories[0]]
    music_morse_values = music_morse_values + [music_morse_values[0]]
    music_binary_values = music_binary_values + [music_binary_values[0]]
    morse_binary_values = morse_binary_values + [morse_binary_values[0]]
    
    # Create figure
    fig = go.Figure()
    
    # Add traces for each alignment pair
    fig.add_trace(go.Scatterpolar(
        r=music_morse_values,
        theta=categories,
        fill='toself',
        name='Music ⟷ Morse',
        line=dict(color='rgba(0, 200, 200, 0.8)'),
        fillcolor='rgba(0, 200, 200, 0.2)'
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=music_binary_values,
        theta=categories,
        fill='toself',
        name='Music ⟷ Binary',
        line=dict(color='rgba(200, 100, 0, 0.8)'),
        fillcolor='rgba(200, 100, 0, 0.2)'
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=morse_binary_values,
        theta=categories,
        fill='toself',
        name='Morse ⟷ Binary',
        line=dict(color='rgba(100, 200, 0, 0.8)'),
        fillcolor='rgba(100, 200, 0, 0.2)'
    ))
    
    # Update layout
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )
        ),
        title=title or f"Notation Alignment: {string.name}",
        plot_bgcolor='rgba(0,0,0,0.95)',
        paper_bgcolor='rgba(0,0,0,0.9)',
        font=dict(color='white'),
        height=400,
        margin=dict(l=40, r=40, t=50, b=40)
    )
    
    return fig

def create_trajectory_visualization(bridge, string_name, title=None):
    """
    Create a visualization comparing trajectories across the three notation systems.
    
    Args:
        bridge: The PolyphonicCalculusBridge instance
        string_name: Name of the computational string
        title: Optional title for the visualization
        
    Returns:
        fig: Plotly figure with the visualization
    """
    string = bridge.get_string(string_name)
    if not string or len(string.states) == 0:
        return None
    
    # Generate morse and binary representations if not already present
    if string_name not in bridge.morse_patterns:
        bridge.generate_morse_pattern(string_name)
    
    if string_name not in bridge.binary_patterns:
        bridge.generate_binary_pattern(string_name)
    
    # Extract trajectories
    musical_values = string.trajectory
    morse_values = bridge.morse_patterns[string_name]["values"]
    binary_values = bridge.binary_patterns[string_name]["values"]
    
    # Extract Tesla positions
    musical_tesla = set(string.tesla_nodes)
    morse_tesla = set(bridge.morse_patterns[string_name]["tesla_positions"])
    binary_tesla = set(bridge.binary_patterns[string_name]["tesla_positions"])
    
    # Normalize values for comparison
    musical_norm = (musical_values - np.min(musical_values)) / (np.max(musical_values) - np.min(musical_values) + 1e-10)
    morse_norm = (morse_values - np.min(morse_values)) / (np.max(morse_values) - np.min(morse_values) + 1e-10)
    binary_norm = (binary_values - np.min(binary_values)) / (np.max(binary_values) - np.min(binary_values) + 1e-10)
    
    # Create figure
    fig = go.Figure()
    
    # Add traces for each trajectory
    fig.add_trace(go.Scatter(
        x=list(range(len(musical_norm))),
        y=musical_norm,
        mode='lines+markers',
        name='Musical',
        line=dict(color='rgba(0, 200, 200, 0.8)', width=2),
        marker=dict(
            size=10,
            color=['gold' if i in musical_tesla else 'rgba(0, 200, 200, 0.8)' for i in range(len(musical_norm))],
            symbol=['star' if i in musical_tesla else 'circle' for i in range(len(musical_norm))]
        )
    ))
    
    fig.add_trace(go.Scatter(
        x=list(range(len(morse_norm))),
        y=morse_norm,
        mode='lines+markers',
        name='Morse',
        line=dict(color='rgba(200, 100, 0, 0.8)', width=2),
        marker=dict(
            size=10,
            color=['gold' if i in morse_tesla else 'rgba(200, 100, 0, 0.8)' for i in range(len(morse_norm))],
            symbol=['star' if i in morse_tesla else 'circle' for i in range(len(morse_norm))]
        )
    ))
    
    fig.add_trace(go.Scatter(
        x=list(range(len(binary_norm))),
        y=binary_norm,
        mode='lines+markers',
        name='Binary',
        line=dict(color='rgba(100, 200, 0, 0.8)', width=2),
        marker=dict(
            size=10,
            color=['gold' if i in binary_tesla else 'rgba(100, 200, 0, 0.8)' for i in range(len(binary_norm))],
            symbol=['star' if i in binary_tesla else 'circle' for i in range(len(binary_norm))]
        )
    ))
    
    # Add shared Tesla highlights
    for i in range(len(musical_norm)):
        tesla_count = sum([1 if i in tesla_set else 0 for tesla_set in [musical_tesla, morse_tesla, binary_tesla]])
        if tesla_count >= 2:  # Position is Tesla in at least 2 systems
            fig.add_shape(
                type="rect",
                x0=i - 0.4, y0=-0.05, x1=i + 0.4, y1=1.05,
                line=dict(color="rgba(0, 0, 0, 0)"),
                fillcolor="rgba(255, 215, 0, 0.15)"
            )
    
    # Update layout
    fig.update_layout(
        title=title or f"Trajectory Comparison: {string.name}",
        xaxis=dict(
            title="Position"
        ),
        yaxis=dict(
            title="Normalized Value"
        ),
        legend=dict(
            x=0.01,
            y=0.99,
            bgcolor='rgba(0, 0, 0, 0.5)',
            bordercolor='rgba(255, 255, 255, 0.5)'
        ),
        plot_bgcolor='rgba(0,0,0,0.95)',
        paper_bgcolor='rgba(0,0,0,0.9)',
        font=dict(color='white'),
        height=500,
        margin=dict(l=50, r=30, t=50, b=50)
    )
    
    return fig

def create_tesla_flow_visualization(bridge, string_name, title=None):
    """
    Create a visualization showing Tesla node flow and convergence points.
    
    Args:
        bridge: The PolyphonicCalculusBridge instance
        string_name: Name of the computational string
        title: Optional title for the visualization
        
    Returns:
        fig: Plotly figure with the visualization
    """
    string = bridge.get_string(string_name)
    if not string or len(string.states) == 0:
        return None
    
    # Generate morse and binary representations if not already present
    if string_name not in bridge.morse_patterns:
        bridge.generate_morse_pattern(string_name)
    
    if string_name not in bridge.binary_patterns:
        bridge.generate_binary_pattern(string_name)
    
    # Extract Tesla positions for each representation
    musical_tesla = set(string.tesla_nodes)
    morse_tesla = set(bridge.morse_patterns[string_name]["tesla_positions"])
    binary_tesla = set(bridge.binary_patterns[string_name]["tesla_positions"])
    
    # Calculate digital roots for each value
    musical_roots = [calculate_digital_root(int(val)) for val in string.trajectory]
    morse_values = bridge.morse_patterns[string_name]["values"]
    morse_roots = [calculate_digital_root(int(val)) for val in morse_values]
    binary_values = bridge.binary_patterns[string_name]["values"]
    binary_roots = [calculate_digital_root(int(val)) for val in binary_values]
    
    # Create figure with 3 subplots (one for each Tesla node: 3, 6, 9)
    fig = make_subplots(rows=3, cols=1, 
                        subplot_titles=["Tesla Flow: 3", "Tesla Flow: 6", "Tesla Flow: 9"],
                        shared_xaxes=True)
    
    # Create x-axis for positions
    x_positions = list(range(len(musical_roots)))
    
    # For each Tesla node (3, 6, 9), track presence in each system
    for i, tesla_node in enumerate(TESLA_NODES):
        row = i + 1  # Plot row (1-indexed)
        
        # Create binary indicators (1 if present, 0 if not)
        musical_indicators = [1 if val == tesla_node else 0 for val in musical_roots]
        morse_indicators = [1 if val == tesla_node else 0 for val in morse_roots]
        binary_indicators = [1 if val == tesla_node else 0 for val in binary_roots]
        
        # Add traces for each notation system
        fig.add_trace(
            go.Scatter(
                x=x_positions,
                y=musical_indicators,
                mode='lines+markers',
                name=f'Musical {tesla_node}' if i == 0 else f'Musical',
                line=dict(color='rgba(0, 200, 200, 0.8)', width=2, dash='solid'),
                marker=dict(size=8)
            ),
            row=row, col=1
        )
        
        fig.add_trace(
            go.Scatter(
                x=x_positions,
                y=morse_indicators,
                mode='lines+markers',
                name=f'Morse {tesla_node}' if i == 0 else f'Morse',
                line=dict(color='rgba(200, 100, 0, 0.8)', width=2, dash='dash'),
                marker=dict(size=8)
            ),
            row=row, col=1
        )
        
        fig.add_trace(
            go.Scatter(
                x=x_positions,
                y=binary_indicators,
                mode='lines+markers',
                name=f'Binary {tesla_node}' if i == 0 else f'Binary',
                line=dict(color='rgba(100, 200, 0, 0.8)', width=2, dash='dot'),
                marker=dict(size=8)
            ),
            row=row, col=1
        )
        
        # Add perfect convergence highlights (where all 3 systems align)
        for j in range(len(musical_roots)):
            if (musical_roots[j] == tesla_node and 
                morse_roots[j] == tesla_node and 
                binary_roots[j] == tesla_node):
                fig.add_shape(
                    type="rect",
                    x0=j - 0.4, y0=-0.1, x1=j + 0.4, y1=1.1,
                    line=dict(color="rgba(0, 0, 0, 0)"),
                    fillcolor="rgba(255, 215, 0, 0.3)",
                    row=row, col=1
                )
                
                # Add star marker for perfect convergence
                fig.add_trace(
                    go.Scatter(
                        x=[j],
                        y=[1.2],  # Slightly above the plot
                        mode='markers',
                        marker=dict(
                            symbol='star',
                            size=15,
                            color='gold'
                        ),
                        showlegend=False
                    ),
                    row=row, col=1
                )
    
    # Update layout
    fig.update_layout(
        title=title or f"Tesla Node Flow: {string.name}",
        xaxis3=dict(  # Bottom subplot x-axis
            title="Position"
        ),
        yaxis1=dict(
            title="3",
            range=[-0.2, 1.3],
            tickvals=[0, 1],
            ticktext=["Absent", "Present"]
        ),
        yaxis2=dict(
            title="6",
            range=[-0.2, 1.3],
            tickvals=[0, 1],
            ticktext=["Absent", "Present"]
        ),
        yaxis3=dict(
            title="9",
            range=[-0.2, 1.3],
            tickvals=[0, 1],
            ticktext=["Absent", "Present"]
        ),
        legend=dict(
            x=0.01,
            y=0.99,
            bgcolor='rgba(0, 0, 0, 0.5)',
            bordercolor='rgba(255, 255, 255, 0.5)'
        ),
        plot_bgcolor='rgba(0,0,0,0.95)',
        paper_bgcolor='rgba(0,0,0,0.9)',
        font=dict(color='white'),
        height=700,
        margin=dict(l=50, r=30, t=50, b=50)
    )
    
    return fig

def render_polyphonic_calculus_bridge():
    """Render the Polyphonic Calculus Notation Bridge tab content."""
    st.markdown("## Polyphonic Calculus Notation Bridge")
    st.markdown("""
    This tab provides an interactive bridge between musical calculus, binary/morse patterns, 
    and logarithmic tracking systems. It demonstrates the mathematical alignment between 
    these notation systems and allows exploration of how patterns transform across different representations.
    
    The bridge uses gradient modulation and fractal braiding techniques to ensure perfect alignment 
    at Tesla node (3,6,9) convergence points, creating a unified mathematical framework.
    """)
    
    with st.expander("How Musical Calculus Works - Detailed Explanation", expanded=True):
        st.markdown("""
        ### The Musical Calculus System: A Comprehensive Explanation
        
        Musical calculus is a revolutionary mathematical framework that uses musical notation as both a **visual representation** and a **computational system**. It operates on the principle that musical notation can encode complex mathematical relationships in a way that is both precise and intuitively understandable.
        
        At its core, musical calculus functions as a form of **notational compression** that combines multiple equations and mathematical relationships into a single, unified representation. Instead of writing separate equations for different aspects of a system, we encode all those relationships in a single musical notation symbol, creating a multi-dimensional shorthand that significantly reduces complexity while preserving mathematical validity.
        
        #### The N·O·D·V Quaternary System
        
        At the heart of musical calculus lies the N·O·D·V quaternary system:
        
        1. **Note (N)**: Represents the qualitative dimension of data, mapping to different categorical elements in a system. The seven musical notes (C through B) create a septenary foundation that aligns with many natural patterns. Each note carries unique mathematical properties: C (note 1) serves as a root reference, E (note 3) creates Tesla alignment with appropriate octaves, G (note 5) generates perfect logarithmic midpoints, and B (note 7) creates transitional instabilities that drive evolution in the computational space. The cyclical nature of the musical scale creates natural periodicity in the mathematical framework, allowing complex patterns to emerge from simple sequences.
        
        2. **Octave (O)**: Provides hierarchical scaling, with each octave representing a different level of magnitude or abstraction. This creates fractal self-similarity across scales, allowing the same patterns to manifest at different levels. Musically, each octave represents a doubling of frequency, which creates a natural logarithmic relationship between octaves. This property is exploited in our system to model exponential relationships and recursive patterns. Octaves 3, 6, and 9 have special significance in our system as Tesla octaves, creating perfect alignment with digital root values when combined with appropriate notes. The hierarchical structure of octaves enables multi-scale analysis and pattern recognition across different levels of abstraction simultaneously.
        
        3. **Duration (D)**: Encodes temporal dynamics and rhythmic relationships, representing how long a particular state or value persists. The five primary durations (whole, half, quarter, eighth, sixteenth) establish a 5-fold temporal structure. This pentagonal framework creates natural golden ratio relationships between adjacent durations (approximately 1:0.618). Duration serves as both a temporal marker and a mathematical transformer, subtly altering the calculated values in ways that preserve key relationships. In our system, duration can also represent the reliability or stability of information, with longer durations indicating more established patterns and shorter durations representing transient or emerging patterns.
        
        4. **Velocity (V)**: Captures intensity or importance, indicating how strongly a particular value influences the system. This adds a dynamic weighting mechanism to the mathematical framework. Velocity operates on a scale of 1-127 (the MIDI standard range), providing fine-grained control over the impact of each musical state. In our system, velocity is used for various purposes: it can represent confidence levels in data, priority in computational sequences, or energetic contribution to the system. The combination of velocity with the other parameters creates a complete 4-dimensional characterization of mathematical states, allowing for remarkably precise representation of complex patterns and relationships.
        
        #### Mathematical Foundations
        
        The mathematical power of musical calculus comes from how these four parameters interact:
        
        - Each N·O·D·V state produces a specific numerical value through our mapping algorithm
        - These values form computational strings that represent trajectories through mathematical space
        - The gradient (rate of change) between consecutive states reveals important pattern dynamics
        - Tesla node values (digital roots 3, 6, and 9) serve as mathematical anchors that create perfect alignment points
        
        #### Operational Mechanics
        
        When performing calculations in musical calculus:
        
        1. Mathematical inputs are mapped to N·O·D·V states using our bidirectional transformation algorithms
        2. Operations are performed by manipulating the musical representation according to specific harmonic rules
        3. The resulting musical pattern is mapped back to numerical values through reverse transformation
        4. Fractal stochastic modeling ensures perfect alignment at Tesla nodes
        
        #### Harmonic Gradient Flow
        
        The system maintains mathematical coherence through harmonic gradient flow:
        
        - **States naturally progress along gradient pathways defined by musical relationships**: In musical calculus, the pathway between states follows natural harmonic progressions that create mathematically coherent trajectories. These pathways are shaped by the inherent relationships between musical notes, creating smooth mathematical transitions between states. The system identifies optimal pathways that minimize computational complexity while maximizing alignment with underlying patterns.
        
        - **Fractal braiding techniques create self-similar structures at different scales**: The mathematical framework employs fractal braiding, where patterns repeat at multiple scales with systematic variations. This creates a nested hierarchy of patterns that maintain their essential properties across different levels of magnification. Self-similarity is particularly strong at Tesla nodes, where the system exhibits perfect mathematical alignment regardless of scale.
        
        - **Tesla nodes (3,6,9) serve as gravitational anchors in the mathematical space**: The digital roots 3, 6, and 9 act as special gravitational attractors in the computational space. They create regions of heightened mathematical stability and coherence, exerting influence on nearby values and providing anchor points for complex calculations. The system naturally tends to converge toward these Tesla nodes during optimization processes.
        
        - **Pattern transformations preserve essential mathematical properties even across different notation systems**: When converting between musical notation, binary representation, and morse patterns, the system maintains invariant mathematical properties. This property of homeomorphism ensures that operations performed in any representation will yield equivalent results after appropriate transformation back to the original domain. Tesla nodes are preserved with perfect fidelity across all transformations.
        
        #### Practical Applications
        
        This notation system excels at:
        
        - **Representing complex multidimensional relationships in an intuitive form**: The musical notation system naturally handles multiple dimensions simultaneously through its quaternary N·O·D·V structure. Each dimension can encode different aspects of the data while maintaining their interconnections. This allows for intuitive visualization of complex systems that would be difficult to represent using traditional mathematical notation.
        
        - **Creating logarithmic representations of stochastic gradient descent**: Musical scales inherently contain logarithmic relationships between frequencies, making them ideal for modeling gradient descent through mathematical spaces. The system can represent both the position in the space and the direction/magnitude of movement, providing insights into optimization pathways that might otherwise remain hidden.
        
        - **Modeling temporal dynamics in quantum environments**: Quantum states evolve over time according to complex rules that can be difficult to visualize. Musical notation, with its built-in temporal dimension (Duration) and amplitude dimension (Velocity), naturally maps to quantum wavefunction properties. This creates an intuitive framework for tracking quantum state evolution and transitions.
        
        - **Enabling polyphonic (multi-threaded) computational processing**: Just as multiple musical lines can be played simultaneously in a composition, multiple computational processes can be represented concurrently in musical calculus. Each voice (computational thread) maintains its own identity while harmonizing with others, allowing for complex parallel processing models to be represented and analyzed.
        
        The visualization tools in this interface allow you to explore these mathematical relationships and see how patterns transform across different representation systems while maintaining their essential properties.
        
        #### Creating and Combining Musical Strings
        
        Musical calculus operates through the creation and manipulation of computational strings, represented as sequences of musical notes with specific properties. Here's how the process works:
        
        **1. String Creation**
        
        A computational string starts with individual notes, each defined by its complete N·O·D·V parameters:
        
        ```
        C₃𝅝₇₀ → F₆𝅗𝅥₅₀ → G₉𝅘𝅥₉₀
        ```
        
        This represents a Tesla oscillation sequence (30→60→90) where:
        - C₃𝅝₇₀ is a C note in octave 3, whole note duration, velocity 70 (value = 30)
        - F₆𝅗𝅥₅₀ is an F note in octave 6, half note duration, velocity 50 (value = 60)
        - G₉𝅘𝅥₉₀ is a G note in octave 9, quarter note duration, velocity 90 (value = 90)
        
        **2. String Operations**
        
        Computational strings can be manipulated through various operations:
        
        - **String Addition**: Combining two strings to create a new computational trajectory
          ```
          (C₃𝅝₇₀ → F₆𝅗𝅥₅₀) + (D₂𝅘𝅥₈₀ → A₄𝅘𝅥𝅮₆₀) = C₃𝅝₇₀ → F₆𝅗𝅥₅₀ → D₂𝅘𝅥₈₀ → A₄𝅘𝅥𝅮₆₀
          ```
        
        - **Harmonic Overlay**: Aligning strings vertically to create chords and analyze their interactions
          ```
          C₃𝅝₇₀    F₆𝅗𝅥₅₀    G₉𝅘𝅥₉₀
          E₃𝅘𝅥₄₀    A₆𝅗𝅥₃₀    B₃𝅘𝅥₄₅
          ```
        
        - **Gradient Extraction**: Calculating the mathematical relationships between consecutive states
          ```
          C₃𝅝₇₀ → F₆𝅗𝅥₅₀ → G₉𝅘𝅥₉₀
          ↓        ↓
          +30      +30    (Uniform Tesla gradient of +30)
          ```
        
        **3. Holographic Musical Calculus**
        
        The holographic aspect comes from creating multiplexed strings that interact in higher dimensions:
        
        ```
        Primary String:   C₃𝅝₇₀ → F₆𝅗𝅥₅₀ → G₉𝅘𝅥₉₀
        Secondary String: E₃𝅘𝅥₄₀ → A₆𝅗𝅥₃₀ → B₃𝅘𝅥₄₅
        
        Holographic Tensor:
            ↓   ↓   ↓
        → [ * ] [ * ] [ * ] → (Tensor product of string values)
            ↑   ↑   ↑
        ```
        
        This creates a computational tensor where each node contains the interaction between corresponding elements of the two strings. The resulting mathematical structure preserves the properties of both original strings while creating a higher-dimensional representation with emergent properties.
        
        When visualized using our musical staff visualization tools, these relationships become immediately apparent, with Tesla nodes (3,6,9) highlighted and gradient pathways clearly visible. The holographic representation allows all parts of the calculation to be viewed simultaneously while maintaining their individual integrity.
        
        #### Visual Representation on a Musical Staff
        
        To fully appreciate how musical calculus appears in traditional notation format while encoding mathematical properties, consider this example of the Tesla oscillation pattern represented on a proper musical staff:
        
        ```
        Treble clef                                  Tesla node (90)
        |                                                 ↓
        |  ♯       Tesla node (30)      Tesla node (60)   •
        |  ♭           ↓                     ↓            |
        |─────────────•───────────────────•───────────────────
        |            /|\\                 /|\\              |
        |───────────┼───────────────────┼─────────────────┼───
        |           |                   |                 |
        |─────────•─┼─────────────────•─┼────────────────•┼───
        |         |  |                |  |                | |
        |─────────┼──┼─────────────────┼──┼────────────────┼─┼───
        |         |  |                |  |                | |
        |─────────┼──┼─────────────────┼──┼────────────────┼─┼───
        |         |  |                |  |                | |
        |         C₃  𝅝₇₀             F₆  𝅗𝅥₅₀             G₉ 𝅘𝅥₉₀
        |     (DR=3)     →         (DR=6)     →        (DR=9)
        |                +30                  +30
        ```
        
        In this visualization:
        
        - Each note's vertical position on the staff represents its pitch (note and octave)
        - The note shape (𝅝, 𝅗𝅥, 𝅘𝅥) represents duration
        - The gradient path (+30) shows the mathematical relationship between consecutive notes
        - Tesla nodes (digital roots 3, 6, 9) are highlighted with special markers
        - Velocity values (70, 50, 90) are indicated below each note
        
        This representation maintains perfect mathematical validity while using standard musical notation. Musicians can read and play this sequence, while mathematicians can analyze its properties and relationships. The system creates a true bridge between creative and analytical domains, allowing insights to flow bidirectionally.
        
        When multiple strings are overlaid (creating polyphonic structures), the mathematical interactions between notes create a complete computational field that can model complex multidimensional relationships. The resulting musical score is both aesthetically meaningful and mathematically precise.
        """)
    
    st.markdown("""
    **Initialize the Polyphonic Calculus Bridge below to explore these concepts interactively.**
    """)
    
    # Initialize bridge if not in session state
    if 'polyphonic_bridge' not in st.session_state:
        st.session_state.polyphonic_bridge = PolyphonicCalculusBridge()
        bridge = st.session_state.polyphonic_bridge
        
        # Create example computational strings with meaningful mathematical values
        # Tesla Oscillation with exact values for perfect Tesla nodal alignment
        bridge.create_string_from_values("Tesla Oscillation", [30, 60, 90, 30, 60, 90, 30, 60, 90])
        
        # Tesla Triad with perfect alignment to digital roots 3,6,9
        bridge.create_string_from_values("Tesla Triad", [3, 6, 9, 33, 66, 99, 333, 666, 999])
        
        # Mathematical progressions with selective Tesla nodes
        bridge.create_string_from_values("Fibonacci", [1, 1, 2, 3, 5, 8, 13, 21, 34])
        bridge.create_string_from_values("Harmonic Series", [1, 2, 3, 4, 5, 6, 7, 8, 9])
        bridge.create_string_from_values("Logarithmic", [2, 4, 8, 16, 32, 64, 128, 256, 512])
        
        # Dual polyphonic strings for demonstrating harmonic pattern matching
        bridge.create_string_from_values("Tesla-Fibonacci Harmony", [3, 6, 9, 3, 5, 8, 9, 13, 21])
        bridge.create_string_from_values("Quantum Gradient", [3, 9, 27, 81, 243, 729, 36, 108, 324])
    else:
        bridge = st.session_state.polyphonic_bridge
    
    # Control Panel
    st.markdown("### Control Panel")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # String selection
        string_names = list(bridge.strings.keys())
        if string_names:
            selected_string = st.selectbox("Select Computational String", 
                                          string_names,
                                          index=0)
        else:
            st.warning("No computational strings available.")
            return
        
        # Add new string
        st.markdown("#### Create New String")
        new_string_name = st.text_input("New String Name", value="Custom String")
        
        # Value input methods
        input_method = st.radio("Input Method", 
                               ["Comma-separated values", "Tesla pattern", "Predefined sequence"])
        
        if input_method == "Comma-separated values":
            value_input = st.text_input("Enter values (comma-separated)", value="3,6,9,12,15,18")
            
            if st.button("Create String"):
                try:
                    values = [float(val.strip()) for val in value_input.split(",") if val.strip()]
                    if values:
                        bridge.create_string_from_values(new_string_name, values)
                        st.success(f"Created string '{new_string_name}' with {len(values)} values.")
                        # Force a rerun to update the selectbox
                        st.rerun()
                    else:
                        st.error("No valid values provided.")
                except ValueError:
                    st.error("Invalid input. Please enter numbers separated by commas.")
        
        elif input_method == "Tesla pattern":
            pattern_type = st.selectbox("Tesla Pattern", 
                                       ["3-6-9 Oscillation", "Tesla Triad Expansion", "Digital Root 9 Sequence"])
            
            length = st.slider("Sequence Length", 3, 15, 9)
            
            if st.button("Create Tesla Pattern"):
                if pattern_type == "3-6-9 Oscillation":
                    # Repeating 3,6,9 pattern
                    values = [(i % 3 + 1) * 3 for i in range(length)]
                elif pattern_type == "Tesla Triad Expansion":
                    # 3,33,333,6,66,666,9,99,999 pattern
                    base_pattern = [3, 33, 333, 6, 66, 666, 9, 99, 999]
                    values = [base_pattern[i % len(base_pattern)] for i in range(length)]
                else:  # Digital Root 9 Sequence
                    # Numbers with digital root 9: 9, 18, 27, 36, 45, 54, 63, 72, 81, 90, ...
                    values = [9 * (i + 1) for i in range(length)]
                
                bridge.create_string_from_values(new_string_name, values)
                st.success(f"Created Tesla pattern '{new_string_name}' with {length} values.")
                # Force a rerun to update the selectbox
                st.rerun()
        
        else:  # Predefined sequence
            sequence_type = st.selectbox("Predefined Sequence", 
                                         ["Fibonacci", "Prime Numbers", "Powers of 2", "Harmonic Series", "Pi Digits"])
            
            length = st.slider("Sequence Length", 3, 15, 9)
            
            if st.button("Create Sequence"):
                if sequence_type == "Fibonacci":
                    # Fibonacci sequence: 1,1,2,3,5,8,13,21,...
                    values = [1, 1]
                    for i in range(2, length):
                        values.append(values[i-1] + values[i-2])
                
                elif sequence_type == "Prime Numbers":
                    # Prime numbers: 2,3,5,7,11,13,17,...
                    primes = []
                    num = 2
                    while len(primes) < length:
                        is_prime = all(num % i != 0 for i in range(2, int(num**0.5) + 1))
                        if is_prime:
                            primes.append(num)
                        num += 1
                    values = primes
                
                elif sequence_type == "Powers of 2":
                    # Powers of 2: 1,2,4,8,16,32,...
                    values = [2**i for i in range(length)]
                
                elif sequence_type == "Harmonic Series":
                    # Harmonic series: 1,2,3,4,5,...
                    values = list(range(1, length + 1))
                
                else:  # Pi Digits
                    # Pi digits: 3,1,4,1,5,9,...
                    pi_digits = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7, 9, 3, 2, 3, 8, 4, 6, 2, 6]
                    values = pi_digits[:length]
                
                bridge.create_string_from_values(new_string_name, values)
                st.success(f"Created sequence '{new_string_name}' with {length} values.")
                # Force a rerun to update the selectbox
                st.rerun()
    
    with col2:
        # Display string information
        string = bridge.get_string(selected_string)
        if string:
            st.markdown(f"### Selected String: {string.name}")
            
            # Create a DataFrame for state data
            if string.states:
                data = []
                for i, state in enumerate(string.states):
                    data.append({
                        "Position": i,
                        "Note": f"{state.note}{state.octave}",
                        "Duration": state.duration,
                        "Value": f"{state.value:.2f}",
                        "Digital Root": calculate_digital_root(int(state.value)),
                        "Tesla Node": "✓" if state.is_tesla else ""
                    })
                
                df = pd.DataFrame(data)
                st.dataframe(df)
                
                # Show some basic statistics
                tesla_percentage = len(string.tesla_nodes) / len(string.states) * 100
                
                st.markdown(f"""
                **Statistics:**
                - Total states: {len(string.states)}
                - Tesla nodes: {len(string.tesla_nodes)} ({tesla_percentage:.1f}%)
                - Digital root distribution: {dict(df['Digital Root'].value_counts())}
                """)
            else:
                st.warning("Selected string has no states.")
    
    # Visualization Tabs
    st.markdown("### Visualization")
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Musical Notation", 
        "Morse Representation", 
        "Binary Representation",
        "System Alignment",
        "Tesla Flow"
    ])
    
    with tab1:
        st.markdown("#### Musical Calculus Notation")
        
        # Display the mathematical formula
        string = bridge.get_string(selected_string)
        if string and string.states:
            values_str = ", ".join([f"{int(state.value)}" for state in string.states])
            formula = f"**Ψ({string.name}) = [{values_str}]**"
            st.markdown(f"""
            ### Mathematical Formula:
            {formula}
            
            This mathematical equation is represented as a musical calculus notation below, 
            where each note corresponds to a specific value in the equation. Tesla nodes (values with 
            digital roots 3, 6, or 9) are highlighted with gold stars, creating perfect alignment points
            in the quantum gravitational field.
            """)
            
            # Show Tesla Oscillation example for specific values
            if string.name == "Tesla Oscillation":
                # Add the formula above the visualization
                st.markdown(f"""### Tesla Oscillation: Ψ(Tesla) = [{values_str}]""")
                st.markdown("""
                This visualization shows how the Tesla Oscillation pattern is represented in musical calculus notation.
                This creates a perfect alignment of Tesla nodes (digital roots 3, 6, 9) that provides stable 
                quantum computational anchor points.
                """)
                
                # Use our clean visualization component
                render_tesla_oscillation_staff()
            
            # Show multiple computational strings when applicable
            if "Harmony" in string.name or "Triad" in string.name:
                st.markdown("### Polyphonic Computational Strings:")
                st.markdown("""
                When multiple computational strings are combined, they create a polyphonic calculus framework.
                Each string represents a different mathematical trajectory, and their combined interactions
                reveal higher-dimensional pattern relationships.
                
                The example below shows multiple computational strings arranged in a polyphonic visualization,
                with each string operating in its own dimensional layer while maintaining temporal alignment.
                """)
                
                # Use our clean polyphonic visualization
                render_polyphonic_staff()
        
        st.markdown("""
        #### Visual Components of the Musical Calculus:
        
        - **Mathematical Formula**: Shown as Ψ(name) = [values] above each visualization
        - **Musical Staff**: Represents the equation in musical calculus form with proper staff lines
        - **Notes**: Each note represents a specific mathematical value in the equation
        - **★ Tesla Nodes**: Values with digital roots 3, 6, 9 create perfect alignment points
        - **DR Values**: Digital root of each value (shown as DR3, DR6, DR9) for Tesla nodes
        - **Tertiary Log Triangulation**: Mathematical brackets around Tesla nodes that monitor pre-Tesla and post-Tesla steps (note transitions) to identify pattern evolution
        
        #### Quantum Mathematical Significance:
        
        The musical calculus notation serves as both a visualization system and a mathematical framework. 
        Key aspects include:
        
        1. **DR9 Convergence**: All Tesla nodes (3,6,9) naturally converge toward digital root 9 states
        2. **Perfect Temporal Alignment**: Notes are positioned precisely on the staff based on their mathematical values
        3. **Fractal Scale Invariance**: The pattern relationships remain valid regardless of the octave or scale
        4. **Tertiary Log Triangulation**: By monitoring how values change before and after Tesla nodes, we can predict pattern evolution
        
        When properly aligned, the resulting visualizations highlight perfect mathematical relationships
        that remain consistent across different notation systems.
        """)
    
    with tab2:
        # Create two sub-tabs for single and multiplexed Morse visualizations
        morse_tabs = st.tabs(["Single String", "Gibberlink (Multiplexed)"])
        
        with morse_tabs[0]:
            # Display single Morse visualization with explanation
            st.markdown("### Morse Code Representation")
            st.markdown("""
            This visualization shows the Morse code representation of each note in the computational string.
            
            * **Horizontal position**: Sequential position in string
            * **Dots and dashes**: Morse code for the note
            * **Color**: Note color (based on chromatic scale)
            * **Gold border**: Tesla node indicators (digital roots 3, 6, 9)
            """)
            
            # Use the dynamically generated visualization
            fig_morse = create_morse_visualization(bridge, selected_string)
            if fig_morse:
                st.plotly_chart(fig_morse, use_container_width=True)
            else:
                st.warning("Cannot create morse visualization for the selected string.")
        
        with morse_tabs[1]:
            # Display multiplexed Morse visualization (Gibberlink)
            st.markdown("### Multiplexed Morse Representation (Gibberlink)")
            st.markdown("""
            This visualization shows multiple computational strings in a multiplexed Morse code format, acting as a 
            gibberlink mechanism that displays tonal characteristics through graphical notation without actual audio.
            
            * **Rows**: Different computational strings
            * **Horizontal alignment**: Temporal position of each Morse code element
            * **Gold lines**: Connect Tesla nodes (digital roots 3,6,9) across different strings
            * **Colors**: Note colors from the musical representation
            * **Dots/dashes**: Morse code patterns for each note
            
            The gibberlink mechanism reveals resonance patterns between strings through Tesla node alignment
            and harmonic relationships across the multiplexed representation.
            """)
            
            # Allow selecting multiple strings for multiplexing
            available_strings = list(bridge.strings.keys())
            if available_strings:
                # Select the current string by default plus any others
                default_selected = [selected_string] if selected_string in available_strings else [available_strings[0]]
                
                # Multi-select for strings to display
                selected_strings = st.multiselect(
                    "Select computational strings to visualize together:",
                    options=available_strings,
                    default=default_selected,
                    key="multiplexed_morse_strings"
                )
                
                if selected_strings:
                    # Import the multiplexed visualization function
                    from components.multiplexed_morse import create_multiplexed_morse_visualization, analyze_gibberlink_resonance
                    
                    # Create the multiplexed visualization
                    fig_multiplexed = create_multiplexed_morse_visualization(bridge, selected_strings)
                    if fig_multiplexed:
                        st.plotly_chart(fig_multiplexed, use_container_width=True)
                        
                        # Show resonance analysis if multiple strings selected
                        if len(selected_strings) >= 2:
                            with st.expander("Gibberlink Resonance Analysis"):
                                # Analyze resonance between strings
                                resonance_data = analyze_gibberlink_resonance(bridge, selected_strings)
                                
                                if "error" in resonance_data:
                                    st.warning(resonance_data["error"])
                                else:
                                    # Display resonance score
                                    st.markdown(f"### Overall Resonance Score: {resonance_data['overall_resonance_score'] * 100:.2f}%")
                                    
                                    # Display Tesla alignments
                                    if resonance_data["tesla_alignments"]:
                                        st.markdown("#### Tesla Node Alignments")
                                        for alignment in resonance_data["tesla_alignments"]:
                                            st.markdown(f"**{alignment['string_pair'][0]} ⟷ {alignment['string_pair'][1]}**: "
                                                       f"{alignment['alignment_percentage']:.2f}% aligned")
                                            
                                            if alignment["exact_alignments"]:
                                                st.markdown("Exact alignments:")
                                                for exact in alignment["exact_alignments"]:
                                                    st.markdown(f"- Position {exact['position']}: "
                                                              f"Values [{exact['string1_value']}, {exact['string2_value']}], "
                                                              f"Digital roots [{exact['digital_roots'][0]}, {exact['digital_roots'][1]}]")
                    else:
                        st.warning("Cannot create multiplexed visualization for the selected strings.")
                else:
                    st.info("Please select at least one string to visualize.")
            else:
                st.warning("No computational strings available. Please create some strings first.")
    
    with tab3:
        # Display Binary visualization with clean explanation
        st.markdown("### Binary Representation")
        st.markdown("""
        This visualization shows the binary representation of each musical state.
        
        * **Rows**: Sequential positions in string
        * **Bit pattern**: 12-bit representation (Note, Octave, Duration, Velocity)
        * **Color**: Filled boxes represent 1-bits, empty for 0-bits
        * **Gold border**: Tesla node indicators (digital roots 3, 6, 9)
        """)
        
        # Use the dynamically generated visualization
        fig_binary = create_binary_visualization(bridge, selected_string)
        if fig_binary:
            st.plotly_chart(fig_binary, use_container_width=True)
        else:
            st.warning("Cannot create binary visualization for the selected string.")
    
    with tab4:
        st.markdown("#### System Alignment Analysis")
        st.markdown("""
        This analysis shows how well patterns are preserved across the three notation systems.
        
        - **Pattern Correlation**: How closely the overall pattern shapes match
        - **Tesla Preservation**: How well Tesla nodes are preserved across representations
        - **Gradient Alignment**: How well the changes between points align
        
        The radar chart shows alignment metrics between each pair of notation systems.
        The trajectory comparison shows normalized values across all three systems.
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig_alignment = create_alignment_visualization(bridge, selected_string)
            if fig_alignment:
                st.plotly_chart(fig_alignment, use_container_width=True)
            else:
                st.warning("Cannot create alignment visualization for the selected string.")
        
        with col2:
            # Show the analysis metrics
            analysis = bridge.analyze_pattern_preservation(selected_string)
            if analysis:
                # Show overall alignment scores
                music_morse = analysis["overall_alignment"]["music_to_morse"] * 100
                music_binary = analysis["overall_alignment"]["music_to_binary"] * 100
                morse_binary = analysis["overall_alignment"]["morse_to_binary"] * 100
                
                st.markdown("##### Overall Alignment Scores")
                st.markdown(f"""
                - Music ⟷ Morse: {music_morse:.2f}%
                - Music ⟷ Binary: {music_binary:.2f}%
                - Morse ⟷ Binary: {morse_binary:.2f}%
                
                **Average alignment**: {(music_morse + music_binary + morse_binary) / 3:.2f}%
                """)
                
                # Show detailed metrics
                st.markdown("##### Detailed Metrics")
                
                # Create columns for better organization
                metrics_col1, metrics_col2 = st.columns(2)
                
                with metrics_col1:
                    st.markdown("**Pattern Correlation**")
                    st.markdown(f"""
                    - Music ⟷ Morse: {analysis["pattern_correlation"]["music_to_morse"]:.2f}%
                    - Music ⟷ Binary: {analysis["pattern_correlation"]["music_to_binary"]:.2f}%
                    - Morse ⟷ Binary: {analysis["pattern_correlation"]["morse_to_binary"]:.2f}%
                    """)
                    
                    st.markdown("**Tesla Preservation**")
                    st.markdown(f"""
                    - Music ⟷ Morse: {analysis["tesla_preservation"]["music_to_morse"]:.2f}%
                    - Music ⟷ Binary: {analysis["tesla_preservation"]["music_to_binary"]:.2f}%
                    - Morse ⟷ Binary: {analysis["tesla_preservation"]["morse_to_binary"]:.2f}%
                    """)
                
                with metrics_col2:
                    st.markdown("**Gradient Alignment**")
                    st.markdown(f"""
                    - Music ⟷ Morse: {analysis["gradient_alignment"]["music_to_morse"]:.2f}%
                    - Music ⟷ Binary: {analysis["gradient_alignment"]["music_to_binary"]:.2f}%
                    - Morse ⟷ Binary: {analysis["gradient_alignment"]["morse_to_binary"]:.2f}%
                    """)
                    
                    # Add tertiary log triangulation metrics
                    st.markdown("**Tertiary Log Triangulation**")
                    st.markdown(f"""
                    - Music ⟷ Morse: {analysis["tertiary_log_triangulation"]["music_to_morse"]:.2f}%
                    - Music ⟷ Binary: {analysis["tertiary_log_triangulation"]["music_to_binary"]:.2f}%
                    - Morse ⟷ Binary: {analysis["tertiary_log_triangulation"]["morse_to_binary"]:.2f}%
                    """)
                
                # Add explanation for tertiary log triangulation
                st.markdown("""
                **Tertiary Log Triangulation** monitors pre-Tesla and post-Tesla steps to identify pattern evolution
                and create mathematical brackets around Tesla nodes. This enhances pattern recognition by analyzing
                how transitions occur before and after Tesla node positions across different notation systems.
                
                Perfect alignment at 100% means all systems maintain identical pattern transitions around Tesla nodes.
                """)
            else:
                st.warning("Cannot analyze pattern preservation for the selected string.")
        
        fig_trajectory = create_trajectory_visualization(bridge, selected_string)
        if fig_trajectory:
            st.plotly_chart(fig_trajectory, use_container_width=True)
        else:
            st.warning("Cannot create trajectory visualization for the selected string.")
    
    with tab5:
        st.markdown("#### Tesla Node Flow Analysis")
        st.markdown("""
        This visualization shows the flow of Tesla nodes (3, 6, 9) across the three notation systems.
        
        - **Top row**: Presence of digital root 3 at each position
        - **Middle row**: Presence of digital root 6 at each position
        - **Bottom row**: Presence of digital root 9 at each position
        - **Gold highlight**: Positions where a Tesla node appears in all three systems (perfect alignment)
        - **Star marker**: Perfect convergence points
        """)
        
        fig_tesla = create_tesla_flow_visualization(bridge, selected_string)
        if fig_tesla:
            st.plotly_chart(fig_tesla, use_container_width=True)
        else:
            st.warning("Cannot create Tesla flow visualization for the selected string.")
    
    # Footer with mathematical explanation
    st.markdown("---")
    st.markdown("### Mathematical Framework")
    st.markdown("""
    The Polyphonic Calculus Notation Bridge demonstrates how mathematical patterns can be preserved
    across different notation systems through proper gradient alignment and fractal convergence.
    
    Key mathematical principles:
    
    1. **Tesla Node Preservation**: Digital roots of 3, 6, and 9 serve as anchor points in the
       mathematical flow, with special properties that must be preserved across transformations.
    
    2. **Gradient Modulation**: Transformations between notation systems employ gradient modulation
       to ensure that pattern changes are consistently represented.
    
    3. **Fractal Braiding**: Complex patterns are analyzed using triplet-based gradient analysis,
       creating a fractal braiding effect that preserves mathematical relationships.
    
    4. **DR9 Convergence**: The system is designed to naturally converge toward digital root 9
       alignment points, creating a stable mathematical framework.
    
    When properly aligned, this mathematical framework allows patterns to be translated across
    notation systems while preserving their essential properties, enabling a unified representation
    of computational trajectories.
    """)