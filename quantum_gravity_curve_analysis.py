"""
Quantum Gravity Curve Analysis

This script analyzes the numerological properties of the quantum gravity curve established
through the relationship between escape velocity and time dilation:

t₀ = tₑ * √(1 - (vₑ/c)²)

Where:
- t₀ is the proper time
- tₑ is the coordinate time
- vₑ is the escape velocity (√(2GM/r))
- c is the speed of light
"""

import numpy as np
import matplotlib.pyplot as plt
import math
import pandas as pd

def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def analyze_quantum_gravity_curve():
    """Analyze the quantum gravity curve for numerological patterns."""
    # Constants
    G = 6.67430e-11  # Gravitational constant
    c = 299792458    # Speed of light
    M = 5.972e24     # Earth's mass
    
    # Function to calculate escape velocity
    def ve(r):
        return np.sqrt(2 * G * M / r)
    
    # Function to calculate time dilation factor
    def time_dilation(r):
        return np.sqrt(1 - (ve(r) / c) ** 2)
    
    # Define range of distances from Earth's center
    r_values = np.logspace(6, 9, 1000)  # 10⁶ to 10⁹ meters
    
    # Calculate escape velocities, ve/c ratios, and time dilation factors
    ve_values = np.array([ve(r) for r in r_values])
    ve_c_ratios = ve_values / c
    td_factors = np.array([time_dilation(r) for r in r_values])
    
    # Calculate digital roots (scaled to avoid tiny decimal issues)
    dr_ve = [digital_root(int(v * 1e9)) for v in ve_values]
    dr_ve_c = [digital_root(int(v * 1e9)) for v in ve_c_ratios]
    dr_td = [digital_root(int(td * 1e9)) for td in td_factors]
    
    # Count Tesla numbers (3, 6, 9) in each dataset
    tesla_ve = sum(1 for dr in dr_ve if dr in [3, 6, 9]) / len(dr_ve)
    tesla_ve_c = sum(1 for dr in dr_ve_c if dr in [3, 6, 9]) / len(dr_ve_c)
    tesla_td = sum(1 for dr in dr_td if dr in [3, 6, 9]) / len(dr_td)
    
    # Find "special" points where Tesla numbers appear in all metrics
    special_points = []
    for i, r in enumerate(r_values):
        if dr_ve[i] in [3, 6, 9] and dr_ve_c[i] in [3, 6, 9] and dr_td[i] in [3, 6, 9]:
            special_points.append({
                'radius': r,
                'escape_velocity': ve_values[i],
                've_c_ratio': ve_c_ratios[i],
                'time_dilation': td_factors[i],
                'dr_ve': dr_ve[i],
                'dr_ve_c': dr_ve_c[i],
                'dr_td': dr_td[i]
            })
    
    # Find points with high Tesla number concentrations
    dr_sum = [dr_ve[i] + dr_ve_c[i] + dr_td[i] for i in range(len(r_values))]
    tesla_sum = [sum(1 for dr in [dr_ve[i], dr_ve_c[i], dr_td[i]] if dr in [3, 6, 9]) for i in range(len(r_values))]
    
    high_tesla_points = []
    for i, r in enumerate(r_values):
        if tesla_sum[i] >= 2:  # At least 2 out of 3 metrics have Tesla digital roots
            high_tesla_points.append({
                'radius': r,
                'escape_velocity': ve_values[i],
                've_c_ratio': ve_c_ratios[i],
                'time_dilation': td_factors[i],
                'dr_ve': dr_ve[i],
                'dr_ve_c': dr_ve_c[i],
                'dr_td': dr_td[i],
                'tesla_count': tesla_sum[i]
            })
    
    return {
        'r_values': r_values,
        've_values': ve_values,
        've_c_ratios': ve_c_ratios,
        'td_factors': td_factors,
        'dr_ve': dr_ve,
        'dr_ve_c': dr_ve_c,
        'dr_td': dr_td,
        'tesla_ve_percentage': tesla_ve * 100,
        'tesla_ve_c_percentage': tesla_ve_c * 100,
        'tesla_td_percentage': tesla_td * 100,
        'special_points': special_points,
        'high_tesla_points': high_tesla_points
    }

