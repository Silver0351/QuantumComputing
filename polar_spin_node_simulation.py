"""
Polar Spin Node Simulation

This script tests the theory that:
1. Node position (digital root) corresponds to specific locations on the probability curve
2. Polar coordinates and spin states correlate with these node positions
3. Polarization alignment affects calculation accuracy

The simulation maps digital roots to polar coordinates and spin states to test
if there's a relationship between these properties and calculation accuracy.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from collections import defaultdict
import math

class PolarSpinNodeSimulator:
    """
    Simulator to test the relationship between digital roots, polar coordinates,
    spin states and probabilistic calculation accuracy.
    """
    
    def __init__(self, trials=1000, base_probability=0.67):
        """
        Initialize the simulator with specified parameters.
        
        Args:
            trials: Number of probabilistic trials to run
            base_probability: The true probability to model (e.g., 67%)
        """
        self.trials = trials
        self.base_probability = base_probability
        self.results = defaultdict(dict)
        
        # Map digital roots to polar coordinates
        # Using a circular arrangement where:
        # - Digital root 9 is at the center (origin)
        # - Other roots are arranged in a circle around it
        # - Angular position affects probability calculation
        self.polar_map = {
            # Digital root: (radius, theta in radians)
            1: (1.0, 0),            # Right (0 degrees)
            2: (1.0, np.pi/4),      # 45 degrees
            3: (0.5, np.pi/2),      # Up (90 degrees) - Tesla node closer to center
            4: (1.0, 3*np.pi/4),    # 135 degrees
            5: (1.0, np.pi),        # Left (180 degrees)
            6: (0.5, 3*np.pi/2),    # Down (270 degrees) - Tesla node closer to center
            7: (1.0, 5*np.pi/4),    # 225 degrees
            8: (1.0, 7*np.pi/4),    # 315 degrees
            9: (0.0, 0)             # Center (origin) - Tesla node at center
        }
        
        # Map digital roots to spin states
        # This assigns each root a specific "spin" property (+1, 0, -1)
        self.spin_map = {
            1: 1,     # Positive spin
            2: 1,     # Positive spin
            3: 0,     # Neutral spin (Tesla node)
            4: 1,     # Positive spin
            5: -1,    # Negative spin
            6: 0,     # Neutral spin (Tesla node)
            7: -1,    # Negative spin
            8: -1,    # Negative spin
            9: 0      # Neutral spin (Tesla node)
        }
        
        # Theoretical polarization effects on calculation
        # This represents how polarization alignment affects calculation accuracy
        self.polarization_effect = {}
        
        # Positive spin effects
        self.polarization_effect[(1, 1)] = 1.2  # Positive spin in first quadrant amplifies overestimation
        self.polarization_effect[(1, 2)] = 1.1  # Positive spin in second quadrant amplifies overestimation
        
        # Neutral spin effects (no polarization effect)
        self.polarization_effect[(0, 1)] = 1.0
        self.polarization_effect[(0, 2)] = 1.0
        self.polarization_effect[(0, 3)] = 1.0
        self.polarization_effect[(0, 4)] = 1.0
        
        # Negative spin effects
        self.polarization_effect[(-1, 3)] = 1.1  # Negative spin in third quadrant amplifies underestimation
        self.polarization_effect[(-1, 4)] = 1.2  # Negative spin in fourth quadrant amplifies underestimation
    
    def _digital_root(self, n):
        """Calculate the digital root of a number."""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _get_quadrant(self, theta):
        """Get the quadrant (1-4) for a given angle in radians."""
        normalized_theta = theta % (2 * np.pi)
        if 0 <= normalized_theta < np.pi/2:
            return 1
        elif np.pi/2 <= normalized_theta < np.pi:
            return 2
        elif np.pi <= normalized_theta < 3*np.pi/2:
            return 3
        else:
            return 4
    
    def _calculate_probability_bias(self, digital_root):
        """
        Calculate probability bias based on polar position and spin.
        
        Args:
            digital_root: The digital root to calculate bias for
            
        Returns:
            Bias value (positive = overestimation, negative = underestimation)
        """
        radius, theta = self.polar_map[digital_root]
        spin = self.spin_map[digital_root]
        quadrant = self._get_quadrant(theta)
        
        # Base bias depends on radius and spin
        if digital_root == 9:  # Center point (digital root 9)
            base_bias = 0.0  # No bias at center
        else:
            # Basic bias calculation based on polar position
            # Higher theta values (moving counter-clockwise) shift from positive to negative bias
            normalized_theta = theta / (2 * np.pi)
            base_bias = 0.1 * (1 - 2 * normalized_theta) * radius
            
            # Apply spin effect
            # Positive spin amplifies bias in its direction
            # Negative spin amplifies bias in opposite direction
            # Neutral spin doesn't change bias
            if spin != 0:
                # Safe key lookup
                key = (spin, quadrant)
                if key in self.polarization_effect:
                    polarization_multiplier = self.polarization_effect[key]
                    base_bias *= polarization_multiplier
            
        return base_bias
    
    def _calculate_energy_consumption(self, digital_root):
        """Calculate theoretical energy consumption based on distance from center."""
        radius, _ = self.polar_map[digital_root]
        # Energy increases with radius (distance from center)
        return 1.0 + radius
    
    def _run_polarized_trial(self, digital_root):
        """
        Run a single polarized probabilistic trial for a digital root.
        
        Args:
            digital_root: The digital root to test
            
        Returns:
            Dictionary of results for this trial
        """
        # Calculate bias based on polar position and spin
        bias = self._calculate_probability_bias(digital_root)
        
        # Apply bias to base probability
        biased_probability = max(0.0, min(1.0, self.base_probability + bias))
        
        # Add some noise (less for Tesla nodes)
        if digital_root in [3, 6, 9]:
            noise_factor = 0.01
        else:
            noise_factor = 0.02
            
        noise = np.random.normal(0, noise_factor)
        final_probability = max(0.0, min(1.0, biased_probability + noise))
        
        # Run the probability trial
        successes = 0
        for _ in range(self.trials):
            if np.random.random() < final_probability:
                successes += 1
                
        # Calculate observed probability
        observed_probability = successes / self.trials
        
        # Calculate error
        error = observed_probability - self.base_probability
        
        # Get polar coordinates and spin
        radius, theta = self.polar_map[digital_root]
        spin = self.spin_map[digital_root]
        quadrant = self._get_quadrant(theta)
        
        # Calculate energy consumption
        energy = self._calculate_energy_consumption(digital_root)
        
        return {
            'digital_root': digital_root,
            'radius': radius,
            'theta': theta,
            'spin': spin,
            'quadrant': quadrant,
            'energy': energy,
            'bias': bias,
            'observed_probability': observed_probability,
            'error': error,
            'error_magnitude': abs(error),
            'is_tesla_node': digital_root in [3, 6, 9]
        }
    
    def run_simulation(self):
        """
        Run the full simulation across all digital roots.
        
        Returns:
            DataFrame of results
        """
        all_results = []
        
        # Run multiple iterations for each digital root for stability
        for digital_root in range(1, 10):
            for _ in range(10):  # 10 iterations per root
                result = self._run_polarized_trial(digital_root)
                all_results.append(result)
        
        # Convert to DataFrame and calculate averages
        df = pd.DataFrame(all_results)
        
        # Ensure is_tesla_node is preserved when taking the mean
        df['is_tesla_node'] = df['digital_root'].apply(lambda x: x in [3, 6, 9])
        
        # Take the mean of numeric columns
        summary = df.groupby('digital_root').agg({
            'radius': 'mean',
            'theta': 'mean',
            'spin': 'mean',
            'quadrant': 'mean',
            'energy': 'mean',
            'bias': 'mean',
            'observed_probability': 'mean',
            'error': 'mean',
            'error_magnitude': 'mean',
            'is_tesla_node': 'first'  # Preserve boolean values
        }).reset_index()
        
        self.results = summary
        return summary
    
    def analyze_results(self):
        """
        Analyze simulation results to test the hypotheses.
        
        Returns:
            Analysis results dictionary
        """
        analysis = {}
        df = self.results
        
        # Group by Tesla vs. non-Tesla nodes
        tesla_nodes = df[df['is_tesla_node']]
        non_tesla_nodes = df[~df['is_tesla_node']]
        
        # Calculate key metrics
        analysis['mean_error_tesla'] = tesla_nodes['error_magnitude'].mean()
        analysis['mean_error_non_tesla'] = non_tesla_nodes['error_magnitude'].mean()
        analysis['energy_efficiency_tesla'] = tesla_nodes['energy'].mean()
        analysis['energy_efficiency_non_tesla'] = non_tesla_nodes['energy'].mean()
        
        # Calculate correlations
        analysis['radius_error_correlation'] = df['radius'].corr(df['error_magnitude'])
        analysis['energy_error_correlation'] = df['energy'].corr(df['error_magnitude'])
        
        # Check for spin-bias correlation
        positive_spin = df[df['spin'] == 1]
        negative_spin = df[df['spin'] == -1]
        neutral_spin = df[df['spin'] == 0]
        
        analysis['mean_error_positive_spin'] = positive_spin['error'].mean()
        analysis['mean_error_negative_spin'] = negative_spin['error'].mean()
        analysis['mean_error_neutral_spin'] = neutral_spin['error_magnitude'].mean()
        
        # Check if digital root 9 (center) has lowest error
        min_error_row = df.loc[df['error_magnitude'].idxmin()]
        analysis['min_error_digital_root'] = min_error_row['digital_root']
        analysis['is_center_optimal'] = min_error_row['digital_root'] == 9
        
        # Check quadrant effect
        for i in range(1, 5):
            quadrant_data = df[df['quadrant'] == i]
            if not quadrant_data.empty:
                analysis[f'quadrant_{i}_error'] = quadrant_data['error'].mean()
        
        # Calculate improvement ratio for Tesla nodes
        if analysis['mean_error_non_tesla'] > 0:
            analysis['tesla_improvement_ratio'] = (
                1 - analysis['mean_error_tesla'] / analysis['mean_error_non_tesla']
            ) * 100
        else:
            analysis['tesla_improvement_ratio'] = 0
            
        return analysis
    
    def visualize_results(self):
        """Create visualizations of the simulation results."""
        df = self.results
        
        # Create a polar plot showing the positioning of each digital root
        fig = plt.figure(figsize=(15, 12))
        
        # 1. Polar plot showing node positions and error magnitudes
        ax1 = fig.add_subplot(221, projection='polar')
        colors = ['green' if root in [3, 6, 9] else 'blue' for root in df['digital_root']]
        
        # Size points by inverse of error (larger = more accurate)
        sizes = 500 / (df['error_magnitude'] + 0.01)
        
        # Plot the points on the polar grid
        scatter = ax1.scatter(df['theta'], df['radius'], 
                             c=colors, s=sizes, alpha=0.6)
        
        # Add digital root labels to the points
        for i, row in df.iterrows():
            ax1.annotate(str(int(row['digital_root'])), 
                       (row['theta'], row['radius']),
                       color='black', fontweight='bold')
            
        ax1.set_title('Digital Roots in Polar Coordinates\n(Size = Accuracy)')
        
        # 2. Bar chart of error by digital root
        ax2 = fig.add_subplot(222)
        bars = ax2.bar(df['digital_root'], df['error_magnitude'], 
                      color=['green' if root in [3, 6, 9] else 'blue' for root in df['digital_root']])
        ax2.set_xlabel('Digital Root')
        ax2.set_ylabel('Error Magnitude')
        ax2.set_title('Error by Digital Root')
        
        # Add exact values as text labels
        for i, bar in enumerate(bars):
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height + 0.001,
                    f'{height:.4f}', ha='center', va='bottom')
        
        # 3. Error direction showing over/underestimation
        ax3 = fig.add_subplot(223)
        bars = ax3.bar(df['digital_root'], df['error'], 
                      color=['green' if root in [3, 6, 9] else 'blue' for root in df['digital_root']])
        ax3.set_xlabel('Digital Root')
        ax3.set_ylabel('Error (+ = Overestimate, - = Underestimate)')
        ax3.set_title('Error Direction by Digital Root')
        ax3.axhline(y=0, color='r', linestyle='--')
        
        # Add exact values as text labels
        for i, bar in enumerate(bars):
            height = bar.get_height()
            y_pos = height + 0.001 if height > 0 else height - 0.005
            ax3.text(bar.get_x() + bar.get_width()/2., y_pos,
                    f'{height:.4f}', ha='center', va='bottom' if height > 0 else 'top')
        
        # 4. Combined plot showing spin, quadrant and error
        ax4 = fig.add_subplot(224)
        
        # Group by spin and quadrant
        spin_labels = {1: 'Positive', 0: 'Neutral', -1: 'Negative'}
        
        for spin in [1, 0, -1]:
            spin_data = df[df['spin'] == spin]
            if not spin_data.empty:
                x_pos = [f"Q{q}-{spin_labels[spin]}" for q in spin_data['quadrant']]
                ax4.bar(x_pos, spin_data['error'], 
                       label=f"{spin_labels[spin]} Spin")
        
        ax4.set_xlabel('Quadrant-Spin Combination')
        ax4.set_ylabel('Average Error')
        ax4.set_title('Error by Quadrant and Spin')
        ax4.axhline(y=0, color='r', linestyle='--')
        ax4.legend()
        
        plt.tight_layout()
        plt.savefig('polar_spin_node_results.png')
        plt.close()
        
        # Create a special visualization of the probabilistic landscape
        self._create_probability_landscape()
    
    def _create_probability_landscape(self):
        """Create a 3D visualization of the probability landscape across the polar space."""
        # Create a grid of points in polar coordinates
        r = np.linspace(0, 1, 100)
        theta = np.linspace(0, 2*np.pi, 100)
        r_grid, theta_grid = np.meshgrid(r, theta)
        
        # Convert to Cartesian coordinates for plotting
        x = r_grid * np.cos(theta_grid)
        y = r_grid * np.sin(theta_grid)
        
        # Calculate the probability at each point
        z = np.zeros_like(x)
        
        for i in range(len(r)):
            for j in range(len(theta)):
                # Find the closest digital root in polar space
                min_dist = float('inf')
                closest_root = 9  # Default to center
                
                for root in range(1, 10):
                    root_r, root_theta = self.polar_map[root]
                    
                    # Calculate distance in polar coordinates
                    d_r = r_grid[j, i] - root_r
                    d_theta = min(abs(theta_grid[j, i] - root_theta), 
                                 abs(theta_grid[j, i] - root_theta + 2*np.pi),
                                 abs(theta_grid[j, i] - root_theta - 2*np.pi))
                    
                    # Combined distance metric
                    dist = np.sqrt(d_r**2 + (root_r * d_theta)**2)
                    
                    if dist < min_dist:
                        min_dist = dist
                        closest_root = root
                
                # Get the error bias for this root
                root_data = self.results[self.results['digital_root'] == closest_root]
                if not root_data.empty:
                    error = root_data['error'].values[0]
                    
                    # Apply a smooth falloff based on distance from the exact root position
                    falloff = np.exp(-min_dist * 3)  # Exponential falloff
                    
                    # Adjust the base probability by the error
                    z[j, i] = self.base_probability + error * falloff
        
        # Create the 3D plot
        fig = plt.figure(figsize=(12, 10))
        ax = fig.add_subplot(111, projection='3d')
        
        # Plot the probability surface
        surf = ax.plot_surface(x, y, z, cmap='viridis', alpha=0.8)
        
        # Add digital root markers
        for root in range(1, 10):
            root_r, root_theta = self.polar_map[root]
            root_x = root_r * np.cos(root_theta)
            root_y = root_r * np.sin(root_theta)
            
            # Find the probability at this position
            root_data = self.results[self.results['digital_root'] == root]
            if not root_data.empty:
                root_z = self.base_probability + root_data['error'].values[0]
                
                # Mark Tesla nodes differently
                if root in [3, 6, 9]:
                    ax.scatter([root_x], [root_y], [root_z], color='green', s=100)
                else:
                    ax.scatter([root_x], [root_y], [root_z], color='blue', s=100)
                
                ax.text(root_x, root_y, root_z + 0.01, str(root), color='black')
        
        # Add a reference plane at the true probability level
        x_plane = np.linspace(-1, 1, 10)
        y_plane = np.linspace(-1, 1, 10)
        x_plane, y_plane = np.meshgrid(x_plane, y_plane)
        z_plane = np.ones_like(x_plane) * self.base_probability
        
        ax.plot_surface(x_plane, y_plane, z_plane, color='red', alpha=0.2)
        
        # Set labels and title
        ax.set_xlabel('X Coordinate')
        ax.set_ylabel('Y Coordinate')
        ax.set_zlabel('Probability')
        ax.set_title('Probability Landscape in Polar Space\nTesla nodes in green')
        
        # Add a color bar
        fig.colorbar(surf, ax=ax, shrink=0.5, aspect=5)
        
        plt.savefig('probability_landscape_3d.png')
        plt.close()

def main():
    """Run the polar spin node simulation."""
    print("Starting Polar Spin Node Simulation")
    
    # Run for base probability of 0.67
    simulator = PolarSpinNodeSimulator(base_probability=0.67)
    results = simulator.run_simulation()
    analysis = simulator.analyze_results()
    simulator.visualize_results()
    
    # Print the results
    print("\nSimulation Results:")
    print(results)
    
    print("\nAnalysis Results:")
    for key, value in analysis.items():
        print(f"{key}: {value}")
    
    # Summarize key findings
    print("\nKey Findings:")
    
    # Check if center (digital root 9) is optimal
    if analysis['is_center_optimal']:
        print("✓ CONFIRMED: The center point (digital root 9) represents the optimal calculation point")
    else:
        print("✗ NOT CONFIRMED: The center point is not optimal")
    
    # Check Tesla node improvement
    if analysis['tesla_improvement_ratio'] > 20:
        print(f"✓ CONFIRMED: Tesla nodes are {analysis['tesla_improvement_ratio']:.1f}% more accurate than non-Tesla nodes")
    else:
        print(f"✗ NOT CONFIRMED: Tesla nodes do not show significant improvement")
    
    # Check radius-error correlation
    if analysis['radius_error_correlation'] > 0.5:
        print(f"✓ CONFIRMED: Strong correlation ({analysis['radius_error_correlation']:.2f}) between distance from center and error")
    else:
        print(f"✗ NOT CONFIRMED: Weak correlation between radius and error")
    
    # Check spin direction correlation with error direction
    if analysis['mean_error_positive_spin'] > 0 and analysis['mean_error_negative_spin'] < 0:
        print("✓ CONFIRMED: Positive spin correlates with overestimation, negative spin with underestimation")
    else:
        print("✗ NOT CONFIRMED: No clear correlation between spin and error direction")
    
    # Check quadrant effects
    q1 = analysis.get('quadrant_1_error', 0)
    q2 = analysis.get('quadrant_2_error', 0)
    q3 = analysis.get('quadrant_3_error', 0)
    q4 = analysis.get('quadrant_4_error', 0)
    
    if (q1 > 0 and q2 > 0 and q3 < 0 and q4 < 0):
        print("✓ CONFIRMED: Quadrant position correlates with error direction (Q1,Q2 positive, Q3,Q4 negative)")
    else:
        print("✗ NOT CONFIRMED: No clear quadrant-based pattern")
    
    print("\nSimulation complete. Results saved to image files.")

if __name__ == "__main__":
    main()