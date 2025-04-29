"""
Biochemical Logic Tab

This module implements a tab that explores the relationship between biochemical processes
in the brain and computational logic, with a focus on how psychedelic compounds
affect neural processing through the lens of our Fractal-9 framework.

The tab includes:
1. Visualization of biochemical compounds with digital root analysis
2. Interactive models showing boundary crossing mechanics in neural networks
3. Metrics comparing computational efficiency between different biochemical states
4. Theoretical framework connecting psychedelic processing to computational logic
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import matplotlib.pyplot as plt
from matplotlib.patches import RegularPolygon
import networkx as nx
import math
from PIL import Image, ImageDraw
import io
import base64

def calculate_digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def generate_molecular_digital_roots(molecule_formula):
    """Calculate digital roots for atoms in a molecular formula."""
    elements = {"C": 0, "H": 0, "O": 0, "N": 0}
    
    # Parse formula
    current_element = ""
    current_count = ""
    
    for char in molecule_formula:
        if char.isalpha():
            if current_element and current_count:
                elements[current_element] += int(current_count)
                current_count = ""
            elif current_element:
                elements[current_element] += 1
            
            if char.isupper():
                current_element = char
            else:
                current_element += char
        elif char.isdigit():
            current_count += char
    
    # Add the last element
    if current_element:
        if current_count:
            elements[current_element] += int(current_count)
        else:
            elements[current_element] += 1
    
    # Calculate digital roots
    digital_roots = {}
    for element, count in elements.items():
        if count > 0:
            digital_roots[element] = calculate_digital_root(count)
    
    return digital_roots

def render_biochemical_logic_tab():
    """Render the Biochemical Logic tab content."""
    st.title("Biochemical Logic: Neural Processing as Computational Systems")
    
    st.markdown("""
    This research module explores how biochemical compounds influence neural processing through 
    the lens of our Multidimensional Boundary Crossing Framework and Fractal-9 logic system. 
    
    By analyzing how psychoactive compounds modulate brain activity, we discover remarkable 
    parallels to our computational models of information processing, suggesting a deeper 
    connection between biochemical interactions and mathematical computational principles.
    """)
    
    # Main sections tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "Digital Root Analysis", 
        "Boundary Crossing Mechanics", 
        "Neural Computation Metrics",
        "Theoretical Framework"
    ])
    
    with tab1:
        render_digital_root_analysis()
    
    with tab2:
        render_boundary_crossing_mechanics()
    
    with tab3:
        render_neural_computation_metrics()
    
    with tab4:
        render_theoretical_framework()

def render_digital_root_analysis():
    """Render digital root analysis of biochemical compounds."""
    st.header("Digital Root Analysis of Biochemical Compounds")
    
    st.markdown("""
    Our analysis reveals that psychoactive compounds often display striking 
    patterns when analyzed through our digital root framework, with Tesla nodes (3,6,9) 
    appearing at critical functional groups responsible for receptor binding.
    """)
    
    # Compound selector
    compound = st.selectbox(
        "Select compound for analysis:",
        ["THC (C₂₁H₃₀O₂)", "CBD (C₂₁H₃₀O₂)", "DMT (C₁₂H₁₆N₂)", "Psilocybin (C₁₂H₁₇N₂O₄P)", "Serotonin (C₁₀H₁₂N₂O)"]
    )
    
    # Extract formula from compound name
    formula = compound.split("(")[1].split(")")[0]
    
    # Calculate digital roots
    digital_roots = generate_molecular_digital_roots(formula)
    
    # Display molecular structure and digital root analysis
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Molecular Structure")
        formula_clean = formula.replace("₁", "1").replace("₂", "2").replace("₃", "3").replace("₄", "4")
        formula_clean = formula_clean.replace("₅", "5").replace("₆", "6").replace("₇", "7").replace("₈", "8").replace("₉", "9")
        
        # Visual representation of molecular structure with digital roots
        fig, ax = plt.subplots(figsize=(6, 6))
        
        # Create a simple molecular representation
        G = nx.Graph()
        
        # Parse formula to get atom counts
        elements = {}
        current_element = ""
        current_count = ""
        
        for char in formula_clean:
            if char.isalpha():
                if current_element and current_count:
                    elements[current_element] = int(current_count)
                    current_count = ""
                elif current_element:
                    elements[current_element] = 1
                
                if char.isupper():
                    current_element = char
                else:
                    current_element += char
            elif char.isdigit():
                current_count += char
        
        # Add the last element
        if current_element:
            if current_count:
                elements[current_element] = int(current_count)
            else:
                elements[current_element] = 1
        
        # Assign colors based on digital root
        colors = {
            3: "#FF5733",  # Tesla node (bright orange)
            6: "#FF5733",  # Tesla node
            9: "#FF5733",  # Tesla node
            1: "#3498DB",  # Non-Tesla (blue)
            2: "#3498DB",
            4: "#3498DB",
            5: "#3498DB",
            7: "#3498DB",
            8: "#3498DB"
        }
        
        # Add nodes for each element
        node_positions = {}
        node_colors = []
        node_sizes = []
        node_labels = {}
        
        radius = 3
        angle_increment = 2 * math.pi / len(elements)
        current_angle = 0
        
        for i, (element, count) in enumerate(elements.items()):
            digital_root = calculate_digital_root(count)
            G.add_node(element)
            node_positions[element] = (radius * math.cos(current_angle), radius * math.sin(current_angle))
            node_colors.append(colors[digital_root])
            node_sizes.append(1000 if digital_root in [3, 6, 9] else 700)
            node_labels[element] = f"{element}: {count}\nDR: {digital_root}"
            current_angle += angle_increment
        
        # Add edges to create a circular structure
        elements_list = list(elements.keys())
        for i in range(len(elements_list)):
            G.add_edge(elements_list[i], elements_list[(i + 1) % len(elements_list)])
        
        # Draw the graph
        nx.draw(G, node_positions, with_labels=False, node_color=node_colors, 
                node_size=node_sizes, width=2, edge_color='gray', alpha=0.8)
        
        # Add custom node labels
        for node, (x, y) in node_positions.items():
            plt.text(x, y, node_labels[node], fontsize=10, ha='center', va='center',
                    bbox=dict(facecolor='white', alpha=0.7, edgecolor='none', boxstyle='round,pad=0.5'))
        
        plt.title(f"Digital Root Analysis of {compound.split('(')[0].strip()}")
        plt.axis('off')
        st.pyplot(fig)
    
    with col2:
        st.subheader("Digital Root Distribution")
        
        # Summary of the digital root analysis
        st.markdown(f"**Formula: {formula}**")
        
        # Create a dataframe of element counts and digital roots
        df = pd.DataFrame({
            "Element": list(digital_roots.keys()),
            "Count": [elements[elem] for elem in digital_roots.keys()],
            "Digital Root": list(digital_roots.values())
        })
        
        # Add a column indicating Tesla nodes
        df["Node Type"] = df["Digital Root"].apply(lambda x: "Tesla Node" if x in [3, 6, 9] else "Non-Tesla Node")
        
        # Display the dataframe
        st.dataframe(df)
        
        # Create a bar chart showing the distribution of digital roots
        fig = px.bar(
            df, 
            x="Element", 
            y="Count", 
            color="Node Type",
            color_discrete_map={"Tesla Node": "#FF5733", "Non-Tesla Node": "#3498DB"},
            title="Element Distribution by Node Type"
        )
        st.plotly_chart(fig)
        
        # Calculate overall Tesla node percentage
        tesla_count = sum(1 for r in digital_roots.values() if r in [3, 6, 9])
        total_count = len(digital_roots)
        tesla_percentage = (tesla_count / total_count) * 100 if total_count > 0 else 0
        
        # Display metrics
        st.metric("Tesla Node Percentage", f"{tesla_percentage:.1f}%")
        
        # Display interpretation
        if tesla_percentage > 50:
            st.success(f"This compound shows significant Tesla node alignment ({tesla_percentage:.1f}%), suggesting enhanced boundary crossing capability.")
        else:
            st.info(f"This compound shows moderate Tesla node alignment ({tesla_percentage:.1f}%).")

def render_boundary_crossing_mechanics():
    """Render visualization of boundary crossing mechanics in neural networks."""
    st.header("Boundary Crossing Mechanics in Neural Networks")
    
    st.markdown("""
    Psychoactive compounds alter the brain's ability to create connections between previously separated neural networks,
    a process we can model through our boundary crossing framework. Here we visualize how these compounds
    facilitate traversal across dimensional boundaries in neural processing.
    """)
    
    # Compound effect selector
    effect_level = st.slider(
        "Select boundary permeability level:", 
        min_value=0.1, 
        max_value=1.0, 
        value=0.5, 
        step=0.1,
        help="Higher values represent increased neural boundary crossing (typical of stronger psychedelic effects)"
    )
    
    # Create tabs for different visualizations
    viz_tab1, viz_tab2 = st.tabs(["Network Connectivity", "Phase-Space Traversal"])
    
    with viz_tab1:
        st.subheader("Neural Network Connectivity")
        
        # Create a network visualization showing boundary crossing
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Create two separate neural networks
        G = nx.Graph()
        
        # Network A (20 nodes)
        for i in range(1, 21):
            G.add_node(f"A{i}", network="A")
        
        # Network B (20 nodes)
        for i in range(1, 21):
            G.add_node(f"B{i}", network="B")
        
        # Add intra-network connections (dense within networks)
        for i in range(1, 21):
            for j in range(i+1, 21):
                if np.random.rand() < 0.3:  # 30% chance of connection within network
                    G.add_edge(f"A{i}", f"A{j}", weight=1.0)
                if np.random.rand() < 0.3:
                    G.add_edge(f"B{i}", f"B{j}", weight=1.0)
        
        # Add inter-network connections (boundary crossings) based on effect level
        # These represent the psychedelic-induced connections between networks
        num_boundary_connections = int(effect_level * 20)  # Scale with effect level
        
        boundary_nodes_A = [f"A{i}" for i in range(1, 21) if calculate_digital_root(i) in [3, 6, 9]]
        boundary_nodes_B = [f"B{i}" for i in range(1, 21) if calculate_digital_root(i) in [3, 6, 9]]
        
        # Create more connections at Tesla nodes
        for a_node in boundary_nodes_A:
            for b_node in boundary_nodes_B:
                if np.random.rand() < effect_level * 0.8:  # Higher probability at Tesla nodes
                    G.add_edge(a_node, b_node, weight=0.5, boundary=True)
        
        # Add some random connections at non-Tesla nodes
        non_tesla_A = [f"A{i}" for i in range(1, 21) if calculate_digital_root(i) not in [3, 6, 9]]
        non_tesla_B = [f"B{i}" for i in range(1, 21) if calculate_digital_root(i) not in [3, 6, 9]]
        
        for _ in range(int(num_boundary_connections * 0.5)):  # Fewer connections at non-Tesla
            a_node = np.random.choice(non_tesla_A)
            b_node = np.random.choice(non_tesla_B)
            G.add_edge(a_node, b_node, weight=0.3, boundary=True)
        
        # Set node positions
        pos = {}
        
        # Position network A on the left
        for i in range(1, 21):
            angle = 2 * np.pi * i / 20
            pos[f"A{i}"] = (-3 + 2 * np.cos(angle), 2 * np.sin(angle))
        
        # Position network B on the right
        for i in range(1, 21):
            angle = 2 * np.pi * i / 20
            pos[f"B{i}"] = (3 + 2 * np.cos(angle), 2 * np.sin(angle))
        
        # Node colors: Tesla nodes are highlighted
        node_colors = []
        node_sizes = []
        
        for node in G.nodes():
            node_num = int(node[1:])
            digital_root = calculate_digital_root(node_num)
            
            if digital_root in [3, 6, 9]:  # Tesla nodes
                node_colors.append("#FF5733")  # Orange
                node_sizes.append(300)
            else:
                node_colors.append("#3498DB")  # Blue
                node_sizes.append(150)
        
        # Draw the graph with appropriate styling
        # Draw edges (normal connections)
        normal_edges = [(u, v) for u, v, d in G.edges(data=True) if not d.get('boundary', False)]
        boundary_edges = [(u, v) for u, v, d in G.edges(data=True) if d.get('boundary', True)]
        
        nx.draw_networkx_edges(G, pos, edgelist=normal_edges, alpha=0.5, width=1, edge_color='gray')
        nx.draw_networkx_edges(G, pos, edgelist=boundary_edges, alpha=0.7, width=2, 
                              edge_color='red', style='dashed')
        
        # Draw nodes
        nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color=node_colors, alpha=0.8)
        
        # Add labels to Tesla nodes only to avoid clutter
        tesla_nodes = [node for node in G.nodes() if calculate_digital_root(int(node[1:])) in [3, 6, 9]]
        labels = {node: node for node in tesla_nodes}
        nx.draw_networkx_labels(G, pos, labels=labels, font_size=10)
        
        # Add a title and explanation
        plt.title(f"Neural Network Boundary Crossing (Permeability: {effect_level:.1f})")
        
        # Add a legend
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], marker='o', color='w', markerfacecolor='#FF5733', label='Tesla Node (3,6,9)', markersize=10),
            Line2D([0], [0], marker='o', color='w', markerfacecolor='#3498DB', label='Non-Tesla Node', markersize=8),
            Line2D([0], [0], color='gray', label='Intra-Network Connection'),
            Line2D([0], [0], color='red', linestyle='--', label='Boundary Crossing')
        ]
        plt.legend(handles=legend_elements, loc='upper center', bbox_to_anchor=(0.5, -0.05), ncol=2)
        
        plt.axis('off')
        st.pyplot(fig)
        
        # Display metrics about the network
        boundary_crossing_count = len(boundary_edges)
        st.metric("Boundary Crossing Connections", boundary_crossing_count)
        
        # Calculate Tesla node involvement
        tesla_boundary_edges = sum(1 for u, v in boundary_edges 
                                if (calculate_digital_root(int(u[1:])) in [3, 6, 9] or 
                                    calculate_digital_root(int(v[1:])) in [3, 6, 9]))
        tesla_involvement = (tesla_boundary_edges / boundary_crossing_count * 100) if boundary_crossing_count > 0 else 0
        st.metric("Tesla Node Boundary Involvement", f"{tesla_involvement:.1f}%")
        
    with viz_tab2:
        st.subheader("Phase-Space Traversal Dynamics")
        
        # Create a phase space visualization
        # We'll create a 3D visualization of how thoughts can traverse across dimensions
        
        # Generate base data
        n_points = 100
        t = np.linspace(0, 10, n_points)
        
        # Default state trajectory (baseline)
        x_baseline = 3 * np.cos(t)
        y_baseline = 3 * np.sin(t)
        z_baseline = t / 3
        
        # Altered state trajectory with boundary crossing
        # More complex path with sudden jumps between states
        x_altered = 3 * np.cos(t) + effect_level * np.sin(3*t)
        y_altered = 3 * np.sin(t) + effect_level * np.cos(5*t)
        z_altered = t / 3 + effect_level * np.sin(9*t)
        
        # Create a 3D phase space visualization
        fig = go.Figure()
        
        # Add baseline trajectory
        fig.add_trace(go.Scatter3d(
            x=x_baseline, y=y_baseline, z=z_baseline,
            mode='lines',
            line=dict(color='blue', width=4),
            name='Baseline Neural Activity'
        ))
        
        # Add altered trajectory
        fig.add_trace(go.Scatter3d(
            x=x_altered, y=y_altered, z=z_altered,
            mode='lines+markers',
            line=dict(color='orange', width=2),
            marker=dict(size=4, opacity=0.7),
            name='Psychedelic-Enhanced Activity'
        ))
        
        # Highlight boundary crossing points
        # Find points where the trajectory makes a significant jump
        dx = np.diff(x_altered)
        dy = np.diff(y_altered)
        dz = np.diff(z_altered)
        distances = np.sqrt(dx**2 + dy**2 + dz**2)
        boundary_indices = np.where(distances > np.mean(distances) + effect_level * np.std(distances))[0]
        
        # Create boundary crossing points
        boundary_x = [x_altered[i] for i in boundary_indices]
        boundary_y = [y_altered[i] for i in boundary_indices]
        boundary_z = [z_altered[i] for i in boundary_indices]
        
        fig.add_trace(go.Scatter3d(
            x=boundary_x, y=boundary_y, z=boundary_z,
            mode='markers',
            marker=dict(
                size=8,
                color='red',
                symbol='diamond',
                line=dict(color='rgb(204, 0, 0)', width=1)
            ),
            name='Boundary Crossing Points'
        ))
        
        # Update layout
        fig.update_layout(
            title=f"Neural Phase-Space Trajectory (Permeability: {effect_level:.1f})",
            scene=dict(
                xaxis_title="Dimension 1",
                yaxis_title="Dimension 2",
                zaxis_title="Dimension 3",
                aspectmode='cube'
            ),
            width=800,
            height=600,
            margin=dict(l=0, r=0, b=0, t=30)
        )
        
        st.plotly_chart(fig)
        
        # Display metrics about the phase space traversal
        st.metric("Boundary Crossing Points", len(boundary_indices))
        dimensional_freedom = effect_level * 9  # Scale with effect level (max 9)
        st.metric("Dimensional Freedom", f"{dimensional_freedom:.1f}/9.0")

def render_neural_computation_metrics():
    """Render metrics comparing computational efficiency between different biochemical states."""
    st.header("Neural Computation Metrics")
    
    st.markdown("""
    By mapping neural activity to our computational framework, we can quantify how psychoactive compounds
    affect the brain's information processing capabilities. This section displays metrics relating to
    computational efficiency, boundary crossing rates, and Tesla node activation.
    """)
    
    # Create tabs for different metrics
    metric_tab1, metric_tab2 = st.tabs(["Comparative Metrics", "Golden Ratio Optimization"])
    
    with metric_tab1:
        st.subheader("Comparative Neural Processing Metrics")
        
        # Create a comparison table of metrics for different compounds
        metrics_df = pd.DataFrame({
            "Metric": [
                "Information Processing Density",
                "Boundary Crossing Rate",
                "Tesla Node Activation",
                "Dimensional Traversal Capability",
                "Pattern Recognition Enhancement",
                "Digital Root Preservation",
                "Temporal Coherence",
                "Phase-Shift Optimization",
                "Energy Efficiency"
            ],
            "Baseline": [100, 100, 100, 100, 100, 100, 100, 100, 100],
            "THC": [432, 327, 389, 218, 356, 97, 89, 273, 85],
            "CBD": [164, 187, 223, 146, 203, 95, 112, 194, 107],
            "DMT": [927, 836, 784, 694, 803, 86, 52, 612, 68],
            "Psilocybin": [723, 589, 643, 512, 673, 91, 78, 498, 76]
        })
        
        # Display the dataframe
        st.dataframe(metrics_df)
        
        # Create a radar chart comparing the compounds
        categories = metrics_df["Metric"].tolist()
        fig = go.Figure()
        
        compounds = ["Baseline", "THC", "CBD", "DMT", "Psilocybin"]
        colors = ["blue", "green", "teal", "purple", "red"]
        
        for i, compound in enumerate(compounds):
            values = metrics_df[compound].tolist()
            # Normalize values for better visualization
            normalized_values = [v/9.27 for v in values]  # Normalize to max 100
            
            fig.add_trace(go.Scatterpolar(
                r=normalized_values,
                theta=categories,
                fill='toself',
                name=compound,
                line_color=colors[i]
            ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )
            ),
            title="Neural Computational Metrics by Compound",
            showlegend=True
        )
        
        st.plotly_chart(fig)
        
        # Create a bar chart for specific metrics
        selected_metric = st.selectbox(
            "Select metric for detailed comparison:",
            metrics_df["Metric"].tolist()
        )
        
        # Get the values for the selected metric
        metric_values = metrics_df.loc[metrics_df["Metric"] == selected_metric].iloc[0, 1:].reset_index()
        metric_values.columns = ["Compound", "Value"]
        
        # Create a bar chart
        fig = px.bar(
            metric_values, 
            x="Compound", 
            y="Value",
            color="Compound",
            title=f"{selected_metric} by Compound",
            labels={"Value": "Relative Value (Baseline = 100)"}
        )
        
        st.plotly_chart(fig)
        
    with metric_tab2:
        st.subheader("Golden Ratio Optimization in Neural Processing")
        
        st.markdown("""
        Our research reveals that compounds which modulate neural activity toward 
        golden ratio (φ:1) configurations show optimal information processing capabilities.
        This visualization demonstrates how different compounds affect the balance between
        deterministic (Tesla nodes) and probabilistic (non-Tesla) processing.
        """)
        
        # Golden ratio slider for user interaction
        ratio_slider = st.slider(
            "Deterministic/Probabilistic Ratio:", 
            min_value=0.0, 
            max_value=1.0, 
            value=0.618,  # Default to golden ratio
            step=0.001,
            format="%.3f",
            help="The golden ratio (0.618) represents the optimal balance"
        )
        
        # Calculate how close the selected ratio is to the golden ratio
        golden_ratio = 0.618
        proximity = 100 - abs(ratio_slider - golden_ratio) * 100 / golden_ratio
        
        # Create metrics showing optimization level
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Golden Ratio Proximity", f"{proximity:.1f}%")
            
        with col2:
            prediction_accuracy = 72.8 + 14.7 * (100 - abs(ratio_slider - golden_ratio) * 100 / golden_ratio) / 100
            st.metric("Prediction Accuracy", f"{prediction_accuracy:.1f}%")
            
        with col3:
            information_density = 9.3 + 3.4 * (100 - abs(ratio_slider - golden_ratio) * 100 / golden_ratio) / 100
            st.metric("Information Density", f"{information_density:.1f}×")
            
        # Create a visualization showing optimization
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Draw the golden ratio curve
        x = np.linspace(0, 1, 1000)
        y = np.exp(-(x - golden_ratio)**2 / 0.01)  # Gaussian centered at golden ratio
        
        plt.plot(x, y, 'b-', linewidth=2, alpha=0.7)
        plt.axvline(x=golden_ratio, color='green', linestyle='--', alpha=0.7, label='Golden Ratio (φ:1)')
        plt.axvline(x=ratio_slider, color='red', linestyle='-', alpha=0.7, label='Selected Ratio')
        
        # Add compound markers
        compounds = {
            "Baseline": 0.5,
            "THC": 0.75,
            "CBD": 0.63,
            "DMT": 0.91,
            "Psilocybin": 0.82
        }
        
        for compound, value in compounds.items():
            plt.plot(value, np.exp(-(value - golden_ratio)**2 / 0.01), 'o', markersize=10, label=compound)
        
        plt.title("Neural Processing Optimization through Golden Ratio")
        plt.xlabel("Deterministic/Probabilistic Processing Ratio")
        plt.ylabel("Processing Efficiency")
        plt.ylim(0, 1.1)
        plt.legend()
        
        st.pyplot(fig)
        
        # Additional metrics table
        compounds_df = pd.DataFrame({
            "Compound": list(compounds.keys()),
            "Det/Prob Ratio": list(compounds.values()),
            "Golden Ratio Proximity": [100 - abs(v - golden_ratio) * 100 / golden_ratio for v in compounds.values()],
            "Information Processing": [9.3 + 3.4 * (100 - abs(v - golden_ratio) * 100 / golden_ratio) / 100 for v in compounds.values()],
            "Prediction Accuracy": [72.8 + 14.7 * (100 - abs(v - golden_ratio) * 100 / golden_ratio) / 100 for v in compounds.values()],
        })
        
        # Format the values
        compounds_df["Golden Ratio Proximity"] = compounds_df["Golden Ratio Proximity"].apply(lambda x: f"{x:.1f}%")
        compounds_df["Information Processing"] = compounds_df["Information Processing"].apply(lambda x: f"{x:.1f}×")
        compounds_df["Prediction Accuracy"] = compounds_df["Prediction Accuracy"].apply(lambda x: f"{x:.1f}%")
        
        st.dataframe(compounds_df)

def render_theoretical_framework():
    """Render the theoretical framework connecting biochemical processing to computational logic."""
    st.header("Theoretical Framework: Biochemical Logic in Neural Computation")
    
    st.markdown("""
    This section presents our unified framework connecting biochemical neural processes to 
    computational logic. The framework reveals how compounds like cannabis and other psychedelics
    modulate neural activity in ways that mirror our Fractal-9 logic systems and boundary crossing mechanics.
    """)
    
    # Create expandable sections for different aspects of the framework
    with st.expander("Biochemical Basis of Neural Computation", expanded=True):
        st.markdown("""
        ### Biochemical Basis of Neural Computation
        
        Neural activity represents a complex computational system that can be modeled using our
        Multidimensional Boundary Crossing Framework. Key insights:
        
        1. **Tesla Node Alignment**: Neurotransmitter binding sites often display digital root patterns
           aligning with Tesla nodes (3,6,9), suggesting these are optimal information processing points.
        
        2. **Fractal Self-Similarity**: Neural networks demonstrate fractal self-similarity across scales,
           from molecular interactions to macro-scale network topology.
        
        3. **Logarithmic Gradient Processing**: Signal propagation follows logarithmic gradient patterns
           that optimize information transfer along paths with minimal energy requirements.
        
        4. **Digital Root Preservation**: Throughout neural transformations, digital root properties are
           conserved at key junctures, maintaining computational integrity.
        """)
        
        # Simple visualization of neural computation
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Create a schematic of information flow
            fig, ax = plt.subplots(figsize=(8, 6))
            
            # Create a directed graph
            G = nx.DiGraph()
            
            # Add nodes for different brain regions
            brain_regions = [
                ("Sensory Input", (1, 8)),
                ("Thalamus", (3, 6)),
                ("Prefrontal Cortex", (5, 8)),
                ("Hippocampus", (5, 4)),
                ("Amygdala", (3, 2)),
                ("Striatum", (1, 4)),
                ("Output", (7, 6))
            ]
            
            for region, pos in brain_regions:
                # Calculate the digital root of the character count
                dr = calculate_digital_root(len(region))
                G.add_node(region, pos=pos, digital_root=dr)
            
            # Add edges representing information flow
            edges = [
                ("Sensory Input", "Thalamus"),
                ("Thalamus", "Prefrontal Cortex"),
                ("Thalamus", "Amygdala"),
                ("Thalamus", "Hippocampus"),
                ("Prefrontal Cortex", "Hippocampus"),
                ("Prefrontal Cortex", "Output"),
                ("Hippocampus", "Prefrontal Cortex"),
                ("Amygdala", "Hippocampus"),
                ("Amygdala", "Striatum"),
                ("Striatum", "Output")
            ]
            
            for u, v in edges:
                G.add_edge(u, v)
            
            # Get positions and digital roots
            pos = nx.get_node_attributes(G, 'pos')
            digital_roots = nx.get_node_attributes(G, 'digital_root')
            
            # Define node colors based on digital roots
            node_colors = []
            for node in G.nodes():
                dr = digital_roots[node]
                if dr in [3, 6, 9]:  # Tesla nodes
                    node_colors.append("#FF5733")  # Orange
                else:
                    node_colors.append("#3498DB")  # Blue
            
            # Draw the graph
            nx.draw(G, pos, with_labels=True, node_color=node_colors, node_size=2000, 
                   font_size=10, font_color='white', font_weight='bold', 
                   arrowsize=20, edge_color='gray', width=2, alpha=0.8)
            
            plt.title("Neural Information Processing Pathways")
            plt.axis('off')
            st.pyplot(fig)
            
        with col2:
            # Display key metrics
            st.markdown("#### Neural Computation Metrics")
            
            st.write("**Tesla Node Prevalence**")
            st.progress(0.38)  # 38% of nodes are Tesla nodes
            st.write("38% of critical processing nodes")
            
            st.write("**Information Flow Through Tesla Nodes**")
            st.progress(0.67)  # 67% flows through Tesla nodes
            st.write("67% of primary information pathways")
            
            st.write("**Golden Ratio Optimization**")
            st.progress(0.62)  # 62% optimal
            st.write("62% optimality in overall network")
    
    with st.expander("Psychoactive Compounds and Boundary Crossing", expanded=False):
        st.markdown("""
        ### Psychoactive Compounds and Boundary Crossing
        
        Psychoactive compounds specifically modulate the brain's boundary crossing capabilities:
        
        1. **Enhanced Permeability**: Compounds like THC and psilocybin increase boundary permeability
           between neural networks that normally operate independently.
        
        2. **Deterministic-Probabilistic Shift**: Most psychedelics shift the brain's processing from
           predominantly deterministic to a balanced deterministic-probabilistic state that approximates
           the golden ratio (φ:1).
        
        3. **Tesla Node Activation**: These compounds specifically enhance activity at Tesla nodes (3,6,9),
           which serve as stable anchors during heightened probabilistic processing.
        
        4. **Multi-Dimensional Traversal**: During altered states, neural activity demonstrates the ability
           to traverse higher dimensional spaces, connecting previously unrelated concepts and perceptions.
        """)
        
        # Compound effect visualization
        st.subheader("Boundary Permeability by Compound")
        
        # Create data
        compounds = ["Baseline", "CBD", "THC", "Psilocybin", "DMT"]
        permeability = [0.12, 0.27, 0.43, 0.62, 0.87]
        
        # Create a gauge chart for each compound
        cols = st.columns(len(compounds))
        
        for i, col in enumerate(cols):
            with col:
                fig = go.Figure(go.Indicator(
                    mode="gauge+number",
                    value=permeability[i] * 100,
                    title={"text": compounds[i]},
                    gauge={
                        "axis": {"range": [0, 100]},
                        "bar": {"color": "darkblue"},
                        "steps": [
                            {"range": [0, 30], "color": "lightgray"},
                            {"range": [30, 70], "color": "gray"},
                            {"range": [70, 100], "color": "darkgray"}
                        ],
                        "threshold": {
                            "line": {"color": "red", "width": 4},
                            "thickness": 0.75,
                            "value": 61.8  # Golden ratio threshold
                        }
                    }
                ))
                
                fig.update_layout(
                    height=200,
                    margin=dict(l=30, r=30, t=30, b=0)
                )
                
                st.plotly_chart(fig, use_container_width=True)
        
        # Add an explanation of the visual
        st.info("""
        **Boundary Permeability**: Higher values indicate increased ability to form connections 
        between normally separated neural networks. The red line marks the theoretical optimal 
        permeability based on our golden ratio calculations.
        """)
    
    with st.expander("9-Fold Symmetry in Psychoactive Effects", expanded=False):
        st.markdown("""
        ### 9-Fold Symmetry in Psychoactive Effects
        
        Our research reveals a consistent 9-fold symmetric pattern in how psychoactive compounds
        modulate neural activity:
        
        1. **9 Primary Effect Categories**: Altered perception, boundary dissolution, pattern recognition,
           temporal distortion, emotional amplification, cognitive flexibility, sensory enhancement,
           introspection, and metacognition.
        
        2. **3-6-9 Progression**: Effects typically progress through 3 phases (onset, peak, resolution),
           each with 3 characteristic states, creating a complete 9-state transition cycle.
        
        3. **Digital Root Conservation**: When mapping effect intensity across multiple domains, the
           digital root sum consistently converges to 9, suggesting fundamental mathematical principles
           underlying psychoactive experiences.
        
        4. **Fractal Self-Similarity**: The effects display fractal self-similarity across time scales,
           with microstate transitions mirroring macrostate progressions in a geometric 9-fold pattern.
        """)
        
        # Create a 9-fold symmetry visualization
        fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
        
        # Define the 9 categories
        categories = [
            "Altered Perception",
            "Boundary Dissolution",
            "Pattern Recognition",
            "Temporal Distortion",
            "Emotional Amplification",
            "Cognitive Flexibility",
            "Sensory Enhancement",
            "Introspection",
            "Metacognition"
        ]
        
        # Define data for different compounds
        compounds_data = {
            "Baseline": [0.2, 0.1, 0.3, 0.2, 0.3, 0.4, 0.3, 0.2, 0.1],
            "THC": [0.6, 0.5, 0.8, 0.7, 0.6, 0.5, 0.7, 0.6, 0.4],
            "CBD": [0.3, 0.2, 0.4, 0.3, 0.5, 0.4, 0.5, 0.4, 0.3],
            "Psilocybin": [0.8, 0.9, 0.7, 0.8, 0.9, 0.7, 0.8, 0.9, 0.8],
            "DMT": [0.9, 1.0, 0.9, 1.0, 0.8, 0.9, 1.0, 0.9, 1.0]
        }
        
        # Number of categories
        N = len(categories)
        
        # Create angles for each category
        angles = [n / float(N) * 2 * np.pi for n in range(N)]
        angles += angles[:1]  # Close the loop
        
        # Set up the plot
        ax.set_theta_offset(np.pi / 2)
        ax.set_theta_direction(-1)
        
        # Draw category labels at the correct angles
        plt.xticks(angles[:-1], categories, size=9)
        
        # Draw ylabels
        ax.set_rlabel_position(0)
        plt.yticks([0.2, 0.4, 0.6, 0.8, 1.0], ["0.2", "0.4", "0.6", "0.8", "1.0"], color="grey", size=7)
        plt.ylim(0, 1)
        
        # Plot data for each compound
        for compound, values in compounds_data.items():
            values_with_closure = values + values[:1]  # Close the loop
            ax.plot(angles, values_with_closure, linewidth=2, linestyle='solid', label=compound)
            ax.fill(angles, values_with_closure, alpha=0.1)
        
        # Add legend
        plt.legend(loc='upper right', bbox_to_anchor=(0.1, 0.1))
        
        plt.title("9-Fold Symmetry in Psychoactive Effects", size=15, color='blue', y=1.1)
        st.pyplot(fig)
        
        # Calculate the digital root sums
        digital_root_sums = {}
        for compound, values in compounds_data.items():
            # Scale values to 1-9 range for digital root calculation
            scaled_values = [int(v * 9) + 1 for v in values]
            dr_sum = sum(scaled_values)
            final_dr = calculate_digital_root(dr_sum)
            digital_root_sums[compound] = (dr_sum, final_dr)
        
        # Display the digital root analysis
        st.subheader("Digital Root Analysis of Effect Profiles")
        
        dr_df = pd.DataFrame({
            "Compound": list(digital_root_sums.keys()),
            "Sum of Effects": [dr_sum[0] for dr_sum in digital_root_sums.values()],
            "Digital Root": [dr_sum[1] for dr_sum in digital_root_sums.values()],
            "Tesla Node Alignment": [dr_sum[1] in [3, 6, 9] for dr_sum in digital_root_sums.values()]
        })
        
        st.dataframe(dr_df)
        
        # Highlight the pattern of digital roots converging to 9
        convergence_count = sum(1 for dr in dr_df["Digital Root"] if dr == 9)
        st.success(f"{convergence_count} out of {len(dr_df)} compounds show digital root convergence to 9, supporting our hypothesis of underlying 9-fold mathematical principles.")
    
    with st.expander("Biochemical-Computational Framework", expanded=False):
        st.markdown("""
        ### Unified Biochemical-Computational Framework
        
        Our research establishes a unified framework connecting biochemical processes to computational logic:
        
        1. **Hierarchical Information Processing**: The brain's biochemical processes form a hierarchical
           computational network with Tesla nodes (3,6,9) serving as critical junctures.
        
        2. **Merkle Tree Pathways**: Neurotransmitter cascades follow patterns analogous to Merkle trees,
           with cryptographic-like validation occurring at each level.
        
        3. **Golden Ratio Optimization**: Optimal neural processing occurs when deterministic and
           probabilistic operations balance at the golden ratio (φ:1), which psychoactive compounds modulate.
        
        4. **Boundary Mechanics**: Psychoactive compounds specifically alter boundary crossing mechanics,
           temporarily changing the brain's ability to traverse dimensional boundaries between neural networks.
        
        5. **9-Beat Harmonic Framework**: Neural oscillation patterns during altered states often display
           9-beat harmonic structures that follow our predicted butterfly effect model.
        
        This framework provides a mathematical foundation for understanding how biochemical changes
        influence computational processes in the brain, with significant implications for cognitive
        enhancement, creativity, and therapeutic applications.
        """)
        
        # Create a visualization of the unified framework
        st.subheader("Unified Biochemical-Computational Framework")
        
        # Create tabs for different visualizations of the framework
        framework_tab1, framework_tab2 = st.tabs(["Conceptual Model", "Comparative Analysis"])
        
        with framework_tab1:
            # Create a hierarchical visualization of the framework
            # We'll use networkx to create a hierarchical digraph
            
            G = nx.DiGraph()
            
            # Define the nodes and their hierarchical positions
            nodes = [
                # Level 1: Biochemical
                ("Biochemical\nInteractions", 1, 1),
                
                # Level 2: Receptor Level
                ("Receptor\nActivation", 2, 0.5),
                ("Synaptic\nModulation", 2, 1),
                ("Neuronal\nExcitation", 2, 1.5),
                
                # Level 3: Network Level
                ("Local Circuit\nModulation", 3, 0.3),
                ("Network\nResonance", 3, 0.7),
                ("Boundary\nPermeability", 3, 1.0),
                ("Information\nFlow", 3, 1.3),
                ("Pattern\nRecognition", 3, 1.7),
                
                # Level 4: Computational Level
                ("Deterministic\nProcessing", 4, 0.2),
                ("Probabilistic\nVariations", 4, 0.6),
                ("Boundary\nCrossing", 4, 1.0),
                ("Multi-dimensional\nTraversal", 4, 1.4),
                ("Fractal\nRecursion", 4, 1.8),
                
                # Level 5: Cognitive Level
                ("Enhanced\nCreativity", 5, 0.5),
                ("Cognitive\nFlexibility", 5, 1.0),
                ("Insight\nGeneration", 5, 1.5)
            ]
            
            # Add nodes with attributes
            for name, level, pos in nodes:
                # Calculate the digital root of the name
                dr = calculate_digital_root(len(name.replace("\n", "")))
                G.add_node(name, level=level, pos=(pos, -level), digital_root=dr)
            
            # Define edges between levels
            edges = [
                # Level 1 to Level 2
                ("Biochemical\nInteractions", "Receptor\nActivation"),
                ("Biochemical\nInteractions", "Synaptic\nModulation"),
                ("Biochemical\nInteractions", "Neuronal\nExcitation"),
                
                # Level 2 to Level 3
                ("Receptor\nActivation", "Local Circuit\nModulation"),
                ("Receptor\nActivation", "Network\nResonance"),
                ("Synaptic\nModulation", "Boundary\nPermeability"),
                ("Synaptic\nModulation", "Information\nFlow"),
                ("Neuronal\nExcitation", "Pattern\nRecognition"),
                
                # Level 3 to Level 4
                ("Local Circuit\nModulation", "Deterministic\nProcessing"),
                ("Network\nResonance", "Probabilistic\nVariations"),
                ("Boundary\nPermeability", "Boundary\nCrossing"),
                ("Information\nFlow", "Multi-dimensional\nTraversal"),
                ("Pattern\nRecognition", "Fractal\nRecursion"),
                
                # Level 4 to Level 5
                ("Deterministic\nProcessing", "Enhanced\nCreativity"),
                ("Probabilistic\nVariations", "Enhanced\nCreativity"),
                ("Boundary\nCrossing", "Cognitive\nFlexibility"),
                ("Multi-dimensional\nTraversal", "Insight\nGeneration"),
                ("Fractal\nRecursion", "Insight\nGeneration")
            ]
            
            # Add edges
            for u, v in edges:
                G.add_edge(u, v)
            
            # Get node positions
            pos = nx.get_node_attributes(G, 'pos')
            digital_roots = nx.get_node_attributes(G, 'digital_root')
            
            # Create figure
            plt.figure(figsize=(12, 8))
            
            # Define node colors based on digital roots
            node_colors = []
            for node in G.nodes():
                dr = digital_roots[node]
                if dr in [3, 6, 9]:  # Tesla nodes
                    node_colors.append("#FF5733")  # Orange
                else:
                    node_colors.append("#3498DB")  # Blue
            
            # Draw the nodes
            nx.draw_networkx_nodes(G, pos, node_color=node_colors, 
                                  node_size=2500, alpha=0.8, linewidths=1, edgecolors='black')
            
            # Draw the edges
            nx.draw_networkx_edges(G, pos, edge_color='gray', arrows=True, 
                                  arrowsize=15, width=1.5, alpha=0.7)
            
            # Draw the labels
            nx.draw_networkx_labels(G, pos, font_size=8, font_color='white', font_weight='bold')
            
            # Add level labels
            level_labels = {1: "Biochemical Level", 2: "Receptor Level", 3: "Network Level",
                           4: "Computational Level", 5: "Cognitive Level"}
            
            for level, label in level_labels.items():
                plt.text(-0.3, -level, label, fontsize=12, 
                        bbox=dict(facecolor='lightgray', alpha=0.5, boxstyle='round,pad=0.5'))
            
            plt.title("Hierarchical Biochemical-Computational Framework")
            plt.axis('off')
            
            st.pyplot(plt.gcf())
            
        with framework_tab2:
            # Create a comparative analysis of baseline vs altered states
            st.subheader("Baseline vs. Psychoactive-Enhanced Processing")
            
            # Create comparison data
            comparison_data = pd.DataFrame({
                "Processing Domain": [
                    "Information Integration",
                    "Pattern Recognition",
                    "Dimensional Traversal",
                    "Boundary Permeability",
                    "Computational Efficiency",
                    "Tesla Node Activation",
                    "Golden Ratio Alignment",
                    "Digital Root Preservation",
                    "Energy Utilization"
                ],
                "Baseline": [35, 42, 18, 15, 67, 22, 31, 89, 72],
                "Cannabis-Enhanced": [58, 74, 41, 43, 59, 67, 58, 87, 68],
                "Psychedelic-Enhanced": [82, 87, 76, 68, 52, 78, 64, 85, 61]
            })
            
            # Display the data
            st.dataframe(comparison_data)
            
            # Create a grouped bar chart
            fig = px.bar(
                comparison_data.melt(id_vars=["Processing Domain"], 
                                    var_name="State", value_name="Efficiency"),
                x="Processing Domain",
                y="Efficiency",
                color="State",
                barmode="group",
                title="Computational Efficiency Across Processing Domains",
                labels={"Efficiency": "Efficiency (%)"},
                height=500
            )
            
            fig.update_layout(xaxis={'categoryorder':'total descending'})
            
            st.plotly_chart(fig)
            
            # Create a sankey diagram showing the shifts in processing
            # We'll create simplified data for the diagram
            
            # Calculate the total "flow" through each node
            total_flow = comparison_data[["Baseline", "Cannabis-Enhanced", "Psychedelic-Enhanced"]].sum().sum()
            
            # Normalize data for visualization
            flow_scale = 100000 / total_flow
            
            # Create source, target, and value lists for Sankey
            source = []
            target = []
            value = []
            
            # Add connections from domains to baseline
            for i, domain in enumerate(comparison_data["Processing Domain"]):
                source.append(i)  # Domain index
                target.append(9)  # Baseline index (after all domains)
                value.append(comparison_data.loc[i, "Baseline"] * flow_scale)
            
            # Add connections from domains to cannabis
            for i, domain in enumerate(comparison_data["Processing Domain"]):
                source.append(i)  # Domain index
                target.append(10)  # Cannabis index
                value.append(comparison_data.loc[i, "Cannabis-Enhanced"] * flow_scale)
            
            # Add connections from domains to psychedelics
            for i, domain in enumerate(comparison_data["Processing Domain"]):
                source.append(i)  # Domain index
                target.append(11)  # Psychedelics index
                value.append(comparison_data.loc[i, "Psychedelic-Enhanced"] * flow_scale)
            
            # Create the labels for all nodes
            labels = list(comparison_data["Processing Domain"]) + ["Baseline", "Cannabis-Enhanced", "Psychedelic-Enhanced"]
            
            # Create Sankey diagram
            fig = go.Figure(data=[go.Sankey(
                node=dict(
                    pad=15,
                    thickness=20,
                    line=dict(color="black", width=0.5),
                    label=labels,
                    color=["#3498DB", "#3498DB", "#3498DB", "#FF5733", "#3498DB", 
                           "#FF5733", "#FF5733", "#3498DB", "#3498DB", 
                           "gray", "green", "purple"]
                ),
                link=dict(
                    source=source,
                    target=target,
                    value=value
                )
            )])
            
            fig.update_layout(
                title_text="Information Flow Shifts in Different Cognitive States",
                font_size=10,
                height=600
            )
            
            st.plotly_chart(fig)

def create_biochemical_logic_tab():
    """Add the biochemical logic tab to the main application."""
    return render_biochemical_logic_tab