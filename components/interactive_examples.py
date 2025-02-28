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

def create_bloch_sphere(theta: float, phi: float) -> go.Figure:
    """Create an interactive Bloch sphere visualization"""
    # Calculate the point on the Bloch sphere
    u = np.linspace(0, 2*np.pi, 100)
    v = np.linspace(0, np.pi, 100)
    x = np.outer(np.cos(u), np.sin(v))
    y = np.outer(np.sin(u), np.sin(v))
    z = np.outer(np.ones(100), np.cos(v))

    # Create the point to display
    point_x = np.sin(theta) * np.cos(phi)
    point_y = np.sin(theta) * np.sin(phi)
    point_z = np.cos(theta)

    fig = go.Figure()

    # Add the sphere surface
    fig.add_trace(go.Surface(
        x=x, y=y, z=z,
        opacity=0.3,
        colorscale='Blues',
        showscale=False
    ))

    # Add the state vector
    fig.add_trace(go.Scatter3d(
        x=[0, point_x],
        y=[0, point_y],
        z=[0, point_z],
        mode='lines+markers',
        line=dict(color='red', width=5),
        marker=dict(size=[1, 8])
    ))

    # Update layout
    fig.update_layout(
        title="Bloch Sphere Representation",
        width=500,
        height=500,
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.5)
            )
        )
    )

    return fig

def render_error_correction_circuit(code_type: str) -> go.Figure:
    """Create enhanced visualization for error correction circuits with dark theme"""
    fig = go.Figure()

    if code_type == "3-Qubit Code":
        qubits = 3
        steps = 6
        # Enhanced gates for 3-qubit code
        gates = [
            {'type': 'H', 'qubit': 0, 'step': 1},
            {'type': 'CNOT', 'control': 0, 'target': 1, 'step': 2},
            {'type': 'CNOT', 'control': 0, 'target': 2, 'step': 3},
            {'type': 'M', 'qubit': 0, 'step': 4},  # Measurement
            {'type': 'M', 'qubit': 1, 'step': 4},
            {'type': 'M', 'qubit': 2, 'step': 4},
            {'type': 'R', 'qubit': 1, 'step': 5},  # Recovery
        ]
    elif code_type == "Shor Code":
        qubits = 9
        steps = 8
        # Enhanced gates for Shor code
        gates = [
            {'type': 'H', 'qubit': 0, 'step': 1},
            {'type': 'CNOT', 'control': 0, 'target': 3, 'step': 2},
            {'type': 'CNOT', 'control': 0, 'target': 6, 'step': 3},
            {'type': 'H', 'qubit': 0, 'step': 4},
            {'type': 'H', 'qubit': 3, 'step': 4},
            {'type': 'H', 'qubit': 6, 'step': 4},
            {'type': 'CNOT', 'control': 0, 'target': 1, 'step': 5},
            {'type': 'CNOT', 'control': 3, 'target': 4, 'step': 5},
            {'type': 'CNOT', 'control': 6, 'target': 7, 'step': 5},
            {'type': 'M', 'qubit': 1, 'step': 6},  # Syndrome measurements
            {'type': 'M', 'qubit': 4, 'step': 6},
            {'type': 'M', 'qubit': 7, 'step': 6},
        ]
    else:  # Surface code
        qubits = 5
        steps = 7
        gates = [
            {'type': 'H', 'qubit': 2, 'step': 1},
            {'type': 'CNOT', 'control': 2, 'target': 1, 'step': 2},
            {'type': 'CNOT', 'control': 2, 'target': 3, 'step': 3},
            {'type': 'Z', 'qubit': 2, 'step': 4},
            {'type': 'M', 'qubit': 1, 'step': 5},
            {'type': 'M', 'qubit': 3, 'step': 5},
            {'type': 'R', 'qubit': 2, 'step': 6},
        ]

    # Create qubit lines with enhanced styling
    for i in range(qubits):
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

    # Add gates with enhanced visuals
    for gate in gates:
        if gate['type'] == 'M':  # Measurement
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
        elif gate['type'] == 'R':  # Recovery operation
            fig.add_shape(
                type='rect',
                x0=gate['step']-0.2,
                y0=gate['qubit']-0.2,
                x1=gate['step']+0.2,
                y1=gate['qubit']+0.2,
                line=dict(color='white', width=2),
                fillcolor='rgba(0,255,0,0.3)'
            )
            fig.add_annotation(
                x=gate['step'],
                y=gate['qubit'],
                text='R',
                showarrow=False,
                font=dict(size=12, color='white')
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
            text=f"{code_type} Circuit",
            font=dict(color='white', size=20)
        ),
        showlegend=False,
        plot_bgcolor='black',
        paper_bgcolor='black',
        height=300 * (qubits // 3),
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
            range=[-0.5, qubits-0.5],
            color='white'
        ),
        margin=dict(l=50, r=50, t=50, b=50)
    )

    return fig

