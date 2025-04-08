"""
Wow Signal Analysis Component

This module analyzes the 1977 Wow signal against our quantum harmonic framework
to identify mathematical alignments, pattern resonances, and potential applications
within our system for signal processing and communication.

The component includes advanced analysis of spectral transitions using the
tennis racket theorem framework to explore possible energy oscillation mechanisms
between hydrogen line frequencies and other spectral states.
"""

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import math
from scipy import signal, integrate
import sympy as sp

# Mathematical constants
PHI = (1 + 5 ** 0.5) / 2  # Golden ratio
SQRT_3 = 3 ** 0.5
SQRT_5 = 5 ** 0.5

# Wow signal constants
WOW_FREQ_MHZ = 1420.4556  # Hydrogen line frequency in MHz
WOW_DURATION_SEC = 72  # Signal duration in seconds
WOW_CHARS = "6EQUJ5"  # Signal strength representation
WOW_ASCII = [54, 69, 81, 85, 74, 53]  # ASCII values of WOW_CHARS
WOW_DIGITAL_ROOTS = [9, 6, 9, 4, 2, 8]  # Digital roots of WOW_ASCII

# Our system constants
SYSTEM_BASE_FREQ = [3, 6, 9]  # Core frequencies in Tesla's 369 system
BASE_SYSTEMS = [3, 6, 9, 11, 12]  # Key numerical bases in our system

# Physics constants
HYDROGEN_LINE_MHZ = 1420.4058  # Hydrogen line (21 cm) precisely at 1420.4058 MHz
PLANCK_CONSTANT = 6.62607015e-34  # Planck constant in J⋅s
SPEED_OF_LIGHT = 299792458  # Speed of light in m/s

def digital_root(n):
    """Calculate the digital root of a number by summing its digits until a single digit remains"""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def generate_wow_signal_pattern(duration=WOW_DURATION_SEC, sample_rate=1000):
    """Generate a simulated Wow signal intensity pattern based on the recorded characteristics"""
    t = np.linspace(0, duration, int(duration * sample_rate))
    
    # Create bell curve intensity pattern using the 6EQUJ5 sequence
    # Map the characters to relative intensities based on their position in the alphanumeric scale
    # 6=6, E=14, Q=17, U=21, J=10, 5=5 (on a 0-35 scale)
    intensities = [6/35, 14/35, 17/35, 21/35, 10/35, 5/35]  
    segment_duration = duration / len(intensities)
    
    signal_pattern = np.zeros_like(t)
    for i, intensity in enumerate(intensities):
        # Create a gaussian pulse for each segment
        center = i * segment_duration + segment_duration / 2
        width = segment_duration / 5  # Width of the gaussian
        gaussian = intensity * np.exp(-((t - center) ** 2) / (2 * width ** 2))
        signal_pattern += gaussian
    
    # Normalize
    signal_pattern = signal_pattern / np.max(signal_pattern)
    
    return t, signal_pattern

def analyze_wow_in_base_n(base):
    """Analyze the Wow signal pattern in different numerical bases"""
    results = []
    
    # Convert the intensity values (6,14,17,21,10,5) to the specified base
    intensities = [6, 14, 17, 21, 10, 5]
    for i, val in enumerate(intensities):
        # Convert to base-n representation
        base_n_rep = np.base_repr(val, base=base)
        
        # Calculate digital root in this base
        digits_sum = sum(int(digit, base=base) for digit in base_n_rep)
        
        # Get modulo with respect to this base
        mod_base = val % base
        
        results.append({
            'Original': WOW_CHARS[i],
            'Decimal': val, 
            f'Base-{base}': base_n_rep,
            f'Sum in Base-{base}': digits_sum,
            f'Mod {base}': mod_base
        })
    
    return pd.DataFrame(results)

def calculate_harmonic_ratios():
    """Calculate harmonic ratios between the Wow frequency and our system frequencies"""
    ratios = []
    
    # Core Tesla 369 frequencies (multiplied to reach radio spectrum)
    tesla_freqs = [3e8, 6e8, 9e8]  # In Hz
    
    # Convert Wow frequency to Hz
    wow_freq_hz = WOW_FREQ_MHZ * 1e6
    
    # Calculate ratios
    for freq in tesla_freqs:
        ratio = wow_freq_hz / freq
        nearest_simple_ratio = find_nearest_simple_ratio(ratio, max_denominator=12)
        ratios.append({
            'Tesla Freq (Hz)': freq,
            'Ratio to Wow': ratio,
            'Nearest Musical Ratio': nearest_simple_ratio,
            'Frequency Alignment': f"{(1 - abs(ratio - nearest_simple_ratio[0]/nearest_simple_ratio[1])) * 100:.4f}%"
        })
    
    # Calculate relationship to golden ratio (Phi)
    phi_relation = wow_freq_hz / (PHI * 1e9)
    ratios.append({
        'Tesla Freq (Hz)': f"Φ × 10^9",
        'Ratio to Wow': phi_relation,
        'Nearest Musical Ratio': find_nearest_simple_ratio(phi_relation, max_denominator=12),
        'Frequency Alignment': f"{(1 - abs(phi_relation - (PHI * 1e9)/(PHI * 1e9))) * 100:.4f}%"
    })
    
    return pd.DataFrame(ratios)

def find_nearest_simple_ratio(decimal_value, max_denominator=12):
    """Find the nearest simple ratio (musical interval) to a decimal value"""
    best_ratio = (1, 1)
    best_diff = float('inf')
    
    for denominator in range(1, max_denominator + 1):
        numerator = round(decimal_value * denominator)
        if numerator > 0:
            ratio_value = numerator / denominator
            diff = abs(decimal_value - ratio_value)
            
            if diff < best_diff:
                best_diff = diff
                best_ratio = (numerator, denominator)
    
    return best_ratio

