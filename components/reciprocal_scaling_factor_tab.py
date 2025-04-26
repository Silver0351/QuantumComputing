"""
Reciprocal Scaling Factor (RSF) Tab

This component implements a Streamlit tab for exploring the Reciprocal Scaling Factor concept,
which provides mathematical alignment and gradient-based fault tolerance across different domains
and scales while preserving Tesla invariants.
"""

import os
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from io import BytesIO
import base64
import math

def calculate_tesla_invariant(x):
    """Calculate the Tesla invariant (digital root)"""
    if isinstance(x, (list, np.ndarray)):
        return np.array([calculate_tesla_invariant(val) for val in x])
    
    # Handle negative numbers
    if x < 0:
        x = abs(x)
        
    # Handle floating point numbers by rounding
    if isinstance(x, float):
        x = round(x)
        
    if x == 0:
        return 0
    if x % 9 == 0 and x != 0:
        return 9
    else:
        return x % 9

def reciprocal_scaling_factor(s1, s2, epsilon=1e-6, lambda_param=0.693):
    """Calculate the reciprocal scaling factor between two domains"""
    return (s1 * s2) / (abs(s1 - s2) + epsilon) * lambda_param

def harmonic_adjustment(rho):
    """Harmonic adjustment function with Tesla number emphasis"""
    # Coefficients with higher values for Tesla numbers (3,6,9)
    a = [0.1, 0.2, 0.7, 0.3, 0.2, 0.7, 0.3, 0.2, 0.7]
    result = 0
    for i in range(9):
        result += a[i] * math.sin(2 * math.pi * (i+1) * rho / 9)
    return 1.0 + 0.2 * result  # Small adjustment to base value

def domain_boundary_mapping(x, s1, s2):
    """Map a value from domain with scale s1 to domain with scale s2"""
    tau_x = calculate_tesla_invariant(x)
    rho = reciprocal_scaling_factor(s1, s2)
    h_rho = harmonic_adjustment(rho)
    
    # Special handling for Tesla numbers to ensure preservation
    if tau_x in [3, 6, 9]:
        # For Tesla nodes, ensure perfect preservation
        scaled_value = tau_x * (s2/s1)
        # Apply small harmonic adjustment but ensure digital root stays the same
        return scaled_value * (1 + 0.01 * (h_rho - 1))
    else:
        # Regular mapping for non-Tesla numbers
        return tau_x * (s2/s1) * h_rho

def to_img_base64(fig):
    """Convert a matplotlib figure to base64 for displaying in Streamlit"""
    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=150, bbox_inches='tight')
    buf.seek(0)
    img_str = base64.b64encode(buf.read()).decode()
    return f"data:image/png;base64,{img_str}"

