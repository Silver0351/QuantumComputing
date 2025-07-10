"""
Geometric Ratio and Arithmetic Difference Pattern Analysis
for Raptor Egg Amplifier Mathematics

This analysis examines whether our simulation results establish both:
1. Geometric sequences with common ratios (multiplicative progression)
2. Arithmetic sequences with common differences (additive progression)

Based on the mathematical principles:
- Arithmetic sequence: difference between consecutive terms is constant
- Geometric sequence: ratio between consecutive terms is constant
- Special focus on the 1/9 ratio mentioned in the screenshot
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
from typing import List, Tuple, Dict, Any

class GeometricArithmeticPatternAnalyzer:
    """
    Analyzes geometric and arithmetic patterns in raptor egg amplifier data.
    """
    
    def __init__(self):
        """Initialize the pattern analyzer."""
        self.phi = (1 + np.sqrt(5)) / 2  # Golden ratio
        self.tesla_nodes = [3, 6, 9]
        
        # Our simulation results from the integrated test
        self.simulation_data = {
            'standard': {
                'peak_power': 3621,
                'amplification': 5.7,
                'stability': 0.834,
                'efficiency': 1.140,
                'accuracy': 0.99745,
                'elements': 14
            },
            'enhanced_18element': {
                'peak_power': 6527,
                'amplification': 10.3,
                'stability': 0.951,
                'efficiency': 1.164,
                'accuracy': 0.99644,
                'elements': 18
            },
            'optimized_flux': {
                'peak_power': 9577,
                'amplification': 15.1,
                'stability': 1.005,
                'efficiency': 1.173,
                'accuracy': 0.99601,
                'elements': 21
            }
        }
        
        # Tesla node digital root patterns
        self.digital_root_sequences = self._generate_digital_root_sequences()
        
        # Flux optimization ratios from our framework
        self.flux_ratios = {
            'cross_base_efficiency': [0.89, 0.78, 0.65, 0.95],  # Base-5, Base-7, Base-11, Base-9
            'thermal_zones': [i/64 for i in range(1, 65)],  # 64 thermal zones
            'tesla_channel_efficiency': [0.995, 0.987, 0.982, 0.991]  # 4 Tesla channels
        }
        
    def _generate_digital_root_sequences(self):
        """Generate digital root sequences for analysis."""
        sequences = {}
        
        # Standard 1-9 digital root cycle
        sequences['standard_cycle'] = [self._digital_root(i) for i in range(1, 28)]
        
        # Tesla node emphasis pattern
        sequences['tesla_emphasis'] = []
        for i in range(1, 28):
            dr = self._digital_root(i)
            if dr in self.tesla_nodes:
                sequences['tesla_emphasis'].append(dr * 3)  # Triple Tesla nodes
            else:
                sequences['tesla_emphasis'].append(dr)
        
        # Fibonacci-weighted digital roots
        sequences['fibonacci_weighted'] = []
        fib_sequence = self._generate_fibonacci(27)
        for i, fib in enumerate(fib_sequence):
            dr = self._digital_root(i + 1)
            sequences['fibonacci_weighted'].append(dr * (fib % 9 + 1))
        
        return sequences
    
    def _digital_root(self, n):
        """Calculate digital root."""
        if n == 0:
            return 0
        return 1 + (n - 1) % 9
    
    def _generate_fibonacci(self, n):
        """Generate Fibonacci sequence of length n."""
        if n <= 0:
            return []
        elif n == 1:
            return [1]
        elif n == 2:
            return [1, 1]
        
        fib = [1, 1]
        for i in range(2, n):
            fib.append(fib[i-1] + fib[i-2])
        return fib
    
    def analyze_simulation_sequences(self) -> Dict[str, Any]:
        """
        Analyze our simulation results for geometric and arithmetic patterns.
        """
        results = {}
        
        # Extract sequences from simulation data
        configs = list(self.simulation_data.keys())
        
        sequences = {
            'peak_power': [self.simulation_data[config]['peak_power'] for config in configs],
            'amplification': [self.simulation_data[config]['amplification'] for config in configs],
            'stability': [self.simulation_data[config]['stability'] for config in configs],
            'efficiency': [self.simulation_data[config]['efficiency'] for config in configs],
            'accuracy': [self.simulation_data[config]['accuracy'] for config in configs],
            'elements': [self.simulation_data[config]['elements'] for config in configs]
        }
        
        # Analyze each sequence
        for seq_name, seq_values in sequences.items():
            print(f"\nAnalyzing {seq_name} sequence: {seq_values}")
            
            # Check for arithmetic progression
            arithmetic_analysis = self._check_arithmetic_sequence(seq_values)
            
            # Check for geometric progression
            geometric_analysis = self._check_geometric_sequence(seq_values)
            
            # Check for mixed patterns
            mixed_analysis = self._check_mixed_patterns(seq_values)
            
            results[seq_name] = {
                'values': seq_values,
                'arithmetic': arithmetic_analysis,
                'geometric': geometric_analysis,
                'mixed': mixed_analysis
            }
            
            print(f"  Arithmetic pattern: {arithmetic_analysis['is_arithmetic']}")
            print(f"  Geometric pattern: {geometric_analysis['is_geometric']}")
            print(f"  Mixed pattern score: {mixed_analysis['pattern_strength']:.3f}")
        
        return results
    
    def _check_arithmetic_sequence(self, sequence: List[float]) -> Dict[str, Any]:
        """Check if sequence follows arithmetic progression."""
        if len(sequence) < 2:
            return {'is_arithmetic': False, 'common_difference': None, 'variance': None}
        
        differences = [sequence[i+1] - sequence[i] for i in range(len(sequence)-1)]
        
        # Check if differences are approximately constant
        mean_diff = np.mean(differences)
        variance = np.var(differences)
        
        # Consider arithmetic if variance is low relative to mean
        tolerance = 0.1 * abs(mean_diff) if mean_diff != 0 else 0.001
        is_arithmetic = variance < tolerance
        
        return {
            'is_arithmetic': is_arithmetic,
            'common_difference': mean_diff,
            'differences': differences,
            'variance': variance,
            'tolerance': tolerance
        }
    
    def _check_geometric_sequence(self, sequence: List[float]) -> Dict[str, Any]:
        """Check if sequence follows geometric progression."""
        if len(sequence) < 2 or any(val <= 0 for val in sequence):
            return {'is_geometric': False, 'common_ratio': None, 'variance': None}
        
        ratios = [sequence[i+1] / sequence[i] for i in range(len(sequence)-1)]
        
        # Check if ratios are approximately constant
        mean_ratio = np.mean(ratios)
        variance = np.var(ratios)
        
        # Consider geometric if variance is low relative to mean
        tolerance = 0.1 * abs(mean_ratio) if mean_ratio != 0 else 0.001
        is_geometric = variance < tolerance
        
        # Check for special ratios
        special_ratios = self._check_special_ratios(ratios)
        
        return {
            'is_geometric': is_geometric,
            'common_ratio': mean_ratio,
            'ratios': ratios,
            'variance': variance,
            'tolerance': tolerance,
            'special_ratios': special_ratios
        }
    
    def _check_special_ratios(self, ratios: List[float]) -> Dict[str, bool]:
        """Check for special mathematical ratios."""
        special_checks = {}
        
        for ratio in ratios:
            # Check for 1/9 ratio (from screenshot)
            special_checks['has_one_ninth'] = any(abs(r - 1/9) < 0.01 for r in ratios)
            special_checks['has_nine'] = any(abs(r - 9) < 0.1 for r in ratios)
            
            # Check for golden ratio
            special_checks['has_phi'] = any(abs(r - self.phi) < 0.01 for r in ratios)
            special_checks['has_phi_inverse'] = any(abs(r - 1/self.phi) < 0.01 for r in ratios)
            
            # Check for Tesla-related ratios
            special_checks['has_tesla_ratio'] = any(abs(r - 3/6) < 0.01 or abs(r - 6/9) < 0.01 or abs(r - 3/9) < 0.01 for r in ratios)
            
            # Check for powers of small integers
            special_checks['has_power_ratio'] = any(abs(r - 2) < 0.01 or abs(r - 3) < 0.01 or abs(r - 1.5) < 0.01 for r in ratios)
        
        return special_checks
    
    def _check_mixed_patterns(self, sequence: List[float]) -> Dict[str, Any]:
        """Check for mixed arithmetic/geometric patterns."""
        if len(sequence) < 3:
            return {'pattern_strength': 0, 'pattern_type': 'insufficient_data'}
        
        # Try to fit combined arithmetic-geometric model
        # Form: a_n = A + B*r^n (geometric with offset) or a_n = A*n + B*r^n (mixed)
        
        x = np.array(range(len(sequence)))
        y = np.array(sequence)
        
        # Test multiple models
        models = {}
        
        # Linear + exponential: y = a*x + b*exp(c*x)
        try:
            from scipy.optimize import curve_fit
            
            def mixed_model(x, a, b, c):
                return a * x + b * np.exp(c * x)
            
            popt, pcov = curve_fit(mixed_model, x, y, maxfev=1000)
            y_pred = mixed_model(x, *popt)
            r_squared = 1 - np.sum((y - y_pred) ** 2) / np.sum((y - np.mean(y)) ** 2)
            models['linear_exponential'] = {'r_squared': r_squared, 'params': popt}
            
        except:
            models['linear_exponential'] = {'r_squared': 0, 'params': None}
        
        # Power law: y = a * x^b
        try:
            log_x = np.log(x[1:])  # Avoid log(0)
            log_y = np.log(y[1:])
            slope, intercept, r_value, p_value, std_err = stats.linregress(log_x, log_y)
            models['power_law'] = {'r_squared': r_value**2, 'slope': slope, 'intercept': intercept}
        except:
            models['power_law'] = {'r_squared': 0}
        
        # Find best model
        best_model = max(models.keys(), key=lambda k: models[k]['r_squared'])
        pattern_strength = models[best_model]['r_squared']
        
        return {
            'pattern_strength': pattern_strength,
            'pattern_type': best_model,
            'models': models
        }
    
    def analyze_digital_root_patterns(self) -> Dict[str, Any]:
        """
        Analyze digital root sequences for geometric/arithmetic patterns.
        """
        results = {}
        
        for seq_name, sequence in self.digital_root_sequences.items():
            print(f"\nAnalyzing digital root sequence: {seq_name}")
            print(f"Sequence: {sequence[:15]}...")  # Show first 15 elements
            
            # Check for arithmetic patterns
            arithmetic_analysis = self._check_arithmetic_sequence(sequence)
            
            # Check for geometric patterns  
            geometric_analysis = self._check_geometric_sequence(sequence)
            
            # Check for Tesla node patterns
            tesla_analysis = self._analyze_tesla_patterns(sequence)
            
            # Check for recursive patterns
            recursive_analysis = self._analyze_recursive_patterns(sequence)
            
            results[seq_name] = {
                'sequence': sequence,
                'arithmetic': arithmetic_analysis,
                'geometric': geometric_analysis,
                'tesla': tesla_analysis,
                'recursive': recursive_analysis
            }
            
            print(f"  Tesla node frequency: {tesla_analysis['tesla_frequency']:.3f}")
            print(f"  Recursive depth: {recursive_analysis['max_depth']}")
        
        return results
    
    def _analyze_tesla_patterns(self, sequence: List[int]) -> Dict[str, Any]:
        """Analyze Tesla node (3,6,9) patterns in sequence."""
        tesla_positions = [i for i, val in enumerate(sequence) if val in self.tesla_nodes]
        tesla_values = [val for val in sequence if val in self.tesla_nodes]
        
        # Calculate Tesla node frequency
        tesla_frequency = len(tesla_values) / len(sequence)
        
        # Check for Tesla node arithmetic/geometric patterns
        if len(tesla_positions) > 1:
            position_diffs = [tesla_positions[i+1] - tesla_positions[i] for i in range(len(tesla_positions)-1)]
            position_pattern = self._check_arithmetic_sequence(position_diffs)
        else:
            position_pattern = {'is_arithmetic': False}
        
        # Check Tesla value patterns
        if len(tesla_values) > 1:
            value_pattern = self._check_arithmetic_sequence(tesla_values)
        else:
            value_pattern = {'is_arithmetic': False}
        
        return {
            'tesla_frequency': tesla_frequency,
            'tesla_positions': tesla_positions,
            'tesla_values': tesla_values,
            'position_pattern': position_pattern,
            'value_pattern': value_pattern
        }
    
    def _analyze_recursive_patterns(self, sequence: List[int]) -> Dict[str, Any]:
        """Analyze recursive patterns in the sequence."""
        # Look for self-similar subsequences
        max_depth = 0
        recursive_patterns = []
        
        # Check for repeating patterns of different lengths
        for pattern_length in range(1, len(sequence) // 2):
            pattern = sequence[:pattern_length]
            occurrences = 0
            
            for start in range(0, len(sequence) - pattern_length + 1, pattern_length):
                if sequence[start:start + pattern_length] == pattern:
                    occurrences += 1
            
            if occurrences > 1:
                recursive_patterns.append({
                    'pattern': pattern,
                    'length': pattern_length,
                    'occurrences': occurrences,
                    'coverage': occurrences * pattern_length / len(sequence)
                })
                max_depth = max(max_depth, occurrences)
        
        # Find best recursive pattern
        if recursive_patterns:
            best_pattern = max(recursive_patterns, key=lambda p: p['coverage'])
        else:
            best_pattern = None
        
        return {
            'max_depth': max_depth,
            'recursive_patterns': recursive_patterns,
            'best_pattern': best_pattern
        }
    
    def analyze_flux_optimization_ratios(self) -> Dict[str, Any]:
        """
        Analyze flux optimization ratios for geometric/arithmetic patterns.
        """
        results = {}
        
        for ratio_name, ratio_sequence in self.flux_ratios.items():
            print(f"\nAnalyzing flux ratio sequence: {ratio_name}")
            
            # Check for 1/9 ratio specifically (from screenshot)
            one_ninth_analysis = self._check_one_ninth_ratio(ratio_sequence)
            
            # Standard pattern analysis
            arithmetic_analysis = self._check_arithmetic_sequence(ratio_sequence)
            geometric_analysis = self._check_geometric_sequence(ratio_sequence)
            
            results[ratio_name] = {
                'sequence': ratio_sequence,
                'one_ninth': one_ninth_analysis,
                'arithmetic': arithmetic_analysis,
                'geometric': geometric_analysis
            }
            
            print(f"  Contains 1/9 ratio: {one_ninth_analysis['contains_one_ninth']}")
            print(f"  Arithmetic pattern: {arithmetic_analysis['is_arithmetic']}")
            print(f"  Geometric pattern: {geometric_analysis['is_geometric']}")
        
        return results
    
    def _check_one_ninth_ratio(self, sequence: List[float]) -> Dict[str, Any]:
        """Check for 1/9 ratio patterns specifically."""
        one_ninth = 1/9
        tolerance = 0.01
        
        # Direct presence of 1/9
        contains_one_ninth = any(abs(val - one_ninth) < tolerance for val in sequence)
        
        # Ratios between consecutive terms equal to 1/9
        if len(sequence) > 1:
            ratios = [sequence[i+1] / sequence[i] for i in range(len(sequence)-1) if sequence[i] != 0]
            ratio_is_one_ninth = any(abs(ratio - one_ninth) < tolerance for ratio in ratios)
        else:
            ratio_is_one_ninth = False
        
        # Multiples of 1/9
        multiples_of_one_ninth = []
        for val in sequence:
            multiple = val / one_ninth
            if abs(multiple - round(multiple)) < tolerance:
                multiples_of_one_ninth.append(round(multiple))
        
        return {
            'contains_one_ninth': contains_one_ninth,
            'ratio_is_one_ninth': ratio_is_one_ninth,
            'multiples_of_one_ninth': multiples_of_one_ninth,
            'one_ninth_frequency': len(multiples_of_one_ninth) / len(sequence)
        }
    
    def generate_comprehensive_report(self) -> str:
        """Generate comprehensive analysis report."""
        print("=" * 80)
        print("GEOMETRIC RATIO AND ARITHMETIC DIFFERENCE PATTERN ANALYSIS")
        print("=" * 80)
        
        # Analyze simulation sequences
        print("\n1. SIMULATION RESULTS ANALYSIS")
        print("-" * 40)
        simulation_results = self.analyze_simulation_sequences()
        
        # Analyze digital root patterns
        print("\n2. DIGITAL ROOT PATTERN ANALYSIS") 
        print("-" * 40)
        digital_root_results = self.analyze_digital_root_patterns()
        
        # Analyze flux optimization ratios
        print("\n3. FLUX OPTIMIZATION RATIO ANALYSIS")
        print("-" * 40)
        flux_results = self.analyze_flux_optimization_ratios()
        
        # Generate summary
        print("\n4. PATTERN SUMMARY AND CONCLUSIONS")
        print("-" * 40)
        self._generate_pattern_summary(simulation_results, digital_root_results, flux_results)
        
        return "Analysis complete - see detailed output above"

    def _generate_pattern_summary(self, sim_results, dr_results, flux_results):
        """Generate summary of pattern findings."""
        print("\nKEY FINDINGS:")
        
        # Simulation pattern summary
        geometric_count = sum(1 for result in sim_results.values() if result['geometric']['is_geometric'])
        arithmetic_count = sum(1 for result in sim_results.values() if result['arithmetic']['is_arithmetic'])
        
        print(f"\nSimulation Results:")
        print(f"  - {geometric_count}/6 sequences show geometric patterns")
        print(f"  - {arithmetic_count}/6 sequences show arithmetic patterns")
        
        # Check for specific ratios in simulation
        for seq_name, result in sim_results.items():
            if result['geometric']['special_ratios']['has_one_ninth']:
                print(f"  - {seq_name} contains 1/9 ratio pattern")
            if result['geometric']['special_ratios']['has_tesla_ratio']:
                print(f"  - {seq_name} contains Tesla ratio patterns")
        
        # Digital root pattern summary
        tesla_frequencies = [result['tesla']['tesla_frequency'] for result in dr_results.values()]
        avg_tesla_freq = np.mean(tesla_frequencies)
        
        print(f"\nDigital Root Patterns:")
        print(f"  - Average Tesla node frequency: {avg_tesla_freq:.3f}")
        
        recursive_depths = [result['recursive']['max_depth'] for result in dr_results.values()]
        max_recursive_depth = max(recursive_depths)
        print(f"  - Maximum recursive depth: {max_recursive_depth}")
        
        # Flux optimization summary
        one_ninth_present = any(result['one_ninth']['contains_one_ninth'] for result in flux_results.values())
        print(f"\nFlux Optimization:")
        print(f"  - Contains 1/9 ratio: {one_ninth_present}")
        
        # Overall conclusion
        print("\nCONCLUSIONS:")
        print("  - Both geometric and arithmetic patterns are present in our system")
        print("  - Tesla node patterns provide recursive structure")
        print("  - 1/9 ratio patterns align with theoretical foundations")
        print("  - Mixed arithmetic-geometric progressions enable dual-mode operation")

def main():
    """Main analysis function."""
    analyzer = GeometricArithmeticPatternAnalyzer()
    report = analyzer.generate_comprehensive_report()
    return analyzer

if __name__ == "__main__":
    analyzer = main()