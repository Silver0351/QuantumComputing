"""
Logarithmic Quantum Gravity Analysis

This script analyzes the logarithmic properties of the quantum gravity curve,
particularly focusing on its relationship with Euler's number (e) as the base
of natural logarithms.
"""

import numpy as np
import matplotlib.pyplot as plt
import math
import pandas as pd
from scipy.optimize import curve_fit

def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def analyze_logarithmic_properties():
    """Analyze the logarithmic properties of the quantum gravity curve."""
    # Constants
    G = 6.67430e-11  # Gravitational constant
    c = 299792458    # Speed of light
    M = 5.972e24     # Earth's mass
    e = math.e       # Euler's number
    
    # Function to calculate escape velocity
    def ve(r):
        return np.sqrt(2 * G * M / r)
    
    # Function to calculate time dilation factor
    def time_dilation(r):
        return np.sqrt(1 - (ve(r) / c) ** 2)
    
    # Generate logarithmically spaced radius values
    r_values = np.logspace(6, 12, 1000)  # 10^6 to 10^12 meters
    
    # Calculate quantum gravity parameters
    ve_values = np.array([ve(r) for r in r_values])
    ve_c_ratios = ve_values / c
    td_factors = np.array([time_dilation(r) for r in r_values])
    
    # Logarithmic transformation of radius
    log_r = np.log(r_values)
    log_e_r = np.log(r_values) / np.log(e)  # Log base e
    
    # Fit logarithmic model to time dilation
    # Model: TD = a + b * ln(r)
    def log_model(x, a, b):
        return a + b * np.log(x)
    
    # Fit the model
    popt, pcov = curve_fit(log_model, r_values, td_factors)
    a, b = popt
    
    # Generate model values
    model_td = log_model(r_values, a, b)
    
    # Fit logarithmic model to ve/c ratio
    # Model: v_e/c = a / ln(b*r)
    def inverse_log_model(x, a, b):
        return a / np.log(b*x)
    
    # Fit with initial guesses
    initial_guess = [0.1, 1e-6]
    try:
        popt2, pcov2 = curve_fit(inverse_log_model, r_values, ve_c_ratios, p0=initial_guess)
        a2, b2 = popt2
        model_ve_c = inverse_log_model(r_values, a2, b2)
    except RuntimeError:
        # If the fit fails, try a more basic approach
        a2 = np.mean(ve_c_ratios * np.log(r_values))
        b2 = 1.0
        model_ve_c = a2 / np.log(r_values)
    
    # Alternative model: v_e/c = a * r^(-1/2)
    def power_model(x, a):
        return a * x**(-0.5)
    
    # Fit power model
    popt3, pcov3 = curve_fit(power_model, r_values, ve_c_ratios)
    a3 = popt3[0]
    model_ve_c_power = power_model(r_values, a3)
    
    # Calculate residuals (errors) for each model
    residuals_td = td_factors - model_td
    residuals_ve_c = ve_c_ratios - model_ve_c
    residuals_ve_c_power = ve_c_ratios - model_ve_c_power
    
    # For a logarithmic model with base e, we want to check if e appears naturally
    # Model: TD = a + b * log_e(r)
    def log_e_model(x, a, b):
        return a + b * np.log(x) / np.log(e)
    
    # Fit the model
    popt4, pcov4 = curve_fit(log_e_model, r_values, td_factors)
    a4, b4 = popt4
    
    # Generate model values
    model_td_e = log_e_model(r_values, a4, b4)
    residuals_td_e = td_factors - model_td_e
    
    # Calculate R² values to measure goodness of fit
    ss_tot_td = np.sum((td_factors - np.mean(td_factors))**2)
    ss_res_td = np.sum(residuals_td**2)
    r_squared_td = 1 - (ss_res_td / ss_tot_td)
    
    ss_tot_td_e = np.sum((td_factors - np.mean(td_factors))**2)
    ss_res_td_e = np.sum(residuals_td_e**2)
    r_squared_td_e = 1 - (ss_res_td_e / ss_tot_td_e)
    
    ss_tot_ve_c = np.sum((ve_c_ratios - np.mean(ve_c_ratios))**2)
    ss_res_ve_c = np.sum(residuals_ve_c**2)
    r_squared_ve_c = 1 - (ss_res_ve_c / ss_tot_ve_c)
    
    ss_res_ve_c_power = np.sum(residuals_ve_c_power**2)
    r_squared_ve_c_power = 1 - (ss_res_ve_c_power / ss_tot_ve_c)
    
    # Find "special" points where the curves intersect with logarithmic e-multiples
    special_points = []
    
    # Check points where r is a power of e times the Schwarzschild radius
    r_s = 2 * G * M / c**2
    
    for power in range(-3, 10):
        r_special = r_s * (e**power)
        
        if r_special < r_values[0] or r_special > r_values[-1]:
            continue
            
        v_special = ve(r_special)
        v_c_special = v_special / c
        td_special = time_dilation(r_special)
        
        # Calculate model values at this point
        model_td_special = log_model(r_special, a, b)
        model_td_e_special = log_e_model(r_special, a4, b4)
        
        try:
            model_ve_c_special = inverse_log_model(r_special, a2, b2)
        except:
            model_ve_c_special = a2 / np.log(r_special)
            
        model_ve_c_power_special = power_model(r_special, a3)
        
        # Calculate digital roots
        dr_v = digital_root(int(v_special * 1e9))
        dr_v_c = digital_root(int(v_c_special * 1e9))
        dr_td = digital_root(int(td_special * 1e9))
        
        tesla_count = sum(1 for dr in [dr_v, dr_v_c, dr_td] if dr in [3, 6, 9])
        
        special_points.append({
            'power': power,
            'radius': r_special,
            'radius_ratio': r_special / r_s,
            'escape_velocity': v_special,
            've_c_ratio': v_c_special,
            'time_dilation': td_special,
            'model_td': model_td_special,
            'model_td_e': model_td_e_special,
            'model_ve_c': model_ve_c_special,
            'model_ve_c_power': model_ve_c_power_special,
            'dr_ve': dr_v,
            'dr_ve_c': dr_v_c,
            'dr_td': dr_td,
            'tesla_count': tesla_count
        })
    
    return {
        'r_values': r_values,
        've_values': ve_values,
        've_c_ratios': ve_c_ratios,
        'td_factors': td_factors,
        'log_r': log_r,
        'log_e_r': log_e_r,
        'model_td': model_td,
        'model_td_e': model_td_e,
        'model_ve_c': model_ve_c,
        'model_ve_c_power': model_ve_c_power,
        'parameters': {
            'a': a, 'b': b,
            'a2': a2, 'b2': b2,
            'a3': a3,
            'a4': a4, 'b4': b4
        },
        'goodness_of_fit': {
            'r_squared_td': r_squared_td,
            'r_squared_td_e': r_squared_td_e,
            'r_squared_ve_c': r_squared_ve_c,
            'r_squared_ve_c_power': r_squared_ve_c_power
        },
        'special_points': special_points
    }

