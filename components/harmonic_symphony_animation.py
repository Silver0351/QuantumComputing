"""
Harmonic Symphony Animation Component
This module provides an animated visualization of the quantum topology matrix
with harmonic oscillations, Hohmann transfer orbits, and chaotic turbulence patterns.
"""

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import networkx as nx
from matplotlib.animation import FuncAnimation
from matplotlib import colors
import io
import base64
from PIL import Image

def render_harmonic_animation():
    """Render the animated visualization section"""
    st.header("Harmonic Symphony: Animated Visualization")
    
    st.markdown("""
    ## Visual Representation of the Harmonic Symphony Concept
    
    This animation illustrates the dynamic interplay between ordered harmonic oscillations and chaotic turbulence 
    in our quantum topology matrix. The visualization demonstrates how quantum coherence is maintained through 
    Hohmann transfer orbit mechanisms even in turbulent environments.
    """)
    
    # Create tabs for different visualization aspects
    tab1, tab2, tab3 = st.tabs([
        "Node Distribution Animation", 
        "Harmonic Multiplexing", 
        "Turbulence Resilience"
    ])
    
    with tab1:
        render_node_distribution_animation()
    
    with tab2:
        render_harmonic_multiplexing()
    
    with tab3:
        render_turbulence_resilience()

def render_node_distribution_animation():
    """Render the node distribution animation"""
    st.subheader("Node Distribution in Harmonic Sequence")
    
    st.markdown("""
    This animation shows how nodes are distributed in a harmonic sequence, allowing 
    for modulation of the quantum environment. The colors represent different frequency domains,
    and the movement shows the dynamic nature of the system.
    
    The red and blue nodes form an interwoven network that represents the quantum state distribution
    across the topological space.
    """)
    
    # Generate the animation
    anim_html = generate_node_distribution_animation()
    st.components.v1.html(anim_html, height=500)
    
    st.markdown("""
    *The visualization demonstrates how anchor nodes (red) and quantum state nodes (blue) form a coherent 
    network in 3D space. The subtle movements represent oscillations at different harmonic frequencies.*
    """)

