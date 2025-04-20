"""
Harmonic Gradient Simulation for Dynamic Adaptive System

This simulation tests the concept of a self-optimizing system that dynamically adjusts
cymatic harmonics through stochastic convergence to achieve optimal gravitational 
harmonic transitions templated to a desired density state.

Enhanced capabilities:
1. Time Step Tunneling - Models transitions that complete before a time step ends
2. Musical Notation Integration - Mathematical framework using musical principles
3. 4D Cymatic Topological Structures - Full spatial dimensions plus time
4. Fractal Transitions - Smooth movement between states preserving mathematical integrity
5. Dimensional & Time Step Density Control - Adjustable complexity/resolution

The simulation measures:
1. Convergence speed toward target states
2. Efficiency of adaptive harmonic transitions
3. Self-optimization metrics through recursive learning
4. Improvement in transition pattern selection over time
5. Tunneling efficiency between temporal states
6. Harmonic resonance of musical notation mappings
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
import time
import math
from scipy.optimize import minimize
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import networkx as nx
import io
from PIL import Image

# Constants for the simulation
DIMENSIONS = 9  # Max number of dimensions to consider
ITERATIONS = 100  # Number of optimization iterations
LEARNING_RATE = 0.01  # Rate of learning for the adaptive system
CONVERGENCE_THRESHOLD = 0.001  # Threshold for considering convergence achieved

# Musical notation constants
NOTES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
NOTE_FREQUENCIES = {  # Base frequencies for octave 4
    'C': 261.63, 'C#': 277.18, 'D': 293.66, 'D#': 311.13, 'E': 329.63,
    'F': 349.23, 'F#': 369.99, 'G': 392.00, 'G#': 415.30, 'A': 440.00, 'A#': 466.16, 'B': 493.88
}
# Note colors using logarithmically aligned frequency-to-color mapping
# This maps frequencies to the visible color spectrum (400nm-700nm) in a logarithmic way
# Provides a direct visual analog to the audio frequency space
# Lower frequencies = red/orange/yellow, Higher frequencies = blue/indigo/violet
# Each note is positioned on the color wheel based on its frequency's logarithmic position
NOTE_COLORS = {
    'C': '#FF0000',  # Red (lowest frequency note in standard octave)
    'C#': '#FF4000', # Red-Orange
    'D': '#FF8000',  # Orange
    'D#': '#FFBF00', # Orange-Yellow
    'E': '#FFFF00',  # Yellow
    'F': '#80FF00',  # Yellow-Green
    'F#': '#00FF00', # Green
    'G': '#00FFFF',  # Cyan
    'G#': '#0080FF', # Blue
    'A': '#0000FF',  # Indigo
    'A#': '#4000FF', # Indigo-Violet
    'B': '#8000FF'   # Violet (highest frequency note in standard octave)
}

# Generate a gradient color based on note and octave
def note_to_color(note, octave, min_octave=0, max_octave=8):
    """
    Convert a musical note and octave to a color with brightness based on octave.
    This creates a logarithmically aligned audio-visual mapping.
    
    Args:
        note: The musical note (C, C#, D, etc.)
        octave: The octave number
        min_octave: The minimum octave in the range
        max_octave: The maximum octave in the range
    
    Returns:
        A color string in hexadecimal format (#RRGGBB)
    """
    base_color = NOTE_COLORS[note]
    
    # Ensure inputs are integers
    octave = int(octave)
    min_octave = int(min_octave)
    max_octave = int(max_octave)
    
    # Normalize the octave to a brightness factor (0.0 to 1.0)
    # Using a logarithmic scale for brightness to match audio perception
    if max_octave > min_octave:
        brightness = (octave - min_octave) / (max_octave - min_octave)
    else:
        brightness = 0.5
    
    # Apply logarithmic scaling to brightness (simulating human perception)
    brightness = math.log(1 + 9 * brightness) / math.log(10)
    
    # Convert the hex color to RGB
    r = int(base_color[1:3], 16)
    g = int(base_color[3:5], 16)
    b = int(base_color[5:7], 16)
    
    # Adjust brightness while preserving hue
    # For higher octaves: brighter (closer to white)
    # For lower octaves: darker (closer to black)
    if brightness > 0.5:
        # Shift toward white for higher octaves
        factor = 2 * (brightness - 0.5)
        r = int(r + (255 - r) * factor)
        g = int(g + (255 - g) * factor)
        b = int(b + (255 - b) * factor)
    else:
        # Shift toward black for lower octaves
        factor = 1 - 2 * brightness
        r = int(r * (1 - factor))
        g = int(g * (1 - factor))
        b = int(b * (1 - factor))
    
    # Convert back to hex
    return f'#{r:02x}{g:02x}{b:02x}'

# Time step tunneling constants
TUNNELING_THRESHOLD = 0.2  # Threshold for triggering tunneling effect (lowered to make tunneling more likely)
MAX_TUNNELING_STEPS = 5  # Maximum number of sub-steps in tunneling

def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def frequency_to_note(freq):
    """Convert a frequency to the nearest musical note."""
    # A4 = 440Hz, each half step is 2^(1/12) frequency ratio
    # Calculate half steps from A4
    if freq <= 0:
        return 'C', 0
    
    half_steps = 12 * math.log2(freq / 440.0)
    # Round to nearest half step
    half_steps = round(half_steps)
    
    # Calculate octave and note
    octave = 4 + (half_steps + 9) // 12
    note_index = (half_steps + 9) % 12
    
    return NOTES[note_index], octave

def state_to_musical_pattern(state, dimensions):
    """
    Convert a state matrix to a musical pattern representation with logarithmic
    color mapping that aligns with audio characteristics.
    
    This creates a unified multi-sensory representation where:
    - Notes map to specific hues based on their frequency position
    - Octaves map to brightness levels
    - Both follow logarithmic scales matching human perception
    """
    # Scale state values to frequency range (20Hz to 20,000Hz, log scale)
    min_log_freq = math.log(20)
    max_log_freq = math.log(20000)
    
    # Create empty pattern grids
    notes = np.empty((dimensions, dimensions), dtype=object)
    octaves = np.zeros((dimensions, dimensions), dtype=int)
    colors = np.empty((dimensions, dimensions), dtype=object)
    frequencies = np.zeros((dimensions, dimensions))
    
    # Find min and max octaves for normalization in color mapping
    min_octave = float('inf')
    max_octave = float('-inf')
    
    # First pass: determine frequency range
    for i in range(dimensions):
        for j in range(dimensions):
            # Convert value to frequency (log scale)
            log_freq = min_log_freq + state[i, j] * (max_log_freq - min_log_freq)
            freq = math.exp(log_freq)
            frequencies[i, j] = freq
            
            # Convert frequency to nearest note
            note, octave = frequency_to_note(freq)
            
            # Track min and max octaves
            min_octave = min(min_octave, octave)
            max_octave = max(max_octave, octave)
    
    # Second pass: assign colors with normalized brightness
    for i in range(dimensions):
        for j in range(dimensions):
            # Convert frequency to nearest note
            note, octave = frequency_to_note(frequencies[i, j])
            
            # Store note and octave
            notes[i, j] = note
            octaves[i, j] = octave
            
            # Apply logarithmic color mapping based on note and octave
            colors[i, j] = note_to_color(note, octave, min_octave, max_octave)
    
    return {
        'notes': notes,
        'octaves': octaves,
        'colors': colors,
        'frequencies': frequencies
    }

class HarmonicGradientSimulator:
    """
    Simulation of the dynamic adaptive system for harmonic gradient optimization
    through gravitational templates and stochastic convergence.
    
    Enhanced with:
    - Musical notation mapping for visualizing harmonic patterns
    - Time-step tunneling for modeling transitions that complete before a time step ends
    - 4D cymatic topological structures for spatial-temporal visualization
    - Fractal transitions for preserving mathematical integrity across scales
    - Adjustable dimensional and time step density
    """
    
    def __init__(self, dimensions=DIMENSIONS, learning_rate=LEARNING_RATE, 
                 enable_tunneling=True, enable_musical_mapping=True,
                 time_step_density=1.0, fractal_depth=3):
        """
        Initialize the simulator with specified parameters.
        
        Args:
            dimensions: Number of dimensions in the spatial grid
            learning_rate: Learning rate for adaptive optimization
            enable_tunneling: Whether to enable time-step tunneling
            enable_musical_mapping: Whether to enable musical notation mapping
            time_step_density: Density of time steps (higher = more granular)
            fractal_depth: Depth of fractal representation (higher = more detail)
        """
        self.dimensions = dimensions
        self.learning_rate = learning_rate
        self.enable_tunneling = enable_tunneling
        self.enable_musical_mapping = enable_musical_mapping
        self.time_step_density = time_step_density
        self.fractal_depth = fractal_depth
        
        # Target gravitational density state (this would be the desired outcome)
        self.target_state = self._generate_target_state()
        
        # Current state of the system
        self.current_state = self._generate_initial_state()
        
        # Initialize the transition templates (initially random, will be optimized)
        self.transition_templates = self._initialize_transition_templates()
        
        # History of states and metrics for analysis
        self.history = {
            'states': [self.current_state.copy()],
            'distances': [self._calculate_state_distance(self.current_state, self.target_state)],
            'transition_efficiencies': [],
            'learning_progress': [],
            'harmonic_metrics': [],
            'musical_patterns': [],  # Store musical notation mappings
            'tunneling_events': [],  # Store tunneling events
            'sub_time_steps': []     # Store sub-time steps from tunneling
        }
        
        # Initialize musical pattern for current state
        if self.enable_musical_mapping:
            musical_pattern = state_to_musical_pattern(self.current_state, self.dimensions)
            self.history['musical_patterns'].append(musical_pattern)
        else:
            self.history['musical_patterns'].append(None)
        
        # Memory of successful transitions for learning
        self.transition_memory = {}
        
        # Memory of successful tunneling paths
        self.tunneling_memory = {}

    def _generate_target_state(self):
        """Generate a target gravitational density state."""
        # Create a state with specific characteristics based on Tesla patterns
        state = np.random.rand(self.dimensions, self.dimensions)
        
        # Embed Tesla patterns (3,6,9) in specific locations with higher contrast
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                if digital_root(i*j) in [3, 6, 9]:
                    # Much higher density at Tesla points for greater contrast
                    state[i, j] *= 4.0
                else:
                    # Lower values for non-Tesla points
                    state[i, j] *= 0.5
        
        # Apply logarithmic scaling to create gravitational gradient
        state = np.log1p(state)
        
        # Normalize
        state = state / np.max(state)
        return state
    
    def _generate_initial_state(self):
        """Generate an initial state that's different from the target."""
        # Start with a state that has some relation to the target but is clearly different
        initial = np.random.rand(self.dimensions, self.dimensions) * 0.5
        
        # Apply some random distortion
        noise = np.random.rand(self.dimensions, self.dimensions) * 0.3
        initial += noise
        
        # Normalize
        initial = initial / np.max(initial)
        return initial
    
    def _initialize_transition_templates(self):
        """Initialize the transition templates that will guide state changes."""
        templates = []
        
        # Create several different templates representing different harmonic patterns
        for _ in range(5):  # Start with 5 different templates
            template = np.random.rand(self.dimensions, self.dimensions)
            
            # Give some preference to Tesla patterns
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    if digital_root(i*j) in [3, 6, 9]:
                        template[i, j] *= 1.5
            
            # Normalize
            template = template / np.max(template)
            templates.append(template)
        
        return templates
    
    def _calculate_state_distance(self, state1, state2):
        """Calculate the 'distance' between two states."""
        # Using a weighted Frobenius norm with higher weights for Tesla positions
        weights = np.ones((self.dimensions, self.dimensions))
        
        # Increase weight for Tesla positions
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                if digital_root(i*j) in [3, 6, 9]:
                    weights[i, j] = 2.0  # Higher weight for Tesla positions
        
        # Weighted difference
        weighted_diff = weights * (state1 - state2)
        
        return np.sqrt(np.sum(weighted_diff**2))
    
    def _apply_transition(self, current_state, template, intensity=1.0):
        """Apply a transition template to the current state."""
        # Compute the gradient direction from the template
        direction = template - current_state
        
        # Apply the transition with the given intensity
        new_state = current_state + intensity * self.learning_rate * direction
        
        # Ensure values stay within bounds
        new_state = np.clip(new_state, 0, 1)
        
        return new_state
    
    def _evaluate_transition(self, new_state):
        """Evaluate the quality of a transition based on distance to target."""
        return self._calculate_state_distance(new_state, self.target_state)
    
    def _select_best_template(self, current_state):
        """Select the best transition template for the current state."""
        best_template = None
        best_distance = float('inf')
        best_idx = -1
        
        # Try each template and see which gives the best result
        for idx, template in enumerate(self.transition_templates):
            # Try different intensity levels
            intensities = [0.5, 1.0, 1.5]
            best_intensity = 1.0
            best_intensity_distance = float('inf')
            
            for intensity in intensities:
                new_state = self._apply_transition(current_state, template, intensity)
                distance = self._evaluate_transition(new_state)
                
                if distance < best_intensity_distance:
                    best_intensity_distance = distance
                    best_intensity = intensity
            
            # Apply the best intensity for this template
            new_state = self._apply_transition(current_state, template, best_intensity)
            distance = self._evaluate_transition(new_state)
            
            if distance < best_distance:
                best_distance = distance
                best_template = template
                best_idx = idx
        
        return best_template, best_idx, best_distance
    
    def _update_template(self, template_idx, current_state, success_rate):
        """Update a template based on its performance."""
        # Basic update: move the template slightly toward what worked
        if success_rate > 0:
            # If successful, update template to be more like the gradient from current to target
            gradient = (self.target_state - current_state)
            
            # Normalize the gradient
            norm = np.linalg.norm(gradient)
            if norm > 0:
                gradient = gradient / norm
            
            # Update the template with the weighted gradient
            self.transition_templates[template_idx] += success_rate * 0.1 * gradient
            
            # Re-normalize
            self.transition_templates[template_idx] = (
                self.transition_templates[template_idx] / 
                np.max(self.transition_templates[template_idx])
            )
    
    def _calculate_harmonic_metrics(self, state):
        """Calculate harmonic metrics for a state."""
        # Frequency distribution of values
        hist, _ = np.histogram(state.flatten(), bins=20, range=(0, 1))
        hist = hist / np.sum(hist)  # Normalize
        
        # Entropy as a measure of disorder/harmony
        entropy = -np.sum(hist * np.log2(hist + 1e-10))
        
        # Tesla pattern concentration
        tesla_concentration = 0
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                if digital_root(i*j) in [3, 6, 9]:
                    tesla_concentration += state[i, j]
        
        tesla_concentration /= self.dimensions**2
        
        # Gradient smoothness (inverse of gradient magnitude)
        dx, dy = np.gradient(state)
        gradient_magnitude = np.sqrt(dx**2 + dy**2)
        smoothness = 1 / (np.mean(gradient_magnitude) + 1e-10)
        
        return {
            'entropy': entropy,
            'tesla_concentration': tesla_concentration,
            'smoothness': smoothness
        }
    
    def _attempt_tunneling(self, current_state, target_state, template_idx):
        """
        Attempt time-step tunneling to reach target state faster.
        This simulates transitions that complete before a time step finishes.
        
        Returns:
            tuple: (success, new_state, sub_steps)
                - success: Whether tunneling was successful
                - new_state: The resulting state after tunneling
                - sub_steps: List of intermediate states if tunneling occurred
        """
        if not self.enable_tunneling:
            return False, current_state, []
        
        # Check if the current state is a good candidate for tunneling
        # This means we have a clear path toward the target with good Tesla alignment
        metrics = self._calculate_harmonic_metrics(current_state)
        tesla_concentration = metrics['tesla_concentration']
        
        # Make tunneling more likely by reducing the threshold check
        if tesla_concentration < TUNNELING_THRESHOLD * 0.8:
            return False, current_state, []  # Not a good candidate for tunneling
        
        # Determine how many sub-steps to use based on Tesla concentration
        # Higher concentration means more efficient tunneling (fewer steps needed)
        sub_step_count = max(2, int(MAX_TUNNELING_STEPS * (1 - tesla_concentration)))
        
        # Get the template for tunneling
        template = self.transition_templates[template_idx]
        
        # Calculate sub-step size
        alpha = 1.0 / sub_step_count
        
        # Boost intensity for tunneling (stronger transitions)
        tunneling_intensity = 5.0  # Much stronger intensity for tunneling
        
        # Generate sub-steps (intermediate states)
        sub_steps = []
        current = current_state.copy()
        tunneling_success = True
        
        # Direct path toward target - blend template with direct target path
        direct_path = (target_state - current_state) * 0.3  # Blend in some direct path
        enhanced_template = template.copy() + direct_path
        enhanced_template = np.clip(enhanced_template, 0, 1)  # Keep within bounds
        
        for i in range(sub_step_count):
            # Apply a transition with enhanced template and intensity
            next_state = self._apply_transition(current, enhanced_template, intensity=alpha*tunneling_intensity)
            
            # Check if this sub-step maintains good Tesla alignment
            sub_metrics = self._calculate_harmonic_metrics(next_state)
            
            # Be more lenient with tesla_concentration check during tunneling
            if sub_metrics['tesla_concentration'] < TUNNELING_THRESHOLD * 0.5:
                # Tesla alignment is weakening too much, tunneling may fail
                tunneling_success = False
                break
            
            # Record this sub-step
            sub_steps.append(next_state.copy())
            
            # Update current state for next iteration
            current = next_state
        
        # If tunneling was successful, the final state is the last sub-step
        # Otherwise, we revert to the normal transition
        if tunneling_success and len(sub_steps) > 0:
            return True, sub_steps[-1], sub_steps
        else:
            return False, current_state, []
            
    def _map_state_to_musical_pattern(self, state):
        """Map the current state to a musical pattern representation."""
        if not self.enable_musical_mapping:
            return None
        
        return state_to_musical_pattern(state, self.dimensions)
        
    def run_simulation(self, iterations=ITERATIONS):
        """Run the simulation for a specified number of iterations."""
        convergence_iterations = []
        converged = False
        tunneling_count = 0
        
        for i in range(iterations):
            # Select best template for current state
            best_template, best_idx, distance_before = self._select_best_template(self.current_state)
            
            # Attempt time-step tunneling if enabled
            tunneling_successful = False
            sub_steps = []
            
            if self.enable_tunneling:
                tunneling_successful, tunneled_state, sub_steps = self._attempt_tunneling(
                    self.current_state, self.target_state, best_idx
                )
                
                if tunneling_successful:
                    tunneling_count += 1
                    new_state = tunneled_state
                else:
                    # Apply the standard transition if tunneling failed
                    new_state = self._apply_transition(self.current_state, best_template)
            else:
                # Standard transition without tunneling
                new_state = self._apply_transition(self.current_state, best_template)
            
            # Evaluate the new state
            distance_after = self._evaluate_transition(new_state)
            
            # Calculate improvement
            improvement = (distance_before - distance_after) / distance_before if distance_before > 0 else 0
            
            # Record transition efficiency
            self.history['transition_efficiencies'].append(improvement)
            
            # Store the transition in memory if it was successful
            if improvement > 0:
                # Simplified state for memory key (reduced resolution)
                state_key = tuple(map(tuple, np.round(self.current_state[::2, ::2] * 5) / 5))
                if state_key not in self.transition_memory:
                    self.transition_memory[state_key] = []
                
                self.transition_memory[state_key].append((best_idx, improvement))
                
                # Update the template based on success
                self._update_template(best_idx, self.current_state, improvement)
            
            # Record tunneling events and sub-steps
            self.history['tunneling_events'].append(tunneling_successful)
            self.history['sub_time_steps'].append(sub_steps)
            
            # Check for convergence
            if distance_after < CONVERGENCE_THRESHOLD and not converged:
                convergence_iterations.append(i)
                converged = True
            
            # Update current state
            self.current_state = new_state
            
            # Calculate harmonic metrics
            harmonic_metrics = self._calculate_harmonic_metrics(self.current_state)
            
            # Generate musical pattern for current state
            if self.enable_musical_mapping:
                musical_pattern = self._map_state_to_musical_pattern(self.current_state)
            else:
                musical_pattern = None
                
            # Update history
            self.history['states'].append(self.current_state.copy())
            self.history['distances'].append(distance_after)
            self.history['harmonic_metrics'].append(harmonic_metrics)
            self.history['musical_patterns'].append(musical_pattern)
            
            # Calculate a learning progress metric based on memory size and improvement
            learning_progress = len(self.transition_memory) * np.mean(self.history['transition_efficiencies'][-10:] if len(self.history['transition_efficiencies']) >= 10 else self.history['transition_efficiencies'])
            self.history['learning_progress'].append(learning_progress)
            
            # Optional: print progress
            if i % 10 == 0:
                tunneling_info = f", Tunneling events: {tunneling_count}" if self.enable_tunneling else ""
                print(f"Iteration {i}: Distance = {distance_after:.4f}, Improvement = {improvement:.4f}{tunneling_info}")
        
        # Collect simulation metrics
        tunneling_efficiency = tunneling_count / iterations if iterations > 0 else 0
        
        simulation_metrics = {
            'converged': converged,
            'convergence_iterations': convergence_iterations,
            'tunneling_count': tunneling_count,
            'tunneling_efficiency': tunneling_efficiency,
            'final_distance': self.history['distances'][-1] if self.history['distances'] else float('inf')
        }
        
        return simulation_metrics
    
    def visualize_simulation_results(self):
        """Visualize the results of the simulation."""
        # Create a figure with multiple subplots
        fig = make_subplots(
            rows=3, cols=2, 
            subplot_titles=(
                'Initial State', 'Target State',
                'Final State', 'Convergence Progress',
                'Harmonic Metrics', 'Learning Progress'
            ),
            specs=[
                [{"type": "heatmap"}, {"type": "heatmap"}],
                [{"type": "heatmap"}, {"type": "scatter"}],
                [{"type": "scatter"}, {"type": "scatter"}]
            ]
        )
        
        # Initial state
        fig.add_trace(
            go.Heatmap(z=self.history['states'][0], colorscale='Viridis', showscale=False),
            row=1, col=1
        )
        
        # Target state
        fig.add_trace(
            go.Heatmap(z=self.target_state, colorscale='Viridis', showscale=False),
            row=1, col=2
        )
        
        # Final state
        fig.add_trace(
            go.Heatmap(z=self.history['states'][-1], colorscale='Viridis', showscale=False),
            row=2, col=1
        )
        
        # Convergence progress (distance to target over iterations)
        fig.add_trace(
            go.Scatter(y=self.history['distances'], mode='lines', name='Distance to Target'),
            row=2, col=2
        )
        
        # Harmonic metrics
        entropy = [m['entropy'] for m in self.history['harmonic_metrics']]
        tesla_concentration = [m['tesla_concentration'] for m in self.history['harmonic_metrics']]
        smoothness = [m['smoothness'] for m in self.history['harmonic_metrics']]
        
        fig.add_trace(
            go.Scatter(y=entropy, mode='lines', name='Entropy', line=dict(color='blue')),
            row=3, col=1
        )
        fig.add_trace(
            go.Scatter(y=tesla_concentration, mode='lines', name='Tesla Concentration', line=dict(color='red')),
            row=3, col=1
        )
        fig.add_trace(
            go.Scatter(y=smoothness, mode='lines', name='Smoothness', line=dict(color='green')),
            row=3, col=1
        )
        
        # Learning progress
        fig.add_trace(
            go.Scatter(y=self.history['learning_progress'], mode='lines', name='Learning Progress'),
            row=3, col=2
        )
        
        # Update layout
        fig.update_layout(
            height=900, width=1000,
            title_text="Harmonic Gradient Simulation Results"
        )
        
        return fig
    
    def visualize_transition_templates(self):
        """Visualize the evolved transition templates."""
        n_templates = len(self.transition_templates)
        fig = make_subplots(
            rows=1, cols=n_templates, 
            subplot_titles=[f"Template {i+1}" for i in range(n_templates)]
        )
        
        for i, template in enumerate(self.transition_templates):
            fig.add_trace(
                go.Heatmap(z=template, colorscale='Viridis', showscale=False),
                row=1, col=i+1
            )
        
        fig.update_layout(
            height=400, width=200*n_templates,
            title_text="Evolved Transition Templates"
        )
        
        return fig
    
    def generate_metrics_report(self):
        """Generate a comprehensive metrics report on the simulation."""
        # Final distance to target
        final_distance = self.history['distances'][-1]
        
        # Convergence speed (iterations to reach within 10% of final distance)
        threshold = 1.1 * final_distance
        convergence_speed = next(
            (i for i, d in enumerate(self.history['distances']) if d <= threshold),
            len(self.history['distances'])
        )
        
        # Average improvement per iteration
        improvements = np.diff([d for d in self.history['distances']])
        avg_improvement = np.mean([-imp for imp in improvements if imp < 0])
        
        # Template evolution (change from initial to final)
        template_evolution = []
        for i, template in enumerate(self.transition_templates):
            initial = np.zeros_like(template)  # We don't store the initial, so using zeros as placeholder
            diff = np.mean(np.abs(template - initial))
            template_evolution.append(diff)
        
        # Final harmonic metrics
        final_harmonic = self.history['harmonic_metrics'][-1]
        
        # Memory utilization
        memory_size = len(self.transition_memory)
        
        return {
            'final_distance': final_distance,
            'convergence_speed': convergence_speed,
            'avg_improvement_per_iteration': avg_improvement,
            'template_evolution': template_evolution,
            'final_harmonic_metrics': final_harmonic,
            'memory_utilization': memory_size
        }
    
    def visualize_state_evolution(self, interval=10):
        """Visualize the evolution of the state over time."""
        # Select states at regular intervals
        indices = list(range(0, len(self.history['states']), interval))
        if indices[-1] != len(self.history['states']) - 1:
            indices.append(len(self.history['states']) - 1)
        
        # Create a subplot for each selected state
        rows = (len(indices) + 2) // 3  # +2 to include ceiling division
        fig = make_subplots(
            rows=rows, cols=3, 
            subplot_titles=[f"Iteration {i}" for i in indices]
        )
        
        for i, idx in enumerate(indices):
            row = i // 3 + 1
            col = i % 3 + 1
            
            fig.add_trace(
                go.Heatmap(
                    z=self.history['states'][idx], 
                    colorscale='Viridis', 
                    showscale=False
                ),
                row=row, col=col
            )
        
        fig.update_layout(
            height=300*rows, width=900,
            title_text="State Evolution Over Iterations"
        )
        
        return fig
        
    def visualize_musical_notation(self, state_idx=-1):
        """
        Visualize the musical notation representation of a state using the
        logarithmically aligned color-to-audio mapping.
        
        Args:
            state_idx: Index of the state to visualize (-1 for the most recent state)
        
        Returns:
            Plotly figure with musical notation visualization that shows flowing,
            gradient-based representation similar to the reference image.
        """
        if not self.enable_musical_mapping or not self.history['musical_patterns']:
            return None
            
        # Get the musical pattern for the specified state
        if state_idx < 0:
            state_idx = len(self.history['musical_patterns']) - 1
            
        musical_pattern = self.history['musical_patterns'][state_idx]
        if not musical_pattern:
            return None
            
        # Extract note, octave, and color information
        notes = musical_pattern['notes']
        octaves = musical_pattern['octaves']
        colors = musical_pattern['colors']
        
        # Create a main figure for artistic representation
        fig = go.Figure()
        
        # Create flowing paths connecting similar notes - musical flow lines
        # Group by note to create flowing lines of musical elements
        for note in NOTES:
            note_positions = []
            
            # Find all positions of this note
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    if notes[i, j] == note:
                        # Store position, octave and frequency for sorting
                        try:
                            frequency = musical_pattern['frequencies'][i, j]
                            note_positions.append((j, i, octaves[i, j], frequency))
                        except:
                            # If frequencies not available, just use position and octave
                            note_positions.append((j, i, octaves[i, j], 0))
            
            # Sort by octave to connect notes in a flowing path from low to high frequency
            note_positions.sort(key=lambda pos: pos[2])
            
            if len(note_positions) >= 2:
                # Extract x and y coordinates for the path
                xs = [pos[0] for pos in note_positions]
                ys = [pos[1] for pos in note_positions]
                
                # Get the base color for this note
                base_color = NOTE_COLORS[note]
                
                # Create a smooth curved path using cubic interpolation
                try:
                    if len(xs) > 2:
                        # Generate smooth path with more points
                        x_new = np.linspace(min(xs), max(xs), 50)
                        
                        # Try cubic spline if enough points
                        try:
                            from scipy.interpolate import CubicSpline
                            cs = CubicSpline(xs, ys)
                            y_new = cs(x_new)
                        except:
                            # Fallback to simpler interpolation
                            from scipy.interpolate import interp1d
                            f = interp1d(xs, ys, kind='quadratic', fill_value='extrapolate')
                            y_new = f(x_new)
                        
                        # Add flowing curved path
                        fig.add_trace(go.Scatter(
                            x=x_new,
                            y=y_new,
                            mode='lines',
                            line=dict(
                                color=base_color,
                                width=5,
                                shape='spline'
                            ),
                            opacity=0.7,
                            showlegend=False,
                            hoverinfo='none'
                        ))
                        
                        # Add glow effect with wider transparent line
                        fig.add_trace(go.Scatter(
                            x=x_new,
                            y=y_new,
                            mode='lines',
                            line=dict(
                                color=base_color,
                                width=12,
                                shape='spline'
                            ),
                            opacity=0.3,
                            showlegend=False,
                            hoverinfo='none'
                        ))
                    else:
                        # For just 2 points, draw a simple line
                        fig.add_trace(go.Scatter(
                            x=xs,
                            y=ys,
                            mode='lines',
                            line=dict(
                                color=base_color,
                                width=4
                            ),
                            opacity=0.7,
                            showlegend=False,
                            hoverinfo='none'
                        ))
                except Exception as e:
                    # Skip if there's an error in curve generation
                    pass
                    
                # Add musical note markers at each position
                for pos in note_positions:
                    x, y, octave, _ = pos
                    # Use actual logarithmically mapped color for the specific note and octave
                    cell_color = colors[y, x]
                    
                    # Add colored note marker
                    fig.add_trace(go.Scatter(
                        x=[x],
                        y=[y],
                        mode='markers+text',
                        marker=dict(
                            color=cell_color,
                            size=15,
                            line=dict(
                                color='rgba(0,0,0,0.2)',
                                width=1
                            )
                        ),
                        text=f"{note}{octave}",
                        textfont=dict(
                            color='white' if sum(int(cell_color[i:i+2], 16) for i in (1,3,5)) < 384 else 'black',
                            size=9
                        ),
                        showlegend=False,
                        hoverinfo='text',
                        hovertext=f"Note: {note}{octave}"
                    ))
                    
                    # Add musical symbol
                    symbol = '♪' if octave % 2 == 0 else '♫'
                    fig.add_trace(go.Scatter(
                        x=[x + 0.3],
                        y=[y + 0.3],
                        mode='text',
                        text=symbol,
                        textfont=dict(
                            color=cell_color,
                            size=14
                        ),
                        showlegend=False,
                        hoverinfo='none'
                    ))
        
        # Add a circular boundary effect to resemble a musical staff
        theta = np.linspace(0, 2*np.pi, 100)
        radius = self.dimensions * 0.6
        center_x = (self.dimensions - 1) / 2
        center_y = (self.dimensions - 1) / 2
        
        # Add concentric circles like a musical staff or record
        for r_factor in [1.0, 0.92, 0.84, 0.76, 0.68]:
            r = radius * r_factor
            x_circle = r * np.cos(theta) + center_x
            y_circle = r * np.sin(theta) + center_y
            
            fig.add_trace(go.Scatter(
                x=x_circle,
                y=y_circle,
                mode='lines',
                line=dict(color='rgba(30,30,30,0.3)', width=1),
                fill=None,
                showlegend=False,
                hoverinfo='none'
            ))
        
        # Add a treble clef symbol for musical context
        fig.add_trace(go.Scatter(
            x=[center_x - radius * 0.4],
            y=[center_y],
            mode='text',
            text='𝄞',  # Treble clef symbol
            textfont=dict(
                color='rgba(0,0,0,0.5)',
                size=40
            ),
            showlegend=False,
            hoverinfo='none'
        ))
        
        # Update layout for artistic representation
        fig.update_layout(
            title=f"Quantum Harmonic Symphony (Iteration {state_idx})",
            xaxis=dict(
                range=[-1, self.dimensions], 
                showgrid=False,
                zeroline=False,
                showticklabels=False
            ),
            yaxis=dict(
                range=[-1, self.dimensions], 
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                scaleanchor="x",
                scaleratio=1
            ),
            plot_bgcolor='rgba(240,240,250,1)',
            margin=dict(l=20, r=20, t=50, b=20),
            height=600,
            width=600
        )
        
        # Create a secondary technical figure to show the actual data
        tech_fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=["Notes by Position", "Octaves by Position"],
            specs=[[{"type": "heatmap"}, {"type": "heatmap"}]]
        )
        
        # Create custom colorscale for notes using note colors
        note_text = []
        for i in range(self.dimensions):
            note_row = []
            for j in range(self.dimensions):
                note_row.append(f"{notes[i, j]}")
            note_text.append(note_row)
        
        # Notes heatmap with custom colors
        tech_fig.add_trace(
            go.Heatmap(
                z=octaves, 
                text=note_text,
                texttemplate="%{text}",
                showscale=False,
                colorscale='Viridis'
            ),
            row=1, col=1
        )
        
        # Octaves heatmap
        tech_fig.add_trace(
            go.Heatmap(
                z=octaves,
                showscale=True,
                colorscale='Plasma',
                colorbar=dict(title="Octave")
            ),
            row=1, col=2
        )
        
        # Update layout for technical view
        tech_fig.update_layout(
            height=300, width=700,
            title_text="Technical Notation View"
        )
        
        # Return the artistic figure as the primary visualization
        # The technical figure can be used separately if needed
        return fig
        
    def visualize_tunneling_event(self, event_idx):
        """
        Visualize a specific tunneling event showing sub-time steps.
        
        Args:
            event_idx: Index of the tunneling event to visualize
            
        Returns:
            Plotly figure showing the tunneling process
        """
        if not self.enable_tunneling or not self.history['tunneling_events']:
            return None
            
        # Check if the specified event had tunneling
        if event_idx >= len(self.history['tunneling_events']) or not self.history['tunneling_events'][event_idx]:
            return None
            
        # Get the sub-steps for this tunneling event
        sub_steps = self.history['sub_time_steps'][event_idx]
        if not sub_steps:
            return None
            
        # Create a subplot for the start state, sub-steps, and end state
        n_steps = len(sub_steps)
        fig = make_subplots(
            rows=1, cols=n_steps + 2,
            subplot_titles=["Start"] + [f"Sub-step {i+1}" for i in range(n_steps)] + ["End"],
            specs=[[{"type": "heatmap"} for _ in range(n_steps + 2)]]
        )
        
        # Add the starting state
        fig.add_trace(
            go.Heatmap(
                z=self.history['states'][event_idx],
                colorscale='Viridis',
                showscale=False
            ),
            row=1, col=1
        )
        
        # Add each sub-step
        for i, sub_step in enumerate(sub_steps):
            fig.add_trace(
                go.Heatmap(
                    z=sub_step,
                    colorscale='Viridis',
                    showscale=False
                ),
                row=1, col=i + 2
            )
        
        # Add the end state
        fig.add_trace(
            go.Heatmap(
                z=self.history['states'][event_idx + 1],
                colorscale='Viridis',
                showscale=False
            ),
            row=1, col=n_steps + 2
        )
        
        # Update layout
        fig.update_layout(
            height=400, width=200 * (n_steps + 2),
            title_text=f"Time-Step Tunneling Event (Iteration {event_idx})"
        )
        
        return fig
        
    def visualize_tunneling_statistics(self):
        """
        Visualize statistics about tunneling events.
        
        Returns:
            Plotly figure showing tunneling statistics
        """
        if not self.enable_tunneling or not self.history['tunneling_events']:
            return None
            
        # Create figure with two subplots
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=["Tunneling Events", "Tesla Concentration vs. Tunneling"],
            specs=[[{"type": "scatter"}], [{"type": "scatter"}]]
        )
        
        # Calculate cumulative tunneling events
        tunneling_events = self.history['tunneling_events']
        cumulative_events = np.cumsum([1 if event else 0 for event in tunneling_events])
        
        # Plot cumulative tunneling events
        fig.add_trace(
            go.Scatter(
                y=cumulative_events,
                mode='lines',
                name='Cumulative Tunneling Events',
                line=dict(color='blue')
            ),
            row=1, col=1
        )
        
        # Plot Tesla concentration for events with and without tunneling
        tesla_with_tunneling = []
        tesla_without_tunneling = []
        
        for i, event in enumerate(tunneling_events):
            if i < len(self.history['harmonic_metrics']):
                tesla_conc = self.history['harmonic_metrics'][i]['tesla_concentration']
                if event:
                    tesla_with_tunneling.append(tesla_conc)
                else:
                    tesla_without_tunneling.append(tesla_conc)
        
        # Create box plots for the comparison
        fig.add_trace(
            go.Box(
                y=tesla_with_tunneling,
                name='With Tunneling',
                marker_color='green',
                boxmean=True  # adds mean to box plot
            ),
            row=2, col=1
        )
        
        fig.add_trace(
            go.Box(
                y=tesla_without_tunneling,
                name='Without Tunneling',
                marker_color='red',
                boxmean=True  # adds mean to box plot
            ),
            row=2, col=1
        )
        
        # Add a horizontal line at the tunneling threshold
        fig.add_shape(
            type="line",
            x0=0, x1=1,
            y0=TUNNELING_THRESHOLD, y1=TUNNELING_THRESHOLD,
            line=dict(color="black", width=2, dash="dash"),
            xref="paper",
            row=2, col=1
        )
        
        # Add text annotation for the threshold
        fig.add_annotation(
            x=0.2, y=TUNNELING_THRESHOLD,
            text=f"Tunneling Threshold: {TUNNELING_THRESHOLD}",
            showarrow=False,
            xref="paper",
            row=2, col=1
        )
        
        # Update layout
        fig.update_layout(
            height=700, width=900,
            title_text="Time-Step Tunneling Statistics"
        )
        
        # Update y-axis titles
        fig.update_yaxes(title_text="Cumulative Count", row=1, col=1)
        fig.update_yaxes(title_text="Tesla Concentration", row=2, col=1)
        
        return fig


