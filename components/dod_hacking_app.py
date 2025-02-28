import streamlit as st
import numpy as np
import plotly.graph_objects as go
from utils.math_renderer import render_math_equation
from utils.ai_helper import ai_explainer

def create_audio_mask_visualization(data_signal, mask_signal):
    """Create visualization of data masking process"""
    t = np.linspace(0, 10, 1000)
    data = np.sin(2 * np.pi * data_signal * t)
    mask = np.sin(2 * np.pi * mask_signal * t + np.pi/4)
    masked = data * mask

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=t, y=data,
        name='Original Data',
        line=dict(color='blue', width=2)
    ))
    fig.add_trace(go.Scatter(
        x=t, y=mask,
        name='Audio Mask',
        line=dict(color='red', width=2)
    ))
    fig.add_trace(go.Scatter(
        x=t, y=masked,
        name='Masked Signal',
        line=dict(color='green', width=2)
    ))

    fig.update_layout(
        title="Audio Steganography Visualization",
        xaxis_title="Time (s)",
        yaxis_title="Amplitude",
        height=400,
        hovermode='x unified'
    )
    return fig

def create_compression_flow_diagram():
    """Create a visual representation of the compression process"""
    fig = go.Figure()
    nodes = {
        'input': dict(x=0, y=0, text='Input Data\n(5TB)'),
        'quantum': dict(x=2, y=0, text='Quantum-Inspired\nEncoding'),
        'compressed': dict(x=4, y=0, text='Compressed\n(50MB)'),
        'audio': dict(x=6, y=0, text='Audio\nCarrier'),
        'output': dict(x=8, y=0, text='Deployment\nPackage')
    }

    for node in nodes.values():
        fig.add_trace(go.Scatter(
            x=[node['x']], y=[node['y']],
            mode='markers+text',
            marker=dict(size=30, color='lightblue'),
            text=node['text'],
            textposition='bottom center'
        ))

    for i in range(len(nodes)-1):
        start = list(nodes.values())[i]
        end = list(nodes.values())[i+1]
        fig.add_annotation(
            x=start['x'], y=start['y'],
            xref="x", yref="y",
            axref="x", ayref="y",
            ax=end['x'], ay=end['y'],
            showarrow=True,
            arrowhead=2,
            arrowsize=1.5
        )

    fig.update_layout(
        showlegend=False,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        height=300,
        margin=dict(l=20, r=20, t=20, b=20)
    )
    return fig

