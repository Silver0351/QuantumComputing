"""UFO Design System with Triple Hybrid Engine Integration and Distributor Core Technology"""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import math
from datetime import datetime

def create_consistent_meshgrid(x, y, shape_dims=(50, 50)):
    """
    Creates a meshgrid with consistent dimensions regardless of input shapes.
    This is to avoid broadcasting errors when meshgrid dimensions flip.
    
    Args:
        x: First array (typically theta or angle)
        y: Second array (typically radius or another dimension)
        shape_dims: Target output shape dimensions for both grids
        
    Returns:
        x_grid, y_grid with guaranteed consistent dimensions
    """
    # Resample inputs to target dimensions if needed
    if len(x) != shape_dims[0]:
        x = np.linspace(x.min(), x.max(), shape_dims[0])
    if len(y) != shape_dims[1]:
        y = np.linspace(y.min(), y.max(), shape_dims[1])
    
    # Create meshgrid with explicit dimensions
    x_grid, y_grid = np.meshgrid(x, y, indexing='ij')
    
    # Reshape to ensure consistent dimensions
    x_grid = x_grid.reshape(shape_dims)
    y_grid = y_grid.reshape(shape_dims)
    
    return x_grid, y_grid

def create_ufo_structure():
    """Create an interactive 3D visualization of the UFO structure with Triple Hybrid Engine System"""
    # Create the base UFO shape based on the teardrop-shaped saucer design
    # Parameters for the UFO
    saucer_radius = 12     # Outer saucer radius
    saucer_height = 2.5    # Saucer height
    core_radius = 4        # Central sphere/oval core radius
    core_height = 5        # Height of central core (oval)
    resolution = 50        # Resolution for meshgrids
    grid_shape = (resolution, resolution)
    
    # Create figure
    fig = go.Figure()
    
    # Create the central oval core (spheroid)
    phi = np.linspace(0, np.pi, resolution)
    theta = np.linspace(0, 2*np.pi, resolution)
    core_grid_shape = (resolution, resolution)
    theta_grid, phi_grid = create_consistent_meshgrid(theta, phi, core_grid_shape)
    
    # Create slightly oval core (vertically elongated sphere)
    x_core = core_radius * np.sin(phi_grid) * np.cos(theta_grid)
    y_core = core_radius * np.sin(phi_grid) * np.sin(theta_grid)
    z_core = core_height/core_radius * core_radius * np.cos(phi_grid)
    
    # Add the core
    fig.add_trace(go.Surface(
        x=x_core, y=y_core, z=z_core,
        colorscale='Blues',
        showscale=False,
        opacity=0.8,
        name="Central Core"
    ))
    
    # Create the rotating outer saucer with teardrop profile
    # Create top surface with teardrop profile (smoother aerodynamic curve)
    theta_saucer = np.linspace(0, 2*np.pi, resolution)
    r_saucer = np.linspace(core_radius*0.9, saucer_radius, resolution)  # Start from close to core
    saucer_grid_shape = (resolution, resolution)
    theta_grid, r_grid = create_consistent_meshgrid(theta_saucer, r_saucer, saucer_grid_shape)
    
    # Calculate x,y coordinates of the saucer
    x_saucer = r_grid * np.cos(theta_grid)
    y_saucer = r_grid * np.sin(theta_grid)
    
    # Create teardrop profile for top and bottom (for aerodynamic shape)
    # Normalize radius for profile calculation
    normalized_r = (r_grid - core_radius*0.9) / (saucer_radius - core_radius*0.9)
    
    # Top profile - teardrop shape
    z_top = saucer_height/2 * (1 - normalized_r**0.5)
    
    # Bottom profile - inverse teardrop shape
    z_bottom = -saucer_height/2 * (1 - normalized_r**0.5)
    
    # Add the top saucer surface
    fig.add_trace(go.Surface(
        x=x_saucer, y=y_saucer, z=z_top,
        colorscale='Viridis',
        showscale=False,
        opacity=0.85,
        name="Rotating Saucer (Top)"
    ))
    
    # Add the bottom saucer surface
    fig.add_trace(go.Surface(
        x=x_saucer, y=y_saucer, z=z_bottom,
        colorscale='Viridis',
        showscale=False,
        opacity=0.85,
        name="Rotating Saucer (Bottom)"
    ))
    
    # Create the saucer edge (connecting top and bottom)
    theta_edge = np.linspace(0, 2*np.pi, resolution)
    height_edge = np.linspace(z_bottom[0][-1], z_top[0][-1], 20)  # Edge from bottom to top at outer radius
    edge_grid_shape = (resolution, 20)
    
    theta_grid, height_grid = create_consistent_meshgrid(theta_edge, height_edge, edge_grid_shape)
    
    x_edge = saucer_radius * np.cos(theta_grid)
    y_edge = saucer_radius * np.sin(theta_grid)
    
    # Add the edge surface
    fig.add_trace(go.Surface(
        x=x_edge, y=y_edge, z=height_grid,
        colorscale='Viridis',
        showscale=False,
        opacity=0.85,
        name="Saucer Edge"
    ))
    
    # Create the C-beam maglev attachment structures connecting core to saucer
    # We'll create 8 C-beams equally spaced around
    n_beams = 8
    beam_width = 0.4
    beam_angles = np.linspace(0, 2*np.pi, n_beams, endpoint=False)
    
    for angle in beam_angles:
        # Create coordinates for C-beam shape
        c_radius = np.linspace(core_radius, saucer_radius * 0.6, 20)
        c_angle_1 = np.ones(20) * (angle - beam_width/2)
        c_angle_2 = np.ones(20) * (angle + beam_width/2)
        
        # C-beam trace 1 (left side)
        x_beam_1 = c_radius * np.cos(c_angle_1)
        y_beam_1 = c_radius * np.sin(c_angle_1)
        z_beam_1 = np.zeros(20)  # At the middle of the UFO
        
        # C-beam trace 2 (right side)
        x_beam_2 = c_radius * np.cos(c_angle_2)
        y_beam_2 = c_radius * np.sin(c_angle_2)
        z_beam_2 = np.zeros(20)  # At the middle of the UFO
        
        # Add C-beam traces
        fig.add_trace(go.Scatter3d(
            x=x_beam_1, y=y_beam_1, z=z_beam_1,
            mode='lines',
            line=dict(color='silver', width=6),
            name=f"Maglev C-Beam"
        ))
        
        fig.add_trace(go.Scatter3d(
            x=x_beam_2, y=y_beam_2, z=z_beam_2,
            mode='lines',
            line=dict(color='silver', width=6),
            name=f"Maglev C-Beam"
        ))
        
        # Cross-connector
        x_conn = [x_beam_1[-1], x_beam_2[-1]]
        y_conn = [y_beam_1[-1], y_beam_2[-1]]
        z_conn = [z_beam_1[-1], z_beam_2[-1]]
        
        fig.add_trace(go.Scatter3d(
            x=x_conn, y=y_conn, z=z_conn,
            mode='lines',
            line=dict(color='silver', width=6),
            name=f"Maglev Connector"
        ))
    
    # Add the air vents with deflector flaps (6 engines, 3 pointing up, 3 pointing down)
    n_engines = 6
    engine_positions = []
    
    # Calculate engine positions equally spaced around the saucer edge
    engine_angles = np.linspace(0, 2*np.pi, n_engines, endpoint=False)
    
    # Create the engine positions
    for i, angle in enumerate(engine_angles):
        x = saucer_radius * 0.8 * np.cos(angle)
        y = saucer_radius * 0.8 * np.sin(angle)
        
        # Engines alternate between upward and downward facing
        z_direction = 1 if i % 2 == 0 else -1
        z = 0  # Central position
        
        engine_positions.append((x, y, z, z_direction, angle))
    
    # Add the engines and air vents
    for i, (x, y, z, direction, angle) in enumerate(engine_positions):
        engine_radius = 0.8
        engine_length = 1.5
        
        # Air intake and output vents
        # Create angled cylinder for air path
        # Cylinder base at (x,y,z) with direction angle
        cylinder_r = np.linspace(0, engine_radius, 10)
        cylinder_theta = np.linspace(0, 2*np.pi, 20)
        cylinder_grid_shape = (20, 10)
        cylinder_theta_grid, cylinder_r_grid = create_consistent_meshgrid(cylinder_theta, cylinder_r, cylinder_grid_shape)
        
        # Calculate coordinates of cylinder base - tangent to the saucer edge
        x_cylinder_base = x
        y_cylinder_base = y
        z_cylinder_base = z
        
        # Engine body is angled based on its position and direction
        # Radial component (outward from center)
        radial_vector = np.array([np.cos(angle), np.sin(angle), 0])
        # Vertical component (up or down based on direction)
        vertical_vector = np.array([0, 0, direction])
        # Combine for a 45-degree angled direction
        engine_vector = radial_vector + 0.3 * vertical_vector
        engine_vector = engine_vector / np.linalg.norm(engine_vector)  # Normalize
        
        # Calculate points along the engine path
        engine_points = []
        for t in np.linspace(0, engine_length, 10):
            point = np.array([x_cylinder_base, y_cylinder_base, z_cylinder_base]) + t * engine_vector
            engine_points.append(point)
        
        # Create a path for the engine
        x_path = [p[0] for p in engine_points]
        y_path = [p[1] for p in engine_points]
        z_path = [p[2] for p in engine_points]
        
        # Draw the engine body
        fig.add_trace(go.Scatter3d(
            x=x_path, y=y_path, z=z_path,
            mode='lines',
            line=dict(color='grey', width=10),
            name=f"Engine Path {i+1}"
        ))
        
        # Create the deflector flaps at the engine exit
        flap_length = 0.5
        
        # Position at the end of the engine path
        x_flap_base = x_path[-1]
        y_flap_base = y_path[-1]
        z_flap_base = z_path[-1]
        
        # Create four flaps around the engine exit
        for flap_angle in [0, np.pi/2, np.pi, 3*np.pi/2]:
            # Flap direction vector - perpendicular to engine vector
            # and at angle around the engine
            flap_x = np.cos(angle + flap_angle)
            flap_y = np.sin(angle + flap_angle)
            flap_direction = np.array([flap_x, flap_y, 0])
            
            # Normalize and adjust
            flap_direction = flap_direction - np.dot(flap_direction, engine_vector) * engine_vector
            if np.linalg.norm(flap_direction) > 0:
                flap_direction = flap_direction / np.linalg.norm(flap_direction)
            
            # Calculate flap end point
            flap_end = np.array([x_flap_base, y_flap_base, z_flap_base]) + flap_length * flap_direction
            
            # Draw the flap
            fig.add_trace(go.Scatter3d(
                x=[x_flap_base, flap_end[0]],
                y=[y_flap_base, flap_end[1]],
                z=[z_flap_base, flap_end[2]],
                mode='lines',
                line=dict(color='darkred', width=5),
                name=f"Deflector Flap"
            ))
    
    # Add viewport dome at the top of the core
    viewport_radius = 1.5
    phi_viewport = np.linspace(0, np.pi/2, 20)
    theta_viewport = np.linspace(0, 2*np.pi, 30)
    viewport_grid_shape = (30, 20)
    theta_grid, phi_grid = create_consistent_meshgrid(theta_viewport, phi_viewport, viewport_grid_shape)
    
    x_viewport = viewport_radius * np.sin(phi_grid) * np.cos(theta_grid)
    y_viewport = viewport_radius * np.sin(phi_grid) * np.sin(theta_grid)
    z_viewport = viewport_radius * np.cos(phi_grid) + core_height/2 + 0.5
    
    fig.add_trace(go.Surface(
        x=x_viewport, y=y_viewport, z=z_viewport,
        colorscale='Cividis',
        showscale=False,
        opacity=0.7,
        name="Viewport Dome"
    ))
    
    # Add small windows around the core
    n_windows = 12
    window_radius = 0.4
    window_positions = []
    
    # Calculate window positions in two rows
    window_angles = np.linspace(0, 2*np.pi, n_windows//2, endpoint=False)
    
    for angle in window_angles:
        # Upper row of windows
        window_positions.append((
            core_radius * 0.95 * np.cos(angle),
            core_radius * 0.95 * np.sin(angle),
            core_height * 0.3
        ))
        
        # Lower row of windows
        window_positions.append((
            core_radius * 0.95 * np.cos(angle + np.pi/(n_windows//2)),
            core_radius * 0.95 * np.sin(angle + np.pi/(n_windows//2)),
            core_height * -0.3
        ))
    
    # Add the windows
    for i, (x, y, z) in enumerate(window_positions):
        phi_window = np.linspace(0, 2*np.pi, 20)
        theta_window = np.linspace(0, 2*np.pi, 20)
        window_grid_shape = (20, 20)
        phi_grid, theta_grid = create_consistent_meshgrid(phi_window, theta_window, window_grid_shape)
        
        # Calculate window surface (basically a circle)
        x_window = x + window_radius * np.cos(theta_grid)
        y_window = y + window_radius * np.sin(theta_grid)
        z_window = np.ones_like(x_window) * z
        
        # Add window
        fig.add_trace(go.Scatter3d(
            x=x_window.flatten(),
            y=y_window.flatten(),
            z=z_window.flatten(),
            mode='markers',
            marker=dict(
                size=3,
                color='cyan',
                opacity=0.8
            ),
            name=f"Window {i+1}"
        ))
    
    # Update layout with improved camera view
    fig.update_layout(
        title="UFO Design with Triple Hybrid Engine System",
        width=800,
        height=600,
        scene=dict(
            xaxis_title="X (meters)",
            yaxis_title="Y (meters)",
            zaxis_title="Z (meters)",
            aspectmode="data",
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=0.7),
                up=dict(x=0, y=0, z=1)
            )
        ),
        margin=dict(l=0, r=0, b=0, t=30)
    )
    
    return fig

def create_integration_diagram():
    """Create a system integration diagram showing how the Triple Hybrid Engine connects to other systems"""
    # Create nodes
    nodes = [
        dict(name="Triple Hybrid<br>Engine System", x=0, y=0, size=30, color="red"),
        dict(name="Quantum Computing<br>Core", x=-1, y=1, size=25, color="blue"),
        dict(name="Navigation<br>Systems", x=1, y=1, size=20, color="green"),
        dict(name="Power<br>Distribution", x=0, y=-1, size=25, color="purple"),
        dict(name="Life Support<br>Systems", x=-1, y=-1, size=20, color="orange"),
        dict(name="Structural<br>Elements", x=1, y=-1, size=20, color="brown"),
        dict(name="AI Integration<br>Layer", x=0, y=1.5, size=25, color="cyan"),
        dict(name="Sensor<br>Array", x=-1.5, y=0, size=20, color="magenta"),
        dict(name="Communication<br>Systems", x=1.5, y=0, size=20, color="lime")
    ]
    
    # Create edges
    edges = [
        (0, 1), (0, 2), (0, 3), (0, 4), (0, 5),  # Triple Hybrid connects to everything
        (1, 6), (2, 6),  # Quantum and Nav connect to AI
        (6, 7), (6, 8),  # AI connects to Sensors and Comms
        (1, 3), (1, 7),  # Quantum connects to Power and Sensors
        (3, 4), (3, 5),  # Power connects to Life Support and Structure
    ]
    
    # Create edge trace
    edge_x = []
    edge_y = []
    edge_text = []
    
    for edge in edges:
        x0, y0 = nodes[edge[0]]["x"], nodes[edge[0]]["y"]
        x1, y1 = nodes[edge[1]]["x"], nodes[edge[1]]["y"]
        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])
        
        # Add connection description
        if edge == (0, 1):
            edge_text.append("Quantum-enhanced propulsion control")
        elif edge == (0, 2):
            edge_text.append("Navigation feedback loops")
        elif edge == (0, 3):
            edge_text.append("Power supply & distribution")
        elif edge == (0, 4):
            edge_text.append("Environmental regulation")
        elif edge == (0, 5):
            edge_text.append("Structural integrity monitoring")
        elif edge == (1, 6):
            edge_text.append("Quantum-AI interface")
        elif edge == (2, 6):
            edge_text.append("Navigation data processing")
        elif edge == (6, 7):
            edge_text.append("Sensor data integration")
        elif edge == (6, 8):
            edge_text.append("Communication protocols")
        elif edge == (1, 3):
            edge_text.append("Power optimization")
        elif edge == (1, 7):
            edge_text.append("Quantum sensor calibration")
        elif edge == (3, 4):
            edge_text.append("Life support power requirements")
        elif edge == (3, 5):
            edge_text.append("Structural power distribution")
        else:
            edge_text.append("System connection")
    
    edge_trace = go.Scatter(
        x=edge_x, y=edge_y,
        line=dict(width=1.5, color='#888'),
        hoverinfo='text',
        mode='lines',
        text=edge_text,
        name="System Connections"
    )
    
    # Create node trace
    node_x = [node["x"] for node in nodes]
    node_y = [node["y"] for node in nodes]
    node_text = [node["name"] for node in nodes]
    node_size = [node["size"] for node in nodes]
    node_color = [node["color"] for node in nodes]
    
    node_trace = go.Scatter(
        x=node_x, y=node_y,
        mode='markers+text',
        text=node_text,
        textposition="top center",
        hoverinfo='text',
        marker=dict(
            showscale=False,
            color=node_color,
            size=node_size,
            line=dict(width=2, color='DarkSlateGrey')
        ),
        name="System Components"
    )
    
    # Create figure
    fig = go.Figure(data=[edge_trace, node_trace])
    
    # Update layout
    fig.update_layout(
        title="UFO Systems Integration Diagram",
        showlegend=False,
        hovermode='closest',
        margin=dict(b=20, l=5, r=5, t=40),
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        width=800,
        height=600
    )
    
    return fig

def create_rotation_mechanism_visualization():
    """Create visualization of the rotating saucer mechanism showing airflow effect"""
    # Create the base figure
    fig = go.Figure()
    
    # Parameters
    center_radius = 4
    saucer_radius = 12
    rotation_steps = 6  # Number of steps to show rotation effect
    
    # Create static central core
    theta = np.linspace(0, 2*np.pi, 50)
    phi = np.linspace(0, np.pi, 50)
    core_grid_shape = (50, 50)
    theta_grid, phi_grid = create_consistent_meshgrid(theta, phi, core_grid_shape)
    
    x_core = center_radius * np.sin(phi_grid) * np.cos(theta_grid)
    y_core = center_radius * np.sin(phi_grid) * np.sin(theta_grid)
    z_core = center_radius * np.cos(phi_grid)
    
    # Add central core
    fig.add_trace(go.Surface(
        x=x_core, y=y_core, z=z_core,
        colorscale='Blues',
        showscale=False,
        opacity=0.8,
        name="Central Core"
    ))
    
    # Create flat saucer (simplified)
    r_saucer = np.linspace(center_radius*1.2, saucer_radius, 30)
    theta_saucer = np.linspace(0, 2*np.pi, 50)
    saucer_grid_shape = (50, 30)
    theta_grid, r_grid = create_consistent_meshgrid(theta_saucer, r_saucer, saucer_grid_shape)
    
    x_saucer = r_grid * np.cos(theta_grid)
    y_saucer = r_grid * np.sin(theta_grid)
    z_saucer = np.zeros_like(x_saucer)
    
    # Add simplified saucer
    fig.add_trace(go.Surface(
        x=x_saucer, y=y_saucer, z=z_saucer,
        colorscale='Viridis',
        showscale=False,
        opacity=0.7,
        name="Rotating Saucer"
    ))
    
    # Create air vent positions (12 vents in total)
    n_vents = 12
    vent_angles = np.linspace(0, 2*np.pi, n_vents, endpoint=False)
    vent_positions = []
    for angle in vent_angles:
        x = saucer_radius * 0.8 * np.cos(angle)
        y = saucer_radius * 0.8 * np.sin(angle)
        z = 0
        vent_positions.append((x, y, z, angle))
    
    # Add vents
    for i, (x, y, z, angle) in enumerate(vent_positions):
        # Create vent opening
        vent_radius = 0.4
        vent_theta = np.linspace(0, 2*np.pi, 20)
        vent_grid_shape = (20, 1)
        vent_theta_grid, vent_r_grid = create_consistent_meshgrid(vent_theta, np.array([vent_radius]), vent_grid_shape)
        
        x_vent = x + vent_radius * np.cos(vent_theta_grid)
        y_vent = y + vent_radius * np.sin(vent_theta_grid)
        z_vent = np.zeros_like(x_vent)
        
        # Add vent opening
        fig.add_trace(go.Scatter3d(
            x=x_vent.flatten(),
            y=y_vent.flatten(),
            z=z_vent.flatten(),
            mode='markers',
            marker=dict(
                size=5,
                color='darkred',
                opacity=0.9
            ),
            name=f"Air Vent {i+1}"
        ))
    
    # Create rotation effect with airflow visualization
    for step in range(rotation_steps):
        rotation_angle = step * (2*np.pi / rotation_steps / 3)  # Partial rotation to show steps
        
        # Add airflow streams for each vent
        for i, (x, y, z, angle) in enumerate(vent_positions):
            # Adjust vent position based on rotation
            rotated_angle = angle + rotation_angle
            x_rotated = saucer_radius * 0.8 * np.cos(rotated_angle)
            y_rotated = saucer_radius * 0.8 * np.sin(rotated_angle)
            
            # Create airflow path with increasing intensity based on rotation
            intensity = 0.5 + step/(rotation_steps*2)  # Intensity increases with rotation
            airflow_length = 3 * intensity
            
            # Airflow direction based on vent position (alternating up/down)
            z_direction = 1 if i % 2 == 0 else -1
            
            # Calculate airflow path
            path_points = 10
            x_path = np.linspace(x_rotated, x_rotated + airflow_length * np.cos(rotated_angle), path_points)
            y_path = np.linspace(y_rotated, y_rotated + airflow_length * np.sin(rotated_angle), path_points)
            z_path = np.linspace(z, z + z_direction * airflow_length * 0.5, path_points)
            
            # Create color intensity based on distance (fading effect)
            color_intensity = np.linspace(1, 0, path_points)
            colors = []
            for ci in color_intensity:
                # Blue for upward, red for downward airflow
                if z_direction > 0:
                    colors.append(f'rgba(30, 144, 255, {ci*intensity})')  # Blue with fading opacity
                else:
                    colors.append(f'rgba(220, 20, 60, {ci*intensity})')  # Red with fading opacity
            
            # Add airflow path
            fig.add_trace(go.Scatter3d(
                x=x_path, y=y_path, z=z_path,
                mode='lines',
                line=dict(
                    color=colors[0],
                    width=5 * intensity
                ),
                name=f"Airflow {i+1} (Step {step+1})",
                showlegend=False,
                opacity=intensity
            ))
    
    # Add annotations for the rotation mechanism
    # MagLev C-beam connectors (simplified)
    n_beams = 8
    beam_width = 0.3
    beam_angles = np.linspace(0, 2*np.pi, n_beams, endpoint=False)
    
    for angle in beam_angles:
        # Create coordinates for C-beam shape
        c_radius = np.linspace(center_radius*1.1, saucer_radius * 0.5, 20)
        c_angle_1 = np.ones(20) * (angle - beam_width/2)
        c_angle_2 = np.ones(20) * (angle + beam_width/2)
        
        # C-beam trace 1 (left side)
        x_beam_1 = c_radius * np.cos(c_angle_1)
        y_beam_1 = c_radius * np.sin(c_angle_1)
        z_beam_1 = np.zeros(20)  # At the middle of the UFO
        
        # Add C-beam traces
        fig.add_trace(go.Scatter3d(
            x=x_beam_1, y=y_beam_1, z=z_beam_1,
            mode='lines',
            line=dict(color='silver', width=3),
            name=f"MagLev C-Beam",
            showlegend=False
        ))
    
    # Add annotation arrows for rotation direction
    arrow_points = 16
    arrow_angles = np.linspace(0, 2*np.pi, arrow_points, endpoint=False)
    arrow_radius = saucer_radius * 0.65
    arrow_length = saucer_radius * 0.1
    
    for angle in arrow_angles:
        # Arrow start point
        x_start = arrow_radius * np.cos(angle)
        y_start = arrow_radius * np.sin(angle)
        z_start = 0.5  # Slightly above the saucer
        
        # Arrow end point (tangential direction for rotation)
        x_end = x_start + arrow_length * np.cos(angle + np.pi/2)
        y_end = y_start + arrow_length * np.sin(angle + np.pi/2)
        z_end = z_start
        
        # Add rotation direction arrow
        fig.add_trace(go.Scatter3d(
            x=[x_start, x_end],
            y=[y_start, y_end],
            z=[z_start, z_end],
            mode='lines',
            line=dict(
                color='rgba(255, 165, 0, 0.7)',
                width=5,
                dash='dash'
            ),
            name="Rotation Direction",
            showlegend=False
        ))
    
    # Update layout
    fig.update_layout(
        title="Saucer Rotation Mechanism with Airflow Enhancement",
        width=800,
        height=600,
        scene=dict(
            xaxis_title="X (meters)",
            yaxis_title="Y (meters)",
            zaxis_title="Z (meters)",
            aspectmode="data",
            camera=dict(
                eye=dict(x=0.1, y=0.1, z=2),
                up=dict(x=0, y=0, z=1)
            )
        ),
        margin=dict(l=0, r=0, b=0, t=30)
    )
    
    return fig

def create_ai_integration_diagram():
    """Create a visualization of the AI integration with quantum systems"""
    # Create categories and metrics
    categories = [
        'Propulsion Control', 'Navigation', 'Sensor Integration', 
        'Energy Management', 'Life Support', 'Decision Making',
        'Anomaly Detection', 'Communication', 'Threat Assessment',
        'Terrain Analysis', 'Weather Processing', 'System Diagnostics'
    ]
    
    ai_quantum_integration = [95, 92, 98, 90, 85, 97, 99, 88, 93, 91, 94, 96]
    conventional_systems = [70, 75, 68, 72, 78, 65, 70, 80, 60, 75, 65, 70]
    
    # Add the first value at the end to close the radar chart
    categories = categories + [categories[0]]
    ai_quantum_integration = ai_quantum_integration + [ai_quantum_integration[0]]
    conventional_systems = conventional_systems + [conventional_systems[0]]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=ai_quantum_integration,
        theta=categories,
        fill='toself',
        name='AI-Quantum Integration',
        line_color='rgba(0, 150, 200, 0.8)',
        fillcolor='rgba(0, 150, 200, 0.3)'
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=conventional_systems,
        theta=categories,
        fill='toself',
        name='Conventional Systems',
        line_color='rgba(200, 80, 0, 0.8)',
        fillcolor='rgba(200, 80, 0, 0.3)'
    ))
    
    fig.update_layout(
        title="AI-Quantum Integration Performance vs. Conventional Systems",
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )
        ),
        showlegend=True,
        width=800,
        height=600
    )
    
    return fig

