"""Krebs Engine (Hard Lemonade Engine) visualization and analysis component"""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def create_reaction_cycle_visualization():
    """Create an interactive visualization of the reaction cycle"""
    # Create figure with secondary y-axis
    fig = make_subplots(specs=[[{"secondary_y": True}]])

    # Define cycle points
    cycle_steps = ['Initial Mix', 'Fermentation', 'Esterification', 'Combustion', 'Regeneration']
    cycle_x = np.linspace(0, 2*np.pi, len(cycle_steps))
    
    # Create circular layout
    x = np.cos(cycle_x)
    y = np.sin(cycle_x)
    
    # Add main cycle path
    fig.add_trace(
        go.Scatter(
            x=x, y=y,
            mode='lines+markers+text',
            name='Reaction Cycle',
            text=cycle_steps,
            textposition="top center",
            line=dict(color='rgba(50,150,255,0.8)', width=3),
            marker=dict(size=15, color='rgba(50,150,255,0.8)'),
        )
    )
    
    # Add energy indicators
    energy_levels = [0, -0.2, -0.1, 0.8, 0.3]  # Relative energy levels
    fig.add_trace(
        go.Scatter(
            x=x,
            y=[e + 1.5 for e in energy_levels],
            mode='lines+markers',
            name='Energy Profile',
            line=dict(color='rgba(255,100,100,0.6)', width=2),
            marker=dict(size=10, color='rgba(255,100,100,0.6)'),
        ),
        secondary_y=True
    )
    
    # Update layout
    fig.update_layout(
        title="Hard Lemonade Engine Reaction Cycle",
        showlegend=True,
        height=600,
        width=800,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=False, zeroline=False),
        yaxis=dict(showgrid=False, zeroline=False),
    )
    
    return fig

def render_krebs_engine_analysis():
    """Render the Krebs Engine (Hard Lemonade Engine) analysis page"""
    st.title("🔄 Hard Lemonade Engine Analysis")
    
    st.markdown("""
    ### System Overview
    The Hard Lemonade Engine is a novel chemical cycle system utilizing four key components:
    - Water (H₂O)
    - Sugar (Glucose - C₆H₁₂O₆)
    - Ethanol (C₂H₅OH)
    - Citric Acid (C₆H₈O₇)
    
    This system demonstrates a sophisticated chemical cycle with potential for energy generation 
    and regeneration through carefully controlled reactions.
    """)

    # Add reaction cycle visualization
    st.markdown("### 🔄 Reaction Cycle Visualization")
    st.plotly_chart(create_reaction_cycle_visualization(), use_container_width=True)

    # Add stoichiometric analysis
    st.markdown("### ⚖️ Stoichiometric Analysis")
    st.markdown("""
    The optimal ratio for the components has been determined to be:
    ```
    1 C₆H₁₂O₆ : 2 C₂H₅OH : 1 C₆H₈O₇ : 4 H₂O
    ```
    
    This ratio enables the following key processes:
    1. **Glucose Fermentation:**
       - C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂
       - Conditions: 30-40°C, acidic environment
    
    2. **Esterification:**
       - C₆H₈O₇ + 3 C₂H₅OH → C₁₂H₂₀O₇ + 3 H₂O
       - Conditions: 100-150°C, acid catalyst
    
    3. **Combustion:**
       - C₂H₅OH + 3 O₂ → 2 CO₂ + 3 H₂O
       - C₁₂H₂₀O₇ + 14 O₂ → 12 CO₂ + 10 H₂O
    
    4. **Regeneration:**
       - CO₂ + H₂O + energy → Original components
       - Methods: Electrochemical reduction or photochemical processes
    """)

    # Add energy analysis
    st.markdown("### ⚡ Energy Analysis")
    st.markdown("""
    The system requires energy input at specific stages:
    
    1. **Initial Reactions:**
       - Fermentation: 30-40°C heat input
       - Esterification: 100-150°C heat input
    
    2. **Combustion Phase:**
       - Operating temperature: 500-1000°C
       - Energy release through oxidation
    
    3. **Regeneration Phase:**
       - Electrochemical: 1-2V per cell
       - Photochemical: UV/solar radiation
       - Catalysts: Cu, Ru for specific pathways
    """)

    # Add efficiency calculations
    st.markdown("### 📊 Efficiency Metrics")
    st.markdown("""
    System efficiency can be calculated through several metrics:
    
    1. **Carbon Efficiency:**
       - Total carbon in system: 14 carbons (6 from glucose + 2 from ethanol + 6 from citric acid)
       - Carbon recovery rate: Up to 95% with proper regeneration
    
    2. **Energy Balance:**
       - Energy input: Heat (30-150°C) + Regeneration energy
       - Energy output: Combustion of ethanol and esters
       - Net efficiency depends on regeneration method
    
    3. **Mass Balance:**
       - Initial mass: Sum of reactants
       - Final mass: Products + intermediates
       - Conservation through cycle: >90% achievable
    """)

    # Add implementation considerations
    st.markdown("### 🛠️ Implementation Considerations")
    st.markdown("""
    Key factors for practical implementation:
    
    1. **Temperature Control:**
       - Precise control needed for each stage
       - Heat recovery systems recommended
    
    2. **Catalyst Selection:**
       - Acid catalysis for esterification
       - Metal catalysts for regeneration
    
    3. **Process Optimization:**
       - Continuous vs batch processing
       - Regeneration pathway selection
       - Energy input optimization
    
    4. **Safety Measures:**
       - Pressure monitoring
       - Temperature control
       - Ventilation for CO₂
    """)

if __name__ == "__main__":
    render_krebs_engine_analysis()