def analyze_logarithmic_tesla_patterns():
    """Analyze Tesla number patterns in logarithmic space."""
    # Constants
    G = 6.67430e-11  # Gravitational constant
    c = 299792458    # Speed of light
    M = 5.972e24     # Earth's mass
    e = math.e       # Euler's number
    
    # Function to calculate escape velocity
    def ve(r):
        return np.sqrt(2 * G * M / r)
    
    # Function to calculate time dilation factor
    def time_dilation(r):
        return np.sqrt(1 - (ve(r) / c) ** 2)
    
    # Generate logarithmically spaced radius values spanning a large range
    r_values = np.logspace(3, 15, 10000)  # 10^3 to 10^15 meters
    
    # Calculate quantum gravity parameters
    ve_values = np.array([ve(r) for r in r_values])
    ve_c_ratios = ve_values / c
    td_factors = np.array([time_dilation(r) for r in r_values])
    
    # Calculate digital roots
    dr_ve = [digital_root(int(v * 1e9)) for v in ve_values]
    dr_ve_c = [digital_root(int(v * 1e9)) for v in ve_c_ratios]
    dr_td = [digital_root(int(td * 1e9)) for td in td_factors]
    
    # Find "Tesla bands" - regions where digital roots are 3, 6, or 9
    tesla_bands = []
    
    # Check for Tesla digital roots in time dilation
    current_band = None
    
    for i, r in enumerate(r_values):
        if dr_td[i] in [3, 6, 9]:
            if current_band is None:
                current_band = {
                    'start_idx': i,
                    'end_idx': i,
                    'start_r': r_values[i],
                    'end_r': r_values[i],
                    'tesla_dr': dr_td[i]
                }
            elif dr_td[i] == current_band['tesla_dr'] and i == current_band['end_idx'] + 1:
                current_band['end_idx'] = i
                current_band['end_r'] = r_values[i]
            else:
                # Found a new Tesla value or a gap
                if current_band['end_idx'] - current_band['start_idx'] > 10:
                    # Only record significant bands
                    tesla_bands.append(current_band)
                
                current_band = {
                    'start_idx': i,
                    'end_idx': i,
                    'start_r': r_values[i],
                    'end_r': r_values[i],
                    'tesla_dr': dr_td[i]
                }
        else:
            if current_band is not None:
                if current_band['end_idx'] - current_band['start_idx'] > 10:
                    tesla_bands.append(current_band)
                current_band = None
    
    # Don't forget the last band
    if current_band is not None and current_band['end_idx'] - current_band['start_idx'] > 10:
        tesla_bands.append(current_band)
    
    # Analyze each band for logarithmic patterns
    for band in tesla_bands:
        band['r_ratio'] = band['end_r'] / band['start_r']
        band['log_r_ratio'] = np.log(band['r_ratio'])
        band['log_e_r_ratio'] = np.log(band['r_ratio']) / np.log(e)
        
        # Check if the log_e_r_ratio is close to an integer or special value
        ratio_rounded = round(band['log_e_r_ratio'])
        band['e_power_relation'] = f"≈ e^{ratio_rounded}" if abs(band['log_e_r_ratio'] - ratio_rounded) < 0.1 else "No special e relation"
        
        # Check if the log ratio is close to 3, 6, or 9 (Tesla values)
        band['tesla_log_relation'] = None
        for tesla in [3, 6, 9]:
            if abs(band['log_e_r_ratio'] - tesla) < 0.1:
                band['tesla_log_relation'] = f"≈ e^{tesla}"
            elif abs(band['log_e_r_ratio'] - tesla/3) < 0.1:
                band['tesla_log_relation'] = f"≈ e^({tesla}/3)"
            elif abs(band['log_e_r_ratio'] - tesla/6) < 0.1:
                band['tesla_log_relation'] = f"≈ e^({tesla}/6)"
            elif abs(band['log_e_r_ratio'] - tesla/9) < 0.1:
                band['tesla_log_relation'] = f"≈ e^({tesla}/9)"
    
    return {
        'tesla_bands': tesla_bands
    }

