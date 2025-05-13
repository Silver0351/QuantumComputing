#!/usr/bin/env python3
"""
Quantum Harmonic Symphony - Standalone Benchmark Suite Runner

This script provides an easy entry point to run the benchmark suite.
It handles command line arguments and launches either the Streamlit interface
or runs benchmarks directly from the command line.
"""

import os
import sys
import argparse
import json
import time
from pathlib import Path

def main():
    """Main entry point for the benchmark suite."""
    parser = argparse.ArgumentParser(
        description="Quantum Harmonic Symphony Benchmark Suite",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    
    # Add arguments
    parser.add_argument("--ui", action="store_true", 
                        help="Launch the Streamlit UI for interactive use")
    parser.add_argument("--run", action="store_true", 
                        help="Run benchmarks directly without UI")
    parser.add_argument("--benchmark", type=str, choices=[
                            "all", "compression", "digital_root", "circular_buffer", 
                            "e9_transform", "fibonacci_tesla", "intensive_simulation"
                        ], default="all",
                        help="Specific benchmark to run")
    parser.add_argument("--iterations", type=int, default=3,
                        help="Number of iterations per benchmark")
    parser.add_argument("--data-scale", type=str, 
                        choices=["small", "medium", "large", "extra_large"],
                        default="medium",
                        help="Data scale for benchmarks")
    parser.add_argument("--output", type=str, default="benchmark_results",
                        help="Output directory for results")
    parser.add_argument("--visualize", action="store_true",
                        help="Generate visualizations for results")
    
    args = parser.parse_args()
    
    # Create output directory if it doesn't exist
    output_dir = Path(args.output)
    output_dir.mkdir(exist_ok=True)
    
    # Determine mode of operation
    if args.ui:
        # Launch Streamlit UI
        launch_streamlit_ui()
    elif args.run:
        # Run benchmarks directly
        run_benchmarks(
            benchmark=args.benchmark,
            iterations=args.iterations,
            data_scale=args.data_scale,
            output_dir=output_dir,
            visualize=args.visualize
        )
    else:
        # No mode specified, show help
        parser.print_help()


def launch_streamlit_ui():
    """Launch the Streamlit UI."""
    try:
        import streamlit
        print("Launching Streamlit UI...")
        # Check if running directly or via streamlit run
        if os.environ.get("STREAMLIT_SCRIPT_PATH") != os.path.abspath("standalone_benchmark_suite.py"):
            os.environ["STREAMLIT_SCRIPT_PATH"] = os.path.abspath("standalone_benchmark_suite.py")
            os.system(f"streamlit run {os.path.abspath('standalone_benchmark_suite.py')}")
        else:
            print("Streamlit already running - continuing...")
    except ImportError:
        print("Error: Streamlit is not installed. Please install it with:")
        print("pip install streamlit")
        sys.exit(1)


def run_benchmarks(benchmark, iterations, data_scale, output_dir, visualize):
    """
    Run benchmarks directly without UI.
    
    Args:
        benchmark: Which benchmark to run ('all' or specific name)
        iterations: Number of iterations per benchmark
        data_scale: Data scale ('small', 'medium', 'large', 'extra_large')
        output_dir: Output directory for results
        visualize: Whether to generate visualizations
    """
    try:
        # Import the benchmark module
        from standalone_benchmark_suite import BenchmarkRunner, BenchmarkVisualizer
        import standalone_benchmark_suite
        
        # Update global settings
        standalone_benchmark_suite.BENCHMARK_ITERATIONS = iterations
        
        # Update data sizes based on scale
        if data_scale == "small":
            standalone_benchmark_suite.DATA_SIZES = [100, 1000, 10000]
        elif data_scale == "medium":
            standalone_benchmark_suite.DATA_SIZES = [1000, 10000, 100000]
        elif data_scale == "large":
            standalone_benchmark_suite.DATA_SIZES = [10000, 100000, 1000000]
        else:  # Extra Large
            standalone_benchmark_suite.DATA_SIZES = [100000, 1000000, 10000000]
        
        print(f"Running benchmarks with {iterations} iterations at {data_scale} scale...")
        print(f"Results will be saved to: {output_dir}")
        
        # Initialize benchmark runner
        runner = BenchmarkRunner()
        
        # Run selected benchmarks
        if benchmark == "all":
            results = runner.run_all_benchmarks()
        elif benchmark == "compression":
            runner.run_compression_benchmark()
        elif benchmark == "digital_root":
            runner.run_digital_root_processing_benchmark()
        elif benchmark == "circular_buffer":
            runner.run_circular_buffer_benchmark()
        elif benchmark == "e9_transform":
            runner.run_e9_transformation_benchmark()
        elif benchmark == "fibonacci_tesla":
            runner.run_fibonacci_tesla_encoding_benchmark()
        elif benchmark == "intensive_simulation":
            runner.run_intensive_simulation_benchmark()
        
        # Save results
        results_file = runner.save_results()
        print(f"Results saved to: {results_file}")
        
        # Generate visualizations if requested
        if visualize:
            print("Generating visualizations...")
            visualizer = BenchmarkVisualizer(runner.results)
            vis_paths = visualizer.create_summary_visualizations(str(output_dir / "visualizations"))
            print(f"Visualizations saved to: {output_dir / 'visualizations'}")
        
        print("Benchmarks completed successfully!")
    
    except ImportError as e:
        print(f"Error: Could not import benchmark module - {e}")
        print("Please make sure all required modules are installed and you're running from the correct directory.")
        sys.exit(1)


if __name__ == "__main__":
    main()