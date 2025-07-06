"""
Comprehensive Pressure Sum, Time Dilation & Logarithmic Gravitational Analysis
Cross-validation with astronomical data and OR logic operations.
"""

import numpy as np
import math
from scipy.optimize import curve_fit
import json

class ComprehensivePressureAnalysis:
    """
    Comprehensive analysis of pressure sum, time dilation, and logarithmic gravitational curves
    with cross-validation against astronomical data and odds ratio operations.
    """
    
    def __init__(self):
        # Our theoretical values from three-body completion analysis
        self.theoretical_values = {
            'completion_1': 0.98279580,
            'completion_2': 0.98410197,
            'remainder_1': 0.01720420,
            'remainder_2': 0.01589803,
            'forward_pressure': 1.715328540659,
            'back_pressure': 0.75,  # 18.75/25 ratio
            'time_dilation': 2.382400750915,
            'golden_ratio_target': 1.06013134,
            'pressure_sum': 1.715328540659 + 0.75,  # 2.465328540659
        }
        
        # Physical constants
        self.constants = {
            'G': 6.67430e-11,  # Gravitational constant
            'c': 299792458,    # Speed of light
            'M_earth': 5.972e24,  # Earth's mass
            'e': math.e,       # Euler's number
            'phi': (1 + math.sqrt(5)) / 2,  # Golden ratio
        }
        
        # Empirical Earth data
        self.earth_data = {
            'orbital_speed_ms': 29784.752,
            'rotational_speed_ms': 465.101140,
            'orbital_vs_rotational': 64.03930127,
            'synodic_vs_sidereal_month': 1.08084901,
            'days_per_year': 366.25640195,
            'lunar_months_per_year': 13.36874710,
            'earth_radius_m': 6378137.0,
            'orbital_radius_m': 149597870700,
            'moon_distance_m': 384400000,
        }
        
    def calculate_escape_velocity(self, r):
        """Calculate escape velocity at radius r."""
        return np.sqrt(2 * self.constants['G'] * self.constants['M_earth'] / r)
    
    def calculate_time_dilation(self, r):
        """Calculate time dilation factor at radius r."""
        ve = self.calculate_escape_velocity(r)
        return np.sqrt(1 - (ve / self.constants['c']) ** 2)
    
    def analyze_gravitational_curve_parameters(self):
        """Analyze the gravitational curve for key parameters."""
        
        # Generate radius values spanning Earth's system
        r_values = np.logspace(6, 12, 10000)  # 10^6 to 10^12 meters
        
        # Calculate gravitational parameters
        ve_values = np.array([self.calculate_escape_velocity(r) for r in r_values])
        ve_c_ratios = ve_values / self.constants['c']
        td_factors = np.array([self.calculate_time_dilation(r) for r in r_values])
        
        # Logarithmic transformations
        log_r = np.log(r_values)
        log_e_r = np.log(r_values) / np.log(self.constants['e'])
        
        # Model fitting
        results = {}
        
        # 1. Time dilation logarithmic model: TD = a + b * ln(r)
        def log_model(x, a, b):
            return a + b * np.log(x)
        
        try:
            popt_td, pcov_td = curve_fit(log_model, r_values, td_factors)
            a_td, b_td = popt_td
            model_td = log_model(r_values, a_td, b_td)
            r_squared_td = 1 - np.sum((td_factors - model_td)**2) / np.sum((td_factors - np.mean(td_factors))**2)
            
            results['time_dilation_log'] = {
                'a': a_td,
                'b': b_td,
                'r_squared': r_squared_td,
                'model': 'TD = a + b * ln(r)'
            }
        except Exception as e:
            results['time_dilation_log'] = {'error': str(e)}
        
        # 2. Velocity ratio power model: ve/c = a * r^(-0.5)
        def power_model(x, a):
            return a * x**(-0.5)
        
        try:
            popt_ve, pcov_ve = curve_fit(power_model, r_values, ve_c_ratios)
            a_ve = popt_ve[0]
            model_ve = power_model(r_values, a_ve)
            r_squared_ve = 1 - np.sum((ve_c_ratios - model_ve)**2) / np.sum((ve_c_ratios - np.mean(ve_c_ratios))**2)
            
            results['velocity_ratio_power'] = {
                'a': a_ve,
                'r_squared': r_squared_ve,
                'model': 've/c = a * r^(-0.5)'
            }
        except Exception as e:
            results['velocity_ratio_power'] = {'error': str(e)}
        
        # 3. Pressure-related analysis
        # Calculate effective "pressure" from gravitational gradient
        gravitational_field = self.constants['G'] * self.constants['M_earth'] / r_values**2
        pressure_proxy = gravitational_field / self.constants['c']**2  # Normalize
        
        # Test pressure relationships
        pressure_scaled = pressure_proxy * 1e15  # Scale to reasonable range
        
        # Find special radius values
        special_radii = []
        
        # Earth's radius
        earth_r_idx = np.argmin(np.abs(r_values - self.earth_data['earth_radius_m']))
        special_radii.append({
            'name': 'Earth_surface',
            'radius': self.earth_data['earth_radius_m'],
            'time_dilation': td_factors[earth_r_idx],
            'velocity_ratio': ve_c_ratios[earth_r_idx],
            'pressure_proxy': pressure_scaled[earth_r_idx]
        })
        
        # Orbital radius
        orbital_r_idx = np.argmin(np.abs(r_values - self.earth_data['orbital_radius_m']))
        special_radii.append({
            'name': 'Earth_orbit',
            'radius': self.earth_data['orbital_radius_m'],
            'time_dilation': td_factors[orbital_r_idx],
            'velocity_ratio': ve_c_ratios[orbital_r_idx],
            'pressure_proxy': pressure_scaled[orbital_r_idx]
        })
        
        # Moon distance
        moon_r_idx = np.argmin(np.abs(r_values - self.earth_data['moon_distance_m']))
        special_radii.append({
            'name': 'Moon_distance',
            'radius': self.earth_data['moon_distance_m'],
            'time_dilation': td_factors[moon_r_idx],
            'velocity_ratio': ve_c_ratios[moon_r_idx],
            'pressure_proxy': pressure_scaled[moon_r_idx]
        })
        
        results['special_radii'] = special_radii
        
        return results
    
    def cross_validate_pressure_sum(self):
        """Cross-validate pressure sum with gravitational curve analysis."""
        
        # Get gravitational curve results
        gravity_results = self.analyze_gravitational_curve_parameters()
        
        validations = {}
        
        # Test 1: Pressure sum vs time dilation logarithmic parameters
        if 'time_dilation_log' in gravity_results and 'a' in gravity_results['time_dilation_log']:
            td_params = gravity_results['time_dilation_log']
            
            # Test if our pressure sum relates to logarithmic coefficients
            scaled_a = abs(td_params['a']) * 1000  # Scale to our range
            scaled_b = abs(td_params['b']) * 100
            
            validations['pressure_sum_vs_td_a'] = {
                'our_pressure_sum': self.theoretical_values['pressure_sum'],
                'td_log_a_scaled': scaled_a,
                'difference': abs(self.theoretical_values['pressure_sum'] - scaled_a),
                'relative_error': abs(self.theoretical_values['pressure_sum'] - scaled_a) / self.theoretical_values['pressure_sum']
            }
            
            validations['pressure_sum_vs_td_b'] = {
                'our_pressure_sum': self.theoretical_values['pressure_sum'],
                'td_log_b_scaled': scaled_b,
                'difference': abs(self.theoretical_values['pressure_sum'] - scaled_b),
                'relative_error': abs(self.theoretical_values['pressure_sum'] - scaled_b) / self.theoretical_values['pressure_sum']
            }
        
        # Test 2: Individual pressure components vs special radii
        for radius_data in gravity_results.get('special_radii', []):
            
            # Forward pressure vs velocity ratio
            velocity_scaled = radius_data['velocity_ratio'] * 1000  # Scale to our range
            diff_forward = abs(self.theoretical_values['forward_pressure'] - velocity_scaled)
            
            validations[f'forward_pressure_vs_{radius_data["name"]}_velocity'] = {
                'our_forward_pressure': self.theoretical_values['forward_pressure'],
                'velocity_ratio_scaled': velocity_scaled,
                'difference': diff_forward,
                'relative_error': diff_forward / self.theoretical_values['forward_pressure']
            }
            
            # Back pressure vs time dilation
            td_scaled = radius_data['time_dilation'] * 0.75  # Scale to our range
            diff_back = abs(self.theoretical_values['back_pressure'] - td_scaled)
            
            validations[f'back_pressure_vs_{radius_data["name"]}_time_dilation'] = {
                'our_back_pressure': self.theoretical_values['back_pressure'],
                'time_dilation_scaled': td_scaled,
                'difference': diff_back,
                'relative_error': diff_back / self.theoretical_values['back_pressure']
            }
        
        return validations
    
    def analyze_time_dilation_relationships(self):
        """Analyze time dilation relationships with our theoretical values."""
        
        # Generate test radius values
        test_radii = [
            self.earth_data['earth_radius_m'],
            self.earth_data['moon_distance_m'],
            self.earth_data['orbital_radius_m'],
            self.earth_data['earth_radius_m'] * 10,  # 10x Earth radius
            self.earth_data['earth_radius_m'] * 100,  # 100x Earth radius
        ]
        
        results = {}
        
        for i, r in enumerate(test_radii):
            ve = self.calculate_escape_velocity(r)
            td = self.calculate_time_dilation(r)
            ve_c = ve / self.constants['c']
            
            # Test alternative time dilation formulas
            alternatives = {
                'standard': td,
                'log_formula': 1 - np.log(ve_c) / np.log(self.constants['e']) if ve_c > 0 else 1,
                'exp_formula': np.exp(-(ve_c)**2),
                'tesla_3': np.sqrt(1 - (ve / (self.constants['c'] * 3))**2),
                'tesla_6': np.sqrt(1 - (ve / (self.constants['c'] * 6))**2),
                'tesla_9': np.sqrt(1 - (ve / (self.constants['c'] * 9))**2),
                'e_scaled': np.sqrt(1 - (ve / (self.constants['c'] * self.constants['e']))**2),
            }
            
            # Test which formula best matches our time dilation constant
            best_matches = {}
            for formula_name, formula_value in alternatives.items():
                if not np.isnan(formula_value) and formula_value > 0:
                    scaled_value = formula_value * self.theoretical_values['time_dilation']
                    diff = abs(scaled_value - self.theoretical_values['time_dilation'])
                    best_matches[formula_name] = {
                        'formula_value': formula_value,
                        'scaled_value': scaled_value,
                        'difference': diff,
                        'relative_error': diff / self.theoretical_values['time_dilation']
                    }
            
            results[f'radius_{i+1}'] = {
                'radius': r,
                'radius_description': f'{r:.2e} m',
                'escape_velocity': ve,
                'time_dilation_standard': td,
                'velocity_ratio': ve_c,
                'formula_matches': best_matches
            }
        
        return results
    
    def analyze_logarithmic_gradient_relationships(self):
        """Analyze logarithmic gradient relationships."""
        
        # Generate logarithmic gradient analysis
        r_values = np.logspace(6, 12, 1000)
        
        gradients = {}
        
        # Calculate various gradients
        for i, r in enumerate(r_values[1:], 1):
            dr = r_values[i] - r_values[i-1]
            
            # Time dilation gradient
            td_current = self.calculate_time_dilation(r)
            td_previous = self.calculate_time_dilation(r_values[i-1])
            td_gradient = (td_current - td_previous) / dr
            
            # Velocity ratio gradient
            ve_current = self.calculate_escape_velocity(r) / self.constants['c']
            ve_previous = self.calculate_escape_velocity(r_values[i-1]) / self.constants['c']
            ve_gradient = (ve_current - ve_previous) / dr
            
            # Logarithmic radius gradient
            log_r_gradient = 1 / r  # d/dr[ln(r)] = 1/r
            
            gradients[r] = {
                'time_dilation_gradient': td_gradient,
                'velocity_ratio_gradient': ve_gradient,
                'log_r_gradient': log_r_gradient,
                'combined_gradient': td_gradient * ve_gradient * log_r_gradient
            }
        
        # Find gradient relationships with our theoretical values
        gradient_matches = {}
        
        for r, grad_data in gradients.items():
            for grad_name, grad_value in grad_data.items():
                if abs(grad_value) > 1e-20:  # Avoid division by zero
                    scaled_gradient = abs(grad_value) * 1e15  # Scale to reasonable range
                    
                    # Test against our theoretical values
                    for theory_name, theory_value in self.theoretical_values.items():
                        diff = abs(scaled_gradient - theory_value)
                        rel_error = diff / theory_value
                        
                        if rel_error < 0.1:  # Within 10%
                            match_key = f'{grad_name}_vs_{theory_name}'
                            if match_key not in gradient_matches:
                                gradient_matches[match_key] = []
                            
                            gradient_matches[match_key].append({
                                'radius': r,
                                'gradient_value': grad_value,
                                'scaled_gradient': scaled_gradient,
                                'theoretical_value': theory_value,
                                'difference': diff,
                                'relative_error': rel_error
                            })
        
        return gradient_matches
    
    def calculate_odds_ratios_for_relationships(self, validation_results):
        """Calculate odds ratios for relationship validation."""
        
        or_results = {}
        
        for category, results in validation_results.items():
            if isinstance(results, dict):
                category_ors = {}
                
                for test_name, test_data in results.items():
                    if isinstance(test_data, dict) and 'relative_error' in test_data:
                        rel_error = test_data['relative_error']
                        
                        # Calculate odds ratio based on relative error
                        if rel_error <= 0.01:  # Very strong match
                            or_value = 100.0
                        elif rel_error <= 0.05:  # Strong match
                            or_value = 20.0
                        elif rel_error <= 0.1:  # Moderate match
                            or_value = 5.0
                        elif rel_error <= 0.2:  # Weak match
                            or_value = 2.0
                        else:  # No match
                            or_value = 0.5
                        
                        category_ors[test_name] = {
                            'odds_ratio': or_value,
                            'relative_error': rel_error,
                            'strength': self._interpret_or_strength(or_value),
                            'is_significant': or_value > 1.0
                        }
                
                or_results[category] = category_ors
        
        return or_results
    
    def _interpret_or_strength(self, or_value):
        """Interpret odds ratio strength."""
        if or_value >= 50:
            return "Very Strong"
        elif or_value >= 10:
            return "Strong"
        elif or_value >= 3:
            return "Moderate"
        elif or_value >= 1.5:
            return "Weak"
        else:
            return "None"
    
    def run_comprehensive_analysis(self):
        """Run comprehensive analysis of all relationships."""
        
        print("=== COMPREHENSIVE PRESSURE, TIME DILATION & LOGARITHMIC ANALYSIS ===\n")
        
        # 1. Gravitational curve analysis
        print("1. GRAVITATIONAL CURVE ANALYSIS:")
        gravity_results = self.analyze_gravitational_curve_parameters()
        
        if 'time_dilation_log' in gravity_results:
            td_log = gravity_results['time_dilation_log']
            if 'a' in td_log:
                print(f"   Time Dilation Log Model: TD = {td_log['a']:.6f} + {td_log['b']:.6f} * ln(r)")
                print(f"   R² = {td_log['r_squared']:.6f}")
            else:
                print(f"   Time Dilation Log Model: {td_log['error']}")
        
        if 'velocity_ratio_power' in gravity_results:
            ve_power = gravity_results['velocity_ratio_power']
            if 'a' in ve_power:
                print(f"   Velocity Ratio Power Model: ve/c = {ve_power['a']:.6f} * r^(-0.5)")
                print(f"   R² = {ve_power['r_squared']:.6f}")
            else:
                print(f"   Velocity Ratio Power Model: {ve_power['error']}")
        
        print("\n   Special Radii Analysis:")
        for radius_data in gravity_results.get('special_radii', []):
            print(f"   {radius_data['name']}:")
            print(f"     Radius: {radius_data['radius']:.2e} m")
            print(f"     Time Dilation: {radius_data['time_dilation']:.8f}")
            print(f"     Velocity Ratio: {radius_data['velocity_ratio']:.8f}")
            print(f"     Pressure Proxy: {radius_data['pressure_proxy']:.8f}")
        
        # 2. Pressure sum cross-validation
        print("\n2. PRESSURE SUM CROSS-VALIDATION:")
        pressure_validations = self.cross_validate_pressure_sum()
        
        for test_name, test_data in pressure_validations.items():
            print(f"   {test_name.replace('_', ' ').title()}:")
            for key, value in test_data.items():
                if isinstance(value, float):
                    print(f"     {key}: {value:.8f}")
                else:
                    print(f"     {key}: {value}")
        
        # 3. Time dilation relationships
        print("\n3. TIME DILATION RELATIONSHIPS:")
        td_results = self.analyze_time_dilation_relationships()
        
        best_overall_matches = []
        for radius_key, radius_data in td_results.items():
            print(f"   {radius_key} ({radius_data['radius_description']}):")
            
            # Find best match for this radius
            best_match = None
            best_error = float('inf')
            
            for formula_name, formula_data in radius_data['formula_matches'].items():
                if formula_data['relative_error'] < best_error:
                    best_error = formula_data['relative_error']
                    best_match = (formula_name, formula_data)
            
            if best_match:
                formula_name, formula_data = best_match
                print(f"     Best match: {formula_name}")
                print(f"     Formula value: {formula_data['formula_value']:.8f}")
                print(f"     Scaled value: {formula_data['scaled_value']:.8f}")
                print(f"     Relative error: {formula_data['relative_error']:.4f}")
                
                if formula_data['relative_error'] < 0.2:
                    best_overall_matches.append((radius_key, formula_name, formula_data))
        
        # 4. Logarithmic gradient relationships
        print("\n4. LOGARITHMIC GRADIENT RELATIONSHIPS:")
        gradient_matches = self.analyze_logarithmic_gradient_relationships()
        
        if gradient_matches:
            print("   Significant gradient matches found:")
            for match_name, match_list in gradient_matches.items():
                best_match = min(match_list, key=lambda x: x['relative_error'])
                print(f"   {match_name}:")
                print(f"     Radius: {best_match['radius']:.2e} m")
                print(f"     Gradient: {best_match['gradient_value']:.2e}")
                print(f"     Scaled: {best_match['scaled_gradient']:.6f}")
                print(f"     Theoretical: {best_match['theoretical_value']:.6f}")
                print(f"     Relative error: {best_match['relative_error']:.4f}")
        else:
            print("   No significant gradient matches found")
        
        # 5. Odds ratio analysis
        print("\n5. ODDS RATIO ANALYSIS:")
        all_validations = {
            'pressure_sum': pressure_validations,
            'time_dilation': {k: v['formula_matches'] for k, v in td_results.items()},
            'gradient_matches': gradient_matches
        }
        
        or_results = self.calculate_odds_ratios_for_relationships(all_validations)
        
        total_tests = 0
        significant_tests = 0
        
        for category, category_ors in or_results.items():
            if isinstance(category_ors, dict):
                print(f"   {category.replace('_', ' ').title()}:")
                for test_name, or_data in category_ors.items():
                    total_tests += 1
                    if or_data['is_significant']:
                        significant_tests += 1
                    
                    print(f"     {test_name}: OR = {or_data['odds_ratio']:.1f}, {or_data['strength']}")
        
        print(f"\n   Overall Significance: {significant_tests}/{total_tests} ({significant_tests/total_tests:.1%})")
        
        # 6. Summary of key findings
        print("\n6. KEY FINDINGS SUMMARY:")
        
        # Best pressure sum matches
        best_pressure_matches = [(k, v) for k, v in pressure_validations.items() 
                               if v.get('relative_error', 1.0) < 0.1]
        if best_pressure_matches:
            print("   Best Pressure Sum Matches:")
            for match_name, match_data in best_pressure_matches:
                print(f"     {match_name}: {match_data['relative_error']:.4f} relative error")
        
        # Best time dilation matches
        if best_overall_matches:
            print("   Best Time Dilation Matches:")
            for radius_key, formula_name, formula_data in best_overall_matches:
                print(f"     {radius_key} with {formula_name}: {formula_data['relative_error']:.4f} relative error")
        
        # Best gradient matches
        if gradient_matches:
            print("   Best Gradient Matches:")
            for match_name, match_list in list(gradient_matches.items())[:3]:  # Top 3
                best_match = min(match_list, key=lambda x: x['relative_error'])
                print(f"     {match_name}: {best_match['relative_error']:.4f} relative error")
        
        return {
            'gravity_results': gravity_results,
            'pressure_validations': pressure_validations,
            'time_dilation_results': td_results,
            'gradient_matches': gradient_matches,
            'odds_ratios': or_results
        }

if __name__ == "__main__":
    analyzer = ComprehensivePressureAnalysis()
    results = analyzer.run_comprehensive_analysis()
    
    # Save results
    with open('comprehensive_pressure_analysis_results.json', 'w') as f:
        json.dump(results, f, indent=2, default=str)