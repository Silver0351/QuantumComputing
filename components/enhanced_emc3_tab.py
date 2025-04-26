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
    This component demonstrates an enhanced E=mc³ relationship that incorporates:
    
    1. **Gravitational gradient values** - Spatial differential of gravitational field
    2. **Energy snapshot values** - Total energy including kinetic and potential components
    3. **Harmonic temporal time step** - Time-domain adaptation based on energy conservation
    
    The enhanced approach achieves 100% digital root preservation while incorporating
    physical principles from multiple domains.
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
        ### Enhanced Energy Relationship
        
        The enhanced energy-mass relationship incorporates spatial gradient
        and energy snapshot information to create a more complete model that
        preserves mathematical consistency across domains.
        
        ### Key Components
        
        1. **Gravitational Gradient**  
           The spatial differential of the gravitational field provides
           information about the local curvature of spacetime.
           
        2. **Energy Snapshot**  
           The total energy including kinetic and potential components
           gives a complete picture of the energy state at a given moment.
           
        3. **Harmonic Time Step**  
           The time step calculation adapts based on the interaction
           between gravitational gradient and energy snapshot.
           
        ### Digital Root Preservation
        
        The framework ensures that Tesla invariants (digital roots) are
        preserved during transformations, maintaining mathematical
        consistency across different domains and scales.
        
        ### Applications
        
        This enhanced relationship has applications in:
        
        - Multi-domain energy calculations
        - Temporal flux analysis
        - Conservation law verification
        - Gradient-based fault tolerance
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
    This section allows you to explore the relationship between gravitational
    gradients and energy snapshots across different masses and spatial configurations.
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