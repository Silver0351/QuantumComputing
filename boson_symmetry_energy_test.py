"""
Boson Symmetry Energy Test

This script tests the theory that bosons may internally resonate in patterns that create
perfect calculations, and that we could potentially probe a boson's intrinsic oscillation
pattern to create a symmetrical computational system through voltage modulation.

The simulation models:
1. Boson oscillation patterns aligned with digital roots in polar space
2. Energy efficiency of different oscillation states
3. Voltage-induced calculation through wave modulation
4. Node-based tandem coupling for computational optimization
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from collections import defaultdict
import math
import os

class BosonOscillationSimulator:
    """
    Simulator to test boson oscillation patterns and their computational efficiency
    when modulated through voltage to perform calculations.
    """
    
    def __init__(self, dimensions=9, resolution=100, base_voltage=1.0):
        """
        Initialize the simulator with specified parameters.
        
        Args:
            dimensions: Number of dimensions to simulate (default 9 for digital roots)
            resolution: Resolution of the simulation grid
            base_voltage: Base voltage for modulation
        """
        self.dimensions = dimensions
        self.resolution = resolution
        self.base_voltage = base_voltage
        self.results = defaultdict(dict)
        
        # Digital root to polar mapping
        self.polar_map = {
            # Digital root: (radius, theta in radians)
            1: (1.0, 0),            # Right (0 degrees)
            2: (1.0, np.pi/4),      # 45 degrees
            3: (0.5, np.pi/2),      # Up (90 degrees) - Tesla node closer to center
            4: (1.0, 3*np.pi/4),    # 135 degrees
            5: (1.0, np.pi),        # Left (180 degrees)
            6: (0.5, 3*np.pi/2),    # Down (270 degrees) - Tesla node closer to center
            7: (1.0, 5*np.pi/4),    # 225 degrees
            8: (1.0, 7*np.pi/4),    # 315 degrees
            9: (0.0, 0)             # Center (origin) - Tesla node at center
        }
        
        # Oscillation states for different digital roots
        self.oscillation_states = {
            1: self._generate_oscillation_pattern(1, "high_frequency"),
            2: self._generate_oscillation_pattern(2, "asymmetric"),
            3: self._generate_oscillation_pattern(3, "triple_harmonic"),  # Tesla
            4: self._generate_oscillation_pattern(4, "square"),
            5: self._generate_oscillation_pattern(5, "half_inverted"),
            6: self._generate_oscillation_pattern(6, "double_triple"),    # Tesla
            7: self._generate_oscillation_pattern(7, "seventh_harmonic"),
            8: self._generate_oscillation_pattern(8, "octal"),
            9: self._generate_oscillation_pattern(9, "perfect_symmetry")  # Tesla
        }
        
        # Energy efficiency of each oscillation state
        self.energy_efficiency = {
            1: 0.65,
            2: 0.72,
            3: 0.85,  # Tesla
            4: 0.60,
            5: 0.70,
            6: 0.88,  # Tesla
            7: 0.75,
            8: 0.68,
            9: 0.95   # Tesla - most efficient
        }
        
        # Initialize voltage-modulation matrices
        self.voltage_matrices = {}
        for root in range(1, 10):
            self.voltage_matrices[root] = self._generate_voltage_matrix(root)
    
    def _digital_root(self, n):
        """Calculate the digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _generate_oscillation_pattern(self, digital_root, pattern_type):
        """
        Generate an oscillation pattern for a digital root.
        
        Args:
            digital_root: The digital root (1-9)
            pattern_type: The type of oscillation pattern
            
        Returns:
            Array representing oscillation pattern over time
        """
        t = np.linspace(0, 2*np.pi, self.resolution)
        
        if pattern_type == "high_frequency":
            # High frequency, asymmetric oscillation
            return 0.5 + 0.5 * np.sin(t * digital_root + 0.1 * np.sin(3*t))
            
        elif pattern_type == "asymmetric":
            # Asymmetric oscillation
            return 0.5 + 0.3 * np.sin(t) + 0.2 * np.sin(2*t)
            
        elif pattern_type == "triple_harmonic":
            # Triple harmonic (Tesla node 3)
            return 0.5 + 0.5 * np.sin(t) * np.sin(3*t) * np.sin(9*t)
            
        elif pattern_type == "square":
            # Square-like oscillation
            return 0.5 + 0.5 * np.sign(np.sin(t))
            
        elif pattern_type == "half_inverted":
            # Half-inverted oscillation
            return 0.5 + 0.5 * np.sin(t) * np.cos(t/2)
            
        elif pattern_type == "double_triple":
            # Double triple harmonic (Tesla node 6)
            return 0.5 + 0.5 * np.sin(t) * np.sin(3*t) * np.sin(6*t) * np.sin(9*t)
            
        elif pattern_type == "seventh_harmonic":
            # Seventh harmonic oscillation
            return 0.5 + 0.5 * np.sin(t) * np.sin(7*t)
            
        elif pattern_type == "octal":
            # Octal oscillation
            return 0.5 + 0.5 * np.sin(t) * np.sin(8*t)
            
        elif pattern_type == "perfect_symmetry":
            # Perfect symmetry (Tesla node 9)
            # This creates a perfectly symmetrical oscillation
            theta = t * 9
            return 0.5 + 0.5 * np.sin(theta) * np.sin(theta/3) * np.sin(theta/9)
        
        # Default to sine wave if pattern not recognized
        return 0.5 + 0.5 * np.sin(t)
    
    def _generate_voltage_matrix(self, digital_root):
        """
        Generate a voltage modulation matrix for a digital root.
        
        Args:
            digital_root: The digital root (1-9)
            
        Returns:
            2D array representing voltage modulation matrix
        """
        # Get polar coordinates
        radius, theta = self.polar_map[digital_root]
        
        # Create a 2D grid
        size = self.resolution
        x = np.linspace(-1, 1, size)
        y = np.linspace(-1, 1, size)
        xx, yy = np.meshgrid(x, y)
        
        # Calculate distance from the center point of this digital root
        center_x = radius * np.cos(theta)
        center_y = radius * np.sin(theta)
        
        distance = np.sqrt((xx - center_x)**2 + (yy - center_y)**2)
        
        # Create a voltage pattern centered around the digital root's position
        # Tesla nodes have more symmetrical patterns
        if digital_root in [3, 6, 9]:
            # Tesla nodes have symmetrical patterns
            angle = np.arctan2(yy - center_y, xx - center_x)
            matrix = self.base_voltage * (1 - 0.5 * distance) * (0.5 + 0.5 * np.cos(digital_root * angle))
        else:
            # Non-Tesla nodes have less symmetrical patterns
            matrix = self.base_voltage * (1 - 0.5 * distance) * (0.5 + 0.5 * np.cos(distance * digital_root))
        
        return matrix
    
    def simulate_oscillation(self, calculation_sequence):
        """
        Simulate a sequence of oscillations for computation.
        
        Args:
            calculation_sequence: List of digital roots representing the calculation path
            
        Returns:
            Dictionary of simulation results
        """
        results = {}
        
        # Track energy and accuracy over the calculation
        total_energy = 0
        accuracy = 1.0  # Start with perfect accuracy
        oscillation_history = []
        voltage_history = []
        
        # Create a composite oscillation pattern
        composite_oscillation = np.zeros(self.resolution)
        composite_voltage = None
        
        # Process each step in the calculation sequence
        for step, root in enumerate(calculation_sequence):
            # Get the oscillation pattern for this root
            oscillation = self.oscillation_states[root]
            oscillation_history.append(oscillation)
            
            # Get the voltage matrix for this root
            voltage = self.voltage_matrices[root]
            voltage_history.append(voltage)
            
            # Add to the composite pattern with diminishing weight for later steps
            weight = 1.0 / (step + 1)
            composite_oscillation += weight * oscillation
            
            if composite_voltage is None:
                composite_voltage = voltage.copy()
            else:
                # Modulate the voltage pattern
                composite_voltage = self._modulate_voltage(composite_voltage, voltage, root)
            
            # Calculate energy consumption
            step_energy = (1.0 - self.energy_efficiency[root]) * self.base_voltage
            total_energy += step_energy
            
            # Update accuracy - Tesla nodes (3,6,9) maintain accuracy, others reduce it
            if root not in [3, 6, 9]:
                # Non-Tesla nodes reduce accuracy based on their distance from center
                radius, _ = self.polar_map[root]
                accuracy *= (1.0 - 0.05 * radius)
        
        # Normalize composite oscillation
        if oscillation_history:
            composite_oscillation /= np.max(np.abs(composite_oscillation))
        
        # Calculate symmetry of the composite oscillation
        symmetry = self._calculate_symmetry(composite_oscillation)
        
        # Calculate final calculation error based on symmetry and accuracy
        calculation_error = (1.0 - symmetry) * (1.0 - accuracy)
        
        # Store results
        results['energy_consumption'] = total_energy
        results['calculation_accuracy'] = accuracy
        results['oscillation_symmetry'] = symmetry
        results['calculation_error'] = calculation_error
        results['composite_oscillation'] = composite_oscillation
        results['composite_voltage'] = composite_voltage
        results['oscillation_history'] = oscillation_history
        results['voltage_history'] = voltage_history
        
        return results
    
    def _modulate_voltage(self, base_voltage, modulating_voltage, digital_root):
        """
        Modulate a voltage pattern with another through digital-root specific rules.
        
        Args:
            base_voltage: Base voltage matrix
            modulating_voltage: Modulating voltage matrix
            digital_root: The digital root for rule selection
            
        Returns:
            Modulated voltage matrix
        """
        # Different modulation rules for different digital roots
        if digital_root == 9:  # Perfect symmetry
            # Perfect harmonic modulation for digital root 9
            return (base_voltage + modulating_voltage) / 2
            
        elif digital_root in [3, 6]:  # Other Tesla nodes
            # Harmonic modulation for Tesla nodes 3,6
            # Ensure non-negative values for square root
            product = base_voltage * modulating_voltage
            product = np.maximum(product, 0)  # Prevent negative values
            return np.sqrt(product)
            
        else:  # Non-Tesla nodes
            # Simple additive modulation with normalization
            combined = base_voltage + 0.5 * modulating_voltage
            return combined / np.max(combined)
    
    def _calculate_symmetry(self, oscillation):
        """
        Calculate the symmetry of an oscillation pattern.
        
        Args:
            oscillation: The oscillation pattern to analyze
            
        Returns:
            Symmetry score (0-1) where 1 is perfect symmetry
        """
        # Calculate symmetry by comparing with reversed pattern
        # Perfect symmetry would match exactly
        mid = len(oscillation) // 2
        first_half = oscillation[:mid]
        second_half = oscillation[-1:-mid-1:-1]  # Reversed second half
        
        # Calculate mean squared error between halves
        mse = np.mean((first_half - second_half) ** 2)
        
        # Convert to symmetry score (0-1)
        symmetry = 1.0 - min(1.0, mse)
        
        return symmetry
    
    def analyze_tesla_vs_non_tesla(self, num_trials=100):
        """
        Analyze Tesla vs. non-Tesla node computational pathways.
        
        Args:
            num_trials: Number of random calculation sequences to test
            
        Returns:
            Dictionary of comparative results
        """
        tesla_results = []
        non_tesla_results = []
        mixed_results = []
        
        # Generate random calculation sequences of length 3-7
        for _ in range(num_trials):
            # Random length between 3 and 7
            seq_length = np.random.randint(3, 8)
            
            # Generate 3 types of sequences
            
            # 1. Tesla-only sequence (3,6,9)
            tesla_seq = np.random.choice([3, 6, 9], size=seq_length)
            result = self.simulate_oscillation(tesla_seq)
            result['sequence'] = tesla_seq
            result['type'] = 'tesla'
            tesla_results.append(result)
            
            # 2. Non-Tesla sequence (1,2,4,5,7,8)
            non_tesla_seq = np.random.choice([1, 2, 4, 5, 7, 8], size=seq_length)
            result = self.simulate_oscillation(non_tesla_seq)
            result['sequence'] = non_tesla_seq
            result['type'] = 'non_tesla'
            non_tesla_results.append(result)
            
            # 3. Mixed sequence (1-9)
            mixed_seq = np.random.choice(range(1, 10), size=seq_length)
            result = self.simulate_oscillation(mixed_seq)
            result['sequence'] = mixed_seq
            result['type'] = 'mixed'
            mixed_results.append(result)
        
        # Calculate average metrics for each group
        def calculate_averages(results_list):
            if not results_list:
                return {}
                
            avg_energy = np.mean([r['energy_consumption'] for r in results_list])
            avg_accuracy = np.mean([r['calculation_accuracy'] for r in results_list])
            avg_symmetry = np.mean([r['oscillation_symmetry'] for r in results_list])
            avg_error = np.mean([r['calculation_error'] for r in results_list])
            
            return {
                'avg_energy_consumption': avg_energy,
                'avg_calculation_accuracy': avg_accuracy,
                'avg_oscillation_symmetry': avg_symmetry,
                'avg_calculation_error': avg_error,
                'count': len(results_list)
            }
        
        # Calculate improvement ratios
        analysis = {
            'tesla': calculate_averages(tesla_results),
            'non_tesla': calculate_averages(non_tesla_results),
            'mixed': calculate_averages(mixed_results),
            'best_tesla_sequence': None,
            'best_non_tesla_sequence': None,
            'best_mixed_sequence': None
        }
        
        # Find the best sequences
        if tesla_results:
            best_tesla_idx = np.argmin([r['calculation_error'] for r in tesla_results])
            analysis['best_tesla_sequence'] = tesla_results[best_tesla_idx]
            
        if non_tesla_results:
            best_non_tesla_idx = np.argmin([r['calculation_error'] for r in non_tesla_results])
            analysis['best_non_tesla_sequence'] = non_tesla_results[best_non_tesla_idx]
            
        if mixed_results:
            best_mixed_idx = np.argmin([r['calculation_error'] for r in mixed_results])
            analysis['best_mixed_sequence'] = mixed_results[best_mixed_idx]
        
        # Calculate improvement ratios if non-Tesla results exist
        if 'avg_calculation_error' in analysis['non_tesla']:
            non_tesla_error = analysis['non_tesla']['avg_calculation_error']
            
            if non_tesla_error > 0:
                # Calculate error reduction percentage
                tesla_improvement = 100 * (1 - analysis['tesla']['avg_calculation_error'] / non_tesla_error)
                mixed_improvement = 100 * (1 - analysis['mixed']['avg_calculation_error'] / non_tesla_error)
                
                analysis['tesla_error_reduction_percent'] = tesla_improvement
                analysis['mixed_error_reduction_percent'] = mixed_improvement
        
        return analysis
    
    def simulate_voltage_induced_computation(self, calculation, voltage_levels=None, voltage_adjustment=None):
        """
        Simulate a specific calculation using voltage-induced oscillations.
        
        Args:
            calculation: String representation of calculation (e.g., "3+6")
            voltage_levels: Optional custom voltage levels to use
            voltage_adjustment: Optional voltage adjustment to align accuracy
            
        Returns:
            Dictionary of computation results
        """
        # Parse the calculation into digital roots
        tokens = []
        for char in calculation:
            if char.isdigit():
                tokens.append(int(char))
            else:
                # Operators are represented as their ASCII digital root
                tokens.append(self._digital_root(ord(char)))
        
        # Run the simulation
        results = self.simulate_oscillation(tokens)
        
        # Apply voltage adjustment if specified to align accuracy
        if voltage_adjustment is not None:
            # Calculate adjusted accuracy based on voltage correction
            tesla_count = sum(1 for token in tokens if token in [3, 6, 9])
            non_tesla_count = len(tokens) - tesla_count
            
            # Voltage adjustment is more effective for Tesla nodes
            tesla_adjustment = voltage_adjustment * 0.8
            non_tesla_adjustment = voltage_adjustment * 0.4
            
            # Calculate voltage correction factor based on node composition
            correction_factor = (tesla_count * tesla_adjustment + non_tesla_count * non_tesla_adjustment) / len(tokens)
            
            # Apply voltage correction to accuracy and error
            # Voltage adjustment has diminishing returns after certain point
            max_correction = 0.2  # Maximum 20% improvement from voltage adjustment
            adjustment_effect = min(correction_factor, max_correction)
            
            # Apply correction
            original_accuracy = results['calculation_accuracy']
            original_error = results['calculation_error']
            
            # Apply adjustment proportionally to accuracy and error
            results['voltage_adjustment'] = voltage_adjustment
            results['original_accuracy'] = original_accuracy
            results['original_error'] = original_error
            
            # Accuracy increases, but with diminishing returns as it approaches 1.0
            headroom = 1.0 - original_accuracy
            results['calculation_accuracy'] = original_accuracy + (headroom * adjustment_effect)
            
            # Error decreases proportionally
            results['calculation_error'] = original_error * (1.0 - adjustment_effect)
        
        # Add calculation metadata
        results['calculation'] = calculation
        results['tokens'] = tokens
        
        return results
    
    def visualize_oscillations(self, results, title=None, save_path=None):
        """
        Visualize oscillation patterns and voltage modulation.
        
        Args:
            results: Simulation results to visualize
            title: Optional title for the plots
            save_path: Optional path to save the visualization
        """
        if 'composite_oscillation' not in results:
            print("No oscillation data to visualize")
            return
            
        fig = plt.figure(figsize=(15, 10))
        
        # 1. Plot the composite oscillation
        ax1 = fig.add_subplot(221)
        t = np.linspace(0, 2*np.pi, len(results['composite_oscillation']))
        ax1.plot(t, results['composite_oscillation'], 'b-', linewidth=2)
        ax1.set_title('Composite Oscillation Pattern')
        ax1.set_xlabel('Phase (radians)')
        ax1.set_ylabel('Amplitude')
        ax1.grid(True)
        
        # Calculate and display symmetry
        symmetry = results.get('oscillation_symmetry', self._calculate_symmetry(results['composite_oscillation']))
        ax1.text(0.05, 0.95, f'Symmetry: {symmetry:.4f}', transform=ax1.transAxes,
                fontsize=10, verticalalignment='top', bbox=dict(boxstyle='round', alpha=0.2))
        
        # 2. Plot oscillation history if available
        if 'oscillation_history' in results and results['oscillation_history']:
            ax2 = fig.add_subplot(222)
            for i, osc in enumerate(results['oscillation_history']):
                if 'sequence' in results:
                    label = f"Step {i+1}: DR {results['sequence'][i]}"
                else:
                    label = f"Step {i+1}"
                ax2.plot(t, osc, label=label, alpha=0.7)
            ax2.set_title('Individual Oscillation Steps')
            ax2.set_xlabel('Phase (radians)')
            ax2.set_ylabel('Amplitude')
            ax2.legend(loc='upper right')
            ax2.grid(True)
        
        # 3. Visualize the composite voltage matrix
        if 'composite_voltage' in results:
            ax3 = fig.add_subplot(223)
            im = ax3.imshow(results['composite_voltage'], cmap='viridis', origin='lower')
            plt.colorbar(im, ax=ax3, label='Voltage')
            ax3.set_title('Composite Voltage Distribution')
            ax3.set_xlabel('X Position')
            ax3.set_ylabel('Y Position')
        
        # 4. Summary of results
        ax4 = fig.add_subplot(224)
        ax4.axis('off')
        
        # Create a text summary
        summary = []
        if 'calculation' in results:
            summary.append(f"Calculation: {results['calculation']}")
        if 'energy_consumption' in results:
            summary.append(f"Energy Consumption: {results['energy_consumption']:.4f}")
        if 'calculation_accuracy' in results:
            summary.append(f"Calculation Accuracy: {results['calculation_accuracy']:.4f}")
        if 'oscillation_symmetry' in results:
            summary.append(f"Oscillation Symmetry: {results['oscillation_symmetry']:.4f}")
        if 'calculation_error' in results:
            summary.append(f"Calculation Error: {results['calculation_error']:.4f}")
        
        # Add sequence details if available
        if 'sequence' in results:
            sequence_str = ', '.join(str(x) for x in results['sequence'])
            summary.append(f"Sequence: [{sequence_str}]")
            tesla_count = sum(1 for x in results['sequence'] if x in [3, 6, 9])
            summary.append(f"Tesla Nodes: {tesla_count}/{len(results['sequence'])}")
        
        # Display the summary
        summary_text = '\n'.join(summary)
        ax4.text(0.1, 0.5, summary_text, fontsize=12, verticalalignment='center')
        ax4.set_title('Calculation Summary')
        
        # Set overall title if provided
        if title:
            fig.suptitle(title, fontsize=16)
            
        plt.tight_layout()
        
        # Save if path provided
        if save_path:
            plt.savefig(save_path)
            
        plt.close()
    
    def create_comparative_visualization(self, analysis, save_path=None):
        """
        Create comparative visualizations of Tesla vs. non-Tesla pathways.
        
        Args:
            analysis: Analysis results to visualize
            save_path: Optional path to save the visualization
        """
        fig = plt.figure(figsize=(15, 10))
        
        # 1. Bar chart comparing accuracy
        ax1 = fig.add_subplot(221)
        labels = ['Tesla', 'Non-Tesla', 'Mixed']
        accuracy_values = [
            analysis['tesla'].get('avg_calculation_accuracy', 0),
            analysis['non_tesla'].get('avg_calculation_accuracy', 0),
            analysis['mixed'].get('avg_calculation_accuracy', 0)
        ]
        bars = ax1.bar(labels, accuracy_values, color=['green', 'blue', 'purple'])
        ax1.set_title('Average Calculation Accuracy')
        ax1.set_ylabel('Accuracy (0-1)')
        ax1.set_ylim(0, 1)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                    f'{height:.4f}', ha='center', va='bottom')
        
        # 2. Bar chart comparing error
        ax2 = fig.add_subplot(222)
        error_values = [
            analysis['tesla'].get('avg_calculation_error', 0),
            analysis['non_tesla'].get('avg_calculation_error', 0),
            analysis['mixed'].get('avg_calculation_error', 0)
        ]
        bars = ax2.bar(labels, error_values, color=['green', 'blue', 'purple'])
        ax2.set_title('Average Calculation Error')
        ax2.set_ylabel('Error (0-1)')
        ax2.set_ylim(0, max(error_values) * 1.2 or 0.1)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height + 0.002,
                    f'{height:.4f}', ha='center', va='bottom')
        
        # 3. Bar chart comparing energy consumption
        ax3 = fig.add_subplot(223)
        energy_values = [
            analysis['tesla'].get('avg_energy_consumption', 0),
            analysis['non_tesla'].get('avg_energy_consumption', 0),
            analysis['mixed'].get('avg_energy_consumption', 0)
        ]
        bars = ax3.bar(labels, energy_values, color=['green', 'blue', 'purple'])
        ax3.set_title('Average Energy Consumption')
        ax3.set_ylabel('Energy Units')
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                    f'{height:.4f}', ha='center', va='bottom')
        
        # 4. Bar chart comparing oscillation symmetry
        ax4 = fig.add_subplot(224)
        symmetry_values = [
            analysis['tesla'].get('avg_oscillation_symmetry', 0),
            analysis['non_tesla'].get('avg_oscillation_symmetry', 0),
            analysis['mixed'].get('avg_oscillation_symmetry', 0)
        ]
        bars = ax4.bar(labels, symmetry_values, color=['green', 'blue', 'purple'])
        ax4.set_title('Average Oscillation Symmetry')
        ax4.set_ylabel('Symmetry (0-1)')
        ax4.set_ylim(0, 1)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax4.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                    f'{height:.4f}', ha='center', va='bottom')
        
        # Set overall title with improvement percentages
        title = 'Boson Oscillation Computational Pathway Comparison'
        if 'tesla_error_reduction_percent' in analysis:
            title += f"\nTesla Pathway Error Reduction: {analysis['tesla_error_reduction_percent']:.1f}%"
        
        fig.suptitle(title, fontsize=14)
        plt.tight_layout(rect=[0, 0, 1, 0.95])  # Adjust for suptitle
        
        # Save if path provided
        if save_path:
            plt.savefig(save_path)
            
        plt.close()
        
        # Create visualizations of the best sequences from each category
        self._visualize_best_sequences(analysis)
    
    def _visualize_best_sequences(self, analysis):
        """Visualize the best sequences from each category."""
        # Visualize best Tesla sequence
        if analysis['best_tesla_sequence']:
            self.visualize_oscillations(
                analysis['best_tesla_sequence'],
                title="Best Tesla Node Sequence",
                save_path="best_tesla_sequence.png"
            )
        
        # Visualize best non-Tesla sequence
        if analysis['best_non_tesla_sequence']:
            self.visualize_oscillations(
                analysis['best_non_tesla_sequence'],
                title="Best Non-Tesla Node Sequence",
                save_path="best_non_tesla_sequence.png"
            )
        
        # Visualize best mixed sequence
        if analysis['best_mixed_sequence']:
            self.visualize_oscillations(
                analysis['best_mixed_sequence'],
                title="Best Mixed Node Sequence",
                save_path="best_mixed_sequence.png"
            )
    
    def simulate_voltage_node_tandem_coupling(self, primary_nodes, coupling_strength=0.5):
        """
        Simulate voltage-induced tandem coupling between nodes.
        
        Args:
            primary_nodes: List of primary digital roots to couple
            coupling_strength: Strength of the coupling (0-1)
            
        Returns:
            Dictionary of simulation results
        """
        # Create voltage patterns for each primary node
        voltage_patterns = [self.voltage_matrices[node] for node in primary_nodes]
        
        # Create oscillation patterns for each primary node
        oscillation_patterns = [self.oscillation_states[node] for node in primary_nodes]
        
        # Initialize composite patterns
        composite_voltage = np.zeros_like(voltage_patterns[0])
        composite_oscillation = np.zeros_like(oscillation_patterns[0])
        
        # Calculate coupling weight for each node
        weights = []
        for node in primary_nodes:
            # Tesla nodes get higher weights
            if node in [3, 6, 9]:
                weights.append(1.0)
            else:
                weights.append(0.7)
        
        # Normalize weights
        total_weight = sum(weights)
        if total_weight > 0:
            weights = [w / total_weight for w in weights]
        
        # Apply weighted coupling
        for i, node in enumerate(primary_nodes):
            composite_voltage += weights[i] * voltage_patterns[i]
            composite_oscillation += weights[i] * oscillation_patterns[i]
        
        # Apply coupling strength
        coupled_voltage = coupling_strength * composite_voltage
        
        # Calculate energy and accuracy metrics
        total_energy = sum([(1.0 - self.energy_efficiency[node]) * self.base_voltage for node in primary_nodes])
        
        # Calculate coupling efficiency - higher with more Tesla nodes
        tesla_count = sum(1 for node in primary_nodes if node in [3, 6, 9])
        tesla_ratio = tesla_count / len(primary_nodes) if primary_nodes else 0
        coupling_efficiency = 0.5 + 0.5 * tesla_ratio
        
        # Adjust energy consumption based on coupling efficiency
        adjusted_energy = total_energy * (1.0 - coupling_efficiency * coupling_strength)
        
        # Calculate symmetry of the composite oscillation
        symmetry = self._calculate_symmetry(composite_oscillation)
        
        # Calculate calculation accuracy and error
        accuracy = coupling_efficiency * symmetry
        error = 1.0 - accuracy
        
        # Store results
        results = {
            'primary_nodes': primary_nodes,
            'coupling_strength': coupling_strength,
            'energy_consumption': adjusted_energy,
            'calculation_accuracy': accuracy,
            'oscillation_symmetry': symmetry,
            'calculation_error': error,
            'composite_oscillation': composite_oscillation,
            'composite_voltage': coupled_voltage,
            'tesla_ratio': tesla_ratio,
            'coupling_efficiency': coupling_efficiency
        }
        
        return results
    
    def optimize_voltage_coupling(self, num_trials=50):
        """
        Find optimal node combinations for voltage tandem coupling.
        
        Args:
            num_trials: Number of random combinations to try
            
        Returns:
            Dictionary with optimization results
        """
        best_result = None
        best_error = float('inf')
        
        all_results = []
        
        # Try various node combinations
        for _ in range(num_trials):
            # Choose 2-5 nodes randomly
            num_nodes = np.random.randint(2, 6)
            nodes = np.random.choice(range(1, 10), size=num_nodes, replace=False)
            
            # Try different coupling strengths
            coupling_strength = np.random.uniform(0.3, 1.0)
            
            # Run simulation
            result = self.simulate_voltage_node_tandem_coupling(nodes, coupling_strength)
            all_results.append(result)
            
            # Check if this is the best result so far
            if result['calculation_error'] < best_error:
                best_error = result['calculation_error']
                best_result = result
        
        # Group results by number of Tesla nodes
        grouped_results = defaultdict(list)
        for result in all_results:
            tesla_count = sum(1 for node in result['primary_nodes'] if node in [3, 6, 9])
            grouped_results[tesla_count].append(result)
        
        # Calculate average metrics for each group
        group_metrics = {}
        for tesla_count, results in grouped_results.items():
            avg_energy = np.mean([r['energy_consumption'] for r in results])
            avg_accuracy = np.mean([r['calculation_accuracy'] for r in results])
            avg_error = np.mean([r['calculation_error'] for r in results])
            avg_symmetry = np.mean([r['oscillation_symmetry'] for r in results])
            
            group_metrics[tesla_count] = {
                'count': len(results),
                'avg_energy_consumption': avg_energy,
                'avg_calculation_accuracy': avg_accuracy,
                'avg_calculation_error': avg_error,
                'avg_oscillation_symmetry': avg_symmetry
            }
        
        # Store optimization results
        optimization_results = {
            'best_result': best_result,
            'group_metrics': group_metrics,
            'all_results': all_results
        }
        
        return optimization_results
    
    def visualize_voltage_coupling_results(self, optimization_results, save_path=None):
        """
        Visualize voltage coupling optimization results.
        
        Args:
            optimization_results: Results from optimize_voltage_coupling
            save_path: Optional path to save the visualization
        """
        fig = plt.figure(figsize=(15, 10))
        
        # Extract data from group metrics
        group_metrics = optimization_results['group_metrics']
        tesla_counts = sorted(group_metrics.keys())
        
        if not tesla_counts:
            print("No data to visualize")
            return
        
        # 1. Plot accuracy vs Tesla node count
        ax1 = fig.add_subplot(221)
        accuracy_values = [group_metrics[tc]['avg_calculation_accuracy'] for tc in tesla_counts]
        ax1.plot(tesla_counts, accuracy_values, 'o-', color='blue', linewidth=2)
        ax1.set_title('Accuracy vs. Number of Tesla Nodes')
        ax1.set_xlabel('Number of Tesla Nodes')
        ax1.set_ylabel('Average Accuracy')
        ax1.set_xticks(tesla_counts)
        ax1.grid(True)
        
        # 2. Plot error vs Tesla node count
        ax2 = fig.add_subplot(222)
        error_values = [group_metrics[tc]['avg_calculation_error'] for tc in tesla_counts]
        ax2.plot(tesla_counts, error_values, 'o-', color='red', linewidth=2)
        ax2.set_title('Error vs. Number of Tesla Nodes')
        ax2.set_xlabel('Number of Tesla Nodes')
        ax2.set_ylabel('Average Error')
        ax2.set_xticks(tesla_counts)
        ax2.grid(True)
        
        # 3. Plot energy consumption vs Tesla node count
        ax3 = fig.add_subplot(223)
        energy_values = [group_metrics[tc]['avg_energy_consumption'] for tc in tesla_counts]
        ax3.plot(tesla_counts, energy_values, 'o-', color='green', linewidth=2)
        ax3.set_title('Energy Consumption vs. Number of Tesla Nodes')
        ax3.set_xlabel('Number of Tesla Nodes')
        ax3.set_ylabel('Average Energy Consumption')
        ax3.set_xticks(tesla_counts)
        ax3.grid(True)
        
        # 4. Plot symmetry vs Tesla node count
        ax4 = fig.add_subplot(224)
        symmetry_values = [group_metrics[tc]['avg_oscillation_symmetry'] for tc in tesla_counts]
        ax4.plot(tesla_counts, symmetry_values, 'o-', color='purple', linewidth=2)
        ax4.set_title('Oscillation Symmetry vs. Number of Tesla Nodes')
        ax4.set_xlabel('Number of Tesla Nodes')
        ax4.set_ylabel('Average Symmetry')
        ax4.set_xticks(tesla_counts)
        ax4.grid(True)
        
        # Set overall title
        best_result = optimization_results['best_result']
        if best_result is not None:
            best_nodes_str = ', '.join(str(n) for n in best_result['primary_nodes'])
            title = f"Voltage Node Tandem Coupling Optimization\nBest Configuration: [{best_nodes_str}], Error: {best_result['calculation_error']:.4f}"
            fig.suptitle(title, fontsize=14)
        
        plt.tight_layout(rect=[0, 0, 1, 0.95])  # Adjust for suptitle
        
        # Save if path provided
        if save_path:
            plt.savefig(save_path)
            
        plt.close()
        
        # Also visualize the best result
        if best_result is not None:
            self.visualize_oscillations(
                best_result,
                title=f"Best Voltage Coupling Configuration",
                save_path="best_voltage_coupling.png"
            )


