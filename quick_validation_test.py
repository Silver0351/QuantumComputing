"""
Quick Validation Test for 518/118 Coupled System

This script runs a smaller scale simulation of the coupled system to quickly
validate the key theoretical principles without the full computational overhead.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import time
import os

# Create directories for results
if not os.path.exists('validation_results'):
    os.makedirs('validation_results')

class QuickValidationSimulator:
    """
    Simplified simulator to quickly validate key principles of the 518/118 coupled system.
    Uses smaller grid size and fewer time steps for faster execution.
    """
    
    def __init__(self, config1=518, config2=118, grid_size=25, time_steps=30):
        """
        Initialize the simulator with reduced complexity.
        
        Args:
            config1: First configuration element count
            config2: Second configuration element count
            grid_size: Size of grid (smaller for faster simulation)
            time_steps: Number of time steps to simulate
        """
        self.config1 = config1
        self.config2 = config2
        self.grid_size = grid_size
        self.time_steps = time_steps
        
        # Digital roots
        self.dr1 = self._digital_root(config1)
        self.dr2 = self._digital_root(config2)
        self.total_dr = self._digital_root(config1 + config2)
        
        # Initialize fields
        self.field1 = np.zeros((grid_size, grid_size))
        self.field2 = np.zeros((grid_size, grid_size))
        
        # Teleportation counters
        self.teleport_1to2 = 0
        self.teleport_2to1 = 0
        
        # Metrics collections
        self.stability_values = []
        self.symmetry_values = []
        self.coherence_values = []
        self.polarity_values = []
        
        print(f"Initialized quick validation simulator:")
        print(f"System 1: {config1} elements (DR={self.dr1})")
        print(f"System 2: {config2} elements (DR={self.dr2})")
        print(f"Total: {config1 + config2} elements (DR={self.total_dr})")
        print(f"Using {grid_size}x{grid_size} grid and {time_steps} time steps")
    
    def _digital_root(self, n):
        """Calculate digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _initialize_fields(self):
        """Initialize field values based on digital root patterns."""
        center = self.grid_size // 2
        
        # System 1 (518) - centered pattern with DR=5 emphasis
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                # Distance from center
                dist = np.sqrt((i - center)**2 + (j - center)**2)
                if dist < self.grid_size // 3:
                    # Inner region - higher concentration of DR=5
                    if (i + j) % 9 == 5 or (i * j) % 9 == 5:
                        self.field1[i, j] = 5
                    elif (i + j) % 9 == 1 or (i * j) % 9 == 1:
                        self.field1[i, j] = 1
                    elif (i + j) % 9 in [3, 6, 9]:
                        self.field1[i, j] = (i + j) % 9
                    else:
                        self.field1[i, j] = 0
                
        # System 2 (118) - centered pattern with DR=1 emphasis
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                # Distance from center
                dist = np.sqrt((i - center)**2 + (j - center)**2)
                if dist < self.grid_size // 3:
                    # Inner region - higher concentration of DR=1
                    if (i + j) % 9 == 1 or (i * j) % 9 == 1:
                        self.field2[i, j] = 1
                    elif (i + j) % 9 == 5 or (i * j) % 9 == 5:
                        self.field2[i, j] = 5
                    elif (i + j) % 9 in [3, 6, 9]:
                        self.field2[i, j] = (i + j) % 9
                    else:
                        self.field2[i, j] = 0
    
    def _initialize_energy(self):
        """Initialize energy values in both fields."""
        # Energy proportional to digital root values
        energy1 = np.zeros_like(self.field1, dtype=float)
        energy2 = np.zeros_like(self.field2, dtype=float)
        
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if self.field1[i, j] > 0:
                    energy1[i, j] = self.field1[i, j] / 9.0
                
                if self.field2[i, j] > 0:
                    energy2[i, j] = self.field2[i, j] / 9.0
        
        return energy1, energy2
    
    def simulate(self):
        """Run the quick validation simulation."""
        print(f"\nRunning quick validation simulation for {self.time_steps} steps...")
        start_time = time.time()
        
        # Initialize fields and energy
        self._initialize_fields()
        energy1, energy2 = self._initialize_energy()
        
        # Store field snapshots for visualization
        snapshots1 = [energy1.copy()]
        snapshots2 = [energy2.copy()]
        
        # Main simulation loop
        for t in range(1, self.time_steps + 1):
            print(f"Step {t}/{self.time_steps}")
            
            # 1. Propagate energy within each system
            energy1 = self._propagate_energy(energy1, self.field1)
            energy2 = self._propagate_energy(energy2, self.field2)
            
            # 2. Process quantum tunneling between systems
            energy1, energy2 = self._process_tunneling(energy1, energy2)
            
            # 3. Check for teleportation events
            self._detect_teleportation(energy1, energy2)
            
            # 4. Calculate metrics
            stability = self._calculate_stability(energy1, energy2)
            symmetry = self._calculate_symmetry(energy1, energy2)
            coherence = self._calculate_coherence(energy1, energy2)
            polarity = self._calculate_polarity_balance(energy1, energy2)
            
            # Store metrics
            self.stability_values.append(stability)
            self.symmetry_values.append(symmetry)
            self.coherence_values.append(coherence)
            self.polarity_values.append(polarity)
            
            # Store field snapshots at specific intervals
            if t == self.time_steps // 3 or t == 2 * self.time_steps // 3 or t == self.time_steps:
                snapshots1.append(energy1.copy())
                snapshots2.append(energy2.copy())
        
        # Calculate final metrics (average of last 10 steps)
        final_metrics = {
            'stability': np.mean(self.stability_values[-10:]),
            'symmetry': np.mean(self.symmetry_values[-10:]),
            'field_coherence': np.mean(self.coherence_values[-10:]),
            'polarity_balance': np.mean(self.polarity_values[-10:]),
            'teleportation_count': self.teleport_1to2 + self.teleport_2to1,
            'teleportation_1to2_percent': self.teleport_1to2 / (self.teleport_1to2 + self.teleport_2to1) * 100 
                if (self.teleport_1to2 + self.teleport_2to1) > 0 else 0,
            'teleportation_2to1_percent': self.teleport_2to1 / (self.teleport_1to2 + self.teleport_2to1) * 100
                if (self.teleport_1to2 + self.teleport_2to1) > 0 else 0
        }
        
        # Create visualizations
        self._visualize_fields(snapshots1, snapshots2)
        self._visualize_metrics()
        
        elapsed = time.time() - start_time
        print(f"\nSimulation completed in {elapsed:.2f} seconds")
        print(f"Total teleportation events: {final_metrics['teleportation_count']}")
        print(f"Direction preference: {final_metrics['teleportation_1to2_percent']:.1f}% (1→2), "
             f"{final_metrics['teleportation_2to1_percent']:.1f}% (2→1)")
        
        return final_metrics
    
    def _propagate_energy(self, energy, field):
        """Propagate energy within a single system."""
        new_energy = np.zeros_like(energy)
        
        # Simple diffusion with neighbor averaging
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Average of neighbors
                avg = (energy[i-1, j] + energy[i+1, j] + energy[i, j-1] + energy[i, j+1]) / 4.0
                
                # Apply digital root influences
                if field[i, j] == 5:  # Golden ratio influence
                    new_energy[i, j] = 0.6 * energy[i, j] + 0.4 * avg * 1.1
                elif field[i, j] == 1:  # Hypernode influence
                    new_energy[i, j] = 0.5 * energy[i, j] + 0.5 * avg * 1.05
                elif field[i, j] in [3, 6, 9]:  # Tesla node influence
                    new_energy[i, j] = 0.4 * energy[i, j] + 0.6 * avg * 1.2
                else:
                    new_energy[i, j] = 0.5 * energy[i, j] + 0.5 * avg
        
        return new_energy
    
    def _process_tunneling(self, energy1, energy2):
        """Process quantum tunneling between systems."""
        new_energy1 = energy1.copy()
        new_energy2 = energy2.copy()
        
        # Find corresponding elements for tunneling
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Only process tunneling for non-zero fields
                if self.field1[i, j] > 0 and self.field2[i, j] > 0:
                    # Energy flows toward lower energy state
                    diff = energy1[i, j] - energy2[i, j]
                    
                    # Apply tunneling based on field types
                    if self.field1[i, j] == self.field2[i, j]:
                        # Same digital root - stronger tunneling
                        tunnel_strength = 0.15
                    elif (self.field1[i, j] in [3, 6, 9] and self.field2[i, j] in [3, 6, 9]):
                        # Tesla node to Tesla node - very strong tunneling
                        tunnel_strength = 0.2
                    else:
                        # Different digital roots - weaker tunneling
                        tunnel_strength = 0.1
                    
                    # Calculate transfer
                    transfer = diff * tunnel_strength
                    
                    # Apply transfer
                    new_energy1[i, j] -= transfer
                    new_energy2[i, j] += transfer
        
        return new_energy1, new_energy2
    
    def _detect_teleportation(self, energy1, energy2):
        """Detect teleportation events between systems."""
        threshold = 0.1  # Minimum energy change to qualify as teleportation
        
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Only check hypernodes (DR=1)
                if self.field1[i, j] == 1 and self.field2[i, j] == 1:
                    # Calculate energy change beyond normal diffusion
                    neighbors1 = [energy1[i-1, j], energy1[i+1, j], energy1[i, j-1], energy1[i, j+1]]
                    neighbors2 = [energy2[i-1, j], energy2[i+1, j], energy2[i, j-1], energy2[i, j+1]]
                    
                    avg1 = sum(neighbors1) / 4.0
                    avg2 = sum(neighbors2) / 4.0
                    
                    diff1 = energy1[i, j] - avg1
                    diff2 = energy2[i, j] - avg2
                    
                    # Check for teleportation (sudden energy change beyond diffusion)
                    if diff1 < -threshold and diff2 > threshold:
                        # Teleportation from system 1 to 2
                        self.teleport_1to2 += 1
                    elif diff1 > threshold and diff2 < -threshold:
                        # Teleportation from system 2 to 1
                        self.teleport_2to1 += 1
    
    def _calculate_stability(self, energy1, energy2):
        """Calculate stability metric."""
        # Stability measured as inverse of standard deviation
        # Lower variability = higher stability
        std1 = np.std(energy1)
        std2 = np.std(energy2)
        
        # Normalize to 0-1 range where 1 is most stable
        stability = 1.0 - min(1.0, (std1 + std2) / 2.0)
        
        return stability
    
    def _calculate_symmetry(self, energy1, energy2):
        """Calculate symmetry metric."""
        center = self.grid_size // 2
        
        # Check rotational symmetry - compare opposite points
        diffs = []
        for i in range(1, self.grid_size//2):
            # Check points at opposite sides of center
            diff1 = abs(energy1[center+i, center] - energy1[center-i, center])
            diff2 = abs(energy1[center, center+i] - energy1[center, center-i])
            diff3 = abs(energy2[center+i, center] - energy2[center-i, center])
            diff4 = abs(energy2[center, center+i] - energy2[center, center-i])
            
            diffs.extend([diff1, diff2, diff3, diff4])
        
        # Average difference - lower = more symmetrical
        if diffs:
            avg_diff = sum(diffs) / len(diffs)
            # Convert to 0-1 scale where 1 is perfect symmetry
            symmetry = 1.0 - min(1.0, avg_diff)
            return symmetry
        else:
            return 0.0
    
    def _calculate_coherence(self, energy1, energy2):
        """Calculate field coherence metric."""
        # Use energy gradient magnitude to measure coherence
        gradients1 = []
        gradients2 = []
        
        for i in range(1, self.grid_size-1):
            for j in range(1, self.grid_size-1):
                # Compute gradient magnitude
                dx1 = (energy1[i+1, j] - energy1[i-1, j]) / 2.0
                dy1 = (energy1[i, j+1] - energy1[i, j-1]) / 2.0
                
                dx2 = (energy2[i+1, j] - energy2[i-1, j]) / 2.0
                dy2 = (energy2[i, j+1] - energy2[i, j-1]) / 2.0
                
                grad1 = np.sqrt(dx1**2 + dy1**2)
                grad2 = np.sqrt(dx2**2 + dy2**2)
                
                gradients1.append(grad1)
                gradients2.append(grad2)
        
        # Calculate coherence as inverse of average gradient magnitude
        # Lower gradient = smoother field = higher coherence
        if gradients1 and gradients2:
            avg_grad1 = sum(gradients1) / len(gradients1)
            avg_grad2 = sum(gradients2) / len(gradients2)
            
            # Convert to 0-1 scale where 1 is high coherence
            coherence = 1.0 - min(1.0, (avg_grad1 + avg_grad2) / 2.0)
            return coherence
        else:
            return 0.0
    
    def _calculate_polarity_balance(self, energy1, energy2):
        """Calculate polarity balance between systems."""
        # Total energy in each system
        total1 = np.sum(energy1)
        total2 = np.sum(energy2)
        
        # Calculate ratio - ideally close to golden ratio
        phi = (1 + np.sqrt(5)) / 2  # Golden ratio
        
        if total1 > 0 and total2 > 0:
            # Use larger/smaller ratio
            ratio = max(total1, total2) / min(total1, total2)
            
            # Balance is better when ratio is closer to golden ratio
            balance = 1.0 - min(1.0, abs(ratio - phi) / phi)
            return balance
        else:
            return 0.0
    
    def _visualize_fields(self, snapshots1, snapshots2):
        """Visualize field evolution."""
        if not snapshots1 or not snapshots2:
            return
            
        fig, axes = plt.subplots(2, len(snapshots1), figsize=(4*len(snapshots1), 6))
        cmap = plt.cm.viridis
        
        for i, (snap1, snap2) in enumerate(zip(snapshots1, snapshots2)):
            step = "Start" if i == 0 else f"Step {i * self.time_steps//len(snapshots1)}"
            
            # System 1
            im1 = axes[0, i].imshow(snap1, cmap=cmap)
            axes[0, i].set_title(f"System 1 ({self.config1}, DR={self.dr1}) - {step}")
            axes[0, i].set_xticks([])
            axes[0, i].set_yticks([])
            
            # System 2
            im2 = axes[1, i].imshow(snap2, cmap=cmap)
            axes[1, i].set_title(f"System 2 ({self.config2}, DR={self.dr2}) - {step}")
            axes[1, i].set_xticks([])
            axes[1, i].set_yticks([])
        
        plt.colorbar(im1, ax=axes[0, :].ravel().tolist(), label='Energy Level')
        plt.colorbar(im2, ax=axes[1, :].ravel().tolist(), label='Energy Level')
        
        plt.tight_layout()
        plt.savefig(f"validation_results/field_evolution_{self.config1}_{self.config2}.png", dpi=150)
        plt.close()
    
    def _visualize_metrics(self):
        """Visualize metrics evolution."""
        if not self.stability_values:
            return
            
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        steps = range(1, len(self.stability_values) + 1)
        
        # Plot stability and symmetry
        ax1.plot(steps, self.stability_values, 'b-', label='Stability')
        ax1.plot(steps, self.symmetry_values, 'g-', label='Symmetry')
        ax1.set_xlabel('Simulation Step')
        ax1.set_ylabel('Metric Value (0-1)')
        ax1.set_title('Stability and Symmetry Evolution')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Plot coherence and polarity
        ax2.plot(steps, self.coherence_values, 'r-', label='Coherence')
        ax2.plot(steps, self.polarity_values, 'c-', label='Polarity Balance')
        ax2.set_xlabel('Simulation Step')
        ax2.set_ylabel('Metric Value (0-1)')
        ax2.set_title('Coherence and Polarity Evolution')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f"validation_results/metrics_evolution_{self.config1}_{self.config2}.png", dpi=150)
        plt.close()
        
        # Create teleportation summary chart
        fig, ax = plt.subplots(figsize=(8, 6))
        
        labels = ['System 1 → 2', 'System 2 → 1']
        sizes = [self.teleport_1to2, self.teleport_2to1]
        colors = ['#66b3ff', '#ff9999']
        
        # Avoid division by zero
        if sum(sizes) > 0:
            percentages = [100 * s / sum(sizes) for s in sizes]
            labels = [f'{l}\n{p:.1f}%' for l, p in zip(labels, percentages)]
        
        ax.pie(sizes, labels=labels, colors=colors, autopct='', startangle=90, wedgeprops={'edgecolor': 'w'})
        ax.axis('equal')
        ax.set_title(f'Teleportation Direction Preference\nTotal Events: {sum(sizes)}')
        
        plt.tight_layout()
        plt.savefig(f"validation_results/teleportation_{self.config1}_{self.config2}.png", dpi=150)
        plt.close()