def create_performance_metrics():
    """Create performance metrics visualization for the UFO design"""
    # Define metrics
    metrics = {
        "Maximum Speed": {"AI-Quantum": 98, "Conventional": 62, "Unit": "Mach", "Improvement": "+58%"},
        "Energy Efficiency": {"AI-Quantum": 95, "Conventional": 58, "Unit": "%", "Improvement": "+64%"},
        "Maneuverability": {"AI-Quantum": 97, "Conventional": 55, "Unit": "Response Rate", "Improvement": "+76%"},
        "Stability": {"AI-Quantum": 94, "Conventional": 70, "Unit": "Vibration Dampening", "Improvement": "+34%"},
        "Stealth Capability": {"AI-Quantum": 90, "Conventional": 40, "Unit": "Radar Cross-Section", "Improvement": "+125%"},
        "Computation Speed": {"AI-Quantum": 99, "Conventional": 58, "Unit": "PFLOPS", "Improvement": "+70%"},
        "System Redundancy": {"AI-Quantum": 92, "Conventional": 65, "Unit": "Failure Points", "Improvement": "+41%"},
        "Operational Range": {"AI-Quantum": 96, "Conventional": 60, "Unit": "km", "Improvement": "+60%"}
    }
    
    # Create figure with subplots
    fig = make_subplots(
        rows=len(metrics), 
        cols=1,
        subplot_titles=[f"{metric} ({data['Unit']})" for metric, data in metrics.items()],
        vertical_spacing=0.03
    )
    
    # Add bar charts for each metric
    for i, (metric, data) in enumerate(metrics.items(), 1):
        fig.add_trace(
            go.Bar(
                x=["AI-Quantum UFO", "Conventional Aircraft"],
                y=[data["AI-Quantum"], data["Conventional"]],
                text=[f"{data['AI-Quantum']}%", f"{data['Conventional']}%"],
                textposition="auto",
                marker_color=["rgba(0, 150, 200, 0.8)", "rgba(200, 80, 0, 0.8)"],
                name=metric
            ),
            row=i, col=1
        )
        
        # Add improvement percentage annotation
        fig.add_annotation(
            x=0.95,
            y=data["AI-Quantum"] / 2,
            text=data["Improvement"],
            showarrow=False,
            font=dict(color="white", size=14),
            bgcolor="green",
            bordercolor="green",
            borderwidth=1,
            borderpad=3,
            xref=f"x{i}", 
            yref=f"y{i}"
        )
    
    # Update layout
    fig.update_layout(
        title="Performance Comparison: AI-Quantum UFO vs. Conventional Aircraft",
        showlegend=False,
        height=200 * len(metrics),
        width=800,
        margin=dict(t=50, b=20, l=20, r=20)
    )
    
    # Update y-axis ranges
    for i in range(1, len(metrics) + 1):
        fig.update_yaxes(range=[0, 100], row=i, col=1)
        fig.update_xaxes(tickangle=0, row=i, col=1)
    
    return fig

