"""Improved UFO Visualization with Better Label Contrast"""
import streamlit as st
import numpy as np
import plotly.graph_objects as go

def create_ufo_visualization():
    """Create the main UFO visualization with rotating saucer design and improved label contrast"""
    # Parameters
    radius = 10
    height = 3
    core_radius = radius * 0.3
    
    # Create the figure
    fig = go.Figure()
    
    # Create the teardrop-shaped saucer
    theta = np.linspace(0, 2*np.pi, 100)
    phi = np.linspace(0, np.pi, 50)
    theta_grid, phi_grid = np.meshgrid(theta, phi)
    
    # Top half (dome shape)
    x_top = radius * np.sin(phi_grid) * np.cos(theta_grid)
    z_top = radius * np.sin(phi_grid) * np.sin(theta_grid)
    # Flatten the bottom for teardrop shape
    y_factor = np.sin(phi_grid) * 0.5 * (1 + np.cos(phi_grid)) + 0.25 * np.cos(phi_grid)
    y_top = height * y_factor
    
    fig.add_trace(
        go.Surface(
            x=x_top, y=y_top, z=z_top,
            colorscale='Blues',
            showscale=False,
            opacity=0.8,
            name="Saucer Hull"
        )
    )
    
    # Add central core (stationary)
    u = np.linspace(0, 2*np.pi, 30)
    v = np.linspace(0, np.pi, 30)
    x_core = core_radius * np.outer(np.cos(u), np.sin(v))
    y_core = core_radius * np.outer(np.ones(np.size(u)), np.cos(v))
    z_core = core_radius * np.outer(np.sin(u), np.sin(v))
    
    fig.add_trace(
        go.Surface(
            x=x_core, y=y_core, z=z_core,
            colorscale='Purples',
            showscale=False,
            opacity=0.9,
            name="Central Core"
        )
    )
    
    # Add C-beam maglev attachment visualization
    beam_count = 6
    beam_angles = np.linspace(0, 2*np.pi, beam_count, endpoint=False)
    beam_inner_radius = core_radius * 1.2
    beam_outer_radius = radius * 0.75
    beam_width = 0.15
    
    for i, angle in enumerate(beam_angles):
        # Create curved C-beam
        beam_r = np.linspace(beam_inner_radius, beam_outer_radius, 20)
        beam_theta = np.linspace(angle - beam_width, angle + beam_width, 10)
        
        beam_r_grid, beam_theta_grid = np.meshgrid(beam_r, beam_theta)
        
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
    
    # Add thrust engines/vents
    engine_count = 6
    engine_radius = radius * 0.15
    engine_angles = np.linspace(0, 2*np.pi, engine_count, endpoint=False)
    engine_distance = radius * 0.85
    
    for i, angle in enumerate(engine_angles):
        x_engine = engine_distance * np.cos(angle)
        z_engine = engine_distance * np.sin(angle)
        y_engine = -height * 0.35
        
        # Create a small cylinder for each engine
        theta_e = np.linspace(0, 2*np.pi, 20)
        h_e = np.linspace(-0.5, 0.5, 10)
        theta_e_grid, h_e_grid = np.meshgrid(theta_e, h_e)
        
        x_e = x_engine + engine_radius * np.cos(theta_e_grid)
        z_e = z_engine + engine_radius * np.sin(theta_e_grid)
        y_e = y_engine + h_e_grid * height * 0.2
        
        fig.add_trace(
            go.Surface(
                x=x_e, y=y_e, z=z_e,
                colorscale='Hot',
                showscale=False,
                opacity=0.8,
                name=f"Thrust Engine {i+1}"
            )
        )
    
    # Add air vents on the saucer
    vent_count = 12
    vent_angles = np.linspace(0, 2*np.pi, vent_count, endpoint=False)
    vent_distance = radius * 0.6
    vent_radius = radius * 0.08
    
    for i, angle in enumerate(vent_angles):
        x_vent = vent_distance * np.cos(angle)
        z_vent = vent_distance * np.sin(angle)
        y_vent = 0
        
        # Create a small cylinder for each vent
        theta_v = np.linspace(0, 2*np.pi, 20)
        h_v = np.linspace(-0.5, 0.5, 10)
        theta_v_grid, h_v_grid = np.meshgrid(theta_v, h_v)
        
        x_v = x_vent + vent_radius * np.cos(theta_v_grid)
        z_v = z_vent + vent_radius * np.sin(theta_v_grid)
        y_v = y_vent + h_v_grid * height * 0.1
        
        fig.add_trace(
            go.Surface(
                x=x_v, y=y_v, z=z_v,
                colorscale='Greens',
                showscale=False,
                opacity=0.7,
                name=f"Air Vent {i+1}"
            )
        )
    
    # Add component labels with improved contrast
    key_components = [
        {"name": "Central Core", "x": 0, "y": 0, "z": 0},
        {"name": "Rotating Saucer", "x": radius*0.7, "y": 0, "z": 0},
        {"name": "C-Beam Maglev System", "x": radius*0.4, "y": 0, "z": radius*0.4},
        {"name": "Thrust Engine", "x": radius*0.85, "y": -height*0.35, "z": 0},
        {"name": "Air Vent", "x": radius*0.6, "y": 0, "z": radius*0.6},
    ]
    
    # Add labels with improved contrast
    label_x = [c["x"] for c in key_components]
    label_y = [c["y"] for c in key_components]
    label_z = [c["z"] for c in key_components]
    label_text = [c["name"] for c in key_components]
    
    fig.add_trace(
        go.Scatter3d(
            x=label_x, y=label_y, z=label_z,
            mode='markers+text',
            marker=dict(size=6, color="yellow"),
            text=label_text,
            textposition="middle right",
            textfont=dict(
                family="Arial, sans-serif",
                size=14,
                color="yellow"
            ),
            name="Component Labels"
        )
    )
    
    # Add rotation indicators
    arrows_x = []
    arrows_y = []
    arrows_z = []
    
    for angle in np.linspace(0, 2*np.pi, 8, endpoint=False):
        start_x = radius * 0.8 * np.cos(angle)
        start_z = radius * 0.8 * np.sin(angle)
        end_x = radius * 0.8 * np.cos(angle+0.3)
        end_z = radius * 0.8 * np.sin(angle+0.3)
        
        arrows_x.extend([start_x, end_x, None])
        arrows_y.extend([0, 0, None])
        arrows_z.extend([start_z, end_z, None])
    
    fig.add_trace(
        go.Scatter3d(
            x=arrows_x, y=arrows_y, z=arrows_z,
            mode='lines',
            line=dict(color='cyan', width=5),
            name="Rotation Direction"
        )
    )
    
    # Add camera view
    fig.update_layout(
        title="UFO with Rotating Saucer Design",
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y (Height)",
            zaxis_title="Z",
            aspectmode="data",
            camera=dict(
                eye=dict(x=1.5, y=0.5, z=1.5),
                up=dict(x=0, y=1, z=0)
            )
        ),
        height=700,
        showlegend=False,
        template="plotly_dark"
    )
    
    return fig

