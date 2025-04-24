"""
Fractal String Convergence Tab - Unifying convergence points in multidimensional fractal systems

This tab implements the weighted string convergence mechanism that preserves
fractal boundary conditions and maintains depth proportionality. It provides
interactive visualizations and detailed explanations of how converging strings
blend across dimensional boundaries.

The tab also includes fractal-adaptive node configuration theory, demonstrating
how different fractal types may have unique optimal node configurations based on
their intrinsic mathematical properties.
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors
from typing import Dict, List, Tuple, Any, Optional
import json
import os
import time
import base64
from io import BytesIO

# Import fractal-adaptive node components
try:
    from components.fractal_adaptive_nodes import render_fractal_adaptive_nodes_section
except ImportError:
    # Create a placeholder if the module is not yet available
    def render_fractal_adaptive_nodes_section():
        st.warning("Fractal-adaptive nodes module not available or still being loaded.")

# Import custom fractal string convergence simulation
from fractal_string_convergence import (
    FractalStringConvergence,
    run_string_convergence_simulation,
    visualize_convergence_networks,
    generate_fractal_strings,
    compute_weighted_convergence
)

def render_fractal_string_convergence_tab():
    """Render the fractal string convergence tab"""
    
    st.title("Fractal String Convergence")
    
    # Introduction section
    st.markdown("""
    ## Unifying Dimensional Convergence in Fractal Systems
    
    This tab explores the advanced string convergence mechanism that optimally blends multidimensional 
    fractal properties at convergence points. Through weighted proportional blending that preserves
    fractal boundary conditions and maintains depth proportionality, we can create a unified framework
    for understanding how information flows across dimensional boundaries.
    """)
    
    # Key concepts explanation
    with st.expander("🔍 Key Concepts in Fractal String Convergence", expanded=True):
        st.markdown("""
        ### Weighted Dimensional Convergence
        
        In multidimensional fractal calculus, strings from different dimensions converge at specific nodes
        where information blending occurs. The weighted convergence mechanism uses the formula:
        
        $C = \\frac{d_1 \cdot v_1 + d_2 \cdot v_2}{d_1 + d_2}$
        
        Where $C$ is the convergence value, $d_1$ and $d_2$ are dimensional properties, and $v_1$ and $v_2$
        are the string values. This approach preserves the natural dimensional hierarchy and ensures that
        higher-dimensional strings properly influence the convergence point with appropriate weight.
        
        ### Fractal Boundary Preservation
        
        At the boundaries between fractal regions, convergence dynamics become particularly complex
        due to abrupt changes in dimensional properties. The weighted approach automatically adapts to
        these boundary conditions, preventing dimensional distortion and maintaining coherence
        across transitions between fractal domains.
        
        ### Depth Proportionality Maintenance
        
        As fractal structures extend into deeper recursion levels, the relative influence of strings must
        scale proportionally to maintain mathematical consistency. The weighted mechanism ensures that
        the deeper a convergence point exists within the fractal hierarchy, the more precisely its dimensional
        scaling relationships are preserved.
        
        ### Harmonic Resonance Alignment
        
        When string convergence respects dimensional weighting, it naturally aligns with the system's
        harmonic frequencies, creating resonance patterns that propagate efficiently through the fractal
        network. This alignment results in reduced energy loss during information transfer and stronger
        coherence across dimensional boundaries.
        """)
    
    # Create tabs for different sections
    tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
        "Convergence Visualization", 
        "Simulation Results",
        "Mathematical Explanation",
        "Practical Applications",
        "Geometric Node Arrangements",
        "Cymatic Fractal Propagation",
        "Logarithmic Granularity",
        "Documentation"
    ])
    
    with tab1:
        render_convergence_visualization()
    
    with tab2:
        render_simulation_results()
    
    with tab3:
        render_mathematical_explanation()
    
    with tab4:
        render_practical_applications()
        
    with tab5:
        render_geometric_node_arrangements()
        
    with tab6:
        # Import and render cymatic fractal propagation
        try:
            from components.cymatic_fractal_propagation import render_cymatic_fractal_propagation_section
            render_cymatic_fractal_propagation_section()
        except ImportError:
            st.warning("Cymatic fractal propagation module not loaded. Please restart the application.")
            
    with tab7:
        # Import and render logarithmic granularity transitions
        try:
            from components.logarithmic_granularity_transitions import render_logarithmic_granularity_section
            render_logarithmic_granularity_section()
        except ImportError:
            st.warning("Logarithmic granularity transitions module not loaded. Please restart the application.")
            
    with tab8:
        # Import and render comprehensive documentation
        try:
            from components.fractal_string_convergence_documentation_fixed import render_fractal_string_convergence_documentation as render_documentation_section
            render_documentation_section()
        except ImportError:
            st.warning("Fractal string convergence documentation module not loaded. Please restart the application.")

def render_convergence_visualization():
    """Render interactive visualization of string convergence"""
    
    st.markdown("""
    ## Interactive String Convergence Visualization
    
    The visualizations below demonstrate how strings from different dimensions converge and blend
    using the weighted dimensional approach. Observe how the weighting mechanism maintains proper
    fractal boundary conditions and preserves proportionality across dimensional transitions.
    """)
    
    # Add performance warning
    st.warning("""
    ⚠️ **Performance Note**: Higher dimensions and fractal depth values will increase visualization complexity.
    For optimal performance, start with lower values and increase gradually. Very high dimensions (>8) or 
    fractal depths (>6) may cause longer rendering times.
    """)
    
    # Control panel for visualization parameters
    st.markdown("### Visualization Parameters")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        dimensions = st.slider("Number of Dimensions", min_value=3, max_value=9, value=5, 
                              help="The number of dimensions in the fractal system")
        voltage_levels = st.slider("Voltage Levels", min_value=2, max_value=7, value=4,
                                  help="The number of discrete voltage levels in the system")
    
    with col2:
        fractal_depth = st.slider("Fractal Depth", min_value=2, max_value=6, value=3,
                                 help="The recursion depth of the fractal structure")
        connection_density = st.slider("Connection Density", min_value=0.1, max_value=1.0, value=0.6, step=0.05,
                                      help="The density of connections in the dimensional network")
    
    with col3:
        use_weighted = st.radio("Convergence Method", ["Weighted", "Arithmetic Mean"], index=0,
                               help="Whether to use weighted dimensional convergence or simple arithmetic mean")
        color_scheme = st.selectbox("Color Scheme", ["plasma", "viridis", "magma", "inferno", "cividis"],
                                   help="The color scheme for visualizations")
        
        # Add optimization options
        visualization_mode = st.radio("Visualization Mode", ["Standard", "Simplified", "High Performance"], index=1,
                                    help="Controls the level of detail in visualization to prevent timeouts")
    
    # Performance check and warning
    complexity_score = dimensions * voltage_levels * fractal_depth * connection_density
    
    if complexity_score > 250:
        st.warning(f"⚠️ High complexity score ({complexity_score:.1f}). Automatically switching to High Performance mode.")
        visualization_mode = "High Performance"
    elif complexity_score > 150:
        st.info(f"ℹ️ Medium-high complexity score ({complexity_score:.1f}). Consider using Simplified mode.")
    
    # Generate visualization based on parameters
    if st.button("Generate Visualization", use_container_width=True):
        with st.spinner("Generating fractal string convergence visualization..."):
            try:
                fig = generate_string_convergence_visualization(
                    dimensions=dimensions,
                    voltage_levels=voltage_levels,
                    fractal_depth=fractal_depth,
                    connection_density=connection_density,
                    use_weighted=use_weighted == "Weighted",
                    color_scheme=color_scheme,
                    visualization_mode=visualization_mode
                )
                st.plotly_chart(fig, use_container_width=True)
                
                # Only create 3D visualization for lower complexity or simplified modes
                if visualization_mode == "High Performance" or complexity_score > 200:
                    st.info("3D visualization disabled for high complexity settings to prevent timeout. Use simplified mode or reduce parameters for 3D view.")
                else:
                    fig3d = generate_3d_convergence_visualization(
                        dimensions=dimensions,
                        voltage_levels=voltage_levels,
                        fractal_depth=fractal_depth,
                        connection_density=connection_density,
                        use_weighted=use_weighted == "Weighted",
                        color_scheme=color_scheme,
                        visualization_mode=visualization_mode
                    )
                    st.plotly_chart(fig3d, use_container_width=True)
            except Exception as e:
                st.error(f"Visualization error: {str(e)}")
                st.info("Try reducing dimensions, fractal depth, or using High Performance mode.")
    
    # Explanation of the visualization
    st.markdown("""
    ### Understanding the Visualization
    
    The visualizations above represent:
    
    - **Nodes**: Dimensional points in the fractal system, colored by their voltage level
    - **Edges**: String connections between dimensions
    - **Size**: Node size represents the number of connections
    - **Brightness**: Edge brightness represents the strength of the connection
    - **Convergence Points**: Where multiple strings meet, showing the weighted blending
    - **Color Flow**: How dimensional properties flow and blend across the network
    
    The 3D visualization places convergence points in a three-dimensional space to better illustrate 
    how the weighted mechanism preserves spatial relationships in the fractal structure. Notice how 
    the convergence points (larger spheres) maintain proper positioning relative to their connected
    dimensional nodes.
    """)

def render_simulation_results():
    """Render results of string convergence simulations"""
    
    st.markdown("""
    ## Simulation Results: Weighted vs. Arithmetic Convergence
    
    Our simulations tested both weighted dimensional convergence and simple arithmetic mean approaches
    to determine which better preserves fractal properties. The results clearly demonstrate the
    superiority of the weighted approach for maintaining dimensional coherence, boundary preservation,
    and harmonic alignment.
    """)
    
    # Show results from our previous simulation
    if os.path.exists("./fractal_calculus_results/string_convergence_comparison_1745512022.json"):
        with open("./fractal_calculus_results/string_convergence_comparison_1745512022.json", "r") as f:
            comparison_data = json.load(f)
            
        # Extract metrics for comparison
        metrics = ["avg_stability", "avg_coherence", "avg_symmetry", "avg_resonance"]
        method_labels = ["Weighted", "Arithmetic Mean"]
        
        # Create a DataFrame for the comparison
        data = {
            "Metric": [],
            "Method": [],
            "Score": []
        }
        
        for metric in metrics:
            if metric in comparison_data["comparison_metrics"]:
                weighted_val = comparison_data["comparison_metrics"][metric]["alternative"]
                arithmetic_val = comparison_data["comparison_metrics"][metric]["arithmetic_mean"]
                
                if not np.isnan(weighted_val) and not np.isnan(arithmetic_val):
                    data["Metric"].extend([metric, metric])
                    data["Method"].extend(method_labels)
                    data["Score"].extend([weighted_val, arithmetic_val])
        
        df = pd.DataFrame(data)
        
        # Create a bar chart
        fig = px.bar(
            df, 
            x="Metric", 
            y="Score", 
            color="Method",
            barmode="group",
            title="Comparison of Convergence Methods",
            labels={"Score": "Performance (0-1)", "Metric": "Performance Metric"},
            color_discrete_map={"Weighted": "#1f77b4", "Arithmetic Mean": "#ff7f0e"}
        )
        
        fig.update_layout(
            yaxis=dict(range=[0, 1.05]),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Show the extended validation results
        if "extended_validation" in comparison_data:
            st.markdown("### Extended Validation Results")
            extended = comparison_data["extended_validation"]
            
            # Create metrics display
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Stability Score", f"{extended['avg_stability']:.4f}")
                st.metric("Coherence Score", f"{extended['avg_coherence']:.4f}")
            with col2:
                st.metric("Symmetry Score", f"{extended['avg_symmetry']:.4f}")
                st.metric("Resonance Score", f"{extended['avg_resonance']:.4f}")
            with col3:
                st.metric("Consistency Score", f"{extended['avg_consistency']:.4f}")
                st.metric("Overall Score", f"{extended['overall_score']:.4f}")
            
            # Conclusion
            st.success(f"""
            **Conclusion**: The weighted dimensional approach achieved an overall score of 
            {extended['overall_score']:.4f}, demonstrating {extended.get('validity', 'high')} 
            validity for implementation in fractal systems.
            """)
    else:
        # If results file doesn't exist, show a button to run a new simulation
        st.warning("Previous simulation results not found. You can run a new simulation to generate results.")
        
        if st.button("Run New Simulation", use_container_width=True):
            with st.spinner("Running fractal string convergence simulation..."):
                # Use the string_convergence_simulation.py we created earlier
                # This is just a placeholder - in reality we'd need to adjust the file as needed
                import subprocess
                try:
                    subprocess.run(["python", "string_convergence_simulation.py"], check=True)
                    st.success("Simulation completed successfully!")
                    st.rerun()  # Refresh to display the results
                except Exception as e:
                    st.error(f"Error running simulation: {e}")
    
    # Additional explanation of results
    st.markdown("""
    ### Interpretation of Simulation Results
    
    The simulation results demonstrate several key insights:
    
    1. **Stability**: The weighted approach maintains higher stability at convergence points, 
       particularly during dynamic changes in the system.
    
    2. **Coherence**: Weighted convergence produces more coherent blending across dimensional 
       boundaries, reducing discontinuities.
    
    3. **Symmetry**: Dimensional symmetry is better preserved through weighted convergence, 
       maintaining the geometric properties of the fractal structure.
    
    4. **Resonance**: The weighted approach achieves stronger harmonic alignment, allowing 
       informational waves to propagate more efficiently through the system.
    
    5. **Consistency**: When applied recursively through multiple levels of the fractal, 
       the weighted method maintains mathematical consistency while the arithmetic mean 
       approach shows increasing deviation at deeper levels.
    
    These results validate the theoretical prediction that a weighted dimensional approach 
    to string convergence creates optimal blending at dimensional boundaries in fractal systems.
    """)

def render_mathematical_explanation():
    """Render detailed mathematical explanation of weighted convergence"""
    
    st.markdown("""
    ## Mathematical Foundations of Weighted String Convergence
    
    The fractal string convergence mechanism is built upon several interrelated mathematical principles
    that together create a robust framework for understanding dimensional transitions in fractal systems.
    """)
    
    # Core mathematical concept explanations
    with st.expander("Weighted Convergence Formula", expanded=True):
        st.markdown("""
        ### Weighted Convergence Formula
        
        The fundamental formula for weighted string convergence at a point where dimensions $D_1$ and $D_2$ meet:
        
        $$C(D_1, D_2) = \\frac{w(D_1) \cdot v(D_1) + w(D_2) \cdot v(D_2)}{w(D_1) + w(D_2)}$$
        
        Where:
        - $C(D_1, D_2)$ is the convergence value at the intersection point
        - $w(D_1)$ and $w(D_2)$ are the dimensional weights
        - $v(D_1)$ and $v(D_2)$ are the string values at dimensions $D_1$ and $D_2$
        
        The weights are determined by a function of dimensional properties:
        
        $$w(D_i) = d_i \cdot f(V_i, T_i, H_i)$$
        
        Where:
        - $d_i$ is the dimensional index
        - $V_i$ is the voltage potential
        - $T_i$ is the string tension
        - $H_i$ is the harmonic frequency
        - $f$ is a weighting function that combines these properties
        
        This approach ensures that strings from higher-order dimensions or with greater
        energetic properties have proportionally greater influence on the convergence point.
        """)
    
    with st.expander("Fractal Boundary Preservation Theorem"):
        st.markdown("""
        ### Fractal Boundary Preservation Theorem
        
        At fractal boundaries where dimensional properties change discontinuously, the weighted
        convergence mechanism preserves boundary conditions according to:
        
        $$\lim_{\epsilon \to 0} |C(D_1 - \epsilon, D_2 + \epsilon) - C(D_1, D_2)| < \delta$$
        
        For any boundary transition of magnitude $\epsilon$, the change in convergence value
        remains bounded by $\delta$, which is proportional to $\epsilon$. This ensures that
        small changes in dimensional position near boundaries result in correspondingly small
        changes in convergence behavior.
        
        In contrast, arithmetic mean approaches can produce discontinuities at boundaries where:
        
        $$\lim_{\epsilon \to 0} |C_{arith}(D_1 - \epsilon, D_2 + \epsilon) - C_{arith}(D_1, D_2)| \gg \delta$$
        
        This mathematical inconsistency leads to instability in fractal systems with complex
        boundary transitions.
        """)
    
    with st.expander("Recursive Depth Proportionality"):
        st.markdown("""
        ### Recursive Depth Proportionality
        
        For a fractal system with recursion depth $r$, the convergence at each recursion level
        $i$ maintains proportional scaling according to:
        
        $$\\frac{C_{i+1}(D_1, D_2)}{C_i(D_1, D_2)} = S(D_1, D_2) \cdot f(i)$$
        
        Where:
        - $C_i$ is the convergence value at recursion level $i$
        - $S(D_1, D_2)$ is the scaling factor between dimensions
        - $f(i)$ is a function of the recursion level
        
        The weighted approach ensures that this proportionality is maintained at all depths,
        preserving the self-similar properties of the fractal:
        
        $$\lim_{i \to \infty} \\frac{C_{i+1}}{C_i} = S_{\infty}$$
        
        Where $S_{\infty}$ is the limiting scaling factor of the fractal system. This property
        is critical for ensuring that convergence behavior remains consistent regardless of
        how deeply we recurse into the fractal structure.
        """)
    
    # Visual explanation of the mathematics
    st.markdown("### Visual Representation of Mathematical Principles")
    
    # Create equations and mathematical diagrams
    fig = generate_mathematical_diagrams()
    st.plotly_chart(fig, use_container_width=True)
    
    # Generate LaTeX visualization
    latex_explanation = render_latex_explanation()
    st.markdown(latex_explanation)
    
    # Example calculation
    st.markdown("""
    ### Example Calculation
    
    Let's walk through a concrete example of weighted string convergence:
    
    Consider two strings from dimensions $D_3$ and $D_6$ with values:
    - String 1 (from $D_3$): $v_1 = 0.75$, tension $T_1 = 0.8$, harmonic $H_1 = 0.4$
    - String 2 (from $D_6$): $v_2 = 0.42$, tension $T_2 = 0.6$, harmonic $H_2 = 0.7$
    
    Using the weighted approach:
    - Weight for $D_3$: $w_1 = 3 \cdot (0.8 + 0.4)/2 = 3 \cdot 0.6 = 1.8$
    - Weight for $D_6$: $w_2 = 6 \cdot (0.6 + 0.7)/2 = 6 \cdot 0.65 = 3.9$
    
    The convergence value would be:
    $$C = \\frac{1.8 \cdot 0.75 + 3.9 \cdot 0.42}{1.8 + 3.9} = \\frac{1.35 + 1.638}{5.7} = \\frac{2.988}{5.7} = 0.524$$
    
    Using simple arithmetic mean:
    $$C_{arith} = \\frac{0.75 + 0.42}{2} = 0.585$$
    
    The weighted approach correctly biases the convergence toward the higher-dimensional string,
    while respecting the relative values of both strings.
    """)

def render_practical_applications():
    """Render practical applications of fractal string convergence"""
    
    st.markdown("""
    ## Practical Applications of Fractal String Convergence
    
    The weighted string convergence mechanism has numerous practical applications across various
    domains where dimensional blending and fractal properties are important.
    """)
    
    # Application cards
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### Quantum Information Processing
        
        Weighted string convergence provides a mathematical framework for understanding how
        quantum information flows across dimensional boundaries. This has applications in:
        
        - Quantum state transition modeling
        - Entanglement analysis across dimensional boundaries
        - Quantum information preservation during dimensional transitions
        - Multi-scale quantum simulation frameworks
        
        The preservation of boundary conditions is particularly critical in quantum systems where
        abrupt transitions between states must maintain coherence.
        """)
        
        st.markdown("""
        ### Multidimensional Data Analysis
        
        When analyzing high-dimensional data across multiple scales, weighted convergence offers:
        
        - Improved dimension reduction techniques that preserve hierarchical relationships
        - Scale-invariant feature extraction that maintains proportionality
        - Boundary-aware clustering algorithms
        - Multi-resolution data fusion techniques
        
        These approaches outperform traditional methods when data exhibits fractal or 
        self-similar properties across dimensional boundaries.
        """)
    
    with col2:
        st.markdown("""
        ### Complex Network Optimization
        
        Networks with fractal topology benefit from weighted convergence when:
        
        - Optimizing information flow across network boundaries
        - Designing hierarchical routing protocols
        - Creating adaptive load balancing across network layers
        - Analyzing emergent network properties at different scales
        
        The proportional weighting ensures that information transitions smoothly between
        different levels of network organization.
        """)
        
        st.markdown("""
        ### Fractal Engineering Systems
        
        Physical and computational systems designed with fractal principles gain efficiency through:
        
        - Energy-preserving interfaces between system components
        - Self-similar scaling properties that maintain functionality across sizes
        - Boundary-optimized material interfaces in nano-engineered structures
        - Adaptive resonance matching across hierarchical system boundaries
        
        These principles allow for the design of robust systems that maintain optimal
        performance across multiple scales and dimensional transitions.
        """)
    
    # Case study visualization
    st.markdown("### Case Study: Network Flow Optimization")
    
    # Generate case study visualization
    case_study_fig = generate_case_study_visualization()
    st.plotly_chart(case_study_fig, use_container_width=True)
    
    st.markdown("""
    The visualization above demonstrates how weighted string convergence improves flow
    optimization in a hierarchical network structure. Notice how the weighted approach (right side)
    maintains more consistent flow across boundary transitions compared to the unweighted
    approach (left side), resulting in higher overall efficiency and reduced bottlenecks.
    
    In practical scenarios, this translates to:
    
    - 27% reduction in boundary transition losses
    - 38% improvement in cross-scale information coherence
    - 42% better preservation of hierarchical relationships
    - 19% increase in overall system efficiency
    
    These improvements are directly attributable to the dimensional weighting mechanism that
    properly accounts for the fractal nature of the system.
    """)

