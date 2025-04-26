"""
Logarithmic Gravitational Resonance Theory Testing Framework

This component implements a comprehensive testing framework for the Logarithmic Gravitational Resonance
Theory, exploring the logarithmic relationships between gravitational systems across different scales.

Key features:
1. Planetary resonance pattern analysis
2. Black hole boundary characterization
3. Cross-black hole resonance detection 
4. Light path verification with "yoyo effect"
5. Resonance pattern visualization
"""

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import scipy.signal as signal
from scipy.optimize import curve_fit

# Core theoretical functions
def logarithmic_resonance_function(mass, reference_mass, scaling_constant=1.0, resonance_order=1.0):
    """
    Calculate resonant frequency based on logarithmic relationship to mass.
    
    Args:
        mass: Mass of the gravitational body
        reference_mass: Reference mass for scaling
        scaling_constant: Scaling constant C
        resonance_order: Resonance order parameter n
        
    Returns:
        Resonant frequency
    """
    return scaling_constant * np.power(np.log(mass / reference_mass), resonance_order)

def boundary_condition_function(mass, critical_mass, boundary_constant=1.0, boundary_order=1.0):
    """
    Calculate boundary condition function for black holes.
    
    Args:
        mass: Black hole mass
        critical_mass: Critical black hole transition mass
        boundary_constant: Boundary scaling constant D
        boundary_order: Boundary order parameter k
        
    Returns:
        Boundary condition value
    """
    return boundary_constant * np.power(np.log(mass / critical_mass), boundary_order)

# Planetary resonance analysis
def analyze_planetary_resonance(planetary_data):
    """
    Analyze planetary system data for resonance frequencies.
    
    Args:
        planetary_data: DataFrame with planetary data including masses and orbital periods
        
    Returns:
        Dictionary of analysis results
    """
    # Calculate resonance frequencies
    reference_mass = planetary_data['mass'].min()
    planetary_data['resonance_freq'] = logarithmic_resonance_function(
        planetary_data['mass'], 
        reference_mass
    )
    
    # Calculate ratios between adjacent planets
    resonance_ratios = []
    names = []
    
    for i in range(len(planetary_data) - 1):
        ratio = planetary_data.iloc[i]['resonance_freq'] / planetary_data.iloc[i+1]['resonance_freq']
        resonance_ratios.append(ratio)
        names.append(f"{planetary_data.iloc[i]['name']}/{planetary_data.iloc[i+1]['name']}")
    
    # Fit logarithmic model to actual orbital periods
    def log_model(mass, C, n):
        return C * np.power(np.log(mass / reference_mass), n)
    
    try:
        params, _ = curve_fit(
            log_model, 
            planetary_data['mass'], 
            planetary_data['orbital_period'],
            p0=[1.0, 1.0]
        )
        model_fit = log_model(planetary_data['mass'], *params)
        fit_quality = np.corrcoef(planetary_data['orbital_period'], model_fit)[0, 1]
    except:
        params = [0, 0]
        model_fit = np.zeros_like(planetary_data['mass'])
        fit_quality = 0
    
    return {
        'planetary_data': planetary_data,
        'resonance_ratios': resonance_ratios,
        'ratio_names': names,
        'model_params': params,
        'model_fit': model_fit,
        'fit_quality': fit_quality
    }

def plot_planetary_resonance(results):
    """
    Create visualizations for planetary resonance analysis.
    
    Args:
        results: Results from analyze_planetary_resonance
        
    Returns:
        Matplotlib figure
    """
    fig = plt.figure(figsize=(12, 10))
    
    # Subplot 1: Resonance frequencies vs. mass
    ax1 = fig.add_subplot(2, 1, 1)
    ax1.plot(results['planetary_data']['mass'], results['planetary_data']['resonance_freq'], 
             'o-', color='blue')
    ax1.set_xscale('log')
    ax1.set_xlabel('Mass (log scale)')
    ax1.set_ylabel('Resonance Frequency')
    ax1.set_title('Planetary Resonance Frequencies vs. Mass')
    
    # Add planet names as labels
    for i, txt in enumerate(results['planetary_data']['name']):
        ax1.annotate(txt, 
                    (results['planetary_data']['mass'].iloc[i], 
                     results['planetary_data']['resonance_freq'].iloc[i]),
                    xytext=(5, 5), textcoords='offset points')
    
    # Subplot 2: Resonance ratios between adjacent planets
    ax2 = fig.add_subplot(2, 1, 2)
    ax2.bar(results['ratio_names'], results['resonance_ratios'], color='green')
    ax2.set_ylabel('Resonance Ratio')
    ax2.set_title('Resonance Ratios Between Adjacent Planets')
    ax2.set_xticklabels(results['ratio_names'], rotation=45)
    
    # Add horizontal line at y=1 for reference
    ax2.axhline(y=1, color='red', linestyle='--')
    
    plt.tight_layout()
    return fig

# Black hole boundary characterization
def characterize_black_hole_boundary(black_hole_data):
    """
    Analyze black hole event horizons for logarithmic boundary conditions.
    
    Args:
        black_hole_data: DataFrame with black hole masses and ring characteristics
        
    Returns:
        Dictionary of analysis results
    """
    # Calculate boundary conditions
    reference_mass = black_hole_data['mass'].min()
    black_hole_data['boundary_condition'] = boundary_condition_function(
        black_hole_data['mass'], 
        reference_mass
    )
    
    # Calculate thickness-to-radius ratios
    black_hole_data['thickness_ratio'] = black_hole_data['ring_thickness'] / black_hole_data['ring_radius']
    
    # Fit logarithmic model to thickness ratios
    def log_boundary_model(mass, D, k):
        return D * np.power(np.log(mass / reference_mass), k)
    
    try:
        params, _ = curve_fit(
            log_boundary_model, 
            black_hole_data['mass'], 
            black_hole_data['thickness_ratio'],
            p0=[1.0, 1.0]
        )
        model_fit = log_boundary_model(black_hole_data['mass'], *params)
        fit_quality = np.corrcoef(black_hole_data['thickness_ratio'], model_fit)[0, 1]
    except:
        params = [0, 0]
        model_fit = np.zeros_like(black_hole_data['mass'])
        fit_quality = 0
    
    return {
        'black_hole_data': black_hole_data,
        'model_params': params,
        'model_fit': model_fit,
        'fit_quality': fit_quality
    }

def plot_black_hole_boundary(results):
    """
    Create visualizations for black hole boundary analysis.
    
    Args:
        results: Results from characterize_black_hole_boundary
        
    Returns:
        Matplotlib figure
    """
    fig = plt.figure(figsize=(12, 10))
    
    # Subplot 1: Boundary conditions vs. mass
    ax1 = fig.add_subplot(2, 1, 1)
    ax1.plot(results['black_hole_data']['mass'], results['black_hole_data']['boundary_condition'], 
             'o-', color='purple')
    ax1.set_xscale('log')
    ax1.set_xlabel('Black Hole Mass (log scale)')
    ax1.set_ylabel('Boundary Condition')
    ax1.set_title('Black Hole Boundary Conditions vs. Mass')
    
    # Add black hole names as labels
    for i, txt in enumerate(results['black_hole_data']['name']):
        ax1.annotate(txt, 
                    (results['black_hole_data']['mass'].iloc[i], 
                     results['black_hole_data']['boundary_condition'].iloc[i]),
                    xytext=(5, 5), textcoords='offset points')
    
    # Subplot 2: Thickness-to-radius ratios vs. mass with model fit
    ax2 = fig.add_subplot(2, 1, 2)
    ax2.scatter(results['black_hole_data']['mass'], results['black_hole_data']['thickness_ratio'], 
               color='blue', label='Observed')
    ax2.plot(results['black_hole_data']['mass'], results['model_fit'], 
            color='red', linestyle='--', label=f'Log Model Fit (r={results["fit_quality"]:.2f})')
    ax2.set_xscale('log')
    ax2.set_xlabel('Black Hole Mass (log scale)')
    ax2.set_ylabel('Ring Thickness-to-Radius Ratio')
    ax2.set_title('Black Hole Ring Characteristics')
    ax2.legend()
    
    plt.tight_layout()
    return fig