def analyze_in_base11():
    """Analyze the Wow signal characteristics in base-11 system"""
    results = []
    
    # Analyze frequency
    freq_div_11 = WOW_FREQ_MHZ / 11
    freq_mod_11 = WOW_FREQ_MHZ % 11
    
    results.append({
        'Parameter': 'Frequency (MHz)',
        'Value': WOW_FREQ_MHZ,
        'Divided by 11': freq_div_11,
        'Modulo 11': freq_mod_11,
        'Digital Root': digital_root(int(WOW_FREQ_MHZ))
    })
    
    # Analyze duration
    dur_div_11 = WOW_DURATION_SEC / 11
    dur_mod_11 = WOW_DURATION_SEC % 11
    
    results.append({
        'Parameter': 'Duration (sec)',
        'Value': WOW_DURATION_SEC,
        'Divided by 11': dur_div_11,
        'Modulo 11': dur_mod_11,
        'Digital Root': digital_root(WOW_DURATION_SEC)
    })
    
    # Analyze the sum of intensity values
    intensity_sum = sum([6, 14, 17, 21, 10, 5])
    sum_div_11 = intensity_sum / 11
    sum_mod_11 = intensity_sum % 11
    
    results.append({
        'Parameter': 'Intensity Sum',
        'Value': intensity_sum,
        'Divided by 11': sum_div_11,
        'Modulo 11': sum_mod_11,
        'Digital Root': digital_root(intensity_sum)
    })
    
    return pd.DataFrame(results)

def analyze_tesla_369_patterns():
    """Analyze the Wow signal for patterns relating to Tesla's 369 system"""
    # Extract digital roots and analyze patterns
    digit_roots = WOW_DIGITAL_ROOTS
    
    # Check for 3-6-9 occurrences
    occurrences = {
        '3': digit_roots.count(3),
        '6': digit_roots.count(6),
        '9': digit_roots.count(9),
        'Total 369': digit_roots.count(3) + digit_roots.count(6) + digit_roots.count(9)
    }
    
    # Calculate percentage of 3-6-9 in the pattern
    tesla_percentage = (occurrences['Total 369'] / len(digit_roots)) * 100
    
    # Look for the 3-6-9-6-3 pattern or parts of it
    pattern_369 = [3,6,9]
    pattern_3693 = [3,6,9,3]
    pattern_36963 = [3,6,9,6,3]
    
    # Check if these patterns appear in the digital roots (allowing for circular pattern)
    extended_roots = digit_roots + digit_roots  # Double to check for circular patterns
    
    # Function to check if pattern exists in the list
    def pattern_exists(pattern, sequence):
        for i in range(len(sequence) - len(pattern) + 1):
            if sequence[i:i+len(pattern)] == pattern:
                return True
        return False
    
    # Check for pattern existence
    pattern_369_exists = pattern_exists(pattern_369, extended_roots)
    pattern_3693_exists = pattern_exists(pattern_3693, extended_roots)
    pattern_36963_exists = pattern_exists(pattern_36963, extended_roots)
    
    # Instead of returning a DataFrame directly, we'll create a custom display
    return pattern_369_exists, pattern_3693_exists, pattern_36963_exists, tesla_percentage

def plot_wow_signal_intensity():
    """Plot the Wow signal intensity pattern and highlight key structures"""
    t, signal_pattern = generate_wow_signal_pattern()
    
    # Create the figure
    fig = go.Figure()
    
    # Add the main signal pattern
    fig.add_trace(go.Scatter(
        x=t,
        y=signal_pattern,
        mode='lines',
        name='Signal Intensity',
        line=dict(color='blue', width=2)
    ))
    
    # Add vertical lines marking the 6EQUJ5 characters
    char_positions = np.linspace(0, WOW_DURATION_SEC, len(WOW_CHARS) + 1)[:-1]  # Start of each character segment
    for i, pos in enumerate(char_positions):
        fig.add_shape(
            type="line",
            x0=pos, x1=pos,
            y0=0, y1=1,
            line=dict(color="red", width=1, dash="dash"),
        )
        fig.add_annotation(
            x=pos + WOW_DURATION_SEC/len(WOW_CHARS)/2,
            y=1.05,
            text=WOW_CHARS[i],
            showarrow=False,
            font=dict(size=14, color="red")
        )
    
    # Add digital roots
    for i, pos in enumerate(char_positions):
        fig.add_annotation(
            x=pos + WOW_DURATION_SEC/len(WOW_CHARS)/2,
            y=-0.05,
            text=f"DR: {WOW_DIGITAL_ROOTS[i]}",
            showarrow=False,
            font=dict(size=12, color="green")
        )
    
    # Update layout
    fig.update_layout(
        title='Wow Signal Intensity Pattern with Digital Root Analysis',
        xaxis_title='Time (seconds)',
        yaxis_title='Relative Intensity',
        height=500,
        yaxis=dict(range=[-0.1, 1.1]),
        showlegend=True
    )
    
    return fig

def plot_hexagram_mapping():
    """Create a visualization of the Wow signal pattern mapped onto a hexagram structure"""
    # Create a hexagram structure with 6 points
    angles = np.linspace(0, 2*np.pi, 6, endpoint=False)
    x = np.cos(angles)
    y = np.sin(angles)
    
    # Create figure
    fig = go.Figure()
    
    # Add hexagram outline
    fig.add_trace(go.Scatter(
        x=np.append(x, x[0]),
        y=np.append(y, y[0]),
        mode='lines',
        line=dict(color='gray', width=1),
        name='Hexagram'
    ))
    
    # Add digital roots at the corners
    for i in range(6):
        fig.add_trace(go.Scatter(
            x=[x[i]],
            y=[y[i]],
            mode='markers+text',
            marker=dict(size=15, color=['blue', 'green', 'red', 'purple', 'orange', 'teal'][i]),
            text=WOW_DIGITAL_ROOTS[i],
            textposition="middle center",
            textfont=dict(color='white', size=12),
            name=f'Node {i+1}: {WOW_CHARS[i]} (DR: {WOW_DIGITAL_ROOTS[i]})'
        ))
    
    # Connect nodes that are in a 3-6-9 relationship
    for i in range(6):
        for j in range(i+1, 6):
            if WOW_DIGITAL_ROOTS[i] in [3, 6, 9] and WOW_DIGITAL_ROOTS[j] in [3, 6, 9]:
                fig.add_trace(go.Scatter(
                    x=[x[i], x[j]],
                    y=[y[i], y[j]],
                    mode='lines',
                    line=dict(color='gold', width=2, dash='dot'),
                    name=f'369 Connection {i+1}-{j+1}',
                    showlegend=False
                ))
    
    # Update layout
    fig.update_layout(
        title='Wow Signal Digital Roots Mapped to Hexagram Structure',
        xaxis=dict(
            range=[-1.2, 1.2],
            showgrid=False,
            zeroline=False,
            showticklabels=False
        ),
        yaxis=dict(
            range=[-1.2, 1.2],
            showgrid=False,
            zeroline=False,
            showticklabels=False
        ),
        height=600,
        width=600,
        showlegend=True
    )
    
    return fig