def generate_node_distribution_animation():
    """Generate an animated visualization of node distribution"""
    # Create a figure
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Set up the node distribution
    np.random.seed(42)  # For reproducibility
    n_nodes = 100
    
    # Initial positions - randomly distributed in a cube
    x = np.random.randint(0, 1000, n_nodes)
    y = np.random.randint(0, 1000, n_nodes)
    z = np.random.randint(0, 1000, n_nodes)
    
    # Determine which nodes are anchors (about 30%)
    is_anchor = np.random.choice([True, False], n_nodes, p=[0.3, 0.7])
    colors = ['red' if anchor else 'blue' for anchor in is_anchor]
    
    # Create harmonic frequencies for each node
    frequencies = np.random.uniform(0.1, 0.5, n_nodes)
    phases = np.random.uniform(0, 2 * np.pi, n_nodes)
    amplitudes = np.random.uniform(10, 30, n_nodes)
    
    # Function to update the animation
    def update(frame):
        ax.clear()
        
        # Calculate new positions based on harmonic oscillations
        dx = amplitudes * np.sin(frequencies * frame + phases)
        dy = amplitudes * np.cos(frequencies * frame + phases)
        dz = amplitudes * np.sin(frequencies * frame * 0.5 + phases)
        
        # Update positions with oscillations
        x_new = x + dx
        y_new = y + dy
        z_new = z + dz
        
        # Plot the nodes with updated positions
        ax.scatter(x_new, y_new, z_new, c=colors, alpha=0.8, s=50)
        
        # Add connecting lines between nearby nodes
        for i in range(n_nodes):
            # Connect to the 3 nearest nodes
            distances = np.sqrt((x_new - x_new[i])**2 + (y_new - y_new[i])**2 + (z_new - z_new[i])**2)
            nearest_indices = np.argsort(distances)[1:4]  # Skip self
            
            for j in nearest_indices:
                # Draw a line with color gradient
                ax.plot([x_new[i], x_new[j]], [y_new[i], y_new[j]], [z_new[i], z_new[j]], 
                       color='gray', alpha=0.3, linewidth=1)
        
        ax.set_xlabel('width')
        ax.set_ylabel('length')
        ax.set_zlabel('height')
        ax.set_title(f'Harmonic Node Distribution (frame {frame})')
        ax.set_xlim(0, 1000)
        ax.set_ylim(0, 1000)
        ax.set_zlim(0, 1000)
        
        # Add a legend
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], marker='o', color='w', label='Anchor Nodes', 
                  markerfacecolor='red', markersize=10),
            Line2D([0], [0], marker='o', color='w', label='Quantum Nodes', 
                  markerfacecolor='blue', markersize=10)
        ]
        ax.legend(handles=legend_elements, loc='upper right')
    
    # Create animation
    anim = FuncAnimation(fig, update, frames=np.arange(0, 4*np.pi, 0.2), interval=100)
    
    # Save animation as HTML
    buffer = io.BytesIO()
    plt.close()
    anim.save(buffer, writer='pillow', fps=10)
    buffer.seek(0)
    
    # Convert to a series of images for HTML animation
    images = []
    for frame in range(0, 60):
        update(frame * 0.2)
        img_buf = io.BytesIO()
        plt.savefig(img_buf, format='png', dpi=80)
        img_buf.seek(0)
        images.append(base64.b64encode(img_buf.read()).decode('utf-8'))
        plt.close()
    
    # Create HTML with animation
    html = '''
    <div style="width:100%; text-align:center;">
        <img id="animation" style="width:100%; max-width:600px; height:auto;" />
    </div>
    <script>
        var frames = %s;
        var i = 0;
        var frameCount = frames.length;
        var animElement = document.getElementById('animation');
        function updateImage() {
            animElement.src = 'data:image/png;base64,' + frames[i];
            i = (i + 1) %% frameCount;
        }
        setInterval(updateImage, 100);
        updateImage();
    </script>
    ''' % str(images)
    
    return html

def render_harmonic_multiplexing():
    """Render the harmonic multiplexing visualization"""
    st.subheader("Harmonic Sine Multiplexing with Fibonacci Spiral")
    
    st.markdown("""
    This visualization demonstrates how harmonic oscillations create sine multiplexing patterns that follow 
    a Fibonacci-like spiral through the quantum interpolation space. The colorful waves represent different 
    frequency domains that interact harmoniously.
    
    Notice how the sine waves interact to create complex interference patterns while maintaining an overall 
    coherent structure - this is the essence of the harmonic symphony in our quantum topology.
    """)
    
    # Generate animated visualization
    anim_html = generate_harmonic_multiplexing_animation()
    st.components.v1.html(anim_html, height=500)
    
    st.markdown("""
    *The animation shows how multiple sine waves of varying frequencies combine to create a complex but harmonious pattern. 
    The brightness of the points represents the constructive interference of multiple harmonic waves, while the colors 
    represent different frequency domains.*
    
    *This visual representation helps to understand how quantum information can be encoded across multiple harmonic 
    channels simultaneously without destructive interference.*
    """)

