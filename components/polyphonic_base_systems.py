"""
Polyphonic Calculus Base Systems Module

This module implements an exploratory framework for analyzing different number base systems
for the musical calculus framework. It allows comparison between different bases (septenary,
decimal, duodecimal, vigesimal, etc.) and enables multiplexing of bases for specialized functions.

A key feature is the "injected code mechanics" system that uses deviated number base harmonics
as error correction tools to realign computational trajectories.
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import math
from components.polyphonic_calculus_bridge import calculate_digital_root, is_tesla_node

# Base system definitions
BASE_SYSTEMS = {
    "septenary": {
        "name": "Septenary (Base-7)",
        "base": 7,
        "digits": list(range(7)),
        "description": "Our standard musical calculus foundation, based on 7 notes (C through B)",
        "tesla_alignment": "Moderate (3 of 7 digits)",
        "fibonacci_resonance": "Low (positions 1, 3, 5 only)",
        "error_correction": "Standard"
    },
    "decimal": {
        "name": "Decimal (Base-10)",
        "base": 10,
        "digits": list(range(10)),
        "description": "Standard decimal system with 10 digits (0-9)",
        "tesla_alignment": "Strong (3 of 10 digits)",
        "fibonacci_resonance": "Moderate (positions 1, 2, 3, 5, 8)",
        "error_correction": "Good"
    },
    "duodecimal": {
        "name": "Duodecimal (Base-12)",
        "base": 12,
        "digits": list(range(10)) + ['A', 'B'],
        "description": "Musical harmony base with 12 semitones per octave",
        "tesla_alignment": "Strong (3 of 12 digits)",
        "fibonacci_resonance": "Moderate (positions 1, 2, 3, 5, 8)",
        "error_correction": "Very good"
    },
    "hexadecimal": {
        "name": "Hexadecimal (Base-16)",
        "base": 16,
        "digits": list(range(10)) + ['A', 'B', 'C', 'D', 'E', 'F'],
        "description": "Binary-compatible system with 16 digits",
        "tesla_alignment": "Moderate (3 of 16 digits)",
        "fibonacci_resonance": "Strong (positions 1, 2, 3, 5, 8, 13)",
        "error_correction": "Excellent"
    },
    "vigesimal": {
        "name": "Vigesimal (Base-20)",
        "base": 20,
        "digits": list(range(10)) + ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J'],
        "description": "Base-20 system with enhanced pattern capacity",
        "tesla_alignment": "Strong (multiple alignments)",
        "fibonacci_resonance": "Strong (positions 1, 2, 3, 5, 8, 13)",
        "error_correction": "Excellent"
    },
    "tetravigesimal": {
        "name": "Tetravigesimal (Base-24)",
        "base": 24,
        "digits": list(range(10)) + ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N'],
        "description": "Chromatic scale base with 24 quarter tones per octave",
        "tesla_alignment": "Very strong (3 complete DR9 cycles)",
        "fibonacci_resonance": "Perfect (all Fibonacci positions < 24)",
        "error_correction": "Superior"
    }
}

class BaseConverter:
    """
    Utility for converting between different number bases and analyzing properties.
    """
    @staticmethod
    def convert_to_base(decimal_num, base):
        """Convert a decimal number to another base."""
        if decimal_num == 0:
            return "0"
            
        digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        result = ""
        
        while decimal_num > 0:
            remainder = decimal_num % base
            result = digits[remainder] + result
            decimal_num //= base
            
        return result
    
    @staticmethod
    def convert_from_base(num_str, base):
        """Convert a number in a given base to decimal."""
        digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        result = 0
        
        for digit in num_str:
            result = result * base + digits.index(digit.upper())
            
        return result
    
    @staticmethod
    def digital_root_in_base(num, base):
        """Calculate the digital root of a number in a specific base."""
        if num == 0:
            return 0
            
        # Special case for base-10 (use our standard implementation)
        if base == 10:
            return calculate_digital_root(num)
            
        # For other bases, we do the calculation in that base
        num_in_base = BaseConverter.convert_to_base(num, base)
        
        while len(num_in_base) > 1:
            sum_of_digits = 0
            for digit in num_in_base:
                sum_of_digits += "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ".index(digit.upper())
            num_in_base = BaseConverter.convert_to_base(sum_of_digits, base)
            
        return "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ".index(num_in_base.upper())
    
    @staticmethod
    def is_tesla_node_in_base(num, base):
        """Check if a number is a Tesla node (digital root 3, 6, or 9) in a specific base."""
        # Calculate what the Tesla nodes are in this base
        tesla_nodes_in_base = []
        
        # We consider a number a Tesla node if its digital root is equivalent to
        # 3, 6, or 9 in decimal when proportionally mapped to the new base
        for tesla in [3, 6, 9]:
            # Map the Tesla node to the equivalent in the new base
            # For base 7, Tesla nodes would be [2, 4, 6] (closest proportional values)
            # For base 12, Tesla nodes would be [4, 7, 11] (similarly mapped)
            mapped_tesla = round(tesla * (base - 1) / 9)
            if mapped_tesla > 0 and mapped_tesla < base:  # Ensure it's within the base
                tesla_nodes_in_base.append(mapped_tesla)
        
        dr = BaseConverter.digital_root_in_base(num, base)
        return dr in tesla_nodes_in_base

class MusicalStateInBase:
    """A musical state with a specific number base system."""
    def __init__(self, note, octave, duration, velocity, base_system="septenary"):
        """Initialize a musical state in a specific base system."""
        self.note = note
        self.octave = octave
        self.duration = duration
        self.velocity = velocity
        self.base_system = base_system
        self.base = BASE_SYSTEMS[base_system]["base"]
        
        # Calculate numerical values in this base
        self.decimal_value = self._calculate_decimal_value()
        self.base_value = BaseConverter.convert_to_base(int(self.decimal_value), self.base)
        
        # Calculate properties
        self.digital_root = BaseConverter.digital_root_in_base(int(self.decimal_value), self.base)
        self.is_tesla = BaseConverter.is_tesla_node_in_base(int(self.decimal_value), self.base)
    
    def _calculate_decimal_value(self):
        """Calculate the decimal value based on musical parameters."""
        # This uses the same calculation as our standard system for consistency
        # We'll convert to the appropriate base afterwards
        note_values = {'C': 1, 'D': 2, 'E': 3, 'F': 4, 'G': 5, 'A': 6, 'B': 7}
        note_val = note_values.get(self.note, 1)
        octave_val = self.octave
        duration_values = {'whole': 1, 'half': 2, 'quarter': 3, 'eighth': 4, 'sixteenth': 5}
        duration_val = duration_values.get(self.duration, 3)
        velocity_val = self.velocity / 127.0  # Normalize to 0-1
        
        # Combined formula with special handling for Tesla nodes
        value = (note_val + (octave_val * 7) + (duration_val / 5) + velocity_val) * 10
        
        # Special Tesla alignments based on our standard system
        if self.note == 'C' and self.octave == 3:
            return 30  # Digital root 3
        elif self.note == 'F' and self.octave == 6:
            return 60  # Digital root 6
        elif self.note == 'G' and self.octave == 9:
            return 90  # Digital root 9
            
        return value
    
    def recalculate_in_base(self, new_base_system):
        """Recalculate this state's properties in a different base system."""
        new_state = MusicalStateInBase(
            self.note, 
            self.octave, 
            self.duration, 
            self.velocity, 
            new_base_system
        )
        return new_state

