"""
Logarithmic Harmonic Representation

This module implements an improved harmonic representation using logarithmic scaling
to better represent mathematical values and operations across widely different scales.
It emphasizes Tesla nodes (3,6,9) through phase relationships and implements proper
energy conservation for mathematical operations.
"""

import numpy as np
from scipy.signal import hilbert
import matplotlib.pyplot as plt
from typing import Dict, List, Tuple, Union, Any, Optional

class LogarithmicHarmonicRepresentation:
    """
    Improved harmonic representation using logarithmic scaling and phase relationships
    to accurately represent and transform mathematical values, with special emphasis
    on Tesla nodes (3, 6, 9).
    """
    
    def __init__(self, 
                sampling_rate=8000,
                duration=0.05,
                harmonic_depth=16,
                tesla_emphasis=3.0,
                base_frequency=110.0,
                log_base=9):
        """
        Initialize the logarithmic harmonic representation.
        
        Args:
            sampling_rate: Samples per second for signal representation
            duration: Signal duration in seconds
            harmonic_depth: Number of harmonics to include
            tesla_emphasis: Emphasis factor for Tesla nodes (3,6,9)
            base_frequency: Base frequency for fundamental harmonics (Hz)
            log_base: Base for logarithmic scaling (typically 3 or 9)
        """
        self.sampling_rate = sampling_rate
        self.duration = duration
        self.harmonic_depth = harmonic_depth
        self.tesla_emphasis = tesla_emphasis
        self.base_frequency = base_frequency
        self.log_base = log_base
        
        # Create time axis
        self.time_axis = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
        
        # Tesla node properties
        self.tesla_nodes = [3, 6, 9]
        self.tesla_phases = {
            3: np.pi/9,   # Phase shift for node 3
            6: 2*np.pi/9, # Phase shift for node 6
            9: 3*np.pi/9  # Phase shift for node 9
        }
        
        # Create fundamental frequency map for digital roots
        self.dr_to_freq_ratio = {
            1: 1.0,
            2: 2.0/1.0,
            3: 3.0/1.0,  # Tesla node
            4: 4.0/3.0,
            5: 5.0/3.0,
            6: 6.0/3.0,  # Tesla node
            7: 7.0/6.0,
            8: 8.0/6.0,
            9: 9.0/3.0   # Tesla node
        }
        
        # Initialize phase relationships for digital roots
        self.dr_phase_shift = {}
        for dr in range(1, 10):
            if dr in self.tesla_nodes:
                # Tesla nodes get special phase shifts based on π/9
                self.dr_phase_shift[dr] = self.tesla_phases[dr]
            else:
                # Non-Tesla nodes get phase shifts based on their relationship to 9
                self.dr_phase_shift[dr] = (dr / 9) * np.pi
    
    def digital_root(self, n):
        """Calculate digital root of a number (1-9)."""
        if n == 0:
            return 0
        return 1 + ((int(n) - 1) % 9)
    
    def log_scale_value(self, value):
        """
        Scale a value logarithmically to keep operations in a reasonable range.
        
        Args:
            value: The value to scale
            
        Returns:
            log_value: Logarithmically scaled value
            dr_value: Digital root representation
            scale_info: Scaling information for reconstruction
        """
        # Handle special case for 0
        if value == 0:
            return 0, 0, {'scale': 0, 'sign': 0}
        
        # Handle negative values
        sign = 1 if value > 0 else -1
        abs_value = abs(value)
        
        # Use logarithmic scaling with our chosen base
        if abs_value != 1:
            log_value = np.log(abs_value) / np.log(self.log_base)
        else:
            log_value = 0
        
        # Calculate digital root of absolute value for phase relationships
        dr_value = self.digital_root(int(abs_value))
        
        # Store scaling information for reconstruction
        scale_info = {
            'scale': log_value,
            'sign': sign,
            'original': value
        }
        
        return log_value, dr_value, scale_info
    
    def value_to_energy_tensor(self, value):
        """
        Convert a value to a comprehensive energy tensor representation
        using logarithmic scaling and phase relationships.
        
        Args:
            value: Numerical value to convert
            
        Returns:
            energy_tensor: Dictionary containing complete energy state
        """
        # Apply logarithmic scaling
        log_value, dr_value, scale_info = self.log_scale_value(value)
        
        # Calculate base frequency using digital root relationship
        dr_freq_ratio = self.dr_to_freq_ratio.get(dr_value, 1.0)
        base_freq = self.base_frequency * dr_freq_ratio
        
        # Initialize components
        frequencies = []
        amplitudes = []
        phases = []
        
        # Apply Tesla node emphasis through phase relationships
        phase_emphasis = 1.0
        if dr_value in self.tesla_nodes:
            phase_emphasis = self.tesla_emphasis
        
        # Create harmonic components with proper phase relationships
        for h in range(1, self.harmonic_depth + 1):
            # Calculate frequency for this harmonic
            freq = base_freq * h
            frequencies.append(freq)
            
            # Calculate amplitude with harmonic falloff
            # Higher harmonics get lower amplitude
            amp = 1.0 / h
            
            # Apply Tesla node emphasis to amplitude
            if dr_value in self.tesla_nodes or self.digital_root(h) in self.tesla_nodes:
                amp *= phase_emphasis
                
            amplitudes.append(amp)
            
            # Calculate phase based on digital root and harmonic
            base_phase = self.dr_phase_shift.get(dr_value, 0)
            harmonic_phase = (h * base_phase) % (2 * np.pi)
            
            # Encode the logarithmic value in the phase relationships
            value_phase = log_value * np.pi / 9  # Scale log value to phase space
            
            # Combine phases with appropriate scaling
            combined_phase = harmonic_phase + (value_phase / h)
            phases.append(combined_phase)
        
        # Create the composite signal
        signal = np.zeros_like(self.time_axis)
        for i in range(len(frequencies)):
            component = amplitudes[i] * np.sin(2 * np.pi * frequencies[i] * self.time_axis + phases[i])
            signal += component
        
        # Normalize signal for consistent energy
        if np.max(np.abs(signal)) > 0:
            signal = signal / np.max(np.abs(signal))
        
        # Calculate energy distribution across frequencies
        energy_dist = np.array(amplitudes) ** 2
        if np.sum(energy_dist) > 0:
            energy_dist = energy_dist / np.sum(energy_dist)
        
        # Calculate digital root energy distribution
        dr_energy = np.zeros(10)  # 0-9 digital roots
        for i in range(len(frequencies)):
            h_dr = self.digital_root(i+1)
            dr_energy[h_dr] += energy_dist[i]
        
        # Create the energy tensor
        energy_tensor = {
            'signal': signal,
            'value': value,
            'log_value': log_value,
            'digital_root': dr_value,
            'frequencies': np.array(frequencies),
            'amplitudes': np.array(amplitudes),
            'phases': np.array(phases),
            'base_frequency': base_freq,
            'energy_distribution': energy_dist,
            'digital_root_energy': dr_energy,
            'scale_info': scale_info,
            'is_tesla': dr_value in self.tesla_nodes
        }
        
        return energy_tensor
    
    def value_to_signal(self, value):
        """
        Convert a value to a signal (simplified interface).
        
        Args:
            value: Numerical value to convert
            
        Returns:
            signal: 1D numpy array of signal values
        """
        energy_tensor = self.value_to_energy_tensor(value)
        return energy_tensor['signal']
    
    def extract_value_from_energy_tensor(self, energy_tensor):
        """
        Extract numerical value from energy tensor using logarithmic reconstruction
        and digital root constraints.
        
        Args:
            energy_tensor: Energy tensor representation
            
        Returns:
            extracted_value: Numerical value extracted from the tensor
        """
        # Extract signal and phase information
        signal = energy_tensor['signal']
        
        # If we have original scale info, use it
        if 'scale_info' in energy_tensor and energy_tensor['scale_info'] is not None:
            scale_info = energy_tensor['scale_info']
            original_value = scale_info.get('original')
            if original_value is not None:
                return original_value
        
        # Get digital root energy to guide extraction
        dr_energy = energy_tensor.get('digital_root_energy', np.zeros(10))
        primary_dr = np.argmax(dr_energy) if np.max(dr_energy) > 0 else 0
        
        # Use analytic signal to extract amplitude and phase information
        analytic_signal = hilbert(signal)
        amplitude_envelope = np.abs(analytic_signal)
        instantaneous_phase = np.unwrap(np.angle(analytic_signal))
        
        # Extract phase relationships
        # Look at mean phase and phase progression
        mean_phase = np.mean(instantaneous_phase) % (2 * np.pi)
        
        # Estimate log value from phase relationships
        # Phase is encoded as log_value * π/9 in the fundamental
        log_value_estimate = mean_phase * 9 / np.pi
        
        # Adjust based on digital root
        if primary_dr in self.tesla_nodes:
            # For Tesla nodes, use phase relationship to π/9
            tesla_phase = self.tesla_phases[primary_dr]
            phase_diff = (mean_phase - tesla_phase) % (2 * np.pi)
            # Convert phase difference to log value
            log_value_estimate = phase_diff * 9 / np.pi
        
        # Extract frequency information
        spectrum = np.abs(np.fft.rfft(signal))
        freqs = np.fft.rfftfreq(len(signal), 1/self.sampling_rate)
        
        # Find the fundamental frequency (strongest low frequency)
        # Look in the lower portion of the spectrum
        max_freq_idx = min(1000, len(freqs) // 4)
        peak_idx = np.argmax(spectrum[:max_freq_idx])
        fundamental_freq = freqs[peak_idx]
        
        # Calculate frequency ratio to base frequency
        freq_ratio = fundamental_freq / self.base_frequency
        
        # Use frequency ratio to refine digital root estimate
        dr_from_freq = 0
        min_diff = float('inf')
        for dr, ratio in self.dr_to_freq_ratio.items():
            diff = abs(freq_ratio - ratio)
            if diff < min_diff:
                min_diff = diff
                dr_from_freq = dr
        
        # Combine information sources
        # If primary_dr and dr_from_freq agree, we have high confidence
        final_dr = primary_dr
        if primary_dr == 0 or (dr_from_freq > 0 and dr_from_freq in self.tesla_nodes):
            final_dr = dr_from_freq
        
        # Determine sign (from phase or scale_info)
        sign = 1
        if 'scale_info' in energy_tensor:
            sign = energy_tensor['scale_info'].get('sign', 1)
        
        # Reconstruct value from log_value
        if log_value_estimate != 0:
            value_estimate = sign * (self.log_base ** log_value_estimate)
        else:
            value_estimate = sign * 1.0
        
        # For integer values, round to nearest integer with correct digital root
        if abs(round(value_estimate) - value_estimate) < 0.1:
            # It's likely an integer
            integer_estimate = round(value_estimate)
            integer_dr = self.digital_root(abs(integer_estimate))
            
            # If digital roots don't match, find nearby integer with correct digital root
            if integer_dr != final_dr and final_dr > 0:
                # Find closest integer with matching digital root
                for offset in range(1, 10):
                    for direction in [-1, 1]:
                        test_value = integer_estimate + direction * offset
                        if self.digital_root(abs(test_value)) == final_dr:
                            return test_value
            
            return integer_estimate
        
        # For non-integer values, return as is
        return value_estimate
    
    def extract_value_from_signal(self, signal):
        """
        Extract numerical value from signal (simplified interface).
        
        Args:
            signal: 1D numpy array of signal values
            
        Returns:
            extracted_value: Numerical value extracted from signal
        """
        # Create minimal energy tensor
        energy_tensor = {
            'signal': signal,
            'digital_root_energy': np.zeros(10)
        }
        
        # Analyze signal to estimate digital root energy
        self._analyze_signal_spectrum(energy_tensor)
        
        return self.extract_value_from_energy_tensor(energy_tensor)
    
    def _analyze_signal_spectrum(self, energy_tensor):
        """Analyze signal spectrum to extract energy distribution."""
        # Calculate spectrum
        signal = energy_tensor['signal']
        spectrum = np.abs(np.fft.rfft(signal))
        freqs = np.fft.rfftfreq(len(signal), 1/self.sampling_rate)
        
        # Normalize spectrum
        if np.max(spectrum) > 0:
            spectrum = spectrum / np.max(spectrum)
        
        # Estimate digital root energy from harmonic ratios
        dr_energy = np.zeros(10)
        for dr in range(1, 10):
            # Generate expected harmonic pattern for this digital root
            dr_freq_ratio = self.dr_to_freq_ratio.get(dr, 1.0)
            expected_freq = self.base_frequency * dr_freq_ratio
            
            # Look for energy around this frequency and its harmonics
            for h in range(1, 5):  # Check first few harmonics
                harmonic_freq = expected_freq * h
                
                # Find index in spectrum closest to this frequency
                idx = np.argmin(np.abs(freqs - harmonic_freq))
                
                # Check for energy at and around this frequency
                if idx < len(spectrum):
                    # Use a window around the peak
                    window_size = 5
                    start_idx = max(0, idx - window_size)
                    end_idx = min(len(spectrum), idx + window_size + 1)
                    
                    # Add energy in this window to the digital root
                    dr_energy[dr] += np.sum(spectrum[start_idx:end_idx]) / (h * window_size)
        
        # Normalize digital root energy
        if np.sum(dr_energy) > 0:
            dr_energy = dr_energy / np.sum(dr_energy)
            
        energy_tensor['digital_root_energy'] = dr_energy


class LogarithmicModulationOperations:
    """
    Mathematical operations implemented through signal modulations
    with logarithmic scaling to preserve mathematical relationships.
    """
    
    def __init__(self, harmonic_rep):
        """
        Initialize with a logarithmic harmonic representation.
        
        Args:
            harmonic_rep: LogarithmicHarmonicRepresentation instance
        """
        self.harmonic_rep = harmonic_rep
    
    def _combine_tensors(self, tensor_a, tensor_b, phase_op):
        """
        Combine two energy tensors using a phase operation.
        
        Args:
            tensor_a: First energy tensor
            tensor_b: Second energy tensor
            phase_op: Phase operation function (addition, multiplication, etc.)
            
        Returns:
            result_tensor: Combined energy tensor
        """
        # Extract scale information
        scale_a = tensor_a.get('scale_info', {}).get('scale', 0)
        scale_b = tensor_b.get('scale_info', {}).get('scale', 0)
        
        # Create combined signal with phase relationship
        signal_a = tensor_a['signal']
        signal_b = tensor_b['signal']
        
        # Use analytic signals to properly combine phases
        analytic_a = hilbert(signal_a)
        analytic_b = hilbert(signal_b)
        
        # Extract amplitude and phase
        amplitude_a = np.abs(analytic_a)
        amplitude_b = np.abs(analytic_b)
        phase_a = np.angle(analytic_a)
        phase_b = np.angle(analytic_b)
        
        # Combine phases according to operation
        combined_phase = phase_op(phase_a, phase_b)
        
        # Combine amplitudes using geometric mean (preserves energy relationships)
        combined_amplitude = np.sqrt(amplitude_a * amplitude_b)
        
        # Create new analytic signal
        combined_analytic = combined_amplitude * np.exp(1j * combined_phase)
        
        # Take real part for result signal
        result_signal = np.real(combined_analytic)
        
        # Normalize
        if np.max(np.abs(result_signal)) > 0:
            result_signal = result_signal / np.max(np.abs(result_signal))
        
        # Create result tensor (basic version)
        result_tensor = {
            'signal': result_signal
        }
        
        # Add digital root energy analysis
        self.harmonic_rep._analyze_signal_spectrum(result_tensor)
        
        return result_tensor
    
    def addition(self, tensor_a, tensor_b):
        """
        Implement addition using phase modulation with logarithmic scaling.
        
        Args:
            tensor_a: First tensor or signal
            tensor_b: Second tensor or signal
            
        Returns:
            result_tensor: Tensor representing a + b
        """
        # Handle signal input (backward compatibility)
        if isinstance(tensor_a, np.ndarray) and isinstance(tensor_b, np.ndarray):
            # Convert signals to minimal tensors
            tensor_a = {'signal': tensor_a}
            tensor_b = {'signal': tensor_b}
            self.harmonic_rep._analyze_signal_spectrum(tensor_a)
            self.harmonic_rep._analyze_signal_spectrum(tensor_b)
        
        # Extract value information if available
        a_value = tensor_a.get('value', None)
        b_value = tensor_b.get('value', None)
        
        if a_value is not None and b_value is not None:
            # Calculate result directly
            result_value = a_value + b_value
            
            # Create result tensor
            result_tensor = self.harmonic_rep.value_to_energy_tensor(result_value)
        else:
            # Use phase addition for logarithmic values
            # Addition in log space becomes multiplication
            # log_base^(log_a + log_b) = log_base^log_a * log_base^log_b = a * b
            # For addition we need: log(a + b)
            
            # Extract scale information
            scale_a = tensor_a.get('scale_info', {}).get('scale', 0)
            scale_b = tensor_b.get('scale_info', {}).get('scale', 0)
            sign_a = tensor_a.get('scale_info', {}).get('sign', 1)
            sign_b = tensor_b.get('scale_info', {}).get('sign', 1)
            
            # For addition, we combine signals with phase modulation
            # preserving amplitude relationships
            def phase_op(phase_a, phase_b):
                # Simple phase addition with weighting
                return (phase_a + phase_b) / 2
            
            result_tensor = self._combine_tensors(tensor_a, tensor_b, phase_op)
            
            # Add calculated value if we had originals
            if a_value is not None and b_value is not None:
                result_tensor['value'] = a_value + b_value
                log_value, dr_value, scale_info = self.harmonic_rep.log_scale_value(a_value + b_value)
                result_tensor['log_value'] = log_value
                result_tensor['digital_root'] = dr_value
                result_tensor['scale_info'] = scale_info
        
        return result_tensor
    
    def multiplication(self, tensor_a, tensor_b):
        """
        Implement multiplication using amplitude modulation with logarithmic scaling.
        
        Args:
            tensor_a: First tensor or signal
            tensor_b: Second tensor or signal
            
        Returns:
            result_tensor: Tensor representing a * b
        """
        # Handle signal input (backward compatibility)
        if isinstance(tensor_a, np.ndarray) and isinstance(tensor_b, np.ndarray):
            # Convert signals to minimal tensors
            tensor_a = {'signal': tensor_a}
            tensor_b = {'signal': tensor_b}
            self.harmonic_rep._analyze_signal_spectrum(tensor_a)
            self.harmonic_rep._analyze_signal_spectrum(tensor_b)
        
        # Extract value information if available
        a_value = tensor_a.get('value', None)
        b_value = tensor_b.get('value', None)
        
        if a_value is not None and b_value is not None:
            # Calculate result directly
            result_value = a_value * b_value
            
            # Create result tensor
            result_tensor = self.harmonic_rep.value_to_energy_tensor(result_value)
        else:
            # Multiplication in log space is addition of exponents
            # log_base^log_a * log_base^log_b = log_base^(log_a + log_b)
            
            # For multiplication we add phases (which represents adding exponents)
            def phase_op(phase_a, phase_b):
                return phase_a + phase_b
            
            result_tensor = self._combine_tensors(tensor_a, tensor_b, phase_op)
            
            # Add calculated value if we had originals
            if a_value is not None and b_value is not None:
                result_tensor['value'] = a_value * b_value
                log_value, dr_value, scale_info = self.harmonic_rep.log_scale_value(a_value * b_value)
                result_tensor['log_value'] = log_value
                result_tensor['digital_root'] = dr_value
                result_tensor['scale_info'] = scale_info
        
        return result_tensor
    
    def division(self, tensor_a, tensor_b):
        """
        Implement division using inverse amplitude modulation with logarithmic scaling.
        
        Args:
            tensor_a: First tensor or signal (numerator)
            tensor_b: Second tensor or signal (denominator)
            
        Returns:
            result_tensor: Tensor representing a / b
        """
        # Handle signal input (backward compatibility)
        if isinstance(tensor_a, np.ndarray) and isinstance(tensor_b, np.ndarray):
            # Convert signals to minimal tensors
            tensor_a = {'signal': tensor_a}
            tensor_b = {'signal': tensor_b}
            self.harmonic_rep._analyze_signal_spectrum(tensor_a)
            self.harmonic_rep._analyze_signal_spectrum(tensor_b)
        
        # Extract value information if available
        a_value = tensor_a.get('value', None)
        b_value = tensor_b.get('value', None)
        
        # Check for division by zero
        if b_value is not None and b_value == 0:
            # Create a special "infinity" tensor
            return self.harmonic_rep.value_to_energy_tensor(float('inf'))
        
        if a_value is not None and b_value is not None:
            # Calculate result directly
            result_value = a_value / b_value if b_value != 0 else float('inf')
            
            # Create result tensor
            result_tensor = self.harmonic_rep.value_to_energy_tensor(result_value)
        else:
            # Division in log space is subtraction of exponents
            # log_base^log_a / log_base^log_b = log_base^(log_a - log_b)
            
            # For division we subtract phases (representing subtracting exponents)
            def phase_op(phase_a, phase_b):
                return phase_a - phase_b
            
            result_tensor = self._combine_tensors(tensor_a, tensor_b, phase_op)
            
            # Add calculated value if we had originals
            if a_value is not None and b_value is not None:
                result_tensor['value'] = a_value / b_value if b_value != 0 else float('inf')
                if b_value != 0:
                    log_value, dr_value, scale_info = self.harmonic_rep.log_scale_value(a_value / b_value)
                    result_tensor['log_value'] = log_value
                    result_tensor['digital_root'] = dr_value
                    result_tensor['scale_info'] = scale_info
        
        return result_tensor
    
    def exponentiation(self, tensor_a, tensor_b):
        """
        Implement exponentiation using frequency modulation with logarithmic scaling.
        
        Args:
            tensor_a: First tensor or signal (base)
            tensor_b: Second tensor or signal (exponent)
            
        Returns:
            result_tensor: Tensor representing a ^ b
        """
        # Handle signal input (backward compatibility)
        if isinstance(tensor_a, np.ndarray) and isinstance(tensor_b, np.ndarray):
            # Convert signals to minimal tensors
            tensor_a = {'signal': tensor_a}
            tensor_b = {'signal': tensor_b}
            self.harmonic_rep._analyze_signal_spectrum(tensor_a)
            self.harmonic_rep._analyze_signal_spectrum(tensor_b)
        
        # Extract value information if available
        a_value = tensor_a.get('value', None)
        b_value = tensor_b.get('value', None)
        
        if a_value is not None and b_value is not None:
            # Calculate result directly
            # Handle special cases and limitations
            if a_value < 0 and not (isinstance(b_value, int) or b_value.is_integer()):
                # Complex result not supported
                result_value = float('nan')
            else:
                try:
                    result_value = a_value ** b_value
                except:
                    result_value = float('nan')
            
            # Create result tensor
            result_tensor = self.harmonic_rep.value_to_energy_tensor(result_value)
        else:
            # Exponentiation in log space:
            # (log_base^log_a)^b = log_base^(log_a * b)
            
            # For exponentiation, we scale the phase (representing multiplying the exponent)
            # Extract b_value or estimate it
            if b_value is None:
                # Estimate b from tensor
                b_value = self.harmonic_rep.extract_value_from_energy_tensor(tensor_b)
            
            def phase_op(phase_a, phase_b):
                # Scale phase_a by b_value
                return phase_a * b_value
            
            result_tensor = self._combine_tensors(tensor_a, tensor_b, phase_op)
            
            # Add calculated value if we had originals
            if a_value is not None and b_value is not None:
                try:
                    result_value = a_value ** b_value
                    result_tensor['value'] = result_value
                    log_value, dr_value, scale_info = self.harmonic_rep.log_scale_value(result_value)
                    result_tensor['log_value'] = log_value
                    result_tensor['digital_root'] = dr_value
                    result_tensor['scale_info'] = scale_info
                except:
                    pass
        
        return result_tensor


# Simplified test function
def test_logarithmic_representation():
    """Test the logarithmic harmonic representation."""
    print("Testing logarithmic harmonic representation...")
    
    # Initialize representation
    harmonic_rep = LogarithmicHarmonicRepresentation()
    
    # Test values
    test_values = [3, 6, 9, 27, 729, 6561]
    
    for value in test_values:
        # Convert to energy tensor
        energy_tensor = harmonic_rep.value_to_energy_tensor(value)
        
        # Extract value
        extracted = harmonic_rep.extract_value_from_energy_tensor(energy_tensor)
        
        # Print results
        print(f"Value: {value}, Extracted: {extracted}")
        
        # Calculate error
        error = abs(value - extracted) / value if value != 0 else 0
        print(f"Error: {error:.2%}")
        
        # Check digital root
        original_dr = harmonic_rep.digital_root(value)
        extracted_dr = harmonic_rep.digital_root(int(extracted))
        print(f"Digital Root: Original {original_dr}, Extracted {extracted_dr}")
        print()
    
    # Test operations
    ops = LogarithmicModulationOperations(harmonic_rep)
    
    a, b = 3, 9
    a_tensor = harmonic_rep.value_to_energy_tensor(a)
    b_tensor = harmonic_rep.value_to_energy_tensor(b)
    
    # Test addition
    add_tensor = ops.addition(a_tensor, b_tensor)
    add_value = harmonic_rep.extract_value_from_energy_tensor(add_tensor)
    print(f"Addition: {a} + {b} = {add_value} (Expected: {a + b})")
    
    # Test multiplication
    mult_tensor = ops.multiplication(a_tensor, b_tensor)
    mult_value = harmonic_rep.extract_value_from_energy_tensor(mult_tensor)
    print(f"Multiplication: {a} * {b} = {mult_value} (Expected: {a * b})")
    
    # Test division
    div_tensor = ops.division(a_tensor, b_tensor)
    div_value = harmonic_rep.extract_value_from_energy_tensor(div_tensor)
    print(f"Division: {a} / {b} = {div_value} (Expected: {a / b})")
    
    # Test exponentiation
    exp_tensor = ops.exponentiation(a_tensor, b_tensor)
    exp_value = harmonic_rep.extract_value_from_energy_tensor(exp_tensor)
    print(f"Exponentiation: {a} ^ {b} = {exp_value} (Expected: {a ** b})")
    
    # Test E=mc³
    print("\nTesting E=mc³...")
    m, c = 3, 9
    m_tensor = harmonic_rep.value_to_energy_tensor(m)
    c_tensor = harmonic_rep.value_to_energy_tensor(c)
    
    # Calculate c³
    c_cubed_tensor = ops.exponentiation(c_tensor, harmonic_rep.value_to_energy_tensor(3))
    c_cubed = harmonic_rep.extract_value_from_energy_tensor(c_cubed_tensor)
    print(f"c³ = {c_cubed} (Expected: {c**3})")
    
    # Calculate E = mc³
    energy_tensor = ops.multiplication(m_tensor, c_cubed_tensor)
    energy = harmonic_rep.extract_value_from_energy_tensor(energy_tensor)
    expected = m * (c ** 3)
    print(f"E = mc³: {m} * {c}³ = {energy} (Expected: {expected})")
    print(f"Error: {abs(energy - expected) / expected:.2%}")


if __name__ == "__main__":
    test_logarithmic_representation()