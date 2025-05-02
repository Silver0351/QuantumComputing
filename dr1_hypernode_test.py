"""
DR=1 Hypernode Dimensional Teleportation Test

This script tests whether DR=1 hypernodes in our 495-proton system can facilitate
energy "teleportation" across the system through higher dimensional pathways.

This is a simplified simulation that focuses on directly testing:
1. Energy disappearance/reappearance patterns at the threshold
2. Distance-dependent teleportation probability
3. Time dilation effects during teleportation
4. Preferential teleportation between certain hypernode pairs
"""

import numpy as np
import matplotlib.pyplot as plt
import os
from datetime import datetime

# Create results directory
os.makedirs("dr1_results", exist_ok=True)

class DR1TeleportationTest:
    """
    Simplified test of DR=1 hypernode dimensional teleportation,
    directly modeling quantum teleportation-like behavior.
    """
    
    def __init__(self, threshold=0.842, time_dilation_max=16.8):
        """Initialize simulation."""
        # System parameters
        self.threshold = threshold
        self.time_dilation_max = time_dilation_max
        
        # Create 9 hypernodes in a 3x3 grid
        spacing = 5  # Grid spacing
        self.hypernodes = []
        for i in range(3):
            for j in range(3):
                self.hypernodes.append((i*spacing, j*spacing))
        
        # Calculate distances between all hypernode pairs
        self.distances = {}
        for i in range(9):
            for j in range(i+1, 9):
                x1, y1 = self.hypernodes[i]
                x2, y2 = self.hypernodes[j]
                dist = np.sqrt((x2-x1)**2 + (y2-y1)**2)
                self.distances[(i,j)] = dist
                self.distances[(j,i)] = dist
        
        # Track results
        self.energy_level = 0.0
        self.teleportation_events = []
        self.energy_history = []
        self.time_dilation_history = []
        self.event_count_by_threshold = {'below': 0, 'above': 0}
    
    def calculate_time_dilation(self, energy_level):
        """Calculate time dilation based on energy level."""
        # Sigmoid function centered on threshold
        k = 15  # Steepness
        max_dilation = self.time_dilation_max
        
        dilation = 1 + (max_dilation - 1) * (1 / (1 + np.exp(-k * (energy_level - self.threshold))))
        return dilation
    
    def teleportation_probability(self, energy_level, distance):
        """
        Calculate teleportation probability based on energy level and distance.
        - Higher energy = higher probability
        - Longer distance = lower probability
        - Dramatic increase at threshold
        """
        # Base probability increases with energy
        base_prob = 1 / (1 + np.exp(-10 * (energy_level - self.threshold)))
        
        # Distance penalty (normalized to max possible distance)
        max_distance = 5 * np.sqrt(2)  # Maximum possible in our grid
        distance_factor = np.exp(-2 * distance / max_distance)
        
        return base_prob * distance_factor
    
    def simulate_step(self, energy_increase=0.02):
        """Simulate one time step."""
        # Increase energy level
        self.energy_level += energy_increase
        self.energy_history.append(self.energy_level)
        
        # Calculate time dilation
        time_dilation = self.calculate_time_dilation(self.energy_level)
        self.time_dilation_history.append(time_dilation)
        
        # Check for teleportation events between all hypernode pairs
        events = []
        
        # Try all possible pairs
        for i in range(9):
            for j in range(9):
                if i == j:
                    continue
                    
                # Get distance
                distance = self.distances[(i,j)]
                
                # Calculate teleportation probability
                p = self.teleportation_probability(self.energy_level, distance)
                
                # Random check for teleportation
                if np.random.random() < p:
                    event = {
                        'step': len(self.energy_history) - 1,
                        'source': i,
                        'target': j,
                        'distance': distance,
                        'energy': self.energy_level,
                        'time_dilation': time_dilation
                    }
                    events.append(event)
                    
                    # Count by threshold
                    if self.energy_level < self.threshold:
                        self.event_count_by_threshold['below'] += 1
                    else:
                        self.event_count_by_threshold['above'] += 1
        
        # Add events to history
        self.teleportation_events.extend(events)
        
        return len(events)
    
    def simulate(self, steps=100):
        """Run full simulation."""
        print(f"Running DR=1 Hypernode Teleportation Test with {steps} steps")
        print(f"Threshold: {self.threshold}, Max Time Dilation: {self.time_dilation_max}x")
        
        # Reset tracking
        self.energy_level = 0.0
        self.teleportation_events = []
        self.energy_history = []
        self.time_dilation_history = []
        self.event_count_by_threshold = {'below': 0, 'above': 0}
        
        # Run simulation
        for step in range(steps):
            events = self.simulate_step()
            
            if step % 10 == 0 or events > 0:
                print(f"Step {step}: Energy={self.energy_level:.3f}, " +
                      f"Events={events}, Total={len(self.teleportation_events)}")
                
                if events > 0:
                    print(f"  - Time Dilation: {self.time_dilation_history[-1]:.2f}x")
        
        # Analyze results
        self.analyze_results()
    
    def analyze_results(self):
        """Analyze simulation results."""
        print("\nSimulation complete. Results:")
        
        if not self.teleportation_events:
            print("✗ No teleportation events detected")
            return
        
        # Basic count statistics
        total_events = len(self.teleportation_events)
        below_events = self.event_count_by_threshold['below'] 
        above_events = self.event_count_by_threshold['above']
        
        print(f"✓ Total teleportation events: {total_events}")
        print(f"✓ Events below threshold: {below_events}")
        print(f"✓ Events above threshold: {above_events}")
        
        if below_events > 0:
            ratio = above_events / below_events
            print(f"✓ Ratio of above/below events: {ratio:.2f}")
        
        # Time dilation analysis
        event_dilations = [e['time_dilation'] for e in self.teleportation_events]
        print(f"✓ Average time dilation during teleportation: {np.mean(event_dilations):.2f}x")
        print(f"✓ Maximum time dilation observed: {max(event_dilations):.2f}x")
        
        # Distance analysis
        event_distances = [e['distance'] for e in self.teleportation_events]
        print(f"✓ Average teleportation distance: {np.mean(event_distances):.2f}")
        print(f"✓ Maximum teleportation distance: {max(event_distances):.2f}")
        
        # Most common pairs analysis
        pair_counts = {}
        for event in self.teleportation_events:
            pair = (event['source'], event['target'])
            pair_counts[pair] = pair_counts.get(pair, 0) + 1
        
        top_pairs = sorted(pair_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        print("\nMost active teleportation pairs:")
        for (i, j), count in top_pairs:
            print(f"  - Node {i} → Node {j}: {count} events ({count/total_events*100:.1f}%)")
        
        # Create visualizations
        self.create_visualizations()
    
    def create_visualizations(self):
        """Create visualizations of the results."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Plot energy and teleportation events
        plt.figure(figsize=(12, 6))
        plt.plot(self.energy_history, 'b-', label='Energy Level')
        plt.axhline(y=self.threshold, color='r', linestyle='--', 
                   label=f'Threshold ({self.threshold})')
        
        # Mark teleportation events
        for event in self.teleportation_events:
            plt.axvline(x=event['step'], color='g', alpha=0.3, linewidth=1)
        
        plt.xlabel('Time Step')
        plt.ylabel('Energy Level')
        plt.title('Energy Level and Teleportation Events')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"dr1_results/energy_events_{timestamp}.png", dpi=150)
        
        # Plot time dilation
        plt.figure(figsize=(12, 6))
        plt.plot(self.time_dilation_history, 'b-', label='Time Dilation Factor')
        plt.axhline(y=1, color='k', linestyle='-', alpha=0.3)
        
        # Mark threshold crossing
        threshold_step = None
        for i, e in enumerate(self.energy_history):
            if e >= self.threshold and (i == 0 or self.energy_history[i-1] < self.threshold):
                threshold_step = i
                break
        
        if threshold_step is not None:
            plt.axvline(x=threshold_step, color='r', linestyle='--', 
                       label=f'Threshold Crossed')
        
        # Mark teleportation events
        for event in self.teleportation_events:
            plt.plot(event['step'], event['time_dilation'], 'ro', alpha=0.5, markersize=5)
        
        plt.xlabel('Time Step')
        plt.ylabel('Time Dilation Factor')
        plt.title('Time Dilation Throughout Simulation')
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f"dr1_results/time_dilation_{timestamp}.png", dpi=150)
        
        # Plot teleportation network
        plt.figure(figsize=(10, 10))
        
        # Plot hypernodes
        x_coords = [p[0] for p in self.hypernodes]
        y_coords = [p[1] for p in self.hypernodes]
        plt.scatter(x_coords, y_coords, s=150, c='blue', edgecolor='black', zorder=10)
        
        # Count teleportations between pairs
        edge_weights = {}
        for event in self.teleportation_events:
            i, j = event['source'], event['target']
            key = (min(i, j), max(i, j))  # Undirected edge
            edge_weights[key] = edge_weights.get(key, 0) + 1
        
        # Normalize weights
        max_weight = max(edge_weights.values()) if edge_weights else 1
        
        # Plot weighted connections
        for (i, j), weight in edge_weights.items():
            # Get positions
            x1, y1 = self.hypernodes[i]
            x2, y2 = self.hypernodes[j]
            
            # Calculate line properties
            width = 1 + 5 * (weight / max_weight)
            alpha = 0.3 + 0.7 * (weight / max_weight)
            
            # Draw connection
            plt.plot([x1, x2], [y1, y2], 'r-', linewidth=width, alpha=alpha)
        
        # Label nodes
        for i, (x, y) in enumerate(self.hypernodes):
            plt.text(x, y, str(i), fontsize=12, ha='center', va='center', 
                    color='white', fontweight='bold', zorder=20)
        
        plt.title('DR=1 Hypernode Teleportation Network')
        plt.xlabel('X Coordinate')
        plt.ylabel('Y Coordinate')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(f"dr1_results/teleportation_network_{timestamp}.png", dpi=150)
        
        # Plot energy vs. teleportation frequency
        # Group by energy level ranges
        energy_ranges = np.linspace(0, max(self.energy_history), 20)
        event_counts = [0] * (len(energy_ranges) - 1)
        
        for event in self.teleportation_events:
            energy = event['energy']
            for i in range(len(energy_ranges) - 1):
                if energy_ranges[i] <= energy < energy_ranges[i+1]:
                    event_counts[i] += 1
                    break
        
        # Create bar chart
        plt.figure(figsize=(12, 6))
        plt.bar((energy_ranges[:-1] + energy_ranges[1:]) / 2, event_counts, 
               width=np.diff(energy_ranges), alpha=0.7, color='blue')
        plt.axvline(x=self.threshold, color='r', linestyle='--', 
                   label=f'Threshold ({self.threshold})')
        plt.xlabel('Energy Level')
        plt.ylabel('Number of Teleportation Events')
        plt.title('Teleportation Events by Energy Level')
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f"dr1_results/events_by_energy_{timestamp}.png", dpi=150)
        
        print(f"\nVisualizations saved with timestamp: {timestamp}")

# Run the simulation
if __name__ == "__main__":
    simulator = DR1TeleportationTest(threshold=0.842, time_dilation_max=16.8)
    simulator.simulate(steps=150)