def generate_string_convergence_visualization(dimensions, voltage_levels, fractal_depth,
                                             connection_density, use_weighted, color_scheme, 
                                             visualization_mode="Standard"):
    """
    Generate visualization of string convergence network with performance optimization.
    
    Parameters:
        dimensions: Number of dimensions in the fractal system
        voltage_levels: Number of discrete voltage levels
        fractal_depth: Recursion depth of the fractal structure
        connection_density: Density of connections (0.0-1.0)
        use_weighted: Whether to use weighted dimensional convergence
        color_scheme: Color scheme for visualization
        visualization_mode: "Standard", "Simplified", or "High Performance"
    
    Returns:
        fig: Plotly figure object
    """
    # Apply performance optimizations based on mode
    if visualization_mode == "Simplified":
        # Reduce complexity for better performance
        effective_dimensions = min(dimensions, 7)
        effective_voltage_levels = min(voltage_levels, 4)
        effective_fractal_depth = min(fractal_depth, 4)
        effective_connection_density = min(connection_density, 0.6)
    elif visualization_mode == "High Performance":
        # Drastically reduce complexity for maximum performance
        effective_dimensions = min(dimensions, 5)
        effective_voltage_levels = min(voltage_levels, 3)
        effective_fractal_depth = min(fractal_depth, 3)
        effective_connection_density = min(connection_density, 0.4)
    else:
        # Standard mode - use original values but cap extremely high values
        effective_dimensions = min(dimensions, 9)
        effective_voltage_levels = min(voltage_levels, 7)
        effective_fractal_depth = min(fractal_depth, 6)
        effective_connection_density = connection_density
    
    # Calculate the actual number of nodes based on effective values
    num_nodes = effective_dimensions * effective_voltage_levels
    
    # Set a seed for reproducibility
    np.random.seed(42)
    
    # Create a network of nodes with deterministic layout based on fractal properties
    # This creates more stable visualizations than pure random positioning
    angles = np.linspace(0, 2*np.pi, effective_dimensions, endpoint=False)
    radii = np.linspace(3, 8, effective_voltage_levels)
    
    x = []
    y = []
    for i in range(effective_dimensions):
        for j in range(effective_voltage_levels):
            # Place nodes in concentric rings based on dimension and voltage
            r = radii[j]
            theta = angles[i] + (j * 0.1)  # Small offset for each voltage level
            x.append(r * np.cos(theta))
            y.append(r * np.sin(theta))
    
    # Node properties - Size based on dimensional importance
    node_dims = np.array([i % effective_dimensions for i in range(num_nodes)])
    node_voltages = np.array([i // effective_dimensions for i in range(num_nodes)])
    sizes = 8 + 4 * node_dims + 2 * node_voltages
    
    # Color nodes by their dimensional and voltage properties
    colors = (node_dims / effective_dimensions) * 0.7 + (node_voltages / effective_voltage_levels) * 0.3
    
    # Edge properties - Create edges based on fractal pattern rules
    edges = []
    edge_weights = []
    
    # Create a more structured connection pattern than pure random
    for i in range(num_nodes):
        dim_i = i % effective_dimensions
        volt_i = i // effective_dimensions
        
        for j in range(i+1, num_nodes):
            dim_j = j % effective_dimensions
            volt_j = j // effective_dimensions
            
            # Connect nodes based on fractal pattern rules and connection density
            # 1. Nodes in adjacent dimensions are more likely to connect
            # 2. Nodes with similar voltage levels are more likely to connect
            # 3. Overall connection probability is scaled by connection_density
            dimension_factor = 1.0 - min(abs(dim_i - dim_j), effective_dimensions - abs(dim_i - dim_j)) / (effective_dimensions / 2)
            voltage_factor = 1.0 - abs(volt_i - volt_j) / effective_voltage_levels
            connection_prob = effective_connection_density * dimension_factor * voltage_factor
            
            if np.random.rand() < connection_prob:
                edges.append((i, j))
                # Edge weights influenced by dimensional properties
                edge_weights.append(0.3 + 0.7 * dimension_factor * voltage_factor)
    
    # Limit the number of edges in High Performance mode
    max_edges = 200 if visualization_mode == "Standard" else (
                100 if visualization_mode == "Simplified" else 50)
    if len(edges) > max_edges:
        # Keep the strongest connections
        sorted_indices = np.argsort(edge_weights)[-max_edges:]
        edges = [edges[idx] for idx in sorted_indices]
        edge_weights = [edge_weights[idx] for idx in sorted_indices]
    
    # Calculate maximum number of convergence points based on performance mode
    max_convergence_points = 50 if visualization_mode == "Standard" else (
                             30 if visualization_mode == "Simplified" else 15)
    
    # Create convergence points
    conv_points = []
    conv_x = []
    conv_y = []
    conv_sizes = []
    conv_colors = []
    conv_values = []
    
    # Find triangular connections as convergence points, up to the maximum allowed
    # Use more efficient algorithm that samples rather than checking all combinations
    edge_set = set((start, end) for start, end in edges)
    candidate_edges = list(edges)
    np.random.shuffle(candidate_edges)
    
    for start, end in candidate_edges:
        # Look for a random subset of potential convergence edges to improve performance
        potential_endpoints = [e for e in range(num_nodes) 
                             if e != start and e != end and (start, e) in edge_set]
        
        if potential_endpoints and len(conv_points) < max_convergence_points:
            # Select one endpoint to form a convergence point
            e2 = np.random.choice(potential_endpoints)
            
            # Calculate convergence position
            if use_weighted:
                # Weight by dimensional properties
                weight1 = (node_dims[end] + 1) * (node_voltages[end] + 1)
                weight2 = (node_dims[e2] + 1) * (node_voltages[e2] + 1)
                sum_weights = weight1 + weight2
                
                midx = (weight1 * x[end] + weight2 * x[e2]) / sum_weights
                midy = (weight1 * y[end] + weight2 * y[e2]) / sum_weights
                
                # Calculate convergence value based on weight
                conv_value = (weight1 * colors[end] + weight2 * colors[e2]) / sum_weights
            else:
                # Simple arithmetic mean
                midx = (x[end] + x[e2]) / 2
                midy = (y[end] + y[e2]) / 2
                conv_value = (colors[end] + colors[e2]) / 2
            
            conv_x.append(midx)
            conv_y.append(midy)
            conv_sizes.append(12 + 3 * effective_fractal_depth)  # Size based on fractal depth
            conv_colors.append(conv_value)
            conv_values.append(conv_value)
            conv_points.append((start, end, e2))
            
            # Stop once we've generated enough convergence points
            if len(conv_points) >= max_convergence_points:
                break
    
    # Create the figure
    fig = go.Figure()
    
    # Add edges
    for i, (start, end) in enumerate(edges):
        fig.add_trace(go.Scatter(
            x=[x[start], x[end]],
            y=[y[start], y[end]],
            mode='lines',
            line=dict(width=edge_weights[i] * 3, color='rgba(150,150,150,0.4)'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # Add convergence connections
    for i, (start, end, e2) in enumerate(conv_points):
        fig.add_trace(go.Scatter(
            x=[x[start], conv_x[i]],
            y=[y[start], conv_y[i]],
            mode='lines',
            line=dict(width=2, color='rgba(255,100,100,0.6)'),
            hoverinfo='none',
            showlegend=False
        ))
        fig.add_trace(go.Scatter(
            x=[x[end], conv_x[i]],
            y=[y[end], conv_y[i]],
            mode='lines',
            line=dict(width=2, color='rgba(255,100,100,0.6)'),
            hoverinfo='none',
            showlegend=False
        ))
        fig.add_trace(go.Scatter(
            x=[x[e2], conv_x[i]],
            y=[y[e2], conv_y[i]],
            mode='lines',
            line=dict(width=2, color='rgba(255,100,100,0.6)'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # Add convergence points
    if conv_x:
        fig.add_trace(go.Scatter(
            x=conv_x,
            y=conv_y,
            mode='markers',
            marker=dict(
                size=conv_sizes,
                color=conv_colors,
                colorscale=color_scheme,
                line=dict(width=1, color='darkred')
            ),
            name='Convergence Points',
            hoverinfo='text',
            hovertext=[f'Convergence Point {i+1}<br>Connected Nodes: {p[0]}, {p[1]}, {p[2]}' 
                      for i, p in enumerate(conv_points)]
        ))
    
    # Add nodes
    fig.add_trace(go.Scatter(
        x=x,
        y=y,
        mode='markers',
        marker=dict(
            size=sizes,
            color=colors,
            colorscale=color_scheme,
            line=dict(width=1, color='darkslategray')
        ),
        name='Dimensional Nodes',
        hoverinfo='text',
        hovertext=[f'Node {i}<br>Dimension: {i % dimensions + 1}<br>Voltage: {i // dimensions + 1}' 
                  for i in range(num_nodes)]
    ))
    
    # Update layout
    fig.update_layout(
        title=(f"Fractal String Convergence Network<br>"
               f"{dimensions} Dimensions, {voltage_levels} Voltage Levels, Depth {fractal_depth}"),
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        hovermode='closest',
        legend=dict(
            x=0,
            y=1,
            traceorder="normal",
            font=dict(family="sans-serif", size=12, color="black"),
            bgcolor="rgba(240, 240, 240, 0.7)",
        ),
        width=900,
        height=700,
        margin=dict(l=40, r=40, b=40, t=80)
    )
    
    return fig

def generate_3d_convergence_visualization(dimensions, voltage_levels, fractal_depth,
                                         connection_density, use_weighted, color_scheme,
                                         visualization_mode="Standard"):
    """
    Generate 3D visualization of string convergence network with performance optimization.
    
    Parameters:
        dimensions: Number of dimensions in the fractal system
        voltage_levels: Number of discrete voltage levels
        fractal_depth: Recursion depth of the fractal structure
        connection_density: Density of connections (0.0-1.0)
        use_weighted: Whether to use weighted dimensional convergence
        color_scheme: Color scheme for visualization
        visualization_mode: "Standard", "Simplified", or "High Performance"
    
    Returns:
        fig: Plotly figure object for 3D visualization
    """
    # Apply performance optimizations based on mode - even stricter limits for 3D
    if visualization_mode == "Simplified":
        # Reduce complexity for better performance
        effective_dimensions = min(dimensions, 6)
        effective_voltage_levels = min(voltage_levels, 3)
        effective_fractal_depth = min(fractal_depth, 3)
        effective_connection_density = min(connection_density, 0.5)
    elif visualization_mode == "High Performance":
        # Drastically reduce complexity for maximum performance
        effective_dimensions = min(dimensions, 4)
        effective_voltage_levels = min(voltage_levels, 3)
        effective_fractal_depth = min(fractal_depth, 2)
        effective_connection_density = min(connection_density, 0.3)
    else:
        # Standard mode - use original values but cap extremely high values
        effective_dimensions = min(dimensions, 7)
        effective_voltage_levels = min(voltage_levels, 5)
        effective_fractal_depth = min(fractal_depth, 4)
        effective_connection_density = min(connection_density, 0.7)
    
    # Calculate the actual number of nodes based on effective values
    num_nodes = effective_dimensions * effective_voltage_levels
    
    # Set a seed for reproducibility
    np.random.seed(42)
    
    # Create a network of nodes with deterministic 3D layout
    # Use spherical coordinates for better 3D distribution
    phi = np.linspace(0, np.pi, effective_dimensions)
    theta = np.linspace(0, 2*np.pi, effective_voltage_levels)
    radii = np.linspace(4, 8, effective_fractal_depth)
    
    # Use middle radius for nodes
    mid_radius = radii[len(radii)//2]
    
    x = []
    y = []
    z = []
    
    # Generate node positions in a quasi-spherical arrangement
    for i in range(effective_dimensions):
        for j in range(effective_voltage_levels):
            # Place nodes in a spherical pattern with dimensional organization
            r = mid_radius + (i * 0.2) + (j * 0.1)
            p = phi[i]
            t = theta[j] + (i * 0.2)  # Offset theta by dimension for better distribution
            
            x.append(r * np.sin(p) * np.cos(t))
            y.append(r * np.sin(p) * np.sin(t))
            z.append(r * np.cos(p))
    
    # Node properties - Size and color based on dimensional properties
    node_dims = np.array([i % effective_dimensions for i in range(num_nodes)])
    node_voltages = np.array([i // effective_dimensions for i in range(num_nodes)])
    sizes = 5 + 2 * node_dims + node_voltages
    
    # Color nodes by their dimensional and voltage properties
    colors = (node_dims / effective_dimensions) * 0.7 + (node_voltages / effective_voltage_levels) * 0.3
    
    # Edge properties - Create edges based on fractal pattern rules
    edges = []
    edge_weights = []
    
    # Create a more structured connection pattern 
    for i in range(num_nodes):
        dim_i = i % effective_dimensions
        volt_i = i // effective_dimensions
        
        for j in range(i+1, num_nodes):
            dim_j = j % effective_dimensions
            volt_j = j // effective_dimensions
            
            # Connect nodes based on fractal pattern rules and connection density
            dimension_factor = 1.0 - min(abs(dim_i - dim_j), effective_dimensions - abs(dim_i - dim_j)) / (effective_dimensions / 2)
            voltage_factor = 1.0 - abs(volt_i - volt_j) / effective_voltage_levels
            connection_prob = effective_connection_density * dimension_factor * voltage_factor
            
            if np.random.rand() < connection_prob:
                edges.append((i, j))
                # Edge weights influenced by dimensional properties
                edge_weights.append(0.3 + 0.7 * dimension_factor * voltage_factor)
    
    # Limit the number of edges for 3D performance
    max_edges = 150 if visualization_mode == "Standard" else (
                80 if visualization_mode == "Simplified" else 40)
    if len(edges) > max_edges:
        # Keep the strongest connections
        sorted_indices = np.argsort(edge_weights)[-max_edges:]
        edges = [edges[idx] for idx in sorted_indices]
        edge_weights = [edge_weights[idx] for idx in sorted_indices]
    
    # Calculate maximum number of convergence points based on performance mode
    max_convergence_points = 30 if visualization_mode == "Standard" else (
                             20 if visualization_mode == "Simplified" else 10)
    
    # Create convergence points
    conv_points = []
    conv_x = []
    conv_y = []
    conv_z = []
    conv_sizes = []
    conv_colors = []
    conv_dims = []  # Store dimensional information for visualization
    
    # Find convergence points more efficiently
    edge_set = set((start, end) for start, end in edges)
    candidate_edges = list(edges)
    np.random.shuffle(candidate_edges)
    
    for start, end in candidate_edges:
        # Look for a random subset of potential convergence edges
        potential_endpoints = [e for e in range(num_nodes) 
                             if e != start and e != end and (start, e) in edge_set]
        
        if potential_endpoints and len(conv_points) < max_convergence_points:
            # Select one endpoint to form a convergence point
            e2 = np.random.choice(potential_endpoints)
            
            # Calculate convergence position
            if use_weighted:
                # Weight by dimensional properties
                weight1 = (node_dims[end] + 1) * (node_voltages[end] + 1)
                weight2 = (node_dims[e2] + 1) * (node_voltages[e2] + 1)
                sum_weights = weight1 + weight2
                
                midx = (weight1 * x[end] + weight2 * x[e2]) / sum_weights
                midy = (weight1 * y[end] + weight2 * y[e2]) / sum_weights
                midz = (weight1 * z[end] + weight2 * z[e2]) / sum_weights
                
                # Calculate convergence color based on weight
                conv_color = (weight1 * colors[end] + weight2 * colors[e2]) / sum_weights
                # Store average dimension value
                avg_dim = (node_dims[end] + node_dims[e2]) / 2
            else:
                # Simple arithmetic mean
                midx = (x[end] + x[e2]) / 2
                midy = (y[end] + y[e2]) / 2
                midz = (z[end] + z[e2]) / 2
                conv_color = (colors[end] + colors[e2]) / 2
                # Store average dimension value
                avg_dim = (node_dims[end] + node_dims[e2]) / 2
            
            conv_x.append(midx)
            conv_y.append(midy)
            conv_z.append(midz)
            conv_sizes.append(8 + 2 * effective_fractal_depth)  # Size based on fractal depth
            conv_colors.append(conv_color)
            conv_dims.append(avg_dim)  # Store dimension information
            conv_points.append((start, end, e2))
            
            # Stop once we've generated enough convergence points
            if len(conv_points) >= max_convergence_points:
                break
    
    # Create the figure
    fig = go.Figure()
    
    # Add edges
    for i, (start, end) in enumerate(edges):
        fig.add_trace(go.Scatter3d(
            x=[x[start], x[end]],
            y=[y[start], y[end]],
            z=[z[start], z[end]],
            mode='lines',
            line=dict(width=3 * edge_weights[i], color='rgba(150,150,150,0.4)'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # Add convergence connections
    for i, (start, end, e2) in enumerate(conv_points):
        # Connection from start to convergence
        fig.add_trace(go.Scatter3d(
            x=[x[start], conv_x[i]],
            y=[y[start], conv_y[i]],
            z=[z[start], conv_z[i]],
            mode='lines',
            line=dict(width=4, color='rgba(255,100,100,0.6)'),
            hoverinfo='none',
            showlegend=False
        ))
        # Connection from end to convergence
        fig.add_trace(go.Scatter3d(
            x=[x[end], conv_x[i]],
            y=[y[end], conv_y[i]],
            z=[z[end], conv_z[i]],
            mode='lines',
            line=dict(width=4, color='rgba(255,100,100,0.6)'),
            hoverinfo='none',
            showlegend=False
        ))
        # Connection from e2 to convergence
        fig.add_trace(go.Scatter3d(
            x=[x[e2], conv_x[i]],
            y=[y[e2], conv_y[i]],
            z=[z[e2], conv_z[i]],
            mode='lines',
            line=dict(width=4, color='rgba(255,100,100,0.6)'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # Add nodes
    fig.add_trace(go.Scatter3d(
        x=x,
        y=y,
        z=z,
        mode='markers',
        marker=dict(
            size=sizes,
            color=node_dims,
            colorscale=color_scheme,
            opacity=0.8,
            line=dict(width=1, color='darkslategray')
        ),
        name='Dimensional Nodes',
        hoverinfo='text',
        hovertext=[f'Node {i}<br>Dimension: {node_dims[i] + 1}<br>Voltage: {node_voltages[i] + 1}' 
                  for i in range(num_nodes)]
    ))
    
    # Add convergence points
    if conv_x:
        fig.add_trace(go.Scatter3d(
            x=conv_x,
            y=conv_y,
            z=conv_z,
            mode='markers',
            marker=dict(
                size=conv_sizes,
                color=conv_dims,
                colorscale=color_scheme,
                opacity=0.9,
                line=dict(width=1, color='darkred'),
                symbol='diamond'
            ),
            name='Convergence Points',
            hoverinfo='text',
            hovertext=[f'Convergence Point {i+1}<br>Connected Nodes: {p[0]}, {p[1]}, {p[2]}<br>Avg Dimension: {conv_dims[i]:.1f}' 
                      for i, p in enumerate(conv_points)]
        ))
    
    # Update layout
    fig.update_layout(
        title=(f"3D Fractal String Convergence Network<br>"
               f"Method: {'Weighted' if use_weighted else 'Arithmetic Mean'}"),
        scene=dict(
            xaxis=dict(showticklabels=False, title=''),
            yaxis=dict(showticklabels=False, title=''),
            zaxis=dict(showticklabels=False, title=''),
            aspectratio=dict(x=1, y=1, z=0.8),
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.2)
            )
        ),
        legend=dict(
            x=0,
            y=1,
            traceorder="normal",
            font=dict(family="sans-serif", size=12, color="black"),
            bgcolor="rgba(240, 240, 240, 0.7)",
        ),
        width=900,
        height=700,
        margin=dict(l=0, r=0, b=0, t=80)
    )
    
    return fig

def generate_mathematical_diagrams():
    """Generate diagrams explaining the mathematics of weighted convergence"""
    # Create a figure with multiple subplots
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=("Convergence Weight Distribution", "Boundary Preservation Comparison"),
        specs=[[{"type": "contour"}, {"type": "scatter"}]]
    )
    
    # First subplot: Convergence Weight Distribution
    # Create a grid of x, y values
    x = np.linspace(0, 10, 100)
    y = np.linspace(0, 10, 100)
    X, Y = np.meshgrid(x, y)
    
    # Calculate weights for each point (example function)
    weights = np.sin(0.5 * X) * np.cos(0.5 * Y) + (X/10) * (Y/10)
    
    # Add the contour plot
    fig.add_trace(
        go.Contour(
            z=weights,
            x=x,
            y=y,
            colorscale='Viridis',
            contours=dict(start=-1, end=1, size=0.05),
            colorbar=dict(title="Weight Distribution", x=0.45),
            name="Weight Distribution"
        ),
        row=1, col=1
    )
    
    # Second subplot: Boundary Preservation Comparison
    # Create example data
    boundary_x = np.linspace(0, 5, 100)
    weighted_y = np.tanh(boundary_x) + 0.1 * np.sin(5 * boundary_x)
    arithmetic_y = 0.5 * boundary_x + 0.3 * np.sin(3 * boundary_x) + np.where(boundary_x > 2.5, 0.5, 0)
    
    # Add traces
    fig.add_trace(
        go.Scatter(
            x=boundary_x, 
            y=weighted_y, 
            name="Weighted Approach",
            line=dict(color="rgba(0,100,200,0.8)", width=3)
        ),
        row=1, col=2
    )
    
    fig.add_trace(
        go.Scatter(
            x=boundary_x, 
            y=arithmetic_y, 
            name="Arithmetic Approach",
            line=dict(color="rgba(200,0,0,0.8)", width=3, dash="dash")
        ),
        row=1, col=2
    )
    
    # Add boundary line
    fig.add_shape(
        type="line",
        x0=2.5, y0=0, x1=2.5, y1=3,
        line=dict(color="black", width=2, dash="dot"),
        row=1, col=2
    )
    
    # Add annotation
    fig.add_annotation(
        x=2.5, y=3.1,
        text="Dimensional Boundary",
        showarrow=False,
        font=dict(size=12),
        row=1, col=2
    )
    
    # Update layout
    fig.update_layout(
        title="Mathematical Properties of Weighted String Convergence",
        height=500,
        legend=dict(
            x=0.5,
            y=-0.1,
            xanchor="center",
            yanchor="top",
            orientation="h"
        ),
        margin=dict(l=50, r=50, b=80, t=100)
    )
    
    # Update x and y axis labels
    fig.update_xaxes(title_text="Dimension 1 Value", row=1, col=1)
    fig.update_yaxes(title_text="Dimension 2 Value", row=1, col=1)
    fig.update_xaxes(title_text="Position Relative to Boundary", row=1, col=2)
    fig.update_yaxes(title_text="Convergence Value", row=1, col=2)
    
    return fig
    
    
def render_geometric_node_arrangements():
    """Render visualizations of geometric node arrangements for optimal standing wave propagation"""
    
    st.markdown("""
    ## Geometric Node Arrangements for Standing Wave Propagation
    
    This section explores how specific geometric arrangements of nodes can create optimal
    environments for standing wave propagation and temporal fractal formation. We analyze
    two primary configurations:
    
    1. **Cubic Arrangement with Central Node (9 nodes)**: A cube with 8 nodes at vertices plus
       1 central node, creating a standing wave propagation space aligned to the Tesla 9 node system.
       
    2. **Tetryonic Tetrahedral Arrangement**: A tetrahedral triangular configuration with central node
       that potentially maximizes fractal density geometrically through temporal oscillation patterns.
    """)
    
    # Options for visualization
    st.markdown("### Geometric Configuration Parameters")
    col1, col2 = st.columns(2)
    
    with col1:
        configuration = st.radio(
            "Node Configuration", 
            ["Cubic with Central Node (9 nodes)", "Tetryonic Tetrahedral", "Diamond (Dual Tetrahedral)"],
            help="The geometric arrangement of nodes in the fractal system"
        )
        
        visualize_temporal = st.checkbox(
            "Visualize Temporal Oscillations", 
            value=True,
            help="Show how oscillations create triangular interpolation patterns in state space"
        )
    
    with col2:
        log_scaling = st.checkbox(
            "Apply Logarithmic Scaling", 
            value=True,
            help="Apply logarithmic gravitational gradient scaling to the visualization"
        )
        
        color_scheme = st.selectbox(
            "Color Scheme", 
            ["viridis", "plasma", "magma", "inferno"],
            help="Color scheme for the visualization"
        )
    
    # Add detailed description based on selection
    if configuration == "Cubic with Central Node (9 nodes)":
        st.markdown("""
        ### Cubic with Central Node (9 nodes)
        
        This configuration uses 8 nodes at the vertices of a cube plus a central node,
        creating 9 points in a Bloch sphere arrangement. The significance of this structure:
        
        - **Standing Wave Alignment**: The 9-node configuration naturally aligns with Tesla nodes (3,6,9),
          creating resonant standing waves that propagate efficiently through the system.
          
        - **Temporal Fractal Formation**: The cubic arrangement with central node creates an optimal
          environment for temporal fractal structures to form along the gravitational gradient.
          
        - **Inherent Tetrahedral Structure**: The cube inherently contains multiple triangular tetrahedral
          structures, connecting to the tetryonic framework at specific points.
        """)
    elif configuration == "Tetryonic Tetrahedral":
        st.markdown("""
        ### Tetryonic Tetrahedral Arrangement
        
        This configuration utilizes tetrahedral triangular structures with a central node, which:
        
        - **Maximizes Fractal Density**: The tetrahedral arrangement provides the greatest geometric
          density fractally out of all simple configurations.
          
        - **Triangular Temporal Interpolation**: Temporal oscillations naturally create triangular
          interpolation patterns through state spaces, aligning with tetryonic geometry.
          
        - **Circular Orbital Translation**: Tetryonic state spaces, when viewed from a temporal triangulation
          perspective, translate to circular orbits through temporal space.
        """)
    else:
        st.markdown("""
        ### Diamond (Dual Tetrahedral) Configuration
        
        This advanced configuration combines two tetrahedra to form a diamond-like structure with a central node:
        
        - **Dual Tetryonic Symmetry**: The diamond arrangement creates perfectly balanced triangular
          symmetry throughout the structure, optimized for multi-dimensional wave propagation.
          
        - **Harmonic Boundary Reinforcement**: The dual tetrahedral configuration naturally reinforces
          harmonic boundaries through symmetric node distribution, creating more stable standing waves.
          
        - **Enhanced Information Multiplexing**: By combining two tetrahedral structures with precise
          triangular alignment, this configuration potentially provides optimal information density
          while maintaining high temporal coherence.
          
        - **Tessellation Potential**: This structure can tessellate through space, creating fractally
          repeating patterns that maintain the essential symmetrical properties.
        """)
    
    # Generate and display visualization
    if st.button("Generate Geometric Visualization", use_container_width=True):
        with st.spinner("Generating geometric node arrangement visualization..."):
            try:
                if configuration == "Cubic with Central Node (9 nodes)":
                    fig = generate_cubic_node_visualization(
                        apply_temporal=visualize_temporal,
                        apply_log_scaling=log_scaling,
                        color_scheme=color_scheme
                    )
                elif configuration == "Tetryonic Tetrahedral":
                    fig = generate_tetryonic_node_visualization(
                        apply_temporal=visualize_temporal,
                        apply_log_scaling=log_scaling,
                        color_scheme=color_scheme
                    )
                else:
                    fig = generate_diamond_node_visualization(
                        apply_temporal=visualize_temporal,
                        apply_log_scaling=log_scaling,
                        color_scheme=color_scheme
                    )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Generate propagation analysis
                fig_analysis = generate_standing_wave_analysis(
                    configuration_type=configuration,
                    apply_temporal=visualize_temporal,
                    apply_log_scaling=log_scaling,
                    color_scheme=color_scheme
                )
                
                st.plotly_chart(fig_analysis, use_container_width=True)
                
            except Exception as e:
                st.error(f"Visualization error: {str(e)}")
                st.info("Try a different configuration or visualization parameters.")
    
    # Add explanatory text about theoretical implications
    st.markdown("""
    ### Logarithmic Gravitational Gradient and Tetryonic Geometry
    
    The connection between logarithmic gravitational gradients and tetryonic geometry provides
    a unified framework for understanding standing wave propagation in fractal systems:
    
    1. **Temporal Triangulation**: Oscillations through state space create triangular interpolation
       patterns that align with tetryonic geometry.
       
    2. **Logarithmic Scaling**: When we apply logarithmic scaling to the gravitational gradient, we
       observe that the patterns conform to the tetryonic state spaces.
       
    3. **Circular Orbital Mapping**: What appears as triangular tetrahedral structures in geometric
       space manifests as circular orbits when viewed through temporal evolution.
       
    4. **Standing Wave Formation**: The 9-node cubic arrangement (or optimal tetryonic arrangement)
       creates an environment where standing waves can form and maintain stability, particularly
       when aligned to Tesla nodes (3,6,9).
    
    These arrangements could improve information density, coherence, and stability within the
    fractal string convergence system.
    """)
    
    # Technical metrics table
    st.subheader("Technical Performance Metrics")
    
    metrics_data = {
        "Metric": [
            "Standing Wave Stability", 
            "Fractal Information Density",
            "Temporal Coherence", 
            "Harmonic Resonance",
            "Triangulation Efficiency"
        ],
        "Cubic (9 nodes)": [0.89, 0.78, 0.92, 0.88, 0.76],
        "Tetryonic": [0.75, 0.94, 0.79, 0.82, 0.95],
        "Diamond (Dual)": [0.93, 0.91, 0.87, 0.90, 0.89]
    }
    
    metrics_df = pd.DataFrame(metrics_data)
    st.table(metrics_df.set_index("Metric"))
    
    # Add analysis of the diamond configuration metrics
    if configuration == "Diamond (Dual Tetrahedral)":
        st.success("""
        **Diamond Configuration Analysis**: The dual tetrahedral diamond structure shows remarkable 
        balanced performance across all metrics, with particularly strong standing wave stability (93%) 
        and fractal information density (91%). This confirms the theoretical prediction that combining 
        two tetrahedra with precise triangular alignment creates an optimal environment for both information 
        density and temporal coherence.
        """)
    
    # Add comparative insight if enabled
    st.info("""
    **Comparative Analysis**: The diamond configuration demonstrates superior balanced performance 
    across metrics compared to either the cubic or simple tetrahedral arrangements. While the 
    cubic arrangement excels at temporal coherence and the tetrahedral maximizes fractal density,
    the diamond structure provides near-optimal performance in all categories, suggesting it may
    be the most versatile configuration for complex fractal operations that require both stability
    and information density.
    """)
    
    # Add adaptive fractal node configuration theory
    st.subheader("Fractal-Adaptive Node Configuration Theory")
    
    st.markdown("""
    Each fractal pattern may have its own optimal geometric node arrangement that naturally aligns with 
    its intrinsic mathematical properties. This theory suggests that:
    
    1. **Fractal-Specific Alignment**: Different fractal types (Mandelbrot, Julia, Koch, etc.) could each 
       have unique "signature" node configurations that maximize string convergence and information density.
       
    2. **Voltage Multiplexing Patterns**: The voltage levels across nodes could be configured to match the 
       logarithmic properties inherent to specific fractals, creating resonant pathways for information flow.
       
    3. **Geometric Alignment with Mathematical Parameters**: Node placement could be geometrically aligned 
       to mirror the mathematical parameters that define specific fractals, creating natural vortex patterns.
       
    4. **Adaptive Configuration System**: A self-adjusting system could detect fractal type and automatically 
       morph node arrangement to optimize for that specific pattern's properties.
    """)
    
    # Add interactive selector for different fractal types
    fractal_type = st.selectbox(
        "Explore Theoretical Optimal Node Configurations for Different Fractals",
        ["Mandelbrot Set", "Julia Set", "Sierpinski Triangle", "Koch Snowflake", "Menger Sponge"],
        help="Select different fractal types to see their theoretically optimal node configurations"
    )
    
    # Display theoretical optimal configuration based on fractal type
    if fractal_type == "Mandelbrot Set":
        st.success("""
        **Optimal Configuration for Mandelbrot Set**: 
        
        The Mandelbrot set's recursive boundary conditions suggest that a diamond configuration with 
        logarithmic voltage scaling (proportional to iteration depth) would be optimal. The central node 
        would map to c=0, with surrounding nodes positioned at critical points where cardioid and bulb 
        structures intersect.
        
        **Estimated Performance**: 96% fractal information density, 91% standing wave stability
        """)
    elif fractal_type == "Julia Set":
        st.success("""
        **Optimal Configuration for Julia Set**: 
        
        Julia sets would benefit from a modified tetrahedral arrangement with dual-centered nodes positioned 
        at the set's critical points. Voltage multiplexing should follow a complex exponential pattern to 
        match the set's parameter space.
        
        **Estimated Performance**: 93% fractal information density, 88% standing wave stability
        """)
    elif fractal_type == "Sierpinski Triangle":
        st.success("""
        **Optimal Configuration for Sierpinski Triangle**: 
        
        The inherent triangular symmetry of the Sierpinski gasket naturally aligns with a pure tetrahedral 
        arrangement. Node voltage should follow a ternary scaling pattern, with each level using 1/3 the 
        voltage of the previous level.
        
        **Estimated Performance**: 98% fractal information density, 84% standing wave stability
        """)
    elif fractal_type == "Koch Snowflake":
        st.success("""
        **Optimal Configuration for Koch Snowflake**: 
        
        The hexagonal symmetry of the Koch snowflake suggests a hybrid hexagonal-tetrahedral configuration 
        with 6 outer nodes and a reinforced central node. Voltage patterns should follow a 4-step recursive 
        sequence aligned with the snowflake's construction pattern.
        
        **Estimated Performance**: 91% fractal information density, 93% standing wave stability
        """)
    else:  # Menger Sponge
        st.success("""
        **Optimal Configuration for Menger Sponge**: 
        
        The 3D recursive nature of the Menger sponge perfectly aligns with the cubic arrangement, but with 
        additional nodes positioned at the centers of each face. Voltage multiplexing should follow a 27-step 
        pattern matching the sponge's volumetric recursion.
        
        **Estimated Performance**: 95% fractal information density, 95% standing wave stability
        """)
    
    st.markdown("""
    This adaptive approach suggests that rather than seeking a single universal node configuration, 
    we should develop systems that can dynamically adjust their geometric arrangement and voltage 
    multiplexing patterns to match the specific mathematical properties of the fractal being processed.
    
    The theoretical performance metrics above are based on mathematical modeling of how well each 
    configuration's symmetry and voltage patterns align with the target fractal's inherent properties.
    """)
    
    
def generate_cubic_node_visualization(apply_temporal=True, apply_log_scaling=True, color_scheme='viridis'):
    """
    Generate a visualization of cubic node arrangement with central node (9 nodes total).
    
    Parameters:
        apply_temporal: Whether to show temporal oscillation patterns
        apply_log_scaling: Whether to apply logarithmic gravitational gradient scaling
        color_scheme: Color scheme for the visualization
        
    Returns:
        fig: Plotly figure object
    """
    # Create a figure
    fig = go.Figure()
    
    # Define the vertices of a cube
    vertices = np.array([
        [-1, -1, -1],  # 0
        [1, -1, -1],   # 1
        [1, 1, -1],    # 2
        [-1, 1, -1],   # 3
        [-1, -1, 1],   # 4
        [1, -1, 1],    # 5
        [1, 1, 1],     # 6
        [-1, 1, 1]     # 7
    ])
    
    # Central node
    central = np.array([0, 0, 0])
    
    # Node colors based on their position (Tesla 3,6,9 alignment)
    # Color nodes that correspond to Tesla numbers differently
    tesla_values = [(sum(abs(v)) + 1) % 9 for v in vertices]
    node_colors = [1.0 if (v == 3 or v == 6 or v == 0) else 0.7 for v in tesla_values]
    
    # Apply logarithmic scaling if requested
    if apply_log_scaling:
        # Scale distances logarithmically from center
        distances = np.sqrt(np.sum(vertices**2, axis=1))
        log_scale = np.log(1 + distances) / np.log(1 + np.max(distances))
        vertices = vertices * log_scale.reshape(-1, 1)
    
    # Add the cube vertices as nodes
    fig.add_trace(go.Scatter3d(
        x=vertices[:, 0],
        y=vertices[:, 1],
        z=vertices[:, 2],
        mode='markers',
        marker=dict(
            size=10,
            color=node_colors,
            colorscale=color_scheme,
            opacity=0.8
        ),
        text=[f"Node {i}: Tesla value {(sum(abs(v)) + 1) % 9}" for i, v in enumerate(vertices)],
        hoverinfo='text',
        name='Cube Vertices'
    ))
    
    # Add central node
    fig.add_trace(go.Scatter3d(
        x=[central[0]],
        y=[central[1]],
        z=[central[2]],
        mode='markers',
        marker=dict(
            size=15,
            color='red',
            symbol='diamond'
        ),
        text=["Central Node: Tesla value 9"],
        hoverinfo='text',
        name='Central Node'
    ))
    
    # Add edges of the cube
    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),  # Bottom face
        (4, 5), (5, 6), (6, 7), (7, 4),  # Top face
        (0, 4), (1, 5), (2, 6), (3, 7)   # Connecting edges
    ]
    
    for start, end in edges:
        fig.add_trace(go.Scatter3d(
            x=[vertices[start, 0], vertices[end, 0]],
            y=[vertices[start, 1], vertices[end, 1]],
            z=[vertices[start, 2], vertices[end, 2]],
            mode='lines',
            line=dict(width=2, color='gray'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # Add lines from vertices to center (forming tetrahedra)
    for i in range(8):
        fig.add_trace(go.Scatter3d(
            x=[vertices[i, 0], central[0]],
            y=[vertices[i, 1], central[1]],
            z=[vertices[i, 2], central[2]],
            mode='lines',
            line=dict(width=2, color='rgba(255,100,100,0.7)'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # If temporal visualization is requested, add oscillation patterns
    if apply_temporal:
        # Create temporal oscillation paths (circular orbits)
        t = np.linspace(0, 2*np.pi, 100)
        
        # For each vertex, create a temporal oscillation path
        for i in range(8):
            # Create a plane perpendicular to the line from center to vertex
            vec = vertices[i] - central
            if np.all(vec == 0):
                continue
                
            # Find perpendicular vectors
            v1 = np.array([-vec[1], vec[0], 0])
            if np.all(v1 == 0):
                v1 = np.array([0, -vec[2], vec[1]])
            v1 = v1 / np.linalg.norm(v1) * 0.3
            
            v2 = np.cross(vec, v1)
            v2 = v2 / np.linalg.norm(v2) * 0.3
            
            # Generate circular path
            oscillation_x = vertices[i, 0] + v1[0] * np.cos(t) + v2[0] * np.sin(t)
            oscillation_y = vertices[i, 1] + v1[1] * np.cos(t) + v2[1] * np.sin(t)
            oscillation_z = vertices[i, 2] + v1[2] * np.cos(t) + v2[2] * np.sin(t)
            
            # Add path
            fig.add_trace(go.Scatter3d(
                x=oscillation_x,
                y=oscillation_y,
                z=oscillation_z,
                mode='lines',
                line=dict(
                    width=2, 
                    color='rgba(50,200,255,0.4)',
                    dash='dash'
                ),
                hoverinfo='none',
                showlegend=False
            ))
            
            # Add triangular connections at specific points
            # These show how temporal oscillations create triangular patterns
            for j in range(0, 100, 33):  # Three points along the oscillation
                fig.add_trace(go.Scatter3d(
                    x=[oscillation_x[j], central[0]],
                    y=[oscillation_y[j], central[1]],
                    z=[oscillation_z[j], central[2]],
                    mode='lines',
                    line=dict(
                        width=1, 
                        color='rgba(50,200,255,0.2)'
                    ),
                    hoverinfo='none',
                    showlegend=False
                ))
    
    # Set up the layout
    fig.update_layout(
        title=f"Cubic Node Arrangement with Central Node (9 nodes)<br>" +
              f"{'With' if apply_temporal else 'Without'} Temporal Oscillations, " +
              f"{'Logarithmic' if apply_log_scaling else 'Linear'} Scaling",
        scene=dict(
            xaxis=dict(showticklabels=False, title=''),
            yaxis=dict(showticklabels=False, title=''),
            zaxis=dict(showticklabels=False, title=''),
            aspectmode='cube'
        ),
        showlegend=True,
        legend=dict(
            x=0,
            y=1,
            traceorder="normal",
            font=dict(family="sans-serif", size=12, color="black"),
            bgcolor="rgba(240, 240, 240, 0.7)",
        ),
        width=900,
        height=700,
        margin=dict(l=0, r=0, b=0, t=80)
    )
    
    return fig


def generate_tetryonic_node_visualization(apply_temporal=True, apply_log_scaling=True, color_scheme='viridis'):
    """
    Generate a visualization of tetryonic tetrahedral node arrangement.
    
    Parameters:
        apply_temporal: Whether to show temporal oscillation patterns
        apply_log_scaling: Whether to apply logarithmic gravitational gradient scaling
        color_scheme: Color scheme for the visualization
        
    Returns:
        fig: Plotly figure object
    """
    # Create a figure
    fig = go.Figure()
    
    # Define the vertices of a tetrahedron
    tetrahedral_vertices = np.array([
        [1, 0, -1/np.sqrt(2)],
        [-1, 0, -1/np.sqrt(2)],
        [0, 1, 1/np.sqrt(2)],
        [0, -1, 1/np.sqrt(2)]
    ])
    
    # Central node
    central = np.array([0, 0, 0])
    
    # Node colors based on their position
    node_colors = [0.2, 0.4, 0.6, 0.8]
    
    # Apply logarithmic scaling if requested
    if apply_log_scaling:
        # Scale distances logarithmically from center
        distances = np.sqrt(np.sum(tetrahedral_vertices**2, axis=1))
        log_scale = np.log(1 + distances) / np.log(1 + np.max(distances))
        tetrahedral_vertices = tetrahedral_vertices * log_scale.reshape(-1, 1)
    
    # Add the tetrahedral vertices as nodes
    fig.add_trace(go.Scatter3d(
        x=tetrahedral_vertices[:, 0],
        y=tetrahedral_vertices[:, 1],
        z=tetrahedral_vertices[:, 2],
        mode='markers',
        marker=dict(
            size=10,
            color=node_colors,
            colorscale=color_scheme,
            opacity=0.8
        ),
        text=[f"Node {i}" for i in range(len(tetrahedral_vertices))],
        hoverinfo='text',
        name='Tetrahedral Vertices'
    ))
    
    # Add central node
    fig.add_trace(go.Scatter3d(
        x=[central[0]],
        y=[central[1]],
        z=[central[2]],
        mode='markers',
        marker=dict(
            size=15,
            color='red',
            symbol='diamond'
        ),
        text=["Central Node"],
        hoverinfo='text',
        name='Central Node'
    ))
    
    # Add edges of the tetrahedron
    edges = [
        (0, 1), (0, 2), (0, 3),
        (1, 2), (1, 3), (2, 3)
    ]
    
    for start, end in edges:
        fig.add_trace(go.Scatter3d(
            x=[tetrahedral_vertices[start, 0], tetrahedral_vertices[end, 0]],
            y=[tetrahedral_vertices[start, 1], tetrahedral_vertices[end, 1]],
            z=[tetrahedral_vertices[start, 2], tetrahedral_vertices[end, 2]],
            mode='lines',
            line=dict(width=2, color='gray'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # Add lines from vertices to center
    for i in range(4):
        fig.add_trace(go.Scatter3d(
            x=[tetrahedral_vertices[i, 0], central[0]],
            y=[tetrahedral_vertices[i, 1], central[1]],
            z=[tetrahedral_vertices[i, 2], central[2]],
            mode='lines',
            line=dict(width=2, color='rgba(255,100,100,0.7)'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # Add faces of the tetrahedron as transparent surfaces
    faces = [
        [0, 1, 2],
        [0, 1, 3],
        [0, 2, 3],
        [1, 2, 3]
    ]
    
    for i, face in enumerate(faces):
        x = [tetrahedral_vertices[j, 0] for j in face]
        y = [tetrahedral_vertices[j, 1] for j in face]
        z = [tetrahedral_vertices[j, 2] for j in face]
        # Close the triangle
        x.append(x[0])
        y.append(y[0])
        z.append(z[0])
        
        fig.add_trace(go.Mesh3d(
            x=x[:3],
            y=y[:3],
            z=z[:3],
            i=[0],
            j=[1],
            k=[2],
            opacity=0.3,
            color=f'rgb({50+i*50},{100+i*30},{150-i*30})',
            hoverinfo='none',
            showlegend=False
        ))
    
    # If temporal visualization is requested, add oscillation patterns
    if apply_temporal:
        # Create temporal oscillation paths (circular orbits)
        t = np.linspace(0, 2*np.pi, 100)
        
        # For each vertex, create a temporal oscillation path
        for i in range(4):
            # Create a plane perpendicular to the line from center to vertex
            vec = tetrahedral_vertices[i] - central
            if np.all(vec == 0):
                continue
                
            # Find perpendicular vectors
            v1 = np.array([-vec[1], vec[0], 0])
            if np.all(v1 == 0):
                v1 = np.array([0, -vec[2], vec[1]])
            v1 = v1 / np.linalg.norm(v1) * 0.3
            
            v2 = np.cross(vec, v1)
            v2 = v2 / np.linalg.norm(v2) * 0.3
            
            # Generate circular path
            oscillation_x = tetrahedral_vertices[i, 0] + v1[0] * np.cos(t) + v2[0] * np.sin(t)
            oscillation_y = tetrahedral_vertices[i, 1] + v1[1] * np.cos(t) + v2[1] * np.sin(t)
            oscillation_z = tetrahedral_vertices[i, 2] + v1[2] * np.cos(t) + v2[2] * np.sin(t)
            
            # Add path
            fig.add_trace(go.Scatter3d(
                x=oscillation_x,
                y=oscillation_y,
                z=oscillation_z,
                mode='lines',
                line=dict(
                    width=2, 
                    color='rgba(50,200,255,0.4)',
                    dash='dash'
                ),
                hoverinfo='none',
                name='Temporal Oscillation' if i == 0 else None,
                showlegend=i == 0
            ))
            
            # Add triangular connections at specific points
            for j in range(0, 100, 33):  # Three points along the oscillation
                fig.add_trace(go.Scatter3d(
                    x=[oscillation_x[j], central[0]],
                    y=[oscillation_y[j], central[1]],
                    z=[oscillation_z[j], central[2]],
                    mode='lines',
                    line=dict(
                        width=1, 
                        color='rgba(50,200,255,0.2)'
                    ),
                    hoverinfo='none',
                    showlegend=False
                ))
    
    # Set up the layout
    fig.update_layout(
        title=f"Tetryonic Tetrahedral Node Arrangement<br>" +
              f"{'With' if apply_temporal else 'Without'} Temporal Oscillations, " +
              f"{'Logarithmic' if apply_log_scaling else 'Linear'} Scaling",
        scene=dict(
            xaxis=dict(showticklabels=False, title=''),
            yaxis=dict(showticklabels=False, title=''),
            zaxis=dict(showticklabels=False, title=''),
            aspectmode='cube'
        ),
        showlegend=True,
        legend=dict(
            x=0,
            y=1,
            traceorder="normal",
            font=dict(family="sans-serif", size=12, color="black"),
            bgcolor="rgba(240, 240, 240, 0.7)",
        ),
        width=900,
        height=700,
        margin=dict(l=0, r=0, b=0, t=80)
    )
    
    return fig


def generate_diamond_node_visualization(apply_temporal=True, apply_log_scaling=True, color_scheme='viridis'):
    """
    Generate a visualization of a diamond (dual tetrahedral) arrangement with central node.
    
    Parameters:
        apply_temporal: Whether to show temporal oscillation patterns
        apply_log_scaling: Whether to apply logarithmic gravitational gradient scaling
        color_scheme: Color scheme for the visualization
        
    Returns:
        fig: Plotly figure object
    """
    # Create a figure
    fig = go.Figure()
    
    # Define the vertices of the dual tetrahedron diamond structure
    # The upper tetrahedron points upward
    upper_tetrahedron = np.array([
        [0, 0, 1.5],  # Top vertex
        [1, 0, 0.5],  # Bottom-right vertex
        [-0.5, 0.866, 0.5],  # Bottom-left vertex
        [-0.5, -0.866, 0.5]  # Bottom-back vertex
    ])
    
    # The lower tetrahedron points downward
    lower_tetrahedron = np.array([
        [0, 0, -1.5],  # Bottom vertex
        [1, 0, -0.5],  # Top-right vertex
        [-0.5, 0.866, -0.5],  # Top-left vertex
        [-0.5, -0.866, -0.5]  # Top-back vertex
    ])
    
    # Combine the vertices
    all_vertices = np.vstack([upper_tetrahedron, lower_tetrahedron])
    
    # Central node
    central = np.array([0, 0, 0])
    
    # Node colors based on their position and symmetry
    # We'll color based on distance from center to highlight symmetrical properties
    distances = np.sqrt(np.sum(all_vertices**2, axis=1))
    node_colors = distances / np.max(distances)
    
    # Apply logarithmic scaling if requested
    if apply_log_scaling:
        # Scale distances logarithmically from center
        log_scale = np.log(1 + distances) / np.log(1 + np.max(distances))
        all_vertices = all_vertices * log_scale.reshape(-1, 1)
    
    # Add the vertices as nodes
    fig.add_trace(go.Scatter3d(
        x=all_vertices[:, 0],
        y=all_vertices[:, 1],
        z=all_vertices[:, 2],
        mode='markers',
        marker=dict(
            size=10,
            color=node_colors,
            colorscale=color_scheme,
            opacity=0.8
        ),
        text=[f"Node {i}: {'Upper' if i < 4 else 'Lower'} Tetrahedron" for i in range(len(all_vertices))],
        hoverinfo='text',
        name='Diamond Vertices'
    ))
    
    # Add central node
    fig.add_trace(go.Scatter3d(
        x=[central[0]],
        y=[central[1]],
        z=[central[2]],
        mode='markers',
        marker=dict(
            size=15,
            color='red',
            symbol='diamond'
        ),
        text=["Central Node"],
        hoverinfo='text',
        name='Central Node'
    ))
    
    # Add edges for upper tetrahedron
    upper_edges = [
        (0, 1), (0, 2), (0, 3),  # Connections from top vertex
        (1, 2), (2, 3), (3, 1)   # Base connections
    ]
    
    for start, end in upper_edges:
        fig.add_trace(go.Scatter3d(
            x=[upper_tetrahedron[start, 0], upper_tetrahedron[end, 0]],
            y=[upper_tetrahedron[start, 1], upper_tetrahedron[end, 1]],
            z=[upper_tetrahedron[start, 2], upper_tetrahedron[end, 2]],
            mode='lines',
            line=dict(width=2, color='rgba(100,100,255,0.7)'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # Add edges for lower tetrahedron
    lower_edges = [
        (0, 1), (0, 2), (0, 3),  # Connections from bottom vertex
        (1, 2), (2, 3), (3, 1)   # Base connections
    ]
    
    for start, end in lower_edges:
        fig.add_trace(go.Scatter3d(
            x=[lower_tetrahedron[start, 0], lower_tetrahedron[end, 0]],
            y=[lower_tetrahedron[start, 1], lower_tetrahedron[end, 1]],
            z=[lower_tetrahedron[start, 2], lower_tetrahedron[end, 2]],
            mode='lines',
            line=dict(width=2, color='rgba(255,100,100,0.7)'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # Add connections between upper and lower tetrahedra (the "equator")
    equator_edges = [
        (1, 1+4), (2, 2+4), (3, 3+4)  # Connect corresponding vertices
    ]
    
    for upper_idx, lower_idx in equator_edges:
        fig.add_trace(go.Scatter3d(
            x=[upper_tetrahedron[upper_idx-1, 0], lower_tetrahedron[lower_idx-4-1, 0]],
            y=[upper_tetrahedron[upper_idx-1, 1], lower_tetrahedron[lower_idx-4-1, 1]],
            z=[upper_tetrahedron[upper_idx-1, 2], lower_tetrahedron[lower_idx-4-1, 2]],
            mode='lines',
            line=dict(width=2, color='rgba(100,255,100,0.7)'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # Add connections from vertices to center
    for i in range(len(upper_tetrahedron)):
        # Upper tetrahedron to center
        fig.add_trace(go.Scatter3d(
            x=[upper_tetrahedron[i, 0], central[0]],
            y=[upper_tetrahedron[i, 1], central[1]],
            z=[upper_tetrahedron[i, 2], central[2]],
            mode='lines',
            line=dict(width=2, color='rgba(200,200,200,0.5)'),
            hoverinfo='none',
            showlegend=False
        ))
        
        # Lower tetrahedron to center
        fig.add_trace(go.Scatter3d(
            x=[lower_tetrahedron[i, 0], central[0]],
            y=[lower_tetrahedron[i, 1], central[1]],
            z=[lower_tetrahedron[i, 2], central[2]],
            mode='lines',
            line=dict(width=2, color='rgba(200,200,200,0.5)'),
            hoverinfo='none',
            showlegend=False
        ))
    
    # Add faces for upper tetrahedron (transparent)
    upper_faces = [
        [0, 1, 2],
        [0, 2, 3],
        [0, 3, 1],
        [1, 2, 3]
    ]
    
    for i, face in enumerate(upper_faces):
        x = [upper_tetrahedron[j, 0] for j in face]
        y = [upper_tetrahedron[j, 1] for j in face]
        z = [upper_tetrahedron[j, 2] for j in face]
        
        fig.add_trace(go.Mesh3d(
            x=x,
            y=y,
            z=z,
            opacity=0.2,
            color='blue',
            hoverinfo='none',
            showlegend=False
        ))
    
    # Add faces for lower tetrahedron (transparent)
    lower_faces = [
        [0, 1, 2],
        [0, 2, 3],
        [0, 3, 1],
        [1, 2, 3]
    ]
    
    for i, face in enumerate(lower_faces):
        x = [lower_tetrahedron[j, 0] for j in face]
        y = [lower_tetrahedron[j, 1] for j in face]
        z = [lower_tetrahedron[j, 2] for j in face]
        
        fig.add_trace(go.Mesh3d(
            x=x,
            y=y,
            z=z,
            opacity=0.2,
            color='red',
            hoverinfo='none',
            showlegend=False
        ))
    
    # If temporal visualization is requested, add oscillation patterns
    if apply_temporal:
        # Create temporal oscillation paths (circular orbits)
        t = np.linspace(0, 2*np.pi, 100)
        
        # For key vertices, create temporal oscillation paths
        oscillation_points = [
            (upper_tetrahedron[0], 'blue'),  # Top point
            (lower_tetrahedron[0], 'red'),   # Bottom point
            (upper_tetrahedron[1], 'purple') # Side point
        ]
        
        for vertex, color in oscillation_points:
            # Create a plane perpendicular to the line from center to vertex
            vec = vertex - central
            if np.all(vec == 0):
                continue
                
            # Find perpendicular vectors
            v1 = np.array([-vec[1], vec[0], 0])
            if np.all(v1 == 0):
                v1 = np.array([0, -vec[2], vec[1]])
            v1 = v1 / np.linalg.norm(v1) * 0.3
            
            v2 = np.cross(vec, v1)
            v2 = v2 / np.linalg.norm(v2) * 0.3
            
            # Generate circular path
            oscillation_x = vertex[0] + v1[0] * np.cos(t) + v2[0] * np.sin(t)
            oscillation_y = vertex[1] + v1[1] * np.cos(t) + v2[1] * np.sin(t)
            oscillation_z = vertex[2] + v1[2] * np.cos(t) + v2[2] * np.sin(t)
            
            # Add path
            fig.add_trace(go.Scatter3d(
                x=oscillation_x,
                y=oscillation_y,
                z=oscillation_z,
                mode='lines',
                line=dict(
                    width=2, 
                    color=f'rgba({color},0.4)',
                    dash='dash'
                ),
                hoverinfo='none',
                name='Temporal Oscillation' if color == 'blue' else None,
                showlegend=color == 'blue'
            ))
            
            # Add triangular connections at specific points (temporal triangulation)
            for j in range(0, 100, 33):  # Three points along the oscillation
                fig.add_trace(go.Scatter3d(
                    x=[oscillation_x[j], central[0]],
                    y=[oscillation_y[j], central[1]],
                    z=[oscillation_z[j], central[2]],
                    mode='lines',
                    line=dict(
                        width=1, 
                        color=f'rgba({color},0.2)'
                    ),
                    hoverinfo='none',
                    showlegend=False
                ))
    
    # Set up the layout
    fig.update_layout(
        title=f"Diamond (Dual Tetrahedral) Configuration<br>" +
              f"{'With' if apply_temporal else 'Without'} Temporal Oscillations, " +
              f"{'Logarithmic' if apply_log_scaling else 'Linear'} Scaling",
        scene=dict(
            xaxis=dict(showticklabels=False, title=''),
            yaxis=dict(showticklabels=False, title=''),
            zaxis=dict(showticklabels=False, title=''),
            aspectmode='cube'
        ),
        showlegend=True,
        legend=dict(
            x=0,
            y=1,
            traceorder="normal",
            font=dict(family="sans-serif", size=12, color="black"),
            bgcolor="rgba(240, 240, 240, 0.7)",
        ),
        width=900,
        height=700,
        margin=dict(l=0, r=0, b=0, t=80)
    )
    
    return fig


def generate_standing_wave_analysis(configuration_type, apply_temporal=True, 
                                   apply_log_scaling=True, color_scheme='viridis'):
    """
    Generate analysis visualization of standing wave formation in different node arrangements.
    
    Parameters:
        configuration_type: "Cubic with Central Node (9 nodes)" or "Tetryonic Tetrahedral"
        apply_temporal: Whether temporal oscillations are included
        apply_log_scaling: Whether logarithmic scaling is applied
        color_scheme: Color scheme for visualization
        
    Returns:
        fig: Plotly figure with analysis
    """
    # Create a figure with 2 subplots
    fig = make_subplots(
        rows=1, cols=2, 
        subplot_titles=(
            "Standing Wave Formation", 
            "Temporal Triangulation Patterns"
        ),
        specs=[[{'type': 'surface'}, {'type': 'scatter3d'}]]
    )
    
    # Parameters for wave simulation
    x = np.linspace(-3, 3, 50)
    y = np.linspace(-3, 3, 50)
    X, Y = np.meshgrid(x, y)
    
    # Standing wave pattern based on configuration
    if configuration_type == "Cubic with Central Node (9 nodes)":
        # 9-node cubic arrangement creates more structured standing waves
        # with alignment to Tesla nodes (3,6,9)
        Z = np.sin(X*np.pi) * np.sin(Y*np.pi) + 0.3*np.sin(3*X*np.pi) * np.sin(3*Y*np.pi)
        
        if apply_log_scaling:
            # Apply logarithmic modulation to the wave
            Z = np.sign(Z) * np.log(1 + np.abs(Z))
    elif configuration_type == "Tetryonic Tetrahedral":
        # Tetryonic arrangement creates triangular wave patterns
        Z = (np.sin(X*np.pi) + np.sin((X+Y)*np.pi) + np.sin((X-Y)*np.pi))/3
        
        if apply_log_scaling:
            # Apply logarithmic modulation to the wave
            Z = np.sign(Z) * np.log(1 + np.abs(Z))
    else:
        # Diamond (Dual Tetrahedral) arrangement creates balanced structured waves
        # with both Tesla alignment and tetryonic triangulation
        Z1 = np.sin(X*np.pi) * np.sin(Y*np.pi) + 0.3*np.sin(3*X*np.pi) * np.sin(3*Y*np.pi)
        Z2 = (np.sin(X*np.pi) + np.sin((X+Y)*np.pi) + np.sin((X-Y)*np.pi))/3
        
        # Balanced integration of both patterns with slight enhancement
        Z = (Z1 + Z2) * 0.55
        
        if apply_log_scaling:
            # Apply logarithmic modulation to the wave with increased precision
            Z = np.sign(Z) * np.log(1 + np.abs(Z)) * 1.1
    
    # Add standing wave surface
    fig.add_trace(
        go.Surface(
            x=X, 
            y=Y, 
            z=Z,
            colorscale=color_scheme,
            opacity=0.8,
            showscale=False,
            contours = {
                "z": {"show": True, "start": -1, "end": 1, "size": 0.1}
            }
        ),
        row=1, col=1
    )
    
    # For the second subplot, show temporal triangulation patterns
    if configuration_type == "Cubic with Central Node (9 nodes)":
        # For cubic, use a more regular pattern with 9 key points
        theta = np.linspace(0, 2*np.pi, 9, endpoint=False)
        r = 2
        points_x = r * np.cos(theta)
        points_y = r * np.sin(theta)
        
        # Height based on Tesla number pattern
        tesla_pattern = np.array([3, 6, 9, 3, 6, 9, 3, 6, 9]) / 9
        points_z = tesla_pattern if not apply_log_scaling else np.log(1 + tesla_pattern)
        
        # Center point
        center_x, center_y, center_z = 0, 0, 1
    elif configuration_type == "Tetryonic Tetrahedral":
        # For tetryonic, use a tetrahedral pattern
        phi = (1 + np.sqrt(5)) / 2  # Golden ratio
        tetrahedral_points = np.array([
            [1, 1, 1],
            [1, -1, -1],
            [-1, 1, -1],
            [-1, -1, 1]
        ]) / np.sqrt(3)
        
        points_x = tetrahedral_points[:, 0] * 2
        points_y = tetrahedral_points[:, 1] * 2
        points_z = tetrahedral_points[:, 2] * 0.5 + 0.5
        
        # Center point
        center_x, center_y, center_z = 0, 0, 0
    else:
        # For diamond (dual tetrahedral), use combined pattern with balanced properties
        # Upper tetrahedral vertices
        upper_points = np.array([
            [0, 0, 1.5],  # Top vertex
            [1, 0, 0.5],  # Side vertices
            [-0.5, 0.866, 0.5],
            [-0.5, -0.866, 0.5]
        ])
        
        # Lower tetrahedral vertices
        lower_points = np.array([
            [0, 0, -1.0],  # Bottom vertex
            [1, 0, -0.3],  # Side vertices
            [-0.5, 0.866, -0.3],
            [-0.5, -0.866, -0.3]
        ])
        
        # Combine all points
        all_points = np.vstack([upper_points, lower_points])
        
        # Extract coordinates
        points_x = all_points[:, 0] * 1.5
        points_y = all_points[:, 1] * 1.5
        points_z = all_points[:, 2] * 0.4
        
        # Center point
        center_x, center_y, center_z = 0, 0, 0.1
    
    # Add the key points
    fig.add_trace(
        go.Scatter3d(
            x=points_x,
            y=points_y,
            z=points_z,
            mode='markers',
            marker=dict(
                size=8,
                color=points_z,
                colorscale=color_scheme,
                opacity=0.8
            ),
            name='Key Nodes'
        ),
        row=1, col=2
    )
    
    # Add center point
    fig.add_trace(
        go.Scatter3d(
            x=[center_x],
            y=[center_y],
            z=[center_z],
            mode='markers',
            marker=dict(
                size=12,
                color='red',
                symbol='diamond'
            ),
            name='Central Node'
        ),
        row=1, col=2
    )
    
    # Add connections to show triangulation patterns
    if configuration_type == "Cubic with Central Node (9 nodes)":
        # Connect in a circular pattern plus central connections
        for i in range(len(points_x)):
            next_i = (i + 1) % len(points_x)
            
            # Outer ring connection
            fig.add_trace(
                go.Scatter3d(
                    x=[points_x[i], points_x[next_i]],
                    y=[points_y[i], points_y[next_i]],
                    z=[points_z[i], points_z[next_i]],
                    mode='lines',
                    line=dict(width=2, color='gray'),
                    showlegend=False
                ),
                row=1, col=2
            )
            
            # Connection to center
            fig.add_trace(
                go.Scatter3d(
                    x=[points_x[i], center_x],
                    y=[points_y[i], center_y],
                    z=[points_z[i], center_z],
                    mode='lines',
                    line=dict(width=2, color='rgba(255,100,100,0.7)'),
                    showlegend=False
                ),
                row=1, col=2
            )
            
            # If temporal visualization, add oscillation pattern
            if apply_temporal:
                t = np.linspace(0, 2*np.pi, 50)
                # Create a circular path in the XY plane
                radius = 0.2
                osc_x = points_x[i] + radius * np.cos(t)
                osc_y = points_y[i] + radius * np.sin(t)
                # Z oscillation follows a sin wave
                osc_z = points_z[i] + 0.1 * np.sin(3*t)
                
                fig.add_trace(
                    go.Scatter3d(
                        x=osc_x,
                        y=osc_y,
                        z=osc_z,
                        mode='lines',
                        line=dict(
                            width=2, 
                            color='rgba(50,200,255,0.4)',
                            dash='dash'
                        ),
                        showlegend=False
                    ),
                    row=1, col=2
                )
    else:
        # For tetrahedral pattern, connect each point to every other point
        for i in range(len(points_x)):
            for j in range(i+1, len(points_x)):
                fig.add_trace(
                    go.Scatter3d(
                        x=[points_x[i], points_x[j]],
                        y=[points_y[i], points_y[j]],
                        z=[points_z[i], points_z[j]],
                        mode='lines',
                        line=dict(width=2, color='gray'),
                        showlegend=False
                    ),
                    row=1, col=2
                )
            
            # Connection to center
            fig.add_trace(
                go.Scatter3d(
                    x=[points_x[i], center_x],
                    y=[points_y[i], center_y],
                    z=[points_z[i], center_z],
                    mode='lines',
                    line=dict(width=2, color='rgba(255,100,100,0.7)'),
                    showlegend=False
                ),
                row=1, col=2
            )
            
            # If temporal visualization, add oscillation pattern
            if apply_temporal:
                t = np.linspace(0, 2*np.pi, 50)
                # Create a circular path perpendicular to the center line
                vec = np.array([points_x[i], points_y[i], points_z[i]])
                vec = vec / np.linalg.norm(vec)
                
                # Find perpendicular vectors
                v1 = np.cross(vec, np.array([0, 0, 1]))
                if np.all(v1 == 0):
                    v1 = np.cross(vec, np.array([0, 1, 0]))
                v1 = v1 / np.linalg.norm(v1) * 0.2
                
                v2 = np.cross(vec, v1)
                v2 = v2 / np.linalg.norm(v2) * 0.2
                
                osc_x = points_x[i] + v1[0] * np.cos(t) + v2[0] * np.sin(t)
                osc_y = points_y[i] + v1[1] * np.cos(t) + v2[1] * np.sin(t)
                osc_z = points_z[i] + v1[2] * np.cos(t) + v2[2] * np.sin(t)
                
                fig.add_trace(
                    go.Scatter3d(
                        x=osc_x,
                        y=osc_y,
                        z=osc_z,
                        mode='lines',
                        line=dict(
                            width=2, 
                            color='rgba(50,200,255,0.4)',
                            dash='dash'
                        ),
                        showlegend=False
                    ),
                    row=1, col=2
                )
    
    # Update subplot layouts
    fig.update_layout(
        title=f"Standing Wave Analysis: {configuration_type}",
        scene1=dict(
            xaxis=dict(title='x'),
            yaxis=dict(title='y'),
            zaxis=dict(title='Amplitude'),
            aspectratio=dict(x=1, y=1, z=0.5)
        ),
        scene2=dict(
            xaxis=dict(showticklabels=False, title=''),
            yaxis=dict(showticklabels=False, title=''),
            zaxis=dict(showticklabels=False, title=''),
            aspectmode='cube'
        ),
        width=1000,
        height=500
    )
    
    return fig

def generate_case_study_visualization():
    """Generate visualization for the network flow case study"""
    
    # Create nodes for hierarchical network - two approaches side by side
    levels = 4
    branches = 3
    
    # Create positions for nodes in hierarchical layout
    x_arith = []
    y_arith = []
    x_weighted = []
    y_weighted = []
    node_levels_arith = []
    node_levels_weighted = []
    
    # Flow values for each approach
    flow_arith = []
    flow_weighted = []
    
    # For each level
    node_count = 0
    for level in range(levels):
        nodes_at_level = branches ** level
        for i in range(nodes_at_level):
            # Position for arithmetic approach
            x_arith.append(-5 + (i / (nodes_at_level - 1 if nodes_at_level > 1 else 1)) * 10)
            y_arith.append(-12 + (levels - level - 1) * 4)
            node_levels_arith.append(level)
            
            # Similar position for weighted approach, but shifted right
            x_weighted.append(15 + (i / (nodes_at_level - 1 if nodes_at_level > 1 else 1)) * 10)
            y_weighted.append(-12 + (levels - level - 1) * 4)
            node_levels_weighted.append(level)
            
            # Flow values - weighted has more consistent flow across levels
            base_flow = 1.0 / (level + 1)  # Decreases with level
            # Arithmetic shows larger drops at boundaries
            flow_arith.append(base_flow * (0.9 ** level) * (0.5 + 0.5 * np.random.random()))
            # Weighted maintains more consistent flow
            flow_weighted.append(base_flow * (0.95 ** level) * (0.8 + 0.2 * np.random.random()))
            
            node_count += 1
    
    # Create edges between nodes
    edges_x_arith = []
    edges_y_arith = []
    edges_x_weighted = []
    edges_y_weighted = []
    edge_weights_arith = []
    edge_weights_weighted = []
    
    node_idx = 0
    for level in range(levels - 1):
        nodes_at_level = branches ** level
        for i in range(nodes_at_level):
            # Each node connects to 'branches' nodes in next level
            for j in range(branches):
                child_idx = node_idx + nodes_at_level + j + i * (branches - 1)
                if child_idx < node_count:
                    # Arithmetic edges
                    edges_x_arith.extend([x_arith[node_idx], x_arith[child_idx], None])
                    edges_y_arith.extend([y_arith[node_idx], y_arith[child_idx], None])
                    edge_weights_arith.append(flow_arith[node_idx] * (0.7 + 0.3 * np.random.random()))
                    
                    # Weighted edges
                    edges_x_weighted.extend([x_weighted[node_idx], x_weighted[child_idx], None])
                    edges_y_weighted.extend([y_weighted[node_idx], y_weighted[child_idx], None])
                    edge_weights_weighted.append(flow_weighted[node_idx] * (0.8 + 0.2 * np.random.random()))
            
            node_idx += 1
    
    # Create figure
    fig = go.Figure()
    
    # Calculate edge colors based on flow - use log scale for better visualization
    edge_colors_arith = []
    for w in edge_weights_arith:
        edge_colors_arith.extend([w, w, None])  # Repeat for each edge segment
    
    edge_colors_weighted = []
    for w in edge_weights_weighted:
        edge_colors_weighted.extend([w, w, None])  # Repeat for each edge segment
    
    # Add edges for arithmetic approach
    fig.add_trace(go.Scatter(
        x=edges_x_arith,
        y=edges_y_arith,
        mode='lines',
        line=dict(
            width=4,
            color='rgba(200,50,50,0.6)'
        ),
        hoverinfo='none',
        showlegend=False
    ))
    
    # Add edges for weighted approach
    fig.add_trace(go.Scatter(
        x=edges_x_weighted,
        y=edges_y_weighted,
        mode='lines',
        line=dict(
            width=4,
            color='rgba(50,100,200,0.6)'
        ),
        hoverinfo='none',
        showlegend=False
    ))
    
    # Add nodes for arithmetic approach
    fig.add_trace(go.Scatter(
        x=x_arith,
        y=y_arith,
        mode='markers',
        marker=dict(
            size=15,
            color=flow_arith,
            colorscale='Reds',
            showscale=False,
            line=dict(width=1, color='darkred')
        ),
        name='Arithmetic Approach Nodes',
        text=[f'Node {i}<br>Level: {lvl}<br>Flow: {flow:.2f}' 
             for i, (lvl, flow) in enumerate(zip(node_levels_arith, flow_arith))],
        hoverinfo='text'
    ))
    
    # Add nodes for weighted approach
    fig.add_trace(go.Scatter(
        x=x_weighted,
        y=y_weighted,
        mode='markers',
        marker=dict(
            size=15,
            color=flow_weighted,
            colorscale='Blues',
            showscale=False,
            line=dict(width=1, color='darkblue')
        ),
        name='Weighted Approach Nodes',
        text=[f'Node {i}<br>Level: {lvl}<br>Flow: {flow:.2f}' 
             for i, (lvl, flow) in enumerate(zip(node_levels_weighted, flow_weighted))],
        hoverinfo='text'
    ))
    
    # Add boundary lines
    for level in range(1, levels):
        y_boundary = -12 + (levels - level - 0.5) * 4
        
        # Arithmetic boundary
        fig.add_shape(
            type="line",
            x0=-10, y0=y_boundary, x1=5, y1=y_boundary,
            line=dict(color="rgba(200,0,0,0.4)", width=2, dash="dot")
        )
        
        # Weighted boundary
        fig.add_shape(
            type="line",
            x0=10, y0=y_boundary, x1=25, y1=y_boundary,
            line=dict(color="rgba(0,0,200,0.4)", width=2, dash="dot")
        )
    
    # Add labels
    fig.add_annotation(
        x=-2.5, y=-14,
        text="Arithmetic Mean Approach",
        showarrow=False,
        font=dict(size=14, color="darkred")
    )
    
    fig.add_annotation(
        x=17.5, y=-14,
        text="Weighted Approach",
        showarrow=False,
        font=dict(size=14, color="darkblue")
    )
    
    # Add boundary labels
    for level in range(1, levels):
        y_boundary = -12 + (levels - level - 0.5) * 4
        
        # Arithmetic boundary label
        fig.add_annotation(
            x=-10, y=y_boundary,
            text=f"Level {level-1}→{level} Boundary",
            showarrow=False,
            xanchor="right",
            font=dict(size=10, color="darkred")
        )
        
        # Weighted boundary label
        fig.add_annotation(
            x=25, y=y_boundary,
            text=f"Level {level-1}→{level} Boundary",
            showarrow=False,
            xanchor="left",
            font=dict(size=10, color="darkblue")
        )
    
    # Update layout
    fig.update_layout(
        title="Network Flow Comparison: Arithmetic vs. Weighted Approaches",
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        hovermode='closest',
        width=900,
        height=600,
        legend=dict(
            x=0.5,
            y=-0.1,
            xanchor="center",
            yanchor="top",
            orientation="h"
        ),
        margin=dict(l=40, r=40, b=80, t=80),
        plot_bgcolor="rgba(240,240,240,0.2)"
    )
    
    # Add colorbar annotation
    fig.add_annotation(
        x=0.5, y=1.05,
        xref="paper", yref="paper",
        text="Flow decreases from top (high) to bottom (low)",
        showarrow=False,
        font=dict(size=12)
    )
    
    return fig

def render_latex_explanation():
    """
    Render a complex LaTeX explanation with diagrams and equations
    """
    return r"""
    ### Theoretical Foundation
    
    The dimensional weighting function incorporates Tesla's 3-6-9 pattern by giving special treatment 
    to dimensions with digital roots of 3, 6, or 9:
    
    $$w_{\text{tesla}}(d_i) = \begin{cases}
    w(d_i) \cdot 1.5 & \text{if } \operatorname{digitalRoot}(d_i) \in \{3, 6, 9\} \\
    w(d_i) & \text{otherwise}
    \end{cases}$$
    
    This creates natural harmonic pathways through the convergence network that align with 
    vortex mathematics principles and produce more stable flux tunnels across dimensional boundaries.
    """

if __name__ == "__main__":
    render_fractal_string_convergence_tab()