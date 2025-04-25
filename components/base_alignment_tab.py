"""
Base Alignment Tab Component

This component provides a Streamlit interface for exploring the base alignment
simulation framework within the Quantum Harmonic Symphony Platform.

It integrates the convergent threshold simulation and base alignment 
mechanisms into the main application.
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import sys
import os

# Add parent directory to path to import convergent_threshold_simulation
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import simulation modules
from convergent_threshold_simulation import (
    ConvergentThresholdSimulation,
    ConvergenceDensityThreshold,
    FractalMerkleTree,
    digital_root_9,
    TESLA_NODES,
    GOLDEN_RATIO,
    BASE_11,
    BASE_12
)

def render_base_alignment_tab():
    """
    Render the Base Alignment tab in the Quantum Harmonic Symphony Platform.
    """
    st.title("Base-11 and Base-12 Alignment Framework")
    
    st.markdown("""
    This framework tests the alignment between Base-11 and Base-12 number systems using:
    
    1. **Convergence Density Thresholds** - Controlling fractal recursion with density metrics
    2. **Tesla Node Enhancement** - Prioritizing digital roots 3, 6, and 9
    3. **Dimensional Priority Weighting** - Using golden ratio decay in higher dimensions
    4. **Fractal Merkle Trees** - Multiplexing with threshold-controlled propagation
    
    The goal is to achieve 100% alignment between these number systems through
    controlled propagation that scales multiplicatively rather than exponentially.
    """)
    
    # Create tabs for different sections
    tabs = st.tabs([
        "Simulation Setup", 
        "Run Alignment Test", 
        "Explore Mechanics",
        "Advanced Visualization"
    ])
    
    # Set up session state for storing parameters and results
    if "base_alignment_tab" not in st.session_state:
        st.session_state.base_alignment_tab = {
            "base1": BASE_11,
            "base2": BASE_12,
            "max_dimensions": 5,
            "density_threshold": 0.8,
            "max_iterations": 20,
            "use_tesla": True,
            "use_dimensional": True,
            "adaptive_threshold": True,
            "test_pairs": [
                ("10", "10"),  # 11 in base 11, 12 in base 12
                (str(3), str(3)),
                (str(6), str(6)),
                (str(9), str(9)),
                ("15", "14"),  # 16 in base-11, 16 in base-12
                ("1A", "1B")   # 21 in base-11, 23 in base-12
            ],
            "simulation_results": None,
            "optimal_params": None
        }
    
    # Tab 1: Simulation Setup
    with tabs[0]:
        st.header("Simulation Configuration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Base Parameters")
            st.session_state.base_alignment_tab["base1"] = st.number_input(
                "Base 1", min_value=2, max_value=36, 
                value=st.session_state.base_alignment_tab["base1"]
            )
            st.session_state.base_alignment_tab["base2"] = st.number_input(
                "Base 2", min_value=2, max_value=36, 
                value=st.session_state.base_alignment_tab["base2"]
            )
            
            st.subheader("Fractal Parameters")
            st.session_state.base_alignment_tab["max_dimensions"] = st.slider(
                "Maximum Dimensions", min_value=3, max_value=8,
                value=st.session_state.base_alignment_tab["max_dimensions"]
            )
            st.session_state.base_alignment_tab["density_threshold"] = st.slider(
                "Convergence Density Threshold", min_value=0.5, max_value=0.95, 
                value=st.session_state.base_alignment_tab["density_threshold"], step=0.05
            )
            
        with col2:
            st.subheader("Propagation Controls")
            st.session_state.base_alignment_tab["max_iterations"] = st.slider(
                "Maximum Iterations", min_value=5, max_value=40,
                value=st.session_state.base_alignment_tab["max_iterations"]
            )
            st.session_state.base_alignment_tab["use_tesla"] = st.checkbox(
                "Use Tesla Node Enhancement", 
                value=st.session_state.base_alignment_tab["use_tesla"]
            )
            st.session_state.base_alignment_tab["use_dimensional"] = st.checkbox(
                "Use Dimensional Priority Weighting", 
                value=st.session_state.base_alignment_tab["use_dimensional"]
            )
            st.session_state.base_alignment_tab["adaptive_threshold"] = st.checkbox(
                "Use Adaptive Threshold Adjustment", 
                value=st.session_state.base_alignment_tab["adaptive_threshold"]
            )
        
        # Test pairs input
        st.subheader("Test Number Pairs")
        
        # Get current pairs
        current_pairs = st.session_state.base_alignment_tab["test_pairs"]
        
        # Number of pairs
        num_pairs = st.slider("Number of Test Pairs", min_value=1, max_value=10, 
                            value=len(current_pairs))
        
        # Generate input fields
        new_pairs = []
        base1 = st.session_state.base_alignment_tab["base1"]
        base2 = st.session_state.base_alignment_tab["base2"]
        
        for i in range(num_pairs):
            cols = st.columns(2)
            
            # Get current values if available
            default_num1 = current_pairs[i][0] if i < len(current_pairs) else str(i+1)
            default_num2 = current_pairs[i][1] if i < len(current_pairs) else str(i+1)
            
            with cols[0]:
                num1 = st.text_input(f"Pair {i+1} - Base-{base1} Number", 
                                   value=default_num1, key=f"base_align_num1_{i}")
            with cols[1]:
                num2 = st.text_input(f"Pair {i+1} - Base-{base2} Number", 
                                   value=default_num2, key=f"base_align_num2_{i}")
            
            # Validate inputs
            try:
                # Convert to decimal to check validity
                int(num1, base1)
                int(num2, base2)
                new_pairs.append((num1, num2))
            except ValueError:
                st.error(f"Invalid input for pair {i+1}. Please use valid digits for the specified bases.")
        
        # Update pairs
        st.session_state.base_alignment_tab["test_pairs"] = new_pairs
        
        # Save configuration button (for visual confirmation)
        if st.button("Save Configuration"):
            st.success("Configuration saved! You can now run the alignment simulation.")
    
    # Tab 2: Run Alignment Test
    with tabs[1]:
        st.header("Run Base Alignment Simulation")
        
        # Get current configuration
        config = st.session_state.base_alignment_tab
        
        st.markdown(f"""
        Current configuration:
        - Base-{config['base1']} and Base-{config['base2']} alignment
        - {config['max_dimensions']} dimensions with threshold {config['density_threshold']}
        - Tesla enhancement: {'Enabled' if config['use_tesla'] else 'Disabled'}
        - Dimensional priority: {'Enabled' if config['use_dimensional'] else 'Disabled'}
        - {len(config['test_pairs'])} test number pairs
        """)
        
        # Run simulation button
        if st.button("Run Alignment Simulation"):
            with st.spinner("Running alignment simulation..."):
                # Create simulator
                sim = ConvergentThresholdSimulation(
                    base1=config["base1"],
                    base2=config["base2"]
                )
                
                # Set up threshold mechanism with configured parameters
                sim.threshold_mechanism = ConvergenceDensityThreshold(
                    base1=config["base1"],
                    base2=config["base2"],
                    threshold=1e-6,  # Fixed precision threshold
                    max_dimensions=config["max_dimensions"],
                    use_tesla_weighting=config["use_tesla"],
                    use_dimensional_priority=config["use_dimensional"]
                )
                
                # Run simulation for each pair
                detailed_results = []
                summary_results = []
                
                for pair in config["test_pairs"]:
                    # Run convergence simulation
                    result = sim.run_single_number_simulation(
                        number1=pair[0],
                        number2=pair[1],
                        max_iterations=config["max_iterations"],
                        density_threshold=config["density_threshold"],
                        adaptive_threshold=config["adaptive_threshold"]
                    )
                    
                    # Run Merkle tree simulation
                    merkle_result = sim.run_merkle_tree_simulation(
                        number1=pair[0],
                        number2=pair[1],
                        max_depth=min(3, config["max_dimensions"]),  # Limit depth for visualization
                        threshold=config["density_threshold"]
                    )
                    
                    # Store detailed result
                    detailed_results.append({
                        "pair": pair,
                        "convergence_result": result,
                        "merkle_result": merkle_result
                    })
                    
                    # Create summary result
                    summary = {
                        "number1": pair[0],
                        "number2": pair[1],
                        "threshold_score": result["alignment_score"],
                        "merkle_score": merkle_result["convergence_percentage"],
                        "iterations": result["iterations"],
                        "converged_dimensions": result["converged_dimensions"]
                    }
                    summary_results.append(summary)
                
                # Store results in session state
                st.session_state.base_alignment_tab["simulation_results"] = {
                    "detailed": detailed_results,
                    "summary": summary_results,
                    "simulator": sim
                }
        
        # Display results if available
        if "simulation_results" in st.session_state.base_alignment_tab and st.session_state.base_alignment_tab["simulation_results"]:
            results = st.session_state.base_alignment_tab["simulation_results"]
            
            st.subheader("Alignment Simulation Results")
            
            # Calculate summary statistics
            summary = results["summary"]
            
            avg_threshold = np.mean([r["threshold_score"] for r in summary])
            avg_merkle = np.mean([r["merkle_score"] for r in summary])
            overall = avg_threshold * 0.7 + avg_merkle * 0.3
            
            # Display metrics
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Threshold Score", f"{avg_threshold:.2f}%")
            with col2:
                st.metric("Merkle Tree Score", f"{avg_merkle:.2f}%")
            with col3:
                st.metric("Overall Alignment", f"{overall:.2f}%")
            
            # Create dataframe for summary display
            df = pd.DataFrame(summary)
            
            # Calculate combined score
            df["combined_score"] = df["threshold_score"] * 0.7 + df["merkle_score"] * 0.3
            
            # Visualization
            fig = px.bar(
                df,
                x=[f"{r['number1']}-{r['number2']}" for r in summary],
                y=["threshold_score", "merkle_score"],
                title="Alignment Scores by Number Pair",
                labels={
                    "value": "Alignment Score (%)",
                    "variable": "Method"
                },
                barmode="group"
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Detailed results for each pair
            st.subheader("Detailed Results by Pair")
            
            for i, result in enumerate(results["detailed"]):
                pair = result["pair"]
                convergence = result["convergence_result"]
                merkle = result["merkle_result"]
                
                with st.expander(f"Pair {i+1}: Base-{config['base1']} '{pair[0]}' & Base-{config['base2']} '{pair[1]}'"):
                    # Display metrics
                    st.markdown(f"""
                    **Alignment Metrics**:
                    - Threshold Approach Score: {convergence['alignment_score']:.2f}%
                    - Merkle Tree Approach Score: {merkle['convergence_percentage']:.2f}%
                    - Iterations Required: {convergence['iterations']}
                    - Converged Dimensions: {convergence['converged_dimensions']} of {config['max_dimensions']}
                    """)
                    
                    # Show convergence visualization
                    st.plotly_chart(
                        results["simulator"].threshold_mechanism.visualize_convergence(convergence),
                        use_container_width=True
                    )
                    
                    # Show fractal representations
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown(f"**Initial Fractal Representation**")
                        st.write(f"Base-{config['base1']} '{pair[0]}': {convergence['initial_fractal1']}")
                        st.write(f"Base-{config['base2']} '{pair[1]}': {convergence['initial_fractal2']}")
                    
                    with col2:
                        st.markdown(f"**Final Fractal Representation**")
                        st.write(f"Base-{config['base1']} '{pair[0]}': {convergence['final_fractal1']}")
                        st.write(f"Base-{config['base2']} '{pair[1]}': {convergence['final_fractal2']}")
                    
                    # Show Merkle tree renderings
                    st.markdown("**Fractal Merkle Tree Convergence**")
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown(f"**Base-{config['base1']} Merkle Tree**")
                        fig1 = merkle["tree1"].visualize_tree(
                            highlight_converged=True,
                            other_tree=merkle["tree2"]
                        )
                        st.plotly_chart(fig1, use_container_width=True)
                    
                    with col2:
                        st.markdown(f"**Base-{config['base2']} Merkle Tree**")
                        fig2 = merkle["tree2"].visualize_tree(
                            highlight_converged=True,
                            other_tree=merkle["tree1"]
                        )
                        st.plotly_chart(fig2, use_container_width=True)
            
            # Overall analysis
            st.subheader("Overall Alignment Analysis")
            
            if overall >= 99.9:
                st.success("🎉 **Perfect Alignment Achieved!** The convergence density threshold and controlled fractal propagation approach has successfully achieved 100% alignment between Base-11 and Base-12 number systems.")
                
                st.markdown("""
                This validates our theoretical framework:
                1. Convergence density thresholds effectively limit computational scaling
                2. Tesla node enhancement creates natural alignment pathways
                3. Dimensional priority weighting prevents exponential explosion
                4. The combined approach transforms an exponential problem into a multiplicative one
                """)
                
            elif overall >= 95:
                st.success(f"✅ **Excellent Alignment Achieved!** The approach has demonstrated {overall:.2f}% alignment between Base-11 and Base-12 number systems.")
                
                st.markdown("""
                The results strongly support our theoretical framework, with only minor refinements needed:
                1. Fine-tuning of convergence thresholds may achieve perfect alignment
                2. The Tesla node enhancement is working effectively
                3. The multiplicative scaling approach is demonstrating excellent results
                """)
                
            elif overall >= 80:
                st.info(f"ℹ️ **Good Progress Toward Alignment.** The approach has achieved {overall:.2f}% alignment between the number systems.")
                
                st.markdown("""
                The framework shows promising results but needs optimization:
                1. Convergence thresholds may need adjustment
                2. Additional dimensions might improve alignment
                3. The core theoretical approach is valid but requires refinement
                """)
                
            else:
                st.warning(f"⚠️ **Partial Alignment Achieved.** The current configuration reached {overall:.2f}% alignment.")
                
                st.markdown("""
                The framework needs significant optimization:
                1. Try different convergence parameters
                2. Increase dimensions or iterations
                3. Consider adaptive threshold adjustments
                """)
            
            # Add optimization option
            if st.button("Optimize Parameters"):
                with st.spinner("Finding optimal parameters (this may take a while)..."):
                    # Create simulator
                    sim = ConvergentThresholdSimulation(
                        base1=config["base1"],
                        base2=config["base2"]
                    )
                    
                    # Define parameter ranges
                    parameter_ranges = {
                        "max_dimensions": [3, 4, 5, 6],
                        "max_iterations": [10, 15, 20, 25],
                        "density_threshold": [0.7, 0.75, 0.8, 0.85, 0.9],
                        "use_tesla_weighting": [True, False],
                        "use_dimensional_priority": [True, False],
                        "adaptive_threshold": [True, False]
                    }
                    
                    # Run optimization
                    optimal_params = sim.find_optimal_parameters(
                        config["test_pairs"],
                        parameter_ranges
                    )
                    
                    # Store result
                    st.session_state.base_alignment_tab["optimal_params"] = optimal_params
            
            # Display optimization results if available
            if "optimal_params" in st.session_state.base_alignment_tab and st.session_state.base_alignment_tab["optimal_params"]:
                opt = st.session_state.base_alignment_tab["optimal_params"]
                
                st.subheader("Optimized Parameters")
                
                # Success message based on score
                opt_score = opt["average_score"]
                if opt_score >= 99.9:
                    st.success(f"🎉 Optimization found parameters achieving perfect alignment ({opt_score:.2f}%)!")
                elif opt_score >= 95:
                    st.success(f"✅ Optimization found parameters achieving excellent alignment ({opt_score:.2f}%).")
                else:
                    st.info(f"ℹ️ Optimization found improved parameters reaching {opt_score:.2f}% alignment.")
                
                # Display parameters
                params = opt["parameters"]
                col1, col2 = st.columns(2)
                
                with col1:
                    st.metric("Dimensions", params["max_dimensions"])
                    st.metric("Iterations", params["max_iterations"])
                    st.metric("Threshold", f"{params['density_threshold']:.2f}")
                    
                with col2:
                    st.metric("Tesla Weighting", "Enabled" if params["use_tesla_weighting"] else "Disabled")
                    st.metric("Dimensional Priority", "Enabled" if params["use_dimensional_priority"] else "Disabled")
                    st.metric("Adaptive Threshold", "Enabled" if params["adaptive_threshold"] else "Disabled")
                
                # Offer to apply optimal parameters
                if st.button("Apply Optimal Parameters"):
                    # Update configuration with optimal parameters
                    st.session_state.base_alignment_tab["max_dimensions"] = params["max_dimensions"]
                    st.session_state.base_alignment_tab["max_iterations"] = params["max_iterations"]
                    st.session_state.base_alignment_tab["density_threshold"] = params["density_threshold"]
                    st.session_state.base_alignment_tab["use_tesla"] = params["use_tesla_weighting"]
                    st.session_state.base_alignment_tab["use_dimensional"] = params["use_dimensional_priority"]
                    st.session_state.base_alignment_tab["adaptive_threshold"] = params["adaptive_threshold"]
                    
                    # Clear previous results to encourage re-running with new parameters
                    st.session_state.base_alignment_tab["simulation_results"] = None
                    
                    st.success("Optimal parameters applied! Return to the Setup tab to see the changes, then run the simulation again.")
    
    # Tab 3: Explore Mechanics
    with tabs[2]:
        st.header("Explore Alignment Mechanics")
        
        component = st.selectbox("Select Component to Explore", [
            "Convergence Density Threshold",
            "Tesla Node Enhancement",
            "Dimensional Priority Weighting",
            "Fractal Merkle Trees"
        ])
        
        if component == "Convergence Density Threshold":
            st.subheader("Convergence Density Threshold")
            
            st.markdown("""
            The Convergence Density Threshold mechanism limits fractal recursion
            when sufficient alignment has been achieved, preventing exponential computational scaling.
            
            This transforms an exponential problem into a multiplicative one by:
            1. Measuring Tesla-aligned convergence density in each region
            2. Terminating computation when the density exceeds the threshold
            3. Focusing resources on regions requiring further refinement
            """)
            
            # Interactive demonstration
            st.subheader("Interactive Demonstration")
            
            # Parameters
            demo_threshold = st.slider("Convergence Threshold", 
                                     min_value=0.5, max_value=0.95, 
                                     value=0.8, step=0.05,
                                     key="demo_threshold")
            
            use_tesla = st.checkbox("Enable Tesla Enhancement", value=True,
                                  key="demo_tesla")
            
            # Generate density data
            np.random.seed(42)  # For reproducibility
            sample_size = 100
            
            # Create sample data
            values = np.random.randint(1, 10, size=sample_size)
            densities = []
            
            for v in values:
                dr = digital_root_9(v)
                tesla_factor = 1.0 + (dr/9) * GOLDEN_RATIO if dr in TESLA_NODES and use_tesla else 1.0
                density = (0.5 + 0.3 * np.random.random()) * tesla_factor
                densities.append(density)
            
            # Create dataframe
            df = pd.DataFrame({
                "Value": values,
                "Digital Root": [digital_root_9(v) for v in values],
                "Is Tesla": [digital_root_9(v) in TESLA_NODES for v in values],
                "Density": densities,
                "Exceeds Threshold": [d >= demo_threshold for d in densities]
            })
            
            # Show metrics
            total_count = len(df)
            tesla_count = sum(df["Is Tesla"])
            threshold_count = sum(df["Exceeds Threshold"])
            
            # Display metrics
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Tesla-Aligned Nodes", f"{tesla_count} ({tesla_count/total_count*100:.1f}%)")
            with col2:
                st.metric("Nodes Above Threshold", f"{threshold_count} ({threshold_count/total_count*100:.1f}%)")
            
            # Visualization
            fig = px.scatter(
                df,
                x="Value",
                y="Density",
                color="Is Tesla",
                symbol="Exceeds Threshold",
                color_discrete_map={True: "green", False: "blue"},
                labels={"Exceeds Threshold": "Above Threshold"}
            )
            
            fig.add_hline(
                y=demo_threshold,
                line_dash="dash",
                line_color="red",
                annotation_text=f"Threshold ({demo_threshold})",
                annotation_position="right"
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Computational savings analysis
            st.subheader("Computational Savings Analysis")
            
            # Parameters
            dim_count = st.slider("Number of Dimensions", min_value=3, max_value=8, value=5,
                                key="dims_count")
            
            # Calculate potential savings
            saved_computations = threshold_count * (2 ** dim_count)
            total_computations = total_count * (2 ** dim_count)
            savings_percent = saved_computations / total_computations * 100
            
            st.markdown(f"""
            **Computational Savings Analysis**:
            
            With {dim_count} dimensions and threshold {demo_threshold}:
            - Without thresholds: {total_computations:,} computational units
            - With thresholds: {total_computations - saved_computations:,} computational units
            - Savings: {saved_computations:,} units ({savings_percent:.1f}%)
            
            This demonstrates how convergence density thresholds transform exponential
            scaling into multiplicative scaling by terminating computation in regions
            that have already achieved sufficient convergence.
            """)
            
        elif component == "Tesla Node Enhancement":
            st.subheader("Tesla Node Enhancement")
            
            st.markdown("""
            Tesla Node Enhancement gives special mathematical treatment to numbers with
            digital roots 3, 6, and 9, based on Nikola Tesla's famous statement:
            
            > "If you only knew the magnificence of the 3, 6, and 9, then you would have the key to the universe."
            
            The enhancement creates natural resonance points where alignment occurs more readily.
            """)
            
            # Interactive demonstration
            st.subheader("Interactive Demonstration")
            
            enhancement = st.slider("Tesla Enhancement Factor", 
                                  min_value=0.0, max_value=2.0, 
                                  value=GOLDEN_RATIO, step=0.1,
                                  key="tesla_enhancement")
            
            # Generate sample data
            values = list(range(1, 28))
            weights = []
            
            for v in values:
                dr = digital_root_9(v)
                if dr in TESLA_NODES:
                    weight = 1.0 + (dr / 9) * enhancement
                else:
                    weight = 1.0
                weights.append(weight)
            
            # Create dataframe
            df = pd.DataFrame({
                "Value": values,
                "Digital Root": [digital_root_9(v) for v in values],
                "Is Tesla": [digital_root_9(v) in TESLA_NODES for v in values],
                "Weight": weights
            })
            
            # Display table
            st.dataframe(df)
            
            # Visualization
            fig = px.bar(
                df,
                x="Value",
                y="Weight",
                color="Is Tesla",
                hover_data=["Digital Root"],
                color_discrete_map={True: "green", False: "blue"},
                title="Tesla Node Enhancement Weighting"
            )
            
            # Add line at weight=1
            fig.add_hline(
                y=1.0,
                line_dash="dash",
                line_color="gray",
                annotation_text="Base Weight",
                annotation_position="left"
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Digital root pattern analysis
            st.subheader("Digital Root Pattern Analysis")
            
            # Group by digital root
            grouped = df.groupby("Digital Root").agg({
                "Value": list,
                "Weight": "mean",
                "Is Tesla": "sum"
            }).reset_index()
            
            # Sort by digital root
            grouped = grouped.sort_values("Digital Root")
            
            # Visualization
            fig = go.Figure()
            
            # Add bar for average weight
            fig.add_trace(go.Bar(
                x=grouped["Digital Root"],
                y=grouped["Weight"],
                name="Average Weight",
                marker_color=["green" if dr in TESLA_NODES else "blue" for dr in grouped["Digital Root"]]
            ))
            
            # Add line for perfect circle
            theta = np.linspace(0, 2*np.pi, 10)
            circle_x = [4.5 + 4.5*np.cos(t) for t in theta]
            circle_y = [1.5 + 0.5*np.sin(t) for t in theta]
            
            fig.add_trace(go.Scatter(
                x=circle_x,
                y=circle_y,
                mode="lines",
                line=dict(color="rgba(255,0,0,0.3)", width=3),
                name="Harmonic Pattern"
            ))
            
            # Update layout
            fig.update_layout(
                title="Digital Root Weight Pattern",
                xaxis_title="Digital Root",
                yaxis_title="Weight Factor",
                showlegend=True
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("""
            **Analysis**:
            - The 3, 6, and 9 digital roots (Tesla nodes) receive enhanced weighting
            - This creates a natural resonance pattern in weight distribution
            - The pattern demonstrates harmonic properties similar to wave interactions
            - These resonance points create alignment opportunities across different bases
            """)
            
        elif component == "Dimensional Priority Weighting":
            st.subheader("Dimensional Priority Weighting")
            
            st.markdown("""
            Dimensional Priority Weighting applies the golden ratio decay to higher dimensions,
            preventing exponential computational explosion while maintaining meaningful contributions
            from higher dimensions.
            
            This is critical for transforming an exponential computational problem into a
            multiplicative one, allowing our framework to scale efficiently.
            """)
            
            # Interactive demonstration
            st.subheader("Interactive Demonstration")
            
            dimensions = st.slider("Number of Dimensions", min_value=3, max_value=10, value=6,
                                 key="dim_priority_count")
            
            decay_factor = st.slider("Decay Factor", min_value=1.0, max_value=2.0, 
                                    value=GOLDEN_RATIO, step=0.1,
                                    key="dim_decay_factor")
            
            # Calculate weights
            dim_range = list(range(1, dimensions+1))
            weights = [1.0 / (decay_factor ** (d-1)) for d in dim_range]
            
            # Normalize weights
            weights = np.array(weights) / sum(weights)
            
            # Create dataframe
            df = pd.DataFrame({
                "Dimension": dim_range,
                "Raw Weight": [1.0 / (decay_factor ** (d-1)) for d in dim_range],
                "Normalized Weight": weights,
                "Computational Units": [int(10000 * w) for w in weights]
            })
            
            # Display table
            st.dataframe(df)
            
            # Visualization
            fig = px.bar(
                df,
                x="Dimension",
                y="Normalized Weight",
                title=f"Dimensional Priority Weighting (φ={decay_factor:.2f})",
                color="Normalized Weight",
                color_continuous_scale="viridis"
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Scaling comparison
            st.subheader("Computational Scaling Comparison")
            
            comp_dims = list(range(1, 11))
            
            scaling_df = pd.DataFrame({
                "Dimensions": comp_dims,
                "Exponential (2^d)": [2 ** d for d in comp_dims],
                "Multiplicative (d·log d)": [d * np.log2(d) if d > 0 else 0 for d in comp_dims],
                "Priority Weighted": [int(1000 * (1.0 / (decay_factor ** (d-1)))) for d in comp_dims]
            })
            
            # Visualize with log scale
            fig = go.Figure()
            
            fig.add_trace(go.Scatter(
                x=scaling_df["Dimensions"],
                y=scaling_df["Exponential (2^d)"],
                mode="lines+markers",
                name="Exponential"
            ))
            
            fig.add_trace(go.Scatter(
                x=scaling_df["Dimensions"],
                y=scaling_df["Multiplicative (d·log d)"],
                mode="lines+markers",
                name="Multiplicative"
            ))
            
            fig.add_trace(go.Scatter(
                x=scaling_df["Dimensions"],
                y=scaling_df["Priority Weighted"],
                mode="lines+markers",
                name="Priority Weighted"
            ))
            
            fig.update_layout(
                title="Computational Scaling Comparison",
                xaxis_title="Dimensions",
                yaxis_title="Computational Units",
                yaxis_type="log",
                legend=dict(
                    yanchor="top",
                    y=0.99,
                    xanchor="left",
                    x=0.01
                )
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown(f"""
            **Analysis**:
            
            With dimensional priority weighting (decay factor φ={decay_factor:.2f}):
            
            - Dimension 1 receives {weights[0]*100:.1f}% of computational resources
            - Each successive dimension receives progressively less resources
            - After dimension {len([w for w in weights if w > 0.05])}, each dimension contributes less than 5% to the total
            
            This creates a controlled propagation that:
            1. Places most resources in the most important dimensions
            2. Still allows higher dimensions to contribute meaningfully
            3. Prevents exponential computational explosion
            4. Transforms the problem from exponential to multiplicative scaling
            """)
            
        elif component == "Fractal Merkle Trees":
            st.subheader("Fractal Merkle Trees")
            
            st.markdown("""
            Fractal Merkle Trees combine the structure of hash trees with
            fractal propagation controlled by convergence density thresholds.
            
            This approach allows for efficient multiplexing of fractal structures
            with threshold-controlled propagation to prevent exponential explosion.
            """)
            
            # Interactive demonstration
            st.subheader("Interactive Demonstration")
            
            col1, col2 = st.columns(2)
            
            with col1:
                demo_base1 = st.number_input("Base 1", min_value=2, max_value=36, value=11,
                                          key="merkle_base1")
                demo_value1 = st.number_input("Value 1", min_value=1, max_value=100, value=21,
                                           key="merkle_value1")
            
            with col2:
                demo_base2 = st.number_input("Base 2", min_value=2, max_value=36, value=12,
                                          key="merkle_base2")
                demo_value2 = st.number_input("Value 2", min_value=1, max_value=100, value=23,
                                           key="merkle_value2")
            
            depth = st.slider("Tree Depth", min_value=1, max_value=4, value=3,
                            key="merkle_depth")
            threshold = st.slider("Convergence Threshold", min_value=0.5, max_value=0.95, 
                               value=0.8, step=0.05, key="merkle_threshold")
            
            # Create trees
            tree1 = FractalMerkleTree(demo_base1, depth, threshold)
            tree2 = FractalMerkleTree(demo_base2, depth, threshold)
            
            # Build trees
            tree1.build_tree(demo_value1)
            tree2.build_tree(demo_value2)
            
            # Calculate convergence
            density, percentage = tree1.calculate_tree_convergence(tree2)
            
            # Display metrics
            st.markdown(f"""
            **Tree Metrics**:
            - Base-{demo_base1} Tree Nodes: {tree1.node_count}
            - Base-{demo_base2} Tree Nodes: {tree2.node_count}
            - Convergence Density: {density:.4f}
            - Convergence Percentage: {percentage:.2f}%
            """)
            
            # Visualize trees
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown(f"**Base-{demo_base1} Fractal Merkle Tree**")
                fig1 = tree1.visualize_tree(highlight_converged=True, other_tree=tree2)
                st.plotly_chart(fig1, use_container_width=True)
            
            with col2:
                st.markdown(f"**Base-{demo_base2} Fractal Merkle Tree**")
                fig2 = tree2.visualize_tree(highlight_converged=True, other_tree=tree1)
                st.plotly_chart(fig2, use_container_width=True)
            
            # Node distribution analysis
            st.subheader("Node Distribution Analysis")
            
            # Count Tesla vs non-Tesla nodes
            tesla_count1 = sum(1 for node in get_all_nodes(tree1.root) if node.is_tesla)
            non_tesla_count1 = tree1.node_count - tesla_count1
            
            tesla_count2 = sum(1 for node in get_all_nodes(tree2.root) if node.is_tesla)
            non_tesla_count2 = tree2.node_count - tesla_count2
            
            # Count converged nodes
            converged_count = sum(1 for node in get_all_nodes(tree1.root) if node.converged)
            
            # Create node distribution dataframe
            node_df = pd.DataFrame({
                "Tree": [f"Base-{demo_base1}", f"Base-{demo_base2}"],
                "Tesla Nodes": [tesla_count1, tesla_count2],
                "Non-Tesla Nodes": [non_tesla_count1, non_tesla_count2],
                "Total Nodes": [tree1.node_count, tree2.node_count]
            })
            
            # Create convergence dataframe
            conv_df = pd.DataFrame({
                "Category": ["Converged", "Not Converged"],
                "Count": [converged_count, tree1.node_count - converged_count]
            })
            
            # Display node distribution
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Node Type Distribution**")
                fig = px.bar(
                    node_df,
                    x="Tree",
                    y=["Tesla Nodes", "Non-Tesla Nodes"],
                    title="Node Type Distribution",
                    labels={"value": "Count", "variable": "Node Type"},
                    barmode="stack"
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("**Convergence Status**")
                fig = px.pie(
                    conv_df,
                    values="Count",
                    names="Category",
                    title="Node Convergence Status",
                    color="Category",
                    color_discrete_map={"Converged": "green", "Not Converged": "red"}
                )
                st.plotly_chart(fig, use_container_width=True)
            
            st.markdown(f"""
            **Analysis**:
            
            - The Fractal Merkle Tree approach creates structured comparison between number systems
            - Tesla nodes ({tesla_count1 + tesla_count2} total) generate more children with controlled propagation
            - {converged_count} nodes ({converged_count/tree1.node_count*100:.1f}%) have achieved convergence, allowing computation to terminate early
            - Convergence density threshold of {threshold} results in {percentage:.2f}% overall alignment
            
            This demonstrates how the multiplexed fractal structure with controlled propagation
            achieves efficient alignment between different number bases.
            """)
    
    # Tab 4: Advanced Visualization
    with tabs[3]:
        st.header("Advanced Visualization")
        
        st.markdown("""
        This section provides advanced visualizations of the base alignment mechanisms,
        helping to illustrate the theoretical concepts of the framework.
        """)
        
        viz_type = st.selectbox("Select Visualization Type", [
            "Convergence Process Animation",
            "Cross-Base Alignment Matrix",
            "Fractal Representation Heatmap",
            "Tesla Flow Pathway Visualization"
        ])
        
        if viz_type == "Convergence Process Animation":
            st.subheader("Convergence Process Animation")
            
            st.markdown("""
            This visualization animates the convergence process between numbers
            in Base-11 and Base-12, showing how the fractal representations converge
            over multiple iterations through controlled propagation.
            """)
            
            # Parameters
            anim_base1 = st.number_input("Base 1", min_value=2, max_value=36, value=11,
                                      key="anim_base1")
            anim_base2 = st.number_input("Base 2", min_value=2, max_value=36, value=12,
                                      key="anim_base2")
            
            anim_number1 = st.text_input("Number 1", value="10", key="anim_number1")
            anim_number2 = st.text_input("Number 2", value="10", key="anim_number2")
            
            dimensions = st.slider("Dimensions", min_value=3, max_value=6, value=5,
                                 key="anim_dimensions")
            
            playback_speed = st.slider("Playback Speed", min_value=1, max_value=10, value=3,
                                     key="anim_speed")
            
            if st.button("Generate Animation"):
                try:
                    # Create convergence mechanism
                    mechanism = ConvergenceDensityThreshold(
                        base1=anim_base1,
                        base2=anim_base2,
                        max_dimensions=dimensions,
                        use_tesla_weighting=True,
                        use_dimensional_priority=True
                    )
                    
                    # Run convergence simulation to get history
                    result = mechanism.apply_controlled_propagation(
                        anim_number1, anim_number2,
                        max_iterations=20,
                        density_threshold=0.8,
                        adaptive_threshold=True
                    )
                    
                    history = result["history"]
                    
                    # Create animation
                    fig = make_subplots(rows=2, cols=2,
                                      subplot_titles=(
                                          "Fractal Representation Evolution",
                                          "Convergence Error",
                                          "Dimensional Differences",
                                          "Convergence Status"
                                      ))
                    
                    # Calculate max values for consistent scaling
                    max_val = max(
                        np.max([h["fractal1"] for h in history]),
                        np.max([h["fractal2"] for h in history])
                    )
                    
                    # Create frames for animation
                    frames = []
                    
                    for i, step in enumerate(history):
                        frame_data = []
                        
                        # Plot 1: Radar chart of fractal representations
                        theta = [f"Dim {d+1}" for d in range(dimensions)]
                        
                        # Base1 trace
                        frame_data.append(go.Scatterpolar(
                            r=step["fractal1"],
                            theta=theta,
                            fill="toself",
                            name=f"Base-{anim_base1}",
                            subplot="polar1"
                        ))
                        
                        # Base2 trace
                        frame_data.append(go.Scatterpolar(
                            r=step["fractal2"],
                            theta=theta,
                            fill="toself",
                            name=f"Base-{anim_base2}",
                            subplot="polar1"
                        ))
                        
                        # Plot 2: Convergence error
                        iterations = [h["iteration"] for h in history[:i+1]]
                        densities = [h["convergence_density"] for h in history[:i+1]]
                        
                        frame_data.append(go.Scatter(
                            x=iterations,
                            y=densities,
                            mode="lines+markers",
                            name="Convergence Density",
                            xaxis="x2",
                            yaxis="y2"
                        ))
                        
                        # Plot 3: Dimensional differences heatmap
                        diff = np.abs(step["fractal1"] - step["fractal2"])
                        
                        frame_data.append(go.Heatmap(
                            z=[diff],
                            x=[f"Dim {d+1}" for d in range(dimensions)],
                            y=["Difference"],
                            colorscale="Viridis",
                            xaxis="x3",
                            yaxis="y3"
                        ))
                        
                        # Plot 4: Convergence status
                        frame_data.append(go.Bar(
                            x=[f"Dim {d+1}" for d in range(dimensions)],
                            y=[1 if c else 0 for c in step["converged_regions"]],
                            marker_color=["green" if c else "red" for c in step["converged_regions"]],
                            xaxis="x4",
                            yaxis="y4"
                        ))
                        
                        # Add frame
                        frames.append(go.Frame(
                            data=frame_data,
                            name=f"frame{i}"
                        ))
                    
                    # Create base figure with first frame data
                    fig = go.Figure(
                        data=frames[0]["data"],
                        frames=frames,
                        layout=go.Layout(
                            title=f"Convergence Process: Base-{anim_base1} '{anim_number1}' & Base-{anim_base2} '{anim_number2}'",
                            updatemenus=[{
                                "type": "buttons",
                                "buttons": [
                                    {
                                        "label": "Play",
                                        "method": "animate",
                                        "args": [None, {
                                            "frame": {"duration": 1000 / playback_speed, "redraw": True},
                                            "fromcurrent": True,
                                            "transition": {"duration": 500 / playback_speed}
                                        }]
                                    },
                                    {
                                        "label": "Pause",
                                        "method": "animate",
                                        "args": [[None], {
                                            "frame": {"duration": 0, "redraw": True},
                                            "mode": "immediate",
                                            "transition": {"duration": 0}
                                        }]
                                    }
                                ]
                            }],
                            height=800
                        )
                    )
                    
                    # Show animation
                    st.plotly_chart(fig, use_container_width=True)
                    
                except ValueError:
                    st.error("Invalid input. Please enter valid numbers for the specified bases.")
            
        elif viz_type == "Cross-Base Alignment Matrix":
            st.subheader("Cross-Base Alignment Matrix")
            
            st.markdown("""
            This visualization shows the alignment between numbers across different bases,
            creating a matrix of alignment scores to identify patterns and optimal pathways.
            """)
            
            # Parameters
            base1 = st.number_input("Base 1", min_value=2, max_value=36, value=11,
                                 key="matrix_base1")
            base2 = st.number_input("Base 2", min_value=2, max_value=36, value=12,
                                 key="matrix_base2")
            
            max_value = st.slider("Maximum Value to Test", min_value=5, max_value=50, value=20,
                                key="matrix_max")
            
            use_tesla = st.checkbox("Use Tesla Enhancement", value=True,
                                 key="matrix_tesla")
            
            if st.button("Generate Alignment Matrix"):
                with st.spinner("Calculating alignment scores..."):
                    # Create mechanism with or without Tesla enhancement
                    mechanism = ConvergenceDensityThreshold(
                        base1=base1,
                        base2=base2,
                        max_dimensions=4,  # Limit for performance
                        use_tesla_weighting=use_tesla,
                        use_dimensional_priority=True
                    )
                    
                    # Calculate alignment scores for all pairs up to max_value
                    scores = np.zeros((max_value+1, max_value+1))
                    
                    for i in range(1, max_value+1):
                        for j in range(1, max_value+1):
                            # Quick convergence test
                            result = mechanism.apply_controlled_propagation(
                                str(i), str(j),
                                max_iterations=5,  # Limit for performance
                                density_threshold=0.8
                            )
                            
                            scores[i, j] = result["alignment_score"]
                    
                    # Create heatmap
                    fig = go.Figure(data=go.Heatmap(
                        z=scores[1:, 1:],
                        x=[f"{i}" for i in range(1, max_value+1)],
                        y=[f"{i}" for i in range(1, max_value+1)],
                        colorscale="Viridis",
                        zmin=0,
                        zmax=100,
                        colorbar=dict(title="Alignment Score (%)")
                    ))
                    
                    fig.update_layout(
                        title=f"Alignment Matrix: Base-{base1} vs Base-{base2}",
                        xaxis_title=f"Base-{base1} Number",
                        yaxis_title=f"Base-{base2} Number"
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Analyze Tesla nodes in matrix
                    st.subheader("Tesla Node Analysis")
                    
                    # Mark Tesla nodes
                    tesla_x = [i for i in range(1, max_value+1) if digital_root_9(i) in TESLA_NODES]
                    tesla_y = [i for i in range(1, max_value+1) if digital_root_9(i) in TESLA_NODES]
                    
                    # Calculate average scores
                    tesla_tesla_scores = []
                    tesla_non_scores = []
                    non_tesla_scores = []
                    
                    for i in range(1, max_value+1):
                        for j in range(1, max_value+1):
                            score = scores[i, j]
                            
                            if i in tesla_x and j in tesla_y:
                                tesla_tesla_scores.append(score)
                            elif i in tesla_x or j in tesla_y:
                                tesla_non_scores.append(score)
                            else:
                                non_tesla_scores.append(score)
                    
                    # Display metrics
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        avg_tt = np.mean(tesla_tesla_scores) if tesla_tesla_scores else 0
                        st.metric("Tesla-Tesla Avg", f"{avg_tt:.2f}%")
                    
                    with col2:
                        avg_tn = np.mean(tesla_non_scores) if tesla_non_scores else 0
                        st.metric("Tesla-Non Avg", f"{avg_tn:.2f}%")
                    
                    with col3:
                        avg_nn = np.mean(non_tesla_scores) if non_tesla_scores else 0
                        st.metric("Non-Non Avg", f"{avg_nn:.2f}%")
                    
                    # Augmented visualization with Tesla node marks
                    fig = go.Figure(data=go.Heatmap(
                        z=scores[1:, 1:],
                        x=[f"{i}" for i in range(1, max_value+1)],
                        y=[f"{i}" for i in range(1, max_value+1)],
                        colorscale="Viridis",
                        zmin=0,
                        zmax=100,
                        colorbar=dict(title="Alignment Score (%)")
                    ))
                    
                    # Add markers for Tesla nodes on x-axis
                    for tx in tesla_x:
                        fig.add_shape(
                            type="line",
                            x0=tx-0.5, x1=tx-0.5,
                            y0=0, y1=max_value,
                            line=dict(color="red", width=2, dash="dash")
                        )
                    
                    # Add markers for Tesla nodes on y-axis
                    for ty in tesla_y:
                        fig.add_shape(
                            type="line",
                            x0=0, x1=max_value,
                            y0=ty-0.5, y1=ty-0.5,
                            line=dict(color="red", width=2, dash="dash")
                        )
                    
                    fig.update_layout(
                        title=f"Alignment Matrix with Tesla Nodes: Base-{base1} vs Base-{base2}",
                        xaxis_title=f"Base-{base1} Number",
                        yaxis_title=f"Base-{base2} Number",
                        annotations=[
                            dict(
                                x=tx-0.5,
                                y=max_value+0.5,
                                text=f"T{digital_root_9(tx)}",
                                showarrow=False,
                                yshift=10,
                                font=dict(color="red")
                            ) for tx in tesla_x
                        ] + [
                            dict(
                                x=-0.5,
                                y=ty-0.5,
                                text=f"T{digital_root_9(ty)}",
                                showarrow=False,
                                xshift=-10,
                                font=dict(color="red")
                            ) for ty in tesla_y
                        ]
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    st.markdown(f"""
                    **Analysis**:
                    
                    - Tesla-Tesla pairs average {avg_tt:.2f}% alignment
                    - Tesla-Non Tesla pairs average {avg_tn:.2f}% alignment
                    - Non-Tesla pairs average {avg_nn:.2f}% alignment
                    
                    This demonstrates the enhanced alignment capabilities when Tesla nodes
                    (numbers with digital roots 3, 6, 9) are involved in the comparison.
                    """)
            
        elif viz_type == "Fractal Representation Heatmap":
            st.subheader("Fractal Representation Heatmap")
            
            st.markdown("""
            This visualization displays the fractal representations of numbers in different bases
            as a heatmap, highlighting the dimensional distributions and Tesla alignment.
            """)
            
            # Parameters
            base1 = st.number_input("Base 1", min_value=2, max_value=36, value=11,
                                 key="heatmap_base1")
            base2 = st.number_input("Base 2", min_value=2, max_value=36, value=12,
                                 key="heatmap_base2")
            
            start_value = st.number_input("Start Value", min_value=1, max_value=50, value=1,
                                        key="heatmap_start")
            end_value = st.number_input("End Value", min_value=start_value, max_value=50, value=10,
                                      key="heatmap_end")
            
            dimensions = st.slider("Dimensions", min_value=3, max_value=8, value=5,
                                 key="heatmap_dimensions")
            
            if st.button("Generate Fractal Heatmaps"):
                # Create mechanism
                mechanism = ConvergenceDensityThreshold(
                    base1=base1,
                    base2=base2,
                    max_dimensions=dimensions,
                    use_tesla_weighting=True,
                    use_dimensional_priority=True
                )
                
                # Generate fractal representations
                fractals1 = []
                fractals2 = []
                
                for i in range(start_value, end_value+1):
                    fractals1.append(mechanism.create_fractal_representation(str(i), base1))
                    fractals2.append(mechanism.create_fractal_representation(str(i), base2))
                
                # Convert to arrays
                fractals1 = np.array(fractals1)
                fractals2 = np.array(fractals2)
                
                # Create heatmaps
                fig = make_subplots(rows=1, cols=2,
                                  subplot_titles=(
                                      f"Base-{base1} Fractal Representations",
                                      f"Base-{base2} Fractal Representations"
                                  ))
                
                # Base1 heatmap
                fig.add_trace(
                    go.Heatmap(
                        z=fractals1,
                        x=[f"Dim {d+1}" for d in range(dimensions)],
                        y=[f"{i}" for i in range(start_value, end_value+1)],
                        colorscale="Viridis",
                        colorbar=dict(title="Value"),
                        hoverinfo="text",
                        text=[[f"Value: {val:.2f}<br>DR9: {digital_root_9(int(val))}" 
                               for val in row] 
                              for row in fractals1]
                    ),
                    row=1, col=1
                )
                
                # Base2 heatmap
                fig.add_trace(
                    go.Heatmap(
                        z=fractals2,
                        x=[f"Dim {d+1}" for d in range(dimensions)],
                        y=[f"{i}" for i in range(start_value, end_value+1)],
                        colorscale="Viridis",
                        colorbar=dict(title="Value"),
                        hoverinfo="text",
                        text=[[f"Value: {val:.2f}<br>DR9: {digital_root_9(int(val))}" 
                               for val in row] 
                              for row in fractals2]
                    ),
                    row=1, col=2
                )
                
                fig.update_layout(
                    title=f"Fractal Representations: Base-{base1} vs Base-{base2}",
                    height=600
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Dimensional difference analysis
                st.subheader("Dimensional Difference Analysis")
                
                # Calculate differences
                differences = np.abs(fractals1 - fractals2)
                
                # Create difference heatmap
                fig = go.Figure(data=go.Heatmap(
                    z=differences,
                    x=[f"Dim {d+1}" for d in range(dimensions)],
                    y=[f"{i}" for i in range(start_value, end_value+1)],
                    colorscale="Viridis",
                    colorbar=dict(title="Difference")
                ))
                
                fig.update_layout(
                    title=f"Dimensional Differences: Base-{base1} vs Base-{base2}",
                    xaxis_title="Dimension",
                    yaxis_title="Value"
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Tesla node analysis
                st.subheader("Tesla Node Distribution")
                
                # Count Tesla nodes in each representation
                tesla_counts1 = []
                tesla_counts2 = []
                
                for i in range(fractals1.shape[0]):
                    tesla_count1 = sum(1 for v in fractals1[i] if digital_root_9(int(v)) in TESLA_NODES)
                    tesla_count2 = sum(1 for v in fractals2[i] if digital_root_9(int(v)) in TESLA_NODES)
                    
                    tesla_counts1.append(tesla_count1)
                    tesla_counts2.append(tesla_count2)
                
                # Create bar chart
                fig = go.Figure()
                
                fig.add_trace(go.Bar(
                    x=[f"{i}" for i in range(start_value, end_value+1)],
                    y=tesla_counts1,
                    name=f"Base-{base1} Tesla Count"
                ))
                
                fig.add_trace(go.Bar(
                    x=[f"{i}" for i in range(start_value, end_value+1)],
                    y=tesla_counts2,
                    name=f"Base-{base2} Tesla Count"
                ))
                
                fig.update_layout(
                    title="Tesla Node Count by Value",
                    xaxis_title="Value",
                    yaxis_title="Tesla Node Count",
                    barmode="group"
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Analysis
                avg_diff = np.mean(differences)
                max_diff = np.max(differences)
                avg_tesla1 = np.mean(tesla_counts1)
                avg_tesla2 = np.mean(tesla_counts2)
                
                st.markdown(f"""
                **Analysis**:
                
                - Average dimensional difference: {avg_diff:.2f}
                - Maximum dimensional difference: {max_diff:.2f}
                - Average Tesla nodes in Base-{base1}: {avg_tesla1:.2f}
                - Average Tesla nodes in Base-{base2}: {avg_tesla2:.2f}
                
                The fractal representation heatmaps show how numbers are distributed across
                dimensions in each base system, and how these distributions differ between bases.
                
                The Tesla node analysis reveals the presence of mathematically optimal points
                (digital roots 3, 6, 9) that create natural alignment opportunities.
                """)
            
        elif viz_type == "Tesla Flow Pathway Visualization":
            st.subheader("Tesla Flow Pathway Visualization")
            
            st.markdown("""
            This visualization shows the flow of energy through Tesla nodes (3, 6, 9)
            across different number base systems, illustrating how these nodes create
            natural pathways for alignment.
            """)
            
            # Parameters
            base1 = st.number_input("Base 1", min_value=2, max_value=36, value=11,
                                 key="flow_base1")
            base2 = st.number_input("Base 2", min_value=2, max_value=36, value=12,
                                 key="flow_base2")
            
            max_value = st.slider("Maximum Value", min_value=10, max_value=50, value=27,
                                key="flow_max")
            
            if st.button("Generate Tesla Flow Visualization"):
                # Identify Tesla nodes in each base
                tesla_nodes1 = []
                tesla_nodes2 = []
                
                for i in range(1, max_value+1):
                    if digital_root_9(i) in TESLA_NODES:
                        tesla_nodes1.append(i)
                    
                    # Convert to decimal for base2
                    try:
                        decimal = int(str(i), 10)  # Convert from base 10
                        if digital_root_9(decimal) in TESLA_NODES:
                            tesla_nodes2.append(i)
                    except ValueError:
                        pass
                
                # Create node graph
                nodes = []
                edges = []
                
                # Add nodes
                for i in range(1, max_value+1):
                    in_base1 = i in tesla_nodes1
                    in_base2 = i in tesla_nodes2
                    
                    dr = digital_root_9(i)
                    
                    # Determine node properties
                    if in_base1 and in_base2:
                        color = "green"  # Both bases
                        size = 20
                        group = "Both"
                    elif in_base1:
                        color = "blue"   # Base1 only
                        size = 15
                        group = f"Base-{base1}"
                    elif in_base2:
                        color = "orange" # Base2 only
                        size = 15
                        group = f"Base-{base2}"
                    else:
                        color = "gray"   # Neither
                        size = 10
                        group = "Neither"
                    
                    # Add node
                    nodes.append({
                        "id": i,
                        "label": str(i),
                        "color": color,
                        "size": size,
                        "group": group,
                        "title": f"Value: {i}<br>DR9: {dr}<br>In Base-{base1}: {in_base1}<br>In Base-{base2}: {in_base2}"
                    })
                
                # Add edges (Tesla pathways)
                for i in range(1, max_value+1):
                    for j in range(i+1, max_value+1):
                        # Only connect Tesla nodes
                        if digital_root_9(i) in TESLA_NODES and digital_root_9(j) in TESLA_NODES:
                            # Edge weight based on digital root relationship
                            weight = 1.0
                            
                            # Enhance weight for special relationships
                            dr_i = digital_root_9(i)
                            dr_j = digital_root_9(j)
                            
                            if dr_i == dr_j:
                                weight = 3.0  # Same digital root
                            elif dr_i + dr_j == 9:
                                weight = 2.0  # Complementary (3-6, 6-3, etc)
                            
                            # Add edge with golden ratio-based weight
                            edges.append({
                                "from": i,
                                "to": j,
                                "width": weight,
                                "color": "rgba(200, 200, 0, 0.5)" if weight > 1.0 else "rgba(200, 200, 200, 0.3)"
                            })
                
                # Create network graph
                # This is a placeholder since we can't create interactive network graphs directly
                # Instead, we'll create a scatter plot representation
                
                # Calculate node positions (circle layout)
                theta = np.linspace(0, 2*np.pi, max_value+1)[1:]
                radius = max_value / 3
                
                x_pos = [radius * np.cos(t) for t in theta]
                y_pos = [radius * np.sin(t) for t in theta]
                
                # Create figure
                fig = go.Figure()
                
                # Add edges
                for edge in edges:
                    i = edge["from"] - 1  # Adjust for 0-based indexing
                    j = edge["to"] - 1    # Adjust for 0-based indexing
                    
                    fig.add_trace(go.Scatter(
                        x=[x_pos[i], x_pos[j]],
                        y=[y_pos[i], y_pos[j]],
                        mode="lines",
                        line=dict(width=edge["width"], color=edge["color"]),
                        hoverinfo="none",
                        showlegend=False
                    ))
                
                # Group nodes by category
                node_groups = {}
                for node in nodes:
                    group = node["group"]
                    if group not in node_groups:
                        node_groups[group] = {
                            "ids": [],
                            "x": [],
                            "y": [],
                            "colors": [],
                            "sizes": [],
                            "labels": [],
                            "titles": []
                        }
                    
                    i = node["id"] - 1  # Adjust for 0-based indexing
                    
                    node_groups[group]["ids"].append(node["id"])
                    node_groups[group]["x"].append(x_pos[i])
                    node_groups[group]["y"].append(y_pos[i])
                    node_groups[group]["colors"].append(node["color"])
                    node_groups[group]["sizes"].append(node["size"])
                    node_groups[group]["labels"].append(node["label"])
                    node_groups[group]["titles"].append(node["title"])
                
                # Add nodes by group
                for group, data in node_groups.items():
                    fig.add_trace(go.Scatter(
                        x=data["x"],
                        y=data["y"],
                        mode="markers+text",
                        marker=dict(
                            color=data["colors"],
                            size=data["sizes"],
                            line=dict(width=1, color="black")
                        ),
                        text=data["labels"],
                        textposition="middle center",
                        hovertext=data["titles"],
                        hoverinfo="text",
                        name=group
                    ))
                
                # Update layout
                fig.update_layout(
                    title=f"Tesla Flow Pathways: Base-{base1} and Base-{base2}",
                    showlegend=True,
                    hovermode="closest",
                    xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                    yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                    height=600
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Calculate statistics
                both_count = len([n for n in nodes if n["group"] == "Both"])
                base1_count = len([n for n in nodes if n["group"] == f"Base-{base1}"])
                base2_count = len([n for n in nodes if n["group"] == f"Base-{base2}"])
                
                st.markdown(f"""
                **Tesla Flow Analysis**:
                
                - Numbers that are Tesla nodes in both bases: {both_count}
                - Numbers that are Tesla nodes in Base-{base1} only: {base1_count}
                - Numbers that are Tesla nodes in Base-{base2} only: {base2_count}
                - Total Tesla pathways: {len(edges)}
                
                The visualization shows how Tesla nodes (numbers with digital roots 3, 6, 9)
                create natural flow pathways between the number systems. 
                
                - Green nodes are Tesla-aligned in both bases
                - Blue nodes are Tesla-aligned in Base-{base1} only
                - Orange nodes are Tesla-aligned in Base-{base2} only
                - Gray nodes are not Tesla-aligned in either base
                
                The brightest connections (yellow) represent the strongest resonance pathways
                where digital roots match or complement each other (sum to 9).
                """)

def get_all_nodes(root_node):
    """Helper function to get all nodes in a tree."""
    if root_node is None:
        return []
        
    nodes = [root_node]
    for child in root_node.children:
        nodes.extend(get_all_nodes(child))
        
    return nodes

if __name__ == "__main__":
    render_base_alignment_tab()
"""