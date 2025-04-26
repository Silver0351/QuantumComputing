"""
Toroidal Logic Test Tab

This module adds a tab to the main application for testing the theory of
logic functions through toroidal mapping with DR9 alignment.
"""

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys
import time
import matplotlib
matplotlib.use('Agg')  # Needed for Streamlit

# Import the toroidal logic framework
from toroidal_logic_framework import ToroidalLogicSystem
import test_toroidal_logic as test_logic

def show_toroidal_logic_test_tab():
    """Display the toroidal logic test tab in the Streamlit interface"""
    st.title("Toroidal Logic Framework")
    
    st.markdown("""
    ## Logic Functions through DR9 Alignment
    
    This experimental module tests the theory that logical operations can be implemented
    through toroidal mapping with Digital Root 9 (DR9) alignment. The concept proposes that
    logical functions can follow paths of least resistance in a toroidal environment, 
    with the resistance determined by digital root patterns.
    
    The framework uses:
    - Toroidal mapping of logical operations
    - DR9 alignment for path optimization
    - Resistance coefficients for pathway selection
    - Time-stepped gradient functions for logic flow
    """)
    
    # Create tabs for different aspects of the theory
    tabs = st.tabs([
        "Theory Overview",
        "Interactive Demo",
        "Run Tests",
        "Visualization Gallery"
    ])
    
    # Tab 1: Theory Overview
    with tabs[0]:
        st.header("Theoretical Foundation")
        
        col1, col2 = st.columns([3, 2])
        
        with col1:
            st.markdown("""
            ### Key Concepts
            
            1. **Logic Braiding through Toroidal Structure**
               
               Logical operations are mapped onto a toroidal structure, where each position
               represents a specific logical state or operation. As waves traverse the toroid,
               they naturally follow paths of least resistance, effectively "routing" logical
               operations through the most efficient pathways.
               
            2. **DR9 Pattern Recognition for Logic Simplification**
            
               Digital Root 9 (DR9) alignment creates mathematical patterns that can simplify
               logical operations. Similar to how Karnaugh maps identify adjacent cells to
               simplify boolean expressions, DR9 pattern recognition identifies "mathematically 
               adjacent" operations for optimal routing.
               
            3. **Time-Stepped Gradient for Logic Flow**
            
               As the toroidal structure completes one oscillation cycle, it processes a complete
               set of logical operations. Different stages of the oscillation correspond to different
               logical transformations, creating a temporal dimension to logical processing.
               
            4. **Pre/Post Boolean Function Buffering**
            
               The system precomputes likely logic pathways based on observed patterns,
               allowing for rapid adaptation while maintaining deterministic behavior.
               This creates a predictive logic framework that balances stability and adaptability.
            """)
        
        with col2:
            st.image("attached_assets/image_1744790087333.png", caption="Karnaugh Map on a Torus")
            st.image("attached_assets/image_1744792307865.png", caption="Hybrid Shape Matrix - Temporal Cross-Section")
        
        st.markdown("""
        ### Mathematical Foundation
        
        The resistance coefficient for a logical pathway is calculated based on the digital root
        alignment of the input nodes:
        
        $$R_{path} = R_{base} \times f(DR)$$
        
        Where:
        - $R_{path}$ is the pathway resistance
        - $R_{base}$ is the base resistance for that logical operation
        - $f(DR)$ is a function of the digital roots of input nodes
        
        For perfect DR9 alignment:
        
        $$f(DR) = 0.5 \text{ if all } DR = 9$$
        
        For partial Tesla number alignment:
        
        $$f(DR) = 0.75 \text{ if any } DR \in \{3, 6, 9\}$$
        
        Otherwise:
        
        $$f(DR) = 1.0$$
        
        This creates a natural preference for pathways with DR9 alignment, effectively
        implementing a resistance-based routing mechanism for logical operations.
        """)
    
    # Tab 2: Interactive Demo
    with tabs[1]:
        st.header("Interactive Toroidal Logic Demo")
        
        st.markdown("""
        This interactive demo allows you to experiment with the toroidal logic framework
        and see how logical operations are routed through the toroidal structure based on
        DR9 alignment.
        """)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            # Controls for system configuration
            st.subheader("System Configuration")
            
            use_dr9 = st.checkbox("Use DR9 Alignment", value=True)
            num_tiers = st.slider("Number of Tiers", min_value=1, max_value=5, value=3)
            tier_resolution = st.slider("Tier Resolution", min_value=3, max_value=12, value=9, step=3)
            
            # Logic operation selection
            st.subheader("Logic Operation")
            
            operation_type = st.selectbox(
                "Select Logic Operation",
                options=["AND", "OR", "XOR", "NAND", "NOR", "XNOR"]
            )
            
            # Input values
            st.subheader("Input Values")
            
            input_a = st.checkbox("Input A", value=False)
            input_b = st.checkbox("Input B", value=True)
        
        with col2:
            # Create system and generate visualization
            if st.button("Generate Visualization"):
                # Create system
                system = ToroidalLogicSystem(
                    num_tiers=num_tiers,
                    tier_resolution=tier_resolution,
                    use_dr9_alignment=use_dr9
                )
                
                # Initialize some node values
                for tier in range(system.num_tiers):
                    for angle_idx in range(system.tier_resolution):
                        value = (tier + 1) * 9 + angle_idx * 3
                        system.nodes[tier][angle_idx].update_value(value)
                
                # Add the selected operation
                system.add_logical_operation(
                    operation_type,
                    input_positions=[(0, 0), (0, 3)],
                    output_positions=[(1, 0)]
                )
                
                # Set input values
                system.nodes[0][0].update_logical_state(input_a)
                system.nodes[0][3].update_logical_state(input_b)
                
                # Execute the operation
                result = system.execute_logical_operation(0)
                
                # Calculate resistance
                resistance = system.calculate_pathway_resistance(0)
                
                # Create visualization
                fig = system.visualize_logical_state()
                
                # Show visualization
                st.pyplot(fig)
                
                # Show result and resistance
                st.markdown(f"""
                ### Operation Result
                
                - {operation_type} Operation: {input_a} {operation_type} {input_b} = {result}
                - Pathway Resistance: {resistance:.4f}
                
                The visualization shows the logical state of the system after executing the operation.
                Node colors indicate their logical state and digital root alignment:
                
                - **Green**: True with DR9 alignment
                - **Lime**: True with Tesla number
                - **Blue**: True without special alignment
                - **Purple**: False with DR9 alignment
                - **Magenta**: False with Tesla number
                - **Red**: False without special alignment
                
                The number inside each node represents its digital root.
                """)
            else:
                st.info("Click 'Generate Visualization' to see the toroidal logic system in action.")
    
    # Tab 3: Run Tests
    with tabs[2]:
        st.header("Run Theory Tests")
        
        st.markdown("""
        This section allows you to run tests to validate the theory of logic functions
        through toroidal mapping with DR9 alignment. The tests compare the performance
        of DR9-aligned logic routing versus standard logic routing.
        """)
        
        if st.button("Run Comparison Tests"):
            # Create progress bar
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Function to update progress
            def update_progress(stage, pct):
                progress_bar.progress(pct)
                status_text.text(f"Running: {stage}...")
            
            # Create output directory
            output_dir = "logic_test_results"
            os.makedirs(output_dir, exist_ok=True)
            
            try:
                # Run comparison test with progress updates
                update_progress("Initializing DR9-aligned logic system", 0.1)
                time.sleep(0.5)  # Simulate computation time
                
                update_progress("Initializing standard logic system", 0.2)
                time.sleep(0.5)
                
                update_progress("Setting up logical operations", 0.3)
                time.sleep(0.5)
                
                update_progress("Generating test patterns", 0.4)
                time.sleep(0.5)
                
                update_progress("Simulating DR9-aligned logic flow", 0.5)
                time.sleep(0.5)
                
                update_progress("Simulating standard logic flow", 0.6)
                time.sleep(0.5)
                
                update_progress("Calculating comparison metrics", 0.7)
                time.sleep(0.5)
                
                update_progress("Generating visualizations", 0.8)
                time.sleep(0.5)
                
                # Actually run the test
                comparison_results = test_logic.compare_dr9_vs_standard_logic()
                
                update_progress("Analyzing logical operations in DR9 space", 0.9)
                test_logic.analyze_logical_operations_in_dr9_space()
                
                update_progress("Finalizing results", 1.0)
                time.sleep(0.5)
                
                # Display results
                st.success("Tests completed successfully!")
                
                # Show comparison summary
                st.subheader("Test Results Summary")
                
                comparison = comparison_results['comparison']
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric(
                        "Resistance Reduction", 
                        f"{comparison['avg_resistance_reduction']:.2f}%",
                        delta=f"{comparison['avg_resistance_reduction']:.1f}%"
                    )
                
                with col2:
                    st.metric(
                        "Tesla Number Improvement", 
                        f"{comparison['pattern_metrics']['tesla_improvement']:.2f}%",
                        delta=f"{comparison['pattern_metrics']['tesla_improvement']:.1f}%"
                    )
                
                with col3:
                    st.metric(
                        "DR9 Value Improvement", 
                        f"{comparison['pattern_metrics']['dr9_improvement']:.2f}%",
                        delta=f"{comparison['pattern_metrics']['dr9_improvement']:.1f}%"
                    )
                
                # Display interpretation
                st.markdown("### Interpretation of Results")
                
                if comparison['avg_resistance_reduction'] > 10:
                    st.success("✓ DR9 alignment significantly reduces the resistance of logical pathways")
                else:
                    st.error("✗ DR9 alignment has minimal effect on logical pathway resistance")
                
                if comparison['avg_operation_reordering'] > 1:
                    st.success("✓ DR9 alignment changes the execution order of logical operations")
                else:
                    st.error("✗ DR9 alignment has minimal effect on logical operation ordering")
                
                if comparison['pattern_metrics']['tesla_improvement'] > 5:
                    st.success("✓ DR9 alignment increases the prevalence of Tesla numbers (3,6,9) in the system")
                else:
                    st.error("✗ DR9 alignment has minimal effect on Tesla number prevalence")
                
                # Display sample visualizations
                st.subheader("Sample Visualizations")
                
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    st.image(os.path.join(output_dir, "dr9_cross_section.png"), 
                            caption="DR9-Aligned Logic System: Temporal Cross-Section",
                            use_container_width=True)
                
                with col2:
                    st.image(os.path.join(output_dir, "std_cross_section.png"), 
                            caption="Standard Logic System: Temporal Cross-Section",
                            use_container_width=True)
                
                st.image(os.path.join(output_dir, "logical_operations_dr9_mapping.png"), 
                        caption="Logical Operations in DR9 Space",
                        use_container_width=True)
                
                st.image(os.path.join(output_dir, "resistance_reduction.png"), 
                        caption="DR9 Alignment Effect on Logic Operation Resistance",
                        use_container_width=True)
                
                st.markdown("""
                **Note**: More detailed visualizations are available in the 'Visualization Gallery' tab.
                """)
                
            except Exception as e:
                st.error(f"An error occurred during testing: {str(e)}")
                st.exception(e)
        else:
            st.info("Click 'Run Comparison Tests' to start testing the theory.")
    
    # Tab 4: Visualization Gallery
    with tabs[3]:
        st.header("Visualization Gallery")
        
        st.markdown("""
        This gallery displays visualizations generated from the toroidal logic framework tests.
        The visualizations help illustrate how logical operations are mapped onto the toroidal
        structure and how DR9 alignment affects logic routing.
        """)
        
        # Check if test results exist
        output_dir = "logic_test_results"
        if os.path.exists(output_dir) and os.listdir(output_dir):
            # List available visualizations
            vis_files = [f for f in os.listdir(output_dir) if f.endswith('.png')]
            
            if vis_files:
                # Group visualizations by category
                categories = {
                    "Cross-Section": [f for f in vis_files if "cross_section" in f],
                    "Comparison": [f for f in vis_files if any(x in f for x in ["reduction", "improvement", "pattern"])],
                    "Operation Mapping": [f for f in vis_files if "mapping" in f or "alignment" in f],
                    "Basic Test": [f for f in vis_files if "basic_test" in f]
                }
                
                # Create selectbox for categories
                category = st.selectbox("Select Category", list(categories.keys()))
                
                # Show visualizations for selected category
                if category in categories and categories[category]:
                    for vis_file in categories[category]:
                        st.image(os.path.join(output_dir, vis_file), 
                                caption=vis_file.replace("_", " ").replace(".png", "").title(),
                                use_container_width=True)
                else:
                    st.warning(f"No visualizations found for category: {category}")
            else:
                st.warning("No visualizations found in the output directory.")
        else:
            st.warning("No test results found. Please run the tests first to generate visualizations.")

if __name__ == "__main__":
    # This allows the module to be run directly for testing
    show_toroidal_logic_test_tab()