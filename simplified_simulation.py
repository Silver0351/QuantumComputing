"""
Simplified Resistance Flow Simulation Analysis 
For testing the conceptual approach without the full computational load
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import math
from scipy.stats import pearsonr
import itertools

# Constants
PHI = (1 + np.sqrt(5)) / 2  # Golden ratio
TESLA_VALUES = [3, 6, 9]  # Tesla's key values
WOW_DIGITAL_ROOTS = [9, 6, 9, 4, 2, 8]  # Digital roots of WOW signal intensity

def digital_root(n):
    """Calculate the digital root of a number"""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

class SimpleConfiguration:
    """Simplified configuration class"""
    def __init__(self, params=None):
        self.params = params or {}
        self.metrics = {}
        self.id = None
        
    def get_score(self):
        if not self.metrics:
            return 0
        
        # Simple average of normalized metrics
        score = 0
        count = 0
        
        for metric, value in self.metrics.items():
            if metric.startswith('resistance'):
                # For resistance metrics, lower is better (invert)
                score += (1 - value)
            else:
                # For other metrics, higher is better
                score += value
            count += 1
            
        return score / count if count > 0 else 0

class SimpleSimulator:
    """Simplified simulator for resistance flow"""
    
    def __init__(self, config):
        self.config = config
        self.dimensions = 2  # Fixed for simplicity
        self.resolution = 10  # Lower resolution for speed
        
        # Extract key configuration values
        self.tesla_weight = config.params.get('tesla_weight', 0.5)
        self.wow_weight = config.params.get('wow_weight', 0.5)
        self.node_distribution = config.params.get('node_distribution', 'hybrid')
        self.flow_algorithm = config.params.get('flow_algorithm', 'harmonic')
        
        # Run simplified simulation
        self.resistance_map = self._calculate_resistance_map()
        
    def _calculate_resistance_map(self):
        """Calculate a simplified resistance map based on configuration"""
        # Create a simple grid
        grid = np.zeros((self.resolution, self.resolution))
        
        # Apply resistance patterns based on configuration
        for i in range(self.resolution):
            for j in range(self.resolution):
                # Normalize coordinates to [0,1]
                x = i / (self.resolution - 1)
                y = j / (self.resolution - 1)
                
                # Calculate distance from center
                center_x = 0.5
                center_y = 0.5
                dist = np.sqrt((x - center_x)**2 + (y - center_y)**2)
                max_dist = np.sqrt(0.5**2 + 0.5**2)
                normalized_dist = dist / max_dist
                
                # Calculate angle for WOW pattern
                angle = math.atan2(y - center_y, x - center_x)
                if angle < 0:
                    angle += 2 * math.pi
                
                # Calculate base resistance from distance and angle
                base_resistance = 0.5  # Starting point
                
                # Tesla 369 pattern contribution
                if self.node_distribution in ['tesla_369', 'hybrid']:
                    # Apply Tesla pattern based on distance from center
                    if normalized_dist < 0.33:  # Inner third - use 3
                        tesla_resistance = 0.3
                    elif normalized_dist < 0.66:  # Middle third - use 6
                        tesla_resistance = 0.6
                    else:  # Outer third - use 9
                        tesla_resistance = 0.9
                    
                    # Apply weight
                    base_resistance = base_resistance * (1 - self.tesla_weight) + tesla_resistance * self.tesla_weight
                
                # WOW signal pattern contribution
                if self.node_distribution in ['wow_signal', 'hybrid']:
                    # Determine which segment of the WOW pattern to use
                    segment_idx = int((angle / (2 * math.pi)) * len(WOW_DIGITAL_ROOTS))
                    segment_idx = min(segment_idx, len(WOW_DIGITAL_ROOTS) - 1)
                    
                    # Get the WOW value and normalize to [0,1]
                    wow_val = WOW_DIGITAL_ROOTS[segment_idx]
                    wow_resistance = wow_val / 9  # Normalize
                    
                    # Apply weight
                    base_resistance = base_resistance * (1 - self.wow_weight) + wow_resistance * self.wow_weight
                
                # Apply flow algorithm effects
                if self.flow_algorithm == 'harmonic':
                    # Harmonic algorithm reduces resistance more effectively
                    grid[i, j] = base_resistance * 0.8
                elif self.flow_algorithm == 'multi_channel':
                    # Multi-channel works better at edges
                    if normalized_dist > 0.6:
                        grid[i, j] = base_resistance * 0.7
                    else:
                        grid[i, j] = base_resistance
                else:
                    # Default algorithm
                    grid[i, j] = base_resistance
        
        return grid
    
    def calculate_metrics(self):
        """Calculate simplified metrics from the simulation"""
        # Average resistance
        avg_resistance = np.mean(self.resistance_map)
        
        # Count high resistance points (>0.7)
        high_resistance = np.sum(self.resistance_map > 0.7) / self.resistance_map.size
        
        # Calculate flow efficiency based on resistance distribution
        # Lower average resistance = higher efficiency
        flow_efficiency = 1 - avg_resistance
        
        # Calculate "harmonic coherence" based on configuration parameters
        coherence = 0.0
        
        # Tesla patterns create harmonic coherence
        if self.node_distribution in ['tesla_369', 'hybrid']:
            coherence += 0.5 * self.tesla_weight
            
        # WOW patterns add coherence
        if self.node_distribution in ['wow_signal', 'hybrid']:
            coherence += 0.4 * self.wow_weight
            
        # Flow algorithm impacts coherence
        if self.flow_algorithm == 'harmonic':
            coherence *= 1.2  # Harmonic algorithm boosts coherence
        elif self.flow_algorithm == 'multi_channel':
            coherence *= 0.9  # Slight reduction for focus on multiple channels
            
        # Clamp to [0,1]
        coherence = min(1.0, max(0.0, coherence))
        
        # Calculate channel separation (only meaningful for multi_channel)
        if self.flow_algorithm == 'multi_channel':
            channel_separation = 0.8
        else:
            channel_separation = 0.5  # Neutral value
        
        # Return metrics
        return {
            'resistance_avg': avg_resistance,
            'resistance_high_points': high_resistance,
            'flow_efficiency': flow_efficiency,
            'harmonic_coherence': coherence,
            'channel_separation': channel_separation
        }

def run_permutation_analysis(max_configs=20):
    """Run a simplified permutation analysis"""
    print("Running simplified permutation analysis...")
    
    # Define parameters to test
    parameters = {
        'node_distribution': ['tesla_369', 'wow_signal', 'hybrid'],
        'tesla_weight': [0.3, 0.5, 0.7],
        'wow_weight': [0.3, 0.5, 0.7],
        'flow_algorithm': ['shortest', 'harmonic', 'multi_channel']
    }
    
    # Generate parameter combinations
    param_keys = list(parameters.keys())
    param_values = [parameters[key] for key in param_keys]
    combinations = list(itertools.product(*param_values))
    
    # Limit combinations if needed
    if len(combinations) > max_configs:
        np.random.shuffle(combinations)
        combinations = combinations[:max_configs]
    
    # Create and evaluate configurations
    configs = []
    for i, combo in enumerate(combinations):
        # Create configuration
        config = SimpleConfiguration()
        config.id = i
        
        # Set parameters
        config.params = dict(zip(param_keys, combo))
        
        # Run simulation
        simulator = SimpleSimulator(config)
        metrics = simulator.calculate_metrics()
        
        # Store metrics
        config.metrics = metrics
        
        # Add to list
        configs.append(config)
        
    # Find the best configurations
    configs.sort(key=lambda c: c.get_score(), reverse=True)
    top_configs = configs[:5]
    
    # Analyze parameter importance
    importance = {}
    for param in param_keys:
        # Group configurations by parameter value
        grouped = {}
        for config in configs:
            value = config.params.get(param)
            if value not in grouped:
                grouped[value] = []
            grouped[value].append(config.get_score())
        
        # Calculate variance of average scores across groups
        avg_scores = [np.mean(scores) for scores in grouped.values()]
        importance[param] = np.var(avg_scores) if avg_scores else 0
    
    # Normalize importance
    max_importance = max(importance.values()) if importance else 1
    importance = {k: v / max_importance for k, v in importance.items()}
    
    # Extract common patterns in top configurations
    patterns = {}
    for param in param_keys:
        values = [c.params.get(param) for c in top_configs]
        
        if param in ['node_distribution', 'flow_algorithm']:
            # For categorical parameters, find most common
            value_counts = {}
            for value in values:
                value_counts[value] = value_counts.get(value, 0) + 1
            most_common = max(value_counts.items(), key=lambda x: x[1])[0]
            patterns[param] = most_common
        else:
            # For numerical parameters, use average
            patterns[param] = sum(values) / len(values)
    
    return {
        'configs': configs,
        'top_configs': top_configs,
        'importance': importance,
        'patterns': patterns
    }

def run_dynamic_optimization(base_config, steps=5):
    """Run a simplified dynamic optimization"""
    print("Running simplified dynamic optimization...")
    
    # Parameters to optimize
    numerical_params = ['tesla_weight', 'wow_weight']
    
    # Store optimization path
    path = [base_config]
    
    # Run optimization steps
    current_config = base_config
    best_config = base_config
    best_score = base_config.get_score()
    
    for step in range(steps):
        # Create a new configuration
        new_config = SimpleConfiguration()
        new_config.id = f"opt_{step}"
        
        # Start with current parameters
        new_config.params = current_config.params.copy()
        
        # Adjust numerical parameters
        for param in numerical_params:
            current_value = current_config.params.get(param, 0.5)
            
            # Calculate historical trend
            historical_values = [c.params.get(param, 0.5) for c in path]
            historical_scores = [c.get_score() for c in path]
            
            # Weight by scores
            total_score = sum(historical_scores)
            if total_score > 0:
                weights = [score / total_score for score in historical_scores]
                weighted_avg = sum(val * wt for val, wt in zip(historical_values, weights))
                
                # Move toward weighted average
                step_size = abs(weighted_avg - current_value) * 0.3
                if weighted_avg > current_value:
                    new_value = current_value + step_size
                else:
                    new_value = current_value - step_size
                
                # Clamp to [0,1]
                new_value = min(1.0, max(0.0, new_value))
                
                # Update parameter
                new_config.params[param] = round(new_value, 2)
        
        # Run simulation
        simulator = SimpleSimulator(new_config)
        metrics = simulator.calculate_metrics()
        
        # Store metrics
        new_config.metrics = metrics
        
        # Add to path
        path.append(new_config)
        
        # Update current config
        current_config = new_config
        
        # Update best config if better
        score = new_config.get_score()
        if score > best_score:
            best_config = new_config
            best_score = score
    
    # Calculate improvements
    initial_metrics = path[0].metrics
    final_metrics = path[-1].metrics
    
    improvements = {}
    for metric in initial_metrics:
        initial = initial_metrics.get(metric, 0)
        final = final_metrics.get(metric, 0)
        
        if metric.startswith('resistance'):
            # For resistance, lower is better
            change = initial - final
            pct_change = (initial - final) / initial * 100 if initial > 0 else 0
        else:
            # For other metrics, higher is better
            change = final - initial
            pct_change = (final - initial) / initial * 100 if initial > 0 else 0
        
        improvements[metric] = {
            'initial': initial,
            'final': final,
            'change': change,
            'percent_change': pct_change
        }
    
    return {
        'path': path,
        'best_config': best_config,
        'improvements': improvements
    }

def run_simulations():
    """Run both simplified simulation approaches"""
    # First run permutation analysis
    permutation_results = run_permutation_analysis(max_configs=20)
    
    # Use best config from permutation for optimization
    best_config = permutation_results['top_configs'][0]
    
    # Run dynamic optimization
    optimization_results = run_dynamic_optimization(best_config, steps=5)
    
    return {
        'permutation': permutation_results,
        'optimization': optimization_results
    }

if __name__ == "__main__":
    # Run simulations
    results = run_simulations()
    
    # Print summary
    print("\n=== Permutation Analysis Results ===")
    print("Top configurations:")
    for i, config in enumerate(results['permutation']['top_configs']):
        print(f"#{i+1}: Score={config.get_score():.4f}, Params={config.params}")
    
    print("\nParameter importance:")
    for param, value in sorted(results['permutation']['importance'].items(), key=lambda x: x[1], reverse=True):
        print(f"{param}: {value:.4f}")
    
    print("\nCommon patterns in top configurations:")
    for param, value in results['permutation']['patterns'].items():
        print(f"{param}: {value}")
    
    print("\n=== Optimization Results ===")
    print("Optimization path:")
    for i, config in enumerate(results['optimization']['path']):
        print(f"Step {i}: Score={config.get_score():.4f}, Params={config.params}")
    
    print("\nImprovements:")
    for metric, data in results['optimization']['improvements'].items():
        print(f"{metric}: {data['initial']:.4f} -> {data['final']:.4f} ({data['percent_change']:.1f}%)")
    
    print("\nBest configuration:")
    best = results['optimization']['best_config']
    print(f"Score: {best.get_score():.4f}")
    print(f"Parameters: {best.params}")
    print(f"Metrics: {best.metrics}")