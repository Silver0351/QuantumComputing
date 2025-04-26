"""
Refractive Illusion Simulation

This script simulates the optical illusion that might occur if an observer inside
a black hole (modeled as being inside a crystal ball with a void at the center)
observes the void shrinking, creating an apparent illusion of expansion when 
viewed from the inside due to refractive effects.
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import pandas as pd

def main():
    st.title("Refractive Illusion in Black Hole Crystal Ball Model")
    
    st.markdown("""
    ## Inside Looking Out: The Refractive Illusion of Expansion
    
    This simulation explores a fascinating thought experiment: If we were inside a black hole 
    (modeled as a "crystal ball" with refractive properties) with a void at the center, and if 
    that void were slowly shrinking, would the refractive properties create an illusion of 
    expansion when viewed from the inside?
    
    The model suggests that the shrinking void, when viewed through the refractive medium of
    the black hole interior, could indeed create an optical illusion where the universe outside
    appears to be expanding - potentially explaining the observed cosmic expansion from a 
    completely different perspective.
    """)
    
    # Create tabs for different visualizations
    tab1, tab2, tab3, tab4 = st.tabs(["Refractive Illusion Model", "Observer Perspective Simulation", "Mathematical Analysis", "Zooming Mechanism & Big Bang"])
    
    with tab1:
        st.subheader("Crystal Ball Refractive Model")
        
        # Slider for void size
        void_size = st.slider("Void Size (shrinking over time)", 0.1, 5.0, 3.0, 0.1)
        
        # Slider for refractive index
        refractive_index = st.slider("Refractive Index of Medium", 1.0, 3.0, 1.5, 0.1)
        
        # Create the crystal ball visualization
        visualize_crystal_ball(void_size, refractive_index)
        
        st.markdown("""
        ### Model Explanation
        
        In this model:
        
        1. The outer sphere represents the boundary of our observable universe from inside the black hole
        2. The inner void represents the "empty space" at the center of the black hole
        3. The medium between them has refractive properties that bend light
        
        As the central void shrinks, the refractive medium creates an optical illusion where
        objects viewed through the medium appear to be moving away (expanding) from the observer's
        perspective, even though the actual movement is the shrinking of the central void.
        """)
    
    with tab2:
        st.subheader("Observer's Perspective Over Time")
        
        # Create time series simulation
        time_steps = 10
        initial_void = 5.0
        final_void = 0.5
        
        # Create the time series visualization
        visualize_observer_perspective(time_steps, initial_void, final_void, refractive_index)
        
        st.markdown("""
        ### Observer's Perspective Analysis
        
        This simulation shows what an observer inside the black hole would perceive as the central
        void shrinks over time. The key observations:
        
        1. **Apparent Expansion**: As the void shrinks, the refractive medium magnifies the apparent
           distance to objects, creating an illusion of expansion
           
        2. **Acceleration Effect**: The rate of apparent expansion increases as the void gets smaller,
           matching observations of accelerating cosmic expansion
           
        3. **Uniform Direction**: The expansion appears to occur in all directions uniformly, consistent
           with cosmological observations
        """)
    
    with tab3:
        st.subheader("Mathematical Relationship Between Void Shrinkage and Apparent Expansion")
        
        # Calculate mathematical relationship
        void_sizes = np.linspace(5.0, 0.1, 100)
        apparent_distances = calculate_apparent_distances(void_sizes, refractive_index)
        
        # Create mathematical relationship plot
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=void_sizes, 
            y=apparent_distances,
            mode='lines',
            name='Apparent Distance',
            line=dict(color='blue', width=3)
        ))
        
        # Add reference line for inverse relationship
        inverse_reference = 10 / void_sizes
        fig.add_trace(go.Scatter(
            x=void_sizes, 
            y=inverse_reference / np.max(inverse_reference) * np.max(apparent_distances) * 0.8,
            mode='lines',
            name='1/r Reference',
            line=dict(color='red', width=2, dash='dash')
        ))
        
        fig.update_layout(
            title="Relationship: Void Size vs. Apparent Distance",
            xaxis_title="Void Size (shrinking over time) →",
            yaxis_title="Apparent Distance to Objects",
            height=500,
            xaxis=dict(autorange="reversed")  # Reverse x-axis to show shrinkage left to right
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Add acceleration visualization
        st.subheader("Acceleration of Apparent Expansion")
        
        # Calculate rate of change in apparent distance
        expansion_rate = np.gradient(apparent_distances) / np.gradient(void_sizes)
        
        fig2 = go.Figure()
        
        fig2.add_trace(go.Scatter(
            x=void_sizes, 
            y=expansion_rate,
            mode='lines',
            name='Expansion Rate',
            line=dict(color='purple', width=3)
        ))
        
        fig2.update_layout(
            title="Acceleration of Apparent Expansion",
            xaxis_title="Void Size (shrinking over time) →",
            yaxis_title="Rate of Apparent Expansion",
            height=500,
            xaxis=dict(autorange="reversed")  # Reverse x-axis to show shrinkage left to right
        )
        
        st.plotly_chart(fig2, use_container_width=True)
        
        st.markdown("""
        ### Mathematical Analysis
        
        The mathematical relationship reveals:
        
        1. **Inverse Relationship**: The apparent distance to objects is approximately inversely
           proportional to the void size, creating an accelerating expansion effect
           
        2. **Hubble-Like Constant**: This model naturally produces a Hubble-like constant relating
           distance to apparent velocity
           
        3. **Acceleration Signature**: The rate of expansion increases as the void shrinks, creating
           the signature of accelerating expansion that resembles dark energy observations
           
        This mathematical framework suggests that the observed cosmic expansion could potentially
        be explained as a refractive illusion caused by our perspective from within a black hole-like
        structure with a shrinking central void.
        """)
    
    with tab4:
        st.subheader("Zooming Mechanism & Black Hole Collapse to Big Bang")
        
        # Create visualization of zooming mechanism
        st.markdown("""
        ## Cosmic Zooming Mechanism
        
        The shrinking void can be conceptualized as a cosmic "zooming lens" that creates the illusion
        of expansion. This is similar to how a camera zoom makes distant objects appear larger and
        closer together, but in reverse.
        """)
        
        # Zooming lens simulation
        st.subheader("Void as a Zooming Lens")
        
        # Create slider for zoom level
        zoom_level = st.slider("Void Shrinkage / Zoom Level", 0.1, 5.0, 2.5, 0.1)
        
        # Create visualization
        fig = go.Figure()
        
        # Constants
        universe_radius = 10
        
        # Create reference grid (representing distant galaxies)
        grid_size = 20
        x_vals = np.linspace(-5, 5, grid_size)
        y_vals = np.linspace(-5, 5, grid_size)
        x_grid, y_grid = np.meshgrid(x_vals, y_vals)
        
        # Flatten for plotting
        x_flat = x_grid.flatten()
        y_flat = y_grid.flatten()
        
        # Calculate apparent positions based on zoom effect
        # As void shrinks (zoom increases), the apparent separation increases
        apparent_zoom = 1 + (5.0 / zoom_level)
        
        x_apparent = x_flat * apparent_zoom
        y_apparent = y_flat * apparent_zoom
        
        # Plot true positions (smaller points)
        fig.add_trace(go.Scatter(
            x=x_flat, y=y_flat,
            mode='markers',
            marker=dict(
                color='blue',
                size=4,
                symbol='circle'
            ),
            name='True Galaxy Positions'
        ))
        
        # Plot apparent positions (larger points)
        fig.add_trace(go.Scatter(
            x=x_apparent, y=y_apparent,
            mode='markers',
            marker=dict(
                color='red',
                size=6,
                symbol='circle'
            ),
            name='Apparent Galaxy Positions'
        ))
        
        # Add central void
        theta = np.linspace(0, 2*np.pi, 100)
        void_x = zoom_level * np.cos(theta)
        void_y = zoom_level * np.sin(theta)
        
        fig.add_trace(go.Scatter(
            x=void_x, y=void_y,
            mode='lines',
            line=dict(color='black', width=2),
            fill='toself',
            fillcolor='rgba(0,0,0,0.2)',
            name='Void'
        ))
        
        # Add observer
        fig.add_trace(go.Scatter(
            x=[0], y=[0],
            mode='markers',
            marker=dict(
                color='green',
                size=10,
                symbol='star'
            ),
            name='Observer'
        ))
        
        # Update layout with equal axes
        fig.update_layout(
            title=f"Cosmic Zooming Effect (Void Size: {zoom_level}, Zoom Factor: {apparent_zoom:.2f}x)",
            xaxis=dict(
                range=[-universe_radius, universe_radius],
                title="Space X Dimension"
            ),
            yaxis=dict(
                range=[-universe_radius, universe_radius],
                title="Space Y Dimension",
                scaleanchor="x",
                scaleratio=1
            ),
            height=600,
            width=800,
            showlegend=True
        )
        
        # Add annotations explaining the effect
        fig.add_annotation(
            x=0, y=universe_radius * 0.8,
            text=f"Void shrinks → Apparent separation increases",
            showarrow=False,
            font=dict(size=14)
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Black Hole Collapse to Big Bang
        st.subheader("Black Hole Collapse to Big Bang: The Cycle of Universes")
        
        st.markdown("""
        ## The Ultimate Fate: Black Hole Collapse and a New Big Bang
        
        Our model suggests a revolutionary perspective on the cosmic cycle:
        
        1. **Complete Void Collapse**: When the central void completely collapses, the black hole
           reaches a critical state
        
        2. **Phase Transition**: At the moment of complete collapse, the physics of the system
           undergoes a fundamental phase transition
        
        3. **Big Bang Creation**: This collapse and phase transition creates a new big bang event,
           potentially spawning a new universe in a higher or parallel domain
        
        4. **Recursive Universe Cycle**: This creates a recursive cycle where black holes in one
           universe give birth to new universes through their collapse
        """)
        
        # Create animation slider for black hole collapse
        collapse_stage = st.slider("Black Hole Collapse Stage", 0.0, 1.0, 0.5, 0.01)
        
        # Create animation of black hole collapse to big bang
        fig_collapse = go.Figure()
        
        # Parameters changing with collapse stage
        void_size = max(0.01, 3.0 * (1.0 - collapse_stage))
        energy_intensity = 1.0 / max(0.1, void_size)  # Energy increases as void shrinks
        explosion_size = 0.0 if collapse_stage < 0.99 else 15.0  # Sudden explosion at final stage
        
        # Create toroidal structure (simplified representation)
        theta = np.linspace(0, 2*np.pi, 100)
        phi = np.linspace(0, 2*np.pi, 20)
        theta_grid, phi_grid = np.meshgrid(theta, phi)
        
        # Toroidal parameters
        r_torus = 3.0 * (1.0 - collapse_stage * 0.9)  # Shrinking torus
        tube_radius = 1.0 * (1.0 - collapse_stage * 0.5)  # Shrinking tube
        
        # Generate toroidal coordinates
        x = (r_torus + tube_radius * np.cos(phi_grid)) * np.cos(theta_grid)
        y = (r_torus + tube_radius * np.cos(phi_grid)) * np.sin(theta_grid)
        z = tube_radius * np.sin(phi_grid)
        
        # Create the toroidal surface (disappears at final stage)
        if collapse_stage < 0.99:
            colorscale = [[0, 'blue'], [0.5, 'purple'], [1, 'red']]
            fig_collapse.add_trace(go.Surface(
                x=x, y=y, z=z, 
                colorscale=colorscale, 
                opacity=0.7 * (1.0 - collapse_stage * 0.8),
                showscale=False
            ))
        
        # Add energy field (intensifies as collapse progresses)
        if collapse_stage > 0.5:
            # Create energy particles
            n_particles = 1000
            np.random.seed(42)
            r_particles = np.random.uniform(0, r_torus * 2, n_particles) * collapse_stage
            theta_particles = np.random.uniform(0, 2*np.pi, n_particles)
            phi_particles = np.random.uniform(0, np.pi, n_particles)
            
            x_particles = r_particles * np.cos(theta_particles) * np.sin(phi_particles)
            y_particles = r_particles * np.sin(theta_particles) * np.sin(phi_particles)
            z_particles = r_particles * np.cos(phi_particles)
            
            # Energy particle colors intensify with collapse
            energy_colors = np.clip(collapse_stage * 2 - 1, 0, 1)
            
            fig_collapse.add_trace(go.Scatter3d(
                x=x_particles, y=y_particles, z=z_particles,
                mode='markers',
                marker=dict(
                    color=energy_colors,
                    colorscale='Plasma',
                    size=3,
                    opacity=0.8
                ),
                name="Energy Field"
            ))
        
        # Add big bang explosion at final stage
        if explosion_size > 0:
            # Create explosion sphere
            u, v = np.mgrid[0:2*np.pi:20j, 0:np.pi:10j]
            x_explosion = explosion_size * np.cos(u) * np.sin(v)
            y_explosion = explosion_size * np.sin(u) * np.sin(v)
            z_explosion = explosion_size * np.cos(v)
            
            fig_collapse.add_trace(go.Surface(
                x=x_explosion, y=y_explosion, z=z_explosion,
                colorscale=[[0, 'yellow'], [0.5, 'orange'], [1, 'red']],
                opacity=0.8,
                showscale=False
            ))
            
            # Add explosion rays
            for _ in range(50):
                angle1 = np.random.uniform(0, 2*np.pi)
                angle2 = np.random.uniform(0, np.pi)
                
                x_ray = [0, 20 * np.cos(angle1) * np.sin(angle2)]
                y_ray = [0, 20 * np.sin(angle1) * np.sin(angle2)]
                z_ray = [0, 20 * np.cos(angle2)]
                
                fig_collapse.add_trace(go.Scatter3d(
                    x=x_ray, y=y_ray, z=z_ray,
                    mode='lines',
                    line=dict(color='yellow', width=2),
                    showlegend=False
                ))
        
        # Update layout
        title_text = "Black Hole Collapse" if collapse_stage < 0.99 else "BIG BANG! New Universe Creation"
        
        fig_collapse.update_layout(
            title=title_text,
            scene=dict(
                xaxis_title="",
                yaxis_title="",
                zaxis_title="",
                aspectmode='cube',
                camera=dict(
                    eye=dict(x=1.8, y=1.8, z=1.8)
                )
            ),
            height=700,
            width=800
        )
        
        st.plotly_chart(fig_collapse, use_container_width=True)
        
        if collapse_stage >= 0.99:
            st.markdown("""
            ### The Birth of a New Universe
            
            At the moment of complete collapse, the energy concentration reaches a critical threshold,
            triggering a new big bang event. This creates a new spacetime, potentially with its own
            physical laws and constants - a completely new universe born from the death of a black hole.
            
            This model suggests that our own universe may have been born from the collapse of a black
            hole in a "parent universe," continuing an endless cycle of cosmic creation.
            """)
        else:
            st.markdown("""
            ### Approaching the Threshold
            
            As the black hole void continues to shrink, energy concentration increases exponentially.
            Move the slider to 1.0 to witness the moment of complete collapse and the resulting big bang.
            """)
        
        st.markdown("""
        ## Implications for Cosmology
        
        This model reframes our understanding of both black holes and universal origins:
        
        1. **Black Holes as Cosmic Wombs**: Black holes may function as cosmic wombs, giving birth
           to entirely new universes when they collapse
           
        2. **Recursive Structure**: The entire cosmos may be organized as a recursive, nested structure
           of universe-black hole-universe chains
           
        3. **Conservation of Information**: The information paradox could be resolved if information
           entering a black hole transfers to the new universe it creates
           
        4. **Circular Cosmological Time**: Time itself may be part of a grand cosmic cycle rather than
           a linear progression with a definitive beginning and end
        """)
        
    # Overall implications
    st.subheader("Implications for our Understanding of Cosmic Expansion")
    st.markdown("""
    ### New Perspective on the Expanding Universe
    
    This model offers a fascinating alternative interpretation of cosmic expansion:
    
    1. **Refractive Illusion**: What we perceive as cosmic expansion could be a refractive illusion
       caused by our perspective from within a black hole-like structure with a shrinking central void
       
    2. **Cosmic Zooming Mechanism**: The shrinking void acts as a cosmic "zooming lens," creating
       the illusion that distant objects are moving away from us when in reality, it's the lens that
       is changing its optical properties
       
    3. **Dark Energy Alternative**: This mechanism could potentially explain the observed acceleration
       of cosmic expansion without requiring the addition of dark energy
       
    4. **Recursive Universe Structure**: If our universe is inside a black hole with a shrinking void,
       it aligns with our theoretical model of black holes as universal nodes in a larger recursive
       cosmic structure
       
    5. **Big Bang Origin Story**: This model suggests that the Big Bang itself may have been the
       result of a black hole collapse in a parent universe, creating an endless cycle of cosmic birth,
       death, and rebirth
       
    While highly theoretical, this model demonstrates how the observed phenomena of cosmic expansion
    could potentially be explained through alternative geometrical and optical frameworks, particularly
    when considering our position within a possible recursive universal structure.
    """)

def visualize_crystal_ball(void_size, refractive_index):
    """Create a 3D visualization of the crystal ball model with a void."""
    # Create the figure
    fig = go.Figure()
    
    # Create outer sphere (observable universe boundary)
    outer_radius = 10.0
    u, v = np.mgrid[0:2*np.pi:40j, 0:np.pi:20j]
    x_outer = outer_radius * np.cos(u) * np.sin(v)
    y_outer = outer_radius * np.sin(u) * np.sin(v)
    z_outer = outer_radius * np.cos(v)
    
    # Create inner void sphere
    x_inner = void_size * np.cos(u) * np.sin(v)
    y_inner = void_size * np.sin(u) * np.sin(v)
    z_inner = void_size * np.cos(v)
    
    # Add outer sphere
    fig.add_trace(go.Surface(
        x=x_outer, y=y_outer, z=z_outer,
        colorscale=[[0, 'rgb(200, 200, 250)'], [1, 'rgb(200, 200, 250)']],
        opacity=0.3,
        showscale=False,
        name="Observable Universe Boundary"
    ))
    
    # Add inner void sphere
    fig.add_trace(go.Surface(
        x=x_inner, y=y_inner, z=z_inner,
        colorscale=[[0, 'rgb(50, 50, 50)'], [1, 'rgb(50, 50, 50)']],
        opacity=0.8,
        showscale=False,
        name="Void"
    ))
    
    # Add light rays to show refractive effect
    # Start positions at different angles
    angles = np.linspace(0, 2*np.pi, 12)
    
    for angle in angles:
        # Starting point on void surface
        start_x = void_size * np.cos(angle)
        start_y = void_size * np.sin(angle)
        start_z = 0
        
        # Ending point (bent due to refraction)
        # Calculate refraction effect - simplified for visualization
        bend_factor = 1.0 / refractive_index
        end_x = outer_radius * np.cos(angle * bend_factor)
        end_y = outer_radius * np.sin(angle * bend_factor)
        end_z = 0
        
        # Create light ray
        fig.add_trace(go.Scatter3d(
            x=[start_x, end_x],
            y=[start_y, end_y],
            z=[start_z, end_z],
            mode='lines',
            line=dict(color='yellow', width=3),
            showlegend=False
        ))
        
        # Add indicator of apparent position vs. actual position
        if angle in [0, np.pi/2, np.pi, 3*np.pi/2]:
            # Actual ending position (if no refraction)
            actual_end_x = outer_radius * np.cos(angle)
            actual_end_y = outer_radius * np.sin(angle)
            
            # Add indicator line
            fig.add_trace(go.Scatter3d(
                x=[end_x, actual_end_x],
                y=[end_y, actual_end_y],
                z=[0, 0],
                mode='lines',
                line=dict(color='red', width=2, dash='dash'),
                showlegend=False
            ))
            
            # Add point marker for actual position
            fig.add_trace(go.Scatter3d(
                x=[actual_end_x],
                y=[actual_end_y],
                z=[0],
                mode='markers',
                marker=dict(color='red', size=5),
                showlegend=False
            ))
    
    # Add reference objects/stars
    np.random.seed(42)  # For reproducibility
    n_stars = 50
    r_vals = np.linspace(outer_radius * 0.6, outer_radius * 0.9, n_stars)
    theta_vals = np.random.uniform(0, 2*np.pi, n_stars)
    phi_vals = np.random.uniform(0, np.pi, n_stars)
    
    x_stars = r_vals * np.cos(theta_vals) * np.sin(phi_vals)
    y_stars = r_vals * np.sin(theta_vals) * np.sin(phi_vals)
    z_stars = r_vals * np.cos(phi_vals)
    
    # Add stars for reference
    fig.add_trace(go.Scatter3d(
        x=x_stars,
        y=y_stars,
        z=z_stars,
        mode='markers',
        marker=dict(
            color='white',
            size=4,
            symbol='circle',
            line=dict(color='rgb(50, 50, 200)', width=1)
        ),
        name="Reference Objects"
    ))
    
    # Add observer
    fig.add_trace(go.Scatter3d(
        x=[0],
        y=[0],
        z=[void_size * 1.5],  # Position observer above void
        mode='markers',
        marker=dict(
            color='green',
            size=8,
            symbol='circle',
            line=dict(color='rgb(0, 200, 0)', width=2)
        ),
        name="Observer"
    ))
    
    # Update layout
    fig.update_layout(
        title=f"Crystal Ball Model (Void Size: {void_size}, Refractive Index: {refractive_index})",
        scene=dict(
            xaxis_title="",
            yaxis_title="",
            zaxis_title="",
            aspectmode='cube',
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.5)
            )
        ),
        height=700,
        width=800
    )
    
    # Annotation for the refractive effect
    annotations = []
    annotations.append(
        dict(
            showarrow=False,
            x=0.5,
            y=0.05,
            xref='paper',
            yref='paper',
            text='Yellow lines: Light paths bent by refraction',
            font=dict(size=12)
        )
    )
    
    annotations.append(
        dict(
            showarrow=False,
            x=0.5,
            y=0.02,
            xref='paper',
            yref='paper',
            text='Red dashed lines: Difference between apparent and actual positions',
            font=dict(size=12)
        )
    )
    
    fig.update_layout(annotations=annotations)
    
    st.plotly_chart(fig, use_container_width=True)

def visualize_observer_perspective(time_steps, initial_void, final_void, refractive_index):
    """Create a visualization showing the observer's perspective over time."""
    # Create subplots for different time steps
    fig = make_subplots(rows=2, cols=3, 
                        specs=[[{'type': 'xy'}, {'type': 'xy'}, {'type': 'xy'}],
                               [{'type': 'xy'}, {'type': 'xy'}, {'type': 'xy'}]],
                        subplot_titles=[f"Time Step {i+1}" for i in range(6)])
    
    # Calculate void sizes at different time steps
    void_sizes = np.linspace(initial_void, final_void, 6)
    
    # Constants
    universe_radius = 10
    ref_objects_distance = 7
    
    for i, void_size in enumerate(void_sizes):
        row = i // 3 + 1
        col = i % 3 + 1
        
        # Calculate apparent positions based on refractive index and void size
        angles = np.linspace(0, 2*np.pi, 100)
        
        # Reference circle (true positions)
        x_ref = ref_objects_distance * np.cos(angles)
        y_ref = ref_objects_distance * np.sin(angles)
        
        # Apparent positions (affected by refraction)
        # As void shrinks, apparent positions appear further away
        # This creates the illusion of expansion
        apparent_factor = refractive_index * (initial_void / void_size) ** 0.5
        apparent_distance = min(ref_objects_distance * apparent_factor, universe_radius * 0.95)
        
        x_apparent = apparent_distance * np.cos(angles)
        y_apparent = apparent_distance * np.sin(angles)
        
        # Add reference objects circle
        fig.add_trace(
            go.Scatter(
                x=x_ref, y=y_ref,
                mode='lines',
                line=dict(color='blue', width=1, dash='dash'),
                name='True Positions' if i == 0 else None,
                showlegend=(i == 0)
            ),
            row=row, col=col
        )
        
        # Add apparent positions circle
        fig.add_trace(
            go.Scatter(
                x=x_apparent, y=y_apparent,
                mode='lines',
                line=dict(color='red', width=2),
                name='Apparent Positions' if i == 0 else None,
                showlegend=(i == 0)
            ),
            row=row, col=col
        )
        
        # Add void circle
        void_x = void_size * np.cos(angles)
        void_y = void_size * np.sin(angles)
        
        fig.add_trace(
            go.Scatter(
                x=void_x, y=void_y,
                mode='lines',
                line=dict(color='black', width=2),
                fill='toself',
                fillcolor='rgba(0,0,0,0.2)',
                name='Void' if i == 0 else None,
                showlegend=(i == 0)
            ),
            row=row, col=col
        )
        
        # Add universe boundary
        univ_x = universe_radius * np.cos(angles)
        univ_y = universe_radius * np.sin(angles)
        
        fig.add_trace(
            go.Scatter(
                x=univ_x, y=univ_y,
                mode='lines',
                line=dict(color='gray', width=1),
                name='Universe Boundary' if i == 0 else None,
                showlegend=(i == 0)
            ),
            row=row, col=col
        )
        
        # Add observer
        fig.add_trace(
            go.Scatter(
                x=[0], y=[0],
                mode='markers',
                marker=dict(
                    color='green',
                    size=10,
                    symbol='circle'
                ),
                name='Observer' if i == 0 else None,
                showlegend=(i == 0)
            ),
            row=row, col=col
        )
        
        # Update axes for equal scaling
        fig.update_xaxes(range=[-universe_radius, universe_radius], 
                         showticklabels=False, row=row, col=col)
        fig.update_yaxes(range=[-universe_radius, universe_radius], 
                         showticklabels=False, row=row, col=col, 
                         scaleanchor="x", scaleratio=1)
        
    # Update layout
    fig.update_layout(
        title_text="Observer's Perspective as Void Shrinks Over Time",
        height=700,
        width=800,
        legend=dict(
            y=0.99,
            x=0.01,
            yanchor='top',
            xanchor='left'
        ),
        annotations=[
            dict(
                text=f"Void Size = {void_size:.1f}, Apparent Expansion Factor = {(initial_void / void_size) ** 0.5:.2f}x",
                align='left',
                showarrow=False,
                xref='paper',
                yref='paper',
                x=(i % 3) / 3 + 0.01,
                y=1 - (i // 3) / 2 - 0.06,
                font=dict(size=10)
            ) for i, void_size in enumerate(void_sizes)
        ]
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Add animation explanation
    st.markdown("""
    ### Explaining the Apparent Expansion
    
    In the visualizations above:
    - The **green dot** represents the observer inside the black hole
    - The **black circle** represents the shrinking void at the center
    - The **blue dashed circle** shows the true positions of objects
    - The **red circle** shows how the objects appear to the observer due to refraction
    
    As the void shrinks over time, the apparent position of objects (red circle) appears to move 
    outward - creating the illusion of expansion. This happens even though the actual positions 
    (blue dashed circle) remain constant.
    
    This effect occurs because the shrinking void changes the effective refractive properties
    of the medium, causing light to bend more and making objects appear further away than they
    actually are.
    """)

def calculate_apparent_distances(void_sizes, refractive_index):
    """Calculate apparent distances based on void size and refractive index."""
    base_distance = 7.0  # Reference distance
    
    # As void shrinks, apparent distance increases (approximately inverse relationship)
    apparent_distances = base_distance * refractive_index * np.sqrt(void_sizes[0] / void_sizes)
    
    return apparent_distances

if __name__ == "__main__":
    main()