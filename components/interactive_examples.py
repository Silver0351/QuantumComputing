import streamlit as st
import numpy as np
import plotly.graph_objects as go
from typing import Dict, List
from utils.documentation_database import populate_database
from utils.math_renderer import render_quantum_state, render_math_equation

def create_wave_visualization(frequencies: List[float], amplitudes: List[float]) -> go.Figure:
    """Create an interactive visualization of wave patterns"""
    t = np.linspace(0, 10, 1000)
    y = np.zeros_like(t)

    # Combine wave components
    for f, a in zip(frequencies, amplitudes):
        y += a * np.sin(2 * np.pi * f * t)

    # Create interactive plot
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=t, y=y, mode='lines', name='Combined Wave'))

    # Add individual wave components
    for i, (f, a) in enumerate(zip(frequencies, amplitudes)):
        component = a * np.sin(2 * np.pi * f * t)
        fig.add_trace(go.Scatter(
            x=t, y=component,
            mode='lines',
            name=f'Component {i+1}',
            visible='legendonly'
        ))

    fig.update_layout(
        title="Wave Pattern Visualization",
        xaxis_title="Time",
        yaxis_title="Amplitude",
        height=400,
        showlegend=True
    )
    return fig

def create_ferrofluid_pattern(pattern: np.ndarray) -> go.Figure:
    """Create a 3D visualization of ferrofluid patterns"""
    x = np.linspace(0, 10, 100)
    y = np.linspace(0, 10, 100)
    X, Y = np.meshgrid(x, y)

    Z = np.outer(pattern, pattern)  # Create 2D pattern

    fig = go.Figure(data=[go.Surface(z=Z)])
    fig.update_layout(
        title='Ferrofluid Pattern Response',
        scene=dict(
            xaxis_title='X',
            yaxis_title='Y',
            zaxis_title='Response'
        ),
        height=500
    )
    return fig

