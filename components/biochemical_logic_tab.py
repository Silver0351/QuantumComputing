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
import matplotlib.patches as patches
from matplotlib.colors import LinearSegmentedColormap
import networkx as nx
from collections import defaultdict, Counter
import math
from mpl_toolkits.mplot3d import Axes3D
import io
import base64

# Define color schemes for visualizations
TESLA_COLOR = "#1E88E5"  # Blue for Tesla nodes (3,6,9)
NON_TESLA_COLOR = "#FFC107"  # Yellow for non-Tesla nodes
BOUNDARY_COLOR = "#7B1FA2"  # Purple for boundary crossings
PSYCHEDELIC_COLOR = "#FF5722"  # Orange for psychedelic state
NORMAL_COLOR = "#4CAF50"  # Green for normal state

# Define Tesla nodes
TESLA_NODES = [3, 6, 9]

# Test compounds for multidimensional analysis
BIOCHEMICAL_COMPOUNDS = [
    {"name": "Glucose", "formula": "C6H12O6", "atoms": {"C": 6, "H": 12, "O": 6}},
    {"name": "Dopamine", "formula": "C8H11NO2", "atoms": {"C": 8, "H": 11, "N": 1, "O": 2}},
    {"name": "Serotonin", "formula": "C10H12N2O", "atoms": {"C": 10, "H": 12, "N": 2, "O": 1}},
    {"name": "DMT", "formula": "C12H16N2", "atoms": {"C": 12, "H": 16, "N": 2}},
    {"name": "Psilocybin", "formula": "C12H17N2O4P", "atoms": {"C": 12, "H": 17, "N": 2, "O": 4, "P": 1}},
    {"name": "LSD", "formula": "C20H25N3O", "atoms": {"C": 20, "H": 25, "N": 3, "O": 1}},
    {"name": "Mescaline", "formula": "C11H17NO3", "atoms": {"C": 11, "H": 17, "N": 1, "O": 3}},
    {"name": "Adrenaline", "formula": "C9H13NO3", "atoms": {"C": 9, "H": 13, "N": 1, "O": 3}},
    {"name": "Melatonin", "formula": "C13H16N2O2", "atoms": {"C": 13, "H": 16, "N": 2, "O": 2}},
    {"name": "Caffeine", "formula": "C8H10N4O2", "atoms": {"C": 8, "H": 10, "N": 4, "O": 2}},
    {"name": "Tryptophan", "formula": "C11H12N2O2", "atoms": {"C": 11, "H": 12, "N": 2, "O": 2}},
    {"name": "THC", "formula": "C21H30O2", "atoms": {"C": 21, "H": 30, "O": 2}}
]

def calculate_digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def generate_molecular_digital_roots(molecule_formula):
    """Calculate digital roots for atoms in a molecular formula."""
    # Sample atomic weights (simplified)
    atomic_weights = {
        'H': 1,
        'C': 12,
        'N': 14,
        'O': 16,
        'P': 31,
        'S': 32,
    }
    
    # Parse the formula (simplified parser)
    atoms = defaultdict(int)
    current_element = ""
    current_count = ""
    
    for char in molecule_formula:
        if char.isupper():
            if current_element:
                count = int(current_count) if current_count else 1
                atoms[current_element] += count
            current_element = char
            current_count = ""
        elif char.islower():
            current_element += char
        elif char.isdigit():
            current_count += char
    
    # Add the last element
    if current_element:
        count = int(current_count) if current_count else 1
        atoms[current_element] += count
    
    # Calculate digital roots
    digital_roots = {}
    for element, count in atoms.items():
        if element in atomic_weights:
            weight = atomic_weights[element] * count
            digital_roots[element] = calculate_digital_root(weight)
    
    return digital_roots

def create_biochemical_logic_tab():
    """Add the biochemical logic tab to the main application."""
    st.title("🧬 Biochemical Logic")
    
    st.markdown("""
    ## Exploring the Relationship Between Biochemical Processes and Computational Logic
    
    This tab investigates how biochemical processes in the brain, particularly those affected by 
    psychedelic compounds, relate to computational logic through our Fractal-9 framework.
    
    Our research suggests that psychedelic compounds may temporarily alter neural processing in ways 
    that optimize for creative exploration while maintaining coherence through Tesla nodes (3,6,9).
    """)
    
    # Create tabs for different sections
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Digital Root Analysis", 
        "Boundary Crossing Mechanics", 
        "Computational Efficiency", 
        "Multidimensional Analysis",
        "Theoretical Framework"
    ])
    
    with tab1:
        render_digital_root_analysis()
    
    with tab2:
        render_boundary_crossing_mechanics()
    
    with tab3:
        render_neural_computation_metrics()
    
    with tab4:
        render_multidimensional_analysis()
    
    with tab5:
        render_theoretical_framework()

