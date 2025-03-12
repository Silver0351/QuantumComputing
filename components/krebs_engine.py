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

def create_plasma_system_visualization():
    """Create an interactive visualization of the helium cold plasma system"""
    fig = make_subplots(specs=[[{"secondary_y": True}]])

    # Define system components
    components = ['Graphene Sheathing', 'He-F₂ Mixture', 'Ne-Ar Buffer', 'Laser Grid', 'Plasma Flow', 'Integration']
    angles = np.linspace(0, 2*np.pi, len(components))

    # Create circular layout
    x = np.cos(angles)
    y = np.sin(angles)

    # Add main system path
    fig.add_trace(
        go.Scatter(
            x=x, y=y,
            mode='lines+markers+text',
            name='Plasma System',
            text=components,
            textposition="top center",
            line=dict(color='rgba(255,100,100,0.8)', width=3),
            marker=dict(size=15, color='rgba(255,100,100,0.8)'),
        )
    )

    # Add interaction indicators
    efficiency_levels = [0.8, 0.9, 0.85, 0.95, 0.88, 0.92]  # Component efficiencies
    fig.add_trace(
        go.Scatter(
            x=x,
            y=[e + 1.5 for e in efficiency_levels],
            mode='lines+markers',
            name='Efficiency Profile',
            line=dict(color='rgba(50,150,255,0.6)', width=2),
            marker=dict(size=10, color='rgba(50,150,255,0.6)'),
        ),
        secondary_y=True
    )

    # Update layout
    fig.update_layout(
        title="Helium Cold Plasma System Integration",
        showlegend=True,
        height=600,
        width=800,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=False, zeroline=False),
        yaxis=dict(showgrid=False, zeroline=False),
    )

    return fig

def create_plasma_energy_flow():
    """Create a Sankey diagram showing energy flow in the plasma system"""
    fig = go.Figure(data=[go.Sankey(
        node = dict(
            pad = 15,
            thickness = 20,
            line = dict(color = "black", width = 0.5),
            label = ["Helium Input", "Fluorine Doping", "Neon Excitation", 
                    "Argon Buffer", "Laser Grid", "Plasma Control", "Energy Output",
                    "Heat Recovery"],
            color = ["rgba(31, 119, 180, 0.8)",  # Blue
                    "rgba(255, 127, 14, 0.8)",   # Orange
                    "rgba(44, 160, 44, 0.8)",    # Green
                    "rgba(214, 39, 40, 0.8)",    # Red
                    "rgba(148, 103, 189, 0.8)",  # Purple
                    "rgba(140, 86, 75, 0.8)",    # Brown
                    "rgba(227, 119, 194, 0.8)",  # Pink
                    "rgba(127, 127, 127, 0.8)"]  # Gray
        ),
        link = dict(
            source = [0, 1, 2, 3, 4, 5, 5],  # Indices of source nodes
            target = [1, 4, 4, 5, 5, 6, 7],  # Indices of target nodes
            value = [1.0, 0.8, 0.7, 0.9, 0.85, 0.75, 0.25],  # Flow values
            color = ["rgba(31, 119, 180, 0.4)",
                    "rgba(255, 127, 14, 0.4)",
                    "rgba(44, 160, 44, 0.4)",
                    "rgba(214, 39, 40, 0.4)",
                    "rgba(148, 103, 189, 0.4)",
                    "rgba(140, 86, 75, 0.4)",
                    "rgba(227, 119, 194, 0.4)"]
        )
    )])

    fig.update_layout(
        title=dict(
            text="Plasma System Energy Flow",
            font=dict(size=16),
            x=0.5,
            xanchor='center'
        ),
        font_size=12,
        height=500
    )

    return fig

