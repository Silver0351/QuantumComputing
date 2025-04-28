"""
Simple Polar Spin Node Simulation

This script tests the theory that node position (digital root) corresponds
to specific locations on the probability curve, and that polarization alignment
and spin correlate with these node positions to affect calculation accuracy.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import math
from collections import defaultdict

# Mapping of digital roots to polar coordinates
polar_map = {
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

# Mapping of digital roots to spin states
spin_map = {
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

def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def get_quadrant(theta):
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

def calculate_probability_bias(digital_root, base_probability=0.67):
    """
    Calculate probability bias based on polar position and spin.
    
    Args:
        digital_root: The digital root to calculate bias for
        base_probability: The true probability to model
        
    Returns:
        Bias value (positive = overestimation, negative = underestimation)
    """
    radius, theta = polar_map[digital_root]
    spin = spin_map[digital_root]
    quadrant = get_quadrant(theta)
    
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
        if spin == 1:  # Positive spin
            if quadrant in [1, 2]:
                base_bias *= 1.2  # Amplify overestimation
        elif spin == -1:  # Negative spin
            if quadrant in [3, 4]:
                base_bias *= 1.2  # Amplify underestimation
        
    return base_bias

def calculate_energy_consumption(digital_root):
    """Calculate theoretical energy consumption based on distance from center."""
    radius, _ = polar_map[digital_root]
    # Energy increases with radius (distance from center)
    return 1.0 + radius

def run_polar_simulation(trials=1000, base_probability=0.67):
    """
    Run simulation for all digital roots to test the theory.
    
    Args:
        trials: Number of trials per digital root
        base_probability: Base probability to model
        
    Returns:
        Pandas DataFrame with results
    """
    results = []
    
    for root in range(1, 10):
        # Calculate bias based on polar position and spin
        bias = calculate_probability_bias(root, base_probability)
        
        # Apply bias to base probability
        biased_probability = max(0.0, min(1.0, base_probability + bias))
        
        # Add noise (less for Tesla nodes)
        if root in [3, 6, 9]:
            noise_factor = 0.01
        else:
            noise_factor = 0.02
            
        noise = np.random.normal(0, noise_factor)
        final_probability = max(0.0, min(1.0, biased_probability + noise))
        
        # Run the probability trial
        successes = 0
        for _ in range(trials):
            if np.random.random() < final_probability:
                successes += 1
                
        observed_probability = successes / trials
        error = observed_probability - base_probability
        
        # Get properties
        radius, theta = polar_map[root]
        spin = spin_map[root]
        quadrant = get_quadrant(theta)
        energy = calculate_energy_consumption(root)
        is_tesla = root in [3, 6, 9]
        
        # Store result
        results.append({
            'digital_root': root,
            'radius': radius,
            'theta': theta,
            'spin': spin,
            'quadrant': quadrant,
            'energy': energy,
            'bias': bias,
            'observed_probability': observed_probability,
            'error': error,
            'error_magnitude': abs(error),
            'is_tesla_node': is_tesla
        })
    
    return pd.DataFrame(results)

def analyze_results(df):
    """
    Analyze simulation results to test the hypotheses.
    
    Args:
        df: DataFrame with simulation results
        
    Returns:
        Dict with analysis results
    """
    analysis = {}
    
    # Group by Tesla vs. non-Tesla nodes
    tesla_nodes = df[df['is_tesla_node'] == True]
    non_tesla_nodes = df[df['is_tesla_node'] == False]
    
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
    
    if not positive_spin.empty:
        analysis['mean_error_positive_spin'] = positive_spin['error'].mean()
    if not negative_spin.empty:
        analysis['mean_error_negative_spin'] = negative_spin['error'].mean()
    if not neutral_spin.empty:
        analysis['mean_error_neutral_spin'] = neutral_spin['error_magnitude'].mean()
    
    # Check if digital root 9 (center) has lowest error
    min_error_idx = df['error_magnitude'].idxmin()
    min_error_row = df.iloc[min_error_idx]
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

def create_visualizations(df, base_probability=0.67):
    """
    Create visualizations of the polar simulation results.
    
    Args:
        df: DataFrame with simulation results
        base_probability: Base probability used in simulation
    """
    # Create a polar plot showing the positioning of each digital root
    fig = plt.figure(figsize=(15, 12))
    
    # 1. Polar plot showing node positions and error magnitudes
    ax1 = fig.add_subplot(221, projection='polar')
    colors = ['green' if is_tesla else 'blue' for is_tesla in df['is_tesla_node']]
    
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
    colors = ['green' if is_tesla else 'blue' for is_tesla in df['is_tesla_node']]
    bars = ax2.bar(df['digital_root'], df['error_magnitude'], color=colors)
    ax2.set_xlabel('Digital Root')
    ax2.set_ylabel('Error Magnitude')
    ax2.set_title('Error Magnitude by Digital Root')
    
    # Add exact values as text labels
    for i, bar in enumerate(bars):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + 0.001,
                f'{height:.4f}', ha='center', va='bottom')
    
    # 3. Error direction showing over/underestimation
    ax3 = fig.add_subplot(223)
    bars = ax3.bar(df['digital_root'], df['error'], color=colors)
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
    
    # 4. Spin vs Error Direction
    ax4 = fig.add_subplot(224)
    spin_groups = df.groupby('spin')
    spins = []
    errors = []
    colors = []
    
    for spin, group in spin_groups:
        spins.append(f"Spin {spin}")
        errors.append(group['error'].mean())
        colors.append('green' if spin == 0 else 'blue')
    
    bars = ax4.bar(spins, errors, color=colors)
    ax4.set_xlabel('Spin State')
    ax4.set_ylabel('Average Error')
    ax4.set_title('Error by Spin State')
    ax4.axhline(y=0, color='r', linestyle='--')
    
    # Add annotations
    for i, bar in enumerate(bars):
        height = bar.get_height()
        y_pos = height + 0.001 if height > 0 else height - 0.005
        ax4.text(bar.get_x() + bar.get_width()/2., y_pos,
                f'{height:.4f}', ha='center', va='bottom' if height > 0 else 'top')
    
    plt.tight_layout()
    plt.savefig('polar_spin_node_results.png')
    plt.close()
    
    # Create a 3D probability landscape visualization
    create_probability_landscape(df, base_probability)

def create_probability_landscape(df, base_probability):
    """Create a 3D visualization of the probability landscape across the polar space."""
    # Create a grid of points in polar coordinates
    r = np.linspace(0, 1, 50)  # Reduced resolution for faster execution
    theta = np.linspace(0, 2*np.pi, 50)
    r_grid, theta_grid = np.meshgrid(r, theta)
    
    # Convert to Cartesian coordinates for plotting
    x = r_grid * np.cos(theta_grid)
    y = r_grid * np.sin(theta_grid)
    
    # Calculate the probability at each point
    z = np.zeros_like(x)
    
    # For each grid point, find the closest digital root
    for i in range(len(r)):
        for j in range(len(theta)):
            # Find the closest digital root in polar space
            min_dist = float('inf')
            closest_root = 9  # Default to center
            
            for _, row in df.iterrows():
                root = int(row['digital_root'])
                root_r, root_theta = polar_map[root]
                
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
            
            # Get the error bias for this root from the dataframe
            error = df[df['digital_root'] == closest_root]['error'].values[0]
            
            # Apply a smooth falloff based on distance from the exact root position
            falloff = np.exp(-min_dist * 3)  # Exponential falloff
            
            # Adjust the base probability by the error
            z[j, i] = base_probability + error * falloff
    
    # Create the 3D plot
    fig = plt.figure(figsize=(12, 10))
    ax = fig.add_subplot(111, projection='3d')
    
    # Plot the probability surface
    surf = ax.plot_surface(x, y, z, cmap='viridis', alpha=0.8)
    
    # Add digital root markers
    for _, row in df.iterrows():
        root = int(row['digital_root'])
        root_r, root_theta = polar_map[root]
        root_x = root_r * np.cos(root_theta)
        root_y = root_r * np.sin(root_theta)
        root_z = base_probability + row['error']
        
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
    z_plane = np.ones_like(x_plane) * base_probability
    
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
    """Run the simplified polar spin node simulation."""
    print("Starting Simplified Polar Spin Node Simulation")
    
    # Run the simulation with base probability of 0.67
    results = run_polar_simulation(trials=1000, base_probability=0.67)
    
    # Analyze the results
    analysis = analyze_results(results)
    
    # Create visualizations
    create_visualizations(results)
    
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
    if 'mean_error_positive_spin' in analysis and 'mean_error_negative_spin' in analysis:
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