"""
Harmonic Modulation Framework Simulation

This simulation tests the concept of representing mathematical operations
as harmonic modulations within fractal string structures.

Key Components:
1. Signal Representation: Mathematical values as wave patterns
2. Modulation Operations: Mathematical operations as signal modulations
3. Harmonic Analysis: Measuring computational accuracy via harmonic stability
4. Fractal String Evolution: Testing string propagation through modulation space
5. Comparison with Traditional Calculation: Benchmark against standard methods

The test will validate whether harmonic modulations can accurately perform
mathematical operations while preserving key properties like digital root persistence.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time
import math

# Basic configuration
SAMPLE_RATE = 44100  # Hz (CD-quality audio)
DURATION = 1.0  # seconds
FREQUENCY_BASE = 440.0  # Hz (A4 note)
PI = np.pi

class HarmonicRepresentation:
    """
    Represents mathematical values as harmonic wave patterns.
    """
    def __init__(self, digital_root_emphasis=True, harmonic_depth=8, sample_rate=SAMPLE_RATE):
        """Initialize the harmonic representation system."""
        self.digital_root_emphasis = digital_root_emphasis
        self.harmonic_depth = harmonic_depth
        self.sample_rate = sample_rate
        self.time_axis = np.linspace(0, DURATION, int(DURATION * sample_rate), endpoint=False)
        
    def value_to_signal(self, value, base_freq=FREQUENCY_BASE):
        """
        Convert a numerical value to a harmonic signal.
        
        Args:
            value: Numerical value to convert
            base_freq: Base frequency for the signal
            
        Returns:
            Signal representation of the value
        """
        # Scale the value to a reasonable range
        value_scaled = value % 9 if value > 9 else value
        
        # Calculate the digital root for emphasis
        digital_root = self.calculate_digital_root(value)
        
        # Generate a composite signal with harmonics
        signal = np.zeros_like(self.time_axis)
        
        # Add fundamental frequency
        freq = base_freq * (value_scaled / 3)  # Scale frequency based on value
        signal += np.sin(2 * PI * freq * self.time_axis)
        
        # Add harmonic components
        for harmonic in range(2, self.harmonic_depth + 1):
            # Emphasize harmonics related to digital root (3, 6, 9)
            emphasis = 1.0
            if self.digital_root_emphasis:
                if digital_root in [3, 6, 9] and harmonic % 3 == 0:
                    emphasis = 2.0  # Emphasize Tesla nodes
            
            amplitude = 1.0 / harmonic * emphasis
            signal += amplitude * np.sin(2 * PI * freq * harmonic * self.time_axis)
            
        # Normalize signal
        return signal / np.max(np.abs(signal))
        
    def calculate_digital_root(self, n):
        """Calculate the digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def extract_value_from_signal(self, signal):
        """
        Extract a numerical value from a harmonic signal.
        
        Args:
            signal: Signal to analyze
            
        Returns:
            Extracted numerical value
        """
        # Perform frequency analysis
        fft_result = np.fft.rfft(signal)
        frequencies = np.fft.rfftfreq(len(signal), 1/self.sample_rate)
        
        # Find the dominant frequency
        dominant_idx = np.argmax(np.abs(fft_result)[1:]) + 1  # Skip DC component
        dominant_freq = frequencies[dominant_idx]
        
        # Convert frequency to value
        extracted_value = (dominant_freq / FREQUENCY_BASE) * 3
        
        # Analyze harmonic structure to refine value
        harmonic_strengths = []
        for harmonic in range(2, self.harmonic_depth + 1):
            target_freq_idx = np.argmin(np.abs(frequencies - (dominant_freq * harmonic)))
            harmonic_strengths.append(np.abs(fft_result[target_freq_idx]))
        
        # Use harmonic pattern to improve accuracy
        harmonic_pattern = np.array(harmonic_strengths) / np.max(harmonic_strengths)
        
        # Detect Tesla node emphasis (3, 6, 9)
        tesla_emphasis = False
        if harmonic_pattern[2] > 0.5 and harmonic_pattern[5] > 0.4:  # 3rd and 6th harmonics strong
            tesla_emphasis = True
            
        # Adjust value if Tesla node emphasis detected
        if tesla_emphasis:
            # Round toward nearest Tesla node
            dr = self.calculate_digital_root(round(extracted_value))
            if dr < 3:
                extracted_value = round(extracted_value / 3) * 3
            elif dr < 6:
                extracted_value = round(extracted_value / 6) * 6
            elif dr < 9:
                extracted_value = round(extracted_value / 9) * 9
        
        return extracted_value


