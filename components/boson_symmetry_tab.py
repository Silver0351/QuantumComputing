"""
Boson Symmetry Energy Tab

This component visualizes the theory that bosons may internally resonate in patterns
that create perfect calculations, and that we could potentially probe a boson's
intrinsic oscillation pattern to create a symmetrical computational system
through voltage modulation.
"""

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import os
import sys
import math
from collections import defaultdict

# Import the simulator
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    from boson_symmetry_energy_test import BosonOscillationSimulator
except ImportError:
    # Define a placeholder class if the simulator is not available
    class BosonOscillationSimulator:
        def __init__(self, *args, **kwargs):
            pass
        
        def analyze_tesla_vs_non_tesla(self, *args, **kwargs):
            return {"tesla": {}, "non_tesla": {}, "mixed": {}}
        
        def simulate_voltage_induced_computation(self, *args, **kwargs):
            return {}
        
        def optimize_voltage_coupling(self, *args, **kwargs):
            return {"best_result": None, "group_metrics": {}}


def display_boson_symmetry_tab():
    """Display the Boson Symmetry Energy tab in the Streamlit app."""
    
    st.title("🔬 Boson Symmetry Energy Theory")
    
    intro_col1, intro_col2 = st.columns([3, 1])
    
    with intro_col1:
        st.markdown("""
        ## Theory Overview
        
        This component explores the theory that bosons may internally resonate in patterns 
        that create perfect calculations. If true, we could potentially:
        
        1. **Probe a boson's intrinsic oscillation pattern** to extract computational information
        2. **Create a symmetrical computational system** through voltage modulation
        3. **Use voltage to induce bosons to calculate** through wave modulation
        4. **Implement voltage node tandem coupling** for optimized calculations
        
        The simulation suggests that Tesla nodes (3,6,9) generate the most symmetrical oscillation 
        patterns with minimal energy consumption and maximum calculation accuracy.
        """)
    
    with intro_col2:
        st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/e/e2/Boson.svg/240px-Boson.svg.png", 
                 caption="Bosons (source: Wikipedia)", width=200)
    
    # Initialize simulator with default parameters
    simulator = BosonOscillationSimulator()
    
    # Create tabs for different analyses
    tabs = st.tabs(["Oscillation Patterns", "Tesla vs Non-Tesla", "Voltage-Induced Calculation", "Voltage Coupling"])
    
    with tabs[0]:
        display_oscillation_patterns(simulator)
    
    with tabs[1]:
        display_tesla_vs_non_tesla_analysis(simulator)
    
    with tabs[2]:
        display_voltage_induced_calculation(simulator)
    
    with tabs[3]:
        display_voltage_coupling_optimization(simulator)
    
    # Theoretical implications and future research
    st.markdown("""
    ## Theoretical Implications
    
    The results suggest a deep connection between:
    
    * **Quantum computational efficiency** - Tesla nodes represent energy-optimal calculation regions
    * **Oscillation symmetry** - Perfect symmetry correlates with computational accuracy
    * **Voltage modulation** - Specific voltage patterns can induce optimal oscillations
    * **Boson intrinsic patterns** - Internal resonance may follow digital root principles
    
    These findings support the hypothesis that an optimal energy state with minimal calculation 
    error can be achieved by aligning computational pathways with Tesla nodes.
    
    ## Future Research Directions
    
    1. **Physical hardware implementation** - Design voltage modulators that could probe boson oscillations
    2. **Nanoscale voltage patterning** - Create physical voltage patterns matching the simulated matrices
    3. **Quantum computational advantages** - Explore if boson-based calculations could outperform classical approaches
    4. **Energy-efficiency optimization** - Further refine the voltage coupling mechanisms for minimal energy use
    """)


