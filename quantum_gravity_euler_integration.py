"""
Quantum Gravity & Euler Integration Analysis

This script integrates both the quantum gravity curve analysis and the Euler's number analysis
to explore relationships between them.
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

def analyze_euler_connections():
    """Analyze connections between Euler's number and quantum gravity."""
    # Constants
    e = math.e  # Euler's number
    G = 6.67430e-11  # Gravitational constant
    c = 299792458    # Speed of light
    M = 5.972e24     # Earth's mass
    
    # Function to calculate escape velocity
    def ve(r):
        return np.sqrt(2 * G * M / r)
    
    # Function to calculate time dilation factor
    def time_dilation(r):
        return np.sqrt(1 - (ve(r) / c) ** 2)
    
    # Special points related to Euler's number
    special_points = []
    
    # 1. Check r = 2GM*e/c² (Schwarzschild radius * e)
    r_s = 2 * G * M / c**2
    r_e = r_s * e
    v_e = ve(r_e)
    v_c_e = v_e / c
    td_e = time_dilation(r_e)
    
    special_points.append({
        'name': "r = Rs * e",
        'radius': r_e,
        'escape_velocity': v_e,
        've_c_ratio': v_c_e,
        'time_dilation': td_e,
        'dr_ve': digital_root(int(v_e * 1e9)),
        'dr_ve_c': digital_root(int(v_c_e * 1e9)),
        'dr_td': digital_root(int(td_e * 1e9))
    })
    
    # 2. Check r = 2GM*e²/c² (point where v_e/c = 1/e)
    r_e2 = r_s * e**2
    v_e2 = ve(r_e2)
    v_c_e2 = v_e2 / c
    td_e2 = time_dilation(r_e2)
    
    special_points.append({
        'name': "r = Rs * e² (v_e/c = 1/e)",
        'radius': r_e2,
        'escape_velocity': v_e2,
        've_c_ratio': v_c_e2,
        'time_dilation': td_e2,
        'dr_ve': digital_root(int(v_e2 * 1e9)),
        'dr_ve_c': digital_root(int(v_c_e2 * 1e9)),
        'dr_td': digital_root(int(td_e2 * 1e9))
    })
    
    # 3. Check r = 2GM*e³/c² 
    r_e3 = r_s * e**3
    v_e3 = ve(r_e3)
    v_c_e3 = v_e3 / c
    td_e3 = time_dilation(r_e3)
    
    special_points.append({
        'name': "r = Rs * e³",
        'radius': r_e3,
        'escape_velocity': v_e3,
        've_c_ratio': v_c_e3,
        'time_dilation': td_e3,
        'dr_ve': digital_root(int(v_e3 * 1e9)),
        'dr_ve_c': digital_root(int(v_c_e3 * 1e9)),
        'dr_td': digital_root(int(td_e3 * 1e9))
    })
    
    # 4. Check r = 2GM*(e^π)/c²
    r_e_pi = r_s * e**math.pi
    v_e_pi = ve(r_e_pi)
    v_c_e_pi = v_e_pi / c
    td_e_pi = time_dilation(r_e_pi)
    
    special_points.append({
        'name': "r = Rs * e^π",
        'radius': r_e_pi,
        'escape_velocity': v_e_pi,
        've_c_ratio': v_c_e_pi,
        'time_dilation': td_e_pi,
        'dr_ve': digital_root(int(v_e_pi * 1e9)),
        'dr_ve_c': digital_root(int(v_c_e_pi * 1e9)),
        'dr_td': digital_root(int(td_e_pi * 1e9))
    })
    
    # 5. Check points where v_e/c has specific relationships to e
    
    # 5.1 v_e/c = 1/e
    r_vc_1_e = 2 * G * M * e**2 / c**2
    v_vc_1_e = ve(r_vc_1_e)
    v_c_vc_1_e = v_vc_1_e / c
    td_vc_1_e = time_dilation(r_vc_1_e)
    
    special_points.append({
        'name': "v_e/c = 1/e",
        'radius': r_vc_1_e,
        'escape_velocity': v_vc_1_e,
        've_c_ratio': v_c_vc_1_e,
        'time_dilation': td_vc_1_e,
        'dr_ve': digital_root(int(v_vc_1_e * 1e9)),
        'dr_ve_c': digital_root(int(v_c_vc_1_e * 1e9)),
        'dr_td': digital_root(int(td_vc_1_e * 1e9))
    })
    
    # 5.2 v_e/c = 1/(3*e)
    r_vc_1_3e = 2 * G * M * (3*e)**2 / c**2
    v_vc_1_3e = ve(r_vc_1_3e)
    v_c_vc_1_3e = v_vc_1_3e / c
    td_vc_1_3e = time_dilation(r_vc_1_3e)
    
    special_points.append({
        'name': "v_e/c = 1/(3*e)",
        'radius': r_vc_1_3e,
        'escape_velocity': v_vc_1_3e,
        've_c_ratio': v_c_vc_1_3e,
        'time_dilation': td_vc_1_3e,
        'dr_ve': digital_root(int(v_vc_1_3e * 1e9)),
        'dr_ve_c': digital_root(int(v_c_vc_1_3e * 1e9)),
        'dr_td': digital_root(int(td_vc_1_3e * 1e9))
    })
    
    # 5.3 v_e/c = 1/(6*e)
    r_vc_1_6e = 2 * G * M * (6*e)**2 / c**2
    v_vc_1_6e = ve(r_vc_1_6e)
    v_c_vc_1_6e = v_vc_1_6e / c
    td_vc_1_6e = time_dilation(r_vc_1_6e)
    
    special_points.append({
        'name': "v_e/c = 1/(6*e)",
        'radius': r_vc_1_6e,
        'escape_velocity': v_vc_1_6e,
        've_c_ratio': v_c_vc_1_6e,
        'time_dilation': td_vc_1_6e,
        'dr_ve': digital_root(int(v_vc_1_6e * 1e9)),
        'dr_ve_c': digital_root(int(v_c_vc_1_6e * 1e9)),
        'dr_td': digital_root(int(td_vc_1_6e * 1e9))
    })
    
    # 5.4 v_e/c = 1/(9*e)
    r_vc_1_9e = 2 * G * M * (9*e)**2 / c**2
    v_vc_1_9e = ve(r_vc_1_9e)
    v_c_vc_1_9e = v_vc_1_9e / c
    td_vc_1_9e = time_dilation(r_vc_1_9e)
    
    special_points.append({
        'name': "v_e/c = 1/(9*e)",
        'radius': r_vc_1_9e,
        'escape_velocity': v_vc_1_9e,
        've_c_ratio': v_c_vc_1_9e,
        'time_dilation': td_vc_1_9e,
        'dr_ve': digital_root(int(v_vc_1_9e * 1e9)),
        'dr_ve_c': digital_root(int(v_c_vc_1_9e * 1e9)),
        'dr_td': digital_root(int(td_vc_1_9e * 1e9))
    })
    
    # 6. Check for time dilation = e-related values
    
    # Generate a lot of radius values to find where time dilation matches pattern
    r_values = np.logspace(3, 10, 10000)  # 10³ to 10¹⁰ meters
    
    e_related_points = []
    targets = [
        (1/e, "td = 1/e"),
        (1/(e**2), "td = 1/e²"),
        (1/math.sqrt(e), "td = 1/√e"),
        (1/(3*e), "td = 1/(3e)"),
        (1/(6*e), "td = 1/(6e)"),
        (1/(9*e), "td = 1/(9e)")
    ]
    
    for r in r_values:
        td = time_dilation(r)
        for target, name in targets:
            if abs(td - target) < 1e-5:
                v = ve(r)
                v_c = v / c
                e_related_points.append({
                    'name': name,
                    'radius': r,
                    'escape_velocity': v,
                    've_c_ratio': v_c,
                    'time_dilation': td,
                    'dr_ve': digital_root(int(v * 1e9)),
                    'dr_ve_c': digital_root(int(v_c * 1e9)),
                    'dr_td': digital_root(int(td * 1e9))
                })
    
    # Calculate the "digital root curve" - for radius that has DR=e's DR
    dr_e = digital_root(int(e * 1e9))
    dr_points = []
    
    for r in np.logspace(3, 10, 1000):
        dr_r = digital_root(int(r * 1e9))
        if dr_r == dr_e:
            v = ve(r)
            v_c = v / c
            td = time_dilation(r)
            dr_points.append({
                'radius': r,
                'escape_velocity': v,
                've_c_ratio': v_c,
                'time_dilation': td,
                'dr_ve': digital_root(int(v * 1e9)),
                'dr_ve_c': digital_root(int(v_c * 1e9)),
                'dr_td': digital_root(int(td * 1e9))
            })
    
    return {
        'special_points': special_points,
        'e_related_points': e_related_points,
        'dr_e_points': dr_points
    }

