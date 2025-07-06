"""
Deterministic Earth Variations Analysis
Analyzing the underlying deterministic patterns connecting Earth's rotational mechanics,
orbital dynamics, moon phases, and geometric arrangements through ratio relationships.
"""

import math
import numpy as np
from decimal import Decimal, getcontext

# Set ultra-high precision for calculations
getcontext().prec = 150

def calculate_earth_rotational_orbital_ratios():
    """Calculate precise Earth rotational and orbital speed ratios."""
    
    # Precise Earth parameters
    earth_data = {
        # Rotational parameters
        'sidereal_day_seconds': Decimal('86164.0905'),  # Sidereal day in seconds
        'solar_day_seconds': Decimal('86400.0'),        # Mean solar day in seconds
        'earth_radius_equatorial': Decimal('6378137.0'), # Meters
        'earth_circumference_equatorial': Decimal('40075016.686'), # Meters
        
        # Orbital parameters
        'orbital_period_seconds': Decimal('31558149.7635456'), # Sidereal year in seconds
        'orbital_speed_ms': Decimal('29784.752'),              # Average orbital speed m/s
        'orbital_circumference': Decimal('939951143.2e6'),     # Approximate orbital circumference in meters
        'semi_major_axis': Decimal('149597870700'),            # 1 AU in meters
        
        # Moon parameters
        'lunar_orbital_period': Decimal('2360591.424'),        # Sidereal month in seconds
        'lunar_synodic_period': Decimal('2551442.896'),        # Synodic month in seconds
        'moon_distance_average': Decimal('384400000'),         # Average Earth-Moon distance in meters
        
        # Additional cycles
        'precession_period_years': Decimal('25920'),           # Axial precession period
        'obliquity_cycle_years': Decimal('41000'),             # Obliquity cycle
        'eccentricity_cycle_years': Decimal('100000'),         # Eccentricity cycle
    }
    
    # Calculate rotational speed at equator
    rotational_speed_equatorial = earth_data['earth_circumference_equatorial'] / earth_data['sidereal_day_seconds']
    
    # Calculate various speed ratios
    speed_ratios = {
        'orbital_vs_rotational': earth_data['orbital_speed_ms'] / rotational_speed_equatorial,
        'rotational_vs_orbital': rotational_speed_equatorial / earth_data['orbital_speed_ms'],
        'sidereal_vs_solar_day': earth_data['sidereal_day_seconds'] / earth_data['solar_day_seconds'],
        'solar_vs_sidereal_day': earth_data['solar_day_seconds'] / earth_data['sidereal_day_seconds'],
    }
    
    # Calculate period ratios
    period_ratios = {
        'year_vs_day': earth_data['orbital_period_seconds'] / earth_data['sidereal_day_seconds'],
        'day_vs_year': earth_data['sidereal_day_seconds'] / earth_data['orbital_period_seconds'],
        'lunar_month_vs_day': earth_data['lunar_orbital_period'] / earth_data['sidereal_day_seconds'],
        'lunar_synodic_vs_sidereal': earth_data['lunar_synodic_period'] / earth_data['lunar_orbital_period'],
        'year_vs_lunar_month': earth_data['orbital_period_seconds'] / earth_data['lunar_orbital_period'],
    }
    
    # Calculate distance ratios
    distance_ratios = {
        'orbital_radius_vs_earth_radius': earth_data['semi_major_axis'] / earth_data['earth_radius_equatorial'],
        'moon_distance_vs_earth_radius': earth_data['moon_distance_average'] / earth_data['earth_radius_equatorial'],
        'orbital_vs_lunar_distance': earth_data['semi_major_axis'] / earth_data['moon_distance_average'],
    }
    
    return earth_data, speed_ratios, period_ratios, distance_ratios

