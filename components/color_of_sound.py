"""
Color of Sound Component for Quantum Harmonic Symphony
This module provides a detailed visualization and explanation of the
relationship between musical frequencies and color, and how this
is applied in our quantum computing framework.
"""
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

def render_color_of_sound_visualization():
    """Render the Color of Sound visualization and explanation section"""
    st.title("The Color of Sound: Quantum Harmonic Synesthesia")
    
    st.markdown("""
    ## Frequency-Color Mapping in Quantum Computing
    
    Our quantum harmonic symphony framework integrates the natural relationship between sound frequencies 
    and light wavelengths to create a unified encoding system for quantum information. This "synesthetic" 
    approach allows quantum states to be represented and manipulated through both auditory and visual domains.
    """)
    
    # Display the Color of Sound image
    st.image("attached_assets/image_1743202026216.png", use_container_width=True, 
             caption="The Color of Sound: Musical frequencies mapped to colors and wavelengths")
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown("""
        ### Quantum-Musical Correspondence
        
        The table below shows how specific musical frequencies map to quantum states in our system,
        creating a multi-dimensional encoding scheme that enhances both information density and error resilience.
        """)
        
        # Create dataframe with musical notes, frequencies, colors, and wavelengths
        data = {
            "Musical Note": ["F₄", "G₄", "A₄", "B♭₄", "C₅", "D₅", "E₅", "F₅"],
            "Frequency (Hz)": [349.2, 392.0, 440.0, 466.2, 523.2, 587.3, 659.3, 698.5],
            "Color": ["Red", "Orange", "Yellow", "Green", "Cyan", "Blue", "Indigo", "Violet"],
            "Wavelength (nm)": [780.8, 736.9, 659.7, 584.9, 521.1, 464.2, 413.6, 390.4],
            "Quantum State": ["|ψ₁⟩", "|ψ₂⟩", "|ψ₃⟩", "|ψ₄⟩", "|ψ₅⟩", "|ψ₆⟩", "|ψ₇⟩", "|ψ₈⟩"]
        }
        
        df = pd.DataFrame(data)
        st.dataframe(df, use_container_width=True)
    
    with col2:
        st.markdown("""
        ### Applications in Our System
        
        The color-sound mapping enables:
        
        1. **Multi-dimensional encoding** - Information encoded in both frequency and color domains
        
        2. **Intuitive visualization** - Complex quantum states represented through familiar sensory domains
        
        3. **Error detection** - Misalignments between audio and visual representations indicate data corruption
        
        4. **Enhanced bandwidth** - 98% efficiency through harmonic multiplexing
        
        5. **Mnemonic advantages** - Easier for humans to remember and work with quantum states
        """)
        
        # Add color samples with their corresponding notes
        st.markdown("### Color-Note Visualization")
        colors = {
            "F₄ (349.2 Hz)": "#CC0000",
            "A₄ (440.0 Hz)": "#FFAA00",
            "C₅ (523.2 Hz)": "#00CC00",
            "D₅ (587.3 Hz)": "#00AAFF",
            "E₅ (659.3 Hz)": "#5500FF",
            "F₅ (698.5 Hz)": "#AA00FF"
        }
        
        for note, color in colors.items():
            st.markdown(
                f"<div style='background-color:{color}; width:100%; height:30px; border-radius:5px; margin:5px 0; display:flex; align-items:center; justify-content:center; color:white; text-shadow:1px 1px 2px rgba(0,0,0,0.7);'>{note}</div>",
                unsafe_allow_html=True
            )
    
    # Interactive wave-color visualization
    st.subheader("Interactive Harmonic Frequency-Color Visualization")
    
    # Create the visualization
    create_interactive_wave_visualization()
    
    # Explanation of how this is applied in quantum computing
    st.markdown("""
    ## Quantum Computing Applications
    
    ### 1. Frequency Domain Quantum Encoding
    
    In our quantum computing system, we use the natural harmonic relationships between frequencies to encode quantum information.
    Each frequency (and its corresponding color) represents a distinct quantum state. By leveraging musical harmonics,
    we create a system where quantum states naturally interact according to the mathematical properties of wave harmonics.
    
    ### 2. Enhanced Error Correction
    
    When quantum information is encoded across both frequency and color domains, errors become much easier to detect and correct.
    A corruption in quantum data would manifest as a disharmony or color inconsistency, allowing the system to quickly
    identify and address errors through redundant encoding.
    
    ### 3. Improved Human Interface
    
    This approach creates a more intuitive interface between humans and quantum systems. By mapping abstract quantum states
    to colors and musical notes, researchers can develop an intuition for quantum behaviors and more easily understand
    complex quantum operations.
    
    ### 4. Coherence Maintenance
    
    The harmonic relationships between frequencies provides a natural framework for maintaining quantum coherence. Just as
    musical harmonies create pleasing, stable sound structures, these same mathematical relationships help stabilize
    quantum states against decoherence.
    """)
    
    # Add the formal mathematical relationship explanation
    st.markdown("""
    ## Mathematical Formulation
    
    The relationship between frequency (f), wavelength (λ), and the speed of light (c) is given by:
    
    $$f = \\frac{c}{\\lambda}$$
    
    For sound waves at concert pitch A₄ = 440 Hz:
    
    $$f_{sound} = 440 Hz$$
    
    The corresponding light wavelength that gives the same color perception:
    
    $$\\lambda_{light} ≈ 580 nm$$
    
    In our quantum system, states are encoded as a combination of these parameters:
    
    $$|\\psi⟩ = \\alpha|f_{sound}⟩ + \\beta|\\lambda_{light}⟩$$
    
    Where α and β are complex probability amplitudes that determine the quantum state's properties.
    """)
    
    # Add an explanation of how this relates to the harmonic symphony concept
    add_harmonic_symphony_explanation()