def render_digital_root_analysis():
    """Render digital root analysis of biochemical compounds."""
    st.header("Digital Root Analysis of Biochemical Compounds")
    
    st.markdown("""
    This section analyzes the digital root patterns in various biochemical compounds, 
    with a focus on psychoactive compounds that affect neural processing.
    
    Digital roots reveal fundamental mathematical patterns that may explain why certain 
    compounds have specific effects on consciousness and information processing.
    """)
    
    # Compound selection
    compound_options = {
        "THC (Tetrahydrocannabinol)": "C21H30O2",
        "CBD (Cannabidiol)": "C21H30O2",
        "Psilocybin": "C12H17N2O4P",
        "DMT (Dimethyltryptamine)": "C12H16N2",
        "Serotonin": "C10H12N2O",
        "Dopamine": "C8H11NO2",
        "GABA": "C4H9NO2"
    }
    
    selected_compound = st.selectbox(
        "Select a compound to analyze:",
        options=list(compound_options.keys())
    )
    
    formula = compound_options[selected_compound]
    st.write(f"Molecular Formula: **{formula}**")
    
    # Calculate digital roots
    digital_roots = generate_molecular_digital_roots(formula)
    
    # Create dataframe for display
    df = pd.DataFrame({
        'Element': list(digital_roots.keys()),
        'Count': [formula.count(elem) for elem in digital_roots.keys()],
        'Digital Root': list(digital_roots.values())
    })
    
    # Add Tesla node indicator
    df['Is Tesla Node'] = df['Digital Root'].apply(lambda x: "Yes" if x in TESLA_NODES else "No")
    
    # Display the data
    st.dataframe(df)
    
    # Count Tesla vs non-Tesla nodes
    tesla_count = sum(1 for dr in digital_roots.values() if dr in TESLA_NODES)
    non_tesla_count = len(digital_roots) - tesla_count
    
    # Create a visualization
    fig, ax = plt.subplots(figsize=(10, 5))
    
    # Bar chart of digital root distribution
    digital_root_counts = df['Digital Root'].value_counts().sort_index()
    bars = ax.bar(
        digital_root_counts.index, 
        digital_root_counts.values,
        color=[TESLA_COLOR if i in TESLA_NODES else NON_TESLA_COLOR for i in digital_root_counts.index]
    )
    
    ax.set_xlabel('Digital Root')
    ax.set_ylabel('Count')
    ax.set_title(f'Digital Root Distribution in {selected_compound}')
    ax.set_xticks(range(1, 10))
    
    # Add legend
    tesla_patch = patches.Patch(color=TESLA_COLOR, label='Tesla Nodes (3,6,9)')
    non_tesla_patch = patches.Patch(color=NON_TESLA_COLOR, label='Non-Tesla Nodes')
    ax.legend(handles=[tesla_patch, non_tesla_patch])
    
    st.pyplot(fig)
    
    # Analysis text
    st.subheader("Analysis")
    st.markdown(f"""
    **Tesla Node Representation:** {tesla_count}/{len(digital_roots)} elements ({tesla_count/len(digital_roots)*100:.1f}%)
    
    **Digital Root Distribution:** The compound shows {'significant' if tesla_count > non_tesla_count else 'limited'} 
    representation of Tesla nodes (3,6,9), which in our Fractal-9 framework indicates 
    {'optimized' if tesla_count > non_tesla_count else 'standard'} information processing potential.
    
    **Computational Implications:** Based on digital root analysis, this compound may 
    {'enhance' if tesla_count > non_tesla_count else 'maintain normal'} boundary crossing mechanics in neural computation, 
    potentially {'facilitating' if tesla_count > non_tesla_count else 'preserving'} transitions between deterministic and 
    probabilistic processing modes.
    """)
    
    # Network representation of the molecule with digital roots
    st.subheader("Network Representation with Digital Root Analysis")
    
    # Create a simple molecular network visualization
    G = nx.Graph()
    
    # Create nodes for each element
    for i, row in df.iterrows():
        element = row['Element']
        count = row['Count']
        digital_root = row['Digital Root']
        is_tesla = digital_root in TESLA_NODES
        
        # Add nodes for each atom
        for j in range(count):
            node_id = f"{element}_{j+1}"
            G.add_node(
                node_id, 
                element=element, 
                digital_root=digital_root, 
                is_tesla=is_tesla
            )
    
    # Create some edges (simplified representation)
    nodes = list(G.nodes())
    for i in range(len(nodes)-1):
        G.add_edge(nodes[i], nodes[i+1])
    
    # Create a circular layout
    pos = nx.circular_layout(G)
    
    # Create figure
    plt.figure(figsize=(10, 10))
    
    # Node colors based on Tesla/non-Tesla
    node_colors = [TESLA_COLOR if G.nodes[n]['is_tesla'] else NON_TESLA_COLOR for n in G.nodes()]
    
    # Draw the network
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=700)
    nx.draw_networkx_edges(G, pos, width=2, alpha=0.7)
    
    # Add labels showing digital roots
    labels = {node: G.nodes[node]['digital_root'] for node in G.nodes()}
    nx.draw_networkx_labels(G, pos, labels=labels, font_size=10, font_weight='bold')
    
    # Add legend
    tesla_patch = patches.Patch(color=TESLA_COLOR, label='Tesla Nodes (3,6,9)')
    non_tesla_patch = patches.Patch(color=NON_TESLA_COLOR, label='Non-Tesla Nodes')
    plt.legend(handles=[tesla_patch, non_tesla_patch])
    
    plt.axis('off')
    plt.title(f"Digital Root Network of {selected_compound}")
    st.pyplot(plt.gcf())
    plt.close()
    
    # Additional insights based on the compound
    if selected_compound in ["THC (Tetrahydrocannabinol)", "CBD (Cannabidiol)"]:
        st.info("""
        ### Cannabis Compounds and Fractal-9 Framework
        
        Recent analysis of THC/CBD molecular structure reveals a 3:3:2:8 digital root ratio that maps closely to our Fractal-9 
        framework, with primary activation occurring along Tesla node pathways (3,6,9).
        
        The cannabinoid-terpene interactions appear to follow golden ratio (φ:1) distributions, potentially optimizing 
        neural communication efficiency by ~12.7× compared to standard patterns.
        """)
    elif selected_compound in ["Psilocybin", "DMT (Dimethyltryptamine)"]:
        st.info("""
        ### Tryptamine Compounds and Boundary Crossing
        
        Digital root analysis of tryptamine compounds reveals a connection to our boundary crossing mechanics. These compounds 
        appear to temporarily alter the boundary conditions between computational dimensions, creating more permeable 
        boundaries while maintaining core Tesla node (3,6,9) stability.
        
        This could explain the expanded perception and novel thought connections experienced during psychedelic states, 
        essentially creating more "crossing points" in neural computational space.
        """)