class ModulationOperations:
    """
    Implements mathematical operations as signal modulations.
    """
    def __init__(self, harmonic_rep):
        """Initialize the modulation operations system."""
        self.harmonic_rep = harmonic_rep
        
    def addition(self, signal_a, signal_b):
        """
        Perform addition via phase modulation.
        
        Args:
            signal_a: First signal operand
            signal_b: Second signal operand
            
        Returns:
            Signal representing the sum
        """
        # Addition as superposition with phase alignment
        return 0.5 * (signal_a + signal_b)
    
    def multiplication(self, signal_a, signal_b):
        """
        Perform multiplication via amplitude modulation.
        
        Args:
            signal_a: First signal operand
            signal_b: Second signal operand
            
        Returns:
            Signal representing the product
        """
        # Multiplication as amplitude modulation
        return signal_a * signal_b
    
    def division(self, signal_a, signal_b, epsilon=1e-6):
        """
        Perform division via inverse amplitude modulation.
        
        Args:
            signal_a: Numerator signal
            signal_b: Denominator signal
            epsilon: Small value to prevent division by zero
            
        Returns:
            Signal representing the quotient
        """
        # Division as demodulation (with safety factor)
        return signal_a / (signal_b + epsilon)
    
    def exponentiation(self, signal_a, signal_b):
        """
        Perform exponentiation via frequency modulation.
        
        Args:
            signal_a: Base signal
            signal_b: Exponent signal
            
        Returns:
            Signal representing a^b
        """
        # Extract the frequency information from signal_b to use as modulation index
        fft_b = np.fft.rfft(signal_b)
        freqs_b = np.fft.rfftfreq(len(signal_b), 1/self.harmonic_rep.sample_rate)
        dominant_idx_b = np.argmax(np.abs(fft_b)[1:]) + 1
        modulation_index = freqs_b[dominant_idx_b] / FREQUENCY_BASE
        
        # Get time axis
        t = self.harmonic_rep.time_axis
        
        # Extract base frequency from signal_a
        fft_a = np.fft.rfft(signal_a)
        freqs_a = np.fft.rfftfreq(len(signal_a), 1/self.harmonic_rep.sample_rate)
        dominant_idx_a = np.argmax(np.abs(fft_a)[1:]) + 1
        carrier_freq = freqs_a[dominant_idx_a]
        
        # Create exponential mapping through frequency modulation
        # We use a logarithmic mapping of the exponent to modulation index
        modulated_signal = np.sin(2 * np.pi * carrier_freq * t + modulation_index * np.sin(2 * np.pi * carrier_freq/4 * t))
        
        return modulated_signal / np.max(np.abs(modulated_signal))  # Normalize


