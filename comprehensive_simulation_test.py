"""
Comprehensive simulation test comparing different configurations of the 
harmonic gradient simulation model with metrics evaluation.

This script runs multiple variants of the simulation to evaluate the benefits
of the enhanced model with tunneling and musical notation mapping.
"""

import numpy as np
import pandas as pd
import time
from harmonic_gradient_simulation import run_simulation
import harmonic_gradient_simulation as hgs
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def run_comprehensive_tests():
    """Run comprehensive tests with different configurations and collect metrics."""
    print("\n===== COMPREHENSIVE SIMULATION TESTS =====")
    
    # Test configurations
    configs = [
        {
            'name': "Baseline",
            'dimensions': 5,
            'learning_rate': 0.05,
            'enable_tunneling': False,
            'enable_musical_mapping': False,
        },
        {
            'name': "Musical Mapping Only",
            'dimensions': 5,
            'learning_rate': 0.05,
            'enable_tunneling': False,
            'enable_musical_mapping': True,
        },
        {
            'name': "Tunneling Only",
            'dimensions': 5,
            'learning_rate': 0.05,
            'enable_tunneling': True,
            'enable_musical_mapping': False,
        },
        {
            'name': "Enhanced (Full)",
            'dimensions': 5,
            'learning_rate': 0.05,
            'enable_tunneling': True,
            'enable_musical_mapping': True,
        }
    ]
    
    # Temporarily adjust tunneling parameters to make tunneling more likely
    original_threshold = hgs.TUNNELING_THRESHOLD
    hgs.TUNNELING_THRESHOLD = 0.1
    
    # Results dictionary
    results = {}
    
    # Run each configuration
    for config in configs:
        name = config.pop('name')
        print(f"\n===== RUNNING {name.upper()} CONFIGURATION =====")
        
        # Run simulation with timing
        start_time = time.time()
        sim_results = run_simulation(iterations=50, **config)
        elapsed_time = time.time() - start_time
        
        # Extract key metrics
        metrics = sim_results['metrics']
        metrics['elapsed_time'] = elapsed_time
        
        # Store results with visualization
        results[name] = {
            'metrics': metrics,
            'visualization': sim_results['visualization']
        }
        
        # Print key results
        print(f"Final distance to target: {metrics['final_distance']:.4f}")
        print(f"Convergence speed: {metrics['convergence_speed']} iterations")
        if 'tunneling_count' in metrics:
            print(f"Tunneling events: {metrics['tunneling_count']}")
            print(f"Tunneling efficiency: {metrics['tunneling_efficiency']:.2%}")
        print(f"Time taken: {elapsed_time:.2f} seconds")
    
    # Restore original parameters
    hgs.TUNNELING_THRESHOLD = original_threshold
    
    # Generate comparative metrics table
    print("\n===== COMPARATIVE METRICS =====")
    metrics_df = pd.DataFrame({
        name: {
            'Final Distance': results[name]['metrics']['final_distance'],
            'Convergence Speed': results[name]['metrics']['convergence_speed'],
            'Tunneling Events': results[name]['metrics'].get('tunneling_count', 0),
            'Tunneling Efficiency': results[name]['metrics'].get('tunneling_efficiency', 0),
            'Time (seconds)': results[name]['metrics']['elapsed_time']
        } for name in results
    })
    
    print(metrics_df)
    
    # Generate comparative visualization
    fig = create_comparative_visualization(results)
    
    return results, metrics_df, fig

def create_comparative_visualization(results):
    """Create a comparative visualization of different configurations."""
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=["Comparative Metrics", "Performance by Configuration", 
                        "Computational Efficiency", "Transition Efficiency"],
        specs=[[{"type": "bar"}, {"type": "bar"}],
               [{"type": "bar"}, {"type": "bar"}]]
    )
    
    # We can't access the simulator history directly, so we'll create visualization
    # based on the metrics we extracted
    
    # Comparative metrics bar chart
    names = list(results.keys())
    
    # Final distances
    distances = [results[name]['metrics']['final_distance'] for name in names]
    
    fig.add_trace(
        go.Bar(
            x=names,
            y=distances,
            name="Final Distance",
            hovertemplate='%{x}<br>Final Distance: %{y:.4f}'
        ),
        row=1, col=1
    )
    
    # Convergence speed
    speeds = [results[name]['metrics']['convergence_speed'] for name in names]
    
    fig.add_trace(
        go.Bar(
            x=names,
            y=speeds,
            name="Convergence Speed",
            hovertemplate='%{x}<br>Convergence Speed: %{y} iterations'
        ),
        row=1, col=2
    )
    
    # Computational efficiency (Time per iteration)
    names = list(results.keys())
    times = [results[name]['metrics']['elapsed_time'] for name in names]
    
    fig.add_trace(
        go.Bar(
            x=names,
            y=times,
            name="Time (seconds)",
            hovertemplate='%{x}<br>Time: %{y:.2f} seconds'
        ),
        row=2, col=1
    )
    
    # Transition efficiency (improvement per iteration)
    avg_improvements = [results[name]['metrics']['avg_improvement_per_iteration'] 
                       for name in names]
    
    fig.add_trace(
        go.Bar(
            x=names,
            y=avg_improvements,
            name="Avg. Improvement/Iteration",
            hovertemplate='%{x}<br>Avg. Improvement: %{y:.6f}'
        ),
        row=2, col=2
    )
    
    # Update layout
    fig.update_layout(
        height=800, width=1000,
        title_text="Comparative Performance of Simulation Configurations",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    
    return fig

if __name__ == "__main__":
    results, metrics_df, fig = run_comprehensive_tests()
    
    # The visualization can be displayed in a Streamlit app or saved to a file
    print("\nSimulation tests completed. Metrics table and visualizations generated.")