def create_system_coupling_diagram():
    """Create visualization of the coupled Krebs-Plasma system"""
    fig = make_subplots(specs=[[{"secondary_y": True}]])

    # Define primary cycles
    krebs_cycle = ['Mix', 'Ferment', 'Esterify', 'Combust', 'Regenerate']
    plasma_cycle = ['Ionize', 'Control', 'Transfer', 'Stabilize']

    # Create main cycle coordinates
    krebs_angles = np.linspace(0, 2*np.pi, len(krebs_cycle))
    plasma_angles = np.linspace(0, 2*np.pi, len(plasma_cycle))

    # Krebs cycle points
    k_x = 2 * np.cos(krebs_angles)
    k_y = np.sin(krebs_angles)

    # Plasma cycle points
    p_x = 2 * np.cos(plasma_angles) + 4
    p_y = np.sin(plasma_angles)

    # Add Krebs cycle
    fig.add_trace(
        go.Scatter(
            x=k_x, y=k_y,
            mode='lines+markers+text',
            name='Krebs Cycle',
            text=krebs_cycle,
            textposition="top center",
            line=dict(color='rgba(50,150,255,0.8)', width=3),
            marker=dict(size=15, color='rgba(50,150,255,0.8)'),
        )
    )

    # Add Plasma cycle
    fig.add_trace(
        go.Scatter(
            x=p_x, y=p_y,
            mode='lines+markers+text',
            name='Plasma System',
            text=plasma_cycle,
            textposition="top center",
            line=dict(color='rgba(255,100,100,0.8)', width=3),
            marker=dict(size=15, color='rgba(255,100,100,0.8)'),
        )
    )

    # Add coupling lines
    coupling_points = [
        (k_x[0], k_y[0], p_x[0], p_y[0]),  # Mix - Ionize
        (k_x[2], k_y[2], p_x[1], p_y[1]),  # Esterify - Control
        (k_x[3], k_y[3], p_x[2], p_y[2]),  # Combust - Transfer
    ]

    for kx, ky, px, py in coupling_points:
        fig.add_trace(
            go.Scatter(
                x=[kx, px],
                y=[ky, py],
                mode='lines',
                name='Coupling',
                line=dict(color='rgba(100,100,100,0.5)', width=2, dash='dash'),
                showlegend=False
            )
        )

    # Update layout
    fig.update_layout(
        title="Krebs Engine - Plasma System Coupling",
        showlegend=True,
        height=600,
        width=1000,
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
    The Hard Lemonade Engine represents an innovative chemical cycle system that has been specially 
    adapted for spacecraft applications, integrating with life support systems to create a closed-loop 
    environment. The system utilizes four key components while leveraging the spacecraft's air 
    management systems.
    """)

    # Create tabs for different visualizations
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Reaction Cycle", 
        "Spacecraft Integration", 
        "Energy Flow", 
        "Chemical Analysis",
        "Plasma System"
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

        This ratio enables the following key processes:

        1. **Glucose Fermentation Process:**
        The initial fermentation process converts glucose into ethanol under carefully controlled conditions. 
        The chemical equation C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂ represents this transformation. Operating conditions 
        are maintained at 30-40°C to ensure optimal yeast activity in the microgravity environment. A sophisticated 
        pH control system utilizing the citric acid buffer maintains ideal conditions for the reaction progression. 
        The process operates under anaerobic conditions, requiring minimal oxygen input from the air management system.

        2. **Esterification Process Enhancement:**
        The esterification reaction follows the equation C₆H₈O₇ + 3 C₂H₅OH → C₁₂H₂₀O₇ + 3 H₂O, proceeding 
        at temperatures between 100-150°C for maximum yield. The process is self-catalyzed by excess citric 
        acid present in the system, eliminating the need for additional catalytic agents. Water removal is 
        achieved through integration with the spacecraft's air handling system, which helps drive the reaction 
        to completion while recovering the water for reuse in the cycle.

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
           primary functions,the ethanol component provides valuable backup capabilities for emergency 
           situations.
        """)

    with tab5:
        # Display primary plasma system visualization
        st.plotly_chart(create_plasma_system_visualization(), use_container_width=True)
        st.markdown("""
        ### 🌠 Helium Cold Plasma System

        The integration of a helium-based cold plasma system represents a significant enhancement to our 
        Hard Lemonade Engine, enabling precise control over plasma conditions through advanced laser grid 
        technology and graphene sheathing. This innovative system combines noble gases with fluorine-doped 
        graphene to create a sophisticated plasma control mechanism.

        #### Stoichiometric Analysis

        Through careful analysis and optimization, we have determined the ideal mixture ratio for the plasma system:

        ```
        4C + 0.5F₂ + 2He + 1Ne + 1Ar
        ```

        This precisely balanced composition creates a stable and controllable plasma environment through several 
        key mechanisms:
        """)

        st.markdown("""
        #### Graphene-Plasma Interface

        The foundation of our system lies in the sophisticated graphene-plasma interface. Through careful 
        fluorination, we create a modified graphene structure (C₄F) that exhibits precisely tuned optical 
        properties. This fluorinated graphene demonstrates enhanced interaction with 632.8 nm laser light, 
        enabling precise control over plasma behavior. The graphene sheathing maintains remarkable stability 
        in microgravity conditions, providing a reliable platform for plasma manipulation.

        #### Gas Mixture Dynamics

        Our gas mixture has been carefully engineered to optimize plasma stability and control:

        - Helium (50% composition) serves as the primary plasma medium, offering exceptional ionization 
          characteristics and stability. Its low atomic mass and high ionization energy create ideal 
          conditions for controlled plasma formation.

        - Neon (25% composition) plays a crucial role in the laser grid system, providing consistent 
          emission at 632.8 nm when excited. This precise wavelength matches the absorption characteristics 
          of our fluorinated graphene.

        - Argon (25% composition) acts as a stabilizing buffer, its larger atomic mass helping to dampen 
          plasma fluctuations and maintain uniform conditions throughout the system.

        - Fluorine, precisely dosed at 0.5 moles per 4 carbon atoms, enables optimal graphene doping 
          without oversaturation, maintaining the material's conductive and optical properties.
        """)

        # Add energy flow visualization
        st.plotly_chart(create_plasma_energy_flow(), use_container_width=True)
        st.markdown("""
        #### Energy Flow and System Integration

        The energy flow diagram above illustrates the sophisticated energy distribution within our plasma 
        system. The network of interactions begins with helium ionization and extends through multiple 
        stages of energy transfer and control. Each pathway represents a carefully optimized energy 
        transfer mechanism, ensuring maximum efficiency and stability.

        The helium cold plasma system enhances the Krebs Engine's capabilities through several sophisticated 
        mechanisms:

        1. **Enhanced Energy Transfer Systems**
        Our plasma-mediated energy distribution network achieves unprecedented control over thermal 
        management. The ionized noble gas mixture creates channels of precisely controlled energy 
        transfer, while the laser grid system enables dynamic adjustment of plasma density and 
        temperature. This results in significantly reduced energy losses compared to conventional 
        thermal management systems.

        2. **Advanced Control Architecture**
        The system employs a network of sensors and control mechanisms that continuously monitor plasma 
        density, temperature, and flow patterns. Real-time data analysis enables immediate adjustments 
        to laser grid patterns, optimizing plasma behavior for current conditions. The adaptive control 
        system can respond to changing power demands within milliseconds.
        """)

        # Add system coupling visualization
        st.plotly_chart(create_system_coupling_diagram(), use_container_width=True)
        st.markdown("""
        #### System Coupling and Integration

        The coupling diagram above demonstrates how the plasma system integrates with the main Krebs 
        Engine cycle. Key interaction points include:

        1. **Initial Mix and Plasma Formation**
        During the initial mixing phase of the Krebs cycle, the plasma system provides precisely 
        controlled energy input through the laser grid. This enables optimal temperature control 
        and mixing efficiency.

        2. **Esterification Enhancement**
        The plasma system's ability to create localized high-energy regions supports the 
        esterification process, while maintaining overall temperature stability through sophisticated 
        thermal management.

        3. **Combustion Support**
        During the combustion phase, the plasma system helps maintain optimal reaction conditions 
        through precise energy distribution and temperature control.

        #### Operating Parameters and Safety Protocols

        The system maintains strict control over several critical parameters to ensure safe and 
        efficient operation:

        1. **Temperature Management**
        The cold plasma operates within a carefully controlled pressure range of 1-10 Torr, while 
        the graphene interface maintains temperatures between 200-300°C during the doping process. 
        The laser grid system operates at thermally stabilized conditions to ensure consistent 
        performance.

        2. **Plasma Characteristics Control**
        Electron density in the plasma is precisely regulated through the laser grid system, while 
        ion temperature is kept within the cold plasma regime. The noble gas buffer mixture provides 
        enhanced stability through careful pressure and composition control.

        3. **Safety Systems Integration**
        Multiple containment layers and redundant control systems ensure safe operation under all 
        conditions. Emergency shutdown protocols can be triggered automatically if any parameters 
        exceed safe limits, while backup systems maintain essential functions during shutdown 
        procedures.

        The integration of this advanced plasma system with the Hard Lemonade Engine creates a 
        sophisticated hybrid system capable of unprecedented control over reaction conditions and 
        energy transfer processes. The combination of noble gas plasma, laser grid technology, and 
        fluorinated graphene enables precise manipulation of reaction environments while maintaining 
        high efficiency and safety standards.
        """)

if __name__ == "__main__":
    render_krebs_engine_analysis()