def analyze_schwarzschild_radius_harmonics():
    """Analyze the quantum gravity curve near the Schwarzschild radius."""
    # Constants
    G = 6.67430e-11  # Gravitational constant
    c = 299792458    # Speed of light
    M = 5.972e24     # Earth's mass
    
    # Schwarzschild radius
    r_s = 2 * G * M / c**2
    
    # Define range of distances as multiples of Schwarzschild radius
    multiples = np.linspace(1.1, 10, 1000)  # From just outside r_s to 10*r_s
    r_values = multiples * r_s
    
    # Function to calculate escape velocity
    def ve(r):
        return np.sqrt(2 * G * M / r)
    
    # Function to calculate time dilation factor
    def time_dilation(r):
        return np.sqrt(1 - (ve(r) / c) ** 2)
    
    # Calculate escape velocities, ve/c ratios, and time dilation factors
    ve_values = np.array([ve(r) for r in r_values])
    ve_c_ratios = ve_values / c
    td_factors = np.array([time_dilation(r) for r in r_values])
    
    # Analyze digital roots at specific multiples of r_s
    specific_multiples = [1.5, 2, 2.5, 3, 3.6, 4, 4.5, 5, 6, 7, 8, 9]
    specific_results = []
    
    for mult in specific_multiples:
        r = mult * r_s
        v = ve(r)
        v_c = v / c
        td = time_dilation(r)
        
        dr_v = digital_root(int(v * 1e9))
        dr_v_c = digital_root(int(v_c * 1e9))
        dr_td = digital_root(int(td * 1e9))
        
        specific_results.append({
            'multiple': mult,
            'radius': r,
            'escape_velocity': v,
            've_c_ratio': v_c,
            'time_dilation': td,
            'dr_ve': dr_v,
            'dr_ve_c': dr_v_c,
            'dr_td': dr_td,
            'tesla_count': sum(1 for dr in [dr_v, dr_v_c, dr_td] if dr in [3, 6, 9])
        })
    
    return {
        'schwarzschild_radius': r_s,
        'specific_results': specific_results
    }

def analyze_curve_with_tesla_pathways():
    """Analyze the quantum gravity curve for Tesla number pathways."""
    # Constants
    G = 6.67430e-11  # Gravitational constant
    c = 299792458    # Speed of light
    M = 5.972e24     # Earth's mass
    
    # Function to calculate escape velocity
    def ve(r):
        return np.sqrt(2 * G * M / r)
    
    # Function to calculate time dilation factor
    def time_dilation(r):
        return np.sqrt(1 - (ve(r) / c) ** 2)
    
    # Generate logarithmically spaced points for analysis
    r_values = np.logspace(6, 9, 10000)  # More points for pathway detection
    
    # Calculate escape velocities, ve/c ratios, and time dilation factors
    ve_values = np.array([ve(r) for r in r_values])
    ve_c_ratios = ve_values / c
    td_factors = np.array([time_dilation(r) for r in r_values])
    
    # Calculate digital roots
    dr_ve = [digital_root(int(v * 1e9)) for v in ve_values]
    dr_ve_c = [digital_root(int(v * 1e9)) for v in ve_c_ratios]
    dr_td = [digital_root(int(td * 1e9)) for td in td_factors]
    
    # Find Tesla pathways (consecutive points with the same Tesla number)
    tesla_pathways = []
    current_pathway = None
    
    for i in range(len(r_values)):
        if dr_td[i] in [3, 6, 9]:
            if current_pathway is None or current_pathway['dr'] != dr_td[i]:
                # Start a new pathway
                if current_pathway is not None and current_pathway['length'] > 10:
                    tesla_pathways.append(current_pathway)
                
                current_pathway = {
                    'dr': dr_td[i],
                    'start_idx': i,
                    'end_idx': i,
                    'start_r': r_values[i],
                    'end_r': r_values[i],
                    'length': 1
                }
            else:
                # Continue current pathway
                current_pathway['end_idx'] = i
                current_pathway['end_r'] = r_values[i]
                current_pathway['length'] += 1
        else:
            if current_pathway is not None and current_pathway['length'] > 10:
                tesla_pathways.append(current_pathway)
            current_pathway = None
    
    # Don't forget the last pathway
    if current_pathway is not None and current_pathway['length'] > 10:
        tesla_pathways.append(current_pathway)
    
    # Calculate the span of each pathway
    for path in tesla_pathways:
        path['r_ratio'] = path['end_r'] / path['start_r']
    
    return {
        'tesla_pathways': tesla_pathways
    }