class MultiplexedBaseString:
    """
    A computational string that uses multiple number base systems.
    This enables specialized processing for different aspects of the computation.
    """
    def __init__(self, name, primary_base="septenary"):
        """Initialize a multiplexed base string with a name and primary base system."""
        self.name = name
        self.primary_base = primary_base
        self.states = []  # Each state has a specific base
        self.trajectory = []  # Decimal values for consistent tracking
        self.base_trajectories = {}  # Trajectories in each base system
        
        # Special tracking
        self.tesla_nodes = {}  # Tesla nodes in each base system
        self.error_events = []  # Points where error correction was applied
    
    def add_state(self, state, base_system=None):
        """
        Add a musical state to the string, optionally with a specific base system.
        If base_system is None, uses the primary base.
        """
        if base_system is None:
            base_system = self.primary_base
            
        # If the state isn't already in the right base, convert it
        if state.base_system != base_system:
            state = state.recalculate_in_base(base_system)
        
        # Add the state
        self.states.append(state)
        self.trajectory.append(state.decimal_value)
        
        # Update base-specific trajectories
        for base_name in BASE_SYSTEMS:
            if base_name not in self.base_trajectories:
                self.base_trajectories[base_name] = []
                self.tesla_nodes[base_name] = []
                
            # Calculate this state's value in this base
            base_state = state.recalculate_in_base(base_name)
            self.base_trajectories[base_name].append(base_state.decimal_value)
            
            # Track Tesla nodes in this base
            if base_state.is_tesla:
                self.tesla_nodes[base_name].append(len(self.states) - 1)
    
    def calculate_gradient(self, base_system=None):
        """Calculate the gradient in a specific base system or primary base if None."""
        if base_system is None:
            base_system = self.primary_base
            
        if base_system not in self.base_trajectories or len(self.base_trajectories[base_system]) < 2:
            return [0]
            
        return np.diff(self.base_trajectories[base_system])
    
    def apply_error_correction(self, position, target_base=None):
        """
        Apply error correction at a specific position by temporarily 
        switching to a base that aligns with Tesla nodes.
        
        This simulates the "injected code mechanics" concept by introducing
        deviated number base harmonics to realign trajectories.
        
        Args:
            position: The position where correction should be applied
            target_base: Optional target base to use for correction
            
        Returns:
            correction_result: Information about the correction
        """
        if position >= len(self.states) or position < 0:
            return {"success": False, "reason": "Position out of range"}
            
        # If we don't have a trajectory yet, can't correct
        if len(self.trajectory) <= position:
            return {"success": False, "reason": "No trajectory at this position"}
        
        # Current state in primary base
        current_state = self.states[position]
        current_value = self.trajectory[position]
        
        # Determine if we need correction - is this not a Tesla node?
        if current_state.is_tesla:
            return {"success": False, "reason": "Already a Tesla node, no correction needed"}
        
        # Find best base for correction if not specified
        if target_base is None:
            # Try each base and see which one would create a Tesla node
            best_base = None
            best_alignment = 0
            
            for base_name, base_info in BASE_SYSTEMS.items():
                # Skip current base
                if base_name == current_state.base_system:
                    continue
                    
                # Check if this state would be a Tesla node in this base
                test_state = current_state.recalculate_in_base(base_name)
                
                if test_state.is_tesla:
                    # Calculate how well this aligns with the trajectory
                    alignment = 1.0  # Base alignment score
                    
                    # If we have neighboring states, check if they maintain
                    # a sensible gradient
                    if position > 0 and position < len(self.states) - 1:
                        prev_gradient = self.trajectory[int(position)] - self.trajectory[int(position)-1]
                        next_gradient = self.trajectory[int(position)+1] - self.trajectory[int(position)]
                        
                        # The previous gradient in the new base
                        prev_base_state = self.states[int(position)-1].recalculate_in_base(base_name)
                        next_base_state = self.states[int(position)+1].recalculate_in_base(base_name)
                        
                        prev_base_gradient = test_state.decimal_value - prev_base_state.decimal_value
                        next_base_gradient = next_base_state.decimal_value - test_state.decimal_value
                        
                        # Calculate similarity between gradients
                        if prev_gradient != 0:
                            prev_ratio = prev_base_gradient / prev_gradient
                            alignment *= 1.0 / (abs(prev_ratio - 1.0) + 0.1)
                        
                        if next_gradient != 0:
                            next_ratio = next_base_gradient / next_gradient
                            alignment *= 1.0 / (abs(next_ratio - 1.0) + 0.1)
                    
                    # If this base gives better alignment, use it
                    if alignment > best_alignment:
                        best_alignment = alignment
                        best_base = base_name
            
            target_base = best_base
        
        # If we couldn't find a suitable base
        if target_base is None:
            return {"success": False, "reason": "No suitable base found for correction"}
        
        # Apply the correction
        corrected_state = current_state.recalculate_in_base(target_base)
        
        # Store the error event
        error_event = {
            "position": position,
            "original_base": current_state.base_system,
            "original_value": current_value,
            "correction_base": target_base,
            "corrected_value": corrected_state.decimal_value,
            "original_is_tesla": current_state.is_tesla,
            "corrected_is_tesla": corrected_state.is_tesla
        }
        
        self.error_events.append(error_event)
        
        # Replace the state at this position with the corrected one
        self.states[int(position)] = corrected_state
        self.trajectory[int(position)] = corrected_state.decimal_value
        
        # Update base trajectories
        for base_name in self.base_trajectories:
            recalc_state = corrected_state.recalculate_in_base(base_name)
            self.base_trajectories[base_name][int(position)] = recalc_state.decimal_value
            
            # Update Tesla nodes
            self.tesla_nodes[base_name] = [
                i for i, s in enumerate(self.states) 
                if s.recalculate_in_base(base_name).is_tesla
            ]
        
        return {
            "success": True, 
            "from_base": current_state.base_system,
            "to_base": target_base,
            "original_value": current_value,
            "corrected_value": corrected_state.decimal_value,
            "is_tesla_now": corrected_state.is_tesla
        }
    
    def calculate_metrics(self):
        """Calculate comparative metrics across all base systems."""
        metrics = {}
        
        for base_name in BASE_SYSTEMS:
            if len(self.states) == 0:
                metrics[base_name] = {
                    "tesla_percentage": 0,
                    "alignment_score": 0,
                    "gradient_stability": 0
                }
                continue
                
            # Calculate Tesla percentage in this base
            tesla_count = len([s for s in self.states if s.recalculate_in_base(base_name).is_tesla])
            tesla_percentage = (tesla_count / len(self.states)) * 100
            
            # Calculate gradient stability if possible
            gradient_stability = 0
            if len(self.states) >= 2:
                gradient = np.diff([s.recalculate_in_base(base_name).decimal_value for s in self.states])
                if np.std(gradient) > 0:
                    gradient_stability = 1.0 / np.std(gradient)
                else:
                    gradient_stability = float('inf')  # Perfect stability
            
            # Calculate alignment score - how well the base preserves mathematical patterns
            alignment_score = tesla_percentage / 100.0  # Base score from Tesla alignment
            
            # Check for Fibonacci patterns
            fibonacci_seq = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
            if len(self.states) >= 3:
                fib_pattern_matches = 0
                for i in range(len(self.states) - 2):
                    values = [s.recalculate_in_base(base_name).decimal_value for s in self.states[i:i+3]]
                    
                    # Check if these three values approximate Fibonacci ratios
                    if values[0] > 0 and values[1] > 0:
                        ratio1 = values[1] / values[0]
                        ratio2 = values[2] / values[1]
                        
                        # Golden ratio is approximately 1.618
                        if 1.5 < ratio1 < 1.7 and 1.5 < ratio2 < 1.7:
                            fib_pattern_matches += 1
                
                # Add to alignment score based on Fibonacci pattern matches
                alignment_score += 0.1 * (fib_pattern_matches / max(1, len(self.states) - 2))
            
            # Store metrics for this base
            metrics[base_name] = {
                "tesla_percentage": tesla_percentage,
                "gradient_stability": gradient_stability,
                "alignment_score": alignment_score,
                "tesla_nodes": len(self.tesla_nodes.get(base_name, [])),
                "base": BASE_SYSTEMS[base_name]["base"]
            }
        
        return metrics
    
    def to_dict(self):
        """Convert to dictionary for serialization."""
        return {
            "name": self.name,
            "primary_base": self.primary_base,
            "states": [{"note": s.note, "octave": s.octave, "duration": s.duration, 
                       "velocity": s.velocity, "base": s.base_system} for s in self.states],
            "metrics": self.calculate_metrics(),
            "error_events": self.error_events
        }

