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
            'text': "<b>Input Layer</b><br><br>" + 
                   "<b>Neural Processing:</b><br>" +
                   "• Feature normalization<br>" +
                   "• Input dimensionality: 256<br>" +
                   "• Batch processing<br><br>" +
                   "<b>Current State:</b><br>" +
                   "• Activation: ReLU<br>" +
                   "• Dropout: 0.2<br>" +
                   "• Batch Norm: Active"
        },
        'preprocessing': {
            'pos': [-1.75, 0.5, 0.25],
            'name': 'Preprocessing',
            'color': 'rgb(255, 127, 14)',
            'state_space_radius': 0.25,
            'text': "<b>Preprocessing</b><br><br>" +
                   "<b>Operations:</b><br>" +
                   "• Data cleaning<br>" +
                   "• Normalization<br>" +
                   "• Feature scaling<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Active: True<br>" +
                   "• Efficiency: 98%"
        },
        'feature_prep': {
            'pos': [-1.5, 0.75, 0.5],
            'name': 'Feature Preparation',
            'color': 'rgb(44, 160, 44)',
            'state_space_radius': 0.25,
            'text': "<b>Feature Preparation</b><br><br>" +
                   "<b>Operations:</b><br>" +
                   "• Feature engineering<br>" +
                   "• Dimensionality reduction<br>" +
                   "• Feature selection<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Processing: Active<br>" +
                   "• Efficiency: 95%"
        },
        'hidden_layer_1': {
            'pos': [-1, 1, 1],
            'name': 'Hidden Layer 1',
            'color': 'rgb(214, 39, 40)',
            'state_space_radius': 0.4,
            'text': "<b>Hidden Layer 1</b><br><br>" +
                   "<b>Architecture:</b><br>" +
                   "• Neurons: 512<br>" +
                   "• Activation: ReLU<br>" +
                   "• Weight Init: He Normal<br><br>" +
                   "<b>Performance:</b><br>" +
                   "• Gradient Flow: Stable<br>" +
                   "• Learning Rate: Adaptive"
        },
        'attention_mechanism': {
            'pos': [-0.5, 0.5, 0.5],
            'name': 'Attention Module',
            'color': 'rgb(148, 103, 189)',
            'state_space_radius': 0.3,
            'text': "<b>Attention Module</b><br><br>" +
                   "<b>Operations:</b><br>" +
                   "• Self-attention<br>" +
                   "• Multi-head processing<br>" +
                   "• Context aggregation<br><br>" +
                   "<b>Metrics:</b><br>" +
                   "• Heads: 8<br>" +
                   "• Attention Score: High"
        },
        'transformer_block': {
            'pos': [-0.5, 1.5, 1.0],
            'name': 'Transformer Block',
            'color': 'rgb(140, 86, 75)',
            'state_space_radius': 0.3,
            'text': "<b>Transformer Block</b><br><br>" +
                   "<b>Components:</b><br>" +
                   "• Multi-head attention<br>" +
                   "• Feed-forward network<br>" +
                   "• Layer normalization<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Processing: Active<br>" +
                   "• Performance: Optimal"
        },
        'residual_connections': {
            'pos': [-0.25, 1.25, 0.75],
            'name': 'Residual Block',
            'color': 'rgb(227, 119, 194)',
            'state_space_radius': 0.25,
            'text': "<b>Residual Block</b><br><br>" +
                   "<b>Functions:</b><br>" +
                   "• Skip connections<br>" +
                   "• Gradient flow<br>" +
                   "• Feature preservation<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Active paths: All<br>" +
                   "• Performance: High"
        },
        'hidden_layer_2': {
            'pos': [0, 2, 0],
            'name': 'Hidden Layer 2',
            'color': 'rgb(127, 127, 127)',
            'state_space_radius': 0.35,
            'text': "<b>Hidden Layer 2</b><br><br>" +
                   "<b>Architecture:</b><br>" +
                   "• Neurons: 256<br>" +
                   "• Activation: ReLU<br>" +
                   "• Residual Connections<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Gradient: Healthy<br>" +
                   "• Features: Specialized"
        },
        'parallel_processing': {
            'pos': [0, 0, 2],
            'name': 'Parallel Processing',
            'color': 'rgb(188, 189, 34)',
            'state_space_radius': 0.35,
            'text': "<b>Parallel Processing</b><br><br>" +
                   "<b>Computation:</b><br>" +
                   "• GPU acceleration<br>" +
                   "• Batch parallelization<br>" +
                   "• Dynamic batching<br><br>" +
                   "<b>Metrics:</b><br>" +
                   "• Utilization: 85%<br>" +
                   "• Throughput: Optimal"
        },
        'feature_extraction': {
            'pos': [1, 1, 1],
            'name': 'Feature Extraction',
            'color': 'rgb(23, 190, 207)',
            'state_space_radius': 0.4,
            'text': "<b>Feature Extraction</b><br><br>" +
                   "<b>Operations:</b><br>" +
                   "• Deep feature learning<br>" +
                   "• Pattern recognition<br>" +
                   "• Feature mapping<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Precision: High<br>" +
                   "• Features: Rich"
        },
        'normalization': {
            'pos': [1.25, 1.25, 0.75],
            'name': 'Normalization',
            'color': 'rgb(31, 119, 180)',
            'state_space_radius': 0.25,
            'text': "<b>Normalization</b><br><br>" +
                   "<b>Operations:</b><br>" +
                   "• Batch normalization<br>" +
                   "• Layer normalization<br>" +
                   "• Feature scaling<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Active: True<br>" +
                   "• Performance: Optimal"
        },
        'optimization': {
            'pos': [1.5, 0.5, 0.5],
            'name': 'Optimization',
            'color': 'rgb(255, 127, 14)',
            'state_space_radius': 0.25,
            'text': "<b>Optimization</b><br><br>" +
                   "<b>Parameters:</b><br>" +
                   "• Algorithm: Adam<br>" +
                   "• Learning rate: 0.001<br>" +
                   "• Weight decay: 1e-5<br><br>" +
                   "<b>Performance:</b><br>" +
                   "• Loss: Decreasing<br>" +
                   "• Convergence: Stable"
        },
        'output_layer': {
            'pos': [2, 0, 0],
            'name': 'Output Layer',
            'color': 'rgb(44, 160, 44)',
            'state_space_radius': 0.3,
            'text': "<b>Output Layer</b><br><br>" +
                   "<b>Architecture:</b><br>" +
                   "• Neurons: 128<br>" +
                   "• Activation: Softmax<br>" +
                   "• Output dim: Task-specific<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Confidence: High<br>" +
                   "• Predictions: Ready"
        }
    }

    # Define main neural pathways
    edges = [
        ('input_layer', 'preprocessing', 'Initial Processing'),
        ('preprocessing', 'feature_prep', 'Feature Engineering'),
        ('feature_prep', 'hidden_layer_1', 'Feature Flow'),
        ('hidden_layer_1', 'attention_mechanism', 'Attention Processing'),
        ('attention_mechanism', 'transformer_block', 'Transform Flow'),
        ('transformer_block', 'residual_connections', 'Residual Path'),
        ('residual_connections', 'hidden_layer_2', 'Enhanced Features'),
        ('hidden_layer_1', 'parallel_processing', 'Parallel Distribution'),
        ('hidden_layer_2', 'feature_extraction', 'Feature Learning'),
        ('feature_extraction', 'normalization', 'Feature Normalization'),
        ('parallel_processing', 'feature_extraction', 'Merged Processing'),
        ('normalization', 'optimization', 'Optimized Features'),
        ('optimization', 'output_layer', 'Final Output')
    ]

    # Alternative neural pathways
    alt_paths = [
        ('input_layer', 'parallel_processing', 'Direct Processing'),
        ('feature_prep', 'transformer_block', 'Quick Transform'),
        ('hidden_layer_1', 'feature_extraction', 'Skip Connection'),
        ('attention_mechanism', 'optimization', 'Direct Optimization'),
        ('parallel_processing', 'output_layer', 'Fast Forward'),
        ('hidden_layer_2', 'output_layer', 'Residual Connection'),
        ('preprocessing', 'hidden_layer_1', 'Direct Features'),
        ('transformer_block', 'feature_extraction', 'Direct Features'),
        ('residual_connections', 'optimization', 'Quick Optimization')
    ]

    # Create the 3D visualization
    fig = go.Figure()

    # Add nodes with click events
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

        # Add clickable node marker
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
            hoverinfo='skip',  # Disable hover
            customdata=[node['text']],  # Store node info for click events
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
                hoverinfo='skip',
                showlegend=False
            ))

    # Add alternative paths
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
            opacity=0.3,
            hoverinfo='skip',
            showlegend=False
        ))

    # Update layout for enhanced 3D visualization with grid
    fig.update_layout(
        scene=dict(
            xaxis=dict(
                showgrid=True,
                gridwidth=1,
                gridcolor='rgba(128, 128, 128, 0.2)',
                zeroline=True,
                zerolinewidth=2,
                zerolinecolor='rgba(128, 128, 128, 0.4)',
                showline=True,
                showticklabels=True,
                title='Layer Depth',
                tickfont=dict(color='white')
            ),
            yaxis=dict(
                showgrid=True,
                gridwidth=1,
                gridcolor='rgba(128, 128, 128, 0.2)',
                zeroline=True,
                zerolinewidth=2,
                zerolinecolor='rgba(128, 128, 128, 0.4)',
                showline=True,
                showticklabels=True,
                title='Feature Space',
                tickfont=dict(color='white')
            ),
            zaxis=dict(
                showgrid=True,
                gridwidth=1,
                gridcolor='rgba(128, 128, 128, 0.2)',
                zeroline=True,
                zerolinewidth=2,
                zerolinecolor='rgba(128, 128, 128, 0.4)',
                showline=True,
                showticklabels=True,
                title='Processing Depth',
                tickfont=dict(color='white')
            ),
            camera=dict(
                up=dict(x=0, y=0, z=1),
                center=dict(x=0, y=0, z=0),
                eye=dict(x=2, y=2, z=1.5)
            ),
            bgcolor='black'
        ),
        margin=dict(l=0, r=0, t=0, b=0),
        showlegend=False,
        height=800,
        paper_bgcolor='black',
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
        'Preprocessing': """
        Preprocessing module handles initial data transformation:

        **Core Operations:**
        • Data cleaning and filtering
        • Outlier detection and handling
        • Missing value imputation
        • Feature standardization

        **Performance Metrics:**
        • Real-time processing
        • Automated validation
        • Error detection
        • Quality assurance checks
        """,
        'Feature Preparation': """
        Feature preparation module implements advanced data engineering:

        **Processing Pipeline:**
        • Automated feature generation
        • Dimensionality reduction
        • Feature selection algorithms
        • Cross-validation methods

        **Engineering Aspects:**
        • Statistical analysis
        • Information gain calculation
        • Correlation analysis
        • Feature importance ranking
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
        'Transformer Block': """
        Transformer block utilizes advanced neural architectures:

        **Core Components:**
        • Multi-head attention mechanism
        • Position-wise feed-forward networks
        • Layer normalization layers
        • Residual connections

        **Processing Features:**
        • Parallel computation
        • Context-aware processing
        • Long-range dependency modeling
        • Adaptive feature transformation
        """,
        'Residual Block': """
        Residual connections enhance gradient flow and feature preservation:

        **Architecture Components:**
        • Skip connections
        • Identity mappings
        • Feature aggregation
        • Gradient highways

        **Advantages:**
        • Improved gradient flow
        • Better feature preservation
        • Reduced vanishing gradients
        • Enhanced training stability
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
        'Normalization': """
        Advanced normalization techniques for stable training:

        **Normalization Types:**
        • Batch normalization
        • Layer normalization
        • Instance normalization
        • Group normalization

        **Benefits:**
        • Improved training stability
        • Faster convergence
        • Reduced internal covariate shift
        • Better gradient flow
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

def get_node_info(node_name):
    """Get node information in formatted HTML"""
    nodes = {
        'input_layer': {
            'text': "<b>Input Layer</b><br><br>" + 
                   "<b>Neural Processing:</b><br>" +
                   "• Feature normalization<br>" +
                   "• Input dimensionality: 256<br>" +
                   "• Batch processing<br><br>" +
                   "<b>Current State:</b><br>" +
                   "• Activation: ReLU<br>" +
                   "• Dropout: 0.2<br>" +
                   "• Batch Norm: Active"
        },
        'preprocessing': {
            'text': "<b>Preprocessing</b><br><br>" +
                   "<b>Operations:</b><br>" +
                   "• Data cleaning<br>" +
                   "• Normalization<br>" +
                   "• Feature scaling<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Active: True<br>" +
                   "• Efficiency: 98%"
        },
        'feature_preparation': {
            'text': "<b>Feature Preparation</b><br><br>" +
                   "<b>Operations:</b><br>" +
                   "• Feature engineering<br>" +
                   "• Dimensionality reduction<br>" +
                   "• Feature selection<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Processing: Active<br>" +
                   "• Efficiency: 95%"
        },
        'hidden_layer_1': {
            'text': "<b>Hidden Layer 1</b><br><br>" +
                   "<b>Architecture:</b><br>" +
                   "• Neurons: 512<br>" +
                   "• Activation: ReLU<br>" +
                   "• Weight Init: He Normal<br><br>" +
                   "<b>Performance:</b><br>" +
                   "• Gradient Flow: Stable<br>" +
                   "• Learning Rate: Adaptive"
        },
        'attention_module': {
            'text': "<b>Attention Module</b><br><br>" +
                   "<b>Operations:</b><br>" +
                   "• Self-attention<br>" +
                   "• Multi-head processing<br>" +
                   "• Context aggregation<br><br>" +
                   "<b>Metrics:</b><br>" +
                   "• Heads: 8<br>" +
                   "• Attention Score: High"
        },
        'transformer_block': {
            'text': "<b>Transformer Block</b><br><br>" +
                   "<b>Components:</b><br>" +
                   "• Multi-head attention<br>" +
                   "• Feed-forward network<br>" +
                   "• Layer normalization<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Processing: Active<br>" +
                   "• Performance: Optimal"
        },
        'residual_block': {
            'text': "<b>Residual Block</b><br><br>" +
                   "<b>Functions:</b><br>" +
                   "• Skip connections<br>" +
                   "• Gradient flow<br>" +
                   "• Feature preservation<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Active paths: All<br>" +
                   "• Performance: High"
        },
        'hidden_layer_2': {
            'text': "<b>Hidden Layer 2</b><br><br>" +
                   "<b>Architecture:</b><br>" +
                   "• Neurons: 256<br>" +
                   "• Activation: ReLU<br>" +
                   "• Residual Connections<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Gradient: Healthy<br>" +
                   "• Features: Specialized"
        },
        'parallel_processing': {
            'text': "<b>Parallel Processing</b><br><br>" +
                   "<b>Computation:</b><br>" +
                   "• GPU acceleration<br>" +
                   "• Batch parallelization<br>" +
                   "• Dynamic batching<br><br>" +
                   "<b>Metrics:</b><br>" +
                   "• Utilization: 85%<br>" +
                   "• Throughput: Optimal"
        },
        'feature_extraction': {
            'text': "<b>Feature Extraction</b><br><br>" +
                   "<b>Operations:</b><br>" +
                   "• Deep feature learning<br>" +
                   "• Pattern recognition<br>" +
                   "• Feature mapping<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Precision: High<br>" +
                   "• Features: Rich"
        },
        'normalization': {
            'text': "<b>Normalization</b><br><br>" +
                   "<b>Operations:</b><br>" +
                   "• Batch normalization<br>" +
                   "• Layer normalization<br>" +
                   "• Feature scaling<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Active: True<br>" +
                   "• Performance: Optimal"
        },
        'optimization': {
            'text': "<b>Optimization</b><br><br>" +
                   "<b>Parameters:</b><br>" +
                   "• Algorithm: Adam<br>" +
                   "• Learning rate: 0.001<br>" +
                   "• Weight decay: 1e-5<br><br>" +
                   "<b>Performance:</b><br>" +
                   "• Loss: Decreasing<br>" +
                   "• Convergence: Stable"
        },
        'output_layer': {
            'text': "<b>Output Layer</b><br><br>" +
                   "<b>Architecture:</b><br>" +
                   "• Neurons: 128<br>" +
                   "• Activation: Softmax<br>" +
                   "• Output dim: Task-specific<br><br>" +
                   "<b>Status:</b><br>" +
                   "• Confidence: High<br>" +
                   "• Predictions: Ready"
        }
    }
    node_key = node_name.lower().replace(" ", "_")
    return nodes.get(node_key, {'text': 'Node information not available'})['text']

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

    # Create columns for visualization and controls
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("Interactive Neural Network Visualization")
        # Display the visualization
        fig = create_3d_topology_graph()
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Node Information")
        # Create dropdown for node selection
        node_options = [
            "Input Layer", "Preprocessing", "Feature Preparation",
            "Hidden Layer 1", "Attention Module", "Transformer Block",
            "Residual Block", "Hidden Layer 2", "Parallel Processing",
            "Feature Extraction", "Normalization", "Optimization",
            "Output Layer"
        ]

        selected_node = st.selectbox(
            "Select a node to view details",
            node_options,
            key="node_selector"
        )

        # Display node information
        if selected_node:
            st.markdown("### Node Details")
            st.markdown(get_node_info(selected_node))
            st.markdown("### Detailed Description")
            st.markdown(get_node_explanation(selected_node))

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