class FractalString:
    """
    Implements fractal string representation for complex calculations.
    """
    def __init__(self, harmonic_rep, initial_values=None, tesla_emphasis=True):
        """Initialize a fractal string."""
        self.harmonic_rep = harmonic_rep
        self.tesla_emphasis = tesla_emphasis
        self.string_components = []
        
        # Initialize with values if provided
        if initial_values is not None:
            for value in initial_values:
                self.add_component(value)
    
    def add_component(self, value):
        """Add a component to the fractal string."""
        signal = self.harmonic_rep.value_to_signal(value)
        self.string_components.append({
            'value': value,
            'signal': signal,
            'digital_root': self.harmonic_rep.calculate_digital_root(value)
        })
    
    def get_composite_signal(self):
        """Get the composite signal representing the entire fractal string."""
        if not self.string_components:
            return np.zeros_like(self.harmonic_rep.time_axis)
            
        # Combine all component signals with appropriate scaling
        composite = np.zeros_like(self.harmonic_rep.time_axis)
        for i, component in enumerate(self.string_components):
            # Apply Tesla emphasis if specified
            emphasis = 1.0
            if self.tesla_emphasis and component['digital_root'] in [3, 6, 9]:
                emphasis = 1.5
                
            # Scale by position in string (creates harmonic relationships between components)
            scale = 1.0 / (i + 1)
            
            composite += component['signal'] * scale * emphasis
            
        # Normalize
        return composite / np.max(np.abs(composite))
    
    def evolve(self, modulation_operator, other_string):
        """
        Evolve this fractal string by applying a modulation operation with another string.
        
        Args:
            modulation_operator: The modulation operation to apply
            other_string: The other fractal string to operate with
            
        Returns:
            A new fractal string resulting from the operation
        """
        # Get composite signals
        signal_a = self.get_composite_signal()
        signal_b = other_string.get_composite_signal()
        
        # Apply modulation
        result_signal = modulation_operator(signal_a, signal_b)
        
        # Extract value from result
        result_value = self.harmonic_rep.extract_value_from_signal(result_signal)
        
        # Create new fractal string with the result
        result_string = FractalString(self.harmonic_rep, tesla_emphasis=self.tesla_emphasis)
        result_string.add_component(result_value)
        
        return result_string


