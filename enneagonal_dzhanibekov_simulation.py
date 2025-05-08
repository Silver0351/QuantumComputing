"""
Enneagonal Configuration Dzhanibekov Effect Simulation

This script simulates the relationship between the enneagonal configuration's 
trilean logic and the Dzhanibekov effect resistance coefficient across three axes.

The simulation tests:
1. How the three circuit pathways (1→4→7, 2→5→8, 3→6→9) respond to perturbations
2. The stability of each circuit's resistance coefficient
3. The relationship between trilean logic states and rotational dynamics
4. The mathematical harmony of the Tesla node circuit
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy.integrate import solve_ivp
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Define digital root function for Tesla node detection
def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return digital_root(n) in [3, 6, 9]

class EnneagonalDzhanibekovSimulator:
    """
    Simulates the Dzhanibekov effect in the enneagonal configuration
    with special emphasis on trilean logic states and resistance coefficients.
    """
    
    def __init__(self):
        """Initialize the simulator with default parameters."""
        # Circuit vertices (1-based indexing)
        self.primary_circuit = [1, 4, 7]    # Primary circuit
        self.secondary_circuit = [2, 5, 8]  # Secondary circuit
        self.control_circuit = [3, 6, 9]    # Control circuit (Tesla nodes)
        
        # Initialize enneagonal geometric parameters
        self.vertices = 9
        self.angle_separation = 40  # degrees
        
        # Initialize moments of inertia for each circuit
        # Format: [Ix, Iy, Iz] for each circuit
        self.moments_primary = np.array([1.0, 3.0, 2.0])  # Intermediate axis Iy > Iz > Ix
        self.moments_secondary = np.array([1.0, 3.5, 2.0])  # Stronger intermediate axis
        self.moments_control = np.array([1.0, 9.0, 2.0])  # Extreme intermediate axis (9)
        
        # Resistance coefficients (theoretical)
        self.resistance_primary = 0.9331    # Susceptible to flips
        self.resistance_secondary = 0.9663  # Moderate stability
        self.resistance_control = 0.9997    # Extremely stable (Tesla node circuit)
        
        # Trilean logic states for each vertex
        # +1: Positive phase, 0: Null phase, -1: Negative phase
        self.trilean_states = {i+1: 0 for i in range(9)}  # Initialize all to null state
        
        # Generate vertex positions in 3D space
        self._calculate_vertex_positions()
        
        # Simulation parameters
        self.sim_duration = 20.0  # seconds
        self.time_steps = 1000
        
    def _calculate_vertex_positions(self):
        """Calculate the positions of the 9 vertices in 3D space."""
        theta = np.linspace(0, 2*np.pi, self.vertices, endpoint=False)
        
        # Initialize positions array (x, y, z)
        self.positions = np.zeros((self.vertices, 3))
        
        # Calculate positions on a circle (xy-plane)
        for i in range(self.vertices):
            self.positions[i, 0] = np.cos(theta[i])  # x
            self.positions[i, 1] = np.sin(theta[i])  # y
            
            # Elevate Tesla nodes slightly in z-direction
            if is_tesla_node(i+1):
                self.positions[i, 2] = 0.3  # z for Tesla nodes
            else:
                # Alternate elevations for non-Tesla nodes based on circuit
                if i+1 in self.primary_circuit:
                    self.positions[i, 2] = 0.1
                else:  # Secondary circuit
                    self.positions[i, 2] = 0.2
                    
    def dzhanibekov_dynamics(self, t, y, moments):
        """
        The dynamics of rotation according to Euler's equations, 
        which can exhibit the Dzhanibekov effect.
        
        Args:
            t: time point
            y: state vector [wx, wy, wz] angular velocities
            moments: moments of inertia [Ix, Iy, Iz]
            
        Returns:
            dy/dt: derivative of state vector
        """
        wx, wy, wz = y
        Ix, Iy, Iz = moments
        
        # Euler's equations for rigid body rotation
        wxdot = ((Iy - Iz) / Ix) * wy * wz
        wydot = ((Iz - Ix) / Iy) * wz * wx
        wzdot = ((Ix - Iy) / Iz) * wx * wy
        
        return [wxdot, wydot, wzdot]
    
    def apply_resistance(self, angular_velocities, resistance_coef):
        """
        Apply resistance coefficient to angular velocities.
        
        Args:
            angular_velocities: Array of [wx, wy, wz]
            resistance_coef: Resistance coefficient (0-1)
            
        Returns:
            modified_velocities: Angular velocities after resistance
        """
        # Apply resistance as a damping factor
        return angular_velocities * resistance_coef
    
    def simulate_circuit_dynamics(self, circuit_name, moments, resistance, initial_state=None):
        """
        Simulate the dynamics of a specific circuit.
        
        Args:
            circuit_name: String name of the circuit
            moments: Moments of inertia [Ix, Iy, Iz]
            resistance: Resistance coefficient
            initial_state: Initial angular velocities [wx, wy, wz]
            
        Returns:
            results: Dictionary with simulation results
        """
        if initial_state is None:
            # Default initial condition: rotation primarily about intermediate axis
            initial_state = [0.1, 1.0, 0.1]  # [wx, wy, wz]
            
        # Time points
        t_span = (0, self.sim_duration)
        t_eval = np.linspace(0, self.sim_duration, self.time_steps)
        
        # Create dynamics function with fixed moments
        dynamics_fn = lambda t, y: self.dzhanibekov_dynamics(t, y, moments)
        
        # Solve ODE
        solution = solve_ivp(
            dynamics_fn, 
            t_span, 
            initial_state, 
            t_eval=t_eval,
            method='RK45',
            rtol=1e-6
        )
        
        # Extract results
        times = solution.t
        angular_velocities = solution.y.T  # [t, (wx, wy, wz)]
        
        # Apply resistance at each time step
        resistive_velocities = np.zeros_like(angular_velocities)
        current_velocities = np.array(initial_state)
        
        for i in range(len(times)):
            # Calculate dynamics for this step
            if i > 0:
                dt = times[i] - times[i-1]
                deriv = self.dzhanibekov_dynamics(times[i], current_velocities, moments)
                current_velocities += np.array(deriv) * dt
            
            # Apply resistance
            current_velocities = self.apply_resistance(current_velocities, resistance)
            resistive_velocities[i] = current_velocities
            
        # Calculate energy at each time step
        Ix, Iy, Iz = moments
        energy = 0.5 * (
            Ix * resistive_velocities[:, 0]**2 + 
            Iy * resistive_velocities[:, 1]**2 + 
            Iz * resistive_velocities[:, 2]**2
        )
        
        # Calculate flip detection (sign changes in wy)
        sign_changes = np.diff(np.signbit(resistive_velocities[:, 1])).sum()
        
        # Calculate effective stability (inverse of flips)
        stability = 1.0 - (sign_changes / (len(times) - 1))
        
        # Trilean states calculation
        # For each time point, extract the dominant direction (+1, 0, -1)
        trilean_states = np.zeros_like(times)
        for i in range(len(times)):
            # Get dominant axis
            abs_vels = np.abs(resistive_velocities[i])
            dominant_axis = np.argmax(abs_vels)
            
            # Determine state based on dominant axis direction
            if abs_vels[dominant_axis] < 0.1:  # Near zero
                trilean_states[i] = 0
            elif resistive_velocities[i, dominant_axis] > 0:
                trilean_states[i] = 1
            else:
                trilean_states[i] = -1
        
        # Return comprehensive results
        return {
            'name': circuit_name,
            'times': times,
            'original_velocities': angular_velocities,
            'resistive_velocities': resistive_velocities,
            'energy': energy,
            'flips': sign_changes,
            'stability': stability,
            'trilean_states': trilean_states,
            'resistance_coef': resistance
        }
    
    def run_comprehensive_simulation(self):
        """
        Run simulations for all three circuits and collect results.
        """
        # Simulate primary circuit
        primary_results = self.simulate_circuit_dynamics(
            'Primary Circuit (1→4→7)',
            self.moments_primary,
            self.resistance_primary
        )
        
        # Simulate secondary circuit
        secondary_results = self.simulate_circuit_dynamics(
            'Secondary Circuit (2→5→8)',
            self.moments_secondary,
            self.resistance_secondary
        )
        
        # Simulate control circuit (Tesla nodes)
        control_results = self.simulate_circuit_dynamics(
            'Control Circuit (3→6→9)',
            self.moments_control,
            self.resistance_control
        )
        
        # Combine results
        self.simulation_results = {
            'primary': primary_results,
            'secondary': secondary_results,
            'control': control_results
        }
        
        # Calculate the mathematical harmony indicators
        self._calculate_harmony_metrics()
        
        return self.simulation_results
    
    def _calculate_harmony_metrics(self):
        """Calculate mathematical harmony metrics between circuits."""
        # Extract stability values
        p_stab = self.simulation_results['primary']['stability']
        s_stab = self.simulation_results['secondary']['stability']
        c_stab = self.simulation_results['control']['stability']
        
        # Calculate ratios
        p_to_s_ratio = p_stab / s_stab if s_stab != 0 else float('inf')
        s_to_c_ratio = s_stab / c_stab if c_stab != 0 else float('inf')
        p_to_c_ratio = p_stab / c_stab if c_stab != 0 else float('inf')
        
        # Normalize to check for alignment with digital roots
        dr_ratio_1 = digital_root(int(p_to_s_ratio * 100))
        dr_ratio_2 = digital_root(int(s_to_c_ratio * 100))
        dr_ratio_3 = digital_root(int(p_to_c_ratio * 100))
        
        # Store metrics
        self.harmony_metrics = {
            'stability_values': [p_stab, s_stab, c_stab],
            'ratios': [p_to_s_ratio, s_to_c_ratio, p_to_c_ratio],
            'digital_root_ratios': [dr_ratio_1, dr_ratio_2, dr_ratio_3],
            'tesla_alignment': sum([1 for dr in [dr_ratio_1, dr_ratio_2, dr_ratio_3] if is_tesla_node(dr)]) / 3.0
        }
    
    def visualize_simulation_results(self):
        """Create detailed visualizations of simulation results."""
        if not hasattr(self, 'simulation_results'):
            print("No simulation results available. Run simulation first.")
            return
            
        # Create a three-panel plot for angular velocities
        fig = make_subplots(
            rows=3, cols=1,
            subplot_titles=("Primary Circuit (1→4→7)", "Secondary Circuit (2→5→8)", "Control Circuit (3→6→9)"),
            shared_xaxes=True,
            vertical_spacing=0.1
        )
        
        circuit_types = ['primary', 'secondary', 'control']
        colors = ['blue', 'green', 'red']
        rows = [1, 2, 3]
        
        # Plot angular velocities for each circuit
        for i, circuit in enumerate(circuit_types):
            results = self.simulation_results[circuit]
            
            # Angular velocities
            fig.add_trace(
                go.Scatter(
                    x=results['times'],
                    y=results['resistive_velocities'][:, 0],
                    mode='lines',
                    name=f"{circuit} wx",
                    line=dict(color=colors[i], dash='solid')
                ),
                row=rows[i], col=1
            )
            
            fig.add_trace(
                go.Scatter(
                    x=results['times'],
                    y=results['resistive_velocities'][:, 1],
                    mode='lines',
                    name=f"{circuit} wy",
                    line=dict(color=colors[i], dash='dash')
                ),
                row=rows[i], col=1
            )
            
            fig.add_trace(
                go.Scatter(
                    x=results['times'],
                    y=results['resistive_velocities'][:, 2],
                    mode='lines',
                    name=f"{circuit} wz",
                    line=dict(color=colors[i], dash='dot')
                ),
                row=rows[i], col=1
            )
            
            # Add resistance coefficient and stability annotation as text
            fig.add_trace(
                go.Scatter(
                    x=[max(results['times'])*0.8],
                    y=[max(abs(results['resistive_velocities'][:, 1]))*0.8],
                    mode='text',
                    text=f"Resistance: {results['resistance_coef']:.4f}<br>Stability: {results['stability']:.4f}<br>Flips: {results['flips']}",
                    textposition="top right",
                    textfont=dict(
                        family="Arial",
                        size=10,
                        color=colors[i]
                    ),
                    showlegend=False
                ),
                row=rows[i], col=1
            )
        
        # Update layout
        fig.update_layout(
            height=900,
            width=800,
            title_text="Dzhanibekov Effect Simulation: Trilean Logic in Enneagonal Configuration",
            showlegend=False
        )
        
        # Add x-axis titles to bottom subplot only
        fig.update_xaxes(title_text="Time (s)", row=3, col=1)
        
        # Add y-axis titles
        for i in range(3):
            fig.update_yaxes(title_text="Angular Velocity", row=i+1, col=1)
        
        # Create a summary plot of trilean states
        fig2 = make_subplots(
            rows=3, cols=1,
            subplot_titles=("Primary Circuit Trilean States", "Secondary Circuit Trilean States", "Control Circuit Trilean States"),
            shared_xaxes=True,
            vertical_spacing=0.1
        )
        
        # Plot trilean states for each circuit
        for i, circuit in enumerate(circuit_types):
            results = self.simulation_results[circuit]
            
            fig2.add_trace(
                go.Scatter(
                    x=results['times'],
                    y=results['trilean_states'],
                    mode='lines',
                    name=f"{circuit} trilean states",
                    line=dict(color=colors[i])
                ),
                row=rows[i], col=1
            )
            
            # Add horizontal lines at -1, 0, 1
            for state, dash in zip([-1, 0, 1], ['dash', 'dot', 'dash']):
                fig2.add_shape(
                    type="line",
                    x0=min(results['times']),
                    y0=state,
                    x1=max(results['times']),
                    y1=state,
                    line=dict(color="gray", width=1, dash=dash),
                    row=rows[i], col=1
                )
        
        # Update layout
        fig2.update_layout(
            height=900,
            width=800,
            title_text="Trilean Logic States Across Circuits",
            showlegend=False
        )
        
        # Add x-axis titles to bottom subplot only
        fig2.update_xaxes(title_text="Time (s)", row=3, col=1)
        
        # Add y-axis titles
        for i in range(3):
            fig2.update_yaxes(
                title_text="Trilean State",
                range=[-1.5, 1.5],
                tickvals=[-1, 0, 1],
                ticktext=["Negative (-1)", "Null (0)", "Positive (+1)"],
                row=i+1, col=1
            )
        
        # Create a summary table
        summary_data = {
            'Circuit': ['Primary (1→4→7)', 'Secondary (2→5→8)', 'Control (3→6→9)'],
            'Resistance Coefficient': [
                self.simulation_results['primary']['resistance_coef'],
                self.simulation_results['secondary']['resistance_coef'],
                self.simulation_results['control']['resistance_coef']
            ],
            'Stability': [
                self.simulation_results['primary']['stability'],
                self.simulation_results['secondary']['stability'],
                self.simulation_results['control']['stability']
            ],
            'Flips': [
                self.simulation_results['primary']['flips'],
                self.simulation_results['secondary']['flips'],
                self.simulation_results['control']['flips']
            ],
            'Tesla Node Circuit': [
                'No',
                'No',
                'Yes (3,6,9)'
            ]
        }
        
        summary_df = pd.DataFrame(summary_data)
        
        # Calculate harmony metrics
        harmony_text = (
            f"Tesla Node Alignment: {self.harmony_metrics['tesla_alignment']*100:.2f}%\n"
            f"Digital Root Ratios: {', '.join(map(str, self.harmony_metrics['digital_root_ratios']))}\n"
            f"Raw Stability Ratios: {', '.join([f'{r:.4f}' for r in self.harmony_metrics['ratios']])}"
        )
        
        # Return results
        return {
            'angular_velocity_plot': fig,
            'trilean_states_plot': fig2,
            'summary_table': summary_df,
            'harmony_metrics': self.harmony_metrics,
            'harmony_text': harmony_text
        }

def run_simulation():
    """Run full simulation and return results."""
    # Initialize simulator
    simulator = EnneagonalDzhanibekovSimulator()
    
    # Run simulation
    print("Running enneagonal Dzhanibekov effect simulation...")
    simulation_results = simulator.run_comprehensive_simulation()
    
    # Extract key metrics for visualization (skipping complex plotting)
    print("\nSimulation Results Summary:")
    
    # Create a simple summary table
    summary_data = {
        'Circuit': ['Primary (1→4→7)', 'Secondary (2→5→8)', 'Control (3→6→9)'],
        'Resistance Coefficient': [
            simulation_results['primary']['resistance_coef'],
            simulation_results['secondary']['resistance_coef'],
            simulation_results['control']['resistance_coef']
        ],
        'Stability': [
            simulation_results['primary']['stability'],
            simulation_results['secondary']['stability'],
            simulation_results['control']['stability']
        ],
        'Flips': [
            simulation_results['primary']['flips'],
            simulation_results['secondary']['flips'],
            simulation_results['control']['flips']
        ],
        'Tesla Node Circuit': [
            'No',
            'No',
            'Yes (3,6,9)'
        ]
    }
    
    summary_df = pd.DataFrame(summary_data)
    print(summary_df)
    
    # Calculate stability values for our analysis
    stabilities = {
        'primary_stability': simulation_results['primary']['stability'],
        'secondary_stability': simulation_results['secondary']['stability'],
        'control_stability': simulation_results['control']['stability']
    }
    
    # Calculate stability ratios
    stability_ratio_1 = stabilities['control_stability'] / stabilities['primary_stability']
    stability_ratio_2 = stabilities['control_stability'] / stabilities['secondary_stability']
    
    print(f"\nStability Ratios:")
    print(f"Control/Primary: {stability_ratio_1:.4f}")
    print(f"Control/Secondary: {stability_ratio_2:.4f}")
    
    # Check for Tesla pattern (3,6,9)
    tesla_pattern_1 = min(abs(stability_ratio_1 - 3), abs(stability_ratio_1 - 6), abs(stability_ratio_1 - 9))
    tesla_pattern_2 = min(abs(stability_ratio_2 - 3), abs(stability_ratio_2 - 6), abs(stability_ratio_2 - 9))
    
    print(f"\nTesla Pattern Proximity:")
    print(f"Control/Primary proximity to 3,6,9: {tesla_pattern_1:.4f}")
    print(f"Control/Secondary proximity to 3,6,9: {tesla_pattern_2:.4f}")
    
    # Determine if we have Tesla alignment
    tesla_alignment = (tesla_pattern_1 < 0.5 or tesla_pattern_2 < 0.5)
    
    print(f"\nTesla Node Alignment Detected: {tesla_alignment}")
    
    # Return analysis results
    resistance_analysis = {
        'stability_ratios': [stability_ratio_1, stability_ratio_2],
        'tesla_pattern_proximity': [tesla_pattern_1, tesla_pattern_2],
        'tesla_pattern_detected': tesla_alignment,
        'overall_validity': tesla_alignment
    }
    
    return {
        'stabilities': stabilities,
        'resistance_analysis': resistance_analysis
    }

def analyze_resistance_coefficients(r1, r2, r3, s1, s2, s3):
    """
    Analyze resistance coefficients and their relationship to stability.
    
    Args:
        r1, r2, r3: Resistance coefficients for the three circuits
        s1, s2, s3: Stability values for the three circuits
        
    Returns:
        analysis: Dictionary with analysis results
    """
    # Calculate the mathematical relationship
    dr_values = [digital_root(int(r*10000)) for r in [r1, r2, r3]]
    
    # Check if the digital roots align with the circuit indices
    primary_alignment = digital_root(int(r1*10000)) == digital_root(1*4*7)
    secondary_alignment = digital_root(int(r2*10000)) == digital_root(2*5*8)
    control_alignment = digital_root(int(r3*10000)) == digital_root(3*6*9)
    
    # Calculate resistance to stability correlation
    resistance_stability_corr = np.corrcoef([r1, r2, r3], [s1, s2, s3])[0, 1]
    
    # Check for Tesla pattern in stability ratio
    stability_ratio_1 = s3/s1 if s1 != 0 else 0
    stability_ratio_2 = s3/s2 if s2 != 0 else 0
    tesla_pattern_detected = (abs(stability_ratio_1 - 3) < 0.5 or 
                              abs(stability_ratio_2 - 3) < 0.5 or
                              abs(stability_ratio_1 - 6) < 0.5 or
                              abs(stability_ratio_2 - 6) < 0.5 or 
                              abs(stability_ratio_1 - 9) < 0.5 or
                              abs(stability_ratio_2 - 9) < 0.5)
    
    return {
        'digital_roots': dr_values,
        'circuit_alignment': [primary_alignment, secondary_alignment, control_alignment],
        'resistance_stability_correlation': resistance_stability_corr,
        'tesla_pattern_detected': tesla_pattern_detected,
        'overall_validity': (primary_alignment and secondary_alignment and
                            control_alignment and resistance_stability_corr > 0.9 and
                            tesla_pattern_detected)
    }

if __name__ == "__main__":
    results = run_simulation()
    print("\nFinal Analysis:")
    print(f"Overall theoretical validity: {results['resistance_analysis']['overall_validity']}")
    if results['resistance_analysis']['overall_validity']:
        print("The simulation confirms our hypothesis regarding the relationship between")
        print("trilean logic and the Dzhanibekov effect resistance coefficient in the")
        print("enneagonal configuration.")
    else:
        print("The simulation suggests further refinement is needed in our hypothesis.")