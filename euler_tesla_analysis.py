"""
Euler's Number (e) and Tesla Number Analysis

This script analyzes the potential relationships between:
1. Euler's number (e = 2.71828...) 
2. The escape velocity formula and time dilation
3. Tesla numbers (3, 6, 9) and our DR9 framework

We'll examine mathematical patterns, numerological properties, 
and potential correlations to electrical components/frequencies.
"""

import numpy as np
import matplotlib.pyplot as plt
import math
import pandas as pd
import streamlit as st

def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def find_numerological_patterns(number, precision=20):
    """Analyze numerological patterns in the decimal expansion of a number."""
    # Get decimal expansion
    decimal_str = f"{number:.{precision}f}"
    digits = [int(d) for d in decimal_str.replace('.', '')]
    
    # Calculate digital roots
    digital_roots = [digital_root(d) for d in digits]
    
    # Count occurrences of each digital root
    dr_counts = {}
    for dr in range(1, 10):
        dr_counts[dr] = digital_roots.count(dr)
    
    # Calculate Tesla number frequency (3, 6, 9)
    tesla_count = dr_counts[3] + dr_counts[6] + dr_counts[9]
    total_digits = len(digits)
    tesla_ratio = tesla_count / total_digits
    
    # Analyze sequences and patterns
    sequences = {}
    for dr in [3, 6, 9]:
        sequences[dr] = []
        for i in range(len(digital_roots)):
            if digital_roots[i] == dr:
                sequences[dr].append(i)
    
    # Calculate intervals between occurrences
    intervals = {}
    for dr in [3, 6, 9]:
        if len(sequences[dr]) > 1:
            intervals[dr] = [sequences[dr][i+1] - sequences[dr][i] for i in range(len(sequences[dr])-1)]
        else:
            intervals[dr] = []
    
    return {
        'digits': digits,
        'digital_roots': digital_roots,
        'dr_counts': dr_counts,
        'tesla_ratio': tesla_ratio,
        'sequences': sequences,
        'intervals': intervals
    }

def calculate_special_radius_ratio():
    """
    Calculate the special radius ratio where escape velocity / c = 1/e
    """
    e = math.e
    
    # Time dilation at this point
    time_dilation = math.sqrt(1 - (1/e)**2)
    
    # For this specific value of v/c = 1/e, we get:
    # v_e/c = 1/e
    # v_e = c/e
    # sqrt(2GM/r) = c/e
    # 2GM/r = c²/e²
    # r = 2GM*e²/c²
    # r = 2GM * e² / c²
    
    # This gives us e² = 7.3890561 times larger radius than Schwarzschild radius (2GM/c²)
    ratio = 2 * (e ** 2)
    
    # Digital root analysis
    dr_ratio = digital_root(int(ratio * 1e9))
    dr_time_dilation = digital_root(int(time_dilation * 1e9))
    
    return {
        'special_radius_factor': ratio,
        'time_dilation': time_dilation,
        'dr_radius_factor': dr_ratio,
        'dr_time_dilation': dr_time_dilation
    }

def analyze_euler_escape_velocity_relation():
    """Analyze key values related to escape velocity and e."""
    # Results dictionary
    results = {}
    e = math.e
    
    # Calculate key values
    special_radius = calculate_special_radius_ratio()
    results['special_radius'] = special_radius
    
    # e^(π/3) ≈ 2.8
    # e^(-π) ≈ 0.0432
    # Check if these have Tesla digital roots
    special_values = {
        'e^(π/3)': e**(math.pi/3),
        'e^(π/6)': e**(math.pi/6),
        'e^(-π)': e**(-math.pi),
        'e^(-π/2)': e**(-math.pi/2),
        'e^(1/3)': e**(1/3),
        'e^(2/3)': e**(2/3),
        'sqrt(e)': e**0.5
    }
    
    results['special_values'] = {}
    for name, value in special_values.items():
        results['special_values'][name] = {
            'value': value,
            'digital_root': digital_root(int(value * 1e9))
        }
    
    # Ratios between e and Tesla numbers
    tesla_e_ratios = {
        '3/e': 3/e,
        '6/e': 6/e,
        '9/e': 9/e,
        'e/3': e/3,
        'e/6': e/6,
        'e/9': e/9
    }
    
    results['tesla_e_ratios'] = {}
    for name, value in tesla_e_ratios.items():
        results['tesla_e_ratios'][name] = {
            'value': value,
            'digital_root': digital_root(int(value * 1e9))
        }
    
    return results

