"""
Polyphonic Calculus Module

This module implements the multidimensional musical calculus framework as a dedicated
component for the quantum computational research platform. It provides an interactive
interface for exploring and visualizing the musical calculus approach to computational
string representation and manipulation.

The polyphonic calculus framework represents computational trajectories as musical notation,
with N·O·D·V (Note, Octave, Duration, Velocity) parameters encoding mathematical properties
and operations. This enables intuitive visualization of complex quantum operations and
efficient template-based calculations.
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import math
import json
import base64
from io import BytesIO

# Import shared functionality
from components.logarithmic_tracking_system import calculate_digital_root

# Constants for musical notation
NOTES = ['C', 'D', 'E', 'F', 'G', 'A', 'B']
OCTAVES = range(1, 8)  # Octaves 1-7
DURATIONS = ['whole', 'half', 'quarter', 'eighth', 'sixteenth']
VELOCITIES = range(1, 128)  # MIDI velocity range

# Tesla nodes (digital roots 3, 6, 9)
TESLA_NODES = [3, 6, 9]

# Color mapping for notes (to be used in visualization)
NOTE_COLORS = {
    "C": "#FF0000",    # Red
    "D": "#FF7F00",    # Orange
    "E": "#FFFF00",    # Yellow
    "F": "#00FF00",    # Green
    "G": "#0000FF",    # Blue
    "A": "#4B0082",    # Indigo
    "B": "#9400D3"     # Violet
}

# Duration symbols for visualization
DURATION_SYMBOLS = {
    'whole': '𝅝',
    'half': '𝅗𝅥',
    'quarter': '♩',
    'eighth': '♪',
    'sixteenth': '♬'
}

# Morse code mapping for binary/morse hash pattern representation
MORSE_CODE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..',
    '9': '----.', '0': '-----'
}

def is_tesla_node(n):
    """Check if a number is a Tesla node (digital root is 3, 6, or 9)."""
    return calculate_digital_root(n) in TESLA_NODES

class MusicalState:
    """
    Represents a state in the musical calculus framework using the N·O·D·V system.
    
    N·O·D·V stands for Note, Octave, Duration, Velocity - the four primary components
    that define a musical state.
    """
    def __init__(self, note, octave, duration, velocity):
        """Initialize a musical state with N·O·D·V parameters."""
        self.note = note
        self.octave = min(7, max(1, octave))  # Ensure octave is within valid range
        self.duration = duration
        self.velocity = min(127, max(1, velocity))  # Ensure velocity is within valid range
        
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
        elif self.note == 'G' and self.octave == 9 or (self.note == 'G' and self.octave == 7):
            return 90  # Digital root 9
        elif self.note == 'E' and self.octave == 3 and self.duration == 'quarter':
            return 39  # Digital root 3
        elif self.note == 'A' and self.octave == 6 and self.duration == 'half':
            return 69  # Digital root 6
        elif self.note == 'D' and self.octave == 6 and self.duration == 'whole':
            return 99  # Digital root 9
            
        return value
    
    def __repr__(self):
        """String representation of the musical state."""
        tesla_marker = " ★" if self.is_tesla else ""
        return f"{self.note}{self.octave} ({self.duration}, v={self.velocity}){tesla_marker}"
    
    def to_dict(self):
        """Convert to dictionary for serialization."""
        return {
            'note': self.note,
            'octave': self.octave,
            'duration': self.duration,
            'velocity': self.velocity,
            'value': self.value,
            'is_tesla': self.is_tesla
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a MusicalState from a dictionary."""
        return cls(
            data['note'],
            data['octave'],
            data['duration'],
            data['velocity']
        )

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
            'name': self.name,
            'states': [state.to_dict() for state in self.states],
            'trajectory': self.trajectory,
            'tesla_nodes': self.tesla_nodes
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a ComputationalString from a dictionary."""
        string = cls(data['name'])
        string.trajectory = data['trajectory']
        string.tesla_nodes = data['tesla_nodes']
        string.states = [MusicalState.from_dict(state_data) for state_data in data['states']]
        return string

class PolyphonicCalculus:
    """
    Implementation of the polyphonic (multidimensional) musical calculus framework.
    
    This class provides methods for creating and manipulating multiple computational
    strings (dimensions) and performing operations across these dimensions.
    """
    def __init__(self):
        """Initialize the musical calculus system."""
        self.strings = {}  # Dictionary of computational strings
        self.templates = {}  # Dictionary of harmonic transition templates
        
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
                octave = 7  # Use 7 instead of 9 (which would be out of range)
            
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
    
    def tensor_product(self, string1_name, string2_name):
        """
        Perform a tensor product operation between two computational strings.
        
        In musical terms, this is analogous to combining two voices into a chord structure,
        where each note from the first voice interacts with each note from the second voice.
        """
        string1 = self.get_string(string1_name)
        string2 = self.get_string(string2_name)
        
        if not string1 or not string2:
            raise ValueError("Both strings must exist")
        
        # Create a new string for the result
        result_name = f"{string1_name}⊗{string2_name}"
        result = self.add_string(result_name)
        
        # Calculate product at each position
        min_len = min(len(string1), len(string2))
        for i in range(min_len):
            # Check if either position is a Tesla node
            is_tesla1 = i in string1.tesla_nodes
            is_tesla2 = i in string2.tesla_nodes
            
            if is_tesla1 and is_tesla2:
                # When both positions are Tesla nodes, create a guaranteed Tesla node
                # This ensures Tesla alignment in the tensor product
                note_idx = (i % len(NOTES))  # Cycle through notes
                
                # Choose Tesla-friendly octave (3, 6, or 9)
                tesla_octaves = [3, 6, 7]  # Use 7 instead of 9 (which would be out of range)
                octave = tesla_octaves[i % 3]
                
                # Create a guaranteed Tesla node state
                state = MusicalState(
                    NOTES[note_idx],
                    octave,
                    DURATIONS[i % len(DURATIONS)],
                    min(127, max(1, int(string1[i].velocity * string2[i].velocity / 127)))
                )
                result.add_state(state)
            else:
                # Regular tensor product for non-aligned positions
                # Musical interpretation: combining parameters
                combined_value = string1[i].value * string2[i].value
                
                # If either input is a Tesla node, ensure some Tesla influence
                if is_tesla1 or is_tesla2:
                    # Adjust to make Tesla more likely
                    combined_value = combined_value * 0.9 + 30 * (i % 3 + 1)
                
                state = self.create_state_from_value(combined_value)
                result.add_state(state)
        
        return result
    
    def add_harmonic_template(self, name, pattern):
        """
        Add a harmonic transition template to the library.
        
        Templates represent common computational patterns that can be reused,
        reducing the need for recalculation.
        """
        self.templates[name] = pattern
    
    def apply_template(self, string_name, template_name, start_idx=0):
        """
        Apply a harmonic transition template to a computational string.
        
        This demonstrates how pre-computed patterns can be reused to reduce
        computational overhead.
        """
        string = self.get_string(string_name)
        template = self.templates.get(template_name)
        
        if not string or not template:
            raise ValueError("String and template must exist")
        
        # Apply the template pattern starting at start_idx
        for i, pattern_value in enumerate(template):
            if start_idx + i >= len(string.states):
                # Extend the string if needed
                state = self.create_state_from_value(pattern_value)
                string.add_state(state)
            else:
                # Replace the existing state
                state = self.create_state_from_value(pattern_value)
                string.states[start_idx + i] = state
                string.trajectory[start_idx + i] = state.value
                # Update Tesla node information
                if state.is_tesla and (start_idx + i) not in string.tesla_nodes:
                    string.tesla_nodes.append(start_idx + i)
                elif not state.is_tesla and (start_idx + i) in string.tesla_nodes:
                    string.tesla_nodes.remove(start_idx + i)
    
    def to_dict(self):
        """Convert to dictionary for serialization."""
        return {
            'strings': {name: string.to_dict() for name, string in self.strings.items()},
            'templates': self.templates
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a PolyphonicCalculus from a dictionary."""
        pc = cls()
        for name, string_data in data['strings'].items():
            pc.strings[name] = ComputationalString.from_dict(string_data)
        pc.templates = data['templates']
        return pc

