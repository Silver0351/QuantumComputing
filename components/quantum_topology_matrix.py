"""
Quantum Topology Matrix Component
This component provides visualization and understanding of topological holographic nodal, tonal, Majorana framework
for quantum data storage and computing in a topological environment.
"""
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib.colors import LinearSegmentedColormap
import plotly.graph_objects as go
import plotly.express as px

def render_quantum_topology_matrix():
    """Render the Quantum Topology Matrix tab content"""
    st.title("Quantum Topology Matrix - Harmonic Symphony")
    
    st.markdown("""
    ## Topological Holographic Nodal Majorana Framework
    
    This section explores an innovative approach to quantum data storage and computing through 
    a framework that combines topology, holography, harmonics, and Majorana fermions to create 
    a robust and coherent quantum system.
    """)
    
    # Tabs for different sections
    tab1, tab2, tab3, tab4 = st.tabs([
        "Concept Overview", 
        "Nodal Distribution Matrix", 
        "Harmonic Oscillation", 
        "Simulation"
    ])
    
    with tab1:
        render_concept_overview()
    
    with tab2:
        render_nodal_distribution()
        
    with tab3:
        render_harmonic_oscillation()
        
    with tab4:
        render_simulation()

def render_concept_overview():
    """Render the concept overview section"""
    st.header("Harmonic Symphony: A Topological Framework")
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown("""
        ### Core Concepts
        
        The **Topological Holographic Nodal Majorana Framework** represents a paradigm shift in quantum 
        computing. It's based on these foundational principles:
        
        1. **Topological Protection**: Information encoded in topological properties resists local disturbances, 
        providing inherent error resistance. This approach uses the geometric phase relationships between nodes 
        to maintain coherence.
        
        2. **Holographic Distribution**: Information is distributed across the system in a holographic manner, 
        meaning the whole can be reconstructed from parts, enhancing redundancy and fault tolerance.
        
        3. **Nodal Architecture**: A network of nodes forms the backbone of this system, with each node potentially 
        representing a qubit, resonator, or Majorana zero mode. The connections between nodes define the topology 
        and information pathways.
        
        4. **Frequency-Based Encoding**: Data is encoded using frequency shift keying (FSK) where different 
        frequencies represent different data values. This allows multiplexing of many data channels.
        
        5. **Harmonic Oscillation Matrix**: These nodes oscillate at harmonic frequencies, creating a "symphonic" 
        effect where the relationships between frequencies are as important as the frequencies themselves.
        """)
        
        st.markdown("""
        ### Hohmann Transfer Orbit Analogy
        
        One of the most innovative aspects of this framework is the use of a concept analogous to 
        **Hohmann transfer orbits** from astrodynamics. In this context:
        
        - Nodes exist in an abstract "orbital space" defined by their frequency and phase relationships
        - Information transfers between nodes follow optimal, energy-minimizing paths similar to Hohmann transfers
        - These transfers maintain coherence by following natural "geodesics" in the system's topology
        """)
    
    with col2:
        # Simple visualization of the nodal topology concept using NetworkX
        st.subheader("Topological Node Network")
        
        # Create a function to generate and display a 3D network visualization
        generate_3d_topology_visualization()
        
        st.markdown("""
        *A representation of the topological node network with harmonic oscillations 
        represented by node colors. The connections between nodes define information pathways 
        and the geometric phase space of the system.*
        """)

