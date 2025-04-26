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
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Concept Overview", 
        "Nodal Distribution Matrix", 
        "Harmonic Oscillation", 
        "Harmonic Symphony Concept",
        "Animated Visualization",
        "Simulation"
    ])
    
    with tab1:
        render_concept_overview()
    
    with tab2:
        render_nodal_distribution()
        
    with tab3:
        render_harmonic_oscillation()
        
    with tab4:
        render_harmonic_symphony_concept()
        
    with tab5:
        from components.harmonic_symphony_animation import render_harmonic_animation
        render_harmonic_animation()
        
    with tab6:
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
    
def render_harmonic_symphony_concept():
    """Render the Harmonic Symphony Concept section in detail with real-world analogies"""
    st.header("Harmonic Symphony: Quantum Coherence Through Musical Analogy")
    
    # Create tabs for detailed concept and integration with topology
    harmonic_tab, integration_tab = st.tabs(["Harmonic Symphony Concept", "Musical Theory Integration"])
    
    # Handle the Musical Theory Integration tab
    with integration_tab:
        st.subheader("Music Theory Tree and Klein's Quartic Topology Integration")
        
        st.markdown("""
        ### Nodal Distribution Based on Music Theory
        
        The Music Theory Tree diagram provides an excellent template for how to position nodes within our 
        Klein's quartic topology. This creates a perfect integration of musical theory with quantum topology, 
        enhancing both the mathematical coherence and practical functionality of our system.
        """)
        
        # Display the Music Theory Tree image
        st.image("assets/music_theory_tree.png", caption="Music Theory Tree: C Major Scale, Triads, & Relative Modes", use_container_width=True)
        
        st.markdown("""
        ### Integrating Music Theory with Quantum Topology
        
        The Music Theory Tree diagram demonstrates several important principles that we've implemented in our Klein's quartic topology:
        
        1. **Nodes at Harmonic Intersections**: In our topology, we position nodes at the intersections of harmonic relationships, 
           just as the notes in the Music Theory Tree are positioned at the intersections of musical relationships
           
        2. **Logarithmic Distribution**: The logarithmic distribution of nodes from facet points in our topology mirrors 
           the logarithmic relationship between musical frequencies (each octave doubles the frequency)
           
        3. **Symmetry and Group Operations**: The symmetry of the Music Theory Tree (with 7 modes and 12 tones) aligns with
           the 168 symmetry operations (PSL(2,7)) of Klein's quartic
           
        4. **Hohmann Transfer Orbits**: The concept of Hohmann transfer orbits in our system creates optimal pathways between
           nodes, similar to how the Music Theory Tree shows optimal pathways between related keys and modes
        """)
        
        # Show integration visualization
        st.subheader("Music Theory to Quantum Topology Mapping")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("""
            #### Musical Elements to Quantum Topology Mapping
            
            | Musical Element | Quantum Topology Equivalent | Function |
            |---|---|---|
            | Tonic (Root Note) | Facet Points | Central access points that define the system |
            | Circle of Fifths | Hohmann Transfer Orbits | Optimal pathways between harmonically related points |
            | Chord Triads | Node Clusters | Functional groups of nodes that work together |
            | Modes (Ionian, Dorian, etc.) | Dimensional Layers | Different frames of reference in the same topology |
            | Harmonics | Quantum Entanglement | Physical connections between related nodes |
            | Resonance | Coherence | System-wide stability through reinforcing relationships |
            """)
            
            st.markdown("""
            #### Benefits of this Integration
            
            1. **Intuitive Organization**: Musicians and physicists can both understand the system through their domain knowledge
            
            2. **Mathematically Sound**: Both music theory and Klein's quartic topology are based on group theory and symmetry operations
            
            3. **Optimized Information Flow**: Like music, information flows naturally along harmonic pathways
            
            4. **Natural Error Correction**: Harmonic relationships provide redundancy and error protection
            """)
        
        with col2:
            # Add a visualization that shows how musical relationships map to Klein's quartic
            st.markdown("#### Visual Mapping of Musical Elements to Topology")
            
            st.markdown("""
            The visualization below shows how a C major scale (C, D, E, F, G, A, B) maps to facet points on our topology, 
            with harmonically related notes (like perfect fifths: C-G, G-D, etc.) connected by Hohmann transfer orbits.
            
            Each note's tonal relationships create a unique nodal distribution pattern, forming a consistent mathematical
            structure that leverages the symmetries of both music theory and Klein's quartic topology.
            """)
            
            # Show integration diagram
            st.image("assets/music_theory_integration.png", caption="Music Theory Integration with Klein's Quartic Topology", use_container_width=True)
            
            st.info("""
            When we position nodes based on musical theory principles within the Klein's quartic topology, we achieve:
            
            1. Enhanced coherence due to natural harmonic relationships
            2. Improved error correction through redundant encoding
            3. More intuitive understanding of the quantum system
            4. Optimal information pathways through natural frequency relationships
            """)
        
        # Show implementation impact
        st.subheader("Implementation in the Visualization")
        
        st.markdown("""
        Our updated node distribution in the Klein's quartic visualization now follows principles from the Music Theory Tree:
        
        1. The facet points are positioned at locations corresponding to the 7 modes (Ionian, Dorian, etc.) or the 12 tones (C, C#, D, etc.)
        2. Nodes are distributed using logarithmic patterns that mirror the harmonic relationships in music
        3. The sound lasers at facet points initialize sequences that follow musical patterns, creating natural coherence
        4. The connections between nodes follow the same relationships as those between musical notes (particularly the circle of fifths)
        
        This approach creates a logical tree nodal convergence point structure that utilizes Hohmann transfer orbit concepts
        to multiplex arrays logarithmically in our symphonic system.
        """)
    
    with harmonic_tab:
        st.markdown("""
        ## The Symphony Analogy in Detail
        
        The concept of a "harmonic symphony" provides a powerful framework for understanding this quantum system. 
        Just as a symphony orchestra creates complex, coherent music through the coordinated interplay of multiple 
        instruments, our quantum topology creates robust, coherent quantum states through the coordinated oscillation 
        of multiple nodes.
        """)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("Musical Analogies")
            
            st.markdown("""
            ### Orchestra Structure → Nodal Topology
            
            In an orchestra, instruments are arranged in specific sections (strings, woodwinds, brass, percussion), 
            each with their own role. Similarly, in our quantum topology, nodes are arranged in a specific geometric 
            configuration that defines their relationships and interactions.
            
            ### Musical Score → Nodal Distribution Matrix
        
        The symphony's musical score precisely defines when and how each instrument plays. Similarly, our nodal 
        distribution matrix precisely defines how each node oscillates and couples with other nodes.
        
        ### Harmonic Relationships → Quantum Entanglement
        
        In music, harmonious combinations of frequencies create pleasing, stable sounds. When notes are harmonically 
        related (at frequency ratios of 1:2, 2:3, etc.), they reinforce each other. In our quantum system, harmonically 
        related oscillations of nodes create stable, reinforcing patterns that maintain quantum coherence.
        
        ### Resonance → Coherence Amplification
        
        In music, resonance occurs when vibrations match a natural frequency of an object, creating a stronger vibration. 
        In our system, when node oscillations are in resonance, they can amplify and reinforce quantum states, enhancing 
        coherence against decoherence effects.
        """)
        
    with col2:
        st.subheader("Real-World Applications")
        
        st.markdown("""
        ### Error Correction
        
        Just as a trained ear can fill in missing notes in a familiar melody, the harmonic relationships in our system allow 
        for natural error correction. If noise disrupts some nodes, the harmonic relationships allow the system to reconstruct 
        the intended state.
        
        ### Noise Resilience
        
        Orchestra conductors can maintain the coherence of a musical piece even in noisy environments (like outdoor concerts). 
        Similarly, our symphonic quantum system can maintain coherence even in noisy quantum environments by leveraging the 
        natural reinforcement of harmonically related frequencies.
        
        ### Information Multiplexing
        
        Just as a radio can transmit multiple stations at different frequencies without interference, our system can encode multiple 
        quantum channels simultaneously through different harmonic frequencies without destructive interference.
        
        ### Dynamic Adaptability
        
        Just as a jazz ensemble can adapt and respond to changes in real-time while maintaining musical coherence, our quantum system 
        can dynamically adjust to changing conditions while maintaining quantum coherence.
        """)
    
    # Add interactive visualization demonstrating the concept
    st.subheader("Harmonic Symphony Visualization")
    
    # Create controls for visualization
    st.markdown("""
    Adjust the parameters below to see how different harmonic relationships affect the overall coherence of the system.
    Think of this as adjusting instruments in an orchestra to create different harmonic effects.
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        base_freq = st.slider("Base Frequency", 1, 5, 2, key="sym_base_freq")
    with col2:
        harm_type = st.selectbox("Harmonic Type", ["Perfect", "Partial", "Dissonant"], key="sym_harm_type")
    with col3:
        noise_level = st.slider("Noise Level", 0.0, 1.0, 0.2, key="sym_noise")
    
    # Generate harmonic symphony visualization
    generate_harmonic_symphony_visualization(base_freq, harm_type, noise_level)
    
    # Add explanation of the real-world relevance
    st.markdown("""
    ## Practical Applications
    
    The harmonic symphony concept has several practical applications in quantum computing:
    
    ### 1. Quantum Memory
    
    The topological and harmonic properties of this system make it ideal for storing quantum information for extended 
    periods, resistant to decoherence. Just as a memorable melody is resilient to noise and distortion, quantum information 
    encoded in harmonic patterns is resilient to environmental disturbances.
    
    ### 2. Quantum Communication
    
    The system's ability to maintain coherence over distance makes it promising for quantum communication channels. The 
    holographic property means information can be distributed and recovered even if parts of the channel are disrupted, 
    similar to how we can recognize a piece of music even if some notes are missing.
    
    ### 3. Quantum Computing
    
    For quantum computing, the harmonic approach provides a new paradigm for implementing quantum gates and algorithms. 
    Operations could be performed by modulating the frequency patterns and phase relationships of the nodes, similar to 
    how a composer creates different effects by changing the harmonic relationships between instruments.
    
    ### 4. Quantum Sensing
    
    The sensitivity of harmonic patterns to specific perturbations makes this system promising for quantum sensing 
    applications. Just as a trained musician can detect subtle changes in pitch or timing, our quantum system can detect 
    subtle changes in its environment, potentially enabling high-precision sensors.
    """)

def generate_harmonic_symphony_visualization(base_freq, harm_type, noise_level):
    """Generate visualization of the harmonic symphony concept"""
    # Set up time axis
    t = np.linspace(0, 4, 1000)
    
    # Set up frequencies based on harmonic type
    if harm_type == "Perfect":
        # Perfect harmonic relationships (1:2:3:4...)
        freqs = [base_freq * i for i in range(1, 5)]
        phase_coherence = 0.95
    elif harm_type == "Partial":
        # Partially harmonic relationship
        freqs = [base_freq * i * (1 + 0.05 * np.random.rand()) for i in range(1, 5)]
        phase_coherence = 0.7
    else:  # Dissonant
        # Dissonant relationships
        freqs = [base_freq * (i + 0.3 * np.random.rand()) for i in range(1, 5)]
        phase_coherence = 0.4
    
    # Generate base signals
    signals = []
    for i, freq in enumerate(freqs):
        # Add base signal
        signal = np.sin(2 * np.pi * freq * t + (1-phase_coherence) * np.random.rand() * np.pi)
        
        # Add noise
        if noise_level > 0:
            signal += noise_level * (np.random.rand(len(t)) - 0.5)
        
        signals.append(signal)
    
    # Calculate combined signal
    combined = np.zeros_like(t)
    for signal in signals:
        combined += signal
    
    # Calculate coherence metric - higher for more coherent systems
    # Use autocorrelation as a proxy for coherence
    autocorr = np.correlate(combined, combined, mode='same')
    max_autocorr = np.max(autocorr[len(autocorr)//2:len(autocorr)//2 + 100])
    normalized_autocorr = max_autocorr / autocorr[len(autocorr)//2]
    coherence_metric = normalized_autocorr * (1 - noise_level/2) * (1 if harm_type == "Perfect" else 0.7 if harm_type == "Partial" else 0.4)
    
    # Create visualization
    fig = plt.figure(figsize=(10, 8))
    
    # Create grid for plots
    gs = plt.GridSpec(3, 2, height_ratios=[1, 1, 2])
    
    # Plot individual oscillators
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.plot(t[:300], signals[0][:300], 'b-')
    ax1.set_title(f'Oscillator 1 (f = {freqs[0]:.2f} Hz)')
    ax1.set_ylim(-2, 2)
    ax1.set_yticks([-1, 0, 1])
    ax1.set_xticks([])
    
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.plot(t[:300], signals[1][:300], 'g-')
    ax2.set_title(f'Oscillator 2 (f = {freqs[1]:.2f} Hz)')
    ax2.set_ylim(-2, 2)
    ax2.set_yticks([-1, 0, 1])
    ax2.set_xticks([])
    
    ax3 = fig.add_subplot(gs[1, 0])
    ax3.plot(t[:300], signals[2][:300], 'r-')
    ax3.set_title(f'Oscillator 3 (f = {freqs[2]:.2f} Hz)')
    ax3.set_ylim(-2, 2)
    ax3.set_yticks([-1, 0, 1])
    ax3.set_xticks([])
    
    ax4 = fig.add_subplot(gs[1, 1])
    ax4.plot(t[:300], signals[3][:300], 'm-')
    ax4.set_title(f'Oscillator 4 (f = {freqs[3]:.2f} Hz)')
    ax4.set_ylim(-2, 2)
    ax4.set_yticks([-1, 0, 1])
    ax4.set_xticks([])
    
    # Plot combined "symphony"
    ax5 = fig.add_subplot(gs[2, :])
    ax5.plot(t[:300], combined[:300], 'k-')
    ax5.set_title('Combined Harmonic Symphony')
    ax5.set_ylim(-6, 6)
    ax5.set_xlabel('Time (s)')
    
    plt.tight_layout()
    st.pyplot(fig)
    
    # Display coherence metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("System Coherence", f"{coherence_metric:.2f}", 
                 delta=f"{coherence_metric - 0.5:.2f}", 
                 delta_color="normal" if coherence_metric > 0.5 else "inverse")
    
    with col2:
        st.metric("Harmonic Quality", 
                 "Excellent" if harm_type == "Perfect" else "Good" if harm_type == "Partial" else "Poor",
                 delta="Optimal" if harm_type == "Perfect" else "Sub-optimal" if harm_type == "Partial" else "Dissonant",
                 delta_color="normal" if harm_type == "Perfect" else "off" if harm_type == "Partial" else "inverse")
    
    with col3:
        st.metric("Noise Resilience", 
                 f"{(1 - noise_level) * 100:.1f}%", 
                 delta=f"{-noise_level * 100:.1f}%" if noise_level > 0 else "No noise",
                 delta_color="inverse" if noise_level > 0.2 else "normal")
    
    # Add explanation
    st.markdown(f"""
    *The visualization shows how {harm_type.lower()} harmonic relationships between oscillators create a {"coherent" if coherence_metric > 0.6 else "partially coherent" if coherence_metric > 0.4 else "non-coherent"} system, 
    even in the presence of {noise_level * 100:.0f}% background noise. This illustrates how quantum information could be encoded and preserved 
    in such a harmonic system.*
    
    *In a real quantum implementation:*
    
    - *Each oscillator would represent a quantum node (potentially a Majorana zero mode)*
    - *The frequencies and phases would encode quantum states*
    - *The harmonic relationships would provide error protection*
    - *The combined "symphony" represents the distributed quantum information*
    """)

def render_simulation():
    """Render the simulation section"""
    st.header("Advanced Topological Quantum Framework")
    
    tab1, tab2 = st.tabs(["Majorana Topology Simulation", "Klein's Quartic Topology"])
    
    with tab1:
        st.subheader("Majorana Fermions: The Topological Quantum Particles")
        
        st.markdown("""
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
    
    with tab2:
        st.subheader("Klein's Quartic Topology")
        
        st.markdown("""
        ### Multidimensional Mapping with Klein's Quartic
        
        The **Klein's quartic** is a compact Riemann surface of genus 3 with the highest possible order automorphism group for this genus. 
        This complex mathematical structure provides an ideal framework for our multidimensional holographic quantum topology.
        
        Key features of our Klein's quartic implementation:
        
        1. **Nodal Distribution Schemas**: We distribute nodes throughout the topological structure according to logarithmic patterns
        2. **Facet Azimuth Access**: Information access occurs through strategic facet points, creating a multidimensional interface
        3. **Sound Laser Integration**: Each facet contains sound laser entry points that initialize multidimensional coding sequences
        4. **Geometric Optimization**: Different geometric structures (tetrahedron, octahedron, spherical faceted designs) optimize for specific functions
        
        This advanced topology creates a densely packed, logarithmically designed multidimensional holographic array that can encode and process 
        quantum information with unprecedented coherence and fault tolerance.
        """)
        
        # Create Kleins quartic simulation settings
        col1, col2 = st.columns(2)
        
        with col1:
            topology_type = st.selectbox(
                "Geometric Structure",
                ["Klein's Quartic", "Octahedron", "Tetrahedron", "Spherical Faceted"],
                index=0,
                key="topology_type"
            )
            
            facet_count = st.slider(
                "Facet Points", 
                min_value=4, 
                max_value=24, 
                value=8, 
                step=4,
                key="facet_count"
            )
        
        with col2:
            node_density = st.slider(
                "Node Density",
                min_value=1,
                max_value=10,
                value=5,
                key="node_density"
            )
            
            dimension_count = st.slider(
                "Dimensional Layers",
                min_value=2,
                max_value=7,
                value=3,
                key="dimension_count"
            )
        
        # Mathematical foundations explanation
        with st.expander("Mathematical Foundations"):
            st.markdown("""
            ### Mathematical Verification of Topology Framework
            
            The implementation of our topological structures, including Klein's quartic, is based on established mathematical principles:
            
            #### Klein's Quartic Representation
            The Klein quartic can be represented by the equation:
            
            $$x^3y + y^3z + z^3x = 0$$
            
            in complex projective space. This structure has genus 3 and 168 symmetries (PSL(2,7)), making it ideal for our nodal framework.
            
            #### Facet Distribution and Nodal Mapping
            For a structure with $F$ facets and nodal density $ρ$, the distribution of nodes follows a logarithmic pattern described by:
            
            $$N(r) = ρ \cdot F \cdot \ln(1 + r)$$
            
            where $r$ is the distance from a facet point. This ensures denser node placement near facet points for information access.
            
            #### Sound Laser Integration
            Each facet point initiates sequences using the principle of constructive wave interference. For a wave with frequency $f$ and phase $φ$, the coherent superposition at nodal point $n$ is:
            
            $$A_n = \sum_{i=1}^{F} A_i \cos(2\pi f_i t + φ_i + d_{in})$$
            
            where $d_{in}$ is the path difference from facet $i$ to node $n$.
            
            #### Dimensional Layering
            With $D$ dimensions, each layer creates a phase space that follows Klein's quartic constraints while maintaining coherent relationships through:
            
            $$L_d(x,y,z) = \{(x,y,z) \in \mathbb{C}P^2 : x^3y + y^3z + z^3x = α_d\}$$
            
            where $α_d$ is a parameter specific to dimension $d$.
            """)
            
            # Show a simple mathematical verification
            st.subheader("Mathematical Verification")
            st.latex(r'''
            \begin{align}
            \text{For a system with } F &= 8 \text{ facets, density } ρ = 5, \text{ and dimensions } D = 3:\\
            \text{Total nodes } &\approx ρ \cdot F \cdot \sum_{d=1}^{D} \ln(1 + d) \\
            &\approx 5 \cdot 8 \cdot (0.693 + 1.099 + 1.386) \\
            &\approx 5 \cdot 8 \cdot 3.178 \\
            &\approx 127.12 \text{ nodes}
            \end{align}
            ''')
            
            st.markdown("""
            This creates an efficiently distributable nodal network that can maintain coherence through topological protection
            and harmonic relationships between nodes, validating our approach.
            """)
        
        # Visualize button
        if st.button("Visualize Topology", key="viz_topology"):
            try:
                visualize_kleins_quartic_topology(topology_type, facet_count, node_density, dimension_count)
            except Exception as e:
                st.error(f"Error visualizing topology: {str(e)}")
                st.info("Try adjusting parameters or selecting a different topology type.")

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

def visualize_kleins_quartic_topology(topology_type, facet_count, node_density, dimension_count):
    """
    Visualize Klein's quartic or other geometric topologies for quantum computing.
    
    Args:
        topology_type: Type of geometric structure to visualize
        facet_count: Number of facet points in the structure
        node_density: Density of nodes per facet point
        dimension_count: Number of dimensional layers
    """
    st.subheader(f"{topology_type} Topological Structure")
    
    # Create a description based on the selected topology
    if topology_type == "Klein's Quartic":
        description = f"""
        The visualization below represents a **Klein's quartic** topology with:
        - {facet_count} facet points, each serving as a sound laser entry point
        - Node density factor of {node_density} (higher density means more nodes per facet)
        - {dimension_count} dimensional layers for multidimensional information encoding
        
        The Klein's quartic provides optimal topology for quantum information processing due to its 
        168 symmetries (maximum possible for genus 3) and compact structure.
        """
    elif topology_type == "Octahedron":
        description = f"""
        The visualization below represents an **Octahedral** topology with:
        - {facet_count} facet points at the vertices of the octahedron
        - Node density factor of {node_density} (higher density means more nodes per facet)
        - {dimension_count} dimensional layers for multidimensional information encoding
        
        The octahedral structure provides balanced symmetry with 8 faces, making it suitable for 
        applications requiring equal distribution of information access points.
        """
    elif topology_type == "Tetrahedron":
        description = f"""
        The visualization below represents a **Tetrahedral** topology with:
        - {facet_count} facet points at the vertices of the tetrahedron
        - Node density factor of {node_density} (higher density means more nodes per facet)
        - {dimension_count} dimensional layers for multidimensional information encoding
        
        The tetrahedral structure provides minimal complexity with maximum stability, ideal for 
        fundamental quantum operations requiring high coherence.
        """
    else:  # Spherical Faceted
        description = f"""
        The visualization below represents a **Spherical Faceted** topology with:
        - {facet_count} facet points distributed evenly over the sphere
        - Node density factor of {node_density} (higher density means more nodes per facet)
        - {dimension_count} dimensional layers for multidimensional information encoding
        
        The spherical structure provides uniform coverage in all directions, ideal for 
        quantum applications requiring omnidirectional information access.
        """
    
    st.markdown(description)
    
    # Calculate total nodes based on our mathematical formula
    total_nodes = int(node_density * facet_count * sum([np.log(1 + d) for d in range(1, dimension_count + 1)]))
    
    # Show the network information
    st.info(f"Total nodes in the network: {total_nodes}")
    
    # Create visualization based on topology type
    try:
        if topology_type == "Klein's Quartic":
            visualize_kleins_quartic(facet_count, node_density, dimension_count)
        elif topology_type == "Octahedron":
            visualize_octahedron(facet_count, node_density, dimension_count)
        elif topology_type == "Tetrahedron":
            visualize_tetrahedron(facet_count, node_density, dimension_count)
        else:  # Spherical Faceted
            visualize_spherical_faceted(facet_count, node_density, dimension_count)
            
        # Add computational metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Coherence Factor", f"{min(0.95, 0.5 + dimension_count * 0.1):.2f}")
        with col2:
            st.metric("Information Density", f"{node_density * dimension_count:.1f} qubits/unit")
        with col3:
            st.metric("Topological Protection", f"{min(0.99, 0.7 + facet_count/100):.2f}")
            
        # Add theoretical applications
        st.subheader("Theoretical Applications")
        
        # Different applications based on the topology
        if topology_type == "Klein's Quartic":
            applications = """
            - **Quantum Error Correction**: The high symmetry count enables robust error correction codes
            - **Holographic Quantum Memory**: Information stored across the topology remains accessible even if portions are lost
            - **Distributed Quantum Computing**: Ideal for computational tasks that benefit from parallel processing
            - **Quantum Communication Networks**: Provides multiple secure channels through topological protection
            """
        elif topology_type == "Octahedron":
            applications = """
            - **Balanced Quantum Routing**: Equal-length paths between nodes enable uniform signal propagation
            - **Quantum State Preparation**: Six-fold symmetry enables efficient state initialization
            - **3D Quantum Circuit Layout**: Natural mapping to three-dimensional quantum circuit designs
            - **Quantum Simulation**: Well-suited for simulating crystalline structures with octahedral symmetry
            """
        elif topology_type == "Tetrahedron":
            applications = """
            - **High-Coherence Quantum Memory**: Minimal structure maximizes coherence time
            - **Fundamental Quantum Gates**: Four-vertex structure maps naturally to two-qubit operations
            - **Quantum Bootstrapping**: Ideal for initializing more complex quantum systems
            - **Quantum State Tomography**: Provides minimal complete basis for reconstructing quantum states
            """
        else:  # Spherical Faceted
            applications = """
            - **Omnidirectional Quantum Sensing**: Uniform coverage enables detection from any direction
            - **Scalable Quantum Networks**: Can be expanded by adding facets without changing the overall structure
            - **Quantum Field Simulations**: Natural mapping to field equations on spherical boundaries
            - **Quantum Navigation Systems**: Provides reference framework for quantum positioning algorithms
            """
            
        st.markdown(applications)
        
    except Exception as e:
        st.error(f"Error generating visualization: {str(e)}")
        st.warning("The selected parameters may be creating a structure that's too complex to visualize. Try reducing the node density or dimension count.")

def visualize_kleins_quartic(facet_count, node_density, dimension_count):
    """
    Visualize Klein's quartic topology with the specified parameters.
    Integrates musical theory principles into nodal distribution.
    """
    # Create a 3D plot for the Klein's quartic
    # Note: This is a simplified visualization as the actual Klein's quartic exists in 7D
    
    # Create the base parameters for Klein's quartic representation
    n_points = 1000
    theta = np.linspace(0, 2*np.pi, n_points)
    phi = np.linspace(0, 2*np.pi, n_points)
    THETA, PHI = np.meshgrid(theta, phi)
    
    # Klein's quartic approximation in 3D with expanded scale to contain all nodes
    # Using the fundamental domain in hyperbolic space mapped to 3D
    # Increase the base radius to 3 and the variation amplitude to better contain nodes
    r = 3 + np.sin(7*THETA) * np.sin(3*PHI) * 0.8
    x = r * np.cos(THETA) * np.sin(PHI)
    y = r * np.sin(THETA) * np.sin(PHI)
    z = r * np.cos(PHI)
    
    # Calculate the maximum radius of the surface for node containment checking
    max_radius = 3.8  # Maximum possible radius based on our equation
    
    # Create facet points - positioned according to musical principles
    # For facet_count = 7, we use the 7 modes of the major scale
    # For facet_count = 12, we use the 12 tones of the chromatic scale
    # For other values, we distribute evenly but maintain musical principles
    
    # Define the standard 7 modes positions (Ionian, Dorian, Phrygian, Lydian, Mixolydian, Aeolian, Locrian)
    # These are arranged in a musically meaningful pattern (circle of fifths relationships)
    mode_positions_7 = [
        (0.0, 0.0, 1.0),      # Ionian (C) - top
        (0.866, 0.0, 0.5),    # Mixolydian (G) - top right
        (0.433, 0.75, 0.5),   # Dorian (D) - middle right
        (0.0, 0.866, -0.5),   # Aeolian (A) - bottom
        (-0.433, 0.75, 0.5),  # Phrygian (E) - middle left
        (-0.866, 0.0, 0.5),   # Locrian (B) - top left
        (0.0, 0.5, 0.0),      # Lydian (F) - center
    ]
    
    # Define chromatic scale positions (12 semitones, arranged in circle of fifths)
    fifths_order = [0, 7, 2, 9, 4, 11, 6, 1, 8, 3, 10, 5]  # C, G, D, A, E, B, F#, C#, G#, D#, A#, F
    chromatic_positions_12 = []
    for i, fifth in enumerate(fifths_order):
        angle = 2 * np.pi * i / 12
        chromatic_positions_12.append((
            np.cos(angle),
            np.sin(angle),
            0.3 * np.sin(fifth / 12 * 2 * np.pi)  # Height follows wave pattern based on pitch
        ))
    
    # Position facet points musically
    facet_x = []
    facet_y = []
    facet_z = []
    
    if facet_count == 7:
        # Use the 7 modes positions directly
        for pos in mode_positions_7:
            # Scale the positions to match Klein's quartic dimensions
            # Use a smaller scale factor to ensure facets stay within the surface
            facet_x.append(pos[0] * 2.0)
            facet_y.append(pos[1] * 2.0)
            facet_z.append(pos[2] * 2.0)
    elif facet_count == 12:
        # Use the 12 chromatic positions directly
        for pos in chromatic_positions_12:
            # Scale the positions to match Klein's quartic dimensions
            # Use a smaller scale factor to ensure facets stay within the surface
            facet_x.append(pos[0] * 2.0)
            facet_y.append(pos[1] * 2.0)
            facet_z.append(pos[2] * 2.0)
    else:
        # For other facet counts, distribute using the Klein's quartic surface
        # but still maintain musical relationships where possible
        facet_indices = np.linspace(0, n_points-1, facet_count, dtype=int)
        for i in facet_indices:
            j = (i * 7) % n_points  # Use interval of perfect fifth (7 semitones) for musical relationship
            facet_x.append(x[i % n_points, j % n_points])
            facet_y.append(y[i % n_points, j % n_points])
            facet_z.append(z[i % n_points, j % n_points])
        
        # Limit to the first 'facet_count' points
        facet_x = facet_x[:facet_count]
        facet_y = facet_y[:facet_count]
        facet_z = facet_z[:facet_count]
    
    # Create nodes around each facet point following logarithmic musical distribution
    nodes_x = []
    nodes_y = []
    nodes_z = []
    node_colors = []
    facet_node_counts = []  # Track nodes per facet for visualization purposes
    
    # Create dimensional layers - each dimension represents a musical octave
    for d in range(1, dimension_count + 1):
        # Harmonic series follows a logarithmic pattern, where each
        # frequency is related to the fundamental by integer multiples
        # We use this principle for node distribution
        
        # For each facet (musical note), distribute nodes according to harmonic principles
        for facet in range(facet_count):
            # Calculate how many nodes to create for this facet in this dimension
            # using logarithmic distribution inspired by musical harmonics
            # In music, higher harmonics are less prominent (1/n falloff)
            harmonic_count = int(node_density * (1 / d) * 10)
            facet_node_counts.append(harmonic_count)
            
            for h in range(1, harmonic_count + 1):
                # Calculate node position based on harmonic number
                # The h parameter represents the harmonic number
                # In music theory, the frequency of the nth harmonic is n times the fundamental
                
                # Calculate distance using logarithmic scaling (like musical octaves)
                # log2(frequency ratio) gives the octave ratio in music
                # Reduce the maximum distance to keep nodes inside the surface
                distance = np.log2(1 + h/5) * 0.2 * d  # Reduced from 0.3 to 0.2
                
                # Direction follows musical phase relationships
                # In equal temperament, the angles between adjacent semitones are equal
                # Use the Golden Angle (derived from Fibonacci sequence seen in musical scales)
                golden_angle = np.pi * (3 - np.sqrt(5))
                theta_offset = h * golden_angle
                
                # Vertical position relates to harmonic number (higher harmonics go higher)
                phi_offset = np.pi/2 - (h / harmonic_count) * np.pi/3
                
                # Calculate final position with Hohmann transfer orbit concept
                # Hohmann orbits provide optimal paths between nodes, similar to musical voice leading
                nx = facet_x[facet] + distance * np.cos(theta_offset) * np.sin(phi_offset)
                ny = facet_y[facet] + distance * np.sin(theta_offset) * np.sin(phi_offset)
                nz = facet_z[facet] + distance * np.cos(phi_offset)
                
                # Check if node is outside the Klein's quartic boundary and adjust if needed
                node_radius = np.sqrt(nx**2 + ny**2 + nz**2)
                if node_radius > max_radius:
                    # Scale the node position to be within the boundary
                    scaling_factor = max_radius / node_radius * 0.95  # 5% safety margin
                    nx *= scaling_factor
                    ny *= scaling_factor
                    nz *= scaling_factor
                
                nodes_x.append(nx)
                nodes_y.append(ny)
                nodes_z.append(nz)
                
                # Color based on musical relationships
                # In music visualization, colors often correspond to pitch classes
                # We use position in the spectrum based on the facet (note) and octave (dimension)
                hue = (facet / facet_count)  # Position in color wheel based on note
                saturation = 0.5 + 0.5 * (h / harmonic_count)  # Saturation based on harmonic
                value = 0.5 + 0.5 * (d / dimension_count)  # Brightness based on octave/dimension
                
                # Convert to a single value for the colormap
                # Use golden ratio weighting to create aesthetically pleasing colors
                # that follow musical harmony principles
                node_colors.append(hue)
    
    # Create edges between nearby nodes
    edges_x = []
    edges_y = []
    edges_z = []
    
    # Number of connections to create
    connections = min(5000, int(len(nodes_x) * 3))  # Limit for performance
    
    for _ in range(connections):
        # Pick two random nodes
        i, j = np.random.choice(range(len(nodes_x)), 2, replace=False)
        
        # Calculate distance
        dist = np.sqrt((nodes_x[i] - nodes_x[j])**2 + (nodes_y[i] - nodes_y[j])**2 + (nodes_z[i] - nodes_z[j])**2)
        
        # Only connect if they're close enough
        if dist < 0.5:
            # Create the edge (as a line segment)
            edges_x.extend([nodes_x[i], nodes_x[j], None])
            edges_y.extend([nodes_y[i], nodes_y[j], None])
            edges_z.extend([nodes_z[i], nodes_z[j], None])
    
    # Create the figure
    fig = go.Figure()
    
    # Add the Klein's quartic surface
    fig.add_trace(go.Surface(
        x=x, y=y, z=z,
        colorscale='Viridis',
        opacity=0.3,
        showscale=False
    ))
    
    # Add facet points
    fig.add_trace(go.Scatter3d(
        x=facet_x,
        y=facet_y,
        z=facet_z,
        mode='markers',
        marker=dict(
            size=8,
            color='red',
            symbol='diamond'
        ),
        name=f'Facet Points ({facet_count})'
    ))
    
    # Add nodes
    fig.add_trace(go.Scatter3d(
        x=nodes_x,
        y=nodes_y,
        z=nodes_z,
        mode='markers',
        marker=dict(
            size=4,
            color=node_colors,
            colorscale='Plasma',
            colorbar=dict(title="Dimension Layer"),
            opacity=0.8
        ),
        name=f'Nodes ({len(nodes_x)})'
    ))
    
    # Add edges
    fig.add_trace(go.Scatter3d(
        x=edges_x,
        y=edges_y,
        z=edges_z,
        mode='lines',
        line=dict(
            color='rgba(100,100,100,0.4)',
            width=1
        ),
        name='Connections'
    ))
    
    # Update layout
    fig.update_layout(
        title=f"Klein's Quartic Topology ({len(nodes_x)} nodes, {facet_count} facets, {dimension_count} dimensions)",
        scene=dict(
            xaxis_title='X',
            yaxis_title='Y',
            zaxis_title='Z',
            aspectmode='data'
        ),
        height=700,
        margin=dict(l=0, r=0, b=0, t=30)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Add explanation of the visualization
    st.markdown(f"""
    *This visualization represents a simplified 3D projection of the Klein's quartic, which actually exists in 
    7-dimensional space. The red diamonds represent the {facet_count} facet points where sound lasers enter the system. 
    The colored dots are nodes distributed logarithmically from the facets, with colors indicating the dimension layer.
    The connections between nodes represent information pathways in the quantum topology.*
    
    *When using 7 facet points, they correspond to the 7 modes of the major scale (Ionian, Dorian, Phrygian, etc.),
    while 12 facet points correspond to the 12 tones of the chromatic scale. Node distribution follows musical principles 
    of equal temperament and harmonic series, with nodes positioned in logarithmic patterns mirroring the frequency
    relationships in musical harmonics.*
    
    *The Hohmann transfer orbit concept creates optimal pathways between nodes, similar to how the circle of fifths
    connects musical keys. Each dimension layer adds another level of encoding capacity and error protection to the system, 
    similar to how musical octaves create harmonic richness. With {dimension_count} dimensions, the system can encode 
    information with {dimension_count}x redundancy while maintaining topological protection through musical harmony principles.*
    """)

def visualize_octahedron(facet_count, node_density, dimension_count):
    """
    Visualize octahedral topology with the specified parameters.
    """
    # Create a 3D plot for an octahedron
    
    # Define vertices of a regular octahedron
    vertices = np.array([
        [1, 0, 0], [-1, 0, 0],
        [0, 1, 0], [0, -1, 0],
        [0, 0, 1], [0, 0, -1]
    ])
    
    # Define edges as pairs of vertex indices
    edges = [
        (0, 2), (0, 3), (0, 4), (0, 5),
        (1, 2), (1, 3), (1, 4), (1, 5),
        (2, 4), (2, 5), (3, 4), (3, 5)
    ]
    
    # Calculate total number of facet points
    actual_facet_count = min(facet_count, 20)  # Limit for visual clarity
    
    # Create facet points distributed over the octahedron
    facet_x = []
    facet_y = []
    facet_z = []
    
    # Place facets at vertices first
    for vertex in vertices:
        facet_x.append(vertex[0])
        facet_y.append(vertex[1])
        facet_z.append(vertex[2])
    
    # Then distribute remaining facets over the surface
    remaining = actual_facet_count - len(vertices)
    if remaining > 0:
        for i in range(remaining):
            # Random barycentric coordinates for the 8 faces
            face = np.random.randint(0, 8)
            if face == 0:
                coords = [0, 2, 4]
            elif face == 1:
                coords = [0, 3, 4]
            elif face == 2:
                coords = [0, 2, 5]
            elif face == 3:
                coords = [0, 3, 5]
            elif face == 4:
                coords = [1, 2, 4]
            elif face == 5:
                coords = [1, 3, 4]
            elif face == 6:
                coords = [1, 2, 5]
            else:
                coords = [1, 3, 5]
                
            # Random weights for barycentric coordinates
            w1, w2, w3 = np.random.random(3)
            total = w1 + w2 + w3
            w1, w2, w3 = w1/total, w2/total, w3/total
            
            # Calculate position
            v1, v2, v3 = vertices[coords[0]], vertices[coords[1]], vertices[coords[2]]
            x = w1*v1[0] + w2*v2[0] + w3*v3[0]
            y = w1*v1[1] + w2*v2[1] + w3*v3[1]
            z = w1*v1[2] + w2*v2[2] + w3*v3[2]
            
            # Normalize to surface of the octahedron
            norm = max(abs(x), abs(y), abs(z))
            x, y, z = x/norm, y/norm, z/norm
            
            facet_x.append(x)
            facet_y.append(y)
            facet_z.append(z)
    
    # Create nodes around each facet point
    nodes_x = []
    nodes_y = []
    nodes_z = []
    node_colors = []
    
    # Create dimensional layers
    for d in range(1, dimension_count + 1):
        # Number of nodes in this dimension
        dim_nodes = int(node_density * actual_facet_count * np.log(1 + d))
        
        # Create nodes distributed around facet points
        for i in range(dim_nodes):
            # Select a random facet as reference
            facet = np.random.randint(0, len(facet_x))
            
            # Distance from facet (logarithmic distribution)
            distance = np.log(1 + np.random.rand()) * d * 0.2
            
            # Random direction
            theta_offset = np.random.rand() * 2 * np.pi
            phi_offset = np.random.rand() * np.pi
            
            # Calculate position
            nx = facet_x[facet] + distance * np.cos(theta_offset) * np.sin(phi_offset)
            ny = facet_y[facet] + distance * np.sin(theta_offset) * np.sin(phi_offset)
            nz = facet_z[facet] + distance * np.cos(phi_offset)
            
            nodes_x.append(nx)
            nodes_y.append(ny)
            nodes_z.append(nz)
            
            # Color based on dimension (normalized to [0,1])
            node_colors.append(d / dimension_count)
    
    # Create edges between nearby nodes
    edges_x = []
    edges_y = []
    edges_z = []
    
    # Number of connections to create
    connections = min(5000, int(len(nodes_x) * 3))  # Limit for performance
    
    for _ in range(connections):
        # Pick two random nodes
        i, j = np.random.choice(range(len(nodes_x)), 2, replace=False)
        
        # Calculate distance
        dist = np.sqrt((nodes_x[i] - nodes_x[j])**2 + (nodes_y[i] - nodes_y[j])**2 + (nodes_z[i] - nodes_z[j])**2)
        
        # Only connect if they're close enough
        if dist < 0.3:
            # Create the edge (as a line segment)
            edges_x.extend([nodes_x[i], nodes_x[j], None])
            edges_y.extend([nodes_y[i], nodes_y[j], None])
            edges_z.extend([nodes_z[i], nodes_z[j], None])
    
    # Create octahedron edges
    octahedron_x = []
    octahedron_y = []
    octahedron_z = []
    
    for edge in edges:
        v1, v2 = vertices[edge[0]], vertices[edge[1]]
        octahedron_x.extend([v1[0], v2[0], None])
        octahedron_y.extend([v1[1], v2[1], None])
        octahedron_z.extend([v1[2], v2[2], None])
    
    # Create the figure
    fig = go.Figure()
    
    # Add the octahedron edges
    fig.add_trace(go.Scatter3d(
        x=octahedron_x,
        y=octahedron_y,
        z=octahedron_z,
        mode='lines',
        line=dict(
            color='black',
            width=4
        ),
        name='Octahedron'
    ))
    
    # Add facet points
    fig.add_trace(go.Scatter3d(
        x=facet_x,
        y=facet_y,
        z=facet_z,
        mode='markers',
        marker=dict(
            size=8,
            color='red',
            symbol='diamond'
        ),
        name=f'Facet Points ({len(facet_x)})'
    ))
    
    # Add nodes
    fig.add_trace(go.Scatter3d(
        x=nodes_x,
        y=nodes_y,
        z=nodes_z,
        mode='markers',
        marker=dict(
            size=4,
            color=node_colors,
            colorscale='Plasma',
            colorbar=dict(title="Dimension Layer"),
            opacity=0.8
        ),
        name=f'Nodes ({len(nodes_x)})'
    ))
    
    # Add edges
    fig.add_trace(go.Scatter3d(
        x=edges_x,
        y=edges_y,
        z=edges_z,
        mode='lines',
        line=dict(
            color='rgba(100,100,100,0.4)',
            width=1
        ),
        name='Connections'
    ))
    
    # Update layout
    fig.update_layout(
        title=f"Octahedral Topology ({len(nodes_x)} nodes, {len(facet_x)} facets, {dimension_count} dimensions)",
        scene=dict(
            xaxis_title='X',
            yaxis_title='Y',
            zaxis_title='Z',
            aspectmode='data'
        ),
        height=700,
        margin=dict(l=0, r=0, b=0, t=30)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Add explanation of the visualization
    st.markdown(f"""
    *This visualization represents an octahedral topology with the black lines showing the octahedron structure.
    The red diamonds represent the {len(facet_x)} facet points where sound lasers enter the system. 
    The colored dots are nodes distributed logarithmically from the facets, with colors indicating the dimension layer.
    The connections between nodes represent information pathways in the quantum topology.*
    
    *The octahedral structure provides balanced symmetry with 8 faces, making it suitable for 
    applications requiring equal distribution of information access points.*
    """)

def visualize_tetrahedron(facet_count, node_density, dimension_count):
    """
    Visualize tetrahedral topology with the specified parameters.
    """
    # Create a 3D plot for a tetrahedron
    
    # Define vertices of a regular tetrahedron
    vertices = np.array([
        [1, 1, 1], 
        [1, -1, -1], 
        [-1, 1, -1], 
        [-1, -1, 1]
    ])
    
    # Define edges as pairs of vertex indices
    edges = [
        (0, 1), (0, 2), (0, 3),
        (1, 2), (1, 3), (2, 3)
    ]
    
    # Calculate total number of facet points
    actual_facet_count = min(facet_count, 16)  # Limit for visual clarity
    
    # Create facet points distributed over the tetrahedron
    facet_x = []
    facet_y = []
    facet_z = []
    
    # Place facets at vertices first
    for vertex in vertices:
        facet_x.append(vertex[0])
        facet_y.append(vertex[1])
        facet_z.append(vertex[2])
    
    # Then distribute remaining facets over the surface
    remaining = actual_facet_count - len(vertices)
    if remaining > 0:
        for i in range(remaining):
            # Random barycentric coordinates for the 4 faces
            face = np.random.randint(0, 4)
            if face == 0:
                coords = [0, 1, 2]
            elif face == 1:
                coords = [0, 1, 3]
            elif face == 2:
                coords = [0, 2, 3]
            else:
                coords = [1, 2, 3]
                
            # Random weights for barycentric coordinates
            w1, w2, w3 = np.random.random(3)
            total = w1 + w2 + w3
            w1, w2, w3 = w1/total, w2/total, w3/total
            
            # Calculate position
            v1, v2, v3 = vertices[coords[0]], vertices[coords[1]], vertices[coords[2]]
            x = w1*v1[0] + w2*v2[0] + w3*v3[0]
            y = w1*v1[1] + w2*v2[1] + w3*v3[1]
            z = w1*v1[2] + w2*v2[2] + w3*v3[2]
            
            # Normalize to surface of the tetrahedron
            norm = np.sqrt(x*x + y*y + z*z)
            x, y, z = x/norm, y/norm, z/norm
            
            facet_x.append(x)
            facet_y.append(y)
            facet_z.append(z)
    
    # Create nodes around each facet point
    nodes_x = []
    nodes_y = []
    nodes_z = []
    node_colors = []
    
    # Create dimensional layers
    for d in range(1, dimension_count + 1):
        # Number of nodes in this dimension
        dim_nodes = int(node_density * actual_facet_count * np.log(1 + d))
        
        # Create nodes distributed around facet points
        for i in range(dim_nodes):
            # Select a random facet as reference
            facet = np.random.randint(0, len(facet_x))
            
            # Distance from facet (logarithmic distribution)
            distance = np.log(1 + np.random.rand()) * d * 0.2
            
            # Random direction
            theta_offset = np.random.rand() * 2 * np.pi
            phi_offset = np.random.rand() * np.pi
            
            # Calculate position
            nx = facet_x[facet] + distance * np.cos(theta_offset) * np.sin(phi_offset)
            ny = facet_y[facet] + distance * np.sin(theta_offset) * np.sin(phi_offset)
            nz = facet_z[facet] + distance * np.cos(phi_offset)
            
            nodes_x.append(nx)
            nodes_y.append(ny)
            nodes_z.append(nz)
            
            # Color based on dimension (normalized to [0,1])
            node_colors.append(d / dimension_count)
    
    # Create edges between nearby nodes
    edges_x = []
    edges_y = []
    edges_z = []
    
    # Number of connections to create
    connections = min(5000, int(len(nodes_x) * 3))  # Limit for performance
    
    for _ in range(connections):
        # Pick two random nodes
        i, j = np.random.choice(range(len(nodes_x)), 2, replace=False)
        
        # Calculate distance
        dist = np.sqrt((nodes_x[i] - nodes_x[j])**2 + (nodes_y[i] - nodes_y[j])**2 + (nodes_z[i] - nodes_z[j])**2)
        
        # Only connect if they're close enough
        if dist < 0.3:
            # Create the edge (as a line segment)
            edges_x.extend([nodes_x[i], nodes_x[j], None])
            edges_y.extend([nodes_y[i], nodes_y[j], None])
            edges_z.extend([nodes_z[i], nodes_z[j], None])
    
    # Create tetrahedron edges
    tetrahedron_x = []
    tetrahedron_y = []
    tetrahedron_z = []
    
    for edge in edges:
        v1, v2 = vertices[edge[0]], vertices[edge[1]]
        tetrahedron_x.extend([v1[0], v2[0], None])
        tetrahedron_y.extend([v1[1], v2[1], None])
        tetrahedron_z.extend([v1[2], v2[2], None])
    
    # Create the figure
    fig = go.Figure()
    
    # Add the tetrahedron edges
    fig.add_trace(go.Scatter3d(
        x=tetrahedron_x,
        y=tetrahedron_y,
        z=tetrahedron_z,
        mode='lines',
        line=dict(
            color='black',
            width=4
        ),
        name='Tetrahedron'
    ))
    
    # Add facet points
    fig.add_trace(go.Scatter3d(
        x=facet_x,
        y=facet_y,
        z=facet_z,
        mode='markers',
        marker=dict(
            size=8,
            color='red',
            symbol='diamond'
        ),
        name=f'Facet Points ({len(facet_x)})'
    ))
    
    # Add nodes
    fig.add_trace(go.Scatter3d(
        x=nodes_x,
        y=nodes_y,
        z=nodes_z,
        mode='markers',
        marker=dict(
            size=4,
            color=node_colors,
            colorscale='Plasma',
            colorbar=dict(title="Dimension Layer"),
            opacity=0.8
        ),
        name=f'Nodes ({len(nodes_x)})'
    ))
    
    # Add edges
    fig.add_trace(go.Scatter3d(
        x=edges_x,
        y=edges_y,
        z=edges_z,
        mode='lines',
        line=dict(
            color='rgba(100,100,100,0.4)',
            width=1
        ),
        name='Connections'
    ))
    
    # Update layout
    fig.update_layout(
        title=f"Tetrahedral Topology ({len(nodes_x)} nodes, {len(facet_x)} facets, {dimension_count} dimensions)",
        scene=dict(
            xaxis_title='X',
            yaxis_title='Y',
            zaxis_title='Z',
            aspectmode='data'
        ),
        height=700,
        margin=dict(l=0, r=0, b=0, t=30)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Add explanation of the visualization
    st.markdown(f"""
    *This visualization represents a tetrahedral topology with the black lines showing the tetrahedron structure.
    The red diamonds represent the {len(facet_x)} facet points where sound lasers enter the system. 
    The colored dots are nodes distributed logarithmically from the facets, with colors indicating the dimension layer.
    The connections between nodes represent information pathways in the quantum topology.*
    
    *The tetrahedral structure provides minimal complexity with maximum stability, ideal for 
    fundamental quantum operations requiring high coherence.*
    """)

def visualize_spherical_faceted(facet_count, node_density, dimension_count):
    """
    Visualize spherical faceted topology with the specified parameters.
    """
    # Create a 3D plot for a spherical faceted structure
    
    # Calculate total number of facet points
    actual_facet_count = min(facet_count, 24)  # Limit for visual clarity
    
    # Create facet points distributed over the sphere
    facet_x = []
    facet_y = []
    facet_z = []
    
    # Golden spiral distribution for uniform coverage
    phi = (1 + np.sqrt(5)) / 2  # Golden ratio
    
    for i in range(actual_facet_count):
        y = 1 - (i / (actual_facet_count - 1)) * 2  # y goes from 1 to -1
        radius = np.sqrt(1 - y * y)  # radius at y
        
        theta = 2 * np.pi * i / phi  # Golden angle increment
        
        x = np.cos(theta) * radius
        z = np.sin(theta) * radius
        
        facet_x.append(x)
        facet_y.append(y)
        facet_z.append(z)
    
    # Create nodes around each facet point
    nodes_x = []
    nodes_y = []
    nodes_z = []
    node_colors = []
    
    # Create dimensional layers
    for d in range(1, dimension_count + 1):
        # Number of nodes in this dimension
        dim_nodes = int(node_density * actual_facet_count * np.log(1 + d))
        
        # Create nodes distributed around facet points
        for i in range(dim_nodes):
            # Select a random facet as reference
            facet = np.random.randint(0, len(facet_x))
            
            # Distance from facet (logarithmic distribution)
            distance = np.log(1 + np.random.rand()) * d * 0.2
            
            # Random direction
            theta_offset = np.random.rand() * 2 * np.pi
            phi_offset = np.random.rand() * np.pi
            
            # Calculate position
            nx = facet_x[facet] + distance * np.cos(theta_offset) * np.sin(phi_offset)
            ny = facet_y[facet] + distance * np.sin(theta_offset) * np.sin(phi_offset)
            nz = facet_z[facet] + distance * np.cos(phi_offset)
            
            nodes_x.append(nx)
            nodes_y.append(ny)
            nodes_z.append(nz)
            
            # Color based on dimension (normalized to [0,1])
            node_colors.append(d / dimension_count)
    
    # Create edges between nearby nodes
    edges_x = []
    edges_y = []
    edges_z = []
    
    # Number of connections to create
    connections = min(5000, int(len(nodes_x) * 3))  # Limit for performance
    
    for _ in range(connections):
        # Pick two random nodes
        i, j = np.random.choice(range(len(nodes_x)), 2, replace=False)
        
        # Calculate distance
        dist = np.sqrt((nodes_x[i] - nodes_x[j])**2 + (nodes_y[i] - nodes_y[j])**2 + (nodes_z[i] - nodes_z[j])**2)
        
        # Only connect if they're close enough
        if dist < 0.3:
            # Create the edge (as a line segment)
            edges_x.extend([nodes_x[i], nodes_x[j], None])
            edges_y.extend([nodes_y[i], nodes_y[j], None])
            edges_z.extend([nodes_z[i], nodes_z[j], None])
    
    # Create sphere wireframe
    u = np.linspace(0, 2 * np.pi, 20)
    v = np.linspace(0, np.pi, 10)
    
    sphere_x = np.outer(np.cos(u), np.sin(v))
    sphere_y = np.outer(np.sin(u), np.sin(v))
    sphere_z = np.outer(np.ones(np.size(u)), np.cos(v))
    
    # Create the figure
    fig = go.Figure()
    
    # Add the sphere wireframe
    fig.add_trace(go.Surface(
        x=sphere_x,
        y=sphere_y,
        z=sphere_z,
        colorscale='Blues',
        opacity=0.2,
        showscale=False
    ))
    
    # Add facet points
    fig.add_trace(go.Scatter3d(
        x=facet_x,
        y=facet_y,
        z=facet_z,
        mode='markers',
        marker=dict(
            size=8,
            color='red',
            symbol='diamond'
        ),
        name=f'Facet Points ({len(facet_x)})'
    ))
    
    # Add nodes
    fig.add_trace(go.Scatter3d(
        x=nodes_x,
        y=nodes_y,
        z=nodes_z,
        mode='markers',
        marker=dict(
            size=4,
            color=node_colors,
            colorscale='Plasma',
            colorbar=dict(title="Dimension Layer"),
            opacity=0.8
        ),
        name=f'Nodes ({len(nodes_x)})'
    ))
    
    # Add edges
    fig.add_trace(go.Scatter3d(
        x=edges_x,
        y=edges_y,
        z=edges_z,
        mode='lines',
        line=dict(
            color='rgba(100,100,100,0.4)',
            width=1
        ),
        name='Connections'
    ))
    
    # Update layout
    fig.update_layout(
        title=f"Spherical Faceted Topology ({len(nodes_x)} nodes, {len(facet_x)} facets, {dimension_count} dimensions)",
        scene=dict(
            xaxis_title='X',
            yaxis_title='Y',
            zaxis_title='Z',
            aspectmode='data'
        ),
        height=700,
        margin=dict(l=0, r=0, b=0, t=30)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Add explanation of the visualization
    st.markdown(f"""
    *This visualization represents a spherical faceted topology with the blue surface showing the sphere structure.
    The red diamonds represent the {len(facet_x)} facet points where sound lasers enter the system. 
    The colored dots are nodes distributed logarithmically from the facets, with colors indicating the dimension layer.
    The connections between nodes represent information pathways in the quantum topology.*
    
    *The spherical structure provides uniform coverage in all directions, ideal for 
    quantum applications requiring omnidirectional information access.*
    """)