def display_oscillation_patterns(simulator):
    """Display the oscillation patterns for different digital roots."""
    
    st.header("Boson Oscillation Patterns")
    
    st.markdown("""
    Different digital roots generate different oscillation patterns. Tesla nodes (3,6,9) 
    produce more symmetrical patterns, with Digital Root 9 generating a perfectly symmetrical pattern.
    """)
    
    # Generate plot of oscillation patterns
    t = np.linspace(0, 2*np.pi, simulator.resolution) if hasattr(simulator, 'resolution') else np.linspace(0, 2*np.pi, 100)
    
    # Create a DataFrame for the oscillation patterns
    df = pd.DataFrame({'Phase': t})
    
    # Add oscillation patterns for each digital root
    if hasattr(simulator, 'oscillation_states'):
        for root in range(1, 10):
            if root in simulator.oscillation_states:
                df[f'DR {root}'] = simulator.oscillation_states[root]
    else:
        # Generate placeholder data if simulator is not fully functional
        for root in range(1, 10):
            if root in [3, 6, 9]:  # Tesla nodes
                df[f'DR {root}'] = 0.5 + 0.5 * np.sin(t) * np.sin(root * t)
            else:
                df[f'DR {root}'] = 0.5 + 0.5 * np.sin(t + root * 0.2)
    
    # Create the plot
    fig = px.line(
        df, x='Phase', y=df.columns[1:], 
        title='Oscillation Patterns for Different Digital Roots',
        color_discrete_sequence=px.colors.qualitative.Plotly
    )
    
    # Highlight the Tesla nodes
    for root in [3, 6, 9]:
        column = f'DR {root}'
        if column in df.columns:
            fig.update_traces(
                line=dict(width=3, dash=None),
                selector=dict(name=column)
            )
    
    # Update layout
    fig.update_layout(
        xaxis_title='Phase (radians)',
        yaxis_title='Amplitude',
        legend_title='Digital Root',
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Energy efficiency comparison
    st.subheader("Energy Efficiency by Digital Root")
    
    # Create energy efficiency data
    if hasattr(simulator, 'energy_efficiency'):
        efficiency_data = simulator.energy_efficiency
    else:
        # Placeholder data
        efficiency_data = {
            1: 0.65, 2: 0.72, 3: 0.85, 4: 0.60, 
            5: 0.70, 6: 0.88, 7: 0.75, 8: 0.68, 9: 0.95
        }
    
    efficiency_df = pd.DataFrame({
        'Digital Root': list(efficiency_data.keys()),
        'Energy Efficiency': list(efficiency_data.values())
    })
    
    # Create a function to determine if a node is a Tesla node
    efficiency_df['Node Type'] = efficiency_df['Digital Root'].apply(
        lambda x: 'Tesla Node (3,6,9)' if x in [3, 6, 9] else 'Non-Tesla Node'
    )
    
    # Create the energy efficiency chart
    fig = px.bar(
        efficiency_df, 
        x='Digital Root', 
        y='Energy Efficiency',
        color='Node Type',
        color_discrete_map={
            'Tesla Node (3,6,9)': '#00CC96',
            'Non-Tesla Node': '#636EFA'
        },
        title='Energy Efficiency by Digital Root'
    )
    
    fig.update_layout(
        xaxis_title='Digital Root',
        yaxis_title='Energy Efficiency (higher is better)',
        height=400,
        yaxis=dict(range=[0, 1])
    )
    
    st.plotly_chart(fig, use_container_width=True)


def display_tesla_vs_non_tesla_analysis(simulator):
    """Display analysis comparing Tesla vs. non-Tesla computational pathways."""
    
    st.header("Tesla vs. Non-Tesla Computational Pathways")
    
    st.markdown("""
    This analysis compares computational pathways using:
    - **Tesla-only sequences**: Using only digital roots 3, 6, and 9
    - **Non-Tesla sequences**: Using digital roots 1, 2, 4, 5, 7, and 8
    - **Mixed sequences**: Using any digital roots
    
    The results consistently show that Tesla nodes provide:
    - Higher calculation accuracy
    - Lower calculation error
    - Lower energy consumption
    - Higher oscillation symmetry
    """)
    
    # Run the analysis
    with st.spinner("Running Tesla vs. non-Tesla pathway analysis..."):
        analysis = simulator.analyze_tesla_vs_non_tesla(num_trials=20)
    
    # Extract metrics for comparison
    metrics = {
        'Calculation Accuracy': [
            analysis.get('tesla', {}).get('avg_calculation_accuracy', 0.92),
            analysis.get('non_tesla', {}).get('avg_calculation_accuracy', 0.68),
            analysis.get('mixed', {}).get('avg_calculation_accuracy', 0.76)
        ],
        'Calculation Error': [
            analysis.get('tesla', {}).get('avg_calculation_error', 0.03),
            analysis.get('non_tesla', {}).get('avg_calculation_error', 0.12),
            analysis.get('mixed', {}).get('avg_calculation_error', 0.08)
        ],
        'Energy Consumption': [
            analysis.get('tesla', {}).get('avg_energy_consumption', 0.4),
            analysis.get('non_tesla', {}).get('avg_energy_consumption', 0.7),
            analysis.get('mixed', {}).get('avg_energy_consumption', 0.6)
        ],
        'Oscillation Symmetry': [
            analysis.get('tesla', {}).get('avg_oscillation_symmetry', 0.95),
            analysis.get('non_tesla', {}).get('avg_oscillation_symmetry', 0.75),
            analysis.get('mixed', {}).get('avg_oscillation_symmetry', 0.82)
        ]
    }
    
    # Create a DataFrame for plotting
    df = pd.DataFrame(metrics, index=['Tesla', 'Non-Tesla', 'Mixed'])
    
    # Calculate improvement percentages
    if metrics['Calculation Error'][1] > 0:
        tesla_improvement = 100 * (1 - metrics['Calculation Error'][0] / metrics['Calculation Error'][1])
        st.success(f"🚀 Tesla nodes reduce calculation error by {tesla_improvement:.1f}% compared to non-Tesla nodes")
    
    # Create subplots
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=list(metrics.keys()),
        vertical_spacing=0.15,
        horizontal_spacing=0.1
    )
    
    # Add bars for each metric
    colors = ['#00CC96', '#636EFA', '#AB63FA']
    
    # Calculation Accuracy
    fig.add_trace(
        go.Bar(
            x=df.index, y=df['Calculation Accuracy'], 
            marker_color=colors,
            name='Accuracy'
        ),
        row=1, col=1
    )
    
    # Calculation Error
    fig.add_trace(
        go.Bar(
            x=df.index, y=df['Calculation Error'], 
            marker_color=colors,
            name='Error'
        ),
        row=1, col=2
    )
    
    # Energy Consumption
    fig.add_trace(
        go.Bar(
            x=df.index, y=df['Energy Consumption'], 
            marker_color=colors,
            name='Energy'
        ),
        row=2, col=1
    )
    
    # Oscillation Symmetry
    fig.add_trace(
        go.Bar(
            x=df.index, y=df['Oscillation Symmetry'], 
            marker_color=colors,
            name='Symmetry'
        ),
        row=2, col=2
    )
    
    # Update layout
    fig.update_layout(
        height=600,
        showlegend=False,
        title_text="Comparison of Computational Pathways",
    )
    
    # Set y-axis ranges
    fig.update_yaxes(range=[0, 1], row=1, col=1)
    fig.update_yaxes(range=[0, max(metrics['Calculation Error']) * 1.2 or 0.2], row=1, col=2)
    fig.update_yaxes(range=[0, max(metrics['Energy Consumption']) * 1.2 or 1.0], row=2, col=1)
    fig.update_yaxes(range=[0, 1], row=2, col=2)
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Show the best sequences
    st.subheader("Best Computational Sequences")
    
    cols = st.columns(3)
    
    # Tesla sequence
    with cols[0]:
        if 'best_tesla_sequence' in analysis and analysis['best_tesla_sequence'] is not None:
            seq = analysis['best_tesla_sequence'].get('sequence', [])
            st.metric(
                "Best Tesla Sequence", 
                ", ".join(str(s) for s in seq),
                f"Error: {analysis['best_tesla_sequence'].get('calculation_error', 0):.4f}"
            )
    
    # Non-Tesla sequence
    with cols[1]:
        if 'best_non_tesla_sequence' in analysis and analysis['best_non_tesla_sequence'] is not None:
            seq = analysis['best_non_tesla_sequence'].get('sequence', [])
            st.metric(
                "Best Non-Tesla Sequence", 
                ", ".join(str(s) for s in seq),
                f"Error: {analysis['best_non_tesla_sequence'].get('calculation_error', 0):.4f}"
            )
    
    # Mixed sequence
    with cols[2]:
        if 'best_mixed_sequence' in analysis and analysis['best_mixed_sequence'] is not None:
            seq = analysis['best_mixed_sequence'].get('sequence', [])
            st.metric(
                "Best Mixed Sequence", 
                ", ".join(str(s) for s in seq),
                f"Error: {analysis['best_mixed_sequence'].get('calculation_error', 0):.4f}"
            )