def generate_3d_topology_visualization():
    """Generate a 3D visualization of the topological node network"""
    # Create a 3D figure using Plotly
    G = nx.watts_strogatz_graph(n=15, k=3, p=0.2)
    
    # Create positions on a torus
    def torus_layout(G, radius=1, tube_radius=0.3):
        pos = {}
        nodes = list(G.nodes())
        n = len(nodes)
        for i, node in enumerate(nodes):
            theta = 2 * np.pi * i / n
            phi = 2 * np.pi * i / (n * 0.5)  # Varying around the tube
            x = (radius + tube_radius * np.cos(phi)) * np.cos(theta)
            y = (radius + tube_radius * np.cos(phi)) * np.sin(theta)
            z = tube_radius * np.sin(phi)
            pos[node] = (x, y, z)
        return pos
    
    pos_3d = torus_layout(G)
    
    # Extract node positions
    node_x = [pos_3d[node][0] for node in G.nodes()]
    node_y = [pos_3d[node][1] for node in G.nodes()]
    node_z = [pos_3d[node][2] for node in G.nodes()]
    
    # Generate edge positions
    edge_x = []
    edge_y = []
    edge_z = []
    
    for edge in G.edges():
        x0, y0, z0 = pos_3d[edge[0]]
        x1, y1, z1 = pos_3d[edge[1]]
        # Create curved edges
        pts = np.linspace(0, 1, 10)
        # Add a small curve for visual clarity
        edge_x.extend([x0 + (x1 - x0) * t + 0.1 * np.sin(np.pi * t) for t in pts])
        edge_y.extend([y0 + (y1 - y0) * t + 0.1 * np.sin(np.pi * t) for t in pts])
        edge_z.extend([z0 + (z1 - z0) * t + 0.1 * np.sin(np.pi * t) for t in pts])
        edge_x.append(None)
        edge_y.append(None)
        edge_z.append(None)
    
    # Create frequency values for nodes (colors)
    frequencies = np.linspace(0, 1, len(G.nodes()))
    
    # Create edge trace
    edge_trace = go.Scatter3d(
        x=edge_x, y=edge_y, z=edge_z,
        line=dict(width=2, color='rgba(150,150,150,0.7)'),
        hoverinfo='none',
        mode='lines'
    )
    
    # Create node trace
    node_trace = go.Scatter3d(
        x=node_x, y=node_y, z=node_z,
        mode='markers',
        marker=dict(
            size=10,
            color=frequencies,
            colorscale='Viridis',
            colorbar=dict(
                title='Frequency',
                thickness=15,
                len=0.5
            ),
            opacity=0.8
        ),
        text=[f'Node {i}<br>Frequency: {freq:.2f}' for i, freq in enumerate(frequencies)],
        hoverinfo='text'
    )
    
    # Create figure
    fig = go.Figure(data=[edge_trace, node_trace])
    
    # Update layout
    fig.update_layout(
        showlegend=False,
        scene=dict(
            xaxis=dict(showticklabels=False, showbackground=False, title=''),
            yaxis=dict(showticklabels=False, showbackground=False, title=''),
            zaxis=dict(showticklabels=False, showbackground=False, title=''),
        ),
        margin=dict(l=0, r=0, b=0, t=0),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
    )
    
    st.plotly_chart(fig, use_container_width=True)

def render_nodal_distribution():
    """Render the nodal distribution matrix section"""
    st.header("Nodal Distribution Matrix: The Symphonic Regulator")
    
    st.markdown("""
    ### Matrix Function
    
    The **Nodal Distribution Matrix** acts as the "symphonic regulator" of the quantum topology system. It defines:
    
    1. **Spatial Arrangement**: How nodes are positioned relative to each other in the topological space
    2. **Coupling Strengths**: The strength of connections between nodes
    3. **Phase Relationships**: The phase differences between oscillating nodes
    4. **Information Pathways**: How quantum information flows through the network
    
    This matrix doesn't just define static relationships; it's dynamic and can be modulated to control the system's behavior.
    """)
    
    col1, col2 = st.columns([2, 3])
    
    with col1:
        st.markdown("""
        ### Mathematical Representation
        
        The matrix can be represented mathematically as:
        
        $$\\mathbf{D} = \\begin{pmatrix}
        d_{11}e^{i\\phi_{11}} & d_{12}e^{i\\phi_{12}} & \\cdots & d_{1n}e^{i\\phi_{1n}} \\\\
        d_{21}e^{i\\phi_{21}} & d_{22}e^{i\\phi_{22}} & \\cdots & d_{2n}e^{i\\phi_{2n}} \\\\
        \\vdots & \\vdots & \\ddots & \\vdots \\\\
        d_{n1}e^{i\\phi_{n1}} & d_{n2}e^{i\\phi_{n2}} & \\cdots & d_{nn}e^{i\\phi_{nn}}
        \\end{pmatrix}$$
        
        Where:
        - $d_{ij}$ is the coupling strength between nodes $i$ and $j$
        - $\\phi_{ij}$ is the phase relationship between nodes $i$ and $j$
        - The complex exponential represents the oscillatory nature
        
        The matrix is self-adjoint ($\\mathbf{D} = \\mathbf{D}^\\dagger$) to ensure physical realizability.
        """)
        
        st.markdown("""
        ### Control Mechanism
        
        By modulating this matrix, we can:
        
        - Create or destroy pathways between nodes
        - Adjust the system's response to external stimuli
        - Encode information in the distribution pattern itself
        - Maintain coherence by compensating for environmental disturbances
        """)
    
    with col2:
        # Interactive visualization of a nodal distribution matrix
        st.subheader("Interactive Matrix Visualization")
        
        # Allow user to adjust matrix parameters
        n_nodes = st.slider("Number of Nodes", 3, 10, 6, key="n_nodes_matrix")
        coupling_strength = st.slider("Coupling Strength", 0.0, 1.0, 0.5, key="coupling_matrix")
        
        # Generate and display the matrix
        generate_matrix_visualization(n_nodes, coupling_strength)

