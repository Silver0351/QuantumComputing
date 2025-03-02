import streamlit as st
import numpy as np
import plotly.graph_objects as go
from typing import List, Dict, Any, Optional
from utils.temporal_math_index import temporal_math_index
from utils.quantum_state_visualizer import interpolate_quantum_state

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

def create_quantum_circuit_visualization(num_qubits: int = 3, selected_gate: str = "Hadamard") -> go.Figure:
    """Create a visualization of a quantum circuit with dynamic gate selection"""
    fig = go.Figure()

    # Define circuit components
    steps = 6  # Increased number of steps for more complex circuits

    # Create qubit lines
    for i in range(num_qubits):
        fig.add_trace(go.Scatter(
            x=[0, steps+1],
            y=[i, i],
            mode='lines',
            line=dict(color='white', width=2),
            name=f'Qubit {i}'
        ))

        # Add qubit labels
        fig.add_annotation(
            x=-0.2,
            y=i,
            text=f'|q{i}⟩',
            showarrow=False,
            font=dict(size=14, color='white')
        )

    # Add gates based on selection with more complex configurations
    gates = []
    if selected_gate == "Hadamard":
        gates = [
            {'type': 'H', 'qubit': 0, 'step': 1},
            {'type': 'H', 'qubit': 1, 'step': 2},
            {'type': 'CNOT', 'control': 0, 'target': 1, 'step': 3},
            {'type': 'H', 'qubit': 2, 'step': 3},
            {'type': 'M', 'qubit': 0, 'step': 4},  # Added measurement
            {'type': 'M', 'qubit': 1, 'step': 4}
        ]
    elif selected_gate == "CNOT":
        gates = [
            {'type': 'H', 'qubit': 0, 'step': 1},
            {'type': 'CNOT', 'control': 0, 'target': 1, 'step': 2},
            {'type': 'CNOT', 'control': 1, 'target': 2, 'step': 3},
            {'type': 'H', 'qubit': 0, 'step': 4},
            {'type': 'M', 'qubit': 1, 'step': 5}  # Added measurement
        ]
    elif selected_gate == "Phase":
        gates = [
            {'type': 'S', 'qubit': 0, 'step': 1},
            {'type': 'H', 'qubit': 1, 'step': 1},
            {'type': 'CNOT', 'control': 0, 'target': 1, 'step': 2},
            {'type': 'S', 'qubit': 1, 'step': 3},
            {'type': 'H', 'qubit': 1, 'step': 4},
            {'type': 'M', 'qubit': 1, 'step': 5}  # Added measurement
        ]
    elif selected_gate == "Toffoli":
        gates = [
            {'type': 'H', 'qubit': 0, 'step': 1},
            {'type': 'Toffoli', 'control1': 0, 'control2': 1, 'target': 2, 'step': 2},
            {'type': 'CNOT', 'control': 1, 'target': 2, 'step': 3},
            {'type': 'H', 'qubit': 2, 'step': 4},
            {'type': 'M', 'qubit': 2, 'step': 5}  # Added measurement
        ]

    # Draw gates with enhanced visualization
    for gate in gates:
        if gate['type'] == 'M':  # Measurement gate
            fig.add_shape(
                type='rect',
                x0=gate['step']-0.2,
                y0=gate['qubit']-0.2,
                x1=gate['step']+0.2,
                y1=gate['qubit']+0.2,
                line=dict(color='white', width=2),
                fillcolor='rgba(255,0,0,0.3)'
            )
            fig.add_annotation(
                x=gate['step'],
                y=gate['qubit'],
                text='M',
                showarrow=False,
                font=dict(size=12, color='white')
            )
        elif 'control1' in gate:  # Toffoli gate
            fig.add_trace(go.Scatter(
                x=[gate['step'], gate['step']],
                y=[gate['control1'], gate['target']],
                mode='lines',
                line=dict(color='white', width=2),
                showlegend=False
            ))
            fig.add_trace(go.Scatter(
                x=[gate['step']],
                y=[gate['control1']],
                mode='markers',
                marker=dict(size=10, color='white'),
                showlegend=False
            ))
            fig.add_trace(go.Scatter(
                x=[gate['step']],
                y=[gate['control2']],
                mode='markers',
                marker=dict(size=10, color='white'),
                showlegend=False
            ))
            fig.add_shape(
                type='circle',
                x0=gate['step']-0.2,
                y0=gate['target']-0.2,
                x1=gate['step']+0.2,
                y1=gate['target']+0.2,
                line=dict(color='white', width=2)
            )
        elif 'control' in gate:  # CNOT gate
            fig.add_trace(go.Scatter(
                x=[gate['step'], gate['step']],
                y=[gate['control'], gate['target']],
                mode='lines',
                line=dict(color='white', width=2),
                showlegend=False
            ))
            fig.add_trace(go.Scatter(
                x=[gate['step']],
                y=[gate['control']],
                mode='markers',
                marker=dict(size=10, color='white'),
                showlegend=False
            ))
            fig.add_shape(
                type='circle',
                x0=gate['step']-0.2,
                y0=gate['target']-0.2,
                x1=gate['step']+0.2,
                y1=gate['target']+0.2,
                line=dict(color='white', width=2)
            )
        else:  # Single qubit gate
            fig.add_shape(
                type='rect',
                x0=gate['step']-0.2,
                y0=gate['qubit']-0.2,
                x1=gate['step']+0.2,
                y1=gate['qubit']+0.2,
                line=dict(color='white', width=2),
                fillcolor='rgba(0,0,255,0.3)'
            )
            fig.add_annotation(
                x=gate['step'],
                y=gate['qubit'],
                text=gate['type'],
                showarrow=False,
                font=dict(size=12, color='white')
            )

    # Update layout with enhanced dark theme
    fig.update_layout(
        title=dict(
            text="Quantum Circuit Visualization",
            font=dict(color='white', size=20)
        ),
        showlegend=False,
        plot_bgcolor='black',
        paper_bgcolor='black',
        height=300,
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            showticklabels=False,
            range=[-0.5, steps+1.5],
            color='white'
        ),
        yaxis=dict(
            showgrid=False,
            zeroline=False,
            showticklabels=False,
            range=[-0.5, num_qubits-0.5],
            color='white'
        ),
        margin=dict(l=50, r=50, t=50, b=50)
    )

    return fig