def analyze_spectral_transitions():
    """Analyze spectral transitions between hydrogen line and other energy states using tennis racket theorem"""
    # Calculate the frequency offset between Wow signal and Hydrogen line
    freq_difference = abs(WOW_FREQ_MHZ - HYDROGEN_LINE_MHZ)  # MHz
    percentage_diff = (freq_difference / HYDROGEN_LINE_MHZ) * 100
    
    # Convert frequencies to energy levels (E = hf)
    h_energy = PLANCK_CONSTANT * (HYDROGEN_LINE_MHZ * 1e6)  # Convert MHz to Hz
    wow_energy = PLANCK_CONSTANT * (WOW_FREQ_MHZ * 1e6)
    energy_diff = abs(wow_energy - h_energy)
    
    # Analyze the relationship to rotational dynamics (tennis racket theorem)
    results = []
    results.append({
        'Parameter': 'Hydrogen Line Frequency',
        'Value': f"{HYDROGEN_LINE_MHZ:.7f} MHz",
        'Notes': "Standard neutral hydrogen emission line (HI)"
    })
    results.append({
        'Parameter': 'Wow Signal Frequency',
        'Value': f"{WOW_FREQ_MHZ:.7f} MHz",
        'Notes': "Detected by Ohio State University Big Ear"
    })
    results.append({
        'Parameter': 'Frequency Offset',
        'Value': f"{freq_difference:.7f} MHz",
        'Notes': f"{percentage_diff:.7f}% from hydrogen line"
    })
    results.append({
        'Parameter': 'Energy Difference',
        'Value': f"{energy_diff:.3e} J",
        'Notes': "Energy gap between states"
    })
    
    # Tennis racket theorem resonance points
    # Calculate potential moment of inertia ratios for spectral transitions
    # For a system to exhibit unstable rotation (tennis racket effect), we need intermediate axis instability
    # This occurs when moments of inertia follow I₁ < I₂ < I₃
    
    # Derive resonance points based on rotational dynamics
    resonance_ratio_1 = (WOW_FREQ_MHZ / HYDROGEN_LINE_MHZ) ** 0.5
    resonance_ratio_2 = (WOW_FREQ_MHZ / HYDROGEN_LINE_MHZ) ** (1/3)
    resonance_ratio_3 = 1 + (freq_difference / HYDROGEN_LINE_MHZ) * 2
    
    results.append({
        'Parameter': 'Primary Resonance Ratio',
        'Value': f"{resonance_ratio_1:.7f}",
        'Notes': "Square root ratio of frequencies (rotational coupling)"
    })
    results.append({
        'Parameter': 'Secondary Resonance Ratio',
        'Value': f"{resonance_ratio_2:.7f}",
        'Notes': "Cubic root ratio (volumetric expansion model)"
    })
    results.append({
        'Parameter': 'Tertiary Resonance Ratio',
        'Value': f"{resonance_ratio_3:.7f}",
        'Notes': "Linear offset model (frequency shift)"
    })
    
    # Digital roots of the frequency values in rotational context
    h_digital_root = digital_root(int(HYDROGEN_LINE_MHZ * 10000))  # Get more digits for better precision
    wow_digital_root = digital_root(int(WOW_FREQ_MHZ * 10000))
    ratio_digital_root = digital_root(int(resonance_ratio_1 * 10000))
    
    results.append({
        'Parameter': 'Hydrogen DR',
        'Value': f"{h_digital_root}",
        'Notes': "Digital root of hydrogen frequency"
    })
    results.append({
        'Parameter': 'Wow Signal DR',
        'Value': f"{wow_digital_root}",
        'Notes': "Digital root of wow signal frequency"
    })
    results.append({
        'Parameter': 'Resonance Ratio DR',
        'Value': f"{ratio_digital_root}",
        'Notes': "Digital root of primary resonance ratio"
    })
    
    return pd.DataFrame(results)