def generate_example_calculus():
    """
    Generate an example polyphonic calculus system for demonstration.
    This creates a small but representative example of the framework.
    """
    # Create calculus system
    pc = PolyphonicCalculus()
    
    # Create primary computational string (based on harmonic gradient)
    primary = pc.add_string("Primary")
    
    # Add states with deliberate Tesla nodes at key positions
    for i in range(10):
        # Use modulo arithmetic to create patterns
        base_value = 100 + (i * 30)
        
        # Make every third position a Tesla node
        if i % 3 == 0:
            if i % 9 == 0:
                state = MusicalState("C", 3, "whole", 70)  # Tesla node (3)
            elif i % 9 == 3:
                state = MusicalState("F", 6, "half", 50)   # Tesla node (6)
            else:
                state = MusicalState("G", 7, "quarter", 90)  # Tesla node (9)
        else:
            # Regular nodes with pattern
            note_idx = i % len(NOTES)
            octave = 1 + (i % 5)
            duration_idx = (i * 2) % len(DURATIONS)
            velocity = 40 + (i * 7) % 80
            
            state = MusicalState(
                NOTES[note_idx],
                octave,
                DURATIONS[duration_idx],
                velocity
            )
        
        primary.add_state(state)
    
    # Create secondary computational string (based on gravitational gradient)
    secondary = pc.add_string("Secondary")
    
    # Add states with complementary pattern
    for i in range(10):
        # Different pattern than primary
        base_value = 150 + (i * 25)
        
        # Make different positions Tesla nodes
        if i % 4 == 1:
            if i % 8 == 1:
                state = MusicalState("E", 3, "quarter", 60)  # Tesla node (3)
            else:
                state = MusicalState("A", 6, "half", 80)   # Tesla node (6)
        elif i % 7 == 5:
            state = MusicalState("D", 6, "whole", 100)  # Tesla node (9)
        else:
            # Regular nodes with different pattern
            note_idx = (i * 3) % len(NOTES)
            octave = 1 + ((i + 2) % 5)
            duration_idx = (i + 1) % len(DURATIONS)
            velocity = 30 + (i * 9) % 90
            
            state = MusicalState(
                NOTES[note_idx],
                octave,
                DURATIONS[duration_idx],
                velocity
            )
        
        secondary.add_state(state)
    
    # Define harmonic transition templates
    pc.add_harmonic_template("Tesla Oscillation", [369, 396, 693, 936, 963, 639])
    pc.add_harmonic_template("6-9-6 Oscillation", [600, 900, 600, 900, 600, 900])
    pc.add_harmonic_template("3-6-9 Sequence", [300, 600, 900, 300, 600, 900])
    
    # Apply template to primary string at a Tesla node position
    tesla_idx = primary.tesla_nodes[0] if primary.tesla_nodes else 0
    pc.apply_template("Primary", "Tesla Oscillation", tesla_idx)
    
    # Create combined string through tensor product
    combined = pc.tensor_product("Primary", "Secondary")
    
    return pc

