"""
Sequence Integration Testing Component

This module provides a comprehensive interface for testing alternative integer sequences
(Krystal, Lucas, Padovan, etc.) with our existing quantum harmonic system.
The tests validate how well different sequences align with our tensor network topology,
vortex mathematics framework, and base-n system transitions.
"""

import sys
import os
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import math

# Add parent directory to path to allow importing test module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from test_sequence_integration import (
    SequenceGenerator, 
    HexagramTopologyAnalyzer,
    HarmonicResonanceAnalyzer, 
    PhaseRelationshipAnalyzer,
    BaseNSystemAnalyzer,
    SequenceIntegrationTester
)

def render_sequence_integration_testing():
    """Render the sequence integration testing component"""
    st.title("🔢 Sequence Integration Testing")
    
    st.markdown("""
    ## Alternative Integer Sequence Analysis Framework
    
    This module allows for comprehensive testing of alternative integer sequences against our 
    existing Fibonacci-based quantum harmonic system. Through rigorous mathematical analysis, 
    we can determine if sequences like Krystal, Lucas, and Padovan can enhance specific aspects 
    of our tensor network topology.
    """)
    
    st.info("""
    ### Purpose
    
    By exploring alternative integer sequences, we aim to discover mathematical patterns that
    might:
    - Increase information density in our tensor network
    - Enhance harmonic resonance and phase stability
    - Improve computational efficiency through number-base transitions
    - Create more resilient Byzantine fault tolerance
    """)
    
    # Create instances of our analysis classes
    sequence_generator = SequenceGenerator()
    sequence_tester = SequenceIntegrationTester()
    
    # Sidebar configuration
    st.sidebar.header("Test Configuration")
    sequence_options = list(sequence_generator.available_sequences.keys())
    sequence_options = [seq.capitalize() for seq in sequence_options]
    
    selected_sequence = st.sidebar.selectbox(
        "Select Sequence to Test:",
        sequence_options,
        index=0  # Default to Fibonacci
    )
    
    test_length = st.sidebar.slider(
        "Sequence Length for Testing:",
        min_value=10,
        max_value=50,
        value=20,
        step=1
    )
    
    use_digital_roots = st.sidebar.checkbox(
        "Use Digital Roots for Analysis",
        value=True
    )
    
    # Main content area with tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Sequence Overview", 
        "Hexagram Topology", 
        "Harmonic Resonance",
        "Base-N Systems",
        "Comprehensive Analysis"
    ])
    
    # Standardize sequence name for internal use
    sequence_name = selected_sequence.lower()
    
    with tab1:
        st.header(f"{selected_sequence} Sequence Analysis")
        
        # Generate and display the sequence
        sequence = sequence_generator.generate_sequence(sequence_name, test_length)
        digital_roots = sequence_generator.calculate_digital_roots(sequence)
        
        # Create a DataFrame for better display
        df = pd.DataFrame({
            "Index": list(range(len(sequence))),
            "Value": sequence,
            "Digital Root": digital_roots
        })
        
        st.subheader("Sequence Values")
        st.dataframe(df)
        
        # Plot the sequence progression
        st.subheader("Sequence Progression")
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(sequence, marker='o', linestyle='-', color='blue', label=f"{selected_sequence} Sequence")
        ax.plot(digital_roots, marker='x', linestyle='--', color='red', label="Digital Roots")
        ax.set_xlabel("Index")
        ax.set_ylabel("Value")
        ax.set_title(f"{selected_sequence} Sequence vs. Digital Roots")
        ax.legend()
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)
        
        # Sequence properties and analysis
        st.subheader("Sequence Properties")
        
        # Calculate sequence ratios for convergence analysis
        ratios = sequence_generator.calculate_ratios(sequence)
        
        # Calculate the average of the last few ratios to check convergence
        if len(ratios) > 5:
            convergence_ratio = sum(ratios[-5:]) / 5
        else:
            convergence_ratio = sum(ratios) / len(ratios) if ratios else 0
            
        # Display key properties in metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Limit Ratio", f"{convergence_ratio:.6f}")
        with col2:
            st.metric("Digital Root Pattern", "Yes" if len(set(digital_roots)) < len(digital_roots) else "No")
        with col3:
            percentage_369 = sum(1 for dr in digital_roots if dr in [3, 6, 9]) / len(digital_roots) * 100
            st.metric("3-6-9 Percentage", f"{percentage_369:.1f}%")
        
        # Plot the convergence of ratios
        st.subheader("Ratio Convergence")
        if ratios:
            fig, ax = plt.subplots(figsize=(10, 6))
            ax.plot(ratios, marker='o', linestyle='-', color='green')
            ax.axhline(y=convergence_ratio, color='red', linestyle='--', label=f"Convergence: {convergence_ratio:.6f}")
            ax.set_xlabel("Index")
            ax.set_ylabel("Ratio")
            ax.set_title(f"{selected_sequence} Sequence Ratio Convergence")
            ax.legend()
            ax.grid(True, alpha=0.3)
            st.pyplot(fig)
        
        # Digital roots pattern analysis
        st.subheader("Digital Roots Pattern Analysis")
        
        # Count occurrences of each digital root
        dr_counts = {}
        for dr in digital_roots:
            dr_counts[dr] = dr_counts.get(dr, 0) + 1
        
        # Plot digital root distribution
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Convert dictionary keys and values to lists for proper 1-D array input
        keys = list(dr_counts.keys())
        values = list(dr_counts.values())
        
        bars = ax.bar(keys, values, color='purple')
        
        # Highlight 3, 6, 9 with different colors
        for i, bar in enumerate(bars):
            if keys[i] in [3, 6, 9]:
                bar.set_color('gold')
        
        ax.set_xlabel("Digital Root")
        ax.set_ylabel("Frequency")
        ax.set_title(f"Digital Root Distribution in {selected_sequence} Sequence")
        ax.set_xticks(list(range(1, 10)))
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)
            
    with tab2:
        st.header("Hexagram Topology Integration")
        st.markdown("""
        This analysis examines how well the selected sequence integrates with our hexagram topology,
        which is fundamental to our 3-6-9 Tesla-inspired energy flow model.
        """)
        
        # Create a hexagram topology analyzer
        hexagram_analyzer = HexagramTopologyAnalyzer(sequence_generator)
        
        # Analyze the sequence alignment with the hexagram topology
        alignment_results = hexagram_analyzer.analyze_sequence_topology_alignment(
            sequence_name, 
            use_digital_roots=use_digital_roots
        )
        
        # Display alignment metrics
        st.subheader("Topology Alignment Metrics")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(
                "Overall Alignment", 
                f"{alignment_results['overall_alignment']:.1f}%",
                help="How well the sequence aligns with the ideal hexagram values"
            )
        with col2:
            st.metric(
                "Critical Alignment", 
                f"{alignment_results['critical_alignment']:.1f}%",
                help="Alignment at critical 3-6-9 positions"
            )
        with col3:
            status = "✅ Compatible" if alignment_results['critical_alignment'] > 75 else "⚠️ Questionable"
            st.metric(
                "Compatibility Status", 
                status,
                help="Overall assessment of mathematical compatibility"
            )
        
        # Display 3-6-9 pattern matching
        st.subheader("3-6-9 Pattern Matching")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("3 (Creation) Match", f"{alignment_results['pattern_matching'][3]:.1f}%")
        with col2:
            st.metric("6 (Harmony) Match", f"{alignment_results['pattern_matching'][6]:.1f}%")
        with col3:
            st.metric("9 (Completion) Match", f"{alignment_results['pattern_matching'][9]:.1f}%")
        
        # Visualize the hexagram with sequence values
        st.subheader("Hexagram Mapping Visualization")
        fig = hexagram_analyzer.visualize_sequence_topology(
            sequence_name, 
            use_digital_roots=use_digital_roots
        )
        st.pyplot(fig)
        
        # Detailed node alignment table
        st.subheader("Node-by-Node Alignment")
        alignment_df = pd.DataFrame({
            "Node": list(alignment_results['node_values'].keys()),
            "Ideal Value (3-6-9)": [hexagram_analyzer.node_values_369[node] for node in alignment_results['node_values'].keys()],
            "Sequence Value": [alignment_results['sequence_values'][node] for node in alignment_results['node_values'].keys()],
            "Digital Root" if use_digital_roots else "Value": [alignment_results['node_values'][node] for node in alignment_results['node_values'].keys()],
            "Alignment %": [alignment_results['alignment_scores'][node] for node in alignment_results['node_values'].keys()]
        })
        st.dataframe(alignment_df.sort_values("Node"))
            
    with tab3:
        st.header("Harmonic Resonance Analysis")
        st.markdown("""
        This analysis explores how the selected sequence translates into frequency patterns and
        harmonic structures, essential for our quantum harmonic oscillation system.
        """)
        
        # Create a harmonic resonance analyzer
        harmonic_analyzer = HarmonicResonanceAnalyzer(sequence_generator)
        
        # Generate the sequence and map to frequencies
        sequence = sequence_generator.generate_sequence(sequence_name, test_length)
        frequencies = harmonic_analyzer.create_frequency_map(sequence, 220.0)
        
        # Create a waveform from these frequencies
        sample_rate = 1000  # samples per second
        duration = 5.0  # seconds
        waveform = harmonic_analyzer.create_waveform(frequencies, duration, sample_rate)
        
        # Analyze the spectral content of the waveform
        spectrum_data = harmonic_analyzer.analyze_spectral_content(waveform, sample_rate)
        
        # Display frequency mapping
        st.subheader("Sequence to Frequency Mapping")
        freq_df = pd.DataFrame({
            "Index": list(range(len(sequence))),
            "Sequence Value": sequence,
            "Frequency (Hz)": [f"{freq:.2f}" for freq in frequencies]
        })
        st.dataframe(freq_df)
        
        # Plot the waveform
        st.subheader("Generated Waveform")
        t = np.linspace(0, duration, int(duration * sample_rate))
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(t[:1000], waveform[:1000], color='blue')  # Plot first 1000 samples
        ax.set_xlabel("Time (s)")
        ax.set_ylabel("Amplitude")
        ax.set_title(f"{selected_sequence} Sequence Waveform (First 1s)")
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)
        
        # Plot the frequency spectrum
        st.subheader("Frequency Spectrum")
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(spectrum_data['frequencies'][:len(spectrum_data['frequencies'])//2], 
                spectrum_data['magnitudes'][:len(spectrum_data['magnitudes'])//2],
                color='green')
        ax.set_xlabel("Frequency (Hz)")
        ax.set_ylabel("Magnitude")
        ax.set_title(f"{selected_sequence} Sequence Frequency Spectrum")
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)
        
        # Harmonic ratio analysis
        st.subheader("Harmonic Ratio Analysis")
        
        # Calculate ratios between consecutive frequencies
        harmonic_ratios = []
        for i in range(1, len(frequencies)):
            if frequencies[i-1] > 0:  # Avoid division by zero
                harmonic_ratios.append(frequencies[i] / frequencies[i-1])
            else:
                harmonic_ratios.append(float('inf'))
        
        # Plot the harmonic ratios
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(harmonic_ratios, marker='o', linestyle='-', color='purple')
        ax.set_xlabel("Index")
        ax.set_ylabel("Frequency Ratio")
        ax.set_title(f"Harmonic Ratios in {selected_sequence} Sequence")
        ax.grid(True, alpha=0.3)
        st.pyplot(fig)
        
        # Phase relationship simulation
        st.subheader("Phase Relationship Simulation")
        
        # Create phase analyzer
        phase_analyzer = PhaseRelationshipAnalyzer(sequence_generator)
        
        # Run the phase simulation
        phase_results = phase_analyzer.simulate_phase_locking(sequence_name, duration=10.0)
        
        # Calculate phase stability metrics
        stability_metrics = phase_analyzer.calculate_phase_stability(phase_results)
        
        # Display stability metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(
                "Phase Stability", 
                f"{stability_metrics['overall_stability']:.1f}%",
                help="Overall phase stability across oscillators"
            )
        with col2:
            st.metric(
                "Harmonic Alignment", 
                f"{stability_metrics['harmonic_alignment']:.1f}%",
                help="Alignment with ideal harmonic ratios"
            )
        with col3:
            status = "✅ Stable" if stability_metrics['overall_stability'] > 80 else "⚠️ Unstable"
            st.metric(
                "Stability Assessment", 
                status,
                help="Whether the sequence creates stable phase relationships"
            )
        
        # Plot the phase evolution
        st.subheader("Phase Evolution Over Time")
        phase_analyzer.plot_phase_locking(phase_results)
        st.pyplot(plt.gcf())
            
    with tab4:
        st.header("Base-N System Integration")
        st.markdown("""
        This analysis tests how the selected sequence behaves when represented in different
        number base systems, which is crucial for our multi-base mathematical framework.
        """)
        
        # Create a base-n system analyzer
        basen_analyzer = BaseNSystemAnalyzer(sequence_generator)
        
        # Analyze the sequence across different bases
        base_analysis = basen_analyzer.analyze_sequence_across_bases(sequence_name, test_length)
        
        # Display base conversion examples
        st.subheader("Base Conversion Examples")
        bases = [2, 3, 6, 8, 10, 12, 16]
        base_examples = {}
        
        # Take a sample value from the sequence
        sample_value = sequence[min(7, len(sequence)-1)]  # Use 8th value if available
        
        for base in bases:
            base_examples[f"Base-{base}"] = basen_analyzer.convert_to_base(sample_value, base)
        
        # Create a DataFrame for the examples
        example_df = pd.DataFrame({
            "Base System": list(base_examples.keys()),
            f"Value ({sample_value} in decimal)": list(base_examples.values())
        })
        st.dataframe(example_df)
        
        # Display alignment scores across bases
        st.subheader("Sequence Alignment Across Base Systems")
        
        # Plot alignment scores
        fig, _ = basen_analyzer.plot_base_alignment(sequence_name, test_length)
        st.pyplot(fig)
        
        # Create a table of alignment scores
        alignment_scores = {}
        # Check if base_results exists in the structure
        if 'base_results' in base_analysis and isinstance(base_analysis['base_results'], dict):
            for base_name, results in base_analysis['base_results'].items():
                if 'alignment_score' in results:
                    alignment_scores[base_name] = results['alignment_score']
        
        # Find the best and worst base systems, ensuring there are scores to compare
        if alignment_scores:
            best_base = max(alignment_scores.items(), key=lambda x: x[1])
            worst_base = min(alignment_scores.items(), key=lambda x: x[1])
            
            # Display metrics for best and worst bases
            col1, col2 = st.columns(2)
            with col1:
                st.metric(
                    "Best Base System",
                    f"{best_base[0]}",
                    f"{best_base[1]:.1f}% Alignment"
                )
            with col2:
                st.metric(
                    "Worst Base System",
                    f"{worst_base[0]}",
                    f"{worst_base[1]:.1f}% Alignment"
                )
        else:
            st.warning("No alignment scores available for comparison.")
        
        # Check if we have base results to display
        if 'base_results' in base_analysis and isinstance(base_analysis['base_results'], dict) and base_analysis['base_results']:
            # Display detailed results for each base system
            st.subheader("Detailed Base System Analysis")
            
            # Create tabs for each base system
            base_tabs = st.tabs([base_name for base_name in base_analysis['base_results'].keys()])
            
            for i, base_name in enumerate(base_analysis['base_results'].keys()):
                with base_tabs[i]:
                    results = base_analysis['base_results'][base_name]
                    
                    # Display alignment metrics if available
                    if 'alignment_score' in results:
                        st.metric(
                            f"{base_name} Alignment",
                            f"{results['alignment_score']:.1f}%"
                        )
                    
                    # Show pattern preservation metrics if available
                    col1, col2 = st.columns(2)
                    
                    # Check for each metric before displaying
                    with col1:
                        if 'dr_preservation' in results:
                            st.metric(
                                "Digital Root Preservation",
                                f"{results['dr_preservation']:.1f}%"
                            )
                        else:
                            st.metric(
                                "Digital Root Preservation",
                                "N/A"
                            )
                    
                    with col2:
                        if 'ratio_preservation' in results:
                            st.metric(
                                "Ratio Preservation",
                                f"{results['ratio_preservation']:.1f}%"
                            )
                        else:
                            st.metric(
                                "Ratio Preservation",
                                "N/A"
                            )
                    
                    # Display the sequence in this base if available
                    if 'base_values' in results:
                        base_values = results['base_values']
                        base_df = pd.DataFrame({
                            "Index": list(range(len(base_values))),
                            f"Value in {base_name}": base_values
                        })
                        st.dataframe(base_df)
                    else:
                        st.warning(f"No detailed representation available for {base_name}")
        else:
            st.warning("No detailed base system analysis available.")
                
    with tab5:
        st.header("Comprehensive Analysis Results")
        st.markdown("""
        This section provides a holistic assessment of the selected sequence's compatibility
        with our existing mathematical framework, highlighting strengths and weaknesses.
        """)
        
        # Run a comprehensive test for the selected sequence
        test_results = sequence_tester.run_comprehensive_test(sequence_name, test_length)
        
        # Generate a summary report
        report = sequence_tester.generate_test_report(test_results)
        
        # Display overall compatibility score
        st.subheader("Overall Compatibility Assessment")
        
        # Calculate and display overall compatibility score
        overall_score = report['overall_score']
        
        # Create a gauge chart for the overall score
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = overall_score,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Compatibility Score", 'font': {'size': 24}},
            gauge = {
                'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
                'bar': {'color': "darkblue"},
                'bgcolor': "white",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [0, 60], 'color': 'red'},
                    {'range': [60, 80], 'color': 'yellow'},
                    {'range': [80, 100], 'color': 'green'}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 90
                }
            }
        ))
        
        fig.update_layout(
            height=300,
            margin=dict(l=20, r=20, t=30, b=20),
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Display detailed scores by category
        st.subheader("Detailed Compatibility Metrics")
        
        # Create a radar chart for the detailed scores
        categories = list(report['category_scores'].keys())
        values = list(report['category_scores'].values())
        
        # Add the first value at the end to close the polygon
        categories.append(categories[0])
        values.append(values[0])
        
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            name=f'{selected_sequence} Sequence'
        ))
        
        # Add the Fibonacci sequence for comparison if not already selected
        if sequence_name.lower() != 'fibonacci':
            # Run the same test with Fibonacci for comparison
            fib_results = sequence_tester.run_comprehensive_test('fibonacci', test_length)
            fib_report = sequence_tester.generate_test_report(fib_results)
            
            # Get Fibonacci category scores
            fib_values = list(fib_report['category_scores'].values())
            fib_values.append(fib_values[0])  # Close the polygon
            
            fig.add_trace(go.Scatterpolar(
                r=fib_values,
                theta=categories,
                fill='toself',
                name='Fibonacci Sequence'
            ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )
            ),
            showlegend=True
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Display key strengths and weaknesses
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Key Strengths")
            strengths = report['strengths']
            for strength in strengths:
                st.markdown(f"- {strength}")
        
        with col2:
            st.subheader("Key Weaknesses")
            weaknesses = report['weaknesses']
            for weakness in weaknesses:
                st.markdown(f"- {weakness}")
        
        # Integration recommendations
        st.subheader("Integration Recommendations")
        recommendations = report['recommendations']
        for recommendation in recommendations:
            st.markdown(f"- {recommendation}")
        
        # Application potential
        st.subheader("Potential Applications")
        applications = report['applications']
        
        for app_name, app_details in applications.items():
            with st.expander(app_name):
                st.markdown(f"**Suitability Score**: {app_details['score']}/100")
                st.markdown(app_details['description'])
        
        # Conclusion
        st.subheader("Conclusion")
        st.markdown(report['conclusion'])
    
    # Final comparisons section
    st.markdown("---")
    st.header("Sequence Comparison")
    
    if st.checkbox("Compare with Other Sequences"):
        # Allow selection of sequences to compare
        compare_sequences = st.multiselect(
            "Select Sequences to Compare:",
            sequence_options,
            default=[sequence_options[0]]  # Default to current selection
        )
        
        if compare_sequences:
            # Convert sequence names to lowercase for internal use
            compare_seq_names = [seq.lower() for seq in compare_sequences]
            
            # Run the comparison
            comparison_results = sequence_tester.compare_sequences(compare_seq_names)
            
            # Display the comparison results
            st.subheader("Overall Compatibility Scores")
            
            # Create a bar chart for overall scores
            scores = [comparison_results[seq_name]['overall_score'] for seq_name in compare_seq_names]
            seq_names = [seq_name.capitalize() for seq_name in compare_seq_names]
            
            fig = go.Figure([go.Bar(
                x=seq_names,
                y=scores,
                text=scores,
                textposition='auto',
                marker_color=['royalblue', 'crimson', 'green', 'orange', 'purple'][:len(scores)]
            )])
            
            fig.update_layout(
                title="Overall Compatibility Score Comparison",
                xaxis_title="Sequence",
                yaxis_title="Score (%)",
                yaxis=dict(range=[0, 100])
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Display category breakdown comparison
            st.subheader("Category Breakdown Comparison")
            
            # Prepare category data for all sequences
            categories = list(comparison_results[compare_seq_names[0]]['category_scores'].keys())
            
            category_data = {}
            for seq_name in compare_seq_names:
                category_data[seq_name.capitalize()] = [
                    comparison_results[seq_name]['category_scores'][cat] 
                    for cat in categories
                ]
            
            # Create a grouped bar chart for category comparison
            fig = go.Figure()
            
            for seq_name, scores in category_data.items():
                fig.add_trace(go.Bar(
                    name=seq_name,
                    x=categories,
                    y=scores,
                    text=scores,
                    textposition='auto'
                ))
            
            fig.update_layout(
                title="Category Score Comparison",
                xaxis_title="Category",
                yaxis_title="Score (%)",
                barmode='group',
                yaxis=dict(range=[0, 100])
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Detailed side-by-side comparison
            st.subheader("Side-by-Side Detailed Comparison")
            
            # Create tabs for different comparison aspects
            comp_tab1, comp_tab2, comp_tab3 = st.tabs([
                "Sequence Properties", 
                "Hexagram Alignment", 
                "Harmonic Characteristics"
            ])
            
            with comp_tab1:
                # Compare basic sequence properties
                properties_data = []
                
                for seq_name in compare_seq_names:
                    seq_data = comparison_results[seq_name]
                    
                    properties_data.append({
                        "Sequence": seq_name.capitalize(),
                        "Limit Ratio": f"{seq_data['limit_ratio']:.6f}",
                        "Digital Root Pattern": "Yes" if seq_data['has_dr_pattern'] else "No",
                        "3-6-9 Percentage": f"{seq_data['percentage_369']:.1f}%",
                        "Ratio Stability": f"{seq_data['ratio_stability']:.1f}%"
                    })
                
                # Create a DataFrame for the properties
                properties_df = pd.DataFrame(properties_data)
                st.dataframe(properties_df)
                
                # Generate example values for each sequence
                st.subheader("First 10 Values Comparison")
                
                example_values = {}
                for seq_name in compare_seq_names:
                    sequence = sequence_generator.generate_sequence(seq_name, 10)
                    example_values[seq_name.capitalize()] = sequence
                
                # Create a DataFrame for the examples
                examples_df = pd.DataFrame(example_values)
                st.dataframe(examples_df)
            
            with comp_tab2:
                # Compare hexagram topology alignment
                alignment_data = []
                
                for seq_name in compare_seq_names:
                    seq_data = comparison_results[seq_name]
                    
                    alignment_data.append({
                        "Sequence": seq_name.capitalize(),
                        "Overall Alignment": f"{seq_data['hexagram_alignment']:.1f}%",
                        "Critical Alignment": f"{seq_data['critical_alignment']:.1f}%",
                        "3 Match": f"{seq_data['pattern_3']:.1f}%",
                        "6 Match": f"{seq_data['pattern_6']:.1f}%",
                        "9 Match": f"{seq_data['pattern_9']:.1f}%"
                    })
                
                # Create a DataFrame for the alignment data
                alignment_df = pd.DataFrame(alignment_data)
                st.dataframe(alignment_df)
                
                # Create a radar chart for the 3-6-9 pattern matching
                pattern_categories = ["Overall Alignment", "Critical Alignment", "3 Match", "6 Match", "9 Match"]
                
                fig = go.Figure()
                
                for seq_name in compare_seq_names:
                    seq_data = comparison_results[seq_name]
                    
                    # Get the values for the radar chart
                    values = [
                        seq_data['hexagram_alignment'],
                        seq_data['critical_alignment'],
                        seq_data['pattern_3'],
                        seq_data['pattern_6'],
                        seq_data['pattern_9']
                    ]
                    
                    # Add the first value at the end to close the polygon
                    radar_categories = pattern_categories + [pattern_categories[0]]
                    radar_values = values + [values[0]]
                    
                    fig.add_trace(go.Scatterpolar(
                        r=radar_values,
                        theta=radar_categories,
                        fill='toself',
                        name=seq_name.capitalize()
                    ))
                
                fig.update_layout(
                    polar=dict(
                        radialaxis=dict(
                            visible=True,
                            range=[0, 100]
                        )
                    ),
                    showlegend=True
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            with comp_tab3:
                # Compare harmonic characteristics
                harmonic_data = []
                
                for seq_name in compare_seq_names:
                    seq_data = comparison_results[seq_name]
                    
                    harmonic_data.append({
                        "Sequence": seq_name.capitalize(),
                        "Harmonic Alignment": f"{seq_data['harmonic_alignment']:.1f}%",
                        "Phase Stability": f"{seq_data['phase_stability']:.1f}%",
                        "Resonance Quality": f"{seq_data['resonance_quality']:.1f}%",
                        "Information Preservation": f"{seq_data['information_preservation']:.1f}%"
                    })
                
                # Create a DataFrame for the harmonic data
                harmonic_df = pd.DataFrame(harmonic_data)
                st.dataframe(harmonic_df)
                
                # Create a bar chart for the harmonic metrics
                harmonic_metrics = ["Harmonic Alignment", "Phase Stability", "Resonance Quality", "Information Preservation"]
                
                fig = make_subplots(rows=2, cols=2, subplot_titles=harmonic_metrics)
                
                # Colors for different sequences
                colors = ['royalblue', 'crimson', 'green', 'orange', 'purple']
                
                # Add a bar chart for each metric
                for i, metric in enumerate(harmonic_metrics):
                    row = i // 2 + 1
                    col = i % 2 + 1
                    
                    values = [comparison_results[seq_name][metric.lower().replace(" ", "_")] for seq_name in compare_seq_names]
                    seq_names = [seq_name.capitalize() for seq_name in compare_seq_names]
                    
                    fig.add_trace(
                        go.Bar(
                            x=seq_names,
                            y=values,
                            text=values,
                            textposition='auto',
                            marker_color=colors[:len(seq_names)]
                        ),
                        row=row, col=col
                    )
                    
                    # Update y-axis range
                    fig.update_yaxes(range=[0, 100], row=row, col=col)
                
                fig.update_layout(
                    height=600,
                    showlegend=False,
                    title_text="Harmonic Characteristics Comparison"
                )
                
                st.plotly_chart(fig, use_container_width=True)
    
    # Add a section for recommended applications
    st.markdown("---")
    st.header("Recommended Applications")
    
    # Run a quick analysis of the current sequence
    quick_analysis = sequence_tester.run_comprehensive_test(sequence_name, test_length)
    report = sequence_tester.generate_test_report(quick_analysis)
    
    # Highlight the top applications based on suitability score
    applications = report['applications']
    
    # Sort applications by suitability score
    sorted_apps = sorted(applications.items(), key=lambda x: x[1]['score'], reverse=True)
    
    # Display the top 3 applications
    if sorted_apps:
        st.subheader("Top Recommended Applications")
        
        for i, (app_name, app_details) in enumerate(sorted_apps[:3]):
            score = app_details['score']
            color = "green" if score >= 80 else "orange" if score >= 60 else "red"
            
            st.markdown(f"### {i+1}. {app_name}")
            st.markdown(f"<p style='color:{color};font-weight:bold;'>Suitability Score: {score}/100</p>", unsafe_allow_html=True)
            st.markdown(app_details['description'])
            st.markdown("---")
    
    # Final conclusion and next steps
    st.subheader("Conclusion and Next Steps")
    
    if report['overall_score'] >= 80:
        st.success(f"""
        The {selected_sequence} sequence demonstrates strong compatibility with our existing
        mathematical framework, showing particular strengths in {report['top_category']}.
        
        **Recommendation**: Consider integrating this sequence into specific components of our
        system where its unique properties can enhance performance.
        """)
    elif report['overall_score'] >= 60:
        st.warning(f"""
        The {selected_sequence} sequence shows moderate compatibility with our framework,
        with some promising aspects in {report['top_category']} but limitations in
        {report['bottom_category']}.
        
        **Recommendation**: Consider using this sequence for specialized applications only,
        where its particular strengths align with specific requirements.
        """)
    else:
        st.error(f"""
        The {selected_sequence} sequence demonstrates limited compatibility with our
        mathematical framework, with significant weaknesses in {report['bottom_category']}.
        
        **Recommendation**: This sequence is not recommended for integration into our main
        system at this time, but may be worthy of further theoretical exploration.
        """)
    
    # Implementation suggestions
    st.markdown("### Implementation Suggestions")
    st.markdown(f"""
    1. **Primary Application Focus**: {report['recommendations'][0] if report['recommendations'] else 'Further research needed'}
    2. **Integration Strategy**: {report['recommendations'][1] if len(report['recommendations']) > 1 else 'Start with isolated component testing'}
    3. **Testing Priority**: Validate mathematical coherence in {report['top_category']} functions first
    """)

if __name__ == "__main__":
    render_sequence_integration_testing()