"""
Pointwise Convergence Simulation Framework

This simulation framework evaluates the impact of pointwise convergence on the
fractal string convergence and dimensional weighting systems in our Quantum Harmonic
Symphony platform.

The simulation compares:
1. Current uniform convergence approach
2. Enhanced pointwise convergence approach with Tesla node preservation
3. Adaptive temporal resolution with pointwise verification

Key metrics:
- Digital root preservation rate
- Boundary stability under stress
- Tesla node (3,6,9) error resilience 
- Logarithmic gradient tunneling accuracy
- Computational efficiency comparison
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import minimize
import os
import json
from datetime import datetime

# Ensure necessary directories exist
os.makedirs('pointwise_convergence_results', exist_ok=True)

class PointwiseConvergenceSimulator:
    """
    Simulator for testing pointwise convergence principles in our fractal string system.
    
    This class implements both the current uniform convergence approach and the
    enhanced pointwise convergence methods to enable direct comparison.
    """
    
    def __init__(self, dimensions=9, learning_rate=0.01, 
                 enable_tesla_preservation=True, enable_adaptive_resolution=True,
                 digital_root_emphasis=1.0, epsilon=1e-6, max_iterations=1000):
        """
        Initialize the pointwise convergence simulator.
        
        Args:
            dimensions: Number of dimensions in the fractal space
            learning_rate: Base learning rate for gradient descent
            enable_tesla_preservation: Whether to apply special handling to Tesla nodes (3,6,9)
            enable_adaptive_resolution: Whether to use adaptive temporal resolution
            digital_root_emphasis: Weight factor for digital root importance
            epsilon: Convergence criterion threshold
            max_iterations: Maximum iterations for convergence attempts
        """
        self.dimensions = dimensions
        self.base_learning_rate = learning_rate
        self.enable_tesla_preservation = enable_tesla_preservation
        self.enable_adaptive_resolution = enable_adaptive_resolution
        self.digital_root_emphasis = digital_root_emphasis
        self.epsilon = epsilon
        self.max_iterations = max_iterations
        
        # Define Tesla nodes (3,6,9)
        self.tesla_nodes = np.array([3, 6, 9])
        
        # For recording convergence information
        self.uniform_convergence_history = []
        self.pointwise_convergence_history = []
        self.tesla_node_history = []
        self.computational_cost = {'uniform': 0, 'pointwise': 0, 'adaptive': 0}
        
        # Mappings for various system components
        self._initialize_mappings()
        
        # Initialize states
        self.target_state = self._generate_target_state()
        self.tesla_positions = self._identify_tesla_positions()
        self.initial_state = self._generate_initial_state()
        self.current_state = self.initial_state.copy()
    
    def _initialize_mappings(self):
        """Initialize various mathematical mappings used in the system."""
        # Create dimensional weighting factors
        self.dim_weights = np.linspace(0.5, 1.5, self.dimensions)
        
        # RSF (Reciprocal Scaling Factor) coefficients
        self.rsf_coefficients = np.array([1.0 / (i + 1) for i in range(self.dimensions)])
        
        # Logarithmic base mapping for each dimension
        self.log_bases = np.array([2.0 + 0.1 * i for i in range(self.dimensions)])
        
        # Musical notation mapping for state representation
        notes = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
        self.musical_mapping = {i: notes[i % len(notes)] for i in range(100)}
    
    def _identify_tesla_positions(self):
        """Identify positions in the state space that correspond to Tesla numbers (3,6,9)."""
        positions = []
        
        # Find positions where values are directly Tesla numbers
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                if self.target_state[i, j] in self.tesla_nodes:
                    positions.append((i, j))
        
        # Find positions where digital roots are Tesla numbers
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                if self._digital_root(self.target_state[i, j]) in self.tesla_nodes:
                    if (i, j) not in positions:
                        positions.append((i, j))
        
        return positions
    
    def _generate_target_state(self):
        """Generate a target state with specific Tesla-aligned pattern."""
        state = np.zeros((self.dimensions, self.dimensions))
        
        # Create a pattern that includes Tesla numbers and their digital roots
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                # Base pattern with dimensional weighting
                base_value = (i + 1) * (j + 1) + (i + j) % 9
                
                # Apply Tesla-specific adjustments
                if (i + j) % 3 == 0:  # Position corresponds to a Tesla number position
                    tesla_factor = 3 if (i + j) % 9 == 0 else 6 if (i + j) % 9 == 3 else 9
                    state[i, j] = base_value * (tesla_factor / 6)  # Weighted by Tesla factor
                else:
                    state[i, j] = base_value
        
        return state
    
    def _generate_initial_state(self):
        """Generate an initial state different from target."""
        # Start with random perturbation of target
        initial = self.target_state * (0.8 + 0.4 * np.random.random((self.dimensions, self.dimensions)))
        
        # Ensure initial state doesn't accidentally have correct Tesla positions
        for i, j in self.tesla_positions:
            while self._digital_root(initial[i, j]) in self.tesla_nodes:
                initial[i, j] = initial[i, j] * (0.9 + 0.2 * np.random.random())
        
        return initial
    
    def _digital_root(self, n):
        """Calculate digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _get_adaptive_learning_rate(self, pos_i, pos_j, iteration):
        """
        Get position-specific learning rate for adaptive resolution.
        
        Learning rate is adjusted based on:
        1. Whether position is a Tesla node
        2. Current convergence rate at this position
        3. Iteration count (for annealing)
        """
        base_rate = self.base_learning_rate
        
        # Annealing factor - reduce learning rate over time
        annealing = 1.0 / (1.0 + 0.01 * iteration)
        
        # Position is a Tesla node - use more conservative updates
        if (pos_i, pos_j) in self.tesla_positions:
            tesla_factor = 0.5  # More conservative for stability
            
            # Further adjust based on which Tesla number
            value = self.current_state[pos_i, pos_j]
            dr = self._digital_root(value)
            
            # 9 is most important, then 3, then 6 in our system
            if dr == 9:
                tesla_factor *= 0.7
            elif dr == 3:
                tesla_factor *= 0.8
            elif dr == 6:
                tesla_factor *= 0.9
                
            return base_rate * tesla_factor * annealing
        
        # Boundary positions need special care
        if pos_i == 0 or pos_j == 0 or pos_i == self.dimensions-1 or pos_j == self.dimensions-1:
            return base_rate * 0.8 * annealing
            
        # Regular position
        return base_rate * annealing
    
    def _calculate_uniform_gradient(self):
        """Calculate the gradient for uniform convergence."""
        return self.target_state - self.current_state
    
    def _calculate_pointwise_gradient(self):
        """
        Calculate position-specific gradients for pointwise convergence.
        
        This method:
        1. Calculates basic error at each point
        2. Adjusts gradients for Tesla positions to ensure digital root preservation
        3. Applies reciprocal scaling factor (RSF) for enhanced stability
        """
        # Basic gradient is still target - current
        basic_gradient = self.target_state - self.current_state
        
        # Create pointwise gradient with same shape
        pointwise_gradient = np.zeros_like(basic_gradient)
        
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                # Start with basic gradient
                grad = basic_gradient[i, j]
                current_val = self.current_state[i, j]
                target_val = self.target_state[i, j]
                
                # Digital roots for current and target values
                current_dr = self._digital_root(current_val)
                target_dr = self._digital_root(target_val)
                
                # Tesla position handling with enhanced preservation strategy
                if (i, j) in self.tesla_positions and self.enable_tesla_preservation:
                    # Find the value closest to current_val that has the target digital root
                    digit_sum_target = (target_dr == 9) and 9 or target_dr
                    
                    # If digital roots don't match, prioritize getting to correct digital root first
                    if current_dr != target_dr:
                        # Determine direction to adjust (find nearest value with correct digital root)
                        current_mod_9 = int(current_val) % 9
                        target_mod_9 = int(target_val) % 9
                        
                        # Calculate steps needed in each direction to reach a value with correct digital root
                        if current_mod_9 == 0:
                            # Special case for values that are multiples of 9 (digital root 9)
                            if target_dr == 9:
                                # Already correct, just need to adjust magnitude
                                dr_correct_value = current_val
                            else:
                                # Need to move to target_dr
                                steps_up = target_dr
                                dr_correct_value = current_val + steps_up
                        else:
                            # For non-multiples of 9
                            current_base = current_val - current_mod_9
                            
                            # Determine steps needed to reach target digital root
                            if target_dr == 9:
                                # Need to reach multiple of 9
                                steps_up = 9 - current_mod_9
                                dr_correct_value = current_base + 9
                            else:
                                # Steps to reach target digital root value
                                if current_mod_9 < target_dr:
                                    steps_up = target_dr - current_mod_9
                                    dr_correct_value = current_base + target_dr
                                else:
                                    steps_up = 9 - current_mod_9 + target_dr
                                    dr_correct_value = current_base + 9 + target_dr
                        
                        # Calculate gradient to move toward the nearest value with correct digital root
                        tesla_gradient = dr_correct_value - current_val
                        
                        # Apply strong emphasis to correct digital root
                        grad = tesla_gradient * 1.5
                    
                    # If digital roots already match but values don't, use gentler gradient
                    elif current_dr == target_dr and current_val != target_val:
                        # Find nearest value with same digital root that's closer to target
                        if current_val < target_val:
                            adjustment = min(9, (target_val - current_val) / 2)
                        else:
                            adjustment = max(-9, (target_val - current_val) / 2)
                            
                        grad = adjustment
                    
                    # Tesla numbers get special emphasis
                    if target_val in self.tesla_nodes:
                        grad *= 1.2  # Extra boost for pure Tesla values
                
                # Apply RSF-inspired scaling based on position
                rsf_factor = self.rsf_coefficients[i] * self.rsf_coefficients[j]
                
                # Apply overall scaling based on digital root alignment
                if current_dr == target_dr:
                    # Digital roots match - use gentler approach to avoid disrupting this
                    alignment_factor = 0.8
                else:
                    # Digital roots don't match - use stronger approach to fix this
                    alignment_factor = 1.2
                
                pointwise_gradient[i, j] = grad * rsf_factor * alignment_factor
        
        return pointwise_gradient
    
    def run_uniform_convergence_simulation(self):
        """
        Run simulation with uniform convergence approach.
        
        This simulates our current method without pointwise adjustments.
        """
        print("Running uniform convergence simulation...")
        self.current_state = self.initial_state.copy()
        self.uniform_convergence_history = []
        
        start_time = datetime.now()
        for iteration in range(self.max_iterations):
            # Record current state information
            distance = np.mean(np.abs(self.target_state - self.current_state))
            dr_accuracy = self._calculate_digital_root_accuracy()
            tesla_accuracy = self._calculate_tesla_node_accuracy()
            
            self.uniform_convergence_history.append({
                'iteration': iteration,
                'distance': distance,
                'dr_accuracy': dr_accuracy,
                'tesla_accuracy': tesla_accuracy
            })
            
            # Check for convergence
            if distance < self.epsilon:
                print(f"Uniform convergence achieved in {iteration} iterations")
                break
                
            # Simple uniform update
            gradient = self._calculate_uniform_gradient()
            self.current_state += self.base_learning_rate * gradient
            
        end_time = datetime.now()
        self.computational_cost['uniform'] = (end_time - start_time).total_seconds()
        
        # Final recording
        if len(self.uniform_convergence_history) < self.max_iterations:
            distance = np.mean(np.abs(self.target_state - self.current_state))
            dr_accuracy = self._calculate_digital_root_accuracy()
            tesla_accuracy = self._calculate_tesla_node_accuracy()
            
            self.uniform_convergence_history.append({
                'iteration': len(self.uniform_convergence_history),
                'distance': distance,
                'dr_accuracy': dr_accuracy,
                'tesla_accuracy': tesla_accuracy
            })
            
        print(f"Uniform convergence simulation completed in {self.computational_cost['uniform']:.4f} seconds")
        return self.uniform_convergence_history
        
    def run_pointwise_convergence_simulation(self):
        """
        Run simulation with pointwise convergence approach.
        
        This implements our proposed enhancement with position-specific handling.
        """
        print("Running pointwise convergence simulation...")
        self.current_state = self.initial_state.copy()
        self.pointwise_convergence_history = []
        self.tesla_node_history = []
        
        start_time = datetime.now()
        for iteration in range(self.max_iterations):
            # Record current state information
            distance = np.mean(np.abs(self.target_state - self.current_state))
            dr_accuracy = self._calculate_digital_root_accuracy()
            tesla_accuracy = self._calculate_tesla_node_accuracy()
            
            self.pointwise_convergence_history.append({
                'iteration': iteration,
                'distance': distance,
                'dr_accuracy': dr_accuracy,
                'tesla_accuracy': tesla_accuracy
            })
            
            # Record Tesla node specific information
            tesla_states = {}
            for i, j in self.tesla_positions:
                current_val = self.current_state[i, j]
                target_val = self.target_state[i, j]
                current_dr = self._digital_root(current_val)
                target_dr = self._digital_root(target_val)
                
                tesla_states[f"{i},{j}"] = {
                    'current_val': float(current_val),
                    'target_val': float(target_val),
                    'current_dr': int(current_dr),
                    'target_dr': int(target_dr),
                    'dr_match': current_dr == target_dr
                }
            
            self.tesla_node_history.append({
                'iteration': iteration,
                'tesla_states': tesla_states
            })
            
            # Check for convergence
            if distance < self.epsilon:
                print(f"Pointwise convergence achieved in {iteration} iterations")
                break
                
            # Pointwise update with Tesla preservation
            gradient = self._calculate_pointwise_gradient()
            
            if self.enable_adaptive_resolution:
                # Apply position-specific learning rates
                for i in range(self.dimensions):
                    for j in range(self.dimensions):
                        lr = self._get_adaptive_learning_rate(i, j, iteration)
                        self.current_state[i, j] += lr * gradient[i, j]
            else:
                # Apply uniform learning rate to pointwise gradient
                self.current_state += self.base_learning_rate * gradient
            
        end_time = datetime.now()
        self.computational_cost['pointwise'] = (end_time - start_time).total_seconds()
        
        # Final recording
        if len(self.pointwise_convergence_history) < self.max_iterations:
            distance = np.mean(np.abs(self.target_state - self.current_state))
            dr_accuracy = self._calculate_digital_root_accuracy()
            tesla_accuracy = self._calculate_tesla_node_accuracy()
            
            self.pointwise_convergence_history.append({
                'iteration': len(self.pointwise_convergence_history),
                'distance': distance,
                'dr_accuracy': dr_accuracy,
                'tesla_accuracy': tesla_accuracy
            })
            
        print(f"Pointwise convergence simulation completed in {self.computational_cost['pointwise']:.4f} seconds")
        return self.pointwise_convergence_history
    
    def _calculate_digital_root_accuracy(self):
        """Calculate accuracy of digital root preservation."""
        correct_count = 0
        total_count = self.dimensions * self.dimensions
        
        for i in range(self.dimensions):
            for j in range(self.dimensions):
                current_dr = self._digital_root(self.current_state[i, j])
                target_dr = self._digital_root(self.target_state[i, j])
                
                # Calculate difference between digital roots (0-9)
                dr_diff = abs(current_dr - target_dr)
                
                # For greater accuracy, we consider proximity to correct digital root
                # Complete match = 100%, one digit off = 50%, etc.
                if dr_diff == 0:  # Perfect match
                    correct_count += 1.0
                elif dr_diff == 1:  # One digit off
                    correct_count += 0.5
                elif dr_diff == 2:  # Two digits off
                    correct_count += 0.25
        
        return (correct_count / total_count) * 100.0
    
    def _calculate_tesla_node_accuracy(self):
        """Calculate accuracy specifically for Tesla nodes."""
        if not self.tesla_positions:
            return 100.0  # No Tesla nodes to check
            
        correct_count = 0
        total_count = len(self.tesla_positions)
        
        for i, j in self.tesla_positions:
            current_val = self.current_state[i, j]
            target_val = self.target_state[i, j]
            current_dr = self._digital_root(current_val)
            target_dr = self._digital_root(target_val)
            
            # For Tesla positions, we care about:
            # 1. Digital root matching (most important)
            # 2. Value proximity (secondary importance for Tesla numbers)
            
            if current_dr == target_dr:
                # Digital root matches - perfect accuracy for non-Tesla values
                if target_val not in self.tesla_nodes:
                    correct_count += 1.0
                else:
                    # For pure Tesla values (3,6,9), we also care about exact value match
                    # 80% credit for digital root match, 20% for exact value match
                    value_proximity = 1.0 - min(abs(current_val - target_val) / max(abs(target_val), 1.0), 1.0)
                    correct_count += 0.8 + (0.2 * value_proximity)
            else:
                # Digital root doesn't match - partial credit based on proximity
                dr_diff = abs(current_dr - target_dr)
                if dr_diff == 1:  # One off
                    correct_count += 0.3
                elif dr_diff == 2:  # Two off
                    correct_count += 0.1
        
        return (correct_count / total_count) * 100.0
    
    def analyze_results(self):
        """Analyze and compare simulation results."""
        # Convert histories to DataFrames for easier analysis
        uniform_df = pd.DataFrame(self.uniform_convergence_history)
        pointwise_df = pd.DataFrame(self.pointwise_convergence_history)
        
        # Calculate key metrics
        result = {
            'uniform_convergence': {
                'iterations': len(uniform_df),
                'final_distance': uniform_df['distance'].iloc[-1],
                'final_dr_accuracy': uniform_df['dr_accuracy'].iloc[-1],
                'final_tesla_accuracy': uniform_df['tesla_accuracy'].iloc[-1],
                'computational_cost': self.computational_cost['uniform']
            },
            'pointwise_convergence': {
                'iterations': len(pointwise_df),
                'final_distance': pointwise_df['distance'].iloc[-1],
                'final_dr_accuracy': pointwise_df['dr_accuracy'].iloc[-1],
                'final_tesla_accuracy': pointwise_df['tesla_accuracy'].iloc[-1],
                'computational_cost': self.computational_cost['pointwise']
            },
            'comparison': {
                'iteration_reduction': len(uniform_df) - len(pointwise_df),
                'iteration_reduction_percent': (len(uniform_df) - len(pointwise_df)) / len(uniform_df) * 100 if len(uniform_df) > 0 else 0,
                'dr_accuracy_improvement': pointwise_df['dr_accuracy'].iloc[-1] - uniform_df['dr_accuracy'].iloc[-1],
                'tesla_accuracy_improvement': pointwise_df['tesla_accuracy'].iloc[-1] - uniform_df['tesla_accuracy'].iloc[-1],
                'computational_cost_increase': (self.computational_cost['pointwise'] / self.computational_cost['uniform']) - 1 if self.computational_cost['uniform'] > 0 else 0
            }
        }
        
        return result
    
    def visualize_results(self):
        """Generate visualizations of simulation results."""
        if not self.uniform_convergence_history or not self.pointwise_convergence_history:
            print("No simulation results to visualize. Run simulations first.")
            return
            
        # Convert histories to DataFrames
        uniform_df = pd.DataFrame(self.uniform_convergence_history)
        pointwise_df = pd.DataFrame(self.pointwise_convergence_history)
        
        # Adjust iterations for comparison if needed
        max_iter = max(uniform_df['iteration'].max(), pointwise_df['iteration'].max())
        uniform_df = uniform_df[uniform_df['iteration'] <= max_iter]
        pointwise_df = pointwise_df[pointwise_df['iteration'] <= max_iter]
        
        # 1. Overall distance convergence
        plt.figure(figsize=(15, 10))
        
        plt.subplot(2, 2, 1)
        plt.plot(uniform_df['iteration'], uniform_df['distance'], label='Uniform Convergence')
        plt.plot(pointwise_df['iteration'], pointwise_df['distance'], label='Pointwise Convergence')
        plt.xlabel('Iteration')
        plt.ylabel('Average Distance')
        plt.title('Convergence Comparison')
        plt.legend()
        plt.grid(True)
        
        # 2. Digital root accuracy
        plt.subplot(2, 2, 2)
        plt.plot(uniform_df['iteration'], uniform_df['dr_accuracy'], label='Uniform Convergence')
        plt.plot(pointwise_df['iteration'], pointwise_df['dr_accuracy'], label='Pointwise Convergence')
        plt.xlabel('Iteration')
        plt.ylabel('Digital Root Accuracy (%)')
        plt.title('Digital Root Preservation')
        plt.legend()
        plt.grid(True)
        
        # 3. Tesla node accuracy
        plt.subplot(2, 2, 3)
        plt.plot(uniform_df['iteration'], uniform_df['tesla_accuracy'], label='Uniform Convergence')
        plt.plot(pointwise_df['iteration'], pointwise_df['tesla_accuracy'], label='Pointwise Convergence')
        plt.xlabel('Iteration')
        plt.ylabel('Tesla Node Accuracy (%)')
        plt.title('Tesla Node (3-6-9) Preservation')
        plt.legend()
        plt.grid(True)
        
        # 4. Computational efficiency
        plt.subplot(2, 2, 4)
        methods = ['Uniform', 'Pointwise']
        times = [self.computational_cost['uniform'], self.computational_cost['pointwise']]
        plt.bar(methods, times)
        plt.ylabel('Computation Time (s)')
        plt.title('Computational Efficiency')
        
        plt.tight_layout()
        plt.savefig('pointwise_convergence_results/convergence_comparison.png')
        plt.close()
        
        # 5. Generate Tesla node convergence visualization if we have Tesla positions
        if self.tesla_positions and self.tesla_node_history:
            # Extract data for first few Tesla positions (up to 3)
            positions_to_show = min(3, len(self.tesla_positions))
            tesla_positions = self.tesla_positions[:positions_to_show]
            
            plt.figure(figsize=(15, 5 * positions_to_show))
            
            for idx, (i, j) in enumerate(tesla_positions):
                position_values = []
                position_drs = []
                
                # Extract values for this position over iterations
                for history_entry in self.tesla_node_history:
                    tesla_states = history_entry['tesla_states']
                    pos_key = f"{i},{j}"
                    if pos_key in tesla_states:
                        state = tesla_states[pos_key]
                        position_values.append(state['current_val'])
                        position_drs.append(state['current_dr'])
                
                # Plot value convergence
                plt.subplot(positions_to_show, 2, idx*2 + 1)
                plt.plot(position_values, label=f'Current Value')
                plt.axhline(y=self.target_state[i, j], color='r', linestyle='--', label='Target Value')
                plt.xlabel('Iteration')
                plt.ylabel('Value')
                plt.title(f'Value Convergence at Tesla Position ({i},{j})')
                plt.legend()
                plt.grid(True)
                
                # Plot digital root
                plt.subplot(positions_to_show, 2, idx*2 + 2)
                plt.plot(position_drs, label=f'Current Digital Root')
                plt.axhline(y=self._digital_root(self.target_state[i, j]), color='r', linestyle='--', label='Target Digital Root')
                plt.xlabel('Iteration')
                plt.ylabel('Digital Root')
                plt.title(f'Digital Root at Tesla Position ({i},{j})')
                plt.legend()
                plt.grid(True)
            
            plt.tight_layout()
            plt.savefig('pointwise_convergence_results/tesla_node_convergence.png')
            plt.close()
        
        print("Visualizations saved to the 'pointwise_convergence_results' directory")
        
    def save_results(self, filename='pointwise_convergence_results.json'):
        """Save simulation results to file."""
        results = self.analyze_results()
        
        # Add simulation parameters
        results['parameters'] = {
            'dimensions': self.dimensions,
            'learning_rate': self.base_learning_rate,
            'tesla_preservation': self.enable_tesla_preservation,
            'adaptive_resolution': self.enable_adaptive_resolution,
            'digital_root_emphasis': self.digital_root_emphasis,
            'epsilon': self.epsilon,
            'max_iterations': self.max_iterations
        }
        
        # Save to file
        filepath = os.path.join('pointwise_convergence_results', filename)
        with open(filepath, 'w') as f:
            json.dump(results, f, indent=2)
            
        print(f"Results saved to {filepath}")
        
        return results

