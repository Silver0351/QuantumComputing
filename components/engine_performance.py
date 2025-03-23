"""Engine Performance Metrics Calculator for Triple Hybrid Engine System"""
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import math

def calculate_engine_metrics(
    n_engines=6,
    engine_thrust=85000,  # Newtons per engine
    craft_mass=12000,     # kg
    disc_diameter=24,     # meters
    disc_rpm=1200,        # RPM
    power_output=85,      # MW
    altitude=10000,       # meters
    hybrid_efficiency=0.89, # % efficiency
):
    """
    Calculate performance metrics for the Triple Hybrid Engine System with rotating disc
    
    Args:
        n_engines: Number of thrust engines
        engine_thrust: Thrust per engine in Newtons
        craft_mass: Mass of the craft in kg
        disc_diameter: Diameter of the rotating disc in meters
        disc_rpm: Rotation speed in RPM
        power_output: Power output in MW
        altitude: Cruising altitude in meters
        hybrid_efficiency: Overall efficiency of the triple hybrid system
        
    Returns:
        Dictionary of calculated metrics
    """
    # Basic calculations
    total_thrust = n_engines * engine_thrust
    thrust_to_weight = total_thrust / (craft_mass * 9.8)
    
    # Disc aerodynamic effects
    disc_radius = disc_diameter / 2
    disc_area = math.pi * disc_radius**2
    disc_circumference = 2 * math.pi * disc_radius
    
    # Angular velocity in rad/s
    disc_omega = disc_rpm * 2 * math.pi / 60
    
    # Tangential velocity at edge of disc (m/s)
    disc_tip_velocity = disc_radius * disc_omega
    
    # Air density at altitude (approximate)
    air_density = 1.225 * math.exp(-altitude / 10000)
    
    # Disc lift calculation (simplified)
    # Uses a combination of Magnus effect and traditional lift
    disc_lift_coefficient = 0.8  # Modified for advanced airfoil profile
    disc_lift = 0.5 * air_density * disc_tip_velocity**2 * disc_area * disc_lift_coefficient
    
    # Energy calculations
    power_in_watts = power_output * 1e6
    power_to_weight = power_in_watts / craft_mass
    
    # Enhanced propulsion from hybrid system
    hybrid_multiplier = 1 + (0.5 * hybrid_efficiency)
    enhanced_thrust = total_thrust * hybrid_multiplier
    
    # Total effective lift/thrust
    total_effective_thrust = enhanced_thrust + disc_lift
    effective_thrust_to_weight = total_effective_thrust / (craft_mass * 9.8)
    
    # Calculate maximum velocity (simplified)
    drag_coefficient = 0.12  # Advanced aerodynamic design
    frontal_area = math.pi * (disc_diameter / 2)**2 * 0.25  # Effective frontal area
    
    # Terminal velocity where drag equals thrust
    max_velocity_ms = math.sqrt((2 * total_effective_thrust) / 
                              (air_density * frontal_area * drag_coefficient))
    
    max_velocity_kmh = max_velocity_ms * 3.6
    max_velocity_mach = max_velocity_ms / 343  # Approximate speed of sound
    
    # Calculate rate of climb
    climb_power = 0.7 * power_in_watts  # 70% of power available for climb
    max_climb_rate = climb_power / (craft_mass * 9.8)  # m/s
    
    # Calculate range (simplified)
    fuel_efficiency = 0.35 * hybrid_efficiency  # kg/s of fuel per N of thrust
    fuel_mass = craft_mass * 0.4  # Assume 40% of craft mass is fuel
    fuel_consumption_rate = enhanced_thrust * fuel_efficiency
    
    # Calculate endurance in seconds
    endurance_seconds = fuel_mass / fuel_consumption_rate
    
    # Calculate range in km
    cruise_velocity = 0.8 * max_velocity_ms  # 80% of max velocity for cruise
    range_km = (cruise_velocity * endurance_seconds) / 1000
    
    # Maneuverability
    max_g_force = enhanced_thrust / (craft_mass * 9.8)
    turn_radius_min = craft_mass * cruise_velocity**2 / (enhanced_thrust * 0.8)  # Minimum turn radius in meters
    
    # Comparison factors (relative to modern fighter jets)
    f22_thrust_to_weight = 1.09  # F-22 Raptor thrust-to-weight ratio
    f22_max_speed_mach = 2.25  # F-22 max speed
    f22_service_ceiling = 19800  # meters
    f22_range = 2960  # km
    
    thrust_to_weight_factor = effective_thrust_to_weight / f22_thrust_to_weight
    speed_factor = max_velocity_mach / f22_max_speed_mach
    ceiling_factor = (max_climb_rate * 1000) / f22_service_ceiling  # Estimated ceiling comparison
    range_factor = range_km / f22_range
    
    return {
        "total_thrust_n": total_thrust,
        "thrust_to_weight": thrust_to_weight,
        "enhanced_thrust_n": enhanced_thrust,
        "disc_lift_n": disc_lift,
        "total_effective_thrust_n": total_effective_thrust,
        "effective_thrust_to_weight": effective_thrust_to_weight,
        "max_velocity_ms": max_velocity_ms,
        "max_velocity_kmh": max_velocity_kmh,
        "max_velocity_mach": max_velocity_mach,
        "max_climb_rate_ms": max_climb_rate,
        "range_km": range_km,
        "endurance_hours": endurance_seconds / 3600,
        "max_g_force": max_g_force,
        "turn_radius_min_m": turn_radius_min,
        "power_output_mw": power_output,
        "power_to_weight_w_kg": power_to_weight,
        "disc_tip_velocity_ms": disc_tip_velocity,
        "f22_comparison": {
            "thrust_to_weight_factor": thrust_to_weight_factor,
            "speed_factor": speed_factor,
            "ceiling_factor": ceiling_factor,
            "range_factor": range_factor,
        }
    }

