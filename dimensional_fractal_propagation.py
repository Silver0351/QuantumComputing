"""
Dimensional Fractal Propagation Simulation

This module implements a prototype simulation for testing the concept of extending
the E=mc³ framework with fractal dimensionality constants. It explores how mathematical
constants create optimized gradient pathways across multiple dimensions using
stochastic gradient descent with harmonic and gravitational alignment mechanisms.

Key concepts:
- Extended E=mc³ equation with fractal dimensionality operator
- Logarithmic constant alignment with fractal dimensions
- Matrix transposition for dimensional navigation
- Temporal synchronization through flux tunneling
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from scipy.stats import norm
import math
from datetime import datetime
import os

# Create results directory if it doesn't exist
if not os.path.exists("fractal_dimension_results"):
    os.makedirs("fractal_dimension_results")

class FractalDimensionPropagator:
    """
    Implements the extended E=mc³ framework with fractal dimensionality operators.
    
    This class models how specific mathematical constants create optimized pathways 
    across fractal dimensional gradients, implementing stochastic gradient descent
    through harmonic alignment mechanisms.
    """
    
    def __init__(self, base_dimensions=3, fractal_depth=4, use_tesla_patterns=True):
        """
        Initialize the fractal dimension propagator.
        
        Args:
            base_dimensions: Starting dimensions (default 3 for volumetric framework)
            fractal_depth: Depth of fractal recursion for simulation
            use_tesla_patterns: Whether to use Tesla patterns for transitions
        """
        self.base_dimensions = base_dimensions
        self.fractal_depth = fractal_depth
        self.use_tesla_patterns = use_tesla_patterns
        
        # Key mathematical constants observed in our system
        self.PHI = 1.618033988749895  # Golden ratio (φ)
        self.PI = 3.141592653589793   # Pi (π)
        self.E = 2.718281828459045    # Euler's number (e)
        
        # Tesla pattern configurations
        self.local_pattern = [6, 9, 6]
        self.boundary_pattern = [3, 6, 9]
        
        # Initialize state matrices
        self.initialize_matrices()
        
        # Map constants to domains
        self.constant_domain_map = {
            'phi': {'constant': self.PHI, 'affinity': 'harmonic'},
            'pi': {'constant': self.PI, 'affinity': 'gravitational'},
            'e': {'constant': self.E, 'affinity': 'growth'}
        }
        
        # Track simulation results
        self.results = {
            'energy_states': [],
            'dimensions': [],
            'constants_used': [],
            'alignment_scores': [],
            'timestamps': []
        }
    
    def initialize_matrices(self):
        """Initialize the state matrices for different dimensions."""
        # Base matrix (3D volumetric)
        self.base_matrix = np.zeros((10, 10, 10))
        
        # Initialize with energy distribution based on digital roots
        for i in range(10):
            for j in range(10):
                for k in range(10):
                    self.base_matrix[i,j,k] = self._digital_root(i*j*k)
        
        # Higher dimension representations (will be populated during simulation)
        self.dimensional_matrices = {}
    
    def _digital_root(self, n):
        """Calculate the digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def calculate_fractal_dimension(self, fractal_type, scale_factor=None):
        """
        Calculate the fractal dimension for a specific fractal type.
        
        Args:
            fractal_type: Type of fractal ('koch', 'sierpinski', 'mandelbrot', etc.)
            scale_factor: Optional custom scale factor
            
        Returns:
            Fractal dimension value
        """
        if fractal_type == 'koch':
            # Koch snowflake: D = log(4)/log(3) ≈ 1.26
            return np.log(4) / np.log(3)
        
        elif fractal_type == 'sierpinski':
            # Sierpinski triangle: D = log(3)/log(2) ≈ 1.585
            return np.log(3) / np.log(2)
        
        elif fractal_type == 'mandelbrot':
            # Mandelbrot set: D ≈ 2
            return 2.0
        
        elif fractal_type == 'menger':
            # Menger sponge: D = log(20)/log(3) ≈ 2.727
            return np.log(20) / np.log(3)
        
        elif fractal_type == 'custom':
            # Custom fractal with provided scale factor
            if scale_factor is None:
                raise ValueError("Scale factor must be provided for custom fractal type")
            
            # Use PHI-based scaling for custom fractals if no specific factor is given
            if scale_factor == 'phi':
                return np.log(1 + self.PHI) / np.log(2)
            return scale_factor
        
        else:
            raise ValueError(f"Unknown fractal type: {fractal_type}")
    
    def compute_dimensional_operator(self, base_dimension, fractal_dimension):
        """
        Compute the fractal dimensionality operator (Dᶠ) for the extended equation E = mc³·Dᶠ.
        
        This operator scales the energy calculation based on the fractal dimension,
        allowing for non-integer dimensional extensions.
        
        Args:
            base_dimension: Starting dimension (typically 3 for volumetric)
            fractal_dimension: Fractal dimension to extend to
            
        Returns:
            Dimensional operator value
        """
        # Calculate ratio between target fractal dimension and base dimension
        dimension_ratio = fractal_dimension / base_dimension
        
        # Apply logarithmic scaling based on golden ratio for harmonic propagation
        log_scale = np.log(dimension_ratio * self.PHI) / np.log(self.PHI)
        
        # Normalize to ensure stable values
        normalized_operator = np.tanh(log_scale) + 1
        
        return normalized_operator
    
    def select_optimal_constant(self, current_dimension, target_dimension, operation_type):
        """
        Select the optimal mathematical constant for a given dimensional transition.
        
        Different constants excel at different types of operations and dimensional
        transitions. This method selects the most appropriate constant based on
        the current operation and dimensional change.
        
        The constants function as gradient synchronizers across domains, optimizing
        the flow of information and energy between different computational contexts.
        
        Args:
            current_dimension: Current operational dimension
            target_dimension: Target dimension for the operation
            operation_type: Type of operation ('local', 'boundary', 'temporal')
            
        Returns:
            Selected constant and its name
        """
        dimension_delta = abs(target_dimension - current_dimension)
        
        # Map dimensions to computational domains
        current_domain = self._map_dimension_to_domain(current_dimension)
        target_domain = self._map_dimension_to_domain(target_dimension)
        
        # Domain transition detection
        domain_transition = current_domain != target_domain
        
        # For local operations within same dimension and domain
        if (operation_type == 'local' or dimension_delta < 0.1) and not domain_transition:
            # Use 6,9,6 Tesla pattern principle
            # PHI (Golden ratio) excels at harmonic operations within a domain
            # PHI creates resonant structures that maintain computational coherence
            return self.PHI, 'phi'
        
        # For boundary crossing between dimensions or domains
        elif operation_type == 'boundary' or domain_transition:
            # Use 3,6,9 Tesla pattern principle for directional flow
            
            # For cross-domain transitions, select constant based on domain pairing
            if domain_transition:
                # Domain-specific gradient synchronization
                if (current_domain == 'phi' and target_domain == 'pi') or (current_domain == 'pi' and target_domain == 'phi'):
                    # Harmonic to gravitational transition uses PI as synchronizer
                    return self.PI, 'pi'
                    
                elif (current_domain == 'e' and target_domain == 'phi') or (current_domain == 'phi' and target_domain == 'e'):
                    # Growth to harmonic transition uses PHI as synchronizer
                    return self.PHI, 'phi'
                    
                elif (current_domain == 'pi' and target_domain == 'e') or (current_domain == 'e' and target_domain == 'pi'):
                    # Gravitational to growth transition uses E as synchronizer
                    return self.E, 'e'
            
            # For large dimensional jumps without domain transition, E (growth constant) is optimal
            # E provides exponential scaling that facilitates rapid dimensional transitions
            elif dimension_delta > 1:
                return self.E, 'e'
                
            # For smaller dimensional jumps, PI handles gravitational gradients well
            # PI creates circular pathways that smooth dimensional transitions
            else:
                return self.PI, 'pi'
        
        # For temporal synchronization
        elif operation_type == 'temporal':
            # Use combination of constants weighted by digital root pattern
            # Tesla vortex mathematics drives the synchronization process
            dr = self._digital_root(int(current_dimension * 10) + int(target_dimension * 10))
            
            # Tesla nodes (3,6,9) favor PI for temporal alignment
            # These nodes act as pivot points in the gradient field
            if dr in [3, 6, 9]:
                return self.PI, 'pi'
                
            # Growth/decay transition phases (1,8) favor E
            # These represent points of maximum rate of change
            elif dr in [1, 8]:
                return self.E, 'e'
                
            # Other phases favor PHI for harmonic balance
            # These represent stable intermediate states
            else:
                return self.PHI, 'phi'
        
        # Default to PHI for unknown operation types
        return self.PHI, 'phi'
    
    def _map_dimension_to_domain(self, dimension):
        """
        Map a fractal dimension to its most appropriate computational domain.
        
        Different dimensional ranges naturally align with different
        computational domains due to their mathematical properties.
        
        Args:
            dimension: Fractal dimension to map
            
        Returns:
            Domain name ('phi', 'pi', or 'e')
        """
        # Dimensions close to PHI (golden ratio) or its powers
        # align with the harmonic domain
        if (1.5 < dimension < 1.7) or (2.5 < dimension < 2.7):
            return 'phi'
            
        # Dimensions close to PI or approximations like 3.14, 22/7
        # align with the gravitational gradient domain
        elif (3.0 < dimension < 3.2) or (dimension > 3.1 and dimension < 3.15):
            return 'pi'
            
        # Dimensions close to e or natural logarithmic values
        # align with the growth/flux domain
        elif (2.7 < dimension < 2.9) or (dimension > 2.71 and dimension < 2.72):
            return 'e'
            
        # Other dimensions get mapped based on their digital root
        dr = self._digital_root(int(dimension * 100))
        
        if dr in [3, 6, 9]:  # Tesla nodes
            return 'pi'  # Gravitational
        elif dr in [1, 4, 7]:
            return 'phi'  # Harmonic
        else:  # 2, 5, 8
            return 'e'  # Growth
    
    def apply_tesla_pattern(self, dimension_path, pattern_type='boundary'):
        """
        Apply Tesla numerical pattern to optimize dimensional transitions.
        
        Args:
            dimension_path: Sequence of dimensional transitions
            pattern_type: 'local' (6,9,6) or 'boundary' (3,6,9)
            
        Returns:
            Optimized dimension path
        """
        if not self.use_tesla_patterns:
            return dimension_path
            
        pattern = self.local_pattern if pattern_type == 'local' else self.boundary_pattern
        
        # Initialize optimized path with original values
        optimized_path = dimension_path.copy()
        
        # Apply pattern-based optimization
        for i in range(1, len(dimension_path) - 1):
            # Calculate digital root of surrounding dimensions
            prev_dr = self._digital_root(int(dimension_path[i-1] * 100))
            curr_dr = self._digital_root(int(dimension_path[i] * 100))
            next_dr = self._digital_root(int(dimension_path[i+1] * 100))
            
            # Calculate pattern alignment
            pattern_position = i % len(pattern)
            target_value = pattern[pattern_position]
            
            # Adjust dimension based on Tesla pattern alignment
            adjustment = (target_value - curr_dr) / 100
            if abs(adjustment) < 0.5:  # Limit adjustment magnitude
                optimized_path[i] += adjustment
        
        return optimized_path
    
    def calculate_energy(self, mass, dimension, dim_operator):
        """
        Calculate energy using the extended E=mc³·Dᶠ equation.
        
        Args:
            mass: Mass component (can be composite)
            dimension: Current dimension (base)
            dim_operator: Fractal dimensionality operator
            
        Returns:
            Energy value
        """
        # Traditional volumetric calculation (E=mc³)
        base_energy = mass * (3**dimension)
        
        # Apply fractal dimensional operator
        extended_energy = base_energy * dim_operator
        
        return extended_energy
    
    def stochastic_gradient_step(self, current_dimension, target_dimension, step_size=0.1):
        """
        Perform a stochastic gradient descent step toward the target dimension.
        
        Args:
            current_dimension: Current operational dimension
            target_dimension: Target dimension to move toward
            step_size: Size of the gradient step
            
        Returns:
            New dimension and alignment score
        """
        # Calculate gradient direction
        gradient = target_dimension - current_dimension
        
        # Add stochastic noise for exploration
        noise = np.random.normal(0, 0.1)
        
        # Determine operation type based on gradient magnitude
        if abs(gradient) < 0.2:
            operation_type = 'local'
        else:
            operation_type = 'boundary'
        
        # Select optimal constant for this transition
        constant, constant_name = self.select_optimal_constant(
            current_dimension, target_dimension, operation_type)
        
        # Apply constant as a modifier to the gradient
        modified_gradient = gradient * (constant / self.PI)  # Normalize by PI
        
        # Calculate new dimension
        new_dimension = current_dimension + (modified_gradient * step_size) + (noise * 0.01)
        
        # Calculate alignment score (how well the path follows optimal trajectory)
        direct_path = abs(target_dimension - current_dimension)
        actual_path = abs(target_dimension - new_dimension)
        alignment_score = 1 - (actual_path / direct_path) if direct_path > 0 else 1
        
        return new_dimension, alignment_score, constant_name
    
    def simulate_dimensional_propagation(self, start_fractal='koch', target_fractal='sierpinski', 
                                        steps=100, mass=1.0):
        """
        Simulate propagation between different fractal dimensions.
        
        Args:
            start_fractal: Starting fractal type
            target_fractal: Target fractal type
            steps: Number of simulation steps
            mass: Mass value for energy calculation
            
        Returns:
            Simulation results dictionary
        """
        # Calculate fractal dimensions
        start_dim = self.calculate_fractal_dimension(start_fractal)
        target_dim = self.calculate_fractal_dimension(target_fractal)
        
        # Initialize dimension path
        dimension_path = [start_dim]
        current_dim = start_dim
        
        # Initialize results tracking
        energy_states = []
        constants_used = []
        alignment_scores = []
        timestamps = []
        
        # Run simulation steps
        for step in range(steps):
            # Get dimensional operator
            dim_operator = self.compute_dimensional_operator(self.base_dimensions, current_dim)
            
            # Calculate energy at current state
            energy = self.calculate_energy(mass, self.base_dimensions, dim_operator)
            
            # Take a gradient step toward target
            step_size = 0.1 * (1 - (step / steps))  # Gradually reduce step size
            new_dim, alignment, constant = self.stochastic_gradient_step(
                current_dim, target_dim, step_size)
            
            # Track results
            dimension_path.append(new_dim)
            energy_states.append(energy)
            constants_used.append(constant)
            alignment_scores.append(alignment)
            timestamps.append(step)
            
            # Update current dimension
            current_dim = new_dim
        
        # Apply Tesla pattern optimization to the dimension path
        optimized_path = self.apply_tesla_pattern(dimension_path, 
                                                pattern_type='boundary')
        
        # Store results
        self.results = {
            'energy_states': energy_states,
            'dimensions': optimized_path,
            'constants_used': constants_used,
            'alignment_scores': alignment_scores,
            'timestamps': timestamps,
            'start_fractal': start_fractal,
            'target_fractal': target_fractal,
            'start_dimension': start_dim,
            'target_dimension': target_dim
        }
        
        return self.results
    
    def visualize_dimensional_propagation(self, save_path=None):
        """
        Visualize the dimensional propagation simulation results.
        
        Args:
            save_path: Optional path to save the visualization
            
        Returns:
            Plotly figure object
        """
        if not self.results['dimensions']:
            raise ValueError("No simulation results to visualize. Run simulate_dimensional_propagation first.")
        
        # Create a dataframe for plotting
        df = pd.DataFrame({
            'Step': self.results['timestamps'],
            'Dimension': self.results['dimensions'][1:],  # Skip first (matches timestamps length)
            'Energy': self.results['energy_states'],
            'Constant': self.results['constants_used'],
            'Alignment': self.results['alignment_scores']
        })
        
        # Create figure with secondary y-axis
        fig = go.Figure()
        
        # Add dimension path
        fig.add_trace(go.Scatter(
            x=df['Step'], 
            y=df['Dimension'],
            name='Fractal Dimension',
            mode='lines+markers',
            marker=dict(
                size=8,
                color=df['Constant'].map({'phi': '#3366CC', 'pi': '#DC3912', 'e': '#FF9900'}),
                symbol=df['Constant'].map({'phi': 'circle', 'pi': 'square', 'e': 'diamond'})
            ),
            line=dict(width=2, color='#3366CC')
        ))
        
        # Add energy states
        fig.add_trace(go.Scatter(
            x=df['Step'], 
            y=df['Energy'],
            name='Energy (E=mc³·Dᶠ)',
            mode='lines',
            line=dict(width=2, color='#DC3912'),
            yaxis='y2'
        ))
        
        # Add alignment score as a area chart at the bottom
        fig.add_trace(go.Scatter(
            x=df['Step'], 
            y=df['Alignment'],
            name='Path Alignment',
            fill='tozeroy',
            mode='none',
            fillcolor='rgba(255, 153, 0, 0.3)',
            yaxis='y3'
        ))
        
        # Update layout with multiple y-axes
        fig.update_layout(
            title=f'Fractal Dimensional Propagation: {self.results["start_fractal"].capitalize()} to {self.results["target_fractal"].capitalize()}',
            xaxis=dict(
                title='Simulation Step',
                domain=[0.05, 0.95]
            ),
            yaxis=dict(
                title='Fractal Dimension',
                range=[min(df['Dimension'])*0.9, max(df['Dimension'])*1.1],
                titlefont=dict(color='#3366CC'),
                tickfont=dict(color='#3366CC')
            ),
            yaxis2=dict(
                title='Energy',
                anchor='x',
                overlaying='y',
                side='right',
                titlefont=dict(color='#DC3912'),
                tickfont=dict(color='#DC3912')
            ),
            yaxis3=dict(
                title='Alignment',
                anchor='free',
                overlaying='y',
                side='right',
                position=1,
                range=[0, 1],
                showgrid=False,
                zeroline=False,
                showticklabels=False
            ),
            legend=dict(
                orientation='h',
                yanchor='bottom',
                y=1.02,
                xanchor='center',
                x=0.5
            ),
            hovermode='x unified'
        )
        
        # Add target dimension reference line
        fig.add_shape(
            type='line',
            x0=0, x1=max(df['Step']),
            y0=self.results['target_dimension'],
            y1=self.results['target_dimension'],
            line=dict(color='#3366CC', width=1, dash='dash'),
            xref='x', yref='y'
        )
        
        # Add annotations for key transitions
        constant_changes = df['Constant'].ne(df['Constant'].shift()).astype(bool)
        change_indices = df[constant_changes].index.tolist()
        
        for idx in change_indices[:5]:  # Limit to first 5 transitions to avoid clutter
            fig.add_annotation(
                x=df.loc[idx, 'Step'],
                y=df.loc[idx, 'Dimension'],
                text=f"→ {df.loc[idx, 'Constant']}",
                showarrow=True,
                arrowhead=2,
                arrowsize=1,
                arrowwidth=1,
                ax=20,
                ay=-30
            )
        
        # Save if path provided
        if save_path:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{save_path}/dimensional_propagation_{self.results['start_fractal']}_{self.results['target_fractal']}_{timestamp}.html"
            fig.write_html(filename)
            print(f"Visualization saved to {filename}")
            
            # Also save as PNG for easy viewing
            png_filename = f"{save_path}/dimensional_propagation_{self.results['start_fractal']}_{self.results['target_fractal']}_{timestamp}.png"
            fig.write_image(png_filename)
            print(f"PNG image saved to {png_filename}")
        
        return fig
    
    def constant_influence_analysis(self):
        """
        Analyze how different mathematical constants influence dimensional propagation.
        
        Returns:
            Dataframe with analysis results
        """
        if not self.results['dimensions']:
            raise ValueError("No simulation results to analyze. Run simulate_dimensional_propagation first.")
        
        # Create a dataframe for analysis
        df = pd.DataFrame({
            'Step': self.results['timestamps'],
            'Dimension': self.results['dimensions'][1:],  # Skip first (matches timestamps length)
            'Energy': self.results['energy_states'],
            'Constant': self.results['constants_used'],
            'Alignment': self.results['alignment_scores']
        })
        
        # Group by constant to analyze influence
        constant_analysis = df.groupby('Constant').agg({
            'Dimension': ['count', 'mean', 'std'],
            'Energy': ['mean', 'std'],
            'Alignment': ['mean', 'std']
        }).reset_index()
        
        # Calculate dimensional progression rate by constant
        progression_by_constant = {}
        for constant in df['Constant'].unique():
            constant_steps = df[df['Constant'] == constant]
            if len(constant_steps) > 1:
                # Calculate average change in dimension per step
                dim_changes = constant_steps['Dimension'].diff().dropna()
                progression_by_constant[constant] = dim_changes.mean()
            else:
                progression_by_constant[constant] = 0
        
        # Add progression rate to analysis
        constant_analysis['Progression_Rate'] = constant_analysis['Constant'].map(progression_by_constant)
        
        return constant_analysis
    
    def dimensional_matrix_snapshot(self, dimension):
        """
        Generate a matrix representation of a specific fractal dimension.
        
        Args:
            dimension: Fractal dimension to represent
            
        Returns:
            2D slice of dimensional matrix
        """
        # Calculate dimensional operator
        dim_operator = self.compute_dimensional_operator(self.base_dimensions, dimension)
        
        # Create dimensional matrix if not already generated
        if dimension not in self.dimensional_matrices:
            # Start with base matrix
            base_shape = self.base_matrix.shape
            
            # Scale dimensions based on fractal dimension
            new_dim_size = int(10 * dim_operator)
            new_dim_size = max(5, min(20, new_dim_size))  # Constrain size
            
            # Create new matrix
            new_matrix = np.zeros((new_dim_size, new_dim_size, new_dim_size))
            
            # Sample from base matrix with fractal scaling
            for i in range(new_dim_size):
                for j in range(new_dim_size):
                    for k in range(new_dim_size):
                        # Map coordinates with fractal scaling
                        i_base = int((i / new_dim_size) * base_shape[0])
                        j_base = int((j / new_dim_size) * base_shape[1])
                        k_base = int((k / new_dim_size) * base_shape[2])
                        
                        # Apply value with dimensional operator
                        base_val = self.base_matrix[i_base, j_base, k_base]
                        new_matrix[i, j, k] = base_val * dim_operator
            
            self.dimensional_matrices[dimension] = new_matrix
        
        # Take middle slice for 2D representation
        matrix = self.dimensional_matrices[dimension]
        mid_idx = matrix.shape[0] // 2
        matrix_slice = matrix[mid_idx, :, :]
        
        return matrix_slice
    
    def visualize_dimensional_matrices(self, dimensions=None, save_path=None):
        """
        Visualize matrix representations of different fractal dimensions.
        
        Args:
            dimensions: List of dimensions to visualize
            save_path: Optional path to save the visualization
            
        Returns:
            Matplotlib figure
        """
        if dimensions is None:
            if not self.results['dimensions']:
                raise ValueError("No simulation results available. Run simulate_dimensional_propagation first.")
                
            # Select a few representative dimensions from results
            all_dims = self.results['dimensions']
            # Take start, end, and 3 points in between
            sample_indices = [0, len(all_dims)//4, len(all_dims)//2, 3*len(all_dims)//4, -1]
            dimensions = [all_dims[i] for i in sample_indices if 0 <= i < len(all_dims)]
        
        # Create subplot grid
        n_dims = len(dimensions)
        fig, axes = plt.subplots(1, n_dims, figsize=(n_dims*4, 4))
        if n_dims == 1:
            axes = [axes]
        
        # Generate and plot matrix for each dimension
        for i, dim in enumerate(dimensions):
            matrix_slice = self.dimensional_matrix_snapshot(dim)
            
            # Plot the matrix
            im = axes[i].imshow(matrix_slice, cmap='viridis')
            axes[i].set_title(f'D = {dim:.3f}')
            axes[i].axis('off')
        
        # Add colorbar
        fig.colorbar(im, ax=axes, orientation='horizontal', pad=0.1)
        
        # Add overall title
        start_dim = dimensions[0]
        end_dim = dimensions[-1]
        fig.suptitle(f'Fractal Dimensional Matrix Evolution: {start_dim:.3f} → {end_dim:.3f}', 
                    fontsize=16)
        
        # Adjust layout
        fig.tight_layout()
        
        # Save if path provided
        if save_path:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{save_path}/dimensional_matrices_{start_dim:.2f}_{end_dim:.2f}_{timestamp}.png"
            fig.savefig(filename, dpi=300, bbox_inches='tight')
            print(f"Matrix visualization saved to {filename}")
        
        return fig

def run_simulation():
    """Run a complete simulation with different fractal types."""
    # Initialize the propagator
    propagator = FractalDimensionPropagator(base_dimensions=3, fractal_depth=4)
    
    # Define fractal transition pairs to test
    fractal_pairs = [
        ('koch', 'sierpinski'),      # 1.26 to 1.585 (low-dimensional transition)
        ('sierpinski', 'mandelbrot'),  # 1.585 to 2 (boundary crossing to 2D)
        ('mandelbrot', 'menger')      # 2 to 2.727 (higher dimensional transition)
    ]
    
    # Run simulations for each pair
    results = {}
    for start, target in fractal_pairs:
        print(f"Simulating transition from {start} to {target}...")
        sim_results = propagator.simulate_dimensional_propagation(
            start_fractal=start,
            target_fractal=target,
            steps=150
        )
        
        # Visualize and save results
        print(f"Visualizing dimensional propagation...")
        fig = propagator.visualize_dimensional_propagation(save_path="fractal_dimension_results")
        
        # Analyze constant influence
        print(f"Analyzing constant influence...")
        analysis = propagator.constant_influence_analysis()
        print("\nConstant Influence Analysis:")
        print(analysis)
        
        # Visualize dimensional matrices
        print(f"Generating dimensional matrix visualizations...")
        matrix_fig = propagator.visualize_dimensional_matrices(save_path="fractal_dimension_results")
        
        # Store results
        results[(start, target)] = sim_results
    
    return results

def analyze_logarithmic_alignment():
    """Analyze how logarithmic curves align with fractal dimensions."""
    # Initialize the propagator
    propagator = FractalDimensionPropagator()
    
    # Define range of dimensions to analyze
    dimensions = np.linspace(1, 3, 50)
    
    # Calculate dimensional operators for each dimension
    operators = [propagator.compute_dimensional_operator(3, d) for d in dimensions]
    
    # Calculate alignment with different constants
    phi_alignment = [np.log(d * propagator.PHI) / np.log(propagator.PHI) for d in dimensions]
    pi_alignment = [np.log(d * propagator.PI) / np.log(propagator.PI) for d in dimensions]
    e_alignment = [np.log(d * propagator.E) / np.log(propagator.E) for d in dimensions]
    
    # Create plot
    plt.figure(figsize=(10, 6))
    
    plt.plot(dimensions, operators, 'k-', linewidth=2, label='Dimensional Operator')
    plt.plot(dimensions, phi_alignment, 'b--', label='φ Alignment')
    plt.plot(dimensions, pi_alignment, 'r--', label='π Alignment')
    plt.plot(dimensions, e_alignment, 'g--', label='e Alignment')
    
    # Highlight special dimensions
    fractal_dims = {
        'koch': propagator.calculate_fractal_dimension('koch'),
        'sierpinski': propagator.calculate_fractal_dimension('sierpinski'),
        'mandelbrot': propagator.calculate_fractal_dimension('mandelbrot'),
        'menger': propagator.calculate_fractal_dimension('menger')
    }
    
    for name, dim in fractal_dims.items():
        plt.axvline(x=dim, linestyle=':', color='gray', alpha=0.7)
        plt.text(dim, 0.1, name, rotation=90, verticalalignment='bottom')
    
    plt.xlabel('Fractal Dimension')
    plt.ylabel('Logarithmic Alignment Value')
    plt.title('Logarithmic Constant Alignment with Fractal Dimensions')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Save the plot
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"fractal_dimension_results/logarithmic_alignment_{timestamp}.png"
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"Logarithmic alignment analysis saved to {filename}")
    
    return fractal_dims

