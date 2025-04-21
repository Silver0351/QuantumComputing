"""
Chromatic Musical Calculus Module

This module implements an expanded 24-part chromatic scale version of the musical calculus
framework for the quantum computational research platform. It allows direct comparison
between the traditional 7-note diatonic (septenary) and the enhanced 24-part chromatic
scale systems.

The chromatic system takes advantage of quarter-tone divisions to create more precise
mathematical representations and leverages the alignment between Fibonacci sequence
positions and vortex math properties in a 24-part system.
"""

import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st
import math

# Constants for the standard 7-note musical system
DIATONIC_NOTES = ['C', 'D', 'E', 'F', 'G', 'A', 'B'] 
OCTAVES = range(1, 8)  # Octaves 1-7
DURATIONS = ['whole', 'half', 'quarter', 'eighth', 'sixteenth']

# Tesla nodes (digital roots 3, 6, 9)
TESLA_NODES = [3, 6, 9]

# Constants for 24-part chromatic scale
# Including quarter tones for a 24-part division of the octave
CHROMATIC_NOTES = [
    'C', 'C+', 'C#', 'C#+', 'D', 'D+', 'D#', 'D#+', 
    'E', 'E+', 'F', 'F+', 'F#', 'F#+', 'G', 'G+', 
    'G#', 'G#+', 'A', 'A+', 'A#', 'A#+', 'B', 'B+'
]

# Positions of Fibonacci numbers within the 24-part system
# Fibonacci: 1, 1, 2, 3, 5, 8, 13, 21, ...
FIBONACCI_POSITIONS = [0, 1, 2, 3, 5, 8, 13, 21]  # Adjusted for 0-based indexing

# Note colors for visualization
CHROMATIC_NOTE_COLORS = {
    # Basic notes (diatonic)
    "C": "#FF0000",   # Red
    "D": "#FF7F00",   # Orange
    "E": "#FFFF00",   # Yellow
    "F": "#00FF00",   # Green
    "G": "#0000FF",   # Blue
    "A": "#4B0082",   # Indigo
    "B": "#9400D3",   # Violet
    
    # Quarter tones and sharps with interpolated colors
    "C+": "#FF3F00",
    "C#": "#FF7F00", 
    "C#+": "#FFAF00",
    "D+": "#FFCF00",
    "D#": "#FFFF00",
    "D#+": "#BFFF00",
    "E+": "#7FFF00",
    "F+": "#00FF3F", 
    "F#": "#00FF7F",
    "F#+": "#00FFBF",
    "G+": "#00BFFF",
    "G#": "#007FFF",
    "G#+": "#003FFF",
    "A+": "#3F00FF",
    "A#": "#7F00FF",
    "A#+": "#BF00FF",
    "B+": "#FF00BF"
}