def create_comparative_metrics_chart(metrics):
    """Create a spider chart comparing UFO to modern jets"""
    # Create data for radar chart
    categories = [
        'Thrust-to-Weight', 'Maximum Speed', 
        'Service Ceiling', 'Range',
        'Maneuverability', 'Power Efficiency'
    ]
    
    # Create values for our UFO craft (normalized to make them comparable)
    # Some values capped at 3.0 to keep the chart readable
    our_craft_values = [
        min(metrics['f22_comparison']['thrust_to_weight_factor'], 3.0),
        min(metrics['f22_comparison']['speed_factor'], 3.0),
        min(metrics['f22_comparison']['ceiling_factor'], 3.0),
        min(metrics['f22_comparison']['range_factor'], 3.0),
        min(metrics['max_g_force'] / 9.0, 3.0),  # Compared to 9G typical for fighters
        min(metrics['power_to_weight_w_kg'] / 10000, 3.0)  # Normalized power-to-weight
    ]
    
    # Fixed reference values for modern jets (always 1.0)
    modern_jet_values = [1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
    
    # Create the radar chart
    fig = go.Figure()
    
    # Add the modern fighter jet reference area
    fig.add_trace(go.Scatterpolar(
        r=modern_jet_values,
        theta=categories,
        fill='toself',
        name='F-22 Raptor',
        fillcolor='rgba(67, 133, 245, 0.2)',
        line=dict(color='blue')
    ))
    
    # Add the triple hybrid engine UFO craft
    fig.add_trace(go.Scatterpolar(
        r=our_craft_values,
        theta=categories,
        fill='toself',
        name='Triple Hybrid Engine UFO',
        fillcolor='rgba(255, 64, 129, 0.2)',
        line=dict(color='red')
    ))
    
    # Update layout
    fig.update_layout(
        title="Performance Comparison: Triple Hybrid Engine vs Modern Fighter Jet",
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 3]
            )
        ),
        showlegend=True,
        height=600,
        width=800
    )
    
    return fig