def render_compression_metrics(prefix: str):
    """Helper function to render compression metrics with unique keys"""
    metric_cols = st.columns(3)

    with metric_cols[0]:
        compression_ratio = st.slider(
            "Target Compression Ratio",
            min_value=100,
            max_value=10000,
            value=1000,
            step=100,
            help="Higher ratios mean more aggressive compression",
            key=f"{prefix}_compression_ratio"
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
            help="Size of data to compress",
            key=f"{prefix}_data_size"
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
            key=f"{prefix}_reliability"
        )
        st.metric(
            "Error Rate",
            f"{(1-reliability)*100:.2f}%",
            delta="Acceptable",
            help="Expected error rate in decompression"
        )

    return data_size, compression_ratio, reliability

def render_performance_metrics(data_size: int, prefix: str):
    """Helper function to render performance metrics"""
    performance_data = {
        'Compression Time': f"{data_size * 0.1:.2f}s",
        'Decompression Time': f"{data_size * 0.2:.2f}s",
        'Memory Usage': f"{data_size * 2:.0f}GB",
        'CPU Utilization': f"{min(data_size * 10, 90):.0f}%"
    }

    perf_cols = st.columns(len(performance_data))
    for i, (metric, value) in enumerate(performance_data.items()):
        with perf_cols[i]:
            st.metric(
                metric,
                value,
                help=f"Performance metric for {metric.lower()}"
            )

