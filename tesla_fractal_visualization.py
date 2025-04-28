"""
Tesla Fractal Visualization Component

This script creates an interactive Streamlit component for visualizing and testing
the 9-branched Tesla fractal logic framework with azimuthal positioning.

The visualization allows users to:
1. Interact with the 3D fractal structure
2. Visualize computation flow through the fractal
3. Test different logic operations and pathways
4. Compare Tesla fractal performance with standard logic
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import json
import time
import os
from datetime import datetime

# Import the Tesla fractal logic framework
from tesla_fractal_logic_framework import (
    TeslaFractalProcessor,
    TeslaFractalLogicBenchmark,
    TeslaNode
)

# Initialize processor (will be used by main.py)
processor = TeslaFractalProcessor(max_depth=3, use_toroidal_mapping=True)

# For standalone execution (not when imported by main.py)
if __name__ == "__main__":
    # Set page configuration when running directly
    st.set_page_config(
        page_title="Tesla Fractal Logic Framework",
        page_icon="🔄",
        layout="wide"
    )
    
    # Initialize processor with caching
    @st.cache_resource
    def get_processor():
        return processor
    
    # Title and introduction
    st.title("9-Branched Tesla Azimuthal Fractal Logic Framework")

st.markdown("""
This interactive tool visualizes and tests the 9-branched Tesla fractal logic framework 
where each branch corresponds to a digital root (1-9) with specific azimuthal positioning.

The Tesla nodes (3, 6, 9) are positioned at optimal azimuthal angles:
- Position 9 (Completion) at azimuth 0° (north)
- Position 3 (Structure) at azimuth 120°
- Position 6 (Resonance) at azimuth 240°

