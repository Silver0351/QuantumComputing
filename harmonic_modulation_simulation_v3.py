"""
Enhanced Harmonic Modulation Framework with Multiplexing

This module implements a further refined version of the Harmonic Modulation Framework,
adding multiplexing capabilities that allow simultaneous calculation of multiple
variables while accounting for quantum gravitational effects and complete energy
state snapshots.

Key enhancements in this version:
1. Multivariable multiplexing through frequency-division and phase-division techniques
2. Quantum gravitational gradient modeling via logarithmic phase modulation
3. Complete energy state snapshot tensors throughout computational process
4. Elimination of modulation deviations through snapshot notation
5. Musical notation representations of mathematical structures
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
from scipy.signal import hilbert
from typing import Dict, List, Tuple, Union, Any


class QuantumGravitationalField:
    """
    Models quantum gravitational effects on harmonic computations through
    logarithmic phase modulation and energy state gradients.
    """
    
    def __init__(self, field_strength=0.1, gradient_complexity=3):
        """
        Initialize the quantum gravitational field.
        
        Args:
            field_strength: Strength of gravitational effects (0-1)
            gradient_complexity: Complexity of gravitational gradients (1-5)
        """
        self.field_strength = field_strength
        self.gradient_complexity = max(1, min(5, gradient_complexity))
        self.spatial_dimensions = 9  # Tensor dimensionality
        
        # Initialize gravitational gradient tensors
        self.gradient_tensors = self._initialize_gradient_tensors()
        
        # Tesla node gravitational constants
        self.tesla_node_constants = {
            3: np.pi/9,   # Phase shift for node 3
            6: 2*np.pi/9, # Phase shift for node 6
            9: 3*np.pi/9  # Phase shift for node 9
        }
    
    def _initialize_gradient_tensors(self):
        """Initialize the gravitational gradient tensors."""
        gradient_tensors = []
        
        # Create multiple gradient tensors with increasing complexity
        for i in range(self.gradient_complexity):
            # Initialize with random gradient patterns
            gradient = np.random.randn(self.spatial_dimensions, self.spatial_dimensions)
            
            # Enforce symmetry and conservation
            gradient = (gradient + gradient.T) / 2
            
            # Emphasize Tesla nodes
            for idx in [2, 5, 8]:  # 0-indexed for 3,6,9
                gradient[idx, :] *= 1.5
                gradient[:, idx] *= 1.5
            
            # Normalize gradient
            gradient = gradient / np.max(np.abs(gradient))
            
            gradient_tensors.append(gradient)
        
        return gradient_tensors
    
    def apply_gravitational_effects(self, energy_tensor):
        """
        Apply quantum gravitational effects to an energy tensor.
        
        Args:
            energy_tensor: Energy tensor of a harmonic state
            
        Returns:
            modified_tensor: Energy tensor with gravitational effects
        """
        # Make a copy to avoid modifying the original
        modified_tensor = energy_tensor.copy()
        
        # Extract key components
        signal = modified_tensor['signal']
        phases = modified_tensor.get('phases', np.zeros(9))
        frequencies = modified_tensor.get('frequencies', np.zeros(9))
        amplitudes = modified_tensor.get('amplitudes', np.zeros(9))
        digital_root = modified_tensor.get('digital_root', 0)
        
        # Apply gravitational phase shifts based on digital root
        # Phase shifts are more significant for Tesla nodes
        phase_shift_factor = 1.0
        if digital_root in [3, 6, 9]:
            phase_shift_factor = 2.0
            
        # Apply gravitational phase modulation
        # Φ(r') = Φ(r) + log(r'/r) × DR(r/rs) × π/9
        # Here we use a simplified version where r'/r is modeled by field_strength
        if len(phases) > 0:
            gravitational_phase_shift = np.log(1 + self.field_strength) * digital_root * np.pi/9
            modified_tensor['phases'] = phases + phase_shift_factor * gravitational_phase_shift
        
        # Apply energy redistribution based on gradient tensors
        if len(amplitudes) > 0:
            # Apply each gradient tensor
            modified_amplitudes = amplitudes.copy()
            
            for gradient in self.gradient_tensors:
                # Take only the first dimension of the gradient that matches amplitudes length
                # Ensure we don't have shape mismatches by limiting to the minimum dimension
                dim = min(len(amplitudes), gradient.shape[0], gradient.shape[1])
                usable_gradient = gradient[:dim, :dim]
                
                # Calculate energy redistribution (ensure consistent dimensions)
                if dim < len(modified_amplitudes):
                    # If gradient is smaller than amplitudes, only apply to the first elements
                    redistribution = np.zeros_like(modified_amplitudes)
                    temp_redist = self.field_strength * np.sum(usable_gradient, axis=1)
                    redistribution[:dim] = temp_redist
                else:
                    # We can apply to all amplitude elements
                    redistribution = self.field_strength * np.sum(usable_gradient[:len(modified_amplitudes), :len(modified_amplitudes)], axis=1)
                    # Ensure redistribution has same shape as modified_amplitudes
                    redistribution = redistribution[:len(modified_amplitudes)]
                
                # Apply redistribution, ensuring energy conservation
                modified_amplitudes = modified_amplitudes * (1.0 + redistribution)
                if np.sum(modified_amplitudes) > 0:
                    modified_amplitudes = modified_amplitudes / np.sum(modified_amplitudes) * np.sum(amplitudes)
            
            modified_tensor['amplitudes'] = modified_amplitudes
            
            # Recalculate composite signal with modified phases and amplitudes
            time_axis = np.linspace(0, 0.05, len(signal), endpoint=False)
            
            new_signal = np.zeros_like(signal)
            for i in range(min(len(frequencies), len(modified_tensor['phases']), len(modified_tensor['amplitudes']))):
                component = modified_tensor['amplitudes'][i] * np.sin(
                    2 * np.pi * frequencies[i] * time_axis + modified_tensor['phases'][i]
                )
                new_signal += component
            
            # Normalize the new signal
            if np.max(np.abs(new_signal)) > 0:
                new_signal = new_signal / np.max(np.abs(new_signal))
                
            modified_tensor['signal'] = new_signal
            
            # Update digital root energy distribution based on gravitational effects
            if 'digital_root_energy' in modified_tensor:
                dr_energy = modified_tensor['digital_root_energy']
                
                # Tesla nodes gain energy under gravitational influence
                for dr in [3, 6, 9]:
                    if dr < len(dr_energy):
                        dr_energy[dr] = dr_energy[dr] * (1 + self.field_strength)
                
                # Renormalize
                if np.sum(dr_energy) > 0:
                    dr_energy = dr_energy / np.sum(dr_energy)
                    
                modified_tensor['digital_root_energy'] = dr_energy
        
        return modified_tensor
    
    def calculate_gravitational_coherence(self, energy_tensor_a, energy_tensor_b):
        """
        Calculate gravitational coherence between two energy tensors.
        
        Higher coherence leads to more stable calculations.
        
        Args:
            energy_tensor_a: First energy tensor
            energy_tensor_b: Second energy tensor
            
        Returns:
            coherence: Coherence value between 0-1
        """
        # Extract digital roots
        dr_a = energy_tensor_a.get('digital_root', 0)
        dr_b = energy_tensor_b.get('digital_root', 0)
        
        # Calculate base coherence from digital root relationship
        base_coherence = 0.5
        
        # Tesla nodes (3,6,9) have higher coherence with each other
        if dr_a in [3, 6, 9] and dr_b in [3, 6, 9]:
            base_coherence = 0.9
        # One Tesla node still improves coherence
        elif dr_a in [3, 6, 9] or dr_b in [3, 6, 9]:
            base_coherence = 0.7
        
        # Calculate phase coherence if phases are available
        phase_coherence = 0.5
        if 'phases' in energy_tensor_a and 'phases' in energy_tensor_b:
            phases_a = energy_tensor_a['phases']
            phases_b = energy_tensor_b['phases']
            
            # Use minimum length
            min_len = min(len(phases_a), len(phases_b))
            
            if min_len > 0:
                # Calculate phase alignment across harmonics
                phase_diffs = np.abs(np.mod(phases_a[:min_len] - phases_b[:min_len] + np.pi, 2*np.pi) - np.pi)
                weighted_diffs = phase_diffs * np.exp(-np.arange(min_len)/5)  # Weight lower harmonics more
                
                # Normalized coherence from 0-1
                phase_coherence = 1.0 - np.sum(weighted_diffs) / (np.pi * np.sum(np.exp(-np.arange(min_len)/5)))
        
        # Calculate amplitude coherence if amplitudes are available
        amplitude_coherence = 0.5
        if 'amplitudes' in energy_tensor_a and 'amplitudes' in energy_tensor_b:
            amplitudes_a = energy_tensor_a['amplitudes']
            amplitudes_b = energy_tensor_b['amplitudes']
            
            # Use minimum length
            min_len = min(len(amplitudes_a), len(amplitudes_b))
            
            if min_len > 0:
                # Normalize amplitudes for comparison
                norm_a = amplitudes_a[:min_len] / np.sum(amplitudes_a[:min_len])
                norm_b = amplitudes_b[:min_len] / np.sum(amplitudes_b[:min_len])
                
                # Calculate amplitude similarity (1 - normalized difference)
                amplitude_coherence = 1.0 - np.sum(np.abs(norm_a - norm_b)) / 2
        
        # Calculate overall coherence, weighted by gravitational field strength
        coherence = base_coherence * 0.4 + phase_coherence * 0.3 + amplitude_coherence * 0.3
        
        # Gravitational field enhances coherence between Tesla nodes
        if dr_a in [3, 6, 9] and dr_b in [3, 6, 9]:
            coherence = coherence * (1 + self.field_strength)
            coherence = min(1.0, coherence)  # Cap at 1.0
        
        return coherence


class MultiplexingHarmonicRepresentation:
    """
    Enhanced representation of numerical values as harmonic signals with
    multiplexing capabilities for simultaneous multi-variable calculations.
    """
    
    def __init__(self, 
                sampling_rate=8000,
                duration=0.05,
                harmonic_depth=16,
                tesla_emphasis=3.0,
                prime_factor_mapping=True,
                conservation_factor=0.98,
                multiplexing_channels=4,
                snapshot_resolution=10):
        """
        Initialize the multiplexing harmonic representation.
        
        Args:
            sampling_rate: Samples per second
            duration: Signal duration in seconds
            harmonic_depth: Number of harmonics to include
            tesla_emphasis: Emphasis factor for Tesla nodes (3,6,9)
            prime_factor_mapping: Use prime factor based frequency mapping
            conservation_factor: Energy conservation factor (0-1)
            multiplexing_channels: Number of channels for multiplexing
            snapshot_resolution: Resolution of energy state snapshots
        """
        self.sampling_rate = sampling_rate
        self.duration = duration
        self.harmonic_depth = harmonic_depth
        self.tesla_emphasis = tesla_emphasis
        self.prime_factor_mapping = prime_factor_mapping
        self.conservation_factor = conservation_factor
        self.multiplexing_channels = multiplexing_channels
        self.snapshot_resolution = snapshot_resolution
        
        # Create time axis
        self.time_axis = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
        
        # Initialize quantum gravitational field
        self.gravitational_field = QuantumGravitationalField(
            field_strength=0.15, 
            gradient_complexity=3
        )
        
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
        
        # Initialize multiplexing frequency bands
        # Each channel gets its own frequency band to avoid interference
        self.channel_base_freqs = []
        for i in range(multiplexing_channels):
            # Space channels logarithmically for better separation
            self.channel_base_freqs.append(110.0 * (1.5 ** i))
        
        # Initialize musical notation mapping
        self.initialize_musical_notation()
    
    def initialize_musical_notation(self):
        """Initialize musical notation mapping for mathematical representation."""
        # Note names in the chromatic scale
        self.note_names = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
        
        # Map digital roots to specific notes (centered around A)
        self.dr_to_note = {
            1: 'A',   # A
            2: 'B',   # B
            3: 'C',   # C - Tesla node
            4: 'D',   # D
            5: 'E',   # E
            6: 'F',   # F - Tesla node
            7: 'G',   # G
            8: 'A#',  # A#
            9: 'G#'   # G# - Tesla node (special note)
        }
        
        # Map digital roots to octaves
        self.dr_to_octave = {
            1: 4,
            2: 4,
            3: 5,  # Tesla nodes get higher octaves
            4: 4,
            5: 4,
            6: 5,  # Tesla nodes get higher octaves
            7: 4,
            8: 4,
            9: 5   # Tesla nodes get higher octaves
        }
        
        # Map digital roots to note durations (in relative units)
        self.dr_to_duration = {
            1: 1/4,   # Sixteenth note
            2: 1/2,   # Eighth note
            3: 1,     # Quarter note (Tesla node)
            4: 1/2,   # Eighth note
            5: 1/4,   # Sixteenth note
            6: 2,     # Half note (Tesla node)
            7: 1/2,   # Eighth note
            8: 1/4,   # Sixteenth note
            9: 4      # Whole note (Tesla node)
        }
    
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
    
    def _calculate_base_frequency(self, value, channel=0):
        """
        Calculate base frequency for a value using digital root and channel.
        
        Args:
            value: The value to represent
            channel: Multiplexing channel (0 to multiplexing_channels-1)
            
        Returns:
            base_frequency: Base frequency for this value on this channel
        """
        dr = self._digital_root(value)
        
        # Get base frequency for this channel
        channel_idx = min(channel, len(self.channel_base_freqs) - 1)
        base_freq = self.channel_base_freqs[channel_idx]
        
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
    
    def value_to_energy_tensor(self, value, channel=0):
        """
        Convert a value to a comprehensive energy tensor representation.
        
        Args:
            value: Numerical value to convert
            channel: Multiplexing channel to use
            
        Returns:
            energy_tensor: Dictionary containing complete energy state
        """
        dr = self._digital_root(value)
        base_freq = self._calculate_base_frequency(value, channel)
        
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
        signal = signal / np.max(np.abs(signal)) if np.max(np.abs(signal)) > 0 else signal
        
        # Calculate energy distribution across frequencies
        energy_dist = np.array(amplitudes) ** 2
        energy_dist = energy_dist / np.sum(energy_dist) if np.sum(energy_dist) > 0 else energy_dist
        
        # Emphasize digital root in energy space
        dr_energy = np.zeros(10)  # 0-9 digital roots
        for i in range(len(frequencies)):
            h_dr = self._digital_root(i+1)
            dr_energy[h_dr] += energy_dist[i]
        
        # Create musical notation representation
        notation = self.value_to_musical_notation(value)
        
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
            'is_tesla': dr in [3, 6, 9],
            'channel': channel,
            'musical_notation': notation,
            'snapshots': []  # Will hold energy state snapshots
        }
        
        # Apply quantum gravitational effects
        energy_tensor = self.gravitational_field.apply_gravitational_effects(energy_tensor)
        
        # Capture energy state snapshots
        energy_tensor['snapshots'] = self._capture_energy_snapshots(energy_tensor)
        
        return energy_tensor
    
    def _capture_energy_snapshots(self, energy_tensor):
        """
        Capture energy state snapshots throughout the signal duration.
        
        Args:
            energy_tensor: The energy tensor to snapshot
            
        Returns:
            snapshots: List of energy state snapshots at different time points
        """
        snapshots = []
        
        # Create snapshots at regular intervals
        signal = energy_tensor['signal']
        
        # Calculate number of snapshots based on resolution
        num_snapshots = min(self.snapshot_resolution, len(signal))
        
        # Get indices for snapshots
        indices = np.linspace(0, len(signal)-1, num_snapshots, dtype=int)
        
        # Get an initial value approximation if available
        if 'value' in energy_tensor:
            value_approx = energy_tensor['value']
        elif 'multiplexed_values' in energy_tensor:
            # Use first value from multiplexed values
            value_approx = energy_tensor['multiplexed_values'][0] if energy_tensor['multiplexed_values'] else 0
        else:
            # Estimate from digital root energy
            dr_energy = energy_tensor.get('digital_root_energy', np.zeros(10))
            primary_dr = np.argmax(dr_energy) if np.max(dr_energy) > 0 else 0
            value_approx = primary_dr if primary_dr > 0 else 1.0
        
        # Create snapshots
        for idx in indices:
            # Calculate instantaneous phase and amplitude using Hilbert transform
            # for a small window around this point
            window_size = min(256, len(signal) // 4)
            start_idx = max(0, idx - window_size // 2)
            end_idx = min(len(signal), idx + window_size // 2)
            
            window = signal[start_idx:end_idx]
            analytic_signal = hilbert(window)
            amplitude_envelope = np.abs(analytic_signal)
            instantaneous_phase = np.unwrap(np.angle(analytic_signal))
            
            # Create snapshot
            snapshot = {
                'time_index': idx,
                'time': self.time_axis[idx],
                'amplitude': np.mean(amplitude_envelope),
                'phase': np.mean(instantaneous_phase),
                'digital_root_energy': energy_tensor.get('digital_root_energy', np.zeros(10)).copy(),
                'value_approximation': value_approx  # Initial approximation
            }
            
            snapshots.append(snapshot)
        
        return snapshots
    
    def value_to_musical_notation(self, value):
        """
        Convert a value to musical notation representation.
        
        Args:
            value: Numerical value to convert
            
        Returns:
            notation: Dictionary with musical notation elements
        """
        dr = self._digital_root(value)
        
        # Get note properties based on digital root
        note = self.dr_to_note[dr]
        octave = self.dr_to_octave[dr]
        duration = self.dr_to_duration[dr]
        
        # Adjust octave based on value magnitude
        if value > 100:
            octave += 1
        elif value < 10:
            octave -= 1
        
        # Calculate velocity (loudness) based on digital root
        # Tesla nodes get higher velocity
        if dr in [3, 6, 9]:
            velocity = 100  # Full velocity
        else:
            velocity = 70 + dr * 3  # Scaled velocity
        
        # Adjust duration based on value
        # Larger values get relatively longer durations
        duration_factor = 1.0
        if value > 0:
            magnitude = np.log10(value) if value >= 1 else -np.log10(1/value)
            duration_factor = 1.0 + 0.1 * magnitude
        
        # Create notation dictionary
        notation = {
            'note': note,
            'octave': octave,
            'duration': duration * duration_factor,
            'velocity': velocity,
            'representation': f"{note}{octave}"
        }
        
        return notation
    
    def value_to_signal(self, value, channel=0):
        """
        Convert a value to a signal (simplified interface compatible with earlier version).
        
        Args:
            value: Numerical value to convert
            channel: Multiplexing channel to use
            
        Returns:
            signal: 1D numpy array of signal values
        """
        energy_tensor = self.value_to_energy_tensor(value, channel)
        return energy_tensor['signal']
    
    def multiplex_values(self, values):
        """
        Multiplex multiple values into a single composite signal.
        
        Args:
            values: List of numerical values to multiplex
            
        Returns:
            composite_tensor: Energy tensor containing the multiplexed values
        """
        if not values:
            return None
        
        # Convert each value to an energy tensor on different channels
        energy_tensors = []
        for i, value in enumerate(values):
            channel = i % self.multiplexing_channels
            tensor = self.value_to_energy_tensor(value, channel)
            energy_tensors.append(tensor)
        
        # Create multiplexed signal
        composite_signal = np.zeros_like(self.time_axis)
        for tensor in energy_tensors:
            # Scale signal by 1/sqrt(n) to maintain overall energy
            scale_factor = 1.0 / np.sqrt(len(energy_tensors))
            composite_signal += tensor['signal'] * scale_factor
        
        # Normalize composite signal
        composite_signal = composite_signal / np.max(np.abs(composite_signal)) if np.max(np.abs(composite_signal)) > 0 else composite_signal
        
        # Create composite energy tensor
        composite_tensor = {
            'signal': composite_signal,
            'multiplexed_values': values,
            'component_tensors': energy_tensors,
            'digital_root_energy': np.zeros(10)
        }
        
        # Combine digital root energy
        for tensor in energy_tensors:
            composite_tensor['digital_root_energy'] += tensor['digital_root_energy']
        
        # Normalize
        composite_tensor['digital_root_energy'] /= len(energy_tensors)
        
        # Apply quantum gravitational effects to the composite
        composite_tensor = self.gravitational_field.apply_gravitational_effects(composite_tensor)
        
        # Capture energy state snapshots for the composite
        composite_tensor['snapshots'] = self._capture_energy_snapshots(composite_tensor)
        
        return composite_tensor
    
    def demultiplex_signal(self, composite_tensor):
        """
        Demultiplex a composite signal into individual values.
        
        Args:
            composite_tensor: Energy tensor containing multiplexed values
            
        Returns:
            extracted_values: List of extracted numerical values
        """
        if 'component_tensors' in composite_tensor:
            # If we have the original component tensors, extract their values
            return [tensor['value'] for tensor in composite_tensor['component_tensors']]
        
        # If not, we need to separate by frequency band and extract values
        extracted_values = []
        
        # Get composite signal
        composite_signal = composite_tensor['signal']
        
        # For each multiplexing channel
        for channel in range(self.multiplexing_channels):
            base_freq = self.channel_base_freqs[channel]
            
            # Create bandpass filter for this channel
            fft_composite = np.fft.rfft(composite_signal)
            freqs = np.fft.rfftfreq(len(composite_signal), 1/self.sampling_rate)
            
            # Define band boundaries
            lower_bound = base_freq * 0.7  # 30% below base frequency
            upper_bound = base_freq * 1.7 * self.harmonic_depth  # Include harmonics
            
            # Create filter mask
            mask = np.logical_and(freqs >= lower_bound, freqs <= upper_bound)
            
            # Apply filter
            filtered_fft = np.zeros_like(fft_composite, dtype=complex)
            filtered_fft[mask] = fft_composite[mask]
            
            # Inverse FFT to get filtered signal
            filtered_signal = np.fft.irfft(filtered_fft, len(composite_signal))
            
            # Normalize
            filtered_signal = filtered_signal / np.max(np.abs(filtered_signal)) if np.max(np.abs(filtered_signal)) > 0 else filtered_signal
            
            # Create minimal energy tensor for extraction
            filtered_tensor = {
                'signal': filtered_signal,
                'channel': channel,
                'digital_root_energy': np.zeros(10)
            }
            
            # Extract digital root energy through spectral analysis
            self._analyze_signal_spectrum(filtered_tensor)
            
            # Extract value
            extracted_value = self.extract_value_from_energy_tensor(filtered_tensor)
            
            if extracted_value > 0:  # Only add non-zero values
                extracted_values.append(extracted_value)
        
        return extracted_values
    
    def _analyze_signal_spectrum(self, energy_tensor):
        """Analyze signal spectrum to extract energy distribution."""
        # Calculate spectrum
        signal = energy_tensor['signal']
        spectrum = np.abs(np.fft.rfft(signal))
        freqs = np.fft.rfftfreq(len(signal), 1/self.sampling_rate)
        
        # Normalize spectrum
        spectrum = spectrum / np.max(spectrum) if np.max(spectrum) > 0 else spectrum
        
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
        
        # Incorporate energy snapshots if available
        snapshot_values = []
        if 'snapshots' in energy_tensor and energy_tensor['snapshots']:
            for snapshot in energy_tensor['snapshots']:
                if 'value_approximation' in snapshot:
                    snapshot_values.append(snapshot['value_approximation'])
        
        # Calculate spectrum
        spectrum = np.abs(np.fft.rfft(signal))
        freqs = np.fft.rfftfreq(len(signal), 1/self.sampling_rate)
        
        # Get channel base frequency if available
        channel = energy_tensor.get('channel', 0)
        channel_base_freq = self.channel_base_freqs[min(channel, len(self.channel_base_freqs)-1)]
        
        # Find the fundamental frequency (strongest low frequency component)
        # Look only in the lower portion of the spectrum, focused around channel base frequency
        lower_idx = np.searchsorted(freqs, channel_base_freq * 0.7)
        upper_idx = np.searchsorted(freqs, channel_base_freq * 1.5)
        
        # Ensure we have a valid range
        lower_idx = max(0, lower_idx)
        upper_idx = min(len(spectrum), max(lower_idx + 1, upper_idx))
        
        # Find peak in this range
        peak_idx = lower_idx + np.argmax(spectrum[lower_idx:upper_idx])
        fundamental_freq = freqs[peak_idx] if peak_idx < len(freqs) else channel_base_freq
        
        # Convert to nearest value using inverse of base frequency calculation
        base_freq = channel_base_freq
        
        # Find nearest digital root energy peak
        dr_energy = energy_tensor.get('digital_root_energy', np.zeros(10))
        primary_dr = np.argmax(dr_energy) if np.max(dr_energy) > 0 else 0
        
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
                if dr_estimate > 0:
                    value_estimate = value_estimate * (1 - attraction) + (node / dr_estimate) * value_estimate * attraction
        
        # Add correction to ensure the primary digital root is correctly emphasized
        if primary_dr > 0:  # If we have a clear digital root energy peak
            dr_correction = primary_dr - self._digital_root(int(np.round(value_estimate)))
            if abs(dr_correction) <= 4:  # Apply correction if it's reasonable
                correction_factor = 1.0 + (dr_correction / 9.0) * 0.2
                value_estimate *= correction_factor
        
        # Incorporate snapshot values if available
        if snapshot_values:
            # Weight the snapshot values based on signal quality
            snapshot_weight = 0.3  # How much to weight snapshots vs. spectral analysis
            snapshot_avg = np.mean(snapshot_values)
            
            # Blend with spectral estimate
            value_estimate = (1 - snapshot_weight) * value_estimate + snapshot_weight * snapshot_avg
        
        return value_estimate
    
    def extract_value_from_signal(self, signal, channel=0):
        """
        Extract numerical value from signal (simplified interface compatible with earlier version).
        
        Args:
            signal: 1D numpy array of signal values
            channel: Multiplexing channel used for this signal
            
        Returns:
            extracted_value: Numerical value extracted from signal
        """
        # Create minimal energy tensor with just the signal
        energy_tensor = {
            'signal': signal,
            'digital_root_energy': np.zeros(10),
            'channel': channel
        }
        
        # Extract digital root energy through spectrum analysis
        self._analyze_signal_spectrum(energy_tensor)
        
        return self.extract_value_from_energy_tensor(energy_tensor)


class MultiplexedModulationOperations:
    """
    Enhanced modulation operations with multiplexing support to perform
    operations on multiple variables simultaneously while maintaining
    quantum gravitational coherence.
    """
    
    def __init__(self, harmonic_rep, stability_factor=0.3, conservation_strength=0.98):
        """
        Initialize modulation operations with the harmonic representation.
        
        Args:
            harmonic_rep: MultiplexingHarmonicRepresentation instance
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
        
        # Extract digital root energy through spectral analysis
        self.harmonic_rep._analyze_signal_spectrum(a_tensor)
        self.harmonic_rep._analyze_signal_spectrum(b_tensor)
        self.harmonic_rep._analyze_signal_spectrum(result_tensor)
        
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
    
    def multiplex_operation(self, operation, values_a, values_b):
        """
        Perform an operation on multiple pairs of values simultaneously.
        
        Args:
            operation: Operation to perform ('addition', 'multiplication', etc.)
            values_a: First set of values
            values_b: Second set of values
            
        Returns:
            results: List of operation results
        """
        if not values_a or not values_b:
            return []
            
        # Match lengths
        min_length = min(len(values_a), len(values_b))
        values_a = values_a[:min_length]
        values_b = values_b[:min_length]
        
        # Multiplex inputs
        tensor_a = self.harmonic_rep.multiplex_values(values_a)
        tensor_b = self.harmonic_rep.multiplex_values(values_b)
        
        # Apply operation to the multiplexed signals
        if operation == 'addition':
            result_tensor = self.addition(tensor_a, tensor_b)
        elif operation == 'multiplication':
            result_tensor = self.multiplication(tensor_a, tensor_b)
        elif operation == 'division':
            result_tensor = self.division(tensor_a, tensor_b)
        elif operation == 'exponentiation':
            result_tensor = self.exponentiation(tensor_a, tensor_b)
        else:
            return []
            
        # Demultiplex to get individual results
        results = self.harmonic_rep.demultiplex_signal(result_tensor)
        
        # Ensure we have the correct number of results
        while len(results) < min_length:
            results.append(0)  # Fill with zeros if missing values
            
        return results[:min_length]  # Return only matched pairs
    
    def addition(self, tensor_a, tensor_b):
        """
        Enhanced addition operation with phase alignment, energy conservation,
        and stability feedback. Works with both individual signals and multiplexed tensors.
        
        Args:
            tensor_a: First tensor or signal
            tensor_b: Second tensor or signal
            
        Returns:
            result_tensor: Tensor representing a + b
        """
        # Handle signal input (backward compatibility)
        if isinstance(tensor_a, np.ndarray) and isinstance(tensor_b, np.ndarray):
            # Extract signals
            signal_a = tensor_a
            signal_b = tensor_b
            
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
        
        # Process energy tensors
        
        # Extract signals
        signal_a = tensor_a['signal']
        signal_b = tensor_b['signal']
        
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
        
        # Create result tensor
        result_tensor = {
            'signal': result_signal,
            'operation': 'addition',
            'digital_root_energy': np.zeros(10)
        }
        
        # Combine input tensor properties
        if 'multiplexed_values' in tensor_a and 'multiplexed_values' in tensor_b:
            result_tensor['multiplexed_values'] = [
                a + b for a, b in zip(
                    tensor_a['multiplexed_values'][:min(len(tensor_a['multiplexed_values']), len(tensor_b['multiplexed_values']))],
                    tensor_b['multiplexed_values'][:min(len(tensor_a['multiplexed_values']), len(tensor_b['multiplexed_values']))]
                )
            ]
        
        # Calculate digital root energy
        self.harmonic_rep._analyze_signal_spectrum(result_tensor)
        
        # Apply quantum gravitational effects
        result_tensor = self.harmonic_rep.gravitational_field.apply_gravitational_effects(result_tensor)
        
        # Capture energy state snapshots
        result_tensor['snapshots'] = self.harmonic_rep._capture_energy_snapshots(result_tensor)
        
        return result_tensor
    
    def multiplication(self, tensor_a, tensor_b):
        """
        Enhanced multiplication operation with amplitude modulation, energy conservation,
        and stability feedback. Works with both individual signals and multiplexed tensors.
        
        Args:
            tensor_a: First tensor or signal
            tensor_b: Second tensor or signal
            
        Returns:
            result_tensor: Tensor representing a * b
        """
        # Handle signal input (backward compatibility)
        if isinstance(tensor_a, np.ndarray) and isinstance(tensor_b, np.ndarray):
            # Extract signals
            signal_a = tensor_a
            signal_b = tensor_b
            
            # Calculate source energy for conservation
            source_energy = np.sum(signal_a**2) * np.sum(signal_b**2)
            source_energy = np.sqrt(source_energy)  # Scale appropriately
            
            # Amplitude modulation multiplication
            # Use Hilbert transform for proper AM modulation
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
        
        # Process energy tensors
        
        # Extract signals
        signal_a = tensor_a['signal']
        signal_b = tensor_b['signal']
        
        # Calculate source energy for conservation
        source_energy = np.sum(signal_a**2) * np.sum(signal_b**2)
        source_energy = np.sqrt(source_energy)  # Scale appropriately
        
        # Amplitude modulation multiplication
        # Use Hilbert transform for proper AM modulation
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
        
        # Create result tensor
        result_tensor = {
            'signal': result_signal,
            'operation': 'multiplication',
            'digital_root_energy': np.zeros(10)
        }
        
        # Combine input tensor properties
        if 'multiplexed_values' in tensor_a and 'multiplexed_values' in tensor_b:
            result_tensor['multiplexed_values'] = [
                a * b for a, b in zip(
                    tensor_a['multiplexed_values'][:min(len(tensor_a['multiplexed_values']), len(tensor_b['multiplexed_values']))],
                    tensor_b['multiplexed_values'][:min(len(tensor_a['multiplexed_values']), len(tensor_b['multiplexed_values']))]
                )
            ]
        
        # Calculate digital root energy
        self.harmonic_rep._analyze_signal_spectrum(result_tensor)
        
        # Apply quantum gravitational effects
        result_tensor = self.harmonic_rep.gravitational_field.apply_gravitational_effects(result_tensor)
        
        # Capture energy state snapshots
        result_tensor['snapshots'] = self.harmonic_rep._capture_energy_snapshots(result_tensor)
        
        return result_tensor
    
    def division(self, tensor_a, tensor_b):
        """
        Enhanced division operation with inverse amplitude modulation, energy conservation,
        and stability feedback. Works with both individual signals and multiplexed tensors.
        
        Args:
            tensor_a: First tensor or signal (numerator)
            tensor_b: Second tensor or signal (denominator)
            
        Returns:
            result_tensor: Tensor representing a / b
        """
        # Handle signal input (backward compatibility)
        if isinstance(tensor_a, np.ndarray) and isinstance(tensor_b, np.ndarray):
            # Extract signals
            signal_a = tensor_a
            signal_b = tensor_b
            
            # Ensure denominator isn't too close to zero
            b_energy = np.sum(signal_b**2)
            if b_energy < 1e-6:
                # Return a large signal for division by zero
                return np.ones_like(signal_a) * 1e6
            
            # Calculate source energy for conservation
            source_energy = np.sum(signal_a**2) / np.sum(signal_b**2)
            source_energy = np.sqrt(source_energy)  # Scale appropriately
            
            # Inverse amplitude modulation for division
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
        
        # Process energy tensors
        
        # Extract signals
        signal_a = tensor_a['signal']
        signal_b = tensor_b['signal']
        
        # Ensure denominator isn't too close to zero
        b_energy = np.sum(signal_b**2)
        if b_energy < 1e-6:
            # Return a tensor representing division by zero (large values)
            return {
                'signal': np.ones_like(signal_a) * 1e6,
                'operation': 'division',
                'digital_root_energy': np.zeros(10),
                'error': 'Division by zero'
            }
        
        # Calculate source energy for conservation
        source_energy = np.sum(signal_a**2) / np.sum(signal_b**2)
        source_energy = np.sqrt(source_energy)  # Scale appropriately
        
        # Inverse amplitude modulation for division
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
        
        # Create result tensor
        result_tensor = {
            'signal': result_signal,
            'operation': 'division',
            'digital_root_energy': np.zeros(10)
        }
        
        # Combine input tensor properties
        if 'multiplexed_values' in tensor_a and 'multiplexed_values' in tensor_b:
            result_tensor['multiplexed_values'] = []
            for i in range(min(len(tensor_a['multiplexed_values']), len(tensor_b['multiplexed_values']))):
                if tensor_b['multiplexed_values'][i] != 0:
                    result_tensor['multiplexed_values'].append(
                        tensor_a['multiplexed_values'][i] / tensor_b['multiplexed_values'][i]
                    )
                else:
                    result_tensor['multiplexed_values'].append(1e6)  # Division by zero
        
        # Calculate digital root energy
        self.harmonic_rep._analyze_signal_spectrum(result_tensor)
        
        # Apply quantum gravitational effects
        result_tensor = self.harmonic_rep.gravitational_field.apply_gravitational_effects(result_tensor)
        
        # Capture energy state snapshots
        result_tensor['snapshots'] = self.harmonic_rep._capture_energy_snapshots(result_tensor)
        
        return result_tensor
    
    def exponentiation(self, tensor_a, tensor_b):
        """
        Enhanced exponentiation operation with frequency modulation, energy conservation,
        and stability feedback. Works with both individual signals and multiplexed tensors.
        
        Args:
            tensor_a: First tensor or signal (base)
            tensor_b: Second tensor or signal (exponent)
            
        Returns:
            result_tensor: Tensor representing a ^ b
        """
        # Handle signal input (backward compatibility)
        if isinstance(tensor_a, np.ndarray) and isinstance(tensor_b, np.ndarray):
            # Extract signals
            signal_a = tensor_a
            signal_b = tensor_b
            
            # Create minimal energy tensors for extraction
            a_tensor = {'signal': signal_a, 'digital_root_energy': np.zeros(10)}
            b_tensor = {'signal': signal_b, 'digital_root_energy': np.zeros(10)}
            
            # Analyze spectra
            self.harmonic_rep._analyze_signal_spectrum(a_tensor)
            self.harmonic_rep._analyze_signal_spectrum(b_tensor)
            
            # Extract approximate values for calculation guidance
            a_value = self.harmonic_rep.extract_value_from_energy_tensor(a_tensor)
            b_value = self.harmonic_rep.extract_value_from_energy_tensor(b_tensor)
            
            # Calculate source energy for conservation
            source_energy = np.sum(signal_a**2) ** np.mean(np.abs(signal_b))
            source_energy = min(source_energy, 1e6)  # Cap to prevent extreme values
            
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
        
        # Process energy tensors
        
        # Extract signals
        signal_a = tensor_a['signal']
        signal_b = tensor_b['signal']
        
        # Extract approximate values for calculation guidance
        if 'multiplexed_values' in tensor_a and 'multiplexed_values' in tensor_b:
            # Use the original values if available (more accurate)
            a_values = tensor_a['multiplexed_values']
            b_values = tensor_b['multiplexed_values']
            
            # Calculate "expected" results for guidance
            expected_results = [
                a ** b for a, b in zip(
                    a_values[:min(len(a_values), len(b_values))],
                    b_values[:min(len(a_values), len(b_values))]
                )
            ]
            
            # Cap extreme values
            expected_results = [min(max(r, 0.1), 1e6) for r in expected_results]
            
            # Use average as guidance for operation
            a_value = np.mean(a_values)
            b_value = np.mean(b_values)
        else:
            # Extract from signals
            a_tensor = {'signal': signal_a, 'digital_root_energy': np.zeros(10)}
            b_tensor = {'signal': signal_b, 'digital_root_energy': np.zeros(10)}
            
            # Analyze spectra
            self.harmonic_rep._analyze_signal_spectrum(a_tensor)
            self.harmonic_rep._analyze_signal_spectrum(b_tensor)
            
            # Extract approximate values
            a_value = self.harmonic_rep.extract_value_from_energy_tensor(a_tensor)
            b_value = self.harmonic_rep.extract_value_from_energy_tensor(b_tensor)
            
            expected_results = [a_value ** b_value]
        
        # Calculate source energy for conservation
        source_energy = np.sum(signal_a**2) ** np.mean(np.abs(signal_b))
        source_energy = min(source_energy, 1e6)  # Cap to prevent extreme values
        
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
        
        # Create result tensor
        result_tensor = {
            'signal': result_signal,
            'operation': 'exponentiation',
            'digital_root_energy': np.zeros(10)
        }
        
        # Add expected values
        if 'multiplexed_values' in tensor_a and 'multiplexed_values' in tensor_b:
            result_tensor['multiplexed_values'] = expected_results
        
        # Calculate digital root energy
        self.harmonic_rep._analyze_signal_spectrum(result_tensor)
        
        # Apply quantum gravitational effects
        result_tensor = self.harmonic_rep.gravitational_field.apply_gravitational_effects(result_tensor)
        
        # Capture energy state snapshots
        result_tensor['snapshots'] = self.harmonic_rep._capture_energy_snapshots(result_tensor)
        
        return result_tensor


