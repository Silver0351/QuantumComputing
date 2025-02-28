import streamlit as st
import plotly.graph_objects as go
import numpy as np
from utils.ai_helper import ai_explainer
import graphviz

def create_flow_animation(t, frequency=1, phase=0):
    """Create animated flow paths with customizable patterns"""
    return np.sin(2 * np.pi * frequency * t + phase) * 0.2 + \
           np.cos(4 * np.pi * frequency * t + phase) * 0.1

def create_3d_topology_graph():
    """Create an interactive 3D visualization of the system's topological architecture"""
    # Enhanced nodes with detailed state information
    nodes = {
        'input': {
            'pos': [-2, 0, 0],
            'name': 'Input Layer',
            'color': 'rgb(31, 119, 180)',
            'state_space_radius': 0.3,
            'tooltip': """Input Layer

            State Transitions:
            • Classical → Quantum Encoding
              - Data normalization
              - Feature extraction
              - State preparation

            Processing Pipeline:
            • Parallel stream initialization
            • Dimensional mapping
            • Phase space preparation
            • Error boundary definition

            Current State:
            • Amplitude: Classical values
            • Phase: Initial configuration
            • Dimension: N-dimensional mapping"""
        },
        'quantum_encoding': {
            'pos': [-1, 1, 1],
            'name': 'Quantum State Encoding',
            'color': 'rgb(255, 127, 14)',
            'state_space_radius': 0.4,
            'tooltip': """Quantum State Encoding

            Encoding Process:
            • State Space Mapping
              - Multi-dimensional encoding
              - Phase relationship preservation
              - Amplitude distribution

            Optimization:
            • Dynamic compression
            • State fidelity verification
            • Entropy minimization
            • Topological embedding

            Current State:
            • Coherence: Maintained
            • Fidelity: Optimized
            • Entropy: Minimized"""
        },
        # Add intermediate processing nodes
        'state_prep': {
            'pos': [-0.5, 0.5, 0.5],
            'name': 'State Preparation',
            'color': 'rgb(44, 160, 44)',
            'state_space_radius': 0.2,
            'tooltip': """State Preparation

            Operations:
            • Initial state configuration
            • Basis state selection
            • Phase alignment
            • Amplitude normalization"""
        },
        'error_correction': {
            'pos': [0, 2, 0],
            'name': 'Error Correction',
            'color': 'rgb(44, 160, 44)',
            'state_space_radius': 0.35,
            'tooltip': """Error Correction

            Protection Mechanisms:
            • Surface Code Implementation
              - Stabilizer measurements
              - Syndrome detection
              - Error correction

            Real-time Monitoring:
            • State fidelity tracking
            • Error rate analysis
            • Correction verification

            Current State:
            • Error Rate: Monitored
            • Protection: Active
            • Stability: Maintained"""
        },
        'parallel_proc': {
            'pos': [0, 0, 2],
            'name': 'Parallel Processing',
            'color': 'rgb(214, 39, 40)',
            'state_space_radius': 0.35,
            'tooltip': """Parallel Processing

            Execution Paths:
            • Multi-threaded Operations
              - State transformation
              - Error correction
              - Resource allocation

            Synchronization:
            • State coherence
            • Resource management
            • Operation timing

            Performance:
            • Throughput: Optimized
            • Latency: Minimized
            • Efficiency: Maximized"""
        },
        'state_transform': {
            'pos': [1, 1, 1],
            'name': 'State Transformation',
            'color': 'rgb(148, 103, 189)',
            'state_space_radius': 0.4,
            'tooltip': """State Transformation

            Quantum Operations:
            • Unitary Transformations
              - Phase manipulation
              - Amplitude adjustment
              - Basis transformation

            Optimization:
            • Operation scheduling
            • Resource allocation
            • State verification

            Current State:
            • Operations: In progress
            • Fidelity: Monitored
            • Resources: Allocated"""
        },
        'output': {
            'pos': [2, 0, 0],
            'name': 'Output Layer',
            'color': 'rgb(140, 86, 75)',
            'state_space_radius': 0.3,
            'tooltip': """Output Layer

            Measurement Process:
            • State Collapse
              - Basis selection
              - Measurement execution
              - Result verification

            Classical Translation:
            • Data reconstruction
            • Error analysis
            • Format conversion

            Final State:
            • Results: Verified
            • Accuracy: Confirmed
            • Format: Classical"""
        }
    }

    # Enhanced edges with complex flow patterns
    edges = [
        ('input', 'state_prep', 'Initial Data Flow'),
        ('state_prep', 'quantum_encoding', 'State Preparation'),
        ('quantum_encoding', 'error_correction', 'Protected State Transfer'),
        ('quantum_encoding', 'parallel_proc', 'Parallel Distribution'),
        ('error_correction', 'state_transform', 'Error-Protected Flow'),
        ('parallel_proc', 'state_transform', 'Synchronized Operations'),
        ('state_transform', 'output', 'Classical Reconstruction')
    ]

    # Create the 3D visualization
    fig = go.Figure()

    # Add nodes with enhanced state space visualization
    for node_id, node in nodes.items():
        # Create state space sphere
        theta = np.linspace(0, 2*np.pi, 30)
        phi = np.linspace(0, np.pi, 30)
        r = node['state_space_radius']

        x = node['pos'][0] + r * np.outer(np.cos(theta), np.sin(phi))
        y = node['pos'][1] + r * np.outer(np.sin(theta), np.sin(phi))
        z = node['pos'][2] + r * np.outer(np.ones(30), np.cos(phi))

        # Add state space surface
        fig.add_trace(go.Surface(
            x=x, y=y, z=z,
            colorscale=[[0, node['color']], [1, 'white']],
            opacity=0.3,
            showscale=False,
            hoverinfo='skip'
        ))

        # Add node marker
        fig.add_trace(go.Scatter3d(
            x=[node['pos'][0]],
            y=[node['pos'][1]],
            z=[node['pos'][2]],
            mode='markers+text',
            name=node['name'],
            marker=dict(
                size=15,
                color=node['color'],
                symbol='circle',
                line=dict(color='white', width=2)
            ),
            text=[node['name']],
            textposition='top center',
            hovertext=[node['tooltip']],
            hoverinfo='text',
            showlegend=False
        ))

    # Add edges with enhanced flow visualization
    for edge in edges:
        start = nodes[edge[0]]['pos']
        end = nodes[edge[1]]['pos']

        # Create multiple flow paths
        num_paths = 3
        for path_idx in range(num_paths):
            pts = np.linspace(0, 1, 50)
            phase = 2 * np.pi * path_idx / num_paths

            # Create helix-like paths with varying patterns
            x = np.array([start[0] + (end[0] - start[0])*t for t in pts])
            y = np.array([start[1] + (end[1] - start[1])*t + 
                         create_flow_animation(t, frequency=1+path_idx, phase=phase) for t in pts])
            z = np.array([start[2] + (end[2] - start[2])*t + 
                         create_flow_animation(t, frequency=2+path_idx, phase=phase+np.pi/2) for t in pts])

            # Add flow path
            fig.add_trace(go.Scatter3d(
                x=x, y=y, z=z,
                mode='lines',
                line=dict(
                    color='rgb(128, 128, 128)',
                    width=3 if path_idx == 0 else 1,
                    dash='solid' if path_idx == 0 else 'dot'
                ),
                opacity=0.7 if path_idx == 0 else 0.3,
                hovertext=[edge[2]],
                hoverinfo='text',
                showlegend=False
            ))

    # Update layout for enhanced 3D visualization
    fig.update_layout(
        scene=dict(
            xaxis=dict(showticklabels=False, showgrid=False, zeroline=False),
            yaxis=dict(showticklabels=False, showgrid=False, zeroline=False),
            zaxis=dict(showticklabels=False, showgrid=False, zeroline=False),
            camera=dict(
                up=dict(x=0, y=0, z=1),
                center=dict(x=0, y=0, z=0),
                eye=dict(x=2, y=2, z=1.5)
            ),
            bgcolor='rgba(0,0,0,0)'
        ),
        margin=dict(l=0, r=0, t=0, b=0),
        showlegend=False,
        height=800,
        paper_bgcolor='rgba(0,0,0,0)'
    )

    return fig

