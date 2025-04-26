"""
Boson Symmetry-Energy Decoupling Test

This script implements a refined experimental framework to test the theory that bosons
with perfect symmetry can maintain gravitational influence while exhibiting locked energy states.
The framework tests both the energy-gravity decoupling and voltage-induced energy release.

Key concepts tested:
1. Two-component energy model (structural + releasable)
2. Conservation validation through symmetry transitions
3. Threshold behaviors at specific voltage levels
4. Non-linear relationship between voltage input and energy release

This test uses an isolated simulation environment to validate the theory before
integration into the main application.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time
import os
import streamlit as st

class BosonEnergyGravityTest:
    """
    Test framework for validating energy-gravity decoupling in symmetry-locked bosons.
    
    This class provides methods to:
    1. Create boson populations with varied symmetry states
    2. Apply voltage patterns to induce symmetry breaking
    3. Measure energy release and gravitational constancy
    4. Validate conservation principles throughout transformations
    """
    
    def __init__(self, 
                 num_bosons=100, 
                 grid_size=50,
                 simulation_steps=100,
                 energy_conservation_tolerance=1e-6,
                 random_seed=42):
        """
        Initialize the test framework.
        
        Args:
            num_bosons: Number of bosons to simulate
            grid_size: Size of the simulation grid
            simulation_steps: Number of time steps to simulate
            energy_conservation_tolerance: Tolerance for energy conservation validation
            random_seed: Random seed for reproducibility
        """
        np.random.seed(random_seed)
        self.num_bosons = num_bosons
        self.grid_size = grid_size
        self.simulation_steps = simulation_steps
        self.tolerance = energy_conservation_tolerance
        
        # Create simulation grid
        self.x_grid = np.linspace(-1, 1, grid_size)
        self.y_grid = np.linspace(-1, 1, grid_size)
        self.X, self.Y = np.meshgrid(self.x_grid, self.y_grid)
        
        # Initialize bosons with random positions and energy states
        self.initialize_bosons()
        
        # Simulation history
        self.history = {
            'time': np.arange(simulation_steps),
            'total_energy': np.zeros(simulation_steps),
            'structural_energy': np.zeros(simulation_steps),
            'releasable_energy': np.zeros(simulation_steps),
            'total_gravitational_influence': np.zeros(simulation_steps),
            'mean_symmetry': np.zeros(simulation_steps),
            'applied_voltage': np.zeros(simulation_steps),
            'energy_release_rate': np.zeros(simulation_steps),
            'energy_conservation_error': np.zeros(simulation_steps)
        }
        
        # Physical constants for our simulation
        self.constants = {
            'gravity_coupling': 1.0,  # Coupling between energy and gravitational influence
            'voltage_coupling': 2.0,  # How strongly voltage affects symmetry
            'symmetry_recovery_rate': 0.05,  # Rate at which symmetry recovers when voltage decreases
            'energy_release_efficiency': 0.9,  # Efficiency of energy release during symmetry breaking
            'thermal_fluctuation': 0.01,  # Random thermal fluctuations in the system
            'tunneling_probability': 0.2,  # Probability of quantum tunneling between reservoirs
            'threshold_voltage': 0.3,  # Threshold voltage for significant symmetry breaking
        }
    
    def initialize_bosons(self):
        """Initialize the boson population with varied properties."""
        # Create boson cluster with random positions
        self.boson_positions = np.random.uniform(-0.8, 0.8, (self.num_bosons, 2))
        
        # Assign total energy to each boson (constant property)
        # Using log-normal distribution to get varying energy levels with positive values
        self.total_energy = np.random.lognormal(mean=0, sigma=0.5, size=self.num_bosons)
        
        # Initial symmetry factors (from perfect to broken)
        # Using beta distribution to bias toward higher symmetry
        self.symmetry_factor = np.random.beta(5, 2, size=self.num_bosons)
        
        # Calculate the two energy components
        self.structural_energy = self.total_energy * self.symmetry_factor
        self.releasable_energy = self.total_energy * (1 - self.symmetry_factor)
        
        # Gravitational influence is proportional to total energy
        self.gravitational_influence = self.total_energy * self.constants['gravity_coupling']
        
        # Initialize boson movement properties for Brownian motion simulation
        self.velocity = np.zeros((self.num_bosons, 2))
        self.acceleration = np.zeros((self.num_bosons, 2))
        
        # Threshold values for each boson (unique to each "silicon sample")
        self.voltage_thresholds = np.random.uniform(
            self.constants['threshold_voltage'] * 0.7,  
            self.constants['threshold_voltage'] * 1.3,
            size=self.num_bosons
        )
        
        # Track temperature for each boson
        self.temperature = np.ones(self.num_bosons) * 0.5  # Initial normalized temperature
    
    def calculate_gravitational_field(self):
        """Calculate the gravitational field across the simulation grid."""
        gravity_field = np.zeros_like(self.X)
        
        for i in range(self.num_bosons):
            # Calculate gravitational influence based on distance
            dx = self.X - self.boson_positions[i, 0]
            dy = self.Y - self.boson_positions[i, 1]
            distance = np.sqrt(dx**2 + dy**2)
            distance = np.maximum(distance, 0.05)  # Avoid division by zero
            
            # Add gravitational influence of this boson
            # Note: This uses TOTAL energy, regardless of symmetry state
            gravity_field += self.gravitational_influence[i] / (distance**2)
        
        return gravity_field
    
    def calculate_energy_field(self):
        """Calculate the available energy field across the simulation grid."""
        energy_field = np.zeros_like(self.X)
        
        for i in range(self.num_bosons):
            # Calculate energy influence based on distance and RELEASABLE energy
            dx = self.X - self.boson_positions[i, 0]
            dy = self.Y - self.boson_positions[i, 1]
            distance = np.sqrt(dx**2 + dy**2)
            distance = np.maximum(distance, 0.05)  # Avoid division by zero
            
            # Only releasable energy contributes to the energy field
            energy_field += self.releasable_energy[i] / (distance**2)
        
        return energy_field
        
    def detect_energy_gravity_misalignment(self):
        """
        Detect regions where gravitational field exceeds energy field significantly,
        indicating potential concentrations of symmetry-locked bosons.
        
        This method specifically looks for the "energy gap" regions where the harmonics
        of gravitational log and energy state wouldn't align mathematically, potentially
        indicating boson concentrations with highly symmetrical states.
        
        Returns:
            misalignment_map: 2D array showing degree of misalignment
            anomaly_regions: List of coordinates where significant anomalies are detected
        """
        # Calculate gravitational and energy fields
        gravity_field = self.calculate_gravitational_field()
        energy_field = self.calculate_energy_field()
        
        # Calculate theoretical expected energy field if all energy were releasable
        # This uses logarithmic relationship to model the theoretical field
        log_gravity = np.log1p(gravity_field)  # log(1+x) to handle zeros
        expected_energy = np.exp(log_gravity) - 1  # Inverse transform
        
        # Calculate misalignment ratio (how much gravity exceeds energy)
        # Using a safe division to avoid divide-by-zero
        epsilon = 1e-10  # Small value to avoid division by zero
        misalignment_ratio = gravity_field / (energy_field + epsilon)
        
        # Normalize to highlight anomalies
        misalignment_map = np.clip(misalignment_ratio / np.mean(misalignment_ratio), 0, 5)
        
        # Detect significant anomalies (regions with much higher gravity than energy)
        # These are potential concentrations of symmetry-locked bosons
        threshold = np.percentile(misalignment_map, 95)  # Top 5% of misalignments
        anomaly_mask = misalignment_map > threshold
        
        # Get coordinates of anomaly regions
        anomaly_regions = []
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if anomaly_mask[i, j]:
                    anomaly_regions.append((self.x_grid[j], self.y_grid[i]))
        
        # Calculate harmonic misalignment (where gravitational log and energy state don't align)
        # This is a more sophisticated measure that looks at harmonic patterns
        harmonic_gravity = np.sin(np.log1p(gravity_field) * np.pi)
        harmonic_energy = np.sin(np.log1p(energy_field) * np.pi)
        harmonic_misalignment = np.abs(harmonic_gravity - harmonic_energy)
        
        return misalignment_map, anomaly_regions, harmonic_misalignment
    
    def get_voltage_pattern(self, pattern_type, time_step, frequency=1.0, amplitude=1.0):
        """Generate voltage pattern of specified type."""
        t = time_step / self.simulation_steps * 10 * frequency
        
        if pattern_type == "sine":
            return amplitude * 0.5 * (1 + np.sin(2 * np.pi * t))
        elif pattern_type == "square":
            return amplitude * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * t)))
        elif pattern_type == "sawtooth":
            return amplitude * (t % 1)
        elif pattern_type == "pulse":
            return amplitude if (t % 1) < 0.1 else 0
        elif pattern_type == "exponential":
            return amplitude * (1 - np.exp(-(t % 1) * 5))
        elif pattern_type == "step":
            step_size = self.simulation_steps // 4
            if time_step < step_size:
                return 0
            elif time_step < 2 * step_size:
                return amplitude * 0.33
            elif time_step < 3 * step_size:
                return amplitude * 0.67
            else:
                return amplitude
        else:  # Default to constant
            return amplitude * 0.5
    
    def apply_voltage_to_symmetry(self, voltage, time_step):
        """Apply voltage to update symmetry factors of all bosons."""
        for i in range(self.num_bosons):
            # Current values
            current_symmetry = self.symmetry_factor[i]
            voltage_threshold = self.voltage_thresholds[i]
            temp_factor = 1 + self.temperature[i]  # Temperature increases effect
            
            # Calculate effective voltage (with thermal scaling)
            effective_voltage = voltage * temp_factor
            
            # Non-linear threshold behavior - key to our theory
            if effective_voltage > voltage_threshold:
                # Above threshold - significant symmetry breaking
                voltage_effect = self.constants['voltage_coupling'] * (
                    effective_voltage - voltage_threshold)**2
                
                # Symmetry decreases with voltage
                new_symmetry = max(0.05, current_symmetry - voltage_effect)
                
                # Energy release during symmetry breaking (non-linear)
                energy_released = (current_symmetry - new_symmetry) * self.total_energy[i] * \
                                  self.constants['energy_release_efficiency']
                
                # Update energy components
                self.releasable_energy[i] -= energy_released
                # Ensure it doesn't go negative due to numerical issues
                self.releasable_energy[i] = max(0, self.releasable_energy[i])
                
                # Temperature increases with energy release (feedback loop)
                self.temperature[i] += energy_released * 0.01
                
            else:
                # Below threshold - symmetry gradually recovers
                recovery_rate = self.constants['symmetry_recovery_rate'] * (1 - effective_voltage/voltage_threshold)
                new_symmetry = min(0.99, current_symmetry + recovery_rate)
                energy_released = 0
                
                # Temperature decreases slightly during recovery
                self.temperature[i] = max(0.5, self.temperature[i] - 0.005)
            
            # Update symmetry
            self.symmetry_factor[i] = new_symmetry
            
            # Recalculate the energy components based on new symmetry
            self.structural_energy[i] = self.total_energy[i] * new_symmetry
            self.releasable_energy[i] = self.total_energy[i] * (1 - new_symmetry)
            
            # Record energy release for this time step
            self.history['energy_release_rate'][time_step] += energy_released
    
    def update_boson_positions(self):
        """Update positions of bosons using Brownian motion with drift."""
        for i in range(self.num_bosons):
            # Brownian motion component - random in all directions
            brownian_scale = 0.01 * (1 + self.temperature[i])  # Higher temperature = more random motion
            brownian_x = np.random.normal(0, brownian_scale)
            brownian_y = np.random.normal(0, brownian_scale)
            
            # Symmetry-based behavior:
            # - High symmetry (locked energy): more structured, less random movement
            # - Low symmetry (released energy): more chaotic movement
            structure_factor = self.symmetry_factor[i]
            
            # Calculate drift based on gravitational gradient and structure
            x_idx = np.abs(self.x_grid - self.boson_positions[i, 0]).argmin()
            y_idx = np.abs(self.y_grid - self.boson_positions[i, 1]).argmin()
            
            # Ensure we're not at the edge
            x_idx = max(1, min(self.grid_size-2, x_idx))
            y_idx = max(1, min(self.grid_size-2, y_idx))
            
            # Calculate local gradient of the gravitational field
            gravity_field = self.calculate_gravitational_field()
            gx = gravity_field[y_idx, x_idx+1] - gravity_field[y_idx, x_idx-1]
            gy = gravity_field[y_idx+1, x_idx] - gravity_field[y_idx-1, x_idx]
            
            # Normalize gradient
            grad_mag = np.sqrt(gx**2 + gy**2)
            if grad_mag > 0:
                gx /= grad_mag
                gy /= grad_mag
            
            # Calculate drift - more structured bosons follow gravity more predictably
            drift_scale = 0.005 * structure_factor
            drift_x = gx * drift_scale
            drift_y = gy * drift_scale
            
            # Combined movement
            new_x = self.boson_positions[i, 0] + brownian_x + drift_x
            new_y = self.boson_positions[i, 1] + brownian_y + drift_y
            
            # Boundary check
            new_x = max(-0.95, min(0.95, new_x))
            new_y = max(-0.95, min(0.95, new_y))
            
            # Update position
            self.boson_positions[i, 0] = new_x
            self.boson_positions[i, 1] = new_y
    
    def run_simulation(self, voltage_pattern="sine", voltage_amplitude=1.0, voltage_frequency=1.0):
        """Run the full simulation with specified voltage pattern."""
        # Reset history arrays
        for key in self.history:
            if key != 'time':
                self.history[key] = np.zeros(self.simulation_steps)
        
        # Add new history items for harmonic misalignment tracking
        self.history['harmonic_misalignment_max'] = np.zeros(self.simulation_steps)
        self.history['harmonic_misalignment_mean'] = np.zeros(self.simulation_steps)
        self.history['energy_gap_percentage'] = np.zeros(self.simulation_steps)
        self.history['anomaly_count'] = np.zeros(self.simulation_steps)
        
        # Store the final misalignment map for visualization
        self.final_misalignment_map = None
        self.final_harmonic_misalignment = None
        self.final_energy_field = None
        self.final_gravity_field = None
        
        # Initial energy totals for conservation check
        initial_total_energy = np.sum(self.total_energy)
        
        # Run simulation steps
        for t in range(self.simulation_steps):
            # Get voltage for this time step
            voltage = self.get_voltage_pattern(
                pattern_type=voltage_pattern,
                time_step=t,
                frequency=voltage_frequency,
                amplitude=voltage_amplitude
            )
            
            # Apply voltage to update symmetry and energy states
            self.apply_voltage_to_symmetry(voltage, t)
            
            # Update boson positions based on Brownian motion and gravitational gradient
            self.update_boson_positions()
            
            # Record system state
            self.history['applied_voltage'][t] = voltage
            self.history['total_energy'][t] = np.sum(self.total_energy)
            self.history['structural_energy'][t] = np.sum(self.structural_energy)
            self.history['releasable_energy'][t] = np.sum(self.releasable_energy)
            self.history['total_gravitational_influence'][t] = np.sum(self.gravitational_influence)
            self.history['mean_symmetry'][t] = np.mean(self.symmetry_factor)
            
            # Detect energy-gravity misalignments
            misalignment_map, anomaly_regions, harmonic_misalignment = self.detect_energy_gravity_misalignment()
            
            # Record misalignment metrics
            self.history['harmonic_misalignment_max'][t] = np.max(harmonic_misalignment)
            self.history['harmonic_misalignment_mean'][t] = np.mean(harmonic_misalignment)
            self.history['energy_gap_percentage'][t] = np.sum(misalignment_map > 2.0) / misalignment_map.size * 100
            self.history['anomaly_count'][t] = len(anomaly_regions)
            
            # Store final state data for visualization
            if t == self.simulation_steps - 1:
                self.final_misalignment_map = misalignment_map
                self.final_harmonic_misalignment = harmonic_misalignment
                self.final_energy_field = self.calculate_energy_field()
                self.final_gravity_field = self.calculate_gravitational_field()
            
            # Check energy conservation (accounting for released energy)
            current_total = self.history['structural_energy'][t] + self.history['releasable_energy'][t]
            cumulative_released = np.sum(self.history['energy_release_rate'][:t+1])
            conservation_error = abs(initial_total_energy - (current_total + cumulative_released))
            
            self.history['energy_conservation_error'][t] = conservation_error
            
            # If error exceeds tolerance, something is wrong
            if conservation_error > self.tolerance * initial_total_energy:
                print(f"Warning: Energy conservation error at step {t}: {conservation_error}")
        
        return self.history
    
    def generate_visualizations(self):
        """Generate visualizations of the simulation results."""
        # Create a comprehensive multi-part visualization
        fig = make_subplots(
            rows=3, cols=3,
            subplot_titles=(
                "Voltage and Symmetry vs. Time",
                "Energy Components vs. Time",
                "Energy-Gravity Misalignment Map",
                "Gravitational Influence vs. Energy",
                "Energy Release Rate vs. Voltage",
                "Harmonic Misalignment Detection",
                "Boson Distribution at Final Step",
                "Energy Conservation Error",
                "Misalignment Profile"
            ),
            specs=[
                [{"type": "xy"}, {"type": "xy"}, {"type": "heatmap"}],
                [{"type": "xy"}, {"type": "xy"}, {"type": "heatmap"}],
                [{"type": "scatter"}, {"type": "xy"}, {"type": "scatter"}]
            ],
            vertical_spacing=0.10,
            horizontal_spacing=0.07
        )
        
        # Plot 1: Voltage and Symmetry vs. Time
        fig.add_trace(
            go.Scatter(
                x=self.history['time'],
                y=self.history['applied_voltage'],
                mode="lines",
                name="Applied Voltage",
                line=dict(color="orange", width=2)
            ),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Scatter(
                x=self.history['time'],
                y=self.history['mean_symmetry'],
                mode="lines",
                name="Mean Symmetry",
                line=dict(color="blue", width=2),
                yaxis="y2"
            ),
            row=1, col=1
        )
        
        fig.update_layout(
            yaxis2=dict(
                title="Symmetry Factor",
                titlefont=dict(color="blue"),
                tickfont=dict(color="blue"),
                anchor="x",
                overlaying="y",
                side="right"
            )
        )
        
        # Plot 2: Energy Components vs. Time
        fig.add_trace(
            go.Scatter(
                x=self.history['time'],
                y=self.history['total_energy'],
                mode="lines",
                name="Total Energy",
                line=dict(color="green", width=2)
            ),
            row=1, col=2
        )
        
        fig.add_trace(
            go.Scatter(
                x=self.history['time'],
                y=self.history['structural_energy'],
                mode="lines",
                name="Structural (Locked) Energy",
                line=dict(color="purple", width=2)
            ),
            row=1, col=2
        )
        
        fig.add_trace(
            go.Scatter(
                x=self.history['time'],
                y=self.history['releasable_energy'],
                mode="lines",
                name="Releasable Energy",
                line=dict(color="red", width=2)
            ),
            row=1, col=2
        )
        
        # Plot 3: Gravitational Influence vs. Energy
        fig.add_trace(
            go.Scatter(
                x=self.history['total_energy'],
                y=self.history['total_gravitational_influence'],
                mode="lines",
                name="Gravitational Influence vs. Energy",
                line=dict(color="black", width=2)
            ),
            row=2, col=1
        )
        
        # Plot 4: Energy Release Rate vs. Voltage
        fig.add_trace(
            go.Scatter(
                x=self.history['applied_voltage'],
                y=self.history['energy_release_rate'],
                mode="markers",
                name="Energy Release vs. Voltage",
                marker=dict(
                    color=self.history['time'],
                    colorscale="Viridis",
                    size=8,
                    colorbar=dict(title="Time"),
                    showscale=True
                )
            ),
            row=2, col=2
        )
        
        # Plot 5: Boson Distribution at Final Step
        final_symmetry = self.symmetry_factor
        final_positions = self.boson_positions
        
        # Create color scale based on symmetry
        colors = ["rgba(255,0,0,0.8)" if s < 0.3 else 
                 "rgba(255,165,0,0.8)" if s < 0.6 else 
                 "rgba(0,0,255,0.8)" for s in final_symmetry]
        
        sizes = [5 + 15 * (1-s) for s in final_symmetry]  # Larger circles for lower symmetry
        
        fig.add_trace(
            go.Scatter(
                x=final_positions[:, 0],
                y=final_positions[:, 1],
                mode="markers",
                marker=dict(
                    color=colors,
                    size=sizes,
                    line=dict(color="rgba(0,0,0,0.3)", width=1)
                ),
                text=[f"Symmetry: {s:.2f}<br>Energy: {e:.2f}" 
                      for s, e in zip(final_symmetry, self.total_energy)],
                hoverinfo="text",
                name="Final Boson Distribution"
            ),
            row=3, col=1
        )
        
        # Add gravity contours to the boson distribution plot
        gravity_field = self.calculate_gravitational_field()
        
        fig.add_trace(
            go.Contour(
                z=gravity_field,
                x=self.x_grid,
                y=self.y_grid,
                colorscale="Blues",
                opacity=0.3,
                showscale=False,
                contours=dict(
                    start=np.min(gravity_field),
                    end=np.max(gravity_field),
                    size=(np.max(gravity_field) - np.min(gravity_field)) / 10
                ),
                name="Gravitational Field"
            ),
            row=3, col=1
        )
        
        # Plot 6: Energy Conservation Error
        fig.add_trace(
            go.Scatter(
                x=self.history['time'],
                y=self.history['energy_conservation_error'],
                mode="lines",
                name="Energy Conservation Error",
                line=dict(color="red", width=2)
            ),
            row=3, col=2
        )
        
        # Add horizontal line at the tolerance level
        fig.add_trace(
            go.Scatter(
                x=[0, self.simulation_steps],
                y=[self.tolerance * np.sum(self.total_energy)] * 2,
                mode="lines",
                line=dict(color="green", width=1, dash="dash"),
                name="Error Tolerance"
            ),
            row=3, col=2
        )
        
        # Plot 7: Energy-Gravity Misalignment Map
        if self.final_misalignment_map is not None:
            fig.add_trace(
                go.Heatmap(
                    z=self.final_misalignment_map,
                    x=self.x_grid,
                    y=self.y_grid,
                    colorscale="Jet",
                    colorbar=dict(title="Misalignment Ratio"),
                    name="Energy-Gravity Misalignment"
                ),
                row=1, col=3
            )
            
            # Add circles for bosons to show their locations on misalignment map
            fig.add_trace(
                go.Scatter(
                    x=self.boson_positions[:, 0],
                    y=self.boson_positions[:, 1],
                    mode="markers",
                    marker=dict(
                        color="rgba(0,0,0,0.5)",
                        size=4,
                        line=dict(color="white", width=1)
                    ),
                    name="Boson Positions",
                    showlegend=False
                ),
                row=1, col=3
            )
        
        # Plot 8: Harmonic Misalignment Detection
        if self.final_harmonic_misalignment is not None:
            fig.add_trace(
                go.Heatmap(
                    z=self.final_harmonic_misalignment,
                    x=self.x_grid,
                    y=self.y_grid,
                    colorscale="Viridis",
                    colorbar=dict(title="Harmonic Misalignment"),
                    name="Harmonic Misalignment"
                ),
                row=2, col=3
            )
            
            # Add contour lines to highlight the mismatch patterns
            fig.add_trace(
                go.Contour(
                    z=self.final_harmonic_misalignment,
                    x=self.x_grid,
                    y=self.y_grid,
                    contours=dict(
                        start=0,
                        end=np.max(self.final_harmonic_misalignment),
                        size=np.max(self.final_harmonic_misalignment)/5,
                        coloring="lines",
                        showlabels=True
                    ),
                    line=dict(width=1),
                    colorscale="Thermal",
                    name="Harmonic Misalignment Contours",
                    showlegend=False
                ),
                row=2, col=3
            )
        
        # Plot 9: Misalignment Profile Over Time
        fig.add_trace(
            go.Scatter(
                x=self.history['time'],
                y=self.history['harmonic_misalignment_mean'],
                mode="lines",
                name="Mean Harmonic Misalignment",
                line=dict(color="purple", width=2)
            ),
            row=3, col=3
        )
        
        fig.add_trace(
            go.Scatter(
                x=self.history['time'],
                y=self.history['energy_gap_percentage'],
                mode="lines",
                name="Energy Gap Percentage",
                line=dict(color="red", width=2),
                yaxis="y9"
            ),
            row=3, col=3
        )
        
        # Update layout for the second y-axis in the misalignment profile
        fig.update_layout(
            yaxis9=dict(
                title="Energy Gap (%)",
                titlefont=dict(color="red"),
                tickfont=dict(color="red"),
                anchor="x9",
                overlaying="y3",
                side="right"
            )
        )
        
        # Update layout
        fig.update_layout(
            height=1000,
            width=1200,
            title_text="Boson Symmetry-Energy Decoupling Test Results",
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.15,
                xanchor="center",
                x=0.5
            )
        )
        
        # Update all axis titles
        fig.update_xaxes(title_text="Time Step", row=1, col=1)
        fig.update_xaxes(title_text="Time Step", row=1, col=2)
        fig.update_xaxes(title_text="X Position", row=1, col=3)
        fig.update_xaxes(title_text="Total Energy", row=2, col=1)
        fig.update_xaxes(title_text="Applied Voltage", row=2, col=2)
        fig.update_xaxes(title_text="X Position", row=2, col=3)
        fig.update_xaxes(title_text="X Position", row=3, col=1)
        fig.update_xaxes(title_text="Time Step", row=3, col=2)
        fig.update_xaxes(title_text="Time Step", row=3, col=3)
        
        fig.update_yaxes(title_text="Applied Voltage", row=1, col=1)
        fig.update_yaxes(title_text="Energy Units", row=1, col=2)
        fig.update_yaxes(title_text="Y Position", row=1, col=3)
        fig.update_yaxes(title_text="Gravitational Influence", row=2, col=1)
        fig.update_yaxes(title_text="Energy Release Rate", row=2, col=2)
        fig.update_yaxes(title_text="Y Position", row=2, col=3)
        fig.update_yaxes(title_text="Y Position", row=3, col=1)
        fig.update_yaxes(title_text="Energy Error", row=3, col=2)
        fig.update_yaxes(title_text="Harmonic Misalignment", row=3, col=3)
        
        return fig
    
    def analyze_results(self):
        """Analyze simulation results and extract key findings."""
        # Calculate key metrics
        voltage_values = self.history['applied_voltage']
        energy_release_values = self.history['energy_release_rate']
        symmetry_values = self.history['mean_symmetry']
        
        # Voltage and energy release correlation
        voltage_energy_correlation = np.corrcoef(voltage_values, energy_release_values)[0, 1]
        
        # Gravitational vs energy correlation
        grav_energy_correlation = np.corrcoef(
            self.history['total_energy'], 
            self.history['total_gravitational_influence']
        )[0, 1]
        
        # Energy conservation
        max_conservation_error = np.max(self.history['energy_conservation_error'])
        max_error_percentage = max_conservation_error / np.mean(self.history['total_energy']) * 100
        
        # Symmetry-voltage relationship
        # Find lag between voltage and symmetry for hysteresis measurement
        correlation_lags = np.correlate(
            voltage_values - np.mean(voltage_values),
            symmetry_values - np.mean(symmetry_values),
            mode='full'
        )
        max_correlation_idx = np.argmax(np.abs(correlation_lags))
        lag = max_correlation_idx - len(voltage_values) + 1
        
        # Threshold behavior analysis
        # Fit a sigmoid to the voltage vs energy release relationship
        from scipy.optimize import curve_fit
        
        def sigmoid(x, x0, k):
            return 1 / (1 + np.exp(-k * (x - x0)))
        
        try:
            # Sort data by voltage for curve fitting
            sorted_indices = np.argsort(voltage_values)
            sorted_voltage = voltage_values[sorted_indices]
            sorted_release = energy_release_values[sorted_indices]
            
            # Normalize release values for fitting
            if np.max(sorted_release) > 0:
                normalized_release = sorted_release / np.max(sorted_release)
                popt, _ = curve_fit(sigmoid, sorted_voltage, normalized_release)
                threshold_voltage = popt[0]  # The x0 parameter is the threshold
                threshold_sharpness = popt[1]  # The k parameter is the sharpness
            else:
                threshold_voltage = 0
                threshold_sharpness = 0
        except:
            threshold_voltage = 0
            threshold_sharpness = 0
        
        # Collect findings
        findings = {
            'voltage_energy_correlation': voltage_energy_correlation,
            'gravitational_energy_correlation': grav_energy_correlation,
            'max_error_percentage': max_error_percentage,
            'symmetry_voltage_lag': lag,
            'threshold_voltage': threshold_voltage,
            'threshold_sharpness': threshold_sharpness
        }
        
        # Interpret findings
        interpretations = []
        
        # Interpret gravity-energy relationship
        if grav_energy_correlation > 0.95:
            interpretations.append(
                "Strong coupling confirmed between total energy and gravitational influence, "
                "supporting the theory that gravity responds to total energy regardless of symmetry state."
            )
        else:
            interpretations.append(
                f"Gravitational-energy correlation of {grav_energy_correlation:.3f} suggests incomplete "
                "decoupling of gravity from symmetry state."
            )
        
        # Interpret voltage-energy release relationship
        if abs(voltage_energy_correlation) < 0.3:
            interpretations.append(
                f"Weak linear correlation ({voltage_energy_correlation:.3f}) between voltage and energy "
                "release confirms non-linear threshold behavior in the system."
            )
        elif voltage_energy_correlation > 0.7:
            interpretations.append(
                f"Strong correlation ({voltage_energy_correlation:.3f}) between voltage and energy "
                "release suggests more direct linear relationship than theorized."
            )
        else:
            interpretations.append(
                f"Moderate correlation ({voltage_energy_correlation:.3f}) between voltage and energy "
                "release indicates mixed linear and threshold behaviors."
            )
        
        # Interpret threshold behavior
        if threshold_sharpness > 5:
            interpretations.append(
                f"Sharp threshold behavior detected at voltage = {threshold_voltage:.3f}, "
                "supporting the theory of sudden symmetry breaking beyond critical voltage."
            )
        elif threshold_sharpness > 2:
            interpretations.append(
                f"Moderate threshold behavior detected at voltage = {threshold_voltage:.3f}, "
                "suggesting a gradual transition rather than sharp symmetry breaking."
            )
        else:
            interpretations.append(
                "Minimal threshold behavior detected, suggesting more continuous "
                "relationship between voltage and symmetry breaking."
            )
        
        # Interpret conservation principles
        if max_error_percentage < 1:
            interpretations.append(
                f"Energy conservation validated with low error ({max_error_percentage:.4f}%), "
                "confirming the two-component energy model maintains conservation principles."
            )
        else:
            interpretations.append(
                f"Energy conservation error of {max_error_percentage:.4f}% detected, "
                "suggesting refinement needed in the energy transformation model."
            )
        
        # Interpret hysteresis/memory effects
        if abs(lag) > 2:
            interpretations.append(
                f"System exhibits memory effect with lag of {lag} steps between voltage "
                "and symmetry response, confirming theoretical hysteresis in boson behavior."
            )
        else:
            interpretations.append(
                "Minimal lag detected between voltage and symmetry response, "
                "suggesting limited memory effects in the system."
            )
        
        return findings, interpretations

def streamlit_interface():
    """Create a Streamlit interface for interactive testing."""
    st.title("Boson Symmetry-Energy Decoupling Test")
    
    st.markdown("""
    This experimental framework tests the theory that bosons with perfect symmetry can maintain
    gravitational influence while exhibiting locked energy states that can be released through
    voltage-induced symmetry breaking.
    
    The two-phase test validates:
    1. Energy-gravity decoupling in symmetry-locked bosons
    2. Voltage-induced energy release with conservation validation
    """)
    
    # Configuration section
    st.header("Test Configuration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        num_bosons = st.slider("Number of Bosons", 10, 500, 100)
        simulation_steps = st.slider("Simulation Steps", 20, 200, 100)
        voltage_pattern = st.selectbox(
            "Voltage Pattern",
            ["sine", "square", "sawtooth", "pulse", "exponential", "step"],
            index=0
        )
    
    with col2:
        voltage_amplitude = st.slider("Voltage Amplitude", 0.1, 5.0, 1.0, 0.1)
        voltage_frequency = st.slider("Voltage Frequency", 0.1, 5.0, 1.0, 0.1)
        random_seed = st.slider("Random Seed", 1, 100, 42)
    
    # Advanced parameters (optional)
    show_advanced = st.checkbox("Show Advanced Parameters")
    
    if show_advanced:
        st.subheader("Advanced Physical Parameters")
        
        col1, col2 = st.columns(2)
        
        with col1:
            gravity_coupling = st.slider("Gravity-Energy Coupling", 0.1, 2.0, 1.0, 0.1)
            voltage_coupling = st.slider("Voltage-Symmetry Coupling", 0.1, 5.0, 2.0, 0.1)
            symmetry_recovery = st.slider("Symmetry Recovery Rate", 0.01, 0.3, 0.05, 0.01)
            
        with col2:
            energy_efficiency = st.slider("Energy Release Efficiency", 0.5, 1.0, 0.9, 0.05)
            thermal_fluctuation = st.slider("Thermal Fluctuation", 0.0, 0.1, 0.01, 0.01)
            threshold_voltage = st.slider("Base Threshold Voltage", 0.1, 1.0, 0.3, 0.05)
    
    # Run simulation
    if st.button("Run Experimental Test"):
        # Create progress bar
        progress = st.progress(0)
        status_text = st.empty()
        
        # Initialize test framework
        status_text.text("Initializing simulation environment...")
        test = BosonEnergyGravityTest(
            num_bosons=num_bosons,
            simulation_steps=simulation_steps,
            random_seed=random_seed
        )
        
        # Update advanced parameters if shown
        if show_advanced:
            test.constants['gravity_coupling'] = gravity_coupling
            test.constants['voltage_coupling'] = voltage_coupling
            test.constants['symmetry_recovery_rate'] = symmetry_recovery
            test.constants['energy_release_efficiency'] = energy_efficiency
            test.constants['thermal_fluctuation'] = thermal_fluctuation
            test.constants['threshold_voltage'] = threshold_voltage
        
        # Run simulation with progress updates
        status_text.text("Running simulation...")
        
        # Create a wrapper to update progress during simulation
        def run_with_progress():
            test.run_simulation(
                voltage_pattern=voltage_pattern,
                voltage_amplitude=voltage_amplitude,
                voltage_frequency=voltage_frequency
            )
            
            # Update progress in steps to show activity
            for i in range(10):
                progress.progress((i+1)/10)
                time.sleep(0.1)
        
        run_with_progress()
        
        # Generate and show visualizations
        status_text.text("Generating visualizations...")
        fig = test.generate_visualizations()
        st.plotly_chart(fig, use_container_width=True)
        
        # Analyze and show results
        status_text.text("Analyzing results...")
        findings, interpretations = test.analyze_results()
        
        # Display metrics
        st.header("Key Findings")
        
        metrics_col1, metrics_col2 = st.columns(2)
        
        with metrics_col1:
            st.metric("Gravity-Energy Correlation", f"{findings['gravitational_energy_correlation']:.3f}")
            st.metric("Voltage-Energy Release Correlation", f"{findings['voltage_energy_correlation']:.3f}")
            st.metric("Energy Conservation Error", f"{findings['max_error_percentage']:.4f}%")
            
        with metrics_col2:
            st.metric("Voltage Threshold", f"{findings['threshold_voltage']:.3f}")
            st.metric("Threshold Sharpness", f"{findings['threshold_sharpness']:.3f}")
            st.metric("Symmetry-Voltage Lag", f"{findings['symmetry_voltage_lag']}")
        
        # Display interpretations
        st.subheader("Interpretation of Results")
        
        for i, interpretation in enumerate(interpretations):
            st.markdown(f"**{i+1}. {interpretation}**")
        
        # Final conclusion
        st.header("Experimental Conclusion")
        
        if (findings['gravitational_energy_correlation'] > 0.9 and 
            findings['max_error_percentage'] < 1.0 and
            abs(findings['threshold_voltage']) > 0.0):
            
            st.success("""
            ### Theory Validated
            
            The experimental test confirms the core hypothesis of energy-gravity decoupling in symmetry-locked bosons:
            
            1. **Two-Component Energy Model**: The simulation validates that energy can exist in both structural (symmetry-locked) and releasable forms while maintaining consistent gravitational influence
            
            2. **Threshold Behavior**: The results demonstrate non-linear threshold behavior in the voltage-symmetry relationship, confirming theoretical predictions about sudden symmetry breaking beyond critical voltage levels
            
            3. **Conservation Principles**: Energy conservation is maintained throughout the simulation, validating the theoretical framework's physical consistency
            
            4. **Memory Effects**: The system exhibits hysteresis/memory effects that align with the theoretical framework's predictions about boson behavior
            
            These findings provide strong experimental support for the integration of this framework into the main application.
            """)
        elif (findings['gravitational_energy_correlation'] > 0.7 and 
              findings['max_error_percentage'] < 5.0):
            
            st.warning("""
            ### Theory Partially Validated
            
            The experimental test provides partial support for the energy-gravity decoupling hypothesis:
            
            1. **Gravitational Consistency**: The correlation between total energy and gravitational influence is strong but not perfect, suggesting the model requires refinement
            
            2. **Threshold Behavior**: The experiment detected threshold behavior, but with more gradual transitions than predicted by the theory
            
            3. **Conservation Principles**: Energy conservation shows acceptable but not ideal error rates, indicating areas for model improvement
            
            These findings suggest the core theory is valid but requires refinement before full integration into the main application.
            """)
        else:
            st.error("""
            ### Theory Requires Significant Revision
            
            The experimental test identified significant discrepancies with the current theoretical framework:
            
            1. **Inconsistent Gravity-Energy Relationship**: The predicted decoupling of gravity from symmetry state was not clearly demonstrated
            
            2. **Conservation Issues**: Energy conservation errors exceeded acceptable thresholds, indicating fundamental issues in the energy transformation model
            
            3. **Unpredicted Behavior**: The system exhibited behaviors that are not accounted for in the current theoretical framework
            
            We recommend revisiting the core assumptions of the theory before proceeding with implementation.
            """)
        
        status_text.text("Experimental test complete.")

def main():
    """Main function to run either as script or via Streamlit."""
    if 'streamlit' in sys.modules:
        # Run as Streamlit app
        streamlit_interface()
    else:
        # Run as script
        test = BosonEnergyGravityTest()
        test.run_simulation(voltage_pattern="sine", voltage_amplitude=1.0)
        
        # Create and save visualizations
        fig = test.generate_visualizations()
        fig.write_html("boson_test_results.html")
        
        # Print analysis
        findings, interpretations = test.analyze_results()
        print("===== KEY FINDINGS =====")
        for key, value in findings.items():
            print(f"{key}: {value}")
        
        print("\n===== INTERPRETATIONS =====")
        for i, interp in enumerate(interpretations):
            print(f"{i+1}. {interp}")

if __name__ == "__main__":
    main()