def create_distributor_core_visualization():
    """Create an interactive visualization of the Distributor Core based on notes"""
    # Create figure with subplots
    fig = make_subplots(
        rows=1, cols=1,
        specs=[[{"type": "scatter3d"}]]
    )
    
    # Core parameters
    radius = 5
    inner_radius = 2
    resolution = 36
    
    # Create the spherical shell for the distributor core
    phi = np.linspace(0, np.pi, resolution)
    theta = np.linspace(0, 2 * np.pi, resolution)
    # Use our consistent meshgrid helper
    core_grid_shape = (resolution, resolution)
    theta_grid, phi_grid = create_consistent_meshgrid(theta, phi, core_grid_shape)
    
    # Outer sphere
    x_outer = radius * np.sin(phi_grid) * np.cos(theta_grid)
    y_outer = radius * np.sin(phi_grid) * np.sin(theta_grid)
    z_outer = radius * np.cos(phi_grid)
    
    # Inner sphere (for hollow effect)
    x_inner = inner_radius * np.sin(phi_grid) * np.cos(theta_grid)
    y_inner = inner_radius * np.sin(phi_grid) * np.sin(theta_grid)
    z_inner = inner_radius * np.cos(phi_grid)
    
    # Add outer sphere
    fig.add_trace(
        go.Surface(
            x=x_outer, y=y_outer, z=z_outer,
            colorscale='Blues',
            opacity=0.7,
            showscale=False,
            name="Distributor Core Shell"
        )
    )
    
    # Add inner sphere (with opposite normals)
    fig.add_trace(
        go.Surface(
            x=x_inner, y=y_inner, z=z_inner,
            colorscale='Reds',
            opacity=0.5,
            showscale=False,
            name="Inner Core"
        )
    )
    
    # Create the interconnection lattice (inspired by notes)
    # Create 12 points distributed on the sphere for the quantum nodes
    node_count = 12
    node_phi = np.linspace(0.2*np.pi, 0.8*np.pi, 4)
    node_theta = np.linspace(0, 2*np.pi, node_count//4, endpoint=False)
    
    node_points = []
    for p in node_phi:
        for t in node_theta:
            x = 0.8 * radius * np.sin(p) * np.cos(t)
            y = 0.8 * radius * np.sin(p) * np.sin(t)
            z = 0.8 * radius * np.cos(p)
            node_points.append((x, y, z))
    
    # Add quantum nodes
    node_x = [p[0] for p in node_points]
    node_y = [p[1] for p in node_points]
    node_z = [p[2] for p in node_points]
    
    fig.add_trace(
        go.Scatter3d(
            x=node_x, y=node_y, z=node_z,
            mode='markers',
            marker=dict(
                size=10,
                color='cyan',
                opacity=0.8,
                symbol='circle'
            ),
            name="Quantum Nodes"
        )
    )
    
    # Create interconnections between nodes (based on their proximity)
    edge_x, edge_y, edge_z = [], [], []
    for i, p1 in enumerate(node_points):
        for j, p2 in enumerate(node_points[i+1:], i+1):
            # Calculate distance between nodes
            dist = np.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2 + (p1[2]-p2[2])**2)
            # Connect only nearby nodes to avoid a messy visualization
            if dist < radius * 0.8:
                edge_x.extend([p1[0], p2[0], None])
                edge_y.extend([p1[1], p2[1], None])
                edge_z.extend([p1[2], p2[2], None])
    
    fig.add_trace(
        go.Scatter3d(
            x=edge_x, y=edge_y, z=edge_z,
            mode='lines',
            line=dict(color='rgba(0, 255, 255, 0.6)', width=2),
            name="Quantum Connections"
        )
    )
    
    # Add central connection to inner core
    central_x, central_y, central_z = [], [], []
    for p in node_points:
        # Connect each node to the center
        central_x.extend([p[0], 0, None])
        central_y.extend([p[1], 0, None])
        central_z.extend([p[2], 0, None])
    
    fig.add_trace(
        go.Scatter3d(
            x=central_x, y=central_y, z=central_z,
            mode='lines',
            line=dict(color='rgba(255, 150, 0, 0.4)', width=1),
            name="Core Connections"
        )
    )
    
    # Add rotating energy field visualization (based on the notes)
    # Create a toroidal field around the distributor core
    torus_radius = radius * 0.9
    tube_radius = radius * 0.15
    torus_theta = np.linspace(0, 2*np.pi, 50)
    tube_phi = np.linspace(0, 2*np.pi, 20)
    # Use our consistent meshgrid helper
    torus_grid_shape = (50, 20)
    torus_theta_grid, tube_phi_grid = create_consistent_meshgrid(torus_theta, tube_phi, torus_grid_shape)
    
    # Compute the coordinates for the torus
    x_torus = (torus_radius + tube_radius * np.cos(tube_phi_grid)) * np.cos(torus_theta_grid)
    y_torus = (torus_radius + tube_radius * np.cos(tube_phi_grid)) * np.sin(torus_theta_grid)
    z_torus = tube_radius * np.sin(tube_phi_grid)
    
    # Add the energy field torus
    fig.add_trace(
        go.Surface(
            x=x_torus, y=y_torus, z=z_torus,
            colorscale='Viridis',
            opacity=0.3,
            showscale=False,
            name="Energy Field"
        )
    )
    
    # Update layout
    fig.update_layout(
        title="Distributor Core with Quantum Lattice Architecture",
        width=800,
        height=700,
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode="data"
        ),
        margin=dict(l=0, r=0, b=0, t=30)
    )
    
    return fig