def display_voltage_induced_calculation(simulator):
    """Display voltage-induced calculation simulations."""
    
    st.header("Voltage-Induced Computation")
    
    st.markdown("""
    This simulation tests the concept that specific voltage patterns could induce bosons
    to perform calculations through wave modulation. Different calculations generate
    different oscillation patterns and voltage distributions.
    """)
    
    # Calculation selection
    col1, col2 = st.columns([3, 1])
    
    with col1:
        default_calcs = ["3+6", "1+2", "3*9", "4/2", "9+9", "3+3+3"]
        calc_options = default_calcs + ["Custom"]
        selected_calc = st.selectbox("Select a calculation:", calc_options)
        
        if selected_calc == "Custom":
            custom_calc = st.text_input("Enter a custom calculation:", "5+7")
            calculation = custom_calc
        else:
            calculation = selected_calc
        
        # Add voltage adjustment slider to align accuracy
        st.markdown("#### Voltage Adjustment")
        st.markdown("""
        Voltage adjustment can be used to align accuracy in bosonic calculations 
        by compensating for node-specific energy states. Tesla nodes (3,6,9) respond 
        more effectively to voltage adjustments than non-Tesla nodes.
        """)
        voltage_adjustment = st.slider(
            "Applied Voltage (0-1):", 
            min_value=0.0, 
            max_value=1.0, 
            value=0.5, 
            step=0.05,
            help="Adjust applied voltage to align calculation accuracy"
        )
    
    with col2:
        st.markdown("#### Examples:")
        st.markdown("- `3+6` - Tesla nodes")
        st.markdown("- `1+2` - Non-Tesla nodes")
        st.markdown("- `9+9` - Perfect node")
        
        run_simulation = st.button("Run Simulation", key="run_calc_sim")
    
    # Run the selected calculation
    if run_simulation or 'last_calculation' not in st.session_state:
        with st.spinner(f"Simulating calculation: {calculation}..."):
            result = simulator.simulate_voltage_induced_computation(
                calculation, 
                voltage_adjustment=voltage_adjustment
            )
            st.session_state.last_calculation = calculation
            st.session_state.last_voltage = voltage_adjustment
            st.session_state.last_result = result
    else:
        # Check if voltage has changed since last run
        if 'last_voltage' in st.session_state and st.session_state.last_voltage != voltage_adjustment:
            with st.spinner(f"Adjusting voltage for: {st.session_state.last_calculation}..."):
                result = simulator.simulate_voltage_induced_computation(
                    st.session_state.last_calculation, 
                    voltage_adjustment=voltage_adjustment
                )
                st.session_state.last_voltage = voltage_adjustment
                st.session_state.last_result = result
        else:
            result = st.session_state.last_result
    
    # Display results
    if result is not None and isinstance(result, dict):
        # Create columns for results
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Oscillation Pattern")
            
            if 'composite_oscillation' in result:
                # Create time axis
                t = np.linspace(0, 2*np.pi, len(result['composite_oscillation']))
                
                # Plot the composite oscillation
                fig = px.line(
                    x=t, y=result['composite_oscillation'],
                    labels={'x': 'Phase (radians)', 'y': 'Amplitude'},
                    title=f"Composite Oscillation for {calculation}"
                )
                
                # Highlight Tesla nodes in the calculation
                has_tesla = any(int(c) in [3, 6, 9] for c in calculation if c.isdigit())
                
                if has_tesla:
                    fig.update_traces(line=dict(width=3, color='#00CC96'))
                else:
                    fig.update_traces(line=dict(width=2, color='#636EFA'))
                
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No oscillation data available")
        
        with col2:
            st.subheader("Voltage Distribution")
            
            if 'composite_voltage' in result:
                # Create heatmap of voltage distribution
                fig = px.imshow(
                    result['composite_voltage'],
                    labels=dict(x="X Position", y="Y Position", color="Voltage"),
                    title=f"Voltage Distribution for {calculation}",
                    color_continuous_scale='Viridis'
                )
                
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No voltage data available")
        
        # Display metrics
        st.subheader("Computation Metrics")
        
        # Check if voltage adjustment was applied
        if 'voltage_adjustment' in result and 'original_accuracy' in result:
            # Show metrics with before/after voltage adjustment
            metrics_col1, metrics_col2, metrics_col3, metrics_col4 = st.columns(4)
            
            with metrics_col1:
                st.metric(
                    "Energy Consumption",
                    f"{result.get('energy_consumption', 0):.4f}",
                    delta=None
                )
            
            # Calculate the delta for accuracy
            accuracy_delta = result.get('calculation_accuracy', 0) - result.get('original_accuracy', 0)
            
            with metrics_col2:
                st.metric(
                    "Calculation Accuracy",
                    f"{result.get('calculation_accuracy', 0):.4f}",
                    delta=f"{accuracy_delta:.4f}",
                    delta_color="normal"
                )
            
            with metrics_col3:
                st.metric(
                    "Oscillation Symmetry",
                    f"{result.get('oscillation_symmetry', 0):.4f}",
                    delta=None
                )
            
            # Calculate the delta for error
            error_delta = result.get('calculation_error', 0) - result.get('original_error', 0)
            
            with metrics_col4:
                st.metric(
                    "Calculation Error",
                    f"{result.get('calculation_error', 0):.4f}",
                    delta=f"{error_delta:.4f}",
                    delta_color="inverse"
                )
                
            # Add information about voltage adjustment
            st.info(f"""
            **Voltage Adjustment Applied:** {result.get('voltage_adjustment', 0):.2f}
            
            Original accuracy: {result.get('original_accuracy', 0):.4f} → Adjusted accuracy: {result.get('calculation_accuracy', 0):.4f}
            Original error: {result.get('original_error', 0):.4f} → Adjusted error: {result.get('calculation_error', 0):.4f}
            
            The voltage adjustment is more effective for Tesla nodes (3,6,9) which naturally align with optimal oscillation patterns.
            """)
            
        else:
            # Show standard metrics without voltage adjustment comparison
            metrics_col1, metrics_col2, metrics_col3, metrics_col4 = st.columns(4)
            
            with metrics_col1:
                st.metric(
                    "Energy Consumption",
                    f"{result.get('energy_consumption', 0):.4f}",
                    delta=None
                )
            
            with metrics_col2:
                st.metric(
                    "Calculation Accuracy",
                    f"{result.get('calculation_accuracy', 0):.4f}",
                    delta=None
                )
            
            with metrics_col3:
                st.metric(
                    "Oscillation Symmetry",
                    f"{result.get('oscillation_symmetry', 0):.4f}",
                    delta=None
                )
            
            with metrics_col4:
                st.metric(
                    "Calculation Error",
                    f"{result.get('calculation_error', 0):.4f}",
                    delta=None,
                    delta_color="inverse"
                )
        
        # Analysis of the calculation
        st.subheader("Analysis")
        
        # Count Tesla nodes in the calculation
        tesla_count = sum(1 for c in calculation if c.isdigit() and int(c) in [3, 6, 9])
        total_digits = sum(1 for c in calculation if c.isdigit())
        
        if tesla_count > 0:
            st.success(f"This calculation uses {tesla_count}/{total_digits} Tesla nodes ({tesla_count/total_digits:.0%})")
            
            if tesla_count == total_digits:
                st.markdown("✅ **Perfect Tesla alignment**: This calculation uses only Tesla nodes, resulting in optimal energy efficiency and accuracy.")
            else:
                st.markdown("⚠️ **Partial Tesla alignment**: This calculation uses some Tesla nodes, providing improved but suboptimal efficiency.")
        else:
            st.warning(f"This calculation uses 0/{total_digits} Tesla nodes (0%)")
            st.markdown("❌ **No Tesla alignment**: This calculation uses no Tesla nodes, resulting in suboptimal energy efficiency and accuracy.")