def get_node_explanation(node_name):
    """Get detailed explanation for each architectural component"""
    explanations = {
        'Input Layer': """
        The Input Layer serves as the gateway for classical data into our quantum-inspired system:

        **Data Processing Pipeline:**
        • Automated data normalization and preprocessing
        • Advanced feature extraction using neural networks
        • Parallel data stream management
        • Real-time data validation and optimization

        **State Preparation:**
        • Initial quantum-inspired state configuration
        • Phase space mapping
        • Amplitude distribution optimization
        • Error boundary definition
        """,
        'Quantum State Encoding': """
        Quantum State Encoding transforms classical information into our quantum-inspired framework:

        **Encoding Process:**
        • Multi-dimensional state space mapping
        • Phase and amplitude encoding schemes
        • Quantum superposition principle implementation
        • Topological state representation

        **Optimization Features:**
        • Dynamic state compression
        • Entropy-based encoding optimization
        • Phase space efficiency maximization
        • State fidelity verification
        """,
        'Error Correction': """
        Error Correction implements sophisticated topological protection mechanisms:

        **Protection Systems:**
        • Surface code implementation
        • Real-time stabilizer measurements
        • Topological error detection
        • State recovery protocols

        **Advanced Features:**
        • Adaptive error threshold adjustment
        • Multi-layer protection schemes
        • Quantum-inspired syndrome measurement
        • State preservation optimization
        """,
        'Parallel Processing': """
        Parallel Processing enables simultaneous quantum-inspired operations:

        **Processing Architecture:**
        • Multi-threaded state manipulation
        • Distributed quantum operations
        • Synchronization mechanisms
        • Resource allocation optimization

        **System Features:**
        • Dynamic load balancing
        • State coherence maintenance
        • Parallel error correction
        • Real-time performance optimization
        """,
        'State Transformation': """
        State Transformation applies sophisticated quantum-inspired operations:

        **Transformation Mechanisms:**
        • Unitary transformation implementation
        • Non-linear operation handling
        • Phase space manipulation
        • State measurement protocols

        **Advanced Features:**
        • Adaptive transformation optimization
        • State fidelity preservation
        • Quantum-inspired gate operations
        • Measurement-based feedback
        """,
        'Output Layer': """
        Output Layer converts quantum-inspired states back to classical form:

        **Output Processing:**
        • State measurement and collapse
        • Classical data reconstruction
        • Result verification and validation
        • Error margin analysis

        **System Features:**
        • Adaptive output optimization
        • Multi-format data translation
        • Result confidence scoring
        • Performance metrics tracking
        """
    }
    return explanations.get(node_name, "No explanation available.")

