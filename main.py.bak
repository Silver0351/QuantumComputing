"""
Tesla Vortex Logic Framework

Interactive analysis and visualization of the Tesla Vortex Logic Framework,
a 9-branched fractal computational structure with azimuthal alignment.

This application provides tools to explore how computational pathways
flow through the fractal structure, optimizing for Tesla nodes (3,6,9)
to achieve higher computational efficiency.
"""

import streamlit as st
import numpy as np
import os
from datetime import datetime
import sys

# Configure page
st.set_page_config(
    page_title="Tesla Vortex Logic Framework",
    page_icon="🌀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import components for Tesla Fractal Visualization
sys.path.append('.')

# Check if tesla_fractal_visualization.py exists and import if available
if os.path.exists("tesla_fractal_visualization.py"):
    from tesla_fractal_visualization import (
        processor,
        TeslaFractalProcessor,
        TeslaFractalLogicBenchmark
    )
    TESLA_FRACTAL_AVAILABLE = True
else:
    TESLA_FRACTAL_AVAILABLE = False

# Create folders if they don't exist
os.makedirs("tesla_fractal_results", exist_ok=True)

# Sidebar for navigation
st.sidebar.title("Tesla Vortex Logic Framework")
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/7/79/Tesla_circa_1890.jpeg", width=200)
st.sidebar.markdown("---")

# Menu options in sidebar
menu = st.sidebar.radio(
    "Navigation",
    ["Home", "Tesla Fractal Visualization", "About"],
    index=0
)

# Home page
if menu == "Home":
    st.title("Tesla Vortex Logic Framework")
    
    st.markdown("""
    ## 9-Branched Azimuthal Fractal Logic Framework
    
    This interactive application visualizes and analyzes the Tesla Vortex Logic Framework, 
    which maps computational logic onto a 9-branched fractal structure with specific 
    azimuthal positioning of digital roots.
    
    ### Key Concepts
    
    - **Tesla Nodes (3,6,9)** are positioned at optimal azimuthal angles for maximum computational efficiency
    - **Computational Pathways** flow through the fractal structure, preferentially through Tesla nodes
    - **Azimuthal Alignment** maps each digital root to a specific position in the fractal
    - **Recursive Branching** creates a self-similar structure at multiple scales
    
    ### Features
    
    - Interactive 3D visualization of the 9-branched fractal structure
    - Computation pathway analysis and visualization
    - Optimal pathway finding for target output values
    - Performance benchmarking against standard logical implementation
    """)
    
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/7/78/Nikola_Tesla%2C_with_his_equipment_EDIT.jpg/1024px-Nikola_Tesla%2C_with_his_equipment_EDIT.jpg", 
             caption="Nikola Tesla with his equipment")
    
    st.markdown("""
    ## Getting Started
    
    Navigate to the **Tesla Fractal Visualization** section to explore the 9-branched
    azimuthal fractal structure and test computational pathways through it.
    
    This framework demonstrates how the principles of Tesla's vortex mathematics
    can be applied to create a efficient computational architecture based on
    geometrically-aligned digital root pathways.
    """)

