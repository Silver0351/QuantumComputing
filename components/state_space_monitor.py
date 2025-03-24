"""
State Space Monitoring Component

This component provides visualization and monitoring for state spaces in holographic
environments using Chebyshev interpolation. It allows for dynamic adjustment and
monitoring of quantum and tensor states with real-time coherence tracking and
error correction capabilities.
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from typing import Dict, List, Tuple, Optional, Any
import psutil
import time
from utils.chebyshev_interpolator import ChebyshevInterpolator

# Initialize the interpolator in session state if not already present
def get_interpolator():
    if 'chebyshev_interpolator' not in st.session_state:
        st.session_state.chebyshev_interpolator = ChebyshevInterpolator(dimension=3, order=3)
        
        # Add some initial nodes (we'll replace this with real data in a real app)
        # For demo purposes only
        interpolator = st.session_state.chebyshev_interpolator
        if len(interpolator.nodes) == 0:
            # Create a few nodes in a tetrahedron shape
            positions = [
                np.array([1.0, 0.0, 0.0]),  # Red corner
                np.array([0.0, 1.0, 0.0]),  # Green corner
                np.array([0.0, 0.0, 1.0]),  # Blue corner
                np.array([0.0, 0.0, 0.0]),  # Origin (black)
            ]
            
            # Create quantum states for these nodes 
            # (in a real app, these would be actual quantum states)
            states = [
                np.array([0.7071, 0.7071]),  # |+⟩ state
                np.array([0.7071, -0.7071]),  # |−⟩ state
                np.array([1.0, 0.0]),        # |0⟩ state
                np.array([0.0, 1.0])         # |1⟩ state
            ]
            
            # Add nodes
            for i, (pos, state) in enumerate(zip(positions, states)):
                interpolator.add_node(f"node_{i}", pos, state)
    
    return st.session_state.chebyshev_interpolator

def create_state_space_visualization(interpolator):
    """Create interactive 3D visualization of the state space"""
    # Get visualization data
    viz_data = interpolator.get_visualization_data()
    
    # Create figure
    fig = go.Figure()
    
    # Add nodes
    node_positions = np.array([node['position'] for node in viz_data['nodes']])
    node_coherence = np.array([node['coherence'] for node in viz_data['nodes']])
    node_types = np.array([node['is_dynamic'] for node in viz_data['nodes']])
    node_confidences = np.array([node['confidence'] for node in viz_data['nodes']])
    
    # Static nodes (original)
    static_mask = ~node_types
    if np.any(static_mask):
        fig.add_trace(go.Scatter3d(
            x=node_positions[static_mask, 0],
            y=node_positions[static_mask, 1],
            z=node_positions[static_mask, 2],
            mode='markers',
            marker=dict(
                size=12,
                color=node_coherence[static_mask],
                colorscale='Viridis',
                opacity=0.8,
                colorbar=dict(
                    title="Coherence"
                ),
                symbol='circle'
            ),
            name='Static Nodes',
            hovertemplate=(
                "Node ID: %{text}<br>" +
                "Position: (%{x:.3f}, %{y:.3f}, %{z:.3f})<br>" +
                "Coherence: %{marker.color:.3f}<br>" +
                "<extra></extra>"
            ),
            text=[viz_data['nodes'][i]['id'] for i in range(len(node_types)) if not node_types[i]]
        ))
    
    # Dynamic nodes (interpolated)
    dynamic_mask = node_types
    if np.any(dynamic_mask):
        fig.add_trace(go.Scatter3d(
            x=node_positions[dynamic_mask, 0],
            y=node_positions[dynamic_mask, 1],
            z=node_positions[dynamic_mask, 2],
            mode='markers',
            marker=dict(
                size=10,
                color=node_coherence[dynamic_mask],
                colorscale='Plasma',
                opacity=0.8,
                symbol='diamond',
                line=dict(
                    color='rgba(255, 255, 255, 0.5)',
                    width=1
                )
            ),
            name='Dynamic Nodes',
            hovertemplate=(
                "Node ID: %{text}<br>" +
                "Position: (%{x:.3f}, %{y:.3f}, %{z:.3f})<br>" +
                "Coherence: %{marker.color:.3f}<br>" +
                "Confidence: %{customdata:.3f}<br>" +
                "<extra></extra>"
            ),
            text=[viz_data['nodes'][i]['id'] for i in range(len(node_types)) if node_types[i]],
            customdata=node_confidences[dynamic_mask]
        ))
    
    # Add connections
    connections = viz_data['connections']
    if connections:
        for conn in connections:
            i, j = conn['source'], conn['target']
            fig.add_trace(go.Scatter3d(
                x=[node_positions[i, 0], node_positions[j, 0]],
                y=[node_positions[i, 1], node_positions[j, 1]],
                z=[node_positions[i, 2], node_positions[j, 2]],
                mode='lines',
                line=dict(
                    color='rgba(100, 100, 100, 0.5)',
                    width=2
                ),
                showlegend=False,
                hoverinfo='none'
            ))
    
    # Add interpolation points
    interp_points = viz_data['interpolation_points']
    if interp_points:
        interp_positions = np.array([p['position'] for p in interp_points])
        interp_confidences = np.array([p['confidence'] for p in interp_points])
        
        fig.add_trace(go.Scatter3d(
            x=interp_positions[:, 0],
            y=interp_positions[:, 1],
            z=interp_positions[:, 2],
            mode='markers',
            marker=dict(
                size=5,
                color=interp_confidences,
                colorscale='Cividis',
                opacity=0.6,
                symbol='circle',
                line=dict(
                    color='rgba(255, 255, 255, 0.3)',
                    width=1
                )
            ),
            name='Interpolation Points',
            hovertemplate=(
                "Interpolation Point<br>" +
                "Position: (%{x:.3f}, %{y:.3f}, %{z:.3f})<br>" +
                "Confidence: %{marker.color:.3f}<br>" +
                "<extra></extra>"
            )
        ))
    
    # Add gradient vectors (selectively for visual clarity)
    gradients = viz_data['gradients']
    if gradients:
        # Only show a subset of gradients for visual clarity
        max_gradients_to_show = 12
        if len(gradients) > max_gradients_to_show:
            # Select gradients with highest magnitude for display
            magnitudes = np.array([g['magnitude'] for g in gradients])
            indices = np.argsort(magnitudes)[-max_gradients_to_show:]
            gradients = [gradients[i] for i in indices]
        
        for grad in gradients:
            pos = grad['position']
            dir_vec = grad['direction']
            mag = grad['magnitude']
            
            # Scale vector length based on magnitude
            scale_factor = 0.15 * (1.0 + 5.0 * mag)
            end_pos = [
                pos[0] + scale_factor * dir_vec[0],
                pos[1] + scale_factor * dir_vec[1],
                pos[2] + scale_factor * dir_vec[2]
            ]
            
            # Add gradient vector
            fig.add_trace(go.Scatter3d(
                x=[pos[0], end_pos[0]],
                y=[pos[1], end_pos[1]],
                z=[pos[2], end_pos[2]],
                mode='lines',
                line=dict(
                    color='rgba(255, 165, 0, 0.7)',  # Orange
                    width=3
                ),
                name='Gradient' if grad == gradients[0] else None,
                showlegend=grad == gradients[0],
                hovertemplate=(
                    "Gradient Vector<br>" +
                    "Position: (%{x:.3f}, %{y:.3f}, %{z:.3f})<br>" +
                    "Magnitude: " + f"{mag:.3f}<br>" +
                    "<extra></extra>"
                )
            ))
    
    # Add convergence points
    conv_points = viz_data['convergence_points']
    if conv_points:
        conv_positions = np.array([p['position'] for p in conv_points])
        conv_strengths = np.array([p['strength'] for p in conv_points])
        
        fig.add_trace(go.Scatter3d(
            x=conv_positions[:, 0],
            y=conv_positions[:, 1],
            z=conv_positions[:, 2],
            mode='markers',
            marker=dict(
                size=10 + 20 * conv_strengths,  # Size based on strength
                color=conv_strengths,
                colorscale='Reds',
                opacity=0.8,
                symbol='circle-open',
                line=dict(
                    color='rgba(255, 0, 0, 0.8)',
                    width=2
                )
            ),
            name='Convergence Points',
            hovertemplate=(
                "Convergence Point<br>" +
                "Position: (%{x:.3f}, %{y:.3f}, %{z:.3f})<br>" +
                "Strength: %{marker.color:.3f}<br>" +
                "<extra></extra>"
            )
        ))
    
    # Add light traces between convergence points and nodes to show influence
    if conv_points and len(node_positions) > 0:
        for i, conv_point in enumerate(conv_points):
            # Only show for strong convergence points
            if conv_point['strength'] < 0.3:
                continue
                
            # Find nearest nodes
            conv_pos = np.array(conv_point['position'])
            distances = np.sqrt(np.sum((node_positions - conv_pos.reshape(1, 3))**2, axis=1))
            nearest_indices = np.argsort(distances)[:3]  # Connect to 3 nearest nodes
            
            for idx in nearest_indices:
                # Strength decreases with distance
                alpha = max(0.1, 0.7 * conv_point['strength'] * (1.0 - distances[idx] / distances.max()))
                
                fig.add_trace(go.Scatter3d(
                    x=[conv_pos[0], node_positions[idx, 0]],
                    y=[conv_pos[1], node_positions[idx, 1]],
                    z=[conv_pos[2], node_positions[idx, 2]],
                    mode='lines',
                    line=dict(
                        color=f'rgba(255, 200, 200, {alpha:.2f})',
                        width=1,
                        dash='dot'
                    ),
                    showlegend=False,
                    hoverinfo='none'
                ))
    
    # Update layout
    fig.update_layout(
        title=dict(
            text="State Space Monitoring with Chebyshev Interpolation",
            font=dict(size=20)
        ),
        scene=dict(
            xaxis=dict(showbackground=False, showticklabels=True, title="X"),
            yaxis=dict(showbackground=False, showticklabels=True, title="Y"),
            zaxis=dict(showbackground=False, showticklabels=True, title="Z"),
            aspectmode='cube',
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.5)
            ),
            annotations=[
                dict(
                    showarrow=False,
                    x=0.0,
                    y=0.0,
                    z=0.0,
                    text="Origin",
                    xanchor="left",
                    yanchor="bottom",
                    font=dict(
                        color="white",
                        size=10
                    )
                )
            ]
        ),
        template="plotly_dark",
        uirevision="true",  # Preserve camera position on updates
        margin=dict(l=0, r=0, t=30, b=0),
        legend=dict(
            x=0,
            y=1,
            bgcolor="rgba(0,0,0,0.5)"
        )
    )
    
    return fig

def update_system_metrics():
    """Update simulated system metrics"""
    if 'last_metrics_update' not in st.session_state:
        st.session_state.last_metrics_update = time.time()
        st.session_state.system_metrics = {
            'cpu': 0.0,
            'memory': 0.0,
            'coherence': 0.0,
            'stability': 0.0,
            'uniformity': 0.0,
            'connectivity': 0.0,
            'optimization': 0.0
        }
    
    # Only update every second to avoid unnecessary computation
    current_time = time.time()
    if current_time - st.session_state.last_metrics_update < 1.0:
        return st.session_state.system_metrics
    
    # Get actual CPU and memory usage
    cpu_percent = psutil.cpu_percent()
    memory_percent = psutil.virtual_memory().percent
    
    # Get coherence metrics from interpolator
    interpolator = get_interpolator()
    metrics = interpolator.get_state_space_metrics()
    
    # Update metrics - ensure all required keys are present
    st.session_state.system_metrics = {
        'cpu': cpu_percent,
        'memory': memory_percent,
        'coherence': metrics.get('coherence', 0.0) * 100,
        'stability': metrics.get('stability', 0.0) * 100,
        'uniformity': metrics.get('uniformity', 0.0) * 100,
        'connectivity': metrics.get('connectivity', 0.0) * 100,
        'optimization': metrics.get('interpolation_quality', 0.0) * 100
    }
    
    st.session_state.last_metrics_update = current_time
    return st.session_state.system_metrics

def create_control_panel():
    """Create interactive control panel for state space manipulation"""
    st.sidebar.markdown("## 🎮 Control Panel")
    
    # Get interpolator
    interpolator = get_interpolator()
    
    # Node management
    st.sidebar.markdown("### Node Management")
    
    # List of nodes
    node_list = list(interpolator.nodes.keys())
    selected_node = st.sidebar.selectbox(
        "Select Node",
        node_list,
        index=0 if node_list else None
    )
    
    # Node operations
    if selected_node:
        # Show node details
        node = interpolator.nodes[selected_node]
        st.sidebar.markdown(f"**Coherence:** {node['coherence']:.3f}")
        
        # Coherence correction
        if st.sidebar.button("Apply Coherence Correction"):
            success, improvement = interpolator.correct_coherence(selected_node)
            if success:
                st.sidebar.success(f"Coherence improved by {improvement:.3f}")
            else:
                st.sidebar.warning("Correction did not improve coherence")

    # Create new dynamic node
    st.sidebar.markdown("### Create Dynamic Node")
    
    # Position controls
    col1, col2, col3 = st.sidebar.columns(3)
    with col1:
        x_pos = st.number_input("X", min_value=-1.0, max_value=1.0, value=0.0, step=0.1)
    with col2:
        y_pos = st.number_input("Y", min_value=-1.0, max_value=1.0, value=0.0, step=0.1)
    with col3:
        z_pos = st.number_input("Z", min_value=-1.0, max_value=1.0, value=0.0, step=0.1)
    
    # Create button
    if st.sidebar.button("Create Dynamic Node"):
        position = np.array([x_pos, y_pos, z_pos])
        new_node_id = interpolator.create_dynamic_node(position)
        
        if new_node_id:
            st.sidebar.success(f"Created node {new_node_id}")
        else:
            st.sidebar.error("Could not create node - insufficient data for interpolation")
    
    # Find convergence points
    st.sidebar.markdown("### Convergence Analysis")
    if st.sidebar.button("Find Convergence Points"):
        convergence_points = interpolator.find_convergence_points()
        
        if convergence_points:
            st.sidebar.success(f"Found {len(convergence_points)} convergence points")
            # Show details for top points
            for i, (pos, strength) in enumerate(convergence_points[:3]):
                st.sidebar.markdown(f"**Point {i+1}** (strength: {strength:.3f})")
                st.sidebar.markdown(f"Position: ({pos[0]:.2f}, {pos[1]:.2f}, {pos[2]:.2f})")
        else:
            st.sidebar.info("No convergence points found")

    # Metrics overview
    st.sidebar.markdown("### System Metrics")
    metrics = update_system_metrics()
    st.sidebar.progress(metrics['coherence'] / 100)
    st.sidebar.caption(f"Coherence: {metrics['coherence']:.1f}%")
    st.sidebar.progress(metrics['stability'] / 100)
    st.sidebar.caption(f"Stability: {metrics['stability']:.1f}%")
    st.sidebar.progress(metrics['optimization'] / 100)
    st.sidebar.caption(f"Optimization: {metrics['optimization']:.1f}%")

def render_mathematical_principles():
    """Render mathematical principles behind the Chebyshev interpolation approach"""
    with st.expander("📐 Mathematical Principles", expanded=False):
        st.markdown("""
        ### Three-Point Chebyshev Interpolation in Hilbert Space
        
        Our approach uses Chebyshev polynomials for high-precision interpolation between quantum states. Chebyshev polynomials of the first kind are defined as:
        
        $$T_n(x) = \cos(n \cdot \arccos(x))$$
        
        These polynomials form an orthogonal basis with respect to the weight function $w(x) = 1/\sqrt{1-x^2}$ on the interval $[-1, 1]$, making them optimal for minimizing maximum interpolation error (the minimax property).
        
        For state space interpolation, we use a three-point approach to strike an optimal balance between accuracy and computational efficiency:
        
        $$\psi_{interp}(x) = \sum_{i=0}^{2} c_i \cdot T_i(x)$$
        
        where $T_i(x)$ are Chebyshev polynomials and $c_i$ are coefficients determined by:
        
        $$c_i = \frac{2}{n} \sum_{j=0}^{n-1} \psi(x_j) \cdot T_i(x_j) \cdot w_j$$
        
        with $w_j$ being the weights that account for node density. The Chebyshev nodes are optimally distributed to minimize interpolation error according to:
        
        $$x_j = \cos\left( \frac{(2j+1)\pi}{2n} \right), \quad j = 0, 1, ..., n-1$$
        
        ### Tensor State Interpolation
        
        For quantum state interpolation in tensor networks, we extend the Chebyshev polynomial approach to multi-dimensional Hilbert spaces:
        
        $$|\psi_{interp}(\boldsymbol{r})\rangle = \sum_{i,j,k} c_{ijk} \cdot T_i(x) \cdot T_j(y) \cdot T_k(z) \cdot |ijk\rangle$$
        
        This tensor-based interpolation allows us to smoothly transition between quantum states in the holographic environment while preserving their properties.
        
        ### Gradient Field Calculation and Optimal Path Finding
        
        The state space gradient is calculated as the direction of maximum coherence change:
        
        $$\nabla C(\boldsymbol{r}) = \left( \frac{\partial C}{\partial x}, \frac{\partial C}{\partial y}, \frac{\partial C}{\partial z} \right)$$
        
        Convergence points are locations where $\nabla C(\boldsymbol{r}) \approx \boldsymbol{0}$, indicating stability. These points are crucial for error correction as they represent natural stability attractors in the state space.
        
        The topological gradient field allows us to identify optimal paths between states using the path integral:
        
        $$S = \int_{\gamma} \nabla C(\boldsymbol{r}) \cdot d\boldsymbol{r}$$
        
        where $\gamma$ represents a path in state space. The minimal action principle states that optimal transitions follow paths that minimize this integral.
        
        ### Error Correction Through Non-Collapsing Interpolation
        
        Our error correction mechanism uses the calculated gradients and interpolated states:
        
        $$|\psi_{corrected}\rangle = (1-\alpha) \cdot |\psi_{original}\rangle + \alpha \cdot |\psi_{interpolated}\rangle$$
        
        where $\alpha$ is determined by the confidence level of the interpolation. This approach preserves quantum coherence because:
        
        1. It operates on the parameter space rather than performing projective measurements
        2. It maintains superposition through the linear combination of states
        3. It respects the Hilbert space structure and state normalization
        
        ### Tertiary Layer Integration with Tensor Networks
        
        The tertiary monitoring layer integrates with tensor networks through the mapping:
        
        $$T_{network} = \sum_{i,j} T_{ij} \otimes H_{ij} \otimes B_{ij}$$
        
        where:
        - $T_{ij}$ represents tensor connections
        - $H_{ij}$ is the cache tensor
        - $B_{ij}$ represents boundary conditions
        
        The Chebyshev interpolation system adds an additional monitoring tensor $M_{ijk}$ that tracks state space coherence without disturbing the primary computation.
        """)

def render_state_space_monitor():
    """Main function to render the state space monitor component"""
    st.title("🌌 State Space Monitor with Chebyshev Interpolation")
    
    # Description
    st.markdown("""
    This component implements state space monitoring in our holographic environment using
    Chebyshev interpolation techniques. It provides real-time tracking of coherence and
    enables dynamic adjustment through a three-point interpolation method that preserves
    quantum states without causing collapse.
    """)
    
    # Create control panel
    create_control_panel()
    
    # Get interpolator
    interpolator = get_interpolator()
    
    # Create visualization
    fig = create_state_space_visualization(interpolator)
    st.plotly_chart(fig, use_container_width=True)
    
    # Display mathematical principles
    render_mathematical_principles()
    
    # System overview
    st.subheader("System Performance Impact")
    
    metrics = update_system_metrics()
    cols = st.columns(4)
    
    with cols[0]:
        st.metric(
            "CPU Usage",
            f"{metrics['cpu']:.1f}%", 
            delta=None,
            help="Current CPU usage"
        )
        
    with cols[1]:
        st.metric(
            "Memory",
            f"{metrics['memory']:.1f}%",
            delta=None,
            help="Current memory usage"
        )
        
    with cols[2]:
        st.metric(
            "Coherence",
            f"{metrics['coherence']:.1f}%",
            delta=f"+{(metrics['coherence'] - 95):.1f}%" if metrics['coherence'] > 95 else None,
            help="System quantum coherence"
        )
        
    with cols[3]:
        st.metric(
            "Optimization",
            f"{metrics['optimization']:.1f}%",
            delta=None,
            help="Interpolation quality"
        )
    
    # Benefits section
    st.markdown("""
    ### Key Benefits of Chebyshev Interpolation for State Space Monitoring

    1. **Holographic Coherence Preservation**
       - Maintains tensor environment coherence without measurement-induced collapse
       - Enables continual monitoring of quantum states through non-invasive interpolation
       
    2. **Dynamic Node Creation**
       - Creates access points anywhere in the state space through high-precision interpolation
       - Allows for on-demand sampling of quantum/tensor states without disturbing the system
       
    3. **Gradient-Based Error Correction**
       - Identifies and corrects decoherence using gradient field analysis
       - Applies targeted corrections at optimal intervention points
       
    4. **Topological Mapping**
       - Maps the complete gradient field for comprehensive state space understanding
       - Identifies convergence points for stable quantum operations
       
    5. **Tertiary Layer Integration**
       - Adds a tertiary monitoring layer to the tensor network
       - Enables error correction in all dimensions simultaneously
    """)
    
    # Technical implementation notes
    with st.expander("📝 Technical Implementation Notes", expanded=False):
        st.markdown("""
        **Implementation Details:**
        
        1. The system creates a Chebyshev polynomial basis for interpolating between quantum states
        2. Dynamic nodes are created through three-point interpolation for any point in state space
        3. Gradient fields are calculated to identify optimal correction points and stability regions
        4. Convergence analysis identifies stable attractors in the tensor environment
        5. The tertiary monitoring layer operates in parallel with primary computation
        
        **Performance Considerations:**
        
        - The Chebyshev interpolation algorithm scales efficiently with O(n log n) complexity
        - Memory overhead is minimal as interpolation points are calculated on-demand
        - The tertiary layer runs asynchronously without interfering with primary computation
        - Error correction is applied selectively based on coherence impact analysis
        """)

if __name__ == "__main__":
    render_state_space_monitor()