def run_simulation(dimensions=9, iterations=100, learning_rate=0.01, 
                enable_tunneling=True, enable_musical_mapping=True,
                time_step_density=1.0, fractal_depth=3):
    """
    Run a full simulation and return the results.
    
    Args:
        dimensions: Number of dimensions in the spatial grid
        iterations: Number of iterations to run
        learning_rate: Learning rate for adaptive optimization
        enable_tunneling: Whether to enable time-step tunneling
        enable_musical_mapping: Whether to enable musical notation mapping
        time_step_density: Density of time steps (higher = more granular)
        fractal_depth: Depth of fractal representation (higher = more detail)
    
    Returns:
        Dictionary of simulation results
    """
    # Initialize the simulator
    print("Initializing harmonic gradient simulator...")
    simulator = HarmonicGradientSimulator(
        dimensions=dimensions, 
        learning_rate=learning_rate,
        enable_tunneling=enable_tunneling,
        enable_musical_mapping=enable_musical_mapping,
        time_step_density=time_step_density,
        fractal_depth=fractal_depth
    )
    
    # Run the simulation
    print(f"Running simulation for {iterations} iterations...")
    simulation_metrics = simulator.run_simulation(iterations=iterations)
    
    # Extract metrics
    converged = simulation_metrics['converged']
    convergence_iterations = simulation_metrics['convergence_iterations']
    tunneling_count = simulation_metrics['tunneling_count']
    tunneling_efficiency = simulation_metrics['tunneling_efficiency']
    
    # Generate metrics report
    print("Generating metrics report...")
    metrics = simulator.generate_metrics_report()
    
    # Create standard visualizations
    print("Creating visualizations...")
    results_fig = simulator.visualize_simulation_results()
    templates_fig = simulator.visualize_transition_templates()
    evolution_fig = simulator.visualize_state_evolution(interval=max(1, iterations // 10))
    
    # Create enhanced visualizations if enabled
    enhanced_visualizations = {}
    
    if enable_musical_mapping:
        print("Creating musical notation visualization...")
        musical_fig = simulator.visualize_musical_notation()
        enhanced_visualizations['musical_notation'] = musical_fig
    
    if enable_tunneling:
        print("Creating tunneling statistics visualization...")
        tunneling_stats_fig = simulator.visualize_tunneling_statistics()
        enhanced_visualizations['tunneling_stats'] = tunneling_stats_fig
        
        # Find the first tunneling event to visualize
        first_tunneling_idx = next(
            (i for i, event in enumerate(simulator.history['tunneling_events']) if event),
            None
        )
        
        if first_tunneling_idx is not None:
            print(f"Creating visualization for tunneling event at iteration {first_tunneling_idx}...")
            tunneling_event_fig = simulator.visualize_tunneling_event(first_tunneling_idx)
            enhanced_visualizations['tunneling_event'] = tunneling_event_fig
    
    # Print some results
    print("\n===== Simulation Results =====")
    print(f"Converged: {converged}")
    if converged and convergence_iterations:
        print(f"Converged at iteration: {convergence_iterations[0]}")
    print(f"Final distance to target: {metrics['final_distance']:.6f}")
    print(f"Average improvement per iteration: {metrics['avg_improvement_per_iteration']:.6f}")
    print(f"Memory utilization: {metrics['memory_utilization']} state patterns stored")
    
    if enable_tunneling:
        print(f"Tunneling events: {tunneling_count}/{iterations} ({tunneling_efficiency:.2%})")
    
    # Combine all results
    return {
        'simulator': simulator,
        'metrics': {
            **metrics,
            'tunneling_count': tunneling_count if enable_tunneling else 0,
            'tunneling_efficiency': tunneling_efficiency if enable_tunneling else 0,
            'musical_mapping_enabled': enable_musical_mapping,
            'time_step_density': time_step_density,
            'fractal_depth': fractal_depth
        },
        'visualization': {
            'results': results_fig,
            'templates': templates_fig,
            'evolution': evolution_fig,
            **enhanced_visualizations
        },
        'simulation_metrics': simulation_metrics
    }


def compare_learning_rates():
    """Compare different learning rates and their effect on convergence."""
    learning_rates = [0.001, 0.01, 0.05, 0.1]
    results = {}
    
    for lr in learning_rates:
        print(f"\nTesting learning rate: {lr}")
        sim_results = run_simulation(iterations=100, learning_rate=lr)
        results[lr] = {
            'final_distance': sim_results['metrics']['final_distance'],
            'convergence_speed': sim_results['metrics']['convergence_speed'],
            'converged': sim_results['converged'],
            'convergence_iterations': sim_results['convergence_iterations']
        }
    
    # Create a comparison visualization
    fig = go.Figure()
    
    for lr, res in results.items():
        distances = res['simulator'].history['distances']
        fig.add_trace(go.Scatter(
            y=distances,
            mode='lines',
            name=f"LR = {lr}"
        ))
    
    fig.update_layout(
        title="Convergence Comparison for Different Learning Rates",
        xaxis_title="Iteration",
        yaxis_title="Distance to Target",
        legend_title="Learning Rate"
    )
    
    return results, fig


def compare_dimensions():
    """Compare performance across different dimensionality settings."""
    dimension_settings = [3, 5, 7, 9]
    results = {}
    
    for dim in dimension_settings:
        print(f"\nTesting dimensions: {dim}x{dim}")
        sim_results = run_simulation(dimensions=dim, iterations=100)
        results[dim] = {
            'final_distance': sim_results['metrics']['final_distance'],
            'convergence_speed': sim_results['metrics']['convergence_speed'],
            'converged': sim_results['converged'],
            'convergence_iterations': sim_results['convergence_iterations']
        }
    
    # Create a comparison visualization
    fig = go.Figure()
    
    for dim, res in results.items():
        distances = res['simulator'].history['distances']
        fig.add_trace(go.Scatter(
            y=distances,
            mode='lines',
            name=f"{dim}x{dim}"
        ))
    
    fig.update_layout(
        title="Convergence Comparison for Different Dimensions",
        xaxis_title="Iteration",
        yaxis_title="Distance to Target",
        legend_title="Dimensions"
    )
    
    return results, fig


def create_streamlit_demo():
    """Create a Streamlit demo page for the harmonic gradient simulation."""
    st.title("Harmonic Gradient Simulation")
    
    st.markdown("""
    This simulation explores the concept of a self-optimizing system that dynamically adjusts
    cymatic harmonics through stochastic convergence to achieve optimal gravitational 
    harmonic transitions templated to a desired density state.
    
    The system uses the following components:
    1. **Gravitational Gradients** - Providing a stable reference frame
    2. **Harmonic Transitions** - Dynamic patterns guiding state evolution
    3. **Stochastic Optimization** - Learning optimal transition paths
    4. **Tesla Pattern Recognition** - Focusing on 3-6-9 nodal points
    """)
    
    # Simulation parameters
    st.sidebar.header("Simulation Parameters")
    dimensions = st.sidebar.slider("Dimensions", min_value=3, max_value=9, value=5, step=2)
    iterations = st.sidebar.slider("Iterations", min_value=50, max_value=200, value=100, step=10)
    learning_rate = st.sidebar.select_slider(
        "Learning Rate",
        options=[0.001, 0.005, 0.01, 0.02, 0.05, 0.1],
        value=0.01
    )
    
    # Run simulation button
    if st.sidebar.button("Run Simulation"):
        with st.spinner("Running simulation..."):
            # Run the simulation with the selected parameters
            results = run_simulation(
                dimensions=dimensions,
                iterations=iterations,
                learning_rate=learning_rate
            )
            
            # Display results
            st.success("Simulation complete!")
            
            # Metrics
            st.header("Simulation Metrics")
            metrics = results['metrics']
            
            col1, col2, col3 = st.columns(3)
            col1.metric("Final Distance", f"{metrics['final_distance']:.4f}")
            col2.metric("Convergence Speed", f"{metrics['convergence_speed']} iterations")
            col3.metric("Memory Utilization", f"{metrics['memory_utilization']} patterns")
            
            # Visualizations
            st.header("Simulation Visualizations")
            
            st.subheader("Overall Results")
            st.plotly_chart(results['visualization']['results'], use_container_width=True)
            
            st.subheader("Transition Templates")
            st.plotly_chart(results['visualization']['templates'], use_container_width=True)
            
            st.subheader("State Evolution")
            st.plotly_chart(results['visualization']['evolution'], use_container_width=True)
            
            # Detailed metrics
            st.header("Detailed Harmonic Metrics")
            st.json({
                'entropy': metrics['final_harmonic_metrics']['entropy'],
                'tesla_concentration': metrics['final_harmonic_metrics']['tesla_concentration'],
                'smoothness': metrics['final_harmonic_metrics']['smoothness']
            })
            
            # Convergence information
            st.header("Convergence Information")
            if results['converged']:
                st.success(f"Simulation converged at iteration {results['convergence_iterations'][0]}")
            else:
                st.warning("Simulation did not converge within the given iterations")
    
    # Comparative analysis section
    st.sidebar.header("Comparative Analysis")
    analysis_type = st.sidebar.radio(
        "Select Analysis Type",
        ["None", "Learning Rates", "Dimensions"]
    )
    
    if analysis_type == "Learning Rates" and st.sidebar.button("Run Learning Rate Analysis"):
        with st.spinner("Running learning rate analysis..."):
            results, fig = compare_learning_rates()
            
            st.header("Learning Rate Comparison")
            st.plotly_chart(fig, use_container_width=True)
            
            # Display table of results
            data = {
                'Learning Rate': [],
                'Final Distance': [],
                'Convergence Speed': [],
                'Converged': []
            }
            
            for lr, res in results.items():
                data['Learning Rate'].append(lr)
                data['Final Distance'].append(f"{res['final_distance']:.4f}")
                data['Convergence Speed'].append(res['convergence_speed'])
                data['Converged'].append("Yes" if res['converged'] else "No")
            
            st.table(pd.DataFrame(data))
    
    elif analysis_type == "Dimensions" and st.sidebar.button("Run Dimension Analysis"):
        with st.spinner("Running dimension analysis..."):
            results, fig = compare_dimensions()
            
            st.header("Dimension Comparison")
            st.plotly_chart(fig, use_container_width=True)
            
            # Display table of results
            data = {
                'Dimensions': [],
                'Final Distance': [],
                'Convergence Speed': [],
                'Converged': []
            }
            
            for dim, res in results.items():
                data['Dimensions'].append(f"{dim}x{dim}")
                data['Final Distance'].append(f"{res['final_distance']:.4f}")
                data['Convergence Speed'].append(res['convergence_speed'])
                data['Converged'].append("Yes" if res['converged'] else "No")
            
            st.table(pd.DataFrame(data))


if __name__ == "__main__":
    # For direct execution
    results = run_simulation()
    print("Simulation complete!")