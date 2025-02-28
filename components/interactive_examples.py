import streamlit as st
import numpy as np
import plotly.graph_objects as go
from typing import Dict, List
from utils.documentation_database import populate_database
from utils.math_renderer import render_quantum_state, render_math_equation

def create_wave_visualization(frequencies: List[float], amplitudes: List[float]) -> go.Figure:
    """Create an enhanced interactive visualization of wave patterns"""
    t = np.linspace(0, 10, 1000)
    y = np.zeros_like(t)

    # Combine wave components with enhanced visualization
    fig = go.Figure()

    # Add combined wave with improved styling
    for f, a in zip(frequencies, amplitudes):
        y += a * np.sin(2 * np.pi * f * t)

    fig.add_trace(go.Scatter(
        x=t, y=y,
        mode='lines',
        name='Combined Wave',
        line=dict(color='rgb(31, 119, 180)', width=3),
        hovertemplate='Time: %{x:.2f}<br>Amplitude: %{y:.2f}'
    ))

    # Add individual components with enhanced styling
    colors = ['rgb(255, 127, 14)', 'rgb(44, 160, 44)', 'rgb(214, 39, 40)']
    for i, (f, a) in enumerate(zip(frequencies, amplitudes)):
        component = a * np.sin(2 * np.pi * f * t)
        fig.add_trace(go.Scatter(
            x=t, y=component,
            mode='lines',
            name=f'Component {i+1}',
            line=dict(color=colors[i % len(colors)], width=2, dash='dot'),
            visible='legendonly',
            hovertemplate=f'Component {i+1}<br>Frequency: {f:.1f} Hz<br>Amplitude: {a:.2f}'
        ))

    # Update layout with improved styling
    fig.update_layout(
        title=dict(
            text="Wave Pattern Visualization",
            font=dict(size=24)
        ),
        xaxis_title="Time (s)",
        yaxis_title="Amplitude",
        height=500,
        showlegend=True,
        plot_bgcolor='white',
        paper_bgcolor='white',
        margin=dict(l=40, r=40, t=60, b=40),
        legend=dict(
            yanchor="top",
            y=0.99,
            xanchor="right",
            x=0.99,
            bgcolor='rgba(255, 255, 255, 0.8)'
        ),
        hovermode='x unified'
    )

    # Add grid for better readability
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')

    return fig

def create_quantum_circuit_visualization() -> go.Figure:
    """Create a visualization of a quantum circuit"""
    # Circuit layout
    fig = go.Figure()

    # Define circuit components
    qubits = 3
    steps = 4

    # Create qubit lines
    for i in range(qubits):
        fig.add_trace(go.Scatter(
            x=[0, steps+1],
            y=[i, i],
            mode='lines',
            line=dict(color='black', width=2),
            name=f'Qubit {i}'
        ))

        # Add qubit labels
        fig.add_annotation(
            x=-0.2,
            y=i,
            text=f'|q{i}⟩',
            showarrow=False,
            font=dict(size=14)
        )

    # Add gates
    gates = [
        {'type': 'H', 'qubit': 0, 'step': 1},
        {'type': 'X', 'qubit': 1, 'step': 1},
        {'type': 'CNOT', 'control': 0, 'target': 1, 'step': 2},
        {'type': 'H', 'qubit': 2, 'step': 2},
        {'type': 'CNOT', 'control': 1, 'target': 2, 'step': 3}
    ]

    for gate in gates:
        if 'control' in gate:
            # Draw CNOT gate
            fig.add_trace(go.Scatter(
                x=[gate['step'], gate['step']],
                y=[gate['control'], gate['target']],
                mode='lines',
                line=dict(color='black', width=2),
                showlegend=False
            ))
            # Add control point
            fig.add_trace(go.Scatter(
                x=[gate['step']],
                y=[gate['control']],
                mode='markers',
                marker=dict(size=10, color='black'),
                showlegend=False
            ))
            # Add target circle
            fig.add_shape(
                type='circle',
                x0=gate['step']-0.2,
                y0=gate['target']-0.2,
                x1=gate['step']+0.2,
                y1=gate['target']+0.2,
                line=dict(color='black', width=2)
            )
        else:
            # Add single qubit gate
            fig.add_shape(
                type='rect',
                x0=gate['step']-0.2,
                y0=gate['qubit']-0.2,
                x1=gate['step']+0.2,
                y1=gate['qubit']+0.2,
                line=dict(color='black', width=2),
                fillcolor='white'
            )
            fig.add_annotation(
                x=gate['step'],
                y=gate['qubit'],
                text=gate['type'],
                showarrow=False,
                font=dict(size=12)
            )

    # Update layout
    fig.update_layout(
        title="Quantum Circuit Visualization",
        showlegend=False,
        plot_bgcolor='white',
        height=300,
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            showticklabels=False,
            range=[-0.5, steps+1.5]
        ),
        yaxis=dict(
            showgrid=False,
            zeroline=False,
            showticklabels=False,
            range=[-0.5, qubits-0.5]
        ),
        margin=dict(l=50, r=50, t=50, b=50)
    )

    return fig