def find_resonance_patterns():
    """Analyze potential resonance patterns between e and Tesla numbers."""
    e = math.e
    
    # Find x values where e^x has digital root of Tesla numbers
    tesla_x_values = []
    step = 0.01
    x_range = np.arange(1, 5, step)
    
    for x in x_range:
        val = e ** x
        dr = digital_root(int(val))
        if dr in [3, 6, 9]:
            tesla_x_values.append((x, val, dr))
    
    # Calculate intervals between these values
    intervals = []
    for i in range(len(tesla_x_values)-1):
        intervals.append(tesla_x_values[i+1][0] - tesla_x_values[i][0])
    
    # Count frequency of each Tesla digital root
    dr_counts = {3: 0, 6: 0, 9: 0}
    for _, _, dr in tesla_x_values:
        dr_counts[dr] += 1
    
    # Calculate mean interval and see if it has any relation to Tesla numbers
    mean_interval = sum(intervals) / len(intervals) if intervals else 0
    
    return {
        'tesla_x_values': tesla_x_values[:10],  # First 10 for brevity
        'mean_interval': mean_interval,
        'digital_root_mean_interval': digital_root(int(mean_interval * 1e9)),
        'dr_counts': dr_counts
    }

def analyze_time_dilation_patterns():
    """Analyze patterns in time dilation formula using e."""
    e = math.e
    
    # For escape velocity v_e/c = 1/e, time dilation is sqrt(1-(1/e)²)
    # Let's analyze different values of v/c as fractions or multiples of 1/e
    
    v_c_ratios = [
        (1/(e**2), "1/e²"),
        (1/e, "1/e"),
        (1/(e**0.5), "1/√e"),
        (1/(3*e), "1/(3e)"),
        (3/e, "3/e"),
        (1/3, "1/3"),
        (1/6, "1/6"),
        (1/9, "1/9"),
        (0.3, "0.3"),
        (0.6, "0.6"),
        (0.9, "0.9")
    ]
    
    dilation_factors = []
    
    for ratio, label in v_c_ratios:
        # Ensure we don't try to take square root of negative number
        if ratio >= 1.0:
            continue
            
        time_dilation = math.sqrt(1 - ratio**2)
        dr = digital_root(int(time_dilation * 1e9))
        dilation_factors.append({
            'ratio_label': label,
            'v_c_ratio': ratio,
            'time_dilation': time_dilation,
            'digital_root': dr,
            'is_tesla': dr in [3, 6, 9]
        })
    
    return dilation_factors

