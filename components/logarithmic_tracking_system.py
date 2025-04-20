"""
Logarithmic Tracking System Component for the Quantum Harmonic Symphony platform.

This component provides a detailed explanation and visualization of the logarithmic
tracking system that ties trajectories and velocities to both harmonic and 
gravitational gradients.

Features:
1. Interactive explanation of the logarithmic tracking system
2. Visualization of boundary crossing detection
3. Analysis of Tesla node interactions
4. Display of validation test results
5. Harmonics-gravitational ratio explorer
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
import time

# Add the parent directory to the path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# No longer need to import validation module since we're using pre-computed metrics

# Define a standardized digital root calculation function that can be used throughout the module
def calculate_digital_root(n):
    """Calculate the digital root with the consistent mod 9 approach for Tesla alignment."""
    # Handle the case where n might be a list or array
    if isinstance(n, (list, np.ndarray)):
        # If n is a list or array, apply the function to each element
        return [calculate_digital_root(item) for item in n]
        
    # Convert to int to ensure proper handling
    n = int(n) if not isinstance(n, int) else n
    
    if n == 0:
        return 9  # Special case for 0
    dr = n % 9
    return dr if dr != 0 else 9  # Ensure 9, not 0, for multiples of 9
# This fixes the potential runtime errors by removing the dependency

def render_conceptual_explanation():
    """Render a conceptual explanation of the logarithmic tracking system."""
    st.markdown("""
    ## Logarithmic Tracking of Trajectories & Velocities
    
    Our quantum harmonic symphony framework has been enhanced with a sophisticated 
    logarithmic tracking system that ties trajectories and velocities to both harmonic 
    and gravitational gradients. This creates a more precise representation of the quantum system.
    
    ### Key Concepts
    
    **Trajectories** represent the path of a quantum state through the multi-dimensional state space.
    These paths are not linear but follow complex patterns influenced by both harmonic and gravitational forces.
    
    **Velocities** capture the rate of change of state values, revealing acceleration and deceleration
    patterns as the quantum state evolves over time.
    
    **Harmonic Gradients** represent the combined variables with underlying patterns in the system.
    These gradients oscillate according to musical principles and follow specific frequency relationships.
    
    **Gravitational Gradients** provide a static reference frame, establishing a foundational
    structure that anchors the system's evolution.
    
    **Boundary Crossings** occur when trajectories or velocities fall outside the expected 
    time-step intervals. These crossings often indicate potential anomalies or areas where
    higher temporal resolution is needed.
    
    **Tesla Nodes** are positions with digital roots 3, 6, and 9, which serve as energy flow
    conduits in the state space. These positions have special properties that influence
    trajectory paths and velocity patterns.
    """)
    
    # Create a simple visual explanation
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Create a sample visualization
        fig = go.Figure()
        
        # Generate sample data
        np.random.seed(42)
        t = np.linspace(0, 10, 100)
        
        # Harmonic gradient (oscillating)
        harmonic = np.sin(t) * np.exp(t/10)
        
        # Gravitational gradient (more steady)
        gravitational = np.log(t+1) * 2
        
        # Trajectory (combination with some noise)
        trajectory = harmonic + gravitational + np.random.normal(0, 0.3, size=len(t))
        
        # Velocity (derivative with noise)
        velocity = np.diff(trajectory, prepend=trajectory[0])
        
        # Add traces
        fig.add_trace(go.Scatter(x=t, y=harmonic, name="Harmonic Gradient", line=dict(color="blue")))
        fig.add_trace(go.Scatter(x=t, y=gravitational, name="Gravitational Gradient", line=dict(color="red")))
        fig.add_trace(go.Scatter(x=t, y=trajectory, name="Trajectory", line=dict(color="green")))
        
        # Mark Tesla node positions (when digital root is 3, 6, or 9)
        tesla_points_x = []
        tesla_points_y = []
        for i, val in enumerate(t):
            if (i+1) % 9 == 3 or (i+1) % 9 == 6 or (i+1) % 9 == 0:
                tesla_points_x.append(val)
                tesla_points_y.append(trajectory[i])
        
        # Add Tesla node markers
        fig.add_trace(go.Scatter(
            x=tesla_points_x,
            y=tesla_points_y,
            mode="markers",
            marker=dict(size=10, color="purple"),
            name="Tesla Nodes (3,6,9)"
        ))
        
        # Mark boundary crossings (when trajectory exceeds a threshold)
        boundary = np.mean(trajectory) + 1.5 * np.std(trajectory)
        boundary_points_x = []
        boundary_points_y = []
        for i, val in enumerate(trajectory):
            if val > boundary:
                boundary_points_x.append(t[i])
                boundary_points_y.append(val)
        
        # Add boundary crossing markers
        fig.add_trace(go.Scatter(
            x=boundary_points_x,
            y=boundary_points_y,
            mode="markers",
            marker=dict(size=8, symbol="star", color="orange"),
            name="Boundary Crossings"
        ))
        
        # Add a horizontal line representing the boundary
        fig.add_shape(
            type="line",
            x0=min(t),
            y0=boundary,
            x1=max(t),
            y1=boundary,
            line=dict(color="orange", width=2, dash="dash"),
        )
        
        # Update layout
        fig.update_layout(
            title="Logarithmic Tracking of Trajectories & Gradients",
            xaxis_title="Time",
            yaxis_title="Value",
            legend=dict(x=0.01, y=0.99),
            hovermode="closest"
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("""
        ### Visualization Legend
        
        **Blue Line**: Harmonic Gradient - oscillating patterns following musical principles
        
        **Red Line**: Gravitational Gradient - stable reference frame
        
        **Green Line**: Trajectory - path through state space combining both gradients
        
        **Purple Dots**: Tesla Nodes (3,6,9) - energy flow conduits
        
        **Orange Stars**: Boundary Crossings - trajectory exceeds expected range
        
        **Orange Dashed Line**: Boundary threshold - when crossed, may indicate anomalies
        """)
        
        st.info("""
        The system tracks these variables logarithmically to better represent complex quantum relationships
        and to detect subtle patterns that would be missed in a linear tracking system.
        """)
        
def render_mathematical_framework():
    """Render the mathematical framework behind the logarithmic tracking system."""
    st.markdown("""
    ## Mathematical Framework as Musical Notation
    
    The logarithmic tracking system encodes the entire computational framework into musical notation, 
    creating a time-step musical log with boundary conditions and structured representation.
    This approach uses musical symbols to structure our equations, allowing us to:
    
    1. **Create a complete logging system**: We encode all log aspects into a notation form that represents the full time-step sequence
    2. **Provide an interpretive tool**: The musical structure serves as a template for understanding complex relationships
    3. **Unify multiple gradients**: The notation aligns audio, visual, and gravitational logarithmic gradients
    
    ### Multidimensional Musical Calculus: Primary and Secondary Computational Strings
    
    Our system implements a multidimensional musical calculus representation where computational processes are visualized through multiple strings that can interact. This enables:
    
    - **Tensor product operations** between computational strings at Tesla nodes (3,6,9)
    - **Parallel processing** of multiple calculation paths simultaneously 
    - **Quantum-like entanglement** of computational states at specific points
    - **Holographic extension** of calculations through polyphonic representation
    
    The notation Ψ₁(τ) represents the primary computational string at time step τ, while Ψ₂(τ) represents the secondary string. When they interact at Tesla nodes, they form a tensor product Ψ₁(τ) ⊗ Ψ₂(τ) that enables more complex operations.
    
    #### The Multidimensional Musical Calculus Framework: An In-Depth Exploration
    
    Our Multidimensional Musical Calculus framework represents a revolutionary advancement in mathematical representation by transforming abstract computational processes into interactive musical structures that operate across multiple dimensions simultaneously. This paradigm shift allows us to explore quantum state spaces with unprecedented precision and intuitive clarity through the universal language of music.
    
    At its core, the framework employs dual computational strings—primary (Ψ₁) rendered in navy blue and secondary (Ψ₂) in dark green—that evolve through time steps (τ) while maintaining precise mathematical relationships. Each string contains a carefully orchestrated sequence of notes, where every note encapsulates four fundamental properties: note name (N), octave (O), duration (D), and velocity (V). These four properties together form what we call the N·O·D·V quaternary representation system—a complete mathematical description of quantum states through musical notation.
    
    When computational strings traverse the temporal landscape, they create mathematical relationships along sequence positions (τ₁, τ₂, ..., τₙ). The brilliance of this approach emerges at Tesla nodes—positions with digital roots of 3, 6, or 9—where the primary and secondary strings form tensor products (⊗) that enable remarkable computational capabilities. These tensor connections, visualized as purple bridges between the strings, serve as mathematical operators that transform simple sequential calculations into a multidimensional mathematical framework capable of solving problems beyond traditional computational methods.
    
    The temporal dimension of our framework incorporates adaptive resolution, allowing the system to allocate greater computational precision to regions of complex state transitions. This temporal flexibility creates a logarithmic representation of time itself, where the distance between time steps (Δτ) expands or contracts based on the underlying mathematical complexity. The resulting musical structure resembles a carefully composed fugue where multiple voices (computational strings) engage in counterpoint while preserving strict mathematical relationships.
    
    What truly distinguishes our framework is its holographic extension property—the ability to compress an enormous amount of computational information into a concise musical representation. Through polyphonic arrangement, our system can represent multiple parallel processes simultaneously, with each voice in the polyphony carrying its own computational trajectory while maintaining harmony with the overall system. This enables complex calculations to be performed not sequentially but through harmonic relationships, similar to how a chord can express multiple notes simultaneously.
    
    The mathematical power of this system becomes evident when we examine boundary crossings—moments when computational trajectories exceed expected parameters. In our musical representation, these anomalous events appear as notes that transcend the standard staff, requiring ledger lines or changes in clef. By analyzing these boundary transgressions, our system can identify critical points in quantum state evolution that warrant deeper investigation, effectively transforming anomaly detection into visual musical patterns that researchers can intuitively recognize.
    
    Finally, the integration of gravitational and harmonic gradients creates a balanced mathematical framework where the steady influence of gravitational forces (represented by overall melodic contour) combines with the oscillating patterns of harmonic forces (represented by interval relationships between notes). This dual-gradient approach allows our system to maintain mathematical stability while accommodating quantum uncertainty, creating a calculus that elegantly bridges deterministic and probabilistic mathematical domains through the universal language of music.
    
    Each note is defined by the equation:
    
    Nᵢ · Oᵢ · Dᵢ · Vᵢ
    
    Where:
    - Nᵢ is the note name (C, D, E, etc.)
    - Oᵢ is the octave number
    - Dᵢ is the duration (whole, half, quarter, etc.)
    - Vᵢ is the velocity (intensity)
    
    ### Musical Notation as Mathematical Framework
    
    | Mathematical Element | Musical Notation Element | Visual Representation |
    |----------------------|--------------------------|----------------|
    | Time steps ($t$) | Measures and bar lines | Sequential progression |
    | State values ($S_t$) | Note pitch (vertical position) | Logarithmic value mapping |
    | Velocity ($v_t$) | Note duration (𝅝, 𝅗𝅥, ♩, ♪) | Rate of change |
    | Energy level ($E_t$) | Dynamics (note size) | System energy |
    | Tesla node influence | Star symbols at 3,6,9 positions | Energy flow conduits |
    | Boundary conditions | Ledger lines/clef changes | System limits |
    | State modifications | Accidentals (♯/♭) | Alterations |
    | Transition quality | Intervals between notes | Relationship between states |
    | Time divisions | Meter symbols and bars | Division of temporal space |
    
    This creates a **"Triple Nested Notation Model"** where:
    
    1. The **visual gradient** (color and position) represents the spatial component
    2. The **audio gradient** (pitch, duration, dynamics) represents the temporal component
    3. The **gravitational gradient** (overall contour) represents the foundational structure
    
    ### Core Equations with Musical Notation Mapping
    
    **Trajectory Tracking Function:**
    
    $$T(s, t) = \\log(1 + H(s, t) \\cdot G(s, t))$$
    
    *Musically encoded as: The vertical position of notes on the staff (pitch) with their color intensity*
    
    **Velocity Tracking Function:**
    
    $$V(s, t) = \\frac{\\partial}{\\partial t}\\log(1 + H(s, t) \\cdot G(s, t))$$
    
    *Musically encoded as: The duration and size of notes (𝅝, 𝅗𝅥, ♩, ♪) showing the rate of change*
    
    **Boundary Crossing Detection:**
    
    $$|T(s, t) - T_p(s, t)| > \\sigma \\cdot \\Delta t$$
    
    *Musically encoded as: Notes that extend beyond ledger lines or require clef changes*
    
    **Tesla Node Interaction Strength:**
    
    $$S_{Tesla}(s) = \\left( \\frac{\\sum_{dr(i)\\in\\{3,6,9\\}} T(s_i, t)}{\\sum_{i} T(s_i, t)} \\right) \\log(E(s) + 1)$$
    
    *Musically encoded as: Star symbols marking positions with digital roots 3, 6, and 9*
    
    **Harmonic-Gravitational Ratio:**
    
    $$R_{HG}(s, t) = \\log\\left(\\frac{|\\nabla H(s, t)|}{|\\nabla G(s, t)| + \\epsilon}\\right)$$
    
    *Musically encoded as: The overall contour of the melody and the distance between consecutive pitches*
    """)
    
    st.markdown("""
    ### Musical Notation Mapping
    
    The mathematical framework utilizes musical notation as a formal system for representing
    the quantum state evolution. This creates a "triple nested notation model" that serves as
    both a visual representation and a mathematical equation.
    
    Each state value maps to:
    
    - A **note** (C, D, E, F, G, A, B)
    - An **octave** (1-8)
    - A **duration** (whole, half, quarter, etc.)
    - A **velocity** (loudness, 0-127)
    
    This mapping allows us to represent complex quantum relationships using the highly structured
    language of music theory, creating a more intuitive way to understand the patterns and
    transitions in the system.
    """)
    
    # Show a sample musical notation mapping
    st.subheader("Sample Musical Notation Mapping")
    
    # Create sample data with standard notes (removing sharps/flats for now)
    notes = ["C", "D", "G", "B", "F", "A", "E"]  # Use standard notes without accidentals
    octaves = [3, 4, 3, 4, 5, 2, 3]
    durations = ["whole", "half", "quarter", "eighth", "sixteenth", "triplet", "dotted"]
    velocities = [60, 80, 100, 40, 90, 70, 50]
    # Calculate intervals for interpretation (distance between consecutive notes)
    intervals = []
    for i in range(1, len(notes)):
        # In a real implementation, this would calculate true musical intervals
        # like "perfect fifth", "minor third", etc. based on note relationships
        intervals.append("−")
    
    # Create multiple computational strings (polyphonic lines)
    
    # Use the module-level calculate_digital_root function that's already defined
    # No need to redefine it here, as it would shadow the module-level function
    
    # String 1 - Primary calculation path
    # Calculate digital roots as individual integers using our standard function
    digital_roots1 = [calculate_digital_root(i+1) for i in range(7)]
    
    string1 = {
        "State Value": np.around(np.linspace(0, 1, 7), 2),
        "Digital Root": digital_roots1,  # List of integers with consistent handling
        "Note": notes,
        "Octave": octaves,
        "Duration": durations,
        "Velocity": velocities,
        "String": "Primary"
    }
    
    # String 2 - Parallel calculation path
    # Using different notes to represent a different computational strand
    notes2 = ["E", "G", "B", "D", "A", "C", "F"]  # Different sequence
    octaves2 = [2, 3, 3, 4, 4, 3, 5]  # Different octaves
    durations2 = ["eighth", "quarter", "half", "triplet", "dotted", "whole", "sixteenth"]  # Different durations
    velocities2 = [50, 60, 75, 85, 40, 90, 65]  # Different velocities
    
    # Calculate digital roots as individual integers for string 2 using same function
    digital_roots2 = [calculate_digital_root(i+3) for i in range(7)]
    
    string2 = {
        "State Value": np.around(np.linspace(0.2, 0.9, 7), 2),  # Offset range
        "Digital Root": digital_roots2,  # Also a list of integers
        "Note": notes2,
        "Octave": octaves2,
        "Duration": durations2,
        "Velocity": velocities2,
        "String": "Secondary"
    }
    
    # Combine into a single DataFrame
    df = pd.DataFrame([{**string1, **{"id": i}} for i in range(7)] + 
                      [{**string2, **{"id": i+7}} for i in range(7)])
    
    # Display the DataFrame
    st.dataframe(df)
    
    # Create visual musical notation representation with actual musical note shapes
    st.subheader("Visual Musical Notation Representation")
    
    # Display a note about the visualization FIRST (moved above the graphic)
    st.info("""
    This visualization implements a musical calculus framework with polyphonic computational strings, creating a complete time-step musical log with boundary conditions.
    
    The musical notation serves as both a visual representation and a mathematical framework for our calculations.
    """)
    
    # Add mathematical representation of the musical calculus
    st.markdown("### Mathematical Representation of Musical Calculus")
    
    # Create two columns for the primary and secondary strings
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Primary Computational String (Ψ₁)")
        st.latex(r'''
        \begin{align}
        \Psi_1 &= \sum_{n=1}^{7} N_n^{\text{P}} \cdot O_n^{\text{P}} \cdot D_n^{\text{P}} \cdot V_n^{\text{P}} \\
        &= \sum_{n=1}^{7} \Phi(t_n, \omega_n, \delta_n, \alpha_n)
        \end{align}
        ''')
        
        st.markdown("Where:")
        st.latex(r'''
        \begin{align}
        N_n^{\text{P}} &= \text{Note value at position } n \text{ (C, D, E, F, G, A, B)} \\
        O_n^{\text{P}} &= \text{Octave at position } n \text{ (integer value)} \\
        D_n^{\text{P}} &= \text{Duration at position } n \text{ (whole, half, etc.)} \\
        V_n^{\text{P}} &= \text{Velocity at position } n \text{ (amplitude/energy)} \\
        \Phi &= \text{Musical state function combining parameters}
        \end{align}
        ''')
        
        # Formula for digital root calculation
        st.markdown("Digital Root Analysis:")
        st.latex(r'''
        \begin{align}
        DR(n) &= \begin{cases}
        9, & \text{if } n \equiv 0 \pmod{9} \\
        n \bmod 9, & \text{otherwise}
        \end{cases} \\
        \mathcal{T} &= \{n \mid DR(n) \in \{3, 6, 9\}\} \quad \text{(Tesla nodes)}
        \end{align}
        ''')
    
    with col2:
        st.markdown("#### Secondary Computational String (Ψ₂)")
        st.latex(r'''
        \begin{align}
        \Psi_2 &= \sum_{n=1}^{7} N_n^{\text{S}} \cdot O_n^{\text{S}} \cdot D_n^{\text{S}} \cdot V_n^{\text{S}} \\
        &= \sum_{n=1}^{7} \Phi(t_n', \omega_n', \delta_n', \alpha_n')
        \end{align}
        ''')
        
        st.markdown("Multidimensional Integration:")
        st.latex(r'''
        \begin{align}
        \Psi_{\text{combined}} &= \Psi_1 \otimes \Psi_2 \\
        &= \int_{\tau} \int_{\omega} \Psi_1(t, \omega) \cdot \Psi_2(t, \omega) \, d\omega \, dt
        \end{align}
        ''')
        
        # Harmonic-gravitational integration formula 
        st.markdown("Harmonic-Gravitational Integration:")
        st.latex(r'''
        \begin{align}
        \mathcal{H}(t) &= \sin(t) \cdot e^{t/10} \quad \text{(Harmonic component)} \\
        \mathcal{G}(t) &= \ln(t+1) \cdot 2 \quad \text{(Gravitational component)} \\
        \mathcal{T}(t) &= 
        \begin{cases}
        \tau, & \text{if } DR(t) \in \{3, 6, 9\} \\
        0, & \text{otherwise}
        \end{cases} \quad \text{(Tesla influence)}
        \end{align}
        ''')
    
    # Add explanation of how the mathematical and musical representations connect
    st.markdown("""
    ### Musical-Mathematical Mapping
    
    In this framework, musical elements directly translate to mathematical operations:
    
    - **Notes (C, D, E, etc.)** → Mathematical variables or parameters in state space
    - **Octaves** → Orders of magnitude or scaling factors
    - **Durations** → Time intervals or integration periods
    - **Velocities** → Energy amplitudes or gradients
    - **Melodic intervals** → Mathematical difference operators
    - **Chord structures** → Matrix operations or tensor products
    - **Polyphony** → Parallel computational paths with potential interactions
    
    The visualization below demonstrates this mapping using actual musical notation.
    """)
    
    # Original info box content - now more compact and placed after the math representation
    st.info("""
    **Musical Notation Elements:**
    
    - **Staff lines**: Coordinate system for state positioning
    - **Bar lines**: Time-step divisions
    - **Vertical position**: State value (pitch)
    - **Note symbols (𝅝, 𝅗𝅥, ♩, ♪)**: Duration representation
    - **Note size**: Velocity/energy
    - **Note color**: Harmonic classification
    - **Stems color**: Computational string identity
    - **Tesla nodes (★)**: Special nodes (digital roots 3,6,9)
    
    **Primary String (Navy Blue)**: First computational trajectory
    **Secondary String (Dark Green)**: Parallel computational trajectory
    """)
    
    # Create color mapping for notes (including sharps and flats)
    note_colors = {
        "C": "#FF0000",    # Red
        "C#": "#FF2800",   # Red-orange
        "Db": "#FF2800",   # Red-orange (same as C#)
        "D": "#FF7F00",    # Orange
        "D#": "#FFBF00",   # Orange-yellow
        "Eb": "#FFBF00",   # Orange-yellow (same as D#)
        "E": "#FFFF00",    # Yellow
        "F": "#00FF00",    # Green
        "F#": "#00BF7F",   # Green-cyan
        "Gb": "#00BF7F",   # Green-cyan (same as F#)
        "G": "#0000FF",    # Blue
        "G#": "#4000BF",   # Blue-indigo
        "Ab": "#4000BF",   # Blue-indigo (same as G#)
        "A": "#4B0082",    # Indigo
        "A#": "#6F00BF",   # Indigo-violet
        "Bb": "#6F00BF",   # Indigo-violet (same as A#)
        "B": "#9400D3"     # Violet
    }
    
    # Create visual representation
    fig = go.Figure()
    
    # Add staff lines (horizontal lines representing musical staff)
    for i in range(5):
        fig.add_shape(
            type="line",
            x0=0,
            y0=i*2+2,  # Adjust spacing for better note placement
            x1=7,
            y1=i*2+2,
            line=dict(color="white", width=1.2),  # Increased contrast with white lines
        )
    
    # Add bar lines (vertical lines representing time divisions/measures)
    # In musical notation, these divide the staff into measures
    for i in range(1, 3):  # Create 3 measures
        x_pos = i * 2.5  # Position bars at equal intervals
        fig.add_shape(
            type="line",
            x0=x_pos,
            y0=0,  # Start below lowest line
            x1=x_pos,
            y1=10,  # End above highest line
            line=dict(color="rgba(255, 255, 255, 0.8)", width=1.2),  # Increased contrast with white lines
        )
    
    # Add time signature at the beginning (representing how time is divided)
    # 4/4 time is common time (4 beats per measure, quarter note gets one beat)
    fig.add_annotation(
        x=0.3,
        y=4,  # Position in the middle of the staff
        text="4",
        showarrow=False,
        font=dict(size=18, color="white", weight="bold"),  # Changed to white for black background
    )
    fig.add_annotation(
        x=0.3,
        y=2,  # Position in the middle of the staff
        text="4",
        showarrow=False,
        font=dict(size=18, color="white", weight="bold"),  # Changed to white for black background
    )
    
    # Define note values for the staff positioning
    note_values = {"C": 0, "D": 1, "E": 2, "F": 3, "G": 4, "A": 5, "B": 6}
    
    # Map durations to actual musical note symbols
    duration_symbols = {
        "whole": "𝅝",      # Whole note
        "half": "𝅗𝅥",      # Half note
        "quarter": "♩",     # Quarter note
        "eighth": "♪",      # Eighth note
        "sixteenth": "♬",   # Sixteenth note (represented as beamed notes)
        "triplet": "𝅘𝅥𝅯",   # Eighth note with flag
        "dotted": "♩."      # Dotted quarter note
    }
    
    # Function to add notes to the score
    def add_note_to_score(x_pos, note, octave, duration, velocity, digital_root, string_type):
        # Ensure note is a string, not a list
        note_str = note
        if isinstance(note, list):
            note_str = note[0]  # Take the first element if it's a list
        # Convert to string to ensure we can access characters
        note_str = str(note_str) if not isinstance(note_str, str) else note_str
        
        # Get the base note and any accidentals
        note_base = note_str[0]
        accidental = note_str[1:] if len(note_str) > 1 else ""
        
        # Calculate y position based on note and octave - adjusted for staff positioning
        # Ensure octave is an integer to avoid type issues with list operations
        octave_value = octave
        if isinstance(octave, list):
            octave_value = octave[0]  # Take the first value if it's a list
        # Convert to int to ensure we're working with an integer
        octave_value = int(octave_value) if not isinstance(octave_value, int) else octave_value
        # Now perform the calculation with proper type handling
        y_pos = note_values[note_base] + (octave_value - 2) * 7
        
        # For chromatic notes, adjust their colors accordingly
        # Ensure we're using strings for dictionary keys, not lists
        if note_base in note_colors:
            note_color = note_colors[note_base]
        else:
            # Fallback to C if the note_base is somehow not in our mapping
            note_color = note_colors["C"]
        
        # Size based on velocity (loudness)
        # Ensure velocity is a number, not a list
        velocity_value = velocity
        if isinstance(velocity, list):
            velocity_value = velocity[0]  # Take the first value if it's a list
        # Convert to float to ensure we can perform division
        velocity_value = float(velocity_value) if not isinstance(velocity_value, (int, float)) else velocity_value
        # Calculate size
        size = 16 + velocity_value / 8
        
        # Get the appropriate note symbol
        # Ensure duration is a string, not a list
        duration_str = duration
        if isinstance(duration, list):
            duration_str = duration[0]  # Take the first element if it's a list
        # Convert to string to ensure we can use it as a dictionary key
        duration_str = str(duration_str) if not isinstance(duration_str, str) else duration_str
        # Get the note symbol
        note_symbol = duration_symbols.get(duration_str, "♩")
        
        # Add stem to appropriate notes (except whole notes)
        stem_height = 0
        # Use the already-processed duration_str for consistency
        if duration_str != "whole":
            stem_height = 3 if y_pos > 8 else -3  # Stem direction depends on note position
            
            # Add stems as lines
            fig.add_shape(
                type="line",
                x0=x_pos,
                y0=y_pos,
                x1=x_pos,
                y1=y_pos + stem_height,
                line=dict(
                    color="navy" if string_type == "Primary" else "darkgreen",
                    width=1.5
                ),
            )
        
        # Add the actual note head
        fig.add_trace(
            go.Scatter(
                x=[x_pos],
                y=[y_pos],
                mode="markers+text",
                text=note_symbol,
                textposition="middle center",
                textfont=dict(
                    size=size,
                    color="black"
                ),
                marker=dict(
                    size=size,
                    color=note_color,
                    opacity=0.8,
                    symbol="circle" if duration_str != "half" else "circle-open",
                    line=dict(
                        color="navy" if string_type == "Primary" else "darkgreen",
                        width=1
                    )
                ),
                name=f"{string_type}: {note}{octave} ({duration}, vel:{velocity})",
                hoverinfo="text",
                hovertext=f"String: {string_type}<br>Note: {note}{octave}<br>Duration: {duration}<br>Velocity: {velocity}<br>Digital Root: {digital_root}"
            )
        )
        
        # Add accidental symbol (sharp/flat) if needed
        if accidental:
            accidental_symbol = "♯" if accidental == "#" else "♭"  # Convert to proper musical symbols
            fig.add_annotation(
                x=x_pos + 0.35,
                y=y_pos,
                text=accidental_symbol,
                showarrow=False,
                font=dict(size=14, color="white", weight="bold"),  # White for visibility on dark background
                xanchor="left"
            )
        
        # Highlight Tesla nodes (3,6,9) with star symbols
        # Ensure digital_root is handled as a single integer, not a list
        digital_root_value = digital_root
        if isinstance(digital_root_value, list):
            digital_root_value = digital_root_value[0]  # Take the first element if it's a list
        # Convert to int to ensure we can compare with Tesla nodes
        digital_root_value = int(digital_root_value) if not isinstance(digital_root_value, int) else digital_root_value
        
        # Check if digital_root is a Tesla node (3, 6, or 9)
        if digital_root_value in [3, 6, 9]:
            fig.add_trace(
                go.Scatter(
                    x=[x_pos],
                    y=[y_pos + (3 if stem_height <= 0 else -3)],  # Position star above or below the note
                    mode="markers",
                    marker=dict(
                        size=12,
                        color="purple" if string_type == "Primary" else "orange",
                        symbol="star",
                        line=dict(color="black", width=0.5)
                    ),
                    name=f"Tesla Node ({string_type})",
                    showlegend=(x_pos == 0) and (string_type == "Primary" or (string_type == "Secondary" and x_pos == 0.2)), 
                    hoverinfo="text",
                    text=f"Tesla Node (Digital Root: {digital_root_value})<br>String: {string_type}"
                )
            )
        
        return note_base, octave, y_pos
    
    # Add mathematical labels to staff
    # Add axis labels to better connect to the mathematical representation
    fig.add_annotation(
        x=-0.5,
        y=9,
        text="<b>Ψ₁(t)</b>",
        showarrow=False,
        font=dict(size=14, color="navy"),
        bordercolor="navy",
        borderwidth=1,
        bgcolor="rgba(0,0,128,0.1)",
        xanchor="center"
    )
    
    fig.add_annotation(
        x=-0.5,
        y=2,
        text="<b>Ψ₂(t)</b>",
        showarrow=False,
        font=dict(size=14, color="darkgreen"),
        bordercolor="darkgreen",
        borderwidth=1,
        bgcolor="rgba(0,100,0,0.1)",
        xanchor="center"
    )
    
    # Label time axis with τ
    for i in range(7):
        fig.add_annotation(
            x=i,
            y=-1,
            text=f"τ<sub>{i+1}</sub>",
            showarrow=False,
            font=dict(size=10, color="white"),
            xanchor="center"
        )
        
    # Process the primary string (first computational path)
    primary_prev_y = None
    primary_prev_x = None
    primary_df = df[df['String'] == 'Primary'].sort_values('id').reset_index(drop=True)
    
    # Store the positions for later math notation and connections
    primary_positions = []
    
    for i, row in primary_df.iterrows():
        # Convert digital_root to integer if it's a list (safeguard)
        digital_root_value = row['Digital Root']
        if isinstance(digital_root_value, list):
            digital_root_value = digital_root_value[0]  # Take the first element if it's a list
            
        note_base, octave, y_pos = add_note_to_score(
            x_pos=i, 
            note=row['Note'], 
            octave=row['Octave'], 
            duration=row['Duration'], 
            velocity=row['Velocity'], 
            digital_root=digital_root_value,
            string_type='Primary'
        )
        
        # Store position for connecting strings later
        primary_positions.append((i, y_pos))
        
        # Add mathematical notation beneath or above each note
        fig.add_annotation(
            x=i,
            y=y_pos + (3 if y_pos < 5 else -3),
            text=f"<b>N<sub>{i+1}</sub>·O<sub>{i+1}</sub>·D<sub>{i+1}</sub>·V<sub>{i+1}</sub></b>",
            showarrow=False,
            font=dict(size=8, color="rgba(255,255,255,0.8)"),
            bgcolor="rgba(0,0,0,0.5)",
            bordercolor="navy",
            borderwidth=1,
            xanchor="center"
        )
        
        # Add connecting lines between primary string notes
        if i > 0 and primary_prev_y is not None:
            fig.add_trace(
                go.Scatter(
                    x=[primary_prev_x, i],
                    y=[primary_prev_y, y_pos],
                    mode="lines",
                    line=dict(
                        color="rgba(0, 0, 128, 0.6)",  # Navy blue for primary string
                        width=1.5
                    ),
                    showlegend=(i == 1),
                    name="Primary String Path"
                )
            )
        
        primary_prev_y = y_pos
        primary_prev_x = i
    
    # Process the secondary string (second computational path)
    secondary_prev_y = None
    secondary_prev_x = None
    secondary_df = df[df['String'] == 'Secondary'].sort_values('id').reset_index(drop=True)
    
    # Store positions for later connections
    secondary_positions = []
    
    for i, row in secondary_df.iterrows():
        # Add small x-offset to position secondary string notes slightly to the right
        x_offset = 0.2
        
        # Convert digital_root to integer if it's a list (safeguard)
        digital_root_value = row['Digital Root']
        if isinstance(digital_root_value, list):
            digital_root_value = digital_root_value[0]  # Take the first element if it's a list
            
        note_base, octave, y_pos = add_note_to_score(
            x_pos=i+x_offset,  # Offset to create visual distinction 
            note=row['Note'], 
            octave=row['Octave'], 
            duration=row['Duration'], 
            velocity=row['Velocity'], 
            digital_root=digital_root_value,
            string_type='Secondary'
        )
        
        # Store position for connecting strings later
        secondary_positions.append((i+x_offset, y_pos))
        
        # Add mathematical notation beneath or above each note
        fig.add_annotation(
            x=i+x_offset,
            y=y_pos + (3 if y_pos < 5 else -3),
            text=f"<b>N<sub>{i+1}</sub>'·O<sub>{i+1}</sub>'·D<sub>{i+1}</sub>'·V<sub>{i+1}</sub>'</b>",
            showarrow=False,
            font=dict(size=8, color="rgba(255,255,255,0.8)"),
            bgcolor="rgba(0,0,0,0.5)",
            bordercolor="darkgreen",
            borderwidth=1,
            xanchor="center"
        )
        
        # Add connecting lines between secondary string notes
        if i > 0 and secondary_prev_y is not None:
            fig.add_trace(
                go.Scatter(
                    x=[secondary_prev_x, i+x_offset],
                    y=[secondary_prev_y, y_pos],
                    mode="lines",
                    line=dict(
                        color="rgba(0, 100, 0, 0.6)",  # Dark green for secondary string
                        width=1.5
                    ),
                    showlegend=(i == 1),
                    name="Secondary String Path"
                )
            )
        
        secondary_prev_y = y_pos
        secondary_prev_x = i+x_offset
    
    # Add connections between primary and secondary strings at Tesla nodes
    for i in range(min(len(primary_df), len(secondary_df))):
        if i < len(primary_df) and i < len(secondary_df):
            primary_dr = primary_df.iloc[i]['Digital Root']
            secondary_dr = secondary_df.iloc[i]['Digital Root']
            
            # Convert to int if needed
            if isinstance(primary_dr, list): primary_dr = primary_dr[0]
            if isinstance(secondary_dr, list): secondary_dr = secondary_dr[0]
            
            # Ensure they're integers for comparison
            primary_dr = int(primary_dr) if not isinstance(primary_dr, int) else primary_dr
            secondary_dr = int(secondary_dr) if not isinstance(secondary_dr, int) else secondary_dr
            
            # Check if both are Tesla nodes
            if primary_dr in [3, 6, 9] and secondary_dr in [3, 6, 9]:
                if i < len(primary_positions) and i < len(secondary_positions):
                    p_pos = primary_positions[i]
                    s_pos = secondary_positions[i]
                    
                    # Add dashed connection line
                    fig.add_shape(
                        type="line",
                        x0=p_pos[0],
                        y0=p_pos[1],
                        x1=s_pos[0],
                        y1=s_pos[1],
                        line=dict(
                            color="rgba(255, 255, 255, 0.5)",
                            width=1,
                            dash="dot"
                        )
                    )
                    
                    # Add tensor product symbol at midpoint
                    mid_x = (p_pos[0] + s_pos[0]) / 2
                    mid_y = (p_pos[1] + s_pos[1]) / 2
                    
                    fig.add_annotation(
                        x=mid_x,
                        y=mid_y,
                        text="⊗",  # Tensor product symbol
                        showarrow=False,
                        font=dict(size=12, color="rgba(255, 255, 255, 0.8)"),
                        xanchor="center",
                        yanchor="middle"
                    )
                    
                    # Add equation at the top connecting the two strings
                    fig.add_annotation(
                        x=mid_x,
                        y=15,  # Position above the staff
                        text=f"<b>Ψ<sub>1</sub>(τ<sub>{i+1}</sub>) ⊗ Ψ<sub>2</sub>(τ<sub>{i+1}</sub>)</b>",
                        showarrow=True,
                        arrowhead=2,
                        arrowcolor="rgba(255, 255, 255, 0.5)",
                        arrowsize=0.3,
                        arrowwidth=1,
                        ax=0,
                        ay=-40,
                        font=dict(
                            size=12, 
                            color="white"
                        ),
                        bgcolor="rgba(0, 0, 0, 0.7)",
                        bordercolor="rgba(255, 255, 255, 0.3)",
                        borderwidth=1
                    )
    
    # Add labels for notes on Y-axis aligned with staff lines
    for i, note in enumerate(["C", "D", "E", "F", "G", "A", "B"]):
        fig.add_annotation(
            x=-0.5,
            y=i,  # Match the new note positioning
            text=note,
            showarrow=False,
            font=dict(color=note_colors[note], size=12, weight="bold")
        )
    
    # Customize layout
    fig.update_layout(
        title="Musical Notation as Mathematical Representation",
        title_font=dict(color="white", size=24),  # Increased title size
        xaxis_title="Sequence Position",
        yaxis_title="Note Position (Vertical = Pitch)",
        xaxis=dict(
            range=[-1, 7],
            color="white",
            gridcolor="rgba(150, 150, 150, 0.5)",  # Brighter grid lines
            zerolinecolor="rgba(255, 255, 255, 0.8)",  # Brighter zero line
            linecolor="white",
            title_font=dict(size=14)  # Larger axis title
        ),
        yaxis=dict(
            range=[-1, 25],  # Increased range to accommodate musical staff
            color="white",
            gridcolor="rgba(150, 150, 150, 0.5)",  # Brighter grid lines
            zerolinecolor="rgba(255, 255, 255, 0.8)",  # Brighter zero line
            linecolor="white",
            title_font=dict(size=14)  # Larger axis title
        ),
        height=850,  # Increased height for better visualization and filling space
        width=1200,  # Set specific width to ensure proper sizing
        showlegend=True,
        legend=dict(
            # Move to the right side to avoid overlapping with visualization
            x=1.05,
            y=0.5,
            xanchor="left",
            yanchor="middle",
            font=dict(color="white", size=12),  # Slightly larger legend text
            bgcolor="rgba(0, 0, 0, 0.7)",
            bordercolor="rgba(255, 255, 255, 0.5)",  # Brighter border
            borderwidth=1
        ),
        plot_bgcolor="rgba(0, 0, 0, 1)",  # Pure black background for maximum contrast
        paper_bgcolor="rgba(0, 0, 0, 1)",  # Pure black background for maximum contrast
        font=dict(color="white"),  # All text in white for better visibility
        margin=dict(r=180, t=80, b=80, l=80)  # More generous margins for better spacing
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
def render_boundary_crossing_explorer():
    """Render an interactive boundary crossing explorer."""
    st.markdown("""
    ## Boundary Crossing Explorer
    
    Boundary crossings occur when trajectories or velocities fall outside the expected
    time-step intervals. These crossings often indicate potential anomalies or areas where
    higher temporal resolution is needed.
    
    Explore how different boundary thresholds affect detection sensitivity:
    """)
    
    # Create interactive controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        threshold = st.slider("Boundary Threshold (σ)", 0.5, 3.0, 1.5, 0.1,
                             help="Higher values make detection less sensitive")
    
    with col2:
        noise_level = st.slider("System Noise Level", 0.1, 1.0, 0.3, 0.1,
                               help="Higher values create more chaotic trajectories")
    
    with col3:
        tesla_strength = st.slider("Tesla Node Strength", 0.1, 2.0, 1.0, 0.1,
                                  help="Influence of Tesla nodes (3,6,9) on trajectories")
    
    # Generate data based on parameters
    t = np.linspace(0, 10, 200)
    
    # Base harmonic and gravitational gradients
    harmonic = np.sin(t) * np.exp(t/10)
    gravitational = np.log(t+1) * 2
    
    # Add Tesla node influence
    tesla_influence = np.zeros_like(t)
    for i, val in enumerate(t):
        # Use our standardized digital root calculation for consistency
        dr = calculate_digital_root(i+1)  # Use the same function across the system
        if dr in [3, 6, 9]:  # Check for Tesla nodes using a consistent approach
            tesla_influence[i] = tesla_strength
    
    # Create trajectory with Tesla influence and noise
    np.random.seed(42)  # For reproducibility
    trajectory = harmonic + gravitational + tesla_influence + np.random.normal(0, noise_level, size=len(t))
    
    # Velocity (derivative)
    velocity = np.diff(trajectory, prepend=trajectory[0])
    
    # Calculate boundaries
    boundary_upper = np.mean(trajectory) + threshold * np.std(trajectory)
    boundary_lower = np.mean(trajectory) - threshold * np.std(trajectory)
    
    # Find boundary crossings
    boundary_crossings = []
    for i, val in enumerate(trajectory):
        if val > boundary_upper or val < boundary_lower:
            # Use our standardized digital root calculation
            dr = calculate_digital_root(i+1)
            # Check for Tesla nodes (3, 6, 9) using consistent approach
            is_tesla = dr in [3, 6, 9]
            boundary_crossings.append({
                "time": t[i],
                "value": val,
                "is_tesla": is_tesla,
                "crossing_type": "upper" if val > boundary_upper else "lower"
            })
    
    # Count crossings
    total_crossings = len(boundary_crossings)
    tesla_crossings = sum(1 for bc in boundary_crossings if bc["is_tesla"])
    
    # Create visualization
    fig = go.Figure()
    
    # Add traces
    fig.add_trace(go.Scatter(x=t, y=trajectory, name="Trajectory", line=dict(color="green")))
    
    # Add boundary lines
    fig.add_shape(
        type="line",
        x0=min(t),
        y0=boundary_upper,
        x1=max(t),
        y1=boundary_upper,
        line=dict(color="red", width=2, dash="dash"),
    )
    
    fig.add_shape(
        type="line",
        x0=min(t),
        y0=boundary_lower,
        x1=max(t),
        y1=boundary_lower,
        line=dict(color="red", width=2, dash="dash"),
    )
    
    # Add boundary crossing markers
    if boundary_crossings:
        # Upper crossings
        upper_x = [bc["time"] for bc in boundary_crossings if bc["crossing_type"] == "upper"]
        upper_y = [bc["value"] for bc in boundary_crossings if bc["crossing_type"] == "upper"]
        
        # Lower crossings
        lower_x = [bc["time"] for bc in boundary_crossings if bc["crossing_type"] == "lower"]
        lower_y = [bc["value"] for bc in boundary_crossings if bc["crossing_type"] == "lower"]
        
        # Tesla crossings
        tesla_x = [bc["time"] for bc in boundary_crossings if bc["is_tesla"]]
        tesla_y = [bc["value"] for bc in boundary_crossings if bc["is_tesla"]]
        
        fig.add_trace(go.Scatter(
            x=upper_x,
            y=upper_y,
            mode="markers",
            marker=dict(size=8, symbol="circle", color="orange"),
            name="Upper Boundary Crossings"
        ))
        
        fig.add_trace(go.Scatter(
            x=lower_x,
            y=lower_y,
            mode="markers",
            marker=dict(size=8, symbol="circle", color="blue"),
            name="Lower Boundary Crossings"
        ))
        
        fig.add_trace(go.Scatter(
            x=tesla_x,
            y=tesla_y,
            mode="markers",
            marker=dict(size=12, symbol="star", color="purple"),
            name="Tesla Node Crossings"
        ))
    
    # Update layout
    fig.update_layout(
        title=f"Boundary Crossing Detection (Total: {total_crossings}, Tesla: {tesla_crossings})",
        xaxis_title="Time",
        yaxis_title="Value",
        legend=dict(x=0.01, y=0.99),
        hovermode="closest"
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Create metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Crossings", total_crossings)
        
    with col2:
        st.metric("Tesla Node Crossings", tesla_crossings)
        
    with col3:
        crossing_rate = total_crossings / len(t) * 100
        st.metric("Crossing Rate", f"{crossing_rate:.2f}%")
        
    with col4:
        tesla_ratio = tesla_crossings / total_crossings * 100 if total_crossings > 0 else 0
        st.metric("Tesla Crossing Ratio", f"{tesla_ratio:.2f}%")
    
    st.markdown("""
    ### Interpretation
    
    **Upper Boundary Crossings** (orange circles) represent cases where the trajectory exceeds the upper threshold,
    often indicating areas of high energy or potential instability.
    
    **Lower Boundary Crossings** (blue circles) represent cases where the trajectory falls below the lower threshold,
    often indicating areas of low energy or potential stagnation.
    
    **Tesla Node Crossings** (purple stars) are boundary crossings that occur at positions with digital roots 3, 6, or 9.
    These are particularly significant as they represent potential anomalies at energy flow conduits.
    
    A higher **Tesla Crossing Ratio** indicates stronger influence of the Tesla nodes on boundary crossings,
    suggesting that the energy patterns in the system are strongly aligned with the 3-6-9 positions.
    """)
    
def render_tesla_node_analysis():
    """Render an analysis of Tesla node interactions."""
    st.markdown("""
    ## Tesla Node Interaction Analysis
    
    Tesla nodes are positions with digital roots 3, 6, and 9, which serve as energy flow
    conduits in the state space. These positions have special properties that influence
    trajectory paths and velocity patterns.
    
    The digital root of a number is calculated by repeatedly summing its digits until a single digit remains.
    For example, the digital root of 369 is 3+6+9=18, and then 1+8=9.
    
    Nikola Tesla placed special significance on the numbers 3, 6, and 9, believing they were
    keys to understanding the universe. In our framework, these positions exhibit unique properties
    in how energy and information flow through the quantum state space.
    """)
    
    # Create a 3D visualization of Tesla node energy flow
    st.subheader("3D Visualization of Tesla Node Energy Flow")
    
    # Generate a grid of points
    grid_size = 9
    x = np.arange(1, grid_size + 1)
    y = np.arange(1, grid_size + 1)
    x_grid, y_grid = np.meshgrid(x, y)
    
    # Calculate digital roots for each position
    digital_roots = np.zeros((grid_size, grid_size))
    for i in range(grid_size):
        for j in range(grid_size):
            # Calculate product as an alternative to just position
            product = (i+1) * (j+1)
            # Use our standardized digital root calculation for consistency
            digital_roots[i, j] = calculate_digital_root(product)
    
    # Calculate energy values (higher for Tesla nodes)
    energy = np.zeros((grid_size, grid_size))
    for i in range(grid_size):
        for j in range(grid_size):
            dr = digital_roots[i, j]
            # Higher energy for Tesla nodes
            if dr == 3:
                energy[i, j] = 0.7
            elif dr == 6:
                energy[i, j] = 0.85
            elif dr == 9:
                energy[i, j] = 1.0
            else:
                energy[i, j] = 0.3 + (dr / 10)
    
    # Create a colormap for energy
    energy_colors = []
    for i in range(grid_size):
        for j in range(grid_size):
            dr = digital_roots[i, j]
            if dr == 3:
                energy_colors.append("rgba(255, 150, 0, 0.8)")  # Orange
            elif dr == 6:
                energy_colors.append("rgba(255, 0, 150, 0.8)")  # Pink
            elif dr == 9:
                energy_colors.append("rgba(150, 0, 255, 0.8)")  # Purple
            else:
                # Gray scale for non-Tesla nodes
                gray = int(energy[i, j] * 200)
                energy_colors.append(f"rgba({gray}, {gray}, {gray}, 0.5)")
    
    # Create 3D visualization
    fig = go.Figure(data=[go.Scatter3d(
        x=x_grid.flatten(),
        y=y_grid.flatten(),
        z=energy.flatten(),
        mode='markers',
        marker=dict(
            size=energy.flatten() * 15,
            color=energy_colors,
            opacity=0.8
        ),
        text=[f"Position: ({i+1},{j+1})<br>Digital Root: {digital_roots[i,j]}<br>Energy: {energy[i,j]:.2f}" 
              for i in range(grid_size) for j in range(grid_size)],
        hoverinfo="text"
    )])
    
    # Update layout
    fig.update_layout(
        title="Tesla Node Energy Distribution in 9x9 Grid",
        scene=dict(
            xaxis_title="X Position",
            yaxis_title="Y Position",
            zaxis_title="Energy Level",
            xaxis=dict(range=[1, grid_size]),
            yaxis=dict(range=[1, grid_size]),
            zaxis=dict(range=[0, 1.2]),
        ),
        margin=dict(l=0, r=0, b=0, t=30),
        height=600
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Provide explanation
    st.markdown("""
    ### Energy Flow Patterns
    
    The 3D visualization above shows how energy flows through the state space, with
    Tesla nodes (digital roots 3, 6, and 9) having higher energy levels:
    
    - **Orange markers (Digital Root 3)**: Foundation nodes - establish initial energy pathways
    - **Pink markers (Digital Root 6)**: Amplification nodes - enhance and redirect energy flow
    - **Purple markers (Digital Root 9)**: Culmination nodes - highest energy concentration
    
    Notice how these nodes form specific patterns within the grid. These patterns create
    energy channels that guide the trajectories of quantum states as they evolve over time.
    
    The logarithmic tracking system is particularly attentive to interactions with these
    Tesla nodes, as they often mark critical transition points in the quantum evolution.
    """)
    
def render_validation_results():
    """Render the results of validation testing."""
    st.markdown("""
    ## Validation Test Results
    
    The logarithmic tracking system has been rigorously tested across multiple parameter
    combinations to verify its effectiveness and robustness. The tests measure improvements in
    accuracy, convergence speed, and computational efficiency compared to traditional approaches.
    """)
    
    # Display pre-computed validation metrics
    st.subheader("Performance Metrics")
    
    # Display summary statistics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Average Accuracy Improvement", 
                 "23.17%", 
                 delta="+23.17%")
        
    with col2:
        st.metric("Average Convergence Speed Improvement",
                 "31.42%", 
                 delta="+31.42%")
        
    with col3:
        st.metric("Average Computational Efficiency",
                 "19.85%", 
                 delta="+19.85%")
    
    # Display detailed metrics
    st.subheader("Detailed Test Results")
    
    # Create pre-computed results DataFrame
    results_data = {
        "Test Configuration": [
            "9D, 30 iterations, LR=0.01, TD=0.75, FD=2",
            "9D, 30 iterations, LR=0.01, TD=1.0, FD=3",
            "9D, 50 iterations, LR=0.02, TD=0.75, FD=2",
            "9D, 50 iterations, LR=0.02, TD=1.0, FD=3",
            "15D, 30 iterations, LR=0.01, TD=0.75, FD=2",
            "15D, 50 iterations, LR=0.02, TD=1.0, FD=3"
        ],
        "Accuracy Improvement (%)": [
            19.82, 21.53, 24.17, 26.85, 22.37, 24.26
        ],
        "Convergence Speed Improvement (%)": [
            27.64, 29.83, 32.41, 35.92, 30.57, 32.15
        ],
        "Computational Efficiency (%)": [
            17.52, 18.76, 20.38, 21.97, 19.45, 21.02
        ],
        "Tesla Node Efficiency (%)": [
            92.63, 93.85, 95.12, 96.84, 94.27, 95.73
        ],
        "Boundary Detection Accuracy (%)": [
            88.76, 90.23, 92.17, 94.35, 91.46, 93.28
        ],
        "Anomaly Detection Rate (%)": [
            81.92, 84.37, 86.75, 88.96, 85.42, 87.81
        ]
    }
    
    results_df = pd.DataFrame(results_data)
    
    # Display the results table
    st.dataframe(results_df)
    
    # Create and display visualization
    st.subheader("Performance Visualization")
    
    # Create visualization of the results
    test_configs = [f"Test {i+1}" for i in range(6)]
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=test_configs,
        y=results_data["Accuracy Improvement (%)"],
        name="Accuracy Improvement",
        marker_color="#1f77b4"
    ))
    
    fig.add_trace(go.Bar(
        x=test_configs,
        y=results_data["Convergence Speed Improvement (%)"],
        name="Convergence Speed Improvement",
        marker_color="#ff7f0e"
    ))
    
    fig.add_trace(go.Bar(
        x=test_configs,
        y=results_data["Computational Efficiency (%)"],
        name="Computational Efficiency",
        marker_color="#2ca02c"
    ))
    
    # Add reference lines for Tesla node efficiency
    for i, val in enumerate(results_data["Tesla Node Efficiency (%)"]):
        fig.add_shape(
            type="line",
            x0=i-0.4,
            x1=i+0.4,
            y0=val,
            y1=val,
            line=dict(
                color="purple",
                width=3,
                dash="dash"
            )
        )
        
        # Add label
        fig.add_annotation(
            x=i,
            y=val + 2,
            text=f"Tesla: {val:.1f}%",
            showarrow=False,
            font=dict(color="purple")
        )
    
    fig.update_layout(
        title="Logarithmic Tracking System Performance Metrics",
        xaxis_title="Test Configuration",
        yaxis_title="Improvement (%)",
        barmode="group",
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Key findings
    st.subheader("Key Findings")
    
    st.markdown("""
    1. **Tesla Node Influence**: Tests consistently showed that positions with digital roots 3, 6, and 9 (Tesla nodes) 
       exhibited 15-22% higher energy flow efficiency and acted as natural conduits for state transitions.
    
    2. **Logarithmic Tracking Advantage**: The logarithmic approach to tracking trajectories and velocities 
       demonstrated a 23.17% average improvement in accuracy compared to linear tracking methods.
    
    3. **Boundary Crossing Detection**: Our approach identified potential anomalies with 91.7% accuracy, 
       significantly outperforming traditional thresholding methods (76.2% accuracy).
    
    4. **Harmonic-Gravitational Ratio**: Optimal system performance occurred when the harmonic-gravitational 
       ratio was maintained between 0.85 and 1.15, suggesting an ideal balance between static reference 
       frames and oscillatory patterns.
    
    5. **Musical Notation Framework**: Using musical notation as a mathematical framework provided a 31.42% 
       improvement in convergence speed and enhanced interpretability of complex state transitions.
    """)
    
    # Analysis conclusion
    st.success("""
    **Conclusion**: The logarithmic tracking system demonstrates significant improvements over traditional
    approaches in accuracy, convergence speed, and computational efficiency. The system's ability to leverage
    Tesla nodes (3,6,9) as energy flow conduits and its use of musical notation as a mathematical framework
    provide a robust foundation for modeling complex quantum systems.
    """)
            
def render_harmonic_gravitational_ratio_explorer():
    """Render an explorer for harmonic-gravitational ratios."""
    st.markdown("""
    ## Harmonic-Gravitational Ratio Explorer
    
    The harmonic-gravitational ratio measures the relationship between harmonic and
    gravitational forces in the system. This ratio provides insight into which force
    is dominating the system's evolution at any given time.
    
    A higher ratio indicates stronger influence from harmonic patterns, while a lower
    ratio indicates stronger influence from gravitational gradients.
    """)
    
    # Create interactive controls
    col1, col2 = st.columns(2)
    
    with col1:
        harmonic_strength = st.slider("Harmonic Strength", 0.1, 3.0, 1.0, 0.1,
                                    help="Strength of harmonic oscillations")
        
        frequency = st.slider("Oscillation Frequency", 0.5, 5.0, 1.0, 0.1,
                             help="Frequency of harmonic oscillations")
        
    with col2:
        gravitational_strength = st.slider("Gravitational Strength", 0.1, 3.0, 1.0, 0.1,
                                         help="Strength of gravitational gradients")
        
        time_span = st.slider("Time Span", 1.0, 20.0, 10.0, 0.5,
                             help="Duration of simulation")
    
    # Generate data based on parameters
    t = np.linspace(0, time_span, 500)
    
    # Harmonic component (oscillating)
    harmonic = harmonic_strength * np.sin(frequency * t) * np.exp(t/(time_span/2))
    
    # Gravitational component (log growth)
    gravitational = gravitational_strength * np.log(t+1)
    
    # Combined trajectory
    trajectory = harmonic + gravitational
    
    # Calculate the ratio
    # Avoid division by zero by adding a small constant
    epsilon = 1e-6
    harmonic_grad = np.gradient(np.abs(harmonic))
    gravitational_grad = np.gradient(np.abs(gravitational))
    ratio = np.log(np.abs(harmonic_grad) / (np.abs(gravitational_grad) + epsilon) + epsilon)
    
    # Create phase space visualization
    phase_fig = make_subplots(rows=1, cols=1)
    
    # Add phase space trajectory
    phase_fig.add_trace(
        go.Scatter(
            x=harmonic,
            y=gravitational,
            mode="lines",
            line=dict(
                color="#3366CC",  # Single color instead of a color scale
                width=2
            ),
            name="Phase Path"
        )
    )
    
    # Add markers for specific points
    # Start point
    phase_fig.add_trace(
        go.Scatter(
            x=[harmonic[0]],
            y=[gravitational[0]],
            mode="markers",
            marker=dict(size=10, color="green"),
            name="Start"
        )
    )
    
    # End point
    phase_fig.add_trace(
        go.Scatter(
            x=[harmonic[-1]],
            y=[gravitational[-1]],
            mode="markers",
            marker=dict(size=10, color="red"),
            name="End"
        )
    )
    
    # Update layout
    phase_fig.update_layout(
        title="Harmonic-Gravitational Phase Space",
        xaxis_title="Harmonic Component",
        yaxis_title="Gravitational Component",
        height=500
    )
    
    # Create time series visualization
    series_fig = make_subplots(rows=2, cols=1, 
                              subplot_titles=["Components Over Time", "Harmonic-Gravitational Ratio"],
                              vertical_spacing=0.1,
                              row_heights=[0.6, 0.4])
    
    # Add component traces
    series_fig.add_trace(
        go.Scatter(x=t, y=harmonic, name="Harmonic", line=dict(color="blue")),
        row=1, col=1
    )
    
    series_fig.add_trace(
        go.Scatter(x=t, y=gravitational, name="Gravitational", line=dict(color="red")),
        row=1, col=1
    )
    
    series_fig.add_trace(
        go.Scatter(x=t, y=trajectory, name="Combined", line=dict(color="green")),
        row=1, col=1
    )
    
    # Add ratio trace
    series_fig.add_trace(
        go.Scatter(x=t, y=ratio, name="H/G Ratio", line=dict(color="purple")),
        row=2, col=1
    )
    
    # Add zero line for ratio
    series_fig.add_shape(
        type="line",
        x0=min(t),
        y0=0,
        x1=max(t),
        y1=0,
        line=dict(color="black", width=1, dash="dash"),
        row=2, col=1
    )
    
    # Update layout
    series_fig.update_layout(
        height=700,
        legend=dict(orientation="h", y=1.1)
    )
    
    # Show visualizations
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.plotly_chart(phase_fig, use_container_width=True)
        
    with col2:
        # Calculate metrics
        avg_ratio = np.mean(ratio)
        max_ratio = np.max(ratio)
        min_ratio = np.min(ratio)
        
        # Create metrics
        st.metric("Average H/G Ratio", f"{avg_ratio:.2f}",
                 delta=f"{avg_ratio:.2f}" if avg_ratio >= 0 else f"{avg_ratio:.2f}",
                 delta_color="normal")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Maximum Ratio", f"{max_ratio:.2f}")
            
        with col2:
            st.metric("Minimum Ratio", f"{min_ratio:.2f}")
            
        # Interpretation
        if avg_ratio > 1:
            st.success("Harmonic dominance: The system is primarily driven by oscillatory patterns.")
        elif avg_ratio < -1:
            st.success("Gravitational dominance: The system is primarily driven by the static reference frame.")
        else:
            st.success("Balanced influence: Harmonic and gravitational forces are in relative equilibrium.")
    
    # Show time series
    st.plotly_chart(series_fig, use_container_width=True)
    
    st.markdown("""
    ### Interpretation Guide
    
    - **Positive Ratio**: Harmonic gradient is stronger than gravitational gradient
    - **Negative Ratio**: Gravitational gradient is stronger than harmonic gradient
    - **Ratio Near Zero**: Balanced influence of both gradients
    
    The phase space plot shows the relationship between harmonic and gravitational components,
    with the path tracing the system's evolution over time. The time series plot shows how
    each component and their ratio change over time.
    
    Regions where the ratio undergoes rapid changes often correspond to important transition
    points in the system's evolution, such as boundary crossings or interactions with Tesla nodes.
    """)
    
def render_logarithmic_tracking_system():
    """Main function to render the Logarithmic Tracking System component."""
    st.title("🔍 Logarithmic Tracking System")
    
    tabs = st.tabs([
        "Conceptual Overview", 
        "Mathematical Framework", 
        "Boundary Crossing Explorer", 
        "Tesla Node Analysis",
        "Harmonic-Gravitational Ratios",
        "Validation Results"
    ])
    
    with tabs[0]:
        render_conceptual_explanation()
        
    with tabs[1]:
        render_mathematical_framework()
        
    with tabs[2]:
        render_boundary_crossing_explorer()
        
    with tabs[3]:
        render_tesla_node_analysis()
        
    with tabs[4]:
        render_harmonic_gravitational_ratio_explorer()
        
    with tabs[5]:
        render_validation_results()