def visualize_digital_root_distribution(results):
    """Visualize the digital root distribution in the quantum gravity curve."""
    dr_ve = results['dr_ve']
    dr_ve_c = results['dr_ve_c']
    dr_td = results['dr_td']
    
    # Count occurrences of each digital root
    counts_ve = [dr_ve.count(i) for i in range(1, 10)]
    counts_ve_c = [dr_ve_c.count(i) for i in range(1, 10)]
    counts_td = [dr_td.count(i) for i in range(1, 10)]
    
    # Create a plot
    fig, axes = plt.subplots(3, 1, figsize=(10, 12))
    x = list(range(1, 10))
    
    axes[0].bar(x, counts_ve, color=['red' if i in [3, 6, 9] else 'gray' for i in range(1, 10)])
    axes[0].set_title('Digital Root Distribution: Escape Velocity')
    axes[0].set_xlabel('Digital Root')
    axes[0].set_ylabel('Count')
    axes[0].set_xticks(x)
    
    axes[1].bar(x, counts_ve_c, color=['red' if i in [3, 6, 9] else 'gray' for i in range(1, 10)])
    axes[1].set_title('Digital Root Distribution: ve/c Ratio')
    axes[1].set_xlabel('Digital Root')
    axes[1].set_ylabel('Count')
    axes[1].set_xticks(x)
    
    axes[2].bar(x, counts_td, color=['red' if i in [3, 6, 9] else 'gray' for i in range(1, 10)])
    axes[2].set_title('Digital Root Distribution: Time Dilation Factor')
    axes[2].set_xlabel('Digital Root')
    axes[2].set_ylabel('Count')
    axes[2].set_xticks(x)
    
    plt.tight_layout()
    
    return fig

def analyze_multiplier_effect():
    """Analyze what happens when we multiply the time dilation formula by different factors."""
    # Constants
    G = 6.67430e-11  # Gravitational constant
    c = 299792458    # Speed of light
    M = 5.972e24     # Earth's mass
    
    # Function to calculate escape velocity
    def ve(r):
        return np.sqrt(2 * G * M / r)
    
    # Function to calculate time dilation factor
    def time_dilation(r):
        return np.sqrt(1 - (ve(r) / c) ** 2)
    
    # Define range of distances from Earth's center
    r_values = np.logspace(6, 8, 100)  # 10⁶ to 10⁸ meters
    
    # Calculate standard time dilation factors
    td_factors = np.array([time_dilation(r) for r in r_values])
    
    # Test multipliers (especially testing with Tesla numbers)
    multipliers = [1, 2, 3, 6, 9, 12, 18, 27, 36]
    
    results = []
    for mult in multipliers:
        # Calculate modified time dilation factors
        td_modified = td_factors * mult
        
        # Calculate digital roots
        dr_td = [digital_root(int(td * 1e9)) for td in td_modified]
        
        # Count Tesla numbers (3, 6, 9)
        tesla_count = sum(1 for dr in dr_td if dr in [3, 6, 9])
        tesla_percentage = tesla_count / len(dr_td) * 100
        
        # Count each Tesla number separately
        count_3 = sum(1 for dr in dr_td if dr == 3)
        count_6 = sum(1 for dr in dr_td if dr == 6)
        count_9 = sum(1 for dr in dr_td if dr == 9)
        
        # Append results
        results.append({
            'multiplier': mult,
            'dr_mult': digital_root(mult),
            'tesla_percentage': tesla_percentage,
            'count_3': count_3,
            'count_6': count_6,
            'count_9': count_9,
            'count_tesla': tesla_count
        })
    
    return results