def analyze_tesla_e_pathways():
    """
    Find pathways where the digital roots of quantum gravity values
    match Tesla numbers and have relationships to e.
    """
    # Constants
    e = math.e  # Euler's number
    G = 6.67430e-11  # Gravitational constant
    c = 299792458    # Speed of light
    M = 5.972e24     # Earth's mass
    
    # Function to calculate escape velocity
    def ve(r):
        return np.sqrt(2 * G * M / r)
    
    # Function to calculate time dilation factor
    def time_dilation(r):
        return np.sqrt(1 - (ve(r) / c) ** 2)
    
    # Define range of r-values as multiples of e * Schwarzschild radius
    r_s = 2 * G * M / c**2
    multiples = np.linspace(1, 100, 1000)
    r_values = multiples * r_s * e
    
    # Calculate metrics for each radius
    metrics = []
    for r in r_values:
        v = ve(r)
        v_c = v / c
        td = time_dilation(r)
        
        dr_v = digital_root(int(v * 1e9))
        dr_v_c = digital_root(int(v_c * 1e9))
        dr_td = digital_root(int(td * 1e9))
        
        tesla_count = sum(1 for dr in [dr_v, dr_v_c, dr_td] if dr in [3, 6, 9])
        
        metrics.append({
            'multiple': r / (r_s * e),
            'radius': r,
            'escape_velocity': v,
            've_c_ratio': v_c,
            'time_dilation': td,
            'dr_ve': dr_v,
            'dr_ve_c': dr_v_c,
            'dr_td': dr_td,
            'tesla_count': tesla_count
        })
    
    # Find clusters of Tesla-rich values
    tesla_rich_clusters = []
    current_cluster = None
    
    for i, metric in enumerate(metrics):
        if metric['tesla_count'] >= 2:
            if current_cluster is None:
                current_cluster = {
                    'start_idx': i,
                    'end_idx': i,
                    'metrics': [metric]
                }
            else:
                current_cluster['end_idx'] = i
                current_cluster['metrics'].append(metric)
        else:
            if current_cluster is not None and len(current_cluster['metrics']) >= 5:
                tesla_rich_clusters.append(current_cluster)
            current_cluster = None
    
    # Don't forget the last cluster
    if current_cluster is not None and len(current_cluster['metrics']) >= 5:
        tesla_rich_clusters.append(current_cluster)
    
    # Analyze e-related patterns in each cluster
    for cluster in tesla_rich_clusters:
        cluster['start_multiple'] = cluster['metrics'][0]['multiple']
        cluster['end_multiple'] = cluster['metrics'][-1]['multiple']
        cluster['ratio'] = cluster['end_multiple'] / cluster['start_multiple']
        
        # Look for e-related ratios
        for power in range(-3, 4):
            e_power = e ** power
            if abs(cluster['ratio'] - e_power) < 0.1:
                cluster['e_relation'] = f"≈ e^{power} ({e_power:.3f})"
                break
        else:
            cluster['e_relation'] = "No obvious e relation"
        
        # Count Tesla numbers
        tesla_counts = {3: 0, 6: 0, 9: 0}
        total_metrics = len(cluster['metrics']) * 3  # 3 digital roots per point
        
        for metric in cluster['metrics']:
            for dr in [metric['dr_ve'], metric['dr_ve_c'], metric['dr_td']]:
                if dr in tesla_counts:
                    tesla_counts[dr] += 1
        
        cluster['tesla_distribution'] = tesla_counts
        cluster['tesla_percentage'] = sum(tesla_counts.values()) / total_metrics * 100
    
    return {
        'metrics': metrics,
        'tesla_rich_clusters': tesla_rich_clusters
    }