def create_triple_hybrid_engine_detailed():
    """Create a detailed visualization of the Triple Hybrid Engine based on user specifications"""
    # Create figure with subplots: main 3D model and cross-section view
    fig = make_subplots(
        rows=1, cols=2,
        specs=[[{'type': 'scene'}, {'type': 'xy'}]],
        subplot_titles=["3D Engine Model", "Cross-Section View"],
        column_widths=[0.5, 0.5]
    )
    
    # Engine dimensions
    length = 10
    radius = 3
    resolution = 36
    
    # Create engine body cylinder
    theta = np.linspace(0, 2*np.pi, resolution)
    z = np.linspace(0, length, resolution)
    # Use our consistent meshgrid helper
    engine_grid_shape = (resolution, resolution)
    theta_grid, z_grid = create_consistent_meshgrid(theta, z, engine_grid_shape)
    
    x_cylinder = radius * np.cos(theta_grid)
    y_cylinder = radius * np.sin(theta_grid)
    
    # Add the main engine body to the 3D model
    fig.add_trace(
        go.Surface(
            x=x_cylinder,
            y=y_cylinder,
            z=z_grid,
            colorscale='Viridis',
            opacity=0.8,
            showscale=False,
            name="Engine Housing"
        ),
        row=1, col=1
    )
    
    # Add engine components to 3D model
    
    # 1. Add engine intake (front)
    intake_z = np.linspace(-1, 0, 10)
    intake_radius = np.linspace(radius*0.8, radius, 10)
    intake_grid_shape = (resolution, 10)
    intake_theta_grid, intake_r_grid = create_consistent_meshgrid(theta, intake_radius, intake_grid_shape)
    
    x_intake = intake_r_grid * np.cos(intake_theta_grid)
    y_intake = intake_r_grid * np.sin(intake_theta_grid)
    z_intake = np.ones_like(x_intake) * 0
    
    fig.add_trace(
        go.Surface(
            x=x_intake,
            y=y_intake,
            z=z_intake,
            colorscale='Blues',
            opacity=0.7,
            showscale=False,
            name="Engine Intake"
        ),
        row=1, col=1
    )
    
    # 2. Add engine nozzle (rear)
    nozzle_z = np.linspace(length, length+2, 10)
    nozzle_radius = np.linspace(radius, radius*1.2, 10)
    nozzle_grid_shape = (resolution, 10)
    nozzle_theta_grid, nozzle_r_grid = create_consistent_meshgrid(theta, nozzle_radius, nozzle_grid_shape)
    
    x_nozzle = nozzle_r_grid * np.cos(nozzle_theta_grid)
    y_nozzle = nozzle_r_grid * np.sin(nozzle_theta_grid)
    
    fig.add_trace(
        go.Surface(
            x=x_nozzle,
            y=y_nozzle,
            z=nozzle_z,
            colorscale='Hot',
            opacity=0.8,
            showscale=False,
            name="Engine Nozzle"
        ),
        row=1, col=1
    )
    
    # 3. Add PETN Reaction Chamber (middle section)
    chamber_length = length * 0.3
    chamber_start = length * 0.4
    chamber_radius = radius * 0.6
    
    chamber_z = np.linspace(chamber_start, chamber_start + chamber_length, 20)
    chamber_grid_shape = (resolution, 20)
    chamber_theta_grid, chamber_z_grid = create_consistent_meshgrid(theta, chamber_z, chamber_grid_shape)
    
    x_chamber = chamber_radius * np.cos(chamber_theta_grid)
    y_chamber = chamber_radius * np.sin(chamber_theta_grid)
    
    fig.add_trace(
        go.Surface(
            x=x_chamber,
            y=y_chamber,
            z=chamber_z_grid,
            colorscale='Reds',
            opacity=0.9,
            showscale=False,
            name="PETN Reaction Chamber"
        ),
        row=1, col=1
    )
    
    # 4. Add Krebs Cycle visualizer ring
    krebs_radius = radius * 0.8
    krebs_tube_radius = radius * 0.1
    krebs_center_z = chamber_start + chamber_length / 2
    
    torus_theta = np.linspace(0, 2*np.pi, 50)
    tube_phi = np.linspace(0, 2*np.pi, 20)
    krebs_torus_shape = (50, 20)
    torus_theta_grid, tube_phi_grid = create_consistent_meshgrid(torus_theta, tube_phi, krebs_torus_shape)
    
    x_krebs = (krebs_radius + krebs_tube_radius * np.cos(tube_phi_grid)) * np.cos(torus_theta_grid)
    y_krebs = (krebs_radius + krebs_tube_radius * np.cos(tube_phi_grid)) * np.sin(torus_theta_grid)
    z_krebs = krebs_center_z + krebs_tube_radius * np.sin(tube_phi_grid)
    
    fig.add_trace(
        go.Surface(
            x=x_krebs,
            y=y_krebs,
            z=z_krebs,
            colorscale='Oranges',
            opacity=0.7,
            showscale=False,
            name="Krebs Cycle Visualizer"
        ),
        row=1, col=1
    )
    
    # 5. Add quantum control nodes to 3D model
    node_count = 8
    node_theta = np.linspace(0, 2*np.pi, node_count, endpoint=False)
    node_z = [length * 0.2, length * 0.6, length * 0.8]
    
    node_x, node_y, node_z_points = [], [], []
    for z in node_z:
        for t in node_theta:
            node_x.append(radius * 0.9 * np.cos(t))
            node_y.append(radius * 0.9 * np.sin(t))
            node_z_points.append(z)
    
    fig.add_trace(
        go.Scatter3d(
            x=node_x,
            y=node_y,
            z=node_z_points,
            mode='markers',
            marker=dict(
                size=8,
                color='cyan',
                opacity=0.8,
                symbol='circle'
            ),
            name="Quantum Control Nodes"
        ),
        row=1, col=1
    )
    
    # 6. Add plasma channels to 3D model
    plasma_count = 6
    plasma_theta = np.linspace(0, 2*np.pi, plasma_count, endpoint=False)
    plasma_r = radius * 0.7
    
    for i, t in enumerate(plasma_theta):
        x = plasma_r * np.cos(t)
        y = plasma_r * np.sin(t)
        
        # Create a spiral plasma channel
        spiral_z = np.linspace(chamber_start, chamber_start + chamber_length, 100)
        spiral_t = np.linspace(t, t + 4*np.pi, 100)
        
        spiral_x = x + 0.3 * np.sin(spiral_t) * (1 - (spiral_z - chamber_start) / chamber_length)
        spiral_y = y + 0.3 * np.cos(spiral_t) * (1 - (spiral_z - chamber_start) / chamber_length)
        
        fig.add_trace(
            go.Scatter3d(
                x=spiral_x,
                y=spiral_y,
                z=spiral_z,
                mode='lines',
                line=dict(
                    color=f'rgb({200-i*30}, {50+i*30}, {255-i*20})',
                    width=5
                ),
                name=f"Plasma Channel {i+1}"
            ),
            row=1, col=1
        )
    
    # Now create cross-section view with labels for better understanding
    
    # Create a slice through the middle of engine on y=0 plane
    x_cross = np.linspace(-radius*1.5, radius*1.5, 100)
    z_cross = np.linspace(-1, length+2, 100)
    x_grid, z_grid = np.meshgrid(x_cross, z_cross)
    y_grid = np.zeros_like(x_grid)
    
    # Base engine housing
    engine_mask = (x_grid**2 <= radius**2) & (z_grid >= 0) & (z_grid <= length)
    engine_values = np.zeros_like(x_grid)
    engine_values[engine_mask] = 1
    
    # Chamber mask
    chamber_mask = (x_grid**2 <= chamber_radius**2) & (z_grid >= chamber_start) & (z_grid <= chamber_start + chamber_length)
    engine_values[chamber_mask] = 2
    
    # Add cross-section to second subplot
    fig.add_trace(
        go.Heatmap(
            z=engine_values,
            x=x_cross,
            y=z_cross,
            colorscale=[
                [0, 'rgba(0,0,0,0)'],  # Transparent for outside
                [0.5, 'rgba(25,75,125,0.7)'],  # Blue for engine housing
                [1, 'rgba(200,50,25,0.9)']  # Red for reaction chamber
            ],
            showscale=False
        ),
        row=1, col=2
    )
    
    # Add flow line arrows showing the triple hybrid process
    # 1. Air intake flow
    fig.add_trace(
        go.Scatter(
            x=[-radius*0.8, -radius*0.4, 0],
            y=[0, length*0.25, chamber_start],
            mode='lines+markers',
            line=dict(color='lightblue', width=3, dash='dash'),
            marker=dict(size=10, symbol='arrow', angleref='previous'),
            name="Air Intake Flow"
        ),
        row=1, col=2
    )
    
    # 2. Fuel injection
    fig.add_trace(
        go.Scatter(
            x=[radius*0.8, radius*0.5, 0],
            y=[length*0.3, length*0.4, chamber_start + chamber_length*0.3],
            mode='lines+markers',
            line=dict(color='orange', width=3, dash='dash'),
            marker=dict(size=10, symbol='arrow', angleref='previous'),
            name="Fuel Injection"
        ),
        row=1, col=2
    )
    
    # 3. PETN catalyst flow
    fig.add_trace(
        go.Scatter(
            x=[0, 0],
            y=[chamber_start + chamber_length*0.3, chamber_start + chamber_length*0.7],
            mode='lines+markers',
            line=dict(color='red', width=3),
            marker=dict(size=10, symbol='arrow', angleref='previous'),
            name="PETN Reaction"
        ),
        row=1, col=2
    )
    
    # 4. Exhaust flow
    fig.add_trace(
        go.Scatter(
            x=[0, 0],
            y=[chamber_start + chamber_length, length + 1.5],
            mode='lines+markers',
            line=dict(color='yellow', width=3),
            marker=dict(size=10, symbol='arrow', angleref='previous'),
            name="Exhaust Flow"
        ),
        row=1, col=2
    )
    
    # Add labels to the cross-section
    annotations = [
        dict(
            x=0, y=length*0.15,
            text="Initial Compression",
            showarrow=True,
            arrowhead=1,
            ax=40, ay=0,
            font=dict(size=12, color="white"),
            bgcolor="rgba(0,0,100,0.7)",
            bordercolor="lightblue",
            borderwidth=2,
            borderpad=4,
            xref="x2", yref="y2"
        ),
        dict(
            x=0, y=chamber_start + chamber_length*0.5,
            text="PETN Reaction Chamber",
            showarrow=True,
            arrowhead=1,
            ax=-60, ay=0,
            font=dict(size=12, color="white"),
            bgcolor="rgba(150,30,30,0.7)",
            bordercolor="red",
            borderwidth=2,
            borderpad=4,
            xref="x2", yref="y2"
        ),
        dict(
            x=0, y=length*0.85,
            text="Acceleration Chamber",
            showarrow=True,
            arrowhead=1,
            ax=60, ay=0,
            font=dict(size=12, color="white"),
            bgcolor="rgba(100,70,0,0.7)",
            bordercolor="orange",
            borderwidth=2,
            borderpad=4,
            xref="x2", yref="y2"
        ),
        dict(
            x=0, y=length + 1,
            text="Thrust Exhaust",
            showarrow=True,
            arrowhead=1,
            ax=-40, ay=0,
            font=dict(size=12, color="white"),
            bgcolor="rgba(150,100,0,0.7)", 
            bordercolor="yellow",
            borderwidth=2,
            borderpad=4,
            xref="x2", yref="y2"
        )
    ]
    
    # Update layout with improved titles and better camera angles
    fig.update_layout(
        title="Triple Hybrid Engine with PETN Enhancement",
        height=700,
        showlegend=True,
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode="data",
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=0.8),
                up=dict(x=0, y=0, z=1)
            )
        ),
        xaxis2=dict(title="Engine Width"),
        yaxis2=dict(title="Engine Length"),
        annotations=annotations,
        margin=dict(l=0, r=0, b=0, t=40)
    )
    
    return fig