def generate_harmonic_multiplexing_animation():
    """Generate an animated visualization of harmonic sine wave multiplexing"""
    # Create a figure for the animation
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Set up time and space for sine waves
    t = np.linspace(0, 2*np.pi, 1000)
    
    # Define parameters for multiple harmonic waves
    n_waves = 5
    base_freqs = np.array([1, 1.618, 2.618, 4.236, 6.854])  # Fibonacci-related frequencies
    amplitudes = np.array([1.0, 0.8, 0.6, 0.4, 0.3])
    phase_shifts = np.array([0, np.pi/4, np.pi/3, np.pi/2, 2*np.pi/3])
    colors = ['blue', 'purple', 'magenta', 'red', 'orange']
    
    # Create a time-evolving spiral pattern
    def update(frame):
        ax.clear()
        
        # Update phase for animation
        animation_phase = frame * 0.1
        
        # Create a mesh grid for 2D visualization
        x = np.linspace(0, 4*np.pi, 200)
        y = np.linspace(-2, 2, 200)
        X, Y = np.meshgrid(x, y)
        
        # Initialize wave field
        Z = np.zeros_like(X)
        
        # Plot individual waves
        for i in range(n_waves):
            # Calculate wave with phase and frequency
            wave = amplitudes[i] * np.sin(base_freqs[i] * (X - animation_phase) + phase_shifts[i])
            
            # Offset each wave for clarity in the plot
            offset = i * 0.5 - 1
            
            # Add to the visualization
            ax.plot(x, wave + offset, color=colors[i], alpha=0.7, 
                   label=f"f={base_freqs[i]:.2f}Hz")
            
            # Add to the combined wave field
            Z += wave
        
        # Create a spiral pattern overlaid on the wave field
        # Fibonacci spiral parameters
        a = 0.1
        theta = np.linspace(0, 8*np.pi, 1000)
        radius = a * np.exp(0.3 * theta)
        x_spiral = radius * np.cos(theta + animation_phase)
        y_spiral = radius * np.sin(theta + animation_phase)
        
        # Scale and shift the spiral to overlay on our wave visualization
        x_spiral = x_spiral * 2 + 2*np.pi
        y_spiral = y_spiral * 1.5
        
        # Plot the spiral with color indicating phase
        points = ax.scatter(x_spiral, y_spiral, c=theta, cmap='hsv', 
                           s=15, alpha=0.8, zorder=3)
        
        # Add combined wave visualization in the background
        intensity = np.abs(Z)
        background = ax.imshow(intensity, extent=[0, 4*np.pi, -2, 2], 
                              origin='lower', cmap='viridis', alpha=0.3,
                              aspect='auto')
        
        # Set plot properties
        ax.set_xlim(0, 4*np.pi)
        ax.set_ylim(-2, 2)
        ax.set_title('Harmonic Sine Multiplexing with Fibonacci Spiral')
        ax.set_xlabel('Phase Space')
        ax.set_ylabel('Amplitude')
        ax.legend(loc='upper right')
        
        # Add text explanation
        # ax.text(0.5, -1.8, f"Time: {frame*0.1:.1f}s | Combined Harmonic Waves with Fibonacci Pattern", 
        #         ha='center', fontsize=10)
        
        fig.tight_layout()
    
    # Create a series of images for HTML animation
    images = []
    for frame in range(60):
        update(frame)
        img_buf = io.BytesIO()
        plt.savefig(img_buf, format='png', dpi=80)
        img_buf.seek(0)
        images.append(base64.b64encode(img_buf.read()).decode('utf-8'))
        plt.close(fig)
    
    # Create HTML with animation
    html = '''
    <div style="width:100%; text-align:center;">
        <img id="multiplex_animation" style="width:100%; max-width:800px; height:auto;" />
    </div>
    <script>
        var multiplex_frames = %s;
        var j = 0;
        var multiplex_frameCount = multiplex_frames.length;
        var multiplexElement = document.getElementById('multiplex_animation');
        function updateMultiplexImage() {
            multiplexElement.src = 'data:image/png;base64,' + multiplex_frames[j];
            j = (j + 1) %% multiplex_frameCount;
        }
        setInterval(updateMultiplexImage, 100);
        updateMultiplexImage();
    </script>
    ''' % str(images)
    
    return html

