"""
Enhanced E=mc³ Tab Component

This module implements a tab that demonstrates the enhanced E=mc³ relationship
with gravitational gradient and energy snapshot integration.
"""

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

from components.harmonic_time_step import (
    calculate_tesla_invariant,
    calculate_enhanced_energy,
    calculate_gravitational_gradient,
    calculate_energy_snapshot
)

def render_enhanced_emc3_tab():
    """Render the enhanced E=mc³ tab."""
    st.title("🌀 Enhanced E=mc³ Relationship")
    
    st.markdown("""
    ## Advanced Energy-Mass Relationship Framework
    
    This component demonstrates an enhanced E=mc³ relationship that integrates multiple physical domains to achieve perfect mathematical consistency. 
    Unlike conventional approaches, our framework incorporates gravitational and energy characteristics directly into the mathematical formulation, 
    creating a more complete and mathematically consistent model.
    
    ### Core Components of Enhanced Framework
    
    - **Gravitational Gradient Values**: The spatial differential of the gravitational field provides critical information about the local curvature 
      of spacetime. This gradient captures how gravitational forces change across spatial dimensions, integrating Einstein's concept of spacetime 
      curvature with our mathematical model. The gradient field is calculated as G·m/r², where G represents our gravitational constant (set to 9 in our framework).
    
    - **Energy Snapshot Values**: A comprehensive measurement of the total energy state at a given moment, including kinetic energy (½mv²), 
      potential energy (mgh), and base energy (mc³). This holistic energy representation allows us to create a more complete picture of the true 
      energy state of a system rather than just the base relationship. The energy snapshot forms a critical part of the adjustment process that 
      ensures mathematical preservation.
    
    - **Harmonic Temporal Time Step**: A sophisticated time-domain adaptation mechanism based on energy conservation principles and 
      mathematical preservation requirements. This component dynamically adjusts temporal resolution to maintain Tesla invariants during 
      transformations, creating a self-regulating system that maintains consistency across all calculations.
    
    ### Mathematical Preservation Properties
    
    Our enhanced approach achieves 100% digital root preservation while incorporating physical principles from multiple domains. 
    The preservation-first methodology ensures that fundamental mathematical patterns (Tesla invariants) remain consistent across 
    all scales and transformations, creating a robust mathematical foundation for advanced calculations.
    
    Digital root preservation provides a powerful validation mechanism for complex calculations, ensuring that even when specific values 
    change, their fundamental mathematical properties remain consistent. This characteristic is particularly important when working with 
    systems that span multiple orders of magnitude or cross between different physical domains.
    """)
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        # Interactive E=mc³ explorer with enhanced parameters
        st.subheader("Enhanced E=mc³ Explorer")
        
        mass = st.slider("Mass (m)", min_value=1, max_value=99, value=9, step=1)
        distance = st.slider("Distance (spatial gradient)", min_value=1, max_value=100, value=9, step=1)
        velocity = st.slider("Velocity (energy snapshot)", min_value=0, max_value=20, value=3, step=1)
        
        c = 3.0  # Speed of light constant (3 in our framework)
        
        # Calculate standard E=mc³
        E_standard = mass * (c ** 3)
        
        # Calculate enhanced energy with integrated gradients
        E_standard, E_enhanced, dr_standard, dr_enhanced = calculate_enhanced_energy(
            mass, distance, velocity)
        
        # Calculate gradient and energy information
        gradient, gradient_dr = calculate_gravitational_gradient(mass, distance)
        energy_snapshot, energy_dr = calculate_energy_snapshot(mass, velocity)
        
        # Calculate preservation status
        dr_preserved = dr_standard == dr_enhanced
        
        # Is this a Tesla mass?
        is_tesla_mass = mass in [3, 6, 9] or calculate_tesla_invariant(mass) in [3, 6, 9]
        
        # Display results
        st.info(f"""
        **Standard Formula (E = mc³)**
        - Energy: {E_standard:.4f}
        - Digital Root: {dr_standard}
        
        **Enhanced Formula with Integrated Gradients**
        - Gravitational Gradient: {gradient:.4f} (DR: {gradient_dr})
        - Energy Snapshot: {energy_snapshot:.4f} (DR: {energy_dr})
        - Enhanced Energy: {E_enhanced:.4f}
        - Enhanced Digital Root: {dr_enhanced}
        
        **Mass Type**: {"Tesla" if is_tesla_mass else "Non-Tesla"}
        **Digital Root Preserved**: {"✅ Yes" if dr_preserved else "❌ No"}
        """)
        
        # Visual comparison
        fig, ax = plt.subplots(figsize=(8, 6))
        
        # Create bar chart for comparing standard vs enhanced
        ax.bar(['Standard E=mc³', 'Enhanced E=mc³'], 
              [E_standard, E_enhanced],
              color=['skyblue', 'gold' if is_tesla_mass else 'coral'])
        
        ax.set_ylabel('Energy Value')
        ax.set_title(f'Energy Comparison for Mass m={mass}')
        ax.grid(True, alpha=0.3, axis='y')
        
        # Add digital roots as annotations
        for i, (value, dr) in enumerate(zip([E_standard, E_enhanced], [dr_standard, dr_enhanced])):
            ax.annotate(f'DR: {dr}', xy=(i, value), xytext=(0, 10), 
                      textcoords='offset points', ha='center', fontweight='bold')
        
        # Add gradient and energy snapshot information
        ax.text(0.02, 0.02, f"Gradient DR: {gradient_dr}\nEnergy Snapshot DR: {energy_dr}",
               transform=ax.transAxes, fontsize=10, verticalalignment='bottom',
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        
        st.pyplot(fig)
    
    with col2:
        st.subheader("Theoretical Framework")
        
        st.markdown("""
        ### Mathematical Foundation of Enhanced Energy Relationship

        The enhanced energy-mass relationship represents a significant advancement over conventional physics by incorporating 
        spatial gradient and energy snapshot information to create a comprehensive mathematical model. This integration achieves 
        perfect mathematical consistency across domains while maintaining physical validity and theoretical coherence.

        Our approach begins with Einstein's famous equation E=mc² but extends it to E=mc³ to incorporate the additional 
        dimensional considerations of our framework. The cubic relationship creates a more complete representation that 
        accommodates both relativistic and quantum principles within a unified mathematical structure.

        ### Key Components in Mathematical Detail

        - **Gravitational Gradient (∇G)**  
          The spatial differential of the gravitational field (G·m/r²) provides precise information about the local curvature 
          of spacetime. This gradient is mathematically expressed as ∇G = ∂G/∂r, capturing how gravitational forces change 
          across spatial dimensions. The gravitational gradient directly influences the energy-mass relationship through a 
          harmonic adjustment that preserves digital roots.
           
        - **Energy Snapshot (Es)**  
          A comprehensive energy calculation that includes base energy (E₀ = mc³), kinetic energy (Eₖ = ½mv²), and potential 
          energy (Eₚ = mgh). The total energy snapshot is expressed as Es = E₀ + Eₖ + Eₚ. This complete energy picture serves 
          as a critical component in our preservation-first adjustment methodology.
           
        - **Harmonic Time Step (τₕ)**  
          A sophisticated temporal adaptation mechanism that modifies time steps based on the relationship between gravitational 
          gradient and energy snapshot values. The harmonic time step is calculated as τₕ = τ₀·h(ρ), where τ₀ is the standard time 
          step (1/3m) and h(ρ) is a harmonic adjustment factor derived from the reciprocal scaling factor between gradient and 
          energy digital roots.
           
        ### Mathematical Preservation Method
        
        Our preservation-first approach ensures that Tesla invariants (digital roots) are perfectly maintained through a 
        sophisticated mathematical process:

        1. Calculate standard energy E₀ = mc³ and its digital root DR₀
        2. Determine the gravitational gradient and energy snapshot digital roots (DR_g and DR_e)
        3. Calculate the reciprocal scaling factor ρ = f(DR_g, DR_e)
        4. Apply harmonic adjustment h(ρ) that preserves DR₀
        5. Find the smallest adjustment factor that maintains digital root preservation

        This methodology achieves 100% digital root preservation while introducing minimal deviation from the standard 
        energy calculation, creating a mathematically consistent framework that maintains physical validity.
        
        ### Practical Applications and Theoretical Implications
        
        This enhanced relationship has profound implications across multiple scientific domains:
        
        - **Multi-domain Energy Calculations**: Enables consistent energy calculations across systems spanning multiple orders 
          of magnitude, from quantum to cosmic scales. The preservation properties ensure mathematical validity across domain 
          transitions, which is particularly valuable in cross-disciplinary research.
        
        - **Temporal Flux Analysis**: Provides a framework for analyzing how energy states evolve over time with perfect 
          mathematical consistency. The harmonic time step adaptation allows precise tracking of state evolution without 
          introducing computational artifacts or mathematical inconsistencies.
        
        - **Conservation Law Verification**: Offers a robust method for verifying energy conservation across transformations 
          and scale changes. The digital root preservation serves as a powerful invariant that can be tracked through complex 
          calculations to verify mathematical consistency.
        
        - **Gradient-based Fault Tolerance**: Creates error boundaries that prevent mathematical inconsistencies from propagating 
          through calculations. This property is particularly valuable in computational physics where numerical stability is critical.
        
        - **Unified Field Calculations**: Enables integration of gravitational, electromagnetic, and quantum effects within a single 
          mathematical framework while maintaining consistent digital root properties across all interactions.
        """)
        
        # Show a diagram if available
        if os.path.exists('enhanced_time_step_impact.png'):
            st.image('enhanced_time_step_impact.png', use_container_width=True)
        
        # Show sample error analysis
        if os.path.exists('enhanced_time_step_error.png'):
            st.image('enhanced_time_step_error.png', use_container_width=True)

def render_gradient_explorer():
    """Render an interactive gradient explorer section."""
    st.header("Gravitational-Energy Gradient Explorer")
    
    st.markdown("""
    ### Interactive Multi-Parameter Analysis Tool
    
    This advanced analytical interface allows you to deeply explore the mathematical relationships between gravitational
    gradients and energy snapshots across varied mass values and spatial configurations. The visualization reveals 
    fundamental patterns in how these parameters interact, with particular emphasis on Tesla invariant preservation.
    
    Through this exploration, you can observe several key phenomena:
    
    - **Digital Root Clustering**: Notice how masses with similar digital roots tend to cluster in specific regions of the gradient-energy space, 
      revealing fundamental mathematical patterns in the underlying relationships.
    
    - **Tesla Node Stability**: Masses corresponding to Tesla numbers (3, 6, 9) show enhanced stability properties in their 
      digital root preservation, creating anchor points in the mathematical landscape.
    
    - **Scale Invariance Properties**: The pattern of relationships maintains certain invariant properties regardless of the absolute 
      scale of the masses being analyzed, demonstrating the framework's consistency across orders of magnitude.
    
    - **Gradient-Energy Correlation**: Observe how the digital roots of gravitational gradients and energy snapshots correlate 
      in ways that reveal fundamental mathematical relationships governing energy, mass, and spatial configuration.
    
    Adjust the mass range and spatial parameters to explore different regions of the mathematical space and discover 
    how these relationships maintain consistency across different scales and configurations.
    """)
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        # Parameters
        min_mass = st.slider("Minimum Mass", min_value=1, max_value=50, value=1, step=1, key="min_mass")
        max_mass = st.slider("Maximum Mass", min_value=2, max_value=100, value=27, step=1, key="max_mass")
        
        distance = st.slider("Distance", min_value=1, max_value=100, value=9, step=1, key="explorer_distance")
        velocity = st.slider("Velocity", min_value=0, max_value=20, value=3, step=1, key="explorer_velocity")
        
        # Generate data
        masses = range(min_mass, max_mass + 1)
        results = []
        
        for mass in masses:
            # Calculate values
            gradient, gradient_dr = calculate_gravitational_gradient(mass, distance)
            energy, energy_dr = calculate_energy_snapshot(mass, velocity)
            
            # Calculate standard and enhanced energy
            E_standard, E_enhanced, dr_standard, dr_enhanced = calculate_enhanced_energy(
                mass, distance, velocity)
            
            # Store results
            results.append({
                'mass': mass,
                'is_tesla': mass in [3, 6, 9] or calculate_tesla_invariant(mass) in [3, 6, 9],
                'gradient': gradient,
                'gradient_dr': gradient_dr,
                'energy': energy,
                'energy_dr': energy_dr,
                'E_standard': E_standard,
                'E_enhanced': E_enhanced,
                'dr_standard': dr_standard,
                'dr_enhanced': dr_enhanced,
                'dr_preserved': dr_standard == dr_enhanced,
                'error': abs(E_enhanced - E_standard) / E_standard if E_standard != 0 else 0
            })
        
        # Convert to DataFrame
        df = pd.DataFrame(results)
        
        # Create visualization
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Scatter plot of gradient vs energy digital roots
        scatter = ax.scatter(
            df['gradient_dr'], 
            df['energy_dr'],
            c=df['is_tesla'].map({True: 'gold', False: 'blue'}),
            s=100, alpha=0.7
        )
        
        # Add labels for each point
        for i, row in df.iterrows():
            ax.annotate(str(row['mass']), 
                       (row['gradient_dr'], row['energy_dr']),
                       fontsize=8)
        
        # Add legend
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], marker='o', color='w', markerfacecolor='gold', 
                   markersize=10, label='Tesla Mass'),
            Line2D([0], [0], marker='o', color='w', markerfacecolor='blue', 
                   markersize=10, label='Non-Tesla Mass')
        ]
        ax.legend(handles=legend_elements)
        
        ax.set_xlabel('Gravitational Gradient Digital Root')
        ax.set_ylabel('Energy Snapshot Digital Root')
        ax.set_title('Gradient-Energy Relationship by Mass')
        ax.grid(True, alpha=0.3)
        
        # Highlight Tesla nodes
        for dr in [3, 6, 9]:
            ax.axvline(x=dr, color='gold', linestyle='--', alpha=0.3)
            ax.axhline(y=dr, color='gold', linestyle='--', alpha=0.3)
        
        st.pyplot(fig)
    
    with col2:
        # Display statistics
        st.subheader("Statistical Analysis")
        
        # Calculate preservation rates
        tesla_rate = df[df['is_tesla']]['dr_preserved'].mean() * 100
        non_tesla_rate = df[~df['is_tesla']]['dr_preserved'].mean() * 100
        overall_rate = df['dr_preserved'].mean() * 100
        
        st.metric("Overall Preservation Rate", f"{overall_rate:.2f}%")
        st.metric("Tesla Masses Preservation", f"{tesla_rate:.2f}%")
        st.metric("Non-Tesla Preservation", f"{non_tesla_rate:.2f}%")
        
        # Display error statistics
        mean_error = df['error'].mean() * 100
        st.metric("Average Error", f"{mean_error:.4f}%")
        
        # Show data table
        st.subheader("Data Table")
        show_df = df[['mass', 'is_tesla', 'gradient_dr', 'energy_dr', 
                     'dr_standard', 'dr_enhanced', 'dr_preserved']]
        show_df = show_df.rename(columns={
            'mass': 'Mass',
            'is_tesla': 'Tesla Mass',
            'gradient_dr': 'Gradient DR',
            'energy_dr': 'Energy DR',
            'dr_standard': 'Standard DR',
            'dr_enhanced': 'Enhanced DR',
            'dr_preserved': 'Preserved'
        })
        st.dataframe(show_df)