def compare_with_baseline(results):
    """Compare results with baseline 108-element system."""
    # Baseline metrics from previous simulations
    baseline = {
        'stability': 0.89,
        'symmetry': 0.82,
        'field_coherence': 0.78,
        'polarity_balance': 0.72,
        'teleportation_count': 40  # Scaled down for quick simulation
    }
    
    # Calculate improvement percentages
    improvements = {}
    for metric in baseline:
        if metric in results:
            improvements[metric] = (results[metric] / baseline[metric] - 1) * 100
    
    # Create bar chart
    fig, ax = plt.subplots(figsize=(10, 6))
    
    metrics = list(improvements.keys())
    values = [improvements[m] for m in metrics]
    
    colors = ['#ff9999' if v < 0 else '#66b3ff' if v < 50 else '#99ff99' for v in values]
    
    bars = ax.bar(metrics, values, color=colors)
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, height + 1 if height > 0 else height - 8,
                f'{height:.1f}%', ha='center', va='bottom' if height > 0 else 'top')
    
    ax.axhline(y=0, color='gray', linestyle='-', alpha=0.7)
    ax.set_ylabel('Improvement (%)')
    ax.set_title('Performance Improvement: 518/118 vs 108-Element Baseline')
    
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig("validation_results/performance_improvement.png", dpi=150)
    plt.close()
    
    # Print comparison
    print("\nComparison with 108-element baseline:")
    print("-" * 50)
    for metric in sorted(improvements.keys()):
        print(f"{metric.replace('_', ' ').title()}: {improvements[metric]:+.1f}%")
    
    # Calculate average improvement
    avg_improvement = sum(improvements.values()) / len(improvements)
    print(f"\nAverage improvement: {avg_improvement:+.1f}%")
    
    return improvements

