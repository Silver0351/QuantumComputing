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

def create_spacecraft_integration_diagram():
    """Create visualization of spacecraft integration system"""
    fig = go.Figure()

    # Define spacecraft components
    components = [
        {'name': 'Cabin Air', 'x': 0, 'y': 0, 'z': 0},
        {'name': 'Filtration System', 'x': 1, 'y': 0, 'z': 0},
        {'name': 'Engine Intake', 'x': 2, 'y': 0, 'z': 0},
        {'name': 'Reaction Chamber', 'x': 2, 'y': 1, 'z': 0},
        {'name': 'Output Processing', 'x': 1, 'y': 1, 'z': 0},
        {'name': 'Air Recycling', 'x': 0, 'y': 1, 'z': 0}
    ]

    # Create nodes
    x = [c['x'] for c in components]
    y = [c['y'] for c in components]
    z = [c['z'] for c in components]
    labels = [c['name'] for c in components]

    # Add nodes
    fig.add_trace(go.Scatter3d(
        x=x, y=y, z=z,
        mode='markers+text',
        text=labels,
        textposition="top center",
        marker=dict(
            size=20,
            color=['rgba(50,150,255,0.8)'] * len(components)
        )
    ))

    # Add connecting lines for the cycle
    edges = [(0,1), (1,2), (2,3), (3,4), (4,5), (5,0)]
    for edge in edges:
        fig.add_trace(go.Scatter3d(
            x=[x[edge[0]], x[edge[1]]],
            y=[y[edge[0]], y[edge[1]]],
            z=[z[edge[0]], z[edge[1]]],
            mode='lines',
            line=dict(color='rgba(100,100,100,0.8)', width=5)
        ))

    # Update layout
    fig.update_layout(
        title="Spacecraft Integration System",
        scene=dict(
            xaxis_title="",
            yaxis_title="",
            zaxis_title="",
            camera=dict(
                up=dict(x=0, y=0, z=1),
                center=dict(x=0, y=0, z=0),
                eye=dict(x=2.5, y=2.5, z=2.5)
            )
        ),
        showlegend=False,
        height=600
    )

    return fig

def create_energy_flow_diagram():
    """Create a Sankey diagram showing energy flow through the system with efficiency metrics"""
    # Define nodes with efficiency metrics
    nodes = {
        "Air Intake": {"efficiency": "95%", "throughput": "1.0 kW"},
        "Filtration": {"efficiency": "92%", "throughput": "0.95 kW"},
        "Reaction Chamber": {"efficiency": "85%", "throughput": "0.87 kW"},
        "Heat Exchange": {"efficiency": "78%", "throughput": "0.74 kW"},
        "Power Generation": {"efficiency": "65%", "throughput": "0.58 kW"},
        "Cabin Air": {"efficiency": "90%", "throughput": "0.52 kW"},
        "Waste Heat": {"efficiency": "N/A", "recovery": "25%"}
    }

    fig = go.Figure(data=[go.Sankey(
        node = dict(
            pad = 15,
            thickness = 20,
            line = dict(color = "black", width = 0.5),
            label = [f"{name}<br>{data['efficiency']}<br>{data['throughput']}" 
                    if 'throughput' in data else f"{name}<br>Recovery: {data['recovery']}"
                    for name, data in nodes.items()],
            color = ["rgba(31, 119, 180, 0.8)",  # Blue
                    "rgba(255, 127, 14, 0.8)",   # Orange
                    "rgba(44, 160, 44, 0.8)",    # Green
                    "rgba(214, 39, 40, 0.8)",    # Red
                    "rgba(148, 103, 189, 0.8)",  # Purple
                    "rgba(140, 86, 75, 0.8)",    # Brown
                    "rgba(227, 119, 194, 0.8)"]  # Pink
        ),
        link = dict(
            source = [0, 1, 2, 2, 3, 4, 5],  # Air Intake -> Filtration -> etc.
            target = [1, 2, 3, 4, 5, 0, 6],  # Circular flow with waste heat branch
            value = [1.0, 0.95, 0.87, 0.74, 0.58, 0.52, 0.22],  # Flow rates in kW
            color = ["rgba(31, 119, 180, 0.4)",  # Semi-transparent links
                    "rgba(255, 127, 14, 0.4)",
                    "rgba(44, 160, 44, 0.4)",
                    "rgba(214, 39, 40, 0.4)",
                    "rgba(148, 103, 189, 0.4)",
                    "rgba(140, 86, 75, 0.4)",
                    "rgba(227, 119, 194, 0.4)"]
        ))])

    fig.update_layout(
        title=dict(
            text="Energy Flow and Efficiency Diagram<br>Total System Efficiency: 52% | Heat Recovery: 25%",
            font=dict(size=16),
            x=0.5,
            xanchor='center'
        ),
        font_size=12,
        height=700,
        annotations=[
            dict(
                text="Flow values shown in kilowatts (kW)<br>Percentages indicate component efficiency",
                showarrow=False,
                xref="paper", yref="paper",
                x=0.5, y=-0.1,
                font=dict(size=12)
            )
        ]
    )

    return fig