def main():
    """Run the quantum gravity curve analysis."""
    print("Analyzing Quantum Gravity Curve...")
    
    # Perform the analysis
    results = analyze_quantum_gravity_curve()
    schwarzschild_results = analyze_schwarzschild_radius_harmonics()
    pathway_results = analyze_curve_with_tesla_pathways()
    multiplier_results = analyze_multiplier_effect()
    
    # Display basic statistics
    print("\n=== Basic Statistics ===")
    print(f"Tesla numbers in escape velocity: {results['tesla_ve_percentage']:.2f}%")
    print(f"Tesla numbers in ve/c ratio: {results['tesla_ve_c_percentage']:.2f}%")
    print(f"Tesla numbers in time dilation: {results['tesla_td_percentage']:.2f}%")
    
    # Display special points
    print("\n=== Special Points (all metrics have Tesla digital roots) ===")
    if results['special_points']:
        for i, point in enumerate(results['special_points'][:5]):  # Show first 5
            print(f"Point {i+1}:")
            print(f"  Radius: {point['radius']:.3e} m")
            print(f"  Escape velocity: {point['escape_velocity']:.3f} m/s (DR: {point['dr_ve']})")
            print(f"  ve/c ratio: {point['ve_c_ratio']:.6f} (DR: {point['dr_ve_c']})")
            print(f"  Time dilation: {point['time_dilation']:.6f} (DR: {point['dr_td']})")
            print()
    else:
        print("No points found where all metrics have Tesla digital roots.")
    
    # Display points with high Tesla concentration
    print("\n=== Points with High Tesla Number Concentration ===")
    if results['high_tesla_points']:
        for i, point in enumerate(results['high_tesla_points'][:5]):  # Show first 5
            print(f"Point {i+1}:")
            print(f"  Radius: {point['radius']:.3e} m")
            print(f"  Escape velocity: {point['escape_velocity']:.3f} m/s (DR: {point['dr_ve']})")
            print(f"  ve/c ratio: {point['ve_c_ratio']:.6f} (DR: {point['dr_ve_c']})")
            print(f"  Time dilation: {point['time_dilation']:.6f} (DR: {point['dr_td']})")
            print(f"  Tesla count: {point['tesla_count']}/3")
            print()
    
    # Display Schwarzschild radius analysis
    print("\n=== Schwarzschild Radius Analysis ===")
    print(f"Schwarzschild radius: {schwarzschild_results['schwarzschild_radius']:.3e} m")
    print("\nResults at specific multiples of Schwarzschild radius:")
    
    for result in schwarzschild_results['specific_results']:
        tesla_marker = " *" if result['tesla_count'] >= 2 else ""
        print(f"{result['multiple']}x Rs: ve_DR={result['dr_ve']}, "
              f"ve/c_DR={result['dr_ve_c']}, td_DR={result['dr_td']}{tesla_marker}")
    
    # Display Tesla pathways
    print("\n=== Tesla Pathways in Time Dilation ===")
    if pathway_results['tesla_pathways']:
        for i, path in enumerate(pathway_results['tesla_pathways'][:5]):  # Show first 5
            print(f"Pathway {i+1} (DR: {path['dr']}):")
            print(f"  Spans from {path['start_r']:.3e} m to {path['end_r']:.3e} m")
            print(f"  Ratio: {path['r_ratio']:.3f}")
            print(f"  Length: {path['length']} points")
            print()
    else:
        print("No significant Tesla pathways found.")
    
    # Display multiplier effect analysis
    print("\n=== Multiplier Effect Analysis ===")
    print("How multiplying the time dilation formula affects Tesla number occurrence:")
    
    for result in multiplier_results:
        print(f"Multiplier: {result['multiplier']} (DR: {result['dr_mult']})")
        print(f"  Tesla percentage: {result['tesla_percentage']:.2f}%")
        print(f"  Count 3: {result['count_3']}, Count 6: {result['count_6']}, "
              f"Count 9: {result['count_9']}")
        print()
    
    # Plot distribution
    fig = visualize_digital_root_distribution(results)
    plt.savefig("quantum_gravity_dr_distribution.png")
    print("\nDigital root distribution plot saved as 'quantum_gravity_dr_distribution.png'")
    
    print("\nAnalysis complete.")

if __name__ == "__main__":
    main()