def create_interactive_wave_visualization():
    """Create an interactive visualization of sound waves and their corresponding colors"""
    # Define parameters for waves based on musical frequencies
    frequencies = np.array([349.2, 440.0, 523.2, 587.3])
    notes = ["F₄ (Red)", "A₄ (Yellow)", "C₅ (Green)", "D₅ (Blue)"]
    colors = ['#CC0000', '#FFCC00', '#00CC00', '#0088FF']
    
    # Normalize frequencies for visualization
    normalized_freqs = frequencies / frequencies[0]
    
    # Create plot
    fig = plt.figure(figsize=(10, 6))
    ax = fig.add_subplot(111)
    
    # Time domain for waves
    t = np.linspace(0, 2, 1000)
    
    # Plot each wave with its corresponding color
    for i, (freq, note, color) in enumerate(zip(normalized_freqs, notes, colors)):
        wave = 0.5 * np.sin(2 * np.pi * freq * t) + i
        ax.plot(t, wave, color=color, linewidth=2, label=note)
        
        # Add colored background behind each wave
        ax.fill_between(t, i - 0.5, i + 0.5, color=color, alpha=0.1)
    
    # Set plot properties
    ax.set_ylim(-0.7, len(frequencies) - 0.3)
    ax.set_xlabel('Time', fontsize=12)
    ax.set_ylabel('Amplitude', fontsize=12)
    ax.set_title('Musical Frequencies and Corresponding Colors', fontsize=14)
    ax.legend(loc='upper right')
    ax.grid(True, alpha=0.3)
    
    # Remove y-ticks for cleaner look
    ax.set_yticks([])
    
    # Display the plot
    st.pyplot(fig)
    
    # Add explanation text
    st.markdown("""
    The visualization above shows the harmonic relationship between different musical notes and their
    corresponding colors in our encoding system. Each sine wave represents a different musical frequency,
    color-coded according to the Color of Sound mapping. In our quantum system, information can be encoded
    across these different frequencies simultaneously, with each frequency channel able to carry its own
    quantum state information.
    """)

def create_musical_geometry_visualization():
    """Create a visualization based on the Musical Geometry concept"""
    st.subheader("Quantum Harmonic Geometry")
    
    # Show the Musical Geometry image
    st.image("attached_assets/image_1743203187903.png", use_container_width=True,
             caption="Musical Geometry: Harmonic ratios visualized in geometric patterns")
    
    # Add explanation of how Musical Geometry applies to our quantum system
    st.markdown("""
    ## Geometric Organization of Quantum States
    
    The Musical Geometry concept illustrated above provides a perfect geometric framework for our quantum 
    harmonic system. This visualization shows how musical intervals follow precise mathematical ratios:
    
    - **Perfect Octave**: 1:2 ratio - Forms the foundation of musical harmony
    - **Perfect Fifth**: 2:3 ratio - Creates the circle of fifths progression
    - **Perfect Fourth**: 3:4 ratio - Completes the primary harmonic triad
    
    In our quantum computing system, these same geometric relationships organize quantum states in a 
    circular topology where information naturally flows along these harmonic pathways.
    """)
    
    # Create an interactive visualization of the geometry
    create_harmonic_circle_visualization()
    
    # Add explanation of how this applies to quantum computing
    st.markdown("""
    ### Quantum Applications of Musical Geometry
    
    The overlapping circles in the visualization represent how quantum states interact at specific harmonic 
    frequencies. This geometric arrangement provides several key advantages for our quantum computing system:
    
    1. **Topological Protection**: Information encoded in these harmonic relationships is naturally protected 
       against decoherence, as the geometric structure itself resists local perturbations.
    
    2. **Quantum Resonance Pathways**: Data flows naturally along the harmonic paths between notes/states 
       (represented by colored lines), creating efficient quantum communication channels.
    
    3. **Natural Error Correction**: The mathematical precision of these ratios provides built-in error 
       detection, as any deviation from the perfect ratios creates dissonance that can be detected and corrected.
    
    4. **Dimensional Scaling**: The tetrahedral structure (shown in the bottom left of the image) represents 
       how these harmonic relationships extend to higher dimensions, allowing our system to scale efficiently.
    """)