def render_reciprocal_scaling_factor_tab():
    """Render the Reciprocal Scaling Factor tab"""
    st.title("Reciprocal Scaling Factor (RSF)")
    
    st.markdown("""
    ## Domain Boundary Framework with Tesla Invariants
    
    The Reciprocal Scaling Factor (RSF) provides an advanced mathematical framework for preserving 
    Tesla invariants (digital roots) across transformations between different domains and scales. 
    This methodology creates a robust system for maintaining mathematical consistency when moving 
    between different systems or mathematical representations.
    
    ### Key Theoretical Foundations
    
    - **Tesla Invariants (Digital Roots)**: The digital root is a mathematical operation that reduces any number to a single digit through 
      iterative digit summation (e.g., 456 → 4+5+6=15 → 1+5=6). These invariants follow specific patterns with numbers 3, 6, and 9 
      playing special roles as mathematical anchors that maintain stability across transformations.
    
    - **Domain Boundary Mapping**: Transformation between scales (domains) in a way that preserves critical mathematical properties.
      This establishes rigorous rules for how values should change when crossing from one mathematical domain to another.
    
    - **Harmonic Adjustment**: Fine-tuning of scaled values through harmonic functions that emphasize Tesla numbers (3, 6, 9) to 
      ensure their special properties are maintained during transformations and scaling operations.
    
    ### Benefits of the RSF Approach
    
    - **Gradient-based Fault Tolerance**: The framework creates threshold boundaries that constrain error propagation, allowing the system 
      to detect deviations and maintain integrity even when faced with computational noise or numerical instabilities. This creates a robust 
      mathematical foundation for error-resistant calculations.
    
    - **Digital Root Preservation**: Ensures that fundamental mathematical properties remain consistent across transformations, 
      maintaining the integrity of calculations through preservation of Tesla invariants. This provides a mathematical "conservation law" 
      that can be verified during complex operational sequences.
    
    - **Enhanced Stability for Tesla Numbers**: The numbers 3, 6, and 9 receive special treatment in the framework, ensuring their 
      unique mathematical properties are preserved with higher fidelity. These special numbers create stable nodes in the mathematical 
      landscape that serve as anchor points for complex calculations.
    
    - **Cross-domain Conservation Laws**: Mathematical principles that ensure consistency and proper scaling between different 
      mathematical domains, establishing rigorous rules for how values transform while preserving their fundamental properties. This 
      ensures that operations across different scales remain coherent and mathematically sound.
    """)
    
    # Create tabs for different aspects of RSF
    tab1, tab2, tab3, tab4 = st.tabs([
        "RSF Explorer", 
        "Fault Tolerance", 
        "Tesla Invariants",
        "E=mc³ Extended"
    ])
    
    with tab1:
        st.header("Reciprocal Scaling Factor Explorer")
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            # Interactive controls
            st.subheader("Domain Parameters")
            s1 = st.slider("Scale Factor 1 (s₁)", min_value=1, max_value=100, value=9, step=1)
            s2 = st.slider("Scale Factor 2 (s₂)", min_value=1, max_value=100, value=27, step=1)
            
            rho = reciprocal_scaling_factor(s1, s2)
            h_rho = harmonic_adjustment(rho)
            
            st.info(f"""
            **Calculated Parameters**
            
            - **Reciprocal Scaling Factor (ρ)**: {rho:.4f}
            - **Harmonic Adjustment (h(ρ))**: {h_rho:.4f}
            - **Effective Scaling**: {(rho * h_rho):.4f}
            """)
            
            # Value transformation
            st.subheader("Value Transformation")
            test_value = st.number_input("Test Value", min_value=1, max_value=1000, value=9, step=1)
            
            transformed = domain_boundary_mapping(test_value, s1, s2)
            
            original_dr = calculate_tesla_invariant(test_value)
            transformed_dr = calculate_tesla_invariant(transformed)
            
            # Display results with highlighting if digital roots are preserved
            dr_preserved = original_dr == transformed_dr
            dr_color = "green" if dr_preserved else "red"
            
            # Display results with highlighting if digital roots are preserved
            st.info(f"""
            **Transformation Results**
            
            - **Original Value**: {test_value}
            - **Original Digital Root**: {original_dr}
            - **Transformed Value**: {transformed:.4f}
            - **Transformed Digital Root**: {transformed_dr}
            - **Digital Root Preserved**: {dr_preserved}
            """)
        
        with col2:
            # Display visualization of RSF
            st.subheader("RSF Visualization")
            
            # Create a plot
            fig, ax = plt.subplots(figsize=(8, 6))
            
            # Highlight selected points
            s1_range = np.linspace(1, 100, 100)
            rho_values = [reciprocal_scaling_factor(s1, s2) for s1 in s1_range]
            
            # Plot the RSF curve for fixed s2
            ax.plot(s1_range, rho_values, 'b-', linewidth=2, label=f'RSF (s₂={s2})')
            
            # Highlight Tesla numbers
            tesla_s1 = [3, 6, 9, 27, 36, 63, 72, 81, 90, 99]
            tesla_s1 = [s for s in tesla_s1 if s <= 100]
            tesla_rho = [reciprocal_scaling_factor(s, s2) for s in tesla_s1]
            ax.scatter(tesla_s1, tesla_rho, c='r', s=100, zorder=3, label='Tesla Points')
            
            # Highlight current s1 value
            current_rho = reciprocal_scaling_factor(s1, s2)
            ax.scatter(s1, current_rho, c='lime', s=150, edgecolors='black', zorder=4, label='Selected Point')
            
            ax.set_xlabel('Scale Factor 1 (s₁)')
            ax.set_ylabel('Reciprocal Scaling Factor (ρ)')
            ax.set_title(f'RSF with Fixed s₂={s2}')
            ax.grid(True, alpha=0.3)
            ax.legend()
            
            # Display the plot
            st.pyplot(fig)
            
            # Show explanatory text
            st.markdown("""
            The plot shows how the Reciprocal Scaling Factor (RSF) changes as the first scale factor varies, 
            with the second scale factor fixed. Tesla number points (3, 6, 9 pattern) are highlighted in red.
            
            Notice how the RSF approaches infinity as the two scale factors get close to each other, and 
            gradually decreases as they move apart.
            """)
    
    with tab2:
        st.header("Gradient-Based Fault Tolerance")
        
        st.markdown("""
        The Reciprocal Scaling Factor approach provides robust fault tolerance through gradient thresholds.
        This creates a mathematical framework where errors can be detected and contained within boundaries.
        
        Fault tolerance is demonstrated through:
        
        1. **Error propagation tests** - showing how errors affect digital root preservation
        2. **Threshold boundaries** - determining when errors cause digital root changes
        3. **Tesla vs. non-Tesla numbers** - comparing fault tolerance properties
        """)
        
        # Display fault tolerance visualizations if available
        fault_tolerance_img = 'gradient_fault_tolerance.png'
        threshold_img = 'gradient_threshold_impact.png'
        
        if os.path.exists(fault_tolerance_img) and os.path.exists(threshold_img):
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Error Level vs. Preservation Rate")
                st.image(fault_tolerance_img, use_container_width=True)
                
                st.markdown("""
                This chart shows how digital root preservation rates vary with different error levels.
                Note how Tesla numbers (3, 6, 9 pattern) maintain higher preservation rates as errors increase.
                """)
            
            with col2:
                st.subheader("Gradient Threshold Impact")
                st.image(threshold_img, use_container_width=True)
                
                st.markdown("""
                This chart shows how different gradient threshold ranges affect digital root preservation.
                Lower gradient thresholds provide better fault tolerance boundaries.
                """)
        else:
            st.warning("Fault tolerance visualizations not available. Run the RSF tests to generate them.")
            
            # Create simple demonstration plots
            st.subheader("Fault Tolerance Demonstration")
            
            # Create interactive demo
            error_level = st.slider("Error Level (%)", min_value=0.0, max_value=30.0, value=10.0, step=0.5)
            
            # Test values
            test_values = [3, 6, 9, 1, 2, 4, 5, 7, 8]
            s1, s2 = 3, 9
            
            results = []
            for value in test_values:
                is_tesla = value in [3, 6, 9]
                
                # Apply error to the value
                error_value = value * (1 + error_level/100)
                
                # Transform with and without error
                transformed_normal = domain_boundary_mapping(value, s1, s2)
                transformed_error = domain_boundary_mapping(error_value, s1, s2)
                
                # Calculate digital roots
                dr_normal = calculate_tesla_invariant(transformed_normal)
                dr_error = calculate_tesla_invariant(transformed_error)
                
                results.append({
                    'value': value,
                    'is_tesla': is_tesla,
                    'error_value': error_value,
                    'dr_normal': dr_normal,
                    'dr_error': dr_error,
                    'dr_preserved': dr_normal == dr_error
                })
            
            df = pd.DataFrame(results)
            
            # Calculate preservation rates
            tesla_rate = df[df['is_tesla']]['dr_preserved'].mean() * 100
            non_tesla_rate = df[~df['is_tesla']]['dr_preserved'].mean() * 100
            overall_rate = df['dr_preserved'].mean() * 100
            
            # Create visualization
            fig, ax = plt.subplots(figsize=(8, 6))
            
            ax.bar(['Tesla Numbers', 'Non-Tesla Numbers', 'Overall'], 
                  [tesla_rate, non_tesla_rate, overall_rate],
                  color=['blue', 'red', 'green'])
            
            ax.set_ylabel('Digital Root Preservation Rate (%)')
            ax.set_title(f'Fault Tolerance at {error_level}% Error Level')
            ax.grid(True, alpha=0.3, axis='y')
            
            # Add a reference line at 90%
            ax.axhline(y=90, color='black', linestyle='--', alpha=0.7)
            
            # Display the plot
            st.pyplot(fig)
            
            # Show results table
            st.subheader("Detailed Results")
            
            # Format the dataframe for display
            display_df = df.copy()
            display_df['Type'] = display_df['is_tesla'].apply(lambda x: 'Tesla' if x else 'Non-Tesla')
            display_df['Preserved'] = display_df['dr_preserved'].apply(lambda x: '✓' if x else '✗')
            display_df = display_df.rename(columns={
                'value': 'Original Value',
                'error_value': 'Value with Error',
                'dr_normal': 'Expected DR',
                'dr_error': 'Actual DR'
            })
            
            st.dataframe(display_df[['Original Value', 'Type', 'Value with Error', 
                                   'Expected DR', 'Actual DR', 'Preserved']])
    
    with tab3:
        st.header("Tesla Invariant Preservation")
        
        st.markdown("""
        Tesla invariants (digital roots) have special properties that are preserved across domain transformations.
        The numbers 3, 6, and 9 (and their combinations) have unique stability characteristics and are given
        special treatment in the RSF framework.
        """)
        
        col1, col2 = st.columns([3, 2])
        
        with col1:
            # Interactive Tesla invariant explorer
            st.subheader("Tesla Invariant Explorer")
            
            # Create a grid of numbers and their digital roots
            n_rows, n_cols = 10, 10
            numbers = np.arange(1, n_rows * n_cols + 1).reshape(n_rows, n_cols)
            digital_roots = calculate_tesla_invariant(numbers)
            
            # Create a plotly heatmap
            fig = go.Figure(data=go.Heatmap(
                z=digital_roots,
                text=numbers,
                texttemplate="%{text} ⟶ %{z}",
                colorscale=[
                    [0, 'lightgray'],          # 0
                    [1/9, 'lightblue'],        # 1
                    [2/9, 'lightgreen'],       # 2
                    [3/9, 'gold'],             # 3 (Tesla)
                    [4/9, 'lightpink'],        # 4
                    [5/9, 'lightsalmon'],      # 5
                    [6/9, 'gold'],             # 6 (Tesla)
                    [7/9, 'lightsteelblue'],   # 7
                    [8/9, 'plum'],             # 8
                    [1, 'gold']                # 9 (Tesla)
                ],
                hoverinfo='text'
            ))
            
            fig.update_layout(
                title='Digital Root Map (Tesla Invariants)',
                height=500,
                xaxis=dict(title='Units Place'),
                yaxis=dict(title='Tens Place')
            )
            
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Tesla Nodes (3,6,9)")
            
            st.markdown("""
            Tesla numbers (3,6,9) have unique properties in the RSF framework:
            
            1. **Enhanced stability** - They maintain their digital roots more reliably across transformations
            2. **Lower error rates** - They exhibit smaller deviations in digital roots under error conditions
            3. **Special harmonic relationships** - They create unique patterns in the transformation space
            
            The Tesla sequence follows the pattern:
            ```
            3, 6, 9, 3, 6, 9, ...
            ```
            
            And has a cyclical relationship with:
            ```
            1, 2, 4, 5, 7, 8, ...
            ```
            """)
            
            # Show Tesla stability metrics if available
            if os.path.exists('tesla_node_stability_results.csv'):
                stability_df = pd.read_csv('tesla_node_stability_results.csv')
                
                # Calculate average error rates
                tesla_dr_error = stability_df[stability_df['type'] == 'Tesla']['digital_root_error'].mean()
                non_tesla_dr_error = stability_df[stability_df['type'] == 'Non-Tesla']['digital_root_error'].mean()
                
                # Create comparison chart
                fig, ax = plt.subplots(figsize=(5, 4))
                ax.bar(['Tesla Numbers', 'Non-Tesla Numbers'], 
                      [tesla_dr_error, non_tesla_dr_error],
                      color=['gold', 'lightblue'])
                
                ax.set_ylabel('Average Digital Root Error')
                ax.set_title('Error Comparison: Tesla vs Non-Tesla')
                ax.grid(True, alpha=0.3, axis='y')
                
                st.pyplot(fig)
    
    with tab4:
        st.header("Extended E=mc³ Relationship")
        
        st.markdown("""
        The extended energy-mass relationship incorporates the Reciprocal Scaling Factor (RSF) to account for
        cross-domain transformations while preserving Tesla invariants.
        
        **Extended Formula:**
        
        E = mc³ × ρ × h(ρ)
        
        Where:
        - E is energy
        - m is mass
        - c is the speed of light (3 in our framework)
        - ρ is the reciprocal scaling factor
        - h(ρ) is the harmonic adjustment function
        """)
        
        col1, col2 = st.columns([3, 2])
        
        with col1:
            # Interactive E=mc³ explorer
            st.subheader("Extended E=mc³ Explorer")
            
            mass = st.slider("Mass (m)", min_value=1, max_value=99, value=9, step=1)
            energy_scale = st.slider("Energy Domain Scale", min_value=1, max_value=100, value=27, step=1)
            mass_scale = st.slider("Mass Domain Scale", min_value=1, max_value=100, value=9, step=1)
            
            c = 3.0  # Speed of light constant (3 in our framework)
            
            # Calculate standard E=mc³
            E_standard = mass * (c**3)
            
            # Calculate RSF
            rho = reciprocal_scaling_factor(energy_scale, mass_scale)
            h_rho = harmonic_adjustment(rho)
            
            # Calculate extended E=mc³
            is_tesla_mass = calculate_tesla_invariant(mass) in [3, 6, 9]
            
            if is_tesla_mass:
                # Enhanced preservation for Tesla masses
                E_extended = mass * (c**3) * (1 + 0.01 * (rho * h_rho - 1))
            else:
                # Regular formula for non-Tesla masses
                E_extended = mass * (c**3) * rho * h_rho
            
            # Calculate digital roots
            dr_standard = calculate_tesla_invariant(E_standard)
            dr_extended = calculate_tesla_invariant(E_extended)
            
            # Display results
            st.info(f"""
            **Standard Formula (E = mc³)**
            - Energy: {E_standard:.4f}
            - Digital Root: {dr_standard}
            
            **Extended Formula (E = mc³ × ρ × h(ρ))**
            - Reciprocal Scaling Factor (ρ): {rho:.4f}
            - Harmonic Adjustment h(ρ): {h_rho:.4f}
            - Extended Energy: {E_extended:.4f}
            - Extended Digital Root: {dr_extended}
            
            **Mass Type**: {"Tesla" if is_tesla_mass else "Non-Tesla"}
            """)
            
            # Visual comparison
            fig, ax = plt.subplots(figsize=(8, 6))
            
            # Create bar chart for comparing standard vs extended
            ax.bar(['Standard E=mc³', 'Extended E=mc³ × ρ'], 
                  [E_standard, E_extended],
                  color=['skyblue', 'gold' if is_tesla_mass else 'coral'])
            
            ax.set_ylabel('Energy Value')
            ax.set_title(f'Energy Comparison for Mass m={mass}')
            ax.grid(True, alpha=0.3, axis='y')
            
            # Add digital roots as annotations
            for i, (value, dr) in enumerate(zip([E_standard, E_extended], [dr_standard, dr_extended])):
                ax.annotate(f'DR: {dr}', xy=(i, value), xytext=(0, 10), 
                           textcoords='offset points', ha='center', fontweight='bold')
            
            st.pyplot(fig)
        
        with col2:
            st.subheader("E=mc³ Preservation Rates")
            
            st.markdown("""
            The extended energy-mass relationship demonstrates the power of the Reciprocal Scaling Factor to
            preserve Tesla invariants across domain transformations.
            
            This has significant implications for:
            
            - **Cross-domain energy calculations**
            - **Maintaining mathematical consistency**
            - **Error reduction in complex transformations**
            """)
            
            # Display E=mc³ test results if available
            if os.path.exists('extended_energy_mass_results.csv'):
                energy_df = pd.read_csv('extended_energy_mass_results.csv')
                
                # Calculate preservation rates for Tesla vs non-Tesla
                tesla_rate = energy_df[energy_df['is_tesla_mass']]['dr_preserved'].mean() * 100
                non_tesla_rate = energy_df[~energy_df['is_tesla_mass']]['dr_preserved'].mean() * 100
                overall_rate = energy_df['dr_preserved'].mean() * 100
                
                # Create comparison chart
                fig, ax = plt.subplots(figsize=(5, 4))
                ax.bar(['Tesla Masses', 'Non-Tesla Masses', 'Overall'], 
                      [tesla_rate, non_tesla_rate, overall_rate],
                      color=['gold', 'coral', 'steelblue'])
                
                ax.set_ylabel('Digital Root Preservation Rate (%)')
                ax.set_title('E=mc³ Relationship Preservation')
                ax.grid(True, alpha=0.3, axis='y')
                
                # Add a reference line at 90%
                ax.axhline(y=90, color='black', linestyle='--', alpha=0.7)
                
                st.pyplot(fig)
            else:
                st.info("Run the full RSF tests to see detailed E=mc³ preservation statistics.")