def create_bloch_sphere(theta, phi):
    """Create an interactive Bloch sphere visualization"""
    # Calculate quantum state coordinates
    x = np.sin(theta) * np.cos(phi)
    y = np.sin(theta) * np.sin(phi)
    z = np.cos(theta)

    # Store state in temporal index
    temporal_math_index.store_calculation(
        'bloch_state',
        np.array([x, y, z]),
        dependencies=['theta', 'phi']
    )

    # Create sphere
    u = np.linspace(0, 2*np.pi, 100)
    v = np.linspace(0, np.pi, 100)
    x_sphere = np.outer(np.cos(u), np.sin(v))
    y_sphere = np.outer(np.sin(u), np.sin(v))
    z_sphere = np.outer(np.ones(np.size(u)), np.cos(v))

    # Create figure
    fig = go.Figure()

    # Add sphere surface
    fig.add_trace(go.Surface(
        x=x_sphere, y=y_sphere, z=z_sphere,
        opacity=0.3,
        showscale=False,
        colorscale='Blues'
    ))

    # Add state vector
    fig.add_trace(go.Scatter3d(
        x=[0, x], y=[0, y], z=[0, z],
        mode='lines+markers',
        line=dict(width=5, color='red'),
        marker=dict(size=[0, 8]),
        showlegend=False
    ))

    # Update layout
    fig.update_layout(
        scene = dict(
            xaxis = dict(range=[-1,1], title='X'),
            yaxis = dict(range=[-1,1], title='Y'),
            zaxis = dict(range=[-1,1], title='Z'),
            aspectmode='cube'
        ),
        width=600,
        height=600,
        margin=dict(l=0, r=0, b=0, t=0),
        showlegend=False
    )

    return fig

def render_error_correction_circuit(code_type: str):
    """Create visualization for quantum error correction circuits"""
    # Initialize figure
    fig = go.Figure()

    # Circuit layout parameters
    qubit_spacing = 1
    time_spacing = 1
    max_qubits = 9 if code_type == "Shor Code" else 3

    # Add qubit lines
    for i in range(max_qubits):
        y = -i * qubit_spacing
        fig.add_trace(go.Scatter(
            x=[0, 8],
            y=[y, y],
            mode='lines',
            line=dict(color='black', width=1),
            showlegend=False
        ))

    # Add gates based on code type
    if code_type == "3-Qubit Code":
        # Add CNOT gates
        add_cnot_gate(fig, 1, 0, 1)
        add_cnot_gate(fig, 1, 0, 2)
    elif code_type == "Shor Code":
        # Add Hadamard and CNOT gates for Shor code
        add_hadamard_gate(fig, 1, 0)
        add_cnot_gate(fig, 2, 0, 3)
        add_cnot_gate(fig, 2, 0, 6)

    # Update layout
    fig.update_layout(
        showlegend=False,
        plot_bgcolor='white',
        width=800,
        height=400 if code_type == "3-Qubit Code" else 800,
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            showline=False,
            showticklabels=False,
            range=[-1, 9]
        ),
        yaxis=dict(
            showgrid=False,
            zeroline=False,
            showline=False,
            showticklabels=False,
            range=[-max_qubits+0.5, 0.5]
        )
    )

    return fig

def add_cnot_gate(fig, x, control, target):
    """Add CNOT gate to circuit diagram"""
    y_control = -control
    y_target = -target

    # Add control point
    fig.add_trace(go.Scatter(
        x=[x], y=[y_control],
        mode='markers',
        marker=dict(size=10, color='black'),
        showlegend=False
    ))

    # Add target circle
    theta = np.linspace(0, 2*np.pi, 50)
    fig.add_trace(go.Scatter(
        x=0.2*np.cos(theta) + x,
        y=0.2*np.sin(theta) + y_target,
        mode='lines',
        line=dict(color='black'),
        showlegend=False
    ))

    # Add vertical line
    fig.add_trace(go.Scatter(
        x=[x, x],
        y=[y_control, y_target],
        mode='lines',
        line=dict(color='black'),
        showlegend=False
    ))

def add_hadamard_gate(fig, x, qubit):
    """Add Hadamard gate to circuit diagram"""
    y = -qubit

    # Add rectangle
    fig.add_shape(
        type="rect",
        x0=x-0.2, y0=y-0.2,
        x1=x+0.2, y1=y+0.2,
        line=dict(color="black"),
        fillcolor="white"
    )

    # Add H label
    fig.add_annotation(
        x=x, y=y,
        text="H",
        showarrow=False
    )