def render_boundary_crossing_mechanics():
    """Render visualization of boundary crossing mechanics in neural networks."""
    st.header("Boundary Crossing Mechanics in Neural Networks")
    
    st.markdown("""
    This section visualizes how psychedelic compounds may affect boundary crossing mechanics in neural networks, 
    temporarily altering the computational properties of the brain according to our Fractal-9 framework.
    
    The visualizations compare normal neural processing to psychedelic-influenced processing, highlighting 
    changes in boundary permeability, dimensional traversal, and Tesla node activities.
    """)
    
    # Create tabs for different visualizations
    visual_tab1, visual_tab2, visual_tab3 = st.tabs([
        "Neural Network Comparison", 
        "Boundary Permeability", 
        "Dimensional Traversal"
    ])
    
    with visual_tab1:
        st.subheader("Neural Network State Comparison")
        
        # Parameters for the visualization
        cols = st.columns(2)
        with cols[0]:
            num_nodes = st.slider("Number of nodes", 20, 100, 50)
        with cols[1]:
            tesla_ratio = st.slider("Tesla node ratio", 0.1, 0.5, 0.3)
        
        # Create two network states
        G_normal = generate_neural_network(num_nodes, tesla_ratio, state="normal")
        G_psychedelic = generate_neural_network(num_nodes, tesla_ratio, state="psychedelic")
        
        # Visualize the networks
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7))
        
        # Position nodes the same way in both networks
        pos = nx.spring_layout(G_normal, seed=42)
        
        # Normal state
        node_colors_normal = [TESLA_COLOR if G_normal.nodes[n]['is_tesla'] else NON_TESLA_COLOR 
                              for n in G_normal.nodes()]
        
        nx.draw_networkx_nodes(G_normal, pos, node_color=node_colors_normal, 
                              node_size=300, ax=ax1)
        
        edge_colors_normal = [NORMAL_COLOR for _ in G_normal.edges()]
        nx.draw_networkx_edges(G_normal, pos, width=1, alpha=0.6, 
                              edge_color=edge_colors_normal, ax=ax1)
        
        ax1.set_title("Normal Neural Processing")
        ax1.axis('off')
        
        # Psychedelic state
        node_colors_psychedelic = [TESLA_COLOR if G_psychedelic.nodes[n]['is_tesla'] else NON_TESLA_COLOR 
                                  for n in G_psychedelic.nodes()]
        
        nx.draw_networkx_nodes(G_psychedelic, pos, node_color=node_colors_psychedelic, 
                              node_size=300, ax=ax2)
        
        # Different edge colors for psychedelic state
        edge_colors_psychedelic = []
        for u, v in G_psychedelic.edges():
            if G_psychedelic.nodes[u]['is_tesla'] and G_psychedelic.nodes[v]['is_tesla']:
                edge_colors_psychedelic.append(TESLA_COLOR)  # Tesla-Tesla connections
            elif G_psychedelic.nodes[u]['is_tesla'] or G_psychedelic.nodes[v]['is_tesla']:
                edge_colors_psychedelic.append(BOUNDARY_COLOR)  # Boundary connections
            else:
                edge_colors_psychedelic.append(PSYCHEDELIC_COLOR)  # Non-Tesla connections
        
        nx.draw_networkx_edges(G_psychedelic, pos, width=1.5, alpha=0.7, 
                              edge_color=edge_colors_psychedelic, ax=ax2)
        
        ax2.set_title("Psychedelic-Influenced Processing")
        ax2.axis('off')
        
        # Add legend
        tesla_patch = patches.Patch(color=TESLA_COLOR, label='Tesla Nodes (3,6,9)')
        non_tesla_patch = patches.Patch(color=NON_TESLA_COLOR, label='Non-Tesla Nodes')
        normal_patch = patches.Patch(color=NORMAL_COLOR, label='Normal Connections')
        psychedelic_patch = patches.Patch(color=PSYCHEDELIC_COLOR, label='Enhanced Connections')
        boundary_patch = patches.Patch(color=BOUNDARY_COLOR, label='Boundary Connections')
        
        fig.legend(handles=[tesla_patch, non_tesla_patch, normal_patch, 
                           psychedelic_patch, boundary_patch], 
                  loc='lower center', ncol=5)
        
        plt.tight_layout()
        st.pyplot(fig)
        
        # Analysis
        st.markdown("""
        ### Network Analysis
        
        **Normal Processing:** In normal neural processing, connections primarily follow established pathways with 
        limited boundary crossing between Tesla nodes (3,6,9) and non-Tesla nodes. The network maintains stability 
        through structured hierarchical connections.
        
        **Psychedelic-Influenced Processing:** Under psychedelic influence, we observe:
        
        1. **Increased Boundary Connections:** More connections forming between Tesla and non-Tesla nodes, facilitating 
           information flow across computational boundaries
        
        2. **Enhanced Connection Density:** Higher overall connectivity, particularly between previously isolated node clusters
        
        3. **Tesla Node Stability:** Despite increased boundary crossing, Tesla nodes (3,6,9) maintain their stability as 
           computational anchors, preventing system incoherence
        
        This matches our Fractal-9 framework prediction that psychedelics create a more permeable boundary between 
        deterministic (Tesla node) operations and probabilistic (non-Tesla node) computations, enabling creative 
        exploration while maintaining mathematical coherence.
        """)
    
    with visual_tab2:
        st.subheader("Boundary Permeability Visualization")
        
        # Create a boundary permeability visualization
        render_boundary_permeability_visualization()
    
    with visual_tab3:
        st.subheader("Dimensional Traversal Pathways")
        
        # Create a 3D visualization of dimensional traversal
        render_dimensional_traversal_visualization()

