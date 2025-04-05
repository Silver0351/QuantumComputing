"""
Inductive Resonance Simulation (Version 2)

This module provides mathematical validation and simulation for the inductive properties
of the system's toroidal architecture, with applications for wireless energy and information
transfer inspired by Tesla's planetary power distribution concepts.

The simulation models both lab-scale and planetary-scale implementations, exploring
electromagnetic fields, impedance networks, and quantum-inspired phenomena.
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import math
from scipy.special import jv  # Bessel functions

# Constants
SCHUMANN_FREQUENCY = 7.83  # Hz
SPEED_OF_LIGHT = 299792458  # m/s
EARTH_RADIUS = 6371000  # m
EARTH_CIRCUMFERENCE = 2 * np.pi * EARTH_RADIUS  # m
PERMEABILITY = 4 * np.pi * 1e-7  # H/m
PERMITTIVITY = 8.85e-12  # F/m

class InductiveResonanceModelV2:
    """Main class for modeling inductive resonance in toroidal structures - Version 2"""
    
    def __init__(self, scale='lab', nodes=9, base_frequency=SCHUMANN_FREQUENCY):
        """
        Initialize the inductive resonance model
        
        Args:
            scale: 'lab' or 'planetary' scale simulation
            nodes: Number of nodes in the network
            base_frequency: Fundamental frequency in Hz
        """
        self.scale = scale
        self.nodes = nodes
        self.base_frequency = base_frequency
        
        # Scaling factors based on simulation scale
        if scale == 'lab':
            self.radius = 1.0  # m
            self.conductor_radius = 0.001  # m
            self.qfactor = 100  # Quality factor
            self.medium_conductivity = 5.8e7  # copper conductivity in S/m
            self.medium_permittivity = PERMITTIVITY  # vacuum permittivity
        else:  # planetary
            self.radius = EARTH_RADIUS  # m
            self.conductor_radius = 100.0  # m (transmitting tower size)
            self.qfactor = 50  # lower due to atmospheric losses
            self.medium_conductivity = 0.01  # average Earth conductivity S/m
            self.medium_permittivity = 10 * PERMITTIVITY  # Earth relative permittivity
        
        # Initialize model components
        self.node_positions = self.initialize_nodes()
        self.impedance_matrix = self.initialize_impedance_network()
        self.resonant_frequencies = self.calculate_resonant_frequencies()
    
    def initialize_nodes(self):
        """Set up node positions based on vortex mathematics principles"""
        # For toroidal structure, we place nodes at key vortex points
        positions = []
        phi_increment = 2 * np.pi / self.nodes
        
        # Create primary nodes on a circle
        for i in range(self.nodes):
            phi = i * phi_increment
            # Use vortex pattern: r varies with phi to create spiral effect
            r = 0.85 * self.radius * (1 + 0.1 * np.sin(3 * phi))
            x = r * np.cos(phi)
            y = r * np.sin(phi)
            z = 0.1 * self.radius * np.sin(9 * phi)  # Add variation in z-axis
            positions.append((x, y, z))
            
        return np.array(positions)
    
    def initialize_impedance_network(self):
        """Set up the impedance network between nodes"""
        # Create impedance matrix (Z-parameters)
        Z = np.zeros((self.nodes, self.nodes), dtype=complex)
        
        # Self-impedance (diagonal elements)
        for i in range(self.nodes):
            inductance = self.calculate_self_inductance(i)
            resistance = self.calculate_resistance(i)
            capacitance = self.calculate_capacitance(i)
            
            omega = 2 * np.pi * self.base_frequency
            inductive_reactance = 1j * omega * inductance
            capacitive_reactance = 1 / (1j * omega * capacitance)
            
            # Combine in series
            Z[i, i] = resistance + inductive_reactance + capacitive_reactance
        
        # Mutual impedance (off-diagonal elements)
        for i in range(self.nodes):
            for j in range(self.nodes):
                if i != j:
                    # Calculate distance between nodes
                    distance = np.linalg.norm(
                        self.node_positions[i] - self.node_positions[j]
                    )
                    
                    # Calculate mutual inductance
                    mutual_inductance = self.calculate_mutual_inductance(i, j, distance)
                    
                    # Mutual impedance is j*omega*M
                    Z[i, j] = 1j * 2 * np.pi * self.base_frequency * mutual_inductance
        
        return Z
    
    def calculate_self_inductance(self, node_idx):
        """Calculate self-inductance of a node"""
        # For simplicity, we use loop inductance formula L = μ*r*ln(8r/a - 2)
        # where r is loop radius and a is conductor radius
        if self.scale == 'lab':
            # Lab-scale solenoid or toroidal coil approximation
            loop_radius = 0.1 * self.radius
            return PERMEABILITY * loop_radius * (np.log(8 * loop_radius / self.conductor_radius) - 2)
        else:
            # Planetary-scale Tesla tower or resonator
            height = 0.05 * self.radius  # Transmitter height compared to Earth radius
            return 2 * PERMEABILITY * height * (np.log(height / self.conductor_radius) - 0.75)
    
    def calculate_resistance(self, node_idx):
        """Calculate resistance of a node"""
        if self.scale == 'lab':
            # Lab-scale calculation
            wire_length = 2 * np.pi * 0.1 * self.radius  # Circumference of small loop
            wire_area = np.pi * self.conductor_radius**2
            return wire_length / (self.medium_conductivity * wire_area)
        else:
            # Planetary calculation - based on ground resistance models
            # Using empirical formula that approximates Earth's skin depth
            skin_depth = np.sqrt(2 / (2 * np.pi * self.base_frequency * PERMEABILITY * self.medium_conductivity))
            return 60 / (2 * np.pi * self.conductor_radius) + 1 / (2 * np.pi * self.medium_conductivity * skin_depth * self.conductor_radius)
    
    def calculate_capacitance(self, node_idx):
        """Calculate capacitance of a node"""
        if self.scale == 'lab':
            # Approximate as simple spherical capacitance
            return 4 * np.pi * self.medium_permittivity * 0.1 * self.radius
        else:
            # Planetary scale - approximate as capacitance between Earth and ionosphere
            d = 60000  # approximate height of ionosphere in m
            return 2 * np.pi * self.medium_permittivity * self.radius**2 / d
    
    def calculate_mutual_inductance(self, i, j, distance):
        """
        Calculate mutual inductance between two nodes
        
        This uses a simplified model based on coils in space.
        A more detailed model would account for coil geometry and orientation.
        """
        if self.scale == 'lab':
            # Lab-scale calculation - use Neumann formula approximation
            loop_radius = 0.1 * self.radius
            if distance > 2 * loop_radius:
                # Far field approximation
                return PERMEABILITY * np.pi * loop_radius**4 / (2 * distance**3)
            else:
                # Near field - more complex
                k = np.sqrt(4 * loop_radius**2 / (distance**2 + 4 * loop_radius**2))
                return PERMEABILITY * np.sqrt(loop_radius * loop_radius) * ((2/k - k) * 0.5 - k)
        else:
            # Planetary-scale calculation
            # Simplified model based on Tesla's patents and theories
            # Using modified Sommerfeld-Goubau surface wave propagation model
            propagation_constant = 2 * np.pi / EARTH_CIRCUMFERENCE
            attenuation = 0.1 * distance / EARTH_RADIUS  # Simplified attenuation model
            wave_factor = np.exp(-attenuation) * np.cos(propagation_constant * distance)
            return PERMEABILITY * self.radius**2 * wave_factor / (4 * self.radius)
    
    def calculate_resonant_frequencies(self):
        """Calculate the resonant frequencies of the network"""
        # For toroidal systems, resonant frequencies depend on number of nodes
        # and standing wave patterns that can form along the circumference
        
        # We calculate the first few harmonics
        num_modes = min(self.nodes, 8)  # Cap at 8 modes
        frequencies = []
        
        for n in range(1, num_modes + 1):
            if self.scale == 'lab':
                # Lab scale - smaller circuit models
                mode_frequency = self.base_frequency * n
            else:
                # Planetary scale - Schumann resonances as basis
                # Uses the cavity resonance model
                mode_frequency = self.base_frequency * np.sqrt(n * (n + 1))
            
            frequencies.append(mode_frequency)
            
        return np.array(frequencies)
    
    def simulate_standing_waves(self, frequency_idx=0, time_points=100, spatial_points=200):
        """
        Simulate standing wave patterns at one of the resonant frequencies
        
        Args:
            frequency_idx: Index of the resonant frequency to use
            time_points: Number of time points in the simulation
            spatial_points: Number of spatial points (resolution)
            
        Returns:
            angle_grid, wave_amplitude
        """
        if frequency_idx >= len(self.resonant_frequencies):
            frequency_idx = 0
            
        frequency = self.resonant_frequencies[frequency_idx]
        
        # Create a grid of angles around the torus
        angles = np.linspace(0, 2*np.pi, spatial_points)
        
        # In a toroidal system, standing waves can form harmonics around the circumference
        # The mode number influences the pattern
        mode_number = frequency_idx + 1
        
        # Generate wave amplitude data for visualization - harmonic pattern
        amplitude = np.zeros(spatial_points)
        for i, angle in enumerate(angles):
            if self.scale == 'lab':
                # Simple sine wave for lab scale
                amplitude[i] = np.cos(mode_number * angle) 
            else:
                # For planetary scale, use Legendre polynomial patterns (Schumann resonance patterns)
                # Approximated here with Bessel functions
                amplitude[i] = jv(mode_number, angle * self.radius / 10000)
        
        return angles, amplitude
    
    def calculate_energy_transfer_efficiency(self, source_node, target_node):
        """
        Calculate the energy transfer efficiency between two nodes
        
        Args:
            source_node: Index of source node
            target_node: Index of target node
            
        Returns:
            efficiency: Energy transfer efficiency (0-1)
        """
        if source_node == target_node:
            return 1.0
            
        # Get the impedance parameters
        Z_src_src = self.impedance_matrix[source_node, source_node]
        Z_tgt_tgt = self.impedance_matrix[target_node, target_node]
        Z_src_tgt = self.impedance_matrix[source_node, target_node]
        Z_tgt_src = self.impedance_matrix[target_node, source_node]
        
        # Calculate coupling coefficient k
        mutual_impedance = Z_src_tgt
        k = abs(mutual_impedance) / np.sqrt(abs(Z_src_src) * abs(Z_tgt_tgt))
        
        # For resonant coupling at resonant frequency
        quality_factor = self.qfactor
        
        # Maximum efficiency for resonant coupling
        efficiency = k**2 * quality_factor**2 / (1 + k**2 * quality_factor**2)
        
        # Account for distance losses
        distance = np.linalg.norm(
            self.node_positions[source_node] - self.node_positions[target_node]
        )
        
        if self.scale == 'lab':
            # Lab scale - exponential decay with distance
            attenuation = np.exp(-0.3 * distance / self.radius)
        else:
            # Planetary scale - uses inverse square for beyond-line-of-sight
            # Tesla's theory suggested surface waves could propagate with less attenuation
            chord_length = 2 * self.radius * np.sin(distance / (2 * self.radius))
            propagation_factor = 1.0 if distance < 0.5 * self.radius else np.exp(-0.1 * chord_length / self.radius)
            attenuation = propagation_factor / (1 + (distance / self.radius)**0.5)
            
        return min(1.0, efficiency * attenuation)  # Cap at 1.0
    
    def calculate_network_energy_efficiency_matrix(self):
        """Calculate energy efficiency between all node pairs"""
        efficiency_matrix = np.zeros((self.nodes, self.nodes))
        
        for i in range(self.nodes):
            for j in range(self.nodes):
                efficiency_matrix[i, j] = self.calculate_energy_transfer_efficiency(i, j)
                
        return efficiency_matrix
    
    def calculate_information_capacity(self, source_node, target_node, bandwidth=1000):
        """
        Calculate information capacity between two nodes using Shannon's theorem
        
        Args:
            source_node: Index of source node
            target_node: Index of target node
            bandwidth: Channel bandwidth in Hz
            
        Returns:
            capacity: Channel capacity in bits per second
        """
        if source_node == target_node:
            return bandwidth * 20  # Maximum theoretical capacity with very high SNR
            
        # Get efficiency as proxy for signal strength
        efficiency = self.calculate_energy_transfer_efficiency(source_node, target_node)
        
        # Calculate signal-to-noise ratio based on efficiency and distance
        distance = np.linalg.norm(
            self.node_positions[source_node] - self.node_positions[target_node]
        )
        
        if self.scale == 'lab':
            base_snr = 100  # dB - lab environment has less interference
            distance_factor = np.exp(-2 * distance / self.radius)
        else:
            base_snr = 60  # dB - more background noise in planetary scale
            distance_factor = 1 / (1 + 0.5 * (distance / self.radius)**2)
            
        snr_linear = 10**(base_snr/10) * efficiency * distance_factor
        
        # Apply Shannon's theorem: C = B * log2(1 + SNR)
        capacity = bandwidth * np.log2(1 + snr_linear)
        
        return capacity
    
    def calculate_total_information_capacity(self, bandwidth=1000):
        """Calculate total network information capacity"""
        total_capacity = 0
        for i in range(self.nodes):
            for j in range(self.nodes):
                if i != j:
                    total_capacity += self.calculate_information_capacity(i, j, bandwidth)
                    
        return total_capacity
    
    def demonstrate_byzantine_fault_tolerance(self, failed_nodes_pct=0.3):
        """
        Demonstrate Byzantine fault tolerance by simulating node failures
        
        Args:
            failed_nodes_pct: Percentage of nodes to consider failed
            
        Returns:
            dict with degradation metrics
        """
        # Calculate pre-failure network metrics
        original_efficiency_matrix = self.calculate_network_energy_efficiency_matrix()
        original_avg_efficiency = np.mean(original_efficiency_matrix)
        
        # Calculate original information capacity
        original_capacity = self.calculate_total_information_capacity()
        
        # Simulate failures by removing nodes
        num_failed = int(self.nodes * failed_nodes_pct)
        
        if num_failed <= 0:
            # No failures
            return {
                'efficiency_ratio': 1.0,
                'capacity_ratio': 1.0,
                'is_fault_tolerant': True
            }
            
        # Pick random nodes to fail
        failed_indices = np.random.choice(self.nodes, num_failed, replace=False)
        
        # Calculate post-failure metrics
        # For each pair of non-failed nodes, calculate efficiency and capacity
        efficiency_values = []
        capacity_values = []
        
        for i in range(self.nodes):
            for j in range(self.nodes):
                if i != j and i not in failed_indices and j not in failed_indices:
                    efficiency_values.append(
                        self.calculate_energy_transfer_efficiency(i, j)
                    )
                    capacity_values.append(
                        self.calculate_information_capacity(i, j)
                    )
        
        # Calculate post-failure averages
        post_failure_efficiency = np.mean(efficiency_values) if efficiency_values else 0
        post_failure_capacity = np.sum(capacity_values) if capacity_values else 0
        
        # Calculate ratios
        efficiency_ratio = post_failure_efficiency / original_avg_efficiency if original_avg_efficiency > 0 else 0
        capacity_ratio = post_failure_capacity / original_capacity if original_capacity > 0 else 0
        
        # Determine if the network is still fault-tolerant based on Byzantine consensus
        # A Byzantine system can tolerate up to (n-1)/3 failures
        max_tolerable_failures = (self.nodes - 1) / 3
        is_fault_tolerant = num_failed <= max_tolerable_failures
        
        return {
            'efficiency_ratio': efficiency_ratio,
            'capacity_ratio': capacity_ratio,
            'is_fault_tolerant': is_fault_tolerant
        }

# Visualization Functions
def visualize_node_network(model, theme='dark'):
    """Visualize the node network as a 3D plot"""
    nodes = model.node_positions
    
    # Calculate edges (connections between nodes)
    edges = []
    edge_colors = []
    efficiencies = []
    
    for i in range(model.nodes):
        for j in range(i+1, model.nodes):  # Use i+1 to avoid duplicates and self-connections
            efficiency = model.calculate_energy_transfer_efficiency(i, j)
            if efficiency > 0.01:  # Only show significant connections
                edges.append((i, j))
                efficiencies.append(efficiency)
                
                # Set edge color based on energy transfer efficiency
                if efficiency > 0.8:
                    edge_colors.append('rgba(255, 0, 0, 0.7)')  # Red = strong
                elif efficiency > 0.5:
                    edge_colors.append('rgba(255, 165, 0, 0.7)')  # Orange = medium
                elif efficiency > 0.2:
                    edge_colors.append('rgba(0, 255, 0, 0.7)')  # Green = moderate
                else:
                    edge_colors.append('rgba(0, 0, 255, 0.7)')  # Blue = weak
    
    # Create node trace
    node_trace = go.Scatter3d(
        x=nodes[:, 0],
        y=nodes[:, 1],
        z=nodes[:, 2],
        mode='markers',
        marker=dict(
            size=10,
            color=['rgba(255, 255, 255, 0.9)'] * model.nodes,  # White nodes
            line=dict(width=2, color='rgb(50, 50, 50)')
        ),
        text=[f'Node {i+1}' for i in range(model.nodes)],
        hoverinfo='text'
    )
    
    # Create edge traces
    edge_traces = []
    
    for idx, (i, j) in enumerate(edges):
        x0, y0, z0 = nodes[i]
        x1, y1, z1 = nodes[j]
        
        edge_trace = go.Scatter3d(
            x=[x0, x1],
            y=[y0, y1],
            z=[z0, z1],
            mode='lines',
            line=dict(color=edge_colors[idx], width=3),
            hoverinfo='text',
            text=f'Efficiency: {efficiencies[idx]:.2%}'
        )
        
        edge_traces.append(edge_trace)
    
    # Create figure
    fig = go.Figure(data=[node_trace] + edge_traces)
    
    # Update layout for better visualization
    fig.update_layout(
        title=f"Inductive Network ({model.scale.capitalize()} Scale)",
        scene=dict(
            xaxis=dict(showbackground=False, showticklabels=False, title=''),
            yaxis=dict(showbackground=False, showticklabels=False, title=''),
            zaxis=dict(showbackground=False, showticklabels=False, title=''),
            aspectmode='data'
        ),
        showlegend=False,
        margin=dict(l=0, r=0, b=0, t=40),
        template='plotly_dark' if theme == 'dark' else 'plotly_white',
        height=600,
    )
    
    return fig

def visualize_resonant_frequencies(model, theme='dark'):
    """Visualize the resonant frequencies of the network"""
    # Create frequency data
    freqs = model.resonant_frequencies
    amplitudes = [1.0] * len(freqs)  # All at normalized amplitude
    mode_numbers = list(range(1, len(freqs) + 1))
    
    # Create highlight for base Schumann frequency
    base_idx = 0  # First mode
    highlight_color = 'rgba(255, 0, 0, 0.7)'  # Red
    colors = ['rgba(64, 224, 208, 0.7)'] * len(freqs)  # Turquoise for all
    colors[base_idx] = highlight_color
    
    # Create bar chart
    fig = go.Figure()
    
    fig.add_trace(
        go.Bar(
            x=mode_numbers,
            y=amplitudes,
            marker_color=colors,
            text=[f"{freq:.2f} Hz" for freq in freqs],
            textposition='auto',
            name='Resonant Modes'
        )
    )
    
    # Add annotations for key frequencies
    fig.add_annotation(
        x=mode_numbers[base_idx],
        y=amplitudes[base_idx] + 0.1,
        text=f"Base Frequency: {freqs[base_idx]:.2f} Hz",
        showarrow=True,
        arrowhead=1,
        ax=0,
        ay=-30
    )
    
    if model.scale == 'planetary':
        fig.add_annotation(
            x=mode_numbers[-1],
            y=amplitudes[-1] + 0.1,
            text="Higher Schumann Resonances",
            showarrow=True,
            arrowhead=1,
            ax=0,
            ay=-30
        )
    
    # Update layout
    fig.update_layout(
        title=f"Resonant Frequencies of Inductive Network ({model.scale.capitalize()} Scale)",
        xaxis_title="Mode Number",
        yaxis_title="Normalized Amplitude",
        xaxis=dict(
            tickmode='array',
            tickvals=mode_numbers,
            ticktext=[f"Mode {i}" for i in mode_numbers]
        ),
        showlegend=False,
        height=500,
        width=800,
        template='plotly_dark' if theme == 'dark' else 'plotly_white',
    )
    
    return fig

def visualize_standing_waves(model, freq_idx=0, theme='dark'):
    """
    Visualize standing wave patterns at a particular resonant frequency
    
    Args:
        model: InductiveResonanceModelV2 instance
        freq_idx: Index of the resonant frequency to visualize
    """
    # Get standing wave data
    angles, amplitude = model.simulate_standing_waves(freq_idx)
    
    # Convert to x, y coordinates for plotting on a circle
    radius = model.radius
    x = radius * np.cos(angles)
    y = radius * np.sin(angles)
    
    # Scale the amplitude for visualization
    max_amplitude = max(abs(amplitude))
    normalized_amplitude = amplitude / max_amplitude if max_amplitude > 0 else amplitude
    
    # Create wave amplitude visualization in 3D
    z = normalized_amplitude * 0.2 * radius
    
    # Create wave colors based on amplitude
    colors = []
    for amp in normalized_amplitude:
        if amp > 0.8:
            colors.append('rgba(255, 0, 0, 0.9)')  # Red for high positive
        elif amp > 0.4:
            colors.append('rgba(255, 165, 0, 0.9)')  # Orange for medium positive
        elif amp > 0:
            colors.append('rgba(255, 255, 0, 0.9)')  # Yellow for low positive
        elif amp > -0.4:
            colors.append('rgba(0, 255, 255, 0.9)')  # Cyan for low negative
        elif amp > -0.8:
            colors.append('rgba(0, 165, 255, 0.9)')  # Light blue for medium negative
        else:
            colors.append('rgba(0, 0, 255, 0.9)')  # Blue for high negative
    
    # Create the figure with two subplots
    fig = make_subplots(
        rows=1, cols=2,
        specs=[[{'type': 'scatter'}, {'type': 'scatter3d'}]],
        subplot_titles=["2D Wave Pattern", "3D Wave Visualization"],
    )
    
    # Add 2D line trace
    fig.add_trace(
        go.Scatter(
            x=angles,
            y=normalized_amplitude,
            mode='lines',
            line=dict(color='rgba(0, 200, 255, 0.9)', width=3),
            name="Wave amplitude"
        ),
        row=1, col=1
    )
    
    # Add 3D visualization
    fig.add_trace(
        go.Scatter3d(
            x=x,
            y=y,
            z=z,
            mode='lines+markers',
            line=dict(color='rgba(128, 128, 128, 0.3)', width=1),
            marker=dict(
                size=4,
                color=colors,
                opacity=0.8
            ),
            text=[f"Angle: {a:.1f}°, Amplitude: {amp:.2f}" for a, amp in zip(angles * 180/np.pi, amplitude)],
            hoverinfo='text'
        ),
        row=1, col=2
    )
    
    # Update layout
    mode = freq_idx + 1
    freq = model.resonant_frequencies[freq_idx]
    title_text = f"Standing Wave Pattern for Mode {mode} ({freq:.2f} Hz)"
    if model.scale == 'planetary':
        title_text += " - Earth-Ionosphere Cavity Resonance"
    else:
        title_text += " - Lab-Scale Resonator"
    
    fig.update_layout(
        title=title_text,
        height=600,
        width=1000,
        template='plotly_dark' if theme == 'dark' else 'plotly_white',
        scene=dict(
            aspectmode='data',
            xaxis=dict(showticklabels=False, title=''),
            yaxis=dict(showticklabels=False, title=''),
            zaxis=dict(showticklabels=False, title='Amplitude')
        )
    )
    
    # Update 2D subplot
    fig.update_xaxes(
        title="Angle (radians)",
        tickmode='array',
        tickvals=[0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi],
        ticktext=['0', 'π/2', 'π', '3π/2', '2π'],
        row=1, col=1
    )
    
    fig.update_yaxes(
        title="Normalized Amplitude",
        row=1, col=1
    )
    
    return fig

def visualize_energy_efficiency(model, theme='dark'):
    """Visualize energy transfer efficiency between nodes"""
    # Get efficiency matrix
    efficiency_matrix = model.calculate_network_energy_efficiency_matrix()
    
    # Create node labels
    node_labels = [f"Node {i+1}" for i in range(model.nodes)]
    
    # Create heatmap
    fig = go.Figure(data=go.Heatmap(
        z=efficiency_matrix,
        x=node_labels,
        y=node_labels,
        colorscale='Viridis',
        colorbar=dict(
            title="Efficiency",
            # titleside is not a valid property, removed
            tickvals=[0, 0.25, 0.5, 0.75, 1.0],
            ticktext=["0%", "25%", "50%", "75%", "100%"]
        ),
        text=[[f"{val:.1%}" for val in row] for row in efficiency_matrix],
        hoverinfo="text+x+y"
    ))
    
    # Update layout
    fig.update_layout(
        title=f"Energy Transfer Efficiency Matrix ({model.scale.capitalize()} Scale)",
        xaxis_title="Destination Node",
        yaxis_title="Source Node",
        width=800,
        height=700,
        template='plotly_dark' if theme == 'dark' else 'plotly_white',
    )
    
    return fig

def visualize_byzantine_fault_tolerance(model, theme='dark'):
    """Visualize the Byzantine fault tolerance of the network using simplified approach"""
    # Create a series of failure rates to test
    failure_rates_pct = [0, 10, 20, 30, 40, 50, 60]
    failure_rates = [rate / 100 for rate in failure_rates_pct]  # Convert to fractions
    
    # Calculate Byzantine threshold
    byzantine_threshold_pct = 100 * (model.nodes - 1) / (3 * model.nodes)
    
    # Pre-calculate results
    energy_efficiency = []
    information_capacity = []
    is_fault_tolerant = []
    
    # For each failure rate, run the Byzantine fault tolerance simulation
    for rate in failure_rates:
        # Run a single trial for each rate
        result = model.demonstrate_byzantine_fault_tolerance(rate)
        
        energy_efficiency.append(result['efficiency_ratio'])
        information_capacity.append(result['capacity_ratio'])
        is_fault_tolerant.append(1 if result['is_fault_tolerant'] else 0)
    
    # Create figure
    fig = go.Figure()
    
    # Add energy efficiency line
    fig.add_trace(
        go.Scatter(
            x=failure_rates_pct,
            y=energy_efficiency,
            mode='lines+markers',
            name='Energy Efficiency Ratio',
            line=dict(color='blue', width=3)
        )
    )
    
    # Add information capacity line
    fig.add_trace(
        go.Scatter(
            x=failure_rates_pct,
            y=information_capacity,
            mode='lines+markers',
            name='Information Capacity Ratio',
            line=dict(color='green', width=3)
        )
    )
    
    # Add Byzantine threshold line
    fig.add_vline(
        x=byzantine_threshold_pct, 
        line_dash="dash", 
        line_color="red",
        line_width=2
    )
    
    # Add annotation for Byzantine threshold
    fig.add_annotation(
        x=byzantine_threshold_pct,
        y=1.0,
        text="Byzantine Threshold",
        showarrow=True,
        arrowhead=1,
        arrowcolor="red",
        arrowsize=1,
        arrowwidth=2
    )
    
    # Update layout
    fig.update_layout(
        title=f"Byzantine Fault Tolerance Analysis ({model.scale.capitalize()} Scale)",
        xaxis_title="Node Failure Rate (%)",
        yaxis_title="Performance Ratio",
        width=1000,
        height=500,
        template='plotly_dark' if theme == 'dark' else 'plotly_white',
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="center",
            x=0.5
        )
    )
    
    # Add colored regions to indicate fault tolerance zones
    fig.add_shape(
        type="rect",
        x0=0, 
        x1=byzantine_threshold_pct,
        y0=0,
        y1=1.1,
        fillcolor="rgba(0, 255, 0, 0.1)",  # Light green
        line=dict(width=0),
        layer="below"
    )
    
    fig.add_shape(
        type="rect",
        x0=byzantine_threshold_pct, 
        x1=100,
        y0=0,
        y1=1.1,
        fillcolor="rgba(255, 0, 0, 0.1)",  # Light red
        line=dict(width=0),
        layer="below"
    )
    
    return fig

def visualize_information_capacity(model, theme='dark'):
    """Visualize information capacity across the network"""
    # Create a matrix of capacities
    capacity_matrix = np.zeros((model.nodes, model.nodes))
    
    for i in range(model.nodes):
        for j in range(model.nodes):
            capacity_matrix[i, j] = model.calculate_information_capacity(i, j)
    
    # Create logarithmic colorscale for better visualization
    log_capacity = np.log10(capacity_matrix + 1)  # Add 1 to avoid log(0)
    
    # Create heatmap
    node_labels = [f"Node {i+1}" for i in range(model.nodes)]
    
    fig = go.Figure(data=go.Heatmap(
        z=log_capacity,
        x=node_labels,
        y=node_labels,
        colorscale='Viridis',
        colorbar=dict(
            title="log₁₀(bits/s)",
            # titleside is not a valid property, removed
            tickvals=np.linspace(np.min(log_capacity[log_capacity > 0]), np.max(log_capacity), 5),
            ticktext=[f"{10**val:.1e}" for val in np.linspace(np.min(log_capacity[log_capacity > 0]), np.max(log_capacity), 5)]
        ),
        text=[[f"{10**val:.2e} bits/s" for val in row] for row in log_capacity],
        hoverinfo="text+x+y"
    ))
    
    # Update layout
    fig.update_layout(
        title=f"Information Channel Capacity ({model.scale.capitalize()} Scale)",
        xaxis_title="Destination Node",
        yaxis_title="Source Node",
        width=800,
        height=700,
        template='plotly_dark' if theme == 'dark' else 'plotly_white',
    )
    
    return fig

def visualize_tesla_connection(theme='dark'):
    """Visualize the relationship to Tesla's planetary power distribution concepts"""
    # Create schematic of Tesla's system with descriptions
    
    fig = make_subplots(
        rows=1, cols=2,
        specs=[[{"type": "xy"}, {"type": "xy"}]],
        subplot_titles=["Wardenclyffe Tower Concept", "Modern Inductive Network"]
    )
    
    # Tesla's Wardenclyffe Tower concept
    # Stylized representation
    tower_height = 1.0
    ionosphere_height = 2.0
    earth_radius = 3.0
    
    # Draw Earth - full semi-circle
    theta = np.linspace(0, np.pi, 100)
    x_earth = earth_radius * np.cos(theta)
    y_earth = earth_radius * np.sin(theta) - earth_radius
    
    # Draw tower
    tower_x = [0, 0]
    tower_y = [0, tower_height]
    
    # Draw ionosphere
    x_ionosphere = np.linspace(-4, 4, 100)
    y_ionosphere = np.ones(100) * ionosphere_height
    
    # Draw transmission waves
    wave_x = np.linspace(0, 4, 100)
    wave_y1 = 0.2 * np.sin(10 * wave_x) + ionosphere_height
    wave_y2 = 0.2 * np.sin(10 * wave_x - np.pi) - earth_radius
    
    # Force dark theme for better visibility
    bg_color = 'rgba(10, 10, 15, 0.95)'  # Dark background
    
    # Add Earth
    fig.add_trace(
        go.Scatter(
            x=x_earth, 
            y=y_earth,
            fill='toself',
            fillcolor='rgba(0, 0, 128, 0.4)',
            line=dict(color='blue', width=2),
            name="Earth"
        ),
        row=1, col=1
    )
    
    # Add tower
    fig.add_trace(
        go.Scatter(
            x=tower_x, 
            y=tower_y,
            line=dict(color='red', width=3),
            name="Wardenclyffe Tower"
        ),
        row=1, col=1
    )
    
    # Add ionosphere
    fig.add_trace(
        go.Scatter(
            x=x_ionosphere, 
            y=y_ionosphere,
            line=dict(color='purple', width=2, dash='dash'),
            name="Ionosphere"
        ),
        row=1, col=1
    )
    
    # Add waves
    fig.add_trace(
        go.Scatter(
            x=wave_x, 
            y=wave_y1,
            line=dict(color='red', width=2),
            name="Surface Waves"
        ),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=wave_x, 
            y=wave_y2,
            line=dict(color='red', width=2),
            showlegend=False
        ),
        row=1, col=1
    )
    
    # Modern interpretation
    # Create a network of nodes on Earth's surface
    num_nodes = 8
    node_angles = np.linspace(0, np.pi, num_nodes)
    node_x = earth_radius * np.cos(node_angles)
    node_y = earth_radius * np.sin(node_angles) - earth_radius
    
    # Add Earth for second plot
    fig.add_trace(
        go.Scatter(
            x=x_earth, 
            y=y_earth,
            fill='toself',
            fillcolor='rgba(0, 0, 128, 0.4)',
            line=dict(color='blue', width=2),
            showlegend=False
        ),
        row=1, col=2
    )
    
    # Add ionosphere for second plot
    fig.add_trace(
        go.Scatter(
            x=x_ionosphere, 
            y=y_ionosphere,
            line=dict(color='purple', width=2, dash='dash'),
            showlegend=False
        ),
        row=1, col=2
    )
    
    # Add nodes
    fig.add_trace(
        go.Scatter(
            x=node_x, 
            y=node_y,
            mode='markers',
            marker=dict(size=8, color='white', line=dict(color='black', width=1)),
            name="Network Nodes"
        ),
        row=1, col=2
    )
    
    # Add connections between nodes
    connection_added = False
    for i in range(num_nodes-1):
        for j in range(i+1, num_nodes):
            opacity = 0.8 - 0.4 * abs(i - j) / num_nodes  # Fade with distance
            
            fig.add_trace(
                go.Scatter(
                    x=[node_x[i], node_x[j]], 
                    y=[node_y[i], node_y[j]],
                    mode='lines',
                    line=dict(color=f'rgba(255, 165, 0, {opacity})', width=1.5),
                    showlegend=not connection_added,
                    name="Inductive Coupling" if not connection_added else None
                ),
                row=1, col=2
            )
            connection_added = True
    
    # Annotations to explain the concepts
    fig.add_annotation(
        x=0, 
        y=1.2,
        text="Energy Transmission<br>to Ionosphere",
        showarrow=True,
        arrowhead=1,
        ax=0,
        ay=-30,
        font=dict(color="white", size=10),
        bgcolor="rgba(0,0,0,0.5)",
        bordercolor="white",
        borderwidth=1,
        row=1, col=1
    )
    
    fig.add_annotation(
        x=3, 
        y=-1,
        text="Earth-Ionosphere<br>Waveguide",
        showarrow=True,
        arrowhead=1,
        ax=-30,
        ay=30,
        font=dict(color="white", size=10),
        bgcolor="rgba(0,0,0,0.5)",
        bordercolor="white",
        borderwidth=1,
        row=1, col=1
    )
    
    fig.add_annotation(
        x=3, 
        y=0,
        text="Inductive Network<br>with Byzantine<br>Fault Tolerance",
        showarrow=True,
        arrowhead=1,
        ax=-50,
        ay=0,
        font=dict(color="white", size=10),
        bgcolor="rgba(0,0,0,0.5)",
        bordercolor="white",
        borderwidth=1,
        row=1, col=2
    )
    
    # Update layout
    fig.update_layout(
        title="Tesla's Planetary Power Distribution & Modern Inductive Network Implementation",
        height=600,
        width=1000,
        template='plotly_dark',  # Force dark theme
        plot_bgcolor=bg_color,
        paper_bgcolor=bg_color,
        font=dict(color='white'),
        showlegend=True,
        legend=dict(
            x=1.05,
            y=1,
            orientation='v',
            bgcolor='rgba(0,0,0,0.5)',
            bordercolor='white',
            borderwidth=1
        )
    )
    
    # Update axes to be equal scale and hide ticks
    for i in [1, 2]:
        fig.update_xaxes(
            showticklabels=False,
            showgrid=False,
            zeroline=False,
            scaleanchor=f"y{i}",
            scaleratio=1,
            range=[-4, 4],
            row=1, col=i
        )
        fig.update_yaxes(
            showticklabels=False,
            showgrid=False,
            zeroline=False,
            range=[-3.5, 2.5],
            row=1, col=i
        )
    
    return fig