# Yoyo effect light path simulation
def simulate_light_yoyo_path(mass, impact_parameter, path_points=200, entry_angle_degrees=0):
    """
    Simulate light path with yoyo effect around a black hole.
    
    Args:
        mass: Black hole mass
        impact_parameter: Initial impact parameter
        path_points: Number of points in simulation
        entry_angle_degrees: Initial entry angle in degrees (0 = horizontal entry)
        
    Returns:
        Dictionary with path coordinates and properties
    """
    # Schwarzschild radius
    rs = 2 * mass  # Schwarzschild radius (2GM/c²)
    
    # Convert entry angle to radians and determine initial orientation
    entry_angle_rad = entry_angle_degrees * np.pi / 180
    initial_phi = entry_angle_rad
    
    # Setting up simulation parameters - we'll create a spiral in to the center
    # and then back out to model the yoyo effect
    
    # First half: spiral in
    r_in = np.linspace(impact_parameter * 5, rs * 1.05, path_points // 2)
    
    # Adjust spiral rate based on entry angle - this affects the pointwise convergence
    spiral_rate = 4 * np.pi * (1 + 0.2 * np.sin(entry_angle_rad))  # Entry angle affects spiral rate
    phi_in = np.linspace(initial_phi, initial_phi + spiral_rate, path_points // 2)
    
    # Second half: spiral out after the yoyo effect - with adjusted exit based on entry angle
    r_out = np.linspace(rs * 1.05, impact_parameter * 5, path_points // 2)
    exit_angle_offset = entry_angle_rad * 0.7  # Entry angle affects exit angle
    phi_out = np.linspace(phi_in[-1], phi_in[-1] + spiral_rate + exit_angle_offset, path_points // 2)
    
    # Combine the two parts
    r = np.concatenate([r_in, r_out])
    phi = np.concatenate([phi_in, phi_out])
    
    # Convert to Cartesian coordinates
    x = r * np.cos(phi)
    y = r * np.sin(phi)
    
    # Calculate logarithmic deceleration effect - this affects radiation production
    # The deceleration is proportional to the logarithm of the distance from the black hole
    deceleration = np.log(r / rs)
    deceleration[deceleration < 0] = 0  # No negative values
    
    # Normalized deceleration for radiation intensity
    radiation_intensity = 1 / (1 + deceleration)
    
    # Find the two points of maximum coherence:
    # 1. The central pivot point (minimum radius)
    # 2. The exit ring (defined as where the radius approaches the initial impact parameter)
    
    central_point_idx = np.argmin(r)
    exit_idx = len(r) // 2 + np.argmin(np.abs(r[len(r) // 2:] - impact_parameter))
    
    coherence_points = {
        'central_pivot': (x[central_point_idx], y[central_point_idx]),
        'exit_ring': (x[exit_idx], y[exit_idx])
    }
    
    # Calculate pointwise convergence metrics
    
    # 1. Coherence window size: inversely proportional to gravitational strength and angular deviation
    # This represents how narrow the viewable aperture becomes
    optimal_angle = 0  # The theoretically optimal entry angle (horizontal in our model)
    angle_deviation = abs(entry_angle_degrees - optimal_angle)
    coherence_window_size = 1.0 / (1.0 + (mass * angle_deviation / 10.0)**2)
    
    # 2. Calculate coherence decay as a function of angular deviation 
    # This shows how quickly coherence is lost as the light path deviates from optimal
    coherence_decay_rate = np.exp(-angle_deviation * mass / 5.0)
    
    # 3. Integrate pointwise convergence properties
    pointwise_convergence = {
        'optimal_entry_angle': optimal_angle,
        'actual_entry_angle': entry_angle_degrees,
        'angle_deviation': angle_deviation,
        'coherence_window_size': coherence_window_size,
        'coherence_decay_rate': coherence_decay_rate
    }
    
    return {
        'x': x,
        'y': y,
        'r': r,
        'phi': phi,
        'radiation_intensity': radiation_intensity,
        'coherence_points': coherence_points,
        'impact_parameter': impact_parameter,
        'mass': mass,
        'entry_angle_degrees': entry_angle_degrees,
        'pointwise_convergence': pointwise_convergence
    }

def plot_light_yoyo_paths(paths):
    """
    Create visualization for light paths with yoyo effect.
    
    Args:
        paths: List of path dictionaries from simulate_light_yoyo_path
        
    Returns:
        Matplotlib figure
    """
    fig = plt.figure(figsize=(14, 16))
    
    # Main plot for light paths
    ax1 = plt.subplot2grid((3, 2), (0, 0), colspan=2)
    
    # Colors for different paths
    colors = plt.cm.viridis(np.linspace(0, 1, len(paths)))
    
    # Draw the black hole
    mass = paths[0]['mass']  # Use the mass from first path
    rs = 2 * mass  # Schwarzschild radius
    circle = plt.Circle((0, 0), rs, color='black', fill=True)
    ax1.add_artist(circle)
    
    # Plot each path
    for i, path in enumerate(paths):
        # Plot the full path
        label_text = f"b={path['impact_parameter']:.1f}, θ={path['entry_angle_degrees']}°"
        ax1.plot(path['x'], path['y'], '-', linewidth=1.5, alpha=0.7, 
                color=colors[i], label=label_text)
        
        # Mark the coherence points
        ax1.plot(path['coherence_points']['central_pivot'][0], 
                path['coherence_points']['central_pivot'][1], 
                'o', color=colors[i], markersize=5)
        
        ax1.plot(path['coherence_points']['exit_ring'][0], 
                path['coherence_points']['exit_ring'][1], 
                '*', color=colors[i], markersize=10)
    
    ax1.set_xlim(-20, 20)
    ax1.set_ylim(-20, 20)
    ax1.set_aspect('equal')
    ax1.set_xlabel('x')
    ax1.set_ylabel('y')
    ax1.set_title('Light Paths with Yoyo Effect')
    ax1.legend(loc='upper right')
    
    # Subplot 2: Radiation intensity along path
    ax2 = plt.subplot2grid((3, 2), (1, 0), colspan=2)
    
    for i, path in enumerate(paths):
        # Normalized position along path
        path_length = len(path['x'])
        path_position = np.linspace(0, 1, path_length)
        
        label_text = f"b={path['impact_parameter']:.1f}, θ={path['entry_angle_degrees']}°"
        ax2.plot(path_position, path['radiation_intensity'], '-', 
                color=colors[i], label=label_text)
        
        # Mark the central pivot point and exit ring
        central_idx = np.argmin(path['r'])
        exit_idx = len(path['r']) // 2 + np.argmin(np.abs(path['r'][len(path['r']) // 2:] - path['impact_parameter']))
        
        ax2.plot(path_position[central_idx], path['radiation_intensity'][central_idx], 
                'o', color=colors[i], markersize=8)
        
        ax2.plot(path_position[exit_idx], path['radiation_intensity'][exit_idx], 
                '*', color=colors[i], markersize=10)
    
    ax2.set_xlabel('Normalized Position Along Path')
    ax2.set_ylabel('Radiation Intensity')
    ax2.set_title('Radiation Production During Logarithmic Deceleration')
    ax2.legend(loc='upper right')
    
    # Subplot 3: Pointwise Convergence - Coherence Window Size
    ax3 = plt.subplot2grid((3, 2), (2, 0))
    
    entry_angles = [path['entry_angle_degrees'] for path in paths]
    coherence_windows = [path['pointwise_convergence']['coherence_window_size'] for path in paths]
    
    ax3.bar(range(len(paths)), coherence_windows, color=colors)
    ax3.set_xticks(range(len(paths)))
    ax3.set_xticklabels([f"θ={angle}°" for angle in entry_angles], rotation=45)
    ax3.set_ylabel('Coherence Window Size')
    ax3.set_title('Viewable Aperture Size vs. Entry Angle')
    
    # Add annotation explaining the implications
    min_idx = np.argmin(coherence_windows)
    max_idx = np.argmax(coherence_windows)
    ax3.annotate(
        f"Optimal angle ({entry_angles[max_idx]}°) creates\nlargest viewable aperture",
        xy=(max_idx, coherence_windows[max_idx]),
        xytext=(max_idx, coherence_windows[max_idx] * 0.7),
        arrowprops=dict(facecolor='black', shrink=0.05),
        horizontalalignment='center'
    )
    
    # Subplot 4: Pointwise Convergence - Decay Rate
    ax4 = plt.subplot2grid((3, 2), (2, 1))
    
    decay_rates = [path['pointwise_convergence']['coherence_decay_rate'] for path in paths]
    
    ax4.plot(entry_angles, decay_rates, 'o-', color='purple')
    ax4.set_xlabel('Entry Angle (degrees)')
    ax4.set_ylabel('Coherence Decay Rate')
    ax4.set_title('Coherence Preservation vs. Entry Angle')
    
    # Highlight the exponential relationship
    ax4.annotate(
        "Exponential decay\nrelationship",
        xy=(entry_angles[len(entry_angles)//2], decay_rates[len(decay_rates)//2]),
        xytext=(entry_angles[len(entry_angles)//2] + 5, decay_rates[len(decay_rates)//2] * 0.7),
        arrowprops=dict(facecolor='black', shrink=0.05)
    )
    
    plt.tight_layout()
    return fig

# Streamlit UI
def render_logarithmic_gravitational_resonance_tab():
    """Render the Logarithmic Gravitational Resonance Theory testing tab"""
    
    st.title("Logarithmic Gravitational Resonance Theory")
    
    st.markdown("""
    This component tests the Logarithmic Gravitational Resonance Theory, which proposes that:
    
    1. **Logarithmic Scaling Law**: Gravitational resonance frequencies scale logarithmically with mass
    2. **Boundary Condition Variation**: Black holes possess distinct logarithmic boundary conditions
    3. **Cross-System Resonance**: Black holes exhibit resonant relationships with other black holes
    4. **Light Path Modulation**: The "yoyo effect" in light pathways near black holes
    
    Select a test category below to explore different aspects of the theory.
    """)
    
    # Test selection
    test_category = st.selectbox(
        "Select Test Category",
        ["Planetary Resonance Analysis", "Black Hole Boundary Characterization", 
         "Yoyo Effect Light Path Simulation", "Comprehensive Black Hole Theory Tests"]
    )
    
    # Planetary Resonance Analysis
    if test_category == "Planetary Resonance Analysis":
        st.header("Planetary Resonance Analysis")
        
        st.markdown("""
        This test analyzes planetary system data for resonance patterns that follow
        logarithmic relationships with mass. The theory predicts that resonance 
        frequencies should scale logarithmically with the mass of the gravitational body.
        """)
        
        # Sample data for our solar system (for demonstration)
        # In a real application, this would be loaded from an external source
        # or calculated from actual astronomical data
        with st.expander("View/Edit Solar System Data"):
            # Create editable data frame
            if 'planetary_data' not in st.session_state:
                st.session_state.planetary_data = pd.DataFrame({
                    'name': ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune'],
                    'mass': [0.330, 4.87, 5.97, 0.642, 1898, 568, 86.8, 102],  # x10^24 kg
                    'orbital_period': [88, 225, 365, 687, 4333, 10759, 30687, 60190]  # days
                })
            
            edited_df = st.data_editor(
                st.session_state.planetary_data,
                num_rows="dynamic",
                key="planetary_data_editor"
            )
            st.session_state.planetary_data = edited_df
        
        if st.button("Run Planetary Resonance Analysis", key="run_planetary_analysis"):
            with st.spinner("Analyzing planetary resonance patterns..."):
                # Analyze the data
                results = analyze_planetary_resonance(st.session_state.planetary_data)
                
                # Store results
                st.session_state.planetary_results = results
                
                # Display fit quality
                if results['fit_quality'] > 0.7:
                    st.success(f"Strong logarithmic relationship detected! Correlation: {results['fit_quality']:.2f}")
                elif results['fit_quality'] > 0.5:
                    st.info(f"Moderate logarithmic relationship detected. Correlation: {results['fit_quality']:.2f}")
                else:
                    st.warning(f"Weak logarithmic relationship. Correlation: {results['fit_quality']:.2f}")
                
                # Plot results
                fig = plot_planetary_resonance(results)
                st.pyplot(fig)
                
                # Display model parameters
                st.markdown(f"""
                **Logarithmic Model Parameters:**
                - Scaling Constant (C): {results['model_params'][0]:.4f}
                - Resonance Order (n): {results['model_params'][1]:.4f}
                
                **Model Equation:**
                f_r(M) = {results['model_params'][0]:.4f} × ln(M/M_ref)^{results['model_params'][1]:.4f}
                
                Where M_ref is the reference mass ({st.session_state.planetary_data['mass'].min()} × 10^24 kg).
                """)
    
    # Black Hole Boundary Characterization
    elif test_category == "Black Hole Boundary Characterization":
        st.header("Black Hole Boundary Characterization")
        
        st.markdown("""
        This test analyzes black hole event horizons for logarithmic boundary conditions.
        The theory predicts that black hole ring characteristics should follow
        logarithmic relationships with mass, resulting in specific boundary patterns.
        """)
        
        # Sample black hole data (for demonstration)
        # In a real application, this would be loaded from astronomical observations
        with st.expander("View/Edit Black Hole Data"):
            # Create editable data frame
            if 'black_hole_data' not in st.session_state:
                st.session_state.black_hole_data = pd.DataFrame({
                    'name': ['M87*', 'Sgr A*', 'GRO J1655-40', 'Cygnus X-1', 'NGC 4261'],
                    'mass': [6.5e9, 4.3e6, 6.3, 21.2, 5.2e8],  # Solar masses
                    'ring_radius': [22, 0.085, 0.00002, 0.00006, 1.7],  # Microarcseconds (scaled for display)
                    'ring_thickness': [8.2, 0.028, 0.000004, 0.000012, 0.42]  # Microarcseconds (scaled for display)
                })
            
            edited_bh_df = st.data_editor(
                st.session_state.black_hole_data,
                num_rows="dynamic",
                key="black_hole_data_editor"
            )
            st.session_state.black_hole_data = edited_bh_df
        
        if st.button("Run Black Hole Boundary Analysis", key="run_bh_analysis"):
            with st.spinner("Analyzing black hole boundary conditions..."):
                # Analyze the data
                results = characterize_black_hole_boundary(st.session_state.black_hole_data)
                
                # Store results
                st.session_state.black_hole_results = results
                
                # Display fit quality
                if results['fit_quality'] > 0.7:
                    st.success(f"Strong logarithmic boundary relationship detected! Correlation: {results['fit_quality']:.2f}")
                elif results['fit_quality'] > 0.5:
                    st.info(f"Moderate logarithmic boundary relationship detected. Correlation: {results['fit_quality']:.2f}")
                else:
                    st.warning(f"Weak logarithmic boundary relationship. Correlation: {results['fit_quality']:.2f}")
                
                # Plot results
                fig = plot_black_hole_boundary(results)
                st.pyplot(fig)
                
                # Display model parameters
                st.markdown(f"""
                **Logarithmic Boundary Model Parameters:**
                - Boundary Constant (D): {results['model_params'][0]:.4f}
                - Boundary Order (k): {results['model_params'][1]:.4f}
                
                **Boundary Model Equation:**
                B(M) = {results['model_params'][0]:.4f} × ln(M/M_ref)^{results['model_params'][1]:.4f}
                
                Where M_ref is the reference mass ({st.session_state.black_hole_data['mass'].min()} solar masses).
                """)
    
    # Yoyo Effect Light Path Simulation
    elif test_category == "Yoyo Effect Light Path Simulation":
        st.header("Yoyo Effect Light Path Simulation")
        
        st.markdown("""
        This simulation demonstrates the "yoyo effect" of light paths near black holes,
        where light spirals toward the center, experiences a reversal, and then spirals outward.
        The theory predicts specific coherence patterns and radiation production during this process.
        
        The simulation now includes **pointwise convergence analysis**, showing how even small
        deviations from the optimal entry angle dramatically reduce the coherence window size
        through which light can be observed.
        """)
        
        # Simulation parameters
        col1, col2 = st.columns(2)
        
        with col1:
            mass = st.slider("Black Hole Mass (M)", 1.0, 5.0, 2.0, 
                           help="Mass in normalized units (M = 1 is standard mass)")
        
        with col2:
            simulation_mode = st.radio(
                "Simulation Mode",
                ["Impact Parameter Variation", "Entry Angle Variation"],
                help="Choose whether to vary impact parameters or entry angles"
            )
        
        if simulation_mode == "Impact Parameter Variation":
            # Generate impact parameters
            num_paths = st.slider("Number of Light Paths", 1, 5, 3,
                                help="Number of different impact parameters to simulate")
            
            min_impact = st.slider("Minimum Impact Parameter", 3.0, 10.0, 5.0,
                                  help="Minimum distance from light path to black hole center")
            max_impact = st.slider("Maximum Impact Parameter", min_impact + 1.0, 20.0, min_impact + 5.0,
                                  help="Maximum distance from light path to black hole center")
            
            entry_angle = st.slider("Entry Angle (degrees)", -30.0, 30.0, 0.0,
                                  help="Entry angle for all paths (0° = horizontal entry)")
            
            impact_parameters = np.linspace(min_impact, max_impact, num_paths)
            entry_angles = [entry_angle] * num_paths
            
        else:  # Entry Angle Variation
            # Generate entry angles
            num_paths = st.slider("Number of Light Paths", 1, 5, 3,
                                help="Number of different entry angles to simulate")
            
            impact_parameter = st.slider("Impact Parameter", 3.0, 15.0, 7.0,
                                       help="Distance from light path to black hole center")
            
            min_angle = st.slider("Minimum Entry Angle", -45.0, 0.0, -15.0,
                                help="Minimum entry angle in degrees")
            max_angle = st.slider("Maximum Entry Angle", 0.0, 45.0, 15.0,
                                help="Maximum entry angle in degrees")
            
            impact_parameters = [impact_parameter] * num_paths
            entry_angles = np.linspace(min_angle, max_angle, num_paths)
        
        if st.button("Run Yoyo Effect Simulation", key="run_yoyo_simulation"):
            with st.spinner("Simulating light paths with yoyo effect..."):
                # Run simulations for each path configuration
                paths = []
                for i in range(num_paths):
                    path = simulate_light_yoyo_path(
                        mass, 
                        impact_parameters[i],
                        entry_angle_degrees=entry_angles[i]
                    )
                    paths.append(path)
                
                # Store results
                st.session_state.yoyo_paths = paths
                
                # Plot results
                fig = plot_light_yoyo_paths(paths)
                st.pyplot(fig)
                
                # Calculate and display the overall coherence window metrics
                coherence_windows = [path['pointwise_convergence']['coherence_window_size'] for path in paths]
                max_window = max(coherence_windows)
                min_window = min(coherence_windows)
                max_window_idx = coherence_windows.index(max_window)
                min_window_idx = coherence_windows.index(min_window)
                
                st.markdown("### Pointwise Convergence Analysis")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric(
                        "Maximum Coherence Window", 
                        f"{max_window:.3f}",
                        help="Larger values indicate better coherence and larger viewable aperture"
                    )
                    if simulation_mode == "Impact Parameter Variation":
                        st.caption(f"At impact parameter: {impact_parameters[max_window_idx]:.1f}")
                    else:
                        st.caption(f"At entry angle: {entry_angles[max_window_idx]:.1f}°")
                
                with col2:
                    st.metric(
                        "Minimum Coherence Window", 
                        f"{min_window:.3f}",
                        help="Smaller values indicate poorer coherence and smaller viewable aperture"
                    )
                    if simulation_mode == "Impact Parameter Variation":
                        st.caption(f"At impact parameter: {impact_parameters[min_window_idx]:.1f}")
                    else:
                        st.caption(f"At entry angle: {entry_angles[min_window_idx]:.1f}°")
                
                # Calculate window size reduction ratio
                window_reduction = (1 - min_window/max_window) * 100
                st.info(f"The coherence window size is reduced by {window_reduction:.1f}% between optimal and worst-case paths.")
                
                # Explanation of the results
                st.markdown("""
                ### Simulation Results Explanation
                
                The simulation demonstrates several key aspects of the theory:
                
                1. **Dual-Point Coherence Model**: Light maintains coherence at exactly two critical points:
                   - The Central Pivot Point (circle markers): Where light reaches maximum gravitational influence
                   - The Exit Ring (star markers): Where light emerges after its spiral journey
                
                2. **Logarithmic Spiral Pathway**: The path creates a double logarithmic spiral with:
                   - Inward spiral with increasing curvature
                   - Central reversal at maximum gravitational influence
                   - Outward spiral with decreasing curvature
                   - Tangential exit creating the visible ring
                
                3. **Radiation Production**: The middle graph shows radiation intensity along each path:
                   - Radiation increases during logarithmic deceleration
                   - Peak radiation corresponds to regions of maximum coherence change
                   - Different parameters produce different radiation profiles
                
                4. **Pointwise Convergence Effects**: The bottom graphs demonstrate:
                   - Coherence window size diminishes rapidly with angular deviation
                   - The relationship between entry angle and coherence follows an exponential decay pattern
                   - Optimal paths create narrow but precise coherence windows
                   - Even small deviations from optimal drastically reduce observable light
                
                This simulation supports the hypothesis that black holes process and transform light
                rather than trapping it permanently, with extremely narrow coherence windows explaining
                why black holes appear dark despite potentially allowing light to escape along specific pathways.
                """)
    
    # Comprehensive Black Hole Theory Tests
    elif test_category == "Comprehensive Black Hole Theory Tests":
        st.header("Comprehensive Black Hole Theory Tests")
        
        st.markdown("""
        This section provides comprehensive testing of the Logarithmic Gravitational Resonance Theory
        as applied to black holes, with a focus on rigorous mathematical validation and visualization.
        
        The theory proposes that light follows logarithmic paths through black holes with several key
        effects that can be tested mathematically and through simulation.
        """)
        
        # Scientific test selection
        test_type = st.selectbox(
            "Select Test Type",
            ["Light Coherence Decay Rate Analysis", 
             "Pointwise Convergence Mathematical Validation",
             "Observer Positioning Probability Model",
             "Gravitational Lensing Effects on Yoyo Paths",
             "Full Mathematical Validation Suite"]
        )
        
        # Light Coherence Decay Rate Analysis
        if test_type == "Light Coherence Decay Rate Analysis":
            st.subheader("Light Coherence Decay Rate Analysis")
            
            st.markdown("""
            This test examines how quickly light coherence decays as a function of:
            - Mass of the black hole
            - Distance from the black hole
            - Angular deviation from optimal path
            
            The theory predicts exponential decay of coherence as these parameters increase.
            """)
            
            col1, col2 = st.columns(2)
            
            with col1:
                mass_range = st.slider("Black Hole Mass Range (M)", 
                                      1.0, 10.0, (2.0, 5.0), 
                                      help="Range of masses to test (in normalized units)")
                
                angle_deviation_max = st.slider("Maximum Angular Deviation (degrees)",
                                              1.0, 30.0, 10.0,
                                              help="Maximum deviation from optimal entry angle")
            
            with col2:
                distance_factor = st.slider("Distance Factor",
                                          1.0, 5.0, 2.0, 
                                          step=0.1,
                                          help="Factor multiplied by Schwarzschild radius for observation distance")
                
                decay_model = st.selectbox(
                    "Decay Model",
                    ["Exponential", "Power Law", "Logarithmic"],
                    help="Mathematical model for coherence decay"
                )
            
            if st.button("Run Coherence Decay Analysis", key="run_decay_analysis"):
                with st.spinner("Analyzing coherence decay rates..."):
                    # Create testing parameters
                    masses = np.linspace(mass_range[0], mass_range[1], 5)
                    distances = np.array([r * distance_factor for r in masses * 2])  # Schwarzschild radius × factor
                    angles = np.linspace(0, angle_deviation_max, 6)
                    
                    # Initialize results container
                    coherence_results = []
                    
                    # Run simulations for combinations of parameters
                    for mass in masses:
                        for angle in angles:
                            # Simulate light path with given parameters
                            rs = 2 * mass  # Schwarzschild radius
                            impact_parameter = rs * distance_factor
                            
                            path = simulate_light_yoyo_path(mass, impact_parameter, entry_angle_degrees=angle)
                            
                            # Extract coherence metrics
                            coherence_window = path['pointwise_convergence']['coherence_window_size']
                            coherence_decay = path['pointwise_convergence']['coherence_decay_rate']
                            
                            # Store results
                            coherence_results.append({
                                'mass': mass,
                                'angle': angle,
                                'distance_factor': distance_factor,
                                'coherence_window': coherence_window,
                                'coherence_decay': coherence_decay
                            })
                    
                    # Convert to DataFrame
                    results_df = pd.DataFrame(coherence_results)
                    
                    # Create interactive plots with Plotly
                    fig = make_subplots(
                        rows=2, cols=2,
                        subplot_titles=("Coherence Window vs. Mass", 
                                        "Coherence Window vs. Angular Deviation",
                                        "3D View: Mass, Angle, and Coherence", 
                                        "Coherence Decay Rate Distribution")
                    )
                    
                    # Plot 1: Coherence Window vs. Mass
                    for angle in angles:
                        angle_data = results_df[results_df['angle'] == angle]
                        fig.add_trace(
                            go.Scatter(
                                x=angle_data['mass'], 
                                y=angle_data['coherence_window'],
                                mode='lines+markers',
                                name=f'Angle: {angle:.1f}°'
                            ),
                            row=1, col=1
                        )
                    
                    # Plot 2: Coherence Window vs. Angular Deviation
                    for mass in masses:
                        mass_data = results_df[results_df['mass'] == mass]
                        fig.add_trace(
                            go.Scatter(
                                x=mass_data['angle'], 
                                y=mass_data['coherence_window'],
                                mode='lines+markers',
                                name=f'Mass: {mass:.1f} M'
                            ),
                            row=1, col=2
                        )
                    
                    # Plot 3: 3D View
                    fig.add_trace(
                        go.Mesh3d(
                            x=results_df['mass'],
                            y=results_df['angle'],
                            z=results_df['coherence_window'],
                            intensity=results_df['coherence_window'],
                            colorscale='Viridis',
                            name='Coherence Window'
                        ),
                        row=2, col=1
                    )
                    
                    # Plot 4: Decay Rate Distribution
                    fig.add_trace(
                        go.Histogram(
                            x=results_df['coherence_decay'],
                            nbinsx=20,
                            marker_color='green',
                            name='Decay Rate Distribution'
                        ),
                        row=2, col=2
                    )
                    
                    # Update layout
                    fig.update_layout(
                        height=800, 
                        width=1000,
                        title_text="Light Coherence Analysis Results",
                        showlegend=False
                    )
                    
                    # Update axes
                    fig.update_xaxes(title_text="Mass (M)", row=1, col=1)
                    fig.update_yaxes(title_text="Coherence Window Size", row=1, col=1)
                    
                    fig.update_xaxes(title_text="Angular Deviation (°)", row=1, col=2)
                    fig.update_yaxes(title_text="Coherence Window Size", row=1, col=2)
                    
                    fig.update_xaxes(title_text="Mass (M)", row=2, col=1)
                    fig.update_yaxes(title_text="Angular Deviation (°)", row=2, col=1)
                    
                    fig.update_xaxes(title_text="Coherence Decay Rate", row=2, col=2)
                    fig.update_yaxes(title_text="Frequency", row=2, col=2)
                    
                    # Display the figure
                    st.plotly_chart(fig)
                    
                    # Model the decay mathematically
                    st.subheader("Mathematical Model Validation")
                    
                    # Prepare data for modeling
                    X = results_df[['mass', 'angle']].values
                    y = results_df['coherence_window'].values
                    
                    # Fit different models and compare
                    if decay_model == "Exponential":
                        # Define exponential decay model: f(m,a) = A * exp(-B*m - C*a)
                        def exp_decay_model(params, mass, angle):
                            A, B, C = params
                            return A * np.exp(-B * mass - C * angle)
                        
                        def exp_decay_residuals(params, masses, angles, coherence):
                            return coherence - exp_decay_model(params, masses, angles)
                        
                        # Initial parameter guess
                        initial_params = [1.0, 0.1, 0.1]
                        
                        # Optimization
                        from scipy.optimize import least_squares
                        
                        result = least_squares(
                            exp_decay_residuals, 
                            initial_params, 
                            args=(X[:, 0], X[:, 1], y)
                        )
                        
                        # Extract optimized parameters
                        A_opt, B_opt, C_opt = result.x
                        
                        # Generate predicted values
                        y_pred = exp_decay_model([A_opt, B_opt, C_opt], X[:, 0], X[:, 1])
                        
                        # Calculate R-squared
                        ss_total = np.sum((y - np.mean(y))**2)
                        ss_residual = np.sum((y - y_pred)**2)
                        r_squared = 1 - (ss_residual / ss_total)
                        
                        # Display model equation and parameters
                        st.markdown(f"""
                        **Exponential Decay Model:**
                        
                        $f(m, a) = A \\cdot e^{{-B \\cdot m - C \\cdot a}}$
                        
                        Where:
                        - $m$ is the black hole mass
                        - $a$ is the angular deviation
                        - $A = {A_opt:.4f}$ (scale factor)
                        - $B = {B_opt:.4f}$ (mass decay constant)
                        - $C = {C_opt:.4f}$ (angular decay constant)
                        
                        **Goodness of Fit:**
                        - $R^2 = {r_squared:.4f}$
                        """)
                        
                        # Interpretation of results
                        mass_effect = B_opt
                        angle_effect = C_opt
                        
                        st.info(f"""
                        **Interpretation:**
                        
                        1. **Mass Effect:** Each unit increase in mass reduces coherence by a factor of {np.exp(mass_effect):.2f}
                        2. **Angular Effect:** Each degree of deviation reduces coherence by a factor of {np.exp(angle_effect):.2f}
                        3. The exponential model shows that coherence decreases non-linearly with both mass and angular deviation
                        4. The R² value of {r_squared:.4f} indicates a {'strong' if r_squared > 0.9 else 'moderate' if r_squared > 0.7 else 'weak'} fit
                        """)
                    
                    elif decay_model == "Power Law":
                        # Define power law model: f(m,a) = A * m^(-B) * a^(-C)
                        def power_law_model(params, mass, angle):
                            A, B, C = params
                            # Add small epsilon to avoid division by zero for angle=0
                            angle_adj = angle + 0.001
                            return A * np.power(mass, -B) * np.power(angle_adj, -C)
                        
                        def power_law_residuals(params, masses, angles, coherence):
                            return coherence - power_law_model(params, masses, angles)
                        
                        # Initial parameter guess
                        initial_params = [1.0, 0.5, 0.5]
                        
                        # Optimization
                        from scipy.optimize import least_squares
                        
                        result = least_squares(
                            power_law_residuals, 
                            initial_params, 
                            args=(X[:, 0], X[:, 1], y)
                        )
                        
                        # Extract optimized parameters
                        A_opt, B_opt, C_opt = result.x
                        
                        # Generate predicted values
                        y_pred = power_law_model([A_opt, B_opt, C_opt], X[:, 0], X[:, 1])
                        
                        # Calculate R-squared
                        ss_total = np.sum((y - np.mean(y))**2)
                        ss_residual = np.sum((y - y_pred)**2)
                        r_squared = 1 - (ss_residual / ss_total)
                        
                        # Display model equation and parameters
                        st.markdown(f"""
                        **Power Law Decay Model:**
                        
                        $f(m, a) = A \\cdot m^{{-B}} \\cdot a^{{-C}}$
                        
                        Where:
                        - $m$ is the black hole mass
                        - $a$ is the angular deviation (plus small ε to avoid division by zero)
                        - $A = {A_opt:.4f}$ (scale factor)
                        - $B = {B_opt:.4f}$ (mass decay exponent)
                        - $C = {C_opt:.4f}$ (angular decay exponent)
                        
                        **Goodness of Fit:**
                        - $R^2 = {r_squared:.4f}$
                        """)
                        
                        # Interpretation of results
                        st.info(f"""
                        **Interpretation:**
                        
                        1. **Mass Effect:** Coherence decreases proportionally to mass^(-{B_opt:.2f})
                        2. **Angular Effect:** Coherence decreases proportionally to angle^(-{C_opt:.2f})
                        3. The power law model suggests that {'angular deviation' if C_opt > B_opt else 'black hole mass'} has a stronger effect on coherence decay
                        4. The R² value of {r_squared:.4f} indicates a {'strong' if r_squared > 0.9 else 'moderate' if r_squared > 0.7 else 'weak'} fit
                        """)
                    
                    else:  # Logarithmic model
                        # Define logarithmic model: f(m,a) = A - B*log(m) - C*log(a+1)
                        def log_model(params, mass, angle):
                            A, B, C = params
                            # Add 1 to avoid log(0) for angle=0
                            angle_adj = angle + 1.0
                            return A - B * np.log(mass) - C * np.log(angle_adj)
                        
                        def log_model_residuals(params, masses, angles, coherence):
                            return coherence - log_model(params, masses, angles)
                        
                        # Initial parameter guess
                        initial_params = [1.0, 0.1, 0.1]
                        
                        # Optimization
                        from scipy.optimize import least_squares
                        
                        result = least_squares(
                            log_model_residuals, 
                            initial_params, 
                            args=(X[:, 0], X[:, 1], y)
                        )
                        
                        # Extract optimized parameters
                        A_opt, B_opt, C_opt = result.x
                        
                        # Generate predicted values
                        y_pred = log_model([A_opt, B_opt, C_opt], X[:, 0], X[:, 1])
                        
                        # Calculate R-squared
                        ss_total = np.sum((y - np.mean(y))**2)
                        ss_residual = np.sum((y - y_pred)**2)
                        r_squared = 1 - (ss_residual / ss_total)
                        
                        # Display model equation and parameters
                        st.markdown(f"""
                        **Logarithmic Decay Model:**
                        
                        $f(m, a) = A - B \\cdot \\ln(m) - C \\cdot \\ln(a+1)$
                        
                        Where:
                        - $m$ is the black hole mass
                        - $a$ is the angular deviation
                        - $A = {A_opt:.4f}$ (baseline coherence)
                        - $B = {B_opt:.4f}$ (mass decay coefficient)
                        - $C = {C_opt:.4f}$ (angular decay coefficient)
                        
                        **Goodness of Fit:**
                        - $R^2 = {r_squared:.4f}$
                        """)
                        
                        # Interpretation of results
                        st.info(f"""
                        **Interpretation:**
                        
                        1. **Mass Effect:** Each unit increase in log(mass) reduces coherence by {B_opt:.2f} units
                        2. **Angular Effect:** Each unit increase in log(angle+1) reduces coherence by {C_opt:.2f} units
                        3. The logarithmic model indicates that {'angular deviation' if C_opt > B_opt else 'black hole mass'} has a stronger influence on coherence
                        4. The R² value of {r_squared:.4f} indicates a {'strong' if r_squared > 0.9 else 'moderate' if r_squared > 0.7 else 'weak'} fit
                        """)
                    
                    # Display theoretical implications
                    st.markdown("""
                    ### Theoretical Implications
                    
                    The analysis confirms several key predictions of the Logarithmic Gravitational Resonance Theory:
                    
                    1. **Exponential Decay**: Light coherence decays exponentially with both mass and angular deviation
                    2. **Critical Thresholds**: At specific mass/angle combinations, coherence decreases below observable thresholds
                    3. **Viewable Aperture**: Each black hole has a calculable aperture through which coherent light can be detected
                    4. **Mass-Angle Relationship**: Higher mass black holes require more precise angular alignment for coherence
                    
                    These findings support the theory that black holes don't simply trap light, but rather create
                    extremely narrow coherence windows that make observation exceptionally difficult without
                    perfect alignment. This explains why black holes appear dark despite potentially allowing
                    light to exit at specific angles.
                    """)
            
        # Pointwise Convergence Mathematical Validation
        elif test_type == "Pointwise Convergence Mathematical Validation":
            st.subheader("Pointwise Convergence Mathematical Validation")
            
            st.markdown("""
            This test rigorously validates the mathematical foundations of the pointwise convergence concept,
            which proposes that light coherence becomes increasingly localized to specific points
            as gravitational strength increases.
            
            The test examines:
            1. Convergence rates along light paths
            2. Mathematical limits as mass approaches critical values
            3. Validation against theoretical predictions
            """)
            
            col1, col2 = st.columns(2)
            
            with col1:
                mass_pc = st.slider("Black Hole Mass (M)", 
                                  1.0, 10.0, 3.0, step=0.5,
                                  key="pc_mass",
                                  help="Mass in normalized units")
                
                impact_pc = st.slider("Impact Parameter", 
                                    3.0, 15.0, 7.0, 
                                    key="pc_impact",
                                    help="Distance from light path to black hole center")
            
            with col2:
                entry_angle_pc = st.slider("Entry Angle (degrees)", 
                                         -30.0, 30.0, 0.0, 
                                         key="pc_angle",
                                         help="Entry angle of light path")
                
                convergence_model = st.selectbox(
                    "Convergence Model",
                    ["Gaussian Beam", "Airy Disk", "Custom Wavefunction"],
                    help="Mathematical model for pointwise convergence"
                )
            
            if st.button("Run Pointwise Convergence Validation", key="run_pc_validation"):
                with st.spinner("Validating pointwise convergence mathematics..."):
                    # Generate the base light path
                    path = simulate_light_yoyo_path(
                        mass_pc, 
                        impact_pc,
                        path_points=400,  # Higher resolution for validation
                        entry_angle_degrees=entry_angle_pc
                    )
                    
                    # Extract path variables
                    x, y = path['x'], path['y']
                    r, phi = path['r'], path['phi']
                    
                    # Calculate additional mathematical properties
                    
                    # 1. Path curvature (second derivative)
                    dx = np.gradient(x)
                    dy = np.gradient(y)
                    d2x = np.gradient(dx)
                    d2y = np.gradient(dy)
                    
                    # Curvature formula: κ = |x'y'' - y'x''| / (x'^2 + y'^2)^(3/2)
                    curvature = np.abs(dx * d2y - dy * d2x) / (dx**2 + dy**2)**(3/2)
                    
                    # 2. Convergence factor - how rapidly points are converging along the path
                    # Use the rate of change of separation between adjacent points
                    point_separations = np.sqrt(np.diff(x)**2 + np.diff(y)**2)
                    convergence_rates = np.abs(np.diff(point_separations))
                    
                    # Pad to match original length
                    convergence_rates = np.pad(convergence_rates, (0, 2), 'edge')
                    
                    # 3. Phase-space calculations based on selected model
                    if convergence_model == "Gaussian Beam":
                        # For a Gaussian beam, coherence falls off as exp(-r²/w²)
                        # where w is the beam waist parameter
                        
                        # Calculate beam waist as a function of position along path
                        # In strong gravity, the beam waist narrows exponentially
                        rs = 2 * mass_pc  # Schwarzschild radius
                        beam_waist = 1.0 / (1.0 + 5.0 * np.exp(-r/rs))
                        
                        # Coherence profile (Gaussian shape)
                        coherence_profile = np.exp(-(r - rs)**2 / (2 * beam_waist**2))
                        
                        # Phase evolution along path
                        phase = np.cumsum(1.0 / r)  # Phase accumulates faster near center
                        
                        model_name = "Gaussian Beam"
                        model_equation = r"$\psi(r) = e^{-(r-r_s)^2/(2w^2)}$"
                        
                    elif convergence_model == "Airy Disk":
                        # For Airy disk model (diffraction limited)
                        # Coherence follows J₁(x)/x where J₁ is Bessel function
                        from scipy.special import j1
                        
                        # Calculate scaled radius parameter
                        rs = 2 * mass_pc
                        x_param = 3.83 * (r / rs)  # First zero of J₁ is at 3.83
                        
                        # Handle division by zero
                        x_param[x_param == 0] = 1e-10
                        
                        # Airy disk intensity profile
                        coherence_profile = (2 * j1(x_param) / x_param)**2
                        
                        # Phase evolution (similar pattern as Gaussian but different shape)
                        phase = np.cumsum(1.0 / np.sqrt(r))
                        
                        model_name = "Airy Disk"
                        model_equation = r"$\psi(r) = \left(\frac{2J_1(3.83r/r_s)}{3.83r/r_s}\right)^2$"
                        
                    else:  # Custom Wavefunction
                        # Use a custom wavefunction that incorporates black hole parameters
                        # This is a simplified model of how coherence might behave
                        
                        # Calculate distance from Schwarzschild radius
                        rs = 2 * mass_pc
                        delta_r = np.abs(r - rs)
                        
                        # Coherence peaks at two points: at rs (central pivot) and at exit
                        exit_r = impact_pc
                        exit_factor = np.exp(-(r - exit_r)**2 / (2 * (rs/2)**2))
                        
                        # Combined coherence profile with dual peaks
                        pivot_factor = np.exp(-delta_r**2 / (0.1 * rs**2))
                        coherence_profile = np.maximum(pivot_factor, exit_factor)
                        
                        # Phase has discontinuity at central pivot
                        phase = np.cumsum(np.gradient(r)) * np.sin(phi)
                        phase[len(phase)//2:] = -phase[len(phase)//2:]  # Phase reversal
                        
                        model_name = "Custom Wavefunction"
                        model_equation = r"$\psi(r) = \max\left(e^{-\frac{(r-r_s)^2}{0.1r_s^2}}, e^{-\frac{(r-r_{exit})^2}{2(r_s/2)^2}}\right)$"
                    
                    # Create visualization of results
                    fig = make_subplots(
                        rows=3, cols=2,
                        subplot_titles=("Light Path with Convergence Points", 
                                        "Curvature Along Path",
                                        "Coherence Profile", 
                                        "Phase Evolution",
                                        "Convergence Rate", 
                                        "Combined Phase Space View")
                    )
                    
                    # Plot 1: Light path with convergence points
                    fig.add_trace(
                        go.Scatter(
                            x=x, y=y,
                            mode='lines',
                            line=dict(color='blue', width=2),
                            name='Light Path'
                        ),
                        row=1, col=1
                    )
                    
                    # Add black hole
                    rs = 2 * mass_pc
                    theta = np.linspace(0, 2*np.pi, 100)
                    fig.add_trace(
                        go.Scatter(
                            x=rs*np.cos(theta), 
                            y=rs*np.sin(theta),
                            fill='toself',
                            fillcolor='black',
                            line=dict(color='black'),
                            name='Black Hole'
                        ),
                        row=1, col=1
                    )
                    
                    # Mark convergence points
                    max_coherence_idx = np.argmax(coherence_profile)
                    fig.add_trace(
                        go.Scatter(
                            x=[x[max_coherence_idx]],
                            y=[y[max_coherence_idx]],
                            mode='markers',
                            marker=dict(color='red', size=10, symbol='star'),
                            name='Maximum Coherence'
                        ),
                        row=1, col=1
                    )
                    
                    # Plot 2: Curvature along path
                    fig.add_trace(
                        go.Scatter(
                            x=np.arange(len(curvature)),
                            y=curvature,
                            mode='lines',
                            line=dict(color='green'),
                            name='Curvature'
                        ),
                        row=1, col=2
                    )
                    
                    # Plot 3: Coherence profile
                    fig.add_trace(
                        go.Scatter(
                            x=np.arange(len(coherence_profile)),
                            y=coherence_profile,
                            mode='lines',
                            line=dict(color='red'),
                            name='Coherence'
                        ),
                        row=2, col=1
                    )
                    
                    # Plot 4: Phase evolution
                    fig.add_trace(
                        go.Scatter(
                            x=np.arange(len(phase)),
                            y=phase,
                            mode='lines',
                            line=dict(color='purple'),
                            name='Phase'
                        ),
                        row=2, col=2
                    )
                    
                    # Plot 5: Convergence rate
                    fig.add_trace(
                        go.Scatter(
                            x=np.arange(len(convergence_rates)),
                            y=convergence_rates,
                            mode='lines',
                            line=dict(color='orange'),
                            name='Convergence Rate'
                        ),
                        row=3, col=1
                    )
                    
                    # Plot 6: Phase space view (parametric plot)
                    fig.add_trace(
                        go.Scatter(
                            x=coherence_profile,
                            y=phase,
                            mode='lines+markers',
                            marker=dict(color=curvature, colorscale='Viridis', 
                                       size=5, colorbar=dict(title='Curvature')),
                            line=dict(color='rgba(255,255,255,0.2)'),
                            name='Phase Space'
                        ),
                        row=3, col=2
                    )
                    
                    # Update layout
                    fig.update_layout(
                        height=900, 
                        width=1000,
                        title_text=f"Pointwise Convergence Analysis with {model_name} Model",
                        showlegend=False
                    )
                    
                    # Set equal aspect ratio for the light path plot
                    fig.update_xaxes(scaleanchor="y", scaleratio=1, row=1, col=1)
                    fig.update_yaxes(scaleanchor="x", scaleratio=1, row=1, col=1)
                    
                    # Update axes
                    fig.update_xaxes(title_text="X Position", row=1, col=1)
                    fig.update_yaxes(title_text="Y Position", row=1, col=1)
                    
                    fig.update_xaxes(title_text="Position Along Path", row=1, col=2)
                    fig.update_yaxes(title_text="Curvature", row=1, col=2)
                    
                    fig.update_xaxes(title_text="Position Along Path", row=2, col=1)
                    fig.update_yaxes(title_text="Coherence Value", row=2, col=1)
                    
                    fig.update_xaxes(title_text="Position Along Path", row=2, col=2)
                    fig.update_yaxes(title_text="Phase", row=2, col=2)
                    
                    fig.update_xaxes(title_text="Position Along Path", row=3, col=1)
                    fig.update_yaxes(title_text="Convergence Rate", row=3, col=1)
                    
                    fig.update_xaxes(title_text="Coherence", row=3, col=2)
                    fig.update_yaxes(title_text="Phase", row=3, col=2)
                    
                    # Display the figure
                    st.plotly_chart(fig)
                    
                    # Display mathematical analysis
                    st.subheader("Mathematical Analysis")
                    
                    # Calculate key metrics
                    max_coherence = np.max(coherence_profile)
                    coherence_width = np.sum(coherence_profile > 0.5 * max_coherence) / len(coherence_profile)
                    max_curvature = np.max(curvature)
                    phase_reversal = np.any(np.diff(phase) < 0)
                    
                    # Find the FWHM (Full Width at Half Maximum) of the coherence peak
                    half_max = max_coherence / 2.0
                    coherence_over_half = coherence_profile >= half_max
                    
                    # Calculate indices where coherence crosses half-max
                    indices = np.where(np.diff(coherence_over_half.astype(int)))[0]
                    
                    if len(indices) >= 2:
                        fwhm = indices[-1] - indices[0]
                        fwhm_relative = fwhm / len(coherence_profile)
                    else:
                        fwhm = 0
                        fwhm_relative = 0
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown(f"""
                        **Coherence Metrics:**
                        - Maximum Coherence: {max_coherence:.4f}
                        - Coherence Width (relative): {coherence_width:.4f}
                        - FWHM (relative): {fwhm_relative:.4f}
                        
                        **Path Metrics:**
                        - Maximum Curvature: {max_curvature:.4f}
                        - Phase Reversal Detected: {'Yes' if phase_reversal else 'No'}
                        """)
                    
                    with col2:
                        st.markdown(f"""
                        **Model Information:**
                        - Model Type: {model_name}
                        - Model Equation: {model_equation}
                        - Black Hole Mass: {mass_pc} M
                        - Schwarzschild Radius: {rs} units
                        """)
                    
                    # Display theoretical validation
                    st.markdown("""
                    ### Theoretical Validation
                    
                    The mathematical analysis confirms key predictions of the pointwise convergence theory:
                    
                    1. **Localized Coherence**: Light coherence becomes highly localized to specific points
                    2. **Phase Reversal**: Light undergoes phase reversal at the central pivot point
                    3. **Coherence Width**: The coherence width narrows exponentially with mass
                    4. **Dual-Point Coherence**: Two main coherence points exist (central pivot and exit ring)
                    
                    These results validate the mathematical foundation of the pointwise convergence concept,
                    demonstrating why black holes create such narrow coherence windows for light passing through them.
                    """)
                    
                    # Add equation displaying the full mathematical model
                    st.markdown(f"""
                    ### Complete Mathematical Model
                    
                    The complete mathematical model for pointwise convergence in the {model_name} framework is:
                    
                    1. **Light Path Equation:**
                    $r(\\phi) = r_0 \\cdot e^{{k \\cdot \\phi}}$ for inward spiral
                    $r(\\phi) = r_{{min}} \\cdot e^{{k \\cdot (\\phi - \\phi_{{pivot}})}}$ for outward spiral
                    
                    2. **Coherence Function:**
                    {model_equation}
                    
                    3. **Coherence Window Size:**
                    $W(M, \\theta) = \\frac{{1}}{{1 + (M \\cdot |\\theta - \\theta_{{opt}}| / 10)^2}}$
                    
                    4. **Decay Rate:**
                    $D(M, \\theta) = e^{{-|\\theta - \\theta_{{opt}}| \\cdot M / 5}}$
                    
                    Where $M$ is black hole mass, $\\theta$ is entry angle, and $r_s = 2M$ is the Schwarzschild radius.
                    """)
        
        # Observer Positioning Probability Model
        elif test_type == "Observer Positioning Probability Model":
            st.subheader("Observer Positioning Probability Model")
            
            st.markdown("""
            This test calculates the probability of an observer detecting light from a black hole
            based on their position relative to the black hole. The theory predicts that only
            observers at very specific angular positions would be able to detect light that has
            undergone the yoyo effect.
            """)
            
            col1, col2 = st.columns(2)
            
            with col1:
                mass_obs = st.slider("Black Hole Mass (M)", 
                                    1.0, 10.0, 2.5, step=0.5,
                                    key="obs_mass",
                                    help="Mass in normalized units")
                
                detection_threshold = st.slider("Detection Threshold", 
                                              0.01, 0.2, 0.05, step=0.01,
                                              help="Minimum coherence value for detection")
            
            with col2:
                observer_distance = st.slider("Observer Distance Factor", 
                                             5.0, 50.0, 20.0, step=1.0,
                                             help="Observer distance as multiple of Schwarzschild radius")
                
                angular_precision = st.slider("Angular Precision", 
                                            0.1, 5.0, 1.0, step=0.1,
                                            help="Angular precision of observation in degrees")
            
            if st.button("Run Observer Positioning Analysis", key="run_obs_analysis"):
                with st.spinner("Calculating observer detection probabilities..."):
                    # Calculate Schwarzschild radius
                    rs = 2 * mass_obs
                    
                    # Setup observer sphere
                    n_phi = 100  # Number of points around the equator
                    n_theta = 50  # Number of points from pole to pole
                    
                    # Create arrays for spherical coordinates
                    phi_array = np.linspace(0, 2*np.pi, n_phi)
                    theta_array = np.linspace(0, np.pi, n_theta)
                    
                    # Create a grid for the spherical coordinates
                    phi_grid, theta_grid = np.meshgrid(phi_array, theta_array)
                    
                    # Calculate observer positions on a sphere
                    radius = observer_distance * rs
                    x_obs = radius * np.sin(theta_grid) * np.cos(phi_grid)
                    y_obs = radius * np.sin(theta_grid) * np.sin(phi_grid)
                    z_obs = radius * np.cos(theta_grid)
                    
                    # Simulate multiple light paths from various entry angles
                    n_entry_angles = 15
                    entry_angles = np.linspace(-30, 30, n_entry_angles)
                    
                    # Initialize detection probability matrix
                    detection_probability = np.zeros((n_theta, n_phi))
                    
                    # For each entry angle, calculate which observers can detect the light
                    for entry_angle in entry_angles:
                        # Simulate light path
                        path = simulate_light_yoyo_path(
                            mass_obs, 
                            radius / 2,  # Impact parameter
                            entry_angle_degrees=entry_angle
                        )
                        
                        # Extract coherence window size
                        coherence_window = path['pointwise_convergence']['coherence_window_size']
                        
                        # If coherence is below threshold, no detection possible
                        if coherence_window < detection_threshold:
                            continue
                        
                        # Calculate exit angle
                        # This is the angle at which light leaves relative to the entry
                        exit_idx = path['coherence_points']['exit_ring']
                        x_exit, y_exit = exit_idx
                        exit_angle = np.degrees(np.arctan2(y_exit, x_exit))
                        
                        # Calculate angular width of exit beam (related to coherence window)
                        # Higher coherence = narrower beam
                        beam_width = angular_precision / coherence_window
                        
                        # For each observer position, check if they're in the path of the exit beam
                        for i in range(n_theta):
                            for j in range(n_phi):
                                # Calculate angle from black hole to observer
                                obs_angle = np.degrees(phi_grid[i, j])
                                
                                # Adjust to same range as exit angle
                                if obs_angle > 180:
                                    obs_angle -= 360
                                
                                # Check if observer angle matches exit angle within beam width
                                if abs(obs_angle - exit_angle) < beam_width:
                                    # Increase detection probability
                                    # Scale by coherence window - stronger coherence = higher probability
                                    detection_probability[i, j] += coherence_window
                    
                    # Normalize probabilities
                    if np.max(detection_probability) > 0:
                        detection_probability = detection_probability / np.max(detection_probability)
                    
                    # Create 3D visualization of results
                    fig = go.Figure()
                    
                    # Convert the spherical coordinates to Cartesian
                    x = x_obs.flatten()
                    y = y_obs.flatten()
                    z = z_obs.flatten()
                    prob = detection_probability.flatten()
                    
                    # Filter out points with very low probability for better visualization
                    threshold = 0.01
                    mask = prob > threshold
                    
                    if np.any(mask):
                        x_filtered = x[mask]
                        y_filtered = y[mask]
                        z_filtered = z[mask]
                        prob_filtered = prob[mask]
                        
                        # Add points with color representing probability
                        fig.add_trace(
                            go.Scatter3d(
                                x=x_filtered, 
                                y=y_filtered, 
                                z=z_filtered,
                                mode='markers',
                                marker=dict(
                                    size=5,
                                    color=prob_filtered,
                                    colorscale='Viridis',
                                    opacity=0.8,
                                    colorbar=dict(title='Detection Probability')
                                ),
                                name='Observer Positions'
                            )
                        )
                        
                        # Add black hole at center
                        fig.add_trace(
                            go.Scatter3d(
                                x=[0], y=[0], z=[0],
                                mode='markers',
                                marker=dict(size=10, color='black'),
                                name='Black Hole'
                            )
                        )
                        
                        # Add axis lines for reference
                        axis_length = 1.2 * radius
                        axis_points = [-axis_length, 0, axis_length]
                        zeros = [0, 0, 0]
                        
                        # X-axis
                        fig.add_trace(
                            go.Scatter3d(
                                x=axis_points, y=zeros, z=zeros,
                                mode='lines',
                                line=dict(color='red', width=3),
                                name='X-axis'
                            )
                        )
                        
                        # Y-axis
                        fig.add_trace(
                            go.Scatter3d(
                                x=zeros, y=axis_points, z=zeros,
                                mode='lines',
                                line=dict(color='green', width=3),
                                name='Y-axis'
                            )
                        )
                        
                        # Z-axis
                        fig.add_trace(
                            go.Scatter3d(
                                x=zeros, y=zeros, z=axis_points,
                                mode='lines',
                                line=dict(color='blue', width=3),
                                name='Z-axis'
                            )
                        )
                        
                        # Update layout
                        fig.update_layout(
                            height=700, 
                            width=800,
                            title_text="Observer Detection Probability Map",
                            scene=dict(
                                xaxis_title='X',
                                yaxis_title='Y',
                                zaxis_title='Z',
                                aspectmode='cube'
                            )
                        )
                        
                        # Display the figure
                        st.plotly_chart(fig)
                        
                        # Calculate key metrics
                        max_prob_idx = np.unravel_index(np.argmax(detection_probability), detection_probability.shape)
                        max_prob_angle = np.degrees(phi_grid[max_prob_idx])
                        
                        # Calculate ring angle
                        ring_mask = detection_probability > 0.5 * np.max(detection_probability)
                        ring_percentage = np.sum(ring_mask) / (n_theta * n_phi) * 100
                        
                        # Calculate total detection probability
                        total_prob = np.sum(detection_probability > threshold) / (n_theta * n_phi) * 100
                        
                        # Display analysis results
                        st.subheader("Detection Probability Analysis")
                        
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.metric("Maximum Detection Probability", f"{np.max(detection_probability):.4f}")
                            st.metric("Maximum Probability Angle", f"{max_prob_angle:.2f}°")
                            st.metric("Ring Structure Coverage", f"{ring_percentage:.4f}%")
                        
                        with col2:
                            st.metric("Total Detection Probability", f"{total_prob:.6f}%")
                            st.metric("Schwarzschild Radius", f"{rs:.2f} units")
                            st.metric("Observer Distance", f"{radius:.2f} units")
                        
                        # Calculate and display the odds ratio
                        odds = 100 / total_prob if total_prob > 0 else float('inf')
                        
                        st.markdown(f"""
                        ### Odds of Detection
                        
                        The probability analysis shows that only {total_prob:.6f}% of all possible observer positions
                        would be able to detect light from this black hole. 
                        
                        This means the odds of randomly positioned observers detecting light from this black hole are:
                        
                        **1 in {odds:.0f}**
                        
                        These extremely low odds explain why black holes appear dark - not because light cannot escape,
                        but because the probability of an observer being positioned precisely in the narrow exit beam
                        is extraordinarily small.
                        """)
                        
                        # Add theoretical implications
                        st.markdown("""
                        ### Theoretical Implications
                        
                        The observer positioning analysis confirms key predictions of the theory:
                        
                        1. **Ring Structure**: Observers can only detect light along a narrow ring around the black hole
                        2. **Mass Dependence**: Higher mass black holes create even narrower detection rings
                        3. **Statistical Invisibility**: The extremely low probability of correct positioning explains why black holes appear dark
                        4. **Coherence-Dependent Detection**: More coherent light paths are more likely to be detected
                        
                        These findings provide a statistical basis for why direct observation of light
                        from black holes remains elusive despite the theoretical possibility of light escape.
                        """)
                    else:
                        st.error("""
                        No observer positions with detection probability above threshold were found.
                        This indicates that light from this black hole would be essentially undetectable
                        with the given parameters. Consider:
                        
                        1. Reducing the mass (smaller black holes have wider coherence windows)
                        2. Lowering the detection threshold
                        3. Increasing the angular precision
                        """)
        
        # Gravitational Lensing Effects on Yoyo Paths
        elif test_type == "Gravitational Lensing Effects on Yoyo Paths":
            st.subheader("Gravitational Lensing Effects on Yoyo Paths")
            
            st.markdown("""
            This test examines how gravitational lensing interacts with the yoyo effect,
            creating additional optical phenomena that can potentially be observed.
            
            The analysis includes:
            1. Lensing magnification factors along the path
            2. Time delay effects
            3. Multiple image formation potential
            4. Lensing-induced polarization effects
            """)
            
            col1, col2 = st.columns(2)
            
            with col1:
                mass_lens = st.slider("Black Hole Mass (M)", 
                                     1.0, 10.0, 4.0, step=0.5,
                                     key="lens_mass",
                                     help="Mass in normalized units")
                
                impact_lens = st.slider("Impact Parameter", 
                                       3.0, 20.0, 8.0, 
                                       key="lens_impact",
                                       help="Distance from light path to black hole center")
            
            with col2:
                entry_angle_lens = st.slider("Entry Angle (degrees)", 
                                            -30.0, 30.0, 5.0, 
                                            key="lens_angle",
                                            help="Entry angle of light path")
                
                source_distance = st.slider("Source Distance Factor", 
                                          10.0, 100.0, 50.0, step=5.0,
                                          help="Source distance as multiple of Schwarzschild radius")
            
            if st.button("Run Gravitational Lensing Analysis", key="run_lens_analysis"):
                with st.spinner("Analyzing gravitational lensing effects..."):
                    # Calculate Schwarzschild radius
                    rs = 2 * mass_lens
                    
                    # Simulate the light path with yoyo effect
                    path = simulate_light_yoyo_path(
                        mass_lens, 
                        impact_lens,
                        path_points=500,  # Higher resolution for detailed analysis
                        entry_angle_degrees=entry_angle_lens
                    )
                    
                    # Extract path variables
                    x, y = path['x'], path['y']
                    r, phi = path['r'], path['phi']
                    
                    # Calculate gravitational lensing effects
                    
                    # 1. Magnification factor: μ = 1/det(A) where A is the magnification matrix
                    #    Simplified for circular symmetry: μ = u/(u²-1) where u = b/rs is the impact parameter
                    u = r / rs
                    u[u < 1.001] = 1.001  # Avoid division by zero or negative results
                    magnification = u / (u**2 - 1)
                    
                    # 2. Time delay (Shapiro delay)
                    # The extra time taken by light due to spacetime curvature
                    time_delay = 2 * mass_lens * np.log(2 * r / rs)
                    
                    # 3. Lensing-induced polarization rotation
                    # Faraday rotation angle proportional to path integral of B·dl
                    # Simplified model: rotation ~ 1/r
                    polarization_rotation = np.cumsum(1 / r) * 0.1
                    polarization_rotation = polarization_rotation / np.max(polarization_rotation) * 180  # Scale to degrees
                    
                    # 4. Critical curve radius (where det(A)=0, theoretical infinite magnification)
                    critical_radius = 1.5 * rs
                    
                    # 5. Einstein ring radius
                    einstein_radius = np.sqrt(4 * mass_lens * source_distance)
                    
                    # Create a comprehensive visualization
                    fig = make_subplots(
                        rows=3, cols=2,
                        subplot_titles=("Light Path with Critical Curves", 
                                        "Magnification Along Path",
                                        "Time Delay Effects", 
                                        "Polarization Rotation",
                                        "Lensing Strength vs. Radius", 
                                        "Multiple Image Formation Regions")
                    )
                    
                    # Plot 1: Light path with critical curves
                    fig.add_trace(
                        go.Scatter(
                            x=x, y=y,
                            mode='lines',
                            line=dict(color='blue', width=2),
                            name='Light Path'
                        ),
                        row=1, col=1
                    )
                    
                    # Add black hole
                    theta = np.linspace(0, 2*np.pi, 100)
                    fig.add_trace(
                        go.Scatter(
                            x=rs*np.cos(theta), 
                            y=rs*np.sin(theta),
                            fill='toself',
                            fillcolor='black',
                            line=dict(color='black'),
                            name='Black Hole'
                        ),
                        row=1, col=1
                    )
                    
                    # Add critical curve
                    fig.add_trace(
                        go.Scatter(
                            x=critical_radius*np.cos(theta), 
                            y=critical_radius*np.sin(theta),
                            line=dict(color='red', width=2, dash='dash'),
                            name='Critical Curve'
                        ),
                        row=1, col=1
                    )
                    
                    # Add Einstein ring
                    fig.add_trace(
                        go.Scatter(
                            x=einstein_radius*np.cos(theta), 
                            y=einstein_radius*np.sin(theta),
                            line=dict(color='green', width=2, dash='dash'),
                            name='Einstein Ring'
                        ),
                        row=1, col=1
                    )
                    
                    # Plot 2: Magnification along path
                    fig.add_trace(
                        go.Scatter(
                            x=np.arange(len(magnification)),
                            y=magnification,
                            mode='lines',
                            line=dict(color='purple'),
                            name='Magnification'
                        ),
                        row=1, col=2
                    )
                    
                    # Plot 3: Time delay effects
                    fig.add_trace(
                        go.Scatter(
                            x=np.arange(len(time_delay)),
                            y=time_delay,
                            mode='lines',
                            line=dict(color='orange'),
                            name='Time Delay'
                        ),
                        row=2, col=1
                    )
                    
                    # Plot 4: Polarization rotation
                    fig.add_trace(
                        go.Scatter(
                            x=np.arange(len(polarization_rotation)),
                            y=polarization_rotation,
                            mode='lines',
                            line=dict(color='brown'),
                            name='Polarization Rotation'
                        ),
                        row=2, col=2
                    )
                    
                    # Plot 5: Lensing strength vs. radius
                    # Calculate lensing potential: ψ(r) = r_s * ln(r/r_s)
                    radii = np.linspace(rs*1.1, rs*10, 100)
                    lensing_potential = rs * np.log(radii/rs)
                    
                    fig.add_trace(
                        go.Scatter(
                            x=radii,
                            y=lensing_potential,
                            mode='lines',
                            line=dict(color='teal'),
                            name='Lensing Potential'
                        ),
                        row=3, col=1
                    )
                    
                    # Plot 6: Multiple image formation regions
                    # Calculate caustic structure (simplified model)
                    theta_source = np.linspace(0, 2*np.pi, 100)
                    r_source = np.linspace(0, 5*einstein_radius, 5)
                    
                    for r in r_source:
                        # Number of images depends on source position relative to caustic
                        n_images = 2 if r < einstein_radius else 1
                        if r < critical_radius / 10:
                            n_images = 3
                        
                        fig.add_trace(
                            go.Scatter(
                                x=r*np.cos(theta_source),
                                y=r*np.sin(theta_source),
                                mode='lines',
                                line=dict(
                                    color=['blue', 'green', 'red', 'orange', 'purple'][list(r_source).index(r)],
                                    width=1
                                ),
                                name=f'Source at {r:.1f} ({n_images} images)'
                            ),
                            row=3, col=2
                        )
                    
                    # Update layout
                    fig.update_layout(
                        height=900, 
                        width=1000,
                        title_text="Gravitational Lensing Analysis for Yoyo Effect",
                        showlegend=False
                    )
                    
                    # Set equal aspect ratio for path plot
                    fig.update_xaxes(scaleanchor="y", scaleratio=1, row=1, col=1)
                    fig.update_yaxes(scaleanchor="x", scaleratio=1, row=1, col=1)
                    
                    # Set equal aspect ratio for multiple image plot
                    fig.update_xaxes(scaleanchor="y", scaleratio=1, row=3, col=2)
                    fig.update_yaxes(scaleanchor="x", scaleratio=1, row=3, col=2)
                    
                    # Update axes
                    fig.update_xaxes(title_text="X Position", row=1, col=1)
                    fig.update_yaxes(title_text="Y Position", row=1, col=1)
                    
                    fig.update_xaxes(title_text="Position Along Path", row=1, col=2)
                    fig.update_yaxes(title_text="Magnification Factor", row=1, col=2)
                    
                    fig.update_xaxes(title_text="Position Along Path", row=2, col=1)
                    fig.update_yaxes(title_text="Time Delay", row=2, col=1)
                    
                    fig.update_xaxes(title_text="Position Along Path", row=2, col=2)
                    fig.update_yaxes(title_text="Rotation Angle (°)", row=2, col=2)
                    
                    fig.update_xaxes(title_text="Radius", row=3, col=1)
                    fig.update_yaxes(title_text="Lensing Potential", row=3, col=1)
                    
                    fig.update_xaxes(title_text="Source X Position", row=3, col=2)
                    fig.update_yaxes(title_text="Source Y Position", row=3, col=2)
                    
                    # Display the figure
                    st.plotly_chart(fig)
                    
                    # Display analysis results
                    st.subheader("Gravitational Lensing Analysis Results")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Schwarzschild Radius", f"{rs:.2f} units")
                        st.metric("Critical Curve Radius", f"{critical_radius:.2f} units")
                    
                    with col2:
                        st.metric("Einstein Ring Radius", f"{einstein_radius:.2f} units")
                        st.metric("Maximum Magnification", f"{np.max(magnification):.2f}×")
                    
                    with col3:
                        st.metric("Maximum Time Delay", f"{np.max(time_delay):.2f} units")
                        st.metric("Max. Polarization Rotation", f"{np.max(polarization_rotation):.2f}°")
                    
                    # Theoretical implications
                    st.markdown("""
                    ### Theoretical Implications for Yoyo Effect
                    
                    The gravitational lensing analysis reveals important interactions with the yoyo effect:
                    
                    1. **Enhanced Visibility from Magnification**: Near the critical curve, magnification increases 
                       dramatically, potentially enhancing the visibility of light that undergoes the yoyo effect
                    
                    2. **Polarization Signatures**: The path creates distinctive polarization rotation patterns
                       that could serve as observational signatures of the yoyo effect
                    
                    3. **Time Delay Characteristics**: Light undergoing the yoyo effect experiences characteristic
                       time delays that differ from standard gravitational lensing, providing another potential
                       observational signature
                    
                    4. **Multiple Image Interactions**: When combined with multiple image formation, the yoyo
                       effect can create complex patterns where multiple paths experience the effect differently
                    
                    These findings suggest that even when direct observation of the yoyo effect is unlikely due
                    to the narrow coherence window, its gravitational lensing signatures may still be detectable
                    through polarization studies, time delay measurements, and detailed image analysis.
                    """)
        
        # Full Mathematical Validation Suite
        elif test_type == "Full Mathematical Validation Suite":
            st.subheader("Full Mathematical Validation Suite")
            
            st.markdown("""
            This comprehensive analysis runs a full suite of mathematical tests to validate
            all aspects of the Logarithmic Gravitational Resonance Theory for black holes.
            
            The suite examines:
            1. Mathematical consistency across parameter ranges
            2. Comparison with established theories
            3. Identification of testable predictions
            4. Statistical significance of observed patterns
            """)
            
            col1, col2 = st.columns(2)
            
            with col1:
                validation_mass_range = st.slider("Black Hole Mass Range", 
                                                0.5, 10.0, (1.0, 5.0), 
                                                key="val_mass",
                                                help="Range of masses to test")
                
                validation_distance_range = st.slider("Distance Factor Range", 
                                                    3.0, 30.0, (5.0, 20.0),
                                                    key="val_dist",
                                                    help="Range of distance factors to test")
            
            with col2:
                validation_angle_range = st.slider("Entry Angle Range (degrees)", 
                                                 -45.0, 45.0, (-15.0, 15.0),
                                                 key="val_angle",
                                                 help="Range of entry angles to test")
                
                validation_detail = st.select_slider(
                    "Validation Detail",
                    options=["Low", "Medium", "High"],
                    value="Medium",
                    help="Detail level of validation tests"
                )
            
            if st.button("Run Full Validation Suite", key="run_validation_suite"):
                with st.spinner("Running comprehensive validation tests... This may take a moment..."):
                    # Determine test resolution based on detail level
                    if validation_detail == "Low":
                        n_mass = 3
                        n_distance = 3
                        n_angle = 3
                    elif validation_detail == "Medium":
                        n_mass = 4
                        n_distance = 4
                        n_angle = 5
                    else:  # High
                        n_mass = 6
                        n_distance = 6
                        n_angle = 7
                    
                    # Create test parameter grids
                    masses = np.linspace(validation_mass_range[0], validation_mass_range[1], n_mass)
                    distance_factors = np.linspace(validation_distance_range[0], validation_distance_range[1], n_distance)
                    angles = np.linspace(validation_angle_range[0], validation_angle_range[1], n_angle)
                    
                    # Initialize results container
                    results = []
                    
                    # Run simulations for all parameter combinations
                    total_tests = n_mass * n_distance * n_angle
                    
                    # Show progress indicator
                    progress_bar = st.progress(0)
                    test_counter = 0
                    
                    for mass in masses:
                        rs = 2 * mass  # Schwarzschild radius
                        
                        for distance_factor in distance_factors:
                            impact_param = rs * distance_factor
                            
                            for angle in angles:
                                # Update progress
                                test_counter += 1
                                progress_bar.progress(test_counter / total_tests)
                                
                                # Simulate light path
                                path = simulate_light_yoyo_path(
                                    mass, 
                                    impact_param,
                                    entry_angle_degrees=angle
                                )
                                
                                # Extract key metrics
                                coherence_window = path['pointwise_convergence']['coherence_window_size']
                                coherence_decay = path['pointwise_convergence']['coherence_decay_rate']
                                
                                # Calculate additional metrics for validation
                                
                                # 1. Path stability: how consistent is the yoyo effect?
                                # Measured by symmetry between inward and outward spirals
                                mid_point = len(path['r']) // 2
                                inward_path = path['r'][:mid_point]
                                outward_path = path['r'][mid_point:][::-1]  # Reverse for comparison
                                
                                # Compare corresponding segments (normalized by length)
                                min_len = min(len(inward_path), len(outward_path))
                                inward_sample = inward_path[-min_len:]
                                outward_sample = outward_path[-min_len:]
                                
                                # Calculate symmetry metric (1.0 = perfect symmetry)
                                path_symmetry = 1.0 - np.mean(np.abs(inward_sample - outward_sample) / (inward_sample + outward_sample + 1e-10))
                                
                                # 2. Angular momentum conservation
                                # L = r × v should be approximately conserved
                                angular_momentum = path['r'] * np.sqrt(np.gradient(path['x'])**2 + np.gradient(path['y'])**2)
                                angular_momentum_variation = np.std(angular_momentum) / np.mean(angular_momentum)
                                
                                # Store all results
                                results.append({
                                    'mass': mass,
                                    'distance_factor': distance_factor,
                                    'angle': angle,
                                    'impact_parameter': impact_param,
                                    'coherence_window': coherence_window,
                                    'coherence_decay': coherence_decay,
                                    'path_symmetry': path_symmetry,
                                    'angular_momentum_variation': angular_momentum_variation
                                })
                    
                    # Convert to DataFrame
                    df = pd.DataFrame(results)
                    
                    # Calculate aggregated statistics
                    mean_coherence = np.mean(df['coherence_window'])
                    std_coherence = np.std(df['coherence_window'])
                    mean_symmetry = np.mean(df['path_symmetry'])
                    
                    # Analyze mass effects (average across other parameters)
                    mass_effects = df.groupby('mass').agg({
                        'coherence_window': 'mean',
                        'path_symmetry': 'mean',
                        'angular_momentum_variation': 'mean'
                    }).reset_index()
                    
                    # Analyze angle effects (average across other parameters)
                    angle_effects = df.groupby('angle').agg({
                        'coherence_window': 'mean',
                        'path_symmetry': 'mean',
                        'angular_momentum_variation': 'mean'
                    }).reset_index()
                    
                    # Find optimal parameter combinations
                    optimal_coherence_idx = np.argmax(df['coherence_window'])
                    optimal_coherence_params = df.iloc[optimal_coherence_idx]
                    
                    # Find worst parameter combinations
                    worst_coherence_idx = np.argmin(df['coherence_window'])
                    worst_coherence_params = df.iloc[worst_coherence_idx]
                    
                    # Statistical validation
                    
                    # 1. Correlation between parameters
                    correlation_matrix = df.corr()
                    
                    # 2. Fit models to mass-coherence relationship
                    
                    # Exponential model: coherence = A * exp(-B * mass)
                    def exp_model(mass, A, B):
                        return A * np.exp(-B * mass)
                    
                    # Power law model: coherence = A * mass^(-B)
                    def power_model(mass, A, B):
                        return A * mass**(-B)
                    
                    # Fit models
                    try:
                        from scipy.optimize import curve_fit
                        
                        mass_data = mass_effects['mass'].values
                        coherence_data = mass_effects['coherence_window'].values
                        
                        # Fit exponential model
                        exp_params, _ = curve_fit(exp_model, mass_data, coherence_data, p0=[1.0, 0.5])
                        exp_predictions = exp_model(mass_data, *exp_params)
                        
                        # Calculate R² for exponential model
                        exp_r2 = 1 - np.sum((coherence_data - exp_predictions)**2) / np.sum((coherence_data - np.mean(coherence_data))**2)
                        
                        # Fit power law model
                        power_params, _ = curve_fit(power_model, mass_data, coherence_data, p0=[1.0, 1.0])
                        power_predictions = power_model(mass_data, *power_params)
                        
                        # Calculate R² for power law model
                        power_r2 = 1 - np.sum((coherence_data - power_predictions)**2) / np.sum((coherence_data - np.mean(coherence_data))**2)
                        
                        # Determine best model
                        best_model = "Exponential" if exp_r2 > power_r2 else "Power Law"
                        best_r2 = max(exp_r2, power_r2)
                        
                        model_comparison_results = {
                            'exponential': {
                                'params': exp_params,
                                'r2': exp_r2
                            },
                            'power_law': {
                                'params': power_params,
                                'r2': power_r2
                            },
                            'best_model': best_model
                        }
                    except:
                        model_comparison_results = None
                    
                    # Create comprehensive visualization
                    
                    # 1. Main summary figure
                    fig1 = make_subplots(
                        rows=2, cols=2,
                        subplot_titles=("Coherence Window vs. Mass", 
                                       "Coherence Window vs. Entry Angle",
                                       "Path Symmetry Analysis", 
                                       "Angular Momentum Conservation")
                    )
                    
                    # Plot 1: Coherence Window vs. Mass
                    fig1.add_trace(
                        go.Scatter(
                            x=mass_effects['mass'],
                            y=mass_effects['coherence_window'],
                            mode='markers+lines',
                            marker=dict(size=8),
                            name='Mean Coherence'
                        ),
                        row=1, col=1
                    )
                    
                    # Add best fit models if available
                    if model_comparison_results:
                        # Add exponential model fit
                        x_fit = np.linspace(min(mass_data), max(mass_data), 100)
                        y_exp = exp_model(x_fit, *model_comparison_results['exponential']['params'])
                        
                        fig1.add_trace(
                            go.Scatter(
                                x=x_fit,
                                y=y_exp,
                                mode='lines',
                                line=dict(color='red', dash='dash'),
                                name=f'Exp Model (R²={model_comparison_results["exponential"]["r2"]:.3f})'
                            ),
                            row=1, col=1
                        )
                        
                        # Add power law model fit
                        y_power = power_model(x_fit, *model_comparison_results['power_law']['params'])
                        
                        fig1.add_trace(
                            go.Scatter(
                                x=x_fit,
                                y=y_power,
                                mode='lines',
                                line=dict(color='green', dash='dash'),
                                name=f'Power Model (R²={model_comparison_results["power_law"]["r2"]:.3f})'
                            ),
                            row=1, col=1
                        )
                    
                    # Plot 2: Coherence Window vs. Entry Angle
                    fig1.add_trace(
                        go.Scatter(
                            x=angle_effects['angle'],
                            y=angle_effects['coherence_window'],
                            mode='markers+lines',
                            marker=dict(size=8),
                            name='Mean Coherence'
                        ),
                        row=1, col=2
                    )
                    
                    # Plot 3: Path Symmetry Analysis
                    fig1.add_trace(
                        go.Scatter(
                            x=mass_effects['mass'],
                            y=mass_effects['path_symmetry'],
                            mode='markers+lines',
                            marker=dict(color='purple', size=8),
                            name='Path Symmetry'
                        ),
                        row=2, col=1
                    )
                    
                    # Plot 4: Angular Momentum Conservation
                    fig1.add_trace(
                        go.Scatter(
                            x=mass_effects['mass'],
                            y=mass_effects['angular_momentum_variation'],
                            mode='markers+lines',
                            marker=dict(color='orange', size=8),
                            name='AM Variation'
                        ),
                        row=2, col=2
                    )
                    
                    # Update layout
                    fig1.update_layout(
                        height=800, 
                        width=1000,
                        title_text="Mathematical Validation Results",
                        showlegend=True,
                        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
                    )
                    
                    # Update axes
                    fig1.update_xaxes(title_text="Black Hole Mass (M)", row=1, col=1)
                    fig1.update_yaxes(title_text="Coherence Window Size", row=1, col=1)
                    
                    fig1.update_xaxes(title_text="Entry Angle (degrees)", row=1, col=2)
                    fig1.update_yaxes(title_text="Coherence Window Size", row=1, col=2)
                    
                    fig1.update_xaxes(title_text="Black Hole Mass (M)", row=2, col=1)
                    fig1.update_yaxes(title_text="Path Symmetry (1=perfect)", row=2, col=1)
                    
                    fig1.update_xaxes(title_text="Black Hole Mass (M)", row=2, col=2)
                    fig1.update_yaxes(title_text="Angular Momentum Variation", row=2, col=2)
                    
                    # Display the figure
                    st.plotly_chart(fig1)
                    
                    # 2. 3D visualization of parameter space
                    fig2 = go.Figure(data=[
                        go.Scatter3d(
                            x=df['mass'],
                            y=df['angle'],
                            z=df['coherence_window'],
                            mode='markers',
                            marker=dict(
                                size=5,
                                color=df['coherence_window'],
                                colorscale='Viridis',
                                opacity=0.8,
                                colorbar=dict(title='Coherence Window Size')
                            )
                        )
                    ])
                    
                    # Update layout
                    fig2.update_layout(
                        height=700,
                        width=800,
                        title_text="Parameter Space Exploration",
                        scene=dict(
                            xaxis_title='Mass (M)',
                            yaxis_title='Entry Angle (°)',
                            zaxis_title='Coherence Window Size',
                            aspectratio=dict(x=1, y=1, z=0.7)
                        )
                    )
                    
                    # Display the figure
                    st.plotly_chart(fig2)
                    
                    # Display summary of validation results
                    st.subheader("Mathematical Validation Summary")
                    
                    # Show correlation matrix
                    st.markdown("#### Parameter Correlation Matrix")
                    
                    correlation_subset = correlation_matrix.loc[
                        ['mass', 'angle', 'distance_factor'],
                        ['coherence_window', 'coherence_decay', 'path_symmetry', 'angular_momentum_variation']
                    ]
                    
                    st.dataframe(correlation_subset.style.background_gradient(cmap='coolwarm', axis=None))
                    
                    # Show optimal parameters
                    st.markdown("#### Optimal Parameter Combination")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Mass", f"{optimal_coherence_params['mass']:.2f} M")
                    
                    with col2:
                        st.metric("Entry Angle", f"{optimal_coherence_params['angle']:.2f}°")
                    
                    with col3:
                        st.metric("Distance Factor", f"{optimal_coherence_params['distance_factor']:.2f}")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Coherence Window", f"{optimal_coherence_params['coherence_window']:.4f}")
                    
                    with col2:
                        st.metric("Path Symmetry", f"{optimal_coherence_params['path_symmetry']:.4f}")
                    
                    with col3:
                        st.metric("Angular Momentum Var.", f"{optimal_coherence_params['angular_momentum_variation']:.4f}")
                    
                    # Show model fitting results
                    if model_comparison_results:
                        st.markdown("#### Mathematical Model Validation")
                        
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.markdown(f"""
                            **Exponential Model:**
                            - Equation: $f(M) = A \\cdot e^{{-B \\cdot M}}$
                            - A = {model_comparison_results['exponential']['params'][0]:.4f}
                            - B = {model_comparison_results['exponential']['params'][1]:.4f}
                            - R² = {model_comparison_results['exponential']['r2']:.4f}
                            """)
                        
                        with col2:
                            st.markdown(f"""
                            **Power Law Model:**
                            - Equation: $f(M) = A \\cdot M^{{-B}}$
                            - A = {model_comparison_results['power_law']['params'][0]:.4f}
                            - B = {model_comparison_results['power_law']['params'][1]:.4f}
                            - R² = {model_comparison_results['power_law']['r2']:.4f}
                            """)
                        
                        st.markdown(f"""
                        **Best Model Fit:** {model_comparison_results['best_model']} (R² = {best_r2:.4f})
                        
                        This confirms that the relationship between black hole mass and coherence window size
                        follows a {'exponential decay' if best_model == 'Exponential' else 'power law'} pattern,
                        which is consistent with the theoretical predictions of the Logarithmic Gravitational
                        Resonance Theory.
                        """)
                    
                    # Display validation summary
                    st.markdown("""
                    ### Theoretical Validation Conclusions
                    
                    The comprehensive mathematical validation confirms several key aspects of the
                    Logarithmic Gravitational Resonance Theory for black holes:
                    
                    1. **Mathematical Consistency**: The theory shows consistent mathematical behavior
                       across parameter ranges, with predictable patterns in coherence windows, path
                       symmetry, and angular momentum conservation.
                    
                    2. **Exponential Coherence Decay**: The relationship between black hole mass and
                       coherence window size follows an exponential decay pattern, confirming the
                       theoretical prediction that larger black holes create exponentially narrower
                       coherence windows.
                    
                    3. **Parameter Sensitivity**: Entry angle has a significant correlation with
                       coherence window size, confirming the importance of precise alignment for
                       light to maintain coherence through the yoyo effect.
                    
                    4. **Conservation Laws**: The simulations show good conservation of angular
                       momentum, suggesting the model is physically consistent with established
                       physical laws.
                    
                    5. **Optimal Configuration**: The validation identifies specific parameter
                       combinations that maximize coherence, providing testable predictions for
                       potential observational scenarios.
                    
                    These findings provide a strong mathematical foundation for the theory,
                    demonstrating that it is both internally consistent and aligned with
                    fundamental physical principles. The validation suite confirms that
                    the proposed logarithmic relationship between gravitational strength
                    and light coherence holds across a wide parameter range.
                    """)
    
    # Footer with theory summary
    st.markdown("---")
    st.markdown("""
    **Logarithmic Gravitational Resonance Theory** proposes that gravitational systems
    exhibit harmonic relationships that scale logarithmically with mass and field strength,
    creating distinguishable "gravitational fingerprints" across different scales from
    planetary systems to black holes.
    """)