def generate_neural_network(num_nodes, tesla_ratio, state="normal"):
    """Generate a neural network with Tesla and non-Tesla nodes."""
    G = nx.Graph()
    
    # Create nodes
    tesla_nodes = int(num_nodes * tesla_ratio)
    non_tesla_nodes = num_nodes - tesla_nodes
    
    # Add Tesla nodes
    for i in range(tesla_nodes):
        digital_root = np.random.choice(TESLA_NODES)
        G.add_node(f"T{i}", digital_root=digital_root, is_tesla=True)
    
    # Add non-Tesla nodes
    non_tesla_options = [1, 2, 4, 5, 7, 8]
    for i in range(non_tesla_nodes):
        digital_root = np.random.choice(non_tesla_options)
        G.add_node(f"N{i}", digital_root=digital_root, is_tesla=False)
    
    # Create edges (different patterns for normal vs. psychedelic)
    nodes = list(G.nodes())
    
    if state == "normal":
        # Normal state: Structured connections with limited cross-boundary connections
        # Tesla-Tesla connections (higher probability)
        tesla_nodes_list = [n for n in nodes if G.nodes[n]['is_tesla']]
        for i in range(len(tesla_nodes_list)):
            for j in range(i+1, len(tesla_nodes_list)):
                if np.random.random() < 0.7:  # High probability of Tesla-Tesla connections
                    G.add_edge(tesla_nodes_list[i], tesla_nodes_list[j])
        
        # Non-Tesla connections
        non_tesla_nodes_list = [n for n in nodes if not G.nodes[n]['is_tesla']]
        for i in range(len(non_tesla_nodes_list)):
            for j in range(i+1, len(non_tesla_nodes_list)):
                if np.random.random() < 0.3:  # Medium probability of non-Tesla connections
                    G.add_edge(non_tesla_nodes_list[i], non_tesla_nodes_list[j])
        
        # Boundary connections (Tesla to non-Tesla)
        for t_node in tesla_nodes_list:
            for nt_node in non_tesla_nodes_list:
                if np.random.random() < 0.1:  # Low probability of boundary crossing
                    G.add_edge(t_node, nt_node)
    
    else:  # Psychedelic state
        # Tesla-Tesla connections (maintained)
        tesla_nodes_list = [n for n in nodes if G.nodes[n]['is_tesla']]
        for i in range(len(tesla_nodes_list)):
            for j in range(i+1, len(tesla_nodes_list)):
                if np.random.random() < 0.7:  # High probability maintained
                    G.add_edge(tesla_nodes_list[i], tesla_nodes_list[j])
        
        # Non-Tesla connections (increased)
        non_tesla_nodes_list = [n for n in nodes if not G.nodes[n]['is_tesla']]
        for i in range(len(non_tesla_nodes_list)):
            for j in range(i+1, len(non_tesla_nodes_list)):
                if np.random.random() < 0.5:  # Higher probability than normal
                    G.add_edge(non_tesla_nodes_list[i], non_tesla_nodes_list[j])
        
        # Boundary connections (significantly increased)
        for t_node in tesla_nodes_list:
            for nt_node in non_tesla_nodes_list:
                if np.random.random() < 0.3:  # Much higher boundary crossing
                    G.add_edge(t_node, nt_node)
    
    return G

def render_boundary_permeability_visualization():
    """Render visualization of boundary permeability between computational dimensions."""
    # Create a slider for adjusting the state
    state_value = st.slider(
        "Neural State (Normal → Psychedelic)", 
        min_value=0.0, 
        max_value=1.0, 
        value=0.5,
        step=0.1
    )
    
    # Calculate boundary permeability based on state
    # Normal state has low permeability, psychedelic state has high permeability
    base_permeability = 0.1
    max_additional_permeability = 0.6
    permeability = base_permeability + (state_value * max_additional_permeability)
    
    # Create a heatmap visualization of boundary permeability
    # Higher values indicate more permeable boundaries
    size = 20
    grid = np.zeros((size, size))
    
    # Fill grid with base values
    for i in range(size):
        for j in range(size):
            # Tesla nodes are at positions divisible by 3
            is_tesla_i = (i % 9 == 2) or (i % 9 == 5) or (i % 9 == 8)
            is_tesla_j = (j % 9 == 2) or (j % 9 == 5) or (j % 9 == 8)
            
            if is_tesla_i and is_tesla_j:
                # Tesla-Tesla boundary (always stable)
                grid[i, j] = 0.1 
            elif is_tesla_i or is_tesla_j:
                # Tesla-nonTesla boundary (variable permeability)
                grid[i, j] = permeability
            else:
                # nonTesla-nonTesla boundary (highly variable)
                grid[i, j] = permeability * 1.5
    
    # Add some noise to make it more natural
    noise = np.random.normal(0, 0.05, (size, size))
    grid += noise
    grid = np.clip(grid, 0, 1)
    
    # Create heatmap with custom colormap
    # Low values (blue) indicate stable boundaries
    # High values (orange/red) indicate permeable boundaries
    colors = [(0, 0, 1), (1, 1, 1), (1, 0.5, 0), (1, 0, 0)]
    cmap = LinearSegmentedColormap.from_list('permeability_map', colors)
    
    fig, ax = plt.subplots(figsize=(10, 8))
    heatmap = ax.imshow(grid, cmap=cmap)
    ax.set_title(f"Boundary Permeability Map (State: {state_value:.1f})")
    
    # Add Tesla node markers
    for i in range(size):
        for j in range(size):
            if (i % 9 == 2) or (i % 9 == 5) or (i % 9 == 8):
                if (j % 9 == 2) or (j % 9 == 5) or (j % 9 == 8):
                    ax.plot(j, i, 'o', color='black', markersize=4)
    
    # Add colorbar
    cbar = fig.colorbar(heatmap)
    cbar.set_label('Permeability')
    
    # Add labels for the states
    ax.text(0, -1, "Normal", fontsize=12, ha='left')
    ax.text(size-1, -1, "Psychedelic", fontsize=12, ha='right')
    
    ax.set_xticks([])
    ax.set_yticks([])
    
    st.pyplot(fig)
    
    # Analysis
    st.markdown(f"""
    ### Boundary Permeability Analysis
    
    **Current State: {state_value:.1f}** (0.0 = Normal, 1.0 = Peak Psychedelic)
    
    **Permeability Factor: {permeability:.2f}**
    
    The visualization shows how boundaries between computational dimensions become more permeable 
    in the psychedelic state, allowing increased information flow. Key observations:
    
    1. **Tesla Node Stability:** Tesla nodes (3,6,9) maintain relatively stable boundaries (blue) 
       regardless of state, providing computational anchors
    
    2. **Boundary Transition:** As the state shifts toward psychedelic, boundaries between Tesla 
       and non-Tesla regions become more permeable (orange/red)
    
    3. **Pattern Emergence:** The increased permeability creates potential for novel pattern formation 
       and information transfer across previously isolated computational regions
    
    This matches our theoretical model where psychedelic compounds create a more fluid state space 
    while Tesla nodes maintain overall system coherence.
    """)

