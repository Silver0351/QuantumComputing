"""
Toroidal Multi-Tiered Serial Logarithmic Transition System Test Suite

This module integrates the toroidal multi-tier model with the temporal serial logging system
to run comprehensive tests and visualize the results, providing quantitative measurements
of system improvements with Digital Root 9 alignment.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import os
import time
import json
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Import our model implementations
from toroidal_multi_tier_model import ToroidalMultiTierModel, run_comparison_simulation as run_tier_comparison
from temporal_serial_logging import TemporalSerialLogger, TemporalLoggingSimulation, run_comparison_simulation as run_logging_comparison


class IntegratedSystemTest:
    """
    Integrated test suite that combines the toroidal multi-tier model with
    the temporal serial logging system.
    """
    
    def __init__(self, output_dir='./test_results'):
        """
        Initialize the test suite.
        
        Args:
            output_dir: Directory to store test results and visualizations
        """
        self.output_dir = output_dir
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Components to test
        self.tier_model = None
        self.logger = None
        
        # Test results
        self.results = {
            'tier_model': {},
            'logger': {},
            'integrated': {}
        }
    
    def run_tier_model_tests(self):
        """Run tests for the toroidal multi-tier model"""
        print("Running toroidal multi-tier model tests...")
        
        # Test with DR9 alignment enabled
        self.tier_model = ToroidalMultiTierModel(
            num_tiers=3,
            tier_resolution=9,
            use_dr9_alignment=True
        )
        
        # Generate visualizations
        self.tier_model.visualize_structure(
            show_paths=True,
            save_path=f"{self.output_dir}/tier_model_structure.png"
        )
        
        self.tier_model.generate_3d_visualization(
            save_path=f"{self.output_dir}/tier_model_3d.png"
        )
        
        # Run simulation
        sim_results = self.tier_model.simulate_frequency_propagation(num_steps=20)
        
        # Store metrics
        metrics = self.tier_model.calculate_system_metrics()
        self.results['tier_model']['metrics'] = metrics
        self.results['tier_model']['simulation'] = sim_results
        
        # Run comparison simulation
        comparison = run_tier_comparison()
        self.results['tier_model']['comparison'] = comparison
        
        # Print key metrics
        print("Toroidal Multi-Tier Model Metrics:")
        print(f"  Tesla Node Ratio: {metrics['tesla_ratio']:.2f}")
        print(f"  Pathway Efficiency: {metrics['pathway_efficiency']:.2f}")
        print(f"  System Coherence: {metrics['system_coherence']:.2f}")
        
        print("\nImprovements with DR9 Alignment:")
        for key, value in comparison['improvements'].items():
            print(f"  {key}: {value:.1f}%")
    
    def run_logger_tests(self):
        """Run tests for the temporal serial logging system"""
        print("\nRunning temporal serial logging tests...")
        
        # Create simulation
        sim = TemporalLoggingSimulation(
            dimensions=3,
            tiers=3,
            simulation_steps=50,
            use_dr9_alignment=True
        )
        
        # Run simulation
        sim.run_simulation()
        
        # Get logger instance
        self.logger = sim.logger
        
        # Generate visualizations
        sim.generate_visualizations(output_dir=self.output_dir)
        
        # Store metrics
        metrics = sim.get_logger_metrics()
        self.results['logger']['metrics'] = metrics
        
        # Run comparison simulation
        comparison = run_logging_comparison()
        self.results['logger']['comparison'] = comparison
        
        # Print key metrics
        print("Temporal Serial Logging Metrics:")
        for key, value in metrics.items():
            print(f"  {key}: {value}")
        
        print("\nImprovements with DR9 Alignment:")
        for key, value in comparison['improvements'].items():
            print(f"  {key}: {value:.1f}%")
    
    def run_integrated_tests(self):
        """Run integrated tests combining both components"""
        print("\nRunning integrated system tests...")
        
        # Ensure both components are initialized
        if self.tier_model is None:
            self.run_tier_model_tests()
        if self.logger is None:
            self.run_logger_tests()
        
        # Integrated test: Use tier model to generate states, log them with logger
        
        # Create DR9-aligned tier model
        model_dr9 = ToroidalMultiTierModel(
            num_tiers=3,
            tier_resolution=9,
            use_dr9_alignment=True
        )
        
        # Create non-aligned tier model for comparison
        model_base = ToroidalMultiTierModel(
            num_tiers=3,
            tier_resolution=9,
            use_dr9_alignment=False
        )
        
        # Create loggers for each model
        logger_dr9 = TemporalSerialLogger(
            dimensions=3,
            tier_count=3,
            max_log_size=1000,
            use_toroidal_compression=True
        )
        
        logger_base = TemporalSerialLogger(
            dimensions=3,
            tier_count=3,
            max_log_size=1000,
            use_toroidal_compression=True
        )
        
        # Simulation parameters
        num_steps = 50
        
        # Run simulation with both models and log states
        dr9_metrics_history = []
        base_metrics_history = []
        
        for step in range(num_steps):
            # Generate states for both models
            model_dr9.simulate_frequency_propagation(num_steps=1)
            dr9_metrics = model_dr9.calculate_system_metrics()
            dr9_metrics_history.append(dr9_metrics)
            
            model_base.simulate_frequency_propagation(num_steps=1)
            base_metrics = model_base.calculate_system_metrics()
            base_metrics_history.append(base_metrics)
            
            # Create log entries from metrics
            dr9_log_entry = {
                1: {0: dr9_metrics['tesla_ratio']},
                2: {0: dr9_metrics['pathway_efficiency']},
                3: {
                    0: {
                        'system_coherence': dr9_metrics['system_coherence'],
                        'tesla_ratio': dr9_metrics['tesla_ratio'],
                        'pathway_efficiency': dr9_metrics['pathway_efficiency']
                    }
                }
            }
            
            base_log_entry = {
                1: {0: base_metrics['tesla_ratio']},
                2: {0: base_metrics['pathway_efficiency']},
                3: {
                    0: {
                        'system_coherence': base_metrics['system_coherence'],
                        'tesla_ratio': base_metrics['tesla_ratio'],
                        'pathway_efficiency': base_metrics['pathway_efficiency']
                    }
                }
            }
            
            # Log the states
            logger_dr9.log_state(dr9_log_entry)
            logger_base.log_state(base_log_entry)
        
        # Analyze logs for anomalies and patterns
        dr9_anomalies = logger_dr9.detect_anomalies(dimension=3, tier=0)
        base_anomalies = logger_base.detect_anomalies(dimension=3, tier=0)
        
        # Calculate integrated metrics
        integrated_metrics = {
            'tesla_ratio_improvement': (np.mean([m['tesla_ratio'] for m in dr9_metrics_history]) / 
                                      np.mean([m['tesla_ratio'] for m in base_metrics_history]) - 1) * 100,
            'pathway_efficiency_improvement': (np.mean([m['pathway_efficiency'] for m in dr9_metrics_history]) / 
                                             np.mean([m['pathway_efficiency'] for m in base_metrics_history]) - 1) * 100,
            'system_coherence_improvement': (np.mean([m['system_coherence'] for m in dr9_metrics_history]) / 
                                           np.mean([m['system_coherence'] for m in base_metrics_history]) - 1) * 100,
            'dr9_anomaly_count': len(dr9_anomalies),
            'base_anomaly_count': len(base_anomalies),
            'anomaly_reduction': (1 - len(dr9_anomalies) / max(1, len(base_anomalies))) * 100,
            'dr9_logger_metrics': logger_dr9.metrics,
            'base_logger_metrics': logger_base.metrics
        }
        
        # Store results
        self.results['integrated']['metrics'] = integrated_metrics
        self.results['integrated']['dr9_metrics_history'] = dr9_metrics_history
        self.results['integrated']['base_metrics_history'] = base_metrics_history
        
        # Print key metrics
        print("Integrated System Test Results:")
        print(f"  Tesla Ratio Improvement: {integrated_metrics['tesla_ratio_improvement']:.1f}%")
        print(f"  Pathway Efficiency Improvement: {integrated_metrics['pathway_efficiency_improvement']:.1f}%")
        print(f"  System Coherence Improvement: {integrated_metrics['system_coherence_improvement']:.1f}%")
        print(f"  Anomaly Reduction: {integrated_metrics['anomaly_reduction']:.1f}%")
        
        # Create visualization showing the combined performance
        self.create_integrated_visualization()
    
    def create_integrated_visualization(self):
        """Create visualizations for the integrated system test results"""
        # Ensure we have results
        if 'integrated' not in self.results or not self.results['integrated']:
            print("No integrated test results to visualize.")
            return
        
        # Extract data
        dr9_history = self.results['integrated']['dr9_metrics_history']
        base_history = self.results['integrated']['base_metrics_history']
        
        # Create figure with subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=(
                "System Coherence Comparison",
                "Tesla Ratio Comparison",
                "Pathway Efficiency Comparison",
                "Overall Performance Metrics"
            )
        )
        
        # Time steps
        steps = list(range(len(dr9_history)))
        
        # Plot System Coherence
        dr9_coherence = [m['system_coherence'] for m in dr9_history]
        base_coherence = [m['system_coherence'] for m in base_history]
        
        fig.add_trace(
            go.Scatter(x=steps, y=dr9_coherence, name="DR9-Aligned", line=dict(color='green')),
            row=1, col=1
        )
        fig.add_trace(
            go.Scatter(x=steps, y=base_coherence, name="Baseline", line=dict(color='blue')),
            row=1, col=1
        )
        
        # Plot Tesla Ratio
        dr9_tesla = [m['tesla_ratio'] for m in dr9_history]
        base_tesla = [m['tesla_ratio'] for m in base_history]
        
        fig.add_trace(
            go.Scatter(x=steps, y=dr9_tesla, name="DR9-Aligned", line=dict(color='green'),
                      showlegend=False),
            row=1, col=2
        )
        fig.add_trace(
            go.Scatter(x=steps, y=base_tesla, name="Baseline", line=dict(color='blue'),
                      showlegend=False),
            row=1, col=2
        )
        
        # Plot Pathway Efficiency
        dr9_efficiency = [m['pathway_efficiency'] for m in dr9_history]
        base_efficiency = [m['pathway_efficiency'] for m in base_history]
        
        fig.add_trace(
            go.Scatter(x=steps, y=dr9_efficiency, name="DR9-Aligned", line=dict(color='green'),
                      showlegend=False),
            row=2, col=1
        )
        fig.add_trace(
            go.Scatter(x=steps, y=base_efficiency, name="Baseline", line=dict(color='blue'),
                      showlegend=False),
            row=2, col=1
        )
        
        # Plot Overall Performance Metrics as bar chart
        metrics = self.results['integrated']['metrics']
        performance_metrics = [
            metrics['system_coherence_improvement'],
            metrics['tesla_ratio_improvement'],
            metrics['pathway_efficiency_improvement'],
            metrics['anomaly_reduction']
        ]
        
        metric_names = [
            "System Coherence",
            "Tesla Ratio",
            "Pathway Efficiency",
            "Anomaly Reduction"
        ]
        
        fig.add_trace(
            go.Bar(x=metric_names, y=performance_metrics, marker_color='orange'),
            row=2, col=2
        )
        
        # Update layout
        fig.update_layout(
            height=800,
            width=1000,
            title_text="Integrated System Performance: DR9-Aligned vs. Baseline",
            legend=dict(y=0.99, x=0.01, orientation='h')
        )
        
        # Update y-axis labels
        fig.update_yaxes(title_text="System Coherence", row=1, col=1)
        fig.update_yaxes(title_text="Tesla Ratio", row=1, col=2)
        fig.update_yaxes(title_text="Pathway Efficiency", row=2, col=1)
        fig.update_yaxes(title_text="Improvement (%)", row=2, col=2)
        
        # Update x-axis labels
        fig.update_xaxes(title_text="Simulation Step", row=2, col=1)
        fig.update_xaxes(title_text="Simulation Step", row=1, col=1)
        fig.update_xaxes(title_text="Simulation Step", row=1, col=2)
        fig.update_xaxes(title_text="Metric", row=2, col=2)
        
        # Save figure
        fig.write_image(f"{self.output_dir}/integrated_performance.png")
        
        # Create comparative visualization of the toroidal structure
        self.create_comparative_toroidal_visualization()
    
    def create_comparative_toroidal_visualization(self):
        """Create a side-by-side visualization of the toroidal structures"""
        # Create DR9-aligned model
        model_dr9 = ToroidalMultiTierModel(
            num_tiers=3,
            tier_resolution=9,
            use_dr9_alignment=True
        )
        
        # Create baseline model
        model_base = ToroidalMultiTierModel(
            num_tiers=3,
            tier_resolution=9,
            use_dr9_alignment=False
        )
        
        # Generate visualizations
        model_dr9.visualize_structure(
            show_paths=True,
            save_path=f"{self.output_dir}/dr9_toroidal_structure.png"
        )
        
        model_base.visualize_structure(
            show_paths=True,
            save_path=f"{self.output_dir}/baseline_toroidal_structure.png"
        )
        
        # Generate 3D visualizations
        model_dr9.generate_3d_visualization(
            save_path=f"{self.output_dir}/dr9_toroidal_3d.png"
        )
        
        model_base.generate_3d_visualization(
            save_path=f"{self.output_dir}/baseline_toroidal_3d.png"
        )
    
    def generate_summary_report(self):
        """Generate a summary report of all test results"""
        # Ensure we have results from all tests
        if (not self.results['tier_model'] or 
            not self.results['logger'] or 
            not self.results['integrated']):
            print("Missing test results. Run all tests first.")
            return
        
        # Create a consolidated summary of improvements
        summary = {
            'tier_model_improvements': self.results['tier_model']['comparison']['improvements'],
            'logger_improvements': self.results['logger']['comparison']['improvements'],
            'integrated_improvements': {
                k: v for k, v in self.results['integrated']['metrics'].items() 
                if k.endswith('improvement') or k.endswith('reduction')
            }
        }
        
        # Save summary as JSON
        with open(f"{self.output_dir}/summary_report.json", 'w') as f:
            json.dump(summary, f, indent=2)
        
        # Create a visualization of the improvements
        fig = make_subplots(
            rows=3, cols=1,
            subplot_titles=(
                "Toroidal Multi-Tier Model Improvements",
                "Temporal Serial Logging Improvements",
                "Integrated System Improvements"
            ),
            vertical_spacing=0.1
        )
        
        # Plot Tier Model Improvements
        tier_metrics = [
            summary['tier_model_improvements'].get('tesla_ratio', 0),
            summary['tier_model_improvements'].get('pathway_efficiency', 0),
            summary['tier_model_improvements'].get('system_coherence', 0),
            summary['tier_model_improvements'].get('energy_flow', 0)
        ]
        
        tier_names = [
            "Tesla Ratio",
            "Pathway Efficiency",
            "System Coherence",
            "Energy Flow"
        ]
        
        fig.add_trace(
            go.Bar(x=tier_names, y=tier_metrics, marker_color='blue'),
            row=1, col=1
        )
        
        # Plot Logger Improvements
        logger_metrics = []
        logger_names = []
        
        for key, value in summary['logger_improvements'].items():
            logger_metrics.append(value)
            logger_names.append(key.replace('_', ' ').title())
        
        fig.add_trace(
            go.Bar(x=logger_names, y=logger_metrics, marker_color='green'),
            row=2, col=1
        )
        
        # Plot Integrated Improvements
        integrated_metrics = []
        integrated_names = []
        
        for key, value in summary['integrated_improvements'].items():
            integrated_metrics.append(value)
            # Clean up name
            name = key.replace('_improvement', '').replace('_reduction', ' reduction')
            name = name.replace('_', ' ').title()
            integrated_names.append(name)
        
        fig.add_trace(
            go.Bar(x=integrated_names, y=integrated_metrics, marker_color='red'),
            row=3, col=1
        )
        
        # Update layout
        fig.update_layout(
            height=1000,
            width=800,
            title_text="Digital Root 9 Alignment: Improvement Summary",
        )
        
        # Update y-axis labels
        fig.update_yaxes(title_text="Improvement (%)", row=1, col=1)
        fig.update_yaxes(title_text="Improvement (%)", row=2, col=1)
        fig.update_yaxes(title_text="Improvement (%)", row=3, col=1)
        
        # Save figure
        fig.write_image(f"{self.output_dir}/improvement_summary.png")
        
        print(f"\nSummary report saved to {self.output_dir}/summary_report.json")
        print(f"Summary visualization saved to {self.output_dir}/improvement_summary.png")
    
    def run_all_tests(self):
        """Run all tests and generate summary report"""
        # Run individual component tests
        self.run_tier_model_tests()
        self.run_logger_tests()
        
        # Run integrated tests
        self.run_integrated_tests()
        
        # Generate summary report
        self.generate_summary_report()
        
        print(f"\nAll tests completed. Results saved to {self.output_dir}")


def run_comprehensive_tests():
    """Run a comprehensive test suite and return the results"""
    # Create test suite
    test_suite = IntegratedSystemTest(output_dir='./test_results')
    
    # Run all tests
    test_suite.run_all_tests()
    
    # Return results
    return test_suite.results


if __name__ == "__main__":
    # Run tests
    results = run_comprehensive_tests()