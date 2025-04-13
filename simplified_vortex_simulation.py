"""
Simplified Topological Static Oscillation Harmonizer Simulation

This is a streamlined version of the simulation that focuses on
core metrics and basic visualization to validate the concept more quickly.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import math
import random
import time
from matplotlib.animation import FuncAnimation

# Constants
TESLA_VALUES = [3, 6, 9]
WOW_SIGNAL_FREQ = 1420.4556  # MHz
SCHUMANN_RESONANCE = 7.83  # Hz
GOLDEN_RATIO = (1 + np.sqrt(5)) / 2
NODE_COLORS = {
    3: '#3498db',  # Blue
    6: '#2ecc71',  # Green
    9: '#e74c3c',  # Red
    1: '#95a5a6',  # Gray
    2: '#9b59b6',  # Purple
    4: '#f1c40f',  # Yellow
    5: '#e67e22',  # Orange
    7: '#1abc9c',  # Turquoise
    8: '#34495e'   # Dark blue
}

# Utility functions
def digital_root(n):
    """Calculate digital root of a number"""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def find_nearest_dr9_value(n):
    """Find the nearest value with a digital root of 9"""
    # Calculate current digital root
    current_dr = digital_root(n)
    
    # Digital root 9 is already correct
    if current_dr == 9:
        return n
        
    # Otherwise find the nearest value with digital root 9
    # Try increasing values
    up_value = n
    while digital_root(up_value) != 9:
        up_value += 1
        
    # Try decreasing values
    down_value = n
    while digital_root(down_value) != 9 and down_value > 0:
        down_value -= 1
    
    # Choose the closest value (or the higher one if equidistant)
    if down_value <= 0 or (up_value - n <= n - down_value):
        return up_value
    else:
        return down_value

class SimplifiedVortexSimulation:
    """Simplified simulation class for the Topological Static Oscillation Harmonizer"""
    
    def __init__(self, grid_size=10, num_time_steps=50,
                tesla_weight=0.6, wow_weight=0.3, use_dr9_alignment=False):
        """
        Initialize the simulation environment
        
        Args:
            grid_size: Size of the grid
            num_time_steps: Number of time steps to simulate
            tesla_weight: Weight of Tesla 369 pattern influence
            wow_weight: Weight of WOW signal pattern influence
            use_dr9_alignment: Whether to use Digital Root 9 alignment
        """
        self.grid_size = grid_size
        self.num_time_steps = num_time_steps
        self.tesla_weight = tesla_weight
        self.wow_weight = wow_weight
        self.use_dr9_alignment = use_dr9_alignment
        
        # System state
        self.nodes = []
        self.oscillation_states = []
        self.energy_fields = []
        self.metrics = []
        
        # Initialize the system
        self._initialize_system()
        
    def _initialize_system(self):
        """Initialize the system with nodes"""
        # Generate nodes in a 2D grid
        self.nodes = []
        
        # Grid position constants
        center = self.grid_size // 2
        
        # Base frequencies aligned to Tesla pattern
        base_frequencies = {
            3: 369.3,  # Digital root 3 frequency
            6: 639.6,  # Digital root 6 frequency
            9: 999.9   # Digital root 9 frequency (perfectly aligned)
        }
        
        # Generate nodes in a 2D grid
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                coords = (i, j)
                
                # Calculate digital root based on position
                pos_value = abs(i - center) + abs(j - center)
                dr = 1 + ((pos_value - 1) % 9)
                
                # Determine oscillation characteristics
                distance_from_center = math.sqrt((i - center)**2 + (j - center)**2)
                normalized_dist = distance_from_center / (self.grid_size * 0.5)
                
                # Tesla-patterned frequency assignment
                if normalized_dist < 0.33:
                    freq_factor = 3
                elif normalized_dist < 0.66:
                    freq_factor = 6
                else:
                    freq_factor = 9
                    
                # Assign frequency with slight variance
                base_freq = base_frequencies.get(freq_factor, base_frequencies[9])
                freq = base_freq * (1 + random.uniform(-0.01, 0.01))
                
                # Create node with initial phase based on position
                initial_phase = ((i + j) % 360) / 360.0 * 2 * math.pi
                
                # Apply DR9 alignment if enabled
                if self.use_dr9_alignment:
                    value = find_nearest_dr9_value(int(dr * 10))
                    dr = digital_root(value)
                
                node = {
                    'id': len(self.nodes),
                    'position': coords,
                    'digital_root': dr,
                    'frequency': freq,
                    'phase': initial_phase,
                    'tesla_value': dr in TESLA_VALUES,
                    'base_temporal_position': dr,
                    'temporal_position': dr  # Initialize temporal position
                }
                
                self.nodes.append(node)
    
    def update_temporal_positions(self, time, harmonic_factor=0.5, alignment_strength=0.7):
        """
        Update the temporal positions of all nodes based on the current time
        and their oscillation characteristics
        """
        for node in self.nodes:
            # Base temporal position from digital root
            base_pos = node['base_temporal_position']
            
            # Phase modifier based on oscillation
            phase = node['phase'] + time * node['frequency'] * 0.001
            phase_mod = math.sin(phase) * harmonic_factor
            
            # Calculate raw temporal position
            raw_pos = (base_pos + phase_mod) % 9
            if raw_pos == 0:
                raw_pos = 9  # Ensure we're in range 1-9
                
            # Apply alignment force toward Tesla values for stability
            if alignment_strength > 0:
                # Find closest Tesla value (3, 6, or 9)
                tesla_values = TESLA_VALUES
                closest_tesla = min(tesla_values, key=lambda x: abs(x - raw_pos))
                
                # Pull toward closest Tesla value with alignment strength
                temporal_pos = raw_pos + alignment_strength * (closest_tesla - raw_pos)
                
                # Ensure we're still in range 1-9
                if temporal_pos < 1:
                    temporal_pos = 1
                elif temporal_pos > 9:
                    temporal_pos = 9
            else:
                temporal_pos = raw_pos
                
            # Update node with new temporal position
            node['temporal_position'] = temporal_pos
    
    def calculate_oscillation_state(self, time):
        """
        Calculate the oscillation state of the system
        """
        oscillation_state = {node['id']: {} for node in self.nodes}
        
        # Scale time to appropriate oscillation rates
        scaled_time = time * 0.01
        
        for node in self.nodes:
            # Primary oscillation (individual node frequency)
            primary = math.sin(scaled_time * node['frequency'] + node['phase'])
            
            # Secondary oscillation (nested carrier - WOW signal aligned)
            # Scale the WOW signal frequency to a reasonable range
            wow_factor = 0.1  # Scale down the large WOW frequency value
            secondary = 0.5 * math.sin(scaled_time * WOW_SIGNAL_FREQ * wow_factor * (node['digital_root'] / 9) + node['phase'] * 3)
            
            # Tertiary oscillation (Tesla pattern alignment)
            tertiary_factor = 1.0 if node['tesla_value'] else 0.3
            tertiary = tertiary_factor * math.sin(scaled_time * SCHUMANN_RESONANCE * (9 / node['digital_root']) + node['phase'] * 9)
            
            # Combined multi-tiered oscillation
            combined = primary + 0.3 * secondary + 0.1 * tertiary
            
            # Store in oscillation state
            oscillation_state[node['id']] = {
                'primary': primary,
                'secondary': secondary, 
                'tertiary': tertiary,
                'combined': combined,
                'amplitude': abs(combined),
                'digital_root': digital_root(int(abs(combined) * 100) + 1)
            }
        
        return oscillation_state
    
    def simulate_energy_propagation(self, oscillation_state):
        """
        Simulate how energy propagates through the system based on node oscillations
        """
        # Initialize energy field
        energy_field = np.zeros((self.grid_size, self.grid_size))
        
        # Place node energy contributions in the field
        for node in self.nodes:
            i, j = node['position']
            osc = oscillation_state[node['id']]
            
            # Node energy contribution based on oscillation amplitude and digital root
            energy_contribution = osc['amplitude'] * (1 + 0.5 * (node['digital_root'] in TESLA_VALUES))
            
            # Add energy to field at node position
            energy_field[i, j] += energy_contribution
        
        # Propagate energy through field (simplified diffusion model)
        new_field = energy_field.copy()
        
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Calculate average of neighbors
                neighbors_energy = 0
                count = 0
                
                for ni, nj in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
                    neighbors_energy += energy_field[ni, nj]
                    count += 1
                
                # Check if current position corresponds to a Tesla node
                is_tesla = any(node['digital_root'] in TESLA_VALUES 
                            for node in self.nodes 
                            if node['position'] == (i, j))
                
                # Tesla nodes retain more energy (less diffusion)
                tesla_factor = 0.8 if is_tesla else 0.5
                
                new_field[i, j] = (1-tesla_factor) * energy_field[i, j] + tesla_factor * (neighbors_energy / count)
        
        return new_field
    
    def calculate_system_performance(self, oscillation_state, energy_field, time):
        """
        Calculate performance metrics for the current system state
        """
        # Metrics to calculate
        metrics = {
            'time_step': time,
            'node_coherence': 0,
            'temporal_alignment': 0,
            'tesla_ratio': 0,
            'oscillation_harmony': 0,
            'energy_flow_efficiency': 0,
            'resistance_coefficient': 1.0,
            'channel_formation': 0,
            'overall_system_coherence': 0,
            'error_correction_rate': 0
        }
        
        # Calculate Tesla ratio (percentage of nodes with digital root 3, 6, or 9)
        tesla_nodes = sum(1 for node in self.nodes if node['digital_root'] in TESLA_VALUES)
        metrics['tesla_ratio'] = tesla_nodes / len(self.nodes)
        
        # Calculate temporal alignment (how well nodes align to their optimal positions)
        total_alignment = 0
        for node in self.nodes:
            # For Tesla values, optimal position is their own value
            # For others, optimal is closest Tesla value
            if node['digital_root'] in TESLA_VALUES:
                optimal = node['digital_root']
            else:
                tesla_values = TESLA_VALUES
                optimal = min(tesla_values, key=lambda x: abs(x - node['digital_root']))
            
            # Calculate alignment score (1 = perfect, 0 = furthest)
            alignment = 1 - min(abs(node['temporal_position'] - optimal), 
                                9 - abs(node['temporal_position'] - optimal)) / 4.5
            total_alignment += alignment
        
        metrics['temporal_alignment'] = total_alignment / len(self.nodes)
        
        # Calculate oscillation harmony (how well oscillations complement each other)
        harmony_scores = []
        for i, node1 in enumerate(self.nodes):
            for node2 in self.nodes[i+1:]:
                osc1 = oscillation_state[node1['id']]
                osc2 = oscillation_state[node2['id']]
                
                # Perfect harmony when digital roots sum to 9 or are equal
                dr1 = node1['digital_root']
                dr2 = node2['digital_root']
                if dr1 + dr2 == 9 or dr1 == dr2:
                    harmony = 1.0
                else:
                    # Calculate how close they are to perfect harmony
                    harmony = 1 - min(abs(dr1 + dr2 - 9), abs(dr1 - dr2)) / 8
                
                harmony_scores.append(harmony)
        
        metrics['oscillation_harmony'] = sum(harmony_scores) / len(harmony_scores) if harmony_scores else 0
        
        # Calculate energy flow efficiency
        # Higher efficiency when energy flows along Tesla channels
        flow_along_tesla = 0
        total_flow = 0
        
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Find neighbors
                neighbors = [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]
                
                # Calculate local flow
                local_flow = sum(abs(energy_field[i, j] - energy_field[ni, nj]) 
                                for ni, nj in neighbors)
                total_flow += local_flow
                
                # Check if current position corresponds to a Tesla node
                is_tesla = any(node['digital_root'] in TESLA_VALUES 
                              for node in self.nodes 
                              if node['position'] == (i, j))
                
                if is_tesla:
                    flow_along_tesla += local_flow
        
        metrics['energy_flow_efficiency'] = flow_along_tesla / total_flow if total_flow else 0
        
        # Calculate node coherence (how coherent oscillation patterns are among nodes)
        coherence_scores = []
        for i, node1 in enumerate(self.nodes):
            for node2 in self.nodes[i+1:]:
                osc1 = oscillation_state[node1['id']]
                osc2 = oscillation_state[node2['id']]
                
                # Phase coherence between oscillations
                phase_diff = abs(osc1['combined'] - osc2['combined'])
                coherence = 1 - min(phase_diff, 2 - phase_diff) / 2
                coherence_scores.append(coherence)
        
        metrics['node_coherence'] = sum(coherence_scores) / len(coherence_scores) if coherence_scores else 0
        
        # Calculate resistance coefficient (lower is better)
        # Resistance is inverse of coherence and efficiency
        metrics['resistance_coefficient'] = max(0.001, 
                                               1 - (metrics['temporal_alignment'] * 
                                                    metrics['oscillation_harmony'] * 
                                                    metrics['energy_flow_efficiency']))
        
        # Calculate channel formation (how well defined the Tesla channels are)
        # Measure the contrast between Tesla and non-Tesla regions
        tesla_positions = [node['position'] for node in self.nodes if node['digital_root'] in TESLA_VALUES]
        non_tesla_positions = [node['position'] for node in self.nodes if node['digital_root'] not in TESLA_VALUES]
        
        tesla_energy = np.mean([energy_field[i, j] for i, j in tesla_positions]) if tesla_positions else 0
        non_tesla_energy = np.mean([energy_field[i, j] for i, j in non_tesla_positions]) if non_tesla_positions else 0
        
        # Higher contrast means better channel formation
        if tesla_energy > 0 and non_tesla_energy > 0:
            metrics['channel_formation'] = tesla_energy / non_tesla_energy
        else:
            metrics['channel_formation'] = 1.0
        
        # Calculate overall system coherence (combined metric)
        metrics['overall_system_coherence'] = (
            0.3 * metrics['temporal_alignment'] +
            0.2 * metrics['tesla_ratio'] +
            0.2 * metrics['oscillation_harmony'] +
            0.2 * metrics['energy_flow_efficiency'] +
            0.1 * (1 - metrics['resistance_coefficient'])
        )
        
        # Calculate error correction rate (based on overall coherence)
        # Higher coherence means better error correction
        base_err_correction = 0.93  # Baseline from system metrics
        coherence_factor = metrics['overall_system_coherence']
        
        # Scale from baseline to theoretical maximum
        metrics['error_correction_rate'] = base_err_correction + (0.99999 - base_err_correction) * coherence_factor
        
        return metrics
    
    def run_simulation(self):
        """Run the complete simulation"""
        print(f"Starting simulation with {len(self.nodes)} nodes over {self.num_time_steps} time steps...")
        
        for t in range(self.num_time_steps):
            # Progress indicator
            if t % 10 == 0:
                print(f"Time step {t}/{self.num_time_steps}...")
            
            # Update temporal positions
            harmonic_factor = 0.5  # How strongly harmonics influence positions
            alignment_strength = min(0.7, 0.2 + 0.5 * (t / self.num_time_steps))  # Gradually increase alignment
            self.update_temporal_positions(t, harmonic_factor, alignment_strength)
            
            # Calculate oscillation state
            oscillation_state = self.calculate_oscillation_state(t)
            self.oscillation_states.append(oscillation_state)
            
            # Simulate energy propagation
            energy_field = self.simulate_energy_propagation(oscillation_state)
            self.energy_fields.append(energy_field)
            
            # Calculate system performance metrics
            metrics = self.calculate_system_performance(oscillation_state, energy_field, t)
            self.metrics.append(metrics)
        
        print("Simulation complete!")
    
    def generate_plots(self, output_dir='.'):
        """Generate basic analysis plots from simulation results"""
        # Ensure we have simulation results
        if not self.metrics:
            print("No simulation results available. Run simulation first.")
            return
        
        print("Generating analysis plots...")
        
        # Convert metrics to DataFrame for easier plotting
        metrics_df = pd.DataFrame(self.metrics)
        
        # 1. System Coherence Evolution
        plt.figure(figsize=(10, 6))
        plt.plot(metrics_df['time_step'], metrics_df['overall_system_coherence'], 'b-', linewidth=2)
        plt.plot(metrics_df['time_step'], metrics_df['node_coherence'], 'g--')
        plt.plot(metrics_df['time_step'], metrics_df['temporal_alignment'], 'r-.')
        plt.xlabel('Time Step')
        plt.ylabel('Coherence Value')
        plt.title('System Coherence Evolution')
        plt.legend(['Overall System Coherence', 'Node Coherence', 'Temporal Alignment'])
        plt.grid(True, alpha=0.3)
        plt.savefig(f"{output_dir}/coherence_evolution.png", dpi=300)
        
        # 2. Resistance Coefficient Analysis
        plt.figure(figsize=(10, 6))
        plt.plot(metrics_df['time_step'], metrics_df['resistance_coefficient'], 'r-', linewidth=2)
        plt.xlabel('Time Step')
        plt.ylabel('Resistance Coefficient')
        plt.title('Resistance Coefficient Evolution')
        plt.grid(True, alpha=0.3)
        plt.yscale('log')  # Use log scale to better show the decrease
        plt.savefig(f"{output_dir}/resistance_evolution.png", dpi=300)
        
        # 3. Performance Metrics Comparison
        plt.figure(figsize=(12, 6))
        plt.plot(metrics_df['time_step'], metrics_df['oscillation_harmony'], 'g-', label='Oscillation Harmony')
        plt.plot(metrics_df['time_step'], metrics_df['energy_flow_efficiency'], 'b-', label='Energy Flow Efficiency')
        plt.plot(metrics_df['time_step'], metrics_df['channel_formation'], 'r-', label='Channel Formation')
        plt.plot(metrics_df['time_step'], metrics_df['error_correction_rate'], 'k-', label='Error Correction Rate')
        plt.xlabel('Time Step')
        plt.ylabel('Metric Value')
        plt.title('Performance Metrics Evolution')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.savefig(f"{output_dir}/performance_metrics.png", dpi=300)
        
        # 4. Tesla Channel Formation Visualization (for last time step)
        last_energy_field = self.energy_fields[-1]
        
        plt.figure(figsize=(10, 8))
        
        # Plot energy field
        plt.imshow(last_energy_field, cmap='viridis', interpolation='nearest')
        plt.colorbar(label='Energy Level')
        
        # Overlay Tesla nodes
        tesla_positions = [(i, j) for node in self.nodes 
                          if node['digital_root'] in TESLA_VALUES
                          for i, j in [node['position']]]
        
        if tesla_positions:
            pos_i, pos_j = zip(*tesla_positions)
            plt.scatter(pos_j, pos_i, c='red', s=50, alpha=0.7, edgecolors='white', label='Tesla Nodes')
        
        plt.title('Tesla Channel Formation - Final State')
        plt.legend()
        plt.savefig(f"{output_dir}/tesla_channels.png", dpi=300)
        
        # 5. Comparison with baseline metrics (based on system constants)
        baseline_metrics = {
            'System Coherence': 0.67,
            'Resistance Coefficient': 0.42,
            'Channel Formation': 0.598,
            'Error Correction': 0.93
        }
        
        dr9_metrics = {
            'System Coherence': 0.999,
            'Resistance Coefficient': 0.01,
            'Channel Formation': 0.978,
            'Error Correction': 0.99
        }
        
        # Get final metrics from simulation
        final_metrics = {
            'System Coherence': metrics_df['overall_system_coherence'].iloc[-1],
            'Resistance Coefficient': metrics_df['resistance_coefficient'].iloc[-1],
            'Channel Formation': metrics_df['channel_formation'].iloc[-1],
            'Error Correction': metrics_df['error_correction_rate'].iloc[-1]
        }
        
        # Create comparison bar chart
        plt.figure(figsize=(12, 8))
        
        metrics_names = list(baseline_metrics.keys())
        baseline_values = [baseline_metrics[m] for m in metrics_names]
        dr9_values = [dr9_metrics[m] for m in metrics_names]
        simulation_values = [final_metrics[m] for m in metrics_names]
        
        x = np.arange(len(metrics_names))
        width = 0.25
        
        plt.bar(x - width, baseline_values, width, label='Baseline')
        plt.bar(x, dr9_values, width, label='DR9 Alignment')
        plt.bar(x + width, simulation_values, width, label='Hierarchical Oscillation')
        
        plt.xlabel('Metrics')
        plt.ylabel('Value')
        plt.title('Performance Comparison: Baseline vs DR9 vs Hierarchical Oscillation')
        plt.xticks(x, metrics_names)
        plt.legend()
        plt.grid(True, axis='y', alpha=0.3)
        plt.savefig(f"{output_dir}/metrics_comparison.png", dpi=300)
        
        print(f"Plots saved to {output_dir}")

def main():
    print("Simplified Topological Static Oscillation Harmonizer Simulation")
    print("=" * 60)
    
    # Create output directory for plots
    import os
    output_dir = './simulation_results'
    os.makedirs(output_dir + '/baseline', exist_ok=True)
    os.makedirs(output_dir + '/dr9_aligned', exist_ok=True)
    
    # Run baseline simulation
    print("\nRunning baseline simulation...")
    baseline_sim = SimplifiedVortexSimulation(
        grid_size=10,
        num_time_steps=50,
        tesla_weight=0.4,
        wow_weight=0.2,
        use_dr9_alignment=False
    )
    baseline_sim.run_simulation()
    baseline_sim.generate_plots(output_dir=f"{output_dir}/baseline")
    
    # Run DR9 aligned simulation
    print("\nRunning Digital Root 9 aligned simulation...")
    dr9_sim = SimplifiedVortexSimulation(
        grid_size=10,
        num_time_steps=50,
        tesla_weight=0.6,
        wow_weight=0.3,
        use_dr9_alignment=True
    )
    dr9_sim.run_simulation()
    dr9_sim.generate_plots(output_dir=f"{output_dir}/dr9_aligned")
    
    # Print final metrics comparison
    print("\nFinal metrics comparison:")
    baseline_metrics = baseline_sim.metrics[-1]
    dr9_metrics = dr9_sim.metrics[-1]
    
    metrics_to_compare = [
        'overall_system_coherence',
        'resistance_coefficient',
        'energy_flow_efficiency',
        'channel_formation',
        'error_correction_rate'
    ]
    
    print("\nMetric               | Baseline    | DR9 Aligned  | Improvement")
    print("-" * 66)
    
    for metric in metrics_to_compare:
        baseline_value = baseline_metrics[metric]
        dr9_value = dr9_metrics[metric]
        
        if metric == 'resistance_coefficient':
            improvement = (baseline_value - dr9_value) / baseline_value * 100
            # For resistance, lower is better
            print(f"{metric:20} | {baseline_value:.6f} | {dr9_value:.6f} | {improvement:.2f}% reduction")
        else:
            improvement = (dr9_value - baseline_value) / baseline_value * 100
            print(f"{metric:20} | {baseline_value:.6f} | {dr9_value:.6f} | {improvement:.2f}% increase")
    
    print("\nSimulation complete. Results saved to:", output_dir)

if __name__ == "__main__":
    main()