class PolyphonicBaseSystemBridge:
    """
    A bridge for exploring and comparing different number base systems
    for musical calculus.
    """
    def __init__(self):
        """Initialize the polyphonic base system bridge."""
        self.strings = {}  # Dictionary of multiplexed base strings
    
    def add_string(self, name, primary_base="septenary"):
        """Add a new multiplexed base string."""
        self.strings[name] = MultiplexedBaseString(name, primary_base)
        return self.strings[name]
    
    def get_string(self, name):
        """Get a multiplexed base string by name."""
        return self.strings.get(name)
    
    def create_state(self, note, octave, duration, velocity, base_system="septenary"):
        """Create a musical state in a specific base system."""
        return MusicalStateInBase(note, octave, duration, velocity, base_system)
    
    def create_string_from_notes(self, name, notes, primary_base="septenary"):
        """
        Create a computational string from a list of note specifications.
        
        Args:
            name: Name of the string
            notes: List of note dictionaries with note, octave, duration, velocity, and optional base
            primary_base: Primary base system for the string
            
        Returns:
            The created string
        """
        string = self.add_string(name, primary_base)
        
        for note_spec in notes:
            base = note_spec.get("base", primary_base)
            state = self.create_state(
                note_spec["note"],
                note_spec["octave"],
                note_spec["duration"],
                note_spec["velocity"],
                base
            )
            string.add_state(state, base)
            
        return string
    
    def create_string_from_values(self, name, values, primary_base="septenary", auto_correct=False):
        """
        Create a computational string from a list of numerical values.
        
        Args:
            name: Name of the string
            values: List of numerical values
            primary_base: Primary base system for the string
            auto_correct: Whether to automatically apply error correction
            
        Returns:
            The created string
        """
        string = self.add_string(name, primary_base)
        
        # Map values to musical states using the specified base
        for value in values:
            # Simple mapping of value to musical parameters
            # This follows the septenary system's logic but adapts to the specified base
            base_info = BASE_SYSTEMS[primary_base]
            base = base_info["base"]
            
            # Calculate note index within the base
            note_idx = int(value) % 7  # Always use 7 notes for consistency
            note = "CDEFGAB"[note_idx]
            
            # Calculate octave based on value magnitude
            octave = 1 + (int(value) // 10) % 7
            
            # Calculate duration based on value
            duration_idx = int(value) % 5
            duration = ["whole", "half", "quarter", "eighth", "sixteenth"][duration_idx]
            
            # Calculate velocity (0-127)
            velocity = min(127, max(1, int(value % 127) or 64))
            
            # Create the state
            state = self.create_state(note, octave, duration, velocity, primary_base)
            string.add_state(state)
        
        # Apply automatic error correction if requested
        if auto_correct:
            # Find positions that aren't Tesla nodes and correct them
            for i in range(len(string.states)):
                if not string.states[i].is_tesla:
                    string.apply_error_correction(i)
        
        return string
    
    def create_tesla_oscillation(self, name, primary_base="septenary", length=9):
        """Create a Tesla oscillation string in the specified base."""
        values = []
        for i in range(length):
            # Cycle through the Tesla nodes: 3, 6, 9
            tesla_val = [3, 6, 9][i % 3]
            # Multiply by 10 to create a stronger pattern
            values.append(tesla_val * 10)
        
        return self.create_string_from_values(name, values, primary_base)
    
    def create_fibonacci_string(self, name, primary_base="septenary", length=10):
        """Create a Fibonacci sequence string in the specified base."""
        fib_values = [1, 1]
        for i in range(2, length):
            fib_values.append(fib_values[i-1] + fib_values[i-2])
        
        return self.create_string_from_values(name, fib_values, primary_base)
    
    def compare_base_systems(self, string_name=None):
        """
        Compare metrics across all base systems for a specific string
        or aggregated across all strings if string_name is None.
        
        Returns:
            A dictionary of comparison metrics
        """
        if string_name and string_name in self.strings:
            # Compare bases for a specific string
            string = self.strings[string_name]
            return string.calculate_metrics()
        else:
            # Aggregate comparison across all strings
            aggregate_metrics = {}
            
            for base_name in BASE_SYSTEMS:
                aggregate_metrics[base_name] = {
                    "tesla_percentage": 0,
                    "gradient_stability": 0,
                    "alignment_score": 0,
                    "string_count": 0
                }
            
            # Calculate metrics for each string and aggregate
            for string in self.strings.values():
                metrics = string.calculate_metrics()
                
                for base_name, base_metrics in metrics.items():
                    for key in base_metrics:
                        if key in aggregate_metrics[base_name]:
                            aggregate_metrics[base_name][key] += base_metrics[key]
                    
                    aggregate_metrics[base_name]["string_count"] += 1
            
            # Average the metrics
            for base_name in aggregate_metrics:
                count = aggregate_metrics[base_name]["string_count"]
                if count > 0:
                    for key in list(aggregate_metrics[base_name].keys()):
                        if key != "string_count" and key != "base":
                            aggregate_metrics[base_name][key] /= count
                
                # Add base value for reference
                aggregate_metrics[base_name]["base"] = BASE_SYSTEMS[base_name]["base"]
            
            return aggregate_metrics

def plot_base_comparison(comparison_metrics):
    """
    Create a visualization comparing different base systems.
    
    Args:
        comparison_metrics: Dictionary of metrics by base system
        
    Returns:
        A plotly figure with the visualization
    """
    # Extract metrics for plotting
    bases = list(comparison_metrics.keys())
    tesla_percentages = [comparison_metrics[base]["tesla_percentage"] for base in bases]
    alignment_scores = [comparison_metrics[base]["alignment_score"] * 100 for base in bases]  # Scale to percentage
    
    # Create gradient stability scores, handling infinity
    gradient_stabilities = []
    for base in bases:
        stability = comparison_metrics[base]["gradient_stability"]
        # Normalize to a 0-100 scale with a reasonable maximum
        if stability == float('inf'):
            gradient_stabilities.append(100)
        else:
            gradient_stabilities.append(min(100, stability * 10))
    
    # Create the figure
    fig = go.Figure()
    
    # Add Tesla percentage bars
    fig.add_trace(go.Bar(
        x=bases,
        y=tesla_percentages,
        name='Tesla Node Percentage',
        marker_color='gold'
    ))
    
    # Add alignment score bars
    fig.add_trace(go.Bar(
        x=bases,
        y=alignment_scores,
        name='Pattern Alignment Score',
        marker_color='purple'
    ))
    
    # Add gradient stability bars
    fig.add_trace(go.Bar(
        x=bases,
        y=gradient_stabilities,
        name='Gradient Stability (scaled)',
        marker_color='green'
    ))
    
    # Update layout
    fig.update_layout(
        title='Comparison of Number Base Systems for Musical Calculus',
        xaxis_title='Base System',
        yaxis_title='Score',
        barmode='group',
        height=500
    )
    
    return fig

def plot_error_correction(string, original_base, corrected_base):
    """
    Visualize the effects of error correction from one base to another.
    
    Args:
        string: The MultiplexedBaseString that had error correction applied
        original_base: The original base before correction
        corrected_base: The base used for correction
        
    Returns:
        A plotly figure showing before and after trajectories
    """
    if not string.error_events:
        # Create a simple figure indicating no error events
        fig = go.Figure()
        fig.add_annotation(
            text="No error correction events to display",
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(size=20)
        )
        return fig
    
    # Create figure with before and after trajectories
    fig = make_subplots(rows=1, cols=1)
    
    # Extract positions
    positions = list(range(len(string.states)))
    
    # Get original trajectory (reconstructed from error events)
    original_trajectory = string.trajectory.copy()
    for event in string.error_events:
        original_trajectory[int(event["position"])] = event["original_value"]
    
    # Plot original trajectory
    fig.add_trace(
        go.Scatter(
            x=positions,
            y=original_trajectory,
            mode='lines+markers',
            name=f'Original ({original_base})',
            line=dict(width=2, color='blue'),
            marker=dict(size=8)
        )
    )
    
    # Plot corrected trajectory
    fig.add_trace(
        go.Scatter(
            x=positions,
            y=string.trajectory,
            mode='lines+markers',
            name=f'Corrected ({corrected_base})',
            line=dict(width=2, color='green', dash='dash'),
            marker=dict(size=8)
        )
    )
    
    # Highlight error correction points
    correction_positions = [event["position"] for event in string.error_events]
    correction_values_original = [event["original_value"] for event in string.error_events]
    correction_values_corrected = [event["corrected_value"] for event in string.error_events]
    
    fig.add_trace(
        go.Scatter(
            x=correction_positions,
            y=correction_values_original,
            mode='markers',
            name='Error Points (Original)',
            marker=dict(size=12, color='red', symbol='x')
        )
    )
    
    fig.add_trace(
        go.Scatter(
            x=correction_positions,
            y=correction_values_corrected,
            mode='markers',
            name='Error Points (Corrected)',
            marker=dict(size=12, color='green', symbol='circle')
        )
    )
    
    # Connect original and corrected points with arrows
    for i, pos in enumerate(correction_positions):
        fig.add_annotation(
            x=pos,
            y=correction_values_corrected[i],
            ax=pos,
            ay=correction_values_original[i],
            xref="x",
            yref="y",
            axref="x",
            ayref="y",
            showarrow=True,
            arrowhead=2,
            arrowsize=1,
            arrowwidth=2,
            arrowcolor="red"
        )
    
    # Update layout
    fig.update_layout(
        title=f'Error Correction: {original_base} → {corrected_base}',
        xaxis_title='Position',
        yaxis_title='Value',
        legend=dict(x=0, y=1),
        height=500
    )
    
    return fig

def plot_multiplexed_string(string):
    """
    Create a visualization of a multiplexed base string showing multiple base representations.
    
    Args:
        string: The MultiplexedBaseString to visualize
        
    Returns:
        A plotly figure with the visualization
    """
    if not string.states:
        # Create a simple figure indicating empty string
        fig = go.Figure()
        fig.add_annotation(
            text="No states to display in this string",
            xref="paper", yref="paper",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(size=20)
        )
        return fig
    
    # Extract positions
    positions = list(range(len(string.states)))
    
    # Create figure
    fig = go.Figure()
    
    # Plot trajectory in primary base
    fig.add_trace(
        go.Scatter(
            x=positions,
            y=string.trajectory,
            mode='lines+markers',
            name=f'Primary ({string.primary_base})',
            line=dict(width=3, color='blue'),
            marker=dict(size=10)
        )
    )
    
    # Add markers for Tesla nodes in primary base
    tesla_positions = string.tesla_nodes.get(string.primary_base, [])
    if tesla_positions:
        tesla_values = [string.trajectory[int(pos)] for pos in tesla_positions]
        fig.add_trace(
            go.Scatter(
                x=tesla_positions,
                y=tesla_values,
                mode='markers',
                name=f'Tesla Nodes ({string.primary_base})',
                marker=dict(size=14, symbol='star', color='gold')
            )
        )
    
    # Show alternative base trajectories for comparison (up to 3 additional)
    alt_bases = [b for b in BASE_SYSTEMS if b != string.primary_base][:3]
    colors = ['red', 'green', 'purple']
    
    for i, base_name in enumerate(alt_bases):
        if base_name in string.base_trajectories:
            values = string.base_trajectories[base_name]
            
            # Plot trajectory in this base
            fig.add_trace(
                go.Scatter(
                    x=positions,
                    y=values,
                    mode='lines',
                    name=f'Alt ({base_name})',
                    line=dict(width=1.5, color=colors[i], dash='dash')
                )
            )
            
            # Add markers for Tesla nodes in this base
            tesla_positions = string.tesla_nodes.get(base_name, [])
            if tesla_positions:
                tesla_values = [values[int(pos)] for pos in tesla_positions]
                fig.add_trace(
                    go.Scatter(
                        x=tesla_positions,
                        y=tesla_values,
                        mode='markers',
                        name=f'Tesla Nodes ({base_name})',
                        marker=dict(size=10, symbol='circle', color=colors[i])
                    )
                )
    
    # Update layout
    fig.update_layout(
        title=f'Multiplexed Base String: {string.name}',
        xaxis_title='Position',
        yaxis_title='Value',
        legend=dict(x=0, y=1),
        height=500
    )
    
    return fig

def render_polyphonic_base_systems():
    """Render the Polyphonic Calculus Base Systems tab."""
    st.title("Polyphonic Calculus Base Systems")
    
    st.markdown("""
    This module explores how different number base systems affect the musical calculus framework.
    It allows comparison between traditional septenary (base-7) and alternative systems like
    duodecimal (base-12), hexadecimal (base-16), and tetravigesimal (base-24).
    
    The key innovation is **injected code mechanics** that use deviated number base harmonics
    as error correction tools to realign computational trajectories.
    """)
    
    # Base system explanation
    with st.expander("Base System Fundamentals"):
        st.markdown("""
        ### Number Base Systems in Musical Calculus
        
        Different number bases create distinct mathematical environments with unique properties
        for computational string processing:
        
        | Base System | Musical Relevance | Mathematical Properties | Tesla Alignment |
        |-------------|-------------------|-------------------------|----------------|
        | Septenary (7) | 7 diatonic notes per octave | Digital roots cycle every 7 numbers | 3 of 7 digits are significant |
        | Decimal (10) | Extended numerical range | Familiar calculation system | Stronger Tesla node alignment |
        | Duodecimal (12) | 12 semitones per octave | Highly divisible base (factors: 2,3,4,6) | Enhanced pattern recognition |
        | Tetravigesimal (24) | 24 quarter tones per octave | Three complete DR9 cycles | Perfect Fibonacci alignment |
        
        ### Why Multiple Bases Matter
        
        Using multiple base systems creates advantages:
        
        1. **Enhanced Pattern Recognition**: Different bases reveal distinct mathematical patterns
        2. **Error Correction**: Temporarily shifting base systems can realign trajectories with Tesla nodes
        3. **Resonance Harmonics**: Multiplexed bases create harmonic resonance between systems
        4. **Specialized Processing**: Different calculation types can use optimized number systems
        
        ### Injected Code Mechanics
        
        When a computational trajectory deviates from ideal Tesla alignment, we can inject
        a temporary base shift that creates a "mathematical counter-phase" to pull the trajectory
        back into alignment. This is analogous to:
        
        - Error correction codes in computing
        - Resonance cancellation in acoustic systems
        - Harmonic overtone reinforcement in music
        
        The system automatically selects the optimal alternative base that:
        1. Creates a Tesla node at the deviation point
        2. Maintains gradient continuity with surrounding points
        3. Preserves overall pattern integrity
        """)
    
    # Initialize bridge if not in session state
    if 'base_systems_bridge' not in st.session_state:
        st.session_state.base_systems_bridge = PolyphonicBaseSystemBridge()
        
        # Create example strings
        bridge = st.session_state.base_systems_bridge
        
        # Create example strings in different bases
        bridge.create_tesla_oscillation("Tesla_Oscillation_Sept", "septenary")
        bridge.create_tesla_oscillation("Tesla_Oscillation_Duo", "duodecimal")
        bridge.create_tesla_oscillation("Tesla_Oscillation_Tetra", "tetravigesimal")
        
        bridge.create_fibonacci_string("Fibonacci_Sept", "septenary")
        bridge.create_fibonacci_string("Fibonacci_Duo", "duodecimal")
        bridge.create_fibonacci_string("Fibonacci_Tetra", "tetravigesimal")
        
        # Create an error-corrected string
        values = [3, 12, 27, 35, 60, 78, 90]  # Some Tesla nodes, some not
        bridge.create_string_from_values("Error_Corrected_Example", values, "septenary", auto_correct=True)
    
    bridge = st.session_state.base_systems_bridge
    
    # Main interface
    tab1, tab2, tab3 = st.tabs([
        "Base System Comparison", 
        "Multiplexed Base Strings", 
        "Error Correction Mechanics"
    ])
    
    with tab1:
        st.markdown("### Base System Metrics Comparison")
        
        st.markdown("""
        Compare how different number base systems affect the mathematical properties
        of computational strings. This visualization shows Tesla node alignment, 
        pattern alignment score, and gradient stability across different bases.
        """)
        
        # Get comparison metrics
        comparison_metrics = bridge.compare_base_systems()
        
        # Display comparative visualization
        st.plotly_chart(plot_base_comparison(comparison_metrics), use_container_width=True)
        
        # Show detailed metrics table
        st.markdown("### Detailed Metrics by Base System")
        
        # Create a DataFrame for the metrics
        metrics_data = []
        for base_name, metrics in comparison_metrics.items():
            base_info = BASE_SYSTEMS[base_name]
            metrics_data.append({
                "Base System": base_info["name"],
                "Base Value": base_info["base"],
                "Tesla %": f"{metrics['tesla_percentage']:.1f}%",
                "Alignment Score": f"{metrics['alignment_score']:.3f}",
                "Gradient Stability": f"{metrics['gradient_stability']:.3f}",
                "Description": base_info["description"]
            })
        
        df_metrics = pd.DataFrame(metrics_data)
        st.dataframe(df_metrics, use_container_width=True)
    
    with tab2:
        st.markdown("### Multiplexed Base String Analysis")
        
        # String selection
        string_names = list(bridge.strings.keys())
        if string_names:
            selected_string = st.selectbox("Select Computational String", 
                                         string_names,
                                         index=0,
                                         key="multiplex_string_select")
        else:
            st.warning("No computational strings available.")
        
        # Create new string
        st.markdown("### Create New Multiplexed String")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            new_string_name = st.text_input("New String Name", value="Custom_String")
            primary_base = st.selectbox("Primary Base System", 
                                      list(BASE_SYSTEMS.keys()),
                                      index=0)
        
        with col2:
            value_input = st.text_area("Enter values (comma-separated)", value="3,6,9,30,60,90")
            auto_correct = st.checkbox("Auto-apply error correction", value=False)
        
        if st.button("Create Multiplexed String"):
            try:
                values = [float(val.strip()) for val in value_input.split(",") if val.strip()]
                if values:
                    bridge.create_string_from_values(new_string_name, values, primary_base, auto_correct)
                    st.success(f"Created string '{new_string_name}' with {len(values)} values.")
                    # Set the selection to the new string
                    selected_string = new_string_name
                    st.rerun()
                else:
                    st.error("No valid values provided.")
            except ValueError:
                st.error("Invalid input. Please enter numbers separated by commas.")
        
        # Display selected string information
        if 'selected_string' in locals() and selected_string:
            string = bridge.get_string(selected_string)
            if string:
                st.markdown(f"### Multiplexed String: {string.name}")
                
                # Show string visualization
                st.plotly_chart(plot_multiplexed_string(string), use_container_width=True)
                
                # Show state information
                if string.states:
                    st.markdown("### State Information")
                    
                    # Create a DataFrame for state data
                    data = []
                    for i, state in enumerate(string.states):
                        data.append({
                            "Position": i,
                            "Note": f"{state.note}{state.octave}",
                            "Base": state.base_system,
                            "Value": f"{state.decimal_value:.1f}",
                            "Base-{state.base} Value": state.base_value,
                            "Digital Root": state.digital_root,
                            "Tesla Node": "✓" if state.is_tesla else ""
                        })
                    
                    df = pd.DataFrame(data)
                    st.dataframe(df, use_container_width=True)
                    
                    # Show metrics for this string
                    metrics = string.calculate_metrics()
                    
                    st.markdown("### Base System Performance for this String")
                    
                    col_a, col_b, col_c = st.columns(3)
                    
                    with col_a:
                        best_tesla = max(metrics.items(), key=lambda x: x[1]["tesla_percentage"])
                        st.metric("Best Tesla Alignment", f"{best_tesla[0]} ({best_tesla[1]['tesla_percentage']:.1f}%)")
                    
                    with col_b:
                        best_alignment = max(metrics.items(), key=lambda x: x[1]["alignment_score"])
                        st.metric("Best Pattern Alignment", f"{best_alignment[0]} ({best_alignment[1]['alignment_score']:.2f})")
                    
                    with col_c:
                        best_stability = max(metrics.items(), key=lambda x: x[1]["gradient_stability"])
                        stability_value = best_stability[1]["gradient_stability"]
                        if stability_value == float('inf'):
                            st.metric("Best Gradient Stability", f"{best_stability[0]} (Perfect)")
                        else:
                            st.metric("Best Gradient Stability", f"{best_stability[0]} ({stability_value:.2f})")
                else:
                    st.warning("Selected string has no states.")
    
    with tab3:
        st.markdown("### Error Correction with Injected Code Mechanics")
        
        st.markdown("""
        This feature demonstrates how temporary base system shifts can correct trajectory
        deviations and realign with Tesla nodes, similar to how error correction works in
        communication systems.
        
        The system automatically selects the optimal base that creates a Tesla node
        while maintaining mathematical continuity with the surrounding trajectory.
        """)
        
        # String selection for error correction
        string_names = list(bridge.strings.keys())
        if string_names:
            selected_string = st.selectbox("Select Computational String", 
                                         string_names,
                                         index=0,
                                         key="error_correction_string_select")
        else:
            st.warning("No computational strings available.")
            selected_string = None
        
        if selected_string:
            string = bridge.get_string(selected_string)
            
            # Interactive error correction
            st.markdown("### Apply Error Correction")
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                if string.states:
                    position = st.slider("Position to correct", 
                                       min_value=0, 
                                       max_value=len(string.states)-1,
                                       value=min(2, len(string.states)-1))
                    
                    state = string.states[position]
                    st.markdown(f"""
                    **Current state at position {position}:**
                    - Note: {state.note}{state.octave}
                    - Base system: {state.base_system}
                    - Value: {state.decimal_value:.1f}
                    - Is Tesla node: {"Yes" if state.is_tesla else "No"}
                    """)
                else:
                    st.warning("Selected string has no states.")
                    position = 0
            
            with col2:
                target_base = st.selectbox("Target base for correction", 
                                         [None] + [b for b in BASE_SYSTEMS if b != string.primary_base],
                                         index=0,
                                         format_func=lambda x: "Auto-select best base" if x is None else BASE_SYSTEMS[x]["name"])
                
                apply_correction = st.button("Apply Error Correction")
                
                if apply_correction and string.states:
                    result = string.apply_error_correction(position, target_base)
                    
                    if result["success"]:
                        st.success(f"Successfully applied correction using {result['to_base']} base.")
                        st.markdown(f"""
                        **Correction results:**
                        - Original value: {result['original_value']:.1f}
                        - Corrected value: {result['corrected_value']:.1f}
                        - Is now Tesla node: {"Yes" if result['is_tesla_now'] else "No"}
                        """)
                    else:
                        st.error(f"Correction failed: {result.get('reason', 'Unknown error')}")
            
            # Display error correction visualization
            if string.error_events:
                original_base = string.primary_base
                if string.error_events:
                    corrected_base = string.error_events[-1]["correction_base"]
                else:
                    corrected_base = original_base
                
                st.plotly_chart(
                    plot_error_correction(string, original_base, corrected_base),
                    use_container_width=True
                )
                
                # Show error event log
                st.markdown("### Error Correction Event Log")
                
                # Create a DataFrame for error events
                if string.error_events:
                    data = []
                    for event in string.error_events:
                        data.append({
                            "Position": event["position"],
                            "Original Base": event["original_base"],
                            "Original Value": f"{event['original_value']:.1f}",
                            "Correction Base": event["correction_base"],
                            "Corrected Value": f"{event['corrected_value']:.1f}",
                            "Tesla Before": "Yes" if event["original_is_tesla"] else "No",
                            "Tesla After": "Yes" if event["corrected_is_tesla"] else "No"
                        })
                    
                    df = pd.DataFrame(data)
                    st.dataframe(df, use_container_width=True)
                else:
                    st.info("No error correction events have been applied to this string.")
            else:
                st.info("Apply error correction to see the visualization.")
        
        # Error correction explanation
        st.markdown("""
        ### How Injected Code Mechanics Work
        
        1. **Trajectory Analysis**: The system continuously monitors the computational trajectory
           for points that are not aligned with Tesla nodes.
        
        2. **Base Selection**: When a deviation is detected, the system tests alternative base 
           systems to find one where the current state would map to a Tesla node.
        
        3. **Harmonic Alignment**: Among viable candidates, the system selects the base that 
           maintains the smoothest gradient with surrounding points.
        
        4. **Temporary Injection**: The selected base is temporarily "injected" at the specific
           position, creating a local mathematical environment that ensures Tesla alignment.
        
        5. **Trajectory Realignment**: The adjusted point helps pull the overall trajectory
           back into proper alignment, similar to how error correction codes repair corrupted data.
        
        This approach has applications in noise reduction, pattern enhancement, and maintaining
        computational coherence across complex mathematical spaces.
        """)
    
    # Integration with the Framework
    st.markdown("## System Integration")
    
    st.markdown("""
    ### Multiplexed Base Systems in Musical Calculus
    
    The polyphonic calculus framework benefits from multiplexed bases through:
    
    1. **Enhanced Precision**: Different bases provide appropriate precision for different calculation types
    2. **Self-healing Trajectories**: Error correction ensures computational strings maintain Tesla alignment
    3. **Pattern Recognition**: Multiple bases reveal mathematical patterns that may be hidden in a single base
    4. **Specialized Processing**: Certain operations (error correction, Fibonacci alignment, etc.) can use
       optimized bases without disrupting the main processing stream
    
    This component serves as both an analytical tool and a computational enhancement for the
    musical calculus framework, allowing the system to find optimal mathematical representations
    for different computational contexts.
    """)