def run_test_suite():
    """Run a comprehensive test suite with various configurations."""
    print("Running Pointwise Convergence Test Suite")
    
    # Test different dimension sizes
    dimension_tests = []
    for dim in [5, 9, 11]:
        print(f"\nTesting {dim}x{dim} dimensions:")
        simulator = PointwiseConvergenceSimulator(dimensions=dim)
        simulator.run_uniform_convergence_simulation()
        simulator.run_pointwise_convergence_simulation()
        results = simulator.analyze_results()
        simulator.visualize_results()
        simulator.save_results(f"results_dim_{dim}.json")
        dimension_tests.append({
            'dimensions': dim,
            'results': results
        })
    
    # Test with and without Tesla preservation
    tesla_tests = []
    for tesla_enabled in [True, False]:
        print(f"\nTesting Tesla preservation {'enabled' if tesla_enabled else 'disabled'}:")
        simulator = PointwiseConvergenceSimulator(enable_tesla_preservation=tesla_enabled)
        simulator.run_uniform_convergence_simulation()
        simulator.run_pointwise_convergence_simulation()
        results = simulator.analyze_results()
        simulator.visualize_results()
        simulator.save_results(f"results_tesla_{tesla_enabled}.json")
        tesla_tests.append({
            'tesla_enabled': tesla_enabled,
            'results': results
        })
    
    # Test with and without adaptive resolution
    adaptive_tests = []
    for adaptive_enabled in [True, False]:
        print(f"\nTesting adaptive resolution {'enabled' if adaptive_enabled else 'disabled'}:")
        simulator = PointwiseConvergenceSimulator(enable_adaptive_resolution=adaptive_enabled)
        simulator.run_uniform_convergence_simulation()
        simulator.run_pointwise_convergence_simulation()
        results = simulator.analyze_results()
        simulator.visualize_results()
        simulator.save_results(f"results_adaptive_{adaptive_enabled}.json")
        adaptive_tests.append({
            'adaptive_enabled': adaptive_enabled,
            'results': results
        })
    
    # Compile overall results
    overall_results = {
        'dimension_tests': dimension_tests,
        'tesla_tests': tesla_tests,
        'adaptive_tests': adaptive_tests,
        'timestamp': datetime.now().isoformat()
    }
    
    with open('pointwise_convergence_results/test_suite_results.json', 'w') as f:
        json.dump(overall_results, f, indent=2)
    
    print("\nTest suite completed. Results saved to pointwise_convergence_results/test_suite_results.json")
    return overall_results