def create_2d_saucer_cross_section():
    """Create a 2D cross-section view of the saucer"""
    # Parameters
    radius = 10
    height = 3
    
    # Create a figure for the 2D saucer cross-section
    fig = go.Figure()
    
    # Add center circle for the core
    fig.add_trace(
        go.Scatter(
            x=[0],
            y=[0],
            mode='markers',
            marker=dict(
                size=radius*0.25*20,
                color='rgba(150,50,150,0.8)',
                line=dict(width=2, color='white')
            ),
            name="Distributor Core"
        )
    )
    
    # Add main saucer outline
    theta = np.linspace(0, 2*np.pi, 100)
    x_saucer = radius * np.cos(theta)
    y_saucer = radius*0.5 * np.sin(theta)
    fig.add_trace(
        go.Scatter(
            x=x_saucer,
            y=y_saucer,
            mode='lines',
            line=dict(width=3, color='rgba(50,120,240,0.7)'),
            fill='toself',
            fillcolor='rgba(50,120,240,0.5)',
            name="Main Saucer"
        )
    )
    
    # Add C-beam maglev attachments
    beam_count = 6
    beam_angles = np.linspace(0, 2*np.pi, beam_count, endpoint=False)
    beam_inner_radius = radius * 0.25 * 1.2
    beam_outer_radius = radius * 0.65
    
    for i, angle in enumerate(beam_angles):
        beam_x = [beam_inner_radius * np.cos(angle), beam_outer_radius * np.cos(angle)]
        beam_y = [beam_inner_radius * np.sin(angle), beam_outer_radius * np.sin(angle)]
        
        fig.add_trace(
            go.Scatter(
                x=beam_x,
                y=beam_y,
                mode='lines',
                line=dict(width=8, color='rgba(100,100,100,0.8)'),
                name=f"C-Beam {i+1}"
            )
        )
    
    # Add air vents
    for i in range(6):
        angle = 2*np.pi * i/6
        start_x = radius * 0.3 * np.cos(angle)
        start_y = radius * 0.3 * np.sin(angle)
        end_x = radius * 0.95 * np.cos(angle)
        end_y = radius * 0.95 * np.sin(angle)
        
        fig.add_trace(
            go.Scatter(
                x=[start_x, end_x],
                y=[start_y, end_y],
                mode='lines',
                line=dict(width=6, color='rgba(50,200,50,0.8)'),
                name=f"Air Vent {i+1}"
            )
        )
    
    # Add engine positions
    engine_positions = [
        {"x": 0, "y": -height*1.2},  # Bottom center
        {"x": radius*0.5, "y": -height*0.9},  # Bottom right
        {"x": -radius*0.5, "y": -height*0.9},  # Bottom left
        {"x": 0, "y": height*1.2},  # Top center
        {"x": radius*0.5, "y": height*0.9},  # Top right
        {"x": -radius*0.5, "y": height*0.9},  # Top left
    ]
    
    for i, engine in enumerate(engine_positions):
        fig.add_trace(
            go.Scatter(
                x=[engine["x"]],
                y=[engine["y"]],
                mode='markers',
                marker=dict(
                    size=15,
                    color='rgba(240,80,30,0.9)',
                    line=dict(width=1, color='black'),
                    symbol='circle'
                ),
                name=f"Engine {i+1}"
            )
        )
    
    # Add rotation direction indicators
    rotation_points = 12
    rotation_radius = radius * 0.75
    rotation_angles = np.linspace(0, 2*np.pi, rotation_points, endpoint=False)
    
    rotation_x = []
    rotation_y = []
    
    for i, angle in enumerate(rotation_angles):
        # Create tangential arrow direction
        start_x = rotation_radius * np.cos(angle)
        start_y = rotation_radius * np.sin(angle)
        
        # Calculate the end point (slightly curved arc)
        arc_length = np.pi / 12  # Small arc
        end_angle = angle + arc_length
        end_x = rotation_radius * np.cos(end_angle)
        end_y = rotation_radius * np.sin(end_angle)
        
        # Add to lists for the scatter trace
        rotation_x.extend([start_x, end_x, None])
        rotation_y.extend([start_y, end_y, None])
    
    # Add rotation indicators
    fig.add_trace(
        go.Scatter(
            x=rotation_x,
            y=rotation_y,
            mode='lines',
            line=dict(color='cyan', width=2, dash='solid'),
            name="Rotation Direction"
        )
    )
    
    # Add airflow arrows showing how rotation enhances airflow
    airflow_x = []
    airflow_y = []
    
    # For each vent, add an airflow arrow
    for i in range(6):
        angle = 2*np.pi * i/6
        
        # Start at the inner edge of the vent
        start_x = radius * 0.4 * np.cos(angle)
        start_y = radius * 0.4 * np.sin(angle)
        
        # End at the outer edge
        end_x = radius * 1.1 * np.cos(angle)
        end_y = radius * 1.1 * np.sin(angle)
        
        # Add to lists for the scatter trace
        airflow_x.extend([start_x, end_x, None])
        airflow_y.extend([start_y, end_y, None])
    
    # Add airflow indicators
    fig.add_trace(
        go.Scatter(
            x=airflow_x,
            y=airflow_y,
            mode='lines+markers',
            line=dict(color='lightblue', width=2, dash='dot'),
            marker=dict(size=8, symbol='arrow', angle=45),
            name="Airflow Direction"
        )
    )
    
    # Add labels
    annotations = [
        dict(
            x=0, y=0,
            text="Distributor Core",
            showarrow=True,
            arrowhead=1,
            ax=40, ay=0,
            font=dict(color="white", size=10),
            bgcolor="rgba(150,50,150,0.7)",
            bordercolor="white",
            borderwidth=1,
            borderpad=4
        ),
        dict(
            x=radius*0.8, y=0,
            text="Rotating Saucer",
            showarrow=True,
            arrowhead=1,
            ax=-40, ay=0,
            font=dict(color="white", size=10),
            bgcolor="rgba(50,120,240,0.7)",
            bordercolor="white",
            borderwidth=1,
            borderpad=4
        ),
        dict(
            x=radius*0.5, y=radius*0.4,
            text="C-Beam Maglev",
            showarrow=True,
            arrowhead=1,
            ax=0, ay=-30,
            font=dict(color="white", size=10),
            bgcolor="rgba(100,100,100,0.7)",
            bordercolor="white",
            borderwidth=1,
            borderpad=4
        ),
        dict(
            x=radius*0.7, y=radius*0.65,
            text="Air Vent",
            showarrow=True,
            arrowhead=1,
            ax=0, ay=-30,
            font=dict(color="white", size=10),
            bgcolor="rgba(50,200,50,0.7)",
            bordercolor="white",
            borderwidth=1,
            borderpad=4
        ),
        dict(
            x=0, y=-height*1.2,
            text="Triple Hybrid Engine",
            showarrow=True,
            arrowhead=1,
            ax=40, ay=0,
            font=dict(color="white", size=10),
            bgcolor="rgba(240,80,30,0.7)",
            bordercolor="white",
            borderwidth=1,
            borderpad=4
        ),
        dict(
            x=radius*0.5, y=height*0.9,
            text="Upper Engine",
            showarrow=True,
            arrowhead=1,
            ax=-40, ay=-20,
            font=dict(color="white", size=10),
            bgcolor="rgba(240,80,30,0.7)",
            bordercolor="white",
            borderwidth=1,
            borderpad=4
        )
    ]
    
    # Update layout
    fig.update_layout(
        title="Saucer Cross-Section",
        height=600,
        showlegend=False,
        xaxis=dict(
            title="Width", 
            showgrid=False, 
            range=[-radius*1.5, radius*1.5]
        ),
        yaxis=dict(
            title="Height", 
            showgrid=False, 
            range=[-radius*1.5, radius*1.5],
            scaleanchor="x",
            scaleratio=1
        ),
        annotations=annotations,
        margin=dict(l=0, r=0, b=0, t=40),
        template="plotly_dark"
    )
    
    return fig