def analyze_modified_formulas():
    """
    Analyze what happens when we modify the time dilation formula
    by incorporating e in different ways.
    """
    # Constants
    e = math.e  # Euler's number
    G = 6.67430e-11  # Gravitational constant
    c = 299792458    # Speed of light
    M = 5.972e24     # Earth's mass
    
    # Function to calculate escape velocity
    def ve(r):
        return np.sqrt(2 * G * M / r)
    
    # Variations of time dilation formulas incorporating e
    formulas = [
        {
            'name': "Standard: √(1 - (v_e/c)²)",
            'formula': lambda r: np.sqrt(1 - (ve(r) / c) ** 2)
        },
        {
            'name': "e-power: (1 - (v_e/c)²)^(1/e)",
            'formula': lambda r: (1 - (ve(r) / c) ** 2) ** (1/e)
        },
        {
            'name': "e-factor: √(1 - (v_e/(c*e))²)",
            'formula': lambda r: np.sqrt(1 - (ve(r) / (c*e)) ** 2)
        },
        {
            'name': "e-exponent: √(1 - (v_e/c)^(2/e))",
            'formula': lambda r: np.sqrt(1 - (ve(r) / c) ** (2/e))
        },
        {
            'name': "e-logarithmic: e^(-v_e/c)",
            'formula': lambda r: e ** (-ve(r) / c)
        },
        {
            'name': "3e-factor: √(1 - (v_e/(3*c*e))²)",
            'formula': lambda r: np.sqrt(1 - (ve(r) / (3*c*e)) ** 2)
        },
        {
            'name': "6e-factor: √(1 - (v_e/(6*c*e))²)",
            'formula': lambda r: np.sqrt(1 - (ve(r) / (6*c*e)) ** 2)
        },
        {
            'name': "9e-factor: √(1 - (v_e/(9*c*e))²)",
            'formula': lambda r: np.sqrt(1 - (ve(r) / (9*c*e)) ** 2)
        }
    ]
    
    # Define range of distances from Earth's center
    r_values = np.logspace(6, 8, 100)  # 10⁶ to 10⁸ meters
    
    # Calculate and analyze each formula
    formula_results = []
    
    for formula_info in formulas:
        # Calculate values
        values = np.array([formula_info['formula'](r) for r in r_values])
        
        # Calculate digital roots
        dr_values = [digital_root(int(v * 1e9)) for v in values]
        
        # Count Tesla numbers
        tesla_count = sum(1 for dr in dr_values if dr in [3, 6, 9])
        tesla_percentage = tesla_count / len(dr_values) * 100
        
        # Count individual Tesla numbers
        count_3 = sum(1 for dr in dr_values if dr == 3)
        count_6 = sum(1 for dr in dr_values if dr == 6)
        count_9 = sum(1 for dr in dr_values if dr == 9)
        
        # Append results
        formula_results.append({
            'name': formula_info['name'],
            'tesla_percentage': tesla_percentage,
            'count_3': count_3,
            'count_6': count_6,
            'count_9': count_9,
            'tesla_total': tesla_count,
            'values': values,
            'dr_values': dr_values
        })
    
    return formula_results