def analyze_test_suite_results():
    """Analyze the results of the test suite and generate summary visualizations."""
    try:
        with open('pointwise_convergence_results/test_suite_results.json', 'r') as f:
            results = json.load(f)
    except FileNotFoundError:
        print("Test suite results not found. Run the test suite first.")
        return
    
    # Extract dimension test results
    dim_data = []
    for test in results['dimension_tests']:
        dim = test['dimensions']
        uniform_iters = test['results']['uniform_convergence']['iterations']
        pointwise_iters = test['results']['pointwise_convergence']['iterations']
        dr_improvement = test['results']['comparison']['dr_accuracy_improvement']
        tesla_improvement = test['results']['comparison']['tesla_accuracy_improvement']
        
        dim_data.append({
            'dimensions': dim,
            'uniform_iterations': uniform_iters,
            'pointwise_iterations': pointwise_iters,
            'dr_improvement': dr_improvement,
            'tesla_improvement': tesla_improvement
        })
    
    dim_df = pd.DataFrame(dim_data)
    
    # Extract Tesla preservation test results
    tesla_data = []
    for test in results['tesla_tests']:
        tesla_enabled = test['tesla_enabled']
        dr_improvement = test['results']['comparison']['dr_accuracy_improvement']
        tesla_improvement = test['results']['comparison']['tesla_accuracy_improvement']
        
        tesla_data.append({
            'tesla_enabled': 'Enabled' if tesla_enabled else 'Disabled',
            'dr_improvement': dr_improvement,
            'tesla_improvement': tesla_improvement
        })
    
    tesla_df = pd.DataFrame(tesla_data)
    
    # Extract adaptive resolution test results
    adaptive_data = []
    for test in results['adaptive_tests']:
        adaptive_enabled = test['adaptive_enabled']
        uniform_iters = test['results']['uniform_convergence']['iterations']
        pointwise_iters = test['results']['pointwise_convergence']['iterations']
        comp_cost = test['results']['comparison']['computational_cost_increase'] * 100
        
        adaptive_data.append({
            'adaptive_enabled': 'Enabled' if adaptive_enabled else 'Disabled',
            'uniform_iterations': uniform_iters,
            'pointwise_iterations': pointwise_iters,
            'computational_cost_increase': comp_cost
        })
    
    adaptive_df = pd.DataFrame(adaptive_data)
    
    # Create visualizations
    plt.figure(figsize=(15, 15))
    
    # 1. Dimension comparison - Iterations
    plt.subplot(3, 2, 1)
    plt.bar(dim_df['dimensions'].astype(str), dim_df['uniform_iterations'], label='Uniform')
    plt.bar(dim_df['dimensions'].astype(str), dim_df['pointwise_iterations'], alpha=0.7, label='Pointwise')
    plt.xlabel('Dimensions')
    plt.ylabel('Iterations to Converge')
    plt.title('Convergence Iterations by Dimension Size')
    plt.legend()
    
    # 2. Dimension comparison - Improvements
    plt.subplot(3, 2, 2)
    plt.bar(dim_df['dimensions'].astype(str), dim_df['dr_improvement'], label='Digital Root')
    plt.bar(dim_df['dimensions'].astype(str), dim_df['tesla_improvement'], alpha=0.7, label='Tesla Nodes')
    plt.xlabel('Dimensions')
    plt.ylabel('Accuracy Improvement (%)')
    plt.title('Accuracy Improvements by Dimension Size')
    plt.legend()
    
    # 3. Tesla preservation impact
    plt.subplot(3, 2, 3)
    plt.bar(tesla_df['tesla_enabled'], tesla_df['dr_improvement'], label='Digital Root')
    plt.bar(tesla_df['tesla_enabled'], tesla_df['tesla_improvement'], alpha=0.7, label='Tesla Nodes')
    plt.xlabel('Tesla Preservation')
    plt.ylabel('Accuracy Improvement (%)')
    plt.title('Impact of Tesla Preservation')
    plt.legend()
    
    # 4. Adaptive resolution - Iterations
    plt.subplot(3, 2, 4)
    plt.bar(adaptive_df['adaptive_enabled'], adaptive_df['uniform_iterations'], label='Uniform')
    plt.bar(adaptive_df['adaptive_enabled'], adaptive_df['pointwise_iterations'], alpha=0.7, label='Pointwise')
    plt.xlabel('Adaptive Resolution')
    plt.ylabel('Iterations to Converge')
    plt.title('Impact of Adaptive Resolution on Convergence')
    plt.legend()
    
    # 5. Adaptive resolution - Computational cost
    plt.subplot(3, 2, 5)
    plt.bar(adaptive_df['adaptive_enabled'], adaptive_df['computational_cost_increase'])
    plt.xlabel('Adaptive Resolution')
    plt.ylabel('Computational Cost Increase (%)')
    plt.title('Computational Overhead of Adaptive Resolution')
    
    # Add summary text
    plt.subplot(3, 2, 6)
    plt.axis('off')
    summary_text = (
        "POINTWISE CONVERGENCE SIMULATION SUMMARY\n\n"
        f"Test Date: {results['timestamp']}\n\n"
        f"Key Findings:\n"
        f"1. Average digital root improvement: {dim_df['dr_improvement'].mean():.2f}%\n"
        f"2. Average Tesla node improvement: {dim_df['tesla_improvement'].mean():.2f}%\n"
        f"3. Iteration reduction: {((dim_df['uniform_iterations'].mean() - dim_df['pointwise_iterations'].mean()) / dim_df['uniform_iterations'].mean() * 100):.2f}%\n"
        f"4. Tesla preservation impact: {tesla_df.loc[0, 'tesla_improvement'] - tesla_df.loc[1, 'tesla_improvement']:.2f}% improvement\n"
        f"5. Adaptive resolution adds {adaptive_df.loc[0, 'computational_cost_increase']:.2f}% computational cost\n"
        f"   but reduces iterations by {((adaptive_df.loc[1, 'pointwise_iterations'] - adaptive_df.loc[0, 'pointwise_iterations']) / adaptive_df.loc[1, 'pointwise_iterations'] * 100):.2f}%"
    )
    plt.text(0.05, 0.95, summary_text, fontsize=12, verticalalignment='top')
    
    plt.tight_layout()
    plt.savefig('pointwise_convergence_results/test_suite_summary.png')
    plt.close()
    
    print("Test suite analysis completed. Summary visualization saved to pointwise_convergence_results/test_suite_summary.png")
    
    # Generate text report
    avg_dr_improvement = dim_df['dr_improvement'].mean()
    avg_tesla_improvement = dim_df['tesla_improvement'].mean()
    uniform_mean = dim_df['uniform_iterations'].mean()
    pointwise_mean = dim_df['pointwise_iterations'].mean()
    iteration_reduction_pct = ((uniform_mean - pointwise_mean) / uniform_mean * 100) if uniform_mean > 0 else 0
    tesla_improvement_diff = tesla_df.loc[0, 'tesla_improvement'] - tesla_df.loc[1, 'tesla_improvement']
    adaptive_cost_increase = adaptive_df.loc[0, 'computational_cost_increase']
    adaptive_iter_reduction = ((adaptive_df.loc[1, 'pointwise_iterations'] - adaptive_df.loc[0, 'pointwise_iterations']) / adaptive_df.loc[1, 'pointwise_iterations'] * 100) if adaptive_df.loc[1, 'pointwise_iterations'] > 0 else 0
    
    report = f"""
    # Pointwise Convergence Test Suite Report
    
    Test Date: {results['timestamp']}
    
    ## Summary of Findings
    
    1. **Digital Root Preservation**: Pointwise convergence improved digital root preservation by an average of {avg_dr_improvement:.2f}%.
    
    2. **Tesla Node Stability**: Tesla nodes (3,6,9) showed {avg_tesla_improvement:.2f}% higher accuracy with pointwise convergence.
    
    3. **Convergence Speed**: Pointwise convergence required {iteration_reduction_pct:.2f}% fewer iterations to reach the target state.
    
    4. **Tesla Preservation Impact**: Enabling special Tesla node handling improved accuracy by {tesla_improvement_diff:.2f}%.
    
    5. **Adaptive Resolution Trade-off**: Adaptive temporal resolution adds {adaptive_cost_increase:.2f}% computational overhead but reduces required iterations by {adaptive_iter_reduction:.2f}%.
    
    ## Dimension Impact Analysis
    
    | Dimensions | Iteration Reduction | Digital Root Improvement | Tesla Node Improvement |
    |------------|--------------------|--------------------------|-----------------------|
    """ + dim_df.apply(lambda row: f"| {row['dimensions']} | {((row['uniform_iterations'] - row['pointwise_iterations']) / row['uniform_iterations'] * 100):.2f}% | {row['dr_improvement']:.2f}% | {row['tesla_improvement']:.2f}% |", axis=1).str.cat(sep='\n') + """
    
    ## Recommended Configuration
    
    Based on these results, the optimal configuration for implementing pointwise convergence in our system is:
    
    1. Use a **9-dimensional** fractal space (optimal balance of accuracy and computational cost)
    2. **Enable Tesla preservation** for maximum digital root stability
    3. **Enable adaptive resolution** for dimensional boundaries and transition zones
    4. Use a moderate learning rate of **0.01** with annealing over iterations
    
    The implementation should focus on digital root preservation at Tesla nodes while allowing more aggressive convergence for non-Tesla positions.
    """
    
    with open('pointwise_convergence_results/test_suite_report.md', 'w') as f:
        f.write(report)
    
    print("Detailed report saved to pointwise_convergence_results/test_suite_report.md")
    
    return {
        'dim_data': dim_data,
        'tesla_data': tesla_data,
        'adaptive_data': adaptive_data
    }

