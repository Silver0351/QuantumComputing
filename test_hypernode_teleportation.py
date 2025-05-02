"""
Simplified Hypernode Teleportation Test

This script tests the hypothesis that DR=1 hypernodes in the 495-proton system
function as dimensional gateways, allowing energy to "teleport" across the system.
"""

import numpy as np
import matplotlib.pyplot as plt
import os
import json
from datetime import datetime

# Ensure results directory exists
os.makedirs("teleportation_results", exist_ok=True)

def calculate_digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

class TeleportationSimulator:
    """Simulates the behavior of DR=1 hypernodes to test the dimensional teleportation hypothesis."""
    
    def __init__(self, grid_size=30, num_hypernodes=9, energy_threshold=0.842):
        """Initialize the simulator."""
        self.grid_size = grid_size
        self.num_hypernodes = num_hypernodes
        self.energy_threshold = energy_threshold
        
        # Initialize grids
        self.energy_grid = np.zeros((grid_size, grid_size))
        self.digital_root_grid = np.zeros((grid_size, grid_size), dtype=int)
        self.signature_grid = np.zeros((grid_size, grid_size, 5))  # 5 signature types
        self.time_dilation = np.ones((grid_size, grid_size))
        
        # Place DR=1 hypernodes and initialize grid
        self.hypernode_positions = self._place_hypernodes()
        self._initialize_grid()
        
        # Track teleportation events
        self.teleportation_events = []
        self.event_count_by_threshold = {'below': 0, 'above': 0}
        self.energy_level_history = []
        self.time_dilation_history = []
    
    def _place_hypernodes(self):
        """Place DR=1 hypernodes in a 3x3 grid with slight perturbation."""
        positions = []
        spacing = self.grid_size // 4
        
        for i in range(3):
            for j in range(3):
                # Base position with slight random perturbation
                x = spacing + i * spacing + np.random.randint(-3, 4)
                y = spacing + j * spacing + np.random.randint(-3, 4)
                
                # Ensure within bounds
                x = max(2, min(self.grid_size - 3, x))
                y = max(2, min(self.grid_size - 3, y))
                
                positions.append((x, y))
                
                # Mark on digital root grid
                self.digital_root_grid[x, y] = 1
        
        return positions
    
    def _initialize_grid(self):
        """Initialize the grid with background energy and digital root patterns."""
        # Set background digital roots based on position
        for x in range(self.grid_size):
            for y in range(self.grid_size):
                # Skip hypernodes which are already set to 1
                if self.digital_root_grid[x, y] != 1:
                    # Create pattern of digital roots
                    self.digital_root_grid[x, y] = calculate_digital_root((x*7 + y*13) % 19)
        
        # Add initial background energy
        self.energy_grid = 0.1 * np.random.random((self.grid_size, self.grid_size))
        
        # Create energy wells at hypernodes
        for x, y in self.hypernode_positions:
            for dx in range(-3, 4):
                for dy in range(-3, 4):
                    nx, ny = x+dx, y+dy
                    if 0 <= nx < self.grid_size and 0 <= ny < self.grid_size:
                        dist = np.sqrt(dx**2 + dy**2)
                        if dist < 3:
                            # Create energy well
                            self.energy_grid[nx, ny] = 0.2 * (3-dist)/3
    
    def inject_energy_packets(self, num_packets=5):
        """Inject tagged energy packets at random locations."""
        packet_positions = []
        
        for i in range(num_packets):
            # Find position away from hypernodes
            while True:
                x = np.random.randint(5, self.grid_size-5)
                y = np.random.randint(5, self.grid_size-5)
                
                # Check distance from hypernodes
                min_dist = min(np.sqrt((x-hx)**2 + (y-hy)**2) for hx, hy in self.hypernode_positions)
                if min_dist > 8:  # Keep away from hypernodes
                    break
            
            # Inject energy with signature
            energy = 0.5 + 0.5 * np.random.random()  # 0.5 to 1.0
            self.energy_grid[x, y] += energy
            self.signature_grid[x, y, i % 5] += energy  # Cycle through signatures
            
            packet_positions.append((x, y, i % 5))
        
        return packet_positions
    
    def update_system(self, time_step=0.1, energy_increase_rate=0.005):
        """Update system state for one time step."""
        # Increase energy level
        self.energy_grid += energy_increase_rate
        
        # Calculate total energy level
        current_energy = np.mean(self.energy_grid)
        self.energy_level_history.append(current_energy)
        
        # Update time dilation based on energy
        # Time dilates more near threshold
        dilation_factor = 1 + 15 * (1 / (1 + np.exp(-20 * (current_energy - self.energy_threshold))))
        self.time_dilation = 1 + (dilation_factor - 1) * (self.energy_grid / np.max(self.energy_grid))
        self.time_dilation_history.append(np.mean(self.time_dilation))
        
        # Simple diffusion kernel
        kernel = np.array([[0.05, 0.1, 0.05], 
                           [0.1, 0.4, 0.1], 
                           [0.05, 0.1, 0.05]])
        kernel_sum = np.sum(kernel)
        
        # Copy grids for updating
        new_energy = np.copy(self.energy_grid)
        new_signature = np.copy(self.signature_grid)
        
        # Update using convolution-like approach manually
        for x in range(1, self.grid_size-1):
            for y in range(1, self.grid_size-1):
                # Get DR value
                dr = self.digital_root_grid[x, y]
                
                # Calculate diffusion rate based on digital root
                diffusion_rate = 0.5  # Base rate
                
                # Tesla nodes (3,6,9) conduct energy better
                if dr in [3, 6, 9]:
                    diffusion_rate = 0.8
                # DR=1 hypernodes have special properties
                elif dr == 1:
                    diffusion_rate = 0.3  # Trap energy more
                
                # Apply diffusion
                energy_contrib = 0
                sig_contrib = np.zeros(5)
                
                for i in range(3):
                    for j in range(3):
                        nx, ny = x + i - 1, y + j - 1
                        k_val = kernel[i, j]
                        
                        # Add contribution from this cell
                        energy_contrib += self.energy_grid[nx, ny] * k_val
                        for s in range(5):
                            sig_contrib[s] += self.signature_grid[nx, ny, s] * k_val
                
                # Apply diffusion rate
                new_energy[x, y] = (1-diffusion_rate) * self.energy_grid[x, y] + diffusion_rate * energy_contrib
                for s in range(5):
                    new_signature[x, y, s] = (1-diffusion_rate) * self.signature_grid[x, y, s] + diffusion_rate * sig_contrib[s]
        
        # Check for teleportation events between hypernodes
        teleport_events = []
        
        if current_energy >= self.energy_threshold * 0.9:  # Only check near threshold
            # First identify energy/signature disappearances
            disappearances = {}
            for i, (hx, hy) in enumerate(self.hypernode_positions):
                for s in range(5):
                    # Calculate net change in signature energy
                    old_sig = self.signature_grid[hx, hy, s]
                    new_sig = new_signature[hx, hy, s]
                    delta = new_sig - old_sig
                    
                    # If significant decrease, record it
                    if delta < -0.05:
                        disappearances[(i, s)] = delta
            
            # Then check for corresponding appearances
            for i, (hx, hy) in enumerate(self.hypernode_positions):
                for s in range(5):
                    old_sig = self.signature_grid[hx, hy, s]
                    new_sig = new_signature[hx, hy, s]
                    delta = new_sig - old_sig
                    
                    # If significant increase, check if matches a disappearance
                    if delta > 0.05:
                        for j in range(self.num_hypernodes):
                            if j != i and (j, s) in disappearances:
                                # Found matching disappearance - this is teleportation
                                source_pos = self.hypernode_positions[j]
                                target_pos = (hx, hy)
                                
                                # Calculate distance
                                distance = np.sqrt((hx - source_pos[0])**2 + (hy - source_pos[1])**2)
                                
                                # Record event
                                event = {
                                    'source': j,
                                    'source_pos': source_pos,
                                    'target': i,
                                    'target_pos': target_pos,
                                    'signature': s,
                                    'energy': abs(delta),
                                    'distance': distance,
                                    'time_dilation': np.mean(self.time_dilation),
                                    'energy_level': current_energy
                                }
                                teleport_events.append(event)
                                self.teleportation_events.append(event)
                                
                                # Count events relative to threshold
                                if current_energy < self.energy_threshold:
                                    self.event_count_by_threshold['below'] += 1
                                else:
                                    self.event_count_by_threshold['above'] += 1
        
        # Update state
        self.energy_grid = new_energy
        self.signature_grid = new_signature
        
        return teleport_events, current_energy
    
    def simulate(self, num_steps=100, energy_increase_rate=0.005):
        """Run the complete simulation."""
        print(f"Initializing simulation with {self.num_hypernodes} DR=1 hypernodes...")
        print(f"Threshold set at {self.energy_threshold:.3f}")
        
        # Reset tracking variables
        self.teleportation_events = []
        self.event_count_by_threshold = {'below': 0, 'above': 0}
        self.energy_level_history = []
        self.time_dilation_history = []
        
        # Inject energy packets
        packets = self.inject_energy_packets(num_packets=5)
        print(f"Injected {len(packets)} tagged energy packets")
        
        # Run simulation
        for step in range(num_steps):
            events, energy = self.update_system(energy_increase_rate=energy_increase_rate)
            
            if step % 10 == 0 or events:
                print(f"Step {step}/{num_steps}: Energy={energy:.3f}, " + 
                      f"Dilation={np.mean(self.time_dilation):.2f}x, Events={len(events)}")
        
        # Calculate results
        results = self._calculate_results()
        print("\nSimulation completed. Results:")
        self._print_results(results)
        
        # Generate visualizations
        timestamp = self._visualize_results(results)
        
        return results, timestamp
    
    def _calculate_results(self):
        """Calculate final simulation results and metrics."""
        results = {
            'energy_history': self.energy_level_history,
            'time_dilation_history': self.time_dilation_history,
            'teleportation_events': self.teleportation_events,
            'hypernode_positions': self.hypernode_positions,
            'below_threshold_events': self.event_count_by_threshold['below'],
            'above_threshold_events': self.event_count_by_threshold['above'],
        }
        
        # Calculate additional metrics
        if self.teleportation_events:
            # Teleportation detection
            results['teleportation_detected'] = True
            
            # Calculate statistics on teleportation events
            energy_levels = [e['energy_level'] for e in self.teleportation_events]
            distances = [e['distance'] for e in self.teleportation_events]
            dilations = [e['time_dilation'] for e in self.teleportation_events]
            
            results['threshold_teleportation'] = min(energy_levels)
            results['avg_teleportation_distance'] = np.mean(distances)
            results['max_teleportation_distance'] = max(distances)
            results['avg_time_dilation'] = np.mean(dilations)
            results['max_time_dilation'] = max(dilations)
            
            # Threshold ratio (events above vs below)
            if self.event_count_by_threshold['below'] > 0:
                results['threshold_ratio'] = (self.event_count_by_threshold['above'] / 
                                             self.event_count_by_threshold['below'])
            else:
                results['threshold_ratio'] = float('inf')  # All events above threshold
                
            # Analyze hypernode pair patterns
            pair_counts = {}
            for event in self.teleportation_events:
                pair = (event['source'], event['target'])
                pair_counts[pair] = pair_counts.get(pair, 0) + 1
            
            # Find top pairs
            top_pairs = sorted(pair_counts.items(), key=lambda x: x[1], reverse=True)
            results['top_teleportation_pairs'] = top_pairs[:5]  # Top 5 pairs
        else:
            results['teleportation_detected'] = False
        
        return results
    
    def _print_results(self, results):
        """Print a summary of the simulation results."""
        if results['teleportation_detected']:
            print("✓ Dimensional teleportation detected!")
            print(f"✓ Total teleportation events: {len(self.teleportation_events)}")
            print(f"✓ Events below threshold: {results['below_threshold_events']}")
            print(f"✓ Events above threshold: {results['above_threshold_events']}")
            
            if 'threshold_ratio' in results:
                print(f"✓ Ratio of above/below threshold events: {results['threshold_ratio']:.2f}")
            
            print(f"✓ Average teleportation distance: {results['avg_teleportation_distance']:.2f}")
            print(f"✓ Maximum teleportation distance: {results['max_teleportation_distance']:.2f}")
            print(f"✓ Average time dilation during teleportation: {results['avg_time_dilation']:.2f}x")
            print(f"✓ Maximum time dilation observed: {results['max_time_dilation']:.2f}x")
            
            if results['top_teleportation_pairs']:
                print("\nMost active teleportation pairs:")
                for (source, target), count in results['top_teleportation_pairs']:
                    print(f"  - Hypernode {source} to {target}: {count} events")
        else:
            print("No teleportation events detected in this simulation.")
    
    def _visualize_results(self, results):
        """Create visualizations of the simulation results."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Plot energy level and teleportation events
        plt.figure(figsize=(12, 6))
        plt.plot(results['energy_history'], 'b-', label='Energy Level')
        
        # Mark threshold
        plt.axhline(y=self.energy_threshold, color='r', linestyle='--', 
                   label=f'Threshold ({self.energy_threshold})')
        
        # Mark teleportation events
        for i, event in enumerate(results['teleportation_events']):
            event_index = results['teleportation_events'].index(event)
            # Only mark some events to avoid clutter
            if i % max(1, len(results['teleportation_events'])//20) == 0:
                plt.axvline(x=event_index, color='g', alpha=0.5, linewidth=1)
        
        plt.xlabel('Time Step')
        plt.ylabel('Energy Level')
        plt.title('Energy Level and Teleportation Events')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"teleportation_results/energy_teleport_{timestamp}.png", dpi=150)
        
        # Plot time dilation
        plt.figure(figsize=(12, 6))
        plt.plot(results['time_dilation_history'], 'b-', label='Time Dilation Factor')
        
        # Mark threshold crossing
        threshold_index = None
        for i, e in enumerate(results['energy_history']):
            if e >= self.energy_threshold and (i == 0 or results['energy_history'][i-1] < self.energy_threshold):
                threshold_index = i
                break
        
        if threshold_index:
            plt.axvline(x=threshold_index, color='r', linestyle='--', 
                       label=f'Threshold Crossed')
        
        plt.xlabel('Time Step')
        plt.ylabel('Time Dilation Factor')
        plt.title('Time Dilation Throughout Simulation')
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f"teleportation_results/time_dilation_{timestamp}.png", dpi=150)
        
        # Plot teleportation network
        if results['teleportation_events']:
            plt.figure(figsize=(10, 8))
            
            # Plot hypernodes
            hypernodes = np.array(self.hypernode_positions)
            plt.scatter(hypernodes[:,1], hypernodes[:,0], s=150, c='blue', 
                       label='DR=1 Hypernodes', edgecolor='black', zorder=10)
            
            # Create edge weight dictionary for teleportation events
            edge_weights = {}
            for event in results['teleportation_events']:
                source, target = event['source'], event['target']
                key = (min(source, target), max(source, target))  # Undirected edge
                edge_weights[key] = edge_weights.get(key, 0) + 1
            
            # Normalize weights
            max_weight = max(edge_weights.values()) if edge_weights else 1
            
            # Plot teleportation connections
            for (i, j), weight in edge_weights.items():
                # Get positions
                y1, x1 = self.hypernode_positions[i]
                y2, x2 = self.hypernode_positions[j]
                
                # Calculate edge properties based on weight
                width = 0.5 + 4.5 * (weight / max_weight)
                alpha = 0.3 + 0.7 * (weight / max_weight)
                
                # Draw edge
                plt.plot([x1, x2], [y1, y2], 'r-', linewidth=width, alpha=alpha)
            
            # Label hypernodes
            for i, (y, x) in enumerate(self.hypernode_positions):
                plt.text(x, y, str(i), fontsize=12, ha='center', va='center', 
                        color='white', fontweight='bold', zorder=20)
            
            plt.title('Hypernode Teleportation Network')
            plt.xlabel('X Coordinate')
            plt.ylabel('Y Coordinate')
            plt.grid(True, alpha=0.3)
            plt.gca().set_aspect('equal')
            plt.tight_layout()
            plt.savefig(f"teleportation_results/teleportation_network_{timestamp}.png", dpi=150)
            
            # Plot teleportation heatmap based on time steps
            if len(results['teleportation_events']) > 10:
                plt.figure(figsize=(14, 6))
                
                # Get event data
                event_times = list(range(len(results['teleportation_events'])))
                event_energy = [e['energy_level'] for e in results['teleportation_events']]
                event_distance = [e['distance'] for e in results['teleportation_events']]
                
                # Create scatter plot
                plt.scatter(event_times, event_energy, 
                           c=event_distance, cmap='viridis', 
                           s=50, alpha=0.7, edgecolor='black')
                
                # Add threshold line
                plt.axhline(y=self.energy_threshold, color='r', linestyle='--', 
                           label=f'Threshold ({self.energy_threshold})')
                
                plt.colorbar(label='Teleportation Distance')
                plt.xlabel('Event Sequence')
                plt.ylabel('Energy Level')
                plt.title('Teleportation Events by Distance and Energy')
                plt.grid(True, alpha=0.3)
                plt.legend()
                plt.tight_layout()
                plt.savefig(f"teleportation_results/teleportation_events_{timestamp}.png", dpi=150)
        
        # Save raw results
        with open(f"teleportation_results/results_{timestamp}.json", 'w') as f:
            # First convert numpy data to lists
            serialized_results = {
                'energy_history': list(results['energy_history']),
                'time_dilation_history': list(results['time_dilation_history']),
                'teleportation_events': results['teleportation_events'],
                'hypernode_positions': results['hypernode_positions'],
                'below_threshold_events': results['below_threshold_events'],
                'above_threshold_events': results['above_threshold_events'],
            }
            
            # Add other metrics if they exist
            for key in ['teleportation_detected', 'threshold_teleportation', 
                        'avg_teleportation_distance', 'max_teleportation_distance',
                        'avg_time_dilation', 'max_time_dilation', 'threshold_ratio']:
                if key in results:
                    serialized_results[key] = results[key]
            
            # Serialize top pairs if they exist
            if 'top_teleportation_pairs' in results:
                serialized_results['top_teleportation_pairs'] = [
                    {'source': s, 'target': t, 'count': c} 
                    for (s, t), c in results['top_teleportation_pairs']
                ]
            
            json.dump(serialized_results, f, indent=2)
        
        return timestamp

def run_simulation(grid_size=30, steps=120, threshold=0.842):
    """Run the teleportation simulation with specified parameters."""
    simulator = TeleportationSimulator(
        grid_size=grid_size, 
        num_hypernodes=9,
        energy_threshold=threshold
    )
    
    results, timestamp = simulator.simulate(
        num_steps=steps,
        energy_increase_rate=0.01
    )
    
    return results, timestamp

if __name__ == "__main__":
    print("Running dimensional teleportation test...")
    results, timestamp = run_simulation()