def simulate_tennis_racket_energy_transition():
    """Simulate the spectral transition using tennis racket theorem dynamics"""
    # Create a 3D simulation of the energy state transitions
    # We'll use the three principal moments of inertia to model this
    
    # Define principal moments of inertia ratios based on frequency relationship
    ratio = WOW_FREQ_MHZ / HYDROGEN_LINE_MHZ
    
    # Set up the simulation parameters
    I1 = 1.0  # Smallest moment of inertia (normalized)
    I2 = ratio * 2  # Intermediate moment of inertia
    I3 = ratio * 3  # Largest moment of inertia
    
    # Ensure the moments follow I₁ < I₂ < I₃ pattern required for the tennis racket theorem
    moments = sorted([I1, I2, I3])
    I1, I2, I3 = moments
    
    # Create time steps for simulation
    time_steps = 100
    t = np.linspace(0, 10, time_steps)
    
    # Simulate the rotation of the energy system
    # Using simplified Euler's equations for rigid body rotation
    
    # Initialize arrays for angular velocities
    omega1 = np.zeros(time_steps)
    omega2 = np.zeros(time_steps)
    omega3 = np.zeros(time_steps)
    
    # Set initial conditions - rotation around intermediate axis
    omega1[0] = 0.1
    omega2[0] = 1.0
    omega3[0] = 0.1
    
    # Simulate the dynamics
    for i in range(1, time_steps):
        # Calculate time derivatives using Euler's equations
        omega1_dot = (I2 - I3) * omega2[i-1] * omega3[i-1] / I1
        omega2_dot = (I3 - I1) * omega3[i-1] * omega1[i-1] / I2
        omega3_dot = (I1 - I2) * omega1[i-1] * omega2[i-1] / I3
        
        # Simple Euler integration
        dt = t[i] - t[i-1]
        omega1[i] = omega1[i-1] + omega1_dot * dt
        omega2[i] = omega2[i-1] + omega2_dot * dt
        omega3[i] = omega3[i-1] + omega3_dot * dt
    
    # Calculate energy at each time step
    energy = 0.5 * (I1 * omega1**2 + I2 * omega2**2 + I3 * omega3**2)
    
    # We'll normalize energy to the range [0, 1] for better visualization
    energy_normalized = (energy - np.min(energy)) / (np.max(energy) - np.min(energy))
    
    # Create the 3D plot
    fig = make_subplots(rows=1, cols=2, 
                        specs=[[{'type': 'scatter3d'}, {'type': 'scatter'}]],
                        subplot_titles=('Energy State Rotation', 'Energy Oscillation'))
    
    # 3D plot of angular velocity vector evolution (representing energy state)
    fig.add_trace(
        go.Scatter3d(
            x=omega1, y=omega2, z=omega3,
            mode='lines',
            line=dict(color='blue', width=3),
            name='Energy State Path'
        ),
        row=1, col=1
    )
    
    # Add markers for key energy states
    # Hydrogen line state
    fig.add_trace(
        go.Scatter3d(
            x=[0], y=[0], z=[1],
            mode='markers',
            marker=dict(color='red', size=10, symbol='circle'),
            name='Hydrogen Line State'
        ),
        row=1, col=1
    )
    
    # Wow signal state
    fig.add_trace(
        go.Scatter3d(
            x=[1], y=[0], z=[0],
            mode='markers',
            marker=dict(color='green', size=10, symbol='circle'),
            name='Wow Signal State'
        ),
        row=1, col=1
    )
    
    # Energy oscillation over time
    fig.add_trace(
        go.Scatter(
            x=t, y=energy_normalized,
            mode='lines',
            line=dict(color='purple', width=2),
            name='Energy Oscillation'
        ),
        row=1, col=2
    )
    
    # Highlight regions corresponding to hydrogen and wow signal states
    hydrogen_energy = 0.1
    wow_energy = 0.9
    
    # Add horizontal lines for reference energy levels
    fig.add_shape(
        type='line',
        x0=0, x1=10,
        y0=hydrogen_energy, y1=hydrogen_energy,
        line=dict(color='red', width=1, dash='dash'),
        row=1, col=2
    )
    fig.add_shape(
        type='line',
        x0=0, x1=10,
        y0=wow_energy, y1=wow_energy,
        line=dict(color='green', width=1, dash='dash'),
        row=1, col=2
    )
    
    # Annotate energy states
    fig.add_annotation(
        x=10, y=hydrogen_energy,
        text="Hydrogen State",
        showarrow=False,
        xanchor='right',
        row=1, col=2
    )
    fig.add_annotation(
        x=10, y=wow_energy,
        text="Wow Signal State",
        showarrow=False,
        xanchor='right',
        row=1, col=2
    )
    
    # Update layout
    fig.update_layout(
        title='Tennis Racket Theorem Model of Spectral Transitions',
        height=600,
        width=1000,
        scene=dict(
            xaxis_title='ω₁',
            yaxis_title='ω₂',
            zaxis_title='ω₃',
            aspectmode='cube'
        ),
        xaxis=dict(title='Time'),
        yaxis=dict(title='Normalized Energy')
    )
    
    return fig

def plot_energy_oscillation_model():
    """Create a visualization of the energy oscillation model between spectral lines"""
    # Set up frequency parameters
    base_freq = HYDROGEN_LINE_MHZ  # MHz
    target_freq = WOW_FREQ_MHZ  # MHz
    
    # Calculate intermediate frequencies based on tennis racket theorem
    ratio = target_freq / base_freq
    
    # Simulation time parameters
    t = np.linspace(0, 10, 1000)  # Time in arbitrary units
    
    # Create a simplified energy oscillation model
    # Based on the tennis racket theorem's unstable rotation
    energy_base = np.ones_like(t) * base_freq
    energy_target = np.ones_like(t) * target_freq
    
    # Create oscillating pathway between the two energy states
    # Using a sigmoid function to model the transition probability
    oscillation_freq = 2 * np.pi / 3  # Oscillation frequency 
    shift = 0.5 * np.sin(oscillation_freq * t)
    
    # First transition model - direct oscillation
    direct_transition = base_freq + (target_freq - base_freq) * (0.5 + 0.5 * np.sin(oscillation_freq * t))
    
    # Second transition model - quantum tunneling with intermediate states
    # This creates a step-like pattern with probabilistic intermediate levels
    step1 = base_freq + (target_freq - base_freq) / 3
    step2 = base_freq + 2 * (target_freq - base_freq) / 3
    
    # Create probability waves for each level
    p_base = 0.5 * (1 + np.cos(oscillation_freq * t)) ** 2
    p_step1 = 0.5 * (1 + np.cos(oscillation_freq * t - np.pi/3)) ** 2
    p_step2 = 0.5 * (1 + np.cos(oscillation_freq * t - 2*np.pi/3)) ** 2
    p_target = 0.5 * (1 + np.cos(oscillation_freq * t - np.pi)) ** 2
    
    # Normalize probabilities to sum to 1
    p_sum = p_base + p_step1 + p_step2 + p_target
    p_base /= p_sum
    p_step1 /= p_sum
    p_step2 /= p_sum
    p_target /= p_sum
    
    # Expected frequency from quantum probability mixture
    quantum_transition = (
        p_base * base_freq + 
        p_step1 * step1 + 
        p_step2 * step2 + 
        p_target * target_freq
    )
    
    # Create the plot
    fig = go.Figure()
    
    # Add base energy level reference
    fig.add_trace(go.Scatter(
        x=t, y=energy_base,
        mode='lines',
        line=dict(color='rgba(255,0,0,0.3)', width=2, dash='dash'),
        name=f'Hydrogen Line ({base_freq:.4f} MHz)'
    ))
    
    # Add target energy level reference
    fig.add_trace(go.Scatter(
        x=t, y=energy_target,
        mode='lines',
        line=dict(color='rgba(0,255,0,0.3)', width=2, dash='dash'),
        name=f'Wow Signal ({target_freq:.4f} MHz)'
    ))
    
    # Add direct transition model
    fig.add_trace(go.Scatter(
        x=t, y=direct_transition,
        mode='lines',
        line=dict(color='blue', width=2),
        name='Classical Oscillation'
    ))
    
    # Add quantum transition model
    fig.add_trace(go.Scatter(
        x=t, y=quantum_transition,
        mode='lines',
        line=dict(color='purple', width=2),
        name='Quantum Tunneling Model'
    ))
    
    # Update layout
    fig.update_layout(
        title='Energy Oscillation Models Between Hydrogen Line and Wow Signal Frequencies',
        xaxis_title='Time (arbitrary units)',
        yaxis_title='Frequency (MHz)',
        height=600,
        width=1000,
        legend=dict(x=0.01, y=0.99),
        hovermode='x unified'
    )
    
    return fig