def render_architecture():
    """Render the interactive architecture visualization"""
    st.title("Quantum-Inspired Topological Architecture")

    with st.expander("ℹ️ About the Architecture", expanded=True):
        st.write("""
        Our system implements a sophisticated quantum-inspired architecture that leverages 
        topological protection and parallel processing. The interactive visualization below 
        demonstrates how different components interact to process and transform data through 
        quantum-inspired states.

        **Key Features:**
        • Multi-dimensional state space encoding
        • Parallel processing pathways
        • Topological error protection
        • Real-time state transformation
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
        st.info("""
        **Interactive Features:**
        • Hover over nodes to see detailed information
        • Click and drag to rotate the visualization
        • Scroll to zoom in/out
        • Hover over edges to see data flow information
        """)
        fig = create_3d_topology_graph()
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Component Details")
        selected_component = st.selectbox(
            "Select component to explore",
            ["Input Layer", "Quantum State Encoding", "Error Correction",
             "Parallel Processing", "State Transformation", "Output Layer", "State Preparation"]
        )

        st.markdown("### Component Description")
        st.markdown(get_node_explanation(selected_component))

    # System Flow with Enhanced Explanation
    st.subheader("System Flow & State Transitions")
    st.write("""
    Our architecture processes data through multiple parallel paths, leveraging quantum-inspired 
    principles for optimal performance. The system implements a sophisticated flow of operations:
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        **🔄 Data Ingestion & Encoding**
        1. Data Preprocessing
           • Normalization
           • Feature extraction
           • State preparation
        2. Quantum Encoding
           • Phase encoding
           • Amplitude mapping
           • State space optimization
        """)

    with col2:
        st.markdown("""
        **🛡️ Protection & Processing**
        1. Error Protection
           • Topological guards
           • Surface code implementation
           • State stabilization
        2. Parallel Operations
           • Multi-threaded processing
           • State synchronization
           • Resource optimization
        """)

    with col3:
        st.markdown("""
        **🎯 Transformation & Output**
        1. State Operations
           • Unitary transformations
           • Non-linear operations
           • Phase manipulation
        2. Classical Output
           • State measurement
           • Data reconstruction
           • Result verification
        """)

    # Performance Characteristics
    with st.expander("🎯 Performance Characteristics"):
        st.write("""
        Our architecture achieves superior performance through sophisticated quantum-inspired mechanisms:

        **1. Parallel Processing Optimization**
        - Multiple quantum-inspired operations execute simultaneously
        - Dynamic load balancing and resource allocation
        - Real-time performance monitoring and adjustment

        **2. Topological Protection Enhancement**
        - Error rates minimized through geometric properties
        - Multi-layer protection schemes
        - Adaptive error threshold adjustment

        **3. State Preservation Technology**
        - Quantum coherence maintained through advanced techniques
        - Phase space optimization
        - State fidelity verification

        **4. Efficient Encoding Systems**
        - Data compression leverages quantum-inspired principles
        - Entropy-based optimization
        - Dynamic state space mapping
        """)