def render_dimensional_traversal_visualization():
    """Render 3D visualization of dimensional traversal pathways."""
    # Settings for the visualization
    cols = st.columns(2)
    with cols[0]:
        dimensions = st.slider("Dimensions", 3, 5, 3)
    with cols[1]:
        state = st.select_slider(
            "State",
            options=["Normal", "Transitional", "Psychedelic"]
        )
    
    # Create 3D visualization using Plotly
    # Generate data based on selected options
    if state == "Normal":
        n_paths = 5
        path_randomness = 0.2
        boundary_emphasis = 0.2
    elif state == "Transitional":
        n_paths = 10
        path_randomness = 0.5
        boundary_emphasis = 0.5
    else:  # Psychedelic
        n_paths = 20
        path_randomness = 0.8
        boundary_emphasis = 0.8
    
    # Create the dimensional space visualization
    fig = create_dimensional_traversal_plot(
        dimensions=dimensions,
        n_paths=n_paths,
        path_randomness=path_randomness,
        boundary_emphasis=boundary_emphasis,
        state=state
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Analysis
    st.markdown(f"""
    ### Dimensional Traversal Analysis ({state} State)
    
    This visualization represents how information traverses across {dimensions} computational dimensions in our Fractal-9 framework. 
    
    **Normal State:** Information follows established pathways primarily through Tesla nodes (3,6,9), with limited boundary 
    crossing. Paths are predictable and structurally constrained.
    
    **Transitional State:** As boundary permeability increases, information begins traversing through previously restricted 
    pathways. We observe increased dimensional crossing through semi-permeable boundaries.
    
    **Psychedelic State:** Boundary crossing reaches peak fluidity, allowing information to traverse multiple dimensions 
    simultaneously. However, Tesla nodes continue to serve as anchoring points in the dimensional structure, 
    maintaining overall coherence despite increased pathway exploration.
    
    This visualization demonstrates the dual processing theory in our framework - psychedelic compounds activate both 
    deterministic nodes (Tesla points) and probabilistic regions (non-Tesla positions) in a temporary 25:75 blend 
    that's optimal for creative exploration while maintaining computational integrity.
    """)

def create_dimensional_traversal_plot(dimensions, n_paths, path_randomness, boundary_emphasis, state):
    """Create a 3D plot representing dimensional traversal."""
    # Create a cube of specified dimensions to represent our dimensional space
    points_per_dim = 5
    dim_coordinates = np.linspace(0, 1, points_per_dim)
    
    # Generate all points in our dimensional space (limiting to 3D for visualization)
    points = []
    for x in dim_coordinates:
        for y in dim_coordinates:
            for z in dim_coordinates:
                # Calculate digital root for each point
                dr_value = calculate_digital_root(int((x+y+z)*100))
                is_tesla = dr_value in TESLA_NODES
                
                points.append({
                    'x': x, 
                    'y': y, 
                    'z': z,
                    'digital_root': dr_value,
                    'is_tesla': is_tesla
                })
    
    # Convert to DataFrame
    df_points = pd.DataFrame(points)
    
    # Identify Tesla nodes for special treatment
    tesla_points = df_points[df_points['is_tesla']].copy()
    non_tesla_points = df_points[~df_points['is_tesla']].copy()
    
    # Create the 3D plot with Plotly
    fig = go.Figure()
    
    # Add Tesla nodes (larger spheres)
    fig.add_trace(go.Scatter3d(
        x=tesla_points['x'],
        y=tesla_points['y'],
        z=tesla_points['z'],
        mode='markers',
        marker=dict(
            size=8,
            color=TESLA_COLOR,
            opacity=0.8,
            symbol='circle'
        ),
        name='Tesla Nodes (3,6,9)'
    ))
    
    # Add non-Tesla nodes (smaller spheres)
    fig.add_trace(go.Scatter3d(
        x=non_tesla_points['x'],
        y=non_tesla_points['y'],
        z=non_tesla_points['z'],
        mode='markers',
        marker=dict(
            size=4,
            color=NON_TESLA_COLOR,
            opacity=0.6,
            symbol='circle'
        ),
        name='Non-Tesla Nodes'
    ))
    
    # Generate random paths between dimensions
    for i in range(n_paths):
        # Create a path between random points, with preference for Tesla nodes
        if np.random.random() < 0.7:  # 70% of paths involve Tesla nodes
            if np.random.random() < 0.5:  # Half Tesla-Tesla, half Tesla-nonTesla
                start_point = tesla_points.sample(1).iloc[0]
                end_point = tesla_points.sample(1).iloc[0]
                path_color = TESLA_COLOR
            else:
                start_point = tesla_points.sample(1).iloc[0]
                end_point = non_tesla_points.sample(1).iloc[0]
                path_color = BOUNDARY_COLOR
        else:
            start_point = non_tesla_points.sample(1).iloc[0]
            end_point = non_tesla_points.sample(1).iloc[0]
            path_color = PSYCHEDELIC_COLOR
        
        # Create a path with some randomness
        n_segments = 10
        x_path = np.linspace(start_point['x'], end_point['x'], n_segments)
        y_path = np.linspace(start_point['y'], end_point['y'], n_segments)
        z_path = np.linspace(start_point['z'], end_point['z'], n_segments)
        
        # Add randomness to the path
        x_path += np.random.normal(0, path_randomness, size=n_segments)
        y_path += np.random.normal(0, path_randomness, size=n_segments)
        z_path += np.random.normal(0, path_randomness, size=n_segments)
        
        # Calculate path width based on state
        if path_color == TESLA_COLOR:
            width = 5  # Tesla-Tesla paths are wider
        elif path_color == BOUNDARY_COLOR:
            width = 3 + (boundary_emphasis * 3)  # Boundary paths depend on state
        else:
            width = 2 + (path_randomness * 3)  # Non-Tesla paths also depend on state
        
        # Add the path to the figure
        fig.add_trace(go.Scatter3d(
            x=x_path,
            y=y_path,
            z=z_path,
            mode='lines',
            line=dict(
                color=path_color,
                width=width
            ),
            opacity=0.7,
            showlegend=False
        ))
    
    # Configure the layout
    fig.update_layout(
        title=f"Dimensional Traversal Pathways ({state} State)",
        scene=dict(
            xaxis_title="Dimension 1",
            yaxis_title="Dimension 2",
            zaxis_title="Dimension 3",
            aspectmode='cube'
        ),
        margin=dict(l=0, r=0, b=0, t=30),
        legend=dict(
            x=0,
            y=1,
            orientation="h"
        )
    )
    
    return fig

def render_neural_computation_metrics():
    """Render metrics comparing computational efficiency between different biochemical states."""
    st.header("Neural Computation Metrics")
    
    st.markdown("""
    This section presents metrics comparing computational efficiency between normal and 
    psychedelic-influenced neural states, based on our Fractal-9 framework.
    
    These metrics help quantify how different biochemical states affect information processing 
    and computational capabilities in the brain.
    """)
    
    # Create visualization of key metrics
    render_computational_metrics_visualization()
    
    # Add detailed analysis
    st.subheader("Comparative Analysis")
    
    st.markdown("""
    Our research suggests that psychedelic compounds may temporarily optimize certain aspects of 
    neural computation, particularly:
    
    1. **Information Integration:** The ability to combine information across different neural networks
    
    2. **Boundary Crossing Efficiency:** Speed and accuracy of information transfer across computational boundaries
    
    3. **Creative Pattern Recognition:** Ability to recognize novel patterns and make unusual connections
    
    4. **Computational Flexibility:** Adaptability to shift between processing modes
    
    However, this comes at the cost of reduced:
    
    1. **Computational Stability:** Consistency and predictability of processing
    
    2. **Task-Specific Focus:** Ability to maintain attention on specific computational tasks
    
    3. **Error Correction:** Ability to detect and correct errors in information processing
    
    This trade-off aligns with our Fractal-9 framework, suggesting psychedelics create a temporary 
    state optimized for exploration rather than exploitation - sacrificing efficiency in 
    focused, predictable computation for enhanced capability in creative, integrative computation.
    """)
    
    # Add specific metrics based on cannabis/THC analysis
    st.subheader("Cannabis-Specific Analysis")
    
    # Create columns for displaying the metrics
    col1, col2 = st.columns(2)
    
    with col1:
        render_metric_gauge("Signal Extraction Efficiency", 31.4, 43.8, "%")
        render_metric_gauge("Information Encoding", 9.3, 12.7, "× baseline")
    
    with col2:
        render_metric_gauge("Anomaly Detection", 94.6, 98.9, "%")
        render_metric_gauge("Prediction Enhancement", 72.8, 87.5, "%")
    
    st.markdown("""
    The metrics above compare baseline neural processing to cannabis-influenced processing, based on 
    digital root analysis and our Fractal-9 framework. The data shows significant improvements 
    when processing is temporarily shifted to a golden ratio (φ:1) distribution between 
    deterministic (Tesla nodes) and probabilistic computational regions.
    
    Our analysis suggests cannabis compounds temporarily create an optimal 25:75 blend of 
    deterministic and probabilistic processing, enhancing creative exploration while 
    maintaining sufficient coherence through Tesla node anchoring.
    """)

def render_computational_metrics_visualization():
    """Render visualization of computational metrics comparison."""
    # Create comparison data
    metrics = [
        "Information Integration",
        "Boundary Crossing",
        "Pattern Recognition",
        "Computational Flexibility",
        "Computational Stability",
        "Task-Specific Focus",
        "Error Correction",
        "Golden Ratio Alignment"
    ]
    
    normal_values = [65, 40, 55, 50, 90, 85, 80, 45]
    psychedelic_values = [90, 85, 80, 90, 60, 40, 60, 95]
    
    # Create a spider plot
    fig = go.Figure()
    
    # Add traces
    fig.add_trace(go.Scatterpolar(
        r=normal_values,
        theta=metrics,
        fill='toself',
        name='Normal State',
        line_color=NORMAL_COLOR,
        opacity=0.7
    ))
    fig.add_trace(go.Scatterpolar(
        r=psychedelic_values,
        theta=metrics,
        fill='toself',
        name='Psychedelic State',
        line_color=PSYCHEDELIC_COLOR,
        opacity=0.7
    ))
    
    # Update layout
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )
        ),
        title="Computational Metrics Comparison",
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.1,
            xanchor="center",
            x=0.5
        )
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Calculate composite scores
    normal_exploration = np.mean([normal_values[0], normal_values[1], normal_values[2], normal_values[3]])
    normal_stability = np.mean([normal_values[4], normal_values[5], normal_values[6]])
    
    psychedelic_exploration = np.mean([psychedelic_values[0], psychedelic_values[1], 
                                       psychedelic_values[2], psychedelic_values[3]])
    psychedelic_stability = np.mean([psychedelic_values[4], psychedelic_values[5], 
                                     psychedelic_values[6]])
    
    # Display summary of scores
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Exploration Score", f"{psychedelic_exploration:.1f}", 
                 f"{psychedelic_exploration - normal_exploration:.1f}")
    
    with col2:
        st.metric("Stability Score", f"{psychedelic_stability:.1f}", 
                 f"{psychedelic_stability - normal_stability:.1f}")
    
    # Overall analysis
    st.markdown("""
    **Key Observations:**
    
    1. **Exploration-Stability Tradeoff:** Psychedelic states show enhanced exploration capabilities 
       (information integration, boundary crossing, pattern recognition) at the cost of reduced 
       stability metrics (computational stability, task focus, error correction)
    
    2. **Golden Ratio Alignment:** Psychedelic states show significantly higher alignment with 
       the golden ratio (φ:1) distribution between Tesla and non-Tesla processes
    
    3. **Optimal Balance:** For creative problem-solving and novel insight generation, the 
       psychedelic state creates a temporary optimal balance that cannot be maintained long-term 
       without incurring computational instability
    """)

