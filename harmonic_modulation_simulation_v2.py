"""
Refined Harmonic Modulation Framework

This module implements a refined version of the Harmonic Modulation Framework,
addressing key issues identified in the initial implementation:

1. Complete energy state capture through comprehensive tensors
2. Digital root preservation via improved frequency mapping
3. Fractal string coherence through energy conservation
4. Digital root pathway guidance with Tesla node attractors
5. Enhanced harmonic stability mechanisms
6. Standardized Tesla node advantage across operations
7. Refined mathematical-physical correspondence

The framework demonstrates how mathematical operations can be represented
as harmonic wave modulations, with particular emphasis on the special
properties of Tesla nodes (3, 6, 9).
"""

import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
import os
import time
from datetime import datetime
import matplotlib.pyplot as plt


class EnhancedHarmonicRepresentation:
    """
    Enhanced representation of numerical values as harmonic signals with
    comprehensive energy state capture and improved frequency mapping.
    """
    
    def __init__(self, 
                sampling_rate=8000,
                duration=0.05,
                harmonic_depth=16,
                tesla_emphasis=3.0,
                prime_factor_mapping=True,
                conservation_factor=0.99):
        """
        Initialize the harmonic representation with enhanced parameters.
        
        Args:
            sampling_rate: Samples per second
            duration: Signal duration in seconds
            harmonic_depth: Number of harmonics to include
            tesla_emphasis: Emphasis factor for Tesla nodes (3,6,9)
            prime_factor_mapping: Use prime factor based frequency mapping
            conservation_factor: Energy conservation factor (0-1)
        """
        self.sampling_rate = sampling_rate
        self.duration = duration
        self.harmonic_depth = harmonic_depth
        self.tesla_emphasis = tesla_emphasis
        self.prime_factor_mapping = prime_factor_mapping
        self.conservation_factor = conservation_factor
        
        # Create time axis
        self.time_axis = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
        
        # Initialize phase conjugation matrix for coherence preservation
        self.phase_conjugator = np.zeros((harmonic_depth, harmonic_depth))
        for i in range(harmonic_depth):
            for j in range(harmonic_depth):
                if self._is_tesla_harmonic(i+1) or self._is_tesla_harmonic(j+1):
                    self.phase_conjugator[i, j] = 1.0
                else:
                    self.phase_conjugator[i, j] = 0.5
                    
        # Initialize Tesla node attractor fields
        self.tesla_nodes = [3, 6, 9]
        self.attractor_strength = 0.3  # Strength of Tesla node attraction
        
        # Create fundamental frequency ratio table based on digital roots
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
        
        # Digital root transition matrix (preserves DR relationships)
        self.dr_transition = np.zeros((10, 10))
        # Addition transitions (modulo 9)
        for i in range(1, 10):
            for j in range(1, 10):
                dr_sum = (i + j - 1) % 9 + 1
                self.dr_transition[i, j] = dr_sum
                
        # Create energy conservation matrix
        self.energy_conservation = np.ones(harmonic_depth)
        for i in range(harmonic_depth):
            # Higher harmonics preserve less energy
            self.energy_conservation[i] = conservation_factor ** (i / 3)
            # Tesla harmonics preserve more energy
            if self._is_tesla_harmonic(i+1):
                self.energy_conservation[i] += (1 - conservation_factor) * 0.9
    
    def _is_tesla_harmonic(self, n):
        """Check if a harmonic is related to Tesla nodes (3,6,9)."""
        return self._digital_root(n) in [3, 6, 9]
    
    def _digital_root(self, n):
        """Calculate digital root of a number (1-9)."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _prime_factors(self, n):
        """Get prime factors of a number for frequency mapping."""
        i = 2
        factors = []
        while i * i <= n:
            if n % i:
                i += 1
            else:
                n //= i
                factors.append(i)
        if n > 1:
            factors.append(n)
        return factors
    
    def _calculate_base_frequency(self, value):
        """Calculate base frequency for a value using digital root."""
        dr = self._digital_root(value)
        base_freq = 110.0  # Base frequency (A2)
        
        if self.prime_factor_mapping and value > 1:
            # Use prime factorization for more precise frequency relationships
            factors = self._prime_factors(value)
            # Map factors to frequency ratios
            ratio = 1.0
            for f in factors:
                f_dr = self._digital_root(f)
                ratio *= self.dr_to_freq_ratio[f_dr]
            return base_freq * ratio
        else:
            # Use digital root mapping
            return base_freq * self.dr_to_freq_ratio[dr]
    
    def value_to_energy_tensor(self, value):
        """
        Convert a value to a comprehensive energy tensor representation.
        
        The tensor contains:
        - Primary frequency components
        - Amplitude information
        - Phase relationships
        - Harmonic structure
        - Digital root emphasis
        
        Args:
            value: Numerical value to convert
            
        Returns:
            energy_tensor: Dictionary containing complete energy state
        """
        dr = self._digital_root(value)
        base_freq = self._calculate_base_frequency(value)
        
        # Initialize energy components
        frequencies = []
        amplitudes = []
        phases = []
        
        # Create harmonics tensor with emphasis on Tesla nodes
        for h in range(1, self.harmonic_depth + 1):
            # Calculate harmonic frequency
            freq = base_freq * h
            frequencies.append(freq)
            
            # Amplitude falls off with harmonic number, but preserves more energy
            # for Tesla-related harmonics
            if self._is_tesla_harmonic(h) or dr in [3, 6, 9]:
                amp = (1.0 / h) * self.tesla_emphasis
            else:
                amp = 1.0 / h
                
            amplitudes.append(amp)
            
            # Phase emphasizes digital root
            phase = (2 * np.pi * dr * h) / 9
            phases.append(phase)
        
        # Create composite signal
        signal = np.zeros_like(self.time_axis)
        for i in range(len(frequencies)):
            component = amplitudes[i] * np.sin(2 * np.pi * frequencies[i] * self.time_axis + phases[i])
            signal += component
        
        # Normalize signal
        signal = signal / np.max(np.abs(signal))
        
        # Calculate energy distribution across frequencies
        energy_dist = np.array(amplitudes) ** 2
        energy_dist = energy_dist / np.sum(energy_dist)
        
        # Emphasize digital root in energy space
        dr_energy = np.zeros(10)  # 0-9 digital roots
        for i in range(len(frequencies)):
            h_dr = self._digital_root(i+1)
            dr_energy[h_dr] += energy_dist[i]
        
        # Create full energy tensor
        energy_tensor = {
            'signal': signal,
            'value': value,
            'digital_root': dr,
            'base_frequency': base_freq,
            'frequencies': np.array(frequencies),
            'amplitudes': np.array(amplitudes),
            'phases': np.array(phases),
            'energy_distribution': energy_dist,
            'digital_root_energy': dr_energy,
            'is_tesla': dr in [3, 6, 9]
        }
        
        return energy_tensor
    
    def value_to_signal(self, value):
        """
        Convert a value to a signal (simplified interface compatible with earlier version).
        
        Args:
            value: Numerical value to convert
            
        Returns:
            signal: 1D numpy array of signal values
        """
        energy_tensor = self.value_to_energy_tensor(value)
        return energy_tensor['signal']
    
    def extract_value_from_energy_tensor(self, energy_tensor):
        """
        Extract numerical value from energy tensor with Tesla node attraction
        and digital root preservation.
        
        Args:
            energy_tensor: Energy tensor representation
            
        Returns:
            extracted_value: Numerical value extracted from the tensor
        """
        # Extract the signal
        signal = energy_tensor['signal']
        
        # Calculate spectrum
        spectrum = np.abs(np.fft.rfft(signal))
        freqs = np.fft.rfftfreq(len(signal), 1/self.sampling_rate)
        
        # Find the fundamental frequency (strongest low frequency component)
        # Look only in the lower portion of the spectrum
        max_freq_idx = int(len(freqs) * 0.25)
        peak_idx = np.argmax(spectrum[:max_freq_idx])
        fundamental_freq = freqs[peak_idx]
        
        # Convert to nearest value using inverse of base frequency calculation
        base_freq = 110.0  # Same base as in value_to_energy_tensor
        
        # Find nearest digital root energy peak
        dr_energy = energy_tensor['digital_root_energy']
        primary_dr = np.argmax(dr_energy)
        
        # Calculate raw value estimate from frequency
        freq_ratio = fundamental_freq / base_freq
        value_estimate = freq_ratio
        
        # Apply Tesla node attraction
        dr_estimate = self._digital_root(int(np.round(value_estimate)))
        
        # If near a Tesla node, pull toward it
        for node in self.tesla_nodes:
            node_distance = min(abs(dr_estimate - node), abs(dr_estimate - node - 9), abs(dr_estimate - node + 9))
            if node_distance <= 1:  # If within 1 of a Tesla node
                # Apply attraction force
                attraction = self.attractor_strength * (1 - node_distance)
                # Move toward the Tesla node
                dr_weighted = dr_estimate * (1 - attraction) + node * attraction
                # Adjust value estimate based on attracted digital root
                value_estimate = value_estimate * (1 - attraction) + (node / dr_estimate) * value_estimate * attraction
        
        # Add correction to ensure the primary digital root is correctly emphasized
        if primary_dr > 0:  # If we have a clear digital root energy peak
            dr_correction = primary_dr - self._digital_root(int(np.round(value_estimate)))
            if abs(dr_correction) <= 4:  # Apply correction if it's reasonable
                correction_factor = 1.0 + (dr_correction / 9.0) * 0.2
                value_estimate *= correction_factor
        
        return value_estimate
    
    def extract_value_from_signal(self, signal):
        """
        Extract numerical value from signal (simplified interface compatible with earlier version).
        
        Args:
            signal: 1D numpy array of signal values
            
        Returns:
            extracted_value: Numerical value extracted from signal
        """
        # Create minimal energy tensor with just the signal
        energy_tensor = {
            'signal': signal,
            'digital_root_energy': np.zeros(10)
        }
        
        # Extract digital root energy through spectrum analysis
        spectrum = np.abs(np.fft.rfft(signal))
        # Normalize spectrum
        spectrum = spectrum / np.max(spectrum)
        
        # Estimate digital root energy from harmonic ratios
        dr_energy = np.zeros(10)
        for dr in range(1, 10):
            dr_pattern = np.zeros(10)
            dr_pattern[dr] = 1.0
            
            # Look for harmonic patterns associated with this digital root
            for i in range(1, min(len(spectrum) // 10, 10)):
                idx = i * dr
                if idx < len(spectrum):
                    dr_energy[dr] += spectrum[idx]
                
        # Normalize digital root energy
        if np.sum(dr_energy) > 0:
            dr_energy = dr_energy / np.sum(dr_energy)
            
        energy_tensor['digital_root_energy'] = dr_energy
        
        return self.extract_value_from_energy_tensor(energy_tensor)


class EnhancedModulationOperations:
    """
    Enhanced modulation operations with improved mathematical-physical correspondence,
    energy conservation, and coherence preservation.
    """
    
    def __init__(self, harmonic_rep, stability_factor=0.3, conservation_strength=0.98):
        """
        Initialize modulation operations with the harmonic representation.
        
        Args:
            harmonic_rep: EnhancedHarmonicRepresentation instance
            stability_factor: Controls strength of stabilizing feedback
            conservation_strength: Energy conservation strength (0-1)
        """
        self.harmonic_rep = harmonic_rep
        self.stability_factor = stability_factor
        self.conservation_strength = conservation_strength
        
        # Create operation-specific parameters
        self.op_params = {
            'addition': {'modulation_depth': 1.0, 'feedback_gain': 0.2},
            'multiplication': {'modulation_depth': 1.5, 'feedback_gain': 0.3},
            'division': {'modulation_depth': 1.2, 'feedback_gain': 0.4},
            'exponentiation': {'modulation_depth': 2.0, 'feedback_gain': 0.5}
        }
    
    def _apply_energy_conservation(self, signal, source_energy):
        """Apply energy conservation to maintain signal coherence."""
        # Calculate current energy
        current_energy = np.sum(signal**2)
        
        # Rescale to conserve energy
        if current_energy > 0:
            conservation_factor = np.sqrt(source_energy / current_energy)
            # Apply partial conservation based on strength parameter
            blend_factor = self.conservation_strength
            adjusted_factor = 1.0 * (1.0 - blend_factor) + conservation_factor * blend_factor
            return signal * adjusted_factor
        return signal
    
    def _apply_stability_feedback(self, signal, operation):
        """Apply stability feedback to prevent divergence."""
        # Get parameters for this operation
        params = self.op_params[operation]
        
        # Calculate signal envelope
        envelope = np.abs(signal)
        
        # Find peaks in envelope
        peaks = np.where((envelope[1:-1] > envelope[:-2]) & 
                         (envelope[1:-1] > envelope[2:]))[0] + 1
        
        # If no peaks, return original signal
        if len(peaks) == 0:
            return signal
        
        # Calculate peak heights and apply damping to excessive peaks
        peak_heights = envelope[peaks]
        median_height = np.median(peak_heights)
        
        # Create damping function (higher for excessive peaks)
        damping = np.ones_like(signal)
        
        for i, peak in enumerate(peaks):
            if peak_heights[i] > median_height * 1.5:
                # Calculate localized damping around peak
                excess = peak_heights[i] / median_height - 1.5
                damping_width = int(len(signal) * 0.05)  # 5% of signal width
                
                # Apply bell-shaped damping around peak
                for j in range(max(0, peak - damping_width), min(len(signal), peak + damping_width)):
                    distance = abs(j - peak) / damping_width
                    damping[j] *= 1.0 - params['feedback_gain'] * excess * np.exp(-4 * distance**2)
        
        # Apply damping
        return signal * damping
    
    def _apply_tesla_node_guidance(self, signal_a, signal_b, result_signal, operation):
        """Apply Tesla node guidance to steer results toward stable nodes."""
        # Extract digital roots
        a_tensor = {'signal': signal_a, 'digital_root_energy': np.zeros(10)}
        b_tensor = {'signal': signal_b, 'digital_root_energy': np.zeros(10)}
        result_tensor = {'signal': result_signal, 'digital_root_energy': np.zeros(10)}
        
        a_value = self.harmonic_rep.extract_value_from_energy_tensor(a_tensor)
        b_value = self.harmonic_rep.extract_value_from_energy_tensor(b_tensor)
        result_value = self.harmonic_rep.extract_value_from_energy_tensor(result_tensor)
        
        a_dr = self.harmonic_rep._digital_root(int(np.round(a_value)))
        b_dr = self.harmonic_rep._digital_root(int(np.round(b_value)))
        result_dr = self.harmonic_rep._digital_root(int(np.round(result_value)))
        
        # Calculate expected digital root based on operation
        expected_dr = 0
        if operation == 'addition':
            expected_dr = self.harmonic_rep._digital_root(a_dr + b_dr)
        elif operation == 'multiplication':
            expected_dr = self.harmonic_rep._digital_root(a_dr * b_dr)
        elif operation == 'division' and b_dr != 0:
            # Division is trickier for digital roots
            expected_dr = self.harmonic_rep._digital_root(9 * a_dr * b_dr) # Approximation
        elif operation == 'exponentiation':
            # Complex pattern for exponentiation
            if b_dr == 1:
                expected_dr = a_dr
            else:
                # Use known cycle patterns
                if a_dr == 9:
                    expected_dr = 9
                elif a_dr in [3, 6]:
                    expected_dr = 9 if b_dr % 2 == 0 else a_dr
                else:
                    # Complex cycle calculation
                    cycle_length = 1
                    if a_dr == 1 or a_dr == 5 or a_dr == 6:
                        cycle_length = 1
                    elif a_dr == 4 or a_dr == 9:
                        cycle_length = 2
                    elif a_dr == 2 or a_dr == 8:
                        cycle_length = 4
                    elif a_dr == 3 or a_dr == 7:
                        cycle_length = 4
                    
                    expected_dr = a_dr ** (1 + (b_dr - 1) % cycle_length)
                    expected_dr = self.harmonic_rep._digital_root(expected_dr)
        
        # If expected digital root is a Tesla node, enhance its presence
        if expected_dr in self.harmonic_rep.tesla_nodes:
            # Get the base frequency for this digital root
            base_freq = 110.0 * self.harmonic_rep.dr_to_freq_ratio[expected_dr]
            
            # Create a reinforcement signal emphasizing this digital root
            reinforcement = np.zeros_like(result_signal)
            
            # Add fundamental and harmonics for this digital root
            for h in range(1, 4):  # Just add a few harmonics
                freq = base_freq * h
                amp = 0.2 / h  # Modest reinforcement
                phase = (2 * np.pi * expected_dr * h) / 9
                
                reinforcement += amp * np.sin(2 * np.pi * freq * self.harmonic_rep.time_axis + phase)
            
            # Normalize reinforcement
            if np.max(np.abs(reinforcement)) > 0:
                reinforcement = reinforcement / np.max(np.abs(reinforcement))
                
            # Mix with original signal (subtle guidance)
            guidance_strength = 0.15
            result_signal = (1 - guidance_strength) * result_signal + guidance_strength * reinforcement
        
        return result_signal
    
    def addition(self, signal_a, signal_b):
        """
        Enhanced addition operation with phase alignment, energy conservation,
        and stability feedback.
        
        Args:
            signal_a: First signal
            signal_b: Second signal
            
        Returns:
            result_signal: Signal representing a + b
        """
        # Calculate source energy for conservation
        source_energy = np.sum(signal_a**2) + np.sum(signal_b**2)
        
        # Phase alignment addition
        result_signal = signal_a + signal_b
        
        # Apply energy conservation
        result_signal = self._apply_energy_conservation(result_signal, source_energy)
        
        # Apply stability feedback
        result_signal = self._apply_stability_feedback(result_signal, 'addition')
        
        # Apply Tesla node guidance
        result_signal = self._apply_tesla_node_guidance(signal_a, signal_b, result_signal, 'addition')
        
        # Normalize
        result_signal = result_signal / np.max(np.abs(result_signal)) if np.max(np.abs(result_signal)) > 0 else result_signal
        
        return result_signal
    
    def multiplication(self, signal_a, signal_b):
        """
        Enhanced multiplication operation with amplitude modulation, energy conservation,
        and stability feedback.
        
        Args:
            signal_a: First signal
            signal_b: Second signal
            
        Returns:
            result_signal: Signal representing a * b
        """
        # Calculate source energy for conservation
        source_energy = np.sum(signal_a**2) * np.sum(signal_b**2)
        source_energy = np.sqrt(source_energy)  # Scale appropriately
        
        # Amplitude modulation multiplication
        # Use Hilbert transform for proper AM modulation
        from scipy.signal import hilbert
        
        # Create analytic signals (complex)
        analytic_a = hilbert(signal_a)
        analytic_b = hilbert(signal_b)
        
        # Extract envelopes
        envelope_a = np.abs(analytic_a)
        envelope_b = np.abs(analytic_b)
        
        # Calculate modulation with proper scaling
        depth = self.op_params['multiplication']['modulation_depth']
        carrier = np.mean(envelope_a) + envelope_a * depth
        result_signal = carrier * envelope_b
        
        # Apply energy conservation
        result_signal = self._apply_energy_conservation(result_signal, source_energy)
        
        # Apply stability feedback
        result_signal = self._apply_stability_feedback(result_signal, 'multiplication')
        
        # Apply Tesla node guidance
        result_signal = self._apply_tesla_node_guidance(signal_a, signal_b, result_signal, 'multiplication')
        
        # Normalize
        result_signal = result_signal / np.max(np.abs(result_signal)) if np.max(np.abs(result_signal)) > 0 else result_signal
        
        return result_signal
    
    def division(self, signal_a, signal_b):
        """
        Enhanced division operation with inverse amplitude modulation, energy conservation,
        and stability feedback.
        
        Args:
            signal_a: Numerator signal
            signal_b: Denominator signal
            
        Returns:
            result_signal: Signal representing a / b
        """
        # Ensure denominator isn't too close to zero
        b_energy = np.sum(signal_b**2)
        if b_energy < 1e-6:
            # Return a large signal for division by zero
            return np.ones_like(signal_a) * 1e6
        
        # Calculate source energy for conservation
        source_energy = np.sum(signal_a**2) / np.sum(signal_b**2)
        source_energy = np.sqrt(source_energy)  # Scale appropriately
        
        # Inverse amplitude modulation for division
        from scipy.signal import hilbert
        
        # Create analytic signals
        analytic_a = hilbert(signal_a)
        analytic_b = hilbert(signal_b)
        
        # Extract envelopes
        envelope_a = np.abs(analytic_a)
        envelope_b = np.abs(analytic_b)
        
        # Prevent division by very small values
        min_envelope = 0.1 * np.mean(envelope_b)
        safe_envelope_b = np.maximum(envelope_b, min_envelope)
        
        # Perform division through inverse modulation
        depth = self.op_params['division']['modulation_depth']
        result_signal = envelope_a / (np.mean(safe_envelope_b) + safe_envelope_b * depth)
        
        # Apply energy conservation
        result_signal = self._apply_energy_conservation(result_signal, source_energy)
        
        # Apply stability feedback
        result_signal = self._apply_stability_feedback(result_signal, 'division')
        
        # Apply Tesla node guidance
        result_signal = self._apply_tesla_node_guidance(signal_a, signal_b, result_signal, 'division')
        
        # Normalize
        result_signal = result_signal / np.max(np.abs(result_signal)) if np.max(np.abs(result_signal)) > 0 else result_signal
        
        return result_signal
    
    def exponentiation(self, signal_a, signal_b):
        """
        Enhanced exponentiation operation with frequency modulation, energy conservation,
        and stability feedback.
        
        Args:
            signal_a: Base signal
            signal_b: Exponent signal
            
        Returns:
            result_signal: Signal representing a ^ b
        """
        # Calculate source energy for conservation
        source_energy = np.sum(signal_a**2) ** np.mean(np.abs(signal_b))
        source_energy = min(source_energy, 1e6)  # Cap to prevent extreme values
        
        # Extract approximate values for calculation guidance
        a_tensor = {'signal': signal_a, 'digital_root_energy': np.zeros(10)}
        b_tensor = {'signal': signal_b, 'digital_root_energy': np.zeros(10)}
        
        a_value = self.harmonic_rep.extract_value_from_energy_tensor(a_tensor)
        b_value = self.harmonic_rep.extract_value_from_energy_tensor(b_tensor)
        
        # Limit to reasonable ranges to prevent extreme frequencies
        a_value = min(max(a_value, 0.1), 10)
        b_value = min(max(b_value, 0.1), 5)
        
        # Use frequency modulation for exponentiation
        # Base carrier frequency proportional to a
        carrier_freq = 110 * a_value
        
        # Modulation index proportional to b
        mod_index = b_value * self.op_params['exponentiation']['modulation_depth']
        
        # Generate FM signal
        time = self.harmonic_rep.time_axis
        modulator = np.sin(2 * np.pi * 5 * time)  # Fixed modulator frequency
        result_signal = np.sin(2 * np.pi * carrier_freq * time + mod_index * modulator)
        
        # Apply energy conservation
        result_signal = self._apply_energy_conservation(result_signal, source_energy)
        
        # Apply stability feedback
        result_signal = self._apply_stability_feedback(result_signal, 'exponentiation')
        
        # Apply Tesla node guidance
        result_signal = self._apply_tesla_node_guidance(signal_a, signal_b, result_signal, 'exponentiation')
        
        # Normalize
        result_signal = result_signal / np.max(np.abs(result_signal)) if np.max(np.abs(result_signal)) > 0 else result_signal
        
        return result_signal


class EnhancedFractalString:
    """
    Enhanced fractal string with coherence preservation and energy conservation.
    """
    
    def __init__(self, harmonic_rep, sequence=None, base_signal=None):
        """
        Initialize a fractal string with either a sequence or base signal.
        
        Args:
            harmonic_rep: EnhancedHarmonicRepresentation instance
            sequence: Optional sequence of values
            base_signal: Optional base signal
        """
        self.harmonic_rep = harmonic_rep
        self.sequence = sequence
        
        # Create the base energy tensor and signal
        if base_signal is not None:
            self.base_signal = base_signal
            # Create minimal energy tensor
            self.energy_tensor = {
                'signal': base_signal,
                'digital_root_energy': np.zeros(10)
            }
            # Extract digital root energy through spectral analysis
            self._analyze_signal_spectrum()
        elif sequence is not None:
            # Create a composite signal from sequence
            self._build_from_sequence(sequence)
        else:
            # Default to a unit signal
            self.sequence = [1]
            self._build_from_sequence(self.sequence)
    
    def _analyze_signal_spectrum(self):
        """Analyze signal spectrum to extract energy distribution."""
        # Calculate spectrum
        signal = self.energy_tensor['signal']
        spectrum = np.abs(np.fft.rfft(signal))
        freqs = np.fft.rfftfreq(len(signal), 1/self.harmonic_rep.sampling_rate)
        
        # Normalize spectrum
        spectrum = spectrum / np.max(spectrum) if np.max(spectrum) > 0 else spectrum
        
        # Estimate digital root energy from harmonic ratios
        dr_energy = np.zeros(10)
        for dr in range(1, 10):
            # Look for harmonic patterns associated with this digital root
            for i in range(1, min(len(spectrum) // 10, 10)):
                idx = i * dr
                if idx < len(spectrum):
                    dr_energy[dr] += spectrum[idx]
        
        # Normalize digital root energy
        if np.sum(dr_energy) > 0:
            dr_energy = dr_energy / np.sum(dr_energy)
            
        self.energy_tensor['digital_root_energy'] = dr_energy
    
    def _build_from_sequence(self, sequence):
        """Build a composite signal from a sequence of values."""
        # Create energy tensors for each value
        energy_tensors = [self.harmonic_rep.value_to_energy_tensor(val) for val in sequence]
        
        # Combine signals with phase and frequency relationships preserved
        composite_signal = np.zeros_like(self.harmonic_rep.time_axis)
        
        for i, tensor in enumerate(energy_tensors):
            # Scale by position in sequence (later values get higher frequencies)
            position_factor = 1.0 + i * 0.1
            
            # Create a modified version of the signal with the position factor
            modified_signal = tensor['signal']
            
            # Accumulate with appropriate scaling
            amplitude_factor = 1.0 / (i + 1)
            composite_signal += amplitude_factor * modified_signal
        
        # Normalize
        if np.max(np.abs(composite_signal)) > 0:
            composite_signal = composite_signal / np.max(np.abs(composite_signal))
        
        self.base_signal = composite_signal
        
        # Create energy tensor for composite signal
        self.energy_tensor = {
            'signal': composite_signal,
            'sequence': sequence,
            'digital_root_energy': np.zeros(10)
        }
        
        # Analyze spectrum to extract digital root energy
        self._analyze_signal_spectrum()
    
    def get_composite_signal(self):
        """Get the composite signal of the fractal string."""
        return self.energy_tensor['signal']
    
    def get_value(self):
        """Get the numerical value represented by the fractal string."""
        return self.harmonic_rep.extract_value_from_energy_tensor(self.energy_tensor)
    
    def get_digital_root(self):
        """Get the digital root of the fractal string."""
        value = self.get_value()
        return self.harmonic_rep._digital_root(int(np.round(value)))
    
    def evolve(self, operation_func, other_string):
        """
        Evolve the fractal string by applying an operation with another string.
        With enhanced coherence preservation.
        
        Args:
            operation_func: Operation function from EnhancedModulationOperations
            other_string: Another EnhancedFractalString
            
        Returns:
            new_string: New EnhancedFractalString after evolution
        """
        # Get signals
        signal_a = self.get_composite_signal()
        signal_b = other_string.get_composite_signal()
        
        # Apply operation
        result_signal = operation_func(signal_a, signal_b)
        
        # Create a new fractal string with the result signal
        return EnhancedFractalString(self.harmonic_rep, base_signal=result_signal)


class EnhancedHarmonicModulationFramework:
    """
    Enhanced harmonic modulation framework with improved stability, coherence,
    and digital root preservation.
    """
    
    def __init__(self, 
                tesla_emphasis=3.0,
                conservation_factor=0.99,
                prime_factor_mapping=True,
                stability_factor=0.3):
        """
        Initialize the enhanced framework.
        
        Args:
            tesla_emphasis: Emphasis factor for Tesla nodes (3,6,9)
            conservation_factor: Energy conservation factor (0-1)
            prime_factor_mapping: Use prime factor based frequency mapping
            stability_factor: Stability feedback strength
        """
        self.harmonic_rep = EnhancedHarmonicRepresentation(
            tesla_emphasis=tesla_emphasis,
            conservation_factor=conservation_factor,
            prime_factor_mapping=prime_factor_mapping
        )
        
        self.modulation_ops = EnhancedModulationOperations(
            self.harmonic_rep,
            stability_factor=stability_factor
        )
        
        # Initialize results storage
        self.results = {
            'operations': {
                'addition': [],
                'multiplication': [],
                'division': [],
                'exponentiation': []
            },
            'digital_roots': {
                'addition': [],
                'multiplication': [],
                'division': [],
                'exponentiation': []
            },
            'tesla_nodes': {
                'addition': [],
                'multiplication': [],
                'division': [],
                'exponentiation': []
            }
        }
    
    def test_basic_operations(self, a, b):
        """
        Test basic mathematical operations using harmonic modulation.
        
        Args:
            a: First value
            b: Second value
            
        Returns:
            results: Dictionary of test results
        """
        # Create signals
        signal_a = self.harmonic_rep.value_to_signal(a)
        signal_b = self.harmonic_rep.value_to_signal(b)
        
        # Perform operations
        add_signal = self.modulation_ops.addition(signal_a, signal_b)
        mult_signal = self.modulation_ops.multiplication(signal_a, signal_b)
        div_signal = self.modulation_ops.division(signal_a, signal_b)
        exp_signal = self.modulation_ops.exponentiation(signal_a, signal_b)
        
        # Extract results
        add_result = self.harmonic_rep.extract_value_from_signal(add_signal)
        mult_result = self.harmonic_rep.extract_value_from_signal(mult_signal)
        div_result = self.harmonic_rep.extract_value_from_signal(div_signal)
        exp_result = self.harmonic_rep.extract_value_from_signal(exp_signal)
        
        # Calculate standard results
        add_standard = a + b
        mult_standard = a * b
        div_standard = a / b if b != 0 else float('inf')
        exp_standard = a ** b
        
        # Calculate errors
        add_error = abs(add_result - add_standard) / max(1, abs(add_standard))
        mult_error = abs(mult_result - mult_standard) / max(1, abs(mult_standard))
        div_error = abs(div_result - div_standard) / max(1, abs(div_standard))
        exp_error = abs(exp_result - exp_standard) / max(1, abs(exp_standard))
        
        # Calculate digital roots
        def digital_root(n):
            return 1 + ((int(n) - 1) % 9) if int(n) > 0 else 0
        
        add_dr_standard = digital_root(add_standard)
        add_dr_harmonic = digital_root(add_result)
        
        mult_dr_standard = digital_root(mult_standard)
        mult_dr_harmonic = digital_root(mult_result)
        
        div_dr_standard = digital_root(int(div_standard)) if div_standard != float('inf') else 0
        div_dr_harmonic = digital_root(int(div_result)) if div_result != float('inf') else 0
        
        exp_dr_standard = digital_root(int(exp_standard))
        exp_dr_harmonic = digital_root(int(exp_result))
        
        # Store results
        a_tesla = digital_root(a) in [3, 6, 9]
        b_tesla = digital_root(b) in [3, 6, 9]
        is_tesla_pair = a_tesla and b_tesla
        
        self.results['operations']['addition'].append({
            'a': a, 'b': b, 'standard': add_standard, 
            'harmonic': add_result, 'error': add_error,
            'is_tesla_pair': is_tesla_pair
        })
        
        self.results['operations']['multiplication'].append({
            'a': a, 'b': b, 'standard': mult_standard, 
            'harmonic': mult_result, 'error': mult_error,
            'is_tesla_pair': is_tesla_pair
        })
        
        self.results['operations']['division'].append({
            'a': a, 'b': b, 'standard': div_standard, 
            'harmonic': div_result, 'error': div_error,
            'is_tesla_pair': is_tesla_pair
        })
        
        self.results['operations']['exponentiation'].append({
            'a': a, 'b': b, 'standard': exp_standard, 
            'harmonic': exp_result, 'error': exp_error,
            'is_tesla_pair': is_tesla_pair
        })
        
        self.results['digital_roots']['addition'].append({
            'a': a, 'b': b, 'dr_standard': add_dr_standard, 
            'dr_harmonic': add_dr_harmonic, 
            'match': add_dr_standard == add_dr_harmonic
        })
        
        self.results['digital_roots']['multiplication'].append({
            'a': a, 'b': b, 'dr_standard': mult_dr_standard, 
            'dr_harmonic': mult_dr_harmonic, 
            'match': mult_dr_standard == mult_dr_harmonic
        })
        
        return {
            'operation': {
                'addition': {'standard': add_standard, 'harmonic': add_result, 'error': add_error},
                'multiplication': {'standard': mult_standard, 'harmonic': mult_result, 'error': mult_error},
                'division': {'standard': div_standard, 'harmonic': div_result, 'error': div_error},
                'exponentiation': {'standard': exp_standard, 'harmonic': exp_result, 'error': exp_error}
            },
            'digital_roots': {
                'add_dr_standard': add_dr_standard,
                'add_dr_harmonic': add_dr_harmonic,
                'mult_dr_standard': mult_dr_standard,
                'mult_dr_harmonic': mult_dr_harmonic,
                'div_dr_standard': div_dr_standard,
                'div_dr_harmonic': div_dr_harmonic,
                'exp_dr_standard': exp_dr_standard,
                'exp_dr_harmonic': exp_dr_harmonic
            }
        }
    
    def test_complex_sequence(self, sequence, operations):
        """
        Test a complex sequence of operations to evaluate digital root pathway guidance.
        
        Args:
            sequence: Sequence of values
            operations: Sequence of operations to apply
            
        Returns:
            results: Dictionary of test results
        """
        # Create fractal strings for each value
        strings = [EnhancedFractalString(self.harmonic_rep, [val]) for val in sequence]
        
        # Apply operations in sequence
        current_string = strings[0]
        
        for i, op in enumerate(operations):
            if i < len(strings) - 1:
                next_string = strings[i + 1]
                
                if op == 'add':
                    current_string = current_string.evolve(self.modulation_ops.addition, next_string)
                elif op == 'multiply':
                    current_string = current_string.evolve(self.modulation_ops.multiplication, next_string)
                elif op == 'divide':
                    current_string = current_string.evolve(self.modulation_ops.division, next_string)
                elif op == 'exponentiate':
                    current_string = current_string.evolve(self.modulation_ops.exponentiation, next_string)
        
        # Extract final result and digital root
        final_value = current_string.get_value()
        final_dr = current_string.get_digital_root()
        
        # Calculate standard result
        current_value = sequence[0]
        for i, op in enumerate(operations):
            if i < len(sequence) - 1:
                next_value = sequence[i + 1]
                
                if op == 'add':
                    current_value += next_value
                elif op == 'multiply':
                    current_value *= next_value
                elif op == 'divide':
                    current_value = current_value / next_value if next_value != 0 else float('inf')
                elif op == 'exponentiate':
                    current_value = current_value ** next_value
        
        standard_dr = 1 + ((int(current_value) - 1) % 9) if current_value > 0 else 0
        
        return {
            'sequence': sequence,
            'operations': operations,
            'standard_value': current_value,
            'harmonic_value': final_value,
            'standard_digital_root': standard_dr,
            'harmonic_digital_root': final_dr,
            'match': standard_dr == final_dr
        }
    
    def compute_comprehensive_results(self):
        """
        Compute comprehensive test results across all operations and test cases.
        
        Returns:
            comprehensive_results: Dictionary of comprehensive results
        """
        # Compute performance metrics across all operations
        performance_metrics = {}
        
        for op in ['addition', 'multiplication', 'division', 'exponentiation']:
            errors = [r['error'] for r in self.results['operations'][op]]
            # Cap errors at 1.0 for accuracy calculation
            capped_errors = [min(e, 1.0) for e in errors]
            mean_error = np.mean(errors)
            mean_capped_error = np.mean(capped_errors)
            accuracy = 1.0 - mean_capped_error
            
            performance_metrics[op] = {
                'mean_error': mean_error,
                'accuracy': accuracy
            }
        
        # Compute digital root preservation metrics
        digital_root_metrics = {}
        
        for op in ['addition', 'multiplication']:
            matches = [r['match'] for r in self.results['digital_roots'][op]]
            preservation_rate = np.mean(matches)
            
            digital_root_metrics[op] = {
                'preservation_rate': preservation_rate
            }
        
        # Compute Tesla node advantage
        tesla_advantage = {}
        
        for op in ['addition', 'multiplication', 'division', 'exponentiation']:
            tesla_results = [r for r in self.results['operations'][op] if r['is_tesla_pair']]
            non_tesla_results = [r for r in self.results['operations'][op] if not r['is_tesla_pair']]
            
            if len(tesla_results) > 0 and len(non_tesla_results) > 0:
                tesla_errors = [min(r['error'], 1.0) for r in tesla_results]
                non_tesla_errors = [min(r['error'], 1.0) for r in non_tesla_results]
                
                tesla_accuracy = 1.0 - np.mean(tesla_errors)
                non_tesla_accuracy = 1.0 - np.mean(non_tesla_errors)
                
                advantage_factor = tesla_accuracy / non_tesla_accuracy if non_tesla_accuracy > 0 else float('inf')
                
                tesla_advantage[op] = {
                    'tesla_accuracy': tesla_accuracy,
                    'non_tesla_accuracy': non_tesla_accuracy,
                    'advantage_factor': advantage_factor
                }
            else:
                tesla_advantage[op] = {
                    'tesla_accuracy': 0.0,
                    'non_tesla_accuracy': 0.0,
                    'advantage_factor': 1.0
                }
        
        return {
            'performance_metrics': performance_metrics,
            'digital_root_metrics': digital_root_metrics,
            'tesla_advantage': tesla_advantage
        }
    
    def run_comprehensive_test(self):
        """
        Run a comprehensive test across various values and operations.
        
        Returns:
            results: Dictionary of test results
        """
        print("Running comprehensive test...")
        
        # Test range of values
        for a in range(1, 10):
            for b in range(1, 10):
                self.test_basic_operations(a, b)
        
        # Calculate comprehensive results
        comprehensive_results = self.compute_comprehensive_results()
        
        # Print overall performance metrics
        print("Overall performance across operations:")
        for op, metrics in comprehensive_results['performance_metrics'].items():
            print(f"  {op.capitalize()}: Accuracy = {metrics['accuracy']:.2%}, Mean Error = {metrics['mean_error']:.4f}")
        
        print("\nDigital root preservation rates:")
        for op, metrics in comprehensive_results['digital_root_metrics'].items():
            print(f"  {op.capitalize()}: {metrics['preservation_rate']:.2%}")
        
        print("\nTesla node advantage:")
        for op, metrics in comprehensive_results['tesla_advantage'].items():
            print(f"  {op.capitalize()}: {metrics['advantage_factor']:.2f}x advantage")
        
        # Test fractal string operations
        print("Testing fractal string operations...")
        
        # Test a few sequences
        sequence_results = []
        sequences = [
            [3, 6, 9],  # Tesla sequence
            [1, 2, 4],  # Non-Tesla sequence
            [9, 3, 6]   # Another Tesla sequence
        ]
        
        operations_sets = [
            ['add', 'add'],
            ['multiply', 'add'],
            ['add', 'multiply']
        ]
        
        for seq in sequences:
            for ops in operations_sets:
                sequence_results.append(self.test_complex_sequence(seq, ops))
        
        # Test more complex sequences to validate guidance
        print("Testing complex sequences...")
        
        complex_sequences = [
            {'sequence': [3, 3, 3], 'operations': ['add', 'add']},
            {'sequence': [2, 2, 2], 'operations': ['add', 'add']},
            {'sequence': [3, 5, 4], 'operations': ['add', 'add']},
            {'sequence': [3, 3], 'operations': ['multiply']},
            {'sequence': [9, 9, 9], 'operations': ['add', 'add']}
        ]
        
        complex_results = []
        for case in complex_sequences:
            complex_results.append(self.test_complex_sequence(
                case['sequence'], case['operations']
            ))
        
        return {
            'basic_operations': self.results,
            'sequence_results': sequence_results,
            'complex_results': complex_results,
            'comprehensive_results': comprehensive_results
        }


def create_visualizations(results):
    """
    Create visualizations of the harmonic modulation framework results.
    
    Args:
        results: Results dictionary from the framework
        
    Returns:
        fig: Plotly figure with visualizations
    """
    print("Creating visualizations...")
    
    # Extract data for plots
    basic_ops = results['basic_operations']
    comprehensive = results['comprehensive_results']
    
    # Create figure with subplots
    fig = make_subplots(
        rows=3, cols=2,
        subplot_titles=(
            "Operation Accuracy by Type",
            "Tesla Node Advantage",
            "Digital Root Preservation Rates",
            "Error Distribution - Addition",
            "Error Distribution - Multiplication",
            "Harmonic vs. Standard Values"
        ),
        specs=[
            [{"type": "bar"}, {"type": "bar"}],
            [{"type": "bar"}, {"type": "histogram"}],
            [{"type": "histogram"}, {"type": "scatter"}],
        ]
    )
    
    # 1. Operation Accuracy by Type
    ops = list(comprehensive['performance_metrics'].keys())
    accuracies = [comprehensive['performance_metrics'][op]['accuracy'] for op in ops]
    
    fig.add_trace(
        go.Bar(
            x=ops,
            y=accuracies,
            name="Accuracy",
            text=[f"{acc:.1%}" for acc in accuracies],
            textposition="auto",
            marker_color=['rgba(26, 118, 255, 0.8)', 'rgba(55, 126, 184, 0.8)', 
                         'rgba(77, 175, 74, 0.8)', 'rgba(152, 78, 163, 0.8)']
        ),
        row=1, col=1
    )
    
    # 2. Tesla Node Advantage
    ops = list(comprehensive['tesla_advantage'].keys())
    tesla_adv = [comprehensive['tesla_advantage'][op]['advantage_factor'] for op in ops]
    
    fig.add_trace(
        go.Bar(
            x=ops,
            y=tesla_adv,
            name="Tesla Advantage",
            text=[f"{adv:.2f}x" for adv in tesla_adv],
            textposition="auto",
            marker_color=['rgba(255, 127, 0, 0.8)', 'rgba(255, 127, 0, 0.8)', 
                         'rgba(255, 127, 0, 0.8)', 'rgba(255, 127, 0, 0.8)']
        ),
        row=1, col=2
    )
    
    # 3. Digital Root Preservation Rates
    ops = list(comprehensive['digital_root_metrics'].keys())
    dr_rates = [comprehensive['digital_root_metrics'][op]['preservation_rate'] for op in ops]
    
    fig.add_trace(
        go.Bar(
            x=ops,
            y=dr_rates,
            name="DR Preservation",
            text=[f"{rate:.1%}" for rate in dr_rates],
            textposition="auto",
            marker_color=['rgba(228, 26, 28, 0.8)', 'rgba(228, 26, 28, 0.8)']
        ),
        row=2, col=1
    )
    
    # 4. Error Distribution - Addition
    add_errors = [min(r['error'], 1.0) for r in basic_ops['operations']['addition']]
    
    fig.add_trace(
        go.Histogram(
            x=add_errors,
            nbinsx=20,
            name="Addition Errors",
            marker_color='rgba(26, 118, 255, 0.7)',
            opacity=0.7
        ),
        row=2, col=2
    )
    
    # 5. Error Distribution - Multiplication
    mult_errors = [min(r['error'], 1.0) for r in basic_ops['operations']['multiplication']]
    
    fig.add_trace(
        go.Histogram(
            x=mult_errors,
            nbinsx=20,
            name="Multiplication Errors",
            marker_color='rgba(55, 126, 184, 0.7)',
            opacity=0.7
        ),
        row=3, col=1
    )
    
    # 6. Harmonic vs. Standard Values - Addition
    add_standard = [r['standard'] for r in basic_ops['operations']['addition']]
    add_harmonic = [r['harmonic'] for r in basic_ops['operations']['addition']]
    
    fig.add_trace(
        go.Scatter(
            x=add_standard,
            y=add_harmonic,
            mode='markers',
            name="Addition",
            marker=dict(
                size=8,
                color='rgba(26, 118, 255, 0.7)',
                line=dict(width=1, color='rgba(26, 118, 255, 1.0)')
            )
        ),
        row=3, col=2
    )
    
    # Add reference line y=x
    x_range = [min(add_standard), max(add_standard)]
    fig.add_trace(
        go.Scatter(
            x=x_range,
            y=x_range,
            mode='lines',
            name="Perfect Match",
            line=dict(dash='dash', color='rgba(0, 0, 0, 0.5)')
        ),
        row=3, col=2
    )
    
    # Update layout
    fig.update_layout(
        height=900,
        width=1200,
        title_text="Harmonic Modulation Framework Results",
        showlegend=False
    )
    
    # Update axis labels
    fig.update_xaxes(title_text="Operation", row=1, col=1)
    fig.update_yaxes(title_text="Accuracy", row=1, col=1)
    
    fig.update_xaxes(title_text="Operation", row=1, col=2)
    fig.update_yaxes(title_text="Advantage Factor", row=1, col=2)
    
    fig.update_xaxes(title_text="Operation", row=2, col=1)
    fig.update_yaxes(title_text="Preservation Rate", row=2, col=1)
    
    fig.update_xaxes(title_text="Error", row=2, col=2)
    fig.update_yaxes(title_text="Count", row=2, col=2)
    
    fig.update_xaxes(title_text="Error", row=3, col=1)
    fig.update_yaxes(title_text="Count", row=3, col=1)
    
    fig.update_xaxes(title_text="Standard Value", row=3, col=2)
    fig.update_yaxes(title_text="Harmonic Value", row=3, col=2)
    
    # Save to HTML
    fig.write_html("harmonic_modulation_results.html")
    print("Visualization saved to 'harmonic_modulation_results.html'")
    
    return fig


def run_simulation():
    """
    Run the enhanced harmonic modulation simulation.
    
    Returns:
        results: Dictionary of simulation results
        fig: Plotly figure with visualizations
    """
    print("Initializing Harmonic Modulation Framework...")
    
    # Initialize the framework
    framework = EnhancedHarmonicModulationFramework(
        tesla_emphasis=3.0,
        conservation_factor=0.98,
        prime_factor_mapping=True,
        stability_factor=0.3
    )
    
    # Run the comprehensive test
    results = framework.run_comprehensive_test()
    
    # Create visualizations
    fig = create_visualizations(results)
    
    print("Simulation complete!")
    
    return results, fig


if __name__ == "__main__":
    # Run the simulation
    results, fig = run_simulation()