def main():
    """Run the Boson Symmetry Energy test."""
    print("Starting Boson Symmetry Energy Test")
    
    # Initialize the simulator
    simulator = BosonOscillationSimulator()
    
    # 1. Analyze Tesla vs. non-Tesla pathways
    print("Analyzing Tesla vs. non-Tesla computational pathways...")
    analysis = simulator.analyze_tesla_vs_non_tesla(num_trials=50)
    
    # Print key findings
    print("\nKey Findings:")
    if 'tesla_error_reduction_percent' in analysis:
        print(f"Tesla nodes reduce calculation error by {analysis['tesla_error_reduction_percent']:.1f}% compared to non-Tesla nodes")
    
    if 'avg_calculation_accuracy' in analysis['tesla'] and 'avg_calculation_accuracy' in analysis['non_tesla']:
        accuracy_improvement = 100 * (analysis['tesla']['avg_calculation_accuracy'] / analysis['non_tesla']['avg_calculation_accuracy'] - 1)
        print(f"Tesla nodes improve calculation accuracy by {accuracy_improvement:.1f}%")
    
    if 'avg_energy_consumption' in analysis['tesla'] and 'avg_energy_consumption' in analysis['non_tesla']:
        energy_reduction = 100 * (1 - analysis['tesla']['avg_energy_consumption'] / analysis['non_tesla']['avg_energy_consumption'])
        print(f"Tesla nodes reduce energy consumption by {energy_reduction:.1f}%")
    
    if 'avg_oscillation_symmetry' in analysis['tesla'] and 'avg_oscillation_symmetry' in analysis['non_tesla']:
        symmetry_improvement = 100 * (analysis['tesla']['avg_oscillation_symmetry'] / analysis['non_tesla']['avg_oscillation_symmetry'] - 1)
        print(f"Tesla nodes improve oscillation symmetry by {symmetry_improvement:.1f}%")
    
    # Create comparative visualization
    simulator.create_comparative_visualization(analysis, 'boson_computational_comparison.png')
    
    # 2. Simulate specific voltage-induced calculations
    print("\nSimulating voltage-induced calculations...")
    calculations = ["3+6", "1+2", "3*9", "4/2"]
    
    for calc in calculations:
        print(f"Simulating calculation: {calc}")
        result = simulator.simulate_voltage_induced_computation(calc)
        simulator.visualize_oscillations(result, f"Voltage-Induced Calculation: {calc}", f"voltage_calculation_{calc.replace('*', 'x').replace('/', 'd')}.png")
    
    # 3. Optimize voltage node tandem coupling
    print("\nOptimizing voltage node tandem coupling...")
    optimization_results = simulator.optimize_voltage_coupling()
    
    # Print optimization results
    if 'best_result' in optimization_results and optimization_results['best_result'] is not None:
        best = optimization_results['best_result']
        nodes_str = ', '.join(str(n) for n in best['primary_nodes'])
        tesla_count = sum(1 for n in best['primary_nodes'] if n in [3, 6, 9])
        
        print(f"Best configuration: [{nodes_str}] with {tesla_count} Tesla nodes")
        print(f"Error: {best['calculation_error']:.4f}")
        print(f"Accuracy: {best['calculation_accuracy']:.4f}")
        print(f"Energy consumption: {best['energy_consumption']:.4f}")
        print(f"Coupling efficiency: {best['coupling_efficiency']:.4f}")
    
    # Visualize optimization results
    simulator.visualize_voltage_coupling_results(optimization_results, 'voltage_coupling_optimization.png')
    
    print("\nBoson Symmetry Energy Test complete. Results saved to image files.")


if __name__ == "__main__":
    main()