class HarmonicModulationFramework:
    """
    Complete framework for testing harmonic modulation-based calculations.
    """
    def __init__(self):
        """Initialize the framework."""
        self.harmonic_rep = HarmonicRepresentation()
        self.modulation_ops = ModulationOperations(self.harmonic_rep)
        self.results = []
        
    def test_basic_operations(self, a, b):
        """
        Test basic mathematical operations as modulations.
        
        Args:
            a: First operand
            b: Second operand
            
        Returns:
            Dictionary of results comparing harmonic and standard calculations
        """
        # Create signal representations
        signal_a = self.harmonic_rep.value_to_signal(a)
        signal_b = self.harmonic_rep.value_to_signal(b)
        
        # Standard calculations
        standard_add = a + b
        standard_multiply = a * b
        standard_divide = a / b if b != 0 else float('inf')
        standard_power = a ** b if a >= 0 or (a < 0 and b.is_integer()) else float('nan')
        
        # Harmonic modulation calculations
        harmonic_add_signal = self.modulation_ops.addition(signal_a, signal_b)
        harmonic_multiply_signal = self.modulation_ops.multiplication(signal_a, signal_b)
        harmonic_divide_signal = self.modulation_ops.division(signal_a, signal_b)
        harmonic_power_signal = self.modulation_ops.exponentiation(signal_a, signal_b)
        
        # Extract values from signals
        harmonic_add = self.harmonic_rep.extract_value_from_signal(harmonic_add_signal)
        harmonic_multiply = self.harmonic_rep.extract_value_from_signal(harmonic_multiply_signal)
        harmonic_divide = self.harmonic_rep.extract_value_from_signal(harmonic_divide_signal)
        harmonic_power = self.harmonic_rep.extract_value_from_signal(harmonic_power_signal)
        
        # Calculate errors
        add_error = abs(standard_add - harmonic_add) / max(1, standard_add)
        multiply_error = abs(standard_multiply - harmonic_multiply) / max(1, standard_multiply)
        divide_error = abs(standard_divide - harmonic_divide) / max(1, standard_divide) if standard_divide != float('inf') else float('inf')
        power_error = abs(standard_power - harmonic_power) / max(1, standard_power) if not math.isnan(standard_power) else float('inf')
        
        # Collect results
        results = {
            'operands': {'a': a, 'b': b},
            'operation': {
                'addition': {
                    'standard': standard_add,
                    'harmonic': harmonic_add,
                    'error': add_error
                },
                'multiplication': {
                    'standard': standard_multiply,
                    'harmonic': harmonic_multiply,
                    'error': multiply_error
                },
                'division': {
                    'standard': standard_divide,
                    'harmonic': harmonic_divide,
                    'error': divide_error
                },
                'exponentiation': {
                    'standard': standard_power,
                    'harmonic': harmonic_power,
                    'error': power_error
                }
            },
            'digital_roots': {
                'a_dr': self.harmonic_rep.calculate_digital_root(a),
                'b_dr': self.harmonic_rep.calculate_digital_root(b),
                'add_dr_standard': self.harmonic_rep.calculate_digital_root(standard_add),
                'add_dr_harmonic': self.harmonic_rep.calculate_digital_root(harmonic_add),
                'mult_dr_standard': self.harmonic_rep.calculate_digital_root(standard_multiply),
                'mult_dr_harmonic': self.harmonic_rep.calculate_digital_root(harmonic_multiply)
            }
        }
        
        self.results.append(results)
        return results
    
    def test_fractal_string(self, string_a_values, string_b_values, operation_name='addition'):
        """
        Test operations on fractal strings.
        
        Args:
            string_a_values: Values for first string
            string_b_values: Values for second string
            operation_name: Name of operation to test
            
        Returns:
            Dictionary with results comparing harmonic and standard calculations
        """
        # Create standard calculation result
        if operation_name == 'addition':
            standard_result = [a + b for a, b in zip(string_a_values, string_b_values)]
            operation = self.modulation_ops.addition
        elif operation_name == 'multiplication':
            standard_result = [a * b for a, b in zip(string_a_values, string_b_values)]
            operation = self.modulation_ops.multiplication
        else:
            raise ValueError(f"Unsupported operation: {operation_name}")
            
        # Create fractal strings
        string_a = FractalString(self.harmonic_rep, string_a_values)
        string_b = FractalString(self.harmonic_rep, string_b_values)
        
        # Evolve fractal string with operation
        result_string = string_a.evolve(operation, string_b)
        
        # Extract values from result string
        harmonic_result = [self.harmonic_rep.extract_value_from_signal(result_string.get_composite_signal())]
        
        # Calculate digital roots
        standard_drs = [self.harmonic_rep.calculate_digital_root(val) for val in standard_result]
        harmonic_drs = [self.harmonic_rep.calculate_digital_root(val) for val in harmonic_result]
        
        # Prepare results
        results = {
            'string_a': string_a_values,
            'string_b': string_b_values,
            'operation': operation_name,
            'standard_result': standard_result,
            'harmonic_result': harmonic_result,
            'standard_digital_roots': standard_drs,
            'harmonic_digital_roots': harmonic_drs,
            'digital_root_match': all(a == b for a, b in zip(standard_drs, harmonic_drs))
        }
        
        return results
    
    def run_comprehensive_test(self, value_range=range(1, 10)):
        """Run a comprehensive test across value ranges."""
        start_time = time.time()
        
        # Test all combinations in the value range
        for a in value_range:
            for b in value_range:
                self.test_basic_operations(a, b)
                
        # Analyze results
        operations = ['addition', 'multiplication', 'division', 'exponentiation']
        metrics = {}
        
        for operation in operations:
            errors = [r['operation'][operation]['error'] for r in self.results if r['operation'][operation]['error'] != float('inf')]
            if errors:
                metrics[operation] = {
                    'mean_error': np.mean(errors),
                    'median_error': np.median(errors),
                    'max_error': np.max(errors),
                    'accuracy': np.mean([1 - min(e, 1) for e in errors])
                }
            else:
                metrics[operation] = {
                    'mean_error': float('nan'),
                    'median_error': float('nan'),
                    'max_error': float('nan'),
                    'accuracy': 0
                }
                
        # Check digital root preservation
        dr_metrics = {
            'addition': {
                'preservation_rate': np.mean([r['digital_roots']['add_dr_standard'] == r['digital_roots']['add_dr_harmonic'] for r in self.results])
            },
            'multiplication': {
                'preservation_rate': np.mean([r['digital_roots']['mult_dr_standard'] == r['digital_roots']['mult_dr_harmonic'] for r in self.results])
            }
        }
        
        # Tesla node advantage analysis
        tesla_results = [r for r in self.results if r['digital_roots']['a_dr'] in [3, 6, 9] and r['digital_roots']['b_dr'] in [3, 6, 9]]
        non_tesla_results = [r for r in self.results if r['digital_roots']['a_dr'] not in [3, 6, 9] or r['digital_roots']['b_dr'] not in [3, 6, 9]]
        
        tesla_advantage = {}
        if tesla_results and non_tesla_results:
            for operation in operations:
                tesla_errors = [r['operation'][operation]['error'] for r in tesla_results if r['operation'][operation]['error'] != float('inf')]
                non_tesla_errors = [r['operation'][operation]['error'] for r in non_tesla_results if r['operation'][operation]['error'] != float('inf')]
                
                if tesla_errors and non_tesla_errors:
                    tesla_advantage[operation] = {
                        'tesla_mean_error': np.mean(tesla_errors),
                        'non_tesla_mean_error': np.mean(non_tesla_errors),
                        'advantage_factor': np.mean(non_tesla_errors) / np.mean(tesla_errors) if np.mean(tesla_errors) > 0 else float('inf')
                    }
        
        execution_time = time.time() - start_time
        
        # Combine and return results
        return {
            'performance_metrics': metrics,
            'digital_root_metrics': dr_metrics,
            'tesla_advantage': tesla_advantage,
            'test_count': len(self.results),
            'execution_time': execution_time
        }
    
    def visualize_results(self):
        """Create visualizations of test results."""
        # Create a figure with subplots
        fig = make_subplots(
            rows=3, cols=2,
            subplot_titles=(
                'Addition Accuracy by Digital Root',
                'Multiplication Accuracy by Digital Root',
                'Error Rates by Operation',
                'Tesla Node Advantage',
                'Harmonic vs. Standard Calculation (Addition)',
                'Digital Root Preservation Rate'
            )
        )
        
        # Prepare data for digital root analysis
        dr_add_data = {}
        dr_mult_data = {}
        
        for r in self.results:
            a_dr = r['digital_roots']['a_dr']
            b_dr = r['digital_roots']['b_dr']
            key = f"{a_dr},{b_dr}"
            
            # Addition
            error = r['operation']['addition']['error']
            if error != float('inf'):
                if key not in dr_add_data:
                    dr_add_data[key] = []
                dr_add_data[key].append(error)
            
            # Multiplication
            error = r['operation']['multiplication']['error']
            if error != float('inf'):
                if key not in dr_mult_data:
                    dr_mult_data[key] = []
                dr_mult_data[key].append(error)
        
        # Calculate mean errors by digital root
        dr_add_means = {k: np.mean(v) for k, v in dr_add_data.items()}
        dr_mult_means = {k: np.mean(v) for k, v in dr_mult_data.items()}
        
        # Plot addition accuracy by digital root
        dr_pairs = list(dr_add_means.keys())
        add_errors = list(dr_add_means.values())
        
        fig.add_trace(
            go.Bar(
                x=dr_pairs,
                y=[1-min(e, 1) for e in add_errors],
                name='Addition Accuracy'
            ),
            row=1, col=1
        )
        
        # Plot multiplication accuracy by digital root
        dr_pairs = list(dr_mult_means.keys())
        mult_errors = list(dr_mult_means.values())
        
        fig.add_trace(
            go.Bar(
                x=dr_pairs,
                y=[1-min(e, 1) for e in mult_errors],
                name='Multiplication Accuracy'
            ),
            row=1, col=2
        )
        
        # Plot error rates by operation
        operations = ['addition', 'multiplication', 'division', 'exponentiation']
        
        mean_errors = []
        for operation in operations:
            errors = [r['operation'][operation]['error'] for r in self.results if r['operation'][operation]['error'] != float('inf')]
            mean_errors.append(np.mean(errors) if errors else 1.0)
        
        fig.add_trace(
            go.Bar(
                x=operations,
                y=mean_errors,
                name='Mean Error Rate'
            ),
            row=2, col=1
        )
        
        # Plot Tesla node advantage
        # Extract advantage data
        tesla_results = [r for r in self.results if r['digital_roots']['a_dr'] in [3, 6, 9] and r['digital_roots']['b_dr'] in [3, 6, 9]]
        non_tesla_results = [r for r in self.results if r['digital_roots']['a_dr'] not in [3, 6, 9] or r['digital_roots']['b_dr'] not in [3, 6, 9]]
        
        if tesla_results and non_tesla_results:
            tesla_advantages = []
            for operation in operations:
                tesla_errors = [r['operation'][operation]['error'] for r in tesla_results if r['operation'][operation]['error'] != float('inf')]
                non_tesla_errors = [r['operation'][operation]['error'] for r in non_tesla_results if r['operation'][operation]['error'] != float('inf')]
                
                if tesla_errors and non_tesla_errors:
                    advantage = np.mean(non_tesla_errors) / np.mean(tesla_errors) if np.mean(tesla_errors) > 0 else 5.0
                    tesla_advantages.append(min(advantage, 5.0))  # Cap at 5x for visualization
                else:
                    tesla_advantages.append(1.0)
            
            fig.add_trace(
                go.Bar(
                    x=operations,
                    y=tesla_advantages,
                    name='Tesla Node Advantage'
                ),
                row=2, col=2
            )
        
        # Plot harmonic vs. standard calculation for addition
        standard_adds = [r['operation']['addition']['standard'] for r in self.results]
        harmonic_adds = [r['operation']['addition']['harmonic'] for r in self.results]
        
        fig.add_trace(
            go.Scatter(
                x=standard_adds,
                y=harmonic_adds,
                mode='markers',
                name='Addition Results'
            ),
            row=3, col=1
        )
        
        # Add reference line (perfect match)
        max_val = max(max(standard_adds), max(harmonic_adds))
        min_val = min(min(standard_adds), min(harmonic_adds))
        
        fig.add_trace(
            go.Scatter(
                x=[min_val, max_val],
                y=[min_val, max_val],
                mode='lines',
                line=dict(dash='dash'),
                name='Perfect Match'
            ),
            row=3, col=1
        )
        
        # Plot digital root preservation rate
        dr_preservation = {
            'Addition': np.mean([r['digital_roots']['add_dr_standard'] == r['digital_roots']['add_dr_harmonic'] for r in self.results]),
            'Multiplication': np.mean([r['digital_roots']['mult_dr_standard'] == r['digital_roots']['mult_dr_harmonic'] for r in self.results])
        }
        
        fig.add_trace(
            go.Bar(
                x=list(dr_preservation.keys()),
                y=list(dr_preservation.values()),
                name='Digital Root Preservation'
            ),
            row=3, col=2
        )
        
        # Update layout
        fig.update_layout(
            title_text='Harmonic Modulation Framework Results',
            height=900,
            width=1200,
            showlegend=False
        )
        
        # Set y-axis ranges
        fig.update_yaxes(range=[0, 1], title_text='Accuracy', row=1, col=1)
        fig.update_yaxes(range=[0, 1], title_text='Accuracy', row=1, col=2)
        fig.update_yaxes(title_text='Mean Error', row=2, col=1)
        fig.update_yaxes(title_text='Advantage Factor', row=2, col=2)
        fig.update_yaxes(title_text='Harmonic Result', row=3, col=1)
        fig.update_yaxes(range=[0, 1], title_text='Preservation Rate', row=3, col=2)
        
        return fig
    
    def test_complex_sequence(self, sequence, operations):
        """
        Test a complex sequence of operations.
        
        Args:
            sequence: List of initial values
            operations: List of operations to apply
            
        Returns:
            Dictionary with results
        """
        # Create fractal string
        string = FractalString(self.harmonic_rep, sequence)
        
        # Apply operations
        evolving_string = string
        standard_result = sequence[0]
        
        for i, op_name in enumerate(operations):
            # Get operation function
            if op_name == 'add':
                op_func = self.modulation_ops.addition
                # Update standard result
                standard_result += sequence[i+1]
            elif op_name == 'multiply':
                op_func = self.modulation_ops.multiplication
                # Update standard result
                standard_result *= sequence[i+1]
            else:
                raise ValueError(f"Unsupported operation: {op_name}")
                
            # Create next term string
            next_term_string = FractalString(self.harmonic_rep, [sequence[i+1]])
            
            # Evolve string
            evolving_string = evolving_string.evolve(op_func, next_term_string)
        
        # Extract final result
        harmonic_result = self.harmonic_rep.extract_value_from_signal(evolving_string.get_composite_signal())
        
        # Calculate error
        error = abs(standard_result - harmonic_result) / max(1, abs(standard_result))
        
        return {
            'sequence': sequence,
            'operations': operations,
            'standard_result': standard_result,
            'harmonic_result': harmonic_result,
            'error': error,
            'standard_digital_root': self.harmonic_rep.calculate_digital_root(standard_result),
            'harmonic_digital_root': self.harmonic_rep.calculate_digital_root(harmonic_result)
        }


