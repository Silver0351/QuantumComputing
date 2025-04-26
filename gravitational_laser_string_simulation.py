"""
Gravitational Laser String Simulation

This simulation tests whether light can be compressed by gravity into a laser string structure.
Key concepts:
1. Logarithmic gravitational model with enhanced compression at critical radii
2. Coherence preservation through gravitational lensing
3. String-like structure formation through gravitational compression
4. Wave function collapse into high-coherence states

This builds on our existing Light Coherence String Theory, which proposes that
gravity bends light logarithmically, creating coherence windows and potential escape
paths along null geodesics.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from mpl_toolkits.mplot3d import Axes3D
import pandas as pd
from datetime import datetime
import os
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import math
import streamlit as st

# Constants (natural units where G = c = h = 1)
SCHWARZSCHILD_FACTOR = 2.0  # rs = 2*M
PI = np.pi
COHERENCE_THRESHOLD = 0.75  # Minimum coherence for laser-like behavior

def create_custom_colormap():
    """Create a custom colormap for coherence visualization"""
    # From low coherence (red) to high coherence (blue)
    colors = [(0.8, 0.1, 0.1), (0.95, 0.5, 0.0), (0.9, 0.75, 0.1), 
              (0.6, 0.8, 0.5), (0.2, 0.6, 0.8), (0.1, 0.3, 0.8)]
    return LinearSegmentedColormap.from_list('coherence_map', colors, N=100)

def calculate_schwarzschild_radius(mass):
    """Calculate the Schwarzschild radius for a given mass"""
    return SCHWARZSCHILD_FACTOR * mass

def logarithmic_curvature_factor(r, rs, tesla_factor=3.0):
    """
    Calculate the logarithmic curvature factor based on our theory
    The tesla_factor (3, 6, or 9) influences the strength of the effect
    """
    # Ensure r doesn't go below event horizon for calculation stability
    r_safe = max(r, 1.01 * rs/2)
    
    # Apply logarithmic curvature with Tesla harmonics
    # This differs from standard GR by using logarithmic dependence
    base_curvature = np.log(r_safe/rs) / (tesla_factor * r_safe/rs)
    
    # Add resonance factors at specific radii related to Tesla numbers
    resonance = 1.0
    for tesla in [3, 6, 9]:
        critical_radius = rs * (tesla / 9.0) 
        proximity = abs(r_safe - critical_radius)/(0.1 * rs)
        resonance += 0.5 * np.exp(-proximity**2)
        
    return base_curvature * resonance

def coherence_function(r, wavelength, mass, impact_parameter):
    """
    Calculate the coherence of light at distance r from gravitational source
    
    This models how well the light maintains phase coherence as it interacts
    with the gravitational field
    """
    rs = calculate_schwarzschild_radius(mass)
    
    # Base coherence starts high and decreases with gravitational influence
    base_coherence = np.exp(-rs/(2*r))
    
    # Apply oscillatory behavior with distance
    oscillation = 0.2 * np.sin(2*PI*r/(wavelength*impact_parameter/rs))
    
    # Coherence windows based on Tesla numbers
    window_effect = 0.0
    for tesla in [3, 6, 9]:
        critical_radius = rs * (tesla / 4.5)  # Adjust multiplier as needed
        proximity = abs(r - critical_radius)/(0.08 * rs)
        window_effect += 0.3 * np.exp(-proximity**2)
    
    # Combine effects with calibration factors
    coherence = base_coherence + oscillation + window_effect
    
    # Normalize to [0, 1] range
    return np.clip(coherence, 0, 1)

def simulate_light_path_3d(mass, impact_parameter, entry_angle_degrees=0.0, 
                         wavelength=1e-6, path_points=500, 
                         max_radius=100.0, compression_factor=1.0):
    """
    Simulate the 3D path of light around a massive object with our logarithmic model
    
    Args:
        mass: Mass of the gravitational source (black hole)
        impact_parameter: Closest approach distance if the path were straight
        entry_angle_degrees: Angle of entry in the x-y plane
        wavelength: Wavelength of light (affects coherence)
        path_points: Number of points to calculate along the path
        max_radius: Maximum radius for simulation boundary
        compression_factor: Factor controlling gravitational compression effect
        
    Returns:
        Dictionary containing path coordinates and coherence values
    """
    rs = calculate_schwarzschild_radius(mass)
    
    # Convert entry angle to radians and set initial position
    entry_angle = entry_angle_degrees * PI / 180.0
    
    # Initial position at max_radius with specified entry angle
    x0 = max_radius * np.cos(entry_angle)
    y0 = max_radius * np.sin(entry_angle)
    z0 = impact_parameter  # Initial z-offset creates 3D path
    
    # Unit vector pointing towards black hole (origin) in x-y plane with z component
    dx0 = -x0 / np.sqrt(x0**2 + y0**2)
    dy0 = -y0 / np.sqrt(x0**2 + y0**2)
    dz0 = -z0 / max_radius * 0.1  # Small initial z-velocity for 3D effect
    
    # Initialize arrays
    positions = np.zeros((path_points, 3))
    velocities = np.zeros((path_points, 3))
    coherence_values = np.zeros(path_points)
    
    # Set initial values
    positions[0] = [x0, y0, z0]
    velocities[0] = [dx0, dy0, dz0]
    r = np.sqrt(x0**2 + y0**2 + z0**2)
    coherence_values[0] = coherence_function(r, wavelength, mass, impact_parameter)
    
    # Integration step
    dt = max_radius / (path_points * np.sqrt(dx0**2 + dy0**2 + dz0**2) * 10)
    
    # Propagate light path using numerical integration
    for i in range(1, path_points):
        # Current position and distance
        x, y, z = positions[i-1]
        r = np.sqrt(x**2 + y**2 + z**2)
        
        # Check if inside event horizon
        if r < rs/2:
            # Truncate path at event horizon
            positions[i:] = positions[i-1]
            velocities[i:] = velocities[i-1]
            coherence_values[i:] = 0.0  # No coherence inside event horizon
            break
        
        # Current velocity
        vx, vy, vz = velocities[i-1]
        v_mag = np.sqrt(vx**2 + vy**2 + vz**2)
        
        # Normalize to maintain light speed
        vx, vy, vz = vx/v_mag, vy/v_mag, vz/v_mag
        
        # Calculate gravitational acceleration with our logarithmic model
        ax = -x * logarithmic_curvature_factor(r, rs) / r
        ay = -y * logarithmic_curvature_factor(r, rs) / r
        az = -z * logarithmic_curvature_factor(r, rs) / r
        
        # Apply compression effect - stronger bending in z direction at certain radii
        if compression_factor > 0:
            # Calculate distance from x-y plane
            z_compression = compression_factor * np.exp(-(r-3*rs)**2/(2*rs**2))
            az -= z * z_compression / r
            
            # Add mild focusing effect toward x-y plane
            az -= 0.1 * z * compression_factor / max(r, rs)
        
        # Update velocity (direction only, maintain unit speed for light)
        vx_new = vx + ax * dt
        vy_new = vy + ay * dt
        vz_new = vz + az * dt
        v_new_mag = np.sqrt(vx_new**2 + vy_new**2 + vz_new**2)
        
        # Normalize
        vx_new, vy_new, vz_new = vx_new/v_new_mag, vy_new/v_new_mag, vz_new/v_new_mag
        
        # Update position
        x_new = x + vx_new * dt * 0.5 * v_new_mag
        y_new = y + vy_new * dt * 0.5 * v_new_mag
        z_new = z + vz_new * dt * 0.5 * v_new_mag
        
        # Store new values
        positions[i] = [x_new, y_new, z_new]
        velocities[i] = [vx_new, vy_new, vz_new]
        
        # Calculate new radius and coherence
        r_new = np.sqrt(x_new**2 + y_new**2 + z_new**2)
        coherence_values[i] = coherence_function(r_new, wavelength, mass, impact_parameter)
        
        # Check for max radius exit condition
        if r_new > max_radius:
            positions[i:] = positions[i]
            velocities[i:] = velocities[i]
            coherence_values[i:] = coherence_values[i]
            break
    
    # Convert to cylindrical coordinates for analysis
    rho = np.sqrt(positions[:, 0]**2 + positions[:, 1]**2)  # Distance from z-axis
    phi = np.arctan2(positions[:, 1], positions[:, 0])
    z = positions[:, 2]
    
    return {
        "cartesian": positions,
        "velocities": velocities,
        "cylindrical": {
            "rho": rho,
            "phi": phi,
            "z": z
        },
        "coherence": coherence_values,
        "parameters": {
            "mass": mass,
            "rs": rs,
            "impact_parameter": impact_parameter,
            "entry_angle": entry_angle_degrees,
            "wavelength": wavelength,
            "compression_factor": compression_factor
        }
    }

def analyze_laser_string_formation(paths, mass):
    """
    Analyze the paths to determine if a laser string forms
    
    Args:
        paths: List of dictionaries containing path information
        mass: Mass of the gravitational object
        
    Returns:
        Dictionary of analysis results
    """
    rs = calculate_schwarzschild_radius(mass)
    
    # Collect coherence statistics for each path
    coherence_stats = []
    for i, path in enumerate(paths):
        coherence = path["coherence"]
        
        # Only analyze non-zero coherence (outside event horizon)
        valid_coherence = coherence[coherence > 0]
        
        if len(valid_coherence) > 0:
            coherence_stats.append({
                "path_id": i,
                "mean_coherence": np.mean(valid_coherence),
                "max_coherence": np.max(valid_coherence),
                "final_coherence": valid_coherence[-1],
                "impact_parameter": path["parameters"]["impact_parameter"],
                "high_coherence_fraction": np.mean(valid_coherence > COHERENCE_THRESHOLD)
            })
    
    coherence_df = pd.DataFrame(coherence_stats)
    
    # Analyze z-compression to detect string formation
    z_compression = {}
    z_slices = np.linspace(-5*rs, 5*rs, 20)  # Analyze z distribution in slices
    
    for i, z_mid in enumerate(z_slices[:-1]):
        z_min, z_max = z_mid, z_slices[i+1]
        points_in_slice = []
        
        for path in paths:
            # Find points in this z slice with high coherence
            z_vals = path["cylindrical"]["z"]
            coherence = path["coherence"]
            
            mask = (z_vals >= z_min) & (z_vals < z_max) & (coherence > COHERENCE_THRESHOLD)
            if np.any(mask):
                points_in_slice.extend([(path["cartesian"][j, 0], path["cartesian"][j, 1], 
                                      path["cylindrical"]["rho"][j], coherence[j]) 
                                     for j in np.where(mask)[0]])
        
        if points_in_slice:
            points_array = np.array(points_in_slice)
            z_compression[f"slice_{i}"] = {
                "z_range": (z_min, z_max),
                "count": len(points_in_slice),
                "mean_rho": np.mean(points_array[:, 2]),
                "std_rho": np.std(points_array[:, 2]),
                "mean_coherence": np.mean(points_array[:, 3])
            }
    
    # Detect laser string formation criteria
    # 1. High mean coherence
    # 2. Low standard deviation in rho (tight clustering around z-axis)
    # 3. Consistent across multiple z slices
    
    string_formation = False
    string_strength = 0.0
    best_slice = None
    
    if coherence_df.shape[0] > 0 and len(z_compression) > 0:
        # Check for high overall coherence
        high_coherence = coherence_df["mean_coherence"].mean() > 0.5
        
        # Find slices with tight clustering (string-like structure)
        tight_slices = []
        for slice_id, data in z_compression.items():
            if data["count"] > 5 and data["std_rho"] < rs/2 and data["mean_coherence"] > 0.6:
                tight_slices.append((slice_id, data))
        
        # String forms if we have multiple consecutive tight slices
        if len(tight_slices) > 3 and high_coherence:
            string_formation = True
            string_strength = np.mean([data["mean_coherence"] / max(data["std_rho"]/rs, 0.1) 
                                     for _, data in tight_slices])
            best_slice = max(tight_slices, key=lambda x: x[1]["mean_coherence"])[0]
    
    return {
        "coherence_stats": coherence_df.to_dict('records') if not coherence_df.empty else [],
        "z_compression": z_compression,
        "string_formation_detected": string_formation,
        "string_strength": string_strength,
        "best_slice": best_slice,
        "summary": {
            "overall_coherence": coherence_df["mean_coherence"].mean() if not coherence_df.empty else 0,
            "max_coherence_achieved": coherence_df["max_coherence"].max() if not coherence_df.empty else 0,
            "high_coherence_regions": np.mean(coherence_df["high_coherence_fraction"]) if not coherence_df.empty else 0
        } if not coherence_df.empty else {}
    }

def visualize_laser_string_simulation(paths, analysis_results, output_dir=None):
    """
    Create visualizations of the laser string simulation
    
    Args:
        paths: List of dictionaries containing path information
        analysis_results: Dictionary of analysis results
        output_dir: Directory to save output images (optional)
        
    Returns:
        Dictionary of figure objects
    """
    # Create output directory if needed
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Extract mass from first path for Schwarzschild radius
    mass = paths[0]["parameters"]["mass"]
    rs = calculate_schwarzschild_radius(mass)
    
    # Create custom coherence colormap
    cmap = create_custom_colormap()
    
    # 1. 3D Visualization of light paths
    fig1 = plt.figure(figsize=(12, 10))
    ax1 = fig1.add_subplot(111, projection='3d')
    
    for path in paths:
        positions = path["cartesian"]
        coherence = path["coherence"]
        
        # Color points by coherence
        for i in range(len(positions)-1):
            if coherence[i] > 0:  # Only plot points with non-zero coherence
                ax1.plot(positions[i:i+2, 0], positions[i:i+2, 1], positions[i:i+2, 2], 
                        color=cmap(coherence[i]), alpha=0.8)
    
    # Plot gravitational source
    u = np.linspace(0, 2*np.pi, 30)
    v = np.linspace(0, np.pi, 30)
    x = rs/2 * np.outer(np.cos(u), np.sin(v))
    y = rs/2 * np.outer(np.sin(u), np.sin(v))
    z = rs/2 * np.outer(np.ones(np.size(u)), np.cos(v))
    ax1.plot_surface(x, y, z, color='black', alpha=0.7)
    
    # Add a thin cylinder to show the z-axis for reference
    z_line = np.linspace(-max([np.max(abs(p["cylindrical"]["z"])) for p in paths])*1.2, 
                         max([np.max(abs(p["cylindrical"]["z"])) for p in paths])*1.2, 100)
    zeros = np.zeros_like(z_line)
    ax1.plot(zeros, zeros, z_line, 'k--', alpha=0.3, linewidth=1)
    
    # Adjust limits and labels
    ax1.set_xlim(-max([np.max(abs(p["cartesian"][:, 0])) for p in paths])*1.2, 
                max([np.max(abs(p["cartesian"][:, 0])) for p in paths])*1.2)
    ax1.set_ylim(-max([np.max(abs(p["cartesian"][:, 1])) for p in paths])*1.2, 
                max([np.max(abs(p["cartesian"][:, 1])) for p in paths])*1.2)
    ax1.set_zlim(-max([np.max(abs(p["cartesian"][:, 2])) for p in paths])*1.2, 
                max([np.max(abs(p["cartesian"][:, 2])) for p in paths])*1.2)
    
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    ax1.set_zlabel('Z')
    
    # Add color bar for coherence
    sm = plt.cm.ScalarMappable(cmap=cmap)
    sm.set_array(np.linspace(0, 1, 100))
    cbar = fig1.colorbar(sm, ax=ax1)
    cbar.set_label('Coherence')
    
    string_message = "Laser String Detected" if analysis_results["string_formation_detected"] else "No Laser String Formed"
    strength_text = f"String Strength: {analysis_results['string_strength']:.2f}" if analysis_results["string_formation_detected"] else ""
    
    plt.title(f"Gravitational Laser String Simulation\nMass: {mass} units, Schwarzschild Radius: {rs:.2f} units\n{string_message}\n{strength_text}")
    
    # Save figure if output directory provided
    if output_dir:
        plt.savefig(os.path.join(output_dir, "3d_light_paths.png"), dpi=300)
    
    # 2. Coherence vs. Distance from Z-axis (Cylindrical Rho)
    fig2 = plt.figure(figsize=(12, 8))
    ax2 = fig2.add_subplot(111)
    
    for path in paths:
        rho = path["cylindrical"]["rho"]
        coherence = path["coherence"]
        impact = path["parameters"]["impact_parameter"]
        
        # Plot coherence vs distance from z-axis
        valid_idx = coherence > 0
        if np.any(valid_idx):
            ax2.scatter(rho[valid_idx]/rs, coherence[valid_idx], 
                       alpha=0.5, label=f"b={impact:.1f}")
    
    # Mark the threshold for laser-like behavior
    ax2.axhline(y=COHERENCE_THRESHOLD, color='r', linestyle='--', 
               label=f"Coherence Threshold ({COHERENCE_THRESHOLD})")
    
    ax2.set_xlabel('Distance from Z-axis (ρ/rs)')
    ax2.set_ylabel('Coherence')
    ax2.set_ylim(0, 1.05)
    ax2.grid(True, alpha=0.3)
    
    if len(paths) < 10:  # Only show legend for a reasonable number of paths
        ax2.legend()
    
    plt.title(f"Coherence vs. Distance from Z-axis\nOverall Coherence: {analysis_results['summary'].get('overall_coherence', 0):.2f}")
    
    if output_dir:
        plt.savefig(os.path.join(output_dir, "coherence_vs_distance.png"), dpi=300)
    
    # 3. Heatmap showing string formation
    if analysis_results["z_compression"]:
        fig3 = plt.figure(figsize=(10, 8))
        ax3 = fig3.add_subplot(111)
        
        z_values = []
        rho_mean = []
        rho_std = []
        coherence_values = []
        
        for slice_id, data in analysis_results["z_compression"].items():
            z_values.append(np.mean(data["z_range"]))
            rho_mean.append(data["mean_rho"])
            rho_std.append(data["std_rho"])
            coherence_values.append(data["mean_coherence"])
        
        # Sort by z value
        z_order = np.argsort(z_values)
        z_values = np.array(z_values)[z_order]
        rho_mean = np.array(rho_mean)[z_order]
        rho_std = np.array(rho_std)[z_order]
        coherence_values = np.array(coherence_values)[z_order]
        
        # Plot mean rho and error bars
        ax3.errorbar(z_values/rs, rho_mean/rs, yerr=rho_std/rs, fmt='o-', 
                    alpha=0.7, linewidth=2, capsize=5, 
                    label="Mean Distance from Z-axis (ρ/rs)")
        
        # Add coherence as color
        scatter = ax3.scatter(z_values/rs, rho_mean/rs, 
                            c=coherence_values, cmap=cmap, 
                            s=100, alpha=0.7, edgecolors='k')
        
        # Add colorbar for coherence
        cbar = fig3.colorbar(scatter, ax=ax3)
        cbar.set_label('Mean Coherence')
        
        ax3.set_xlabel('Z Position (z/rs)')
        ax3.set_ylabel('Distance from Z-axis (ρ/rs)')
        ax3.grid(True, alpha=0.3)
        ax3.legend()
        
        # Add regions where laser string forms
        if analysis_results["string_formation_detected"]:
            string_regions = []
            in_region = False
            start_idx = None
            
            for i in range(len(z_values)):
                slice_id = f"slice_{i}"
                if slice_id in analysis_results["z_compression"]:
                    data = analysis_results["z_compression"][slice_id]
                    is_string = (data["count"] > 5 and 
                               data["std_rho"] < rs/2 and 
                               data["mean_coherence"] > 0.6)
                    
                    if is_string and not in_region:
                        in_region = True
                        start_idx = i
                    elif not is_string and in_region:
                        in_region = False
                        string_regions.append((start_idx, i-1))
            
            if in_region:  # Close last region
                string_regions.append((start_idx, len(z_values)-1))
                
            # Highlight string regions
            for start, end in string_regions:
                if end >= start:  # Ensure valid region
                    z_region = np.array(z_values[start:end+1])
                    ax3.axvspan(min(z_region)/rs, max(z_region)/rs, alpha=0.2, color='green')
        
        plt.title(f"Laser String Formation Analysis\n" + 
                 f"String Formation: {'Detected' if analysis_results['string_formation_detected'] else 'Not Detected'}")
        
        if output_dir:
            plt.savefig(os.path.join(output_dir, "string_formation_analysis.png"), dpi=300)
    else:
        fig3 = None
        
    # Return all figures for display in Streamlit
    return {"3d_paths": fig1, "coherence_plot": fig2, "string_analysis": fig3}

def simulate_laser_string_for_mass_range(mass_range, impact_parameter_range, 
                                      path_count=10, compression_factors=[0, 1, 2]):
    """
    Run simulations for different masses and impact parameters to find optimal conditions
    
    Args:
        mass_range: Tuple of (min_mass, max_mass)
        impact_parameter_range: Tuple of (min_impact, max_impact)
        path_count: Number of light paths to simulate
        compression_factors: List of compression factors to test
        
    Returns:
        Dictionary of simulation results
    """
    results = []
    
    # Generate test cases
    masses = np.linspace(mass_range[0], mass_range[1], 5)
    compression_factors = np.array(compression_factors)
    
    # Progress tracking
    total_simulations = len(masses) * len(compression_factors)
    current_simulation = 0
    
    for mass in masses:
        rs = calculate_schwarzschild_radius(mass)
        
        for compression in compression_factors:
            current_simulation += 1
            print(f"Running simulation {current_simulation}/{total_simulations}: " +
                 f"Mass={mass:.1f}, Compression={compression:.1f}")
            
            # For each configuration, simulate multiple light paths
            impact_params = np.linspace(impact_parameter_range[0] * rs, 
                                      impact_parameter_range[1] * rs, 
                                      path_count)
            
            # Use entry angles to distribute paths
            entry_angles = np.linspace(-30, 30, path_count)
            
            paths = []
            for i in range(path_count):
                impact = impact_params[i]
                angle = entry_angles[i]
                
                path = simulate_light_path_3d(
                    mass=mass, 
                    impact_parameter=impact,
                    entry_angle_degrees=angle,
                    compression_factor=compression
                )
                paths.append(path)
            
            # Analyze results
            analysis = analyze_laser_string_formation(paths, mass)
            
            # Store summary
            results.append({
                "mass": mass,
                "rs": rs,
                "compression_factor": compression,
                "string_formation": analysis["string_formation_detected"],
                "string_strength": analysis["string_strength"],
                "overall_coherence": analysis["summary"].get("overall_coherence", 0),
                "high_coherence_regions": analysis["summary"].get("high_coherence_regions", 0)
            })
    
    return pd.DataFrame(results)

def plot_parameter_exploration(results_df):
    """
    Plot the results of parameter exploration to find optimal conditions
    
    Args:
        results_df: DataFrame of simulation results
        
    Returns:
        Figure object
    """
    fig = plt.figure(figsize=(15, 10))
    
    # 1. String Formation vs Mass and Compression
    ax1 = fig.add_subplot(221)
    
    # Group by mass and compression
    pivot = results_df.pivot(index="mass", columns="compression_factor", 
                           values="string_formation")
    
    # Convert boolean to numeric
    pivot = pivot.astype(float)
    
    # Plot heatmap
    im = ax1.imshow(pivot, cmap='YlOrRd', interpolation='nearest', aspect='auto',
                  extent=[min(results_df["compression_factor"]), max(results_df["compression_factor"]),
                         min(results_df["mass"]), max(results_df["mass"])])
    
    # Add labels and colorbar
    ax1.set_xlabel('Compression Factor')
    ax1.set_ylabel('Mass')
    ax1.set_title('Laser String Formation')
    
    cbar = plt.colorbar(im, ax=ax1)
    cbar.set_label('Formation Probability')
    
    # Add grid
    ax1.grid(which='major', color='k', linestyle='-', linewidth=0.5, alpha=0.3)
    
    # 2. String Strength vs Mass and Compression
    ax2 = fig.add_subplot(222)
    
    # Group by mass and compression
    pivot = results_df.pivot(index="mass", columns="compression_factor", 
                           values="string_strength")
    
    # Plot heatmap
    im = ax2.imshow(pivot, cmap='plasma', interpolation='nearest', aspect='auto',
                  extent=[min(results_df["compression_factor"]), max(results_df["compression_factor"]),
                         min(results_df["mass"]), max(results_df["mass"])])
    
    # Add labels and colorbar
    ax2.set_xlabel('Compression Factor')
    ax2.set_ylabel('Mass')
    ax2.set_title('Laser String Strength')
    
    cbar = plt.colorbar(im, ax=ax2)
    cbar.set_label('Strength')
    
    # Add grid
    ax2.grid(which='major', color='k', linestyle='-', linewidth=0.5, alpha=0.3)
    
    # 3. Overall Coherence vs Mass
    ax3 = fig.add_subplot(223)
    
    # Group by mass
    mass_groups = results_df.groupby("mass")
    
    ax3.plot(mass_groups["mass"].first(), mass_groups["overall_coherence"].mean(), 
            'o-', linewidth=2, markersize=8)
    
    # Add Schwarzschild radius for reference
    rs_values = 2 * mass_groups["mass"].first()
    ax3_twin = ax3.twinx()
    ax3_twin.plot(mass_groups["mass"].first(), rs_values, 'r--', alpha=0.5, label='Schwarzschild Radius')
    ax3_twin.set_ylabel('Schwarzschild Radius (rs)')
    
    # Add labels
    ax3.set_xlabel('Mass')
    ax3.set_ylabel('Overall Coherence')
    ax3.set_title('Coherence vs Mass')
    ax3.grid(True, alpha=0.3)
    
    # 4. Optimal Conditions Summary
    ax4 = fig.add_subplot(224)
    
    # Find conditions for maximum string strength
    if results_df["string_formation"].any():
        string_results = results_df[results_df["string_formation"]]
        best_result = string_results.loc[string_results["string_strength"].idxmax()]
        
        # Create bar chart of key metrics
        metrics = ["string_strength", "overall_coherence", "high_coherence_regions"]
        values = [best_result[m] for m in metrics]
        labels = ["String Strength", "Overall Coherence", "High Coherence Regions"]
        
        ax4.bar(labels, values, color=['blue', 'green', 'purple'])
        ax4.set_ylim(0, 1)
        ax4.set_ylabel('Metric Value')
        ax4.set_title(f'Optimal Conditions\nMass: {best_result["mass"]:.1f}, Compression: {best_result["compression_factor"]:.1f}')
    else:
        ax4.text(0.5, 0.5, "No laser string formation detected\nin parameter range", 
                ha='center', va='center', fontsize=12)
        ax4.set_title('No Optimal Conditions Found')
    
    plt.tight_layout()
    return fig

def streamlit_interface():
    """
    Create a Streamlit interface for running the simulation interactively
    """
    st.title("Gravitational Laser String Simulation")
    st.markdown("""
    This simulation tests if light can be compressed by gravity into a laser string structure using our 
    logarithmic gravitational theory. The model simulates how gravity might compress light into coherent,
    string-like structures through logarithmic curvature effects.
    
    The simulation uses our Light Coherence String Theory, which suggests that gravity bends light 
    logarithmically rather than linearly, creating coherence windows and potential escape 
    paths along null geodesics.
    """)
    
    st.sidebar.header("Simulation Parameters")
    
    # Mass and compression sliders
    mass = st.sidebar.slider("Black Hole Mass", 1.0, 10.0, 5.0, 0.5, 
                          help="Mass of gravitational source (black hole) in natural units")
    
    compression_factor = st.sidebar.slider("Compression Factor", 0.0, 3.0, 1.0, 0.1,
                                       help="Strength of the gravitational compression effect")
    
    # Light path parameters
    path_count = st.sidebar.slider("Number of Light Paths", 5, 30, 15, 
                                help="Number of different light paths to simulate")
    
    impact_min = st.sidebar.slider("Min Impact Parameter (× rs)", 1.0, 5.0, 2.0, 0.5,
                                help="Minimum impact parameter as multiple of Schwarzschild radius")
    
    impact_max = st.sidebar.slider("Max Impact Parameter (× rs)", impact_min + 0.5, 10.0, 5.0, 0.5,
                                help="Maximum impact parameter as multiple of Schwarzschild radius")
    
    # Parameter exploration
    run_exploration = st.sidebar.checkbox("Run Parameter Exploration", False,
                                       help="Explore different masses and compression factors")
    
    if run_exploration:
        mass_min = st.sidebar.slider("Min Mass", 1.0, mass, 2.0, 0.5)
        mass_max = st.sidebar.slider("Max Mass", mass, 20.0, 10.0, 0.5)
        
        compression_values = st.sidebar.slider("Compression Values", 0.0, 3.0, (0.0, 2.0, 3.0),
                                           help="Start, end, and step for compression factors")
    
    # Run button
    if st.sidebar.button("Run Simulation"):
        # Calculate Schwarzschild radius
        rs = calculate_schwarzschild_radius(mass)
        
        # Convert impact parameters to absolute values
        impact_params = np.linspace(impact_min * rs, impact_max * rs, path_count)
        
        # Use entry angles to distribute paths
        entry_angles = np.linspace(-30, 30, path_count)
        
        with st.spinner("Simulating light paths..."):
            # Run simulations
            paths = []
            for i in range(path_count):
                impact = impact_params[i]
                angle = entry_angles[i]
                
                path = simulate_light_path_3d(
                    mass=mass, 
                    impact_parameter=impact,
                    entry_angle_degrees=angle,
                    compression_factor=compression_factor
                )
                paths.append(path)
            
            # Analyze results
            analysis = analyze_laser_string_formation(paths, mass)
            
            # Create visualizations
            figures = visualize_laser_string_simulation(paths, analysis)
            
            # Display results
            st.markdown(f"""
            ## Simulation Results
            
            **Black Hole Mass:** {mass} units  
            **Schwarzschild Radius:** {rs:.2f} units  
            **Compression Factor:** {compression_factor}  
            **Number of Light Paths:** {path_count}
            
            **Laser String Formation:** {"Detected" if analysis["string_formation_detected"] else "Not Detected"}  
            **String Strength:** {analysis["string_strength"]:.2f}  
            **Overall Coherence:** {analysis["summary"].get("overall_coherence", 0):.2f}  
            **High Coherence Regions:** {analysis["summary"].get("high_coherence_regions", 0)*100:.1f}%
            """)
            
            # Display 3D plot
            st.pyplot(figures["3d_paths"])
            
            # Display coherence plot
            st.pyplot(figures["coherence_plot"])
            
            # Display string analysis if available
            if figures["string_analysis"]:
                st.pyplot(figures["string_analysis"])
                
            # Show detailed analysis if string formed
            if analysis["string_formation_detected"]:
                st.success(f"A laser string structure has formed with strength {analysis['string_strength']:.2f}")
                st.markdown("""
                The simulation indicates that gravitational compression has created a coherent, string-like 
                structure of light. This suggests that under certain conditions, gravity can indeed compress 
                light into a laser-like string.
                
                **Key Features of the Laser String:**
                - High coherence maintained along the z-axis
                - Tight clustering of light paths in spatial distribution
                - Consistent structure across multiple z-positions
                """)
            else:
                st.warning("No laser string structure detected in this simulation")
                st.markdown("""
                The current parameters did not produce a coherent laser string structure. 
                Consider the following adjustments:
                
                - Increase the compression factor to enhance the gravitational compression effect
                - Adjust the mass of the gravitational source
                - Try a different range of impact parameters
                """)
        
        # Run parameter exploration if requested
        if run_exploration:
            st.markdown("## Parameter Exploration")
            
            with st.spinner("Exploring parameter space... This may take a while..."):
                # Extract compression values
                if len(compression_values) == 3:
                    compression_list = list(np.arange(compression_values[0], 
                                                   compression_values[1] + 0.1, 
                                                   compression_values[2]))
                else:
                    compression_list = list(compression_values)
                
                # Run simulations across parameter space
                results_df = simulate_laser_string_for_mass_range(
                    mass_range=(mass_min, mass_max),
                    impact_parameter_range=(impact_min, impact_max),
                    path_count=max(5, path_count // 2),  # Reduce path count for efficiency
                    compression_factors=compression_list
                )
                
                # Plot results
                fig = plot_parameter_exploration(results_df)
                st.pyplot(fig)
                
                # Show data table
                st.dataframe(results_df)
                
                # Download link for results
                csv = results_df.to_csv().encode('utf-8')
                st.download_button(
                    label="Download Results CSV",
                    data=csv,
                    file_name="laser_string_results.csv",
                    mime="text/csv"
                )

if __name__ == "__main__":
    # Can be run as standalone script or through streamlit
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--streamlit":
        streamlit_interface()
    else:
        # Run basic simulation and save results
        print("Running gravitational laser string simulation...")
        
        # Parameters
        mass = 5.0
        rs = calculate_schwarzschild_radius(mass)
        path_count = 20
        compression_factor = 1.5
        
        # Impact parameters and entry angles
        impact_params = np.linspace(2 * rs, 5 * rs, path_count)
        entry_angles = np.linspace(-30, 30, path_count)
        
        # Run simulations
        paths = []
        for i in range(path_count):
            impact = impact_params[i]
            angle = entry_angles[i]
            
            path = simulate_light_path_3d(
                mass=mass, 
                impact_parameter=impact,
                entry_angle_degrees=angle,
                compression_factor=compression_factor
            )
            paths.append(path)
        
        # Analyze results
        analysis = analyze_laser_string_formation(paths, mass)
        
        # Create output directory
        output_dir = "laser_string_results"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # Create visualizations and save to output directory
        figures = visualize_laser_string_simulation(paths, analysis, output_dir)
        
        # Print results
        print(f"\nSimulation Results:")
        print(f"Black Hole Mass: {mass} units")
        print(f"Schwarzschild Radius: {rs:.2f} units")
        print(f"Compression Factor: {compression_factor}")
        print(f"Number of Light Paths: {path_count}")
        print(f"Laser String Formation: {'Detected' if analysis['string_formation_detected'] else 'Not Detected'}")
        print(f"String Strength: {analysis['string_strength']:.2f}")
        print(f"Overall Coherence: {analysis['summary'].get('overall_coherence', 0):.2f}")
        
        print(f"\nVisualizations saved to {output_dir}/")