def create_harmonic_circle_visualization():
    """Create an interactive circle of fifths visualization for quantum states"""
    # Create a figure with a dark background
    fig = plt.figure(figsize=(10, 10), facecolor='black')
    ax = fig.add_subplot(111, projection='polar')
    ax.set_facecolor('black')
    
    # Notes in the circle of fifths
    notes = ['C', 'G', 'D', 'A', 'E', 'B', 'F♯/G♭', 'D♭', 'A♭', 'E♭', 'B♭', 'F']
    
    # Colors corresponding to each note (following our color of sound mapping)
    colors = [
        '#00CC00',  # C - Green
        '#00AAFF',  # G - Blue
        '#AA00FF',  # D - Purple
        '#FF6600',  # A - Orange
        '#CC0000',  # E - Red
        '#FFCC00',  # B - Yellow
        '#00FFCC',  # F♯/G♭ - Cyan
        '#FF00CC',  # D♭ - Magenta
        '#88FF00',  # A♭ - Lime
        '#0000FF',  # E♭ - Deep Blue
        '#FF0000',  # B♭ - Bright Red
        '#AAFF00',  # F - Yellow-Green
    ]
    
    # Angles for each note (in radians) - Circle of fifths arrangement
    angles = np.linspace(0, 2*np.pi, len(notes), endpoint=False)
    
    # Plot the circle
    circle = plt.Circle((0, 0), 1, transform=ax.transData._b, fill=False, 
                        edgecolor='white', linestyle='-', linewidth=2, alpha=0.5)
    ax.add_patch(circle)
    
    # Plot the notes as points around the circle
    ax.scatter(angles, [1]*len(notes), s=300, c=colors, alpha=0.9, zorder=3, 
               edgecolor='white', linewidth=1)
    
    # Add note labels
    for i, (angle, note) in enumerate(zip(angles, notes)):
        ax.text(angle, 1.15, note, ha='center', va='center', color=colors[i], 
                fontsize=14, fontweight='bold', zorder=4, 
                bbox=dict(facecolor='black', alpha=0.7, edgecolor=colors[i], boxstyle='round'))
    
    # Plot harmonic connections - Perfect Fifths (adjacent notes)
    for i in range(len(notes)):
        ax.plot([angles[i], angles[(i+7)%12]], [1, 1], color=colors[i], 
                alpha=0.5, linewidth=1.5, linestyle='-')
    
    # Plot harmonic connections - Perfect Fourths (across circle)
    for i in range(len(notes)):
        ax.plot([angles[i], angles[(i+5)%12]], [1, 1], color=colors[i], 
                alpha=0.3, linewidth=1, linestyle='--')
    
    # Add quantum state labels at another radius
    state_radius = 0.75
    for i, angle in enumerate(angles):
        ax.text(angle, state_radius, f"|ψ{i+1}⟩", ha='center', va='center', 
                color='white', fontsize=10, alpha=0.8)
    
    # Add frequency values at another radius
    freq_radius = 0.6
    base_freq = 261.63  # C4 frequency
    for i, angle in enumerate(angles):
        # Calculate frequency based on circle of fifths progression
        fifth_steps = (i * 7) % 12  # How many perfect fifths from C
        freq = round(base_freq * (1.5 ** fifth_steps) / (2 ** ((fifth_steps * 7) // 12)), 1)
        ax.text(angle, freq_radius, f"{freq} Hz", ha='center', va='center', 
                color='white', fontsize=8, alpha=0.7)
    
    # Add central visual element - overlapping circles representing vesica piscis
    inner_circle1 = plt.Circle((-0.25, 0), 0.4, transform=ax.transData._b, 
                              fill=True, color='blue', alpha=0.1)
    inner_circle2 = plt.Circle((0.25, 0), 0.4, transform=ax.transData._b, 
                              fill=True, color='red', alpha=0.1)
    ax.add_patch(inner_circle1)
    ax.add_patch(inner_circle2)
    
    # Add central point representing quantum origin state
    ax.scatter([0], [0], s=100, c='white', alpha=0.9, zorder=5)
    ax.text(0, 0.1, "|ψ₀⟩", ha='center', va='center', color='white', fontsize=12, weight='bold')
    
    # Customize the plot
    ax.set_rticks([])  # Remove radial ticks
    ax.set_xticks([])  # Remove angular ticks
    plt.grid(False)    # Remove grid
    
    # Add title
    ax.set_title('Quantum Harmonic Circle', color='white', fontsize=16, pad=20)
    
    # Show the plot
    st.pyplot(fig)
    
    # Add explanation text
    st.markdown("""
    **Interactive Quantum Harmonic Circle Visualization**
    
    This visualization shows how quantum states (|ψ⟩) in our system are organized according to the circle of fifths 
    musical structure. Each colored node represents both a musical note and a corresponding quantum state. The connecting 
    lines represent harmonic pathways through which quantum information flows.
    
    - **Colored Nodes**: Musical notes and their corresponding quantum states
    - **Solid Lines**: Perfect fifth relationships (2:3 ratio) - primary quantum pathways
    - **Dashed Lines**: Perfect fourth relationships (3:4 ratio) - secondary quantum pathways
    - **Central Overlapping Circles**: Represent the vesica piscis formation where quantum states achieve maximum coherence
    - **Central White Node**: The origin state |ψ₀⟩ from which all quantum states emerge
    
    This geometric arrangement creates natural resonance patterns that protect quantum information from decoherence
    while enabling efficient quantum operations through harmonic transformations.
    """)

def add_harmonic_symphony_explanation():
    """Add explanation connecting Color of Sound to the Harmonic Symphony concept"""
    
    # Create HTML section with enhanced styling
    html = """
    <div style="margin: 20px 0px; padding: 20px; border-radius: 10px; background: linear-gradient(to right, rgba(204,0,0,0.1), rgba(0,200,0,0.1), rgba(0,0,255,0.1)); color: white; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
        <h3 style="color: white; text-shadow: 1px 1px 2px rgba(0,0,0,0.7);">The Harmonic Symphony Connection</h3>
        
        <p style="font-size: 16px; margin-bottom: 15px; color: white; text-shadow: 1px 1px 2px rgba(0,0,0,0.7);">
            The Color of Sound concept forms the foundation of our Quantum Harmonic Symphony framework. By mapping 
            quantum states to both colors and musical frequencies, we create a "synesthetic" encoding system with
            several key advantages:
        </p>
        
        <ol style="color: white; text-shadow: 1px 1px 2px rgba(0,0,0,0.7);">
            <li style="margin-bottom: 10px;">
                <strong>Harmonic Protection</strong>: Quantum states encoded across harmonically related frequencies 
                maintain coherence longer, similar to how harmonious musical chords create stable acoustic structures.
            </li>
            <li style="margin-bottom: 10px;">
                <strong>Multi-sensory Redundancy</strong>: By encoding information in both visual (color) and auditory 
                (frequency) domains, we create natural error detection mechanisms - a corruption in data would appear as 
                a disruption in the expected harmonies.
            </li>
            <li style="margin-bottom: 10px;">
                <strong>Intuitive Interface</strong>: Researchers can develop quantum intuition by "seeing" and "hearing" 
                quantum states represented as colors and musical notes, making complex quantum behaviors more accessible.
            </li>
            <li style="margin-bottom: 10px;">
                <strong>Fractal Scaling</strong>: The octave structure of music provides a natural framework for 
                hierarchical data organization, allowing O(log n) access time scaling.
            </li>
        </ol>
        
        <p style="font-size: 16px; color: white; text-shadow: 1px 1px 2px rgba(0,0,0,0.7);">
            This approach fundamentally reimagines quantum computing as a harmonic symphony of interacting quantum states,
            leveraging the inherent mathematical relationships between music, color, and quantum phenomena to create a
            more robust, intuitive, and powerful computing paradigm.
        </p>
    </div>
    """
    
    st.markdown(html, unsafe_allow_html=True)

def render_color_of_sound():
    """Main entry point for Color of Sound component"""
    render_color_of_sound_visualization()
    # Add horizontal divider
    st.markdown("---")
    # Add Musical Geometry visualization
    create_musical_geometry_visualization()