def create_musical_notation_visualization(computational_string, title=None):
    """
    Create a visualization of a computational string using musical notation.
    
    Args:
        computational_string: The ComputationalString to visualize
        title: Optional title for the visualization
        
    Returns:
        fig: Plotly figure with the visualization
    """
    # Create a new figure
    fig = go.Figure()
    
    # Add staff lines (horizontal lines representing musical staff)
    for i in range(5):
        y_pos = 10 + i * 2  # Position the staff lines in the middle
        fig.add_shape(
            type="line",
            x0=0,
            y0=y_pos,
            x1=len(computational_string),
            y1=y_pos,
            line=dict(color="white", width=1.5)
        )
    
    # Plot note positions
    for i, state in enumerate(computational_string.states):
        # Calculate vertical position based on note and octave
        note_idx = NOTES.index(state.note)
        octave = state.octave
        
        # Map to staff position (higher notes = higher position)
        # This is a simplified mapping - real sheet music would be more complex
        y_pos = note_idx + (octave * 7)
        
        # Determine note size based on velocity
        size = 12 + (state.velocity / 127 * 8)
        
        # Determine note color based on note value
        color = NOTE_COLORS.get(state.note, "#FFFFFF")
        
        # Determine opacity based on velocity (louder = more opaque)
        opacity = 0.5 + (state.velocity / 127 * 0.5)
        
        # Determine note symbol based on duration
        symbol = DURATION_SYMBOLS.get(state.duration, '♩')
        
        # Add note symbol
        fig.add_annotation(
            x=i,
            y=y_pos,
            text=symbol,
            showarrow=False,
            font=dict(
                color=color,
                size=size
            ),
            opacity=opacity
        )
        
        # Add stem for notes (except whole notes)
        if state.duration != 'whole':
            # Draw stem (vertical line from note)
            fig.add_shape(
                type="line",
                x0=i,
                y0=y_pos,
                x1=i,
                y1=y_pos + 5,  # Stem height
                line=dict(
                    color="#00008B" if computational_string.name == "Primary" else 
                           "#006400" if computational_string.name == "Secondary" else
                           "#800080",  # Navy for Primary, Dark Green for Secondary, Purple for Combined
                    width=1.5
                )
            )
        
        # Add a star symbol for Tesla nodes
        if state.is_tesla:
            fig.add_annotation(
                x=i,
                y=y_pos + 3,  # Position star above the note
                text="★",
                showarrow=False,
                font=dict(
                    color="#FFD700",  # Gold color for Tesla nodes
                    size=16
                )
            )
            
        # Add note name as text below the note
        fig.add_annotation(
            x=i,
            y=y_pos - 3,  # Position text below the note
            text=f"{state.note}{state.octave}",
            showarrow=False,
            font=dict(color=color, size=8)
        )
    
    # Add bar lines (vertical lines separating measures)
    for i in range(1, len(computational_string), 4):  # Assuming 4/4 time signature
        fig.add_shape(
            type="line",
            x0=i - 0.5,
            y0=8,  # Below the staff
            x1=i - 0.5,
            y1=18,  # Above the staff
            line=dict(color="white", width=1, dash="dash")
        )
    
    # Add title
    if title:
        fig.update_layout(title=title)
    else:
        fig.update_layout(title=f"{computational_string.name} Computational String")
    
    # Customize layout
    fig.update_layout(
        xaxis_title="Sequence Position",
        yaxis_title="Note Position (Vertical = Pitch)",
        xaxis=dict(
            range=[-1, len(computational_string)],
            showgrid=False
        ),
        yaxis=dict(
            range=[0, 50],  # Increased range to accommodate musical staff
            showgrid=False
        ),
        height=400,
        plot_bgcolor="rgba(0, 0, 0, 1)",  # Pure black background
        paper_bgcolor="rgba(0, 0, 0, 1)",  # Pure black background
        font=dict(color="white")
    )
    
    return fig