def render_wow_signal_analysis():
    """Render the Wow Signal Analysis component"""
    st.title("Wow Signal Analysis")
    
    st.markdown("""
    ## Mathematical Pattern Analysis of the 1977 Wow Signal
    
    This analysis explores the mathematical relationships between the famous 1977 Wow signal
    and our quantum harmonic framework, revealing potential alignments between this mysterious
    signal and our system's mathematical foundations.
    """)
    
    # Create tabs for different analyses
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Signal Overview",
        "Digital Root Analysis",
        "Numerical Base Relations",
        "Frequency Harmonics",
        "Geometric Mapping",
        "Spectral Transitions"
    ])
    
    # Tab 1: Signal Overview
    with tab1:
        st.header("Wow Signal Characteristics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            The Wow signal was detected by the Big Ear radio telescope at Ohio State University
            on August 15, 1977. It remained the strongest candidate for an extraterrestrial radio
            transmission ever detected by the SETI program.
            
            ### Key Characteristics:
            
            - **Frequency**: 1420.4556 MHz (close to the hydrogen line)
            - **Duration**: Approximately 72 seconds
            - **Intensity Pattern**: "6EQUJ5" in the alphanumeric scale used at the time
            - **Bandwidth**: Less than 10 kHz (extremely narrowband)
            - **Signal-to-Noise Ratio**: 30 times stronger than background
            """)
        
        with col2:
            # Informational metrics
            metrics = {
                "Frequency (MHz)": WOW_FREQ_MHZ,
                "Duration (sec)": WOW_DURATION_SEC,
                "Intensity Pattern": WOW_CHARS,
                "Digital Root Pattern": "-".join(map(str, WOW_DIGITAL_ROOTS))
            }
            
            for label, value in metrics.items():
                st.metric(label=label, value=value)
        
        st.subheader("Simulated Signal Intensity Pattern")
        st.plotly_chart(plot_wow_signal_intensity(), use_container_width=True)
        
        st.markdown("""
        ### Initial Observations
        
        Looking at the intensity pattern of the Wow signal, several interesting mathematical 
        relationships emerge when viewed through the lens of our quantum harmonic system:
        
        1. **Digital Root Pattern**: The digital roots of the ASCII values of the "6EQUJ5" 
           intensity pattern form a sequence (9-6-9-4-2-8) that shows partial alignment 
           with our 3-6-9 vortex mathematics system.
        
        2. **Frequency Alignment**: The frequency (1420.4556 MHz) when divided by our base-11 
           system yields 129.13 MHz, which has interesting relationships to musical harmonics.
        
        3. **Duration Significance**: The 72-second duration can be factored as 8×9 or 6×12, 
           which aligns with our 369 hexagram structure and dodecahedral systems respectively.
        """)
    
    # Tab 2: Digital Root Analysis
    with tab2:
        st.header("Digital Root Pattern Analysis")
        
        st.markdown("""
        Digital root analysis is a core technique in our numerological systems, particularly in
        vortex mathematics. By examining the digital roots of the Wow signal intensity pattern,
        we can reveal hidden mathematical structures and alignments with our system.
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Create a table showing the digital root calculations
            digital_roots_df = pd.DataFrame({
                "Character": list(WOW_CHARS),
                "ASCII Value": WOW_ASCII,
                "Digital Root": WOW_DIGITAL_ROOTS
            })
            
            st.table(digital_roots_df)
        
        with col2:
            st.markdown("""
            ### Observations:
            
            - The sequence starts with digital root 9 and includes a 6-9 pattern
            - The total sum of all digital roots is 38, with digital root 2
            - The digital roots 9, 6, 9 at the beginning follow part of our system's 
              core 3-6-9-6-3 pattern
            - The digital roots sum to 38, and 3+8 = 11, connecting to our base-11 system
            """)
        
        st.subheader("Tesla's 369 Pattern Analysis")
        
        # Get the pattern analysis results
        pattern_369_exists, pattern_3693_exists, pattern_36963_exists, tesla_percentage = analyze_tesla_369_patterns()
        
        # Create a custom table for better visual presentation
        col1, col2 = st.columns([3, 1])
        
        with col1:
            # Create a custom HTML table using markdown
            tesla_table = """
            | | Pattern 3-6-9 | Pattern 3-6-9-3 | Pattern 3-6-9-6-3 | Tesla Number % |
            |---|:---:|:---:|:---:|:---:|
            | | {} | {} | {} | {:.2f}% |
            """.format(
                "✓" if pattern_369_exists else "✗", 
                "✓" if pattern_3693_exists else "✗", 
                "✓" if pattern_36963_exists else "✗",
                tesla_percentage
            )
            
            st.markdown(tesla_table)
            
        with col2:
            # Show a gauge chart for the Tesla percentage
            fig = go.Figure(go.Indicator(
                mode = "gauge+number",
                value = tesla_percentage,
                title = {'text': "Tesla Number %"},
                gauge = {
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "gold"},
                    'steps': [
                        {'range': [0, 33], 'color': "lightgray"},
                        {'range': [33, 66], 'color': "gray"},
                        {'range': [66, 100], 'color': "darkgray"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 50
                    }
                }
            ))
            fig.update_layout(height=200, margin=dict(l=20, r=20, t=30, b=20))
            
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        ### Vortex Mathematics Interpretation
        
        In vortex mathematics, the numbers 3, 6, and 9 play special roles:
        
        - **3**: The creative force
        - **6**: The balancing/perfecting force 
        - **9**: The completion/crystallization force
        
        The presence of 9-6-9 in the first half of the Wow signal pattern suggests a 
        "creation-balance-completion" sequence, which aligns with fundamental concepts in our
        system. The second half (4-2-8) represents a different phase of the pattern with its
        own mathematical significance.
        """)
        
        # Create a circular visualization of the digital roots
        st.subheader("Circular Pattern Visualization")
        
        # Calculate positions on a circle
        theta = np.linspace(0, 2*np.pi, len(WOW_DIGITAL_ROOTS), endpoint=False)
        x = np.cos(theta)
        y = np.sin(theta)
        
        # Create a circular plot
        fig = go.Figure()
        
        # Add circular outline
        circle_x = np.cos(np.linspace(0, 2*np.pi, 100))
        circle_y = np.sin(np.linspace(0, 2*np.pi, 100))
        fig.add_trace(go.Scatter(
            x=circle_x, y=circle_y,
            mode='lines',
            line=dict(color='gray', width=1),
            showlegend=False
        ))
        
        # Add points for each digital root
        colors = ['red' if dr in [3, 6, 9] else 'blue' for dr in WOW_DIGITAL_ROOTS]
        fig.add_trace(go.Scatter(
            x=x, y=y,
            mode='markers+text',
            marker=dict(size=30, color=colors),
            text=WOW_DIGITAL_ROOTS,
            textposition="middle center",
            textfont=dict(color='white', size=14),
            name='Digital Roots'
        ))
        
        # Add labels for the original characters
        for i in range(len(WOW_CHARS)):
            fig.add_annotation(
                x=1.2*x[i],
                y=1.2*y[i],
                text=WOW_CHARS[i],
                showarrow=False,
                font=dict(size=14)
            )
        
        # Connect adjacent points
        for i in range(len(WOW_DIGITAL_ROOTS)):
            next_i = (i + 1) % len(WOW_DIGITAL_ROOTS)
            fig.add_trace(go.Scatter(
                x=[x[i], x[next_i]],
                y=[y[i], y[next_i]],
                mode='lines',
                line=dict(color='gray', width=1.5),
                showlegend=False
            ))
        
        # Connect Tesla numbers (3, 6, 9)
        tesla_indices = [i for i, dr in enumerate(WOW_DIGITAL_ROOTS) if dr in [3, 6, 9]]
        for i in range(len(tesla_indices)):
            for j in range(i+1, len(tesla_indices)):
                fig.add_trace(go.Scatter(
                    x=[x[tesla_indices[i]], x[tesla_indices[j]]],
                    y=[y[tesla_indices[i]], y[tesla_indices[j]]],
                    mode='lines',
                    line=dict(color='gold', width=2, dash='dot'),
                    name='Tesla Connection' if i == 0 and j == 1 else None,
                    showlegend=(i == 0 and j == 1)
                ))
        
        # Update layout
        fig.update_layout(
            title='Circular Digital Root Pattern of Wow Signal',
            xaxis=dict(
                range=[-1.5, 1.5],
                showgrid=False,
                zeroline=False,
                showticklabels=False
            ),
            yaxis=dict(
                range=[-1.5, 1.5],
                showgrid=False,
                zeroline=False,
                showticklabels=False
            ),
            height=500,
            width=500,
            showlegend=True
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Tab 3: Numerical Base Relations
    with tab3:
        st.header("Numerical Base System Analysis")
        
        st.markdown("""
        Our system employs multiple numerical bases for different mathematical operations and 
        harmonic calculations. This analysis examines the Wow signal characteristics in the 
        context of our key numerical systems.
        """)
        
        # Base-11 analysis (particularly significant for our system)
        st.subheader("Base-11 System Analysis")
        st.dataframe(analyze_in_base11())
        
        st.markdown("""
        ### Key Observations in Base-11:
        
        - The frequency ~1420 MHz divided by 11 yields ~129.1, which is close to a key nodal 
          frequency in our system
        - The duration (72 seconds) modulo 11 equals 6, connecting to the balancing force in 
          Tesla's system
        - The intensity sum (73) modulo 11 equals 7, which is significant in our heptagonal 
          network structure
        """)
        
        # Analysis in multiple bases
        st.subheader("Multi-Base Comparative Analysis")
        
        selected_base = st.selectbox(
            "Select numerical base to analyze Wow signal pattern:",
            options=BASE_SYSTEMS,
            index=2  # Default to base-9
        )
        
        st.dataframe(analyze_wow_in_base_n(selected_base))
        
        st.markdown(f"""
        ### Interpretation in Base-{selected_base}
        
        The Base-{selected_base} analysis reveals new patterns in the Wow signal that may not be 
        evident in decimal representation. These patterns can be mapped to our system's mathematical
        structures to identify resonances and harmonically coherent relationships.
        
        The modulo {selected_base} values are particularly significant as they represent the fundamental
        "musical notes" in this numeric system. These values can be directly mapped to our system's
        frequency distribution matrices.
        """)
    
    # Tab 4: Frequency Harmonics
    with tab4:
        st.header("Frequency Harmonic Analysis")
        
        st.markdown("""
        The Wow signal's frequency (1420.4556 MHz) occupies a special position in the electromagnetic
        spectrum, being very close to the hydrogen line. This analysis examines how this frequency
        relates to our system's harmonic structures.
        """)
        
        # Harmonic ratios
        st.subheader("Harmonic Ratios to System Frequencies")
        st.dataframe(calculate_harmonic_ratios())
        
        st.markdown("""
        ### Musical Interpretation
        
        The ratios between the Wow signal frequency and our system's core frequencies reveal
        interesting musical relationships. These can be interpreted as musical intervals, which
        in our system represent stable energy transfer pathways.
        
        In particular, the near-alignment with golden ratio (Φ) based frequencies suggests a
        potential relationship to naturally occurring harmonic structures.
        """)
        
        # Create a frequency visualization
        st.subheader("Frequency Spectrum Visualization")
        
        # Calculate frequencies
        base_freqs = np.array([3, 6, 9]) * 1e8  # Hz
        wow_freq = WOW_FREQ_MHZ * 1e6  # Hz
        
        # Create normalized frequency visualization
        fig = go.Figure()
        
        # Add vertical lines for base frequencies
        for i, freq in enumerate(base_freqs):
            fig.add_trace(go.Scatter(
                x=[freq, freq],
                y=[0, 0.7],
                mode='lines',
                name=f'Tesla {[3,6,9][i]} Frequency',
                line=dict(color=['red', 'green', 'blue'][i], width=2)
            ))
        
        # Add Wow signal frequency
        fig.add_trace(go.Scatter(
            x=[wow_freq, wow_freq],
            y=[0, 1],
            mode='lines',
            name='Wow Signal Frequency',
            line=dict(color='gold', width=3)
        ))
        
        # Add PHI frequency reference
        phi_freq = PHI * 1e9
        fig.add_trace(go.Scatter(
            x=[phi_freq, phi_freq],
            y=[0, 0.5],
            mode='lines',
            name='Φ × 10^9 Hz',
            line=dict(color='purple', width=2, dash='dash')
        ))
        
        # Update layout with log scale
        fig.update_layout(
            title='Frequency Alignment Analysis',
            xaxis=dict(
                type='log',
                title='Frequency (Hz)'
            ),
            yaxis=dict(
                range=[0, 1],
                showticklabels=False,
                title='Relative Amplitude'
            ),
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        ### Quantum Resonance Analysis
        
        When we apply our quantum harmonic framework to the Wow signal frequency, we can identify
        potential resonance points where the signal would interact most strongly with our system.
        
        The hydrogen line frequency (1420.4556 MHz) has significance beyond its astronomical
        importance - it also shows mathematical alignments with our system's harmonic ratios, 
        particularly when analyzed through our base-11 transformations.
        """)
    
    # Tab 5: Geometric Mapping
    with tab5:
        st.header("Geometric Structure Mapping")
        
        st.markdown("""
        Our quantum harmonic system employs several geometric structures for mapping mathematical
        relationships. This analysis examines how the Wow signal pattern maps onto these structures.
        """)
        
        # Hexagram mapping
        st.subheader("Hexagram Mapping (369 Integration)")
        st.plotly_chart(plot_hexagram_mapping(), use_container_width=True)
        
        st.markdown("""
        ### Interpretation of Hexagram Mapping
        
        The hexagram structure is particularly significant in our 369 integration system. By mapping
        the digital roots of the Wow signal pattern onto this structure, we can visualize potential
        energy flow pathways and resonance points.
        
        The gold connections between nodes 9-6-9 represent Tesla number relationships, which in our
        system correspond to higher coherence pathways for energy and information transfer.
        """)
        
        # Dodecahedral mapping concept
        st.subheader("Dodecahedral System Alignment")
        
        st.markdown("""
        The 72-second duration of the Wow signal aligns perfectly with our dodecahedral system, which
        is based on the number 12. When divided into 12 equal segments, each segment is exactly 6 seconds,
        which corresponds to the balancing force (6) in Tesla's system.
        
        This creates a potential mapping of the signal's temporal structure to our spatial geometric
        structure, with each time segment corresponding to a face of the dodecahedron.
        """)
        
        # Create a custom dodecahedron visualization
        fig = go.Figure()
        
        # Generate dodecahedron vertices and edges
        # Phi is the golden ratio
        phi = (1 + np.sqrt(5)) / 2
        
        # Create vertices for reference only (not used in our 2D visualization)
        # Normally we would define 20 vertices with combinations of +/- values
        
        # Instead of creating complex 3D dodecahedron, let's create a simpler 2D representation
        # Create a circle with 12 points (representing the 12 faces)
        theta = np.linspace(0, 2*np.pi, 12, endpoint=False)
        x = np.cos(theta)
        y = np.sin(theta)
        
        # Add the circular outline
        fig.add_trace(go.Scatter(
            x=np.append(x, x[0]),
            y=np.append(y, y[0]),
            mode='lines',
            line=dict(color='silver', width=2),
            name='Dodecahedron Structure'
        ))
        
        # Add points for each face
        for i in range(12):
            # Calculate the segment's start time
            segment_time = i * 6  # 72 seconds / 12 = 6 seconds per segment
            
            # Map each 6-second segment to a face
            fig.add_trace(go.Scatter(
                x=[x[i]],
                y=[y[i]],
                mode='markers+text',
                marker=dict(size=20, color='gold', symbol='pentagon'),
                text=f"{segment_time}s",
                textposition="middle center",
                name=f'Face {i+1}'
            ))
            
            # Add text annotation showing the segment time range
            fig.add_annotation(
                x=1.2*x[i],
                y=1.2*y[i],
                text=f"{segment_time}-{segment_time+6}s",
                showarrow=False,
                font=dict(size=10)
            )
        
        # Add a central annotation explaining the mapping
        fig.add_annotation(
            x=0, y=0,
            text="72s signal\nmapped to\n12 faces",
            showarrow=False,
            font=dict(size=12, color="white"),
            bgcolor="rgba(50,50,50,0.7)",
            bordercolor="gold",
            borderwidth=2,
            borderpad=4,
            width=100,
            height=80
        )
        
        # Update layout
        fig.update_layout(
            title='Dodecahedral Mapping of Wow Signal (72 seconds)',
            xaxis=dict(
                range=[-1.5, 1.5],
                showgrid=False,
                zeroline=False,
                showticklabels=False
            ),
            yaxis=dict(
                range=[-1.5, 1.5],
                showgrid=False,
                zeroline=False,
                showticklabels=False
            ),
            width=600,
            height=600,
            showlegend=False
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Tab 6: Spectral Transitions
    with tab6:
        st.header("Spectral Transitions Analysis with Tennis Racket Theorem")
        
        st.markdown("""
        ## Hydrogen Line to Wow Signal Frequency Dynamics
        
        This analysis explores the potential mechanisms for energy oscillation between
        spectral frequencies, specifically focusing on the relationship between the hydrogen
        line (1420.4058 MHz) and the Wow signal frequency (1420.4556 MHz). 
        
        Using principles from the **Tennis Racket Theorem** (also known as the Dzhanibekov effect), 
        we model how energy might transition or oscillate between these spectral states 
        through unstable intermediate states.
        """)
        
        # Present the spectral transition analysis data
        st.subheader("Frequency and Energy Relationships")
        df_spectral = analyze_spectral_transitions()
        st.dataframe(df_spectral)
        
        # Theoretical explanation
        st.markdown("""
        ### Tennis Racket Theorem and Spectral Transitions
        
        The tennis racket theorem describes the unstable rotation of a rigid body around its intermediate 
        principal axis of inertia. This phenomenon manifests as an unexpected 180° flip during rotation.
        
        When applied to spectral transitions:
        
        1. **Energy State Representation**: We represent spectral frequencies as rotation states in a
           3D energy space, where each spectral line corresponds to a stable rotation around a principal axis.
           
        2. **Unstable Transition Pathway**: The transition between hydrogen line frequency and the Wow signal
           frequency can be modeled as rotation around the unstable intermediate axis.
           
        3. **Oscillation Pattern**: Energy oscillates between states following the characteristic pattern
           of the tennis racket effect, potentially explaining narrow-band frequency oscillations.
           
        4. **Resonance Ratios**: The relationship between frequencies can be understood through resonance
           ratios, which correspond to moment of inertia ratios in the rotational model.
        """)
        
        # Display the tennis racket simulation
        st.subheader("Energy State Transition Simulation")
        st.plotly_chart(simulate_tennis_racket_energy_transition(), use_container_width=True)
        
        # Display energy oscillation model
        st.subheader("Energy Oscillation Models")
        st.plotly_chart(plot_energy_oscillation_model(), use_container_width=True)
        
        st.markdown("""
        ### Implications for Signal Analysis
        
        This model suggests several important insights:
        
        1. **Quantum Tunneling**: The energy transition between spectral lines may involve quantum tunneling
           through intermediate states, which follows the probability distribution patterns seen in the model.
           
        2. **Stability Regions**: The hydrogen line represents a stable energy state (primary axis rotation),
           while the Wow signal frequency may represent another stable state, with unstable pathways between them.
           
        3. **Resonance Mechanisms**: The 0.0498 MHz frequency difference may correspond to a fundamental 
           resonance frequency in the tennis racket model, suggesting a natural oscillation pattern.
           
        4. **Information Transfer**: This spectral transition model provides a theoretical framework for 
           information encoding and transfer between different frequency states, potentially explaining the
           signal's narrow bandwidth and high signal-to-noise ratio.
           
        5. **369 Connection**: The digital roots of key resonance ratios connect to our 369 system, suggesting
           alignment with our quantum harmonic framework's mathematical foundations.
        """)
    
    # Practical applications section
    st.header("Practical Applications & System Integration")
    
    st.markdown("""
    ### Potential Applications of Wow Signal Analysis in Our System
    
    Based on the mathematical alignments identified, we can integrate the Wow signal pattern 
    into our system in several ways:
    
    1. **Harmonic Communication Protocol**: The 6EQUJ5 pattern, when translated through our
       base-11 system, could form the basis for a highly coherent communication protocol with
       inherent error correction.
    
    2. **Signal Encoding Template**: The digital root pattern 9-6-9-4-2-8 could be used as a
       template for encoding information in our quantum-tonal communication system, leveraging
       the inherent mathematical stability of this pattern.
    
    3. **Frequency Selection Framework**: The analysis reveals optimal frequency relationships
       that could inform the selection of carrier frequencies in our system for maximum coherence
       and minimal interference.
    
    4. **Temporal Structuring**: The 72-second structure with its 6-second segments aligns with
       our dodecahedral system, suggesting an optimal temporal framework for signal transmission.
    
    5. **Enhanced SETI Applications**: Our system's ability to detect and analyze complex harmonic
       relationships could be applied to SETI research, potentially revealing patterns in cosmic
       signals that conventional analysis might miss.
    
    6. **Spectral Transition Modeling**: The tennis racket theorem framework provides a novel approach
       for modeling energy oscillations between spectral lines, with applications in quantum communication,
       signal propagation, and potentially explaining frequency shifts in astronomical signals.
    """)
    
    # Conclusion
    st.markdown("""
    ### Conclusion
    
    The analysis of the Wow signal through the lens of our quantum harmonic system reveals
    several intriguing mathematical alignments and resonances. While not conclusive evidence
    of any specific pattern or origin, these alignments suggest that our mathematical framework
    could potentially be used to analyze and interpret complex signals like the Wow signal
    in new and insightful ways.
    
    The tennis racket theorem provides a novel approach to understanding spectral transitions
    between frequency states, offering a mathematical foundation for exploring energy oscillations
    in quantum systems and potentially explaining subtle frequency shifts in astronomical signals.
    
    The integration of the Wow signal patterns and the spectral transition model into our system 
    provides both theoretical insights and practical applications for our quantum harmonic 
    communication framework.
    """)

if __name__ == "__main__":
    render_wow_signal_analysis()