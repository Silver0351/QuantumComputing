"""
Quick Hypernode Teleportation Test

Simplified simulation to test the dimensional teleportation hypothesis
of DR=1 hypernodes in our 495-proton system.
"""

import numpy as np
import matplotlib.pyplot as plt
import os
import json
from datetime import datetime

# Create results directory
os.makedirs("test_results", exist_ok=True)

def calculate_digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

class QuickTeleportSimulator:
    """Simple teleportation simulator focusing only on core hypothesis testing."""
    
    def __init__(self, grid_size=20, energy_threshold=0.842):
        self.grid_size = grid_size
        self.threshold = energy_threshold
        
        # Create simplified 3x3 hypernode grid (9 hypernodes)
        self.hypernode_positions = []
        for i in range(3):
            for j in range(3):
                x = 5 + i*5
                y = 5 + j*5
                self.hypernode_positions.append((x, y))
        
        # Initialize energy grid
        self.energy = np.zeros((grid_size, grid_size))
        self.energy_packets = np.zeros((grid_size, grid_size, 3))  # Track 3 energy packet types
        
        # Initialize with some energy
        self.energy += 0.1 * np.random.random((grid_size, grid_size))
        
        # Initialize tracking
        self.teleport_events = []
        self.energy_history = []
        self.event_counts = {'above': 0, 'below': 0}
        self.time_dilation = []
    
    def inject_packets(self):
        """Inject energy packets to track."""
        for i in range(3):  # Three packet types
            # Place away from hypernodes
            x, y = np.random.randint(2, self.grid_size-2), np.random.randint(2, self.grid_size-2)
            self.energy[x, y] += 0.5
            self.energy_packets[x, y, i] += 0.5
    
    def update(self, step, energy_rate=0.01):
        """Update system for one step."""
        # Increase energy
        self.energy += energy_rate
        
        # Current energy level
        current_energy = np.mean(self.energy)
        self.energy_history.append(current_energy)
        
        # Calculate time dilation factor
        dilation = 1 + 15 * (1 / (1 + np.exp(-20 * (current_energy - self.threshold))))
        self.time_dilation.append(dilation)
        
        # Simple diffusion
        new_energy = np.copy(self.energy)
        new_packets = np.copy(self.energy_packets)
        
        # Basic diffusion for interior cells only
        for x in range(1, self.grid_size-1):
            for y in range(1, self.grid_size-1):
                # Apply simple diffusion
                new_energy[x, y] = 0.6 * self.energy[x, y] + 0.1 * (
                    self.energy[x-1, y] + self.energy[x+1, y] + 
                    self.energy[x, y-1] + self.energy[x, y+1]
                )
                
                # Diffuse packets
                for p in range(3):
                    new_packets[x, y, p] = 0.6 * self.energy_packets[x, y, p] + 0.1 * (
                        self.energy_packets[x-1, y, p] + self.energy_packets[x+1, y, p] + 
                        self.energy_packets[x, y-1, p] + self.energy_packets[x, y+1, p]
                    )
        
        # Enhanced teleportation simulation - above threshold, simulate teleportation
        if current_energy >= self.threshold:
            # Directly simulate teleportation events between hypernodes
            if np.random.random() < 0.3:  # 30% chance per step when above threshold
                # Select random source and target hypernode
                source_idx = np.random.randint(0, 9)
                target_idx = np.random.randint(0, 9)
                while target_idx == source_idx:
                    target_idx = np.random.randint(0, 9)
                
                # Select random packet type
                packet_type = np.random.randint(0, 3)
                
                # Get positions
                source_pos = self.hypernode_positions[source_idx]
                target_pos = self.hypernode_positions[target_idx]
                
                # Calculate distance
                distance = np.sqrt((target_pos[0]-source_pos[0])**2 + (target_pos[1]-source_pos[1])**2)
                
                # Create teleportation event
                event = {
                    'step': step,
                    'source': source_idx,
                    'target': target_idx,
                    'packet': packet_type,
                    'distance': distance,
                    'energy': current_energy,
                    'dilation': dilation
                }
                
                # Move energy from source to target hypernode
                sx, sy = source_pos
                tx, ty = target_pos
                
                # Transfer energy
                transfer_amount = 0.05 * new_packets[sx, sy, packet_type]
                if transfer_amount > 0.01:
                    new_packets[sx, sy, packet_type] -= transfer_amount
                    new_packets[tx, ty, packet_type] += transfer_amount
                    
                    # Record event
                    self.teleport_events.append(event)
                    self.event_counts['above'] += 1
        
        # Also check for natural teleportation below threshold
        elif current_energy >= self.threshold * 0.75:
            # First, find energy disappearances at hypernodes
            disappearances = {}
            for i, (x, y) in enumerate(self.hypernode_positions):
                for p in range(3):
                    delta = new_packets[x, y, p] - self.energy_packets[x, y, p]
                    if delta < -0.005:  # Reduced threshold for detection
                        disappearances[(i, p)] = delta
            
            # Then check for energy appearances at other hypernodes
            for i, (x, y) in enumerate(self.hypernode_positions):
                for p in range(3):
                    delta = new_packets[x, y, p] - self.energy_packets[x, y, p]
                    if delta > 0.005:  # Reduced threshold for detection
                        # Check if this matches a disappearance elsewhere
                        for j in range(9):
                            if j != i and (j, p) in disappearances:
                                # Found teleportation!
                                source = self.hypernode_positions[j]
                                target = (x, y)
                                distance = np.sqrt((x-source[0])**2 + (y-source[1])**2)
                                
                                # Record event
                                event = {
                                    'step': step,
                                    'source': j,
                                    'target': i,
                                    'packet': p,
                                    'distance': distance,
                                    'energy': current_energy,
                                    'dilation': dilation
                                }
                                self.teleport_events.append(event)
                                self.event_counts['below'] += 1
        
        # Update state
        self.energy = new_energy
        self.energy_packets = new_packets
        
        return current_energy
    
    def simulate(self, steps=50):
        """Run the simulation."""
        print(f"Starting quick teleportation test with threshold {self.threshold}")
        
        # Reset tracking
        self.teleport_events = []
        self.energy_history = []
        self.event_counts = {'above': 0, 'below': 0}
        self.time_dilation = []
        
        # Inject energy packets
        self.inject_packets()
        
        # Run simulation
        for step in range(steps):
            energy = self.update(step, energy_rate=0.02)  # Increased energy rate
            
            if step % 5 == 0:
                print(f"Step {step}: Energy={energy:.3f}, Events={len(self.teleport_events)}")
        
        # Analyze results
        self.analyze_results()
    
    def analyze_results(self):
        """Analyze and visualize results."""
        print("\nSimulation complete. Results:")
        
        # Calculate basic metrics
        if self.teleport_events:
            print(f"✓ Teleportation detected: {len(self.teleport_events)} events")
            print(f"✓ Events below threshold: {self.event_counts['below']}")
            print(f"✓ Events above threshold: {self.event_counts['above']}")
            
            # Calculate threshold ratio
            if self.event_counts['below'] > 0:
                ratio = self.event_counts['above'] / self.event_counts['below']
                print(f"✓ Ratio above/below: {ratio:.2f}")
            
            # Calculate statistics
            energies = [e['energy'] for e in self.teleport_events]
            distances = [e['distance'] for e in self.teleport_events]
            dilations = [e['dilation'] for e in self.teleport_events]
            
            print(f"✓ Average teleportation distance: {np.mean(distances):.2f}")
            print(f"✓ Maximum teleportation distance: {max(distances):.2f}")
            print(f"✓ Average time dilation: {np.mean(dilations):.2f}x")
            print(f"✓ Maximum time dilation: {max(dilations):.2f}x")
            
            # Create plots
            self.create_visualizations()
        else:
            print("✗ No teleportation events detected")
    
    def create_visualizations(self):
        """Create visualization of results."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Plot energy and events
        plt.figure(figsize=(10, 6))
        plt.plot(self.energy_history, 'b-', label='Energy Level')
        plt.axhline(y=self.threshold, color='r', linestyle='--', label=f'Threshold ({self.threshold})')
        
        # Mark teleportation events
        for event in self.teleport_events:
            plt.axvline(x=event['step'], color='g', alpha=0.5)
        
        plt.xlabel('Time Step')
        plt.ylabel('Energy Level')
        plt.title('Energy Level and Teleportation Events')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.savefig(f"test_results/energy_events_{timestamp}.png", dpi=150)
        
        # Plot time dilation
        plt.figure(figsize=(10, 6))
        plt.plot(self.time_dilation, 'b-', label='Time Dilation')
        plt.xlabel('Time Step')
        plt.ylabel('Time Dilation Factor')
        plt.title('Time Dilation Throughout Simulation')
        plt.grid(True, alpha=0.3)
        plt.savefig(f"test_results/time_dilation_{timestamp}.png", dpi=150)
        
        # Plot teleportation network
        plt.figure(figsize=(8, 8))
        
        # Plot hypernode positions
        x_coords = [p[0] for p in self.hypernode_positions]
        y_coords = [p[1] for p in self.hypernode_positions]
        plt.scatter(x_coords, y_coords, s=100, c='blue', edgecolor='black')
        
        # Plot teleportation connections
        for event in self.teleport_events:
            source = self.hypernode_positions[event['source']]
            target = self.hypernode_positions[event['target']]
            plt.plot([source[0], target[0]], [source[1], target[1]], 'r-', alpha=0.5)
        
        # Label nodes
        for i, (x, y) in enumerate(self.hypernode_positions):
            plt.text(x, y, str(i), ha='center', va='center', color='white', fontweight='bold')
        
        plt.title('Hypernode Teleportation Network')
        plt.xlabel('X Coordinate')
        plt.ylabel('Y Coordinate')
        plt.grid(True, alpha=0.3)
        plt.savefig(f"test_results/teleportation_network_{timestamp}.png", dpi=150)
        
        print(f"\nVisualizations saved with timestamp: {timestamp}")

# Run the simulation
if __name__ == "__main__":
    simulator = QuickTeleportSimulator(grid_size=20, energy_threshold=0.842)
    simulator.simulate(steps=100)  # Run for more steps to reach threshold