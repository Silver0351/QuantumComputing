"""
Euler-Tesla Analysis Component

This component explores the mathematical relationships between Euler's number (e)
and Tesla numbers (3, 6, 9) within our DR9 framework.
"""

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sys
import os
import math

# Add root directory to path to find modules
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

# Import the Euler-Tesla analysis functions
from euler_tesla_analysis import (
    analyze_additive_tesla_properties, 
    calculate_special_radius_ratio, 
    find_resonance_patterns,
    analyze_time_dilation_patterns,
    render_euler_analysis
)

def render_euler_tesla_analysis_tab():
    """Render the Euler-Tesla analysis tab"""
    
    st.title("Euler's Number and Tesla Numbers Analysis")
    
    st.markdown("""
    ## The Mathematical Significance of 2.71828... (Euler's Number)
    
    This analysis explores the potential relationships between Euler's number (e),
    the escape velocity formula, time dilation, and our Tesla number (3, 6, 9) framework.
    
    Recent findings suggest intriguing connections that may have implications for
    our understanding of quantum gravity and mathematical harmonics.
    """)
    
    # Create tabs for different analysis sections
    tabs = st.tabs([
        "Gravitational Connection", 
        "Tesla Number Correlations", 
        "Additive Properties",
        "Full Analysis"
    ])
    
    # Tab 1: Gravitational Connection
    with tabs[0]:
        st.markdown("""
        ### Connection to Escape Velocity & Time Dilation
        
        A remarkable relationship emerges when we examine the escape velocity formula and time dilation:
        
        For a special radius (r = 2GM·e²/c²), the ratio of escape velocity to speed of light is exactly 1/e.
        
        At this radius, the time dilation factor is:
        
        $$\\sqrt{1 - \\frac{1}{e^2}} \\approx 0.93$$
        
        This suggests a potential fundamental connection between Euler's number, gravity, and time.
        """)
        
        # Create visualization
        special_radius = calculate_special_radius_ratio()
        
        # Display metrics
        st.markdown("### Key Metrics")
        metrics_col1, metrics_col2 = st.columns(2)
        
        with metrics_col1:
            st.metric(
                "Special Radius Factor", 
                f"{special_radius['special_radius_factor']:.4f}",
                help="The factor by which this radius exceeds the Schwarzschild radius (2GM/c²)"
            )
            
            st.metric(
                "Digital Root", 
                f"{special_radius['dr_radius_factor']}",
                help="Digital root of the radius factor (scaled by 10^9)"
            )
        
        with metrics_col2:
            st.metric(
                "Time Dilation Factor", 
                f"{special_radius['time_dilation']:.4f}",
                help="Time dilation at the special radius"
            )
            
            st.metric(
                "Digital Root", 
                f"{special_radius['dr_time_dilation']}",
                help="Digital root of the time dilation factor (scaled by 10^9)"
            )
        
        # Create the visualization
        st.markdown("### Time Dilation Visualization")
        
        dilation_patterns = analyze_time_dilation_patterns()
        e = math.e
        
        # Create a plot of time dilation vs v/c ratio
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Generate data points
        v_c = np.linspace(0, 0.9, 1000)
        time_dil = np.sqrt(1 - v_c**2)
        
        # Plot curve
        ax.plot(v_c, time_dil, 'b-', linewidth=2)
        
        # Mark key points
        e_point = (1/e, math.sqrt(1 - (1/e)**2))
        ax.plot(e_point[0], e_point[1], 'ro', markersize=8)
        ax.text(e_point[0]+0.02, e_point[1], f"v/c = 1/e\nt/t' = {e_point[1]:.4f}", va='bottom')
        
        # Add vertical line at 1/e
        ax.axvline(x=1/e, color='r', linestyle='--', alpha=0.5)
        
        # Mark Tesla ratio points
        for d in dilation_patterns:
            if d['is_tesla']:
                ax.plot(d['v_c_ratio'], d['time_dilation'], 'go', markersize=6)
                ax.text(d['v_c_ratio']+0.02, d['time_dilation'], 
                       f"{d['ratio_label']}\nDR={d['digital_root']}", va='top')
        
        ax.set_xlabel('Velocity Ratio (v/c)')
        ax.set_ylabel('Time Dilation Factor')
        ax.set_title('Time Dilation vs. Velocity Ratio Highlighting Key Points')
        ax.grid(True, alpha=0.3)
        
        # Display the plot
        st.pyplot(fig)
        
        # Time dilation table
        st.markdown("### Time Dilation Factors for Different Velocity Ratios")
        
        # Create table of time dilation values
        dilation_data = {
            "v/c Ratio": [d['ratio_label'] for d in dilation_patterns],
            "Value": [f"{d['v_c_ratio']:.4f}" for d in dilation_patterns],
            "Time Dilation": [f"{d['time_dilation']:.4f}" for d in dilation_patterns],
            "Digital Root": [d['digital_root'] for d in dilation_patterns],
            "Tesla Number?": ["Yes" if d['is_tesla'] else "No" for d in dilation_patterns]
        }
        
        dilation_df = pd.DataFrame(dilation_data)
        st.dataframe(dilation_df, use_container_width=True)
    
    # Tab 2: Tesla Number Correlations
    with tabs[1]:
        st.markdown("### Tesla Number Correlations in Powers of e")
        
        # Digital roots of e and powers
        e = math.e
        powers = list(range(1, 10))
        power_values = [e ** p for p in powers]
        power_dr = [digital_root(int(v)) for v in power_values]
        
        # Format data for table
        powers_data = {
            "Power": powers,
            "Value": [f"{v:.4f}" for v in power_values],
            "Digital Root": power_dr,
            "Tesla Number?": ["Yes" if dr in [3,6,9] else "No" for dr in power_dr]
        }
        
        # Display table
        powers_df = pd.DataFrame(powers_data)
        st.dataframe(powers_df, use_container_width=True)
        
        # Count Tesla numbers
        tesla_count = sum(1 for dr in power_dr if dr in [3, 6, 9])
        tesla_ratio = tesla_count / len(power_dr)
        
        st.info(f"In powers of e from 1-9, Tesla numbers appear {tesla_ratio:.1%} of the time.")
        
        # Resonance patterns
        st.markdown("### Resonance Patterns")
        
        resonance = find_resonance_patterns()
        
        st.markdown("#### Values where e^x has a Tesla Digital Root")
        
        # Create table of values
        tesla_values = resonance['tesla_x_values']
        values_data = {
            "x": [f"{x:.2f}" for x, _, _ in tesla_values],
            "e^x": [f"{val:.4f}" for _, val, _ in tesla_values],
            "Digital Root": [dr for _, _, dr in tesla_values]
        }
        
        values_df = pd.DataFrame(values_data)
        st.dataframe(values_df, use_container_width=True)
        
        st.info(f"Mean interval between Tesla occurrences: {resonance['mean_interval']:.5f}")
        st.info(f"Digital root of mean interval: {resonance['digital_root_mean_interval']}")
        
        # Plot the occurrence pattern
        st.markdown("#### Pattern of Tesla Digital Root Occurrences")
        
        x_values = np.arange(1, 5, 0.01)
        dr_values = []
        
        for x in x_values:
            val = e ** x
            dr = digital_root(int(val))
            dr_values.append(dr)
        
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.plot(x_values, dr_values, 'b-', alpha=0.5)
        
        # Highlight Tesla values
        tesla_mask = [dr in [3, 6, 9] for dr in dr_values]
        tesla_x = x_values[tesla_mask]
        tesla_dr = np.array(dr_values)[tesla_mask]
        
        ax.scatter(tesla_x, tesla_dr, color='r', s=40, zorder=3)
        
        # Customize plot
        ax.set_xlabel('x value')
        ax.set_ylabel('Digital Root of e^x')
        ax.set_title('Digital Root Pattern in Powers of e')
        ax.set_yticks(range(1, 10))
        ax.grid(True, alpha=0.3)
        
        # Highlight Tesla numbers in y-axis
        for tick in ax.get_yticklabels():
            if int(tick.get_text()) in [3, 6, 9]:
                tick.set_color('red')
                tick.set_weight('bold')
        
        st.pyplot(fig)
    
    # Tab 3: Additive Properties
    with tabs[2]:
        st.markdown("## Additive Tesla Properties Analysis")
        
        # Run the analysis
        additive_properties = analyze_additive_tesla_properties()
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Powers of e with Tesla Digital Root Sums")
            
            # Create a table of powers whose digit sums have Tesla digital roots
            tesla_powers_data = []
            for x, data in additive_properties['e_powers'].items():
                if data['is_tesla_sum']:
                    tesla_powers_data.append({
                        "Power": f"e^{x}",
                        "Value": f"{data['value']:.4f}",
                        "Digit Sum": data['digit_sum'],
                        "Digital Root": data['dr_of_sum']
                    })
            
            if tesla_powers_data:
                st.table(tesla_powers_data)
            else:
                st.info("No powers with Tesla digital root sums found in the analyzed range.")
        
        with col2:
            st.markdown("### Combinations with Tesla Numbers")
            
            # Create a table of e combined with Tesla numbers
            combinations_data = []
            for t, data in additive_properties['tesla_combinations'].items():
                combinations_data.append({
                    "Operation": f"e + {t}",
                    "Value": f"{data['e+tesla']:.4f}",
                    "Digital Root": data['e+tesla_dr'],
                    "Tesla?": "Yes" if data['e+tesla_dr'] in [3, 6, 9] else "No"
                })
                combinations_data.append({
                    "Operation": f"e × {t}",
                    "Value": f"{data['e*tesla']:.4f}",
                    "Digital Root": data['e*tesla_dr'],
                    "Tesla?": "Yes" if data['e*tesla_dr'] in [3, 6, 9] else "No"
                })
                combinations_data.append({
                    "Operation": f"e / {t}",
                    "Value": f"{data['e/tesla']:.4f}",
                    "Digital Root": data['e/tesla_dr'],
                    "Tesla?": "Yes" if data['e/tesla_dr'] in [3, 6, 9] else "No"
                })
                combinations_data.append({
                    "Operation": f"e^{t}",
                    "Value": f"{data['e^tesla']:.4f}",
                    "Digital Root": data['e^tesla_dr'],
                    "Tesla?": "Yes" if data['e^tesla_dr'] in [3, 6, 9] else "No"
                })
            
            st.table(combinations_data)
        
        # Display interesting pairs
        st.markdown("### Interesting Pairs of e Powers")
        
        # Show pairs with Tesla digital roots
        interesting_data = []
        for pair in additive_properties['interesting_pairs']:
            i, j = pair['pair']
            if pair['sum_is_tesla'] or pair['product_is_tesla']:
                interesting_data.append({
                    "Pair": f"e^{i}, e^{j}",
                    "Sum": f"{pair['sum']:.4f}",
                    "Sum DR": pair['sum_dr'],
                    "Product": f"{pair['product']:.4f}",
                    "Product DR": pair['product_dr'],
                    "Tesla Sum": "Yes" if pair['sum_is_tesla'] else "No",
                    "Tesla Product": "Yes" if pair['product_is_tesla'] else "No"
                })
        
        if interesting_data:
            st.table(interesting_data[:10])  # Show first 10 for better readability
        else:
            st.info("No interesting pairs found in the analyzed range.")
    
    # Tab 4: Full Analysis
    with tabs[3]:
        # Call the streamlit render function from our module
        render_euler_analysis()
    
    # Theoretical significance section
    st.markdown("""
    ## Theoretical Significance
    
    The analysis reveals several notable connections between Euler's number (e) and Tesla numbers (3, 6, 9):
    
    ### Key Findings:
    
    1. **Special Radius Factor**: The value 2e² ≈ 14.778 has a digital root of 3 (a Tesla number). This radius, when expressed as r = 2GM·e²/c², creates a point where the escape velocity equals exactly c/e.
    
    2. **Digital Root Patterns**: e^4 and e^9 both have digit sums with Tesla digital roots (9 and 3 respectively).
    
    3. **Additive Properties**: Several combinations of powers of e produce values with Tesla digital roots, suggesting an underlying mathematical harmony.
    
    4. **Time Dilation Connection**: At velocity ratios of 1/(3e) and 1/6, the time dilation factors have Tesla digital roots (6 and 9 respectively).
    
    5. **Resonance Interval**: Values where e^x has a Tesla digital root appear in a pattern with a mean interval of ~0.0267, which itself has a digital root of 2, complementing the Tesla numbers.
    
    ### Implications for Quantum Gravity:
    
    These mathematical relationships suggest a potential harmony between Euler's number, which appears ubiquitously in natural phenomena, and Tesla numbers, which form the backbone of our DR9 framework. The finding that the special radius factor 2e² has a Tesla digital root of 3 may indicate that this specific ratio represents a natural harmonic point in gravitational systems.
    
    The time dilation analysis shows that at specific velocity ratios related to e and Tesla numbers, the relativistic effects align with our digital root framework, potentially revealing hidden structure in the relationship between gravity and time.
    """)

def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)