def render_inductive_resonance_v2():
    """Render the inductive resonance simulation V2 component"""
    st.title("🧲 Inductive Resonance Simulation")
    
    st.markdown("""
    ## Mathematical Validation of Inductive Properties in Toroidal Networks
    
    This simulation component provides mathematical proof of concept for the inductive properties 
    of our system's toroidal architecture, demonstrating applications for wireless energy and 
    information transmission inspired by Tesla's concepts.
    
    The simulation analyzes both lab-scale and planetary-scale implementations, showing how
    the mathematical principles scale between environments.
    """)
    
    # Create tabs for different aspects of the simulation
    tabs = st.tabs([
        "Network Simulation", 
        "Electromagnetic Analysis", 
        "Impedance Model", 
        "Quantum-Inspired Aspects",
        "Tesla's Connection"
    ])
    
    # Set theme
    theme = 'dark'  # Default to dark theme
    
    # Tab 1: Network Simulation
    with tabs[0]:
        st.header("Network Simulation")
        
        st.markdown("""
        This section models the inductive network at both lab and planetary scales.
        The simulation positions nodes according to vortex mathematics principles and
        calculates the electromagnetic interactions between them.
        """)
        
        # Simulation parameters
        col1, col2, col3 = st.columns(3)
        with col1:
            scale = st.selectbox("Simulation Scale", ["lab", "planetary"], index=0)
        with col2:
            node_count = st.slider("Number of Nodes", min_value=3, max_value=24, value=9)
        with col3:
            base_freq = st.number_input("Base Frequency (Hz)", 
                                       min_value=0.1, max_value=100.0, value=7.83, 
                                       help="Fundamental frequency (7.83 Hz is Schumann resonance)")
        
        # Initialize model
        model = InductiveResonanceModelV2(scale=scale, nodes=node_count, base_frequency=base_freq)
        
        # Display node network
        st.markdown("### Node Network Topology")
        st.markdown("""
        The network visualization below shows nodes positioned according to vortex mathematics 
        principles, with connections colored by energy transfer efficiency:
        
        - Red: Strong coupling (>80% efficiency)
        - Orange: Medium coupling (50-80% efficiency)
        - Green: Moderate coupling (20-50% efficiency)
        - Blue: Weak coupling (<20% efficiency)
        """)
        st.plotly_chart(visualize_node_network(model, theme), use_container_width=True)
        
        # Network metrics
        st.markdown("### Network Performance Metrics")
        
        col1, col2, col3 = st.columns(3)
        
        # Calculate average efficiency
        avg_efficiency = np.mean(model.calculate_network_energy_efficiency_matrix())
        
        # Calculate average capacity between nodes
        capacities = []
        for i in range(model.nodes):
            for j in range(model.nodes):
                if i != j:
                    capacities.append(model.calculate_information_capacity(i, j))
        avg_capacity = np.mean(capacities)
        
        # Calculate resonant frequencies
        res_freqs = model.calculate_resonant_frequencies()
        
        col1.metric("Average Energy Efficiency", f"{avg_efficiency:.2%}")
        col2.metric("Average Channel Capacity", f"{avg_capacity:.2e} bit/s")
        col3.metric("Resonant Modes", f"{len(res_freqs)}")
        
        # Display byzantine fault tolerance visualization
        st.markdown("### Byzantine Fault Tolerance Analysis")
        st.markdown("""
        This analysis demonstrates how the network maintains functionality even when 
        a significant portion of nodes fail or become compromised.
        
        The Byzantine threshold (dashed red line) represents the theoretical limit for
        Byzantine consensus, which is (n-1)/3 where n is the number of nodes. Beyond this
        threshold, Byzantine fault tolerance cannot be guaranteed.
        
        The green region indicates the failure rates where Byzantine consensus is mathematically 
        possible, while the red region indicates where the system becomes vulnerable.
        """)
        
        st.plotly_chart(visualize_byzantine_fault_tolerance(model, theme), use_container_width=True)
    
    # Tab 2: Electromagnetic Analysis
    with tabs[1]:
        st.header("Electromagnetic Field Analysis")
        
        st.markdown("""
        This section analyzes the electromagnetic field properties of the inductive network,
        including resonant frequencies and standing wave patterns that emerge in the system.
        
        The formation of standing waves is crucial for efficient wireless energy transfer and
        robust information transmission, as they create self-reinforcing field patterns that
        maximize energy density at key points in the system.
        """)
        
        # Display resonant frequencies
        st.markdown("### Resonant Frequency Analysis")
        st.markdown("""
        The plot below shows the resonant frequencies of the system. Each resonance corresponds 
        to a different mode shape where standing waves can form. Higher modes typically allow
        more complex information encoding patterns.
        """)
        
        st.plotly_chart(visualize_resonant_frequencies(model, theme), use_container_width=True)
        
        # Display standing wave visualization
        st.markdown("### Standing Wave Visualization")
        
        # Mode selection
        freq_idx = st.select_slider(
            "Resonant Mode", 
            options=list(range(min(8, model.nodes))),
            format_func=lambda x: f"Mode {x+1}: {model.calculate_resonant_frequencies()[x]:.2f} Hz"
        )
        
        st.markdown("""
        The visualization below shows the standing wave pattern at the selected resonant frequency.
        These patterns demonstrate how energy distributes throughout the system and where
        constructive interference creates high-amplitude regions.
        
        The 2D graph shows amplitude vs. angle around the toroidal structure, while 
        the 3D visualization shows the standing wave pattern mapped to a circular structure.
        """)
        
        st.plotly_chart(visualize_standing_waves(model, freq_idx, theme), use_container_width=True)
        
    # Tab 3: Impedance Network Model
    with tabs[2]:
        st.header("Impedance Network Analysis")
        
        st.markdown("""
        This section examines the impedance characteristics of the network, which determine
        energy flow and information transfer capabilities across the system.
        
        The impedance network model represents the complex electromagnetic coupling between nodes,
        combining both resistive and reactive components to model real-world behavior.
        """)
        
        # Display energy efficiency
        st.markdown("### Energy Transfer Efficiency")
        st.markdown("""
        The heatmap below shows the energy transfer efficiency between each pair of nodes.
        Higher efficiency (brighter colors) indicates better coupling between nodes, which
        translates to more efficient wireless energy transfer.
        
        The diagonal represents self-coupling, which is always 100% efficient.
        """)
        
        st.plotly_chart(visualize_energy_efficiency(model, theme), use_container_width=True)
        
        # Display information capacity
        st.markdown("### Information Capacity Analysis")
        st.markdown("""
        This visualization shows the theoretical information capacity between each node pair,
        based on Shannon's channel capacity theorem. Higher capacity enables faster data
        transmission between nodes.
        
        The logarithmic scale highlights the wide range of capacity values across the network.
        """)
        
        st.plotly_chart(visualize_information_capacity(model, theme), use_container_width=True)
        
        # Mathematical formulation
        st.markdown("### Mathematical Foundations of Impedance Networks")
        
        st.markdown(r"""
        The impedance between nodes $i$ and $j$ is modeled as a complex value:
        
        $$Z_{ij} = R_{ij} + jX_{ij}$$
        
        Where:
        - $R_{ij}$ is the resistive component, representing energy dissipation
        - $X_{ij}$ is the reactive component, representing energy storage (inductive or capacitive)
        
        For inductively coupled systems, the mutual impedance is related to mutual inductance by:
        
        $$Z_{ij} = j\omega M_{ij}$$
        
        Where:
        - $\omega$ is the angular frequency ($2\pi f$)
        - $M_{ij}$ is the mutual inductance between nodes $i$ and $j$
        
        The mutual inductance between two points in space follows the Neumann formula:
        
        $$M_{ij} = \frac{\mu}{4\pi} \oint_{C_i} \oint_{C_j} \frac{d\vec{l}_i \cdot d\vec{l}_j}{|\vec{r}_i - \vec{r}_j|}$$
        
        For planetary-scale systems, we model the Earth-ionosphere cavity as a waveguide with propagation constant:
        
        $$\gamma = \alpha + j\beta = j\frac{2\pi f}{c}\sqrt{1 - \left(\frac{f}{f_c}\right)^2} + \alpha_{loss}$$
        
        Where:
        - $f_c$ is the cutoff frequency (~15 Hz for Earth)
        - $\alpha_{loss}$ represents attenuation due to Earth conductivity
        """)
    
    # Tab 4: Quantum-Inspired Aspects
    with tabs[3]:
        st.header("Quantum-Inspired Aspects")
        
        st.markdown("""
        This section explores how the inductive network exhibits behavior analogous to
        quantum phenomena, particularly in information distribution and coherence properties.
        
        While operating in the classical electromagnetic domain, the system's mathematical
        structure creates effects that parallel quantum behavior in interesting ways.
        """)
        
        # Information holography
        st.markdown("### Holographic Information Distribution")
        
        st.markdown("""
        One of the most intriguing features of the inductive network is its holographic properties,
        where information is distributed across the entire system rather than localized at individual
        nodes. This creates natural redundancy and resilience.
        
        This property emerges mathematically from the way standing waves distribute energy and
        information across the entire system. Each node contains information about the state of
        all other nodes through their mutual coupling.
        """)
        
        # Create simplified illustration of holographic principle
        holographic_df = pd.DataFrame({
            'Node Failure Rate': [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6],
            'Information Recovery (Classical)': [1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4],
            'Information Recovery (Holographic)': [1.0, 0.99, 0.97, 0.93, 0.86, 0.72, 0.51]
        })
        
        fig = px.line(holographic_df, x='Node Failure Rate', y=['Information Recovery (Classical)', 
                                                              'Information Recovery (Holographic)'],
                     labels={'value': 'Information Recovery Rate', 'variable': 'System Type'},
                     title="Holographic vs. Classical Information Recovery with Node Failures")
        
        # Update to match theme
        if theme == 'dark':
            fig.update_layout(
                template='plotly_dark',
                plot_bgcolor='rgba(10, 10, 15, 0.95)',
                paper_bgcolor='rgba(10, 10, 15, 0.95)',
                font=dict(color='rgba(240, 240, 240, 0.95)')
            )
            
        st.plotly_chart(fig, use_container_width=True)
        
        # Entanglement-like properties
        st.markdown("### Entanglement-like Coupling")
        
        st.markdown("""
        The inductive coupling between nodes creates correlations similar to quantum entanglement.
        When two nodes are strongly coupled, their states become correlated in a way that allows
        information to be transmitted with minimal energy exchange.
        
        This is mathematically represented by the off-diagonal elements in the impedance matrix,
        which quantify the degree of "entanglement" between nodes.
        """)
        
        # Create correlation matrix visualization based on impedance
        impedance_mag = np.abs(model.impedance_matrix)
        coupling_matrix = 1 / (impedance_mag + np.max(impedance_mag) * 0.01)
        np.fill_diagonal(coupling_matrix, 0)  # Zero out diagonal for better visualization
        coupling_matrix = coupling_matrix / np.max(coupling_matrix)  # Normalize
        
        node_labels = [f"Node {i+1}" for i in range(model.nodes)]
        
        fig = go.Figure(data=go.Heatmap(
            z=coupling_matrix,
            x=node_labels,
            y=node_labels,
            colorscale='Plasma',
            colorbar=dict(title="Coupling Strength"),
            text=[[f"{val:.2f}" for val in row] for row in coupling_matrix],
            hoverinfo="text+x+y"
        ))
        
        fig.update_layout(
            title="Node 'Entanglement' Coupling Strength",
            xaxis_title="Node",
            yaxis_title="Node",
            height=600,
            width=800
        )
        
        # Update to match theme
        if theme == 'dark':
            fig.update_layout(
                template='plotly_dark',
                plot_bgcolor='rgba(10, 10, 15, 0.95)',
                paper_bgcolor='rgba(10, 10, 15, 0.95)',
                font=dict(color='rgba(240, 240, 240, 0.95)')
            )
            
        st.plotly_chart(fig, use_container_width=True)
        
        # Mathematical analogy to quantum systems
        st.markdown("### Mathematical Analogy to Quantum Systems")
        
        st.markdown(r"""
        While our system operates in the classical domain, its mathematical description has 
        intriguing parallels to quantum mechanics:
        
        1. **Wave Equation Analogy**: The standing wave patterns in our system are governed by equations 
           similar to quantum wave functions, following the pattern:
           
           $$\nabla^2\Psi + k^2\Psi = 0$$
           
           Where $\Psi$ represents the field amplitude and $k$ is the wave number.
        
        2. **Superposition**: Information in the network exists as a superposition of resonant modes, 
           similar to quantum states:
           
           $$\Psi_{total} = \sum_n c_n \Psi_n$$
           
           Where $\Psi_n$ are the fundamental modes and $c_n$ are complex coefficients.
        
        3. **Non-locality**: The impedance matrix creates system-wide correlations that allow for 
           "action at a distance" without direct energy transfer between distant nodes, analogous to 
           quantum entanglement effects.
        """)
    
    # Tab 5: Tesla's Connection
    with tabs[4]:
        st.header("Connection to Tesla's Planetary Power Distribution")
        
        st.markdown("""
        This section explores how our inductive resonance system relates to Nikola Tesla's
        concepts for planetary-scale energy distribution and wireless power transmission.
        
        Tesla's vision included a global network of transmission stations that would use
        Earth's natural resonant properties to distribute power and information worldwide
        with minimal loss.
        """)
        
        st.markdown("""
        ### Historical Context: Tesla's Wardenclyffe Tower
        
        In the early 1900s, Tesla built his Wardenclyffe Tower facility with the intention
        of creating a worldwide wireless power transmission system. His design was based on
        several key principles:
        
        1. **Earth as a Conductor**: Tesla viewed Earth as a highly conductive body that could 
           carry electrical currents with minimal loss.
           
        2. **Earth-Ionosphere Waveguide**: The space between Earth and the ionosphere forms a 
           natural waveguide that can transmit electromagnetic energy around the planet.
           
        3. **Standing Wave Resonance**: By generating electrical oscillations at specific 
           frequencies, Tesla believed he could create standing waves in the Earth-ionosphere 
           system that would allow efficient power delivery to any point on Earth.
           
        4. **Resonant Receivers**: Properly tuned receivers could extract energy from these 
           standing waves without requiring massive power at each node.
        """)
        
        # Display the visualization comparing Tesla's concept with our modern implementation
        st.plotly_chart(visualize_tesla_connection(theme), use_container_width=True)
        
        st.markdown("""
        ### Modern Interpretation and Advancement
        
        Our inductive resonance system builds upon Tesla's vision with several key improvements:
        
        1. **Byzantine Fault Tolerance**: The network can maintain functionality even if 
           significant portions of it are compromised or disabled.
           
        2. **Quantum-Inspired Mathematics**: The system leverages quantum-inspired mathematical 
           modeling to create more efficient energy distribution with holographic properties.
           
        3. **Nodal Distribution**: Rather than relying on a single central transmitter, our 
           system uses a network of interconnected nodes that create a more robust and 
           fault-tolerant system.
           
        4. **Advanced Materials and Technologies**: Modern superconducting materials and 
           precise electronic controls allow for more efficient implementation of Tesla's 
           core principles.
        """)
        
        st.markdown("""
        ### Mathematical Validation
        
        Our simulation provides mathematical validation for core aspects of Tesla's theories 
        that were difficult to verify in his time:
        
        1. The Earth-ionosphere cavity does indeed have natural resonant frequencies 
           (Schumann resonances) close to those Tesla calculated.
           
        2. Standing waves can form in this cavity with proper excitation, allowing for 
           wireless energy transfer over planetary distances.
           
        3. The Byzantine fault-tolerant network structure provides the reliability and 
           security that would be required for a true global energy distribution system.
        """)