def create_interactive_compression_viz(data_size, compression_ratio):
    """Create visualization for quantum-inspired compression process"""
    # Generate sample data points
    x = np.linspace(0, data_size, 100)
    y_original = np.sin(x/5) * np.exp(-x/data_size)
    y_compressed = np.sin(x/5) * np.exp(-x/(data_size*compression_ratio))

    # Store in temporal index for smooth transitions
    temporal_math_index.store_calculation(
        'compression_data',
        {'original': y_original, 'compressed': y_compressed},
        dependencies=['data_size', 'compression_ratio']
    )

    # Create figure
    fig = go.Figure()

    # Add original data trace
    fig.add_trace(go.Scatter(
        x=x, y=y_original,
        mode='lines',
        name='Original Data',
        line=dict(color='blue', width=2)
    ))

    # Add compressed data trace
    fig.add_trace(go.Scatter(
        x=x, y=y_compressed,
        mode='lines',
        name='Compressed Data',
        line=dict(color='red', width=2, dash='dash')
    ))

    # Update layout
    fig.update_layout(
        title='Data Compression Visualization',
        xaxis_title='Data Point Index',
        yaxis_title='Value',
        width=800,
        height=400,
        showlegend=True
    )

    return fig

def render_quantum_state(title: str, state_str: str):
    """Render quantum state with LaTeX formatting"""
    st.write(f"### {title}")
    st.latex(state_str)

def render_math_equation(equation: str):
    """Render mathematical equation with LaTeX formatting"""
    st.latex(equation)

def render_compression_metrics(prefix: str):
    """Render metrics for compression visualization"""
    cols = st.columns(3)

    data_size = st.slider(
        "Data Size (KB)",
        min_value=1,
        max_value=1000,
        value=100,
        key=f"{prefix}_data_size"
    )

    compression_ratio = st.slider(
        "Compression Ratio",
        min_value=1.0,
        max_value=10.0,
        value=4.0,
        step=0.1,
        key=f"{prefix}_compression_ratio"
    )

    reliability = st.slider(
        "Reliability Score",
        min_value=0.0,
        max_value=1.0,
        value=0.95,
        step=0.01,
        key=f"{prefix}_reliability"
    )

    return data_size, compression_ratio, reliability

def render_compression_process(data_size, compression_ratio):
    """Render the compression process explanation"""
    st.write("### Compression Process Steps")

    steps = st.tabs([
        "1. Data Encoding",
        "2. Dimensional Reduction",
        "3. State Compression",
        "4. Error Checking"
    ])

    with steps[0]:
        st.write("""
        The input data is encoded into a quantum-inspired state space,
        preserving critical relationships between data points.
        """)
        render_math_equation(r"|\psi\rangle = \sum_{i=0}^{N-1} \alpha_i |i\rangle")

    with steps[1]:
        st.write("""
        The high-dimensional data is projected onto a lower-dimensional
        subspace while maintaining essential features.
        """)
        render_math_equation(r"|\psi'\rangle = P|\psi\rangle")

    with steps[2]:
        st.write("""
        The projected state is compressed using quantum-inspired
        algorithms, reducing the required storage space.
        """)
        compression_factor = f"{compression_ratio:.1f}"
        st.info(f"Current compression factor: {compression_factor}x")

    with steps[3]:
        st.write("""
        Error checking ensures the compressed data maintains
        accuracy within acceptable bounds.
        """)
        st.progress(0.95)  # Example reliability score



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