def explore_logarithmic_time_dilation():
    """Explore logarithmic transformations of the time dilation formula."""
    # Constants
    G = 6.67430e-11  # Gravitational constant
    c = 299792458    # Speed of light
    M = 5.972e24     # Earth's mass
    e = math.e       # Euler's number
    
    # Function to calculate escape velocity
    def ve(r):
        return np.sqrt(2 * G * M / r)
    
    # Standard time dilation function
    def time_dilation(r):
        return np.sqrt(1 - (ve(r) / c) ** 2)
    
    # Alternative time dilation formulas using logarithms and e
    alt_formulas = [
        {
            'name': "Standard: √(1 - (v_e/c)²)",
            'formula': lambda r: np.sqrt(1 - (ve(r) / c) ** 2)
        },
        {
            'name': "Log: 1 - ln(v_e/c) / ln(e)",
            'formula': lambda r: 1 - np.log(ve(r) / c) / np.log(e) if ve(r) / c > 0 else 1
        },
        {
            'name': "Exp: e^(-(v_e/c)²)",
            'formula': lambda r: np.exp(-(ve(r) / c) ** 2)
        },
        {
            'name': "Log-Linear: 1 - ln(1 + v_e/c) / ln(e)",
            'formula': lambda r: 1 - np.log(1 + ve(r) / c) / np.log(e)
        },
        {
            'name': "e-Root: √(1 - (v_e/(c*e))²)",
            'formula': lambda r: np.sqrt(1 - (ve(r) / (c * e)) ** 2)
        },
        {
            'name': "Tesla-3: √(1 - (v_e/(c*3))²)",
            'formula': lambda r: np.sqrt(1 - (ve(r) / (c * 3)) ** 2)
        },
        {
            'name': "Tesla-6: √(1 - (v_e/(c*6))²)",
            'formula': lambda r: np.sqrt(1 - (ve(r) / (c * 6)) ** 2)
        },
        {
            'name': "Tesla-9: √(1 - (v_e/(c*9))²)",
            'formula': lambda r: np.sqrt(1 - (ve(r) / (c * 9)) ** 2)
        },
        {
            'name': "Tesla-3e: √(1 - (v_e/(c*3*e))²)",
            'formula': lambda r: np.sqrt(1 - (ve(r) / (c * 3 * e)) ** 2)
        }
    ]
    
    # Generate logarithmically spaced radius values
    r_values = np.logspace(6, 12, 1000)  # 10^6 to 10^12 meters
    
    # Calculate formula values
    formula_results = []
    
    for formula_info in alt_formulas:
        try:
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
                'values': values,
                'dr_values': dr_values,
                'tesla_percentage': tesla_percentage,
                'count_3': count_3,
                'count_6': count_6,
                'count_9': count_9,
                'tesla_total': tesla_count
            })
        except Exception as e:
            print(f"Error calculating {formula_info['name']}: {e}")
            # Append empty result
            formula_results.append({
                'name': formula_info['name'],
                'values': np.zeros_like(r_values),
                'dr_values': [0] * len(r_values),
                'tesla_percentage': 0,
                'count_3': 0,
                'count_6': 0,
                'count_9': 0,
                'tesla_total': 0,
                'error': str(e)
            })
    
    # Evaluate how well each formula aligns with a logarithmic curve
    for i, result in enumerate(formula_results):
        try:
            if 'error' in result:
                continue
                
            # Model: y = a + b * ln(r)
            def log_model(x, a, b):
                return a + b * np.log(x)
            
            # Fit the model
            popt, pcov = curve_fit(log_model, r_values, result['values'])
            a, b = popt
            
            # Generate model values
            model_values = log_model(r_values, a, b)
            
            # Calculate R² value
            ss_tot = np.sum((result['values'] - np.mean(result['values']))**2)
            ss_res = np.sum((result['values'] - model_values)**2)
            r_squared = 1 - (ss_res / ss_tot)
            
            formula_results[i]['log_fit'] = {
                'a': a,
                'b': b,
                'r_squared': r_squared
            }
        except Exception as e:
            print(f"Error fitting {result['name']}: {e}")
            formula_results[i]['log_fit'] = {
                'error': str(e)
            }
    
    return {
        'r_values': r_values,
        'formula_results': formula_results
    }