# Tesla Fractal Visualization
elif menu == "Tesla Fractal Visualization":
    if TESLA_FRACTAL_AVAILABLE:
        # Main content for Tesla Fractal Visualization comes from the imported module
        st.header("Tesla Fractal Visualization")
        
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
                
                trace_df = []
                for i, t in enumerate(trace):
                    trace_df.append({
                        "Step": i, 
                        "Node": f"DR {t['node'].digital_root}" if t['node'] else "Input",
                        "Operation": t['node'].operation if t['node'] else "None",
                        "Resistance": f"{t['node'].resistance:.2f}" if t['node'] else "N/A",
                        "Efficiency": f"{t['node'].efficiency:.2f}" if t['node'] else "N/A",
                        "Input": f"{t['input']}", 
                        "Output": f"{t['output']:.4f}" if isinstance(t['output'], (int, float)) else f"{t['output']}"
                    })
                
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
                    import time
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
                    st.dataframe(comparison_data)
                    
                    # Create bar chart of errors
                    import matplotlib.pyplot as plt
                    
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
                    import time
                    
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
                
                st.dataframe(metrics_data)
                
                # Create visualizations
                st.subheader("Benchmark Visualizations")
                
                import matplotlib.pyplot as plt
                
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
                    import json
                    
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
    else:
        st.warning("Tesla Fractal Visualization component not found. Please run the setup first.")
        
        st.markdown("""
        ### Setup Instructions
        
        To use the Tesla Fractal Visualization, please ensure that the following files exist:
        - `tesla_fractal_logic_framework.py`
        - `tesla_fractal_visualization.py`
        
        This component visualizes the 9-branched Tesla fractal structure and allows you to test 
        computational pathways through it.
        """)
        
        if st.button("Check Again"):
            st.experimental_rerun()

# About
elif menu == "About":
    st.title("About the Tesla Vortex Logic Framework")
    
    st.markdown("""
    ## 9-Branched Azimuthal Fractal Structure
    
    The Tesla Vortex Logic Framework implements a 9-branched fractal structure where each branch corresponds 
    to a digital root (1-9) with specific azimuthal positioning. The Tesla nodes (3,6,9) are positioned at 
    optimal angles to create an efficient computational framework.
    
    ### Framework Architecture
    
    The 9-branched structure is organized as follows:
    
    **Central Branch (Position 9)**: Located at azimuth 0° (due north), representing the Completion Gate with highest computational efficiency.
    
    **Tesla Node Branches (Positions 3 & 6)**:
    - Position 3 branch at azimuth 120° - representing the Structure Gate
    - Position 6 branch at azimuth 240° - representing the Resonance Gate
    
    **Non-Tesla Branches (Positions 1, 2, 4, 5, 7, 8)**:
    - Position 1 branch at azimuth 40° - Origin Gate
    - Position 2 branch at azimuth 80° - Duality Gate
    - Position 4 branch at azimuth 160° - Stability Gate
    - Position 5 branch at azimuth 200° - Change Gate
    - Position 7 branch at azimuth 280° - Reflection Gate
    - Position 8 branch at azimuth 320° - Recursion Gate
    
    ### Computational Model
    
    The framework maps logical operations to specific pathways through this 9-branched structure.
    Computation flows through these pathways, with Tesla nodes (3,6,9) providing optimal computation
    due to their lower resistance values.
    
    Key computational pathways include:
    - TESLA_PATHWAY (9→3→6→9): The most efficient pathway through Tesla nodes
    - DIGITAL_ROOT (1→3→6→9): Following the digital root calculation pattern
    - VORTEX_CYCLE (9→8→7→6→5→4→3→2→1→9): A complete cycle through all nodes
    
    ### Theoretical Foundations
    
    This framework builds upon several mathematical concepts:
    
    1. **Digital Root Mathematics**: Each node corresponds to a digital root (1-9) with inherent mathematical properties
    2. **Vortex Mathematics**: The principles of Tesla's vortex mathematics inform the arrangement and interactions of nodes
    3. **Toroidal Computation**: The 9-branched structure can be mapped onto a torus, creating an elegant computational space
    4. **Fractal Self-Similarity**: The structure is recursive, with each branch following the same pattern at multiple scales
    """)
    
    # Acknowledgements
    st.subheader("Acknowledgements")
    
    st.markdown("""
    This framework was developed as an exploration into the mathematical principles attributed to
    Nikola Tesla, particularly his work with the numbers 3, 6, and 9, which he referred to as the
    "key to the universe."
    
    The 9-branched azimuthal fractal structure represents an attempt to formalize these principles
    into a coherent computational framework that can be tested and evaluated objectively.
    """)

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("© 2025 Tesla Vortex Logic Framework")

if __name__ == "__main__":
    # This will be executed when the script is run directly
    pass