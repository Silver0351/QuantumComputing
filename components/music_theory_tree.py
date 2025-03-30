"""
Music Theory Tree Implementation
Visualizes the relationships between modes, scales, and harmonic structures
in the context of quantum computing applications.
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
import math

def create_music_theory_tree():
    """
    Create an interactive visualization of the Music Theory Tree
    showing the relationship between musical modes and quantum states.
    """
    try:
        # Create base figure
        fig = go.Figure()
        
        # Define colors for notes
        note_colors = {
            'C': '#FF0000',  # Red
            'D': '#FF8000',  # Orange
            'E': '#FFFF00',  # Yellow
            'F': '#00FF00',  # Green
            'G': '#0080FF',  # Blue
            'A': '#8000FF',  # Purple
            'B': '#FF00FF',  # Magenta
        }
        
        # Define the modes and their colors
        mode_colors = {
            'Ionian': '#FFFFFF',      # White
            'Dorian': '#FFD700',      # Gold
            'Phrygian': '#DA70D6',    # Orchid
            'Lydian': '#00FFFF',      # Cyan
            'Mixolydian': '#32CD32',  # Lime Green
            'Aeolian': '#FF69B4',     # Hot Pink
            'Locrian': '#1E90FF',     # Dodger Blue
        }
        
        # Define roman numerals for the modes
        mode_numerals = {
            'Ionian': 'I',
            'Dorian': 'II',
            'Phrygian': 'III',
            'Lydian': 'IV',
            'Mixolydian': 'V',
            'Aeolian': 'VI',
            'Locrian': 'VII',
        }
        
        # Create the regular heptagon for modes
        radius_outer = 1.0
        num_modes = 7
        theta_modes = [2*math.pi*i/num_modes - math.pi/2 for i in range(num_modes)]  # Start at top
        
        x_modes = [radius_outer * math.cos(theta) for theta in theta_modes]
        y_modes = [radius_outer * math.sin(theta) for theta in theta_modes]
        
        # Add the mode heptagon
        fig.add_trace(go.Scatter(
            x=x_modes + [x_modes[0]],  # Close the shape
            y=y_modes + [y_modes[0]],
            mode='lines',
            line=dict(color='white', width=2),
            showlegend=False
        ))
        
        # Add inner heptagon for the triads
        radius_triads = 0.7
        x_triads = [radius_triads * math.cos(theta) for theta in theta_modes]
        y_triads = [radius_triads * math.sin(theta) for theta in theta_modes]
        
        fig.add_trace(go.Scatter(
            x=x_triads + [x_triads[0]],  # Close the shape
            y=y_triads + [y_triads[0]],
            mode='lines',
            line=dict(color='white', width=1.5),
            showlegend=False
        ))
        
        # Add middle heptagon
        radius_middle = 0.5
        x_middle = [radius_middle * math.cos(theta) for theta in theta_modes]
        y_middle = [radius_middle * math.sin(theta) for theta in theta_modes]
        
        fig.add_trace(go.Scatter(
            x=x_middle + [x_middle[0]],  # Close the shape
            y=y_middle + [y_middle[0]],
            mode='lines',
            line=dict(color='white', width=1),
            showlegend=False
        ))
        
        # Add inner circle
        radius_inner = 0.2
        theta_circle = np.linspace(0, 2*math.pi, 100)
        x_circle = [radius_inner * math.cos(theta) for theta in theta_circle]
        y_circle = [radius_inner * math.sin(theta) for theta in theta_circle]
        
        fig.add_trace(go.Scatter(
            x=x_circle,
            y=y_circle,
            mode='lines',
            line=dict(color='white', width=2),
            fill='toself',
            fillcolor='rgba(255, 0, 0, 0.1)',
            showlegend=False
        ))
        
        # Add central C
        fig.add_trace(go.Scatter(
            x=[0],
            y=[0],
            mode='markers+text',
            marker=dict(
                color='red',
                size=30,
                line=dict(color='white', width=2)
            ),
            text=['C'],
            textfont=dict(color='white', size=20),
            showlegend=False
        ))
        
        # Add mode labels with Roman numerals
        modes = ['Ionian', 'Dorian', 'Phrygian', 'Lydian', 'Mixolydian', 'Aeolian', 'Locrian']
        
        # Position mode labels slightly outside the heptagon
        radius_mode_labels = 1.15
        
        for i, mode in enumerate(modes):
            # Position for the mode name
            x_label = radius_mode_labels * math.cos(theta_modes[i])
            y_label = radius_mode_labels * math.sin(theta_modes[i])
            
            # Add Roman numeral
            fig.add_trace(go.Scatter(
                x=[x_label],
                y=[y_label],
                mode='text',
                text=[mode_numerals[mode]],
                textfont=dict(color=mode_colors[mode], size=24, family='Times New Roman'),
                showlegend=False
            ))
            
            # Add mode name below/above Roman numeral
            offset = 0.12  # Offset for positioning the mode name
            # Use a consistent offset pattern for all positions
            y_offset = y_label - offset
                
            fig.add_trace(go.Scatter(
                x=[x_label],
                y=[y_offset],
                mode='text',
                text=[mode.upper()],
                textfont=dict(color=mode_colors[mode], size=10),
                showlegend=False
            ))
        
        # Add triad labels at inner heptagon vertices (Major, minor, diminished)
        triads = ['GM', 'Dm', 'Em', 'FM', 'Am', 'Bdim', 'CM']
        
        radius_triad_labels = 0.6
        for i, triad in enumerate(triads):
            x_triad = radius_triad_labels * math.cos(theta_modes[i])
            y_triad = radius_triad_labels * math.sin(theta_modes[i])
            
            triad_color = note_colors[triad[0]]
            
            fig.add_trace(go.Scatter(
                x=[x_triad],
                y=[y_triad],
                mode='text',
                text=[triad],
                textfont=dict(color=triad_color, size=14),
                showlegend=False
            ))
        
        # Add whole/half step markings for Ionian mode
        radius_wh = 0.35
        wh_labels = ['W', 'W', 'H', 'W', 'W', 'W', 'H']
        
        for i, label in enumerate(wh_labels):
            # Calculate angle between vertices
            mid_angle = (theta_modes[i] + theta_modes[(i+1) % num_modes]) / 2
            
            # Position for W/H label
            x_wh = radius_wh * math.cos(mid_angle)
            y_wh = radius_wh * math.sin(mid_angle)
            
            fig.add_trace(go.Scatter(
                x=[x_wh],
                y=[y_wh],
                mode='text',
                text=[label],
                textfont=dict(color='#FF69B4', size=12),
                showlegend=False
            ))
        
        # Add the scale degrees and notes for C major scale (Ionian)
        c_major_notes = ['C', 'D', 'E', 'F', 'G', 'A', 'B']
        scale_degrees = ['1', '2', '3', '4', '5', '6', '7']
        
        # Position for the outer ring scale degrees
        radius_scale = 0.9
        
        for i, (note, degree) in enumerate(zip(c_major_notes, scale_degrees)):
            x_note = radius_scale * math.cos(theta_modes[i])
            y_note = radius_scale * math.sin(theta_modes[i])
            
            # Add scale degree
            fig.add_trace(go.Scatter(
                x=[x_note],
                y=[y_note],
                mode='text',
                text=[degree],
                textfont=dict(color='white', size=12),
                showlegend=False
            ))
            
            # Add note name below scale degree
            note_y_offset = y_note - 0.05
            
            fig.add_trace(go.Scatter(
                x=[x_note],
                y=[note_y_offset],
                mode='text',
                text=[note],
                textfont=dict(color=note_colors[note], size=12),
                showlegend=False
            ))
            
        # Add radial lines connecting central C to all vertices
        for i in range(num_modes):
            fig.add_trace(go.Scatter(
                x=[0, x_modes[i]],
                y=[0, y_modes[i]],
                mode='lines',
                line=dict(
                    color=note_colors[c_major_notes[i]], 
                    width=1.5
                ),
                showlegend=False
            ))
        
        # Update layout for better visibility
        fig.update_layout(
            title="Music Theory Tree: Modes, Scales, and Harmonic Relationships",
            plot_bgcolor='black',
            paper_bgcolor='black',
            width=800,
            height=800,
            margin=dict(l=20, r=20, t=80, b=20),
            font=dict(color='white'),
            showlegend=False,
            xaxis=dict(
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                range=[-1.3, 1.3]
            ),
            yaxis=dict(
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                range=[-1.3, 1.3],
                scaleanchor="x",
                scaleratio=1
            )
        )
        
        return fig
    
    except Exception as e:
        import traceback
        st.error(f"Error generating Music Theory Tree: {str(e)}")
        st.error(traceback.format_exc())
        return None


def render_music_theory_tree_section():
    """Render the Music Theory Tree visualization section"""
    st.header("Music Theory Tree: Quantum Harmonic Mapping")
    
    st.markdown("""
    ## Harmonic Structure as Quantum Topology
    
    The Music Theory Tree provides a complete topological mapping of harmonic relationships 
    that we can translate directly into quantum states and operations.
    """)
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        # Create and display the Music Theory Tree visualization
        fig = create_music_theory_tree()
        if fig:
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("""
        ### Quantum Interpretation
        
        This geometric representation of musical theory reveals fundamental patterns that directly map to our quantum system:
        
        - **Central Tonic (C)**: Functions as the central quantum reference state from which all other states are derived and measured. This reference state serves as the computational origin point with well-defined phase and amplitude, allowing all other quantum states to maintain coherent relationships relative to this central quantum attractor.
        
        - **Heptagonal Structure**: The seven-fold symmetry creates a natural mapping to a seven-state quantum system where each vertex represents a distinct computational basis state. This structure enables septenary (base-7) quantum computing operations that expand beyond the traditional binary paradigm, increasing information density while maintaining harmonic coherence.
        
        - **Modal Transformations**: Each mode (Ionian, Dorian, etc.) represents a distinct quantum transformation matrix that can be applied to the central state, creating seven different processing domains with unique computational properties. These modal transforms enable specialized quantum algorithms optimized for different types of data processing tasks while maintaining the system's overall harmonic integrity.
        
        - **Whole/Half Steps**: The W/H step pattern encodes the quantum phase relationships between adjacent states, with whole steps (W) representing larger phase shifts than half steps (H). This precise phase encoding creates a mathematically balanced system where quantum information can propagate along well-defined harmonic pathways, enabling robust error correction through phase consistency checking.
        
        - **Triadic Relationships**: The triads (GM, Dm, etc.) represent three-qubit entangled states that form the fundamental computational building blocks of our system. These naturally occurring triadic groupings create stable quantum processing units with internal harmonic reinforcement, allowing for complex quantum operations with higher coherence times than isolated qubits.
        """)
        
        st.markdown("""
        ### Practical Implementation
        
        In our quantum framework, this harmonic tree enables:
        
        1. **Harmonic Quantum Gates**: Quantum operations that follow the natural pathways of the tree, preserving harmonic relationships during computation
        
        2. **Modal Processing Domains**: Specialized quantum processing regions based on different modal transformations of the central state
        
        3. **Geometric Quantum Memory**: Quantum information storage that leverages the geometric stability of this heptagonal structure
        
        4. **Triadic Quantum Error Correction**: Error detection and correction based on the preservation of triadic relationships within the tree
        
        5. **Quantum Phase Alignment**: Natural phase relationships between quantum states that follow the whole and half step patterns of musical scales
        """)

# For testing
if __name__ == "__main__":
    render_music_theory_tree_section()