def generate_matrix_visualization(n_nodes, coupling_strength):
    """Generate visualization of the nodal distribution matrix"""
    # Create a random matrix with the specified coupling strength
    np.random.seed(42)  # For reproducibility
    
    # Base matrix with random coupling strengths
    coupling_matrix = np.random.rand(n_nodes, n_nodes) * coupling_strength
    
    # Make it symmetric (self-adjoint for real values)
    coupling_matrix = (coupling_matrix + coupling_matrix.T) / 2
    
    # Set diagonal to 1 (self-coupling)
    np.fill_diagonal(coupling_matrix, 1)
    
    # Create phase matrix (also symmetric)
    phase_matrix = np.random.rand(n_nodes, n_nodes) * 2 * np.pi
    phase_matrix = (phase_matrix + phase_matrix.T) / 2
    
    # Create combined visualization
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    
    # Plot coupling strengths
    im1 = ax1.imshow(coupling_matrix, cmap='viridis')
    ax1.set_title('Coupling Strengths')
    plt.colorbar(im1, ax=ax1)
    
    # Add node labels
    for i in range(n_nodes):
        for j in range(n_nodes):
            ax1.text(j, i, f'{coupling_matrix[i, j]:.2f}', 
                    ha='center', va='center', 
                    color='white' if coupling_matrix[i, j] < 0.7 else 'black')
    
    # Plot phase relationships
    im2 = ax2.imshow(phase_matrix, cmap='hsv')
    ax2.set_title('Phase Relationships (radians)')
    plt.colorbar(im2, ax=ax2)
    
    # Add phase labels
    for i in range(n_nodes):
        for j in range(n_nodes):
            ax2.text(j, i, f'{phase_matrix[i, j]:.2f}', 
                    ha='center', va='center', 
                    color='white' if 0.3 < phase_matrix[i, j]/2/np.pi < 0.7 else 'black')
    
    plt.tight_layout()
    st.pyplot(fig)
    
    st.markdown("""
    *The left matrix shows coupling strengths between nodes, while the right matrix 
    shows phase relationships. Together, they define how information flows through 
    the quantum topology and how nodes interact with each other.*
    """)

def render_harmonic_oscillation():
    """Render the harmonic oscillation section"""
    st.header("Harmonic Oscillation: The Symphony of Quantum Data")
    
    st.markdown("""
    ### Frequency Shift Keying (FSK)
    
    In this framework, quantum data is encoded using **Frequency Shift Keying (FSK)**, a modulation technique 
    where different frequencies represent different data values. Each node in the system oscillates at a specific 
    frequency, and these frequencies can be modulated to encode information.
    
    The key insight is that by using harmonically related frequencies, we can create a robust encoding that:
    
    1. **Preserves coherence** even in noisy environments
    2. **Allows multiplexing** of many data channels
    3. **Facilitates error correction** through harmonic relationships
    4. **Enables holographic storage** by distributing information across frequency patterns
    """)
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown("""
        ### Hohmann Transfer Orbit Analogy
        
        The concept of **Hohmann transfer orbits** provides a powerful analogy for understanding how information 
        moves through this system:
        
        - In astrodynamics, a Hohmann transfer is the most energy-efficient way to move between two orbits
        - In our quantum topology matrix, "information orbits" exist in frequency-phase space
        - Transferring information between nodes follows paths that minimize energy and maintain coherence
        - These transfers can be precisely controlled through the nodal distribution matrix
        
        This approach creates a natural "information geodesic" that follows the topology of the system.
        """)
        
        st.markdown("""
        ### Harmonic Symphony
        
        When multiple nodes oscillate with harmonically related frequencies, they create a "symphonic" effect:
        
        - Fundamental frequencies establish the base information channels
        - Harmonics (integer multiples of fundamentals) create additional channels
        - Phase relationships between oscillations encode additional information
        - The entire system resonates in a coordinated way, like a quantum orchestra
        
        This symphonic approach allows the system to maintain coherence even in turbulent environments because 
        the harmonically related frequencies reinforce each other and resist decoherence.
        """)
    
    with col2:
        # Interactive visualization of harmonic oscillations
        st.subheader("Frequency Shift Keying")
        
        # User controls for the visualization
        fundamental_freq = st.slider("Fundamental Frequency", 1, 10, 2, key="fund_freq")
        n_harmonics = st.slider("Number of Harmonics", 1, 5, 3, key="n_harmonics")
        
        # Generate and display the harmonic oscillation visualization
        generate_harmonic_visualization(fundamental_freq, n_harmonics)