def test_18_25_ratio_variations():
    """Test various 18/25 ratio variations and related patterns."""
    
    # Base 18/25 ratio
    ratio_18_25 = Decimal('18') / Decimal('25')  # 0.72
    
    # Proposed variation: 18.75/25
    ratio_18_75_25 = Decimal('18.75') / Decimal('25')  # 0.75
    
    # Other potential variations
    ratio_variations = {
        'base_18_25': ratio_18_25,
        'proposed_18_75_25': ratio_18_75_25,
        'inverse_25_18': Decimal('25') / Decimal('18'),
        'inverse_25_18_75': Decimal('25') / Decimal('18.75'),
        'squared_18_25': ratio_18_25 ** 2,
        'sqrt_18_25': ratio_18_25.sqrt(),
        'golden_times_18_25': ratio_18_25 * ((Decimal('1') + Decimal('5').sqrt()) / Decimal('2')),
        'phi_minus_1_times_18_25': ratio_18_25 * (((Decimal('1') + Decimal('5').sqrt()) / Decimal('2')) - Decimal('1')),
    }
    
    # Get Earth system data
    earth_data, speed_ratios, period_ratios, distance_ratios = calculate_earth_rotational_orbital_ratios()
    
    # Test each ratio variation against Earth system values
    ratio_matches = {}
    
    all_earth_ratios = {**speed_ratios, **period_ratios, **distance_ratios}
    
    for var_name, var_value in ratio_variations.items():
        matches = {}
        for earth_name, earth_value in all_earth_ratios.items():
            # Test direct match
            diff_direct = abs(float(earth_value) - float(var_value))
            # Test reciprocal match
            diff_reciprocal = abs(float(earth_value) - float(1/var_value)) if var_value != 0 else float('inf')
            # Test scaled matches (×10, ×100, ÷10, ÷100)
            diff_times_10 = abs(float(earth_value) - float(var_value * 10))
            diff_times_100 = abs(float(earth_value) - float(var_value * 100))
            diff_div_10 = abs(float(earth_value) - float(var_value / 10))
            diff_div_100 = abs(float(earth_value) - float(var_value / 100))
            
            matches[earth_name] = {
                'earth_value': float(earth_value),
                'diff_direct': diff_direct,
                'diff_reciprocal': diff_reciprocal,
                'diff_times_10': diff_times_10,
                'diff_times_100': diff_times_100,
                'diff_div_10': diff_div_10,
                'diff_div_100': diff_div_100,
                'best_match': min(diff_direct, diff_reciprocal, diff_times_10, diff_times_100, diff_div_10, diff_div_100),
                'best_match_type': ['direct', 'reciprocal', 'times_10', 'times_100', 'div_10', 'div_100'][
                    [diff_direct, diff_reciprocal, diff_times_10, diff_times_100, diff_div_10, diff_div_100].index(
                        min(diff_direct, diff_reciprocal, diff_times_10, diff_times_100, diff_div_10, diff_div_100)
                    )
                ]
            }
        
        # Find best overall match for this ratio variation
        best_earth_match = min(matches.items(), key=lambda x: x[1]['best_match'])
        ratio_matches[var_name] = {
            'ratio_value': float(var_value),
            'best_earth_match': best_earth_match,
            'all_matches': matches
        }
    
    return ratio_matches

def analyze_geometric_golden_ratio_coupling():
    """Analyze geometric arrangements and golden ratio coupling in Earth system."""
    
    # Golden ratio with high precision
    phi = (Decimal('1') + Decimal('5').sqrt()) / Decimal('2')
    
    # Get Earth system data
    earth_data, speed_ratios, period_ratios, distance_ratios = calculate_earth_rotational_orbital_ratios()
    
    # Calculate geometric relationships
    geometric_analysis = {}
    
    # Angular relationships
    earth_angular_velocity_rotation = (Decimal('2') * Decimal(str(math.pi))) / earth_data['sidereal_day_seconds']
    earth_angular_velocity_orbital = (Decimal('2') * Decimal(str(math.pi))) / earth_data['orbital_period_seconds']
    
    angular_velocity_ratio = earth_angular_velocity_rotation / earth_angular_velocity_orbital
    
    # Moon phase relationships
    lunar_phases_per_year = earth_data['orbital_period_seconds'] / earth_data['lunar_synodic_period']
    lunar_orbital_cycles_per_year = earth_data['orbital_period_seconds'] / earth_data['lunar_orbital_period']
    
    # Geometric positioning
    # Earth-Sun-Moon angle variations (simplified model)
    syzygy_frequency = Decimal('2') * lunar_phases_per_year  # Approximate syzygy events per year
    quadrature_frequency = Decimal('2') * lunar_phases_per_year  # Approximate quadrature events per year
    
    geometric_analysis = {
        'angular_velocity_ratio': float(angular_velocity_ratio),
        'lunar_phases_per_year': float(lunar_phases_per_year),
        'lunar_orbital_cycles_per_year': float(lunar_orbital_cycles_per_year),
        'syzygy_frequency': float(syzygy_frequency),
        'quadrature_frequency': float(quadrature_frequency),
        'phase_to_orbital_ratio': float(lunar_phases_per_year / lunar_orbital_cycles_per_year),
    }
    
    # Test geometric relationships against golden ratio
    golden_ratio_tests = {}
    
    for geo_name, geo_value in geometric_analysis.items():
        # Test various golden ratio relationships
        tests = {
            'phi': abs(geo_value - float(phi)),
            'phi_minus_1': abs(geo_value - float(phi - 1)),
            'phi_squared': abs(geo_value - float(phi ** 2)),
            'phi_inverse': abs(geo_value - float(1/phi)),
            'sqrt_phi': abs(geo_value - float(phi.sqrt())),
            'phi_cubed': abs(geo_value - float(phi ** 3)),
        }
        
        best_test = min(tests.items(), key=lambda x: x[1])
        golden_ratio_tests[geo_name] = {
            'value': geo_value,
            'best_golden_match': best_test[0],
            'best_golden_diff': best_test[1],
            'all_tests': tests
        }
    
    return geometric_analysis, golden_ratio_tests