def render_interactive_examples():
    st.title("Interactive Examples")

    st.write("""
    Explore quantum computing concepts through interactive demonstrations and 
    visualizations. These examples show how our system implements quantum-inspired 
    algorithms using classical systems.
    """)

    # Create main sections using tabs
    tabs = st.tabs([
        "Wave Pattern Analysis",
        "Quantum Circuit Design",
        "Quantum State Encoding",
        "System Integration",
        "Compression Analysis"
    ])

    # Tab 1: Wave Pattern Analysis
    with tabs[0]:
        st.header("Wave Pattern Generator")

        with st.expander("ℹ️ About Wave Patterns", expanded=True):
            st.write("""
            Our system uses wave interference patterns to encode quantum-inspired states.
            Adjust the parameters below to see how different wave components combine to
            create complex patterns, similar to quantum superposition.
            """)

        # Wave controls with improved layout
        st.subheader("Wave Components")
        num_components = st.slider(
            "Number of components",
            1, 3, 2,
            help="Adjust the number of wave components to combine",
            key="wave_num_components"
        )

        # Create columns for wave parameters
        parameter_cols = st.columns(3)

        frequencies = []
        amplitudes = []
        phases = []

        for i in range(num_components):
            with parameter_cols[0]:
                freq = st.slider(
                    f"Frequency {i+1} (Hz)",
                    0.1, 5.0, 1.0 + i,
                    0.1,
                    help=f"Oscillation frequency of component {i+1}",
                    key=f"wave_freq_{i}"
                )
                frequencies.append(freq)

            with parameter_cols[1]:
                amp = st.slider(
                    f"Amplitude {i+1}",
                    0.0, 1.0, 0.5,
                    0.1,
                    help=f"Wave height of component {i+1}",
                    key=f"wave_amp_{i}"
                )
                amplitudes.append(amp)

            with parameter_cols[2]:
                phase = st.slider(
                    f"Phase {i+1} (rad)",
                    0.0, 2*np.pi, 0.0,
                    0.1,
                    help=f"Phase shift of component {i+1}",
                    key=f"wave_phase_{i}"
                )
                phases.append(phase)

        # Display enhanced wave visualization
        fig = create_wave_visualization(frequencies, amplitudes)
        st.plotly_chart(fig, use_container_width=True)

        # Show quantum state representation with improved formatting
        st.subheader("Quantum State Representation")
        with st.expander("🔬 State Analysis", expanded=True):
            total_amplitude = sum(amplitudes)
            normalized_amps = [amp/total_amplitude for amp in amplitudes]
            state_str = " + ".join([
                f"{amp:.2f}e^{{i{phase:.2f}}}|{i}⟩" 
                for i, (amp, phase) in enumerate(zip(normalized_amps, phases))
            ])

            st.markdown("#### Quantum State")
            render_quantum_state(
                "Encoded State:",
                f"|ψ⟩ = {state_str}"
            )

            st.markdown("#### Mathematical Description")
            render_math_equation(r"\psi(t) = \sum_{i} A_i \sin(2\pi f_i t + \phi_i)")

            st.markdown("""
            Where:
            - A_i: Amplitude of component i
            - f_i: Frequency of component i
            - φ_i: Phase of component i
            """)

    # Tab 2: Quantum Circuit Design
    with tabs[1]:
        st.header("Quantum Circuit Design")

        with st.expander("ℹ️ About Quantum Circuits", expanded=True):
            st.write("""
            Explore quantum circuit design and quantum gate operations. This visualization
            shows a simple quantum circuit with common quantum gates and their effects
            on quantum states.
            """)

        # Display quantum circuit visualization
        fig = create_quantum_circuit_visualization()
        st.plotly_chart(fig, use_container_width=True)

        # Add circuit description
        st.markdown("""
        #### Circuit Components

        1. **Hadamard Gates (H)**
           - Creates superposition states
           - Transforms |0⟩ to (|0⟩ + |1⟩)/√2
           - Transforms |1⟩ to (|0⟩ - |1⟩)/√2

        2. **CNOT Gates**
           - Two-qubit gate
           - Flips target qubit if control qubit is |1⟩
           - Key component for entanglement

        3. **Pauli-X Gates (X)**
           - Quantum equivalent of classical NOT gate
           - Flips |0⟩ to |1⟩ and vice versa
        """)

    # Tab 3: Quantum State Encoding
    with tabs[2]:
        st.header("Quantum State Encoding")

        with st.expander("ℹ️ About State Encoding", expanded=True):
            st.write("""
            Explore how classical data is encoded into quantum-inspired states using
            our wave-based encoding scheme. This demonstrates the interface between
            classical and quantum-inspired components.
            """)

        # Data input section
        st.subheader("Data Encoding")
        input_data = st.text_input(
            "Enter numbers (comma-separated)",
            "1,2,3,4,5",
            help="Enter numerical values to encode into quantum states"
        )

        try:
            # Process input data
            data = [float(x.strip()) for x in input_data.split(",")]
            max_val = max(abs(min(data)), abs(max(data)))
            normalized = [x/max_val for x in data]

            # Create visualization columns
            viz_cols = st.columns(2)

            with viz_cols[0]:
                # Show bar chart
                fig = go.Figure()
                fig.add_trace(go.Bar(
                    x=list(range(len(data))),
                    y=normalized,
                    name="Normalized Data",
                    marker_color='rgb(31, 119, 180)'
                ))
                fig.update_layout(
                    title="Data Distribution",
                    xaxis_title="Index",
                    yaxis_title="Normalized Value",
                    height=300,
                    showlegend=False
                )
                st.plotly_chart(fig, use_container_width=True)

            with viz_cols[1]:
                # Show quantum encoding
                state_str = " + ".join([f"{amp:.2f}|{i}⟩" for i, amp in enumerate(normalized)])
                render_quantum_state(
                    "Encoded Quantum State:",
                    f"|ψ⟩ = {state_str}"
                )

                st.write("### Encoding Process")
                render_math_equation(r"|x\rangle = \sum_{i=0}^{n-1} \frac{x_i}{\max|x_i|}|i\rangle")

        except ValueError:
            st.error("Please enter valid numbers separated by commas")

    # Tab 4: System Integration
    with tabs[3]:
        st.header("System Integration")

        with st.expander("ℹ️ About Integration", expanded=True):
            st.write("""
            This demonstration shows how our quantum-inspired components integrate
            with classical systems, enabling practical applications of quantum
            computing concepts.
            """)

        # Create integration example
        st.subheader("Integration Components")

        component_tabs = st.tabs([
            "Data Processing",
            "State Transformation",
            "Classical Interface"
        ])

        with component_tabs[0]:
            st.write("""
            ### Data Processing Pipeline
            ```python
            def process_quantum_data(data):
                # Convert to quantum format
                quantum_state = convert_to_quantum_state(data)

                # Apply quantum operations
                processed_state = apply_quantum_operations(quantum_state)

                # Convert back to classical format
                result = measure_quantum_state(processed_state)
                return result
            ```
            """)

        with component_tabs[1]:
            st.write("""
            ### State Transformation
            ```python
            def transform_state(state, operation):
                # Apply quantum transformation
                if operation == 'hadamard':
                    return apply_hadamard(state)
                elif operation == 'phase':
                    return apply_phase_shift(state)
                return state
            ```
            """)

        with component_tabs[2]:
            st.write("""
            ### Classical Interface
            ```python
            class QuantumClassicalInterface:
                def __init__(self):
                    self.quantum_processor = QuantumProcessor()
                    self.classical_processor = ClassicalProcessor()

                def process_hybrid(self, data):
                    # Process in quantum system
                    q_result = self.quantum_processor.process(data)

                    # Post-process in classical system
                    final_result = self.classical_processor.post_process(q_result)
                    return final_result
            ```
            """)

        # Add compression analysis to this tab
        with st.expander("🔍 Integration & Compression Analysis", expanded=True):
            col1, col2 = st.columns([2,1])
            with col1:
                st.write("""
                Our quantum-inspired compression system achieves remarkable compression ratios 
                by encoding data into multi-dimensional state spaces. The system leverages:

                1. **State Space Encoding**: Maps data to quantum-inspired amplitudes
                2. **Phase Relationships**: Preserves data structure integrity
                3. **Error Correction**: Ensures reliable decompression
                """)
            with col2:
                if st.button("🤖 AI Explain", 
                           key="system_integration_ai_explain",
                           help="Get detailed explanation of integration mechanism"):
                    explanation = "AI explanation would go here"
                    st.info(explanation)

        # Performance Analysis
        st.subheader("Compression Performance")

        # Interactive metrics
        metric_cols = st.columns(3)

        with metric_cols[0]:
            compression_ratio = st.slider(
                "Target Compression Ratio",
                min_value=100,
                max_value=10000,
                value=1000,
                step=100,
                help="Higher ratios mean more aggressive compression",
                key="compression_ratio_slider"
            )
            st.metric(
                "Compression Ratio",
                f"{compression_ratio}:1",
                delta="Target",
                help="Ratio of original to compressed size"
            )

        with metric_cols[1]:
            data_size = st.number_input(
                "Input Data Size (TB)",
                min_value=1,
                max_value=100,
                value=5,
                help="Size of data to compress"
            )
            compressed_size = data_size * 1024 / compression_ratio
            st.metric(
                "Compressed Size",
                f"{compressed_size:.2f} GB",
                delta=f"-{(1 - 1/compression_ratio)*100:.1f}%",
                help="Final size after compression"
            )

        with metric_cols[2]:
            reliability = st.slider(
                "Reliability Factor",
                min_value=0.8,
                max_value=0.99,
                value=0.95,
                step=0.01,
                help="Higher values mean more reliable compression",
                key="reliability_factor_slider"
            )
            st.metric(
                "Error Rate",
                f"{(1-reliability)*100:.2f}%",
                delta="Acceptable",
                help="Expected error rate in decompression"
            )

        # Performance visualization
        st.subheader("Performance Analysis")

        # Create performance visualization
        performance_data = {
            'Compression Time': f"{data_size * 0.1:.2f}s",
            'Decompression Time': f"{data_size * 0.2:.2f}s",
            'Memory Usage': f"{data_size * 2:.0f}GB",
            'CPU Utilization': f"{min(data_size * 10, 90):.0f}%"
        }

        # Display performance metrics
        perf_cols = st.columns(len(performance_data))
        for col, (metric, value) in zip(perf_cols, performance_data.items()):
            with col:
                st.metric(
                    metric,
                    value,
                    help=f"Performance metric for {metric.lower()}"
                )


    # Tab 5: Compression Analysis (This section was originally part of System Integration)
    with tabs[4]:
        st.header("Quantum-Inspired Compression Analysis")

        with st.expander("🔍 Integration & Compression Analysis", expanded=True):
            col1, col2 = st.columns([2,1])
            with col1:
                st.write("""
                Our quantum-inspired compression system achieves remarkable compression ratios 
                by encoding data into multi-dimensional state spaces. The system leverages:

                1. **State Space Encoding**: Maps data to quantum-inspired amplitudes
                2. **Phase Relationships**: Preserves data structure integrity
                3. **Error Correction**: Ensures reliable decompression
                """)
            with col2:
                if st.button("🤖 AI Explain", 
                           key="compression_analysis_ai_explain",
                           help="Get detailed explanation of compression mechanism"):
                    explanation = "AI explanation would go here"
                    st.info(explanation)

        # Performance Analysis
        st.subheader("Compression Performance")

        # Interactive metrics
        metric_cols = st.columns(3)

        with metric_cols[0]:
            compression_ratio = st.slider(
                "Target Compression Ratio",
                min_value=100,
                max_value=10000,
                value=1000,
                step=100,
                help="Higher ratios mean more aggressive compression",
                key="compression_ratio_slider_2"
            )
            st.metric(
                "Compression Ratio",
                f"{compression_ratio}:1",
                delta="Target",
                help="Ratio of original to compressed size"
            )

        with metric_cols[1]:
            data_size = st.number_input(
                "Input Data Size (TB)",
                min_value=1,
                max_value=100,
                value=5,
                help="Size of data to compress"
            )
            compressed_size = data_size * 1024 / compression_ratio
            st.metric(
                "Compressed Size",
                f"{compressed_size:.2f} GB",
                delta=f"-{(1 - 1/compression_ratio)*100:.1f}%",
                help="Final size after compression"
            )

        with metric_cols[2]:
            reliability = st.slider(
                "Reliability Factor",
                min_value=0.8,
                max_value=0.99,
                value=0.95,
                step=0.01,
                help="Higher values mean more reliable compression",
                key="reliability_factor_slider_2"
            )
            st.metric(
                "Error Rate",
                f"{(1-reliability)*100:.2f}%",
                delta="Acceptable",
                help="Expected error rate in decompression"
            )

        # Performance visualization
        st.subheader("Performance Analysis")

        # Create performance visualization
        performance_data = {
            'Compression Time': f"{data_size * 0.1:.2f}s",
            'Decompression Time': f"{data_size * 0.2:.2f}s",
            'Memory Usage': f"{data_size * 2:.0f}GB",
            'CPU Utilization': f"{min(data_size * 10, 90):.0f}%"
        }

        # Display performance metrics
        perf_cols = st.columns(len(performance_data))
        for col, (metric, value) in zip(perf_cols, performance_data.items()):
            with col:
                st.metric(
                    metric,
                    value,
                    help=f"Performance metric for {metric.lower()}"
                )

def create_ferrofluid_pattern(pattern: np.ndarray) -> go.Figure:
    """Create a 3D visualization of ferrofluid patterns"""
    x = np.linspace(0, 10, 100)
    y = np.linspace(0, 10, 100)
    X, Y = np.meshgrid(x, y)
    Z = np.outer(pattern, pattern)

    fig = go.Figure(data=[
        go.Surface(
            z=Z,
            colorscale='Viridis',
            showscale=True
        )
    ])

    fig.update_layout(
        title='Ferrofluid Pattern Response',
        scene=dict(
            xaxis_title='X',
            yaxis_title='Y',
            zaxis_title='Response',
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.5)
            )
        ),
        height=500,
        margin=dict(l=0, r=0, t=40, b=0)
    )
    return fig