def generate_harmonic_visualization(fundamental_freq, n_harmonics):
    """Generate a visualization of harmonic oscillations for FSK"""
    # Create time axis
    t = np.linspace(0, 2, 1000)
    
    # Generate the fundamental frequency and harmonics
    fundamental = np.sin(2 * np.pi * fundamental_freq * t)
    harmonics = [np.sin(2 * np.pi * fundamental_freq * (i+2) * t) for i in range(n_harmonics)]
    
    # Create figure
    fig, axs = plt.subplots(n_harmonics + 2, 1, figsize=(10, 8), sharex=True)
    
    # Plot the fundamental
    axs[0].plot(t, fundamental, 'b-')
    axs[0].set_title(f'Fundamental Frequency (f = {fundamental_freq} Hz)')
    axs[0].set_ylim(-1.2, 1.2)
    
    # Plot each harmonic
    for i, harmonic in enumerate(harmonics):
        axs[i+1].plot(t, harmonic, 'g-')
        axs[i+1].set_title(f'Harmonic {i+2} (f = {fundamental_freq * (i+2)} Hz)')
        axs[i+1].set_ylim(-1.2, 1.2)
    
    # Plot the combined waveform (the "symphony")
    combined = fundamental + sum(harmonics)
    axs[-1].plot(t, combined, 'r-')
    axs[-1].set_title('Combined Waveform ("Quantum Symphony")')
    axs[-1].set_ylim(-n_harmonics-1.5, n_harmonics+1.5)
    axs[-1].set_xlabel('Time (s)')
    
    plt.tight_layout()
    st.pyplot(fig)
    
    # Add explanation of FSK encoding
    st.markdown("""
    *The figure shows a fundamental frequency and its harmonics, along with their combined waveform. 
    In FSK encoding, different frequencies represent different data values. For example:*
    
    - *Frequency f₁ might represent |0⟩*
    - *Frequency f₂ might represent |1⟩*
    - *Complex data can be encoded using combinations of frequencies and phases*
    
    *The harmonically related frequencies create a robust encoding that's resistant to noise and interference.*
    """)

def render_simulation():
    """Render the simulation section"""
    st.header("Majorana Topology Simulation")
    
    st.markdown("""
    ### Majorana Fermions: The Topological Quantum Particles
    
    **Majorana fermions** are exotic particles that are their own antiparticles. In the context of quantum computing, 
    Majorana zero modes (MZMs) are quasiparticle excitations that appear at the boundaries of topological superconductors.
    
    These MZMs have several remarkable properties that make them ideal for our framework:
    
    1. **Topological Protection**: They're protected by the topology of the system, making them highly resistant to local perturbations
    2. **Non-Abelian Statistics**: When braided around each other, they follow non-Abelian statistics, allowing for topological quantum computation
    3. **Delocalized Nature**: Information encoded in MZMs is spread out, making it naturally fault-tolerant
    4. **Quantum Memory**: They can serve as stable quantum memory, maintaining coherence for extended periods
    
    In our framework, the nodes in the distribution matrix can represent locations where Majorana zero modes might exist, and 
    the harmonic oscillations represent ways to manipulate and measure these exotic quantum states.
    """)
    
    st.markdown("""
    ### Simulation Interface
    
    Below is a simplified simulation of how information might propagate through the topological Majorana system. This 
    demonstration shows how quantum data encoded using frequency shift keying moves through the nodal network, following 
    paths defined by the distribution matrix.
    """)
    
    # Create simulation settings
    col1, col2 = st.columns(2)
    
    with col1:
        nodes = st.slider("Number of Nodes", 5, 20, 12, key="sim_nodes")
        coherence = st.slider("Coherence Level", 0.1, 1.0, 0.8, key="sim_coherence")
    
    with col2:
        noise = st.slider("Environmental Noise", 0.0, 1.0, 0.3, key="sim_noise")
        data_bits = st.text_input("Data to Encode (binary)", "1010110101", key="sim_data")
    
    # Run simulation button
    if st.button("Run Simulation", key="run_sim"):
        run_topology_simulation(nodes, coherence, noise, data_bits)

