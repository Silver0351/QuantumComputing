"""
Custom Sequence Analyzer Tab Component

This component provides an interface for analyzing custom sequences.
"""

import streamlit as st
import pandas as pd
import numpy as np
from components.sequence_analysis import (
    analyze_sequence, 
    generate_sequence_visualization,
    generate_polar_visualization,
    generate_metrics_display
)

def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return digital_root(n) in [3, 6, 9]

def render_custom_sequence_analyzer_tab():
    """Render the Custom Sequence Analyzer tab."""
    st.title("📊 Custom Sequence Analyzer")
    
    st.markdown("""
    ## Sequence Analysis Tool
    
    This tool analyzes numerical sequences using digital root mathematics, Tesla node detection, 
    and pattern recognition. It helps identify strong patterns and potential functions in custom sequences.
    """)
    
    # Input section
    st.markdown("### Sequence Input")
    
    # Default sequence (the one provided by the user)
    default_sequence = "2531635/1/37634/574/3478/872/45145/55/215431/3478854/872/45/455/31221135/5534/264/1634/762353653/154/14472413141"
    
    sequence_input = st.text_area(
        "Enter a numerical sequence (use / as segment separator):", 
        value=default_sequence, 
        height=100
    )
    
    # Analysis button
    analyze_button = st.button("Analyze Sequence")
    
    if analyze_button or sequence_input:
        # Run the analysis
        st.markdown("## Analysis Results")
        
        with st.spinner("Analyzing sequence..."):
            # Get the analysis
            analysis = analyze_sequence(sequence_input)
            
            # Display summary
            st.markdown("### Digital Root Pattern")
            
            # Format digital root pattern with Tesla nodes highlighted
            dr_pattern = analysis["dr_string"]
            formatted_dr = ""
            for c in dr_pattern:
                if c in "369":
                    formatted_dr += f"<span style='color:red;font-weight:bold'>{c}</span>"
                elif c == "-":
                    formatted_dr += "-"
                else:
                    formatted_dr += c
            
            st.markdown(f"**Digital Root Pattern**: {formatted_dr}", unsafe_allow_html=True)
            
            # Create tabs for different visualizations
            viz_tabs = st.tabs(["Linear Visualization", "Polar Visualization", "Metrics", "Detailed Analysis"])
            
            with viz_tabs[0]:
                st.markdown("### Linear Sequence Visualization")
                linear_fig = generate_sequence_visualization(sequence_input, "Digital Root Pattern Analysis")
                st.plotly_chart(linear_fig, use_container_width=True)
                
                # Explanation
                st.markdown("""
                This visualization shows the digital root values for each segment of your sequence.
                Tesla nodes (3, 6, 9) are highlighted in red. Gateway and limerick patterns are
                highlighted with colored backgrounds when present.
                """)
            
            with viz_tabs[1]:
                st.markdown("### Polar Sequence Visualization")
                polar_fig = generate_polar_visualization(sequence_input, "Circular Pattern Analysis")
                st.plotly_chart(polar_fig, use_container_width=True)
                
                # Explanation
                st.markdown("""
                This circular visualization shows how the digital root values distribute around a circle.
                This can reveal rotational symmetry and resonance patterns that might not be obvious
                in a linear representation.
                """)
            
            with viz_tabs[2]:
                st.markdown("### Key Metrics")
                
                # Generate metrics
                metrics = generate_metrics_display(analysis)
                
                # Display metrics
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric(
                        "Harmonic Resonance", 
                        metrics["Harmonic Resonance"]["value"],
                        metrics["Harmonic Resonance"]["delta"]
                    )
                    st.metric(
                        "Tesla Node Density", 
                        metrics["Tesla Node Density"]["value"],
                        metrics["Tesla Node Density"]["delta"]
                    )
                
                with col2:
                    st.metric(
                        "Symmetry Score", 
                        metrics["Symmetry Score"]["value"],
                        metrics["Symmetry Score"]["delta"]
                    )
                    st.metric(
                        "Gateway Patterns", 
                        metrics["Gateway Patterns"]["value"],
                        metrics["Gateway Patterns"]["delta"]
                    )
                
                with col3:
                    st.metric(
                        "Limerick Structures", 
                        metrics["Limerick Structures"]["value"],
                        metrics["Limerick Structures"]["delta"]
                    )
                    st.metric(
                        "Overall DR", 
                        str(analysis["full_dr"]),
                        "Tesla Node" if is_tesla_node(analysis["full_dr"]) else ""
                    )
                
                # Metrics explanation
                with st.expander("Metrics Explanation"):
                    st.markdown("""
                    **Harmonic Resonance**: Overall score measuring the sequence's potential for energy efficiency and
                    resonance. Higher is better, with 100% representing optimal configuration.
                    
                    **Tesla Node Density**: Proportion of segments that are Tesla nodes (3, 6, 9). Optimal is typically
                    around 0.33 (one-third of segments).
                    
                    **Symmetry Score**: Measures both positional and value symmetry. Higher scores indicate better
                    balanced configurations.
                    
                    **Gateway Patterns**: Number of potential dimensional gateway patterns detected (such as 8-8-1-8-8).
                    
                    **Limerick Structures**: Number of limerick patterns (5-5-3-5) detected.
                    
                    **Overall DR**: The digital root of the sum of all segments. Tesla nodes (3, 6, 9) indicate
                    higher efficiency.
                    """)
            
            with viz_tabs[3]:
                st.markdown("### Detailed Analysis")
                
                # Create a detailed table of segments and their digital roots
                segments = analysis["segments"]
                drs = analysis["segment_drs"]
                is_tesla = [dr in [3, 6, 9] for dr in drs]
                
                data = {
                    "Index": list(range(len(segments))),
                    "Segment": segments,
                    "Digital Root": drs,
                    "Tesla Node": ["✓" if t else "" for t in is_tesla]
                }
                
                df = pd.DataFrame(data)
                st.dataframe(df, use_container_width=True)
                
                # Additional pattern information
                st.markdown("### Pattern Detection")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**Detected Patterns:**")
                    patterns = []
                    
                    if analysis["is_palindromic"]:
                        patterns.append("✓ Palindromic structure")
                    
                    if analysis["has_gateway"]:
                        patterns.append(f"✓ Gateway pattern at positions {analysis['gateway_positions']}")
                    
                    if analysis["has_limerick"]:
                        patterns.append(f"✓ Limerick pattern at positions {analysis['limerick_positions']}")
                    
                    if analysis["tesla_count"] >= 3:
                        patterns.append(f"✓ Multiple Tesla nodes ({analysis['tesla_count']} found)")
                    
                    if analysis["nine_count"] >= 3:
                        patterns.append(f"✓ Control module potential ({analysis['nine_count']} nines found)")
                    
                    if is_tesla_node(analysis["full_dr"]):
                        patterns.append(f"✓ Tesla node overall sum (DR = {analysis['full_dr']})")
                    
                    if not patterns:
                        st.write("No significant patterns detected")
                    else:
                        for pattern in patterns:
                            st.write(pattern)
                
                with col2:
                    st.markdown("**Functional Assessment:**")
                    
                    # Determine potential functions based on patterns
                    harmonic = analysis["harmonic_resonance"]
                    
                    if harmonic >= 90:
                        st.success("Exceptional harmonic configuration (90%+)")
                        st.write("Potential for high-efficiency energy transmission")
                    elif harmonic >= 75:
                        st.success("Strong harmonic configuration (75%+)")
                        st.write("Good potential for stable resonance")
                    elif harmonic >= 60:
                        st.info("Moderate harmonic configuration (60%+)")
                        st.write("Functional but not optimal resonance")
                    else:
                        st.warning("Limited harmonic configuration (<60%)")
                        st.write("May benefit from structural improvements")
                    
                    # Specific functions based on patterns
                    if analysis["has_gateway"]:
                        st.write("✓ Dimensional gateway potential")
                    
                    if analysis["tesla_count"] / len(drs) >= 0.4:
                        st.write("✓ High Tesla density (good for amplification)")
                    
                    if analysis["is_palindromic"]:
                        st.write("✓ Bidirectional energy flow capability")
                
                # Integration recommendation
                st.markdown("### Recommended Integration")
                
                # Determine where this sequence might be most useful
                if analysis["harmonic_resonance"] >= 70:
                    if analysis["has_gateway"]:
                        st.info("This sequence shows strong gateway properties and could be integrated as a dimensional portal component.")
                    elif analysis["tesla_count"] / len(drs) >= 0.4:
                        st.info("This sequence has high Tesla node density and would work well as an amplification circuit.")
                    elif analysis["is_palindromic"]:
                        st.info("This palindromic sequence would function effectively as a bidirectional resonance component.")
                    else:
                        st.info("This sequence has good harmonic properties and could function as a general resonance component.")
                else:
                    st.warning("This sequence shows moderate potential but might benefit from refinement before integration.")

def custom_sequence_analyzer_tab():
    """Entry point function for the tab."""
    render_custom_sequence_analyzer_tab()