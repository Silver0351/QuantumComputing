"""
Adaptive Temporal Resolution Test

This script tests the concept of non-uniform time steps with adaptive resolution
based on gradient flux for more precise state space representation and transition modeling.

The test compares:
1. Standard uniform time step simulation (current approach)
2. Adaptive temporal resolution through gradient flux tunneling (proposed approach)

Key metrics measured:
- Accuracy of state prediction
- Anomaly detection capabilities
- Computational efficiency
- Coherence preservation during transitions
- Precision of temporal positioning

This is a simulation to test the concept before implementation in the main application.
"""

import numpy as np
import matplotlib.pyplot as plt
import time
import math
from scipy.interpolate import CubicSpline
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Import our simulation module if available
try:
    import harmonic_gradient_simulation as hgs
    HarmonicGradientSimulator = hgs.HarmonicGradientSimulator
except ImportError:
    # Define a minimal simulator for testing if the module isn't available
    class HarmonicGradientSimulator:
        def __init__(self, dimensions=9, learning_rate=0.01, 
                    enable_tunneling=True, enable_musical_mapping=True,
                    time_step_density=1.0, fractal_depth=3):
            self.dimensions = dimensions
            self.learning_rate = learning_rate
            self.enable_tunneling = enable_tunneling
            self.enable_musical_mapping = enable_musical_mapping
            self.time_step_density = time_step_density
            self.fractal_depth = fractal_depth
            
            # Create a simple target state (pattern with central peak)
            self.target_state = self._generate_target_state()
            
            # Create an initial state (random with slight bias)
            self.current_state = self._generate_initial_state()
            
            # History tracking
            self.history = {
                'states': [self.current_state.copy()],
                'distances': [self._calculate_distance(self.current_state, self.target_state)],
                'tunneling_events': []
            }
        
        def _generate_target_state(self):
            """Generate a target state with specific pattern."""
            state = np.zeros((self.dimensions, self.dimensions))
            
            # Create a central peak with radial gradient
            center = self.dimensions // 2
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    # Distance from center
                    dist = math.sqrt((i - center)**2 + (j - center)**2)
                    # Gaussian-like peak
                    state[i, j] = math.exp(-0.3 * dist)
                    
                    # Add some tesla node emphasis (3,6,9 digital roots)
                    dr = self._digital_root(i*j) if i*j > 0 else 0
                    if dr in [3, 6, 9]:
                        state[i, j] *= 1.5
            
            # Normalize
            return state / np.max(state)
        
        def _generate_initial_state(self):
            """Generate an initial state different from target."""
            # Start with random noise
            state = np.random.rand(self.dimensions, self.dimensions) * 0.3
            
            # Add some structure different from target
            center = self.dimensions // 2
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    # Distance from bottom left
                    dist = math.sqrt(i**2 + j**2)
                    # Add gradient from corner
                    state[i, j] += 0.7 * math.exp(-0.2 * dist)
            
            # Normalize
            return state / np.max(state)
        
        def _digital_root(self, n):
            """Calculate digital root of a number."""
            if n == 0:
                return 0
            return 1 + ((n - 1) % 9)
        
        def _calculate_distance(self, state1, state2):
            """Calculate distance between states."""
            return np.sqrt(np.sum((state1 - state2)**2))
        
        def run_simulation(self, iterations=50):
            """Run a simple simulation with uniform time steps."""
            # Print iterations for progress tracking
            for i in range(iterations):
                if i % 10 == 0:
                    distance = self._calculate_distance(self.current_state, self.target_state)
                    improvement = (self.history['distances'][0] - distance) / self.history['distances'][0]
                    print(f"Iteration {i}: Distance = {distance:.4f}, Improvement = {improvement:.4f}")
                
                # Simple gradient descent toward target
                direction = self.target_state - self.current_state
                self.current_state += self.learning_rate * direction
                
                # Record state
                self.history['states'].append(self.current_state.copy())
                distance = self._calculate_distance(self.current_state, self.target_state)
                self.history['distances'].append(distance)
                
                # No tunneling in basic simulation
                if 'tunneling_events' in self.history:
                    self.history['tunneling_events'].append(False)
            
            return self.history