def create_flight_envelope_plot(metrics):
    """Create a flight envelope plot showing operational limits"""
    # Generate data for the flight envelope
    altitude_points = np.linspace(0, 25000, 100)  # altitude in meters
    max_velocity_at_altitude = []
    
    for alt in altitude_points:
        # Adjust max velocity based on air density at altitude
        air_density_factor = math.exp(-alt / 10000)
        adjusted_velocity = metrics['max_velocity_ms'] * math.sqrt(1 / air_density_factor)
        # Cap at reasonable limit (to account for other limiting factors)
        max_velocity_at_altitude.append(min(adjusted_velocity, metrics['max_velocity_ms'] * 1.5))
    
    # Create combined figure with multiple plots
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=(
            "Flight Envelope", 
            "Speed Comparison", 
            "Thrust & Power Metrics",
            "Operational Range & Endurance"
        ),
        specs=[
            [{"type": "scatter"}, {"type": "bar"}],
            [{"type": "bar"}, {"type": "scatter"}]
        ]
    )
    
    # 1. Flight Envelope Plot (top left)
    fig.add_trace(
        go.Scatter(
            x=np.array(max_velocity_at_altitude) * 3.6,  # convert to km/h
            y=altitude_points,
            mode='lines',
            name='Flight Envelope',
            line=dict(color='red', width=3)
        ),
        row=1, col=1
    )
    
    # Add point for typical cruise conditions
    fig.add_trace(
        go.Scatter(
            x=[metrics['max_velocity_kmh'] * 0.85],
            y=[10000],
            mode='markers',
            marker=dict(size=12, color='blue', symbol='star'),
            name='Typical Cruise'
        ),
        row=1, col=1
    )
    
    # 2. Speed Comparison Bar Chart (top right)
    aircraft_types = ['F-16', 'F-22', 'SR-71', 'Concorde', 'Triple Hybrid']
    max_speeds = [2410, 2410, 3540, 2179, metrics['max_velocity_kmh']]
    
    fig.add_trace(
        go.Bar(
            x=aircraft_types,
            y=max_speeds,
            marker_color=['blue', 'blue', 'blue', 'blue', 'red'],
            name='Max Speed (km/h)'
        ),
        row=1, col=2
    )
    
    # 3. Thrust & Power Metrics (bottom left)
    metrics_labels = ['Thrust-to-Weight', 'Power (MW/10)', 'G-Force']
    metrics_values = [
        metrics['effective_thrust_to_weight'],
        metrics['power_output_mw'] / 10,  # Scaled for visibility
        metrics['max_g_force']
    ]
    
    fig.add_trace(
        go.Bar(
            x=metrics_labels,
            y=metrics_values,
            marker_color='purple',
            name='Performance Metrics'
        ),
        row=2, col=1
    )
    
    # 4. Range vs Altitude Plot (bottom right)
    altitude_for_range = np.linspace(1000, 20000, 50)
    range_at_altitude = []
    
    for alt in altitude_for_range:
        # Simplified model: range increases with altitude due to thinner air (less drag)
        # but decreases at very high altitudes due to engine efficiency
        altitude_factor = (1 + alt/10000) * math.exp(-(alt-10000)**2 / (2*10000**2))
        adjusted_range = metrics['range_km'] * altitude_factor
        range_at_altitude.append(adjusted_range)
    
    fig.add_trace(
        go.Scatter(
            x=altitude_for_range,
            y=range_at_altitude,
            mode='lines',
            line=dict(color='green', width=3),
            name='Range vs Altitude'
        ),
        row=2, col=2
    )
    
    # Update layout
    fig.update_layout(
        title="Triple Hybrid Engine Performance Analysis",
        height=800,
        width=1000,
        showlegend=True
    )
    
    # Update axes
    fig.update_xaxes(title_text="Velocity (km/h)", row=1, col=1)
    fig.update_yaxes(title_text="Altitude (m)", row=1, col=1)
    
    fig.update_xaxes(title_text="Aircraft Type", row=1, col=2)
    fig.update_yaxes(title_text="Max Speed (km/h)", row=1, col=2)
    
    fig.update_xaxes(title_text="Metric", row=2, col=1)
    fig.update_yaxes(title_text="Value", row=2, col=1)
    
    fig.update_xaxes(title_text="Altitude (m)", row=2, col=2)
    fig.update_yaxes(title_text="Range (km)", row=2, col=2)
    
    return fig