def run_simulation():
    """Run the complete simulation and return results."""
    print("Initializing Harmonic Modulation Framework...")
    framework = HarmonicModulationFramework()
    
    print("Running comprehensive test...")
    comprehensive_results = framework.run_comprehensive_test(range(1, 10))
    
    print("Testing fractal string operations...")
    fractal_string_results = []
    
    # Test simple sequences
    fractal_string_results.append(framework.test_fractal_string([3, 6, 9], [1, 2, 3], 'addition'))
    fractal_string_results.append(framework.test_fractal_string([3, 6, 9], [1, 2, 3], 'multiplication'))
    fractal_string_results.append(framework.test_fractal_string([1, 4, 7], [2, 5, 8], 'addition'))
    fractal_string_results.append(framework.test_fractal_string([1, 4, 7], [2, 5, 8], 'multiplication'))
    
    print("Testing complex sequences...")
    complex_sequence_results = []
    
    # Test a few complex sequences
    complex_sequence_results.append(framework.test_complex_sequence([3, 6, 9, 3], ['add', 'multiply', 'add']))
    complex_sequence_results.append(framework.test_complex_sequence([1, 4, 7, 2], ['add', 'multiply', 'add']))
    complex_sequence_results.append(framework.test_complex_sequence([9, 8, 7, 6, 5], ['add', 'multiply', 'add', 'multiply']))
    
    print("Creating visualizations...")
    visualization = framework.visualize_results()
    
    # Compile final results
    final_results = {
        'comprehensive_results': comprehensive_results,
        'fractal_string_results': fractal_string_results,
        'complex_sequence_results': complex_sequence_results,
    }
    
    print("Simulation complete!")
    return final_results, visualization


if __name__ == "__main__":
    results, visualization = run_simulation()
    print(f"Overall performance across operations:")
    
    for op, metrics in results['comprehensive_results']['performance_metrics'].items():
        print(f"  {op.capitalize()}: Accuracy = {metrics['accuracy']*100:.2f}%, Mean Error = {metrics['mean_error']:.4f}")
    
    print("\nDigital root preservation rates:")
    for op, metrics in results['comprehensive_results']['digital_root_metrics'].items():
        print(f"  {op.capitalize()}: {metrics['preservation_rate']*100:.2f}%")
    
    print("\nTesla node advantage:")
    for op, metrics in results['comprehensive_results']['tesla_advantage'].items():
        print(f"  {op.capitalize()}: {metrics['advantage_factor']:.2f}x advantage")
    
    # Save visualization to HTML
    visualization.write_html("harmonic_modulation_results.html")
    print("\nVisualization saved to 'harmonic_modulation_results.html'")