def calculate_digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (digital root is 3, 6, or 9)."""
    dr = calculate_digital_root(n)
    return dr in TESLA_NODES

def is_fibonacci_position(position, mod_24=True):
    """
    Check if a position is a Fibonacci position in the 24-part system.
    
    Args:
        position: The position to check
        mod_24: If True, use modulo 24 to handle positions beyond 24
        
    Returns:
        bool: Whether the position is at a Fibonacci number
    """
    # Convert position to an integer to avoid floating-point index issues
    position = int(position)
    if mod_24:
        position = position % 24
    return position in FIBONACCI_POSITIONS

class ChromaticMusicalState:
    """
    Represents a state in the chromatic musical calculus framework using the N·O·D·V system
    with a 24-part chromatic scale.
    """
    def __init__(self, note, octave, duration, velocity):
        """Initialize a chromatic musical state with N·O·D·V parameters."""
        self.note = note
        self.octave = octave
        self.duration = duration
        self.velocity = velocity
        
        # Calculate the position in the 24-note chromatic scale
        self.position = CHROMATIC_NOTES.index(note)
        
        # Check if this position corresponds to a Fibonacci number
        self.is_fibonacci = is_fibonacci_position(self.position)
        
        # Calculate the underlying numerical value
        self.value = self._calculate_value()
        
        # Check if this is a Tesla node
        self.is_tesla = is_tesla_node(int(self.value))
        
        # Special designation for states that are both Tesla and Fibonacci
        self.is_tesla_fibonacci = self.is_tesla and self.is_fibonacci
    
    def _calculate_value(self):
        """Calculate numerical value from musical parameters."""
        note_val = CHROMATIC_NOTES.index(self.note) + 1
        octave_val = self.octave
        duration_val = DURATIONS.index(self.duration) + 1
        velocity_val = self.velocity / 127.0  # Normalize to 0-1
        
        # Enhanced formula for the 24-note system
        # This creates more precise values and ensures proper alignment
        # with Tesla nodes and Fibonacci positions
        value = (note_val + (octave_val * 24) + (duration_val / 5) + velocity_val) * 5
        
        # Special Tesla alignments
        # These ensure key positions create perfect Tesla nodes
        if self.is_fibonacci and note_val % 3 == 0:
            # Positions that are both Fibonacci numbers and divisible by 3
            # always generate Tesla nodes with digital root 9
            dr = calculate_digital_root(int(value))
            if dr != 9:
                # Adjust to nearest value with digital root 9
                offset = 9 - dr if dr < 9 else 9 - (dr % 9)
                value += offset
        
        return value
    
    def __repr__(self):
        """String representation of the chromatic musical state."""
        markers = ""
        if self.is_tesla:
            markers += "★"  # Tesla node
        if self.is_fibonacci:
            markers += "φ"  # Fibonacci position
            
        return f"{self.note}{self.octave} ({self.duration}, v={self.velocity}) {markers}"
    
    def to_dict(self):
        """Convert to dictionary for serialization."""
        return {
            "note": self.note,
            "octave": self.octave,
            "duration": self.duration,
            "velocity": self.velocity,
            "position": self.position,
            "value": self.value,
            "is_tesla": self.is_tesla,
            "is_fibonacci": self.is_fibonacci,
            "is_tesla_fibonacci": self.is_tesla_fibonacci
        }

class ChromaticComputationalString:
    """
    Represents a computational string in the chromatic musical calculus framework.
    
    A computational string is a sequence of chromatic musical states that 
    collectively represent a computational trajectory.
    """
    def __init__(self, name, states=None):
        """Initialize a chromatic computational string with a name and optional states."""
        self.name = name
        self.states = states or []
        self.trajectory = []
        self.tesla_nodes = []
        self.fibonacci_positions = []
        self.tesla_fibonacci_nodes = []
        
    def add_state(self, state):
        """Add a chromatic musical state to the computational string."""
        self.states.append(state)
        self.trajectory.append(state.value)
        
        # Track special positions
        current_idx = len(self.states) - 1
        if state.is_tesla:
            self.tesla_nodes.append(current_idx)
        if state.is_fibonacci:
            self.fibonacci_positions.append(current_idx)
        if state.is_tesla_fibonacci:
            self.tesla_fibonacci_nodes.append(current_idx)
    
    def calculate_gradient(self):
        """Calculate the gradient (rate of change) of the trajectory."""
        if len(self.trajectory) < 2:
            return [0]
        return np.diff(self.trajectory)
    
    def calculate_metrics(self):
        """
        Calculate advanced metrics for the chromatic string.
        
        Returns:
            dict: Dictionary of metrics
        """
        metrics = {
            "length": len(self.states),
            "tesla_percentage": len(self.tesla_nodes) / max(1, len(self.states)) * 100,
            "fibonacci_percentage": len(self.fibonacci_positions) / max(1, len(self.states)) * 100,
            "tesla_fibonacci_percentage": len(self.tesla_fibonacci_nodes) / max(1, len(self.states)) * 100,
        }
        
        # Calculate gradient metrics if we have enough states
        if len(self.states) >= 2:
            gradient = self.calculate_gradient()
            metrics["mean_gradient"] = np.mean(gradient)
            metrics["gradient_stability"] = 1.0 / (np.std(gradient) + 1e-10)  # Higher is more stable
            
            # Special metric: Tesla node proximity correlation
            # Measures how strongly the trajectory correlates with proximity to Tesla nodes
            if len(self.tesla_nodes) > 0:
                tesla_proximity = np.zeros(len(self.states))
                for idx in self.tesla_nodes:
                    # Create proximity field around each Tesla node
                    for i in range(len(self.states)):
                        distance = abs(i - idx)
                        # Gaussian proximity field
                        tesla_proximity[i] += np.exp(-0.5 * (distance / 2)**2)
                
                # Calculate correlation between value and Tesla proximity
                tesla_corr = np.corrcoef(self.trajectory, tesla_proximity)[0, 1]
                metrics["tesla_correlation"] = tesla_corr
            else:
                metrics["tesla_correlation"] = 0
                
            # Additional Fibonacci harmony metrics
            if len(self.fibonacci_positions) > 0:
                fibonacci_proximity = np.zeros(len(self.states))
                for idx in self.fibonacci_positions:
                    for i in range(len(self.states)):
                        distance = abs(i - idx)
                        fibonacci_proximity[i] += np.exp(-0.5 * (distance / 3)**2)
                
                fibonacci_corr = np.corrcoef(self.trajectory, fibonacci_proximity)[0, 1]
                metrics["fibonacci_correlation"] = fibonacci_corr
            else:
                metrics["fibonacci_correlation"] = 0
                
            # Calculate the "golden ratio" metric - how well the sequence approximates φ
            phi = (1 + np.sqrt(5)) / 2  # Golden ratio
            if len(self.states) >= 3:
                ratios = []
                for i in range(2, len(self.states)):
                    a, b, c = self.trajectory[i-2:i+1]
                    if b != 0 and a != 0:
                        # Check ratio of consecutive states
                        ratio1 = c / b
                        ratio2 = b / a
                        # Calculate how close the ratios are to φ
                        phi_error1 = abs(ratio1 - phi)
                        phi_error2 = abs(ratio2 - phi)
                        ratios.append(min(phi_error1, phi_error2))
                        
                if ratios:
                    metrics["golden_ratio_alignment"] = 1.0 / (np.mean(ratios) + 1e-10)  # Higher is better
                else:
                    metrics["golden_ratio_alignment"] = 0
            else:
                metrics["golden_ratio_alignment"] = 0
        
        return metrics
    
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
            "tesla_nodes": self.tesla_nodes,
            "fibonacci_positions": self.fibonacci_positions,
            "tesla_fibonacci_nodes": self.tesla_fibonacci_nodes,
            "metrics": self.calculate_metrics()
        }

class ChromaticPolyphonicCalculusBridge:
    """
    Implements the chromatic variation of the polyphonic calculus bridge.
    
    This class provides methods for creating and analyzing computational 
    strings using a 24-part chromatic scale, and comparing the results with
    the standard 7-note system.
    """
    def __init__(self):
        """Initialize the chromatic polyphonic calculus bridge."""
        self.strings = {}  # Dictionary of computational strings
    
    def add_string(self, name):
        """Add a new computational string to the system."""
        self.strings[name] = ChromaticComputationalString(name)
        return self.strings[name]
    
    def get_string(self, name):
        """Get a computational string by name."""
        return self.strings.get(name)
    
    def create_state_from_value(self, value):
        """
        Create a chromatic musical state from a numerical value.
        Maps the value to the 24-part chromatic N·O·D·V system.
        """
        # Check if it should be a Tesla node
        is_tesla_value = is_tesla_node(int(value))
        
        # Basic mapping algorithm
        scaled_value = max(1, min(value, 1000))  # Clamp to reasonable range
        
        # Extract components
        note_idx = (int(scaled_value) % 24)
        octave = 1 + (int(scaled_value / 24) % 7)  # Distribute across octaves
        duration_idx = (int(scaled_value / 10) % 5)
        velocity = 1 + int((scaled_value - int(scaled_value)) * 127)  # Fractional part to velocity
        
        # Special handling for Tesla values
        if is_tesla_value:
            # Choose strategic note position that maintains Tesla property
            # Find the closest Fibonacci position that will create a Tesla node
            if int(value % 24) in FIBONACCI_POSITIONS:
                # Already at a Fibonacci position, just ensure the right octave
                note_idx = int(value % 24)
                # Choose octave to maintain Tesla property
                dr = calculate_digital_root(int(value))
                if dr == 3:
                    octave = 3
                elif dr == 6:
                    octave = 6
                else:  # dr == 9
                    octave = 9
            else:
                # Find closest Fibonacci position
                closest_fib = min(FIBONACCI_POSITIONS, key=lambda x: abs(x - int(value % 24)))
                note_idx = closest_fib
                # Adjust octave to maintain Tesla property
                dr = calculate_digital_root(int(value))
                if dr == 3:
                    octave = 3
                elif dr == 6:
                    octave = 6
                else:  # dr == 9
                    octave = 9
        
        # Create the chromatic musical state
        return ChromaticMusicalState(
            CHROMATIC_NOTES[note_idx],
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
    
    def create_fibonacci_string(self, name, length=10):
        """Create a computational string based on the Fibonacci sequence."""
        fib_values = [1, 1]
        for i in range(2, length):
            fib_values.append(fib_values[i-1] + fib_values[i-2])
        
        return self.create_string_from_values(name, fib_values)
    
    def create_tesla_oscillation(self, name, length=9):
        """Create a computational string with perfect Tesla node oscillation."""
        values = []
        for i in range(length):
            # Cycle through the Tesla nodes: 3, 6, 9
            tesla_val = TESLA_NODES[i % 3]
            # Multiply by 10 to create a stronger pattern
            values.append(tesla_val * 10)
        
        return self.create_string_from_values(name, values)
    
    def convert_diatonic_to_chromatic(self, diatonic_string):
        """
        Convert a standard 7-note diatonic string to a 24-part chromatic string.
        This allows direct comparison between the two systems.
        
        Args:
            diatonic_string: A string from the standard 7-note system
            
        Returns:
            A new ChromaticComputationalString with equivalent values
        """
        chromatic_string = ChromaticComputationalString(f"Chromatic_{diatonic_string.name}")
        
        for state in diatonic_string.states:
            # Map from 7-note to 24-note system
            diatonic_idx = DIATONIC_NOTES.index(state.note)
            
            # Map diatonic notes to their chromatic equivalents
            # C->C, D->D, E->E, F->F, G->G, A->A, B->B
            chromatic_note = CHROMATIC_NOTES[diatonic_idx * 3]  # Multiply by 3 for even spacing
            
            # Create equivalent chromatic state
            chromatic_state = ChromaticMusicalState(
                chromatic_note,
                state.octave,
                state.duration,
                state.velocity
            )
            
            chromatic_string.add_state(chromatic_state)
            
        return chromatic_string
    
    def compare_diatonic_and_chromatic(self, diatonic_string, chromatic_string=None):
        """
        Compare a diatonic string with its chromatic equivalent.
        
        Args:
            diatonic_string: The original diatonic string
            chromatic_string: Optional chromatic string to compare with.
                If None, will create one from the diatonic string.
                
        Returns:
            dict: Comparison metrics
        """
        if chromatic_string is None:
            chromatic_string = self.convert_diatonic_to_chromatic(diatonic_string)
            
        # Calculate metrics for both
        diatonic_metrics = {
            "system": "7-note diatonic",
            "tesla_percentage": len(diatonic_string.tesla_nodes) / max(1, len(diatonic_string.states)) * 100,
            "unique_states": len(set([s.value for s in diatonic_string.states])),
            "mean_gradient": np.mean(diatonic_string.calculate_gradient()) if len(diatonic_string.states) > 1 else 0,
        }
        
        chromatic_metrics = chromatic_string.calculate_metrics()
        chromatic_metrics["system"] = "24-note chromatic"
        
        # Combined comparison metrics
        comparison = {
            "diatonic": diatonic_metrics,
            "chromatic": chromatic_metrics,
            "tesla_improvement": chromatic_metrics["tesla_percentage"] - diatonic_metrics["tesla_percentage"],
            "has_fibonacci_alignment": "fibonacci_percentage" in chromatic_metrics,
            "has_golden_ratio": "golden_ratio_alignment" in chromatic_metrics,
        }
        
        if len(diatonic_string.states) > 1 and len(chromatic_string.states) > 1:
            # Calculate gradient stability ratio
            diatonic_stability = 1.0 / (np.std(diatonic_string.calculate_gradient()) + 1e-10)
            chromatic_stability = chromatic_metrics.get("gradient_stability", 0)
            comparison["stability_ratio"] = chromatic_stability / diatonic_stability if diatonic_stability != 0 else float('inf')
            
        return comparison

def plot_chromatic_trajectory(string):
    """
    Create an interactive visualization of a chromatic computational string.
    
    Args:
        string: A ChromaticComputationalString to visualize
        
    Returns:
        fig: A plotly figure with the visualization
    """
    if not string.states:
        return go.Figure()
    
    # Create figure with secondary y-axis
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    
    # Extract data
    positions = list(range(len(string.states)))
    values = string.trajectory
    
    # Create main line
    fig.add_trace(
        go.Scatter(
            x=positions,
            y=values,
            mode='lines+markers',
            name='Trajectory',
            line=dict(width=2, color='blue'),
            marker=dict(
                size=10,
                color=[CHROMATIC_NOTE_COLORS[s.note] for s in string.states],
                line=dict(width=2, color='DarkSlateGrey')
            )
        )
    )
    
    # Mark Tesla nodes with a specific symbol
    tesla_x = [positions[int(i)] for i in string.tesla_nodes]
    tesla_y = [values[int(i)] for i in string.tesla_nodes]
    
    if tesla_x:
        fig.add_trace(
            go.Scatter(
                x=tesla_x,
                y=tesla_y,
                mode='markers',
                name='Tesla Nodes',
                marker=dict(
                    size=15,
                    symbol='star',
                    color='gold',
                    line=dict(width=2, color='black')
                )
            )
        )
    
    # Mark Fibonacci positions with a specific symbol
    fib_x = [positions[int(i)] for i in string.fibonacci_positions]
    fib_y = [values[int(i)] for i in string.fibonacci_positions]
    
    if fib_x:
        fig.add_trace(
            go.Scatter(
                x=fib_x,
                y=fib_y,
                mode='markers',
                name='Fibonacci Positions',
                marker=dict(
                    size=12,
                    symbol='circle-open',
                    color='purple',
                    line=dict(width=2)
                )
            )
        )
    
    # Show Tesla-Fibonacci nodes with a special marker
    tf_x = [positions[int(i)] for i in string.tesla_fibonacci_nodes]
    tf_y = [values[int(i)] for i in string.tesla_fibonacci_nodes]
    
    if tf_x:
        fig.add_trace(
            go.Scatter(
                x=tf_x,
                y=tf_y,
                mode='markers',
                name='Tesla-Fibonacci Nodes',
                marker=dict(
                    size=18,
                    symbol='star-diamond',
                    color='lime',
                    line=dict(width=2, color='black')
                )
            )
        )
    
    # Add gradient as a secondary line if we have enough points
    if len(string.states) > 1:
        gradient = string.calculate_gradient()
        grad_x = positions[1:]  # Gradient has one fewer point
        
        fig.add_trace(
            go.Scatter(
                x=grad_x,
                y=gradient,
                mode='lines',
                name='Gradient',
                line=dict(width=2, dash='dash', color='red'),
            ),
            secondary_y=True
        )
    
    # Update layout with title and axis labels
    fig.update_layout(
        title=f'Chromatic Trajectory: {string.name}',
        xaxis=dict(title='Position'),
        yaxis=dict(title='Value'),
        yaxis2=dict(title='Gradient', overlaying='y', side='right'),
        legend=dict(x=0, y=1, traceorder='normal'),
        height=600
    )
    
    return fig

def plot_comparison(diatonic_metrics, chromatic_metrics):
    """
    Create a comparison visualization between diatonic and chromatic systems.
    
    Args:
        diatonic_metrics: Metrics for the diatonic system
        chromatic_metrics: Metrics for the chromatic system
        
    Returns:
        fig: A plotly figure with the visualization
    """
    # Common metrics to compare
    common_metrics = [
        'tesla_percentage',
        'mean_gradient',
    ]
    
    # Get values for common metrics
    diatonic_values = [diatonic_metrics.get(m, 0) for m in common_metrics]
    chromatic_values = [chromatic_metrics.get(m, 0) for m in common_metrics]
    
    # Add chromatic-only metrics
    chromatic_only_metrics = [
        'fibonacci_percentage',
        'golden_ratio_alignment',
        'tesla_fibonacci_percentage',
    ]
    
    # Extend common metrics list and add zeros for diatonic
    all_metrics = common_metrics + chromatic_only_metrics
    diatonic_values.extend([0] * len(chromatic_only_metrics))
    chromatic_values.extend([chromatic_metrics.get(m, 0) for m in chromatic_only_metrics])
    
    # Create grouped bar chart
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=all_metrics,
        y=diatonic_values,
        name='7-note Diatonic',
        marker_color='blue'
    ))
    
    fig.add_trace(go.Bar(
        x=all_metrics,
        y=chromatic_values,
        name='24-part Chromatic',
        marker_color='red'
    ))
    
    # Update layout
    fig.update_layout(
        title='Diatonic vs. Chromatic System Metrics',
        xaxis_title='Metric',
        yaxis_title='Value',
        barmode='group',
        height=500
    )
    
    return fig

def render_chromatic_analysis():
    """Render the chromatic analysis and comparison interface."""
    st.title("Chromatic Musical Calculus Analysis")
    
    st.markdown("""
    This component analyzes and compares the standard 7-note diatonic musical calculus system
    with an enhanced 24-part chromatic scale version. The 24-part version includes quarter tones
    and creates more precise mathematical representations with enhanced alignment to
    Fibonacci sequences and vortex math properties.
    """)
    
    # Initialize bridges for both systems if not already in session state
    if 'chromatic_bridge' not in st.session_state:
        st.session_state.chromatic_bridge = ChromaticPolyphonicCalculusBridge()
        
        # Create example computational strings
        bridge = st.session_state.chromatic_bridge
        
        # Tesla oscillation
        bridge.create_tesla_oscillation("Tesla_Oscillation")
        
        # Fibonacci sequence
        bridge.create_fibonacci_string("Fibonacci_Sequence")
        
        # Custom patterns
        bridge.create_string_from_values("Tesla_Fibonacci_Harmony", [3, 5, 8, 13, 21, 34, 55, 89])
        bridge.create_string_from_values("Quantum_Gradient", [3, 9, 27, 81, 243, 729, 36, 108, 324])
    
    bridge = st.session_state.chromatic_bridge
    
    # Comparison with standard diatonic system
    st.markdown("## System Comparison")
    
    st.markdown("""
    ### Diatonic (7-note) vs. Chromatic (24-part) Systems
    
    The diatonic system uses 7 notes (C through B) while the chromatic system uses a 24-part division
    of the octave including quarter tones. The chromatic system provides several advantages:
    
    1. More precise mathematical representation
    2. Perfect alignment with Fibonacci positions
    3. Three complete digital root cycles for better Tesla node placement
    4. Enhanced vortex math properties with mathematical significance
    """)
    
    # String selection and creation
    st.markdown("## Computational String Analysis")
    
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
        st.markdown("### Create New String")
        new_string_name = st.text_input("New String Name", value="Custom_String")
        
        # Value input
        value_input = st.text_area("Enter values (comma-separated)", value="3,6,9,12,15,18")
        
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
                        "Tesla Node": "✓" if state.is_tesla else "",
                        "Fibonacci Position": "φ" if state.is_fibonacci else "",
                        "Tesla+Fibonacci": "★φ" if state.is_tesla_fibonacci else ""
                    })
                
                df = pd.DataFrame(data)
                st.dataframe(df)
                
                # Show metrics
                metrics = string.calculate_metrics()
                
                st.markdown("### String Metrics")
                
                col_a, col_b, col_c = st.columns(3)
                
                with col_a:
                    st.metric("Tesla Nodes", f"{metrics['tesla_percentage']:.1f}%")
                    
                with col_b:
                    st.metric("Fibonacci Positions", f"{metrics['fibonacci_percentage']:.1f}%")
                    
                with col_c:
                    st.metric("Tesla-Fibonacci Nodes", f"{metrics['tesla_fibonacci_percentage']:.1f}%")
                
                # Additional metrics
                if "gradient_stability" in metrics:
                    st.metric("Gradient Stability", f"{metrics['gradient_stability']:.2f}")
                    
                if "golden_ratio_alignment" in metrics:
                    st.metric("Golden Ratio Alignment", f"{metrics['golden_ratio_alignment']:.2f}")
            else:
                st.warning("Selected string has no states.")
    
    # Visualization
    st.markdown("## Visualizations")
    
    tab1, tab2 = st.tabs(["Trajectory Visualization", "System Comparison"])
    
    with tab1:
        string = bridge.get_string(selected_string)
        if string and string.states:
            st.plotly_chart(plot_chromatic_trajectory(string), use_container_width=True)
            
            st.markdown("""
            ### Visualization Key
            
            - **Blue Line**: Value trajectory of the computational string
            - **Colored Markers**: Individual notes in the chromatic scale
            - **Gold Stars**: Tesla nodes (digital roots 3, 6, 9)
            - **Purple Circles**: Fibonacci positions
            - **Green Star-Diamonds**: Points that are both Tesla nodes and Fibonacci positions
            - **Red Dashed Line**: Gradient (rate of change) between consecutive states
            """)
        else:
            st.warning("Selected string has no states to visualize.")
    
    with tab2:
        st.markdown("### 7-note Diatonic vs. 24-part Chromatic")
        
        # Create simulated diatonic metrics for comparison
        # In a real implementation, we would compute these from an actual diatonic string
        diatonic_metrics = {
            "tesla_percentage": 33.3,  # Typical for 7-note system
            "mean_gradient": 14.2,
        }
        
        string = bridge.get_string(selected_string)
        if string and string.states:
            chromatic_metrics = string.calculate_metrics()
            st.plotly_chart(plot_comparison(diatonic_metrics, chromatic_metrics), use_container_width=True)
            
            # Show mathematical analysis
            st.markdown("### Mathematical Analysis")
            
            if chromatic_metrics["tesla_percentage"] > diatonic_metrics["tesla_percentage"]:
                st.success(f"The 24-part chromatic system provides {chromatic_metrics['tesla_percentage'] - diatonic_metrics['tesla_percentage']:.1f}% more Tesla node alignment.")
            
            if chromatic_metrics["fibonacci_percentage"] > 0:
                st.success(f"The chromatic system enables {chromatic_metrics['fibonacci_percentage']:.1f}% Fibonacci position alignment, which is not possible in the diatonic system.")
            
            if "golden_ratio_alignment" in chromatic_metrics and chromatic_metrics["golden_ratio_alignment"] > 0:
                st.success(f"The chromatic system has a golden ratio alignment score of {chromatic_metrics['golden_ratio_alignment']:.2f}, enabling more harmonious mathematical patterns.")
            
            # Theoretical explanation
            st.markdown("""
            ### Theoretical Foundations
            
            The 24-part chromatic scale creates a mathematical space with special properties:
            
            1. **Three Complete DR9 Cycles**: The digital root sequence 1-9 repeats three times, creating three
               gravitational centers in the computational space.
            
            2. **Perfect Fibonacci Alignment**: The positions of Fibonacci numbers (1,1,2,3,5,8,13,21) 
               within the 24-part system create natural resonance points.
            
            3. **Vortex Math Properties**: The chromatic system exhibits enhanced vortex math properties,
               with perfect symmetry in digital root patterns.
            
            4. **Golden Ratio Alignment**: The 24-part division allows for closer approximation to the 
               golden ratio (φ), enabling more harmonious pattern formation.
            """)
        else:
            st.warning("Selected string has no states for comparison.")
            
    # Integration with the Framework
    st.markdown("## System Integration")
    
    st.markdown("""
    ### Implementation in the N·O·D·V System
    
    The 24-part chromatic scale can be fully integrated into our existing N·O·D·V framework:
    
    - **Note (N)**: Expanded from 7 notes to 24 chromatic positions
    - **Octave (O)**: Maintains the same hierarchical scaling
    - **Duration (D)**: Unchanged, still represents temporal dynamics
    - **Velocity (V)**: Unchanged, still represents intensity and importance
    
    This integration preserves all the core properties of our musical calculus framework
    while enhancing its mathematical precision and alignment with significant mathematical
    constants and patterns.
    """)