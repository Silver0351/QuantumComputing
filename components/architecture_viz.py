import streamlit as st
import plotly.graph_objects as go
import numpy as np
from utils.ai_helper import ai_explainer
import graphviz

def create_architecture_diagram():
    dot = graphviz.Digraph()
    dot.attr(rankdir='TB')
    
    # Add nodes
    dot.node('physical', 'Physical Layer')
    dot.node('logical', 'Logical Layer')
    dot.node('algorithm', 'Algorithm Layer')
    
    # Add edges
    dot.edge('physical', 'logical', 'Error Correction')
    dot.edge('logical', 'algorithm', 'Gate Operations')
    
    return dot

def create_3d_topology_graph():
    """Create an interactive 3D visualization of the system's topological architecture"""
    # Create nodes and edges for our topology
    nodes = {
        'input': {'pos': [-2, 0, 0], 'name': 'Input Layer', 'color': 'rgb(31, 119, 180)'},
        'quantum_encoding': {'pos': [-1, 1, 1], 'name': 'Quantum State Encoding', 'color': 'rgb(255, 127, 14)'},
        'error_correction': {'pos': [0, 2, 0], 'name': 'Error Correction', 'color': 'rgb(44, 160, 44)'},
        'parallel_proc': {'pos': [0, 0, 2], 'name': 'Parallel Processing', 'color': 'rgb(214, 39, 40)'},
        'state_transform': {'pos': [1, 1, 1], 'name': 'State Transformation', 'color': 'rgb(148, 103, 189)'},
        'output': {'pos': [2, 0, 0], 'name': 'Output Layer', 'color': 'rgb(140, 86, 75)'}
    }

    # Create edges between nodes
    edges = [
        ('input', 'quantum_encoding'),
        ('quantum_encoding', 'error_correction'),
        ('quantum_encoding', 'parallel_proc'),
        ('error_correction', 'state_transform'),
        ('parallel_proc', 'state_transform'),
        ('state_transform', 'output')
    ]

    # Create the 3D visualization
    fig = go.Figure()

    # Add nodes
    for node_id, node in nodes.items():
        fig.add_trace(go.Scatter3d(
            x=[node['pos'][0]],
            y=[node['pos'][1]],
            z=[node['pos'][2]],
            mode='markers+text',
            name=node['name'],
            marker=dict(
                size=20,
                color=node['color'],
                symbol='circle'
            ),
            text=[node['name']],
            textposition='top center',
            hoverinfo='text',
            showlegend=False
        ))

    # Add edges
    for edge in edges:
        start = nodes[edge[0]]['pos']
        end = nodes[edge[1]]['pos']
        fig.add_trace(go.Scatter3d(
            x=[start[0], end[0]],
            y=[start[1], end[1]],
            z=[start[2], end[2]],
            mode='lines',
            line=dict(color='rgb(128, 128, 128)', width=4),
            hoverinfo='none',
            showlegend=False
        ))

    # Update layout for better 3D visualization
    fig.update_layout(
        scene=dict(
            xaxis=dict(showticklabels=False, showgrid=False, zeroline=False),
            yaxis=dict(showticklabels=False, showgrid=False, zeroline=False),
            zaxis=dict(showticklabels=False, showgrid=False, zeroline=False),
            camera=dict(
                up=dict(x=0, y=0, z=1),
                center=dict(x=0, y=0, z=0),
                eye=dict(x=1.5, y=1.5, z=1.5)
            )
        ),
        margin=dict(l=0, r=0, t=0, b=0),
        showlegend=False,
        height=600
    )

    return fig

def get_node_explanation(node_name):
    """Get detailed explanation for each architectural component"""
    explanations = {
        'Input Layer': """
        The Input Layer processes classical data and prepares it for quantum-inspired encoding:
        • Data normalization and preprocessing
        • Feature extraction and selection
        • Initial state preparation
        """,
        'Quantum State Encoding': """
        Quantum State Encoding transforms classical data into quantum-inspired states:
        • Multi-dimensional state space mapping
        • Phase and amplitude encoding
        • Quantum superposition principles
        """,
        'Error Correction': """
        Error Correction implements topological protection mechanisms:
        • Surface code implementation
        • Stabilizer measurements
        • Error detection and correction
        """,
        'Parallel Processing': """
        Parallel Processing enables simultaneous quantum-inspired operations:
        • Multi-threaded state manipulation
        • Distributed quantum operations
        • Synchronization mechanisms
        """,
        'State Transformation': """
        State Transformation applies quantum-inspired operations:
        • Unitary transformations
        • Non-linear operations
        • State measurement and collapse
        """,
        'Output Layer': """
        Output Layer converts quantum-inspired states back to classical form:
        • State measurement
        • Classical data reconstruction
        • Result verification
        """
    }
    return explanations.get(node_name, "No explanation available.")

def render_architecture():
    """Render the interactive architecture visualization"""
    st.title("Quantum-Inspired Topological Architecture")

    with st.expander("ℹ️ About the Architecture", expanded=True):
        st.write("""
        Our system implements a sophisticated quantum-inspired architecture that leverages 
        topological protection and parallel processing. The visualization below shows how 
        different components interact to process and transform data through quantum-inspired states.
        """)

        if st.button("🤖 Get AI Explanation"):
            explanation = ai_explainer.explain_concept(
                "quantum-inspired topological architecture and its components"
            )
            st.info(explanation)

    # Create two columns for the visualization and explanations
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("Interactive Architecture Visualization")
        fig = create_3d_topology_graph()
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Component Details")
        selected_component = st.selectbox(
            "Select component to explore",
            ["Input Layer", "Quantum State Encoding", "Error Correction",
             "Parallel Processing", "State Transformation", "Output Layer"]
        )

        st.markdown("### Component Description")
        st.markdown(get_node_explanation(selected_component))

    # System flow explanation
    st.subheader("System Flow")
    st.write("""
    The system processes data through multiple parallel paths, leveraging quantum-inspired 
    principles for optimal performance:

    1. **Data Ingestion & Encoding**
       - Classical data is preprocessed and normalized
       - Data is encoded into quantum-inspired states
       - Multiple encoding paths operate in parallel

    2. **Error Protection & Processing**
       - Topological protection mechanisms are applied
       - Parallel processing enables simultaneous operations
       - Error correction ensures state integrity

    3. **State Transformation & Output**
       - Quantum-inspired operations transform states
       - Results are measured and verified
       - Classical output is reconstructed
    """)

    # Performance characteristics
    with st.expander("🎯 Performance Characteristics"):
        st.write("""
        Our architecture achieves superior performance through:

        - **Parallel Processing**: Multiple quantum-inspired operations execute simultaneously
        - **Topological Protection**: Error rates are minimized through geometric properties
        - **State Preservation**: Quantum coherence is maintained through advanced techniques
        - **Efficient Encoding**: Data compression leverages quantum-inspired principles
        """)