def find_recursive_deterministic_patterns():
    """Find recursive deterministic patterns in the Earth system."""
    
    # Get all analysis results
    ratio_matches = test_18_25_ratio_variations()
    geometric_analysis, golden_ratio_tests = analyze_geometric_golden_ratio_coupling()
    earth_data, speed_ratios, period_ratios, distance_ratios = calculate_earth_rotational_orbital_ratios()
    
    # Combine all ratios
    all_ratios = {**speed_ratios, **period_ratios, **distance_ratios, **geometric_analysis}
    
    # Look for recursive patterns
    recursive_patterns = {}
    
    # Test if any combination of ratios produces known constants
    ratio_names = list(all_ratios.keys())
    ratio_values = list(all_ratios.values())
    
    # Test combinations
    for i, (name1, val1) in enumerate(all_ratios.items()):
        for j, (name2, val2) in enumerate(all_ratios.items()):
            if i != j and val2 != 0:
                # Test various operations
                operations = {
                    'multiply': val1 * val2,
                    'divide': val1 / val2,
                    'add': val1 + val2,
                    'subtract': abs(val1 - val2),
                    'geometric_mean': math.sqrt(val1 * val2) if val1 > 0 and val2 > 0 else 0,
                    'harmonic_mean': 2 / (1/val1 + 1/val2) if val1 != 0 and val2 != 0 else 0,
                }
                
                for op_name, result in operations.items():
                    if result > 0:
                        # Test against known constants
                        phi_val = (1 + math.sqrt(5)) / 2
                        constants = {
                            'phi': phi_val,
                            'phi_minus_1': phi_val - 1,
                            'pi': math.pi,
                            'e': math.e,
                            '18_25': 0.72,
                            '18_75_25': 0.75,
                            'sqrt_2': math.sqrt(2),
                            'sqrt_3': math.sqrt(3),
                            'sqrt_5': math.sqrt(5),
                        }
                        
                        for const_name, const_val in constants.items():
                            diff = abs(float(result) - const_val)
                            if diff < 0.01:  # Close match
                                pattern_key = f"{name1}_{op_name}_{name2}_equals_{const_name}"
                                recursive_patterns[pattern_key] = {
                                    'operation': f"{name1} {op_name} {name2}",
                                    'result': result,
                                    'target_constant': const_name,
                                    'target_value': const_val,
                                    'difference': diff,
                                    'relative_error': (diff / const_val) * 100
                                }
    
    # Sort by best matches
    sorted_patterns = sorted(recursive_patterns.items(), key=lambda x: x[1]['difference'])
    
    return sorted_patterns[:20]  # Return top 20 patterns