def render_krebs_engine_analysis():
    """Render the Krebs Engine (Hard Lemonade Engine) analysis page"""
    st.title("🔄 Hard Lemonade Engine Analysis")

    st.markdown("""
    ### System Overview
    The Hard Lemonade Engine represents an innovative chemical cycle system that has been specially 
    adapted for spacecraft applications, integrating with life support systems to create a closed-loop 
    environment. The system utilizes four key components while leveraging the spacecraft's air 
    management systems:
    """)

    # Create tabs for different visualizations
    tab1, tab2, tab3 = st.tabs(["Reaction Cycle", "Spacecraft Integration", "Energy Flow"])

    with tab1:
        st.plotly_chart(create_reaction_cycle_visualization(), use_container_width=True)
        st.markdown("""
        The reaction cycle visualization above shows the key stages of the process, including the 
        energy profile at each step. The circular arrangement represents the continuous nature of 
        the cycle, while the height of the energy profile indicates relative energy states during 
        each transformation.
        """)

    with tab2:
        st.plotly_chart(create_spacecraft_integration_diagram(), use_container_width=True)
        st.markdown("""
        The spacecraft integration diagram demonstrates how the engine system interfaces with the 
        vessel's life support systems. The closed-loop design ensures efficient use of resources 
        in the space environment, where atmosphere is a precious commodity.
        """)

    with tab3:
        st.plotly_chart(create_energy_flow_diagram(), use_container_width=True)
        st.markdown("""
        The energy flow diagram above illustrates the distribution and transformation of energy throughout 
        the system, with detailed efficiency metrics at each stage. The Sankey diagram provides a visual 
        representation of how energy flows through different components and the efficiency of each conversion process.

        **System Efficiency Breakdown:**

        1. **Input Stage (Air Intake → Filtration)**
           The initial stage of our system begins with a power input of 1.0 kilowatts (kW). The air intake system 
           operates at a remarkable 95% efficiency, successfully transferring 0.95 kW of power through its processes. 
           Following this, the filtration system maintains a 92% efficiency rate, effectively processing 0.87 kW of 
           the incoming energy. The primary energy losses at this stage result from necessary pressure drops across 
           filters and the inherent resistance in the filtration media. These losses are minimized through careful 
           engineering of flow paths and selection of optimal filtration materials.

        2. **Processing Stage (Reaction Chamber → Heat Exchange)**
           Within the reaction chamber, we achieve an 85% efficiency rate, successfully utilizing 0.74 kW of the 
           incoming energy for chemical conversions. The heat exchange system then operates at 78% efficiency, 
           managing 0.58 kW of thermal energy transfer. Energy losses in this stage primarily occur during chemical 
           conversion processes and thermal transfer operations. These losses are carefully managed through catalytic 
           optimization and advanced heat exchanger design, ensuring maximum energy recovery while maintaining 
           reaction stability.

        3. **Output Stage (Power Generation → Cabin Air)**
           The power generation system operates at 65% efficiency, producing 0.52 kW of usable power output. The 
           cabin air system achieves 90% efficiency in recycling the processed air back to the intake stage, 
           creating a highly efficient closed loop. Additionally, our waste heat recovery system captures 25% of 
           the otherwise lost thermal energy, reclaiming 0.22 kW for useful purposes. This multi-stage recovery 
           approach significantly enhances the overall system efficiency.

        **Key Performance Indicators:**

        The system demonstrates exceptional performance across several critical metrics:

        - The total system efficiency reaches 52%, representing the ratio of useful power output (0.52 kW) to 
          initial power input (1.0 kW). This efficiency level is particularly impressive for a spacecraft 
          environmental system operating under zero-gravity conditions.

        - Our heat recovery system successfully recaptures 25% of waste heat that would otherwise be lost, 
          significantly improving the overall energy utilization of the system. This recovered energy is 
          redirected to support various thermal management needs throughout the spacecraft.

        - The net energy conservation achieves 77% when combining the system's operational efficiency with 
          heat recovery capabilities. This high conservation rate ensures optimal use of available energy 
          resources in the space environment, where energy management is critically important.

        This closed-loop system has been specifically engineered for spacecraft applications, where resource 
        conservation is paramount. The achieved efficiency values reflect a careful balance between 
        thermodynamic limitations and practical engineering constraints in the zero-gravity environment. The 
        system's ability to maintain such high efficiency while managing multiple simultaneous processes 
        demonstrates its sophistication and effectiveness in space applications.
        """)

    st.markdown("""
    ### Component Integration in Space Environment
    1. **Water (H₂O) Management**: In the spacecraft environment, water serves multiple critical functions:
       - Acts as a primary reactant and solvent within the engine system
       - Participates in the spacecraft's thermal management through heat exchange processes
       - Undergoes careful recycling and purification to maintain the closed-loop system
       - Provides emergency coolant capacity if needed
       - Supports humidity control in the cabin environment

    2. **Sugar (Glucose - C₆H₁₂O₆) Utilization**: The glucose component functions as:
       - A dense energy storage medium requiring minimal storage space
       - A reliable carbon source for maintaining the chemical cycle
       - A potential emergency nutrition source if needed
       - A stable compound suitable for long-term space missions
       - A versatile reactant compatible with multiple reaction pathways

    3. **Ethanol (C₂H₅OH) Processing**: In the space environment, ethanol plays several roles:
       - Functions as both a reaction product and intermediate
       - Provides a clean-burning fuel source
       - Serves as a potential sterilization agent
       - Offers emergency fuel reserves when needed
       - Participates in the cabin air purification process

    4. **Citric Acid (C₆H₈O₇) Integration**: This component provides:
       - Catalytic support for key reactions
       - pH regulation throughout the system
       - Antimicrobial properties for system cleanliness
       - Stable long-term storage characteristics
       - Multiple reaction pathway options

    5. **Spacecraft Air Management Integration**:
       The system interfaces with the spacecraft's Environmental Control and Life Support System (ECLSS):

       a) **Air Intake Subsystem**:
          - Draws from the cabin air circulation system
          - Incorporates multi-stage filtration processes
          - Maintains optimal oxygen concentrations
          - Monitors and adjusts gas mixture ratios
          - Provides emergency backup air supply pathways

       b) **Filtration and Purification**:
          - Removes particulate matter from cabin air
          - Eliminates trace contaminants
          - Controls humidity levels
          - Maintains optimal gas mixture ratios
          - Supports long-term air quality stability

       c) **Pressure Management**:
          - Maintains consistent system pressure
          - Compensates for altitude changes
          - Provides emergency pressure relief
          - Ensures stable reaction conditions
          - Supports safe system operation

       d) **Temperature Control**:
          - Integrates with spacecraft thermal management
          - Optimizes reaction temperatures
          - Recovers waste heat
          - Supports cabin temperature regulation
          - Enables efficient energy utilization
    """)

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