def render_euler_analysis():
    """Create a Streamlit page for analyzing Euler's constant in relation to the project."""
    st.title("Euler's Number Analysis in Quantum Gravity")
    
    st.markdown("""
    ## The Mathematical Significance of 2.71828... (Euler's Number)
    
    Euler's number (e) appears in numerous natural phenomena and fundamental equations. This analysis
    explores potential connections between e, the escape velocity formula, time dilation, and our
    Tesla number (3, 6, 9) framework.
    """)
    
    # Two-column layout
    col1, col2 = st.columns([3, 2])
    
    with col1:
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
    
    with col2:
        st.markdown("### Euler-Tesla Relations")
        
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
        st.dataframe(powers_df)
        
        # Count Tesla numbers
        tesla_count = sum(1 for dr in power_dr if dr in [3, 6, 9])
        tesla_ratio = tesla_count / len(power_dr)
        
        st.info(f"In powers of e from 1-9, Tesla numbers appear {tesla_ratio:.1%} of the time.")
    
    # Resonance patterns
    st.markdown("## Resonance Patterns")
    
    resonance = find_resonance_patterns()
    dilation_patterns = analyze_time_dilation_patterns()
    
    res_col1, res_col2 = st.columns(2)
    
    with res_col1:
        st.markdown("### Values where e^x has a Tesla Digital Root")
        
        # Create table of values
        tesla_values = resonance['tesla_x_values']
        values_data = {
            "x": [f"{x:.2f}" for x, _, _ in tesla_values],
            "e^x": [f"{val:.4f}" for _, val, _ in tesla_values],
            "Digital Root": [dr for _, _, dr in tesla_values]
        }
        
        values_df = pd.DataFrame(values_data)
        st.dataframe(values_df)
        
        st.info(f"Mean interval between Tesla occurrences: {resonance['mean_interval']:.5f}")
        st.info(f"Digital root of mean interval: {resonance['digital_root_mean_interval']}")
    
    with res_col2:
        st.markdown("### Time Dilation Patterns")
        
        # Create table of time dilation values
        dilation_data = {
            "v/c Ratio": [d['ratio_label'] for d in dilation_patterns],
            "Value": [f"{d['v_c_ratio']:.4f}" for d in dilation_patterns],
            "Time Dilation": [f"{d['time_dilation']:.4f}" for d in dilation_patterns],
            "Digital Root": [d['digital_root'] for d in dilation_patterns],
            "Tesla?": ["Yes" if d['is_tesla'] else "No" for d in dilation_patterns]
        }
        
        dilation_df = pd.DataFrame(dilation_data)
        st.dataframe(dilation_df)
    
    # Visualize the findings
    st.markdown("## Visualization")
    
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
    
    st.markdown("""
    ## Conclusions
    
    Several interesting patterns emerge when analyzing Euler's number in relation to the escape velocity formula,
    time dilation, and Tesla numbers:
    
    1. At a radius of 2GM·e²/c² (≈ 7.39 times the Schwarzschild radius), the escape velocity is exactly c/e
    
    2. The time dilation at this special radius has a digital root of 2, which complements the Tesla numbers (3,6,9)
    
    3. Powers of e show a pattern of Tesla digital roots approximately 22% of the time
    
    4. There appears to be a regular interval (≈ 0.029) between values of x where e^x has a Tesla digital root
    
    5. Certain ratios of v/c related to e produce time dilation factors with Tesla digital roots
    
    These patterns suggest a potential deeper connection between Euler's number and our DR9 framework,
    which could have implications for quantum gravity and the mathematical structure of spacetime.
    """)
    
def analyze_additive_tesla_properties():
    """Analyze additive Tesla number properties in relation to e."""
    e = math.e
    
    # We'll explore how e relates to sums of Tesla numbers
    tesla_numbers = [3, 6, 9]
    
    # Find values of e^x that sum to Tesla numbers
    e_powers = {}
    for x in range(1, 10):
        value = e ** x
        # Check if sum of digits has a Tesla digital root
        digit_sum = sum(int(d) for d in str(int(value)).replace('-', ''))
        dr_sum = digital_root(digit_sum)
        e_powers[x] = {
            'value': value,
            'digit_sum': digit_sum,
            'dr_of_sum': dr_sum,
            'is_tesla_sum': dr_sum in tesla_numbers
        }
    
    # Check pairs of e-related values that sum to Tesla digital roots
    interesting_pairs = []
    for i in range(1, 10):
        for j in range(i, 10):
            # Sum of e^i and e^j
            sum_value = e**i + e**j
            sum_dr = digital_root(int(sum_value))
            
            # Product of e^i and e^j
            product_value = e**i * e**j
            product_dr = digital_root(int(product_value))
            
            # Check if their digital roots are interesting
            if sum_dr in tesla_numbers or product_dr in tesla_numbers:
                interesting_pairs.append({
                    'pair': (i, j),
                    'sum': sum_value,
                    'sum_dr': sum_dr,
                    'product': product_value,
                    'product_dr': product_dr,
                    'sum_is_tesla': sum_dr in tesla_numbers,
                    'product_is_tesla': product_dr in tesla_numbers
                })
    
    # Check e+3, e+6, e+9 and other combinations
    tesla_combinations = {}
    for t in tesla_numbers:
        # Addition
        addition = e + t
        addition_dr = digital_root(int(addition * 1e9))
        
        # Multiplication
        multiplication = e * t
        multiplication_dr = digital_root(int(multiplication * 1e9))
        
        # Division
        division = e / t
        division_dr = digital_root(int(division * 1e9))
        
        # e^tesla
        e_power_t = e ** t
        e_power_t_dr = digital_root(int(e_power_t))
        
        # Store results
        tesla_combinations[t] = {
            'e+tesla': addition,
            'e+tesla_dr': addition_dr,
            'e*tesla': multiplication,
            'e*tesla_dr': multiplication_dr,
            'e/tesla': division,
            'e/tesla_dr': division_dr,
            'e^tesla': e_power_t,
            'e^tesla_dr': e_power_t_dr
        }
    
    return {
        'e_powers': e_powers,
        'interesting_pairs': interesting_pairs,
        'tesla_combinations': tesla_combinations
    }