def create_3d_cross_section():
    """Create a 3D cross-section view of the UFO"""
    # Parameters
    radius = 10
    height = 3
    resolution = 50
    
    # Create the 3D cross-section figure
    fig = go.Figure()
    
    # Create a half-disc for cross-section (main body)
    theta = np.linspace(0, np.pi, resolution)
    r = np.linspace(0, radius, resolution)
    theta_grid, r_grid = np.meshgrid(theta, r)
    
    x_disc = r_grid * np.cos(theta_grid)
    y_disc = r_grid * np.sin(theta_grid)
    z_disc_top = np.ones_like(x_disc) * (height/2)
    z_disc_bottom = np.ones_like(x_disc) * (-height/2)
    
    # Add the top half-disc surface
    fig.add_trace(
        go.Surface(
            x=x_disc, y=z_disc_top, z=y_disc,
            colorscale='Viridis',
            showscale=False,
            opacity=0.6,
            name="Main Hull - Top"
        )
    )
    
    # Add the bottom half-disc surface
    fig.add_trace(
        go.Surface(
            x=x_disc, y=z_disc_bottom, z=y_disc,
            colorscale='Viridis',
            showscale=False,
            opacity=0.6,
            name="Main Hull - Bottom"
        )
    )
    
    # Create a half-dome (top)
    phi = np.linspace(0, np.pi/2, resolution)
    theta = np.linspace(0, np.pi, resolution)
    dome_grid_shape = (resolution, resolution)
    theta_grid, phi_grid = create_consistent_meshgrid(theta, phi, dome_grid_shape)
    
    x_dome = radius * np.sin(phi_grid) * np.cos(theta_grid)
    y_dome = radius * np.cos(phi_grid) + (height/2)
    z_dome = radius * np.sin(phi_grid) * np.sin(theta_grid)
    
    # Add the dome
    fig.add_trace(
        go.Surface(
            x=x_dome, y=y_dome, z=z_dome,
            colorscale='Blues',
            showscale=False,
            opacity=0.5,
            name="Upper Dome"
        )
    )
    
    # Create a smaller inverted half-dome (bottom)
    bottom_radius = radius * 0.7
    x_bottom = bottom_radius * np.sin(phi_grid) * np.cos(theta_grid)
    y_bottom = -bottom_radius * np.cos(phi_grid) - (height/2)
    z_bottom = bottom_radius * np.sin(phi_grid) * np.sin(theta_grid)
    
    # Add the bottom dome
    fig.add_trace(
        go.Surface(
            x=x_bottom, y=y_bottom, z=z_bottom,
            colorscale='Reds',
            showscale=False,
            opacity=0.5,
            name="Propulsion Section"
        )
    )
    
    # Add distributor core
    core_radius = radius * 0.25
    core_x = 0
    core_y = 0
    core_z = 0
    
    # Create a sphere for the distributor core
    phi = np.linspace(0, np.pi, resolution)
    theta = np.linspace(0, np.pi, resolution)
    core_grid_shape = (resolution, resolution)
    theta_grid, phi_grid = create_consistent_meshgrid(theta, phi, core_grid_shape)
    
    x_core = core_x + core_radius * np.sin(phi_grid) * np.cos(theta_grid)
    y_core = core_y + core_radius * np.cos(phi_grid)
    z_core = core_z + core_radius * np.sin(phi_grid) * np.sin(theta_grid)
    
    fig.add_trace(
        go.Surface(
            x=x_core, y=y_core, z=z_core,
            colorscale='Plasma',
            showscale=False,
            opacity=0.7,
            name="Distributor Core"
        )
    )
    
    # Add Triple Hybrid Engine
    engine_radius = radius * 0.15
    engine_length = height
    engine_x = 0
    engine_y = -height/2 - engine_length/2
    engine_z = 0
    
    # Create a cylinder for the engine
    theta = np.linspace(0, np.pi, 30)
    y_engine = np.linspace(engine_y, engine_y + engine_length, 10)
    engine_grid_shape = (30, 10)
    theta_grid, y_grid = create_consistent_meshgrid(theta, y_engine, engine_grid_shape)
    
    x_engine = engine_x + engine_radius * np.cos(theta_grid)
    z_engine = engine_z + engine_radius * np.sin(theta_grid)
    
    fig.add_trace(
        go.Surface(
            x=x_engine, y=y_grid, z=z_engine,
            colorscale='Hot',
            showscale=False,
            opacity=0.8,
            name="Triple Hybrid Engine"
        )
    )
    
    # Add C-beam maglev attachment visualization
    beam_count = 6
    beam_angles = np.linspace(0, 2*np.pi, beam_count, endpoint=False)
    beam_inner_radius = core_radius * 1.2
    beam_outer_radius = radius * 0.65
    beam_width = 0.15
    
    for i, angle in enumerate(beam_angles):
        # Create curved C-beam
        beam_r = np.linspace(beam_inner_radius, beam_outer_radius, 20)
        beam_theta = np.linspace(angle - beam_width, angle + beam_width, 10)
        
        beam_grid_shape = (20, 10)
        beam_r_grid, beam_theta_grid = create_consistent_meshgrid(beam_r, beam_theta, beam_grid_shape)
        
        x_beam = beam_r_grid * np.cos(beam_theta_grid)
        z_beam = beam_r_grid * np.sin(beam_theta_grid)
        y_beam = np.zeros_like(x_beam)
        
        # Add C-beam
        fig.add_trace(
            go.Surface(
                x=x_beam, y=y_beam, z=z_beam,
                colorscale='Greys',
                showscale=False,
                opacity=0.7,
                name=f"C-Beam {i+1}"
            )
        )
    
    # Add component labels
    key_components = [
        {"name": "Distributor Core", "x": 0, "y": 0, "z": 0},
        {"name": "Quantum Computing Core", "x": 0, "y": height/4, "z": 0},
        {"name": "Triple Hybrid Engine", "x": 0, "y": -height/2 - engine_length/2, "z": 0},
        {"name": "PETN Chamber", "x": 0, "y": -height/2 - engine_length*0.75, "z": 0},
        {"name": "Navigation Systems", "x": radius*0.4, "y": height/3, "z": 0},
        {"name": "Power Distribution", "x": -radius*0.4, "y": height/3, "z": 0},
        {"name": "Life Support", "x": radius*0.6, "y": 0, "z": 0},
        {"name": "Sensor Array", "x": -radius*0.6, "y": 0, "z": 0},
        {"name": "C-Beam Maglev System", "x": radius*0.45, "y": 0, "z": radius*0.45},
        {"name": "Outer Rotating Saucer", "x": radius*0.85, "y": 0, "z": 0},
    ]
    
    # Add labels
    label_x = [c["x"] for c in key_components]
    label_y = [c["y"] for c in key_components]
    label_z = [c["z"] for c in key_components]
    label_text = [c["name"] for c in key_components]
    
    fig.add_trace(
        go.Scatter3d(
            x=label_x, y=label_y, z=label_z,
            mode='markers+text',
            marker=dict(size=4, color="black"),
            text=label_text,
            textposition="middle right",
            name="Component Labels"
        )
    )
    
    # Add connection lines between distributor core and other components
    for comp in key_components[1:]:  # Skip the core itself
        fig.add_trace(
            go.Scatter3d(
                x=[0, comp["x"]],
                y=[0, comp["y"]],
                z=[0, comp["z"]],
                mode='lines',
                line=dict(color='rgba(100, 100, 100, 0.4)', width=1),
                name=f"Connection to {comp['name']}"
            )
        )
    
    # Update layout
    fig.update_layout(
        title="3D Cross-Section View",
        height=600,
        showlegend=False,
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode="data",
            camera=dict(
                eye=dict(x=1.5, y=0.5, z=0.8),
                up=dict(x=0, y=0, z=1)
            )
        ),
        margin=dict(l=0, r=0, b=0, t=40),
        template="plotly_dark"
    )
    
    return fig

