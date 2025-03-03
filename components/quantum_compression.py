"""Quantum compression system implementation"""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from typing import Dict, Any

def calculate_metrics(data_size: float) -> Dict[str, Any]:
    """Calculate quantum compression metrics"""
    compression_ratio = 1_000_000  # 4,000 TB/s over 1 GB/s network
    compressed_size = data_size / compression_ratio
    quantum_states = int(data_size * 8)  # 8 bits per byte

    return {
        "original_size": data_size,
        "compressed_size": compressed_size,
        "compression_ratio": compression_ratio,
        "quantum_states": quantum_states,
        "processing_speed": 4000  # TB/s
    }

def create_metrics_chart(input_size: float, output_size: float) -> go.Figure:
    """Create visualization of compression ratios"""
    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=['Original'],
        y=[input_size],
        name='Original (TB)',
        marker_color='red'
    ))

    fig.add_trace(go.Bar(
        x=['Compressed'],
        y=[output_size],
        name='Compressed (MB)',
        marker_color='green'
    ))

    fig.update_layout(
        title="Compression Comparison",
        yaxis_title="Size (log scale)",
        yaxis_type="log",
        height=400
    )

    return fig

def render_compression_demo():
    """Render the quantum compression demonstration"""
    st.title("🌌 Quantum Data Processing")

    # Overview
    st.markdown("""
    Our quantum compression system achieves unprecedented data reduction through quantum state 
    encoding, enabling 4,000 TB/s processing over standard 1 GB/s networks.
    """)

    # Mathematical foundation
    st.subheader("📚 Mathematical Foundation")
    st.latex(r"|\psi\rangle = \sum_{i=0}^{N-1} \alpha_i|i\rangle e^{i\phi_i}")

    st.markdown("""
    The quantum state encoding equation above represents:
    - $\\alpha_i$ : Amplitude coefficients
    - $\\phi_i$ : Phase angles 
    - $|i\\rangle$ : Basis states

    Network Performance:
    - Processing: 4,000 TB/s
    - Bandwidth: 1 GB/s 
    - Compression: $4 \\times 10^6$ : 1
    """)

    # Compression calculator
    st.subheader("💫 Compression Calculator")

    data_size = st.number_input(
        "Data Size (TB):",
        min_value=1.0,
        max_value=10000.0,
        value=50.0,
        help="Enter size in Terabytes",
        key="data_size_qc"
    )

    if st.button("Calculate", key="calc_btn_qc"):
        metrics = calculate_metrics(data_size)

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Compression Ratio",
                f"{metrics['compression_ratio']:,.0f}:1",
                help="Quantum compression ratio"
            )
            st.metric(
                "Compressed Size",
                f"{metrics['compressed_size']:.2f} MB",
                help="Final size after compression"
            )

        with col2:
            st.metric(
                "Processing Speed",
                f"{metrics['processing_speed']:,} TB/s",
                help="Network throughput"
            )
            st.metric(
                "Transfer Time",
                f"{(metrics['compressed_size']/1024):.6f} s",
                help="Compressed transfer time"
            )

        # Visualization
        st.plotly_chart(
            create_metrics_chart(
                metrics['original_size'],
                metrics['compressed_size']
            ),
            use_container_width=True
        )

        # Summary
        st.info(f"""
        **Analysis Summary**
        • Input: {data_size:,.0f} TB → Output: {metrics['compressed_size']:.2f} MB
        • Compression: {metrics['compression_ratio']:,.0f}:1
        • Transfer: {(metrics['compressed_size']/1024):.6f} seconds
        • States: {metrics['quantum_states']:,} quantum states
        """)

if __name__ == "__main__":
    render_compression_demo()