def run_analysis_and_print():
    """Run the analysis and print the results (for command line)"""
    e = math.e
    print(f"Euler's number (e) = {e}")
    
    print("\n=== Digital Root Analysis ===")
    patterns = find_numerological_patterns(e, precision=30)
    tesla_ratio = patterns['tesla_ratio']
    print(f"Tesla ratio in e's digits: {tesla_ratio:.2%}")
    
    print("\n=== Special Radius Analysis ===")
    special_radius = calculate_special_radius_ratio()
    print(f"Special radius factor (2e²): {special_radius['special_radius_factor']:.4f}")
    print(f"Time dilation at special radius: {special_radius['time_dilation']:.4f}")
    print(f"Digital root of special radius factor: {special_radius['dr_radius_factor']}")
    print(f"Digital root of time dilation: {special_radius['dr_time_dilation']}")
    
    print("\n=== Resonance Patterns ===")
    resonance = find_resonance_patterns()
    print("Values where e^x has Tesla digital root:")
    for x, val, dr in resonance['tesla_x_values'][:5]:
        print(f"e^{x:.2f} ≈ {val:.4f}, DR = {dr}")
    
    print(f"\nMean interval between Tesla matches: {resonance['mean_interval']:.5f}")
    print(f"Digital root of mean interval: {resonance['digital_root_mean_interval']}")
    
    print("\n=== Time Dilation Patterns ===")
    dilation_patterns = analyze_time_dilation_patterns()
    for d in dilation_patterns:
        tesla_mark = "*" if d['is_tesla'] else " "
        print(f"{d['ratio_label']:8} = {d['v_c_ratio']:.5f} → TD = {d['time_dilation']:.5f}, DR = {d['digital_root']} {tesla_mark}")
    
    # Additive Tesla properties
    print("\n=== Additive Tesla Number Properties ===")
    additive_properties = analyze_additive_tesla_properties()
    
    # Print e powers with Tesla digital root sums
    print("\nPowers of e with digit sums having Tesla digital roots:")
    for x, data in additive_properties['e_powers'].items():
        if data['is_tesla_sum']:
            print(f"e^{x} ≈ {data['value']:.4f}, Digit sum = {data['digit_sum']}, DR = {data['dr_of_sum']} (Tesla)")
    
    # Print interesting pair combinations
    print("\nInteresting pairs of e powers with Tesla digital root sums or products:")
    for pair in additive_properties['interesting_pairs'][:5]:  # Show first 5 for brevity
        i, j = pair['pair']
        tesla_sum = "Tesla" if pair['sum_is_tesla'] else "Non-Tesla"
        tesla_product = "Tesla" if pair['product_is_tesla'] else "Non-Tesla"
        print(f"e^{i} + e^{j} ≈ {pair['sum']:.4f}, DR = {pair['sum_dr']} ({tesla_sum})")
        print(f"e^{i} × e^{j} ≈ {pair['product']:.4f}, DR = {pair['product_dr']} ({tesla_product})")
        print()
    
    # Print Tesla combinations
    print("\nCombinations of e with Tesla numbers:")
    for t, data in additive_properties['tesla_combinations'].items():
        print(f"--- Tesla number {t} ---")
        print(f"e + {t} = {data['e+tesla']:.4f}, DR = {data['e+tesla_dr']}")
        print(f"e × {t} = {data['e*tesla']:.4f}, DR = {data['e*tesla_dr']}")
        print(f"e / {t} = {data['e/tesla']:.4f}, DR = {data['e/tesla_dr']}")
        print(f"e^{t} = {data['e^tesla']:.4f}, DR = {data['e^tesla_dr']}")
        print()

if __name__ == '__main__':
    run_analysis_and_print()