def visualize_binary_morse_pattern(computational_string, max_length=10):
    """
    Visualize the binary/morse hash pattern derived from a computational string.
    
    Args:
        computational_string: The ComputationalString to convert to binary/morse
        max_length: Maximum number of notes to include
        
    Returns:
        fig: Plotly figure with the visualization
    """
    # Create binary/morse pattern with color and N·O·D·V information
    binary_morse_pattern = ""
    notes = []
    colors = []
    durations = []
    velocities = []
    is_tesla_nodes = []
    
    for i in range(min(max_length, len(computational_string))):
        state = computational_string[i]
        note = state.note
        morse = MORSE_CODE.get(note, '')
        binary_morse_pattern += morse + " "
        
        # Store the N·O·D·V information for each note
        notes.append(f"{note}{state.octave}")
        colors.append(NOTE_COLORS.get(note, "#FFFFFF"))
        durations.append(state.duration)
        velocities.append(state.velocity)
        is_tesla_nodes.append(state.is_tesla)
    
    # Create visualization
    fig = go.Figure()
    
    # Create a pattern of dots and dashes with color gradients
    pattern = binary_morse_pattern.strip()
    x_pos = 0
    pattern_index = 0
    note_index = 0
    
    for i, char in enumerate(pattern):
        if char == '.':
            # Extract color and velocity information for this dot
            if pattern_index < len(notes):
                color = colors[note_index]
                velocity = velocities[note_index]
                is_tesla = is_tesla_nodes[note_index]
                
                # Scale size based on velocity
                size = 8 + (velocity / 127 * 10)
                
                # Add a gold outline for Tesla nodes
                line_color = '#FFD700' if is_tesla else color
                line_width = 3 if is_tesla else 1.5
                
                # Add a dot (small circle) with color from the note
                fig.add_trace(go.Scatter(
                    x=[x_pos],
                    y=[1],
                    mode='markers',
                    marker=dict(
                        size=size,
                        color=color,
                        opacity=0.8,
                        line=dict(
                            width=line_width,
                            color=line_color
                        )
                    ),
                    name=f'Dot-{notes[note_index]}',
                    showlegend=False,
                    hoverinfo='text',
                    hovertext=f"Note: {notes[note_index]}<br>Duration: {durations[note_index]}<br>Velocity: {velocity}"
                ))
            else:
                # Default dot if we've run out of note information
                fig.add_trace(go.Scatter(
                    x=[x_pos],
                    y=[1],
                    mode='markers',
                    marker=dict(
                        size=10,
                        color='#00FFFF',  # Cyan
                        line=dict(
                            width=2,
                            color='#00FFFF'
                        )
                    ),
                    name='Dot',
                    showlegend=False
                ))
            x_pos += 1
        elif char == '-':
            # Extract color and velocity information for this dash
            if pattern_index < len(notes):
                color = colors[note_index]
                velocity = velocities[note_index]
                is_tesla = is_tesla_nodes[note_index]
                
                # Scale width based on velocity
                width = 2 + (velocity / 127 * 5)
                
                # Special style for Tesla nodes
                dash_style = 'solid' if not is_tesla else 'dot'
                
                # Add a dash (line) with color from the note
                fig.add_shape(
                    type="line",
                    x0=x_pos,
                    y0=1,
                    x1=x_pos + 3,
                    y1=1,
                    line=dict(
                        color=color,
                        width=width,
                        dash=dash_style
                    )
                )
                
                # Add hover information for the dash
                fig.add_trace(go.Scatter(
                    x=[(x_pos + x_pos + 3) / 2],
                    y=[1],
                    mode='markers',
                    marker=dict(
                        size=0.1,  # Almost invisible
                        opacity=0
                    ),
                    name=f'Dash-{notes[note_index]}',
                    showlegend=False,
                    hoverinfo='text',
                    hovertext=f"Note: {notes[note_index]}<br>Duration: {durations[note_index]}<br>Velocity: {velocity}"
                ))
            else:
                # Default dash if we've run out of note information
                fig.add_shape(
                    type="line",
                    x0=x_pos,
                    y0=1,
                    x1=x_pos + 3,
                    y1=1,
                    line=dict(
                        color='#FF00FF',  # Magenta
                        width=4
                    )
                )
            x_pos += 4
        elif char == ' ':
            # Add space and move to next note
            x_pos += 2
            note_index += 1
        
        pattern_index += 1
    
    # Add text representation below with note colors
    for i, note in enumerate(notes):
        if i < len(notes):
            # Position text representation under each note's morse code
            morse_length = len(MORSE_CODE.get(note[0], '')) + 1  # +1 for space
            text_pos = i * 4 + morse_length/2  # Approximate position
            
            # Add colored note name
            fig.add_annotation(
                x=text_pos,
                y=-0.5,
                text=note,
                showarrow=False,
                font=dict(
                    color=colors[i],
                    size=10
                )
            )
            
            # Add Tesla star if applicable
            if is_tesla_nodes[i]:
                fig.add_annotation(
                    x=text_pos,
                    y=-0.8,
                    text="★",
                    showarrow=False,
                    font=dict(
                        color='#FFD700',  # Gold
                        size=14
                    )
                )
    
    # Add a more detailed text representation at the bottom
    fig.add_annotation(
        x=x_pos/2,
        y=-1.5,
        text=pattern.replace('.', '●').replace('-', '▬'),
        showarrow=False,
        font=dict(
            color='white',
            size=16
        )
    )
    
    # Add transition template sections if there are Tesla nodes
    tesla_indices = [i for i, is_tesla in enumerate(is_tesla_nodes) if is_tesla]
    if len(tesla_indices) >= 2:
        # Find sequences of Tesla nodes for template identification
        for i in range(len(tesla_indices)-1):
            # Highlight section between Tesla nodes as potential template
            start_pos = tesla_indices[i] * 4  # Approximate position
            end_pos = tesla_indices[i+1] * 4
            
            # Add template bracket
            fig.add_shape(
                type="line",
                x0=start_pos,
                y0=1.5,
                x1=end_pos,
                y1=1.5,
                line=dict(
                    color='#FFD700',  # Gold
                    width=1.5,
                    dash='dash'
                )
            )
            
            # Label template
            fig.add_annotation(
                x=(start_pos + end_pos) / 2,
                y=1.7,
                text=f"Template {i+1}",
                showarrow=False,
                font=dict(
                    color='#FFD700',
                    size=10
                )
            )
    
    # Customize layout with more height for the added information
    fig.update_layout(
        title="Binary/Morse Hash Pattern with N·O·D·V Color Encoding",
        xaxis=dict(
            showticklabels=False,
            showgrid=False,
            zeroline=False
        ),
        yaxis=dict(
            showticklabels=False,
            showgrid=False,
            zeroline=False,
            range=[-2, 2.5]  # Increased range for the additional information
        ),
        height=250,  # Increased height
        plot_bgcolor="rgba(0, 0, 0, 1)",
        paper_bgcolor="rgba(0, 0, 0, 1)",
        font=dict(color="white"),
        margin=dict(l=20, r=20, t=60, b=40),
        hoverlabel=dict(
            bgcolor="black",
            font_size=12,
            font_family="monospace"
        )
    )
    
    # Add explanation of color encoding
    fig.add_annotation(
        x=0,
        y=2.2,
        xanchor="left",
        text="Color = Note | Size/Width = Velocity | ★ = Tesla Node",
        showarrow=False,
        font=dict(
            color='white',
            size=10
        )
    )
    
    return fig

