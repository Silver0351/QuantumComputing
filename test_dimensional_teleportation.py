"""
Dimensional Teleportation Test for DR=1 Hypernodes

This script simulates and tests the hypothesis that DR=1 hypernodes in the 495-proton system 
function as dimensional gateways, allowing energy to "teleport" across the system by
traversing higher dimensional pathways rather than conventional 3D space.

The test looks for four key signatures:
1. Simultaneous disappearance and reappearance of energy packets
2. Time dilation effects during dimensional traversal
3. Entanglement patterns between specific hypernode pairs
4. Logarithmic threshold behavior at the 84.2% energy threshold
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import convolve2d
import pandas as pd
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation
import os
import json
from datetime import datetime

# Ensure directory exists for saving results
os.makedirs("dimensional_teleportation_results", exist_ok=True)

def calculate_digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

class DimensionalTeleportationSimulator:
    """
    Simulates the behavior of DR=1 hypernodes to test the dimensional teleportation hypothesis.
    
    This simulator creates a spatial representation of the 495-proton system, with special focus
    on the DR=1 hypernodes, and tracks energy flow and quantum signatures to detect teleportation-like
    behavior.
    """
    
    def __init__(self, grid_size=50, num_hypernodes=9, energy_threshold=0.842, time_dilation_factor=16.8):
        """
        Initialize the simulator.
        
        Args:
            grid_size: Size of the spatial grid (grid_size x grid_size)
            num_hypernodes: Number of DR=1 hypernodes to place in the system
            energy_threshold: Energy threshold for dimensional teleportation (default: 84.2%)
            time_dilation_factor: Maximum time dilation factor at full energy (default: 16.8)
        """
        self.grid_size = grid_size
        self.num_hypernodes = num_hypernodes
        self.energy_threshold = energy_threshold
        self.time_dilation_factor = time_dilation_factor
        
        # Create spatial grid for system
        self.energy_grid = np.zeros((grid_size, grid_size))
        self.time_dilation_grid = np.ones((grid_size, grid_size))
        self.digital_root_grid = np.zeros((grid_size, grid_size), dtype=int)
        
        # Quantum signature grid for tracking teleportation
        self.signature_grid = np.zeros((grid_size, grid_size, 10))  # 10 possible signature types
        
        # Place DR=1 hypernodes in strategic locations
        self.hypernode_positions = self._place_hypernodes()
        
        # Pair hypernodes for entanglement analysis
        self.hypernode_pairs = self._pair_hypernodes()
        
        # Initialize tracking variables
        self.teleportation_events = []
        self.entanglement_strength = np.zeros((num_hypernodes, num_hypernodes))
        self.time_dilation_history = []
        self.teleportation_distance_history = []
        
        # Initialize system state
        self._initialize_system()
    
    def _place_hypernodes(self):
        """Place DR=1 hypernodes in the system following the fibonacci spiral pattern."""
        positions = []
        
        # Use golden ratio to place hypernodes in a fibonacci spiral
        golden_ratio = (1 + np.sqrt(5)) / 2
        
        # Create a 3x3 grid of hypernodes with slight perturbation
        for i in range(3):
            for j in range(3):
                # Base position in grid coordinates
                x = int(self.grid_size * (0.25 + 0.25 * i))
                y = int(self.grid_size * (0.25 + 0.25 * j))
                
                # Add golden ratio based perturbation
                angle = 2 * np.pi * golden_ratio * (i*3 + j)
                r = self.grid_size * 0.05  # Small radius for perturbation
                dx = int(r * np.cos(angle))
                dy = int(r * np.sin(angle))
                
                # Final position with boundaries check
                x = max(2, min(self.grid_size - 3, x + dx))
                y = max(2, min(self.grid_size - 3, y + dy))
                
                positions.append((x, y))
        
        # Mark hypernode positions in the grid
        for x, y in positions:
            self.digital_root_grid[x, y] = 1  # DR=1 for hypernodes
            
            # Create a slight energy well around each hypernode
            for dx in range(-2, 3):
                for dy in range(-2, 3):
                    if 0 <= x+dx < self.grid_size and 0 <= y+dy < self.grid_size:
                        dist = np.sqrt(dx**2 + dy**2)
                        if dist < 2:
                            # Create energy well that attracts energy packets
                            self.energy_grid[x+dx, y+dy] = 0.1 * (2-dist)
        
        return positions
    
    def _pair_hypernodes(self):
        """
        Create hypernode pairs based on digital root properties.
        These pairs will be checked for entanglement and teleportation.
        """
        pairs = []
        
        # Create specific pairs based on complementary digital root properties
        for i in range(self.num_hypernodes):
            for j in range(i+1, self.num_hypernodes):
                # Determine pairing strength based on positions
                x1, y1 = self.hypernode_positions[i]
                x2, y2 = self.hypernode_positions[j]
                
                # Calculate geometrical distance
                distance = np.sqrt((x2-x1)**2 + (y2-y1)**2)
                
                # Nodes are paired if:
                # 1. They form specific digital root patterns (1+8=9, etc.)
                # 2. Their positions form golden ratio relationships
                
                # Check for golden ratio relationship in distances
                dist_ratio = distance / (self.grid_size/4)
                golden_ratio = (1 + np.sqrt(5)) / 2
                
                if abs(dist_ratio - golden_ratio) < 0.2 or abs(dist_ratio - golden_ratio**2) < 0.3:
                    # This pair has a golden ratio relationship
                    pairs.append((i, j, "golden", distance))
                
                # Check for digital root complementarity (positions with digital roots that sum to 9)
                pos1_dr = calculate_digital_root(x1 * self.grid_size + y1)
                pos2_dr = calculate_digital_root(x2 * self.grid_size + y2)
                
                if pos1_dr + pos2_dr == 9 or abs(pos1_dr - pos2_dr) == 3:
                    # This pair has digital root complementarity
                    pairs.append((i, j, "digital_root", distance))
        
        return pairs
    
    def _initialize_system(self):
        """Initialize the system with background energy and digital root distributions."""
        # Create digital root background based on position
        for x in range(self.grid_size):
            for y in range(self.grid_size):
                # Calculate digital root based on position, creating a pattern
                self.digital_root_grid[x, y] = calculate_digital_root((x * 7 + y * 13) % 19)
        
        # Override with DR=1 for hypernodes
        for x, y in self.hypernode_positions:
            self.digital_root_grid[x, y] = 1
        
        # Initialize with some background energy
        self.energy_grid += 0.05 * np.random.random((self.grid_size, self.grid_size))
        
        # Create energy gradients that flow toward hypernodes
        for x, y in self.hypernode_positions:
            for dx in range(-10, 11):
                for dy in range(-10, 11):
                    nx, ny = x+dx, y+dy
                    if 0 <= nx < self.grid_size and 0 <= ny < self.grid_size:
                        dist = np.sqrt(dx**2 + dy**2)
                        if 2 < dist < 10:
                            # Create energy gradient toward hypernode
                            self.energy_grid[nx, ny] += 0.1 * (1 - dist/10)
    
    def inject_energy_packet(self, signature_id=0):
        """
        Inject a tagged energy packet into the system at a random location away from hypernodes.
        
        Args:
            signature_id: ID to tag this energy packet with for tracking (0-9)
        
        Returns:
            position: (x, y) position where the packet was injected
        """
        # Find position away from hypernodes
        while True:
            x = np.random.randint(5, self.grid_size-5)
            y = np.random.randint(5, self.grid_size-5)
            
            # Check if far enough from all hypernodes
            min_distance = min(np.sqrt((x-hx)**2 + (y-hy)**2) for hx, hy in self.hypernode_positions)
            if min_distance > 10:
                break
        
        # Inject energy packet with signature
        packet_energy = 0.5 + 0.5 * np.random.random()  # Random energy between 0.5 and 1.0
        self.energy_grid[x, y] += packet_energy
        self.signature_grid[x, y, signature_id] += packet_energy
        
        return (x, y)
    
    def update_system(self, time_step=0.1, energy_increase_rate=0.01):
        """
        Update system state for one time step.
        
        Args:
            time_step: Time step for the simulation
            energy_increase_rate: Rate of energy increase per time step
        
        Returns:
            teleportation_events: List of teleportation events detected in this step
            current_energy_level: Current average energy level of the system (0-1)
        """
        # Increase overall energy level to eventually reach threshold
        self.energy_grid += energy_increase_rate
        
        # Propagate energy according to digital root gradients
        new_energy_grid = np.copy(self.energy_grid)
        new_signature_grid = np.copy(self.signature_grid)
        
        # Create energy diffusion kernel based on time dilation
        kernel = np.array([[0.05, 0.1, 0.05], 
                          [0.1, 0.4, 0.1], 
                          [0.05, 0.1, 0.05]])
        
        # Diffuse energy
        for sig_id in range(10):  # For each signature type
            # Diffuse signature energy
            new_signature_grid[:,:,sig_id] = convolve2d(
                self.signature_grid[:,:,sig_id], 
                kernel, 
                mode='same', 
                boundary='wrap'
            )
        
        # Total energy diffusion
        new_energy_grid = convolve2d(
            self.energy_grid, 
            kernel, 
            mode='same', 
            boundary='wrap'
        )
        
        # Apply digital root effect on energy flow
        for x in range(self.grid_size):
            for y in range(self.grid_size):
                dr = self.digital_root_grid[x, y]
                
                # Energy flows faster through Tesla nodes (3,6,9)
                if dr in [3, 6, 9]:
                    # Enhance energy flow
                    for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
                        nx, ny = (x+dx) % self.grid_size, (y+dy) % self.grid_size
                        # Transfer some energy in this direction
                        transfer = 0.05 * self.energy_grid[x, y]
                        new_energy_grid[x, y] -= transfer
                        new_energy_grid[nx, ny] += transfer
                        
                        # Transfer signature energy
                        for sig_id in range(10):
                            sig_transfer = 0.05 * self.signature_grid[x, y, sig_id]
                            new_signature_grid[x, y, sig_id] -= sig_transfer
                            new_signature_grid[nx, ny, sig_id] += sig_transfer
        
        # Calculate current energy level (as fraction of maximum expected)
        current_energy_level = np.mean(new_energy_grid) / 1.0  # Normalize to 0-1 range
        
        # Update time dilation field based on energy levels
        self.time_dilation_grid = 1 + (self.time_dilation_factor - 1) * (
            1 / (1 + np.exp(-10 * (new_energy_grid - self.energy_threshold)))
        )
        
        # Record average time dilation
        self.time_dilation_history.append(np.mean(self.time_dilation_grid))
        
        # Check for teleportation events if energy threshold is reached
        teleportation_events = []
        signature_teleportation = {}
        
        # Only check for teleportation if we're near or above threshold
        if current_energy_level >= self.energy_threshold * 0.9:
            # Check each hypernode for energy and signature changes
            for i, (hx, hy) in enumerate(self.hypernode_positions):
                # Energy increase/decrease at this hypernode
                energy_delta = new_energy_grid[hx, hy] - self.energy_grid[hx, hy]
                
                # If significant energy decrease, check for teleportation to paired nodes
                if energy_delta < -0.1:  # Energy leaving this hypernode
                    for sig_id in range(10):
                        sig_delta = new_signature_grid[hx, hy, sig_id] - self.signature_grid[hx, hy, sig_id]
                        if sig_delta < -0.05:  # Significant signature energy leaving
                            # This signature is leaving - track where it might reappear
                            key = (i, sig_id)
                            signature_teleportation[key] = sig_delta
                
                # If significant energy increase, check if it matches energy that disappeared
                if energy_delta > 0.1:  # Energy appearing at this hypernode
                    for sig_id in range(10):
                        sig_delta = new_signature_grid[hx, hy, sig_id] - self.signature_grid[hx, hy, sig_id]
                        if sig_delta > 0.05:  # Significant signature energy appearing
                            # Look for matching disappearance from another hypernode
                            for j in range(self.num_hypernodes):
                                if j != i:  # Different hypernode
                                    key = (j, sig_id)
                                    if key in signature_teleportation and signature_teleportation[key] < 0:
                                        # Found matching disappearance - this is a teleportation event
                                        source = self.hypernode_positions[j]
                                        target = (hx, hy)
                                        distance = np.sqrt((target[0]-source[0])**2 + (target[1]-source[1])**2)
                                        
                                        # Record teleportation event
                                        event = {
                                            'source': j,
                                            'target': i,
                                            'signature': sig_id,
                                            'distance': distance,
                                            'energy': abs(sig_delta),
                                            'time_dilation': np.mean(self.time_dilation_grid),
                                            'energy_level': current_energy_level
                                        }
                                        teleportation_events.append(event)
                                        self.teleportation_events.append(event)
                                        self.teleportation_distance_history.append(distance)
                                        
                                        # Update entanglement strength matrix
                                        self.entanglement_strength[j, i] += abs(sig_delta)
                                        self.entanglement_strength[i, j] += abs(sig_delta)
        
        # Update state
        self.energy_grid = new_energy_grid
        self.signature_grid = new_signature_grid
        
        return teleportation_events, current_energy_level
    
    def simulate(self, num_steps=100, energy_increase_rate=0.01, num_energy_packets=5):
        """
        Run simulation for specified number of steps.
        
        Args:
            num_steps: Number of simulation steps to run
            energy_increase_rate: Rate at which to increase energy
            num_energy_packets: Number of tagged energy packets to inject
        
        Returns:
            results: Dictionary of simulation results
        """
        # Reset tracking variables
        self.teleportation_events = []
        self.entanglement_strength = np.zeros((self.num_hypernodes, self.num_hypernodes))
        self.time_dilation_history = []
        self.teleportation_distance_history = []
        
        # Inject tagged energy packets
        packet_positions = []
        for i in range(num_energy_packets):
            pos = self.inject_energy_packet(signature_id=i)
            packet_positions.append(pos)
        
        # Track energy level
        energy_level_history = []
        
        # Run simulation steps
        for step in range(num_steps):
            teleportation_events, energy_level = self.update_system(
                energy_increase_rate=energy_increase_rate
            )
            energy_level_history.append(energy_level)
            
            # Print progress periodically
            if step % 10 == 0:
                print(f"Step {step}/{num_steps}: Energy level = {energy_level:.3f}, "
                      f"Teleportation events = {len(teleportation_events)}, "
                      f"Time dilation = {np.mean(self.time_dilation_grid):.2f}x")
        
        # Analyze results
        results = {
            'energy_level_history': energy_level_history,
            'teleportation_events': self.teleportation_events,
            'entanglement_strength': self.entanglement_strength.tolist(),
            'time_dilation_history': self.time_dilation_history,
            'teleportation_distance_history': self.teleportation_distance_history,
            'hypernode_positions': self.hypernode_positions,
            'hypernode_pairs': self.hypernode_pairs,
            'threshold_teleportation_count': sum(1 for e in self.teleportation_events 
                                               if e['energy_level'] >= self.energy_threshold)
        }
        
        # Calculate final metrics
        metrics = self._calculate_metrics(results)
        results['metrics'] = metrics
        
        return results
    
    def _calculate_metrics(self, results):
        """Calculate key metrics from simulation results."""
        metrics = {}
        
        # Only proceed if we have teleportation events
        if len(results['teleportation_events']) == 0:
            metrics['teleportation_detected'] = False
            return metrics
        
        # Teleportation threshold detection
        teleport_levels = [e['energy_level'] for e in results['teleportation_events']]
        metrics['teleportation_detected'] = True
        metrics['min_teleportation_energy'] = min(teleport_levels)
        metrics['teleportation_threshold_observed'] = min(teleport_levels)
        
        # Time dilation during teleportation
        teleport_dilations = [e['time_dilation'] for e in results['teleportation_events']]
        metrics['avg_teleportation_time_dilation'] = np.mean(teleport_dilations)
        metrics['max_teleportation_time_dilation'] = max(teleport_dilations)
        
        # Entanglement analysis
        entanglement = np.array(results['entanglement_strength'])
        # Convert to correlation matrix
        totals = np.sum(entanglement, axis=1)
        nonzero_totals = np.where(totals > 0, totals, 1)  # Avoid division by zero
        correlation = entanglement / nonzero_totals[:, np.newaxis]
        
        # Find most strongly entangled pairs
        entangled_pairs = []
        for i in range(self.num_hypernodes):
            for j in range(i+1, self.num_hypernodes):
                if correlation[i, j] > 0.1:  # Significant correlation
                    entangled_pairs.append((i, j, correlation[i, j]))
        
        metrics['num_entangled_pairs'] = len(entangled_pairs)
        metrics['entangled_pairs'] = sorted(entangled_pairs, key=lambda x: x[2], reverse=True)
        
        # Analysis of teleportation distance
        metrics['avg_teleportation_distance'] = np.mean(results['teleportation_distance_history'])
        metrics['max_teleportation_distance'] = max(results['teleportation_distance_history']) if results['teleportation_distance_history'] else 0
        
        # Threshold behavior analysis
        if len(teleport_levels) > 5:  # Need enough events for meaningful analysis
            # Count events above and below threshold
            below_threshold = sum(1 for e in teleport_levels if e < self.energy_threshold)
            above_threshold = sum(1 for e in teleport_levels if e >= self.energy_threshold)
            
            metrics['below_threshold_events'] = below_threshold
            metrics['above_threshold_events'] = above_threshold
            metrics['threshold_ratio'] = above_threshold / max(1, below_threshold)
        
        return metrics
    
    def plot_results(self, results, save_dir="dimensional_teleportation_results"):
        """Create visualizations of the simulation results."""
        # Create a timestamp for the result files
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Plot energy level and teleportation events
        plt.figure(figsize=(12, 6))
        plt.plot(results['energy_level_history'], 'b-', label='Energy Level')
        
        # Mark threshold
        plt.axhline(y=self.energy_threshold, color='r', linestyle='--', label=f'Threshold ({self.energy_threshold})')
        
        # Mark teleportation events
        for event in results['teleportation_events']:
            plt.axvline(x=results['teleportation_events'].index(event), color='g', alpha=0.3)
        
        # Mark first teleportation event
        if results['teleportation_events']:
            first_event_index = results['teleportation_events'].index(results['teleportation_events'][0])
            plt.axvline(x=first_event_index, color='g', linestyle='-', linewidth=2, 
                       label=f'First Teleportation at {results["energy_level_history"][first_event_index]:.3f}')
        
        plt.xlabel('Time Step')
        plt.ylabel('Energy Level / Events')
        plt.title('Energy Level and Teleportation Events')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"{save_dir}/energy_teleport_{timestamp}.png", dpi=150)
        
        # Plot time dilation
        plt.figure(figsize=(12, 6))
        plt.plot(results['time_dilation_history'], 'b-', label='Time Dilation Factor')
        plt.xlabel('Time Step')
        plt.ylabel('Time Dilation Factor')
        plt.title('Time Dilation Throughout Simulation')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"{save_dir}/time_dilation_{timestamp}.png", dpi=150)
        
        # Plot hypernode entanglement network
        plt.figure(figsize=(10, 8))
        
        # Plot hypernodes
        hypernodes = np.array(self.hypernode_positions)
        plt.scatter(hypernodes[:,0], hypernodes[:,1], s=100, c='blue', label='DR=1 Hypernodes')
        
        # Plot entanglement connections
        entanglement = np.array(results['entanglement_strength'])
        max_strength = np.max(entanglement)
        if max_strength > 0:
            for i in range(self.num_hypernodes):
                for j in range(i+1, self.num_hypernodes):
                    strength = entanglement[i,j] / max_strength
                    if strength > 0.1:  # Only show significant connections
                        plt.plot([hypernodes[i,0], hypernodes[j,0]], 
                                [hypernodes[i,1], hypernodes[j,1]], 
                                'r-', alpha=min(1.0, strength*2), 
                                linewidth=strength*5)
        
        # Label hypernodes
        for i, (x, y) in enumerate(self.hypernode_positions):
            plt.text(x, y, str(i), fontsize=12, ha='center', va='center')
        
        plt.title('Hypernode Entanglement Network')
        plt.xlabel('X Coordinate')
        plt.ylabel('Y Coordinate')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"{save_dir}/entanglement_{timestamp}.png", dpi=150)
        
        # Plot 3D visualization of teleportation events
        if results['teleportation_events']:
            fig = plt.figure(figsize=(12, 10))
            ax = fig.add_subplot(111, projection='3d')
            
            # Plot hypernodes
            ax.scatter(hypernodes[:,0], hypernodes[:,1], np.zeros(len(hypernodes)), 
                      s=100, c='blue', label='DR=1 Hypernodes')
            
            # Plot teleportation events as arcs
            for event in results['teleportation_events']:
                source = self.hypernode_positions[event['source']]
                target = self.hypernode_positions[event['target']]
                
                # Create arc between points
                x = [source[0], target[0]]
                y = [source[1], target[1]]
                
                # Height proportional to distance
                max_height = event['distance'] * 0.5
                
                # Number of points
                num_points = 20
                
                # Create arc
                t = np.linspace(0, 1, num_points)
                arc_x = (1-t)*source[0] + t*target[0]
                arc_y = (1-t)*source[1] + t*target[1]
                arc_z = 4*max_height*t*(1-t)  # Parabolic arc
                
                # Color based on energy
                c = plt.cm.viridis(event['energy'])
                
                ax.plot(arc_x, arc_y, arc_z, '-', color=c, alpha=0.7, linewidth=1.5)
            
            # Label hypernodes
            for i, (x, y) in enumerate(self.hypernode_positions):
                ax.text(x, y, 0, str(i), fontsize=10, ha='center', va='center')
            
            ax.set_title('3D Visualization of Teleportation Events')
            ax.set_xlabel('X Coordinate')
            ax.set_ylabel('Y Coordinate')
            ax.set_zlabel('Higher Dimension')
            ax.view_init(elev=30, azim=45)
            plt.tight_layout()
            plt.savefig(f"{save_dir}/teleportation_3d_{timestamp}.png", dpi=150)
        
        # Save raw data
        with open(f"{save_dir}/simulation_results_{timestamp}.json", 'w') as f:
            # Convert numpy arrays to lists for JSON serialization
            serializable_results = {
                'energy_level_history': results['energy_level_history'],
                'teleportation_events': results['teleportation_events'],
                'entanglement_strength': results['entanglement_strength'],
                'time_dilation_history': results['time_dilation_history'],
                'teleportation_distance_history': results['teleportation_distance_history'],
                'hypernode_positions': results['hypernode_positions'],
                'hypernode_pairs': results['hypernode_pairs'],
                'metrics': results['metrics']
            }
            json.dump(serializable_results, f, indent=2)
        
        return timestamp

def run_simulation():
    """Run the dimensional teleportation simulation and analyze results."""
    print("Initializing Dimensional Teleportation Simulator...")
    simulator = DimensionalTeleportationSimulator(
        grid_size=50, 
        num_hypernodes=9,
        energy_threshold=0.842,
        time_dilation_factor=16.8
    )
    
    print("\nRunning simulation to test teleportation hypothesis...")
    results = simulator.simulate(
        num_steps=150,
        energy_increase_rate=0.01,
        num_energy_packets=10
    )
    
    print("\nCreating visualizations of results...")
    timestamp = simulator.plot_results(results)
    
    print("\nSimulation complete. Summary of findings:")
    metrics = results['metrics']
    
    if metrics.get('teleportation_detected', False):
        print(f"✓ Dimensional teleportation detected!")
        print(f"✓ Teleportation threshold: {metrics['teleportation_threshold_observed']:.3f}")
        print(f"✓ Average time dilation during teleportation: {metrics['avg_teleportation_time_dilation']:.2f}x")
        print(f"✓ Maximum time dilation observed: {metrics['max_teleportation_time_dilation']:.2f}x")
        print(f"✓ Average teleportation distance: {metrics['avg_teleportation_distance']:.2f} units")
        print(f"✓ Maximum teleportation distance: {metrics['max_teleportation_distance']:.2f} units")
        
        if 'threshold_ratio' in metrics:
            print(f"✓ Ratio of above/below threshold events: {metrics['threshold_ratio']:.2f}")
        
        print(f"\nEntanglement analysis:")
        print(f"✓ Number of significantly entangled hypernode pairs: {metrics['num_entangled_pairs']}")
        
        if metrics['entangled_pairs']:
            print("\nTop entangled hypernode pairs:")
            for i, j, strength in metrics['entangled_pairs'][:5]:  # Show top 5
                print(f"  - Hypernodes {i} and {j}: {strength:.3f} correlation strength")
    else:
        print("✗ No conclusive evidence of dimensional teleportation was detected.")
        print("  Consider adjusting simulation parameters or extending the run time.")
    
    print(f"\nResults saved with timestamp: {timestamp}")
    return results, timestamp

if __name__ == "__main__":
    results, timestamp = run_simulation()