def comprehensive_deterministic_analysis():
    """Run comprehensive deterministic variation analysis."""
    
    print("=== DETERMINISTIC EARTH VARIATIONS ANALYSIS ===\n")
    
    # Get Earth rotational/orbital data
    earth_data, speed_ratios, period_ratios, distance_ratios = calculate_earth_rotational_orbital_ratios()
    
    print("1. EARTH ROTATIONAL AND ORBITAL SPEED RATIOS:")
    print(f"   Orbital speed:         {float(earth_data['orbital_speed_ms']):12.6f} m/s")
    
    rotational_speed = float(earth_data['earth_circumference_equatorial'] / earth_data['sidereal_day_seconds'])
    print(f"   Rotational speed:      {rotational_speed:12.6f} m/s (equatorial)")
    print()
    
    print("   Key Speed/Period Ratios:")
    for name, value in {**speed_ratios, **period_ratios}.items():
        print(f"   {name:25s}: {float(value):12.8f}")
    
    # Test 18/25 ratio variations
    ratio_matches = test_18_25_ratio_variations()
    
    print(f"\n2. 18/25 RATIO VARIATION ANALYSIS:")
    
    for var_name, var_data in ratio_matches.items():
        print(f"\n   {var_name.upper()}: {var_data['ratio_value']:.8f}")
        best_match_name, best_match_data = var_data['best_earth_match']
        print(f"     Best Earth match: {best_match_name}")
        print(f"       Earth value: {best_match_data['earth_value']:.8f}")
        print(f"       Match type:  {best_match_data['best_match_type']}")
        print(f"       Difference:  {best_match_data['best_match']:.6f}")
    
    # Analyze geometric golden ratio coupling
    geometric_analysis, golden_ratio_tests = analyze_geometric_golden_ratio_coupling()
    
    print(f"\n3. GEOMETRIC GOLDEN RATIO COUPLING:")
    
    for geo_name, geo_test in golden_ratio_tests.items():
        if geo_test['best_golden_diff'] < 0.1:  # Only show close matches
            print(f"   {geo_name:25s}: {geo_test['value']:12.8f}")
            print(f"     Golden ratio match: {geo_test['best_golden_match']} (diff: {geo_test['best_golden_diff']:.6f})")
    
    # Find recursive patterns
    recursive_patterns = find_recursive_deterministic_patterns()
    
    print(f"\n4. RECURSIVE DETERMINISTIC PATTERNS:")
    
    if recursive_patterns:
        print("   Top recursive patterns found:")
        for pattern_name, pattern_data in recursive_patterns[:10]:
            print(f"   {pattern_data['operation']:40s}")
            print(f"     Result: {pattern_data['result']:.8f} ≈ {pattern_data['target_constant']} ({pattern_data['target_value']:.8f})")
            print(f"     Error:  {pattern_data['relative_error']:.4f}%")
            print()
    else:
        print("   No strong recursive patterns found with current tolerance")
    
    # Special analysis for 18.75/25 ratio
    ratio_18_75_25 = 18.75 / 25
    print(f"\n5. SPECIAL ANALYSIS: 18.75/25 RATIO ({ratio_18_75_25:.8f}):")
    
    # Test this specific ratio against all Earth values
    all_earth_values = {**speed_ratios, **period_ratios, **distance_ratios, **geometric_analysis}
    
    best_matches_18_75 = []
    for earth_name, earth_value in all_earth_values.items():
        diff = abs(float(earth_value) - ratio_18_75_25)
        if diff < 0.1:  # Close matches
            best_matches_18_75.append((earth_name, float(earth_value), diff))
    
    if best_matches_18_75:
        best_matches_18_75.sort(key=lambda x: x[2])
        print("   Close matches found:")
        for name, value, diff in best_matches_18_75:
            print(f"   {name:25s}: {value:12.8f} (diff: {diff:.6f})")
    else:
        print("   No close direct matches to 18.75/25 ratio found")
        
        # Test scaled versions
        print("   Testing scaled versions:")
        for scale_name, scale_factor in [('×10', 10), ('×100', 100), ('÷10', 0.1), ('÷100', 0.01)]:
            scaled_target = ratio_18_75_25 * scale_factor
            for earth_name, earth_value in all_earth_values.items():
                diff = abs(float(earth_value) - scaled_target)
                if diff < 0.5:  # Relaxed tolerance for scaled versions
                    print(f"     {earth_name} ≈ 18.75/25 {scale_name}: {float(earth_value):.6f} vs {scaled_target:.6f} (diff: {diff:.6f})")
    
    return earth_data, ratio_matches, geometric_analysis, recursive_patterns

if __name__ == "__main__":
    results = comprehensive_deterministic_analysis()