def create_cross_section_view():
    """Create a detailed cross-section view of the UFO with saucer, core components, and rotating mechanism"""
    # In the new approach, we create two separate figures and display them side by side
    st.subheader("UFO Cross-Section View with Saucer Rotation Mechanism")
    
    # Create two columns
    col1, col2 = st.columns(2)
    
    with col1:
        st.plotly_chart(create_3d_cross_section(), use_container_width=True)
        
    with col2:
        st.plotly_chart(create_2d_saucer_cross_section(), use_container_width=True)
    
    # Return dummy figure for compatibility with the tab interface
    fig = go.Figure()
    return fig
    
    # Create a half-disc for cross-section (main body)
    # Use consistent dimensions for both axes
    theta = np.linspace(0, np.pi, resolution)
    r = np.linspace(0, radius, resolution)
    # Create consistent dimensions for meshgrid
    theta_grid, r_grid = np.meshgrid(theta, r)
    
    x_disc = r_grid * np.cos(theta_grid)
    y_disc = r_grid * np.sin(theta_grid)
    z_disc_top = np.ones_like(x_disc) * (height/2)
    z_disc_bottom = np.ones_like(x_disc) * (-height/2)
    
    # Add the top half-disc surface
    fig.add_trace(
        go.Surface(
            x=x_disc, y=z_disc_top, z=y_disc,
            colorscale='Viridis',
            showscale=False,
            opacity=0.6,
            name="Main Hull - Top"
        ),
        row=1, col=1
    )
    
    # Add the bottom half-disc surface
    fig.add_trace(
        go.Surface(
            x=x_disc, y=z_disc_bottom, z=y_disc,
            colorscale='Viridis',
            showscale=False,
            opacity=0.6,
            name="Main Hull - Bottom"
        ),
        row=1, col=1
    )
    
    # Create a half-dome (top)
    phi = np.linspace(0, np.pi/2, resolution)
    theta = np.linspace(0, np.pi, resolution)
    # Use our consistent meshgrid helper function
    dome_grid_shape = (resolution, resolution)
    theta_grid, phi_grid = create_consistent_meshgrid(theta, phi, dome_grid_shape)
    
    x_dome = radius * np.sin(phi_grid) * np.cos(theta_grid)
    y_dome = radius * np.cos(phi_grid) + (height/2)
    z_dome = radius * np.sin(phi_grid) * np.sin(theta_grid)
    
    # Add the dome
    fig.add_trace(
        go.Surface(
            x=x_dome, y=y_dome, z=z_dome,
            colorscale='Blues',
            showscale=False,
            opacity=0.5,
            name="Upper Dome"
        ),
        row=1, col=1
    )
    
    # Create a smaller inverted half-dome (bottom)
    bottom_radius = radius * 0.7
    x_bottom = bottom_radius * np.sin(phi_grid) * np.cos(theta_grid)
    y_bottom = -bottom_radius * np.cos(phi_grid) - (height/2)
    z_bottom = bottom_radius * np.sin(phi_grid) * np.sin(theta_grid)
    
    # Add the bottom dome
    fig.add_trace(
        go.Surface(
            x=x_bottom, y=y_bottom, z=z_bottom,
            colorscale='Reds',
            showscale=False,
            opacity=0.5,
            name="Propulsion Section"
        ),
        row=1, col=1
    )
    
    # Add distributor core
    core_radius = radius * 0.25
    core_x = 0
    core_y = 0
    core_z = 0
    
    # Create a sphere for the distributor core
    phi = np.linspace(0, np.pi, resolution)
    theta = np.linspace(0, np.pi, resolution)
    # Use our consistent meshgrid helper function
    core_grid_shape = (resolution, resolution)
    theta_grid, phi_grid = create_consistent_meshgrid(theta, phi, core_grid_shape)
    
    x_core = core_x + core_radius * np.sin(phi_grid) * np.cos(theta_grid)
    y_core = core_y + core_radius * np.cos(phi_grid)
    z_core = core_z + core_radius * np.sin(phi_grid) * np.sin(theta_grid)
    
    fig.add_trace(
        go.Surface(
            x=x_core, y=y_core, z=z_core,
            colorscale='Plasma',
            showscale=False,
            opacity=0.7,
            name="Distributor Core"
        ),
        row=1, col=1
    )
    
    # Add Triple Hybrid Engine
    engine_radius = radius * 0.15
    engine_length = height
    engine_x = 0
    engine_y = -height/2 - engine_length/2
    engine_z = 0
    
    # Create a cylinder for the engine
    theta = np.linspace(0, np.pi, 30)
    y_engine = np.linspace(engine_y, engine_y + engine_length, 10)
    # Use our consistent meshgrid helper
    engine_grid_shape = (30, 10)
    theta_grid, y_grid = create_consistent_meshgrid(theta, y_engine, engine_grid_shape)
    
    x_engine = engine_x + engine_radius * np.cos(theta_grid)
    z_engine = engine_z + engine_radius * np.sin(theta_grid)
    
    fig.add_trace(
        go.Surface(
            x=x_engine, y=y_grid, z=z_engine,
            colorscale='Hot',
            showscale=False,
            opacity=0.8,
            name="Triple Hybrid Engine"
        ),
        row=1, col=1
    )
    
    # Add C-beam maglev attachment visualization
    beam_count = 6
    beam_angles = np.linspace(0, 2*np.pi, beam_count, endpoint=False)
    beam_inner_radius = core_radius * 1.2
    beam_outer_radius = radius * 0.65
    beam_width = 0.15
    
    for i, angle in enumerate(beam_angles):
        # Create curved C-beam
        beam_r = np.linspace(beam_inner_radius, beam_outer_radius, 20)
        beam_theta = np.linspace(angle - beam_width, angle + beam_width, 10)
        
        # Use our consistent meshgrid helper
        beam_grid_shape = (20, 10)
        beam_r_grid, beam_theta_grid = create_consistent_meshgrid(beam_r, beam_theta, beam_grid_shape)
        
        x_beam = beam_r_grid * np.cos(beam_theta_grid)
        z_beam = beam_r_grid * np.sin(beam_theta_grid)
        y_beam = np.zeros_like(x_beam)
        
        # Add C-beam
        fig.add_trace(
            go.Surface(
                x=x_beam, y=y_beam, z=z_beam,
                colorscale='Greys',
                showscale=False,
                opacity=0.7,
                name=f"C-Beam {i+1}"
            ),
            row=1, col=1
        )
    
    # Add component labels
    key_components = [
        {"name": "Distributor Core", "x": 0, "y": 0, "z": 0},
        {"name": "Quantum Computing Core", "x": 0, "y": height/4, "z": 0},
        {"name": "Triple Hybrid Engine", "x": 0, "y": -height/2 - engine_length/2, "z": 0},
        {"name": "PETN Chamber", "x": 0, "y": -height/2 - engine_length*0.75, "z": 0},
        {"name": "Navigation Systems", "x": radius*0.4, "y": height/3, "z": 0},
        {"name": "Power Distribution", "x": -radius*0.4, "y": height/3, "z": 0},
        {"name": "Life Support", "x": radius*0.6, "y": 0, "z": 0},
        {"name": "Sensor Array", "x": -radius*0.6, "y": 0, "z": 0},
        {"name": "C-Beam Maglev System", "x": radius*0.45, "y": 0, "z": radius*0.45},
        {"name": "Outer Rotating Saucer", "x": radius*0.85, "y": 0, "z": 0},
    ]
    
    # Add labels
    label_x = [c["x"] for c in key_components]
    label_y = [c["y"] for c in key_components]
    label_z = [c["z"] for c in key_components]
    label_text = [c["name"] for c in key_components]
    
    fig.add_trace(
        go.Scatter3d(
            x=label_x, y=label_y, z=label_z,
            mode='markers+text',
            marker=dict(size=4, color="black"),
            text=label_text,
            textposition="middle right",
            name="Component Labels"
        ),
        row=1, col=1
    )
    
    # Add connection lines between distributor core and other components
    for comp in key_components[1:]:  # Skip the core itself
        fig.add_trace(
            go.Scatter3d(
                x=[0, comp["x"]],
                y=[0, comp["y"]],
                z=[0, comp["z"]],
                mode='lines',
                line=dict(color='rgba(100, 100, 100, 0.4)', width=1),
                name=f"Connection to {comp['name']}"
            ),
            row=1, col=1
        )
    
    # Now create a simpler 2D saucer cross-section view using shapes rather than heatmap
    # Create a layout for the cross-section view
    
    # Add center circle for the core
    fig.add_trace(
        go.Scatter(
            x=[0],
            y=[0],
            mode='markers',
            marker=dict(
                size=radius*0.25*20,
                color='rgba(150,50,150,0.8)',
                line=dict(width=2, color='white')
            ),
            name="Distributor Core"
        ),
        row=1, col=2
    )
    
    # Add main saucer outline
    theta = np.linspace(0, 2*np.pi, 100)
    x_saucer = radius * np.cos(theta)
    y_saucer = radius*0.5 * np.sin(theta)
    fig.add_trace(
        go.Scatter(
            x=x_saucer,
            y=y_saucer,
            mode='lines',
            line=dict(width=3, color='rgba(50,120,240,0.7)'),
            fill='toself',
            fillcolor='rgba(50,120,240,0.5)',
            name="Main Saucer"
        ),
        row=1, col=2
    )
    
    # Add C-beam maglev attachments
    beam_count = 6
    beam_angles = np.linspace(0, 2*np.pi, beam_count, endpoint=False)
    beam_inner_radius = radius * 0.25 * 1.2
    beam_outer_radius = radius * 0.65
    
    for i, angle in enumerate(beam_angles):
        beam_x = [beam_inner_radius * np.cos(angle), beam_outer_radius * np.cos(angle)]
        beam_y = [beam_inner_radius * np.sin(angle), beam_outer_radius * np.sin(angle)]
        
        fig.add_trace(
            go.Scatter(
                x=beam_x,
                y=beam_y,
                mode='lines',
                line=dict(width=8, color='rgba(100,100,100,0.8)'),
                name=f"C-Beam {i+1}"
            ),
            row=1, col=2
        )
    
    # Add air vents
    for i in range(6):
        angle = 2*np.pi * i/6
        start_x = radius * 0.3 * np.cos(angle)
        start_y = radius * 0.3 * np.sin(angle)
        end_x = radius * 0.95 * np.cos(angle)
        end_y = radius * 0.95 * np.sin(angle)
        
        fig.add_trace(
            go.Scatter(
                x=[start_x, end_x],
                y=[start_y, end_y],
                mode='lines',
                line=dict(width=6, color='rgba(50,200,50,0.8)'),
                name=f"Air Vent {i+1}"
            ),
            row=1, col=2
        )
    
    # Add engine positions
    engine_positions = [
        {"x": 0, "y": -height*1.2},  # Bottom center
        {"x": radius*0.5, "y": -height*0.9},  # Bottom right
        {"x": -radius*0.5, "y": -height*0.9},  # Bottom left
        {"x": 0, "y": height*1.2},  # Top center
        {"x": radius*0.5, "y": height*0.9},  # Top right
        {"x": -radius*0.5, "y": height*0.9},  # Top left
    ]
    
    for i, engine in enumerate(engine_positions):
        fig.add_trace(
            go.Scatter(
                x=[engine["x"]],
                y=[engine["y"]],
                mode='markers',
                marker=dict(
                    size=15,
                    color='rgba(240,80,30,0.9)',
                    line=dict(width=1, color='black'),
                    symbol='circle'
                ),
                name=f"Engine {i+1}"
            ),
            row=1, col=2
        )
    
    # Add rotation direction indicators (commented out as we'll add this later with airflow)
    # The rotation indicators are added at the end of the function
    
    # Add labels to the 2D cross-section
    annotations = [
        dict(
            x=0, y=0,
            text="Distributor Core",
            showarrow=True,
            arrowhead=1,
            ax=40, ay=0,
            font=dict(color="white", size=10),
            bgcolor="rgba(150,50,150,0.7)",
            bordercolor="white",
            borderwidth=1,
            borderpad=4,
            xref="x2", yref="y2"
        ),
        dict(
            x=radius*0.8, y=0,
            text="Rotating Saucer",
            showarrow=True,
            arrowhead=1,
            ax=-40, ay=0,
            font=dict(color="white", size=10),
            bgcolor="rgba(50,120,240,0.7)",
            bordercolor="white",
            borderwidth=1,
            borderpad=4,
            xref="x2", yref="y2"
        ),
        dict(
            x=radius*0.5, y=radius*0.4,
            text="C-Beam Maglev",
            showarrow=True,
            arrowhead=1,
            ax=0, ay=-30,
            font=dict(color="white", size=10),
            bgcolor="rgba(100,100,100,0.7)",
            bordercolor="white",
            borderwidth=1,
            borderpad=4,
            xref="x2", yref="y2"
        ),
        dict(
            x=radius*0.7, y=radius*0.65,
            text="Air Vent",
            showarrow=True,
            arrowhead=1,
            ax=0, ay=-30,
            font=dict(color="white", size=10),
            bgcolor="rgba(50,200,50,0.7)",
            bordercolor="white",
            borderwidth=1,
            borderpad=4,
            xref="x2", yref="y2"
        ),
        dict(
            x=0, y=-height*1.2,
            text="Triple Hybrid Engine",
            showarrow=True,
            arrowhead=1,
            ax=40, ay=0,
            font=dict(color="white", size=10),
            bgcolor="rgba(240,80,30,0.7)",
            bordercolor="white",
            borderwidth=1,
            borderpad=4,
            xref="x2", yref="y2"
        ),
        dict(
            x=radius*0.5, y=height*0.9,
            text="Upper Engine",
            showarrow=True,
            arrowhead=1,
            ax=-40, ay=-20,
            font=dict(color="white", size=10),
            bgcolor="rgba(240,80,30,0.7)",
            bordercolor="white",
            borderwidth=1,
            borderpad=4,
            xref="x2", yref="y2"
        )
    ]
    
    # Add airflow arrows to show rotation effect
    # Clockwise rotation indicators
    rotation_points = 12
    rotation_radius = radius * 0.75
    rotation_angles = np.linspace(0, 2*np.pi, rotation_points, endpoint=False)
    
    rotation_x = []
    rotation_y = []
    
    for i, angle in enumerate(rotation_angles):
        # Create tangential arrow direction
        tangent_angle = angle + np.pi/2  # 90 degrees to radius
        
        start_x = rotation_radius * np.cos(angle)
        start_y = rotation_radius * np.sin(angle)
        
        # Calculate the end point (slightly curved arc)
        arc_length = np.pi / 12  # Small arc
        end_angle = angle + arc_length
        end_x = rotation_radius * np.cos(end_angle)
        end_y = rotation_radius * np.sin(end_angle)
        
        # Add to lists for the scatter trace
        rotation_x.extend([start_x, end_x, None])
        rotation_y.extend([start_y, end_y, None])
    
    # Add rotation indicators
    fig.add_trace(
        go.Scatter(
            x=rotation_x,
            y=rotation_y,
            mode='lines',
            line=dict(color='cyan', width=2, dash='solid'),
            name="Rotation Direction"
        ),
        row=1, col=2
    )
    
    # Add airflow arrows showing how rotation enhances airflow
    airflow_x = []
    airflow_y = []
    
    # For each vent, add an airflow arrow
    for i in range(6):
        angle = 2*np.pi * i/6
        
        # Start at the inner edge of the vent
        start_x = radius * 0.4 * np.cos(angle)
        start_y = radius * 0.4 * np.sin(angle)
        
        # End at the outer edge
        end_x = radius * 1.1 * np.cos(angle)
        end_y = radius * 1.1 * np.sin(angle)
        
        # Add to lists for the scatter trace
        airflow_x.extend([start_x, end_x, None])
        airflow_y.extend([start_y, end_y, None])
    
    # Add airflow indicators
    fig.add_trace(
        go.Scatter(
            x=airflow_x,
            y=airflow_y,
            mode='lines+markers',
            line=dict(color='lightblue', width=2, dash='dot'),
            marker=dict(size=8, symbol='arrow', angle=45),
            name="Airflow Direction"
        ),
        row=1, col=2
    )
    
    # Update layout
    fig.update_layout(
        title="UFO Cross-Section View with Saucer Rotation Mechanism",
        height=800,
        showlegend=False,  # Hide legend as it takes too much space
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z",
            aspectmode="data",
            camera=dict(
                eye=dict(x=1.5, y=0.5, z=0.8),
                up=dict(x=0, y=0, z=1)
            )
        ),
        xaxis2=dict(
            title="Width", 
            showgrid=False, 
            range=[-radius*1.5, radius*1.5]  # Explicitly set range
        ),
        yaxis2=dict(
            title="Height", 
            showgrid=False, 
            range=[-radius*1.5, radius*1.5],  # Explicitly set range
            scaleanchor="x2",  # Make y-axis scale match x-axis
            scaleratio=1  # Ensure perfect circles
        ),
        annotations=annotations,
        margin=dict(l=0, r=0, b=0, t=60)
    )
    
    # Update the 2D subplot title position to be more visible
    fig.update_annotations(
        selector=dict(text="Saucer Cross-Section"),
        font=dict(size=16, color="white"),
        bgcolor="rgba(0,0,100,0.5)",
        bordercolor="white",
        borderwidth=1,
        borderpad=4
    )
    
    return fig