def render_turbulence_resilience():
    """Render the turbulence resilience visualization"""
    st.subheader("Quantum Coherence in Chaotic Turbulence")
    
    st.markdown("""
    This visualization demonstrates how the Hohmann transfer orbit mechanism allows our quantum system to maintain 
    coherence even in highly turbulent environments. The animation shows the transition between ordered tesseract-like 
    structures and chaotic turbulence patterns, representing how quantum information can be preserved despite 
    environmental noise.
    
    Note how the red-blue grid structure (representing our geometric protection mechanism) persists even when surrounded 
    by chaotic patterns, illustrating the resilience of topologically protected quantum states.
    """)
    
    # Generate the turbulence animation
    anim_html = generate_turbulence_resilience_animation()
    st.components.v1.html(anim_html, height=600)
    
    st.markdown("""
    *The animation transitions between ordered tesseract grid structures and chaotic turbulence patterns. The persistence 
    of structure within chaos demonstrates how quantum coherence can be maintained through the mathematical frameworks 
    of harmonic oscillations and geometric phase relationships.*
    
    *This represents the core of our topological protection mechanism - the ability to maintain quantum information integrity 
    through geometric phase relationships that are resistant to local perturbations.*
    """)

def generate_turbulence_resilience_animation():
    """Generate an animated visualization of turbulence resilience"""
    # Parameters for the animation
    n_frames = 60
    images = []
    
    # Setup figure
    fig = plt.figure(figsize=(10, 8))
    
    # Function to create tesseract grid
    def create_tesseract_frame(turbulence_level):
        ax = fig.add_subplot(111, projection='3d')
        
        # Create tesseract vertices (4D hypercube projected to 3D)
        vertices = []
        for x in [-1, 1]:
            for y in [-1, 1]:
                for z in [-1, 1]:
                    for w in [-1, 1]:
                        # Project 4D to 3D
                        scale = 2 / (2 + w)
                        vertices.append([x * scale, y * scale, z * scale])
        
        vertices = np.array(vertices)
        
        # Add turbulence to vertices
        if turbulence_level > 0:
            turbulence = np.random.normal(0, turbulence_level, vertices.shape)
            vertices += turbulence
        
        # Create edges between vertices that differ by one coordinate
        edges = []
        for i in range(len(vertices)):
            for j in range(i+1, len(vertices)):
                # Count differing coordinates
                diff_count = sum([1 for a, b in zip(vertices[i], vertices[j]) if abs(a - b) > 0.1])
                if diff_count == 1:
                    edges.append([i, j])
        
        # Plot edges
        for edge in edges:
            i, j = edge
            color = 'blue' if np.random.rand() < 0.5 else 'red'
            alpha = 1.0 - 0.7 * turbulence_level  # Lines fade with turbulence
            line, = ax.plot([vertices[i, 0], vertices[j, 0]],
                          [vertices[i, 1], vertices[j, 1]],
                          [vertices[i, 2], vertices[j, 2]],
                          color=color, alpha=alpha, linewidth=2)
        
        # Plot vertices
        ax.scatter(vertices[:, 0], vertices[:, 1], vertices[:, 2], 
                  c=['white' if np.random.rand() < 0.7 else 'cyan'], s=30, alpha=0.8)
        
        # Add turbulent background if turbulence is high
        if turbulence_level > 0.3:
            # Create turbulent field particles
            n_particles = int(turbulence_level * 1000)
            x_field = np.random.uniform(-2, 2, n_particles)
            y_field = np.random.uniform(-2, 2, n_particles)
            z_field = np.random.uniform(-2, 2, n_particles)
            
            # Color based on position and turbulence level
            c_field = np.zeros((n_particles, 3))
            c_field[:, 0] = 0.7 + 0.3 * (x_field + 2) / 4  # Red channel
            c_field[:, 2] = 0.7 + 0.3 * (y_field + 2) / 4  # Blue channel
            
            # Size based on position
            sizes = 5 + 10 * np.random.rand(n_particles)
            
            # Scatter plot of field particles
            ax.scatter(x_field, y_field, z_field, c=c_field, s=sizes, alpha=0.1)
            
            # Add some flowing curves to represent turbulent energy
            for _ in range(20):
                # Create a random curve
                curve_x = np.linspace(-2, 2, 100)
                curve_y = np.sin(curve_x * np.random.uniform(1, 3) + np.random.uniform(0, 2*np.pi))
                curve_z = np.cos(curve_x * np.random.uniform(1, 3) + np.random.uniform(0, 2*np.pi))
                
                # Scale and shift
                curve_y = curve_y * np.random.uniform(0.5, 1.5)
                curve_z = curve_z * np.random.uniform(0.5, 1.5)
                
                # Color the curve based on energy level
                energy_level = np.random.uniform(0.5, 1.0)
                color = [energy_level, 0.2, 1-energy_level]
                
                # Plot the curve
                ax.plot(curve_x, curve_y, curve_z, color=color, alpha=0.3 * turbulence_level, linewidth=2)
        
        # Set plot properties
        ax.set_xlim(-2, 2)
        ax.set_ylim(-2, 2)
        ax.set_zlim(-2, 2)
        ax.set_title(f'Turbulence Level: {turbulence_level:.2f}')
        
        # Remove axis ticks for cleaner look
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_zticks([])
        
        # Set background color for better contrast
        ax.set_facecolor('black')
        fig.patch.set_facecolor('black')
        
        # Set viewing angle
        ax.view_init(elev=30, azim=frame * 3)  # Rotate view
    
    # Create turbulence patterns that cycle from ordered to chaotic and back
    for frame in range(n_frames):
        # Calculate turbulence level (cycle between 0 and 0.8)
        turbulence_level = 0.8 * abs(np.sin(frame / n_frames * np.pi * 2))
        
        # Clear previous frame
        plt.clf()
        
        # Create frame with tesseract and turbulence
        create_tesseract_frame(turbulence_level)
        
        # Save frame to buffer
        img_buf = io.BytesIO()
        plt.savefig(img_buf, format='png', dpi=80, facecolor='black')
        img_buf.seek(0)
        
        # Add to images list for HTML animation
        images.append(base64.b64encode(img_buf.read()).decode('utf-8'))
    
    # Close figure to avoid duplicate plots
    plt.close(fig)
    
    # Create HTML with animation
    html = '''
    <div style="width:100%; text-align:center; background-color: black; padding: 20px;">
        <img id="turbulence_animation" style="width:100%; max-width:700px; height:auto;" />
    </div>
    <script>
        var turbulence_frames = %s;
        var k = 0;
        var turbulence_frameCount = turbulence_frames.length;
        var turbulenceElement = document.getElementById('turbulence_animation');
        function updateTurbulenceImage() {
            turbulenceElement.src = 'data:image/png;base64,' + turbulence_frames[k];
            k = (k + 1) %% turbulence_frameCount;
        }
        setInterval(updateTurbulenceImage, 100);
        updateTurbulenceImage();
    </script>
    ''' % str(images)
    
    return html

def render_integrated_visualization():
    """Renders a fully integrated visualization combining all concepts"""
    st.subheader("Integrated Harmonic Symphony Visualization")
    
    st.markdown("""
    This visualization integrates all the key concepts of our quantum harmonic symphony framework:
    
    1. Node distribution in a topological space
    2. Harmonic oscillations and frequency multiplexing
    3. Tesseract-like geometric protection
    4. Turbulence resilience through Hohmann transfer mechanisms
    
    The animation shows how these elements work together to maintain quantum coherence and information
    integrity even in the presence of decoherence forces.
    """)
    
    # Generate integrated visualization
    st.warning("Full integrated visualization implementation in progress - this will combine all the concepts into a single cohesive animation.")
    
    st.markdown("""
    The complete integration will demonstrate:
    
    - How nodes in the topological space oscillate at harmonic frequencies
    - How geometric pathways (Hohmann transfers) connect these nodes
    - How information flows through the system despite turbulence
    - How the overall symphonic structure maintains coherence through harmonic relationships
    """)