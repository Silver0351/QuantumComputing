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
    """Create an interactive 3D visualization of the neural network architecture"""
    # Define neural network layers and processing nodes
    nodes = {
        'input_layer': {
            'pos': [-2, 0, 0],
            'name': 'Input Layer',
            'color': 'rgb(31, 119, 180)',
            'state_space_radius': 0.3,
            'text': "Input Layer<br><br>" + 
                   "Neural Processing:<br>" +
                   "• Feature normalization<br>" +
                   "• Input dimensionality: 256<br>" +
                   "• Batch processing<br><br>" +
                   "Current State:<br>" +
                   "• Activation: ReLU<br>" +
                   "• Dropout: 0.2<br>" +
                   "• Batch Norm: Active"
        },
        'hidden_layer_1': {
            'pos': [-1, 1, 1],
            'name': 'Hidden Layer 1',
            'color': 'rgb(255, 127, 14)',
            'state_space_radius': 0.4,
            'text': "Hidden Layer 1<br><br>" +
                   "Architecture:<br>" +
                   "• Neurons: 512<br>" +
                   "• Activation: ReLU<br>" +
                   "• Weight Init: He Normal<br><br>" +
                   "Performance:<br>" +
                   "• Gradient Flow: Stable<br>" +
                   "• Learning Rate: Adaptive"
        },
        'attention_mechanism': {
            'pos': [-0.5, 0.5, 0.5],
            'name': 'Attention Module',
            'color': 'rgb(44, 160, 44)',
            'state_space_radius': 0.25,
            'text': "Attention Module<br><br>" +
                   "Operations:<br>" +
                   "• Self-attention<br>" +
                   "• Multi-head processing<br>" +
                   "• Context aggregation<br><br>" +
                   "Metrics:<br>" +
                   "• Heads: 8<br>" +
                   "• Attention Score: High"
        },
        'hidden_layer_2': {
            'pos': [0, 2, 0],
            'name': 'Hidden Layer 2',
            'color': 'rgb(214, 39, 40)',
            'state_space_radius': 0.35,
            'text': "Hidden Layer 2<br><br>" +
                   "Architecture:<br>" +
                   "• Neurons: 256<br>" +
                   "• Activation: ReLU<br>" +
                   "• Residual Connections<br><br>" +
                   "Status:<br>" +
                   "• Gradient: Healthy<br>" +
                   "• Features: Specialized"
        },
        'parallel_processing': {
            'pos': [0, 0, 2],
            'name': 'Parallel Processing',
            'color': 'rgb(148, 103, 189)',
            'state_space_radius': 0.35,
            'text': "Parallel Processing<br><br>" +
                   "Computation:<br>" +
                   "• GPU acceleration<br>" +
                   "• Batch parallelization<br>" +
                   "• Dynamic batching<br><br>" +
                   "Metrics:<br>" +
                   "• Utilization: 85%<br>" +
                   "• Throughput: Optimal"
        },
        'feature_extraction': {
            'pos': [1, 1, 1],
            'name': 'Feature Extraction',
            'color': 'rgb(140, 86, 75)',
            'state_space_radius': 0.4,
            'text': "Feature Extraction<br><br>" +
                   "Operations:<br>" +
                   "• Deep feature learning<br>" +
                   "• Pattern recognition<br>" +
                   "• Feature mapping<br><br>" +
                   "Status:<br>" +
                   "• Precision: High<br>" +
                   "• Features: Rich"
        },
        'optimization': {
            'pos': [1.5, 0.5, 0.5],
            'name': 'Optimization',
            'color': 'rgb(227, 119, 194)',
            'state_space_radius': 0.25,
            'text': "Optimization<br><br>" +
                   "Parameters:<br>" +
                   "• Algorithm: Adam<br>" +
                   "• Learning rate: 0.001<br>" +
                   "• Weight decay: 1e-5<br><br>" +
                   "Performance:<br>" +
                   "• Loss: Decreasing<br>" +
                   "• Convergence: Stable"
        },
        'output_layer': {
            'pos': [2, 0, 0],
            'name': 'Output Layer',
            'color': 'rgb(127, 127, 127)',
            'state_space_radius': 0.3,
            'text': "Output Layer<br><br>" +
                   "Architecture:<br>" +
                   "• Neurons: 128<br>" +
                   "• Activation: Softmax<br>" +
                   "• Output dim: Task-specific<br><br>" +
                   "Status:<br>" +
                   "• Confidence: High<br>" +
                   "• Predictions: Ready"
        }
    }

    # Define neural pathways and connections
    edges = [
        ('input_layer', 'hidden_layer_1', 'Forward Propagation'),
        ('hidden_layer_1', 'attention_mechanism', 'Attention Processing'),
        ('attention_mechanism', 'hidden_layer_2', 'Context Integration'),
        ('hidden_layer_1', 'parallel_processing', 'Parallel Distribution'),
        ('hidden_layer_2', 'feature_extraction', 'Feature Learning'),
        ('parallel_processing', 'feature_extraction', 'Merged Processing'),
        ('feature_extraction', 'optimization', 'Parameter Updates'),
        ('optimization', 'output_layer', 'Prediction Generation')
    ]

    # Alternative processing paths
    alt_paths = [
        ('input_layer', 'parallel_processing', 'Direct Processing'),
        ('hidden_layer_1', 'feature_extraction', 'Skip Connection'),
        ('attention_mechanism', 'optimization', 'Direct Optimization'),
        ('parallel_processing', 'output_layer', 'Fast Forward'),
        ('hidden_layer_2', 'output_layer', 'Residual Connection')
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
            hovertext=[node['text']],
            hoverinfo='text',
            hoverlabel=dict(
                bgcolor='white',
                font_size=14,
                font_family="Arial"
            ),
            showlegend=False
        ))

    # Add neural pathways with flow visualization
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
                    color=nodes[edge[0]]['color'],
                    width=3 if path_idx == 0 else 1,
                    dash='solid' if path_idx == 0 else 'dot'
                ),
                opacity=0.7 if path_idx == 0 else 0.3,
                hovertext=[f"{edge[2]}<br>Path: {edge[0]} → {edge[1]}"],
                hoverinfo='text',
                hoverlabel=dict(
                    bgcolor='white',
                    font_size=12,
                    font_family="Arial"
                ),
                showlegend=False
            ))

    # Add alternative neural pathways
    for alt_edge in alt_paths:
        start = nodes[alt_edge[0]]['pos']
        end = nodes[alt_edge[1]]['pos']

        pts = np.linspace(0, 1, 50)
        x = np.array([start[0] + (end[0] - start[0])*t for t in pts])
        y = np.array([start[1] + (end[1] - start[1])*t + 
                     create_flow_animation(t, frequency=0.5, phase=np.pi/4) for t in pts])
        z = np.array([start[2] + (end[2] - start[2])*t + 
                     create_flow_animation(t, frequency=0.75, phase=np.pi/3) for t in pts])

        fig.add_trace(go.Scatter3d(
            x=x, y=y, z=z,
            mode='lines',
            line=dict(
                color='rgba(150, 150, 150, 0.5)',
                width=2,
                dash='dash'
            ),
            hovertext=[f"Alternative Path: {alt_edge[2]}"],
            hoverinfo='text',
            hoverlabel=dict(
                bgcolor='white',
                font_size=12,
                font_family="Arial"
            ),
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
    """Get detailed explanation for each neural network component"""
    explanations = {
        'Input Layer': """
        The Input Layer processes raw data and prepares it for neural network processing:

        **Data Processing Pipeline:**
        • Automated data normalization and preprocessing
        • Feature scaling and standardization
        • Batch preparation and management
        • Input validation and optimization

        **Layer Configuration:**
        • Input dimensionality: 256
        • Batch normalization
        • Dropout rate: 0.2
        • Activation: ReLU
        """,
        'Hidden Layer 1': """
        First hidden layer implements core neural network operations:

        **Layer Architecture:**
        • 512 neurons with ReLU activation
        • He normal weight initialization
        • Batch normalization
        • Dropout for regularization

        **Processing Features:**
        • Gradient flow optimization
        • Adaptive learning rates
        • Weight updates and backpropagation
        • Feature transformation
        """,
        'Attention Module': """
        Attention mechanism enhances feature relevance and context:

        **Attention Operations:**
        • Multi-head self-attention
        • Context vector computation
        • Attention score calculation
        • Position-wise feed-forward

        **Implementation Details:**
        • 8 attention heads
        • Scaled dot-product attention
        • Residual connections
        • Layer normalization
        """,
        'Hidden Layer 2': """
        Second hidden layer with specialized feature processing:

        **Layer Configuration:**
        • 256 neurons with ReLU activation
        • Residual connections
        • Layer normalization
        • Specialized feature detection

        **Advanced Features:**
        • Gradient monitoring
        • Feature specialization
        • Adaptive computation
        • Performance optimization
        """,
        'Parallel Processing': """
        Enables efficient parallel neural computations:

        **Processing Architecture:**
        • GPU-accelerated computations
        • Batch parallelization
        • Dynamic batch sizing
        • Resource optimization

        **System Features:**
        • Load balancing
        • Memory management
        • Throughput optimization
        • Resource utilization
        """,
        'Feature Extraction': """
        Advanced feature learning and pattern recognition:

        **Extraction Process:**
        • Deep feature learning
        • Pattern recognition
        • Feature mapping
        • Dimensionality reduction

        **Key Capabilities:**
        • High-precision extraction
        • Rich feature representation
        • Pattern abstraction
        • Feature importance scoring
        """,
        'Optimization': """
        Neural network optimization and parameter updates:

        **Optimization Process:**
        • Adam optimizer
        • Learning rate scheduling
        • Weight decay implementation
        • Gradient clipping

        **Performance Metrics:**
        • Loss monitoring
        • Convergence tracking
        • Parameter updates
        • Learning stability
        """,
        'Output Layer': """
        Final layer for prediction generation:

        **Layer Architecture:**
        • Task-specific output dimension
        • Softmax activation
        • Output normalization
        • Prediction confidence scoring

        **Processing Features:**
        • Result validation
        • Confidence thresholding
        • Output formatting
        • Performance monitoring
        """
    }
    return explanations.get(node_name, "No explanation available.")

def render_architecture():
    """Render the interactive neural network visualization"""
    st.title("Neural Network Architecture")

    with st.expander("ℹ️ About the Architecture", expanded=True):
        st.write("""
        Our neural network implements a sophisticated architecture with attention mechanisms 
        and parallel processing capabilities. The interactive visualization below demonstrates 
        how different components process and transform data through the network.

        **Key Features:**
        • Multi-layer neural processing
        • Attention-based feature enhancement
        • Parallel computation paths
        • Advanced optimization techniques
        """)

        if st.button("🤖 Get AI Explanation"):
            explanation = ai_explainer.explain_concept(
                "neural network architecture and its components"
            )
            st.info(explanation)

    # Create two columns for the visualization and explanations
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("Interactive Neural Network Visualization")
        st.info("""
        **Interactive Features:**
        • Hover over nodes to see layer details
        • Click and drag to rotate the visualization
        • Scroll to zoom in/out
        • Hover over connections to see data flow
        """)
        fig = create_3d_topology_graph()
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Layer Details")
        selected_component = st.selectbox(
            "Select layer to explore",
            ["Input Layer", "Hidden Layer 1", "Attention Module", "Hidden Layer 2",
             "Parallel Processing", "Feature Extraction", "Optimization", "Output Layer"]
        )

        st.markdown("### Layer Description")
        st.markdown(get_node_explanation(selected_component))

    # Neural Network Flow
    st.subheader("Neural Network Flow & Processing")
    st.write("""
    Our architecture processes data through multiple parallel paths, implementing
    sophisticated neural network operations:
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        **🔄 Input Processing**
        1. Data Preparation
           • Normalization
           • Feature scaling
           • Batch processing
        2. Initial Layer
           • Feature transformation
           • Activation functions
           • Batch normalization
        """)

    with col2:
        st.markdown("""
        **🛡️ Hidden Layer Processing**
        1. Feature Learning
           • Deep transformations
           • Attention mechanisms
           • Pattern recognition
        2. Parallel Operations
           • GPU acceleration
           • Batch parallelization
           • Resource optimization
        """)

    with col3:
        st.markdown("""
        **🎯 Output Generation**
        1. Final Processing
           • Feature aggregation
           • State transformation
           • Output preparation
        2. Prediction
           • Confidence scoring
           • Result validation
           • Output formatting
        """)

    # Performance Characteristics
    with st.expander("🎯 Performance Characteristics"):
        st.write("""
        Our neural network achieves superior performance through sophisticated mechanisms:

        **1. Processing Optimization**
        - Multiple operations execute in parallel
        - Dynamic batch sizing and resource allocation
        - Real-time performance monitoring

        **2. Learning Enhancement**
        - Advanced optimization algorithms
        - Adaptive learning rates
        - Gradient flow optimization

        **3. Feature Processing**
        - Rich feature extraction
        - Pattern recognition
        - Attention-based enhancement

        **4. Output Generation**
        - Confidence-based prediction
        - Result validation
        - Performance tracking
        """)