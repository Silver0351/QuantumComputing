"""
Sequence Integration Test Suite

This module provides comprehensive testing for integrating alternative integer sequences
(Krystal, Lucas, Padovan, etc.) with our existing quantum harmonic system.
The tests validate sequence alignment with the tensor network topology, harmonic resonance,
and compatibility with existing mathematical frameworks including vortex mathematics,
base-n systems, and the 369 hexagram topology.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy import signal, fft
from scipy.integrate import solve_ivp
import networkx as nx
import streamlit as st
import math
import plotly.graph_objects as go

# Constants
PHI = (1 + np.sqrt(5)) / 2  # Golden ratio
KRYSTAL_RATIO = 1.324718  # Approximate Krystal ratio (plastic number)
BASE_FREQUENCIES = {
    "phi3": 3.0,  # Creative force frequency
    "phi6": 6.0,  # Harmonic balance frequency
    "phi9": 9.0   # Completion/synchronization frequency
}

class SequenceGenerator:
    """Class to generate various integer sequences for testing"""
    
    def __init__(self):
        """Initialize the sequence generator with available sequences"""
        self.available_sequences = {
            "fibonacci": self.generate_fibonacci,
            "krystal": self.generate_krystal,
            "lucas": self.generate_lucas,
            "padovan": self.generate_padovan,
            "recaman": self.generate_recaman,
            "look_and_say": self.generate_look_and_say
        }
        
    def generate_sequence(self, sequence_name, length=20):
        """Generate a sequence by name"""
        if sequence_name.lower() in self.available_sequences:
            return self.available_sequences[sequence_name.lower()](length)
        else:
            raise ValueError(f"Sequence '{sequence_name}' not recognized")
    
    def generate_fibonacci(self, length=20):
        """Generate Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13..."""
        sequence = [0, 1]
        while len(sequence) < length:
            sequence.append(sequence[-1] + sequence[-2])
        return sequence[:length]
    
    def generate_krystal(self, length=20):
        """Generate Krystal sequence based on the plastic ratio
        
        The Krystal sequence follows the recurrence relation:
        K(n) = K(n-2) + K(n-3) for n >= 3
        with K(0)=1, K(1)=1, K(2)=1
        """
        sequence = [1, 1, 1]
        while len(sequence) < length:
            sequence.append(sequence[-2] + sequence[-3])
        return sequence[:length]
    
    def generate_lucas(self, length=20):
        """Generate Lucas sequence: 2, 1, 3, 4, 7, 11..."""
        sequence = [2, 1]
        while len(sequence) < length:
            sequence.append(sequence[-1] + sequence[-2])
        return sequence[:length]
    
    def generate_padovan(self, length=20):
        """Generate Padovan sequence: 1, 1, 1, 2, 2, 3, 4, 5, 7, 9, 12..."""
        sequence = [1, 1, 1]
        while len(sequence) < length:
            sequence.append(sequence[-2] + sequence[-3])
        return sequence[:length]
    
    def generate_recaman(self, length=20):
        """Generate Recamán sequence: 0, 1, 3, 6, 2, 7, 13..."""
        sequence = [0]
        seen = set(sequence)
        
        for i in range(1, length):
            prev = sequence[-1]
            next_val = prev - i
            
            if next_val <= 0 or next_val in seen:
                next_val = prev + i
                
            sequence.append(next_val)
            seen.add(next_val)
            
        return sequence
    
    def generate_look_and_say(self, length=20):
        """Generate Look-and-say sequence: 1, 11, 21, 1211, 111221..."""
        # Start with "1"
        sequence = [1]
        
        # This produces string results, but we need integers
        # We'll return the length of each term as a simplified integer representation
        for i in range(1, length):
            prev = str(sequence[-1])
            next_val = ""
            
            count = 1
            digit = prev[0]
            
            for j in range(1, len(prev)):
                if prev[j] == digit:
                    count += 1
                else:
                    next_val += str(count) + digit
                    count = 1
                    digit = prev[j]
            
            next_val += str(count) + digit
            sequence.append(int(next_val))
            
        return sequence

    def calculate_digital_roots(self, sequence):
        """Calculate digital roots for a sequence"""
        def digital_root(n):
            if n == 0:
                return 0
            return 1 + ((n - 1) % 9)
        
        return [digital_root(n) for n in sequence]
    
    def calculate_ratios(self, sequence):
        """Calculate ratios between consecutive terms"""
        ratios = []
        for i in range(1, len(sequence)):
            if sequence[i-1] == 0:  # Avoid division by zero
                ratios.append(float('inf'))
            else:
                ratios.append(sequence[i] / sequence[i-1])
        return ratios
    
    def analyze_sequence(self, sequence_name, length=20):
        """Perform comprehensive analysis on a sequence"""
        sequence = self.generate_sequence(sequence_name, length)
        digital_roots = self.calculate_digital_roots(sequence)
        
        # Calculate ratios between consecutive terms (for convergence analysis)
        ratios = []
        for i in range(1, len(sequence)):
            if sequence[i-1] == 0:  # Avoid division by zero
                ratios.append(float('inf'))
            else:
                ratios.append(sequence[i] / sequence[i-1])
        
        # Analyze digital root patterns
        dr_pattern = {}
        for dr in digital_roots:
            dr_pattern[dr] = dr_pattern.get(dr, 0) + 1
        
        # Check for 3, 6, 9 occurrences in digital roots
        has_369 = all(dr in digital_roots for dr in [3, 6, 9])
        percentage_369 = sum(1 for dr in digital_roots if dr in [3, 6, 9]) / len(digital_roots) * 100
        
        # Calculate convergence to specific ratio
        if len(ratios) > 5:
            final_ratios = ratios[-5:]
            avg_ratio = sum(final_ratios) / len(final_ratios)
        else:
            avg_ratio = sum(ratios) / len(ratios) if ratios else 0
        
        # Try to identify the limit ratio 
        ratio_names = {
            PHI: "Golden Ratio (φ)",
            KRYSTAL_RATIO: "Krystal/Plastic Ratio",
            2.0: "Doubling",
            3.0: "Tripling"
        }
        
        closest_ratio = min(ratio_names.keys(), key=lambda x: abs(x - avg_ratio))
        ratio_name = ratio_names[closest_ratio] if abs(closest_ratio - avg_ratio) < 0.1 else "Unknown"
        
        return {
            "sequence": sequence,
            "digital_roots": digital_roots,
            "ratios": ratios,
            "dr_pattern": dr_pattern,
            "has_369": has_369,
            "percentage_369": percentage_369,
            "convergence_ratio": avg_ratio,
            "ratio_name": ratio_name,
            "dr_pattern_string": ", ".join([f"{k}: {v}" for k, v in sorted(dr_pattern.items())])
        }

class HexagramTopologyAnalyzer:
    """Class to analyze how different sequences align with the hexagram topology"""
    
    def __init__(self, sequence_generator):
        """Initialize with a sequence generator"""
        self.sequence_generator = sequence_generator
        self.hexagram = self._create_hexagram_graph()
        self.node_values_369 = self._assign_369_values()
        
    def _create_hexagram_graph(self):
        """Create a graph representation of the hexagram topology"""
        G = nx.Graph()
        
        # Add nodes for the hexagram (6 outer points)
        for i in range(6):
            angle = 2 * np.pi * i / 6
            x = np.cos(angle)
            y = np.sin(angle)
            G.add_node(i, pos=(x, y), type='outer')
        
        # Add central node
        G.add_node(6, pos=(0, 0), type='center')
        
        # Connect outer nodes to form the hexagram
        for i in range(6):
            # Connect to adjacent nodes
            G.add_edge(i, (i + 1) % 6)
            # Connect to center
            G.add_edge(i, 6)
            # Connect to opposite node (forming the star)
            G.add_edge(i, (i + 3) % 6)
        
        return G
    
    def _assign_369_values(self):
        """Assign 3, 6, 9 values to nodes based on their position"""
        values = {}
        for node in self.hexagram.nodes():
            if self.hexagram.nodes[node]['type'] == 'center':
                values[node] = 9  # Center represents completion (9)
            elif node % 2 == 0:
                values[node] = 3  # Even outer nodes represent creation (3)
            else:
                values[node] = 6  # Odd outer nodes represent harmony (6)
        return values
    
    def assign_sequence_values(self, sequence_name, length=7):
        """Assign values from a sequence to hexagram nodes"""
        sequence = self.sequence_generator.generate_sequence(sequence_name, length)
        
        # Assign values to nodes (we need at least 7 values)
        values = {}
        for i, node in enumerate(self.hexagram.nodes()):
            if i < len(sequence):
                values[node] = sequence[i]
            else:
                # If sequence is too short, repeat from beginning
                values[node] = sequence[i % len(sequence)]
        
        return values
    
    def calculate_digital_root_values(self, sequence_values):
        """Calculate digital root values for the sequence-assigned nodes"""
        dr_values = {}
        for node, value in sequence_values.items():
            # Calculate digital root
            dr = value
            while dr > 9:
                dr = sum(int(digit) for digit in str(dr))
            dr_values[node] = dr
        
        return dr_values
    
    def analyze_sequence_topology_alignment(self, sequence_name, use_digital_roots=True):
        """Analyze how well a sequence aligns with the hexagram topology"""
        # Assign sequence values to nodes
        sequence_values = self.assign_sequence_values(sequence_name)
        
        # Calculate digital roots if requested
        if use_digital_roots:
            node_values = self.calculate_digital_root_values(sequence_values)
        else:
            node_values = sequence_values
        
        # Calculate alignment with 369 pattern
        alignment_scores = {}
        for node in self.hexagram.nodes():
            # Perfect match is 100%, otherwise calculate similarity
            if node_values[node] == self.node_values_369[node]:
                alignment_scores[node] = 100.0
            else:
                # Calculate similarity based on [1-9] distance
                max_dist = 8  # Maximum possible distance in digital roots [1-9]
                dist = abs(node_values[node] - self.node_values_369[node])
                if dist > max_dist:  # Handle circular distance (e.g., 1 to 9)
                    dist = 9 - dist
                alignment_scores[node] = 100 * (1 - dist/max_dist)
        
        # Calculate overall alignment percentage
        overall_alignment = sum(alignment_scores.values()) / len(alignment_scores)
        
        # Check for perfect alignment at critical positions (3, 6, 9)
        critical_nodes = [node for node, value in self.node_values_369.items() if value in [3, 6, 9]]
        critical_alignment = sum(alignment_scores[node] for node in critical_nodes) / len(critical_nodes)
        
        # Calculate pattern matching with 369 values
        pattern_matching = {}
        for value in [3, 6, 9]:
            # Get nodes with this value in the 369 pattern
            target_nodes = [node for node, v in self.node_values_369.items() if v == value]
            # Get nodes with this value in the sequence pattern
            if use_digital_roots:
                sequence_nodes = [node for node, v in node_values.items() if v == value]
            else:
                sequence_nodes = []  # Direct values may not align with 3,6,9
            
            # Calculate match percentage
            if target_nodes:
                match_count = len(set(target_nodes) & set(sequence_nodes))
                pattern_matching[value] = 100 * match_count / len(target_nodes)
            else:
                pattern_matching[value] = 0.0
        
        return {
            "sequence_values": sequence_values,
            "node_values": node_values,
            "alignment_scores": alignment_scores,
            "overall_alignment": overall_alignment,
            "critical_alignment": critical_alignment,
            "pattern_matching": pattern_matching,
            "has_critical_alignment": critical_alignment > 90.0
        }
    
    def visualize_sequence_topology(self, sequence_name, use_digital_roots=True):
        """Visualize a sequence mapped to the hexagram topology"""
        # Assign sequence values to nodes
        sequence_values = self.assign_sequence_values(sequence_name)
        
        # Calculate digital roots if requested
        if use_digital_roots:
            node_values = self.calculate_digital_root_values(sequence_values)
        else:
            node_values = sequence_values
        
        # Get positions for nodes
        pos = nx.get_node_attributes(self.hexagram, 'pos')
        
        # Create colors based on digital root values
        # Similar to vortex mathematics coloring
        colors = ['#C71585', '#FF00FF', '#FF0000', '#FFA500', 
                 '#FFFF00', '#00FF00', '#00FFFF', '#0000FF', '#FFFFFF']
        
        node_colors = []
        for node in self.hexagram.nodes():
            # Get color based on digital root (1-9)
            dr = node_values[node]
            if dr < 1 or dr > 9:
                # Default color for values outside 1-9
                node_colors.append('gray')
            else:
                node_colors.append(colors[dr-1])
        
        plt.figure(figsize=(10, 10))
        nx.draw(self.hexagram, pos, with_labels=True, 
               node_color=node_colors, node_size=800, font_color='white',
               font_weight='bold', edge_color='gray', width=2)
        
        # Add sequence values to nodes
        pos_labels = {k: (v[0]*1.1, v[1]*1.1) for k, v in pos.items()}
        if use_digital_roots:
            labels = {k: f"{sequence_values[k]}→{node_values[k]}" for k in self.hexagram.nodes()}
        else:
            labels = {k: str(sequence_values[k]) for k in self.hexagram.nodes()}
        nx.draw_networkx_labels(self.hexagram, pos_labels, labels=labels)
        
        sequence_title = sequence_name.capitalize()
        dr_text = "Digital Roots" if use_digital_roots else "Raw Values"
        plt.title(f"{sequence_title} Sequence Mapped to Hexagram Topology ({dr_text})")
        plt.axis('off')
        return plt.gcf()

class HarmonicResonanceAnalyzer:
    """Class to analyze harmonic resonance of different sequences"""
    
    def __init__(self, sequence_generator):
        """Initialize with a sequence generator"""
        self.sequence_generator = sequence_generator
        
    def create_frequency_map(self, sequence, base_freq=220.0):
        """Map a sequence to audible frequencies"""
        frequencies = []
        for value in sequence:
            # Use either direct value scaling or logarithmic scaling
            if value == 0:
                freq = 0.0  # Special case for zero
            else:
                # Option 1: Direct scaling
                # freq = base_freq * (value / sequence[0]) if sequence[0] != 0 else base_freq
                
                # Option 2: Logarithmic scaling (better for audio)
                # Similar to musical notes, each doubling is an octave
                freq = base_freq * (2 ** (value / 12))
            
            frequencies.append(freq)
        
        return frequencies
    
    def create_waveform(self, frequencies, duration=5.0, sample_rate=1000):
        """Create a waveform based on sequence frequencies"""
        t = np.linspace(0, duration, int(duration * sample_rate))
        waveform = np.zeros_like(t)
        
        # Combine all frequencies with equal weighting
        for freq in frequencies:
            if freq > 0:
                waveform += np.sin(2 * np.pi * freq * t)
        
        # Normalize
        if waveform.max() > 0:
            waveform = waveform / waveform.max()
        
        return t, waveform
    
    def analyze_spectral_content(self, waveform, sample_rate=1000):
        """Analyze the spectral content of a waveform"""
        # Calculate FFT
        n = len(waveform)
        yf = fft.fft(waveform)
        xf = fft.fftfreq(n, 1/sample_rate)
        
        # Keep only positive frequencies
        mask = xf > 0
        frequencies = xf[mask]
        amplitudes = 2.0/n * np.abs(yf[mask])
        
        # Make sure arrays are 1-dimensional
        frequencies = np.asarray(frequencies).flatten()
        amplitudes = np.asarray(amplitudes).flatten()
        
        # Find peaks in the spectrum
        if len(amplitudes) > 0:
            peaks, _ = signal.find_peaks(amplitudes, height=0.05)
            if len(peaks) > 0:
                peak_freqs = frequencies[peaks]
                peak_amps = amplitudes[peaks]
            else:
                peak_freqs = np.array([])
                peak_amps = np.array([])
        else:
            peak_freqs = np.array([])
            peak_amps = np.array([])
        
        # Find harmonic relationships
        harmonic_relations = []
        for i in range(len(peak_freqs)-1):
            for j in range(i+1, len(peak_freqs)):
                if peak_freqs[i] > 0:
                    ratio = peak_freqs[j]/peak_freqs[i]
                    # Round to nearest 1/12 to find musical intervals
                    rounded_ratio = round(ratio * 12) / 12
                    harmonic_relations.append({
                        'freq1': peak_freqs[i],
                        'freq2': peak_freqs[j],
                        'ratio': ratio,
                        'rounded_ratio': rounded_ratio,
                        'is_harmonic': self._is_harmonic_ratio(ratio)
                    })
        
        # Calculate percentage of harmonic relationships
        if harmonic_relations:
            harmonic_percentage = 100 * sum(1 for hr in harmonic_relations if hr['is_harmonic']) / len(harmonic_relations)
        else:
            harmonic_percentage = 0.0
        
        return {
            'frequencies': frequencies,
            'amplitudes': amplitudes,
            'peak_frequencies': peak_freqs,
            'peak_amplitudes': peak_amps,
            'harmonic_relations': harmonic_relations,
            'harmonic_percentage': harmonic_percentage
        }
    
    def _is_harmonic_ratio(self, ratio, tolerance=0.05):
        """Check if a ratio is closely aligned with common harmonic ratios"""
        # Common harmonic ratios from music theory
        harmonic_ratios = [
            1.0,        # Unison
            1.059463,   # Minor Second (16/15)
            1.122462,   # Major Second (9/8)
            1.189207,   # Minor Third (6/5)
            1.259921,   # Major Third (5/4)
            1.334840,   # Perfect Fourth (4/3)
            1.414214,   # Augmented Fourth (sqrt(2))
            1.498307,   # Perfect Fifth (3/2)
            1.587401,   # Minor Sixth (8/5)
            1.681793,   # Major Sixth (5/3)
            1.781797,   # Minor Seventh (16/9)
            1.887749,   # Major Seventh (15/8)
            2.0         # Octave (2/1)
        ]
        
        # Check if the ratio is close to any harmonic ratio
        return any(abs(hr - ratio) < tolerance for hr in harmonic_ratios)
    
    def analyze_sequence_harmonics(self, sequence_name, length=20):
        """Analyze the harmonic properties of a sequence"""
        # Generate the sequence
        sequence = self.sequence_generator.generate_sequence(sequence_name, length)
        
        # Map to frequencies and create waveform
        frequencies = self.create_frequency_map(sequence)
        t, waveform = self.create_waveform(frequencies)
        
        # Analyze spectral content
        spectral_analysis = self.analyze_spectral_content(waveform)
        
        # Determine harmonic alignment with 369 system
        # In 369 system, we should see frequency relationships of 3:6:9
        
        # Extract peak frequencies
        peak_freqs = spectral_analysis['peak_frequencies']
        
        # Check for 3:6:9 ratio presence
        has_369_ratio = False
        for i in range(len(peak_freqs)-2):
            for j in range(i+1, len(peak_freqs)-1):
                for k in range(j+1, len(peak_freqs)):
                    # Check if these three frequencies form a 3:6:9 ratio
                    if peak_freqs[i] > 0:
                        r1 = peak_freqs[j]/peak_freqs[i]
                        r2 = peak_freqs[k]/peak_freqs[i]
                        
                        # Check if close to 3:6:9 ratios
                        if (abs(r1 - 2.0) < 0.1 and abs(r2 - 3.0) < 0.1):
                            has_369_ratio = True
                            break
        
        # Calculate a 369 alignment score
        # This combines harmonic percentage with 369 ratio presence
        alignment_score = spectral_analysis['harmonic_percentage']
        if has_369_ratio:
            alignment_score += 20.0  # Bonus for 369 alignment
        
        # Cap at 100%
        alignment_score = min(100.0, alignment_score)
        
        result = {
            'sequence': sequence,
            'frequencies': frequencies,
            'waveform': (t, waveform),
            'spectral_analysis': spectral_analysis,
            'has_369_ratio': has_369_ratio,
            'alignment_score': alignment_score
        }
        
        return result
    
    def plot_sequence_harmonics(self, sequence_name, length=20):
        """Plot the harmonic analysis of a sequence"""
        result = self.analyze_sequence_harmonics(sequence_name, length)
        
        t, waveform = result['waveform']
        spectral = result['spectral_analysis']
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
        
        # Plot waveform
        ax1.plot(t, waveform)
        ax1.set_title(f"{sequence_name.capitalize()} Sequence Waveform")
        ax1.set_xlabel("Time (s)")
        ax1.set_ylabel("Amplitude")
        ax1.grid(True)
        
        # Plot spectrum
        freqs = np.asarray(spectral['frequencies']).flatten()
        amps = np.asarray(spectral['amplitudes']).flatten()
        ax2.plot(freqs, amps, 'b-', alpha=0.5)
        
        # Make sure peak arrays are 1D
        peak_freqs = np.asarray(spectral['peak_frequencies']).flatten()
        peak_amps = np.asarray(spectral['peak_amplitudes']).flatten()
        
        if len(peak_freqs) > 0 and len(peak_amps) > 0:
            ax2.plot(peak_freqs, peak_amps, 'ro')
            
            # Annotate peaks
            for i, (freq, amp) in enumerate(zip(peak_freqs, peak_amps)):
                ax2.annotate(f"{freq:.1f} Hz", xy=(freq, amp),
                            xytext=(freq+10, amp+0.02),
                            arrowprops=dict(facecolor='black', shrink=0.05))
        
        ax2.set_title(f"Frequency Spectrum - Harmonic Alignment: {result['alignment_score']:.1f}%")
        ax2.set_xlabel("Frequency (Hz)")
        ax2.set_ylabel("Amplitude")
        ax2.set_xlim(0, 1000)  # Limit to audible range
        ax2.grid(True)
        
        plt.tight_layout()
        
        return fig, result

class PhaseRelationshipAnalyzer:
    """Class to analyze phase relationships between different sequences"""
    
    def __init__(self, sequence_generator):
        """Initialize with a sequence generator"""
        self.sequence_generator = sequence_generator
        
    def create_phase_model(self, sequence_name, length=10):
        """Create a mathematical model for phase evolution based on sequence"""
        sequence = self.sequence_generator.generate_sequence(sequence_name, length)
        
        # Map sequence to frequencies
        # We'll use the first 3 elements for a three-phase system
        phase_freqs = sequence[:3]
        if 0 in phase_freqs:  # Avoid zeros
            phase_freqs = [max(1, pf) for pf in phase_freqs]
        
        # Create phase evolution function
        def phase_evolution(t, phases):
            # Unpack the phases
            phi1, phi2, phi3 = phases
            
            # Define phase coupling constants
            k12 = 0.1  # Coupling between 1 and 2
            k23 = 0.1  # Coupling between 2 and 3
            k31 = 0.1  # Coupling between 3 and 1
            
            # Natural frequencies based on sequence
            omega1 = 2 * np.pi * phase_freqs[0]
            omega2 = 2 * np.pi * phase_freqs[1]
            omega3 = 2 * np.pi * phase_freqs[2]
            
            # Phase evolution equations with coupling
            dphi1_dt = omega1 + k31 * np.sin(phi3 - phi1)
            dphi2_dt = omega2 + k12 * np.sin(phi1 - phi2)
            dphi3_dt = omega3 + k23 * np.sin(phi2 - phi3)
            
            return [dphi1_dt, dphi2_dt, dphi3_dt]
        
        return phase_evolution, phase_freqs
    
    def simulate_phase_locking(self, sequence_name, duration=10.0):
        """Simulate phase locking behavior for a sequence"""
        phase_model, phase_freqs = self.create_phase_model(sequence_name)
        
        # Random initial phases
        initial_phases = 2 * np.pi * np.random.rand(3)
        
        # Time points
        t_span = (0, duration)
        t_eval = np.linspace(0, duration, 1000)
        
        # Solve differential equations
        solution = solve_ivp(phase_model, t_span, initial_phases, 
                        t_eval=t_eval, method='RK45')
        
        # Extract results
        t = solution.t
        phases = solution.y
        
        # Calculate phase differences (which should lock)
        phase_diff_12 = np.mod(phases[0] - phases[1], 2*np.pi)
        phase_diff_23 = np.mod(phases[1] - phases[2], 2*np.pi)
        phase_diff_31 = np.mod(phases[2] - phases[0], 2*np.pi)
        
        results = {
            'time': t,
            'phases': phases,
            'phase_diff_12': phase_diff_12,
            'phase_diff_23': phase_diff_23,
            'phase_diff_31': phase_diff_31,
            'phase_freqs': phase_freqs
        }
        
        return results
    
    def calculate_phase_stability(self, results):
        """Calculate phase stability metrics"""
        # Last portion of simulation after transients
        t = results['time']
        cutoff_idx = int(len(t) * 0.7)  # Use last 30% for stability metrics
        
        # Phase differences in stable region
        phase_diff_12_stable = results['phase_diff_12'][cutoff_idx:]
        phase_diff_23_stable = results['phase_diff_23'][cutoff_idx:]
        phase_diff_31_stable = results['phase_diff_31'][cutoff_idx:]
        
        # Calculate stability metrics (lower variance = more stable)
        stability_12 = 1.0 / (np.var(phase_diff_12_stable) + 1e-10)
        stability_23 = 1.0 / (np.var(phase_diff_23_stable) + 1e-10)
        stability_31 = 1.0 / (np.var(phase_diff_31_stable) + 1e-10)
        
        # Normalize to 0-100 scale
        max_stability = max(stability_12, stability_23, stability_31)
        stability_12 = 100 * stability_12 / max_stability
        stability_23 = 100 * stability_23 / max_stability
        stability_31 = 100 * stability_31 / max_stability
        
        # Calculate overall stability
        overall_stability = (stability_12 + stability_23 + stability_31) / 3
        
        # Check if phase differences converge to golden ratio or simple fractions
        def check_ratio(phase_diff, target_ratio, tolerance=0.1):
            mean_ratio = np.mean(phase_diff) / (2*np.pi)
            return abs(mean_ratio - target_ratio) < tolerance
        
        # Common harmonious ratios to check
        ratios_to_check = [1/3, 1/2, 2/3, 1/PHI, 1/KRYSTAL_RATIO]
        ratio_names = ["1:3", "1:2", "2:3", "1:φ", "1:KRYSTAL"]
        
        # Check for ratio alignments
        ratio_alignments = {}
        for i, ratio in enumerate(ratios_to_check):
            name = ratio_names[i]
            ratio_alignments[name] = {
                "12": check_ratio(phase_diff_12_stable, ratio),
                "23": check_ratio(phase_diff_23_stable, ratio),
                "31": check_ratio(phase_diff_31_stable, ratio)
            }
        
        return {
            "stability_12": stability_12,
            "stability_23": stability_23,
            "stability_31": stability_31,
            "overall_stability": overall_stability,
            "ratio_alignments": ratio_alignments
        }
    
    def plot_phase_locking(self, results):
        """Plot phase locking behavior"""
        t = results['time']
        phases = results['phases']
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
        
        # Plot individual phases
        ax1.plot(t, np.mod(phases[0], 2*np.pi), 'r-', label=f'Phase 1 (f={results["phase_freqs"][0]})')
        ax1.plot(t, np.mod(phases[1], 2*np.pi), 'g-', label=f'Phase 2 (f={results["phase_freqs"][1]})')
        ax1.plot(t, np.mod(phases[2], 2*np.pi), 'b-', label=f'Phase 3 (f={results["phase_freqs"][2]})')
        
        ax1.set_title('Phase Evolution in Three-Phase System')
        ax1.set_xlabel('Time')
        ax1.set_ylabel('Phase (rad)')
        ax1.set_ylim(0, 2*np.pi)
        ax1.legend()
        ax1.grid(True)
        
        # Plot phase differences
        ax2.plot(t, results['phase_diff_12'], 'r-', label='Φ1 - Φ2')
        ax2.plot(t, results['phase_diff_23'], 'g-', label='Φ2 - Φ3')
        ax2.plot(t, results['phase_diff_31'], 'b-', label='Φ3 - Φ1')
        
        ax2.set_title('Phase Differences (Locking Behavior)')
        ax2.set_xlabel('Time')
        ax2.set_ylabel('Phase Difference (rad)')
        ax2.set_ylim(0, 2*np.pi)
        ax2.legend()
        ax2.grid(True)
        
        plt.tight_layout()
        return fig
    
    def analyze_sequence_phase_stability(self, sequence_name, duration=10.0):
        """Analyze phase stability for a sequence"""
        phase_results = self.simulate_phase_locking(sequence_name, duration)
        stability_metrics = self.calculate_phase_stability(phase_results)
        
        return {
            'sequence_name': sequence_name,
            'phase_results': phase_results,
            'stability_metrics': stability_metrics 
        }

class BaseNSystemAnalyzer:
    """Class to analyze how different sequences interact with base-n number systems"""
    
    def __init__(self, sequence_generator):
        """Initialize with a sequence generator"""
        self.sequence_generator = sequence_generator
        self.base_systems = {
            "base-5": 5,    # Pentatonic base
            "base-7": 7,    # Diatonic base
            "base-9": 9,    # Vortex base
            "base-11": 11,  # Harmonic base
            "base-12": 12   # Chromatic base
        }
    
    def convert_to_base(self, number, base):
        """Convert a decimal number to a different base"""
        if number == 0:
            return [0]
            
        digits = []
        while number:
            digits.append(int(number % base))
            number //= base
            
        return digits[::-1]  # Reverse to get correct order
    
    def analyze_sequence_in_base(self, sequence_name, base_name, length=20):
        """Analyze sequence properties when represented in different base-n systems"""
        sequence = self.sequence_generator.generate_sequence(sequence_name, length)
        base = self.base_systems[base_name]
        
        # Convert each number to the specified base
        base_representations = []
        for num in sequence:
            base_rep = self.convert_to_base(num, base)
            base_representations.append(base_rep)
        
        # Analyze digital roots in the original base-10 and target base-n
        base10_digital_roots = []
        basen_digital_roots = []
        
        for i, num in enumerate(sequence):
            # Base-10 digital root
            dr10 = num
            while dr10 > 9:
                dr10 = sum(int(digit) for digit in str(dr10))
            base10_digital_roots.append(dr10)
            
            # Base-n digital "root" (sum of digits in base-n)
            drn = sum(base_representations[i])
            basen_digital_roots.append(drn)
        
        # Check for patterns in basen_digital_roots
        # 1. Check periodicity
        periodic = False
        period_length = 0
        for period in range(1, len(basen_digital_roots)//2 + 1):
            is_periodic = True
            for i in range(period, len(basen_digital_roots)):
                if i + period < len(basen_digital_roots):
                    if basen_digital_roots[i] != basen_digital_roots[i + period]:
                        is_periodic = False
                        break
            
            if is_periodic:
                periodic = True
                period_length = period
                break
        
        # 2. Check for presence of 3, 6, 9 pattern in base-10 digital roots
        has_369_pattern = all(dr in base10_digital_roots for dr in [3, 6, 9])
        
        # 3. Check ratio of base-n sum to base-10 digital root
        ratios = []
        for b10, bn in zip(base10_digital_roots, basen_digital_roots):
            if b10 > 0:
                ratios.append(bn / b10)
            else:
                ratios.append(0)
        
        avg_ratio = sum(ratios) / len(ratios) if ratios else 0
        
        # Calculate alignment score for this base
        # Factors considered:
        # 1. Periodicity (more periodic = higher score)
        # 2. Presence of 3,6,9 pattern (existence = higher score)
        # 3. Consistency of ratio (lower variance = higher score)
        
        periodicity_score = 100 if periodic else 0
        pattern_score = 100 if has_369_pattern else 0
        ratio_variance = np.var(ratios) if ratios else float('inf')
        consistency_score = 100 / (1 + ratio_variance)
        
        alignment_score = (periodicity_score + pattern_score + consistency_score) / 3
        
        return {
            'sequence': sequence,
            'base': base,
            'base_representations': base_representations,
            'base10_digital_roots': base10_digital_roots,
            'basen_digital_roots': basen_digital_roots,
            'periodic': periodic,
            'period_length': period_length,
            'has_369_pattern': has_369_pattern,
            'avg_ratio': avg_ratio,
            'ratio_variance': ratio_variance,
            'alignment_score': alignment_score
        }
    
    def analyze_sequence_across_bases(self, sequence_name, length=20):
        """Analyze how a sequence behaves across all base-n systems"""
        results = {}
        for base_name in self.base_systems:
            results[base_name] = self.analyze_sequence_in_base(sequence_name, base_name, length)
        
        # Determine which base is most aligned with this sequence
        base_scores = {base: results[base]['alignment_score'] for base in results}
        best_base = max(base_scores.items(), key=lambda x: x[1])[0]
        best_score = base_scores[best_base]
        
        return {
            'sequence_name': sequence_name,
            'base_results': results,
            'best_base': best_base,
            'best_score': best_score
        }
    
    def plot_base_alignment(self, sequence_name, length=20):
        """Plot alignment scores across different bases"""
        analysis = self.analyze_sequence_across_bases(sequence_name, length)
        
        bases = list(analysis['base_results'].keys())
        scores = [analysis['base_results'][base]['alignment_score'] for base in bases]
        
        plt.figure(figsize=(10, 6))
        plt.bar(bases, scores, color='teal')
        plt.title(f'{sequence_name.capitalize()} Sequence Alignment with Base-n Systems')
        plt.xlabel('Number Base')
        plt.ylabel('Alignment Score')
        plt.ylim(0, 100)
        
        for i, score in enumerate(scores):
            plt.text(i, score + 2, f'{score:.1f}', ha='center')
        
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        return plt.gcf(), analysis

class SequenceIntegrationTester:
    """Master class to run all sequence integration tests and generate reports"""
    
    def __init__(self):
        """Initialize the test suite with all analyzers"""
        self.sequence_generator = SequenceGenerator()
        self.hexagram_analyzer = HexagramTopologyAnalyzer(self.sequence_generator)
        self.harmonic_analyzer = HarmonicResonanceAnalyzer(self.sequence_generator)
        self.phase_analyzer = PhaseRelationshipAnalyzer(self.sequence_generator)
        self.base_analyzer = BaseNSystemAnalyzer(self.sequence_generator)
        
        # Available sequences for testing
        self.available_sequences = list(self.sequence_generator.available_sequences.keys())
    
    def run_comprehensive_test(self, sequence_name, test_length=20):
        """Run all tests for a specific sequence"""
        # Check if sequence is valid
        if sequence_name.lower() not in self.available_sequences:
            raise ValueError(f"Sequence '{sequence_name}' not recognized")
        
        # Generate and analyze basic sequence properties
        sequence_analysis = self.sequence_generator.analyze_sequence(sequence_name, test_length)
        
        # Test hexagram topology alignment
        topology_alignment = self.hexagram_analyzer.analyze_sequence_topology_alignment(sequence_name)
        
        # Test harmonic resonance
        harmonic_analysis = self.harmonic_analyzer.analyze_sequence_harmonics(sequence_name, test_length)
        
        # Test phase stability
        phase_stability = self.phase_analyzer.analyze_sequence_phase_stability(sequence_name)
        
        # Test base-n system alignment
        base_alignment = self.base_analyzer.analyze_sequence_across_bases(sequence_name, test_length)
        
        # Combine all results
        results = {
            'sequence_name': sequence_name,
            'sequence_analysis': sequence_analysis,
            'topology_alignment': topology_alignment,
            'harmonic_analysis': harmonic_analysis,
            'phase_stability': phase_stability,
            'base_alignment': base_alignment
        }
        
        return results
    
    def generate_test_report(self, results):
        """Generate a comprehensive test report from test results"""
        
        sequence_name = results['sequence_name']
        
        # Calculate overall viability score
        # This combines scores from all test categories
        
        # 1. Topology Alignment (30% weight)
        topology_score = results['topology_alignment']['overall_alignment']
        
        # 2. Harmonic Resonance (25% weight)
        harmonic_score = results['harmonic_analysis']['alignment_score']
        
        # 3. Phase Stability (25% weight)
        phase_score = results['phase_stability']['stability_metrics']['overall_stability']
        
        # 4. Base-n Alignment (20% weight)
        base_score = results['base_alignment']['best_score']
        
        # Weighted average
        viability_score = (
            topology_score * 0.30 +
            harmonic_score * 0.25 +
            phase_score * 0.25 +
            base_score * 0.20
        )
        
        # Generate summary metrics
        summary = {
            'sequence_name': sequence_name,
            'topology_alignment': topology_score,
            'harmonic_resonance': harmonic_score,
            'phase_stability': phase_score,
            'best_base_system': results['base_alignment']['best_base'],
            'base_alignment_score': base_score,
            'overall_viability': viability_score,
            '369_compatibility': results['sequence_analysis']['percentage_369'],
            'digital_root_pattern': results['sequence_analysis']['dr_pattern_string'],
            'convergence_ratio': f"{results['sequence_analysis']['convergence_ratio']:.4f} ({results['sequence_analysis']['ratio_name']})"
        }
        
        # Additional insights
        insights = []
        
        # Topology insights
        if results['topology_alignment']['critical_alignment'] > 90:
            insights.append("The sequence aligns exceptionally well with critical 3-6-9 positions in the hexagram topology.")
        elif results['topology_alignment']['critical_alignment'] > 70:
            insights.append("The sequence shows good alignment with 3-6-9 positions in the hexagram topology.")
        else:
            insights.append("The sequence does not align well with 3-6-9 positions in the hexagram topology.")
        
        # Harmonic insights
        if results['harmonic_analysis']['has_369_ratio']:
            insights.append("The sequence produces harmonics with a 3:6:9 frequency ratio, indicating strong harmonic alignment.")
        else:
            insights.append("The sequence does not naturally produce the 3:6:9 harmonic ratio.")
        
        # Phase stability insights
        for ratio_name, alignments in results['phase_stability']['stability_metrics']['ratio_alignments'].items():
            if sum(alignments.values()) >= 2:
                insights.append(f"The sequence shows phase locking at the {ratio_name} ratio.")
        
        # Base system insights
        best_base = results['base_alignment']['best_base']
        insights.append(f"The sequence is most compatible with {best_base} number system.")
        
        # Overall assessment
        if viability_score >= 90:
            assessment = f"The {sequence_name} sequence shows excellent viability for integration with our quantum harmonic system."
        elif viability_score >= 75:
            assessment = f"The {sequence_name} sequence shows good viability for integration with our quantum harmonic system."
        elif viability_score >= 60:
            assessment = f"The {sequence_name} sequence shows moderate viability for integration with our quantum harmonic system."
        else:
            assessment = f"The {sequence_name} sequence shows low viability for integration with our quantum harmonic system."
        
        insights.append(assessment)
        
        report = {
            'summary': summary,
            'insights': insights,
            'detailed_results': results
        }
        
        return report
    
    def compare_sequences(self, sequence_list=None):
        """Run tests on multiple sequences and compare results"""
        if sequence_list is None:
            sequence_list = self.available_sequences
        
        comparison_results = {}
        for sequence in sequence_list:
            test_results = self.run_comprehensive_test(sequence)
            report = self.generate_test_report(test_results)
            comparison_results[sequence] = report
        
        # Generate comparison metrics
        comparison_metrics = {}
        for sequence, report in comparison_results.items():
            comparison_metrics[sequence] = report['summary']
        
        return {
            'individual_reports': comparison_results,
            'comparison_metrics': comparison_metrics
        }

def display_sequence_test_results(report):
    """Display test results in a Streamlit interface"""
    st.header(f"Sequence Integration Test: {report['summary']['sequence_name'].capitalize()}")
    
    # Show overall viability score
    st.subheader("Overall Test Results")
    viability = report['summary']['overall_viability']
    
    # Create color-coded viability display
    if viability >= 90:
        color = "green"
    elif viability >= 75:
        color = "lightgreen"
    elif viability >= 60:
        color = "orange"
    else:
        color = "red"
        
    st.markdown(f"""
    <div style="background-color:{color}; padding:10px; border-radius:5px;">
        <h3 style="text-align:center; color:white;">Overall Viability: {viability:.1f}%</h3>
    </div>
    """, unsafe_allow_html=True)
    
    # Display detailed metrics
    st.markdown("### Detailed Metrics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Topology Alignment", f"{report['summary']['topology_alignment']:.1f}%", help="How well the sequence aligns with hexagram topology nodes")
        st.metric("Harmonic Resonance", f"{report['summary']['harmonic_resonance']:.1f}%", help="How well the sequence creates harmonic frequency relationships")
    
    with col2:
        st.metric("Phase Stability", f"{report['summary']['phase_stability']:.1f}%", help="How stable the phase relationships are between sequence components")
        st.metric("Base System Alignment", f"{report['summary']['base_alignment_score']:.1f}%", help=f"Alignment with {report['summary']['best_base_system']} number system")
    
    # Display key properties
    st.markdown("### Key Properties")
    property_data = {
        'Property': ['369 Pattern Compatibility', 'Digital Root Pattern', 'Convergence Ratio', 'Best Number Base'],
        'Value': [
            f"{report['summary']['369_compatibility']:.1f}%",
            report['summary']['digital_root_pattern'],
            report['summary']['convergence_ratio'],
            report['summary']['best_base_system']
        ]
    }
    st.table(pd.DataFrame(property_data))
    
    # Display insights
    st.markdown("### Analysis Insights")
    for insight in report['insights']:
        st.markdown(f"- {insight}")
    
    # Display visualizations in tabs
    st.markdown("### Visualizations")
    viz_tabs = st.tabs(["Topology Mapping", "Harmonic Analysis", "Phase Stability", "Base-n Alignment"])
    
    # These would be implemented to show the visualizations for each aspect of testing
    # In a real implementation, you'd create these visualizations from the detailed results
    with viz_tabs[0]:
        st.markdown("Visualization of sequence mapped to hexagram topology would appear here.")
        
    with viz_tabs[1]:
        st.markdown("Visualization of harmonic analysis would appear here.")
        
    with viz_tabs[2]:
        st.markdown("Visualization of phase stability analysis would appear here.")
        
    with viz_tabs[3]:
        st.markdown("Visualization of base-n system alignment would appear here.")

def display_sequence_comparison(comparison_results):
    """Display sequence comparison results in a Streamlit interface"""
    st.header("Sequence Integration Comparison")
    
    # Create comparison table
    comparison_data = []
    for sequence, metrics in comparison_results['comparison_metrics'].items():
        comparison_data.append({
            'Sequence': sequence.capitalize(),
            'Topology Alignment': f"{metrics['topology_alignment']:.1f}%",
            'Harmonic Resonance': f"{metrics['harmonic_resonance']:.1f}%",
            'Phase Stability': f"{metrics['phase_stability']:.1f}%",
            'Base Alignment': f"{metrics['base_alignment_score']:.1f}%",
            'Overall Viability': f"{metrics['overall_viability']:.1f}%"
        })
    
    comparison_df = pd.DataFrame(comparison_data)
    st.table(comparison_df)
    
    # Create bar chart for overall viability
    sequences = [metrics['sequence_name'].capitalize() for metrics in comparison_results['comparison_metrics'].values()]
    viability_scores = [metrics['overall_viability'] for metrics in comparison_results['comparison_metrics'].values()]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(sequences, viability_scores, color='teal')
    
    ax.set_ylim(0, 100)
    ax.set_ylabel('Overall Viability Score (%)')
    ax.set_title('Sequence Integration Viability Comparison')
    
    for i, bar in enumerate(bars):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{viability_scores[i]:.1f}%',
                ha='center', va='bottom')
    
    plt.tight_layout()
    st.pyplot(fig)
    
    # Categorical breakdown for each sequence
    st.subheader("Categorical Performance")
    
    # Prepare data for radar chart
    categories = ['Topology', 'Harmonics', 'Phase', 'Base-n']
    
    # Create radar chart with plotly
    fig = go.Figure()
    
    for sequence, metrics in comparison_results['comparison_metrics'].items():
        values = [
            metrics['topology_alignment'],
            metrics['harmonic_resonance'],
            metrics['phase_stability'],
            metrics['base_alignment_score']
        ]
        
        # Close the loop for radar chart
        values_loop = values + [values[0]]
        categories_loop = categories + [categories[0]]
        
        fig.add_trace(go.Scatterpolar(
            r=values_loop,
            theta=categories_loop,
            fill='toself',
            name=sequence.capitalize()
        ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )
        ),
        showlegend=True,
        title="Categorical Performance Comparison"
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Key insights section
    st.subheader("Key Insights")
    
    # Find best sequence overall
    best_sequence = max(comparison_results['comparison_metrics'].items(), 
                        key=lambda x: x[1]['overall_viability'])[0]
    
    # Find best for each category
    best_topology = max(comparison_results['comparison_metrics'].items(), 
                        key=lambda x: x[1]['topology_alignment'])[0]
    best_harmonic = max(comparison_results['comparison_metrics'].items(), 
                        key=lambda x: x[1]['harmonic_resonance'])[0]
    best_phase = max(comparison_results['comparison_metrics'].items(), 
                    key=lambda x: x[1]['phase_stability'])[0]
    best_base = max(comparison_results['comparison_metrics'].items(), 
                    key=lambda x: x[1]['base_alignment_score'])[0]
    
    st.markdown(f"""
    - **Best Overall Sequence**: {best_sequence.capitalize()} ({comparison_results['comparison_metrics'][best_sequence]['overall_viability']:.1f}%)
    - **Best for Topology Alignment**: {best_topology.capitalize()} ({comparison_results['comparison_metrics'][best_topology]['topology_alignment']:.1f}%)
    - **Best for Harmonic Resonance**: {best_harmonic.capitalize()} ({comparison_results['comparison_metrics'][best_harmonic]['harmonic_resonance']:.1f}%)
    - **Best for Phase Stability**: {best_phase.capitalize()} ({comparison_results['comparison_metrics'][best_phase]['phase_stability']:.1f}%)
    - **Best for Base-n Alignment**: {best_base.capitalize()} ({comparison_results['comparison_metrics'][best_base]['base_alignment_score']:.1f}%, with {comparison_results['comparison_metrics'][best_base]['best_base_system']})
    """)
    
    # Cross-sequence insights
    unique_bases = set(metrics['best_base_system'] for metrics in comparison_results['comparison_metrics'].values())
    if len(unique_bases) < len(comparison_results['comparison_metrics']):
        common_bases = {}
        for base in unique_bases:
            sequences = [seq for seq, metrics in comparison_results['comparison_metrics'].items() 
                        if metrics['best_base_system'] == base]
            if len(sequences) > 1:
                common_bases[base] = sequences
        
        if common_bases:
            st.markdown("### Common Base System Alignments")
            for base, sequences in common_bases.items():
                st.markdown(f"- {base}: {', '.join(s.capitalize() for s in sequences)}")
    
    # Suggest potential hybrid approaches
    st.markdown("### Potential Hybrid Approaches")
    st.markdown("""
    Based on the performance analysis, the following hybrid approaches might be beneficial:
    """)
    
    # This would be implemented to suggest specific hybrid approaches based on the results
    # For example, combining sequences that excel in different categories

def run_sequence_tests():
    """Run tests on all sequences and return the results"""
    tester = SequenceIntegrationTester()
    comparison_results = tester.compare_sequences()
    return comparison_results

def render_sequence_testing():
    """Render the sequence testing section in the Streamlit interface"""
    st.title("Integer Sequence Integration Testing")
    
    st.markdown("""
    This module tests how well different integer sequences integrate with our existing quantum
    harmonic system. The tests evaluate alignment with our tensor topology, harmonic resonance,
    phase stability, and compatibility with base-n number systems.
    """)
    
    # Create tabs for individual sequence testing and comparison
    tabs = st.tabs(["Sequence Comparison", "Individual Testing", "Theoretical Framework"])
    
    with tabs[0]:
        # Run tests on all sequences
        if st.button("Run Full Sequence Comparison", key="run_comparison"):
            with st.spinner("Running comprehensive tests on all sequences..."):
                comparison_results = run_sequence_tests()
                st.session_state.comparison_results = comparison_results
        
        # Display results if available
        if "comparison_results" in st.session_state:
            display_sequence_comparison(st.session_state.comparison_results)
    
    with tabs[1]:
        # Interface for testing individual sequences
        st.subheader("Test Individual Sequence")
        
        tester = SequenceIntegrationTester()
        sequence_options = [seq.capitalize() for seq in tester.available_sequences]
        
        selected_sequence = st.selectbox("Select Sequence", sequence_options)
        
        if st.button("Run Tests", key="run_individual"):
            with st.spinner(f"Testing {selected_sequence} sequence..."):
                test_results = tester.run_comprehensive_test(selected_sequence.lower())
                report = tester.generate_test_report(test_results)
                st.session_state.individual_report = report
        
        # Display results if available
        if "individual_report" in st.session_state:
            display_sequence_test_results(st.session_state.individual_report)
    
    with tabs[2]:
        # Explanation of theoretical framework
        st.subheader("Theoretical Framework")
        
        st.markdown("""
        ### Mathematical Foundations
        
        The integration testing framework evaluates mathematical compatibility between different 
        integer sequences and our existing quantum harmonic system through four primary lenses:
        
        1. **Topological Alignment**: How well sequence values map to our hexagram topology
           nodes with 3-6-9 assignment patterns
        
        2. **Harmonic Resonance**: How well sequence-derived frequencies create harmonious 
           patterns with optimal mathematical relationships
        
        3. **Phase Stability**: How stable the phase relationships are between components derived
           from the sequence
        
        4. **Base-n System Compatibility**: How well the sequence integrates with our various 
           mathematical domains (Base-5, Base-7, Base-9, Base-11, Base-12)
        
        ### Sequence Types
        
        We test the following sequences:
        
        - **Fibonacci (0,1,1,2,3,5,8,13...)**: The standard sequence with golden ratio convergence
        
        - **Krystal (1,1,1,2,2,3,4,5,7,9...)**: A sequence based on the plastic number (≈1.324718)
          that follows the recurrence relation P(n) = P(n-2) + P(n-3)
        
        - **Lucas (2,1,3,4,7,11...)**: Similar to Fibonacci but with different starting values
        
        - **Padovan (1,1,1,2,2,3,4,5,7,9...)**: Based on the plastic number, follows the same
          recurrence as Krystal but with different initial values
        
        - **Recamán (0,1,3,6,2,7,13...)**: Generated by a unique "subtract if possible, otherwise add" 
          rule
        
        - **Look-and-Say (1,11,21,1211...)**: A self-descriptive sequence based on describing
          the previous term
        
        ### Integration Potential
        
        Each sequence is evaluated for its potential to:
        
        1. **Enhance Information Density**: Some sequences may allow more efficient encoding 
           of information in our system
        
        2. **Optimize Domain-Specific Operations**: Certain sequences may excel for specific 
           mathematical domains or operations
        
        3. **Create Hybrid Systems**: Combinations of sequences could enhance system capabilities
           for multi-domain computing
        
        4. **Align with Tetryonic Layout**: Potential for mapping to tetryonic (tetrahedral) energy 
           state frameworks
        """)
        
        # Visual representation of sequence comparisons
        st.subheader("Integration Testing Framework")
        
        st.image("attached_assets/image_1744064353986.png", 
                caption="Fractal Topological Structure Used in Sequence Integration Testing", 
                use_container_width=True)

if __name__ == "__main__":
    # Stand-alone testing
    tester = SequenceIntegrationTester()
    comparison_results = tester.compare_sequences()
    print(comparison_results)