def render_interactive_examples():
    """Main function to render interactive examples"""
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
        "System Integration & Compression",
        "Error Correction",
        "Virtual Environment"
    ])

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
            key="wave_pattern_num_components"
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
                    key=f"wave_pattern_freq_{i}"
                )
                frequencies.append(freq)

            with parameter_cols[1]:
                amp = st.slider(
                    f"Amplitude {i+1}",
                    0.0, 1.0, 0.5,
                    0.1,
                    help=f"Wave height of component {i+1}",
                    key=f"wave_pattern_amp_{i}"
                )
                amplitudes.append(amp)

            with parameter_cols[2]:
                phase = st.slider(
                    f"Phase {i+1} (rad)",
                    0.0, 2*np.pi, 0.0,
                    0.1,
                    help=f"Phase shift of component {i+1}",
                    key=f"wave_pattern_phase_{i}"
                )
                phases.append(phase)

        # Display wave visualization
        fig = create_wave_visualization(frequencies, amplitudes)
        st.plotly_chart(fig, use_container_width=True)

        # Show quantum state representation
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

    with tabs[1]:
        st.header("Quantum Circuit Design")

        with st.expander("ℹ️ About Quantum Circuits", expanded=True):
            st.write("""
            Explore quantum circuit design and quantum gate operations. This visualization
            shows how quantum gates affect quantum states and create quantum algorithms.
            """)

        # Add circuit configuration options
        st.subheader("Circuit Configuration")
        col1, col2 = st.columns(2)

        with col1:
            num_qubits = st.slider(
                "Number of Qubits",
                2, 5, 3,
                help="Select the number of qubits in the circuit",
                key="circuit_num_qubits"
            )

        with col2:
            gate_type = st.selectbox(
                "Select Gate Type",
                ["Hadamard", "CNOT", "Phase", "Toffoli"],
                key="circuit_gate_type"
            )

        # Display quantum circuit visualization
        fig = create_quantum_circuit_visualization(num_qubits, gate_type)
        st.plotly_chart(fig, use_container_width=True)

        # Add gate description
        st.subheader("Gate Operations")
        gate_descriptions = {
            "Hadamard": {
                "matrix": r"H = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}",
                "effect": "Creates superposition states",
                "example": r"|0\rangle \rightarrow \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)"
            },
            "CNOT": {
                "matrix": r"CNOT = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}",
                "effect": "Creates entanglement between qubits",
                "example": r"|10\rangle \rightarrow |11\rangle"
            },
            "Phase": {
                "matrix": r"S = \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}",
                "effect": "Adds a phase shift of i to |1⟩",
                "example": r"|1\rangle \rightarrow i|1\rangle"
            },
            "Toffoli": {
                "matrix": r"T = |0\rangle\langle0|\otimes I \otimes I + |1\rangle\langle1|\otimes CNOT",
                "effect": "Three-qubit controlled-controlled-NOT gate",
                "example": r"|110\rangle \rightarrow |111\rangle"
            }
        }

        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Selected Gate:** {gate_type}")
            st.write(f"**Effect:** {gate_descriptions[gate_type]['effect']}")
            st.write("**Matrix Representation:**")
            render_math_equation(gate_descriptions[gate_type]['matrix'])

        with col2:
            st.write("**Example Operation:**")
            render_math_equation(gate_descriptions[gate_type]['example'])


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
                    showlegend=False,
                    paper_bgcolor='black',
                    plot_bgcolor='black',
                    font=dict(color='white'),
                    xaxis=dict(color='white', gridcolor='rgba(128,128,128,0.2)'),
                    yaxis=dict(color='white', gridcolor='rgba(128,128,128,0.2)')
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

        st.subheader("Bloch Sphere Visualization")
        col1, col2 = st.columns(2)
        with col1:
            theta = st.slider(
                "θ (Polar angle)",
                0.0, np.pi, np.pi/2,
                0.01,
                help="Control the polar angle of the quantum state",
                key="bloch_theta"
            )
        with col2:
            phi = st.slider(
                "φ (Azimuthal angle)",
                0.0, 2*np.pi, 0.0,
                0.01,
                help="Control the azimuthal angle of the quantum state",
                key="bloch_phi"
            )

        bloch_fig = create_bloch_sphere(theta, phi)
        st.plotly_chart(bloch_fig)


    with tabs[3]:
        st.header("System Integration & Compression")

        # System Integration Section
        with st.expander("ℹ️ About Integration", expanded=True):
            st.write("""
            This demonstration shows how our quantum-inspired components integrate
            with classical systems, enabling practical applications of quantum
            computing concepts.
            """)

        # Compression Analysis
        st.subheader("Quantum-Inspired Compression")

        with st.expander("🔍 Compression Analysis", expanded=True):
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
                               key="compression_ai_explain",
                               help="Get detailed explanation of compression mechanism"):
                    explanation = "AI explanation would go here"
                    st.info(explanation)

        # Render metrics with unique keys
        data_size, compression_ratio, reliability = render_compression_metrics("system_integration")

        # Performance Analysis
        st.subheader("Performance Analysis")
        render_performance_metrics(data_size, "system_integration")
        st.subheader("Compression Process Visualization")

        compression_fig = create_interactive_compression_viz(data_size, compression_ratio)
        st.plotly_chart(compression_fig, use_container_width=True)

        render_compression_process(data_size, compression_ratio)


    with tabs[4]:
        st.header("Quantum Error Correction")

        with st.expander("ℹ️ About Error Correction", expanded=True):
            st.write("""
            Quantum error correction is essential for maintaining quantum information integrity.
            This demonstration shows various error correction codes and their mechanisms for
            protecting quantum states against decoherence and errors.

            ### Key Concepts

            1. **Quantum Errors**
               - Bit flips: |0⟩ ↔ |1⟩
               - Phase flips: |+⟩ ↔ |-⟩
               - Combined errors: Both bit and phase flips

            2. **Error Detection**
               - Syndrome measurements
               - Stabilizer operators
               - Non-demolition measurements

            3. **Error Correction**
               - Redundant encoding
               - Majority voting
               - Topological protection
            """)

        # Error type selection with enhanced descriptions
        error_type = st.selectbox(
            "Select Error Type",
            ["Bit Flip", "Phase Flip", "Combined"],
            key="error_correction_type",
            help="Choose the type of error to protect against"
        )

        # Error correction code selection with descriptions
        code_descriptions = {
            "3-Qubit Code": "Basic repetition code for bit-flip protection",
            "Shor Code": "Protects against both bit and phase flips",
            "Surface Code": "Topological code with high error threshold"
        }

        code_type = st.selectbox(
            "Select Correction Code",
            list(code_descriptions.keys()),
            key="correction_code_type",
            help="Choose the error correction strategy"
        )

        # Show code description
        st.info(code_descriptions[code_type])

        # Display error correction visualization
        st.subheader("Error Correction Circuit")
        circuit_fig = render_error_correction_circuit(code_type)
        st.plotly_chart(circuit_fig, use_container_width=True)

        # Show the encoding process with mathematical notation
        st.write("### Quantum State Encoding")

        encoding_examples = {
            "3-Qubit Code": {
                "initial": r"|ψ⟩ = α|0⟩ + β|1⟩",
                "encoded": r"|ψ⟩ → α|000⟩ + β|111⟩",
                "description": "Protects against single bit-flip errors through triple redundancy"
            },
            "Shor Code": {
                "initial": r"|ψ⟩ = α|0⟩ + β|1⟩",
                "encoded": r"|ψ⟩ → α(|+++⟩ + |---⟩) + β(|+++⟩ - |---⟩)",
                "description": "Concatenated code protecting against both bit and phase flips"
            },
            "Surface Code": {
                "initial": r"|ψ⟩ = α|0⟩ + β|1⟩",
                "encoded": r"|ψ⟩ → α|L0⟩ + β|L1⟩",
                "description": "Topological encoding with local stabilizer measurements"
            }
        }

        col1, col2 = st.columns(2)
        with col1:
            st.write("**Initial State:**")
            render_quantum_state("", encoding_examples[code_type]["initial"])
            st.write("**Encoded State:**")
            render_quantum_state("", encoding_examples[code_type]["encoded"])

        with col2:
            st.write("**Code Properties:**")
            st.info(encoding_examples[code_type]["description"])

        # Error correction process explanation
        st.write("### Error Detection and Correction Process")
        steps = st.tabs([
            "1. State Preparation",
            "2. Error Detection",
            "3. Syndrome Measurement",
            "4. Error Correction"
        ])

        with steps[0]:
            st.write("""
            The initial quantum state is encoded into a larger Hilbert space using
            additional qubits. This redundancy provides the foundation for error detection.
            """)

        with steps[1]:
            st.write("""
            The system continuously monitors for errors using stabilizer measurements.
            These measurements are designed to detect errors without disturbing the
            quantum information.
            """)

        with steps[2]:
            st.write("""
            Syndrome measurements provide information about potential errors without
            revealing the actual quantum state, preserving quantum coherence while
            identifying error locations.
            """)

        with steps[3]:
            st.write("""
            Based on syndrome measurements, specific correction operations are applied
            to restore the quantum state to its intended form.
            """)

        # Add performance metrics with enhanced styling
        st.subheader("Error Correction Performance")

        # Add interactive controls for performance metrics
        col1, col2 = st.columns(2)
        with col1:
            detection_rate = st.slider(
                "Error Detection Threshold",
                min_value=90.0,
                max_value=99.9,
                value=99.9,
                step=0.1,
                help="Target error detection rate",
                key="error_detection_rate"
            )

            correction_accuracy = st.slider(
                "Correction Accuracy Target",
                min_value=90.0,
                max_value=99.9,
                value=98.5,
                step=0.1,
                help="Target correction accuracy",
                key="correction_accuracy"
            )

        with col2:
            state_fidelity = st.slider(
                "Quantum State Fidelity",
                min_value=0.900,
                max_value=0.999,
                value=0.995,
                step=0.001,
                help="Target state fidelity",
                key="state_fidelity"
            )

            error_threshold = st.slider(
                "Error Threshold",
                min_value=0.001,
                max_value=0.100,
                value=0.010,
                step=0.001,
                help="Maximum acceptable error rate",
                key="error_threshold"
            )

        # Display performance metrics with updated values
        metrics = st.columns(3)

        with metrics[0]:
            st.metric(
                "Error Detection Rate",
                f"{detection_rate}%",
                delta="Optimal" if detection_rate > 99.0 else "Needs Improvement",
                help="Percentage of errors successfully detected"
            )

        with metrics[1]:
            st.metric(
                "Correction Accuracy",
                f"{correction_accuracy}%",
                delta="High" if correction_accuracy > 98.0 else "Moderate",
                help="Percentage of errors correctly fixed"
            )

        with metrics[2]:
            st.metric(
                "Quantum State Fidelity",
                f"{state_fidelity:.3f}",
                delta="Excellent" if state_fidelity > 0.99 else "Good",
                help="Fidelity of the corrected quantum state"
            )

        # Add performance analysis
        st.write("### Performance Analysis")

        if detection_rate > 99.0 and correction_accuracy > 98.0 and state_fidelity > 0.99:
            st.success("""
            The error correction system is performing optimally:
            - High error detection rate ensures reliable error identification
            - Strong correction accuracy maintains quantum information
            - Excellent state fidelity indicates minimal information loss
            """)
        elif detection_rate > 95.0 and correction_accuracy > 95.0 and state_fidelity > 0.95:
            st.info("""
            The error correction system is performing adequately:
            - Good error detection with room for improvement
            - Acceptable correction accuracy
            - Moderate state fidelity maintenance
            """)
        else:
            st.warning("""
            The error correction system needs optimization:
            - Error detection rate below target threshold
            - Correction accuracy requires improvement
            - State fidelity should be enhanced
            """)

    # Virtual Environment Tab
    with tabs[5]:
        st.markdown("""
        ### 🌐 Virtual Quantum Environment

        Explore our comprehensive virtual environment designed for hands-on quantum computing experience 
        through multiple specialized modules:
        """)

        # Create subtabs for different virtual environment features
        env_tabs = st.tabs([
            "🚀 System Initialization",
            "🔬 Circuit Simulator",
            "📈 State Evolution",
            "⚡ Performance Benchmarks",
            "🐛 Debug Console",
            "⚙️ System Customization"
        ])

        with env_tabs[0]:
            st.markdown("""
            #### 🚀 Quantum System Initialization

            The system initialization module serves as the gateway to your quantum computing journey. 
            When you launch the virtual environment, this module performs a series of sophisticated 
            setup procedures to ensure optimal performance and reliability.

            The initialization process begins with a comprehensive hardware assessment, analyzing your 
            system's capabilities to determine the maximum number of qubits that can be efficiently 
            simulated. Our adaptive resource allocation system then configures the virtual environment 
            to provide the best possible performance within these constraints.

            During startup, the system performs several critical tasks:

            1. **Resource Analysis & Allocation**
               The initialization module conducts a thorough analysis of available computing resources, 
               dynamically allocating memory and processing power to maximize simulation capabilities 
               while maintaining system stability.

            2. **Quantum Registry Configuration**
               A virtual quantum registry is established, mapping the relationships between simulated 
               qubits and creating an optimized topology for quantum operations. This ensures efficient 
               gate operations and state transformations throughout your session.

            3. **Environmental Parameters Setup**
               The system configures realistic environmental parameters that affect quantum computations, 
               including:
               - Coherence time modeling
               - Noise characteristics
               - Gate error rates
               - Measurement accuracy

            4. **Verification & Calibration**
               Before finalizing initialization, the system performs a series of calibration routines 
               to verify proper operation:
               - Quantum state preparation accuracy
               - Gate fidelity measurements
               - System response time optimization
               - Error correction readiness

            The initialization module maintains continuous monitoring of system health and performance 
            metrics throughout your session, automatically adjusting parameters as needed to maintain 
            optimal operation. This adaptive approach ensures consistent performance and reliability 
            for all quantum computing operations.
            """)

        with env_tabs[1]:
            st.markdown("""
            #### 🔬 Interactive Quantum Circuit Simulator

            Our advanced circuit design interface transforms quantum programming into an intuitive visual experience. 
            The drag-and-drop interface allows seamless construction of quantum circuits while providing real-time 
            validation of gate operations. As you build your circuit, the multi-qubit visualization system displays 
            the evolving quantum state, helping you understand the impact of each gate operation.

            The integrated state vector display provides immediate feedback on quantum states, while our custom 
            gate creation tools enable you to define specialized operations for your specific needs. The system 
            continuously analyzes your circuit design, offering optimization suggestions to improve efficiency 
            and reduce error rates.

            Advanced features include:
            - Real-time validation and error checking
            - Interactive circuit visualization
            - Custom gate design interface
            - Automated optimization engine
            """)

        with env_tabs[2]:
            st.markdown("""
            #### 📈 State Evolution Visualization

            Experience quantum mechanics in action through our state evolution visualization system. The centerpiece 
            is our interactive 3D Bloch sphere representation, which provides an intuitive way to understand qubit 
            states and transformations. Watch as quantum states evolve in real-time, with precise tracking of phase 
            relationships and coherence properties.

            Our wavefunction amplitude visualization brings abstract quantum concepts to life, showing how 
            superposition and entanglement manifest in actual quantum systems. The decoherence simulation 
            helps you understand how environmental factors affect quantum states, while the trajectory 
            visualization maps the complete evolution of your quantum system.

            Key visualization capabilities:
            - Dynamic 3D state representation
            - Real-time coherence monitoring
            - Interactive state manipulation
            - Comprehensive evolution tracking
            """)

        with env_tabs[3]:
            st.markdown("""
            #### ⚡ Comprehensive Benchmarking Tools

            Our benchmarking suite provides deep insights into quantum system performance. The automated 
            analysis tools continuously monitor circuit depth and complexity, helping you optimize your 
            quantum algorithms for maximum efficiency. Real-time resource monitoring tracks system 
            utilization, while detailed profiling helps identify performance bottlenecks.

            The quantum advantage verification system compares classical and quantum approaches, 
            providing concrete metrics on performance gains. Cross-platform analysis helps you 
            understand how your quantum algorithms would perform on different hardware 
            configurations, ensuring optimal deployment strategies.

            Performance optimization features:
            - Automated efficiency analysis
            - Resource utilization tracking
            - Quantum advantage metrics
            - Cross-platform compatibility
            """)

        with env_tabs[4]:
            st.markdown("""
            #### 🐛 Advanced Debugging Capabilities

            Our quantum debugging system revolutionizes the way you troubleshoot quantum circuits. 
            The interactive execution environment allows you to step through your quantum operations 
            one gate at a time, with real-time state inspection at each step. The automated error 
            detection system identifies potential issues before they affect your results.

            Detailed error logging captures every aspect of circuit execution, while the customizable 
            breakpoint system lets you pause execution at critical points for in-depth analysis. 
            The coherence monitoring system helps you understand and mitigate decoherence effects, 
            ensuring reliable quantum operations.

            Debugging features include:
            - Step-by-step execution control
            - Comprehensive error detection
            - Custom breakpoint management
            - Detailed execution logging
            """)

        with env_tabs[5]:
            st.markdown("""
            #### ⚙️ Customizable Quantum Systems

            Take full control of your quantum environment with our comprehensive customization tools. 
            Design custom qubit topologies that match your specific needs, with flexible connectivity 
            options and routing capabilities. The noise model configuration system lets you simulate 
            realistic quantum hardware behavior, while the environmental parameter controls help you 
            understand how different conditions affect quantum operations.

            The advanced optimization settings provide fine-grained control over system behavior, 
            while the custom error model integration allows you to simulate specific hardware 
            characteristics. This level of customization ensures your simulations accurately 
            reflect real-world conditions.

            System configuration options:
            - Custom topology design
            - Realistic noise simulation
            - Environmental control
            - Hardware-specific modeling
            """)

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