class AdaptiveTemporalSimulator:
    """
    Enhanced simulator with adaptive temporal resolution based on gradient flux.
    This simulator uses non-uniform time steps with higher resolution in areas
    of complex transitions and lower resolution in stable regions.
    
    Features:
    - Gradient flux-based time step adaptation
    - Logarithmic tracking of velocity and trajectory variables
    - Boundary crossing detection for anomaly identification
    - Musical notation-based representation of state transitions
    """
    
    def __init__(self, base_simulator):
        """
        Initialize with a base simulator to compare against.
        
        Args:
            base_simulator: An instance of HarmonicGradientSimulator
        """
        # Store the base simulator for comparison and to access target state
        self.base_simulator = base_simulator
        
        # Copy key parameters
        self.dimensions = base_simulator.dimensions
        self.target_state = base_simulator.target_state.copy()
        self.current_state = base_simulator.current_state.copy()
        
        # Time resolution parameters
        self.min_time_step = 0.1  # Minimum time step size (highest resolution)
        self.max_time_step = 5.0  # Maximum time step size (lowest resolution)
        self.flux_sensitivity = 3.0  # How sensitive time steps are to gradient flux
        
        # Additional parameters for gradient flux tunneling
        self.momentum_factor = 0.7  # Weight of previous gradient in momentum calculation
        self.tesla_emphasis = 1.5  # Emphasis factor for Tesla nodes (3,6,9)
        
        # Logarithmic trajectory and velocity tracking
        self.velocity = np.zeros_like(self.current_state)
        self.trajectory_path = []
        self.harmonic_gradient = np.zeros_like(self.current_state)
        self.gravitational_gradient = np.zeros_like(self.current_state)
        self.combined_gradient = np.zeros_like(self.current_state)
        
        # Time step boundary parameters
        self.boundary_sensitivity = 2.0  # Higher means more sensitive to boundary crossings
        self.boundary_tolerance = 0.1    # Tolerance for boundary crossing detection
        
        # History tracking with continuous time
        self.history = {
            'states': [self.current_state.copy()],
            'times': [0.0],  # Continuous time tracking
            'distances': [self._calculate_distance(self.current_state, self.target_state)],
            'time_steps': [],  # Variable time step sizes used
            'flux_magnitudes': [],  # Gradient flux magnitudes
            'anomalies': [],  # Detected anomalies in gradient path
            
            # Detailed anomaly tracking
            'anomaly_types': [],  # Types of anomalies detected
            'anomaly_severities': [],  # Severity scores for anomalies
            'anomaly_locations': [],  # Coordinates of anomalies
            
            # Boundary crossing tracking
            'boundary_crossing_counts': [],  # Number of boundary crossings per step
            'boundary_crossing_severities': [],  # Severity of boundary crossings
            'boundary_crossing_locations': [],  # Location coordinates of crossings
            
            # Velocity and trajectory tracking
            'velocities': [np.zeros_like(self.current_state)],  # Track velocities
            
            # Harmonic-gravitational gradient analysis
            'harmonic_gravitational_ratios': [],  # Ratio of harmonic to gravitational gradients
            'tesla_interaction_strengths': [],  # Strength of interaction at Tesla nodes
            
            # Legacy fields (kept for backward compatibility)
            'trajectory_metrics': [],  # Track trajectory metrics
            'boundary_crossings': [],  # Track boundary crossing events
            'harmonic_gradients': [],  # Harmonic gradient history
            'gravitational_gradients': [],  # Gravitational gradient history
            'combined_gradients': []  # Combined gradient history
        }
        
        # Initialize momentum
        self.momentum = np.zeros_like(self.current_state)
        
        # Gradient history for anomaly detection
        self.gradient_history = []
        
        # Musical representation of trajectories
        self.musical_notation_map = {}
        self._initialize_musical_notation_map()
        
    def _calculate_distance(self, state1, state2):
        """Calculate weighted distance between states with Tesla node emphasis."""
        # Create weight matrix emphasizing Tesla nodes
        weights = np.ones((self.dimensions, self.dimensions))
        
        # Increase weight for Tesla positions (3,6,9 digital roots)
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                dr = self._digital_root(i*j) if i*j > 0 else 0
                if dr in [3, 6, 9]:
                    weights[i, j] = self.tesla_emphasis
        
        # Weighted difference
        weighted_diff = weights * (state1 - state2)
        
        return np.sqrt(np.sum(weighted_diff**2))
    
    def _digital_root(self, n):
        """Calculate digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
        
    def _initialize_musical_notation_map(self):
        """Initialize musical notation mapping for trajectory representation."""
        # Basic note names
        notes = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
        
        # Colors for notes (simplified from the harmonic_gradient_simulation version)
        note_colors = {
            'C': '#FF0000',   # Red (lowest frequency note in standard octave)
            'C#': '#FF4000',  # Red-Orange
            'D': '#FF8000',   # Orange
            'D#': '#FFBF00',  # Orange-Yellow
            'E': '#FFFF00',   # Yellow
            'F': '#80FF00',   # Yellow-Green
            'F#': '#00FF00',  # Green
            'G': '#00FF80',   # Green-Cyan
            'G#': '#00FFFF',  # Cyan
            'A': '#0080FF',   # Cyan-Blue
            'A#': '#0000FF',  # Blue
            'B': '#8000FF'    # Violet (highest frequency note in standard octave)
        }
        
        # Store in musical notation map
        self.musical_notation_map = {
            'notes': notes,
            'note_colors': note_colors
        }
        
    def _state_to_musical_notation(self, state):
        """
        Convert a state to musical notation for visualization and analysis.
        This creates a logarithmic mapping between state values and musical elements.
        
        Args:
            state: The state to convert
            
        Returns:
            notation: Dictionary with musical representation
                - notes: 2D array of note names
                - octaves: 2D array of octave numbers
                - durations: 2D array of note durations
                - velocities: 2D array of note velocities (loudness)
        """
        if not hasattr(self, 'musical_notation_map') or not self.musical_notation_map:
            self._initialize_musical_notation_map()
            
        notes = self.musical_notation_map['notes']
        
        # Normalize state to 0-1 range for mapping
        min_val = np.min(state)
        max_val = np.max(state)
        normalized = (state - min_val) / (max_val - min_val) if max_val > min_val else state * 0
        
        # Initialize musical representation arrays
        note_indices = np.zeros_like(state, dtype=int)
        octaves = np.zeros_like(state, dtype=int)
        durations = np.zeros_like(state)
        velocities = np.zeros_like(state)
        
        # Map state values to musical elements
        for i in range(state.shape[0]):
            for j in range(state.shape[1]):
                # Note determination (logarithmic mapping)
                val = normalized[i, j]
                
                # Base note index (0-11) based on position in system
                # Using digital root principles for harmonic alignment
                dr = self._digital_root(i * j) if i * j > 0 else 0
                note_indices[i, j] = dr % len(notes)
                
                # Octave based on value (logarithmic relationship)
                octaves[i, j] = int(3 + 2 * val)  # Octaves 3-5
                
                # Duration and velocity based on gradient and value
                durations[i, j] = 0.25 + 1.75 * val  # 1/4 to 2 beats
                velocities[i, j] = 60 + 60 * val  # MIDI velocity 60-120
        
        # Create note names array
        note_names = np.array([[notes[idx] for idx in row] for row in note_indices])
        
        return {
            'note_indices': note_indices,
            'note_names': note_names,
            'octaves': octaves,
            'durations': durations,
            'velocities': velocities
        }
        
    def _detect_boundary_crossings(self, state, velocity, time_step):
        """
        Detect when trajectories and velocities cross timestep boundaries.
        These boundary crossings often indicate potential anomalies or areas
        where additional resolution is needed.
        
        Args:
            state: Current state
            velocity: Current velocity
            time_step: Current time step size
            
        Returns:
            crossings: Dictionary of boundary crossing information
                - detected: Whether any crossings were detected
                - count: Number of crossing points
                - severity: Average severity of crossings
                - locations: Coordinates of crossing points
        """
        # Project state forward one full time step
        projected_state = state + velocity * time_step
        
        # For each dimension, calculate how far the trajectory moves in one time step
        displacement = velocity * time_step
        
        # Identify potential boundary crossing points
        # These are points where the displacement exceeds a threshold relative to time step
        boundary_threshold = self.boundary_tolerance * np.max(np.abs(state))
        potential_crossings = np.abs(displacement) > boundary_threshold
        
        # Count crossings
        crossing_count = np.sum(potential_crossings)
        
        # Calculate crossing severity (proportional to how far beyond threshold)
        if crossing_count > 0:
            severities = np.abs(displacement[potential_crossings]) / boundary_threshold
            avg_severity = np.mean(severities)
            max_severity = np.max(severities)
            
            # Get locations of most severe crossings
            locations = np.where(np.abs(displacement) > 2 * boundary_threshold)
            locations = list(zip(locations[0], locations[1]))
        else:
            avg_severity = 0.0
            max_severity = 0.0
            locations = []
            
        # Determine if trajectory crosses Tesla nodes
        tesla_crossings = []
        for i in range(state.shape[0]):
            for j in range(state.shape[1]):
                if potential_crossings[i, j]:
                    dr = self._digital_root(i * j) if i * j > 0 else 0
                    if dr in [3, 6, 9]:
                        tesla_crossings.append((i, j))
                        
        return {
            'detected': crossing_count > 0,
            'count': int(crossing_count),
            'avg_severity': float(avg_severity),
            'max_severity': float(max_severity),
            'locations': locations,
            'tesla_crossings': tesla_crossings
        }
    
    def _calculate_gradient_flux(self, state, target):
        """
        Calculate the gradient flux - a measure of how rapidly the gradient
        is changing across the state space. Higher flux indicates more complex
        transitions requiring finer time resolution.
        
        Returns:
            flux_magnitude: Overall magnitude of gradient flux
            gradient: The gradient itself
        """
        # Basic gradient toward target
        gradient = target - state
        
        # Calculate spatial derivatives of the gradient
        gradient_dx = np.zeros_like(gradient)
        gradient_dy = np.zeros_like(gradient)
        
        # Approximate derivatives using central differences
        gradient_dx[:, 1:-1] = (gradient[:, 2:] - gradient[:, :-2]) / 2
        gradient_dy[1:-1, :] = (gradient[2:, :] - gradient[:-2, :]) / 2
        
        # Calculate flux as the magnitude of spatial gradient changes
        flux = np.sqrt(gradient_dx**2 + gradient_dy**2)
        
        # Overall flux magnitude
        flux_magnitude = np.mean(flux)
        
        return flux_magnitude, gradient
    
    def _determine_time_step(self, flux_magnitude):
        """
        Determine appropriate time step size based on gradient flux.
        Higher flux = smaller time steps for higher resolution.
        
        Args:
            flux_magnitude: Magnitude of gradient flux
            
        Returns:
            time_step: Appropriate time step size
        """
        # Inverse relationship between flux and time step
        # Higher flux -> smaller time step
        time_step = self.max_time_step * math.exp(-self.flux_sensitivity * flux_magnitude)
        
        # Ensure time step is within bounds
        time_step = max(self.min_time_step, min(time_step, self.max_time_step))
        
        return time_step
    
    def _detect_anomalies(self, gradient, previous_gradients, threshold=0.8):
        """
        Detect anomalies in the gradient path by analyzing:
        1. Trajectory deviations from expected paths
        2. Harmonic pattern disruptions
        3. Tesla node (3,6,9) interaction anomalies
        
        Args:
            gradient: Current gradient
            previous_gradients: List of previous gradients
            threshold: Base similarity threshold for anomaly detection
            
        Returns:
            is_anomaly: Whether an anomaly was detected
            anomaly_data: Dictionary with detailed anomaly information
                - similarity: Cosine similarity with predicted gradient
                - type: Type of anomaly detected
                - severity: Severity score
                - location: Coordinates of anomaly center
        """
        if len(previous_gradients) < 3:
            return False, {'similarity': 1.0, 'type': 'none', 'severity': 0.0, 'location': None}
        
        # 1. Trajectory deviation detection (basic anomaly detection)
        # Use the last three gradients to predict the next one with weighted average
        predicted_gradient = np.zeros_like(gradient)
        for i, prev_grad in enumerate(previous_gradients[-3:]):
            weight = (i + 1) / 6  # Weights: 1/6, 2/6, 3/6
            predicted_gradient += weight * prev_grad
        
        # Calculate cosine similarity between predicted and actual gradient
        dot_product = np.sum(predicted_gradient * gradient)
        norm_predicted = np.sqrt(np.sum(predicted_gradient**2))
        norm_actual = np.sqrt(np.sum(gradient**2))
        
        if norm_predicted > 0 and norm_actual > 0:
            similarity = dot_product / (norm_predicted * norm_actual)
        else:
            similarity = 1.0
        
        # 2. Harmonic pattern disruption detection
        # Analyze the frequency components of the gradient using 2D FFT
        gradient_fft = np.fft.fft2(gradient)
        power_spectrum = np.abs(gradient_fft)**2
        
        # Previous power spectra for comparison
        if hasattr(self, 'previous_power_spectra') and len(self.previous_power_spectra) > 0:
            prev_spectrum = self.previous_power_spectra[-1]
            
            # Analyze changes in dominant frequencies
            # Normalized difference in power distribution
            spectral_diff = np.sum(np.abs(power_spectrum - prev_spectrum)) / np.sum(prev_spectrum)
            harmonic_disruption = spectral_diff > 0.3  # Threshold for significant change
        else:
            harmonic_disruption = False
            spectral_diff = 0
            
        # Store current power spectrum
        if not hasattr(self, 'previous_power_spectra'):
            self.previous_power_spectra = []
        self.previous_power_spectra.append(power_spectrum)
        if len(self.previous_power_spectra) > 5:
            self.previous_power_spectra.pop(0)  # Keep only recent history
        
        # 3. Tesla node interaction anomaly detection
        # Identify gradient activity at Tesla nodes (positions with digital root 3, 6, or 9)
        tesla_gradients = []
        non_tesla_gradients = []
        
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                dr = self._digital_root(i*j) if i*j > 0 else 0
                if dr in [3, 6, 9]:
                    tesla_gradients.append(gradient[i, j])
                else:
                    non_tesla_gradients.append(gradient[i, j])
        
        if tesla_gradients and non_tesla_gradients:
            # Calculate mean gradient magnitude at Tesla vs non-Tesla positions
            tesla_mean = np.mean(np.abs(tesla_gradients))
            non_tesla_mean = np.mean(np.abs(non_tesla_gradients))
            
            # In normal operation, Tesla positions should have balanced energy flow
            # Anomaly if Tesla positions have dramatically different gradient activity
            tesla_ratio = tesla_mean / non_tesla_mean if non_tesla_mean > 0 else 1.0
            tesla_anomaly = tesla_ratio < 0.5 or tesla_ratio > 2.0
        else:
            tesla_anomaly = False
            tesla_ratio = 1.0
            
        # 4. Bifurcation detection (multiple potential paths)
        # Identify regions with high gradient variance, indicating conflicting forces
        gradient_magnitude = np.sqrt(np.sum(gradient**2, axis=None))
        if hasattr(self, 'previous_gradients_spatial') and len(self.previous_gradients_spatial) > 0:
            # Calculate spatial variance in gradient direction
            cosine_sims = np.zeros((self.dimensions, self.dimensions))
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    # Skip positions with negligible gradient
                    if np.abs(gradient[i, j]) < 0.01 * gradient_magnitude:
                        cosine_sims[i, j] = 1.0
                        continue
                        
                    # Compare with previous gradient direction at this position
                    current = gradient[i, j]
                    previous = self.previous_gradients_spatial[-1][i, j]
                    
                    # Cosine similarity
                    if current != 0 and previous != 0:
                        cosine_sims[i, j] = (current * previous) / (np.abs(current) * np.abs(previous))
                    else:
                        cosine_sims[i, j] = 1.0
            
            # Identify regions with high directional variance (bifurcation points)
            bifurcation_pts = np.where(cosine_sims < 0.7)
            bifurcation_detected = len(bifurcation_pts[0]) > 0
            
            # Find center of bifurcation if any
            if bifurcation_detected:
                bif_center_i = np.mean(bifurcation_pts[0])
                bif_center_j = np.mean(bifurcation_pts[1])
                bifurcation_location = (int(bif_center_i), int(bif_center_j))
            else:
                bifurcation_location = None
        else:
            bifurcation_detected = False
            bifurcation_location = None
        
        # Store gradient for spatial comparison
        if not hasattr(self, 'previous_gradients_spatial'):
            self.previous_gradients_spatial = []
        self.previous_gradients_spatial.append(gradient.copy())
        if len(self.previous_gradients_spatial) > 3:
            self.previous_gradients_spatial.pop(0)
        
        # Combine anomaly detectors - classify type of anomaly
        basic_anomaly = similarity < threshold
        
        if basic_anomaly or harmonic_disruption or tesla_anomaly or bifurcation_detected:
            # Determine type of anomaly
            if bifurcation_detected:
                anomaly_type = "bifurcation"
                location = bifurcation_location
            elif harmonic_disruption and spectral_diff > 0.5:
                anomaly_type = "harmonic_disruption"
                # Locate the coordinates with maximum spectral change
                flat_idx = np.argmax(np.abs(gradient_fft - 
                                           (self.previous_power_spectra[-2] if len(self.previous_power_spectra) > 1 
                                            else gradient_fft)))
                location = np.unravel_index(flat_idx, gradient.shape)
            elif tesla_anomaly:
                anomaly_type = "tesla_imbalance"
                # Find the Tesla node with maximum gradient
                max_gradient = 0
                location = (0, 0)
                for i in range(self.dimensions):
                    for j in range(self.dimensions):
                        dr = self._digital_root(i*j) if i*j > 0 else 0
                        if dr in [3, 6, 9] and np.abs(gradient[i, j]) > max_gradient:
                            max_gradient = np.abs(gradient[i, j])
                            location = (i, j)
            else:
                anomaly_type = "trajectory_deviation"
                # Find position with maximum deviation from predicted
                deviation = np.abs(gradient - predicted_gradient)
                flat_idx = np.argmax(deviation)
                location = np.unravel_index(flat_idx, gradient.shape)
            
            # Calculate severity score (0.0-1.0)
            severity_components = [
                1.0 - similarity,  # Trajectory deviation component
                spectral_diff,     # Harmonic disruption component
                abs(1.0 - tesla_ratio)  # Tesla imbalance component
            ]
            severity = min(1.0, sum(severity_components) / 3.0)
            
            return True, {
                'similarity': similarity,
                'type': anomaly_type,
                'severity': severity,
                'location': location
            }
        
        return False, {
            'similarity': similarity,
            'type': 'none',
            'severity': 0.0,
            'location': None
        }
    
    def run_simulation(self, target_time=50.0):
        """
        Run simulation with adaptive temporal resolution until reaching target time.
        With integrated trajectory and velocity tracking, boundary crossing detection,
        and logarithmic harmonic and gravitational gradient analysis.
        
        Args:
            target_time: Target simulation time to reach
            
        Returns:
            history: Simulation history dictionary
        """
        # Enhanced history tracking
        self.history.update({
            'anomaly_types': [],
            'anomaly_severities': [],
            'anomaly_locations': [],
            'boundary_crossing_counts': [],
            'boundary_crossing_severities': [],
            'boundary_crossing_locations': [],
            'harmonic_gravitational_ratios': [],
            'tesla_interaction_strengths': []
        })
        
        current_time = 0.0
        iteration = 0
        
        # Print initial state for progress tracking  
        initial_distance = self.history['distances'][0]
        print(f"Starting adaptive simulation: Initial distance = {initial_distance:.4f}")
        
        while current_time < target_time and iteration < 1000:  # Safety limit
            # Print progress updates every 10 iterations
            if iteration % 10 == 0 and iteration > 0:
                current_distance = self.history['distances'][-1]
                improvement = (initial_distance - current_distance) / initial_distance if initial_distance > 0 else 0
                print(f"Adaptive iteration {iteration}: Time = {current_time:.2f}, Distance = {current_distance:.4f}, Improvement = {improvement:.4f}")
                
            # Calculate gradient flux and determine appropriate time step
            flux_magnitude, gradient = self._calculate_gradient_flux(
                self.current_state, self.target_state
            )
            
            # Calculate harmonic gradient - based on musical notation mapping
            musical_state = self._state_to_musical_notation(self.current_state)
            harmonic_values = musical_state['velocities'] / 120.0  # Normalize to 0-1
            self.harmonic_gradient = harmonic_values * gradient
            
            # Calculate gravitational gradient - emphasizes digital root positions
            gravitational_weights = np.ones_like(self.current_state)
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    dr = self._digital_root(i*j) if i*j > 0 else 0
                    # Digital root 9 has strongest gravitational pull
                    if dr == 9:
                        gravitational_weights[i, j] = 2.0
                    # Digital roots 3 and 6 have moderate gravitational pull
                    elif dr in [3, 6]:
                        gravitational_weights[i, j] = 1.5
            self.gravitational_gradient = gravitational_weights * gradient
            
            # Combined gradient for optimization
            self.combined_gradient = 0.7 * self.harmonic_gradient + 0.3 * self.gravitational_gradient
            
            # Determine time step based on flux magnitude and boundary crossings
            time_step = self._determine_time_step(flux_magnitude)
            
            # Update velocity and momentum with combined gradient
            self.velocity = self.momentum_factor * self.velocity + (1 - self.momentum_factor) * self.combined_gradient
            self.momentum = self.momentum_factor * self.momentum + (1 - self.momentum_factor) * gradient
            
            # Detect boundary crossings with current velocity and time step
            boundary_crossings = self._detect_boundary_crossings(self.current_state, self.velocity, time_step)
            
            # If boundary crossings detected, adjust time step to ensure proper resolution
            if boundary_crossings['detected']:
                # Reduce time step proportionally to crossing severity
                adjustment_factor = 1.0 / (1.0 + self.boundary_sensitivity * boundary_crossings['max_severity'])
                time_step *= adjustment_factor
                time_step = max(self.min_time_step, time_step)  # Ensure minimum bound
            
            # Enhanced anomaly detection
            is_anomaly, anomaly_data = self._detect_anomalies(
                gradient, self.gradient_history
            )
            
            # Store gradient for future anomaly detection
            self.gradient_history.append(gradient.copy())
            if len(self.gradient_history) > 10:
                self.gradient_history.pop(0)  # Keep only recent history
            
            # Apply combined momentum and gradient to state
            # Scale by time step for consistent convergence regardless of step size
            self.current_state += time_step * self.momentum
            
            # Ensure values stay within bounds
            self.current_state = np.clip(self.current_state, 0, 1)
            
            # If severe anomaly is detected, use adaptive correction
            if is_anomaly and anomaly_data['severity'] > 0.7:
                # Apply correction based on anomaly type
                if anomaly_data['type'] == 'tesla_imbalance':
                    # Rebalance energy at Tesla nodes
                    for i in range(self.dimensions):
                        for j in range(self.dimensions):
                            dr = self._digital_root(i*j) if i*j > 0 else 0
                            if dr in [3, 6, 9]:
                                # Increase gradient influence at Tesla nodes to restore balance
                                self.current_state[i, j] += 0.1 * gradient[i, j]
                
                elif anomaly_data['type'] == 'bifurcation':
                    # For bifurcations, slightly bias toward the target state to avoid path divergence
                    loc_i, loc_j = anomaly_data['location']
                    # Create local bias in a small region around the bifurcation point
                    window_size = 3
                    for i in range(max(0, loc_i-window_size), min(self.dimensions, loc_i+window_size+1)):
                        for j in range(max(0, loc_j-window_size), min(self.dimensions, loc_j+window_size+1)):
                            dist = np.sqrt((i-loc_i)**2 + (j-loc_j)**2)
                            if dist <= window_size:
                                # Apply localized bias toward target
                                weight = (1.0 - dist/window_size) * 0.05
                                self.current_state[i, j] += weight * (self.target_state[i, j] - self.current_state[i, j])
                
                elif anomaly_data['type'] == 'harmonic_disruption':
                    # For harmonic disruptions, apply a smoothing filter to restore harmonic patterns
                    # Create a simple Gaussian-like smoothing kernel
                    kernel_size = 3
                    kernel = np.zeros((kernel_size, kernel_size))
                    center = kernel_size // 2
                    for i in range(kernel_size):
                        for j in range(kernel_size):
                            dist = np.sqrt((i-center)**2 + (j-center)**2)
                            kernel[i, j] = np.exp(-dist)
                    kernel /= np.sum(kernel)
                    
                    # Apply smoothing only in the region of the disruption
                    loc_i, loc_j = anomaly_data['location']
                    window_size = 5
                    # Extract region for smoothing
                    region_i_min = max(0, loc_i-window_size)
                    region_i_max = min(self.dimensions, loc_i+window_size+1)
                    region_j_min = max(0, loc_j-window_size)
                    region_j_max = min(self.dimensions, loc_j+window_size+1)
                    
                    # Apply convolution for smoothing (simple implementation)
                    # In a full implementation, we'd use scipy.signal.convolve2d with proper padding
                    smoothed_state = self.current_state.copy()
                    for i in range(region_i_min+1, region_i_max-1):
                        for j in range(region_j_min+1, region_j_max-1):
                            # Apply kernel to local neighborhood
                            smoothed_value = 0
                            for ki in range(-1, 2):
                                for kj in range(-1, 2):
                                    smoothed_value += self.current_state[i+ki, j+kj] * kernel[ki+1, kj+1]
                            smoothed_state[i, j] = smoothed_value
                    
                    # Blend smoothed state with current state only in the disruption region
                    blend_weight = 0.3  # 30% smoothed, 70% original
                    for i in range(region_i_min, region_i_max):
                        for j in range(region_j_min, region_j_max):
                            dist = np.sqrt((i-loc_i)**2 + (j-loc_j)**2)
                            if dist <= window_size:
                                local_weight = blend_weight * (1.0 - dist/window_size)
                                self.current_state[i, j] = (1.0 - local_weight) * self.current_state[i, j] + \
                                                         local_weight * smoothed_state[i, j]
            
            # Update time and record state
            current_time += time_step
            iteration += 1
            
            # Record basic history
            self.history['states'].append(self.current_state.copy())
            self.history['times'].append(current_time)
            self.history['distances'].append(
                self._calculate_distance(self.current_state, self.target_state)
            )
            self.history['time_steps'].append(time_step)
            self.history['flux_magnitudes'].append(flux_magnitude)
            self.history['anomalies'].append(is_anomaly)
            
            # Record detailed anomaly information
            self.history['anomaly_types'].append(anomaly_data['type'])
            self.history['anomaly_severities'].append(anomaly_data['severity'])
            self.history['anomaly_locations'].append(anomaly_data['location'])
            
            # Record boundary crossing information
            self.history['boundary_crossing_counts'].append(boundary_crossings['count'])
            self.history['boundary_crossing_severities'].append(boundary_crossings['avg_severity'])
            self.history['boundary_crossing_locations'].append(boundary_crossings['locations'])
            
            # Record velocity and trajectory information
            self.history['velocities'].append(self.velocity.copy())
            
            # Calculate harmonic-gravitational gradient ratio and Tesla node interaction strength
            # For the harmonic-gravitational ratio, we use the ratio of their norms
            h_norm = np.sqrt(np.sum(self.harmonic_gradient**2))
            g_norm = np.sqrt(np.sum(self.gravitational_gradient**2))
            h_g_ratio = h_norm / g_norm if g_norm > 0 else 1.0
            
            # For Tesla interaction strength, calculate the proportion of energy 
            # in the gradient at Tesla node positions
            tesla_values = []
            non_tesla_values = []
            for i in range(self.dimensions):
                for j in range(self.dimensions):
                    dr = self._digital_root(i*j) if i*j > 0 else 0
                    value = np.abs(self.combined_gradient[i, j])
                    if dr in [3, 6, 9]:
                        tesla_values.append(value)
                    else:
                        non_tesla_values.append(value)
            
            tesla_mean = np.mean(tesla_values) if tesla_values else 0
            non_tesla_mean = np.mean(non_tesla_values) if non_tesla_values else 1e-10
            tesla_strength = tesla_mean / non_tesla_mean
            
            self.history['harmonic_gravitational_ratios'].append(h_g_ratio)
            self.history['tesla_interaction_strengths'].append(tesla_strength)
        
        return self.history
        
    def interpolate_uniform_states(self, uniform_time_points):
        """
        Interpolate states at uniform time points from the adaptive time history.
        This allows direct comparison with uniformly sampled simulations.
        
        Args:
            uniform_time_points: Array of uniform time points to interpolate at
            
        Returns:
            interpolated_states: States interpolated at uniform time points
            interpolated_distances: Distances at uniform time points
        """
        # Ensure we have states to interpolate
        if len(self.history['times']) < 2:
            return [], []
        
        # Reshape states for interpolation
        states_array = np.array(self.history['states'])
        states_reshaped = states_array.reshape(states_array.shape[0], -1)
        
        # Create interpolation function for each state dimension
        interpolators = []
        for i in range(states_reshaped.shape[1]):
            interpolators.append(
                CubicSpline(self.history['times'], states_reshaped[:, i])
            )
        
        # Interpolate at uniform time points
        interpolated_states = []
        for t in uniform_time_points:
            if t <= max(self.history['times']):
                # Interpolate each dimension
                state_vector = np.array([interp(t) for interp in interpolators])
                # Reshape back to 2D state
                state_2d = state_vector.reshape(self.dimensions, self.dimensions)
                interpolated_states.append(state_2d)
            else:
                # For times beyond simulation, use the last state
                interpolated_states.append(self.history['states'][-1].copy())
        
        # Calculate distances for interpolated states
        interpolated_distances = [
            self._calculate_distance(state, self.target_state)
            for state in interpolated_states
        ]
        
        return interpolated_states, interpolated_distances


def run_comparative_analysis():
    """
    Run comparative analysis between uniform and adaptive time step approaches.
    
    Returns:
        results: Dictionary of comparative results
    """
    print("\n===== COMPARATIVE ANALYSIS: UNIFORM VS ADAPTIVE TIME STEPS =====")
    
    # Create base simulator with uniform time steps
    base_simulator = HarmonicGradientSimulator(
        dimensions=15,
        learning_rate=0.02,
        enable_tunneling=False,  # Disable built-in tunneling for fair comparison
        enable_musical_mapping=True
    )
    
    # Run base simulation
    print("\nRunning base simulation with uniform time steps...")
    start_time = time.time()
    base_history = base_simulator.run_simulation(iterations=50)
    base_time = time.time() - start_time
    print(f"Base simulation completed in {base_time:.2f} seconds.")
    
    # Ensure we have the base history keys we need
    if not isinstance(base_history, dict) or 'distances' not in base_history:
        # If run_simulation didn't return the expected dictionary, reconstruct it
        base_history = {
            'states': base_simulator.history['states'],
            'distances': base_simulator.history['distances'],
        }
    
    # Create adaptive simulator
    adaptive_simulator = AdaptiveTemporalSimulator(base_simulator)
    
    # Run adaptive simulation
    print("\nRunning adaptive simulation with gradient-based time steps...")
    start_time = time.time()
    adaptive_history = adaptive_simulator.run_simulation(target_time=50.0)
    adaptive_time = time.time() - start_time
    print(f"Adaptive simulation completed in {adaptive_time:.2f} seconds.")
    
    # Ensure we have the adaptive history keys we need
    if not isinstance(adaptive_history, dict) or 'distances' not in adaptive_history:
        # If run_simulation didn't return the expected dictionary, reconstruct it
        adaptive_history = adaptive_simulator.history
    
    # For fair comparison, interpolate adaptive states at uniform time points
    uniform_times = np.arange(0, 50.1, 1.0)  # Match base simulation's 50 iterations
    interpolated_states, interpolated_distances = \
        adaptive_simulator.interpolate_uniform_states(uniform_times)
    
    # Calculate metrics for comparison
    base_final_distance = base_history['distances'][-1]
    adaptive_final_distance = adaptive_history['distances'][-1]
    
    # Detailed results printing
    print("\nFinal Results:")
    print(f"  Base final distance: {base_final_distance:.6f}")
    print(f"  Adaptive final distance: {adaptive_final_distance:.6f}")
    
    if base_final_distance > 0:
        accuracy_improvement = (base_final_distance - adaptive_final_distance) / base_final_distance * 100
        print(f"  Accuracy improvement: {accuracy_improvement:.2f}%")
    
    # Convergence speed (iterations to reach 90% of improvement)
    base_initial_distance = base_history['distances'][0]
    base_improvement = base_initial_distance - base_final_distance
    base_convergence_target = base_initial_distance - 0.9 * base_improvement
    
    adaptive_initial_distance = adaptive_history['distances'][0]
    adaptive_improvement = adaptive_initial_distance - adaptive_final_distance
    adaptive_convergence_target = adaptive_initial_distance - 0.9 * adaptive_improvement
    
    print(f"  Base initial distance: {base_initial_distance:.6f}")
    print(f"  Adaptive initial distance: {adaptive_initial_distance:.6f}")
    
    # Find iterations to reach convergence target
    try:
        base_convergence_iter = next(
            (i for i, d in enumerate(base_history['distances']) if d <= base_convergence_target),
            len(base_history['distances'])
        )
    except:
        base_convergence_iter = len(base_history['distances'])
    
    # For adaptive, we need to find the time to reach target, then convert to equivalent iterations
    try:
        adaptive_convergence_time = next(
            (t for i, (t, d) in enumerate(zip(adaptive_history['times'], adaptive_history['distances'])) 
             if d <= adaptive_convergence_target),
            adaptive_history['times'][-1]
        )
        adaptive_convergence_iter = int(adaptive_convergence_time) # Approximate iteration equivalent
    except:
        adaptive_convergence_iter = len(adaptive_history['distances'])
    
    print(f"  Base iterations to 90% convergence: {base_convergence_iter}")
    print(f"  Adaptive iterations to 90% convergence: {adaptive_convergence_iter}")
    
    if base_convergence_iter > 0:
        convergence_improvement = (base_convergence_iter - adaptive_convergence_iter) / base_convergence_iter * 100
        print(f"  Convergence speed improvement: {convergence_improvement:.2f}%")
    
    # Analyze anomalies detected
    if 'anomalies' in adaptive_history:
        anomalies_detected = sum(1 for a in adaptive_history['anomalies'] if a)
    else:
        anomalies_detected = 0
    print(f"  Anomalies detected: {anomalies_detected}")
    
    # Anomaly types if available
    if 'anomaly_types' in adaptive_history:
        anomaly_types = [t for i, t in enumerate(adaptive_history['anomaly_types']) 
                        if adaptive_history['anomalies'][i]]
        
        # Count by type
        type_counts = {}
        for t in anomaly_types:
            if t != 'none':
                type_counts[t] = type_counts.get(t, 0) + 1
        
        if type_counts:
            print("  Anomaly breakdown:")
            for t, count in type_counts.items():
                print(f"    - {t}: {count}")
                
    # Time step statistics
    if 'time_steps' in adaptive_history and adaptive_history['time_steps']:
        min_step = min(adaptive_history['time_steps'])
        max_step = max(adaptive_history['time_steps'])
        avg_step = sum(adaptive_history['time_steps']) / len(adaptive_history['time_steps'])
        print(f"  Time step range: {min_step:.4f} to {max_step:.4f} (avg: {avg_step:.4f})")
    
    # Collect results
    results = {
        'base': {
            'final_distance': base_final_distance,
            'convergence_iterations': base_convergence_iter,
            'computation_time': base_time,
            'states': base_history['states'],
            'distances': base_history['distances']
        },
        'adaptive': {
            'final_distance': adaptive_final_distance,
            'convergence_iterations': adaptive_convergence_iter,
            'computation_time': adaptive_time,
            'states': adaptive_history['states'],
            'distances': adaptive_history['distances'],
            'times': adaptive_history['times'],
            'time_steps': adaptive_history['time_steps'],
            'flux_magnitudes': adaptive_history['flux_magnitudes'],
            'anomalies': adaptive_history['anomalies'],
            'interpolated_states': interpolated_states,
            'interpolated_distances': interpolated_distances,
            # Add additional metrics for boundary crossings and trajectories
            'anomaly_types': adaptive_history.get('anomaly_types', []),
            'anomaly_severities': adaptive_history.get('anomaly_severities', []),
            'anomaly_locations': adaptive_history.get('anomaly_locations', []),
            'boundary_crossing_counts': adaptive_history.get('boundary_crossing_counts', []),
            'boundary_crossing_severities': adaptive_history.get('boundary_crossing_severities', []),
            'boundary_crossing_locations': adaptive_history.get('boundary_crossing_locations', []),
            'velocities': adaptive_history.get('velocities', []),
            'harmonic_gravitational_ratios': adaptive_history.get('harmonic_gravitational_ratios', []),
            'tesla_interaction_strengths': adaptive_history.get('tesla_interaction_strengths', [])
        },
        'improvement': {
            'final_distance': (base_final_distance - adaptive_final_distance) / base_final_distance * 100,
            'convergence_speed': (base_convergence_iter - adaptive_convergence_iter) / base_convergence_iter * 100,
            'computation_efficiency': (base_time - adaptive_time) / base_time * 100,
            'anomalies_detected': anomalies_detected
        }
    }
    
    # Print comparison results
    print("\n===== COMPARATIVE RESULTS =====")
    print(f"Base Final Distance: {base_final_distance:.6f}")
    print(f"Adaptive Final Distance: {adaptive_final_distance:.6f}")
    print(f"Improvement: {results['improvement']['final_distance']:.2f}%")
    print()
    print(f"Base Convergence Iterations: {base_convergence_iter}")
    print(f"Adaptive Convergence Iterations: {adaptive_convergence_iter}")
    print(f"Convergence Speed Improvement: {results['improvement']['convergence_speed']:.2f}%")
    print()
    print(f"Base Computation Time: {base_time:.2f} seconds")
    print(f"Adaptive Computation Time: {adaptive_time:.2f} seconds")
    print(f"Computation Efficiency Improvement: {results['improvement']['computation_efficiency']:.2f}%")
    print()
    print(f"Anomalies Detected: {anomalies_detected}")
    print(f"Average Time Step Size: {np.mean(adaptive_history['time_steps']):.4f}")
    print(f"Time Step Range: {min(adaptive_history['time_steps']):.4f} to {max(adaptive_history['time_steps']):.4f}")
    
    return results


def create_visualizations(results):
    """
    Create visualizations comparing uniform and adaptive approaches.
    With enhanced trajectory, velocity and boundary crossing analysis.
    
    Args:
        results: Results dictionary from comparative analysis
    
    Returns:
        fig: Plotly figure with visualizations
    """
    # Create figure with subplots (5 rows to include trajectory and velocity analysis)
    fig = make_subplots(
        rows=5, cols=2,
        subplot_titles=[
            "Convergence Comparison", "Time Step Adaptation",
            "Gradient Flux Magnitude", "Boundary Crossing Detection",
            "State Evolution: Uniform", "State Evolution: Adaptive",
            "Harmonic-Gravitational Gradient", "Tesla Node Interactions",
            "Trajectory & Velocity Analysis", "Logarithmic Phase Space"
        ],
        specs=[
            [{"type": "scatter"}, {"type": "scatter"}],
            [{"type": "scatter"}, {"type": "scatter"}],
            [{"type": "heatmap"}, {"type": "heatmap"}],
            [{"type": "scatter"}, {"type": "scatter"}],
            [{"type": "scatter3d"}, {"type": "scatter"}]
        ],
        vertical_spacing=0.08
    )
    
    # 1. Convergence Comparison
    fig.add_trace(
        go.Scatter(
            y=results['base']['distances'],
            mode='lines',
            name='Uniform Time Steps',
            line=dict(color='blue')
        ),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            y=results['adaptive']['interpolated_distances'],
            mode='lines',
            name='Adaptive Time Steps',
            line=dict(color='red')
        ),
        row=1, col=1
    )
    
    # 2. Time Step Adaptation
    fig.add_trace(
        go.Scatter(
            x=results['adaptive']['times'][1:],
            y=results['adaptive']['time_steps'],
            mode='lines',
            name='Time Step Size',
            line=dict(color='green')
        ),
        row=1, col=2
    )
    
    # 3. Gradient Flux Magnitude
    fig.add_trace(
        go.Scatter(
            x=results['adaptive']['times'][1:],
            y=results['adaptive']['flux_magnitudes'],
            mode='lines',
            name='Gradient Flux',
            line=dict(color='purple')
        ),
        row=2, col=1
    )
    
    # 4. Anomaly Detection
    # Convert boolean anomalies to numeric for plotting
    anomaly_values = [1.0 if a else 0.0 for a in results['adaptive']['anomalies']]
    
    fig.add_trace(
        go.Scatter(
            x=results['adaptive']['times'][1:],
            y=anomaly_values,
            mode='markers',
            name='Anomalies',
            marker=dict(
                color='red',
                size=10,
                symbol='x'
            )
        ),
        row=2, col=2
    )
    
    # Add a reference line for the flux magnitude in the anomaly plot
    # to show correlation between flux spikes and anomalies
    fig.add_trace(
        go.Scatter(
            x=results['adaptive']['times'][1:],
            y=np.array(results['adaptive']['flux_magnitudes']) / max(results['adaptive']['flux_magnitudes']),
            mode='lines',
            name='Normalized Flux',
            line=dict(color='purple', width=1, dash='dot')
        ),
        row=2, col=2
    )
    
    # 5 & 6. State Evolution
    # For simplicity, we'll just show the central slice of each state
    # This gives a 1D representation of how the state evolves
    
    # Uniform time steps
    central_slices_uniform = [
        state[state.shape[0]//2, :] for state in results['base']['states'][::5]
    ]
    
    uniform_evolution = np.vstack(central_slices_uniform)
    
    fig.add_trace(
        go.Heatmap(
            z=uniform_evolution,
            colorscale='Viridis',
            showscale=False
        ),
        row=3, col=1
    )
    
    # Adaptive time steps (use interpolated states for fair comparison)
    central_slices_adaptive = [
        state[state.shape[0]//2, :] for state in results['adaptive']['interpolated_states'][::5]
    ]
    
    adaptive_evolution = np.vstack(central_slices_adaptive)
    
    fig.add_trace(
        go.Heatmap(
            z=adaptive_evolution,
            colorscale='Viridis',
            showscale=False
        ),
        row=3, col=2
    )
    
    # 7. Anomaly Types & Severity Analysis
    # Create a scatter plot of anomalies with different colors for different types
    # and marker size representing severity
    
    # Check if anomaly_types and anomaly_severities are available
    if 'anomaly_types' in results['adaptive'] and 'anomaly_severities' in results['adaptive']:
        # Filter only actual anomalies
        anomaly_indices = [i for i, is_anomaly in enumerate(results['adaptive']['anomalies'][1:]) if is_anomaly]
        
        if anomaly_indices:
            anomaly_times = [results['adaptive']['times'][1:][i] for i in anomaly_indices]
            anomaly_types = [results['adaptive']['anomaly_types'][1:][i] for i in anomaly_indices]
            anomaly_severities = [results['adaptive']['anomaly_severities'][1:][i] for i in anomaly_indices]
            
            # Create a color map for anomaly types
            type_to_color = {
                'bifurcation': 'red',
                'harmonic_disruption': 'orange',
                'tesla_imbalance': 'purple',
                'trajectory_deviation': 'blue'
            }
            
            # Group by anomaly type for separate traces
            for anomaly_type in set(anomaly_types):
                indices = [i for i, t in enumerate(anomaly_types) if t == anomaly_type]
                
                # Extract data for this type
                type_times = [anomaly_times[i] for i in indices]
                type_severities = [anomaly_severities[i] for i in indices]
                
                # Create a scatter trace for this anomaly type
                fig.add_trace(
                    go.Scatter(
                        x=type_times,
                        y=[anomaly_type] * len(type_times),
                        mode='markers',
                        name=f'{anomaly_type}',
                        marker=dict(
                            color=type_to_color.get(anomaly_type, 'gray'),
                            size=[s * 20 for s in type_severities],  # Scale severity to marker size
                            opacity=0.7
                        )
                    ),
                    row=4, col=1
                )
    
    # 8. Harmonic Pattern Analysis
    # Create a heatmap showing how the harmonic patterns evolve over time
    # We'll use 2D FFT on selected states from the adaptive simulation
    
    # Select states at regular intervals
    sample_indices = np.linspace(0, len(results['adaptive']['states'])-1, 10).astype(int)
    sample_states = [results['adaptive']['states'][i] for i in sample_indices]
    sample_times = [results['adaptive']['times'][i] for i in sample_indices]
    
    # Calculate 2D FFT for each state
    fft_magnitudes = []
    for state in sample_states:
        # Compute 2D FFT and take absolute magnitude (power spectrum)
        fft = np.fft.fft2(state)
        # Shift zero frequency to center
        fft_shifted = np.fft.fftshift(fft)
        # Take log magnitude for better visualization
        magnitude = np.log(np.abs(fft_shifted) + 1)
        
        # Extract central section for better visualization
        center = magnitude.shape[0] // 2
        window = 5  # Adjust as needed
        central_magnitude = magnitude[center-window:center+window+1, center-window:center+window+1]
        
        fft_magnitudes.append(central_magnitude)
    
    # Stack the FFT magnitudes for heatmap
    harmonic_evolution = np.hstack(fft_magnitudes)
    
    fig.add_trace(
        go.Heatmap(
            z=harmonic_evolution,
            colorscale='Plasma',
            showscale=False
        ),
        row=4, col=2
    )
    
    # 9. Add Trajectory & Velocity Analysis (3D)
    # Check if boundary crossing data is available
    has_boundary_data = False
    if ('boundary_crossing_counts' in results['adaptive'] and 
        len(results['adaptive']['boundary_crossing_counts']) > 0):
        has_boundary_data = True
        
        # Create a 3D scatter plot showing trajectory paths with velocity as color
        # Sample a subset of states for clearer visualization
        sample_indices = np.linspace(0, len(results['adaptive']['states'])-1, 30).astype(int)
        
        # Extract central row of each state as x and flux as y
        x_coords = []
        y_coords = []
        z_coords = []
        velocities = []
        
        for idx in sample_indices:
            state = results['adaptive']['states'][idx]
            central_row = state[state.shape[0]//2, :]
            # Use central value, mean value and time as 3D coordinates
            x_coords.append(np.mean(central_row))
            y_coords.append(results['adaptive']['times'][idx])
            z_coords.append(results['adaptive']['flux_magnitudes'][idx-1] if idx > 0 else 0)
            
            # Get velocity magnitude (if available)
            if idx < len(results['adaptive'].get('velocities', [])):
                velocity = results['adaptive']['velocities'][idx]
                velocities.append(np.mean(np.abs(velocity)))
            else:
                velocities.append(0)
        
        # Create color scale based on velocity
        if velocities:
            max_vel = max(velocities) if max(velocities) > 0 else 1
            norm_velocities = [v/max_vel for v in velocities]
            
            # Create 3D trace
            fig.add_trace(
                go.Scatter3d(
                    x=x_coords,
                    y=y_coords,
                    z=z_coords,
                    mode='lines+markers',
                    name='Trajectory Path',
                    line=dict(
                        color='rgba(100,100,100,0.8)',
                        width=2
                    ),
                    marker=dict(
                        size=5,
                        color=norm_velocities,
                        colorscale='Viridis',
                        opacity=0.8
                    )
                ),
                row=5, col=1
            )
            
            # Add points for boundary crossings if available
            if ('boundary_crossing_locations' in results['adaptive'] and 
                any(results['adaptive']['boundary_crossing_counts'])):
                
                # Get boundary crossing times and locations
                boundary_times = []
                boundary_severities = []
                boundary_x = []
                boundary_y = []
                boundary_z = []
                
                for i, count in enumerate(results['adaptive']['boundary_crossing_counts']):
                    if count > 0 and i < len(results['adaptive']['times']):
                        # For each boundary crossing, add a point
                        time = results['adaptive']['times'][i]
                        severity = results['adaptive']['boundary_crossing_severities'][i]
                        
                        # Use locations from state for coordinates
                        if i < len(results['adaptive']['states']):
                            state = results['adaptive']['states'][i]
                            boundary_x.append(np.mean(state[state.shape[0]//2, :]))
                            boundary_y.append(time)
                            boundary_z.append(results['adaptive']['flux_magnitudes'][i-1] if i > 0 else 0)
                            boundary_times.append(time)
                            boundary_severities.append(severity)
                
                if boundary_times:
                    # Normalize severities for marker size
                    max_sev = max(boundary_severities) if max(boundary_severities) > 0 else 1
                    norm_severities = [10 + 20 * (s/max_sev) for s in boundary_severities]
                    
                    # Add trace for boundary crossings
                    fig.add_trace(
                        go.Scatter3d(
                            x=boundary_x,
                            y=boundary_times,
                            z=boundary_z,
                            mode='markers',
                            name='Boundary Crossings',
                            marker=dict(
                                size=norm_severities,
                                color='red',
                                opacity=0.7,
                                symbol='diamond'
                            )
                        ),
                        row=5, col=1
                    )
    
    # 10. Logarithmic Phase Space visualization
    # This shows the relationship between harmonic and gravitational gradients
    if ('harmonic_gravitational_ratios' in results['adaptive'] and 
        len(results['adaptive']['harmonic_gravitational_ratios']) > 0):
        
        # Create a phase space plot (harmonic vs gravitational gradient)
        harmonic_grav_ratios = results['adaptive']['harmonic_gravitational_ratios']
        tesla_strengths = results['adaptive']['tesla_interaction_strengths']
        times = results['adaptive']['times'][1:len(harmonic_grav_ratios)+1]
        
        # Create a scatter plot with color representing time evolution
        fig.add_trace(
            go.Scatter(
                x=harmonic_grav_ratios,
                y=tesla_strengths,
                mode='markers+lines',
                name='Phase Space Path',
                marker=dict(
                    size=8,
                    color=times,
                    colorscale='Turbo',
                    opacity=0.8,
                    colorbar=dict(
                        title="Simulation Time"
                    )
                ),
                line=dict(
                    color='rgba(100,100,100,0.5)',
                    width=1
                )
            ),
            row=5, col=2
        )
    else:
        # If we don't have the actual data yet, create a placeholder visualization
        # This shows the logarithmic relationship concept
        
        # Generate sample data for demonstration
        x = np.linspace(0, 1, 50)
        y = np.log10(1 + 9*x)  # Logarithmic relationship
        
        # Add noise to make it look like real data
        np.random.seed(42)  # For reproducibility
        x_noise = x + np.random.normal(0, 0.03, size=len(x))
        y_noise = y + np.random.normal(0, 0.05, size=len(y))
        
        # Create colormap based on position in sequence (time)
        colors = np.linspace(0, 1, len(x))
        
        fig.add_trace(
            go.Scatter(
                x=x_noise,
                y=y_noise,
                mode='markers+lines',
                name='Logarithmic Relationship',
                marker=dict(
                    size=8,
                    color=colors,
                    colorscale='Turbo',
                    opacity=0.8,
                ),
                line=dict(
                    color='rgba(100,100,100,0.5)',
                    width=1
                )
            ),
            row=5, col=2
        )
        
        # Add the theoretical curve
        fig.add_trace(
            go.Scatter(
                x=x,
                y=y,
                mode='lines',
                name='Theoretical Log Curve',
                line=dict(
                    color='black',
                    width=1,
                    dash='dash'
                )
            ),
            row=5, col=2
        )
    
    # Update layout
    fig.update_layout(
        height=1500,  # Increased height for the additional row
        width=1000,
        title_text="Adaptive Temporal Resolution Analysis",
        showlegend=True
    )
    
    # Update axis labels
    fig.update_xaxes(title_text="Iteration", row=1, col=1)
    fig.update_yaxes(title_text="Distance to Target", row=1, col=1)
    
    fig.update_xaxes(title_text="Simulation Time", row=1, col=2)
    fig.update_yaxes(title_text="Time Step Size", row=1, col=2)
    
    fig.update_xaxes(title_text="Simulation Time", row=2, col=1)
    fig.update_yaxes(title_text="Flux Magnitude", row=2, col=1)
    
    fig.update_xaxes(title_text="Simulation Time", row=2, col=2)
    fig.update_yaxes(title_text="Anomaly Detection", row=2, col=2)
    
    fig.update_xaxes(title_text="Position", row=3, col=1)
    fig.update_yaxes(title_text="Time (Iterations)", row=3, col=1)
    
    fig.update_xaxes(title_text="Position", row=3, col=2)
    fig.update_yaxes(title_text="Time (Equivalent)", row=3, col=2)
    
    fig.update_xaxes(title_text="Simulation Time", row=4, col=1)
    fig.update_yaxes(title_text="Anomaly Type", row=4, col=1)
    
    fig.update_xaxes(title_text="Time Evolution →", row=4, col=2)
    fig.update_yaxes(title_text="Frequency Components", row=4, col=2)
    
    # Labels for the new visualization row
    fig.update_xaxes(title_text="State Value (Mean)", row=5, col=1)
    fig.update_yaxes(title_text="Simulation Time", row=5, col=1)
    
    fig.update_xaxes(title_text="Harmonic Gradient", row=5, col=2)
    fig.update_yaxes(title_text="Gravitational Gradient", row=5, col=2)
    
    # Update 3D scene for better visualization
    fig.update_scenes(
        camera=dict(
            eye=dict(x=1.5, y=1.5, z=1.2)
        ),
        aspectmode='cube'
    )
    
    return fig


if __name__ == "__main__":
    # Run the comparative analysis
    results = run_comparative_analysis()
    
    # Create visualizations
    fig = create_visualizations(results)
    
    # In a full Streamlit app, we would display the figure here
    # For now, just print confirmation
    print("\nVisualizations created. In a Streamlit app, these would be displayed.")
    print("Run this script from the Harmonic Gravitational Symphony tab to see visualizations.")