def render_dod_hacking_app():
    # Add custom CSS for metrics with adjusted sizes and spacing
    st.markdown("""
        <style>
        /* Container styling */
        div[data-testid="metric-container"] {
            background-color: rgba(28, 131, 225, 0.1);
            border: 1px solid rgba(28, 131, 225, 0.1);
            padding: 10px;
            border-radius: 5px;
            margin: 5px 0;
            min-width: 200px;
            display: flex;
            flex-direction: column;
        }

        /* Label styling */
        div[data-testid="metric-container"] label {
            font-size: 12px !important;
            color: #0e1117;
            margin-bottom: 5px;
            font-weight: 500;
        }

        /* Value styling */
        div[data-testid="metric-container"] > div[data-testid="stMetricValue"] {
            font-size: 13px !important;
            font-weight: normal;
            line-height: 1.2;
            white-space: nowrap;
            overflow: visible;
        }

        /* Delta styling */
        div[data-testid="metric-container"] > div[data-testid="stMetricDelta"] {
            font-size: 11px !important;
            margin-top: 3px;
        }

        /* Column styling */
        div[data-testid="column"] {
            padding: 0 3px;
        }

        /* Stmetric styling */
        div[data-testid="stMetricValue"] > div {
            white-space: nowrap;
            overflow: visible;
            text-overflow: unset;
            max-width: none;
        }
        </style>
    """, unsafe_allow_html=True)

    st.title("Quantum-Inspired Data Compression System")

    # System Overview with AI-powered explanation
    with st.expander("🎯 System Architecture & Principles", expanded=True):
        st.write("""
        Our system implements a groundbreaking approach to data compression and deployment using 
        quantum-inspired principles. By leveraging concepts from quantum mechanics in a classical 
        system, we achieve compression ratios that were previously thought impossible.
        """)

        col1, col2 = st.columns([2,1])
        with col1:
            st.info("""
            **Core Innovation**: Our system translates classical data into quantum-inspired states, 
            enabling massive compression while preserving critical information through phase relationships 
            and amplitude encoding.
            """)
        with col2:
            if st.button("🤖 Get AI Explanation", help="Click for an AI-generated explanation of the system's quantum principles"):
                explanation = ai_explainer.explain_concept(
                    "quantum-inspired compression and steganographic data encoding"
                )
                st.info(explanation)

    # Quantum-Inspired State Encoding
    st.header("Quantum-Inspired State Encoding")

    # Create columns for theoretical foundation and practical implementation
    theory_col, impl_col = st.columns(2)

    with theory_col:
        st.subheader("Theoretical Foundation")
        st.write("""
        Our system leverages quantum superposition principles to encode classical data into 
        multi-dimensional state spaces. Each data block is transformed into a quantum-inspired state:
        """)
        render_math_equation(r"\left|\psi\right\rangle = \sum_{i=0}^{N-1} \alpha_i\left|i\right\rangle e^{i\phi_i}")

        # Add tooltip for quantum state components
        st.info("""
        ℹ️ **State Components**
        - α_i: Amplitude coefficients (data magnitude)
        - φ_i: Phase angles (relational information)
        - |i⟩: Basis states (dimensional encoding)
        - N: Encoding space dimension
        """)

    with impl_col:
        st.subheader("Implementation Details")
        with st.expander("🔬 How It Works", expanded=True):
            st.write("""
            1. **Data Transformation**
               - Classical data is mapped to quantum-inspired amplitudes
               - Phase relationships preserve data structure
               - Multi-dimensional encoding enables massive compression

            2. **State Preservation**
               - Error correction through redundant encoding
               - Phase-based data integrity checks
               - Quantum-inspired noise resistance
            """)

    # Interactive Compression Analysis
    st.header("Compression Analysis & Performance")

    # Create a container for better metrics spacing
    with st.container():
        col1, col2 = st.columns([1, 2])

        with col1:
            source_size = st.slider(
                "Source Data Size (TB)", 
                1, 10, 5,
                help="Adjust to see how compression scales with input size"
            )

        theoretical = calculate_theoretical_capacity(source_size)

        with col2:
            st.write("### Compression Metrics")

            # Add spacing between title and metrics
            st.write("")

            # Use a container for metrics with better spacing
            with st.container():
                metric_cols = st.columns(3)
                with metric_cols[0]:
                    st.metric(
                        label="Compression Ratio",
                        value=f"{theoretical['compression_ratio']:,.0f}:1",
                        help="Ratio of original to compressed size",
                    )
                with metric_cols[1]:
                    st.metric(
                        label="Total States",
                        value=f"{theoretical['total_states']:,.0f}",
                        help="Number of quantum-inspired states used",
                    )
                with metric_cols[2]:
                    st.metric(
                        label="Decompression Time",
                        value=f"{theoretical['decompression_time']*1000:.1f}ms",
                        help="Time to reconstruct original data",
                    )

    # Add vertical spacing between sections
    st.write("\n\n")

    # Performance Analysis with improved spacing
    st.subheader("Performance Analysis")
    st.write("")  # Add spacing after title

    with st.container():
        # Create columns for performance metrics with better spacing
        perf_cols = st.columns(4)

        with perf_cols[0]:
            st.metric(
                label="Processing Speed",
                value=f"{theoretical['efficiency']*100:.1f}%",
                help="System processing efficiency",
            )
        with perf_cols[1]:
            st.metric(
                label="Memory Usage",
                value=f"{source_size*2:.0f} GB",
                help="Estimated memory requirements",
            )
        with perf_cols[2]:
            st.metric(
                label="CPU Load",
                value=f"{min(source_size*10, 90):.0f}%",
                help="Expected CPU utilization",
            )
        with perf_cols[3]:
            st.metric(
                label="Error Rate",
                value=f"{(1-theoretical['efficiency'])*100:.2f}%",
                help="Expected error rate",
            )

    # Add spacing before next section
    st.write("\n\n")

    # Audio Steganography Implementation
    st.header("Audio Steganography System")

    with st.expander("🔊 Audio Carrier Implementation", expanded=True):
        st.write("""
        Our system uses sophisticated audio steganography to deploy the compressed payload. 
        The audio carrier is designed to appear as normal system sounds while encoding complex 
        initialization sequences.
        """)

        # Add audio visualization controls
        col1, col2 = st.columns(2)
        with col1:
            data_freq = st.slider(
                "Data Frequency (Hz)", 
                1, 100, 20,
                help="Base frequency for data encoding"
            )
        with col2:
            mask_freq = st.slider(
                "Mask Frequency (Hz)", 
                100, 1000, 440,
                help="Carrier frequency to mask data signal"
            )

        # Show audio visualization
        audio_fig = create_audio_mask_visualization(data_freq, mask_freq)
        st.plotly_chart(audio_fig)

        # Add mathematical explanation
        st.write("### Signal Composition")
        # Remove nested expander and use direct markdown
        st.markdown("#### Mathematical Framework")
        render_math_equation(r"S(t) = \sum_{k=1}^{M} A_k \sin(2\pi f_k t + \phi_k) \cdot M(t)")
        st.info("""
        **Signal Components:**
        - S(t): Final steganographic signal
        - A_k: Carefully chosen amplitudes
        - f_k: Frequency components
        - φ_k: Phase relationships
        - M(t): Masking function
        """)

    # Security Implementation
    st.header("Security Architecture")

    security_tabs = st.tabs([
        "Deployment Mechanics",
        "Protection Systems",
        "Detection Evasion",
        "System Requirements"
    ])

    with security_tabs[0]:
        st.markdown("""
        ### Deployment Speed vs Detection

        Our system achieves rapid deployment through:

        - **Compressed Payload (50MB → 5TB+)**
          - Quantum-inspired state compression
          - Multi-dimensional data encoding
          - Phase-based information preservation

        - **Sub-millisecond Initialization**
          - Audio-based trigger system
          - Parallel decompression paths
          - Memory-resident operation
        """)

        st.button(
            "ℹ️ Deployment Details",
            help="""
            The system uses precisely timed audio signals to trigger 
            decompression, completing deployment before traditional 
            security systems can respond. The entire process takes 
            less than 500ms, while detection systems typically 
            require 2-5s to identify threats.
            """
        )

    with security_tabs[1]:
        st.markdown("""
        ### Architecture Protection

        Key security features:

        - **Quantum Pattern Analysis Resistance**
          - Non-linear state encoding
          - Dynamic pattern adaptation
          - Multi-dimensional data structure

        - **Neural Network Integration**
          - Adaptive unpacking sequences
          - Pattern recognition evasion
          - Real-time state adjustment
        """)

        st.button(
            "ℹ️ Protection Details",
            help="""
            The system employs quantum-inspired patterns that resist 
            traditional analysis methods. Neural networks assist in 
            unpacking and adapting the payload, while self-modifying 
            code structures prevent static analysis.
            """
        )

    with security_tabs[2]:
        st.markdown("""
        ### Detection Evasion Mechanisms

        Advanced evasion techniques:

        - **Stealth Mechanisms**
          - Noise-like payload structure
          - System sound mimicry
          - Normal distribution patterns

        - **Analysis Resistance**
          - Dynamic payload adaptation
          - Memory-only operation
          - Anti-scanning techniques
        """)

        st.button(
            "ℹ️ Evasion Details",
            help="""
            The compressed payload appears as random noise to scanning 
            tools, while the audio trigger masquerades as normal system 
            sounds. The quantum-inspired encoding ensures that pattern 
            analysis shows only expected data distributions.
            """
        )

    with security_tabs[3]:
        st.markdown("""
        ### System Requirements

        Critical performance needs:

        - **Processing Requirements**
          - Microsecond response time
          - Parallel processing capability
          - Real-time state management

        - **Memory Operations**
          - Zero-disk footprint
          - Memory-resident execution
          - State preservation systems
        """)

        st.button(
            "ℹ️ Requirements Details",
            help="""
            The system requires precise timing and parallel processing 
            capabilities to achieve sub-millisecond deployment. All 
            operations remain memory-resident to avoid detection, with 
            sophisticated state management ensuring data integrity.
            """
        )

    # Technical Implementation
    st.header("Technical Implementation")

    with st.expander("💻 Implementation Details", expanded=True):
        st.code("""
        def encode_quantum_compressed_payload(payload_data):
            # Convert to quantum-inspired states
            quantum_states = convert_to_quantum_states(payload_data)

            # Apply compression
            compressed_data = apply_quantum_compression(quantum_states)

            # Generate initialization sequence
            init_tones = generate_init_sequence(compressed_data)

            # Create audio carrier
            carrier = create_audio_carrier(init_tones)

            # Embed data
            final_package = embed_data(compressed_data, carrier)

            return final_package
        """, language="python")

        st.markdown("""
        ### Key System Components
        """)

        components = {
            "State Engineering": {
                "details": [
                    "Multi-dimensional encoding techniques",
                    "Quantum superposition principles",
                    "Interference pattern utilization",
                    "State preservation mechanisms"
                ],
                "tooltip": """
                Our state engineering system translates classical data into 
                quantum-inspired states, enabling massive compression through 
                multi-dimensional encoding and phase relationships.
                """
            },
            "Audio Architecture": {
                "details": [
                    "Precise frequency composition",
                    "Phase relationship encoding",
                    "Amplitude modulation systems",
                    "Timing synchronization"
                ],
                "tooltip": """
                The audio architecture ensures reliable deployment through 
                carefully designed frequency patterns and precise timing, 
                while maintaining stealth through system sound mimicry.
                """
            },
            "Pattern Systems": {
                "details": [
                    "Neural preprocessing",
                    "Pattern matching algorithms",
                    "Fractal analysis techniques",
                    "Multi-dimensional reconstruction"
                ],
                "tooltip": """
                Pattern systems handle the complex task of data reconstruction, 
                using neural networks and fractal analysis to ensure accurate 
                and rapid decompression of the quantum-inspired states.
                """
            }
        }

        for component, info in components.items():
            st.subheader(component)
            st.button(
                f"ℹ️ {component} Details",
                key=f"tooltip_{component}",
                help=info["tooltip"]
            )
            for detail in info["details"]:
                st.markdown(f"- {detail}")

def calculate_theoretical_capacity(source_size_tb, compressed_mb=50):
    """Calculate theoretical compression parameters"""
    qubits_per_state = 8
    state_density = 0.9
    error_correction_overhead = 0.2

    source_bytes = source_size_tb * (1024**4)
    compressed_bytes = compressed_mb * (1024**2)

    compression_ratio = source_bytes / compressed_bytes
    states_required = source_bytes / (2**qubits_per_state * state_density)
    effective_states = states_required * (1 + error_correction_overhead)

    decompression_rate = 10e9
    decompression_time = effective_states / decompression_rate

    return {
        'compression_ratio': compression_ratio,
        'total_states': effective_states,
        'decompression_time': decompression_time,
        'efficiency': state_density * (1 - error_correction_overhead)
    }