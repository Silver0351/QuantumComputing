"""
Harmonic Pattern Recognition Test Harness

This script provides a centralized way to run our tests and visualize results.
"""

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from harmonic_pattern_simulation import run_simulation
from harmonic_musical_test import run_musical_test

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
        ["Energy Oscillation Simulation", "Musical Theory Test"]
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
    
    else:  # Musical Theory Test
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