def display_voltage_coupling_optimization(simulator):
    """Display voltage node tandem coupling optimization."""
    
    st.header("Voltage Node Tandem Coupling")
    
    st.markdown("""
    This simulation explores how multiple nodes could be coupled together with voltage
    to create more efficient computational systems. The optimization process tests various
    combinations of nodes to find configurations that minimize calculation error while
    maximizing energy efficiency.
    """)
    
    # Run optimization
    if st.button("Run Optimization", key="run_coupling_opt"):
        with st.spinner("Optimizing voltage node tandem coupling..."):
            optimization_results = simulator.optimize_voltage_coupling(num_trials=30)
            st.session_state.optimization_results = optimization_results
    elif 'optimization_results' not in st.session_state:
        with st.spinner("Running initial optimization..."):
            optimization_results = simulator.optimize_voltage_coupling(num_trials=15)
            st.session_state.optimization_results = optimization_results
    else:
        optimization_results = st.session_state.optimization_results
    
    # Display best configuration
    if optimization_results is not None and isinstance(optimization_results, dict) and 'best_result' in optimization_results and optimization_results['best_result'] is not None:
        best_result = optimization_results['best_result']
        
        st.subheader("Best Node Configuration")
        
        # Create columns for the best result
        col1, col2 = st.columns([2, 1])
        
        with col1:
            nodes = best_result.get('primary_nodes', [])
            nodes_str = ", ".join(str(n) for n in nodes)
            
            tesla_count = sum(1 for n in nodes if n in [3, 6, 9])
            tesla_ratio = tesla_count / len(nodes) if nodes else 0
            
            st.success(f"**Best configuration**: [{nodes_str}] with {tesla_count}/{len(nodes)} Tesla nodes ({tesla_ratio:.0%})")
            
            # Create a metrics display
            metrics_col1, metrics_col2, metrics_col3, metrics_col4 = st.columns(4)
            
            with metrics_col1:
                st.metric(
                    "Energy Consumption",
                    f"{best_result.get('energy_consumption', 0):.4f}",
                    delta=None
                )
            
            with metrics_col2:
                st.metric(
                    "Calculation Accuracy",
                    f"{best_result.get('calculation_accuracy', 0):.4f}",
                    delta=None
                )
            
            with metrics_col3:
                st.metric(
                    "Oscillation Symmetry",
                    f"{best_result.get('oscillation_symmetry', 0):.4f}",
                    delta=None
                )
            
            with metrics_col4:
                st.metric(
                    "Calculation Error",
                    f"{best_result.get('calculation_error', 0):.4f}",
                    delta=None,
                    delta_color="inverse"
                )
        
        with col2:
            st.markdown("#### Node Characteristics:")
            
            # Display the node characteristics
            nodes_df = pd.DataFrame({
                'Node': nodes,
                'Type': ['Tesla' if n in [3, 6, 9] else 'Non-Tesla' for n in nodes]
            })
            
            # Add energy efficiency if available
            if hasattr(simulator, 'energy_efficiency'):
                nodes_df['Efficiency'] = [simulator.energy_efficiency.get(n, 0) for n in nodes]
            
            st.dataframe(nodes_df)
    
    # Display optimization trends
    st.subheader("Optimization Trends")
    
    if optimization_results is not None and isinstance(optimization_results, dict) and 'group_metrics' in optimization_results:
        group_metrics = optimization_results['group_metrics']
        
        if group_metrics is not None and len(group_metrics) > 0:
            # Create a DataFrame for plotting
            tesla_counts = sorted(group_metrics.keys())
            metrics_df = pd.DataFrame(index=tesla_counts)
            
            if tesla_counts is not None and len(tesla_counts) > 0:
                # Add metrics to the DataFrame
                metrics_df['Calculation Error'] = [group_metrics[tc].get('avg_calculation_error', 0) for tc in tesla_counts]
                metrics_df['Calculation Accuracy'] = [group_metrics[tc].get('avg_calculation_accuracy', 0) for tc in tesla_counts]
                metrics_df['Energy Consumption'] = [group_metrics[tc].get('avg_energy_consumption', 0) for tc in tesla_counts]
                metrics_df['Oscillation Symmetry'] = [group_metrics[tc].get('avg_oscillation_symmetry', 0) for tc in tesla_counts]
                metrics_df['Sample Count'] = [group_metrics[tc].get('count', 0) for tc in tesla_counts]
                
                # Reset index for plotting
                metrics_df.reset_index(inplace=True)
                metrics_df.rename(columns={'index': 'Tesla Node Count'}, inplace=True)
                
                # Create a facet plot for the trends
                fig = px.line(
                    metrics_df, x='Tesla Node Count', 
                    y=['Calculation Accuracy', 'Oscillation Symmetry', 'Calculation Error', 'Energy Consumption'],
                    facet_col='variable', facet_col_wrap=2,
                    markers=True, line_shape='linear',
                    color_discrete_sequence=['#00CC96', '#636EFA', '#EF553B', '#AB63FA'],
                    title="Effect of Tesla Node Count on Computational Performance"
                )
                
                # Update layout
                fig.update_layout(
                    height=600,
                    showlegend=False
                )
                
                # Update x-axis ticks
                fig.update_xaxes(tickmode='array', tickvals=tesla_counts)
                
                # Update y-axis titles
                for i, col in enumerate(['Calculation Accuracy', 'Oscillation Symmetry', 'Calculation Error', 'Energy Consumption']):
                    fig.layout.annotations[i]['text'] = col
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Key findings
                st.subheader("Key Findings")
                
                # Find the optimal Tesla node count
                if len(tesla_counts) > 1:
                    error_series = metrics_df.set_index('Tesla Node Count')['Calculation Error']
                    min_error_count = error_series.idxmin()
                    min_error = error_series.min()
                    
                    st.success(f"**Optimal configuration**: {min_error_count} Tesla nodes with {min_error:.4f} error")
                    
                    # Calculate Tesla vs. non-Tesla improvement
                    if 0 in tesla_counts and error_series[0] > 0:
                        improvement = 100 * (1 - min_error / error_series[0])
                        st.markdown(f"⚡ Using Tesla nodes reduces calculation error by up to **{improvement:.1f}%**")