def main():
    """Run the quick validation test."""
    print("==== Quick Validation Test for 518/118 Coupled System ====")
    
    # Run simulation
    simulator = QuickValidationSimulator(config1=518, config2=118, grid_size=25, time_steps=30)
    results = simulator.simulate()
    
    # Compare with baseline
    improvements = compare_with_baseline(results)
    
    print("\nValidation complete. Results and visualizations saved to 'validation_results' directory.")
    
    # Final assessment
    avg_improvement = sum(improvements.values()) / len(improvements)
    if avg_improvement > 40:
        print("\nVALIDATION ASSESSMENT: The simulation strongly confirms our theoretical predictions")
        print("about the enhanced capabilities of the 518/118 coupled system.")
    elif avg_improvement > 20:
        print("\nVALIDATION ASSESSMENT: The simulation supports our theoretical predictions")
        print("about the improved capabilities of the 518/118 coupled system.")
    elif avg_improvement > 0:
        print("\nVALIDATION ASSESSMENT: The simulation shows modest improvements")
        print("for the 518/118 coupled system, partially confirming our theories.")
    else:
        print("\nVALIDATION ASSESSMENT: The simulation does not support our theoretical predictions.")
        print("Further refinement of the model may be necessary.")

if __name__ == "__main__":
    main()