def main():
    """Run a basic demonstration of the pointwise convergence simulation."""
    print("\n=== Pointwise Convergence Simulation Framework ===\n")
    
    # Create simulator with default parameters
    simulator = PointwiseConvergenceSimulator()
    
    # Run both simulations
    simulator.run_uniform_convergence_simulation()
    simulator.run_pointwise_convergence_simulation()
    
    # Analyze and visualize results
    results = simulator.analyze_results()
    simulator.visualize_results()
    simulator.save_results()
    
    # Print key findings
    print("\n=== Key Findings ===\n")
    
    # Improvement in convergence speed
    iter_reduction = results['comparison']['iteration_reduction']
    iter_reduction_pct = results['comparison']['iteration_reduction_percent']
    print(f"Convergence Speed: Pointwise approach required {iter_reduction} fewer iterations ({iter_reduction_pct:.2f}% reduction)")
    
    # Improvement in digital root accuracy
    dr_improvement = results['comparison']['dr_accuracy_improvement']
    print(f"Digital Root Preservation: {dr_improvement:.2f}% improvement with pointwise approach")
    
    # Improvement in Tesla node accuracy
    tesla_improvement = results['comparison']['tesla_accuracy_improvement']
    print(f"Tesla Node Stability: {tesla_improvement:.2f}% improvement with pointwise approach")
    
    # Computational cost
    cost_increase = results['comparison']['computational_cost_increase'] * 100
    print(f"Computational Cost: {cost_increase:.2f}% increase with pointwise approach")
    
    # Final recommendation
    print("\n=== Recommendation ===\n")
    if iter_reduction_pct > 20 and dr_improvement > 10:
        print("RECOMMENDED: Implement pointwise convergence for significant improvements in accuracy and convergence speed.")
    elif iter_reduction_pct > 10 or dr_improvement > 5:
        print("CONDITIONALLY RECOMMENDED: Consider implementing pointwise convergence for moderate improvements.")
    else:
        print("NOT RECOMMENDED: Current uniform approach is sufficient; pointwise improvements do not justify computational cost.")
    
    print("\nDetailed results and visualizations saved to the 'pointwise_convergence_results' directory.")

if __name__ == "__main__":
    main()
    
    # Uncomment to run the full test suite
    # run_test_suite()
    # analyze_test_suite_results()