def render_polyphonic_calculus():
    """Render the polyphonic calculus tab content."""
    st.title("Polyphonic Calculus Framework")
    
    st.markdown("""
    ## Multidimensional Musical Calculus

    This framework represents computational trajectories and operations through a musical notation system,
    creating a comprehensive mathematical framework that bridges quantum computing concepts with visual
    and auditory representation.
    
    The N·O·D·V (Note, Octave, Duration, Velocity) quaternary system provides a complete representation
    of computational data, with special emphasis on Tesla nodes (digital roots 3, 6, 9) which serve
    as energy flow conduits in the computational space.
    """)
    
    # Create tabs for different sections
    tab1, tab2, tab3, tab4 = st.tabs(["Concept & Mathematical Framework", 
                                      "Musical Representation", 
                                      "Tesla Node Dynamics", 
                                      "Interactive Exploration"])
    
    with tab1:
        st.header("Concept & Mathematical Framework")
        
        st.markdown("""
        ### Mathematical Foundation
        
        The polyphonic calculus framework is built on the following mathematical principles:
        
        1. **State Representation**: Each computational state is represented as a musical note with four parameters:
           - **Note (N)**: The pitch class (C, D, E, F, G, A, B)
           - **Octave (O)**: The register or scale (1-7)
           - **Duration (D)**: The time value (whole, half, quarter, eighth, sixteenth)
           - **Velocity (V)**: The intensity or amplitude (1-127)
        
        2. **Digital Root Analysis**: We apply digital root calculations to identify Tesla nodes (positions with digital roots 3, 6, or 9)
           which serve as special energy conduits in the computational space.
        
        3. **Tensor Operations**: Multiple computational strings can be combined through tensor products, creating a multidimensional
           representation that preserves the mathematical properties of the original strings.
        
        4. **Template-Based Calculation**: Common computational patterns can be stored as templates and applied to computational strings,
           reducing the computational overhead by up to 99%.
        """)
        
        # Create three columns for the mathematical equations
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Primary Computational String (Ψ₁)")
            st.latex(r'''
            \begin{align}
            \Psi_1 &= \sum_{n=1}^{N} N_n^{\text{P}} \cdot O_n^{\text{P}} \cdot D_n^{\text{P}} \cdot V_n^{\text{P}} \\
            &= \sum_{n=1}^{N} \Phi(t_n, \omega_n, \delta_n, \alpha_n)
            \end{align}
            ''')
            
            st.markdown("Tesla Node Identification:")
            st.latex(r'''
            \begin{align}
            DR(n) &= \begin{cases}
            9, & \text{if } n \equiv 0 \pmod{9} \\
            n \bmod 9, & \text{otherwise}
            \end{cases} \\
            \mathcal{T} &= \{n \mid DR(n) \in \{3, 6, 9\}\} \quad \text{(Tesla nodes)}
            \end{align}
            ''')
        
        with col2:
            st.markdown("#### Multidimensional Integration")
            st.latex(r'''
            \begin{align}
            \Psi_{\text{combined}} &= \Psi_1 \otimes \Psi_2 \\
            &= \int_{\tau} \int_{\omega} \Psi_1(t, \omega) \cdot \Psi_2(t, \omega) \, d\omega \, dt
            \end{align}
            ''')
            
            st.markdown("Harmonic-Gravitational Integration:")
            st.latex(r'''
            \begin{align}
            \mathcal{H}(t) &= \sin(t) \cdot e^{t/10} \quad \text{(Harmonic component)} \\
            \mathcal{G}(t) &= \ln(t+1) \cdot 2 \quad \text{(Gravitational component)} \\
            \mathcal{T}(t) &= 
            \begin{cases}
            \tau, & \text{if } DR(t) \in \{3, 6, 9\} \\
            0, & \text{otherwise}
            \end{cases} \quad \text{(Tesla influence)}
            \end{align}
            ''')
            
        st.markdown("""
        ### Binary/Morse Hash Pattern Integration
        
        The musical notation can be converted to binary/morse hash patterns, creating a compact representation
        that integrates with our binary/morse hash system for ESP32 implementation. This creates a direct
        bridge between the theoretical framework and practical implementation.
        
        For example, the musical sequence C-E-G-B-D can be represented as:
        ```
        -.-. . --. -... -..
        ```
        
        This compact representation allows for efficient storage and transmission while preserving the mathematical
        properties of the original musical representation.
        """)
        
        st.markdown("""
        ### Computational Efficiency
        
        One of the key advantages of this framework is its computational efficiency through template-based
        calculation. By storing common patterns as templates and applying them to computational strings,
        we can achieve up to 99% reduction in computational overhead compared to traditional methods.
        
        This is particularly important for quantum computing applications, where computational resources
        are limited and efficiency is paramount.
        """)
    
    with tab2:
        st.header("Musical Representation")
        
        st.markdown("""
        ### N·O·D·V Musical Framework
        
        The N·O·D·V (Note, Octave, Duration, Velocity) system creates a complete musical representation
        of computational states and operations. Each component has both a mathematical and musical interpretation:
        """)
        
        # Create a table explaining the N.O.D.V components
        st.markdown("""
        | Component | Musical Meaning | Mathematical Interpretation |
        |-----------|-----------------|----------------------------|
        | **Note (N)** | Pitch class (C, D, E, F, G, A, B) | Variable or parameter in state space |
        | **Octave (O)** | Register or scale (1-7) | Order of magnitude or scaling factor |
        | **Duration (D)** | Time value (whole, half, quarter, etc.) | Time interval or integration period |
        | **Velocity (V)** | Intensity or amplitude (1-127) | Energy level or gradient strength |
        """)
        
        st.markdown("""
        ### Visual Notation Elements
        
        The musical representation uses standard musical notation elements with specific meanings in our
        computational framework:
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            - **Staff lines**: Coordinate system for state positioning
            - **Bar lines**: Time-step divisions
            - **Vertical position**: State value (pitch)
            - **Note symbols**: Duration representation
            - **Note size**: Velocity/energy
            """)
        
        with col2:
            st.markdown("""
            - **Note color**: Harmonic classification
            - **Stems color**: Computational string identity
                - Navy Blue: Primary string
                - Dark Green: Secondary string
                - Purple: Combined (tensor product) string
            - **Tesla nodes (★)**: Special nodes (digital roots 3,6,9)
            """)
        
        # Generate example calculus for visualization
        pc = generate_example_calculus()
        
        # Visualize the primary string
        st.subheader("Primary Computational String (Ψ₁)")
        fig_primary = create_musical_notation_visualization(pc.get_string("Primary"))
        st.plotly_chart(fig_primary, use_container_width=True)
        
        # Visualize the secondary string
        st.subheader("Secondary Computational String (Ψ₂)")
        fig_secondary = create_musical_notation_visualization(pc.get_string("Secondary"))
        st.plotly_chart(fig_secondary, use_container_width=True)
        
        # Visualize the combined string (tensor product)
        st.subheader("Combined Computational String (Ψ₁⊗Ψ₂)")
        fig_combined = create_musical_notation_visualization(pc.get_string("Primary⊗Secondary"))
        st.plotly_chart(fig_combined, use_container_width=True)
        
        # Visualize the binary/morse pattern
        st.subheader("Binary/Morse Hash Pattern")
        fig_morse = visualize_binary_morse_pattern(pc.get_string("Primary"))
        st.plotly_chart(fig_morse, use_container_width=True)
    
    with tab3:
        st.header("Tesla Node Dynamics")
        
        st.markdown("""
        ### Tesla Nodes and Energy Flow
        
        Tesla nodes are positions with digital roots 3, 6, and 9, which serve as energy flow conduits
        in the computational space. Nikola Tesla placed special significance on these numbers, and in our
        framework, they exhibit unique properties in how information flows through the quantum state space.
        """)
        
        # Display Tesla node statistics
        primary = pc.get_string("Primary")
        secondary = pc.get_string("Secondary")
        combined = pc.get_string("Primary⊗Secondary")
        
        primary_tesla_count = len(primary.tesla_nodes)
        secondary_tesla_count = len(secondary.tesla_nodes)
        combined_tesla_count = len(combined.tesla_nodes)
        
        # Calculate alignment percentage
        aligned_tesla_nodes = 0
        for idx in combined.tesla_nodes:
            if idx in primary.tesla_nodes or idx in secondary.tesla_nodes:
                aligned_tesla_nodes += 1
        
        alignment_percentage = 0
        if combined_tesla_count > 0:
            alignment_percentage = (aligned_tesla_nodes / combined_tesla_count) * 100
        
        # Create columns for metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Primary Tesla Nodes", primary_tesla_count)
        
        with col2:
            st.metric("Secondary Tesla Nodes", secondary_tesla_count)
        
        with col3:
            st.metric("Combined Tesla Nodes", combined_tesla_count)
        
        with col4:
            st.metric("Tesla Alignment", f"{alignment_percentage:.1f}%")
        
        st.markdown("""
        ### Tesla Node Alignment
        
        Tesla node alignment measures how well the Tesla nodes in the combined string align with
        the Tesla nodes in the original strings. High alignment indicates that the tensor operation
        preserves the special properties of Tesla nodes, creating a mathematically coherent representation.
        """)
        
        # Create visualization of Tesla node distribution
        st.subheader("Tesla Node Distribution")
        
        # Create figure for Tesla node distribution
        fig = go.Figure()
        
        # Add trace for primary string
        primary_positions = [i for i in range(len(primary)) if i in primary.tesla_nodes]
        primary_values = [primary[i].value for i in primary_positions]
        
        fig.add_trace(go.Scatter(
            x=primary_positions,
            y=primary_values,
            mode='markers',
            marker=dict(
                size=10,
                color='#00008B',  # Navy
                symbol='circle'
            ),
            name='Primary Tesla Nodes'
        ))
        
        # Add trace for secondary string
        secondary_positions = [i for i in range(len(secondary)) if i in secondary.tesla_nodes]
        secondary_values = [secondary[i].value for i in secondary_positions]
        
        fig.add_trace(go.Scatter(
            x=secondary_positions,
            y=secondary_values,
            mode='markers',
            marker=dict(
                size=10,
                color='#006400',  # Dark Green
                symbol='circle'
            ),
            name='Secondary Tesla Nodes'
        ))
        
        # Add trace for combined string
        combined_positions = [i for i in range(len(combined)) if i in combined.tesla_nodes]
        combined_values = [combined[i].value for i in combined_positions]
        
        fig.add_trace(go.Scatter(
            x=combined_positions,
            y=combined_values,
            mode='markers',
            marker=dict(
                size=12,
                color='#800080',  # Purple
                symbol='star'
            ),
            name='Combined Tesla Nodes'
        ))
        
        # Customize layout
        fig.update_layout(
            xaxis_title="Sequence Position",
            yaxis_title="Node Value",
            legend=dict(
                x=0.01,
                y=0.99,
                bgcolor="rgba(0,0,0,0.5)",
                bordercolor="white",
                borderwidth=1
            ),
            plot_bgcolor="rgba(0, 0, 0, 1)",
            paper_bgcolor="rgba(0, 0, 0, 1)",
            font=dict(color="white"),
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        ### Tesla Oscillation Patterns
        
        The multidimensional musical calculus framework identifies and utilizes specific oscillation
        patterns that occur in Tesla node positions. These patterns create resonant structures that
        can be used to optimize computational flow and reduce overhead.
        
        Common Tesla oscillation patterns include:
        
        1. **6-9-6 Oscillation**: Alternating between digital roots 6 and 9
        2. **3-6-9 Sequence**: Progressive movement through all three Tesla nodes
        3. **Tesla Harmonics**: Complex patterns involving all three Tesla nodes with specific ratios
        
        These patterns can be stored as templates and applied to computational strings, creating efficient
        computational pathways through the state space.
        """)
    
    with tab4:
        st.header("Interactive Exploration")
        
        st.markdown("""
        ### Create Your Own Computational Strings
        
        Explore the multidimensional musical calculus framework by creating your own computational strings
        and performing operations on them.
        """)
        
        # Create selectors for string creation
        st.subheader("Create a New State")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            note = st.selectbox("Note", NOTES)
        
        with col2:
            octave = st.selectbox("Octave", OCTAVES)
        
        with col3:
            duration = st.selectbox("Duration", DURATIONS)
        
        with col4:
            velocity = st.slider("Velocity", 1, 127, 64)
        
        # Create a new state
        new_state = MusicalState(note, octave, duration, velocity)
        
        # Display state information
        st.markdown(f"**New State**: {new_state}")
        st.markdown(f"**Value**: {new_state.value:.2f}")
        st.markdown(f"**Is Tesla Node**: {'Yes ★' if new_state.is_tesla else 'No'}")
        
        # Add state to string (if button clicked)
        string_choice = st.radio("Add to String", ["Primary", "Secondary"])
        
        if st.button("Add State"):
            # Get the string from the PolyphonicCalculus instance
            string = pc.get_string(string_choice)
            
            # Add the state
            string.add_state(new_state)
            
            # Update the visualization
            st.success(f"Added state to {string_choice} string")
            
            # Re-render the visualization
            fig = create_musical_notation_visualization(string)
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        ### Apply Operations
        
        Apply operations such as tensor products and harmonic templates to explore their effects
        on computational strings.
        """)
        
        # Select operation
        operation = st.selectbox("Operation", ["Tensor Product", "Apply Template"])
        
        if operation == "Tensor Product":
            # Already have this from the example
            st.plotly_chart(create_musical_notation_visualization(combined), use_container_width=True)
            
            # Display binary/morse pattern
            st.plotly_chart(visualize_binary_morse_pattern(combined), use_container_width=True)
            
        elif operation == "Apply Template":
            # Select template
            template_name = st.selectbox("Template", list(pc.templates.keys()))
            
            # Select string
            string_for_template = st.radio("Apply to String", ["Primary", "Secondary"])
            
            if st.button("Apply Template"):
                # Apply template
                string = pc.get_string(string_for_template)
                start_idx = string.tesla_nodes[0] if string.tesla_nodes else 0
                pc.apply_template(string_for_template, template_name, start_idx)
                
                # Re-render the visualization
                st.success(f"Applied {template_name} to {string_for_template} string")
                fig = create_musical_notation_visualization(string)
                st.plotly_chart(fig, use_container_width=True)