def render_engine_performance_metrics():
    """Render the Engine Performance Metrics page"""
    st.title("Triple Hybrid Engine Performance Metrics")
    
    st.markdown("""
    ## Advanced Performance Analysis
    
    This module calculates theoretical performance metrics for our UFO design with 
    the Triple Hybrid Engine System and rotating disc configuration. The calculations
    consider various aerodynamic effects, energy systems, and propulsion mechanisms.
    """)
    
    # Create sidebar for parameters
    st.sidebar.header("Propulsion Parameters")
    n_engines = st.sidebar.slider("Number of Engines", 1, 12, 6)
    engine_thrust = st.sidebar.slider("Engine Thrust (kN)", 10, 150, 85) * 1000  # Convert to N
    disc_diameter = st.sidebar.slider("Disc Diameter (m)", 10, 50, 24)
    disc_rpm = st.sidebar.slider("Disc RPM", 100, 3000, 1200)
    
    st.sidebar.header("Craft Parameters")
    craft_mass = st.sidebar.slider("Craft Mass (kg)", 5000, 30000, 12000)
    power_output = st.sidebar.slider("Power Output (MW)", 10, 200, 85)
    altitude = st.sidebar.slider("Cruising Altitude (m)", 1000, 25000, 10000)
    hybrid_efficiency = st.sidebar.slider("Hybrid System Efficiency", 0.5, 0.99, 0.89)
    
    # Calculate performance metrics
    metrics = calculate_engine_metrics(
        n_engines=n_engines,
        engine_thrust=engine_thrust,
        craft_mass=craft_mass,
        disc_diameter=disc_diameter,
        disc_rpm=disc_rpm,
        power_output=power_output,
        altitude=altitude,
        hybrid_efficiency=hybrid_efficiency
    )
    
    # Display the results
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Core Performance Metrics")
        st.metric("Total Thrust", f"{metrics['total_thrust_n']/1000:.1f} kN")
        st.metric("Enhanced Thrust with Hybrid System", f"{metrics['enhanced_thrust_n']/1000:.1f} kN")
        st.metric("Disc Aerodynamic Lift", f"{metrics['disc_lift_n']/1000:.1f} kN")
        st.metric("Effective Thrust-to-Weight Ratio", f"{metrics['effective_thrust_to_weight']:.2f}")
        st.metric("Maximum Velocity", f"{metrics['max_velocity_kmh']:.0f} km/h ({metrics['max_velocity_mach']:.2f} Mach)")
    
    with col2:
        st.subheader("Operational Capabilities")
        st.metric("Maximum Climb Rate", f"{metrics['max_climb_rate_ms']:.1f} m/s")
        st.metric("Operational Range", f"{metrics['range_km']:.0f} km")
        st.metric("Endurance", f"{metrics['endurance_hours']:.1f} hours")
        st.metric("Maximum G-Force", f"{metrics['max_g_force']:.1f} G")
        st.metric("Minimum Turn Radius", f"{metrics['turn_radius_min_m']:.0f} m")
    
    # Comparison to modern jets
    st.subheader("Comparison to Modern Fighter Jets")
    
    comp_col1, comp_col2, comp_col3, comp_col4 = st.columns(4)
    
    with comp_col1:
        comparison_factor = metrics['f22_comparison']['thrust_to_weight_factor']
        st.metric("Thrust-to-Weight", f"{comparison_factor:.2f}x F-22", 
                 delta=f"{(comparison_factor-1)*100:.0f}%" if comparison_factor > 1 else f"{(comparison_factor-1)*100:.0f}%")
    
    with comp_col2:
        comparison_factor = metrics['f22_comparison']['speed_factor']
        st.metric("Maximum Speed", f"{comparison_factor:.2f}x F-22", 
                 delta=f"{(comparison_factor-1)*100:.0f}%" if comparison_factor > 1 else f"{(comparison_factor-1)*100:.0f}%")
    
    with comp_col3:
        comparison_factor = metrics['f22_comparison']['ceiling_factor']
        st.metric("Service Ceiling", f"{comparison_factor:.2f}x F-22", 
                 delta=f"{(comparison_factor-1)*100:.0f}%" if comparison_factor > 1 else f"{(comparison_factor-1)*100:.0f}%")
    
    with comp_col4:
        comparison_factor = metrics['f22_comparison']['range_factor']
        st.metric("Range", f"{comparison_factor:.2f}x F-22", 
                 delta=f"{(comparison_factor-1)*100:.0f}%" if comparison_factor > 1 else f"{(comparison_factor-1)*100:.0f}%")
    
    # Advanced visualizations
    st.subheader("Performance Visualizations")
    
    # Display the radar chart
    radar_chart = create_comparative_metrics_chart(metrics)
    st.plotly_chart(radar_chart, use_container_width=True)
    
    # Display the flight envelope plot
    flight_envelope = create_flight_envelope_plot(metrics)
    st.plotly_chart(flight_envelope, use_container_width=True)
    
    # Detailed technical explanation
    with st.expander("Technical Explanation of Performance Advantages"):
        st.markdown("""
        ### Triple Hybrid Engine System Advantages
        
        The calculated performance metrics demonstrate several key advantages over conventional jet propulsion:
        
        1. **Enhanced Thrust-to-Weight Ratio**: By combining multiple propulsion mechanisms (thrust engines, 
           rotating disc aerodynamics, and the triple hybrid core), we achieve significantly higher thrust-to-weight 
           ratios than conventional aircraft.
        
        2. **Rotating Disc Aerodynamics**: The rotating disc generates additional lift through a combination of:
           - Magnus effect (spinning body in airflow)
           - Boundary layer manipulation
           - Vortex generation at the disc edges
           
           This contributes substantial additional lift without corresponding increases in drag.
        
        3. **Power Efficiency**: The triple hybrid system's integration of multiple energy pathways results in 
           higher overall system efficiency, allowing more of the available energy to be converted to useful work.
        
        4. **Maneuverability**: The distributed thrust system combined with the gyroscopic effects of the rotating disc 
           enables exceptional maneuverability in all axes of motion.
        
        5. **Altitude Performance**: Unlike conventional jet engines that lose significant performance at high altitudes,
           the hybrid system maintains more consistent performance across a wide altitude range.
        
        6. **Speed Capabilities**: The advanced aerodynamics and high thrust-to-weight ratio enable speeds that compare 
           favorably with or exceed the fastest military aircraft, depending on configuration.
        """)
    
    # Comparative table
    st.subheader("Comparative Analysis with Modern Aircraft")
    
    # Create comparison dataframe
    comparison_data = {
        'Aircraft': ['F-16 Fighting Falcon', 'F-22 Raptor', 'SR-71 Blackbird', 'Triple Hybrid UFO'],
        'Max Speed (km/h)': [2410, 2410, 3540, round(metrics['max_velocity_kmh'])],
        'Thrust-to-Weight': [1.095, 1.09, 0.44, round(metrics['effective_thrust_to_weight'], 2)],
        'Service Ceiling (m)': [15240, 19800, 25900, round(metrics['max_climb_rate_ms'] * 1000)],  # Estimated
        'Range (km)': [3220, 2960, 5400, round(metrics['range_km'])],
        'Max G-Force': [9, 9.5, 3, round(metrics['max_g_force'], 1)]
    }
    
    comparison_df = pd.DataFrame(comparison_data)
    st.table(comparison_df)