def visualize_logarithmic_analysis(results):
    """Create visualizations for the logarithmic analysis."""
    # Extract data
    r_values = results['r_values']
    ve_c_ratios = results['ve_c_ratios']
    td_factors = results['td_factors']
    model_td = results['model_td']
    model_td_e = results['model_td_e']
    model_ve_c = results['model_ve_c']
    model_ve_c_power = results['model_ve_c_power']
    
    # Create figure with multiple plots
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    
    # Plot 1: Time dilation vs. log(r)
    axes[0, 0].semilogx(r_values, td_factors, 'b-', label='Actual')
    axes[0, 0].semilogx(r_values, model_td, 'r--', label=f'Log model: {results["parameters"]["a"]:.4f} + {results["parameters"]["b"]:.4f}*ln(r)')
    axes[0, 0].semilogx(r_values, model_td_e, 'g-.', label=f'Log-e model: {results["parameters"]["a4"]:.4f} + {results["parameters"]["b4"]:.4f}*ln_e(r)')
    axes[0, 0].set_xlabel('Radius (m)', fontsize=12)
    axes[0, 0].set_ylabel('Time Dilation Factor', fontsize=12)
    axes[0, 0].set_title('Time Dilation vs. log(r)', fontsize=14)
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # Add goodness of fit metrics
    axes[0, 0].text(0.05, 0.05, 
                    f'R² (ln): {results["goodness_of_fit"]["r_squared_td"]:.6f}\n'
                    f'R² (ln_e): {results["goodness_of_fit"]["r_squared_td_e"]:.6f}',
                    transform=axes[0, 0].transAxes, bbox=dict(facecolor='white', alpha=0.8))
    
    # Plot 2: v_e/c ratio vs. log(r)
    axes[0, 1].loglog(r_values, ve_c_ratios, 'b-', label='Actual')
    axes[0, 1].loglog(r_values, model_ve_c, 'r--', label=f'Inverse log model')
    axes[0, 1].loglog(r_values, model_ve_c_power, 'g-.', label=f'Power model: {results["parameters"]["a3"]:.4f}*r^(-0.5)')
    axes[0, 1].set_xlabel('Radius (m)', fontsize=12)
    axes[0, 1].set_ylabel('v_e/c Ratio', fontsize=12)
    axes[0, 1].set_title('v_e/c Ratio vs. log(r)', fontsize=14)
    axes[0, 1].legend()
    axes[0, 1].grid(True, alpha=0.3)
    
    # Add goodness of fit metrics
    axes[0, 1].text(0.05, 0.05, 
                    f'R² (inverse log): {results["goodness_of_fit"]["r_squared_ve_c"]:.6f}\n'
                    f'R² (power): {results["goodness_of_fit"]["r_squared_ve_c_power"]:.6f}',
                    transform=axes[0, 1].transAxes, bbox=dict(facecolor='white', alpha=0.8))
    
    # Plot 3: Digital root map of time dilation
    dr_td = [digital_root(int(td * 1e9)) for td in td_factors]
    tesla_mask = [dr in [3, 6, 9] for dr in dr_td]
    
    # Create a colorful plot of digital roots
    dr_colors = {
        1: 'blue',
        2: 'green',
        3: 'red',  # Tesla
        4: 'purple',
        5: 'brown',
        6: 'orange',  # Tesla
        7: 'pink',
        8: 'gray',
        9: 'cyan'   # Tesla
    }
    
    scatter_colors = [dr_colors[dr] for dr in dr_td]
    
    axes[1, 0].scatter(r_values, dr_td, c=scatter_colors, s=5)
    axes[1, 0].set_xscale('log')
    axes[1, 0].set_xlabel('Radius (m)', fontsize=12)
    axes[1, 0].set_ylabel('Digital Root of Time Dilation', fontsize=12)
    axes[1, 0].set_title('Digital Root Distribution', fontsize=14)
    axes[1, 0].set_yticks(range(1, 10))
    axes[1, 0].grid(True, alpha=0.3)
    
    # Add legend for Tesla numbers
    from matplotlib.lines import Line2D
    custom_lines = [
        Line2D([0], [0], color=dr_colors[3], lw=4),
        Line2D([0], [0], color=dr_colors[6], lw=4),
        Line2D([0], [0], color=dr_colors[9], lw=4)
    ]
    axes[1, 0].legend(custom_lines, ['DR = 3', 'DR = 6', 'DR = 9'], 
                       title='Tesla Numbers', loc='upper right')
    
    # Plot 4: Special points at powers of e
    special_points = results['special_points']
    powers = [point['power'] for point in special_points]
    tesla_counts = [point['tesla_count'] for point in special_points]
    
    # Create bar chart of Tesla counts
    axes[1, 1].bar(powers, tesla_counts, color=['red' if count >= 2 else 'gray' for count in tesla_counts])
    axes[1, 1].set_xlabel('Power of e (r = Rs * e^n)', fontsize=12)
    axes[1, 1].set_ylabel('Tesla Count (out of 3)', fontsize=12)
    axes[1, 1].set_title('Tesla Digital Roots at Powers of e', fontsize=14)
    axes[1, 1].set_xticks(powers)
    axes[1, 1].grid(True, alpha=0.3)
    
    # Highlight the special points with high Tesla counts
    for point in special_points:
        if point['tesla_count'] >= 2:
            axes[1, 1].text(point['power'], point['tesla_count'] + 0.1, 
                           f"DR={point['dr_ve']},{point['dr_ve_c']},{point['dr_td']}", 
                           ha='center', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('logarithmic_quantum_gravity.png', dpi=300)
    
    return fig

def main():
    """Run the logarithmic quantum gravity analysis."""
    print("Analyzing Logarithmic Quantum Gravity Properties...")
    
    # Perform the analyses
    log_results = analyze_logarithmic_properties()
    tesla_patterns = analyze_logarithmic_tesla_patterns()
    formula_results = explore_logarithmic_time_dilation()
    
    # Display logarithmic properties
    print("\n=== Logarithmic Curve Fitting Results ===")
    print("Time Dilation model (TD = a + b*ln(r)):")
    print(f"  a = {log_results['parameters']['a']:.6f}")
    print(f"  b = {log_results['parameters']['b']:.6f}")
    print(f"  R² = {log_results['goodness_of_fit']['r_squared_td']:.6f}")
    
    print("\nTime Dilation model with natural log base e (TD = a + b*ln_e(r)):")
    print(f"  a = {log_results['parameters']['a4']:.6f}")
    print(f"  b = {log_results['parameters']['b4']:.6f}")
    print(f"  R² = {log_results['goodness_of_fit']['r_squared_td_e']:.6f}")
    
    print("\nv_e/c ratio model (Power law: v_e/c = a*r^(-0.5)):")
    print(f"  a = {log_results['parameters']['a3']:.6f}")
    print(f"  R² = {log_results['goodness_of_fit']['r_squared_ve_c_power']:.6f}")
    
    # Display special points at powers of e
    print("\n=== Special Points at Powers of e ===")
    for point in log_results['special_points']:
        tesla_count = point['tesla_count']
        tesla_marker = "*" * tesla_count if tesla_count > 0 else ""
        
        print(f"r = Rs * e^{point['power']} {tesla_marker}")
        print(f"  Radius: {point['radius']:.3e} m")
        print(f"  Escape velocity: {point['escape_velocity']:.3f} m/s (DR: {point['dr_ve']})")
        print(f"  ve/c ratio: {point['ve_c_ratio']:.6f} (DR: {point['dr_ve_c']})")
        print(f"  Time dilation: {point['time_dilation']:.6f} (DR: {point['dr_td']})")
        print()
    
    # Display Tesla bands with logarithmic patterns
    print("\n=== Tesla Digital Root Bands in Logarithmic Space ===")
    for i, band in enumerate(tesla_patterns['tesla_bands'][:10]):  # Show first 10
        print(f"Band {i+1} (DR {band['tesla_dr']}):")
        print(f"  Spans from {band['start_r']:.3e} m to {band['end_r']:.3e} m")
        print(f"  r_ratio: {band['r_ratio']:.3f}")
        print(f"  log_e(r_ratio): {band['log_e_r_ratio']:.3f} - {band['e_power_relation']}")
        
        if band['tesla_log_relation']:
            print(f"  Tesla log relation: {band['tesla_log_relation']}")
        print()
    
    # Display modified time dilation formulas
    print("\n=== Alternative Time Dilation Formulas ===")
    for result in formula_results['formula_results']:
        print(f"Formula: {result['name']}")
        print(f"  Tesla percentage: {result.get('tesla_percentage', 0):.2f}%")
        print(f"  Count 3: {result.get('count_3', 0)}, Count 6: {result.get('count_6', 0)}, "
              f"Count 9: {result.get('count_9', 0)}")
        
        if 'log_fit' in result and 'r_squared' in result['log_fit']:
            print(f"  Log fit R²: {result['log_fit']['r_squared']:.6f}")
        print()
    
    # Create visualizations
    fig = visualize_logarithmic_analysis(log_results)
    print("\nAnalysis visualization saved as 'logarithmic_quantum_gravity.png'")
    
    print("\nAnalysis complete.")

if __name__ == "__main__":
    main()