def create_interactive_compression_viz(data_size: int, compression_ratio: float) -> go.Figure:
    """Create enhanced interactive visualization of data compression process"""
    # Create sample data with more structure
    x = np.linspace(0, 10, 20)
    y = np.linspace(0, 10, 20)
    X, Y = np.meshgrid(x, y)
    blocks = np.sin(X) * np.cos(Y) * data_size  # Create structured pattern
    compressed = blocks / compression_ratio

    fig = go.Figure()

    # Original data visualization with enhanced tooltips
    fig.add_trace(go.Heatmap(
        z=blocks,
        colorscale='Viridis',
        name='Original Data',
        hoverongaps=False,
        hovertemplate='Position: (%{x}, %{y})<br>Value: %{z:.2f}<extra>Original Data</extra>'
    ))

    # Compressed data visualization with enhanced tooltips
    fig.add_trace(go.Heatmap(
        z=compressed,
        colorscale='Viridis',
        visible=False,
        name='Compressed Data',
        hoverongaps=False,
        hovertemplate='Position: (%{x}, %{y})<br>Value: %{z:.2f}<extra>Compressed Data</extra>'
    ))

    # Add information annotations with improved positioning
    annotations = [
        dict(
            text=f"Original Size: {data_size:.1f} TB",
            x=0.02, y=1.15,
            xref="paper", yref="paper",
            showarrow=False,
            font=dict(size=12, color='white'),
            bgcolor='rgba(0,0,0,0.7)',
            bordercolor='white',
            borderwidth=1,
            align='left'
        ),
        dict(
            text=f"Compression Ratio: {compression_ratio:.0f}:1",
            x=0.35, y=1.15,
            xref="paper", yref="paper",
            showarrow=False,
            font=dict(size=12, color='white'),
            bgcolor='rgba(0,0,0,0.7)',
            bordercolor='white',
            borderwidth=1,
            align='left'
        )
    ]

    # Add buttons to switch between views with enhanced styling and positioning
    updatemenus = [dict(
        type="buttons",
        direction="right",
        x=0.85,  # Moved further right
        y=1.15,  # Aligned with annotations
        xanchor='right',
        yanchor='top',
        showactive=True,
        bgcolor='rgba(0,0,0,0.7)',
        font=dict(color='white'),
        buttons=list([
            dict(
                label="Original Data",
                method="update",
                args=[{"visible": [True, False]}],
            ),
            dict(
                label="Compressed Data",
                method="update",
                args=[{"visible": [False, True]}],
            )
        ])
    )]

    # Update layout with improved spacing and dark theme
    fig.update_layout(
        title=dict(
            text="Data Compression Visualization",
            font=dict(color='white', size=20),
            y=0.95  # Adjusted title position
        ),
        annotations=annotations,
        updatemenus=updatemenus,
        paper_bgcolor='black',
        plot_bgcolor='black',
        height=550,  # Increased height to accommodate annotations
        margin=dict(t=120, b=50, l=50, r=50),  # Increased top margin
        xaxis=dict(
            title="X Position",
            color='white',
            gridcolor='rgba(128,128,128,0.2)',
            showgrid=True
        ),
        yaxis=dict(
            title="Y Position",
            color='white',
            gridcolor='rgba(128,128,128,0.2)',
            showgrid=True
        )
    )

    return fig

def render_compression_process(data_size: float, compression_ratio: float):
    """Render detailed compression process visualization"""
    st.write("### Compression Process Analysis")

    # Create columns for process steps
    col1, col2 = st.columns(2)

    with col1:
        st.write("#### Data Transformation Steps")
        steps = [
            "1. Data Preprocessing",
            "2. Quantum State Encoding",
            "3. Dimensional Reduction",
            "4. Error Correction",
            "5. Final Compression"
        ]

        # Create progress bars with descriptions
        for i, step in enumerate(steps):
            progress = (i + 1) / len(steps)
            st.progress(progress)
            st.write(f"**{step}**")

            # Add detailed descriptions for each step
            if i == 0:
                st.info("Normalizing and structuring input data")
            elif i == 1:
                st.info("Mapping data to quantum-inspired states")
            elif i == 2:
                st.info("Reducing dimensionality while preserving information")
            elif i == 3:
                st.info("Implementing error correction protocols")
            else:
                st.info("Finalizing compressed data format")

    with col2:
        # Add compression metrics
        st.write("#### Compression Metrics")
        metrics = {
            "Original Size": f"{data_size:.1f} TB",
            "Compressed Size": f"{(data_size * 1024 / compression_ratio):.2f} GB",
            "Compression Ratio": f"{compression_ratio:.0f}:1",
            "Space Savings": f"{((compression_ratio - 1) / compression_ratio * 100):.1f}%"
        }

        for label, value in metrics.items():
            st.metric(
                label=label,
                value=value,
                help=f"Metric showing {label.lower()} for the compression process"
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
        "Error Correction"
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