def run_topology_simulation(nodes, coherence, noise, data_bits):
    """Run a simulation of the quantum topology system"""
    # Validate input data
    if not all(bit in '01' for bit in data_bits):
        st.error("Data must be binary (containing only 0 and 1)")
        return
    
    st.info("Simulating quantum data propagation through the topological nodal network...")
    
    # Create a graph for the simulation
    G = nx.watts_strogatz_graph(n=nodes, k=4, p=0.3)
    
    # Create positions on a 2D lattice with some randomness
    pos = {}
    grid_size = int(np.ceil(np.sqrt(nodes)))
    positions_list = []
    
    for i in range(grid_size):
        for j in range(grid_size):
            positions_list.append((i + np.random.rand() * 0.3, j + np.random.rand() * 0.3))
    
    positions_list = positions_list[:nodes]
    
    for i, node in enumerate(G.nodes()):
        pos[node] = positions_list[i]
    
    # Create node attributes based on the data bits
    data_array = np.array([int(bit) for bit in data_bits])
    node_data = {}
    frequencies = {}
    phases = {}
    
    for i, node in enumerate(G.nodes()):
        # Assign data values cyclically to nodes
        data_idx = i % len(data_array)
        node_data[node] = data_array[data_idx]
        
        # Assign frequencies - higher for 1, lower for 0
        base_freq = 1.0 + (0.5 * node_data[node])
        # Add some noise based on the noise parameter
        frequencies[node] = base_freq + (np.random.rand() - 0.5) * noise * 0.5
        
        # Assign random phases
        phases[node] = np.random.rand() * 2 * np.pi
    
    # Create edge attributes
    coupling = {}
    for u, v in G.edges():
        # Higher coupling for nodes with same data, lower for different
        base_coupling = 0.8 if node_data[u] == node_data[v] else 0.3
        # Modify by coherence and add noise
        coupling[(u, v)] = min(1.0, base_coupling * coherence + (np.random.rand() - 0.5) * noise * 0.2)
        coupling[(v, u)] = coupling[(u, v)]  # Symmetric coupling
    
    # Simulate information propagation
    # In a real system, this would involve quantum mechanical calculations
    # Here, we'll visualize how the system would hypothetically behave
    
    # Prepare for animation frames
    frames = 10
    node_colors_frames = []
    edge_colors_frames = []
    
    # Initial state
    initial_colors = [0.3 + 0.7 * node_data[node] for node in G.nodes()]
    node_colors_frames.append(initial_colors)
    
    initial_edge_colors = [coupling[(u, v)] for u, v in G.edges()]
    edge_colors_frames.append(initial_edge_colors)
    
    # Propagate information
    for frame in range(1, frames):
        new_node_colors = []
        
        # Calculate new node states based on neighbors and coupling
        for node in G.nodes():
            neighbors = list(G.neighbors(node))
            if not neighbors:
                new_node_colors.append(node_colors_frames[-1][node])
                continue
                
            # Calculate influence from neighbors
            influence = 0
            for neighbor in neighbors:
                # Influence depends on coupling and neighbor state
                neighbor_idx = list(G.nodes()).index(neighbor)
                influence += coupling[(node, neighbor)] * node_colors_frames[-1][neighbor_idx]
            
            # Calculate new state (with coherence and noise factors)
            current_idx = list(G.nodes()).index(node)
            current_state = node_colors_frames[-1][current_idx]
            
            # Update based on weighted average of current state and influence
            new_state = (coherence * current_state + (1 - coherence) * (influence / len(neighbors)))
            
            # Add noise
            new_state += (np.random.rand() - 0.5) * noise * 0.2
            
            # Ensure state stays in [0, 1] range
            new_state = max(0, min(1, new_state))
            
            new_node_colors.append(new_state)
        
        node_colors_frames.append(new_node_colors)
        
        # Also update edge colors to show information flow
        new_edge_colors = []
        for idx, (u, v) in enumerate(G.edges()):
            u_idx = list(G.nodes()).index(u)
            v_idx = list(G.nodes()).index(v)
            
            # Edge color based on nodes it connects
            edge_activity = abs(node_colors_frames[-1][u_idx] - node_colors_frames[-1][v_idx])
            new_color = coupling[(u, v)] * (1 - edge_activity * 0.5)
            new_edge_colors.append(new_color)
        
        edge_colors_frames.append(new_edge_colors)
    
    # Visualize the simulation
    # Create subplots for different frames
    fig, axes = plt.subplots(2, 5, figsize=(15, 6))
    axes = axes.flatten()
    
    for f in range(frames):
        ax = axes[f]
        
        # Create a custom colormap for nodes (blue to red)
        node_cmap = LinearSegmentedColormap.from_list(
            "custom_cmap", ["blue", "red"], N=100)
        
        # Draw the graph
        nx.draw_networkx_nodes(
            G, pos, 
            node_color=node_colors_frames[f], 
            cmap=node_cmap,
            node_size=300, 
            alpha=0.8,
            ax=ax
        )
        
        # Draw edges with colors
        edge_cmap = plt.cm.Greys
        edges = nx.draw_networkx_edges(
            G, pos, 
            edge_color=edge_colors_frames[f],
            width=2, 
            alpha=0.6, 
            edge_cmap=edge_cmap,
            ax=ax
        )
        
        # Draw node labels
        labels = {node: str(node_data[node]) for node in G.nodes()}
        nx.draw_networkx_labels(
            G, pos, 
            labels=labels, 
            font_size=10, 
            font_color="white",
            ax=ax
        )
        
        ax.set_title(f"Frame {f+1}")
        ax.axis('off')
    
    plt.tight_layout()
    st.pyplot(fig)
    
    # Display analysis of the simulation
    st.subheader("Simulation Results")
    
    # Calculate average final state
    final_states = node_colors_frames[-1]
    avg_state = np.mean(final_states)
    state_std = np.std(final_states)
    
    # Calculate data preservation
    initial_binary = [1 if c > 0.5 else 0 for c in node_colors_frames[0]]
    final_binary = [1 if c > 0.5 else 0 for c in final_states]
    preservation = sum(1 for i, f in zip(initial_binary, final_binary) if i == f) / len(initial_binary)
    
    # Results table
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Coherence Maintained", f"{coherence:.2f}", 
                 delta=f"{coherence - noise:.2f}" if coherence > noise else f"-{noise - coherence:.2f}",
                 delta_color="normal")
        st.metric("Data Preservation", f"{preservation:.1%}", 
                 delta=f"{preservation - 0.5:.1%}" if preservation > 0.5 else f"-{0.5 - preservation:.1%}",
                 delta_color="normal")
    
    with col2:
        st.metric("System Final State", f"{avg_state:.2f}", 
                 delta=f"±{state_std:.2f}",
                 delta_color="off")
        st.metric("System Stability", f"{max(0, 1 - state_std - noise):.2f}", 
                 delta=f"-{noise:.2f}",
                 delta_color="inverse")
    
    # Analysis of results
    st.markdown(f"""
    ### Analysis
    
    The simulation demonstrates how data encoded in the nodal topology propagates through the system:
    
    - Initial data bits: `{data_bits}`
    - Nodes: {nodes}
    - Coherence level: {coherence:.2f}
    - Environmental noise: {noise:.2f}
    
    **Key Observations:**
    
    - {"The system maintained good coherence despite noise." if preservation > 0.7 else "The system struggled to maintain coherence under noise."}
    - {"Information was well-preserved across the network." if preservation > 0.8 else "Some information was lost during propagation."}
    - {"The topology provided effective protection against decoherence." if coherence > noise + 0.3 else "The topology provided limited protection against noise."}
    
    In a true Majorana topological system, the information would be encoded in the non-local properties 
    of the system, making it even more robust against local disturbances than demonstrated here.
    """)
"""