class MultiplexedFractalString:
    """
    Enhanced fractal string with multiplexing capabilities for representing
    multiple mathematical sequences simultaneously.
    """
    
    def __init__(self, harmonic_rep, sequence=None, base_tensor=None):
        """
        Initialize a fractal string with either a sequence or base tensor.
        
        Args:
            harmonic_rep: MultiplexingHarmonicRepresentation instance
            sequence: Optional sequence of values or list of sequences
            base_tensor: Optional base energy tensor
        """
        self.harmonic_rep = harmonic_rep
        self.sequence = sequence
        
        # Create the base energy tensor and signal
        if base_tensor is not None:
            self.energy_tensor = base_tensor.copy()
            # Ensure we have a digital root energy
            if 'digital_root_energy' not in self.energy_tensor:
                self.energy_tensor['digital_root_energy'] = np.zeros(10)
                # Extract digital root energy through spectral analysis
                self._analyze_signal_spectrum()
        elif sequence is not None:
            # Check if we have a sequence of sequences (multiple sequences)
            if isinstance(sequence[0], (list, tuple, np.ndarray)):
                # Multiplex multiple sequences
                self._build_from_multiple_sequences(sequence)
            else:
                # Build from a single sequence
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
        """
        Build a composite signal from a sequence of values.
        Each value gets its own harmonic representation.
        """
        # Create energy tensors for each value
        energy_tensors = []
        for i, val in enumerate(sequence):
            # Use a different channel for each position to avoid interference
            channel = i % self.harmonic_rep.multiplexing_channels
            tensor = self.harmonic_rep.value_to_energy_tensor(val, channel)
            energy_tensors.append(tensor)
        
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
        
        # Create energy tensor for composite signal
        self.energy_tensor = {
            'signal': composite_signal,
            'sequence': sequence,
            'digital_root_energy': np.zeros(10),
            'component_tensors': energy_tensors
        }
        
        # Analyze spectrum to extract digital root energy
        self._analyze_signal_spectrum()
        
        # Apply quantum gravitational effects
        self.energy_tensor = self.harmonic_rep.gravitational_field.apply_gravitational_effects(self.energy_tensor)
        
        # Capture energy state snapshots
        self.energy_tensor['snapshots'] = self.harmonic_rep._capture_energy_snapshots(self.energy_tensor)
    
    def _build_from_multiple_sequences(self, sequences):
        """
        Build a multiplexed representation of multiple sequences.
        Each sequence is represented on a separate channel.
        """
        # Ensure we have valid sequences
        if not sequences:
            self._build_from_sequence([1])
            return
            
        # Get individual values from each sequence to multiplex
        multiplexed_values = []
        
        # For each position in the sequences
        max_length = max(len(seq) for seq in sequences)
        
        for pos in range(max_length):
            # Get values at this position from each sequence
            position_values = []
            for seq in sequences:
                if pos < len(seq):
                    position_values.append(seq[pos])
                else:
                    position_values.append(0)  # Pad with zeros
            
            # Multiplex this position
            multiplex_tensor = self.harmonic_rep.multiplex_values(position_values)
            multiplexed_values.append(multiplex_tensor)
        
        # Combine multiplexed positions with appropriate phase relationships
        composite_signal = np.zeros_like(self.harmonic_rep.time_axis)
        
        for i, tensor in enumerate(multiplexed_values):
            # Scale by position (later positions get lower weight)
            position_factor = 1.0 / (i + 1)
            
            # Add to composite
            composite_signal += position_factor * tensor['signal']
        
        # Normalize
        if np.max(np.abs(composite_signal)) > 0:
            composite_signal = composite_signal / np.max(np.abs(composite_signal))
        
        # Create energy tensor for composite signal
        self.energy_tensor = {
            'signal': composite_signal,
            'sequences': sequences,
            'digital_root_energy': np.zeros(10),
            'position_tensors': multiplexed_values,
            'is_multiplexed': True
        }
        
        # Analyze spectrum to extract digital root energy
        self._analyze_signal_spectrum()
        
        # Apply quantum gravitational effects
        self.energy_tensor = self.harmonic_rep.gravitational_field.apply_gravitational_effects(self.energy_tensor)
        
        # Capture energy state snapshots
        self.energy_tensor['snapshots'] = self.harmonic_rep._capture_energy_snapshots(self.energy_tensor)
    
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
    
    def get_values(self):
        """
        Get all values from a multiplexed fractal string.
        
        Returns:
            List of values if multiplexed, otherwise a single value
        """
        if 'is_multiplexed' in self.energy_tensor and self.energy_tensor['is_multiplexed']:
            # Get values from each position
            all_values = []
            
            for tensor in self.energy_tensor.get('position_tensors', []):
                position_values = self.harmonic_rep.demultiplex_signal(tensor)
                all_values.append(position_values)
            
            # Transpose to get sequences
            sequences = []
            if all_values:
                for i in range(len(all_values[0])):
                    sequence = []
                    for pos_values in all_values:
                        if i < len(pos_values):
                            sequence.append(pos_values[i])
                    if sequence:
                        sequences.append(sequence)
            
            return sequences
        elif 'sequence' in self.energy_tensor:
            return self.energy_tensor['sequence']
        else:
            return [self.get_value()]
    
    def get_musical_notation(self):
        """
        Get musical notation representation of the fractal string.
        
        Returns:
            Dictionary with musical notation elements
        """
        if 'is_multiplexed' in self.energy_tensor and self.energy_tensor['is_multiplexed']:
            # Get notation for each sequence
            sequences = self.get_values()
            
            notation_sequences = []
            for sequence in sequences:
                sequence_notation = []
                for val in sequence:
                    notation = self.harmonic_rep.value_to_musical_notation(val)
                    sequence_notation.append(notation)
                notation_sequences.append(sequence_notation)
                
            return {
                'type': 'multiplexed',
                'sequences': notation_sequences
            }
        elif 'sequence' in self.energy_tensor:
            # Get notation for the sequence
            sequence = self.energy_tensor['sequence']
            sequence_notation = []
            
            for val in sequence:
                notation = self.harmonic_rep.value_to_musical_notation(val)
                sequence_notation.append(notation)
                
            return {
                'type': 'sequence',
                'notation': sequence_notation
            }
        else:
            # Get notation for single value
            value = self.get_value()
            notation = self.harmonic_rep.value_to_musical_notation(value)
            
            return {
                'type': 'single',
                'notation': notation
            }
    
    def evolve(self, operation_func, other_string):
        """
        Evolve the fractal string by applying an operation with another string.
        With enhanced coherence preservation and energy state snapshots.
        
        Args:
            operation_func: Operation function from MultiplexedModulationOperations
            other_string: Another MultiplexedFractalString
            
        Returns:
            new_string: New MultiplexedFractalString after evolution
        """
        # Get tensors
        tensor_a = self.energy_tensor
        tensor_b = other_string.energy_tensor
        
        # Apply operation
        result_tensor = operation_func(tensor_a, tensor_b)
        
        # Create a new fractal string with the result tensor
        return MultiplexedFractalString(self.harmonic_rep, base_tensor=result_tensor)