def render_interactive_examples():
    st.header("Interactive Examples")

    # Get concepts from database
    db = populate_database()
    all_docs = db.get_all_documents()

    # Group concepts by category
    concept_groups = {
        "Quantum Data Encoding": ["Cymatic Data Network", "Wave Pattern Analysis"],
        "Error Correction": ["Surface Codes", "Topological Protection"],
        "Circuit Operations": ["Quantum Gates", "State Preparation"],
        "System Integration": ["Classical-Quantum Interface", "Measurement"]
    }

    # Create tabs for different concept groups
    group_tabs = st.tabs(list(concept_groups.keys()))

    # Quantum Data Encoding tab
    with group_tabs[0]:
        st.subheader("Quantum-Inspired Data Encoding")
        st.write("""
        Explore how our system encodes information using wave patterns, 
        inspired by quantum mechanical principles. The Cymatic Data Network 
        demonstrates quantum-inspired data encoding through wave interference patterns.
        """)

        # Wave pattern generator
        st.write("### Wave Pattern Generator")
        st.write("""
        Adjust the frequency and amplitude components to see how different wave patterns 
        combine to create complex states. This mimics quantum superposition in our 
        classical system.
        """)

        num_components = st.slider("Number of wave components", 1, 5, 3)

        frequencies = []
        amplitudes = []
        phases = []

        cols = st.columns(3)
        for i in range(num_components):
            with cols[0]:
                freq = st.slider(f"Frequency {i+1}", 0.1, 5.0, 1.0, 0.1)
                frequencies.append(freq)
            with cols[1]:
                amp = st.slider(f"Amplitude {i+1}", 0.0, 1.0, 0.5, 0.1)
                amplitudes.append(amp)
            with cols[2]:
                phase = st.slider(f"Phase {i+1}", 0.0, 2*np.pi, 0.0, 0.1)
                phases.append(phase)

        # Show wave visualization
        fig = create_wave_visualization(frequencies, amplitudes)
        st.plotly_chart(fig)

        # Show corresponding quantum state
        total_amplitude = sum(amplitudes)
        normalized_amps = [amp/total_amplitude for amp in amplitudes]
        state_str = " + ".join([f"{amp:.2f}e^{{i{phase:.2f}}}|{i}⟩" 
                               for i, (amp, phase) in enumerate(zip(normalized_amps, phases))])

        st.write("### Quantum State Representation")
        st.write("""
        The wave pattern above can be represented as a quantum state, showing how our 
        classical system maps to quantum mechanical concepts.
        """)
        render_quantum_state("Encoded Quantum State:", f"|ψ⟩ = {state_str}")

        # Show mathematical formulation
        st.write("### Mathematical Formulation")
        render_math_equation(r"\psi(t) = \sum_{i} A_i \sin(2\pi f_i t + \phi_i)")
        st.write("""
        where:
        - A_i: Amplitude of component i
        - f_i: Frequency of component i
        - φ_i: Phase of component i
        """)

        # Ferrofluid response simulation
        st.write("### Ferrofluid Response Simulation")
        st.write("""
        The combined wave pattern creates a physical response in our ferrofluid medium, 
        demonstrating how quantum states can be physically represented.
        """)

        # Create pattern from wave components
        t = np.linspace(0, 10, 100)
        pattern = np.zeros_like(t)
        for f, a, p in zip(frequencies, amplitudes, phases):
            pattern += a * np.sin(2*np.pi*f*t + p)

        # Show ferrofluid pattern
        ferro_fig = create_ferrofluid_pattern(pattern)
        st.plotly_chart(ferro_fig)

    # Error Correction tab    
    with group_tabs[1]:
        st.subheader("Error Correction Demonstration")
        st.write("""
        Explore how our system protects quantum information using 
        topological error correction techniques. This demonstration shows
        how errors are detected and corrected in our quantum-inspired system.
        """)

        # Error correction simulation
        error_rate = st.slider("Error Rate (%)", 0, 100, 20)
        num_qubits = st.slider("Number of Physical Qubits", 3, 9, 3)

        # Show stabilizer measurements
        st.write("### Stabilizer Measurements")
        cols = st.columns(num_qubits-2)
        stabilizer_values = []
        for i, col in enumerate(cols):
            with col:
                value = st.selectbox(f"Stabilizer {i+1}", ["+1", "-1"], key=f"stab_{i}")
                stabilizer_values.append(value)

        st.write("### Error Syndrome")
        syndrome = "".join(["0" if v == "+1" else "1" for v in stabilizer_values])
        st.code(f"Error syndrome: {syndrome}")

        st.write("### Mathematical Description")
        render_math_equation(r"S_i = Z_i Z_{i+1} Z_{i+2}")
        st.write("Stabilizer operators detect errors by measuring parity between adjacent qubits")

    # Circuit Operations tab    
    with group_tabs[2]:
        st.subheader("Quantum Circuit Operations")
        st.write("""
        Experiment with quantum gates and observe their effects 
        on quantum states. This demonstrates how our system manipulates
        quantum information.
        """)

        # Gate selection
        gate = st.selectbox(
            "Select Quantum Gate",
            ["Hadamard", "CNOT", "Phase", "Toffoli"]
        )

        # Input state preparation
        st.write("### State Preparation")
        theta = st.slider("θ (polar angle)", 0.0, np.pi, np.pi/2, 0.01)
        phi = st.slider("φ (azimuthal angle)", 0.0, 2*np.pi, 0.0, 0.01)

        # Calculate state parameters
        alpha = np.cos(theta/2)
        beta = np.sin(theta/2) * np.exp(1j * phi)

        # Show input state
        render_quantum_state("Input State:", f"|ψ⟩ = {alpha:.2f}|0⟩ + {beta:.2f}|1⟩")

        # Show gate effect
        st.write("### Gate Operation")
        if gate == "Hadamard":
            out_alpha = (alpha + beta)/np.sqrt(2)
            out_beta = (alpha - beta)/np.sqrt(2)
            render_quantum_state("Output State:", f"|ψ⟩ = {out_alpha:.2f}|0⟩ + {out_beta:.2f}|1⟩")
            render_math_equation(r"H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}")

    # System Integration tab
    with group_tabs[3]:
        st.subheader("Classical-Quantum Interface")
        st.write("""
        Explore how classical data is converted into quantum states 
        and back using our Cymatic Data Network. This demonstrates
        the interface between classical and quantum-inspired components.
        """)

        # Data input
        st.write("### Data Encoding")
        st.write("""
        Enter comma-separated numbers to see how they are encoded into 
        quantum-inspired states using our wave-based encoding scheme.
        """)

        input_data = st.text_input("Enter numbers (comma-separated)", "1,2,3,4,5")
        try:
            data = [float(x.strip()) for x in input_data.split(",")]

            # Normalize data
            max_val = max(abs(min(data)), abs(max(data)))
            normalized = [x/max_val for x in data]

            # Create visualization
            fig = go.Figure()
            fig.add_trace(go.Bar(
                x=list(range(len(data))),
                y=normalized,
                name="Normalized Data"
            ))
            fig.update_layout(
                title="Data Encoding Visualization",
                xaxis_title="Index",
                yaxis_title="Normalized Value",
                height=400
            )
            st.plotly_chart(fig)

            # Show quantum encoding
            state_str = " + ".join([f"{amp:.2f}|{i}⟩" for i, amp in enumerate(normalized)])
            render_quantum_state("Encoded Quantum State:", f"|ψ⟩ = {state_str}")

            # Show encoding equation
            st.write("### Encoding Process")
            render_math_equation(r"|x\rangle = \sum_{i=0}^{n-1} \frac{x_i}{\max|x_i|}|i\rangle")
            st.write("""
            where:
            - x_i: Input data values
            - |i⟩: Basis states
            """)

        except ValueError:
            st.error("Please enter valid numbers separated by commas")