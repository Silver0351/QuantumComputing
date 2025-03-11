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
    cycle_steps = ['Initial Mix', 'Air Intake', 'Fermentation', 'Esterification', 'Combustion', 'Regeneration']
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
    energy_levels = [0, 0.1, -0.2, -0.1, 0.8, 0.3]  # Relative energy levels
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
    The Hard Lemonade Engine represents an innovative chemical cycle system utilizing four key components 
    in conjunction with atmospheric oxygen from an integrated air intake system:

    1. **Water (H₂O)**: Functions as both a reactant and solvent in the system, participating in 
    multiple stages of the reaction cycle including hydrolysis and steam generation. The water 
    component is crucial for maintaining proper concentration balances and facilitating heat transfer 
    throughout the system.

    2. **Sugar (Glucose - C₆H₁₂O₆)**: Serves as a primary energy storage molecule that undergoes 
    fermentation to produce ethanol and carbon dioxide. The glucose molecule's high energy content 
    makes it an ideal starting point for our reaction cascade, providing both fuel and structural 
    precursors for other reactions.

    3. **Ethanol (C₂H₅OH)**: Acts as both a product of glucose fermentation and a reactive 
    intermediate, participating in esterification reactions with citric acid. The ethanol component 
    provides a combustible fuel source while also serving as a chemical building block for more 
    complex reactions.

    4. **Citric Acid (C₆H₈O₇)**: Functions as both a catalyst and reactant, forming esters with 
    ethanol while also providing pH control for various reaction stages. The citric acid component 
    helps optimize reaction conditions and creates additional combustible compounds through 
    esterification.

    5. **Air Intake System**: A crucial addition to the engine design that provides:
       - Oxygen supply for combustion reactions
       - Temperature regulation through air flow control
       - Pressure balancing across reaction chambers
       - Removal of excess reaction products
       - Enhancement of mixing and turbulence for better reaction efficiency
    """)

    # Add reaction cycle visualization
    st.markdown("### 🔄 Reaction Cycle Visualization")
    st.plotly_chart(create_reaction_cycle_visualization(), use_container_width=True)

    # Add stoichiometric analysis
    st.markdown("### ⚖️ Stoichiometric Analysis")
    st.markdown("""
    The optimal ratio for the components has been determined through careful analysis of reaction 
    kinetics and thermodynamics. The current specifications are:

    ```
    1 C₆H₁₂O₆ : 2 C₂H₅OH : 1 C₆H₈O₇ : 4 H₂O + O₂ (from air intake)
    ```

    This ratio enables the following key processes:

    1. **Glucose Fermentation:**
       - Chemical equation: C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂
       - Operating conditions: Temperature maintained at 30-40°C
       - pH control through citric acid buffer system
       - Anaerobic process requiring minimal oxygen

    2. **Esterification Process:**
       - Reaction: C₆H₈O₇ + 3 C₂H₅OH → C₁₂H₂₀O₇ + 3 H₂O
       - Temperature range: 100-150°C for optimal yield
       - Catalyzed by excess citric acid
       - Water removal through integrated air flow system

    3. **Combustion Phase:**
       - Primary reaction: C₂H₅OH + 3 O₂ → 2 CO₂ + 3 H₂O
       - Secondary reaction: C₁₂H₂₀O₇ + 14 O₂ → 12 CO₂ + 10 H₂O
       - Oxygen supplied through air intake system
       - Temperature controlled through air flow rate

    4. **Regeneration Process:**
       - CO₂ + H₂O + energy → Original components
       - Multiple pathways including:
         * Electrochemical reduction
         * Photochemical processes
         * Catalytic conversion cycles
    """)

    # Add energy analysis
    st.markdown("### ⚡ Energy Analysis")
    st.markdown("""
    The system requires precise energy management at various stages:

    1. **Initial Reaction Phase:**
       - Fermentation requires 30-40°C constant temperature
       - Heat management through air cooling system
       - Energy input monitored and regulated
       - Thermal efficiency optimization through heat exchangers

    2. **Esterification Stage:**
       - Operating temperature: 100-150°C maintained steady
       - Heat distribution through integrated cooling circuits
       - Energy recovery from exothermic reactions
       - Air flow regulation for temperature control

    3. **Combustion Operations:**
       - Peak temperature range: 500-1000°C
       - Energy release through controlled oxidation
       - Air-fuel ratio optimization
       - Thermal energy capture and utilization

    4. **Regeneration Requirements:**
       - Electrochemical processes: 1-2V per cell
       - Photochemical reactions: UV/solar radiation utilization
       - Catalyst optimization for energy efficiency
       - Heat recovery and redistribution
    """)

    # Add implementation considerations
    st.markdown("### 🛠️ Implementation Considerations")
    st.markdown("""
    Critical factors for practical implementation include:

    1. **Temperature Management:**
       - Precise thermal control across all reaction stages
       - Integration of heat exchange systems
       - Utilization of air cooling when needed
       - Temperature gradient optimization

    2. **Catalyst Optimization:**
       - Acid catalysis for esterification reactions
       - Metal catalysts for regeneration processes
       - Catalyst lifetime and regeneration protocols
       - Activity and selectivity enhancement

    3. **Process Control:**
       - Continuous vs batch processing evaluation
       - Regeneration pathway selection criteria
       - Energy input optimization strategies
       - Air flow rate modulation

    4. **Safety Protocols:**
       - Pressure monitoring systems
       - Temperature control safeguards
       - Ventilation requirements for CO₂ management
       - Emergency shutdown procedures

    5. **Air Intake System Design:**
       - Flow rate control mechanisms
       - Filtration and purification systems
       - Pressure balancing equipment
       - Temperature regulation capabilities
       - Humidity control measures
    """)

if __name__ == "__main__":
    render_krebs_engine_analysis()