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
    
    for f, a in zip(frequencies, amplitudes):
        y += a * np.sin(2 * np.pi * f * t)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=t, y=y, mode='lines', name='Combined Wave'))
    fig.update_layout(
        title="Wave Pattern Visualization",
        xaxis_title="Time",
        yaxis_title="Amplitude",
        height=400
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
        inspired by quantum mechanical principles.
        """)
        
        # Wave pattern generator
        st.write("### Wave Pattern Generator")
        num_components = st.slider("Number of wave components", 1, 5, 3)
        
        frequencies = []
        amplitudes = []
        for i in range(num_components):
            col1, col2 = st.columns(2)
            with col1:
                freq = st.slider(f"Frequency {i+1}", 0.1, 5.0, 1.0, 0.1)
                frequencies.append(freq)
            with col2:
                amp = st.slider(f"Amplitude {i+1}", 0.0, 1.0, 0.5, 0.1)
                amplitudes.append(amp)
        
        # Show wave visualization
        fig = create_wave_visualization(frequencies, amplitudes)
        st.plotly_chart(fig)
        
        # Show corresponding quantum state
        total_amplitude = sum(amplitudes)
        normalized_amps = [amp/total_amplitude for amp in amplitudes]
        state_str = " + ".join([f"{amp:.2f}|{i}⟩" for i, amp in enumerate(normalized_amps)])
        render_quantum_state("Encoded Quantum State:", f"|ψ⟩ = {state_str}")
        
    # Error Correction tab
    with group_tabs[1]:
        st.subheader("Error Correction Demonstration")
        st.write("""
        See how our system protects quantum information using 
        topological error correction techniques.
        """)
        
        # Error correction simulation
        error_rate = st.slider("Error Rate (%)", 0, 100, 20)
        num_qubits = st.slider("Number of Physical Qubits", 3, 9, 3)
        
        st.write(f"""
        ### Surface Code Simulation
        - Using {num_qubits} physical qubits
        - Error rate: {error_rate}%
        - Logical qubit protected by surface code
        """)
        
        # Surface code visualization placeholder
        st.info("Surface code visualization coming soon!")
        
    # Circuit Operations tab    
    with group_tabs[2]:
        st.subheader("Quantum Circuit Operations")
        st.write("""
        Experiment with quantum gates and observe their effects 
        on quantum states.
        """)
        
        # Gate selection
        gate = st.selectbox(
            "Select Quantum Gate",
            ["Hadamard", "CNOT", "Phase", "Toffoli"]
        )
        
        # Input state preparation
        st.write("### Prepare Input State")
        alpha = st.slider("α coefficient", -1.0, 1.0, 1.0, 0.1)
        beta = (1 - alpha**2)**0.5
        
        # Show input and output states
        render_quantum_state("Input State:", f"|ψ⟩ = {alpha:.2f}|0⟩ + {beta:.2f}|1⟩")
        if gate == "Hadamard":
            out_alpha = (alpha + beta)/np.sqrt(2)
            out_beta = (alpha - beta)/np.sqrt(2)
            render_quantum_state("Output State:", f"|ψ⟩ = {out_alpha:.2f}|0⟩ + {out_beta:.2f}|1⟩")
            
    # System Integration tab
    with group_tabs[3]:
        st.subheader("Classical-Quantum Interface")
        st.write("""
        Explore how classical data is converted into quantum states 
        and back using our Cymatic Data Network.
        """)
        
        # Data input
        st.write("### Data Encoding")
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
            
        except ValueError:
            st.error("Please enter valid numbers separated by commas")