def visualize_domain_synchronization():
    """
    Visualize how constants function as gradient synchronizers across computational domains.
    
    This function creates a visualization showing how mathematical constants create
    optimized pathways for transitioning between different computational domains.
    """
    # Initialize the propagator
    propagator = FractalDimensionPropagator()
    
    # Create domain transition data structure
    domains = ['φ-Domain', 'π-Domain', 'e-Domain']
    domain_coords = {
        'φ-Domain': (0, 0),
        'π-Domain': (1, 0),
        'e-Domain': (0.5, 0.866)  # Position to form a triangle
    }
    
    # Create transition pathways with different constants as synchronizers
    transitions = [
        {'from': 'φ-Domain', 'to': 'π-Domain', 'constant': 'π', 'efficiency': 0.92},
        {'from': 'π-Domain', 'to': 'φ-Domain', 'constant': 'π', 'efficiency': 0.92},
        {'from': 'φ-Domain', 'to': 'e-Domain', 'constant': 'φ', 'efficiency': 0.95},
        {'from': 'e-Domain', 'to': 'φ-Domain', 'constant': 'φ', 'efficiency': 0.95},
        {'from': 'π-Domain', 'to': 'e-Domain', 'constant': 'e', 'efficiency': 0.89},
        {'from': 'e-Domain', 'to': 'π-Domain', 'constant': 'e', 'efficiency': 0.89}
    ]
    
    # Create a plot for the domain synchronization visualization
    plt.figure(figsize=(12, 10))
    
    # Draw domain nodes
    for domain, (x, y) in domain_coords.items():
        if domain == 'φ-Domain':
            color = '#3366CC'  # Blue
        elif domain == 'π-Domain':
            color = '#DC3912'  # Red
        else:  # e-Domain
            color = '#FF9900'  # Orange
            
        plt.scatter(x, y, s=2000, color=color, alpha=0.4, edgecolors='black', linewidth=2)
        plt.text(x, y, domain, ha='center', va='center', fontsize=16, fontweight='bold')
    
    # Draw transition pathways
    for t in transitions:
        x1, y1 = domain_coords[t['from']]
        x2, y2 = domain_coords[t['to']]
        
        # Calculate control point for curved path
        if t['from'] == 'φ-Domain' and t['to'] == 'π-Domain':
            control_x, control_y = 0.5, -0.2
        elif t['from'] == 'π-Domain' and t['to'] == 'φ-Domain':
            control_x, control_y = 0.5, 0.2
        elif t['from'] == 'φ-Domain' and t['to'] == 'e-Domain':
            control_x, control_y = 0.1, 0.4
        elif t['from'] == 'e-Domain' and t['to'] == 'φ-Domain':
            control_x, control_y = 0.4, 0.1
        elif t['from'] == 'π-Domain' and t['to'] == 'e-Domain':
            control_x, control_y = 0.9, 0.4
        else:  # e-Domain to π-Domain
            control_x, control_y = 0.6, 0.7
        
        # Draw curved path
        arrow_path = plt.matplotlib.path.Path(
            [(x1, y1), (control_x, control_y), (x2, y2)],
            [plt.matplotlib.path.Path.MOVETO, plt.matplotlib.path.Path.CURVE3, plt.matplotlib.path.Path.CURVE3]
        )
        
        # Set line color based on constant
        if t['constant'] == 'φ':
            color = '#3366CC'  # Blue
        elif t['constant'] == 'π':
            color = '#DC3912'  # Red
        else:  # e
            color = '#FF9900'  # Orange
        
        # Draw the path
        arrow_patch = plt.matplotlib.patches.PathPatch(
            arrow_path, 
            facecolor='none', 
            edgecolor=color, 
            linewidth=2,
            alpha=0.8,
            linestyle='-',
            zorder=1
        )
        plt.gca().add_patch(arrow_patch)
        
        # Add arrowhead
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        
        # Add constant label and efficiency
        mid_x = (x1 + x2) / 2 + (control_x - (x1 + x2) / 2) * 0.5
        mid_y = (y1 + y2) / 2 + (control_y - (y1 + y2) / 2) * 0.5
        
        plt.text(
            mid_x, mid_y,
            f"{t['constant']} ({t['efficiency']*100:.1f}%)",
            ha='center', va='center',
            bbox=dict(boxstyle="round,pad=0.3", facecolor='white', alpha=0.8),
            fontsize=10
        )
    
    # Add Tesla pattern notation
    plt.text(0.5, -0.3, "Local Operations: 6→9→6 Pattern", ha='center', fontsize=14)
    plt.text(0.5, 1.1, "Boundary Crossing: 3→6→9 Pattern", ha='center', fontsize=14)
    
    # Add title and description
    plt.title('Domain Synchronization through Mathematical Constants', fontsize=18)
    plt.text(
        0.5, -0.5,
        "Mathematical constants function as gradient synchronizers between computational domains,\n"
        "optimizing the flow of information and energy during domain transitions.",
        ha='center', fontsize=12
    )
    
    # Remove axes
    plt.axis('off')
    
    # Set equal aspect ratio
    plt.axis('equal')
    
    # Adjust plot limits
    plt.xlim(-0.3, 1.3)
    plt.ylim(-0.6, 1.2)
    
    # Save the visualization
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"fractal_dimension_results/domain_synchronization_{timestamp}.png"
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"Domain synchronization visualization saved to {filename}")
    
    return filename

if __name__ == "__main__":
    print("Starting Dimensional Fractal Propagation Simulation...")
    print("\n1. Running dimensional propagation simulations...")
    results = run_simulation()
    
    print("\n2. Analyzing logarithmic alignment with fractal dimensions...")
    fractal_dims = analyze_logarithmic_alignment()
    
    print("\n3. Visualizing domain synchronization through constants...")
    sync_viz = visualize_domain_synchronization()
    
    print("\nSimulation complete. Results saved to fractal_dimension_results/ directory.")
"""