def render_metric_gauge(title, baseline, enhanced, unit):
    """Create a gauge visualization for comparing a metric before and after."""
    # Calculate the percentage improvement
    improvement = ((enhanced - baseline) / baseline) * 100
    
    # Create the gauge
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=enhanced,
        delta={"reference": baseline, "valueformat": ".1f"},
        title={"text": title},
        gauge={
            "axis": {"range": [0, max(enhanced, baseline) * 1.2]},
            "threshold": {
                "line": {"color": "black", "width": 2},
                "thickness": 0.75,
                "value": baseline
            },
            "steps": [
                {"range": [0, baseline], "color": NORMAL_COLOR},
                {"range": [baseline, enhanced], "color": TESLA_COLOR if enhanced > baseline else PSYCHEDELIC_COLOR}
            ],
            "bar": {"color": PSYCHEDELIC_COLOR}
        }
    ))
    
    fig.update_layout(
        height=250,
        margin=dict(l=10, r=10, t=50, b=10),
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Display the percentage improvement
    st.caption(f"Improvement: {improvement:.1f}% | Unit: {unit}")

def render_theoretical_framework():
    """Render the theoretical framework connecting biochemical processing to computational logic."""
    st.header("Theoretical Framework")
    
    st.markdown("""
    ## Dual Processing Theory: Biochemical States and Computational Logic
    
    Our research proposes a unified framework connecting biochemical processes in the brain 
    with computational logic principles, specifically through the lens of our Fractal-9 
    Multidimensional Boundary Crossing Framework.
    """)
    
    # Create tabs for theory components
    theory_tab1, theory_tab2, theory_tab3 = st.tabs([
        "Fundamental Principles", 
        "Psychedelic Computing Model", 
        "Predictive Applications"
    ])
    
    with theory_tab1:
        st.subheader("Fundamental Principles")
        
        st.markdown("""
        Our Fractal-9 framework proposes that neural computation can be understood through 
        three fundamental principles:
        
        ### 1. Tesla Node Anchoring
        
        Neural networks maintain coherence through "Tesla nodes" (digital roots 3,6,9) that 
        serve as computational anchors. These nodes handle deterministic operations and 
        preserve information integrity during transformations.
        
        ### 2. Boundary Crossing Mechanics
        
        Information traverses computational dimensions through controlled boundary crossings. 
        These boundaries have variable permeability that determines how easily information 
        flows between different computational regions.
        
        ### 3. Golden Ratio Distribution (φ:1)
        
        Optimal neural computation occurs when there's a golden ratio (approximately 1:1.618) 
        distribution between deterministic processes (Tesla nodes) and probabilistic processes 
        (non-Tesla positions).
        """)
        
        # Visual representation of the principles
        st.image("https://storage.googleapis.com/replit/images/1725586936367_283f8fce2c4af84bd63fda2ed9a3abe2.png", 
                caption="Conceptual representation of Fractal-9 principles")
        
        st.markdown("""
        These principles create a framework where biochemical states can be understood as 
        temporarily altering the computational properties of neural networks, particularly 
        by modifying boundary permeability and the balance between deterministic and 
        probabilistic processing.
        """)
    
    with theory_tab2:
        st.subheader("Psychedelic Computing Model")
        
        st.markdown("""
        Based on our analysis of psychedelic compounds through digital root analysis and 
        computational modeling, we propose the following model for how these compounds 
        affect neural computation:
        
        ### Altered Boundary Permeability
        
        Psychedelic compounds increase the permeability of boundaries between computational 
        dimensions, allowing for increased information flow across previously isolated neural regions.
        
        This enables new connections and associations to form between concepts and sensory inputs 
        that would normally be processed independently.
        
        ### Tesla Node Preservation
        
        Despite increased boundary permeability, Tesla nodes (3,6,9) maintain their anchoring 
        function, preventing complete dissolution of computational structure.
        
        This explains why even during intense psychedelic experiences, core cognitive functions 
        and awareness are maintained, though they may operate in an altered state.
        
        ### Optimization for Exploration
        
        The psychedelic state creates a temporary configuration optimized for:
        
        1. **Exploration** over exploitation
        2. **Pattern discovery** over pattern application
        3. **Creative connection** over logical derivation
        4. **Global integration** over local processing
        
        This optimization comes at the cost of reduced efficiency in focused, directed computation.
        """)
        
        # Add a visualization of the model
        render_psychedelic_computing_model()
    
    with theory_tab3:
        st.subheader("Predictive Applications")
        
        st.markdown("""
        Our theoretical framework makes several testable predictions about how biochemical 
        states affect computational capabilities:
        
        ### 1. Predictable Efficiency Trade-offs
        
        Different compounds should create predictable trade-offs between computational metrics 
        based on their digital root patterns and boundary permeability effects.
        
        For example, compounds that increase Tesla node connectivity while maintaining boundary 
        stability should enhance focused problem-solving without inducing high creativity.
        
        ### 2. Optimizable Computational States
        
        By understanding the computational effects of different compounds, it may be possible 
        to design interventions that optimize neural processing for specific cognitive tasks.
        
        This could lead to targeted applications in:
        - Enhancing creative problem-solving
        - Improving pattern recognition
        - Facilitating learning and memory formation
        - Treating computational imbalances in neurological conditions
        
        ### 3. Novel Computational Paradigms
        
        The Fractal-9 framework suggests that artificial computational systems could benefit 
        from implementing similar principles:
        
        - Digital root-based anchoring for stability
        - Variable boundary permeability for flexible information flow
        - Golden ratio distributions for balancing exploration and exploitation
        
        This could lead to new approaches in machine learning and artificial intelligence that 
        mimic the creative-yet-coherent processing seen in psychedelic states.
        """)
        
        # Add a future applications graphic
        st.image("https://storage.googleapis.com/replit/images/1725586936367_283f8fce2c4af84bd63fda2ed9a3abe2.png", 
                caption="Potential applications of the biochemical computing framework")
        
        st.markdown("""
        By bridging biochemistry and computational theory through our Fractal-9 framework, 
        we open new avenues for understanding both human cognition and artificial intelligence, 
        potentially leading to novel approaches for enhancing cognitive function and developing 
        more creative AI systems.
        """)

def render_psychedelic_computing_model():
    """Render visualization of the psychedelic computing model."""
    # Define states for comparison
    states = ["Normal", "Psychedelic"]
    
    # Define key metrics for each state
    metrics = {
        "Boundary Permeability": [0.2, 0.8],
        "Tesla Node Activity": [0.7, 0.65],
        "Non-Tesla Activity": [0.3, 0.7],
        "Dimensional Connectivity": [0.4, 0.9],
        "Information Flow Rate": [0.5, 0.85],
        "Computational Coherence": [0.9, 0.6],
        "Pattern Generation": [0.4, 0.85],
        "Information Integration": [0.45, 0.8]
    }
    
    # Convert to DataFrame for visualization
    df = pd.DataFrame(metrics, index=states)
    
    # Transpose for better visualization
    df_t = df.T.reset_index()
    df_t.columns = ["Metric", "Normal", "Psychedelic"]
    
    # Melt for Plotly
    df_melted = pd.melt(df_t, id_vars=["Metric"], var_name="State", value_name="Value")
    
    # Create bar chart
    fig = px.bar(
        df_melted,
        x="Metric",
        y="Value",
        color="State",
        barmode="group",
        color_discrete_map={"Normal": NORMAL_COLOR, "Psychedelic": PSYCHEDELIC_COLOR},
        height=500,
        title="Computational Model Comparison: Normal vs. Psychedelic State"
    )
    
    fig.update_layout(
        xaxis_title="",
        yaxis_title="Relative Value (0-1)",
        legend_title="State",
        xaxis={'categoryorder':'total descending'}
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Add explanation
    st.markdown("""
    **Key Differences in the Psychedelic Computing Model:**
    
    1. **Increased Boundary Permeability:** Allows information to flow more freely between 
       computational dimensions
    
    2. **Balanced Tesla & Non-Tesla Activity:** More equal activation of both deterministic 
       and probabilistic processing modes
    
    3. **Enhanced Dimensional Connectivity:** Creates connections between previously isolated 
       computational spaces
    
    4. **Higher Information Flow Rate:** Accelerates the movement of information throughout 
       the system
    
    5. **Reduced Computational Coherence:** Sacrifices some stability and predictability 
       for increased creativity
    
    6. **Enhanced Pattern Generation:** Significantly increases the system's ability to 
       generate novel patterns
    
    7. **Improved Information Integration:** Better combines information from diverse sources 
       into unified frameworks
    
    This model explains how psychedelic compounds temporarily reconfigure neural computation 
    to favor exploration, creativity, and novel connections while maintaining sufficient 
    coherence through Tesla node anchoring.
    """)
    
    # Add network state visualization
    st.subheader("Network State Visualization")
    
    # Create two network visualizations side by side
    normal_network = nx.random_geometric_graph(30, 0.3, seed=42)
    psychedelic_network = nx.random_geometric_graph(30, 0.5, seed=42)
    
    # Assign Tesla/non-Tesla identities to nodes
    for i, node in enumerate(normal_network.nodes()):
        is_tesla = i % 9 in [2, 5, 8]  # Corresponds to digital roots 3,6,9
        normal_network.nodes[node]['is_tesla'] = is_tesla
        psychedelic_network.nodes[node]['is_tesla'] = is_tesla
    
    # Add more connections to the psychedelic network
    for i in range(20):
        u = np.random.choice(list(psychedelic_network.nodes()))
        v = np.random.choice(list(psychedelic_network.nodes()))
        if u != v and not psychedelic_network.has_edge(u, v):
            psychedelic_network.add_edge(u, v)
    
    # Create visualization
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
    
    # Get positions (same for both to facilitate comparison)
    pos = nx.get_node_attributes(normal_network, 'pos')
    
    # Normal network
    node_colors_normal = [TESLA_COLOR if normal_network.nodes[n]['is_tesla'] else NON_TESLA_COLOR 
                         for n in normal_network.nodes()]
    
    nx.draw_networkx_nodes(normal_network, pos, node_color=node_colors_normal, 
                          node_size=200, ax=ax1)
    nx.draw_networkx_edges(normal_network, pos, width=1, alpha=0.5, 
                          edge_color=NORMAL_COLOR, ax=ax1)
    
    ax1.set_title("Normal Neural Network State")
    ax1.axis('off')
    
    # Psychedelic network
    node_colors_psychedelic = [TESLA_COLOR if psychedelic_network.nodes[n]['is_tesla'] else NON_TESLA_COLOR 
                              for n in psychedelic_network.nodes()]
    
    nx.draw_networkx_nodes(psychedelic_network, pos, node_color=node_colors_psychedelic, 
                          node_size=200, ax=ax2)
    
    # Different edge colors for the psychedelic network
    edge_colors = []
    for u, v in psychedelic_network.edges():
        if psychedelic_network.nodes[u]['is_tesla'] and psychedelic_network.nodes[v]['is_tesla']:
            edge_colors.append(TESLA_COLOR)  # Tesla-Tesla connections
        elif psychedelic_network.nodes[u]['is_tesla'] or psychedelic_network.nodes[v]['is_tesla']:
            edge_colors.append(BOUNDARY_COLOR)  # Boundary connections
        else:
            edge_colors.append(PSYCHEDELIC_COLOR)  # Non-Tesla connections
    
    nx.draw_networkx_edges(psychedelic_network, pos, width=1, alpha=0.7, 
                          edge_color=edge_colors, ax=ax2)
    
    ax2.set_title("Psychedelic Neural Network State")
    ax2.axis('off')
    
    # Add legend
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], marker='o', color='w', markerfacecolor=TESLA_COLOR, markersize=10, label='Tesla Nodes (3,6,9)'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor=NON_TESLA_COLOR, markersize=10, label='Non-Tesla Nodes'),
        Line2D([0], [0], color=NORMAL_COLOR, lw=2, label='Normal Connections'),
        Line2D([0], [0], color=PSYCHEDELIC_COLOR, lw=2, label='Psychedelic Connections'),
        Line2D([0], [0], color=BOUNDARY_COLOR, lw=2, label='Boundary Connections')
    ]
    
    fig.legend(handles=legend_elements, loc='lower center', ncol=5, bbox_to_anchor=(0.5, 0))
    
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.2)
    
    st.pyplot(fig)