def create_engine_visualization():
    """Create the Triple Hybrid Engine visualization with improved label contrast"""
    # Create figure
    fig = go.Figure()
    
    # Engine parameters
    engine_length = 10
    engine_radius = 3
    chamber_radius = 2
    
    # Main engine cylinder
    theta = np.linspace(0, 2*np.pi, 30)
    z = np.linspace(0, engine_length, 20)
    theta_grid, z_grid = np.meshgrid(theta, z)
    
    x = engine_radius * np.cos(theta_grid)
    y = engine_radius * np.sin(theta_grid)
    
    fig.add_trace(
        go.Surface(
            x=x, y=y, z=z_grid,
            colorscale='Inferno',
            showscale=False,
            opacity=0.7,
            name="Engine Housing"
        )
    )
    
    # Primary fusion chamber (central sphere)
    u = np.linspace(0, 2*np.pi, 30)
    v = np.linspace(0, np.pi, 30)
    x_chamber = chamber_radius * np.outer(np.cos(u), np.sin(v))
    y_chamber = chamber_radius * np.outer(np.sin(u), np.sin(v))
    z_chamber = chamber_radius * np.outer(np.ones(np.size(u)), np.cos(v)) + engine_length/2
    
    fig.add_trace(
        go.Surface(
            x=x_chamber, y=y_chamber, z=z_chamber,
            colorscale='Plasma',
            showscale=False,
            opacity=0.8,
            name="Primary Fusion Chamber"
        )
    )
    
    # PETN Enhanced Booster
    u = np.linspace(0, 2*np.pi, 30)
    v = np.linspace(0, np.pi, 30)
    x_booster = chamber_radius*0.6 * np.outer(np.cos(u), np.sin(v))
    y_booster = chamber_radius*0.6 * np.outer(np.sin(u), np.sin(v))
    z_booster = chamber_radius*0.6 * np.outer(np.ones(np.size(u)), np.cos(v)) + engine_length*0.1
    
    fig.add_trace(
        go.Surface(
            x=x_booster, y=y_booster, z=z_booster,
            colorscale='Reds',
            showscale=False,
            opacity=0.9,
            name="PETN Enhanced Booster"
        )
    )
    
    # Quantum Fluctuation Stabilizer (ring around primary chamber)
    theta = np.linspace(0, 2*np.pi, 100)
    tube_radius = chamber_radius * 0.2
    ring_radius = chamber_radius * 1.2
    
    phi = np.linspace(0, 2*np.pi, 20)
    theta_grid, phi_grid = np.meshgrid(theta, phi)
    
    x_stab = (ring_radius + tube_radius * np.cos(phi_grid)) * np.cos(theta_grid)
    y_stab = (ring_radius + tube_radius * np.cos(phi_grid)) * np.sin(theta_grid)
    z_stab = tube_radius * np.sin(phi_grid) + engine_length/2
    
    fig.add_trace(
        go.Surface(
            x=x_stab, y=y_stab, z=z_stab,
            colorscale='Viridis',
            showscale=False,
            opacity=0.7,
            name="Quantum Fluctuation Stabilizer"
        )
    )
    
    # Thermal Management System (cooling fins)
    fin_count = 8
    fin_angles = np.linspace(0, 2*np.pi, fin_count, endpoint=False)
    fin_length = engine_radius * 0.6
    fin_width = engine_radius * 0.2
    
    for angle in fin_angles:
        # Create a fin
        h = np.linspace(engine_length*0.55, engine_length*0.85, 10)
        w = np.linspace(0, fin_length, 5)
        h_grid, w_grid = np.meshgrid(h, w)
        
        x_fin = (engine_radius + w_grid) * np.cos(angle)
        y_fin = (engine_radius + w_grid) * np.sin(angle)
        z_fin = h_grid
        
        fig.add_trace(
            go.Surface(
                x=x_fin, y=y_fin, z=z_fin,
                colorscale='Blues',
                showscale=False,
                opacity=0.6,
                name="Thermal Management"
            )
        )
    
    # Reaction Control System (thrusters)
    thruster_count = 4
    thruster_angles = np.linspace(0, 2*np.pi, thruster_count, endpoint=False)
    thruster_radius = engine_radius * 0.2
    
    for angle in thruster_angles:
        # Create a small cylinder for each thruster
        theta_t = np.linspace(0, 2*np.pi, 20)
        h_t = np.linspace(-0.5, 0.5, 10)
        theta_t_grid, h_t_grid = np.meshgrid(theta_t, h_t)
        
        x_t = engine_radius * np.cos(angle) + thruster_radius * np.cos(theta_t_grid)
        y_t = engine_radius * np.sin(angle) + thruster_radius * np.sin(theta_t_grid)
        z_t = engine_length*0.4 + h_t_grid * engine_length*0.1
        
        fig.add_trace(
            go.Surface(
                x=x_t, y=y_t, z=z_t,
                colorscale='Greens',
                showscale=False,
                opacity=0.7,
                name="Reaction Control"
            )
        )
    
    # Exhaust Nozzle
    z_nozzle = np.linspace(engine_length*0.9, engine_length, 20)
    nozzle_radius = np.linspace(engine_radius, engine_radius*1.5, len(z_nozzle))
    
    theta_n = np.linspace(0, 2*np.pi, 30)
    z_n_grid, theta_n_grid = np.meshgrid(z_nozzle, theta_n)
    
    radius_grid = np.zeros_like(z_n_grid)
    for i in range(len(z_nozzle)):
        radius_grid[:, i] = nozzle_radius[i]
    
    x_nozzle = radius_grid * np.cos(theta_n_grid)
    y_nozzle = radius_grid * np.sin(theta_n_grid)
    
    fig.add_trace(
        go.Surface(
            x=x_nozzle, y=y_nozzle, z=z_n_grid,
            colorscale='YlOrRd',
            showscale=False,
            opacity=0.8,
            name="Exhaust Nozzle"
        )
    )
    
    # Add component labels with improved contrast
    key_components = [
        {"name": "Primary Fusion Chamber", "x": 0, "y": 0, "z": engine_length/2},
        {"name": "PETN Enhanced Booster", "x": 0, "y": 0, "z": engine_length*0.1},
        {"name": "Quantum Fluctuation Stabilizer", "x": chamber_radius*1.2, "y": 0, "z": engine_length/2},
        {"name": "Thermal Management System", "x": engine_radius*0.9, "y": engine_radius*0.9, "z": engine_length*0.7},
        {"name": "Reaction Control System", "x": engine_radius, "y": 0, "z": engine_length*0.4},
        {"name": "Exhaust Nozzle", "x": 0, "y": engine_radius*1.3, "z": engine_length*0.95}
    ]
    
    # Add labels with improved contrast
    label_x = [c["x"] for c in key_components]
    label_y = [c["y"] for c in key_components]
    label_z = [c["z"] for c in key_components]
    label_text = [c["name"] for c in key_components]
    
    fig.add_trace(
        go.Scatter3d(
            x=label_x, y=label_y, z=label_z,
            mode='markers+text',
            marker=dict(size=6, color="yellow"),
            text=label_text,
            textposition="middle right",
            textfont=dict(
                family="Arial, sans-serif",
                size=14,
                color="yellow"
            ),
            name="Component Labels"
        )
    )
    
    # Add energy flow visualization
    flow_z = np.linspace(0, engine_length, 100)
    flow_x = np.zeros_like(flow_z)
    flow_y = np.zeros_like(flow_z)
    flow_intensity = np.linspace(0, 1, len(flow_z))
    
    fig.add_trace(
        go.Scatter3d(
            x=flow_x, y=flow_y, z=flow_z,
            mode='lines',
            line=dict(
                color=['rgba(255, 255, 0, {})'.format(i) for i in flow_intensity],
                width=8
            ),
            name="Energy Flow"
        )
    )
    
    # Add camera view
    fig.update_layout(
        title="Triple Hybrid Engine with Krebs Integration",
        scene=dict(
            xaxis_title="X",
            yaxis_title="Y",
            zaxis_title="Z (Engine Length)",
            aspectmode="data",
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=0.5),
                up=dict(x=0, y=0, z=1)
            )
        ),
        height=700,
        showlegend=False,
        template="plotly_dark"
    )
    
    return fig