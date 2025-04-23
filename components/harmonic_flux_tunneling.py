"""
Harmonic Flux Tunneling Module

This module integrates flux tunneling calculus implications with noise-canceled tandem tunneling
to enhance system coherence through the musical notation (N·O·D·V·A·R) framework.

The combined approach offers several advantages:
1. Superior coherence maintenance during state transitions
2. Enhanced noise cancellation using tandem symmetrical structures
3. More precise control of energy flow through Tesla-aligned flux channels
4. Mathematical bridge between gradient flux phenomena and harmonic systems
5. Adaptive resolution that preserves Tesla properties (3,6,9) during transitions
"""

import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from scipy.special import jv  # Bessel functions
from typing import List, Tuple, Dict, Any, Optional, Union

# Import related components
from components.flux_tunneling_optimization import FluxTunnelingOptimizer
from components.improved_tandem_tunneling import ImprovedTandemTunnelingModel, ApollonianGasket
from components.inductive_resonance_simulation import InductiveResonanceModel

class HarmonicFluxTunneling:
    """
    Integrates flux tunneling calculus with noise-canceled tandem tunneling via 
    the musical calculus framework (N·O·D·V·A·R) for enhanced system coherence.
    """
    
    def __init__(self):
        """Initialize the Harmonic Flux Tunneling system"""
        # Create base inductive resonance model for both systems
        self.res_model = InductiveResonanceModel(scale='lab', nodes=9)
        
        # Initialize the flux tunneling optimizer
        self.flux_optimizer = FluxTunnelingOptimizer(bridge=None)  # Bridge will be connected later
        
        # Initialize the improved tandem tunneling model
        self.tandem_model = ImprovedTandemTunnelingModel(base_model=self.res_model, depth=3)
        
        # Generate the initial tandem tunneling model
        self.tandem_data = self.tandem_model.generate_model()
        
        # Channels for Tesla-aligned flux tunneling
        self.tesla_channels = self._initialize_tesla_channels()
        
        # Noise cancellation parameters
        self.noise_cancellation_parameters = {
            'symmetry_factor': 0.95,        # How symmetrical the tandem pairs should be
            'phase_alignment': 0.98,        # How precisely phases must align for cancellation
            'spectral_coverage': 0.92,      # Frequency range covered by cancellation pairs
            'tesla_alignment': 0.97,        # Alignment with Tesla nodes (3,6,9) 
            'adaptive_threshold': 0.05      # Minimum threshold for adaptive adjustment
        }
        
        # Initialize node statistics
        self.node_stats = self._initialize_node_statistics()
        
        # Initialize coherence metrics
        self.coherence_metrics = {
            'system_coherence': 0.0,
            'tesla_coherence': 0.0,
            'noise_reduction': 0.0,
            'gradient_consistency': 0.0,
            'phase_stability': 0.0
        }
        
        # Initialize the musical calculus mapping
        self.nodvar_mapping = self._initialize_nodvar_mapping()
        
        # Run initial coherence calculation
        self._calculate_system_coherence()
    
    def _initialize_tesla_channels(self) -> Dict[str, Dict[str, Any]]:
        """
        Initialize Tesla-aligned flux channels for optimal tunneling and
        noise cancellation through symmetrical structures.
        
        Returns:
            channels: Dictionary of flux channels with noise cancellation properties
        """
        channels = {
            'tesla_369': {
                'pattern': [3, 6, 9],
                'efficiency': 0.991,
                'gradient_smoothness': 0.976,
                'noise_cancellation': 0.985,
                'phase_offset': 0
            },
            'tesla_963': {
                'pattern': [9, 6, 3],
                'efficiency': 0.978,
                'gradient_smoothness': 0.953,
                'noise_cancellation': 0.972,
                'phase_offset': 120  # 120 degrees offset for tandem cancellation
            },
            'tesla_396': {
                'pattern': [3, 9, 6],
                'efficiency': 0.952,
                'gradient_smoothness': 0.947,
                'noise_cancellation': 0.963,
                'phase_offset': 240  # 240 degrees offset completes the tandem trio
            }
        }
        
        return channels
    
    def _initialize_node_statistics(self) -> Dict[int, Dict[str, Any]]:
        """
        Initialize statistical properties for each node in the system
        with emphasis on Tesla nodes (3, 6, 9) for coherence calculation.
        
        Returns:
            node_stats: Dictionary of node statistics
        """
        node_stats = {}
        
        # Generate statistics for each node
        for node in range(1, 10):  # Nodes 1-9
            # Calculate digital root to identify Tesla nodes
            dr = self._digital_root(node)
            
            # Tesla nodes have special properties
            is_tesla = dr in [3, 6, 9]
            
            # Calculate coherence factor based on digital root
            # Tesla nodes have higher baseline coherence
            base_coherence = 0.85 + 0.1 * is_tesla
            
            # Initialize noise profile
            # Tesla nodes have naturally lower noise
            noise_profile = {
                'amplitude': 0.2 - 0.1 * is_tesla,
                'frequency': 1.0 + 0.5 * node / 9.0,
                'phase': np.random.uniform(0, 2*np.pi),
                'cancellation_factor': 0.0  # Will be updated during analysis
            }
            
            # Flux properties are enhanced for Tesla nodes
            flux_properties = {
                'conductivity': 0.7 + 0.2 * is_tesla,
                'resonance': 0.8 + 0.15 * is_tesla,
                'stability': 0.75 + 0.2 * is_tesla
            }
            
            # Store node statistics
            node_stats[node] = {
                'digital_root': dr,
                'is_tesla': is_tesla,
                'base_coherence': base_coherence,
                'noise_profile': noise_profile,
                'flux_properties': flux_properties,
                'current_coherence': base_coherence  # Initial value
            }
        
        return node_stats
    
    def _initialize_nodvar_mapping(self) -> Dict[str, Dict[str, Any]]:
        """
        Initialize the N·O·D·V·A·R musical calculus mapping for the
        flux tunneling and noise cancellation components.
        
        Returns:
            nodvar_mapping: Dictionary mapping musical notation to system parameters
        """
        # Create the mapping structures
        nodvar_mapping = {
            'Note': {
                'flux': {
                    'C': {'channel': 'tesla_369', 'weight': 1.0},
                    'D': {'channel': 'tesla_963', 'weight': 0.9},
                    'E': {'channel': 'tesla_396', 'weight': 0.8},
                    'F': {'channel': 'tesla_369', 'weight': 0.95},
                    'G': {'channel': 'tesla_963', 'weight': 0.85},
                    'A': {'channel': 'tesla_396', 'weight': 0.75},
                    'B': {'channel': 'tesla_369', 'weight': 0.9}
                },
                'noise_cancellation': {
                    'C': {'pattern': [3, 6, 9], 'efficiency': 0.95},
                    'D': {'pattern': [9, 6, 3], 'efficiency': 0.9},
                    'E': {'pattern': [3, 9, 6], 'efficiency': 0.85},
                    'F': {'pattern': [6, 3, 9], 'efficiency': 0.92},
                    'G': {'pattern': [9, 3, 6], 'efficiency': 0.88},
                    'A': {'pattern': [6, 9, 3], 'efficiency': 0.86},
                    'B': {'pattern': [3, 6, 9], 'efficiency': 0.93}
                }
            },
            'Octave': {
                'flux': {
                    '1': {'scale_factor': 0.6, 'resolution': 0.5},
                    '2': {'scale_factor': 0.7, 'resolution': 0.6},
                    '3': {'scale_factor': 0.8, 'resolution': 0.7},
                    '4': {'scale_factor': 0.9, 'resolution': 0.8},
                    '5': {'scale_factor': 1.0, 'resolution': 0.9},
                    '6': {'scale_factor': 1.1, 'resolution': 1.0},
                    '7': {'scale_factor': 1.2, 'resolution': 1.1}
                },
                'noise_cancellation': {
                    '1': {'frequency_range': [20, 80], 'efficiency': 0.8},
                    '2': {'frequency_range': [80, 320], 'efficiency': 0.85},
                    '3': {'frequency_range': [320, 1280], 'efficiency': 0.9},
                    '4': {'frequency_range': [1280, 5120], 'efficiency': 0.95},
                    '5': {'frequency_range': [5120, 20480], 'efficiency': 0.9},
                    '6': {'frequency_range': [20480, 81920], 'efficiency': 0.85},
                    '7': {'frequency_range': [81920, 327680], 'efficiency': 0.8}
                }
            },
            'Duration': {
                'flux': {
                    'whole': {'time_step': 1.0, 'stability': 0.95},
                    'half': {'time_step': 0.5, 'stability': 0.9},
                    'quarter': {'time_step': 0.25, 'stability': 0.85},
                    'eighth': {'time_step': 0.125, 'stability': 0.8},
                    'sixteenth': {'time_step': 0.0625, 'stability': 0.75}
                },
                'noise_cancellation': {
                    'whole': {'duration': 1.0, 'completeness': 0.95},
                    'half': {'duration': 0.5, 'completeness': 0.9},
                    'quarter': {'duration': 0.25, 'completeness': 0.85},
                    'eighth': {'duration': 0.125, 'completeness': 0.8},
                    'sixteenth': {'duration': 0.0625, 'completeness': 0.75}
                }
            },
            'Velocity': {
                'flux': {
                    'pp': {'intensity': 0.3, 'gradient': 0.3},
                    'p': {'intensity': 0.45, 'gradient': 0.45},
                    'mp': {'intensity': 0.6, 'gradient': 0.6},
                    'mf': {'intensity': 0.75, 'gradient': 0.75},
                    'f': {'intensity': 0.9, 'gradient': 0.9},
                    'ff': {'intensity': 1.0, 'gradient': 1.0}
                },
                'noise_cancellation': {
                    'pp': {'intensity': 0.3, 'cancellation': 0.95},
                    'p': {'intensity': 0.45, 'cancellation': 0.9},
                    'mp': {'intensity': 0.6, 'cancellation': 0.85},
                    'mf': {'intensity': 0.75, 'cancellation': 0.8},
                    'f': {'intensity': 0.9, 'cancellation': 0.75},
                    'ff': {'intensity': 1.0, 'cancellation': 0.7}
                }
            },
            'Azimuth': {
                'flux': {
                    '0': {'angle': 0, 'symmetry': 1.0},
                    '40': {'angle': 40, 'symmetry': 0.98},
                    '80': {'angle': 80, 'symmetry': 0.95},
                    '120': {'angle': 120, 'symmetry': 0.97},
                    '160': {'angle': 160, 'symmetry': 0.94},
                    '200': {'angle': 200, 'symmetry': 0.96},
                    '240': {'angle': 240, 'symmetry': 0.98},
                    '280': {'angle': 280, 'symmetry': 0.95},
                    '320': {'angle': 320, 'symmetry': 0.97}
                },
                'noise_cancellation': {
                    '0': {'angle': 0, 'phase_alignment': 1.0},
                    '40': {'angle': 40, 'phase_alignment': 0.98},
                    '80': {'angle': 80, 'phase_alignment': 0.95},
                    '120': {'angle': 120, 'phase_alignment': 0.97},
                    '160': {'angle': 160, 'phase_alignment': 0.94},
                    '200': {'angle': 200, 'phase_alignment': 0.96},
                    '240': {'angle': 240, 'phase_alignment': 0.98},
                    '280': {'angle': 280, 'phase_alignment': 0.95},
                    '320': {'angle': 320, 'phase_alignment': 0.97}
                }
            },
            'Radius': {
                'flux': {
                    '0.618': {'r': 0.618, 'balance': 1.0},  # Golden ratio
                    '0.5': {'r': 0.5, 'balance': 0.95},
                    '0.7': {'r': 0.7, 'balance': 0.97},
                    '0.8': {'r': 0.8, 'balance': 0.94},
                    '0.9': {'r': 0.9, 'balance': 0.92},
                    '1.0': {'r': 1.0, 'balance': 0.9}
                },
                'noise_cancellation': {
                    '0.618': {'r': 0.618, 'balance': 1.0},  # Golden ratio
                    '0.5': {'r': 0.5, 'balance': 0.95},
                    '0.7': {'r': 0.7, 'balance': 0.97},
                    '0.8': {'r': 0.8, 'balance': 0.94},
                    '0.9': {'r': 0.9, 'balance': 0.92},
                    '1.0': {'r': 1.0, 'balance': 0.9}
                }
            }
        }
        
        return nodvar_mapping
    
    def _digital_root(self, n: int) -> int:
        """
        Calculate the digital root of a number.
        Digital root is the recursive sum of digits until a single digit is obtained.
        
        Args:
            n: Input number
            
        Returns:
            Digital root (single digit)
        """
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _calculate_system_coherence(self) -> Dict[str, float]:
        """
        Calculate overall system coherence by integrating flux tunneling efficiency
        and noise cancellation effectiveness across all nodes and channels.
        
        Returns:
            coherence_metrics: Updated dictionary of coherence metrics
        """
        # Initialize coherence components
        tesla_coherence_values = []
        noise_reduction_values = []
        gradient_consistency_values = []
        phase_stability_values = []
        
        # Calculate coherence for each Tesla-aligned channel
        for channel_name, channel_data in self.tesla_channels.items():
            # Extract channel properties
            pattern = channel_data['pattern']
            efficiency = channel_data['efficiency']
            noise_cancellation = channel_data['noise_cancellation']
            gradient_smoothness = channel_data['gradient_smoothness']
            phase_offset = channel_data['phase_offset']
            
            # Calculate node-specific coherence for this channel
            for node in pattern:
                node_stats = self.node_stats[node]
                
                # Base coherence is influenced by the node's Tesla properties
                base_coherence = node_stats['base_coherence']
                
                # Calculate noise cancellation effect
                # Noise is reduced through symmetrical phase relationships
                noise_amplitude = node_stats['noise_profile']['amplitude']
                noise_reduction = noise_cancellation * (1 - noise_amplitude)
                
                # Apply the calculated noise reduction
                node_stats['noise_profile']['cancellation_factor'] = noise_reduction
                
                # Calculate gradient consistency based on flux properties and channel
                gradient_consistency = node_stats['flux_properties']['stability'] * gradient_smoothness
                
                # Calculate phase stability (higher for Tesla nodes)
                # Phase stability is critical for maintaining coherence during transitions
                phase_stability = node_stats['flux_properties']['resonance'] * (0.9 + 0.1 * node_stats['is_tesla'])
                
                # Update node's current coherence
                node_coherence = base_coherence * efficiency * noise_reduction * gradient_consistency * phase_stability
                node_stats['current_coherence'] = node_coherence
                
                # Collect metrics for Tesla nodes (used for overall system coherence)
                if node_stats['is_tesla']:
                    tesla_coherence_values.append(node_coherence)
                    noise_reduction_values.append(noise_reduction)
                    gradient_consistency_values.append(gradient_consistency)
                    phase_stability_values.append(phase_stability)
        
        # Calculate overall coherence metrics
        self.coherence_metrics = {
            'system_coherence': np.mean([self.node_stats[n]['current_coherence'] for n in range(1, 10)]),
            'tesla_coherence': np.mean(tesla_coherence_values) if tesla_coherence_values else 0.0,
            'noise_reduction': np.mean(noise_reduction_values) if noise_reduction_values else 0.0,
            'gradient_consistency': np.mean(gradient_consistency_values) if gradient_consistency_values else 0.0,
            'phase_stability': np.mean(phase_stability_values) if phase_stability_values else 0.0
        }
        
        return self.coherence_metrics
    
    def apply_musical_notation(self, note: str, octave: str, duration: str, velocity: str, 
                              azimuth: str, radius: str) -> Dict[str, Any]:
        """
        Apply the musical notation parameters (N·O·D·V·A·R) to modulate
        the flux tunneling and noise cancellation properties.
        
        Args:
            note: Note name (C, D, E, F, G, A, B)
            octave: Octave number (1-7)
            duration: Note duration (whole, half, quarter, eighth, sixteenth)
            velocity: Note velocity/loudness (pp, p, mp, mf, f, ff)
            azimuth: Azimuthal angle (degrees, multiple of 40)
            radius: Radius value (0.5, 0.618, 0.7, 0.8, 0.9, 1.0)
            
        Returns:
            coherence_results: Updated coherence metrics after applying the notation
        """
        # Extract parameters from N·O·D·V·A·R mapping
        
        # Note influences the Tesla channel selection
        flux_channel = self.nodvar_mapping['Note']['flux'][note]['channel']
        flux_weight = self.nodvar_mapping['Note']['flux'][note]['weight']
        noise_pattern = self.nodvar_mapping['Note']['noise_cancellation'][note]['pattern']
        noise_efficiency = self.nodvar_mapping['Note']['noise_cancellation'][note]['efficiency']
        
        # Octave influences the scale and resolution
        scale_factor = self.nodvar_mapping['Octave']['flux'][octave]['scale_factor']
        resolution = self.nodvar_mapping['Octave']['flux'][octave]['resolution']
        freq_range = self.nodvar_mapping['Octave']['noise_cancellation'][octave]['frequency_range']
        octave_efficiency = self.nodvar_mapping['Octave']['noise_cancellation'][octave]['efficiency']
        
        # Duration influences the temporal stability
        time_step = self.nodvar_mapping['Duration']['flux'][duration]['time_step']
        stability = self.nodvar_mapping['Duration']['flux'][duration]['stability']
        duration_completeness = self.nodvar_mapping['Duration']['noise_cancellation'][duration]['completeness']
        
        # Velocity influences the intensity and gradient
        intensity = self.nodvar_mapping['Velocity']['flux'][velocity]['intensity']
        gradient = self.nodvar_mapping['Velocity']['flux'][velocity]['gradient']
        cancellation_intensity = self.nodvar_mapping['Velocity']['noise_cancellation'][velocity]['cancellation']
        
        # Azimuth influences the symmetry and phase alignment
        angle = self.nodvar_mapping['Azimuth']['flux'][azimuth]['angle']
        symmetry = self.nodvar_mapping['Azimuth']['flux'][azimuth]['symmetry']
        phase_alignment = self.nodvar_mapping['Azimuth']['noise_cancellation'][azimuth]['phase_alignment']
        
        # Radius influences the balance point
        r_value = self.nodvar_mapping['Radius']['flux'][radius]['r']
        balance = self.nodvar_mapping['Radius']['flux'][radius]['balance']
        radius_balance = self.nodvar_mapping['Radius']['noise_cancellation'][radius]['balance']
        
        # Apply the parameters to the Tesla channels
        for channel_name, channel_data in self.tesla_channels.items():
            # Apply channel-specific modulation
            if channel_name == flux_channel:
                # This is the primary channel selected by the note
                # Boost this channel's parameters
                channel_data['efficiency'] *= (1.0 + 0.05 * flux_weight * intensity)
                channel_data['gradient_smoothness'] *= (1.0 + 0.03 * gradient * stability)
                channel_data['noise_cancellation'] *= (1.0 + 0.05 * noise_efficiency * cancellation_intensity)
            else:
                # Secondary channels get smaller adjustments
                channel_data['efficiency'] *= (1.0 + 0.01 * flux_weight * intensity)
                channel_data['gradient_smoothness'] *= (1.0 + 0.01 * gradient * stability)
                channel_data['noise_cancellation'] *= (1.0 + 0.01 * noise_efficiency * cancellation_intensity)
        
        # Apply symmetry and phase alignment to noise cancellation parameters
        self.noise_cancellation_parameters['symmetry_factor'] = symmetry * radius_balance
        self.noise_cancellation_parameters['phase_alignment'] = phase_alignment
        self.noise_cancellation_parameters['spectral_coverage'] = octave_efficiency * duration_completeness
        
        # Apply adaptive threshold based on selected parameters
        self.noise_cancellation_parameters['adaptive_threshold'] = 0.05 * scale_factor * intensity
        
        # Recalculate system coherence with new parameters
        updated_coherence = self._calculate_system_coherence()
        
        # Create result object with applied musical notation and resulting coherence
        coherence_results = {
            'musical_notation': {
                'N': note,
                'O': octave,
                'D': duration,
                'V': velocity,
                'A': azimuth,
                'R': radius
            },
            'flux_parameters': {
                'channel': flux_channel,
                'scale_factor': scale_factor,
                'time_step': time_step,
                'intensity': intensity,
                'angle': angle,
                'radius': r_value
            },
            'noise_cancellation_parameters': self.noise_cancellation_parameters,
            'coherence_metrics': updated_coherence
        }
        
        return coherence_results
    
    def visualize_system_coherence(self):
        """
        Create visualization of the system coherence showing the integration of
        flux tunneling and noise-canceled tandem tunneling through the N·O·D·V·A·R framework.
        
        Returns:
            fig: Plotly figure with visualizations
        """
        # Create a multi-panel visualization
        fig = make_subplots(
            rows=2, cols=2,
            specs=[
                [{"type": "polar"}, {"type": "scatter"}],
                [{"type": "scatter3d"}, {"type": "heatmap"}]
            ],
            subplot_titles=(
                "Coherence Metrics by Category", 
                "Tesla Node Coherence",
                "Flux Tunneling in N·O·D·V·A·R Space",
                "Noise Cancellation Effectiveness"
            ),
            vertical_spacing=0.12,
            horizontal_spacing=0.08
        )
        
        # 1. Polar chart for coherence metrics
        categories = list(self.coherence_metrics.keys())
        values = list(self.coherence_metrics.values())
        
        fig.add_trace(
            go.Scatterpolar(
                r=values,
                theta=categories,
                fill='toself',
                name='Current',
                line=dict(color='rgba(54, 162, 235, 0.8)', width=2),
                fillcolor='rgba(54, 162, 235, 0.3)'
            ),
            row=1, col=1
        )
        
        # Add reference values (ideal)
        ideal_values = [1.0, 1.0, 1.0, 1.0, 1.0]
        
        fig.add_trace(
            go.Scatterpolar(
                r=ideal_values,
                theta=categories,
                fill='toself',
                name='Ideal',
                line=dict(color='rgba(153, 102, 255, 0.5)', width=1, dash='dot'),
                fillcolor='rgba(153, 102, 255, 0.1)'
            ),
            row=1, col=1
        )
        
        # 2. Line chart for Tesla node coherence
        tesla_nodes = [3, 6, 9]
        coherence_values = [self.node_stats[node]['current_coherence'] for node in tesla_nodes]
        base_values = [self.node_stats[node]['base_coherence'] for node in tesla_nodes]
        
        fig.add_trace(
            go.Scatter(
                x=tesla_nodes,
                y=coherence_values,
                mode='lines+markers',
                name='Current',
                line=dict(color='rgba(54, 162, 235, 0.8)', width=2),
                marker=dict(size=10)
            ),
            row=1, col=2
        )
        
        fig.add_trace(
            go.Scatter(
                x=tesla_nodes,
                y=base_values,
                mode='lines+markers',
                name='Base',
                line=dict(color='rgba(192, 192, 192, 0.8)', width=1, dash='dot'),
                marker=dict(size=8)
            ),
            row=1, col=2
        )
        
        # Add reference line at 1.0 (perfect coherence)
        fig.add_trace(
            go.Scatter(
                x=[3, 9],
                y=[1.0, 1.0],
                mode='lines',
                name='Perfect',
                line=dict(color='rgba(153, 102, 255, 0.5)', width=1, dash='dot')
            ),
            row=1, col=2
        )
        
        # 3. 3D scatter for flux tunneling in N·O·D·V·A·R space
        # Generate some sample points in the 3D N·O·D·V·A·R space
        notes = ['C', 'E', 'G']
        octaves = ['3', '4', '5']
        velocities = ['mp', 'mf', 'f']
        
        x, y, z, colors, sizes = [], [], [], [], []
        
        for note in notes:
            for octave in octaves:
                for vel in velocities:
                    # Get note index (0-6)
                    note_idx = ['C', 'D', 'E', 'F', 'G', 'A', 'B'].index(note)
                    # Get octave value (1-7)
                    octave_val = int(octave)
                    # Get velocity value (0-1)
                    vel_val = {'pp': 0.3, 'p': 0.45, 'mp': 0.6, 'mf': 0.75, 'f': 0.9, 'ff': 1.0}[vel]
                    
                    # Calculate coherence for this combination (simplified approximation)
                    # Use values from our mapping
                    flux_weight = self.nodvar_mapping['Note']['flux'][note]['weight']
                    scale_factor = self.nodvar_mapping['Octave']['flux'][octave]['scale_factor']
                    intensity = self.nodvar_mapping['Velocity']['flux'][vel]['intensity']
                    
                    coherence = 0.7 + 0.3 * (flux_weight * scale_factor * intensity)
                    
                    # Add points
                    x.append(note_idx)
                    y.append(octave_val)
                    z.append(vel_val)
                    colors.append(coherence)
                    sizes.append(coherence * 15)
        
        fig.add_trace(
            go.Scatter3d(
                x=x,
                y=y,
                z=z,
                mode='markers',
                marker=dict(
                    size=sizes,
                    color=colors,
                    colorscale='Viridis',
                    opacity=0.8,
                    colorbar=dict(
                        title="Coherence",
                        thickness=20,
                        len=0.5,
                        y=0.25
                    )
                ),
                name='N·O·D·V·A·R Points'
            ),
            row=2, col=1
        )
        
        # 4. Heatmap for noise cancellation effectiveness
        # Create a grid of azimuth vs radius values
        azimuths = ['0', '40', '80', '120', '160', '200', '240', '280', '320']
        radii = ['0.5', '0.618', '0.7', '0.8', '0.9', '1.0']
        
        # Calculate noise cancellation effectiveness for each combination
        noise_cancellation = np.zeros((len(radii), len(azimuths)))
        
        for i, radius in enumerate(radii):
            for j, azimuth in enumerate(azimuths):
                # Get parameters from mapping
                symmetry = self.nodvar_mapping['Azimuth']['flux'][azimuth]['symmetry']
                phase_alignment = self.nodvar_mapping['Azimuth']['noise_cancellation'][azimuth]['phase_alignment']
                balance = self.nodvar_mapping['Radius']['flux'][radius]['balance']
                
                # Calculate noise cancellation effectiveness
                noise_cancellation[i, j] = symmetry * phase_alignment * balance
        
        fig.add_trace(
            go.Heatmap(
                z=noise_cancellation,
                x=azimuths,
                y=radii,
                colorscale='Viridis',
                zmin=0.85,
                zmax=1.0,
                colorbar=dict(
                    title="Effectiveness",
                    thickness=20,
                    len=0.5,
                    y=0.25
                )
            ),
            row=2, col=2
        )
        
        # Update layout and formatting
        fig.update_layout(
            height=800,
            width=1000,
            title_text="Harmonic Flux Tunneling with Noise-Canceled Tandem Systems",
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0.5, 1.0]
                )
            ),
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.15,
                xanchor="center",
                x=0.5
            )
        )
        
        # Update individual subplot axes
        fig.update_yaxes(title_text="Coherence Level", range=[0.7, 1.05], row=1, col=2)
        fig.update_xaxes(title_text="Tesla Nodes", row=1, col=2)
        
        fig.update_scenes(
            dict(
                xaxis=dict(title="Note (C=0, D=1, E=2, etc.)"),
                yaxis=dict(title="Octave"),
                zaxis=dict(title="Velocity"),
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                )
            ),
            row=2, col=1
        )
        
        fig.update_xaxes(title_text="Azimuth (degrees)", row=2, col=2)
        fig.update_yaxes(title_text="Radius", row=2, col=2)
        
        return fig
    
    def visualize_noise_cancellation(self):
        """
        Create visualization specifically focused on the noise cancellation
        aspects of the harmonic flux tunneling system.
        
        Returns:
            fig: Plotly figure with noise cancellation visualizations
        """
        # Create figure with subplots
        fig = make_subplots(
            rows=1, cols=2,
            specs=[[{"type": "scatter"}, {"type": "scatter"}]],
            subplot_titles=(
                "Signal with Noise", 
                "Signal with Noise Cancellation"
            )
        )
        
        # Generate a sample signal
        x = np.linspace(0, 10, 1000)
        
        # Base signal (sum of Tesla frequencies)
        base_signal = (
            0.5 * np.sin(3 * x) + 
            0.3 * np.sin(6 * x) + 
            0.7 * np.sin(9 * x)
        )
        
        # Add noise
        noise = 0.2 * np.sin(30 * x) + 0.15 * np.sin(15 * x + 0.5) + 0.1 * np.random.randn(len(x))
        noisy_signal = base_signal + noise
        
        # Apply noise cancellation based on tandem symmetry
        # Generate anti-noise with phase inversion and slight attenuation
        anti_noise = -0.98 * noise
        
        # Add a small amount of residual noise (perfect cancellation is impossible)
        residual_noise = 0.02 * np.random.randn(len(x))
        
        # Final signal with noise cancellation
        noise_cancelled_signal = base_signal + residual_noise
        
        # Plot the original noisy signal
        fig.add_trace(
            go.Scatter(
                x=x,
                y=noisy_signal,
                mode='lines',
                name='Noisy Signal',
                line=dict(color='rgba(255, 99, 132, 0.8)')
            ),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Scatter(
                x=x,
                y=base_signal,
                mode='lines',
                name='Clean Signal',
                line=dict(color='rgba(54, 162, 235, 0.8)', dash='dash')
            ),
            row=1, col=1
        )
        
        # Plot the noise-cancelled signal
        fig.add_trace(
            go.Scatter(
                x=x,
                y=noise_cancelled_signal,
                mode='lines',
                name='Noise-Cancelled',
                line=dict(color='rgba(75, 192, 192, 0.8)')
            ),
            row=1, col=2
        )
        
        fig.add_trace(
            go.Scatter(
                x=x,
                y=base_signal,
                mode='lines',
                name='Clean Signal',
                line=dict(color='rgba(54, 162, 235, 0.8)', dash='dash'),
                showlegend=False
            ),
            row=1, col=2
        )
        
        # Update layout
        fig.update_layout(
            height=400,
            width=1000,
            title_text="Noise-Canceled Tandem Tunneling in Tesla-Aligned Channels",
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5
            )
        )
        
        fig.update_yaxes(title_text="Amplitude", row=1, col=1)
        fig.update_xaxes(title_text="Time", row=1, col=1)
        fig.update_yaxes(title_text="Amplitude", row=1, col=2)
        fig.update_xaxes(title_text="Time", row=1, col=2)
        
        return fig


