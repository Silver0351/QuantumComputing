"""
Harmonic Gradient Simulation for Dynamic Adaptive System

This simulation tests the concept of a self-optimizing system that dynamically adjusts
cymatic harmonics through stochastic convergence to achieve optimal gravitational 
harmonic transitions templated to a desired density state.

The simulation measures:
1. Convergence speed toward target states
2. Efficiency of adaptive harmonic transitions
3. Self-optimization metrics through recursive learning
4. Improvement in transition pattern selection over time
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

def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

class HarmonicGradientSimulator:
    """
    Simulation of the dynamic adaptive system for harmonic gradient optimization
    through gravitational templates and stochastic convergence.
    """
    
    def __init__(self, dimensions=DIMENSIONS, learning_rate=LEARNING_RATE):
        """Initialize the simulator with specified parameters."""
        self.dimensions = dimensions
        self.learning_rate = learning_rate
        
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
            'harmonic_metrics': []
        }
        
        # Memory of successful transitions for learning
        self.transition_memory = {}

    def _generate_target_state(self):
        """Generate a target gravitational density state."""
        # Create a state with specific characteristics based on Tesla patterns
        state = np.random.rand(self.dimensions, self.dimensions)
        
        # Embed Tesla patterns (3,6,9) in specific locations
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                if digital_root(i*j) in [3, 6, 9]:
                    # Higher density at Tesla points
                    state[i, j] *= 2.5
        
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
    
    def run_simulation(self, iterations=ITERATIONS):
        """Run the simulation for a specified number of iterations."""
        convergence_iterations = []
        converged = False
        
        for i in range(iterations):
            # Select best template for current state
            best_template, best_idx, distance_before = self._select_best_template(self.current_state)
            
            # Apply the selected template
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
            
            # Check for convergence
            if distance_after < CONVERGENCE_THRESHOLD and not converged:
                convergence_iterations.append(i)
                converged = True
            
            # Update current state
            self.current_state = new_state
            
            # Calculate harmonic metrics
            harmonic_metrics = self._calculate_harmonic_metrics(self.current_state)
            
            # Update history
            self.history['states'].append(self.current_state.copy())
            self.history['distances'].append(distance_after)
            self.history['harmonic_metrics'].append(harmonic_metrics)
            
            # Calculate a learning progress metric based on memory size and improvement
            learning_progress = len(self.transition_memory) * np.mean(self.history['transition_efficiencies'][-10:] if len(self.history['transition_efficiencies']) >= 10 else self.history['transition_efficiencies'])
            self.history['learning_progress'].append(learning_progress)
            
            # Optional: print progress
            if i % 10 == 0:
                print(f"Iteration {i}: Distance = {distance_after:.4f}, Improvement = {improvement:.4f}")
        
        return converged, convergence_iterations
    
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


def run_simulation(dimensions=9, iterations=100, learning_rate=0.01):
    """Run a full simulation and return the results."""
    # Initialize the simulator
    print("Initializing harmonic gradient simulator...")
    simulator = HarmonicGradientSimulator(dimensions=dimensions, learning_rate=learning_rate)
    
    # Run the simulation
    print(f"Running simulation for {iterations} iterations...")
    converged, convergence_iterations = simulator.run_simulation(iterations=iterations)
    
    # Generate metrics report
    print("Generating metrics report...")
    metrics = simulator.generate_metrics_report()
    
    # Create visualizations
    print("Creating visualizations...")
    results_fig = simulator.visualize_simulation_results()
    templates_fig = simulator.visualize_transition_templates()
    evolution_fig = simulator.visualize_state_evolution(interval=max(1, iterations // 10))
    
    # Print some results
    print("\n===== Simulation Results =====")
    print(f"Converged: {converged}")
    if converged:
        print(f"Converged at iteration: {convergence_iterations[0]}")
    print(f"Final distance to target: {metrics['final_distance']:.6f}")
    print(f"Average improvement per iteration: {metrics['avg_improvement_per_iteration']:.6f}")
    print(f"Memory utilization: {metrics['memory_utilization']} state patterns stored")
    
    return {
        'simulator': simulator,
        'metrics': metrics,
        'visualization': {
            'results': results_fig,
            'templates': templates_fig,
            'evolution': evolution_fig
        },
        'converged': converged,
        'convergence_iterations': convergence_iterations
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