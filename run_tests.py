"""
Harmonic Pattern Recognition Test Harness

This script provides a centralized way to run our tests and visualize results
for our multi-phase approach to harmonic pattern recognition and integration.
"""

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from harmonic_pattern_simulation import run_simulation
from harmonic_musical_test import run_musical_test
from harmonic_integration import run_phase2_simulation
from triple_string_multiplexing import run_phase3_simulation
from adaptive_pattern_recognition import run_real_time_simulation, run_extended_simulation
from integrated_harmonic_system import run_integrated_simulation, analyze_system_benefits

def main():
    st.title("Harmonic Pattern Recognition Test Harness")
    
    st.markdown("""
    ## Harmonic-Energy Pattern Recognition Testing
    
    This test harness allows you to run and visualize our pattern recognition system
    for both energy oscillations and musical theory patterns.
    
    Our approach uses pattern recognition instead of mathematical functions to blend
    harmonics across time steps, similar to how musicians recognize chord progressions.
    """)
    
    # Create sidebar for test selection
    st.sidebar.title("Test Selection")
    test_type = st.sidebar.radio(
        "Select Test Type",
        ["Energy Oscillation Simulation", "Musical Theory Test", "Harmonic Integration (Phase 2)", 
         "Triple String Multiplexing (Phase 3)", "Adaptive Pattern Recognition (Phase 4)",
         "Integrated Harmonic System (Phase 5)"]
    )
    
    if test_type == "Energy Oscillation Simulation":
        st.header("Energy Oscillation Pattern Recognition")
        
        st.markdown("""
        This test simulates energy oscillation patterns based on Tesla number sequences
        and tests our pattern recognition system's ability to identify and predict patterns.
        """)
        
        if st.button("Run Energy Oscillation Simulation"):
            with st.spinner("Running simulation..."):
                # Run the simulation in a try-except block
                try:
                    # Temporarily redirect stdout to capture print statements
                    import io
                    import sys
                    old_stdout = sys.stdout
                    new_stdout = io.StringIO()
                    sys.stdout = new_stdout
                    
                    # Run the simulation
                    log_data, pattern_system, pattern_dict = run_simulation()
                    
                    # Restore stdout
                    sys.stdout = old_stdout
                    
                    # Display the captured output
                    st.subheader("Simulation Output")
                    st.text(new_stdout.getvalue())
                    
                    # Show summary metrics
                    st.subheader("Summary Metrics")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        total_tesla = sum(1 for is_tesla in log_data["is_tesla"] if is_tesla)
                        tesla_ratio = total_tesla / len(log_data["is_tesla"])
                        st.metric("Tesla Ratio", f"{tesla_ratio:.2%}")
                    
                    with col2:
                        st.metric("Patterns Detected", len(pattern_dict))
                    
                    with col3:
                        # Calculate average pattern length
                        avg_length = sum(info["length"] for info in pattern_dict.values()) / len(pattern_dict)
                        st.metric("Avg Pattern Length", f"{avg_length:.1f}")
                    
                    # Visualize the results using matplotlib
                    st.subheader("Pattern Dictionary Visualization")
                    
                    # Extract data for visualization
                    pattern_ids = list(pattern_dict.keys())
                    pattern_lengths = [info["length"] for info in pattern_dict.values()]
                    pattern_frequencies = [info["frequency"] for info in pattern_dict.values()]
                    tesla_ratios = [info["tesla_ratio"] for info in pattern_dict.values()]
                    
                    # Create matplotlib figure
                    fig, ax = plt.subplots(figsize=(10, 6))
                    
                    # Size bubbles by frequency
                    sizes = [50 * freq for freq in pattern_frequencies]
                    
                    # Create scatter plot
                    scatter = ax.scatter(
                        pattern_ids, 
                        pattern_lengths, 
                        s=sizes, 
                        c=tesla_ratios, 
                        cmap='viridis', 
                        alpha=0.7
                    )
                    
                    # Add labels and title
                    ax.set_title('Pattern Dictionary Visualization')
                    ax.set_xlabel('Pattern ID')
                    ax.set_ylabel('Pattern Length')
                    ax.grid(True, alpha=0.3)
                    
                    # Add colorbar for Tesla ratio
                    cbar = fig.colorbar(scatter)
                    cbar.set_label('Tesla Ratio')
                    
                    st.pyplot(fig)
                    
                except Exception as e:
                    st.error(f"Error running simulation: {str(e)}")
    
    elif test_type == "Musical Theory Test":
        st.header("Musical Theory Pattern Recognition")
        
        st.markdown("""
        This test uses actual musical theory patterns, including tritone relationships
        and Pythagorean just intervals, to test our pattern recognition system.
        
        We analyze how Tesla numbers (3, 6, 9) appear in different musical patterns
        and test the system's ability to recognize and predict these patterns.
        """)
        
        if st.button("Run Musical Theory Test"):
            with st.spinner("Running musical test..."):
                # Run the musical test in a try-except block
                try:
                    # Temporarily redirect stdout to capture print statements
                    import io
                    import sys
                    old_stdout = sys.stdout
                    new_stdout = io.StringIO()
                    sys.stdout = new_stdout
                    
                    # Run the musical test
                    log_data, pattern_system, pattern_dict = run_musical_test()
                    
                    # Restore stdout
                    sys.stdout = old_stdout
                    
                    # Display the captured output
                    st.subheader("Test Output")
                    st.text(new_stdout.getvalue())
                    
                    # Show summary metrics
                    st.subheader("Musical Pattern Analysis")
                    
                    # Group data by pattern type
                    from collections import defaultdict
                    pattern_tesla_counts = defaultdict(int)
                    pattern_total_counts = defaultdict(int)
                    
                    for i, pattern in enumerate(log_data["true_patterns"]):
                        pattern_total_counts[pattern] += 1
                        if log_data["is_tesla"][i]:
                            pattern_tesla_counts[pattern] += 1
                    
                    # Calculate Tesla ratios
                    pattern_tesla_ratios = {}
                    for pattern in pattern_total_counts:
                        ratio = pattern_tesla_counts[pattern] / pattern_total_counts[pattern]
                        pattern_tesla_ratios[pattern] = ratio
                    
                    # Create dataframe for display
                    import pandas as pd
                    df_patterns = pd.DataFrame({
                        'Pattern': list(pattern_tesla_ratios.keys()),
                        'Tesla Count': [pattern_tesla_counts[p] for p in pattern_tesla_ratios.keys()],
                        'Total Notes': [pattern_total_counts[p] for p in pattern_tesla_ratios.keys()],
                        'Tesla Ratio': [f"{pattern_tesla_ratios[p]:.2%}" for p in pattern_tesla_ratios.keys()]
                    })
                    
                    # Sort by Tesla ratio
                    df_patterns = df_patterns.sort_values('Tesla Ratio', ascending=False)
                    
                    # Display table
                    st.dataframe(df_patterns)
                    
                    # Create bar chart of Tesla ratios
                    fig, ax = plt.subplots(figsize=(10, 6))
                    
                    patterns = list(pattern_tesla_ratios.keys())
                    ratios = [pattern_tesla_ratios[p] for p in patterns]
                    
                    bars = ax.bar(patterns, ratios, color='skyblue')
                    
                    # Highlight the pattern with the highest Tesla ratio
                    max_pattern = max(pattern_tesla_ratios.items(), key=lambda x: x[1])
                    max_idx = patterns.index(max_pattern[0])
                    bars[max_idx].set_color('red')
                    
                    ax.set_title('Tesla Number Distribution by Musical Pattern')
                    ax.set_xlabel('Pattern Type')
                    ax.set_ylabel('Tesla Ratio')
                    ax.set_ylim(0, 1)
                    ax.grid(axis='y', alpha=0.3)
                    plt.xticks(rotation=45)
                    
                    # Add percentage labels
                    for i, ratio in enumerate(ratios):
                        ax.text(i, ratio + 0.02, f"{ratio:.1%}", ha='center')
                    
                    plt.tight_layout()
                    st.pyplot(fig)
                    
                    # Display note distribution
                    st.subheader("Note Distribution and Digital Roots")
                    
                    # Create a mapping of notes to their digital roots
                    note_dr_map = {}
                    for i, note in enumerate(log_data["notes"]):
                        if note not in note_dr_map:
                            note_dr_map[note] = log_data["digital_roots"][i]
                    
                    # Create dataframe for display
                    df_notes = pd.DataFrame({
                        'Note': list(note_dr_map.keys()),
                        'Digital Root': list(note_dr_map.values()),
                        'Is Tesla': [dr in [3, 6, 9] for dr in note_dr_map.values()]
                    })
                    
                    # Sort by note name
                    df_notes = df_notes.sort_values('Note')
                    
                    # Display table
                    st.dataframe(df_notes)
                    
                except Exception as e:
                    st.error(f"Error running musical test: {str(e)}")
    
    elif test_type == "Harmonic Integration (Phase 2)":
        st.header("Harmonic Integration - Phase 2")
        
        st.markdown("""
        ### Parallel Harmonic-Energy Integration
        
        This test implements Phase 2 of our approach:
        
        1. Create a parallel harmonic logging system based on musical structures
        2. Implement pattern recognition for harmonic progressions
        3. Develop bridge patterns that connect energy states to harmonic states
        
        The system demonstrates how energy patterns and musical harmonic patterns can be integrated 
        through bridge patterns, allowing for translation between domains and improved prediction.
        """)
        
        # Install networkx if needed
        try:
            import networkx
        except ImportError:
            st.warning("Installing NetworkX library for visualization...")
            import subprocess
            subprocess.check_call(["pip", "install", "networkx"])
            st.success("NetworkX installed successfully.")
        
        if st.button("Run Harmonic Integration Simulation"):
            with st.spinner("Running harmonic integration simulation..."):
                # Run the Phase 2 simulation in a try-except block
                try:
                    # Temporarily redirect stdout to capture print statements
                    import io
                    import sys
                    old_stdout = sys.stdout
                    new_stdout = io.StringIO()
                    sys.stdout = new_stdout
                    
                    # Run the Phase 2 simulation
                    integration_system, energy_log, harmonic_log, bridge_patterns, predictions = run_phase2_simulation()
                    
                    # Restore stdout
                    sys.stdout = old_stdout
                    
                    # Display the captured output
                    st.subheader("Simulation Output")
                    st.text(new_stdout.getvalue())
                    
                    # Show summary metrics
                    st.subheader("Bridge Pattern Analysis")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        e_to_h_count = sum(1 for patterns in bridge_patterns["energy_to_harmonic"].values() if patterns)
                        st.metric("Energy→Harmonic Bridges", e_to_h_count)
                    
                    with col2:
                        h_to_e_count = sum(1 for patterns in bridge_patterns["harmonic_to_energy"].values() if patterns)
                        st.metric("Harmonic→Energy Bridges", h_to_e_count)
                    
                    with col3:
                        # Get accuracy metrics
                        accuracy_metrics = integration_system.evaluate_dual_domain_accuracy(
                            window_size=8,
                            prediction_steps=3
                        )
                        
                        # Calculate average improvement
                        avg_improvement = (
                            accuracy_metrics["energy"]["improvement"] + 
                            accuracy_metrics["harmonic"]["improvement"]
                        ) / 2
                        
                        st.metric("Avg Prediction Improvement", f"{avg_improvement:.2%}")
                    
                    # Display the prediction accuracy metrics
                    st.subheader("Prediction Accuracy Comparison")
                    
                    import pandas as pd
                    df_accuracy = pd.DataFrame({
                        'Domain': ['Energy', 'Harmonic'],
                        'Direct Accuracy': [
                            f"{accuracy_metrics['energy']['direct_accuracy']:.2%}",
                            f"{accuracy_metrics['harmonic']['direct_accuracy']:.2%}"
                        ],
                        'Refined Accuracy': [
                            f"{accuracy_metrics['energy']['refined_accuracy']:.2%}",
                            f"{accuracy_metrics['harmonic']['refined_accuracy']:.2%}"
                        ],
                        'Improvement': [
                            f"{accuracy_metrics['energy']['improvement']:.2%}",
                            f"{accuracy_metrics['harmonic']['improvement']:.2%}"
                        ]
                    })
                    
                    st.dataframe(df_accuracy)
                    
                    # Create dual domain visualization
                    st.subheader("Dual Domain Pattern Recognition")
                    
                    # Get sample sequences for visualization
                    test_start = 30
                    test_length = 5
                    
                    energy_sequence = tuple(energy_log["digital_roots"][test_start:test_start+test_length])
                    harmonic_sequence = tuple(harmonic_log["digital_roots"][test_start:test_start+test_length])
                    
                    # Get actual values for comparison
                    prediction_steps = 5
                    actual_energy = energy_log["digital_roots"][test_start+test_length:test_start+test_length+prediction_steps]
                    actual_harmonic = harmonic_log["digital_roots"][test_start+test_length:test_start+test_length+prediction_steps]
                    
                    # Create figure for prediction visualization
                    fig, axes = plt.subplots(2, 1, figsize=(10, 8))
                    
                    # Plot energy predictions
                    time_steps = list(range(prediction_steps))
                    
                    # Energy domain
                    axes[0].plot(time_steps, predictions["energy"]["direct"], 'b-', label='Direct')
                    axes[0].plot(time_steps, predictions["energy"]["translated"], 'g--', label='From Harmonic')
                    axes[0].plot(time_steps, predictions["energy"]["refined"], 'r-', linewidth=2, label='Refined')
                    axes[0].plot(time_steps, actual_energy, 'ko', markersize=8, label='Actual')
                    
                    axes[0].set_title('Energy Domain Predictions')
                    axes[0].set_xlabel('Prediction Step')
                    axes[0].set_ylabel('Digital Root')
                    axes[0].set_yticks(range(1, 10))
                    axes[0].legend()
                    axes[0].grid(True)
                    
                    # Harmonic domain
                    axes[1].plot(time_steps, predictions["harmonic"]["direct"], 'g-', label='Direct')
                    axes[1].plot(time_steps, predictions["harmonic"]["translated"], 'b--', label='From Energy')
                    axes[1].plot(time_steps, predictions["harmonic"]["refined"], 'r-', linewidth=2, label='Refined')
                    axes[1].plot(time_steps, actual_harmonic, 'ko', markersize=8, label='Actual')
                    
                    axes[1].set_title('Harmonic Domain Predictions')
                    axes[1].set_xlabel('Prediction Step')
                    axes[1].set_ylabel('Digital Root')
                    axes[1].set_yticks(range(1, 10))
                    axes[1].legend()
                    axes[1].grid(True)
                    
                    plt.tight_layout()
                    st.pyplot(fig)
                    
                except Exception as e:
                    st.error(f"Error running Phase 2 simulation: {str(e)}")
    
    elif test_type == "Triple String Multiplexing (Phase 3)":
        st.header("Triple String Multiplexing - Phase 3")
        
        st.markdown("""
        ### Triple String Architecture with Temporal Arbitration
        
        This test implements Phase 3 of our approach:
        
        1. Implement a triple string architecture with energy, harmonic, and integration strings
        2. Create a multiplexing system that can interweave the three strings
        3. Develop a temporal arbitration mechanism to resolve conflicts between domains
        
        The system builds on our Phase 2 bridge patterns to provide higher-level pattern 
        recognition and prediction across all three domains, with the integration string 
        mediating between energy and harmonic domains.
        """)
        
        # Install networkx if needed
        try:
            import networkx
        except ImportError:
            st.warning("Installing NetworkX library for visualization...")
            import subprocess
            subprocess.check_call(["pip", "install", "networkx"])
            st.success("NetworkX installed successfully.")
        
        # Add complexity slider
        complexity = st.slider(
            "Simulation Complexity", 
            min_value=0.1, 
            max_value=0.9, 
            value=0.3, 
            step=0.1,
            help="Controls the complexity of interactions between strings"
        )
        
        # Add string length slider
        string_length = st.slider(
            "String Length",
            min_value=50,
            max_value=200,
            value=100,
            step=10,
            help="Length of the strings to generate"
        )
        
        if st.button("Run Triple String Multiplexing Simulation"):
            with st.spinner("Running triple string multiplexing simulation..."):
                # Run the Phase 3 simulation in a try-except block
                try:
                    # Temporarily redirect stdout to capture print statements
                    import io
                    import sys
                    old_stdout = sys.stdout
                    new_stdout = io.StringIO()
                    sys.stdout = new_stdout
                    
                    try:
                        # Run the Phase 3 simulation
                        multiplexer = run_phase3_simulation(
                            complexity=complexity,
                            string_length=string_length
                        )
                        
                        # Flag for successful run
                        simulation_success = True
                    except ZeroDivisionError as zde:
                        # Capture the division by zero error
                        simulation_success = False
                        error_message = f"Division by zero error during simulation: {str(zde)}"
                        import traceback
                        traceback_str = traceback.format_exc()
                        print(error_message)
                        print("\nTraceback:")
                        print(traceback_str)
                    except Exception as e:
                        # Capture any other exceptions
                        simulation_success = False
                        error_message = f"Error during simulation: {str(e)}"
                        import traceback
                        traceback_str = traceback.format_exc()
                        print(error_message)
                        print("\nTraceback:")
                        print(traceback_str)
                    
                    # Restore stdout
                    sys.stdout = old_stdout
                    
                    # Display the captured output
                    st.subheader("Simulation Output")
                    st.text(new_stdout.getvalue())
                    
                    # If simulation failed, show error message and stop
                    if not simulation_success:
                        st.error("Simulation failed. See output above for details.")
                        return
                    
                    # Show summary metrics
                    st.subheader("Triple String Performance Metrics")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    metrics = multiplexer.metrics
                    
                    with col1:
                        st.metric("System Coherence", f"{metrics['coherence']:.2%}")
                    
                    with col2:
                        st.metric("Resolution Rate", f"{metrics['resolution_rate']:.2%}")
                    
                    with col3:
                        st.metric("Tesla Alignment", f"{metrics['tesla_alignment']:.2%}")
                    
                    # Display temporal relationships
                    st.subheader("Temporal Relationships")
                    
                    relationships = multiplexer.temporal_relationships
                    total_steps = len(multiplexer.energy_string["time_steps"])
                    
                    import pandas as pd
                    df_relationships = pd.DataFrame({
                        'Relationship': [
                            'Complete Alignments',
                            'Energy-Harmonic Bridges',
                            'Energy Influence on Integration',
                            'Harmonic Influence on Integration'
                        ],
                        'Count': [
                            len(relationships['alignments']),
                            len(relationships['energy_harmonic_bridges']),
                            len(relationships['energy_influence']),
                            len(relationships['harmonic_influence'])
                        ],
                        'Percentage': [
                            f"{len(relationships['alignments']) / total_steps:.2%}",
                            f"{len(relationships['energy_harmonic_bridges']) / total_steps:.2%}",
                            f"{len(relationships['energy_influence']) / total_steps:.2%}",
                            f"{len(relationships['harmonic_influence']) / total_steps:.2%}"
                        ]
                    })
                    
                    st.dataframe(df_relationships)
                    
                    # Display source distribution for integration string
                    st.subheader("Integration String Arbitration Sources")
                    
                    source_counts = {}
                    for source in multiplexer.integration_string["arbitration_sources"]:
                        if source in source_counts:
                            source_counts[source] += 1
                        else:
                            source_counts[source] = 1
                    
                    # Create dataframe
                    df_sources = pd.DataFrame({
                        'Source': list(source_counts.keys()),
                        'Count': list(source_counts.values()),
                        'Percentage': [f"{count / total_steps:.2%}" for count in source_counts.values()]
                    })
                    
                    # Sort by count
                    df_sources = df_sources.sort_values('Count', ascending=False)
                    
                    # Display table
                    st.dataframe(df_sources)
                    
                    # Create pie chart of source distribution
                    fig, ax = plt.subplots(figsize=(8, 8))
                    ax.pie(
                        df_sources['Count'],
                        labels=df_sources['Source'],
                        autopct='%1.1f%%',
                        startangle=90,
                        colors=plt.cm.viridis(np.linspace(0, 1, len(df_sources))),
                        wedgeprops={'width': 0.5, 'edgecolor': 'w'}
                    )
                    ax.set_title('Integration String Arbitration Sources')
                    
                    st.pyplot(fig)
                    
                    # Display prediction results
                    st.subheader("Triple Domain Prediction")
                    
                    predictions = multiplexer.predict_triple_domain(window_size=10, steps=5)
                    
                    # Create dataframe for predictions
                    df_predictions = pd.DataFrame({
                        'Step': list(range(1, len(predictions['energy']) + 1)),
                        'Energy': predictions['energy'],
                        'Harmonic': predictions['harmonic'],
                        'Integration': predictions['integration']
                    })
                    
                    st.dataframe(df_predictions)
                    
                except Exception as e:
                    st.error(f"Error running Phase 3 simulation: {str(e)}")
    
    elif test_type == "Adaptive Pattern Recognition (Phase 4)":
        st.header("Adaptive Pattern Recognition - Phase 4")
        
        st.markdown("""
        ### Real-Time Adaptive Pattern Recognition
        
        This is Phase 4 of our approach, extending the Triple String Multiplexing with:
        
        1. Real-time data stream processing
        2. Adaptive pattern detection using machine learning techniques
        3. Feedback learning mechanism for continuous improvement
        4. Enhanced visualization of pattern networks and system status
        5. Advanced prediction capabilities across all domains
        
        The system now adapts and learns over time, recognizing new patterns and improving prediction
        accuracy through feedback. It's designed to integrate with your main application.
        """)
        
        # Install required libraries if needed
        try:
            import networkx
        except ImportError:
            st.warning("Installing NetworkX library for visualization...")
            import subprocess
            subprocess.check_call(["pip", "install", "networkx"])
            st.success("NetworkX installed successfully.")
        
        simulation_type = st.radio(
            "Select Simulation Type",
            ["Real-Time Simulation", "Extended Learning Simulation"]
        )
        
        if simulation_type == "Real-Time Simulation":
            # Parameters for real-time simulation
            col1, col2 = st.columns(2)
            with col1:
                duration = st.slider("Simulation Duration (seconds)", 10, 300, 100)
            with col2:
                data_points = st.slider("Number of Data Points", 50, 500, 200)
            
            if st.button("Run Real-Time Simulation"):
                with st.spinner("Running adaptive pattern recognition simulation..."):
                    # Run the Phase 4 real-time simulation in a try-except block
                    try:
                        # Temporarily redirect stdout to capture print statements
                        import io
                        import sys
                        old_stdout = sys.stdout
                        new_stdout = io.StringIO()
                        sys.stdout = new_stdout
                        
                        # Run the real-time simulation
                        system = run_real_time_simulation(duration=duration, data_points=data_points)
                        
                        # Restore stdout
                        sys.stdout = old_stdout
                        
                        # Display the captured output
                        st.subheader("Simulation Output")
                        st.text(new_stdout.getvalue())
                        
                        # Show system status
                        st.subheader("System Status")
                        status = system.get_system_status()
                        
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            st.metric("Data Buffer Size", status["data_buffer_size"])
                            
                        with col2:
                            total_patterns = sum(status["patterns_stored"].values())
                            st.metric("Total Patterns", total_patterns)
                            
                        with col3:
                            health = status["system_metrics"]["system_health"]
                            st.metric("System Health", f"{health:.2%}")
                        
                        # Display pattern memory distribution
                        st.subheader("Pattern Memory Distribution")
                        
                        # Create dataframe for pattern memory
                        import pandas as pd
                        pattern_data = {
                            "Domain": list(status["patterns_stored"].keys()),
                            "Patterns Stored": list(status["patterns_stored"].values()),
                            "Percentage": [
                                f"{count/total_patterns:.1%}" if total_patterns > 0 else "0%" 
                                for count in status["patterns_stored"].values()
                            ]
                        }
                        df_patterns = pd.DataFrame(pattern_data)
                        
                        st.dataframe(df_patterns)
                        
                        # Display threshold values
                        st.subheader("Recognition Thresholds")
                        
                        threshold_data = {
                            "Domain": list(status["recognition_thresholds"].keys()),
                            "Current Threshold": list(status["recognition_thresholds"].values())
                        }
                        df_thresholds = pd.DataFrame(threshold_data)
                        
                        st.dataframe(df_thresholds)
                        
                        # Display real-time data visualization
                        st.subheader("Real-Time Data Visualization")
                        
                        # Create and display visualizations
                        fig_real_time = system.visualize_real_time_data()
                        st.pyplot(fig_real_time)
                        
                        # Display system performance metrics
                        st.subheader("System Performance")
                        fig_performance = system.visualize_system_performance()
                        st.pyplot(fig_performance)
                        
                        # Display pattern network
                        st.subheader("Pattern Recognition Network")
                        fig_network = system.visualize_pattern_network()
                        st.pyplot(fig_network)
                        
                        # Make and display predictions
                        st.subheader("Predictions for Next 5 Steps")
                        predictions = system.predict_next_values(steps=5)
                        
                        if "energy" in predictions:
                            # Create dataframe for predictions
                            pred_data = {
                                "Step": list(range(1, len(predictions["energy"]) + 1)),
                                "Energy": predictions["energy"],
                                "Harmonic": predictions["harmonic"],
                                "Integration": predictions["integration"],
                                "Confidence": [f"{conf:.1%}" for conf in predictions["confidence"]]
                            }
                            df_predictions = pd.DataFrame(pred_data)
                            
                            st.dataframe(df_predictions)
                            
                            # Plot predictions
                            fig, ax = plt.subplots(figsize=(10, 6))
                            
                            steps = list(range(1, len(predictions["energy"]) + 1))
                            
                            ax.plot(steps, predictions["energy"], 'bo-', label='Energy', linewidth=2)
                            ax.plot(steps, predictions["harmonic"], 'go-', label='Harmonic', linewidth=2)
                            ax.plot(steps, predictions["integration"], 'ro-', label='Integration', linewidth=2)
                            
                            # Plot confidence as background shading
                            max_y = 9.5
                            min_y = 0.5
                            for i, conf in enumerate(predictions["confidence"]):
                                ax.fill_between(
                                    [i+1-0.3, i+1+0.3], 
                                    [min_y, min_y], 
                                    [max_y, max_y], 
                                    color='gray', 
                                    alpha=conf*0.3
                                )
                            
                            ax.set_xlabel('Step')
                            ax.set_ylabel('Digital Root')
                            ax.set_title('Predictions with Confidence')
                            ax.set_ylim(min_y, max_y)
                            ax.set_xticks(steps)
                            ax.grid(True, alpha=0.3)
                            ax.legend()
                            
                            st.pyplot(fig)
                        else:
                            st.warning("Insufficient data for predictions.")
                            
                    except Exception as e:
                        st.error(f"Error running Phase 4 simulation: {str(e)}")
                        import traceback
                        st.text(traceback.format_exc())
                
        elif simulation_type == "Extended Learning Simulation":
            # Parameters for extended learning simulation
            col1, col2 = st.columns(2)
            with col1:
                data_points = st.slider("Total Data Points", 100, 1000, 500)
            with col2:
                batch_size = st.slider("Batch Size", 5, 50, 10)
            
            if st.button("Run Extended Learning Simulation"):
                with st.spinner("Running extended learning simulation..."):
                    # Run the Phase 4 extended simulation in a try-except block
                    try:
                        # Temporarily redirect stdout to capture print statements
                        import io
                        import sys
                        old_stdout = sys.stdout
                        new_stdout = io.StringIO()
                        sys.stdout = new_stdout
                        
                        # Run the extended simulation
                        system = run_extended_simulation(data_points=data_points, batch_size=batch_size)
                        
                        # Restore stdout
                        sys.stdout = old_stdout
                        
                        # Display the captured output
                        st.subheader("Simulation Output")
                        st.text(new_stdout.getvalue())
                        
                        # Show system status
                        st.subheader("System Status After Learning")
                        status = system.get_system_status()
                        
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            st.metric("Data Processed", status["data_buffer_size"])
                            
                        with col2:
                            total_patterns = sum(status["patterns_stored"].values())
                            st.metric("Patterns Learned", total_patterns)
                            
                        with col3:
                            adaptation_rate = status["system_metrics"]["adaptation_rate"]
                            st.metric("Adaptation Rate", f"{adaptation_rate:.2%}")
                        
                        # Display pattern memory distribution
                        st.subheader("Learned Pattern Distribution")
                        
                        # Create dataframe for pattern memory
                        import pandas as pd
                        pattern_data = {
                            "Domain": list(status["patterns_stored"].keys()),
                            "Patterns Learned": list(status["patterns_stored"].values()),
                            "Percentage": [
                                f"{count/total_patterns:.1%}" if total_patterns > 0 else "0%" 
                                for count in status["patterns_stored"].values()
                            ]
                        }
                        df_patterns = pd.DataFrame(pattern_data)
                        
                        st.dataframe(df_patterns)
                        
                        # Display threshold adaptation
                        st.subheader("Threshold Adaptation")
                        
                        threshold_data = {
                            "Domain": list(status["recognition_thresholds"].keys()),
                            "Initial Threshold": [0.75, 0.70, 0.80, 0.85],  # Default initial values
                            "Final Threshold": list(status["recognition_thresholds"].values())
                        }
                        df_thresholds = pd.DataFrame(threshold_data)
                        
                        st.dataframe(df_thresholds)
                        
                        # Display system performance metrics
                        st.subheader("Learning Performance")
                        fig_performance = system.visualize_system_performance()
                        st.pyplot(fig_performance)
                        
                        # Display pattern network
                        st.subheader("Pattern Recognition Network")
                        fig_network = system.visualize_pattern_network()
                        st.pyplot(fig_network)
                        
                    except Exception as e:
                        st.error(f"Error running extended learning simulation: {str(e)}")
                        import traceback
                        st.text(traceback.format_exc())
    
    elif test_type == "Integrated Harmonic System (Phase 5)":
        st.header("Integrated Harmonic System - Phase 5")
        
        st.markdown("""
        ### Full System Integration with Temporal Visual Logging
        
        This test implements Phase 5 of our approach:
        
        1. Full system integration with temporal visual logging
        2. Preemptive learning and pattern anticipation
        3. Multi-dimensional harmonic coherence optimization
        4. Temporal arbitration with feedback reinforcement
        5. Tesla-aligned resonance maximization
        
        The system demonstrates the benefits of preemptive pattern recognition for 
        reduced overhead and improved coherence in harmonic systems.
        """)
        
        # Create simulation parameter controls
        with st.expander("Simulation Parameters", expanded=True):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                data_points = st.slider("Data Points", min_value=100, max_value=500, value=200, step=50)
            
            with col2:
                batch_size = st.slider("Batch Size", min_value=5, max_value=50, value=10, step=5)
            
            with col3:
                simulation_time = st.slider("Simulation Time (sec)", min_value=30, max_value=120, value=60, step=10)
        
        if st.button("Run Integrated System Simulation"):
            with st.spinner("Running integrated harmonic system simulation..."):
                # Run the Phase 5 simulation in a try-except block
                try:
                    # Temporarily redirect stdout to capture print statements
                    import io
                    import sys
                    old_stdout = sys.stdout
                    new_stdout = io.StringIO()
                    sys.stdout = new_stdout
                    
                    # Run the simulation
                    system = run_integrated_simulation(
                        data_points=data_points,
                        batch_size=batch_size,
                        simulation_time=simulation_time
                    )
                    
                    # Get benefit analysis
                    benefits = analyze_system_benefits(system)
                    
                    # Restore stdout
                    sys.stdout = old_stdout
                    
                    # Display the captured output
                    st.subheader("Simulation Output")
                    st.text(new_stdout.getvalue())
                    
                    # Display system status
                    status = system.get_system_status()
                    
                    st.subheader("System Status")
                    
                    # Display key metrics
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        st.metric(
                            "Tesla Ratio", 
                            f"{status['temporal_metrics']['tesla_ratio']:.2%}",
                            delta=f"{benefits['benefits']['tesla_alignment'] - 0.5:.2%}"
                        )
                    
                    with col2:
                        st.metric(
                            "Coherence", 
                            f"{status['temporal_metrics']['average_coherence']:.2f}",
                            delta=f"{benefits['benefits']['coherence_improvement'] - 0.5:.2f}"
                        )
                    
                    with col3:
                        st.metric(
                            "Overhead Reduction", 
                            f"{status['temporal_metrics']['overhead_reduction']:.2%}",
                            delta=f"{benefits['benefits']['overhead_reduction']:.2%}"
                        )
                    
                    with col4:
                        st.metric(
                            "Overall Score", 
                            f"{benefits['overall_score']:.2f}",
                            delta=f"{benefits['overall_score'] - 0.5:.2f}"
                        )
                    
                    # Display arbitration stats
                    st.subheader("Temporal Arbitration Statistics")
                    
                    arb_stats = status["arbitration_stats"]
                    
                    # Create a bar chart of arbitration stats
                    arb_labels = [label.replace("_", " ").title() for label in arb_stats.keys()]
                    arb_values = list(arb_stats.values())
                    
                    # Use pandas for a nice table
                    import pandas as pd
                    df_arb = pd.DataFrame({
                        'Metric': arb_labels,
                        'Count': arb_values,
                        'Percentage': [f"{v / max(1, sum(arb_values)):.1%}" for v in arb_values]
                    })
                    
                    st.dataframe(df_arb)
                    
                    # Display visualizations
                    st.subheader("Temporal Coherence Visualization")
                    fig1 = system.visualize_temporal_coherence()
                    st.pyplot(fig1)
                    
                    st.subheader("Preemptive Learning Visualization")
                    fig2 = system.visualize_preemptive_learning()
                    st.pyplot(fig2)
                    
                    st.subheader("System Validation Metrics")
                    fig3 = system.visualize_system_validation()
                    st.pyplot(fig3)
                    
                    # Display recommendations
                    st.subheader("System Benefits Analysis")
                    
                    st.info(f"**Recommendation**: {benefits['recommendation']}")
                    
                    # Show detailed benefits
                    ben_labels = [label.replace("_", " ").title() for label in benefits["benefits"].keys()]
                    ben_values = list(benefits["benefits"].values())
                    
                    # Create dataframe
                    df_ben = pd.DataFrame({
                        'Benefit': ben_labels,
                        'Score': [f"{v:.2f}" for v in ben_values],
                        'Rating': ["⭐⭐⭐⭐⭐" if v > 0.8 else
                                  "⭐⭐⭐⭐" if v > 0.6 else
                                  "⭐⭐⭐" if v > 0.4 else
                                  "⭐⭐" if v > 0.2 else "⭐" for v in ben_values]
                    })
                    
                    st.dataframe(df_ben)
                    
                    # Display integration readiness
                    if benefits["integration_ready"]:
                        st.success("System is ready for production integration!")
                    else:
                        st.warning("System needs further optimization before production integration.")
                    
                except Exception as e:
                    st.error(f"Error running integrated system simulation: {str(e)}")
                    import traceback
                    st.text(traceback.format_exc())
    
    st.markdown("---")
    st.subheader("About the Pattern Recognition Approach")
    st.markdown("""
    Our approach uses pattern recognition instead of mathematical blending functions to integrate harmonic and energy patterns:
    
    1. **Template-Based Matching**: We identify patterns in both energy oscillations and musical progressions
    
    2. **Digital Root Analysis**: We use digital roots to connect numeric values to Tesla patterns (3, 6, 9)
    
    3. **Prediction Through Recognition**: Rather than calculating future states, we predict by matching patterns
    
    4. **Adaptive Pattern Dictionary**: The system builds a dictionary of patterns and their relationships
    
    This approach mirrors how musicians recognize chord progressions intuitively, allowing for emergent patterns
    and adaptable learning without rigid mathematical constraints.
    """)

if __name__ == "__main__":
    main()