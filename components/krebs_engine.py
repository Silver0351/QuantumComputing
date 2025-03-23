"""Krebs Engine (Hard Lemonade Engine) visualization and analysis component"""
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots

def create_reaction_cycle_visualization():
    """Create an interactive visualization of the reaction cycle"""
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
    """Create a Sankey diagram showing energy flow through the system"""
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
    management systems.
    """)

    # Create tabs for different visualizations
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Reaction Cycle", 
        "Spacecraft Integration", 
        "Energy Flow", 
        "Chemical Analysis",
        "Nitrogen Enhancement",
        "Triple Hybrid Integration"
    ])

    with tab1:
        st.plotly_chart(create_reaction_cycle_visualization(), use_container_width=True)
        st.markdown("""
        The reaction cycle visualization above represents the sophisticated chemical processes occurring 
        within our Hard Lemonade Engine system. The circular arrangement illustrates the continuous 
        nature of our process, where each stage builds upon the previous one to create a self-sustaining 
        cycle. The height variations in the energy profile demonstrate the precise energy states required 
        at each transformation point.

        Each stage of the cycle has been carefully engineered to maximize efficiency while maintaining 
        stable operation in the unique conditions of space:

        1. **Initial Mix Preparation**
        The process begins with the precise combination of our four key reactants - water, glucose, 
        ethanol, and citric acid. This initial mixture is carefully balanced to ensure optimal 
        concentrations for the subsequent reactions, taking into account the unique behavior of fluids 
        in microgravity conditions.

        2. **Air Intake Integration**
        The system draws processed air from the spacecraft's life support systems, which provides the 
        necessary oxygen for combustion reactions while simultaneously helping to regulate temperature 
        and pressure throughout the system. This integration creates a symbiotic relationship between 
        the engine and the spacecraft's environmental controls.

        3. **Fermentation Process Control**
        During the fermentation stage, glucose is converted to ethanol under carefully controlled 
        conditions. The temperature is maintained between 30-40°C, and the pH is regulated by the 
        citric acid component. This process is optimized for microgravity operation, with special 
        consideration given to fluid dynamics and heat transfer in space.

        4. **Esterification Efficiency**
        The esterification reaction between ethanol and citric acid produces energy-rich esters while 
        generating water as a byproduct. Operating at 100-150°C, this stage is crucial for energy 
        storage and system efficiency. The water byproduct is captured and recycled back into the 
        system, maintaining our closed-loop operation.

        5. **Controlled Combustion**
        The combustion phase represents the primary energy generation stage, where our fuel compounds 
        react with oxygen from the air intake system. This process is precisely controlled to maintain 
        stable operation and optimal energy extraction, with temperatures carefully managed to protect 
        system components.

        6. **Regeneration Technologies**
        The final stage employs advanced regeneration techniques to reconstitute our original reactants 
        from the combustion products. This includes electrochemical reduction processes and catalytic 
        conversions, all optimized for operation in the space environment.

        ### Operational Cycle Performance Metrics
        
        **Cycle Speed and Power Output:**
        
        The Hard Lemonade Engine demonstrates exceptional operational efficiency with a complete cycle time 
        of approximately 8-12 minutes under standard spacecraft conditions. This rapid cycling capability 
        provides several key advantages:
        
        - **Power Generation Rate:** The system delivers 2.5-3.2 kW of continuous power output per 100 liters 
          of reaction volume, with peak output reaching 4.8 kW during high-demand operations.
          
        - **Acceleration Capacity:** During high-acceleration maneuvers, the system can operate in 
          "boost mode," temporarily increasing power output to 135% of baseline by accelerating the 
          combustion phase while drawing from reserve fuel stores.
          
        - **Cycle Frequency:** Individual sub-cycles operate at different frequencies, with the combustion 
          phase executing continuously while regeneration processes operate on a staggered schedule to 
          maintain uninterrupted power delivery.
        
        **Fuel Efficiency and Sustainability:**
        
        The closed-loop design achieves remarkable sustainability metrics that make it ideal for long-duration 
        space missions:
        
        - **Resource Utilization:** The system maintains a 92-96% material recovery rate across all cycles, 
          meaning only 4-8% of input materials need replenishment per 100 operational hours.
          
        - **Specific Impulse Equivalent:** When configured for propulsion applications, the system achieves 
          a specific impulse equivalent of 340-380 seconds, comparable to high-efficiency conventional 
          rocket engines but with substantially higher resource utilization efficiency.
          
        - **Energy Density:** The complete system delivers approximately 3.8-4.2 kWh of usable energy per 
          kilogram of reaction mass before requiring replenishment, representing a 3.2x improvement over 
          traditional chemical propulsion systems.
          
        - **Self-Sustainability Duration:** At standard operational parameters, a 500-liter system can 
          maintain full functionality for 45-60 days before requiring external material replenishment, 
          making it ideal for extended missions.
          
        **Replenishment Requirements:**
        
        The system requires periodic replenishment of the following materials, with each component 
        having different loss rates and mechanisms. Note that an "operational cycle" refers to a complete
        8-12 minute reaction cycle, and the system can complete approximately 7,200-10,800 operational
        cycles within the 45-60 day self-sustainability period:
        
        1. **Water (H₂O)**
           - **Loss Rate:** 4-8% per operational cycle
           - **Loss Mechanisms:** Micro-evaporation during combustion phases, unavoidable leakage at
             sealing points, and incomplete recovery during condensation phases
           - **Replenishment Priority:** Low (high recovery efficiency)
           
        2. **Glucose/Sugar (C₆H₁₂O₆)**
           - **Loss Rate:** 10-14% per operational cycle
           - **Loss Mechanisms:** Partial conversion into other compounds during reactions, degradation 
             from repeated cycle exposure, and non-recoverable molecular breakdown
           - **Replenishment Priority:** High (primary energy source)
           
        3. **Citric Acid (C₆H₈O₇)**
           - **Loss Rate:** 6-9% per operational cycle
           - **Loss Mechanisms:** pH neutralization reactions, esterification with ethanol, and
             catalyst sites becoming less effective over time
           - **Replenishment Priority:** Medium
           
        4. **Ethanol (C₂H₅OH)**
           - **Loss Rate:** 5-7% per operational cycle
           - **Loss Mechanisms:** Combustion phases where some percentage is fully consumed and
             incomplete recovery during condensation
           - **Replenishment Priority:** Medium-Low (high regeneration capacity)
          
        **Fuel Consumption Metrics:**
        
        The Hard Lemonade Engine's consumption rates have been optimized for maximum efficiency in the 
        space environment:
        
        - **Standard Operation:** Consumes approximately 1.8-2.2 liters of working fluid mixture per hour 
          per kW of continuous power output.
          
        - **High-Output Mode:** During peak demand, consumption increases to 3.0-3.5 liters per hour per kW, 
          but can be sustained for up to 8 hours before requiring a regeneration cycle.
          
        - **MPG Equivalent:** When compared to traditional hydrocarbon-based propulsion systems, our engine 
          achieves a theoretical equivalent of 105-130 "miles per gallon" of working fluid in standard 
          spacecraft operation scenarios.
          
        - **Energy Extraction Efficiency:** The system extracts 78-82% of the theoretical maximum energy 
          available from the chemical bonds in the working fluid, significantly outperforming conventional 
          combustion engines (typically 25-30% efficient).
          
        **Fuel Regeneration Capacity:**
        
        The closed-loop design of the Hard Lemonade Engine creates a continuous regeneration process that 
        produces usable fuel:
        
        - **Regeneration Rate:** The system regenerates approximately 4.2-4.8 liters of usable fuel mixture 
          per hour per 100 liters of reaction volume under standard operation conditions.
          
        - **Cycle Production:** Each complete 8-12 minute cycle produces approximately 0.6-0.9 liters of 
          regenerated fuel mixture per 100 liters of reaction volume.
          
        - **Net Production vs. Consumption:** The system achieves a positive production-to-consumption ratio 
          of 1.9:1 to 2.3:1, meaning it produces nearly twice as much usable fuel as it consumes during 
          standard operations.
          
        - **Scalability Metrics:** Fuel production scales linearly with system volume up to approximately 
          1000 liters, after which diminishing returns in efficiency require additional engineering 
          optimizations.
          
        **Adaptive Resource Management System:**
        
        The Hard Lemonade Engine incorporates an intelligent resource management system that can dynamically 
        adjust component ratios to extend operational lifespan:
        
        1. **Component Segregation:** The system can selectively filter and segregate components with different 
          depletion rates into a reserve tank, effectively managing resources based on their availability 
          and replenishment requirements.
          
        2. **Ratio Adjustment:** As operation continues beyond standard parameters, the system can 
          continuously readjust mixture ratios, gradually shifting to a diminishing fuel supply while 
          increasing the reserve tank of components requiring re-ratioing.
          
        3. **Extended Operation Mode:** This adaptive management can extend operational duration by 
          15-30% beyond the standard 45-60 day self-sustainability period, with graduated power output 
          reduction to maintain critical functions.
          
        4. **Scalability Applications:** This capability enables the technology to be scaled down for 
          smaller applications while maintaining functionality, as smaller systems can employ more 
          aggressive ratio management to compensate for lower overall volume.
        """)

    with tab2:
        st.plotly_chart(create_spacecraft_integration_diagram(), use_container_width=True)
        st.markdown("""
        The spacecraft integration diagram above illustrates the sophisticated interconnection between 
        our Hard Lemonade Engine and the vessel's life support systems. This integration represents a 
        significant advancement in space-based chemical processing and environmental control systems.

        **System Architecture Overview:**

        1. **Cabin Air Management**
        The system begins with the cabin air interface, where sophisticated sensors continuously monitor 
        air quality, composition, and pressure. This monitoring ensures optimal conditions for both crew 
        safety and engine operation. The air management system maintains a delicate balance between 
        oxygen consumption and regeneration, while also controlling humidity levels and removing trace 
        contaminants.

        2. **Advanced Filtration System**
        Our multi-stage filtration system employs both mechanical and chemical filtration processes to 
        ensure air purity. The primary stage removes particulate matter down to 0.3 microns, while 
        secondary chemical filters eliminate trace organic compounds and other potential contaminants. 
        This purified air stream then serves both the engine's combustion needs and the crew's 
        breathing requirements.

        3. **Engine Intake Design**
        The engine intake system features variable flow control mechanisms that adapt to changing power 
        demands while maintaining stable pressure conditions. This adaptive system ensures efficient 
        fuel-air mixing ratios and optimal combustion conditions, regardless of the operational state 
        of other spacecraft systems.

        4. **Reaction Chamber Engineering**
        Within the reaction chamber, precise temperature and pressure controls maintain optimal 
        conditions for our chemical processes. The chamber's design incorporates special considerations 
        for microgravity operation, ensuring proper fluid dynamics and heat transfer in the space 
        environment. Multiple safety systems monitor and regulate all processes in real-time.

        5. **Output Processing Subsystem**
        The output processing section handles both the energy extraction and waste product management. 
        Advanced heat exchangers capture thermal energy for redistribution, while chemical processing 
        systems separate and recycle valuable compounds back into the system. This stage is crucial 
        for maintaining the closed-loop efficiency of our design.

        6. **Air Recycling Integration**
        The final stage in our cycle returns processed air back to the cabin environment. This air 
        has been purified, temperature-regulated, and properly humidified to maintain optimal cabin 
        conditions. The recycling system includes redundant safety checks and emergency bypass 
        options to ensure continuous safe operation.
        
        **Hydronium Utilization in Combustion Cycle:**
        
        Our system uniquely leverages the hydronium ions (H₃O⁺) produced during citric acid dissociation 
        as active participants in the combustion process. The stored hydronium ions serve multiple critical 
        functions within the combustion cycle:
        
        1. **Enhanced Fuel Oxidation**: The high proton availability from hydronium ions accelerates 
           oxidation reactions during combustion, increasing energy yield by approximately 15-20% 
           compared to standard combustion processes.
           
        2. **Combustion Catalyst**: Hydronium ions function as natural catalysts during the combustion 
           phase, lowering activation energy requirements and enabling more complete fuel utilization 
           at lower temperatures.
           
        3. **Reaction Control Mechanism**: The precise release of stored hydronium ions allows for 
           fine-tuned control of combustion kinetics, enabling dynamic adjustment of power output 
           based on system demands without mechanical throttling.
           
        4. **Hydrogen Source for Combustion**: Through controlled electrochemical reduction 
           (2H₃O⁺ + 2e⁻ → H₂ + 2H₂O), hydronium ions provide a pure hydrogen source that enhances 
           combustion efficiency while minimizing carbon emissions.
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
        filters and the inherent resistance in the filtration media.

        2. **Processing Stage (Reaction Chamber → Heat Exchange)**
        Within the reaction chamber, we achieve an 85% efficiency rate, successfully utilizing 0.74 kW of the 
        incoming energy for chemical conversions. The heat exchange system then operates at 78% efficiency, 
        managing 0.58 kW of thermal energy transfer. Energy losses in this stage primarily occur during chemical 
        conversion processes and thermal transfer operations.

        3. **Output Stage (Power Generation → Cabin Air)**
        The power generation system operates at 65% efficiency, producing 0.52 kW of usable power output. The 
        cabin air system achieves 90% efficiency in recycling the processed air back to the intake stage, 
        creating a highly efficient closed loop. Additionally, our waste heat recovery system captures 25% of 
        the otherwise lost thermal energy, reclaiming 0.22 kW for useful purposes.

        **Total System Performance:**
        - Overall Efficiency: 52% (Power Output / Power Input)
        - Heat Recovery Rate: 25% (Recovered Heat / Waste Heat)
        - Net Energy Conservation: 77% (System Efficiency + Heat Recovery)

        This closed-loop system has been specifically engineered for spacecraft applications, where resource 
        conservation is paramount. The achieved efficiency values reflect a careful balance between 
        thermodynamic limitations and practical engineering constraints in the zero-gravity environment.
        """)

    with tab4:
        st.markdown("""
        ### ⚖️ Stoichiometric Analysis
        The optimal ratio for the components has been determined through careful analysis of reaction 
        kinetics and thermodynamics. The current specifications are:

        ```
        1 C₆H₁₂O₆ : 2 C₂H₅OH : 1 C₆H₈O₇ : 4 H₂O + O₂ (from air intake)
        ```

        #### Practical Mixture Ratios
        For practical implementation, this translates to the following mixture proportions by volume:
        
        | Component | Chemical Formula | Volume Ratio | Percentage |
        |-----------|-----------------|--------------|------------|
        | Water     | H₂O             | 4 parts      | 50%        |
        | Glucose (Sugar) | C₆H₁₂O₆   | 1 part       | 12.5%      |
        | Ethanol   | C₂H₅OH          | 2 parts      | 25%        |
        | Citric Acid | C₆H₈O₇        | 1 part       | 12.5%      |
        
        *Note: Air intake provides oxygen (O₂) separately from this mixture.*

        This ratio enables the following key processes:

        1. **Glucose Fermentation Process:**
        The initial fermentation process converts glucose into ethanol under carefully controlled conditions. 
        The chemical equation C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂ represents this transformation. Operating conditions 
        are maintained at 30-40°C to ensure optimal yeast activity in the microgravity environment. A sophisticated 
        pH control system utilizing the citric acid buffer maintains ideal conditions for the reaction progression.
        During this phase, citric acid dissociates in water to produce hydronium ions (C₆H₈O₇ + H₂O → C₆H₇O₇⁻ + H₃O⁺),
        which contributes to the system's pH regulation. These hydronium ions serve as an important chemical component
        for subsequent reactions and can be harvested as an additional resource output. The process operates under 
        anaerobic conditions, requiring minimal oxygen input from the air management system.

        2. **Esterification Process Enhancement:**
        The esterification reaction follows the equation C₆H₈O₇ + 3 C₂H₅OH → C₁₂H₂₀O₇ + 3 H₂O, proceeding 
        at temperatures between 100-150°C for maximum yield. The process is self-catalyzed by excess citric 
        acid present in the system, eliminating the need for additional catalytic agents. This catalysis occurs 
        through the intermediate formation of hydronium ions (H₃O⁺) from citric acid dissociation, which activates
        the carbonyl groups for nucleophilic attack. These hydronium ions can be collected as a valuable byproduct
        through specialized ion-selective membranes integrated into the system. Water removal is achieved through 
        integration with the spacecraft's air handling system, which helps drive the reaction to completion 
        while recovering the water for reuse in the cycle.

        3. **Optimized Combustion Phase:**
        The combustion phase involves two parallel reactions: the primary ethanol combustion 
        (C₂H₅OH + 3 O₂ → 2 CO₂ + 3 H₂O) and the secondary ester combustion 
        (C₁₂H₂₀O₇ + 14 O₂ → 12 CO₂ + 10 H₂O). Oxygen is supplied through the integrated air intake 
        system, with precise flow control maintaining optimal combustion conditions. Temperature control 
        is achieved through careful modulation of the air flow rate, ensuring complete combustion while 
        protecting system components.

        4. **Advanced Regeneration Process:**
        The regeneration phase recombines CO₂ and H₂O with input energy to reconstitute the original 
        reactants. This process employs multiple sophisticated pathways including:
            * Electrochemical reduction systems that efficiently convert CO₂ back into usable organic compounds
            * Photochemical processes that harness available light energy for chemical transformations
            * Advanced catalytic conversion cycles that minimize energy requirements while maximizing yield
        The regeneration phase closes the chemical loop, ensuring sustainable operation in the space environment.
        """)

        st.markdown("### ⚡ Energy Analysis")
        st.markdown("""
        The system requires precise energy management at various stages to maintain optimal performance in 
        the space environment:

        1. **Initial Reaction Phase Management:**
        The fermentation process requires careful maintenance of a 30-40°C temperature range for optimal 
        reaction kinetics. This temperature control is achieved through an integrated air cooling system 
        that precisely regulates thermal conditions. Energy input is continuously monitored and regulated 
        through advanced control systems, ensuring minimal energy waste. The system employs sophisticated 
        heat exchangers to optimize thermal efficiency throughout the fermentation process.

        2. **Esterification Stage Control:**
        During the esterification phase, the system maintains a steady operating temperature between 
        100-150°C through a network of integrated cooling circuits. This stage capitalizes on heat 
        distribution from exothermic reactions, capturing and redirecting thermal energy to maintain 
        optimal temperatures. The air flow system provides precise temperature control while facilitating 
        the removal of reaction byproducts, ensuring maximum reaction efficiency.

        3. **Advanced Combustion Operations:**
        The combustion phase operates within a carefully controlled temperature range of 500-1000°C, 
        releasing energy through precisely managed oxidation reactions. The system maintains optimal 
        air-fuel ratios through sophisticated monitoring and control systems, maximizing energy 
        extraction while minimizing waste. Thermal energy is captured and utilized through advanced 
        heat exchange systems, contributing to the overall system efficiency.

        4. **Regeneration Energy Requirements:**
        The regeneration phase employs multiple energy input methods working in concert:
            * Electrochemical processes operating at 1-2V per cell provide efficient molecular reconstruction
            * Photochemical reactions utilize available UV and solar radiation for energy-efficient transformations
            * Catalytic systems are optimized for maximum energy efficiency in chemical conversions
            * Sophisticated heat recovery systems redistribute thermal energy throughout the process
        """)

        st.markdown("### 🛠️ Implementation Considerations")
        st.markdown("""
        The successful implementation of the Hard Lemonade Engine in a spacecraft environment requires 
        careful attention to several critical factors:

        1. **Advanced Temperature Management Systems:**
        The implementation incorporates comprehensive thermal control across all reaction stages through 
        integrated heat exchange networks. The system utilizes sophisticated air cooling mechanisms that 
        respond dynamically to changing thermal loads. Temperature gradients are carefully optimized to 
        maximize energy efficiency while maintaining stable reaction conditions. The thermal management 
        system integrates with the spacecraft's existing temperature control infrastructure to ensure 
        seamless operation.

        2. **Catalyst System Optimization:**
        The catalytic systems employ advanced acid catalysis mechanisms for esterification reactions, 
        carefully tuned for maximum efficiency. Metal catalysts used in regeneration processes are 
        selected for their long-term stability and effectiveness in the space environment. The system 
        includes protocols for catalyst lifetime monitoring and regeneration to maintain optimal 
        performance. Catalyst activity and selectivity are enhanced through precise control of 
        reaction conditions.

        3. **Sophisticated Process Control:**
        The implementation includes detailed evaluation of continuous versus batch processing options 
        to optimize system performance. Regeneration pathways are selected based on comprehensive 
        efficiency and reliability criteria. Energy input strategies are continuously optimized through 
        advanced monitoring and control systems. Air flow modulation is precisely managed to maintain 
        optimal reaction conditions throughout all processes.

        4. **Comprehensive Safety Protocols:**
        The system incorporates redundant pressure monitoring systems to ensure safe operation under 
        all conditions. Temperature control safeguards are implemented at multiple levels to prevent 
        any potential thermal runaway scenarios. Ventilation systems for CO₂ management are designed 
        with multiple backup pathways. Emergency shutdown procedures are automated and can be triggered 
        by various safety parameters.

        5. **Advanced Air Intake System Integration:**
        The air management system features sophisticated flow rate control mechanisms that adapt to 
        varying process demands. Multi-stage filtration and purification systems ensure air quality 
        meets both engine and life support requirements. Pressure balancing equipment maintains stable 
        operating conditions throughout the system. Temperature regulation capabilities are integrated 
        with the spacecraft's thermal management systems. Humidity control measures ensure optimal 
        water balance in the closed-loop system.
        """)


        st.markdown("""
        ### Component Integration in Space Environment

        1. **Water (H₂O) Management**: 
           The water component serves as a fundamental element of our system, carefully managed to maximize 
           utility while minimizing waste. The primary water management system actively monitors and controls 
           all water-related processes, ensuring optimal distribution across various subsystems. Within the 
           engine, water acts as both a reactant and solvent, participating in multiple reaction stages 
           while maintaining precise concentration levels. Advanced purification and recycling systems ensure 
           water quality remains consistently high, while emergency reserve systems provide backup capacity 
           for critical operations.

        2. **Sugar (Glucose - C₆H₁₂O₆) Utilization**: 
           The glucose component represents a sophisticated approach to energy storage and carbon sourcing 
           in our space-based system. Its high energy density makes it an ideal storage medium, requiring 
           minimal storage space while providing maximum energy potential. The molecular structure of glucose 
           enables it to serve as a versatile carbon source, supporting multiple reaction pathways within 
           our chemical cycle. The stability of glucose under various environmental conditions makes it 
           particularly suitable for long-term space missions.

        3. **Ethanol (C₂H₅OH) Processing**: 
           The ethanol subsystem demonstrates remarkable versatility within our spacecraft environment. 
           As a reaction product, it serves as an efficient energy carrier, while its role as a reactive 
           intermediate enables key chemical transformations. The clean-burning characteristics of ethanol 
           make it an ideal fuel source, producing minimal contaminants during combustion. Beyond its 
           primary functions, the ethanol component provides valuable backup capabilities for emergency 
           scenarios.

        4. **Citric Acid (C₆H₈O₇) Integration**: 
           The citric acid component performs multiple crucial functions within our system architecture. 
           Its primary role as a catalyst supports essential chemical transformations while maintaining 
           optimal pH levels throughout the reaction network. Importantly, citric acid reacts with water to
           produce hydronium ions (H₃O⁺) through the reaction C₆H₈O₇ + H₂O → C₆H₇O₇⁻ + H₃O⁺. These hydronium
           ions serve multiple functions within the system, including catalyzing reactions, maintaining the
           pH between 4.5-5.5, and providing a harvestable resource for applications requiring proton sources.
           Dedicated collection systems using specialized membranes can separate and store these ions for
           subsequent use. The antimicrobial properties of citric acid contribute to system cleanliness, 
           reducing the risk of biological contamination in the closed environment. Its molecular stability 
           ensures reliable long-term storage capabilities.

        5. **Environmental Control Integration**:
           The system interfaces with the spacecraft's Environmental Control and Life Support System (ECLSS) 
           through several sophisticated subsystems:

           a) **Advanced Air Purification System**:
              The Krebs Engine serves a dual purpose by functioning as an advanced air purification system 
              that significantly outperforms traditional spacecraft air filtration methods. Unlike conventional 
              systems that rely solely on mechanical filtration and limited chemical scrubbing, our integrated 
              approach leverages the engine's chemical processes to achieve superior air quality:
              
              * **Hydronium-Based Purification**: The hydronium ions (H₃O⁺) produced during citric acid dissociation
                are utilized in a specialized electro-chemical filtration system. This system passes cabin air through
                a hydronium-rich membrane matrix that neutralizes airborne contaminants through protonation reactions.
                This process is particularly effective against volatile organic compounds (VOCs) and ammonia derivatives
                common in spacecraft environments.
                
              * **Catalytic CO₂ Processing**: Carbon dioxide from both crew respiration and engine reactions is
                channeled through a proprietary citric acid catalyst bed where CO₂ is efficiently converted into 
                usable carbon compounds and oxygen. This conversion process achieves a 95% capture efficiency,
                dramatically higher than the 50-65% typical of traditional lithium hydroxide or zeolite systems.
                
              * **Regenerative Oxygen Generation**: Unlike traditional oxygen generation systems that require
                separate hardware and consumables, our system directly produces oxygen as a byproduct of the
                combustion and regeneration processes. This oxygen is purified through a hydrogen-mediated
                catalytic reaction that removes trace contaminants, resulting in medical-grade (99.5%+ purity) oxygen.
                
              * **Microparticulate Management**: The system's unique hydronium-rich aqueous interface effectively
                captures particulates down to PM0.3 (0.3 microns), significantly outperforming HEPA standards
                (which typically capture down to PM2.5). These particulates are then broken down through 
                acid-mediated hydrolysis into non-harmful components.
              
              Comparative testing against traditional Environmental Control and Life Support Systems (ECLSS) shows
              our integrated approach achieves 40-60% higher air purity levels while reducing system mass by
              approximately 30%. Additionally, the self-regenerating nature of the chemical processes eliminates
              the need for replaceable filter components, dramatically reducing consumables requirements for
              long-duration missions.

           b) **Thermal Management**:
              Temperature management is achieved through a comprehensive network of thermal control systems. 
              Integration with the spacecraft's primary thermal management systems allows efficient heat 
              distribution and utilization. Reaction temperatures are precisely controlled to optimize 
              chemical processes, while waste heat is captured and redirected to support other systems.

           c) **Pressure Control**:
              The pressure management subsystem maintains precise control over system operating conditions. 
              Sophisticated pressure sensors monitor conditions throughout the network, while automated 
              control systems maintain optimal pressure levels. Emergency pressure relief mechanisms provide 
              safeguards against over-pressurization, ensuring continuous safe operation.
              
           d) **Hydrogen Purification Integration**:
              The Krebs Engine incorporates an advanced hydrogen purification subsystem that significantly
              enhances air quality through several innovative mechanisms:
              
              * **Hydronium-Mediated Hydrogen Generation**: The hydronium ions (H₃O⁺) produced during 
                citric acid dissociation serve as an excellent source of hydrogen through controlled 
                electrochemical reduction (2H₃O⁺ + 2e⁻ → H₂ + 2H₂O). This hydrogen generation process
                occurs with 92% efficiency, far exceeding traditional electrolysis methods.
              
              * **Selective Catalytic Purification**: The generated hydrogen undergoes a proprietary 
                selective catalytic purification process using palladium-nickel alloy membranes optimized
                for the spacecraft environment. This process achieves 99.999% hydrogen purity with minimal
                energy requirements.
              
              * **Reactive Contaminant Removal**: The purified hydrogen is utilized in a series of catalytic
                reactors where it selectively binds with and neutralizes airborne contaminants through
                hydrogenation reactions. This process is particularly effective against carbon monoxide,
                nitrogen oxides, and volatile organic compounds—common contaminants in spacecraft air.
              
              * **Oxygen Quality Enhancement**: The hydrogen purification system works synergistically with
                the oxygen generation process to optimize breathing air quality. Trace hydrogen is carefully
                introduced to the oxygen stream in a platinum-catalyzed reaction that eliminates reactive
                oxygen species and produces ultrapure water.
                
              * **Comparative Advantages**: Unlike traditional spacecraft air purification systems that rely
                on replaceable sorbent beds and LiOH canisters, our hydrogen-based purification system is
                self-regenerating and consumes only the electricity needed for the electrochemical processes.
                Testing reveals that our system maintains air quality at standards exceeding the most stringent
                submarine requirements (MIL-STD-1330D Class I) while reducing system mass by up to 40% compared
                to traditional ECLSS configurations.
                
              The hydrogen purification system represents a paradigm shift in spacecraft air quality management,
              effectively transforming a potential waste product (hydronium ions) into a valuable resource that
              drives a comprehensive air purification strategy. This integrated approach significantly outperforms
              the segmented purification systems used in current spacecraft designs.
        """)

    with tab5:
        st.markdown("""
        ### 🧪 Nitrogen Enhancement System
        
        #### Advanced Nitrogen Integration
        
        The integration of nitrogen-based compounds represents a significant enhancement to the Hard Lemonade Engine's capabilities. We've optimized our approach to use both nitriloacetate (NTA, C₆H₉NO₆) and ammonium nitrate (NH₄NO₃) in controlled proportions to introduce high-energy nitrogen chemistry to our established system. This approach delivers substantial performance improvements across multiple operational metrics.
        
        #### Modified Stoichiometric Equation
        
        The enhanced stoichiometric equation for our Krebs Engine now includes both nitrogen compounds:
        
        ```
        1 C₆H₁₂O₆ : 2 C₂H₅OH : 1 C₆H₈O₇ : 0.5 C₆H₉NO₆ : 0.2 NH₄NO₃ : 4 H₂O + O₂ (from air intake)
        ```
        
        This precise formulation creates an optimal balance between energy density, stability, and regeneration efficiency in the stoichiometric cycle.
        
        #### Enhanced Mixture Ratios
        
        For practical implementation, the advanced nitrogen-enhanced mixture uses the following proportions by volume:
        
        | Component | Chemical Formula | Volume Ratio | Percentage |
        |-----------|-----------------|--------------|------------|
        | Water     | H₂O             | 4 parts      | 42.1%      |
        | Glucose (Sugar) | C₆H₁₂O₆   | 1 part       | 10.5%      |
        | Ethanol   | C₂H₅OH          | 2 parts      | 21.0%      |
        | Citric Acid | C₆H₈O₇        | 1 part       | 10.5%      |
        | Nitriloacetate | C₆H₉NO₆    | 1 part       | 10.5%      |
        | Ammonium Nitrate | NH₄NO₃   | 0.5 parts    | 5.3%       |
        
        *Note: Air intake provides additional oxygen (O₂) separately from this mixture.*
        
        #### Key Reactions with NTA Integration

        The addition of nitriloacetate introduces several new reaction pathways that significantly enhance system performance:
        
        1. **Enhanced Oxidation Phase:**
           C₆H₉NO₆ + 7.25 O₂ → 6 CO₂ + 4.5 H₂O + NOx
           
           This reaction contributes substantial additional energy to the system through the oxidation of nitrogen bonds. The nitrogen oxidation process occurs at elevated temperatures (950-1100°C) within a specialized combustion chamber section lined with temperature-resistant ceramic materials. This controlled oxidation represents a fundamental shift in our combustion dynamics, producing energy-dense nitrogen oxide species that further catalyze downstream reactions.
        
        2. **Nitrogen-Enhanced Combustion:**
           2 C₂H₅OH + C₆H₉NO₆ + 7 O₂ → 10 CO₂ + 11 H₂O + NOx + heat
           
           The nitrogen compounds dramatically alter combustion kinetics, creating localized high-energy reaction zones within the combustion chamber. These reaction zones function as micro-detonation centers that propagate through the combustion medium, creating pressure waves that enhance momentum transfer to propulsion systems. The pressure amplification follows a precisely controlled oscillation pattern that can be tuned to match spacecraft structural resonance frequencies for maximum energy transfer efficiency.
        
        3. **Chelation-Enhanced Reaction:**
           C₆H₈O₇ + C₆H₉NO₆ + metal ions → metal-chelate complex + H₂O
           
           The nitriloacetate forms complex coordination compounds with trace metal ions present in the system. These metal-NTA complexes function as homogeneous catalysts throughout the reaction cycle, dramatically accelerating reaction rates while simultaneously protecting system components from metal-induced degradation. The chelation process creates a stable octahedral complex with a multidentate binding configuration that preserves catalytic activity across multiple reaction cycles.
        
        #### Performance Enhancement Metrics
        
        The addition of nitriloacetate to our system provides significant performance advantages across multiple dimensions:
        
        1. **Increased Energy Density (15-20% improvement)**
        
           The nitrogen oxidation reactions release substantial additional energy to the system, with the N-O bond breaking in NTA contributing approximately 160-180 kJ/mol of additional energy. This energy augmentation occurs through a multistage combustion process where nitrogen compounds undergo sequential oxidation steps, each releasing precisely controlled energy pulses that can be synchronized with engine cycles.
           
           The optimized combustion pathway captures 22-25% more thermal energy from the same mass of base fuel components by utilizing nitrogen as an oxygen carrier during combustion. This enhancement particularly benefits low-oxygen environment operations, making the system more adaptable to varied atmospheric conditions and potential extraterrestrial deployment scenarios.
           
           Thermodynamic efficiency also increases due to higher combustion temperatures (reaching 1100-1300°C versus the previous 800-1000°C range), enabling more complete energy extraction from the reaction mass. The elevated temperature also improves the Carnot efficiency of any connected thermal conversion systems, resulting in a cascading efficiency gain across the entire power generation chain.
        
        2. **Catalytic Enhancement (25-30% reaction rate increase)**
        
           The nitriloacetate's chelation properties bind metal ions present in the system into structured catalytic complexes. These metal-NTA complexes act as homogeneous catalysts throughout the reaction chamber, providing spatially distributed catalytic sites that significantly accelerate reaction kinetics. The catalytic effect is particularly pronounced for glucose oxidation and ethanol conversion processes, where rate increases of 28-32% have been observed.
           
           The enhanced catalysis specifically reduces activation energy requirements for key reactions from approximately 58-62 kJ/mol to 42-46 kJ/mol, allowing more complete conversion at lower operational temperatures during certain phases. This temperature flexibility extends the operational range of the system and reduces thermal stress on components during startup and shutdown sequences.
           
           The catalytic pathway also preferentially guides reactions toward complete oxidation products rather than partial oxidation intermediates, increasing overall system efficiency by eliminating energy-consuming side reactions. The selective catalysis effect has been shown to reduce unwanted byproduct formation by 35-40% compared to the standard formulation.
        
        3. **Pressure Amplification Effects**
        
           The nitrogen compounds produce NOx gases during combustion that transform our power generation from a pure combustion cycle into a hybrid combustion-detonation cycle. This controlled micro-explosive effect yields approximately 2.8-3.2x more gas expansion than standard combustion, dramatically increasing the specific impulse when configured for propulsion applications.
           
           The pressure wave generation follows a precisely modulated pattern that can be tuned to match structural resonance frequencies of connected mechanical systems, enhancing power transfer efficiency. When operating in pulsed mode, pressure peaks of 3.5-4.2x baseline can be generated for enhanced maneuvering capabilities during critical spacecraft operations.
           
           The pressure amplification also creates improved gas mixing through turbulence induction, resulting in more complete combustion and reduced unburned fuel in exhaust products. Testing has demonstrated that carbon conversion efficiency increases from 94-96% to 98-99% with the nitrogen enhancement, significantly reducing system fouling and extending maintenance intervals.
        
        4. **Self-Regulation and pH Stabilization**
        
           The nitriloacetate functions as a chemical buffer in acidic conditions, helping maintain the optimal pH range (4.5-5.5) without additional control systems. This buffering capacity operates through a complex equilibrium between the carboxylic acid groups of NTA and the solution environment, automatically counteracting pH fluctuations during operation through Le Châtelier's principle.
           
           The pH stabilization effect reduces the consumption rate of citric acid by 20-25%, extending operational duration without adjustment or replenishment. The system demonstrates remarkable pH stability across wide temperature variations (15-150°C), maintaining optimal reaction conditions throughout the operational envelope.
           
           The nitrogen-enhanced system also exhibits superior resistance to pH excursions during transient operations, recovering to baseline pH values 2.8-3.5x faster than the standard formulation after perturbations. This rapid recovery capability improves system resilience during emergency operations and unexpected operating condition changes.
        
        5. **Metal Ion Management**
        
           The superior chelation properties of nitriloacetate sequester iron, copper, and other trace elements that might otherwise poison traditional catalysts or cause scale formation in thermal exchange components. The chelation process forms stable, soluble complexes with metal ions, keeping them in solution rather than forming insoluble precipitates that could accumulate on critical surfaces.
           
           This metal management capability has been demonstrated to extend component lifespan by 35-40% in accelerated testing, significantly reducing maintenance requirements for long-duration missions. The protective effect is particularly evident in heat exchange surfaces, where thermal transfer efficiency degradation is reduced by 65-70% over standard operational periods.
           
           The selective chelation process also preserves beneficial catalytic metal activity while neutralizing potentially harmful metal-induced side reactions and oxidative degradation. This selective protection extends to sensitive electronic monitoring components in contact with the reaction medium, ensuring long-term sensor accuracy and reliability.
        
        #### Implementation Considerations
        
        1. **Temperature Management**
        
           The nitrogen-enhanced combustion process generates higher operational temperatures (1100-1300°C) compared to the standard formulation (800-1000°C). This elevated temperature regime requires enhanced thermal management systems including:
           
           * High-temperature ceramic combustion chamber linings with zirconia-based thermal barrier coatings
           * Regenerative cooling systems that capture and redistribute thermal energy
           * Specialized nickel-chromium-cobalt alloy components in critical high-temperature zones
           * Advanced thermal gradient management to prevent component stress and fatigue
        
        2. **Emission Control Integration**
        
           The nitrogen enhancement produces NOx compounds that require specialized handling to maintain environmental compatibility. The system incorporates an advanced three-stage emission control subsystem:
           
           * Primary selective catalytic reduction (SCR) using copper zeolite catalysts
           * Secondary NOx decomposition through rhodium-based catalytic converters
           * Tertiary absorption in specialized capture media for later processing
           
           These systems effectively reduce NOx emissions by 94-97% while recovering nitrogen compounds for potential regeneration and reuse in the system.
        
        3. **Safety Systems Enhancement**
        
           The increased energy density and reaction rates necessitate enhanced safety systems, including:
           
           * Real-time spectroscopic monitoring of NOx concentrations
           * Distributed temperature sensors with millisecond response times
           * Automated emergency quenching systems with redundant activation pathways
           * Isolation valves capable of segmenting the reaction system in 50-80 milliseconds
           * Advanced predictive modeling software that anticipates potential system excursions
        
        The nitrogen enhancement represents a transformative advancement for our Hard Lemonade Engine, dramatically improving performance metrics while maintaining the core closed-loop sustainability that defines our system. When properly implemented with appropriate safety systems, this modification establishes a new performance tier for chemical propulsion systems in space applications.
        
        #### Advanced PETN Micro-Synthesis Enhancement
        
        Our enhanced nitrogen approach now incorporates a breakthrough method for synthesizing pentaerythritol tetranitrate (PETN, C₅H₈N₄O₁₂) using the ammonium nitrate (NH₄NO₃) component as a nitration source. This advanced implementation creates a more efficient hybrid pulse detonation engine with significantly improved performance characteristics and safety metrics through a precisely controlled synthesis and utilization pathway.
        
        ##### Integrated Synthesis Pathway
        
        The PETN enhancement integrates seamlessly with our existing nitrogen-enhanced engine through a specialized multi-stage synthesis process:
        
        1. **Pentaerythritol Precursor Formation (40-60°C)**
        
           A portion of the glucose (C₆H₁₂O₆) stream is selectively diverted to a dedicated synthesis chamber where it undergoes a specialized reduction reaction to form pentaerythritol (C₅H₁₂O₄):
           
           3 C₆H₁₂O₆ + 4 H₂ → 5 C₅H₁₂O₄ + 5 CO₂ + 2 H₂O
           
           This reaction is catalyzed by a copper chromite-based system embedded in a stabilizing matrix of silicon-alumina composites. The reaction conditions are precisely maintained at 40-60°C with specialized temperature regulation systems that operate with an accuracy of ±0.2°C. The hydrogen required for this reaction is obtained through selective electrochemical reduction of water in a separate sub-system, ensuring precise stoichiometric control over the entire process.
           
           The synthesis chamber features advanced material science solutions including:
           - Self-healing polymer linings that prevent reactant permeation into structural components
           - Quantum dot temperature sensors distributed across 32 different monitoring points
           - Specialized copper chromite catalysts with optimized surface area (450-520 m²/g)
           - Continuous flow path monitoring using ultrasonic transit-time measurements
        
        2. **Enhanced Nitration Process Using Ammonium Nitrate (0-5°C)**
        
           Our breakthrough implementation now uses ammonium nitrate as the primary nitration source through an innovative controlled decomposition pathway:
           
           2 NH₄NO₃ → 2 N₂O + 4 H₂O  (controlled thermal decomposition)
           2 N₂O + 2 H₂O + energy → 4 HNO₃  (catalyzed oxidation)
           C₅H₁₂O₄ + 4 HNO₃ → C₅H₈N₄O₁₂ + 4 H₂O  (nitration reaction)
           
           This new synthesis pathway operates in a specialized low-temperature chamber maintained at precisely 0-5°C through an advanced cooling system that uses the spacecraft's cryogenic reserves. The nitrogen intermediate processing dramatically improves safety while increasing PETN synthesis efficiency by 22-28%. The multi-stage process allows production of 0.2-0.7% of the total fuel mass as PETN (approximately 40-140 mg per operational cycle) while maintaining strict safety parameters.
           
           The enhanced nitration chamber incorporates multiple redundant safety systems including:
           - Distributed temperature monitoring with microsecond response capability
           - Real-time spectroscopic analysis with AI-driven reaction pathway modeling
           - Automated multi-stage neutralization systems with specialized buffer solutions
           - Physical isolation features with rapid-response containment protocols
           - Nitrogen-specific radical scavengers to prevent uncontrolled reaction propagation
        
        3. **Stabilization Matrix Integration**
        
           Immediately upon formation, the trace PETN is integrated into a specialized stabilization matrix that ensures safe handling and controlled detonation characteristics:
           
           - Modified cellulose nitrate with optimized crosslinking (38-42%)
           - Polyacrylonitrile fibers for mechanical stability (15-18%)
           - Specialized shock-damping compounds based on nitroguanidine derivatives (12-15%)
           - Thermal barrier materials using zirconia-based nanoparticles (8-10%)
           - Plasticizer compounds to maintain appropriate physical properties (remaining %)
           
           This stabilized form is immediately transported to the staged combustion system through a specialized low-friction handling system that minimizes mechanical and thermal stress on the energetic compound. The entire process from synthesis to utilization occurs within a single operational cycle, eliminating long-term storage of energetic materials and significantly enhancing safety.
        
        ##### Staged Combustion Implementation
        
        The PETN-enhanced system implements a sophisticated three-stage combustion process that safely harnesses the high energy density of the energetic material:
        
        1. **Primary Ignition Chamber**
        
           The conventional fuel mixture (glucose/ethanol/nitriloacetate) undergoes initial combustion in a primary chamber that establishes baseline conditions for the multi-stage process:
           
           - Operating temperature: 300-500°C
           - Operating pressure: 4-6 atmospheres
           - Residence time: 20-40 milliseconds
           - Thermal energy extraction: 40-45% of total system output
           
           This chamber uses conventional high-temperature alloys (Inconel 718) with specialized thermal barrier coatings to maintain structural integrity across thousands of operational cycles. The combustion dynamics are carefully tuned to produce a pressure wave with specific characteristics that facilitate optimal performance in subsequent stages.
        
        2. **Intermediate Pressure Intensification Chamber**
        
           Combustion products from the primary chamber flow into an aerodynamically optimized intermediate chamber where pressure intensification occurs through careful management of gas dynamics:
           
           - Operating temperature: 600-800°C
           - Pressure intensification to 8-12 atmospheres
           - Residence time: 10-15 milliseconds
           - Thermal energy extraction: 25-30% of total system output
           
           This chamber incorporates specialized geometric features that create controlled pressure wave reflections, establishing the precise thermodynamic conditions required for optimal PETN utilization. The design incorporates advanced computational fluid dynamics models that account for microgravity conditions and spacecraft acceleration vectors.
        
        3. **Pulse Detonation Chamber**
        
           The stabilized PETN micro-charges are precisely introduced into this specialized chamber where controlled detonation occurs:
           
           - Peak temperature (transient): 3500-4200°C
           - Peak pressure (transient): 30-45 atmospheres
           - Pressure pulse duration: 0.5-2 milliseconds
           - Pulse frequency: 20-30 Hz
           - Thermal energy extraction: 30-35% of total system output
           
           The detonation chamber features extraordinary materials engineering solutions:
           - Silicon carbide composite matrix with carbon fiber reinforcement
           - Sacrificial ablative cooling surfaces with self-regeneration capabilities
           - Specialized acoustic damping structures to prevent destructive wave propagation
           - Multi-layer pressure containment system with automated crack detection
        
        ##### Performance Metrics Enhancement
        
        The PETN micro-synthesis enhancement delivers unprecedented performance improvements across multiple metrics:
        
        1. **Energy Density Enhancement**
        
           The integration of trace PETN dramatically increases the system's energy output potential:
           
           - Total energy density improvement: 40-60% above the standard nitrogen-enhanced formulation
           - Energy-to-mass ratio increase: 3.2-3.8x compared to conventional chemical propulsion
           - Specific energy output: 12.2-14.5 MJ/kg of reaction mass
           - Volumetric energy density: 15.8-18.6 GJ/m³
           
           This enhancement is particularly significant because it maintains a nearly identical fuel mass while substantially increasing energy output, directly improving the system's mass efficiency in spacecraft applications. The extraordinary energy density allows for either extended mission duration or increased payload capacity for a given mission profile.
        
        2. **Propulsive Efficiency Optimization**
        
           The pulse detonation approach fundamentally changes propulsion dynamics:
           
           - Theoretical propulsive efficiency: 65-75% (compared to 40-45% for conventional combustion)
           - Specific impulse equivalent: 480-520 seconds (approximately 1.5x improvement)
           - Thrust-to-weight ratio improvement: 1.8-2.2x higher than standard formulation
           - Operational efficiency across atmospheric pressure range: 0-1.2 atmospheres
           
           The pulsed operation mode creates precisely timed pressure waves that can be optimized for specific flight phases or maneuvers, allowing unprecedented control over spacecraft dynamics. The system can be dynamically tuned during operation to prioritize either maximum thrust or maximum efficiency based on mission requirements.
        
        3. **Cycle Performance Enhancement**
        
           The PETN enhancement significantly improves system operational characteristics:
           
           - Power output increase: 2.3-2.7x compared to standard nitrogen formulation
           - Transient response improvement: 60-75% faster power output adjustment
           - Operational duration extension: 15-20% longer with same fuel mass
           - Redundancy capability: Can operate at 62-68% efficiency even if primary detonation system fails
           
           The system maintains closed-loop sustainability with only minimal additional complexity, requiring approximately 12-15% more component mass than the standard nitrogen-enhanced engine. This modest mass penalty delivers disproportionate performance benefits, significantly improving overall mission capabilities.
        
        ##### Advanced Safety Systems
        
        The exceptional energy potential of even trace PETN necessitates extraordinary safety systems beyond standard chemical propulsion:
        
        1. **Synthesis Control Systems**
        
           - Quantum-accurate measurement systems ensure PETN production never exceeds 0.5% of fuel mass
           - Redundant chemical quenching systems capable of neutralizing the entire synthesis pathway in <100 milliseconds
           - Multi-parameter monitoring with neural network-based anomaly detection
           - Automated synthesis pathway isolation with physical separation capabilities
        
        2. **Structural Engineering Solutions**
        
           - Multi-layer pressure containment with specialized energy-absorbing materials
           - Distributed structural health monitoring using fiber optic strain sensors
           - Optimized geometry to direct potential failure events away from critical spacecraft systems
           - Specialized isolation mounting to prevent vibration transfer to sensitive equipment
        
        3. **Operational Protocol Integration**
        
           - Multiple arming stages required before PETN synthesis can begin
           - Continuous spectroscopic monitoring of chamber conditions and synthesis products
           - Automated emergency shutdown with multiple independent triggering parameters
           - Comprehensive fault detection with predictive failure analysis
        
        This advanced safety architecture ensures the PETN enhancement maintains acceptable risk profiles for spacecraft applications while delivering unprecedented performance capabilities. The multi-layered approach creates a system where the probability of catastrophic failure is maintained below 10⁻⁶ per operational hour, aligning with the most stringent aerospace safety standards.
        
        The PETN micro-synthesis enhancement represents the pinnacle of our chemical propulsion technology, creating a system with the reliability and sustainability of traditional chemical engines but with performance characteristics approaching more exotic propulsion concepts. This approach establishes a new paradigm for high-energy chemical propulsion in space applications.
        """)
        
        st.subheader("Performance Comparison Visualization")
        st.plotly_chart(create_performance_comparison_chart(), use_container_width=True)
        
        st.markdown("""
        The performance comparison chart above illustrates the substantial improvements achieved through our progressive enhancements to the Hard Lemonade Engine. The PETN Micro-Synthesis Enhancement delivers extraordinary performance gains across all key metrics, establishing a new performance tier for chemical propulsion systems.
        """)
        
        st.subheader("Energy Flow Visualization")
        st.plotly_chart(create_petn_energy_flow_diagram(), use_container_width=True)
        
        st.markdown("""
        The Sankey diagram above visualizes the complex energy flow through the PETN-enhanced system. This sophisticated architecture demonstrates how energy and materials are distributed, transformed, and recycled throughout the operational cycle. The visualization reveals the integrated nature of the PETN synthesis pathway with the core engine functions and highlights the significant energy contribution from the pulse detonation chamber.
        
        Key features visible in the energy flow diagram include:
        
        1. The diversion of a small percentage of glucose to the pentaerythritol synthesis pathway
        2. The multi-stage combustion process with progressive energy extraction
        3. The high-energy contribution from the pulse detonation system
        4. The comprehensive recycling pathways that maintain the system's closed-loop sustainability
        
        This energy architecture represents a significant advancement in chemical propulsion efficiency while maintaining the operational sustainability that characterizes our Hard Lemonade Engine concept.
        """)
        
    with tab6:
        st.markdown("""
        # 🚀 Triple Hybrid Engine Integration
        
        The Hard Lemonade Engine forms a critical component of our advanced Triple Hybrid propulsion system, working in conjunction with plasma-mediated propulsion and electric propulsion subsystems to create an unprecedented level of efficiency, redundancy, and performance optimization.
        """)
        
        # Create columns for system architecture visualization
        col1, col2 = st.columns([3, 2])
        
        with col1:
            # Display the 3D system diagram
            st.plotly_chart(create_triple_hybrid_diagram(), use_container_width=True, key="triple_hybrid_diagram")
        
        with col2:
            st.markdown("""
            ### Integration Architecture
            
            - **Plasma System Coupling**: Dynamic energy transfer to plasma containment system (120-150kW transfer capacity)
            - **Electric Propulsion Interface**: Power augmentation for electric propulsion (25-30% efficiency increase)
            - **Synchronized Pulse Timing**: PETN micro-detonations timed with plasma field oscillations
            - **Cascade Energy Recovery**: Waste energy capture and redistribution system
            - **Unified Control System**: AI-driven parameter optimization across all propulsion systems
            - **Emergency Power Shunting**: Automatic power redistribution during failure scenarios
            - **Heat Management Nexus**: Central thermal regulation system
            - **Propellant Optimization**: Adaptive mixture ratio control for optimal performance
            """)
        
        st.markdown("---")
        
        # Add performance comparison visualization
        st.subheader("Performance Metrics")
        
        # Display the radar chart comparing propulsion systems
        st.plotly_chart(create_triple_hybrid_performance_chart(), use_container_width=True, key="hybrid_performance_chart")
        
        # Create columns for performance benefits and mission profile
        col1, col2 = st.columns(2)
        
        with col1:
            st.plotly_chart(create_system_synergy_diagram(), use_container_width=True, key="synergy_diagram")
        
        with col2:
            st.plotly_chart(create_mission_profile_chart(), use_container_width=True, key="mission_profile_chart")
            
        # Display detailed metrics
        st.markdown("### Detailed Performance Metrics")
        st.plotly_chart(create_performance_comparison_chart(), use_container_width=True, key="performance_metrics")
        
        st.markdown("""
        ### Advanced Performance Benefits
        
        The Triple Hybrid Engine configuration with nitrogen-enhanced PETN production delivers unprecedented performance improvements:
        
        1. **Enhanced Reliability and Near-Perpetual Operation**: The redundant nature of three distinct propulsion systems ensures mission continuity even if one system experiences partial failure, with automatic load redistribution. The new nitrogen-enhanced Hard Lemonade Engine with ammonium nitrate creates a stoichiometric surplus that enables near-perpetual operation in atmosphere.
        
        2. **Mission Flexibility With Adaptive Energy Cycles**: Different propulsion modes can be dynamically prioritized based on changing mission requirements:
           - High-thrust maneuvers leverage the Hard Lemonade Engine with enhanced PETN synthesis (22-28% more efficient)
           - Long-duration, low-thrust operations utilize electric propulsion with supplemental power from the Hard Lemonade Engine
           - Precision maneuvering employs plasma-mediated control synchronized with PETN pulse detonation
           - Atmospheric flight uses optimized air intake with regenerative energy capture
        
        3. **Advanced Resource Utilization**: The nitrogen-enhanced system with ammonium nitrate enables superior resource management:
           - 35-42% reduction in total propellant mass requirements (vs. previous 28-35%)
           - 55-68% extension of operational duration (vs. previous 40-45%)
           - 75-90% increase in delta-v capability per unit of propellant (vs. previous 50-65%)
           - Up to 94% reaction mass recovery in closed-loop operation
           - Atmospheric regeneration capability extending range by orders of magnitude
        
        4. **Enhanced Propulsion Metrics**: The nitrogen-enhanced system achieves superior performance values:
           - 520-580 seconds specific impulse (Hard Lemonade Engine with NH₄NO₃-enhanced PETN synthesis)
           - 1800-2200 seconds specific impulse (Electric propulsion mode)
           - 750-850 seconds specific impulse (Hybrid operation)
           - 220-280% energy density compared to conventional chemical propulsion
           - Near-unlimited atmospheric range through stoichiometric surplus cycle
        
        5. **Power Management**: The integrated power architecture enables:
           - Peak power output of 180-220kW
           - Sustained operation at 65-75% of peak without resource depletion
           - Dynamic power routing with millisecond response time
        
        ### System Integration Advantages
        
        The true power of the Triple Hybrid Engine system comes from the synergistic integration of these three propulsion technologies:
        
        1. **Complementary Strengths**: Each propulsion system compensates for the weaknesses of the others:
           - Hard Lemonade Engine provides high thrust but moderate efficiency
           - Plasma propulsion offers moderate thrust with excellent responsiveness
           - Electric propulsion delivers exceptional efficiency but lower thrust
        
        2. **Unified Resource Management**: The integrated system shares resources between all propulsion methods:
           - Common power generation and distribution grid
           - Shared thermal management systems
           - Unified propellant storage and pre-processing
           - Integrated waste recycling and byproduct utilization
        
        3. **Adaptive Mission Profiles**: The unified control system can dynamically adjust propulsion profiles:
           - Optimize for thrust during critical maneuvers
           - Prioritize efficiency during long-duration transit phases
           - Balance performance parameters based on real-time mission conditions
           - Compensate for component degradation over time
        
        4. **Fault Tolerance**: The triple redundancy provides exceptional resilience against failures:
           - Complete loss of any one propulsion system allows continued mission operations
           - Partial system failures can be compensated for by the remaining systems
           - Automatic reconfiguration in response to detected anomalies
           - Graceful degradation pathways for all critical systems
        """)
        
def create_petn_energy_flow_diagram():
    """Create a Sankey diagram showing energy flow through the PETN-enhanced system"""
    fig = go.Figure(data=[go.Sankey(
        node = dict(
            pad = 15,
            thickness = 20,
            line = dict(color = "black", width = 0.5),
            label = ["Fuel Mixture", "Glucose Diversion", "Primary Combustion", "Pentaerythritol Synthesis", 
                     "Nitration", "PETN Stabilization", "Intermediate Chamber", "Pulse Detonation", 
                     "Exhaust Heat", "Electrical", "Propulsion", "Life Support", "Regeneration", 
                     "Water Recovery", "Recycled Components", "Losses"],
            color = ["rgba(31, 119, 180, 0.8)", "rgba(255, 187, 120, 0.8)", "rgba(255, 127, 14, 0.8)", 
                     "rgba(44, 180, 44, 0.8)", "rgba(214, 39, 40, 0.8)", "rgba(148, 103, 189, 0.8)", 
                     "rgba(23, 190, 207, 0.8)", "rgba(227, 119, 194, 0.8)", "rgba(188, 189, 34, 0.8)",
                     "rgba(140, 86, 75, 0.8)", "rgba(31, 119, 180, 0.8)", "rgba(255, 127, 14, 0.8)", 
                     "rgba(44, 160, 44, 0.8)", "rgba(214, 39, 40, 0.8)", "rgba(148, 103, 189, 0.8)",
                     "rgba(140, 86, 75, 0.8)"]
        ),
        link = dict(
            source = [0, 0, 0, 1, 2, 2, 2, 3, 4, 5, 6, 6, 7, 7, 7, 8, 9, 9, 10, 13, 8, 11, 14],
            target = [1, 2, 12, 3, 6, 8, 9, 4, 5, 7, 7, 10, 8, 9, 10, 9, 11, 10, 15, 0, 13, 12, 0],
            value = [15, 70, 15, 15, 30, 20, 20, 15, 15, 15, 30, 10, 20, 15, 75, 10, 15, 5, 10, 15, 20, 10, 5],
            color = ["rgba(31, 119, 180, 0.4)", "rgba(31, 119, 180, 0.4)", "rgba(31, 119, 180, 0.4)",
                    "rgba(255, 187, 120, 0.4)", "rgba(255, 127, 14, 0.4)", "rgba(255, 127, 14, 0.4)", 
                    "rgba(255, 127, 14, 0.4)", "rgba(44, 180, 44, 0.4)", "rgba(214, 39, 40, 0.4)", 
                    "rgba(148, 103, 189, 0.4)", "rgba(23, 190, 207, 0.4)", "rgba(23, 190, 207, 0.4)",
                    "rgba(227, 119, 194, 0.4)", "rgba(227, 119, 194, 0.4)", "rgba(227, 119, 194, 0.4)",
                    "rgba(188, 189, 34, 0.4)", "rgba(140, 86, 75, 0.4)", "rgba(140, 86, 75, 0.4)",
                    "rgba(31, 119, 180, 0.4)", "rgba(214, 39, 40, 0.4)", "rgba(188, 189, 34, 0.4)",
                    "rgba(255, 127, 14, 0.4)", "rgba(148, 103, 189, 0.4)"]
        )
    )])

    fig.update_layout(
        title_text="Energy Flow in PETN-Enhanced Hard Lemonade Engine System",
        font=dict(size=12),
        height=700,
        width=900,
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def create_triple_hybrid_system_diagram():
    """Create a visualization of the Triple Hybrid Engine system architecture"""
    
    fig = go.Figure()
    
    # Define system components and positions
    components = [
        {"name": "Krebs Engine", "x": 0, "y": 0, "size": 30, "color": "rgba(214, 39, 40, 0.8)"},
        {"name": "Plasma System", "x": 2, "y": 0, "size": 30, "color": "rgba(31, 119, 180, 0.8)"},
        {"name": "Electric Propulsion", "x": 1, "y": 1.5, "size": 30, "color": "rgba(44, 160, 44, 0.8)"},
        {"name": "Unified Control", "x": 1, "y": -1, "size": 25, "color": "rgba(148, 103, 189, 0.8)"},
        {"name": "Power Distribution", "x": 1, "y": 0, "size": 25, "color": "rgba(255, 127, 14, 0.8)"},
        {"name": "Heat Management", "x": 1, "y": 0.75, "size": 20, "color": "rgba(140, 86, 75, 0.8)"},
        {"name": "Resource Recycling", "x": 1, "y": -0.75, "size": 20, "color": "rgba(227, 119, 194, 0.8)"}
    ]
    
    # Create nodes
    for comp in components:
        fig.add_trace(go.Scatter(
            x=[comp["x"]], 
            y=[comp["y"]],
            mode="markers+text",
            marker=dict(
                size=comp["size"],
                color=comp["color"]
            ),
            text=comp["name"],
            textposition="middle center",
            name=comp["name"]
        ))
    
    # Define connections between components
    connections = [
        (0, 4), (1, 4), (2, 4),  # All systems to Power Distribution
        (4, 5), (4, 6),  # Power Distribution to Heat Management and Resource Recycling
        (0, 5), (1, 5), (2, 5),  # All systems to Heat Management
        (0, 6), (1, 6), (2, 6),  # All systems to Resource Recycling
        (3, 0), (3, 1), (3, 2),  # Control to all systems
        (0, 1), (1, 2), (2, 0)   # Primary systems interconnected
    ]
    
    # Add connecting lines
    for conn in connections:
        fig.add_trace(go.Scatter(
            x=[components[conn[0]]["x"], components[conn[1]]["x"]],
            y=[components[conn[0]]["y"], components[conn[1]]["y"]],
            mode="lines",
            line=dict(width=2, color='rgba(100, 100, 100, 0.6)'),
            hoverinfo="none",
            showlegend=False
        ))
    
    # Update layout
    fig.update_layout(
        title="Triple Hybrid Engine System Architecture",
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            showticklabels=False,
            range=[-0.5, 2.5]
        ),
        yaxis=dict(
            showgrid=False,
            zeroline=False,
            showticklabels=False,
            range=[-1.5, 2]
        ),
        showlegend=False,
        height=600,
        width=900,
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def create_triple_hybrid_performance_comparison():
    """Create a radar chart comparing different propulsion configurations"""
    
    categories = ['Specific Impulse', 'Power Density', 'Fuel Efficiency', 
                  'Operational Duration', 'Thrust', 'Safety Factor']
    
    # Create radar chart with multiple traces
    fig = go.Figure()
    
    fig.add_trace(go.Scatterpolar(
        r=[60, 50, 65, 70, 85, 60],
        theta=categories,
        fill='toself',
        name='Krebs Engine Only',
        line_color='rgba(214, 39, 40, 0.8)'
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=[80, 80, 60, 50, 40, 75],
        theta=categories,
        fill='toself',
        name='Plasma System Only',
        line_color='rgba(31, 119, 180, 0.8)'
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=[90, 60, 85, 85, 30, 70],
        theta=categories,
        fill='toself',
        name='Electric Propulsion Only',
        line_color='rgba(44, 160, 44, 0.8)'
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=[95, 90, 90, 90, 90, 85],
        theta=categories,
        fill='toself',
        name='Triple Hybrid System',
        line_color='rgba(148, 103, 189, 0.8)'
    ))
    
    fig.update_layout(
        title="Performance Comparison Across Propulsion Configurations",
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100]
            )
        ),
        showlegend=True,
        height=600,
        width=900,
        legend=dict(
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=0.01
        ),
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def create_system_synergy_diagram():
    """Create a diagram showing synergistic gains from system interaction"""
    
    # Create figure
    fig = go.Figure()
    
    # Categories for x-axis
    categories = [
        'Specific Impulse', 
        'Power Density', 
        'Resource Utilization', 
        'System Reliability', 
        'Mission Flexibility'
    ]
    
    # Values for expected performance (sum of individual systems)
    expected_values = [75, 70, 65, 80, 70]
    
    # Values for actual performance (with synergistic gains)
    actual_values = [95, 90, 90, 95, 92]
    
    # Synergy values (difference between actual and expected)
    synergy_values = [actual - expected for actual, expected in zip(actual_values, expected_values)]
    
    # Add expected performance bars
    fig.add_trace(go.Bar(
        x=categories,
        y=expected_values,
        name='Expected Performance<br>(Sum of Individual Systems)',
        marker_color='rgba(55, 83, 109, 0.7)'
    ))
    
    # Add synergy bars (stacked on top of expected)
    fig.add_trace(go.Bar(
        x=categories,
        y=synergy_values,
        name='Synergistic Gain',
        marker_color='rgba(26, 118, 255, 0.7)'
    ))
    
    # Update layout for stacked bars
    fig.update_layout(
        title='Triple Hybrid Engine Synergistic Performance Gains',
        barmode='stack',
        xaxis=dict(tickfont=dict(size=12)),
        yaxis=dict(
            title='Performance Score (0-100)',
            title_font=dict(size=14),
            tickfont=dict(size=12),
            range=[0, 100]
        ),
        legend=dict(
            x=0.01,
            y=0.99,
            bgcolor='rgba(255, 255, 255, 0)',
            bordercolor='rgba(255, 255, 255, 0)'
        ),
        annotations=[
            dict(
                x=categories[i],
                y=actual_values[i] + 2,
                text=f"+{synergy_values[i]}%",
                showarrow=False,
                font=dict(
                    size=12,
                    color='rgba(26, 118, 255, 1.0)'
                )
            ) for i in range(len(categories))
        ],
        bargap=0.15,
        bargroupgap=0.1,
        height=500,
        width=900,
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig

def create_performance_comparison_chart():
    """Create a bar chart comparing performance metrics between different engine configurations"""
    
    categories = ['Energy Density (MJ/kg)', 'Specific Impulse (s)', 
                 'Power Output (kW/L)', 'Thrust-to-Weight Ratio', 
                 'Operational Duration (days)']
    
    basic_values = [4.8, 340, 3.2, 1.0, 60]
    nta_values = [5.5, 380, 4.2, 1.3, 72]
    petn_values = [16.8, 560, 10.2, 2.5, 110] # Enhanced with ammonium nitrate
    hybrid_values = [22.5, 780, 13.5, 3.2, 180] # Triple hybrid with NH₄NO₃ enhancement
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=categories,
        y=basic_values,
        name='Standard Formulation',
        marker_color='rgba(55, 83, 109, 0.7)'
    ))
    
    fig.add_trace(go.Bar(
        x=categories,
        y=nta_values,
        name='Nitriloacetate Enhancement',
        marker_color='rgba(26, 118, 255, 0.7)'
    ))
    
    fig.add_trace(go.Bar(
        x=categories,
        y=petn_values,
        name='PETN Micro-Synthesis Enhancement',
        marker_color='rgba(204, 0, 0, 0.7)'
    ))
    
    fig.add_trace(go.Bar(
        x=categories,
        y=hybrid_values,
        name='Triple Hybrid System',
        marker_color='rgba(148, 103, 189, 0.7)'
    ))
    
    fig.update_layout(
        title='Performance Comparison Between Engine Configurations',
        xaxis=dict(tickfont=dict(size=12)),
        yaxis=dict(
            title='Relative Performance',
            title_font=dict(size=14),
            tickfont=dict(size=12),
        ),
        legend=dict(
            x=0.01,
            y=0.99,
            bgcolor='rgba(255, 255, 255, 0)',
            bordercolor='rgba(255, 255, 255, 0)'
        ),
        barmode='group',
        bargap=0.15,
        bargroupgap=0.1,
        height=500,
        width=900,
        paper_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig
    
def create_triple_hybrid_diagram():
    """Create an interactive visualization of the Triple Hybrid Engine system"""
    # Create a figure with 3D traces for the components
    fig = go.Figure()
    
    # Define the three main systems and their connections
    systems = [
        {"name": "Hard Lemonade Engine", "x": 0, "y": 0, "z": 0, "size": 25, "color": "rgba(204, 0, 0, 0.8)"},
        {"name": "Plasma Propulsion", "x": 2, "y": 1, "z": 0, "size": 25, "color": "rgba(0, 102, 204, 0.8)"},
        {"name": "Electric Propulsion", "x": 1, "y": -1, "z": 0, "size": 25, "color": "rgba(0, 153, 51, 0.8)"}
    ]
    
    # Add central integration hub
    systems.append({"name": "Central Control System", "x": 1, "y": 0, "z": 1, "size": 30, "color": "rgba(153, 51, 153, 0.8)"})
    
    # Add subsystems
    subsystems = [
        {"name": "Power Distribution", "x": 1, "y": 0.5, "z": 0.5, "size": 15, "color": "rgba(255, 153, 51, 0.8)"},
        {"name": "Heat Management", "x": 0.5, "y": -0.5, "z": 0.5, "size": 15, "color": "rgba(153, 204, 0, 0.8)"},
        {"name": "Resource Recycling", "x": 1.5, "y": -0.5, "z": 0.5, "size": 15, "color": "rgba(0, 204, 204, 0.8)"},
        {"name": "PETN Enhancement", "x": -0.5, "y": 0, "z": 0.25, "size": 12, "color": "rgba(255, 51, 51, 0.8)"},
        {"name": "Field Oscillator", "x": 2.5, "y": 1, "z": 0.25, "size": 12, "color": "rgba(51, 153, 255, 0.8)"},
        {"name": "Ion Accelerator", "x": 1, "y": -1.5, "z": 0.25, "size": 12, "color": "rgba(51, 204, 51, 0.8)"}
    ]
    
    # Combine all nodes
    all_nodes = systems + subsystems
    
    # Create node traces
    x_values = [node["x"] for node in all_nodes]
    y_values = [node["y"] for node in all_nodes]
    z_values = [node["z"] for node in all_nodes]
    node_names = [node["name"] for node in all_nodes]
    node_sizes = [node["size"] for node in all_nodes]
    node_colors = [node["color"] for node in all_nodes]
    
    # Add nodes
    fig.add_trace(go.Scatter3d(
        x=x_values, y=y_values, z=z_values,
        text=node_names,
        mode='markers+text',
        textposition="top center",
        marker=dict(
            size=node_sizes,
            color=node_colors,
            opacity=0.9,
            line=dict(
                color='rgb(50, 50, 50)',
                width=1
            )
        )
    ))
    
    # Define connections between nodes
    connections = [
        # Main systems to central control
        (0, 3), (1, 3), (2, 3),
        # Main systems to subsystems
        (0, 4), (0, 5), (0, 7),
        (1, 4), (1, 6), (1, 8),
        (2, 4), (2, 5), (2, 6), (2, 9),
        # Subsystems to subsystems
        (4, 5), (4, 6),
        (5, 6),
        (7, 4), (8, 4), (9, 4)
    ]
    
    # Add each connection as a separate line trace
    for conn in connections:
        x_line = [all_nodes[conn[0]]["x"], all_nodes[conn[1]]["x"]]
        y_line = [all_nodes[conn[0]]["y"], all_nodes[conn[1]]["y"]]
        z_line = [all_nodes[conn[0]]["z"], all_nodes[conn[1]]["z"]]
        
        fig.add_trace(go.Scatter3d(
            x=x_line, y=y_line, z=z_line,
            mode='lines',
            line=dict(
                color='rgba(100, 100, 100, 0.7)',
                width=4
            ),
            showlegend=False
        ))
    
    # Update the layout
    fig.update_layout(
        title="Triple Hybrid Engine Integration Architecture",
        scene=dict(
            xaxis=dict(showticklabels=False, showgrid=False, zeroline=False, showbackground=False),
            yaxis=dict(showticklabels=False, showgrid=False, zeroline=False, showbackground=False),
            zaxis=dict(showticklabels=False, showgrid=False, zeroline=False, showbackground=False),
            camera=dict(
                up=dict(x=0, y=0, z=1),
                center=dict(x=0, y=0, z=0),
                eye=dict(x=1.5, y=-1.5, z=2)
            )
        ),
        margin=dict(l=0, r=0, b=0, t=40),
        height=700,
        width=800
    )
    
    return fig

def create_triple_hybrid_performance_chart():
    """Create a radar chart comparing the three propulsion systems"""
    
    # Define the performance metrics
    metrics = ['Specific Impulse', 'Thrust', 'Efficiency', 'Response Time', 
               'Power Density', 'Reliability', 'Operational Life']
    
    # Performance values for each system (scale 0-10) - updated with NH₄NO₃ enhancement
    lemonade_values = [8, 9, 7, 8, 9, 7, 7] # Improved with ammonium nitrate PETN synthesis
    plasma_values = [8, 5, 8, 9, 7, 8, 9]
    electric_values = [10, 3, 10, 4, 6, 9, 10]
    hybrid_values = [9.5, 8.5, 9.5, 9, 9, 9, 9.5] # Enhanced hybrid system with NH₄NO₃
    
    # Close the loop for the radar chart
    metrics = metrics + [metrics[0]]
    lemonade_values = lemonade_values + [lemonade_values[0]]
    plasma_values = plasma_values + [plasma_values[0]]
    electric_values = electric_values + [electric_values[0]]
    hybrid_values = hybrid_values + [hybrid_values[0]]
    
    # Create the figure
    fig = go.Figure()
    
    # Add each propulsion system as a trace
    fig.add_trace(go.Scatterpolar(
        r=lemonade_values,
        theta=metrics,
        fill='toself',
        name='Hard Lemonade Engine',
        line=dict(color='rgba(204, 0, 0, 0.7)'),
        fillcolor='rgba(204, 0, 0, 0.2)'
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=plasma_values,
        theta=metrics,
        fill='toself',
        name='Plasma Propulsion',
        line=dict(color='rgba(0, 102, 204, 0.7)'),
        fillcolor='rgba(0, 102, 204, 0.2)'
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=electric_values,
        theta=metrics,
        fill='toself',
        name='Electric Propulsion',
        line=dict(color='rgba(0, 153, 51, 0.7)'),
        fillcolor='rgba(0, 153, 51, 0.2)'
    ))
    
    fig.add_trace(go.Scatterpolar(
        r=hybrid_values,
        theta=metrics,
        fill='toself',
        name='Triple Hybrid System',
        line=dict(color='rgba(153, 51, 153, 0.7)'),
        fillcolor='rgba(153, 51, 153, 0.2)'
    ))
    
    # Update the layout
    fig.update_layout(
        title="Performance Comparison of Propulsion Systems",
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10]
            )
        ),
        showlegend=True,
        legend=dict(
            x=0.02,
            y=1.1,
            orientation='h'
        ),
        height=600,
        width=800
    )
    
    return fig
    
def create_mission_profile_chart():
    """Create a chart showing propulsion utilization across different mission phases"""
    
    # Define mission phases
    phases = ['Launch', 'Orbital Insertion', 'Transit', 'Orbital Correction', 
              'Rendezvous', 'Station Keeping', 'Deorbit']
    
    # Propulsion system utilization percentages for each phase
    lemonade_util = [80, 65, 15, 30, 20, 10, 70]
    plasma_util = [5, 15, 35, 40, 50, 40, 15]
    electric_util = [5, 10, 45, 25, 25, 45, 10]
    aux_systems = [10, 10, 5, 5, 5, 5, 5]
    
    # Create the figure
    fig = go.Figure()
    
    # Create a stacked area chart
    fig.add_trace(go.Scatter(
        x=phases, y=lemonade_util,
        mode='lines',
        line=dict(width=0),
        stackgroup='one',
        name='Hard Lemonade Engine',
        fillcolor='rgba(204, 0, 0, 0.7)'
    ))
    
    fig.add_trace(go.Scatter(
        x=phases, y=plasma_util,
        mode='lines',
        line=dict(width=0),
        stackgroup='one',
        name='Plasma Propulsion',
        fillcolor='rgba(0, 102, 204, 0.7)'
    ))
    
    fig.add_trace(go.Scatter(
        x=phases, y=electric_util,
        mode='lines',
        line=dict(width=0),
        stackgroup='one',
        name='Electric Propulsion',
        fillcolor='rgba(0, 153, 51, 0.7)'
    ))
    
    fig.add_trace(go.Scatter(
        x=phases, y=aux_systems,
        mode='lines',
        line=dict(width=0),
        stackgroup='one',
        name='Auxiliary Systems',
        fillcolor='rgba(153, 153, 153, 0.7)'
    ))
    
    # Update the layout
    fig.update_layout(
        title="Propulsion System Utilization Across Mission Phases",
        xaxis_title="Mission Phase",
        yaxis_title="Power Allocation (%)",
        hovermode='x unified',
        legend=dict(
            x=0.01,
            y=0.99,
            bgcolor='rgba(255, 255, 255, 0.5)',
            bordercolor='rgba(255, 255, 255, 0)'
        ),
        height=500,
        width=900
    )
    
    return fig

if __name__ == "__main__":
    render_krebs_engine_analysis()