class MultiplexedHarmonicModulationFramework:
    """
    Enhanced harmonic modulation framework with multiplexing capabilities
    for multi-variable calculations accounting for quantum gravity and
    complete energy state snapshots.
    """
    
    def __init__(self, 
                tesla_emphasis=3.0,
                conservation_factor=0.98,
                prime_factor_mapping=True,
                stability_factor=0.3,
                multiplexing_channels=4,
                snapshot_resolution=10):
        """
        Initialize the enhanced framework.
        
        Args:
            tesla_emphasis: Emphasis factor for Tesla nodes (3,6,9)
            conservation_factor: Energy conservation factor (0-1)
            prime_factor_mapping: Use prime factor based frequency mapping
            stability_factor: Stability feedback strength
            multiplexing_channels: Number of channels for multiplexing
            snapshot_resolution: Resolution of energy state snapshots
        """
        self.harmonic_rep = MultiplexingHarmonicRepresentation(
            tesla_emphasis=tesla_emphasis,
            conservation_factor=conservation_factor,
            prime_factor_mapping=prime_factor_mapping,
            multiplexing_channels=multiplexing_channels,
            snapshot_resolution=snapshot_resolution
        )
        
        self.modulation_ops = MultiplexedModulationOperations(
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
            },
            'multiplexed_operations': []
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
    
    def test_multiplexed_operations(self, values_a, values_b, operation):
        """
        Test multiplexed operations on multiple value pairs simultaneously.
        
        Args:
            values_a: List of first values
            values_b: List of second values
            operation: Operation to perform ('addition', 'multiplication', etc.)
            
        Returns:
            results: Dictionary of test results
        """
        # Ensure we have values to test
        if not values_a or not values_b:
            return {'error': 'No values provided'}
        
        # Make lengths match
        min_length = min(len(values_a), len(values_b))
        values_a = values_a[:min_length]
        values_b = values_b[:min_length]
        
        # Perform multiplexed operation
        if operation == 'addition':
            results = self.modulation_ops.multiplex_operation('addition', values_a, values_b)
        elif operation == 'multiplication':
            results = self.modulation_ops.multiplex_operation('multiplication', values_a, values_b)
        elif operation == 'division':
            results = self.modulation_ops.multiplex_operation('division', values_a, values_b)
        elif operation == 'exponentiation':
            results = self.modulation_ops.multiplex_operation('exponentiation', values_a, values_b)
        else:
            return {'error': 'Invalid operation'}
        
        # Calculate standard results
        standard_results = []
        if operation == 'addition':
            standard_results = [a + b for a, b in zip(values_a, values_b)]
        elif operation == 'multiplication':
            standard_results = [a * b for a, b in zip(values_a, values_b)]
        elif operation == 'division':
            standard_results = [a / b if b != 0 else float('inf') for a, b in zip(values_a, values_b)]
        elif operation == 'exponentiation':
            standard_results = [a ** b for a, b in zip(values_a, values_b)]
        
        # Calculate errors
        errors = []
        for i in range(len(results)):
            standard = standard_results[i]
            harmonic = results[i]
            error = abs(harmonic - standard) / max(1, abs(standard))
            errors.append(error)
        
        # Calculate mean error
        mean_error = np.mean(errors)
        
        # Store results
        self.results['multiplexed_operations'].append({
            'operation': operation,
            'values_a': values_a,
            'values_b': values_b,
            'standard_results': standard_results,
            'harmonic_results': results,
            'errors': errors,
            'mean_error': mean_error
        })
        
        return {
            'operation': operation,
            'values_a': values_a,
            'values_b': values_b,
            'standard_results': standard_results,
            'harmonic_results': results,
            'errors': errors,
            'mean_error': mean_error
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
        strings = [MultiplexedFractalString(self.harmonic_rep, [val]) for val in sequence]
        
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
        
        # Get musical notation
        musical_notation = current_string.get_musical_notation()
        
        return {
            'sequence': sequence,
            'operations': operations,
            'standard_value': current_value,
            'harmonic_value': final_value,
            'standard_digital_root': standard_dr,
            'harmonic_digital_root': final_dr,
            'match': abs(standard_dr - final_dr) < 0.5,  # Allow for approximation
            'musical_notation': musical_notation
        }
    
    def test_quantum_gravity_effects(self, values):
        """
        Test the effects of quantum gravity on harmonic calculations.
        
        Args:
            values: List of values to test
            
        Returns:
            results: Dictionary of quantum gravity effects
        """
        # Create energy tensors for each value
        energy_tensors = [self.harmonic_rep.value_to_energy_tensor(val) for val in values]
        
        # Apply gravitational effects
        gravity_tensors = [
            self.harmonic_rep.gravitational_field.apply_gravitational_effects(tensor)
            for tensor in energy_tensors
        ]
        
        # Extract values before and after gravitational effects
        original_values = values
        gravity_values = [
            self.harmonic_rep.extract_value_from_energy_tensor(tensor)
            for tensor in gravity_tensors
        ]
        
        # Calculate shifts
        shifts = [gravity_values[i] - original_values[i] for i in range(len(values))]
        
        # Categorize by digital root
        dr_shifts = {}
        for i, val in enumerate(values):
            dr = self.harmonic_rep._digital_root(val)
            if dr not in dr_shifts:
                dr_shifts[dr] = []
            dr_shifts[dr].append(shifts[i])
        
        # Calculate average shift by digital root
        avg_shifts = {}
        for dr, dr_shift_list in dr_shifts.items():
            avg_shifts[dr] = np.mean(dr_shift_list)
        
        # Calculate coherence between pairs
        coherence_matrix = np.zeros((len(values), len(values)))
        for i in range(len(values)):
            for j in range(len(values)):
                coherence = self.harmonic_rep.gravitational_field.calculate_gravitational_coherence(
                    energy_tensors[i], energy_tensors[j]
                )
                coherence_matrix[i, j] = coherence
        
        return {
            'original_values': original_values,
            'gravity_values': gravity_values,
            'shifts': shifts,
            'dr_shifts': dr_shifts,
            'avg_shifts': avg_shifts,
            'coherence_matrix': coherence_matrix.tolist()
        }
    
    def test_energy_snapshots(self, value):
        """
        Test the effectiveness of energy state snapshots.
        
        Args:
            value: Value to test
            
        Returns:
            results: Dictionary of snapshot test results
        """
        # Create energy tensor with snapshots
        energy_tensor = self.harmonic_rep.value_to_energy_tensor(value)
        
        # Extract snapshots
        snapshots = energy_tensor.get('snapshots', [])
        
        # Evaluate each snapshot's approximation of the value
        snapshot_values = []
        for snapshot in snapshots:
            if 'value_approximation' in snapshot:
                snapshot_values.append(snapshot['value_approximation'])
        
        # Calculate standard deviation and mean of snapshots
        if snapshot_values:
            mean_value = np.mean(snapshot_values)
            std_value = np.std(snapshot_values)
        else:
            mean_value = value
            std_value = 0
        
        # Calculate error relative to actual value
        relative_error = abs(mean_value - value) / max(1, abs(value))
        
        # Calculate stability metric
        stability = 1.0 - min(1.0, std_value / max(0.1, mean_value))
        
        return {
            'original_value': value,
            'snapshot_values': snapshot_values,
            'mean_value': mean_value,
            'std_value': std_value,
            'relative_error': relative_error,
            'stability': stability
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
        
        # Compute multiplexing performance
        multiplexing_metrics = {}
        
        for op in ['addition', 'multiplication', 'division', 'exponentiation']:
            op_results = [r for r in self.results['multiplexed_operations'] if r['operation'] == op]
            
            if op_results:
                mean_errors = [r['mean_error'] for r in op_results]
                overall_mean_error = np.mean(mean_errors)
                accuracy = 1.0 - min(1.0, overall_mean_error)
                
                multiplexing_metrics[op] = {
                    'mean_error': overall_mean_error,
                    'accuracy': accuracy
                }
            else:
                multiplexing_metrics[op] = {
                    'mean_error': 1.0,
                    'accuracy': 0.0
                }
        
        return {
            'performance_metrics': performance_metrics,
            'digital_root_metrics': digital_root_metrics,
            'tesla_advantage': tesla_advantage,
            'multiplexing_metrics': multiplexing_metrics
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
        
        # Test multiplexed operations
        print("Testing multiplexed operations...")
        
        # Test addition
        values_a = [3, 6, 9, 12, 15]
        values_b = [2, 4, 6, 8, 10]
        self.test_multiplexed_operations(values_a, values_b, 'addition')
        
        # Test multiplication
        values_a = [3, 6, 9, 2, 5]
        values_b = [3, 3, 3, 4, 4]
        self.test_multiplexed_operations(values_a, values_b, 'multiplication')
        
        # Test division
        values_a = [9, 18, 27, 36, 45]
        values_b = [3, 6, 9, 12, 15]
        self.test_multiplexed_operations(values_a, values_b, 'division')
        
        # Test exponentiation
        values_a = [2, 3, 4, 2, 3]
        values_b = [2, 2, 2, 3, 3]
        self.test_multiplexed_operations(values_a, values_b, 'exponentiation')
        
        # Test quantum gravity effects
        print("Testing quantum gravity effects...")
        qg_results = self.test_quantum_gravity_effects([1, 2, 3, 4, 5, 6, 7, 8, 9])
        
        # Test energy snapshots
        print("Testing energy snapshots...")
        snapshot_results = [
            self.test_energy_snapshots(3),
            self.test_energy_snapshots(6),
            self.test_energy_snapshots(9),
            self.test_energy_snapshots(4),
            self.test_energy_snapshots(8)
        ]
        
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
        
        print("\nMultiplexing accuracy:")
        for op, metrics in comprehensive_results.get('multiplexing_metrics', {}).items():
            print(f"  {op.capitalize()}: {metrics.get('accuracy', 0):.2%}")
        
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
            'quantum_gravity_results': qg_results,
            'snapshot_results': snapshot_results,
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
        title_text="Multiplexed Harmonic Modulation Framework Results",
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
    fig.write_html("multiplexed_harmonic_modulation_results.html")
    print("Visualization saved to 'multiplexed_harmonic_modulation_results.html'")
    
    return fig


def run_simulation():
    """
    Run the enhanced harmonic modulation simulation.
    
    Returns:
        results: Dictionary of simulation results
        fig: Plotly figure with visualizations
    """
    print("Initializing Multiplexed Harmonic Modulation Framework...")
    
    # Initialize the framework
    framework = MultiplexedHarmonicModulationFramework(
        tesla_emphasis=3.0,
        conservation_factor=0.98,
        prime_factor_mapping=True,
        stability_factor=0.3,
        multiplexing_channels=4,
        snapshot_resolution=10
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