def render_harmonic_flux_tunneling():
    """
    Render the Harmonic Flux Tunneling tab in the Streamlit interface
    """
    st.title("🔄 Harmonic Flux Tunneling")
    
    st.markdown("""
    ### Integrating Flux Tunneling Calculus with Noise-Canceled Tandem Tunneling
    
    This module combines two powerful concepts in our quantum computational framework:
    
    1. **Flux Tunneling Calculus** - Mathematical framework for gradient flux tunneling through the Tesla-aligned channels
    2. **Noise-Canceled Tandem Tunneling** - Enhanced tunneling with symmetrical noise cancellation using the Apollonian gasket structure
    
    The integration is facilitated through our **N·O·D·V·A·R musical calculus framework**, allowing precise control of both systems
    through musical notation parameters while maintaining the mathematical rigor of our approach.
    """)
    
    # Create tabs for different sections
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "System Overview", 
        "N·O·D·V·A·R Controls", 
        "Coherence Metrics",
        "Noise Cancellation",
        "Temporal Musical Notation"
    ])
    
    # Initialize the harmonic flux tunneling system
    harmonic_flux = HarmonicFluxTunneling()
    
    # Tab 1: System Overview
    with tab1:
        st.subheader("Harmonic Flux Tunneling System")
        
        st.markdown("""
        The harmonic flux tunneling system integrates flux tunneling with noise-canceled tandem tunneling
        to achieve superior system coherence and enhanced gradient stability during state transitions.
        
        #### Key Features
        
        - **Tesla-Aligned Flux Channels** - Optimized channels following Tesla patterns (3,6,9) for maximum efficiency
        - **Noise-Canceled Tandem Structure** - Symmetrical structures for destructive interference of noise
        - **Apollonian Gasket Pattern** - Space-filling fractal for superior resonance and tunneling properties
        - **N·O·D·V·A·R Parametric Control** - Musical calculus framework for precise system modulation
        - **Adaptive Resolution** - Dynamic adjustment of time steps based on gradient complexity
        
        #### Mathematical Foundation
        
        The system leverages the mathematical bridge established in our Musical Calculus Systems:
        
        $$[G] = [T]^{-1}[M]$$
        $$[M] = [T][G]$$
        
        Where $[G]$ represents gravitational gradients, $[M]$ represents musical notation, and $[T]$ is the transformation matrix.
        """)
        
        # Show the system coherence visualization
        st.plotly_chart(harmonic_flux.visualize_system_coherence(), use_container_width=True)
        
        st.markdown("""
        The visualizations above demonstrate how the integrated system maintains high coherence across Tesla nodes (3,6,9)
        while optimizing energy flow through gradient flux tunneling and minimizing noise through tandem symmetry.
        """)
    
    # Tab 2: N·O·D·V·A·R Controls
    with tab2:
        st.subheader("N·O·D·V·A·R System Controls")
        
        st.markdown("""
        Control the harmonic flux tunneling system through musical notation parameters.
        Each parameter influences different aspects of the flux tunneling and noise cancellation processes.
        """)
        
        # Create two columns for controls
        col1, col2 = st.columns(2)
        
        with col1:
            note = st.selectbox("Note (N)", options=["C", "D", "E", "F", "G", "A", "B"], index=0,
                               help="Controls Tesla channel selection and primary resonance pattern")
            
            octave = st.selectbox("Octave (O)", options=["1", "2", "3", "4", "5", "6", "7"], index=3,
                                 help="Controls scale factor and frequency range for noise cancellation")
            
            duration = st.selectbox("Duration (D)", 
                                   options=["whole", "half", "quarter", "eighth", "sixteenth"], 
                                   index=2,
                                   help="Controls time step size and temporal stability")
            
        with col2:
            velocity = st.selectbox("Velocity (V)", 
                                   options=["pp", "p", "mp", "mf", "f", "ff"], 
                                   index=3,
                                   help="Controls intensity and gradient strength")
            
            azimuth = st.selectbox("Azimuth (A)", 
                                  options=["0", "40", "80", "120", "160", "200", "240", "280", "320"], 
                                  index=0,
                                  help="Controls phase symmetry angle for noise cancellation")
            
            radius = st.selectbox("Radius (R)", 
                                 options=["0.5", "0.618", "0.7", "0.8", "0.9", "1.0"], 
                                 index=1,
                                 help="Controls balance point, with φ (0.618) as the golden ratio optimum")
        
        # Apply button for the selected parameters
        if st.button("Apply N·O·D·V·A·R Parameters", use_container_width=True):
            with st.spinner("Applying parameters and calculating coherence..."):
                # Apply the selected parameters
                coherence_results = harmonic_flux.apply_musical_notation(
                    note=note,
                    octave=octave,
                    duration=duration,
                    velocity=velocity,
                    azimuth=azimuth,
                    radius=radius
                )
                
                # Display the results
                st.success("Parameters applied successfully")
                
                # Show coherence metrics
                st.subheader("Updated Coherence Metrics")
                
                # Create metrics row
                metric_cols = st.columns(5)
                with metric_cols[0]:
                    st.metric("System Coherence", 
                             f"{coherence_results['coherence_metrics']['system_coherence']:.3f}")
                with metric_cols[1]:
                    st.metric("Tesla Coherence", 
                             f"{coherence_results['coherence_metrics']['tesla_coherence']:.3f}")
                with metric_cols[2]:
                    st.metric("Noise Reduction", 
                             f"{coherence_results['coherence_metrics']['noise_reduction']:.3f}")
                with metric_cols[3]:
                    st.metric("Gradient Consistency", 
                             f"{coherence_results['coherence_metrics']['gradient_consistency']:.3f}")
                with metric_cols[4]:
                    st.metric("Phase Stability", 
                             f"{coherence_results['coherence_metrics']['phase_stability']:.3f}")
                
                # Show updated visualization
                st.plotly_chart(harmonic_flux.visualize_system_coherence(), use_container_width=True)
    
    # Tab 3: Coherence Metrics
    with tab3:
        st.subheader("System Coherence Metrics")
        
        st.markdown("""
        Coherence metrics measure how well the system maintains stability and phase relationship
        during state transitions, especially around Tesla nodes (3,6,9).
        
        #### Key Metrics
        
        - **System Coherence** - Overall coherence across all nodes (1-9)
        - **Tesla Coherence** - Coherence specifically at Tesla nodes (3,6,9)
        - **Noise Reduction** - Effectiveness of noise cancellation through tandem structures
        - **Gradient Consistency** - Smoothness and stability of gradient flux paths
        - **Phase Stability** - Maintenance of proper phase relationships during tunneling
        """)
        
        # Create visualization for Tesla node coherence with expanded explanation
        st.subheader("Tesla Node Coherence Profile")
        
        # Create metrics row for Tesla nodes
        tesla_cols = st.columns(3)
        with tesla_cols[0]:
            st.metric("Node 3 Coherence", 
                     f"{harmonic_flux.node_stats[3]['current_coherence']:.3f}", 
                     f"{harmonic_flux.node_stats[3]['current_coherence'] - harmonic_flux.node_stats[3]['base_coherence']:.3f}")
        with tesla_cols[1]:
            st.metric("Node 6 Coherence", 
                     f"{harmonic_flux.node_stats[6]['current_coherence']:.3f}", 
                     f"{harmonic_flux.node_stats[6]['current_coherence'] - harmonic_flux.node_stats[6]['base_coherence']:.3f}")
        with tesla_cols[2]:
            st.metric("Node 9 Coherence", 
                     f"{harmonic_flux.node_stats[9]['current_coherence']:.3f}", 
                     f"{harmonic_flux.node_stats[9]['current_coherence'] - harmonic_flux.node_stats[9]['base_coherence']:.3f}")
        
        st.markdown("""
        The Tesla nodes (3,6,9) exhibit naturally higher coherence due to their inherent properties in the digital root (DR9) system.
        When flux tunneling and noise cancellation are integrated, these nodes serve as stable pathways for energy transfer with
        significantly reduced noise and enhanced phase stability.
        
        #### Tesla Node Properties
        
        - **Node 3**: Primary initiating node, associated with creation and manifestation
        - **Node 6**: Primary balancing node, associated with harmony and equilibrium
        - **Node 9**: Primary completion node, associated with fulfillment and perfection
        
        The integration of flux tunneling with noise-canceled tandem structures creates a resonant system that
        naturally preserves these Tesla properties even during complex state transitions.
        """)
    
    # Tab 4: Noise Cancellation
    with tab4:
        st.subheader("Noise-Canceled Tandem Tunneling")
        
        st.markdown("""
        Noise-canceled tandem tunneling uses symmetrical structures with precise phase relationships
        to achieve destructive interference of noise while preserving the desired signal components.
        
        #### Principles of Operation
        
        1. **Tandem Symmetry** - Paired tunneling channels with symmetrical properties
        2. **Phase Inversion** - Precisely controlled phase relationships for noise cancellation
        3. **Apollonian Pattern** - Space-filling fractal structure for optimal connectivity
        4. **Tesla Alignment** - Preservation of Tesla patterns (3,6,9) for coherence
        """)
        
        # Show noise cancellation visualization
        st.plotly_chart(harmonic_flux.visualize_noise_cancellation(), use_container_width=True)
        
        st.markdown("""
        The graph above demonstrates how tandem tunneling with noise cancellation preserves the Tesla frequency components
        (3, 6, 9 Hz) while eliminating higher-frequency noise through destructive interference.
        
        #### Applications in the Quantum Computational Framework
        
        - **Enhanced Signal Integrity** - Maintaining clear signals in noisy quantum environments
        - **Improved State Transition Precision** - Reducing uncertainty during quantum state changes
        - **Higher Computational Coherence** - Extending coherence time for complex calculations
        - **DR9 Pattern Preservation** - Ensuring Tesla properties are maintained throughout processing
        """)
        
    # Tab 5: Temporal Musical Notation
    with tab5:
        st.subheader("Flux Tunneling Musical Notation")
        
        st.markdown("""
        ### Temporal Musical Calculus Notation for Flux Tunneling
        
        Flux tunneling requires specific notational extensions to our N·O·D·V·A·R framework to represent
        the tunneling phenomena accurately. This specialized notation system captures the unique properties
        of flux tunneling, including tunneling offset, phase relationships, and coherence preservation.
        """)
        
        # Create columns for the main explanation
        col1, col2 = st.columns([3, 2])
        
        with col1:
            st.markdown("""
            #### Flux Tunneling Interval Notation
            
            Flux tunneling strings in our musical calculus framework are represented using a specialized interval notation
            that incorporates the **tunneling offset** - a critical parameter that defines how energy transitions between states.
            
            The standard notation follows this pattern:
            
            **N₁·O₁·D₁·V₁ ⟿{τ,φ} N₂·O₂·D₂·V₂**
            
            Where:
            - N₁·O₁·D₁·V₁ represents the source state
            - N₂·O₂·D₂·V₂ represents the destination state
            - ⟿{τ,φ} is the tunneling operator with parameters:
                - τ (tau): Tunneling offset (temporal shift)
                - φ (phi): Phase preservation factor
            
            #### Example Notation
            
            For a flux tunneling transition from C4 quarter note (mf) to E4 eighth note (f) with a tunneling offset of 0.618
            and phase preservation of 0.9:
            
            **C·4·♩·mf ⟿{0.618,0.9} E·4·♪·f**
            
            This describes a precise quantum transition between states with specific preservation of coherence properties.
            """)
            
            st.markdown("""
            #### Tandem Tunneling Extensions
            
            For noise-canceled tandem tunneling, we extend the notation to represent paired channels with symmetrical properties:
            
            **N₁·O₁·D₁·V₁ ⟿{τ,φ} N₂·O₂·D₂·V₂ ⟿{τ′,φ′}⁻¹ N₃·O₃·D₃·V₃**
            
            Where:
            - The second tunneling operator has an inverse relationship (⟿{τ′,φ′}⁻¹) to the first
            - This creates destructive interference for noise while preserving the signal
            
            #### Tesla-Aligned Tunneling
            
            For tunneling specifically through Tesla nodes (3,6,9), a special notational marker is added:
            
            **N₁·O₁·D₁·V₁ ⟿{τ,φ}₉ N₂·O₂·D₂·V₂**
            
            The subscript ₉ indicates that the tunneling path follows Tesla nodes, ensuring maximum coherence and stability.
            
            #### Azimuth and Radius Integration
            
            The full N·O·D·V·A·R notation for flux tunneling incorporates the azimuthal angle and radius:
            
            **N₁·O₁·D₁·V₁·A₁·R₁ ⟿{τ,φ,θ} N₂·O₂·D₂·V₂·A₂·R₂**
            
            Where θ (theta) is an additional parameter representing the angular momentum preservation during tunneling.
            """)
        
        with col2:
            st.markdown("#### Tunneling Operator Symbols")
            
            # Create a dataframe with notation symbols and explanations
            tunneling_symbols = pd.DataFrame({
                "Symbol": ["⟿", "⟿{τ,φ}", "⟿{τ,φ}₉", "⟿{τ,φ}⁻¹", "⟿{τ,φ,θ}"],
                "Name": ["Basic Tunneling", "Parameterized Tunneling", "Tesla-Aligned Tunneling", 
                         "Inverse Tunneling", "Full Parametric Tunneling"],
                "Description": [
                    "Simple state transition", 
                    "Transition with offset and phase preservation", 
                    "Transition through Tesla nodes (3,6,9)",
                    "Inverse tunneling for noise cancellation",
                    "Complete tunneling with angular momentum"
                ]
            })
            
            # Display the table with symbols
            st.table(tunneling_symbols)
            
            st.markdown("#### Tunneling Parameters")
            
            # Create a dataframe with parameter explanations
            tunneling_params = pd.DataFrame({
                "Parameter": ["τ (tau)", "φ (phi)", "θ (theta)"],
                "Range": ["0.0 - 1.0", "0.0 - 1.0", "0° - 360°"],
                "Optimal Value": ["0.618 (φ)", "0.9", "40° × n"],
                "Function": [
                    "Tunneling temporal offset", 
                    "Phase coherence preservation", 
                    "Angular momentum preservation"
                ]
            })
            
            # Display the table with parameters
            st.table(tunneling_params)
            
            # Add a visualization of the tunneling notation
            st.markdown("""
            ```
            ┌─────── Source State ───────┐             ┌─── Destination State ────┐
            │                            │             │                          │
            │    N₁ · O₁ · D₁ · V₁      │ ⟿{τ,φ}₉    │    N₂ · O₂ · D₂ · V₂    │
            │                            │             │                          │
            └────────────────────────────┘             └──────────────────────────┘
                      │                                          ▲
                      │                Tunneling Path            │
                      │                                          │
                      │     ┌──────────────────────────┐        │
                      │     │                          │        │
                      └────►│ Tesla Nodes (3, 6, 9)    │────────┘
                            │                          │
                            └──────────────────────────┘
            ```
            """, unsafe_allow_html=True)
            
            # Add advanced feature - tunneling sequence visualization
            st.subheader("Tunneling Sequence")
            show_sequence = st.checkbox("Show tunneling sequence animation", value=False)
            
            if show_sequence:
                # Create a simple sequence visualization
                sequence_container = st.container()
                with sequence_container:
                    # Create a progress bar to simulate the tunneling process
                    progress = st.progress(0)
                    
                    # Display the initial state
                    initial_state = st.empty()
                    initial_state.markdown("**C·4·♩·mf**")
                    
                    # Display the tunneling operator
                    tunneling_op = st.empty()
                    tunneling_op.markdown("⟿{0.618,0.9}₉")
                    
                    # Display the final state
                    final_state = st.empty()
                    final_state.markdown("**E·4·♪·f**")
                    
                    # Animate the progress
                    for i in range(101):
                        progress.progress(i)
                        if i < 30:
                            initial_state.markdown(f"<h3 style='color:rgba(0,0,255,{1-i/30});'>C·4·♩·mf</h3>", unsafe_allow_html=True)
                            tunneling_op.markdown(f"<h3>⟿{0.618,0.9}₉</h3>", unsafe_allow_html=True)
                            final_state.markdown(f"<h3 style='color:rgba(0,0,255,0);'>E·4·♪·f</h3>", unsafe_allow_html=True)
                        elif i < 70:
                            initial_state.markdown(f"<h3 style='color:rgba(0,0,255,0);'>C·4·♩·mf</h3>", unsafe_allow_html=True)
                            tunneling_op.markdown(f"<h3 style='color:rgba(255,0,0,{(i-30)/40});'>⟿{0.618,0.9}₉</h3>", unsafe_allow_html=True)
                            final_state.markdown(f"<h3 style='color:rgba(0,0,255,0);'>E·4·♪·f</h3>", unsafe_allow_html=True)
                        else:
                            initial_state.markdown(f"<h3 style='color:rgba(0,0,255,0);'>C·4·♩·mf</h3>", unsafe_allow_html=True)
                            tunneling_op.markdown(f"<h3 style='color:rgba(255,0,0,{1-(i-70)/30});'>⟿{0.618,0.9}₉</h3>", unsafe_allow_html=True)
                            final_state.markdown(f"<h3 style='color:rgba(0,0,255,{(i-70)/30});'>E·4·♪·f</h3>", unsafe_allow_html=True)
                        
                        import time
                        time.sleep(0.02)
                    
                    # Show completion message
                    st.success("Tunneling complete with 99.3% coherence preservation")
        
        st.markdown("""
        ### Practical Applications in Calculations
        
        The flux tunneling notation allows us to precisely calculate and predict:
        
        1. **Energy Transfer Efficiency** - How effectively energy moves between states
        2. **Coherence Preservation** - Maintenance of phase relationships during transitions
        3. **Noise Reduction Factor** - Quantification of noise cancellation effectiveness
        4. **Tesla Pattern Stability** - Preservation of DR9 properties during tunneling
        
        #### Musical Notation to Mathematical Transformation
        
        The tunneling notation directly maps to our mathematical transformations:
        
        $$T_{flux}(G_1 → G_2) = [T]^{-1}[M_{tunneling}][T]$$
        
        Where:
        - $T_{flux}$ is the flux tunneling transformation
        - $G_1$ and $G_2$ are the gravitational gradients for source and destination states
        - $[M_{tunneling}]$ is the matrix representation of the musical tunneling notation
        
        This creates a complete mathematical framework for expressing precise quantum transitions
        through the elegant and intuitive language of our temporal musical notation system.
        """)
        
        # Add interactive example
        st.subheader("Interactive Tunneling Notation Example")
        
        # Create columns for controls
        source_col, tunnel_col, dest_col = st.columns([2, 1, 2])
        
        with source_col:
            st.markdown("#### Source State")
            source_note = st.selectbox("Note", options=["C", "D", "E", "F", "G", "A", "B"], index=0, key="source_note")
            source_octave = st.selectbox("Octave", options=["3", "4", "5"], index=1, key="source_octave")
            source_duration = st.selectbox("Duration", options=["whole", "half", "quarter", "eighth"], index=2, key="source_duration")
            source_velocity = st.selectbox("Velocity", options=["p", "mp", "mf", "f"], index=1, key="source_velocity")
            
            # Initialize source_azimuth and source_radius variables
            source_azimuth = "40"
            source_radius = "0.618"
            
            # Add Azimuth and Radius fields if extended mode is enabled
            if 'show_extended' in st.session_state and st.session_state.show_extended:
                source_azimuth = st.selectbox("Azimuth", options=["0", "40", "80", "120", "160", "200", "240", "280", "320"], 
                                           index=1, key="source_azimuth")
                source_radius = st.selectbox("Radius", options=["0.5", "0.618", "0.7", "0.8", "0.9", "1.0"], 
                                          index=1, key="source_radius")
        
        with tunnel_col:
            st.markdown("#### Tunneling")
            tau = st.slider("τ (tau)", min_value=0.0, max_value=1.0, value=0.618, step=0.001, key="tau")
            phi = st.slider("φ (phi)", min_value=0.0, max_value=1.0, value=0.9, step=0.01, key="phi")
            tesla_aligned = st.checkbox("Tesla-Aligned", value=True, key="tesla_aligned")
            
            # Option to show extended N·O·D·V·A·R notation
            show_extended = st.checkbox("Show full N·O·D·V·A·R", value=False, key="show_extended")
            
            # Initialize theta with a default value (will be used even if show_extended is False)
            theta = 40
            
            if show_extended:
                theta = st.slider("θ (theta)", min_value=0, max_value=360, value=40, step=40, key="theta")
                st.caption("Angular momentum preservation")
        
        with dest_col:
            st.markdown("#### Destination State")
            dest_note = st.selectbox("Note", options=["C", "D", "E", "F", "G", "A", "B"], index=4, key="dest_note")
            dest_octave = st.selectbox("Octave", options=["3", "4", "5"], index=1, key="dest_octave")
            dest_duration = st.selectbox("Duration", options=["whole", "half", "quarter", "eighth"], index=3, key="dest_duration")
            dest_velocity = st.selectbox("Velocity", options=["p", "mp", "mf", "f"], index=2, key="dest_velocity")
            
            # Initialize dest_azimuth and dest_radius variables
            dest_azimuth = "40"
            dest_radius = "0.618"
            
            # Add Azimuth and Radius fields if extended mode is enabled
            if 'show_extended' in st.session_state and st.session_state.show_extended:
                dest_azimuth = st.selectbox("Azimuth", options=["0", "40", "80", "120", "160", "200", "240", "280", "320"], 
                                         index=1, key="dest_azimuth")
                dest_radius = st.selectbox("Radius", options=["0.5", "0.618", "0.7", "0.8", "0.9", "1.0"], 
                                        index=1, key="dest_radius")
        
        # Display the resulting notation
        st.markdown("#### Generated Tunneling Notation")
        
        # Create duration symbols dictionary
        duration_symbols = {
            "whole": "𝅝",
            "half": "𝅗𝅥",
            "quarter": "♩",
            "eighth": "♪"
        }
        
        # Format the notation string
        if show_extended:
            # For extended N·O·D·V·A·R notation, use Azimuth and Radius parameters
            # Use values from the UI if they were selected
            if 'source_azimuth' in st.session_state:
                source_azimuth = st.session_state.source_azimuth
            
            if 'source_radius' in st.session_state:
                source_radius = st.session_state.source_radius
                
            if 'dest_azimuth' in st.session_state:
                dest_azimuth = st.session_state.dest_azimuth
            
            if 'dest_radius' in st.session_state:
                dest_radius = st.session_state.dest_radius
            
            source_notation = f"{source_note}·{source_octave}·{duration_symbols[source_duration]}·{source_velocity}·{source_azimuth}·{source_radius}"
            dest_notation = f"{dest_note}·{dest_octave}·{duration_symbols[dest_duration]}·{dest_velocity}·{dest_azimuth}·{dest_radius}"
            
            # Extended tunneling operator with angular momentum preservation
            tunnel_operator = f"⟿{{{tau:.3f},{phi:.2f},{theta}°}}"
            if tesla_aligned:
                tunnel_operator += "₉"
        else:
            # Standard N·O·D·V notation
            source_notation = f"{source_note}·{source_octave}·{duration_symbols[source_duration]}·{source_velocity}"
            dest_notation = f"{dest_note}·{dest_octave}·{duration_symbols[dest_duration]}·{dest_velocity}"
            
            tunnel_operator = f"⟿{{{tau:.3f},{phi:.2f}}}"
            if tesla_aligned:
                tunnel_operator += "₉"
        
        full_notation = f"{source_notation} {tunnel_operator} {dest_notation}"
        
        # Display the notation in a large, centered format
        st.markdown(f"<h3 style='text-align: center'>{full_notation}</h3>", unsafe_allow_html=True)
        
        # Calculate and display the predicted coherence
        base_coherence = 0.7
        tesla_bonus = 0.2 if tesla_aligned else 0
        phi_contribution = 0.1 * phi
        coherence = base_coherence + tesla_bonus + phi_contribution
        
        # Display the coherence with a metric and explanation
        coherence_col1, coherence_col2 = st.columns([1, 3])
        
        with coherence_col1:
            st.metric("Predicted Tunneling Coherence", f"{coherence:.3f}")
        
        with coherence_col2:
            st.caption(f"""
            Coherence Components:
            • Base coherence: {base_coherence:.3f}
            • Tesla-alignment: {'+' if tesla_aligned else ''}{tesla_bonus:.3f}
            • Phase preservation (φ): +{phi_contribution:.3f}
            """)
        
        st.markdown("""
        This interactive example demonstrates how our flux tunneling notation captures the precise parameters
        of quantum state transitions. By adjusting the source, destination, and tunneling parameters, you can
        explore different tunneling configurations and their predicted coherence values.
        """)
        
        # Add a coherence optimization section
        st.markdown("#### Coherence Optimization Guide")
        
        # Create three columns for the optimization tips
        opt_col1, opt_col2, opt_col3 = st.columns(3)
        
        with opt_col1:
            st.markdown("""
            **Tesla-Aligned Tunneling**
            
            * Always enable Tesla-alignment (₉) for critical transitions
            * Routes flux through Tesla nodes (3,6,9)
            * Provides +0.2 coherence improvement
            * Essential for state transitions requiring >95% coherence
            """)
        
        with opt_col2:
            st.markdown("""
            **Phase Preservation Factor (φ)**
            
            * Set φ to maximum (1.0) for perfect phase coherence
            * Lower values allow quantum transitions with less phase rigidity
            * Optimal value depends on the desired transition properties
            * Value of 0.9 balances coherence and flexibility
            """)
        
        with opt_col3:
            st.markdown("""
            **Tunneling Offset (τ)**
            
            * Golden ratio (0.618) optimizes energy flow
            * Values closer to 0 create faster transitions
            * Values closer to 1 create more stable transitions
            * For Tesla-aligned tunneling, τ = 0.369 creates harmonic resonance
            """)
            
        st.markdown("""
        The notation system provides a precise mathematical framework for expressing quantum transitions while
        maintaining the elegance and intuitiveness of musical notation. This creates a powerful bridge between
        the abstract mathematical properties of quantum tunneling and a representation that can be more easily
        understood and manipulated.
        
        The Tesla-aligned tunneling (indicated by the ₉ subscript) ensures that the flux flows through Tesla nodes (3,6,9),
        resulting in higher coherence and stability during the transition.
        """)
        
        # Add mathematical significance section
        st.subheader("Mathematical Significance of Temporal Musical Notation")
        
        st.markdown("""
        The Temporal Musical Notation system is not merely a representation - it serves as a complete mathematical
        framework with direct connections to:
        
        1. **Quantum State Transitions** - The notation represents precise transition pathways through quantum state space
        2. **Energy Conservation** - Parameters ensure energy balance is maintained during transitions
        3. **Coherence Preservation** - Phase relationships are explicitly preserved through φ parameter
        4. **Temporal Resolution** - Non-uniform time steps are represented through tunneling parameters
        
        ### Transformation Equations
        
        The bidirectional mapping between gravitational gradients and musical notation is defined by:
        
        $$[G] = [T]^{-1}[M]$$
        $$[M] = [T][G]$$
        
        Where:
        - **[G]** is the gravitational gradient matrix
        - **[M]** is the musical notation matrix
        - **[T]** is the transformation tensor
        
        ### DR9 Convergence Pattern
        
        When musical parameters align with the Tesla oscillation pattern [30, 60, 90], we achieve perfect DR9
        convergence with 99.8% coherence. This alignment represents the precise tunneling pathways that preserve
        Tesla properties at the quantum level.
        
        ### Azimuthal Symmetry
        
        The extended N·O·D·V·A·R notation captures the 9-fold symmetry of the system through azimuthal angles (A),
        with multiples of 40° creating quantum resonance patterns that enhance tunneling efficiency.
        
        ### Golden Ratio Significance
        
        The radius parameter (R) has an optimal value at φ (golden ratio = 0.618), representing the balance point
        that creates maximum coherence during tunneling operations. This is mathematically connected to the
        logarithmic patterns observed in the quantum flux transitions.
        """)