def render_ufo_design():
    """Render the UFO Design analysis page with key components from design notes"""
    st.title("🛸 Advanced UFO Design with Distributor Core & Triple Hybrid Engine")
    
    # Get current timestamp for visualization "last updated" messaging
    current_date = datetime.now().strftime("%B %d, %Y")
    
    st.markdown(f"""
    ### Quantum-Powered UFO Design System
    
    This advanced conceptual design integrates our Distributor Core and Triple Hybrid Engine system with 
    cutting-edge quantum computing, AI control systems, and next-generation materials
    to create a revolutionary aerospace platform.
    
    The design leverages the following key technologies:
    - **Distributor Core** with Quantum Lattice Architecture and interconnected nodal points
    - **Triple Hybrid Engine System** with PETN Enhancement (v3.4.0) and Krebs Cycle
    - **Quantum Computing Core** for real-time control systems
    - **AI Integration Layer** for autonomous decision making
    - **Advanced Meta-Materials** for structural integrity
    - **Holographic Data Processing** for sensor management
    
    *Design specifications updated: {current_date}*
    """)
    
    # Create tabs
    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
        "UFO Structure", 
        "Rotation Mechanism",
        "Distributor Core",
        "Triple Hybrid Engine",
        "Cross-Section View",
        "Systems Integration", 
        "Performance Metrics"
    ])
    
    with tab1:
        st.markdown("""
        ### Structural Design
        
        The UFO design features a classic disc shape with three Triple Hybrid Engines
        mounted in a triangular configuration on the underside. The quantum computing
        core is positioned in the center, with various systems distributed throughout
        the craft.
        """)
        
        # Display interactive 3D model
        st.plotly_chart(create_ufo_structure(), use_container_width=True)
        
        # Additional information about the structure
        st.markdown("""
        #### Structural Components
        
        1. **Main Hull** - Constructed from advanced meta-materials with quantum-stabilized lattice
        2. **Upper Dome** - Contains the command center and main viewport
        3. **Propulsion Section** - Houses the Triple Hybrid Engines with PETN enhancement
        4. **Quantum Core** - Central processing unit with holographic data systems
        5. **Landing Gear** - Extendable tri-pod system for terrestrial landing
        
        The design prioritizes aerodynamic efficiency while maintaining structural integrity
        under both atmospheric and space conditions. The entire structure is engineered for
        maximum stability during high-G maneuvers and propulsion events.
        """)
        
    with tab2:
        st.markdown("""
        ### Saucer Rotation Mechanism
        
        The UFO design features a revolutionary rotating saucer mechanism that significantly enhances propulsion efficiency. 
        The outer disc is attached to the central core via a C-beam maglev design, allowing it to spin freely with minimal friction.
        This rotation creates a turbine effect that forces more air through the angled thrust chambers.
        """)
        
        # Display rotation mechanism visualization
        st.plotly_chart(create_rotation_mechanism_visualization(), use_container_width=True)
        
        # Additional information about rotation mechanism
        st.markdown("""
        #### Rotation Mechanism Benefits
        
        1. **Enhanced Airflow** - The spinning saucer acts as a turbine, increasing the amount of air directed through 
           the angled thrust chambers by up to 300% compared to a static design.
           
        2. **Frictionless Operation** - The C-beam maglev attachment system creates a magnetic levitation field that allows 
           the saucer to rotate with near-zero friction around the central core.
           
        3. **Directional Thrust Control** - Deflector flaps at the ends of the air vents can be adjusted to control 
           the direction of thrust while the saucer rotates.
           
        4. **Plasma Stabilization** - The rotation creates a gyroscopic effect that helps stabilize the plasma for 
           the Triple Hybrid Engine system.
           
        5. **Solenoidal Generator** - The rotating magnetic fields created during saucer rotation can be harnessed to 
           generate additional electricity through electromagnetic induction.
        """)
        
    with tab3:
        st.markdown("""
        ### Distributor Core
        
        The Distributor Core is the central component of the UFO design, functioning as both an energy distribution
        system and a quantum computing nexus. It features a spherical design with an interconnected quantum lattice
        architecture that allows for instantaneous communication between all ship systems.
        """)
        
        # Display distributor core visualization
        st.plotly_chart(create_distributor_core_visualization(), use_container_width=True)
        
        # Additional information about the distributor core
        st.markdown("""
        #### Distributor Core Components
        
        1. **Quantum Lattice Architecture** - The core features 12 quantum nodes arranged in a precise
           geometric pattern that maintains quantum coherence and allows for instantaneous data transfer.
           
        2. **Energy Field Torus** - A toroidal energy field surrounds the core, serving as both a buffer
           for power fluctuations and a stabilizer for quantum computations.
           
        3. **Inner Core** - The central processor uses quantum entanglement to coordinate all ship systems
           and maintain operational harmony across all subsystems.
           
        4. **Nodal Connection Network** - Quantum connections between nodes create a resilient network that
           can reconfigure in real-time to adapt to changing energy and computational needs.
           
        5. **Holographic Memory Matrix** - Data is stored holographically throughout the quantum lattice,
           allowing for redundant storage and instant access from any point in the system.
        """)
        
    with tab4:
        st.markdown("""
        ### Triple Hybrid Engine with PETN Enhancement
        
        The Triple Hybrid Engine represents a revolutionary propulsion system that combines plasma dynamics,
        quantum field manipulation, and enhanced thermochemical reactions using PETN (Pentaerythritol tetranitrate)
        as a catalytic enhancement. This detailed visualization shows the internal structure and operating principles.
        """)
        
        # Display Triple Hybrid Engine visualization
        st.plotly_chart(create_triple_hybrid_engine_detailed(), use_container_width=True)
        
        # Additional information about the Triple Hybrid Engine
        st.markdown("""
        #### Triple Hybrid Engine Components
        
        1. **PETN Reaction Chamber** - The central chamber where catalytic PETN enhancement occurs,
           creating a self-sustaining energy cascade with minimal fuel consumption.
           
        2. **Krebs Cycle Visualizer** - Monitors and optimizes the chemical reaction cycle in real-time,
           ensuring maximum efficiency and minimal waste byproducts.
           
        3. **Plasma Channels** - Six specialized channels that use quantum-stabilized plasma flows to
           generate additional thrust while serving as a secondary power generation system.
           
        4. **Quantum Control Nodes** - Distributed quantum processors that maintain precise control
           over all engine parameters, continuously optimizing for current flight conditions.
           
        5. **Thrust Vectoring Nozzle** - Advanced nozzle design allows for instantaneous thrust direction
           changes without moving parts, using electromagnetic field manipulation.
        """)
        
    with tab5:
        st.markdown("""
        ### Cross-Section View
        
        This detailed cross-section view reveals the internal layout of the UFO design, showing how
        the Distributor Core serves as the central hub for all systems. The visualization highlights 
        key component locations and their interconnections.
        """)
        
        # Display cross-section visualization
        st.plotly_chart(create_cross_section_view(), use_container_width=True)
        
        # Additional information about the cross-section
        st.markdown("""
        #### Key Components in Cross-Section
        
        1. **Central Distributor Core** - Positioned at the geometric center of the craft, the Distributor
           Core serves as both the primary computational system and the energy distribution nexus.
           
        2. **Triple Hybrid Engine** - Located in the lower section, the primary propulsion system
           integrates seamlessly with the power distribution network from the Distributor Core.
           
        3. **PETN Reaction Chamber** - The specialized thermochemical enhancement system is carefully
           isolated but maintains quantum connectivity to the Distributor Core for precise control.
           
        4. **Hull Structure** - The advanced meta-materials of the hull feature quantum-stabilized
           lattice patterns that can reconfigure to optimize for different flight conditions.
           
        5. **Energy Field** - A quantum-generated energy field surrounds critical components, providing
           both protection from external forces and a medium for instantaneous data transmission.
        """)
        
        # Add specifications table
        st.markdown("### Technical Specifications")
        
        specs = {
            "Dimension": [
                "Diameter: 20 meters",
                "Height: 6 meters",
                "Weight: 12,500 kg"
            ],
            "Performance": [
                "Max Speed: Mach 15+",
                "Ceiling: 100,000+ meters",
                "Range: 25,000+ kilometers",
                "G-Force Capability: 20G+"
            ],
            "Power Systems": [
                "Triple Hybrid Engine (x3)",
                "PETN Enhancement v3.4.0",
                "Quantum Energy Storage",
                "Auxiliary Power Units"
            ],
            "Computing": [
                "Quantum Processing: 5,000+ qubits",
                "AI Integration Layer",
                "Holographic Data Storage",
                "Secure Quantum Communications"
            ]
        }
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Dimensions & Performance")
            for spec in specs["Dimension"]:
                st.markdown(f"- {spec}")
            for spec in specs["Performance"]:
                st.markdown(f"- {spec}")
                
        with col2:
            st.subheader("Systems & Computing")
            for spec in specs["Power Systems"]:
                st.markdown(f"- {spec}")
            for spec in specs["Computing"]:
                st.markdown(f"- {spec}")
    
    with tab6:
        st.markdown("""
        ### Systems Integration
        
        The UFO design achieves unprecedented performance through seamless integration of all subsystems,
        centered around the Distributor Core. This integration diagram shows how energy, data, and control
        signals flow between the various components.
        """)
        
        # Display systems integration diagram
        st.plotly_chart(create_integration_diagram(), use_container_width=True)
        
        # Additional information about systems integration
        st.markdown("""
        #### Key Integration Points
        
        1. **Quantum-Enhanced Propulsion Control** - The Distributor Core provides real-time
           optimization for the Triple Hybrid Engine, adjusting parameters thousands of times per second.
           
        2. **Power Distribution Network** - Enhanced energy flow management ensures all systems
           receive optimal power levels, with priority-based allocation during high-demand scenarios.
           
        3. **AI Oversight** - The artificial intelligence layer monitors all systems and makes
           autonomous adjustments based on mission parameters and environmental conditions.
           
        4. **Sensor Array Integration** - All sensor data is processed through the quantum core
           before being presented to both the AI and human operators.
           
        5. **Structural Feedback Loop** - Constant monitoring of structural integrity ensures
           the system can adapt to stress points during high-performance maneuvers.
        """)
    
    with tab7:
        st.markdown("""
        ### Performance Metrics
        
        The UFO design with its integrated Distributor Core and Triple Hybrid Engine system
        significantly outperforms conventional aircraft across all performance metrics. The
        following charts illustrate the dramatic improvements in capabilities.
        """)
        
        # Display performance metrics
        st.plotly_chart(create_performance_metrics(), use_container_width=True)
        
        # Additional information about performance
        st.markdown("""
        #### Performance Highlights
        
        1. **Triple Hybrid Propulsion** - The PETN-enhanced Triple Hybrid Engine delivers
           unprecedented thrust-to-weight ratios with minimal energy consumption.
           
        2. **Quantum Navigation** - Positioning accurate to within nanometers, even during
           high-speed maneuvers or in GPS-denied environments.
           
        3. **Adaptive Hull Configuration** - Meta-materials can reconfigure in real-time to
           optimize aerodynamic properties for current flight conditions.
           
        4. **Stealth Capabilities** - Quantum field manipulation reduces radar cross-section
           by over 90% compared to conventional stealth technology.
           
        5. **Energy Efficiency** - Closed-loop systems recapture and reuse over 95% of energy,
           dramatically extending operational range and duration.
        """)