def main():
    """Run the combined quantum gravity and Euler analysis."""
    print("Analyzing Quantum Gravity & Euler Integration...")
    
    # Perform the analyses
    euler_connections = analyze_euler_connections()
    pathway_results = analyze_tesla_e_pathways()
    formula_results = analyze_modified_formulas()
    
    # Display Euler connections
    print("\n=== Points at Euler-Related Radii ===")
    for i, point in enumerate(euler_connections['special_points']):
        tesla_count = sum(1 for dr in [point['dr_ve'], point['dr_ve_c'], point['dr_td']] if dr in [3, 6, 9])
        tesla_marker = "*" * tesla_count if tesla_count > 0 else ""
        
        print(f"{point['name']} {tesla_marker}")
        print(f"  Radius: {point['radius']:.3e} m")
        print(f"  Escape velocity: {point['escape_velocity']:.3f} m/s (DR: {point['dr_ve']})")
        print(f"  ve/c ratio: {point['ve_c_ratio']:.6f} (DR: {point['dr_ve_c']})")
        print(f"  Time dilation: {point['time_dilation']:.6f} (DR: {point['dr_td']})")
        print()
    
    # Display e-related time dilation points
    print("\n=== Points with e-Related Time Dilation ===")
    for i, point in enumerate(euler_connections['e_related_points'][:5]):  # Show first 5
        tesla_count = sum(1 for dr in [point['dr_ve'], point['dr_ve_c'], point['dr_td']] if dr in [3, 6, 9])
        tesla_marker = "*" * tesla_count if tesla_count > 0 else ""
        
        print(f"{point['name']} {tesla_marker}")
        print(f"  Radius: {point['radius']:.3e} m")
        print(f"  Escape velocity: {point['escape_velocity']:.3f} m/s (DR: {point['dr_ve']})")
        print(f"  ve/c ratio: {point['ve_c_ratio']:.6f} (DR: {point['dr_ve_c']})")
        print(f"  Time dilation: {point['time_dilation']:.6f} (DR: {point['dr_td']})")
        print()
    
    # Display Tesla-rich clusters
    print("\n=== Tesla-Rich Clusters with e-Related Ratios ===")
    for i, cluster in enumerate(pathway_results['tesla_rich_clusters']):
        print(f"Cluster {i+1}: Multiple range {cluster['start_multiple']:.2f} to {cluster['end_multiple']:.2f}")
        print(f"  Ratio: {cluster['ratio']:.4f} - {cluster['e_relation']}")
        print(f"  Tesla percentage: {cluster['tesla_percentage']:.2f}%")
        print(f"  Tesla distribution: DR3={cluster['tesla_distribution'][3]}, " 
              f"DR6={cluster['tesla_distribution'][6]}, "
              f"DR9={cluster['tesla_distribution'][9]}")
        
        # Show first and last point
        first_metric = cluster['metrics'][0]
        last_metric = cluster['metrics'][-1]
        
        print("  First point:")
        print(f"    ve_DR={first_metric['dr_ve']}, "
              f"ve/c_DR={first_metric['dr_ve_c']}, "
              f"td_DR={first_metric['dr_td']}")
        
        print("  Last point:")
        print(f"    ve_DR={last_metric['dr_ve']}, "
              f"ve/c_DR={last_metric['dr_ve_c']}, "
              f"td_DR={last_metric['dr_td']}")
        print()
    
    # Display modified formulas analysis
    print("\n=== Modified Time Dilation Formulas with Euler's Number ===")
    for result in formula_results:
        print(f"Formula: {result['name']}")
        print(f"  Tesla percentage: {result['tesla_percentage']:.2f}%")
        print(f"  Count 3: {result['count_3']}, Count 6: {result['count_6']}, "
              f"Count 9: {result['count_9']}")
        
        # Show the first few values and their digital roots
        sample_values = list(zip(result['values'][:5], result['dr_values'][:5]))
        print("  Sample values (value, DR):", end=" ")
        print(", ".join(f"({v:.4f}, {dr})" for v, dr in sample_values))
        print()

    print("\n=== Comparison with Orbital Properties ===")
    # Calculate Earth's orbital parameters
    earth_orbit_radius = 149.6e9  # meters
    earth_orbital_velocity = 29.78e3  # m/s
    earth_orbital_ve_c = earth_orbital_velocity / c
    earth_orbital_td = np.sqrt(1 - (earth_orbital_velocity / c) ** 2)
    
    earth_orbit_dr_v = digital_root(int(earth_orbital_velocity * 1e9))
    earth_orbit_dr_vc = digital_root(int(earth_orbital_ve_c * 1e9))
    earth_orbit_dr_td = digital_root(int(earth_orbital_td * 1e9))
    
    print(f"Earth's orbital velocity: {earth_orbital_velocity:.2f} m/s (DR: {earth_orbit_dr_v})")
    print(f"Earth's orbital v/c ratio: {earth_orbital_ve_c:.9f} (DR: {earth_orbit_dr_vc})")
    print(f"Earth's orbital time dilation: {earth_orbital_td:.9f} (DR: {earth_orbit_dr_td})")
    
    # Calculate potential e-related orbital properties
    e_orbit_radius = earth_orbit_radius / e
    e_orbital_velocity = np.sqrt(G * M / e_orbit_radius)
    e_orbital_ve_c = e_orbital_velocity / c
    e_orbital_td = np.sqrt(1 - (e_orbital_velocity / c) ** 2)
    
    e_orbit_dr_v = digital_root(int(e_orbital_velocity * 1e9))
    e_orbit_dr_vc = digital_root(int(e_orbital_ve_c * 1e9))
    e_orbit_dr_td = digital_root(int(e_orbital_td * 1e9))
    
    print(f"\nOrbital parameters at radius r = Earth's orbit / e:")
    print(f"  Orbital radius: {e_orbit_radius:.2e} m")
    print(f"  Orbital velocity: {e_orbital_velocity:.2f} m/s (DR: {e_orbit_dr_v})")
    print(f"  Orbital v/c ratio: {e_orbital_ve_c:.9f} (DR: {e_orbit_dr_vc})")
    print(f"  Orbital time dilation: {e_orbital_td:.9f} (DR: {e_orbit_dr_td})")
    
    print("\nAnalysis complete.")

if __name__ == "__main__":
    main()