This structure creates a geometric framework for computational logic that leverages
the natural mathematical relationships between digital roots.
""")

# Create tabs for different functionality
tab1, tab2, tab3, tab4 = st.tabs([
    "Fractal Structure", 
    "Computation Flow", 
    "Pathway Testing",
    "Performance Benchmarks"
])

# Tab 1: Fractal Structure visualization
with tab1:
    st.header("9-Branched Tesla Fractal Structure")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Create the 3D visualization
        visualization_placeholder = st.empty()
        
        # Generate and display visualization
        fig = processor.visualize_fractal(show_pathways=True)
        visualization_placeholder.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Fractal Properties")
        
        st.markdown("""
        ### Node Types
        
        **Tesla Nodes** (red):
        - DR 9 (Completion): Central position, AND operation
        - DR 6 (Resonance): 240° position, OR operation
        - DR 3 (Structure): 120° position, NAND operation
        
        **Non-Tesla Nodes** (blue/purple):
        - DR 1 (Origin): 40° position, INPUT operation
        - DR 2 (Duality): 80° position, XOR operation
        - DR 4 (Stability): 160° position, BUFFER operation
        - DR 5 (Change): 200° position, XNOR operation
        - DR 7 (Reflection): 280° position, NOT operation
        - DR 8 (Recursion): 320° position, NOR operation
        
        ### Pathway Optimization
        
        The highlighted green pathway shows an optimized computational path through the fractal structure.
        """)
        
        # Show fractal view options
        st.subheader("Visualization Options")
        
        show_toroidal = st.checkbox("Use Toroidal Mapping", value=True)
        if show_toroidal != processor.use_toroidal_mapping:
            processor.use_toroidal_mapping = show_toroidal
            # Update visualization
            fig = processor.visualize_fractal(show_pathways=True)
            visualization_placeholder.plotly_chart(fig, use_container_width=True)
        
        # Option to save visualization
        if st.button("Save Visualization"):
            os.makedirs("tesla_fractal_results", exist_ok=True)
            filename = f"tesla_fractal_structure_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
            filepath = os.path.join("tesla_fractal_results", filename)
            fig.write_html(filepath)
            st.success(f"Visualization saved to {filepath}")

# Tab 2: Computation Flow visualization
with tab2:
    st.header("Computation Flow Through Fractal")
    
    # Input selection
    st.subheader("Input Values")
    
    col1, col2 = st.columns(2)
    with col1:
        input_x = st.slider("Input X", -1.0, 1.0, 0.5, 0.1)
    with col2:
        input_y = st.slider("Input Y", -1.0, 1.0, -0.5, 0.1)
    
    inputs = (input_x, input_y)
    
    # Pathway selection
    st.subheader("Computation Pathway")
    
    pathway_options = {
        "AND (Node 9)": processor.pathways["AND"],
        "OR (Node 6)": processor.pathways["OR"],
        "NAND (Node 3)": processor.pathways["NAND"],
        "Tesla Pathway (9→3→6→9)": processor.pathways["TESLA_PATHWAY"],
        "Digital Root Pathway (1→3→6→9)": processor.pathways["DIGITAL_ROOT"],
        "Full Vortex Cycle": processor.pathways["VORTEX_CYCLE"]
    }
    
    selected_pathway_name = st.selectbox("Select Computation Pathway", list(pathway_options.keys()))
    selected_pathway = pathway_options[selected_pathway_name]
    
    # Display the selected pathway
    st.markdown(f"**Selected Pathway:** {' → '.join([str(dr) for dr in selected_pathway])}")
    
    # Run computation and visualize
    compute_button = st.button("Compute & Visualize Flow")
    
    if compute_button:
        # Compute with trace
        result, trace = processor.compute_pathway(inputs, selected_pathway, trace=True)
        
        # Display result
        st.metric("Computation Result", f"{result:.4f}")
        
        # Create visualization
        fig = processor.visualize_computation_flow(inputs, selected_pathway)
        st.plotly_chart(fig, use_container_width=True)
        
        # Show computation trace details
        st.subheader("Step-by-Step Computation Trace")
        
        trace_df = pd.DataFrame([
            {
                "Step": i, 
                "Node": f"DR {t['node'].digital_root}" if t['node'] else "Input",
                "Operation": t['node'].operation if t['node'] else "None",
                "Resistance": f"{t['node'].resistance:.2f}" if t['node'] else "N/A",
                "Efficiency": f"{t['node'].efficiency:.2f}" if t['node'] else "N/A",
                "Input": f"{t['input']}", 
                "Output": f"{t['output']:.4f}" if isinstance(t['output'], (int, float)) else f"{t['output']}"
            } for i, t in enumerate(trace)
        ])
        
        st.dataframe(trace_df)

# Tab 3: Pathway Testing
with tab3:
    st.header("Optimal Pathway Testing")
    
    st.markdown("""
    Test how the Tesla fractal structure can find optimal pathways through the computational space
    to achieve a target output value. This demonstrates how the fractal structure can be used to
    solve problems by finding efficient computational pathways.
    """)
    
    # Input and target selection
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        test_input_x = st.slider("Test Input X", -1.0, 1.0, 0.0, 0.1)
    with col2:
        test_input_y = st.slider("Test Input Y", -1.0, 1.0, 0.0, 0.1)
    with col3:
        target_value = st.slider("Target Value", -1.0, 1.0, 0.5, 0.1)
    
    test_inputs = (test_input_x, test_input_y)
    
    # Max pathway length
    max_length = st.slider("Maximum Pathway Length", 1, 5, 3)
    
    # Find optimal pathway
    if st.button("Find Optimal Pathway"):
        with st.spinner("Finding optimal pathway..."):
            start_time = time.time()
            result, pathway, error = processor.compute_optimal_pathway(
                test_inputs, target_value, max_length=max_length
            )
            elapsed_time = time.time() - start_time
        
        # Display results
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Target Value", f"{target_value:.4f}")
        with col2:
            st.metric("Achieved Value", f"{result:.4f}")
        with col3:
            st.metric("Error", f"{error:.4f}")
        
        # Display pathway
        st.subheader("Optimal Pathway")
        st.markdown(f"**Pathway:** {' → '.join([str(dr) for dr in pathway])}")
        st.markdown(f"**Computation Time:** {elapsed_time:.4f} seconds")
        
        # Visualize the pathway
        fig = processor.visualize_computation_flow(test_inputs, pathway)
        st.plotly_chart(fig, use_container_width=True)
        
        # Test alternative pathways
        st.subheader("Alternative Pathways Comparison")
        
        # Define some alternative pathways to compare
        alternatives = [
            ("Tesla Nodes Only", [dr for dr in pathway if dr in [3, 6, 9]]),
            ("Non-Tesla Nodes Only", [dr for dr in pathway if dr not in [3, 6, 9]]),
            ("Reverse Pathway", list(reversed(pathway))),
            ("Digital Root Pathway", processor.pathways["DIGITAL_ROOT"]),
            ("Tesla Pathway", processor.pathways["TESLA_PATHWAY"])
        ]
        
        # Filter valid alternatives (non-empty, different from optimal)
        valid_alternatives = [(name, path) for name, path in alternatives 
                             if path and path != list(pathway)]
        
        if valid_alternatives:
            # Create comparison dataframe
            comparison_data = []
            
            # Add optimal pathway first
            optimal_result = result
            comparison_data.append({
                "Pathway Name": "Optimal Pathway",
                "Pathway": ' → '.join([str(dr) for dr in pathway]),
                "Result": f"{result:.4f}",
                "Error": f"{error:.4f}",
                "Error %": f"{100 * error / 2:.2f}%",  # Normalize to percentage of full range
                "Is Optimal": True
            })
            
            # Test alternatives
            for name, alt_path in valid_alternatives:
                alt_result = processor.compute_pathway(test_inputs, alt_path)
                alt_error = abs(alt_result - target_value)
                
                comparison_data.append({
                    "Pathway Name": name,
                    "Pathway": ' → '.join([str(dr) for dr in alt_path]),
                    "Result": f"{alt_result:.4f}",
                    "Error": f"{alt_error:.4f}",
                    "Error %": f"{100 * alt_error / 2:.2f}%",
                    "Is Optimal": False
                })
            
            # Create dataframe and display
            comparison_df = pd.DataFrame(comparison_data)
            st.dataframe(comparison_df)
            
            # Create bar chart of errors
            fig, ax = plt.subplots(figsize=(10, 5))
            
            pathway_names = [d["Pathway Name"] for d in comparison_data]
            errors = [float(d["Error"]) for d in comparison_data]
            
            # Create bars with different colors for optimal vs alternatives
            bar_colors = ['green' if d["Is Optimal"] else 'gray' for d in comparison_data]
            
            ax.bar(pathway_names, errors, color=bar_colors)
            ax.set_ylabel('Error')
            ax.set_title('Error Comparison Between Pathways')
            ax.set_ylim(0, max(errors) * 1.2)
            plt.xticks(rotation=45, ha='right')
            plt.tight_layout()
            
            st.pyplot(fig)
        else:
            st.info("No valid alternative pathways found for comparison.")

# Tab 4: Performance Benchmarks
with tab4:
    st.header("Tesla Fractal Logic Performance Benchmarks")
    
    st.markdown("""
    Compare the performance of the Tesla fractal logic framework against standard logical implementations.
    This benchmark tests accuracy, computational advantage, and execution time across different operations.
    """)
    
    # Create benchmark if button is clicked
    if st.button("Run Benchmark"):
        with st.spinner("Running benchmark tests..."):
            # Create benchmark
            benchmark = TeslaFractalLogicBenchmark(processor)
            
            # Run benchmark
            metrics = benchmark.run_benchmark(use_tesla_pathways=True)
        
        # Display overall results
        st.subheader("Overall Results")
        
        overall_advantage = metrics["overall_tesla_advantage"]
        advantage_color = "green" if overall_advantage > 0 else "red"
        
        st.markdown(f"**Overall Tesla Advantage:** <span style='color:{advantage_color};font-size:20px;'>{overall_advantage:.2f}%</span>", unsafe_allow_html=True)
        
        # Create metrics dataframe
        metrics_data = []
        
        for operation in metrics["accuracy"].keys():
            metrics_data.append({
                "Operation": operation,
                "Accuracy": f"{metrics['accuracy'][operation]:.2f}%",
                "Tesla Advantage": f"{metrics['tesla_advantage'][operation]:.2f}%",
                "Computation Time": f"{metrics['computation_time'][operation]:.6f}s"
            })
        
        metrics_df = pd.DataFrame(metrics_data)
        st.dataframe(metrics_df)
        
        # Create visualizations
        st.subheader("Benchmark Visualizations")
        
        # Create a figure with two subplots
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Prepare data
        operations = list(metrics["accuracy"].keys())
        accuracies = [metrics["accuracy"][op] for op in operations]
        advantages = [metrics["tesla_advantage"][op] for op in operations]
        
        # Accuracy bar chart
        bars = ax1.bar(operations, accuracies)
        
        # Color bars based on accuracy
        for i, bar in enumerate(bars):
            if accuracies[i] > 90:
                bar.set_color('green')
            elif accuracies[i] > 70:
                bar.set_color('orange')
            else:
                bar.set_color('red')
        
        ax1.set_ylim(0, 110)
        ax1.set_title("Tesla Fractal Logic Accuracy")
        ax1.set_ylabel("Accuracy (%)")
        ax1.grid(axis='y', alpha=0.3)
        plt.setp(ax1.get_xticklabels(), rotation=45, ha='right')
        
        # Advantage bar chart
        bars = ax2.bar(operations, advantages)
        
        # Color bars based on advantage
        for i, bar in enumerate(bars):
            if advantages[i] > 10:
                bar.set_color('green')
            elif advantages[i] > 0:
                bar.set_color('lightgreen')
            elif advantages[i] > -10:
                bar.set_color('orange')
            else:
                bar.set_color('red')
        
        # Add line for overall advantage
        ax2.axhline(y=overall_advantage, color='blue', linestyle='--')
        ax2.text(len(operations)/2, overall_advantage + 2, 
                f"Overall: {overall_advantage:.2f}%", 
                ha='center', va='bottom')
        
        ax2.set_title("Tesla Advantage over Standard Logic")
        ax2.set_ylabel("Advantage (%)")
        ax2.grid(axis='y', alpha=0.3)
        plt.setp(ax2.get_xticklabels(), rotation=45, ha='right')
        
        # Add overall title
        plt.suptitle("Tesla Fractal Logic Framework Benchmark", fontsize=16)
        plt.tight_layout(rect=[0, 0, 1, 0.95])  # Adjust for suptitle
        
        st.pyplot(fig)
        
        # Save results if desired
        if st.button("Save Benchmark Results"):
            os.makedirs("tesla_fractal_results", exist_ok=True)
            
            # Save metrics
            metrics_file = "tesla_fractal_results/tesla_fractal_benchmark.json"
            with open(metrics_file, 'w') as f:
                json.dump(metrics, f, indent=2)
            
            # Save visualization
            viz_file = "tesla_fractal_results/benchmark_visualization.png"
            fig.savefig(viz_file, dpi=300)
            
            st.success(f"Benchmark results saved to {metrics_file} and {viz_file}")
    else:
        st.info("Click 'Run Benchmark' to compare Tesla fractal logic against standard implementation.")
        
# Footer
st.markdown("---")
st.markdown("""
### About the Tesla Fractal Logic Framework

This framework implements a 9-branched Tesla azimuthal fractal structure for computational logic,
where each branch corresponds to a digital root (1-9) with specific azimuthal positioning.

The fractal structure maps logical operations to pathways through geometric space,
optimizing computation by leveraging the natural geometric relationships of Tesla nodes (3,6,9).

**Key Features:**
- Geometric logic gating defined by branch structure
- Probabilistic computation flow through optimal pathways
- Recursive branching with preserved azimuthal relationships
- Toroidal mapping of fractal structure for visualization
""")

if __name__ == "__main__":
    # This will be executed when the script is run directly
    pass