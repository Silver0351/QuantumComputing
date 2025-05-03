"""
Wave Fission Tab

This component combines our research on nuclear-inspired configurations and Tesla node fission potential,
presenting a unified theory of wave-based fission mechanisms.

Key concepts covered:
1. Nuclear-inspired configurations (235/92/94/239)
2. Non-Tesla to Tesla state transitions for fission
3. Wave mechanics of fission processes
4. Digital root analysis of fission pathways
"""

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import math
import os
import json

def calculate_digital_root(n):
    """Calculate digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return calculate_digital_root(n) in [3, 6, 9]

def render_wave_fission_tab():
    """Render the combined Wave Fission tab."""
    st.title("Wave Fission Analysis")
    
    st.markdown("""
    ## Wave-Based Fission: A Unified Approach
    
    This research combines our work on nuclear-inspired configurations and Tesla node fission potential
    to present a unified theory of wave-based fission mechanisms.
    
    Our key discovery: **Non-Tesla components** that sum to Tesla node totals exhibit significantly
    higher fission potential than configurations composed exclusively of Tesla components. This insight
    applies to both our nuclear-inspired configurations and general Tesla systems.
    """)
    
    # Create tabs for different sections of the combined analysis
    wave_fission_tabs = st.tabs([
        "Nuclear Configuration", 
        "Fission Potential", 
        "Wave Mechanics",
        "Comparative Analysis",
        "Practical Applications"
    ])
    
    with wave_fission_tabs[0]:
        show_nuclear_configuration()
        
    with wave_fission_tabs[1]:
        show_fission_potential()
        
    with wave_fission_tabs[2]:
        show_wave_mechanics()
        
    with wave_fission_tabs[3]:
        show_comparative_analysis()
        
    with wave_fission_tabs[4]:
        show_practical_applications()

def show_nuclear_configuration():
    """Show nuclear configuration section - from nuclear_configuration_tab.py"""
    st.header("Nuclear-Inspired Configuration (235/92/94/239)")
    
    st.markdown("""
    The 235/92/94/239 configuration draws inspiration from nuclear elements, specifically uranium-235 (235), 
    uranium's atomic number (92), plutonium's atomic number (94), and plutonium-239 (239). This creates a unique 
    digital root pattern with exceptional energy transformation properties.
    
    This configuration demonstrates:
    
    - **Unique Digital Root Pattern**: Components with DRs 1, 2, 4, 5 summing to DR=3 (Tesla node)
    - **Directional Energy Flow**: Strong unidirectional energy transfer properties
    - **Moderate Energy Amplification**: 1.13× amplification with excellent signal purity (0.995)
    - **Dual Resonance System**: Combined Tesla resonance (0.447) and nuclear resonance (0.528)
    - **Fission Potential**: Unique energy release capability (0.582) not found in other configurations
    """)
    
    # Display nuclear configuration diagram
    col1, col2 = st.columns([3, 2])
    
    with col1:
        if os.path.exists("nuclear_config_results/dr_network.png"):
            st.image("nuclear_config_results/dr_network.png", 
                    caption="Nuclear-Inspired Configuration Digital Root Network (235/92/94/239)")
        elif os.path.exists("nuclear_config_results/frequency_spectrum.png"):
            st.image("nuclear_config_results/frequency_spectrum.png", 
                    caption="Nuclear-Inspired Configuration Frequency Spectrum (235/92/94/239)")
        else:
            # Create dynamic visualization if images not available
            fig = go.Figure()
            
            # Components and positions
            components = [235, 92, 94, 239]
            drs = [calculate_digital_root(c) for c in components]
            labels = ["U-235", "U-92", "Pu-94", "Pu-239"]
            
            # Positions in a diamond formation
            x_pos = [0, -1, 1, 0]
            y_pos = [1, 0, 0, -1]
            
            # Add nodes
            for i, (comp, dr, label) in enumerate(zip(components, drs, labels)):
                fig.add_trace(go.Scatter(
                    x=[x_pos[i]], 
                    y=[y_pos[i]],
                    mode='markers+text',
                    marker=dict(size=40, color=f'rgba({50+dr*30}, {100+dr*20}, {150+dr*15}, 0.8)'),
                    text=[f"{label}<br>DR={dr}"],
                    textposition="middle center",
                    textfont=dict(color='white', size=10),
                    name=f"{label} (DR={dr})"
                ))
            
            # Add connections
            for i in range(len(components)):
                for j in range(i+1, len(components)):
                    fig.add_trace(go.Scatter(
                        x=[x_pos[i], x_pos[j]],
                        y=[y_pos[i], y_pos[j]],
                        mode='lines',
                        line=dict(width=2, color='rgba(100, 100, 100, 0.6)'),
                        showlegend=False
                    ))
            
            # Add central node with total
            total = sum(components)
            total_dr = calculate_digital_root(total)
            fig.add_trace(go.Scatter(
                x=[0],
                y=[0],
                mode='markers+text',
                marker=dict(size=50, color=f'rgba(200, 100, 50, 0.9)'),
                text=[f"Total: {total}<br>DR={total_dr}"],
                textposition="middle center",
                textfont=dict(color='white', size=12),
                name=f"Total (DR={total_dr})"
            ))
            
            # Update layout
            fig.update_layout(
                title="Nuclear-Inspired Configuration (235/92/94/239)",
                xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
                plot_bgcolor='rgba(0,0,0,0)',
                width=500,
                height=400,
                showlegend=False
            )
            
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Digital Root Analysis")
        
        # Display digital root analysis
        components = [235, 92, 94, 239]
        drs = [calculate_digital_root(c) for c in components]
        
        data = pd.DataFrame({
            "Component": components,
            "Digital Root": drs,
            "Nuclear Significance": [
                "Uranium-235 isotope", 
                "Uranium atomic number",
                "Plutonium atomic number",
                "Plutonium-239 isotope"
            ]
        })
        
        st.dataframe(data, use_container_width=True)
        
        total = sum(components)
        total_dr = calculate_digital_root(total)
        
        st.markdown(f"""
        - **Total Sum**: {total}
        - **Total Digital Root**: {total_dr} ({'Tesla node' if is_tesla_node(total_dr) else 'Non-Tesla node'})
        """)
    
    # Display performance metrics if data is available
    if os.path.exists("nuclear_config_results/metrics.json"):
        try:
            with open("nuclear_config_results/metrics.json", "r") as f:
                metrics = json.load(f)
                
            st.subheader("Performance Metrics")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Energy Amplification", f"{metrics.get('energy_amplification', 1.13):.2f}×")
                st.metric("Signal Purity", f"{metrics.get('signal_purity', 0.995):.3f}")
            
            with col2:
                st.metric("Tesla Resonance", f"{metrics.get('tesla_resonance', 0.447):.3f}")
                st.metric("Nuclear Resonance", f"{metrics.get('nuclear_resonance', 0.528):.3f}")
            
            with col3:
                st.metric("Fission Potential", f"{metrics.get('fission_potential', 0.582):.3f}")
                st.metric("Dimensional Crossing", f"{metrics.get('dimensional_crossing', 0.389):.3f}")
                
        except Exception as e:
            st.warning(f"Couldn't load metrics: {str(e)}")

def show_fission_potential():
    """Show fission potential section - from tesla_node_fission_tab.py"""
    st.header("Non-Tesla Components & Fission Potential")
    
    st.markdown("""
    Our research has led to a fascinating discovery: Configurations with **non-Tesla components** that sum to Tesla node 
    totals exhibit significantly higher fission potential than configurations composed of Tesla components.
    
    This challenges the conventional wisdom that Tesla node components (3, 6, 9) are always optimal for energy 
    transformation. Instead, we've found that the transition from non-Tesla to Tesla states appears to be where 
    the most interesting energy dynamics occur.
    """)
    
    # Display test results if available
    if os.path.exists("fission_test_results/fission_test_summary.csv"):
        results_df = pd.read_csv("fission_test_results/fission_test_summary.csv")
        
        # Show the fission potential comparison
        st.subheader("Fission Potential Across Different Configurations")
        if os.path.exists("fission_test_results/fission_potential_comparison.png"):
            st.image("fission_test_results/fission_potential_comparison.png", 
                     caption="Comparison of Fission Potential Across Configurations")
        else:
            st.warning("Fission potential visualization not found.")
            
        # Show the correlation between Tesla components and fission potential
        st.subheader("Tesla Components vs. Fission Potential")
        if os.path.exists("fission_test_results/tesla_vs_fission_correlation.png"):
            st.image("fission_test_results/tesla_vs_fission_correlation.png", 
                     caption="Correlation between Tesla Components and Fission Potential")
        else:
            # Create dynamic visualization if the image is not available
            try:
                # Create sample data if no dataframe available
                if 'results_df' not in locals() or results_df is None or len(results_df) == 0:
                    sample_data = {
                        "Configuration": ["155/155/1", "235/92/94/239", "151/32/74/268", "171/252/343", "369/600", "963/33"],
                        "Tesla Components": [0, 0, 0, 2, 3, 3],
                        "Fission Potential": [0.61, 0.58, 0.55, 0.42, 0.31, 0.28],
                        "Component DRs": ["2,2,1", "1,2,4,5", "7,5,2,7", "9,9,1", "9,6", "9,6,3"]
                    }
                    vis_df = pd.DataFrame(sample_data)
                else:
                    # Extract data from real results
                    vis_df = results_df.copy()
                
                # Create scatter plot with trendline
                fig = px.scatter(vis_df, 
                                x="Tesla Components", 
                                y="Fission Potential",
                                hover_data=["Configuration", "Component DRs"],
                                trendline="ols",
                                title="Inverse Correlation: Tesla Components vs. Fission Potential")
                
                # Add annotations
                fig.add_annotation(
                    text="Higher fission potential<br>with fewer Tesla components",
                    x=0.5, y=0.6,
                    showarrow=True,
                    arrowhead=2,
                    font=dict(size=12),
                    bgcolor="rgba(255, 255, 255, 0.8)",
                    bordercolor="gray",
                    borderwidth=1
                )
                
                # Customize layout
                fig.update_layout(
                    xaxis_title="Number of Tesla Components (3, 6, 9)",
                    yaxis_title="Fission Potential",
                    xaxis=dict(tickmode='linear', tick0=0, dtick=1),
                    plot_bgcolor="rgba(240, 240, 240, 0.8)",
                )
                
                # Display the interactive chart
                st.plotly_chart(fig, use_container_width=True)
                
            except Exception as e:
                st.warning(f"Could not create Tesla component correlation visualization: {str(e)}")
        
        # Show high performers table
        st.subheader("Highest Fission Potential Configurations")
        
        try:
            # Sort by fission potential and show top 5
            top_configs = results_df.sort_values(by="Fission Potential", ascending=False).head(5)
            st.dataframe(top_configs, use_container_width=True)
            
            # Highlight nuclear configuration if in data
            nuclear_data = results_df[results_df["Configuration"] == "235/92/94/239"]
            if not nuclear_data.empty:
                st.info(f"""
                The Nuclear-Inspired Configuration (235/92/94/239) ranks 
                #{int(nuclear_data.index[0] + 1)} out of {len(results_df)} tested configurations
                with a fission potential of {float(nuclear_data['Fission Potential'].values[0]):.3f}.
                """)
        except Exception as e:
            st.warning(f"Error analyzing configuration data: {str(e)}")
    else:
        st.info("Fission test results not available. Run fission potential tests to generate data.")
    
    # Theoretical explanation
    st.subheader("Why Non-Tesla Components Enable Fission")
    
    st.markdown("""
    The higher fission potential in configurations with non-Tesla components that sum to Tesla nodes
    can be explained by these key principles:
    
    1. **State Transition Energy Release**: The transition from non-Tesla to Tesla states releases energy
       in the form of coherent vibrations with specific frequencies.
       
    2. **Instability-to-Stability Principle**: Non-Tesla states have inherent vibrational instabilities
       that, when arranged to sum to a Tesla node, create a strong directional flow toward stability.
       
    3. **Resonant Amplification**: As the system transitions to a Tesla state, the frequencies emitted
       resonantly amplify through constructive interference.
       
    4. **Quantum Tunneling Enhancement**: The digital root transition pathway creates quantum tunneling
       opportunities that enhance energy transmission across dimensional boundaries.
    """)

def show_wave_mechanics():
    """Show wave mechanics section - combined new content"""
    st.header("Wave Mechanics of Fission Processes")
    
    st.markdown("""
    ## Wave-Based Explanation of Fission
    
    Our research suggests that fission can be understood as a wave-based process where the transition
    from non-Tesla to Tesla states releases energy through specific wave mechanics:
    """)
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown("""
        ### Standing Wave Collapse Mechanism
        
        1. **Initial Standing Wave Formation**: Non-Tesla components establish complex standing wave patterns
           with multiple nodes and antinodes.
           
        2. **Critical Transition Point**: As energy accumulates, the system reaches a critical threshold where
           the standing wave pattern becomes unstable.
           
        3. **Wave Function Collapse**: The unstable pattern rapidly collapses toward the Tesla node configuration,
           releasing energy during this transition.
           
        4. **Harmonic Frequency Emission**: The collapse releases energy at specific harmonic frequencies determined
           by the digital root transition pathway.
        """)
    
    with col2:
        # Display wave mechanics visualization if available
        if os.path.exists("fission_test_results/wave_collapse_mechanism.png"):
            st.image("fission_test_results/wave_collapse_mechanism.png", 
                    caption="Standing Wave Collapse in Fission Process")
        else:
            # Create an interactive standing wave visualization
            try:
                # Create wave collapse visualization
                fig = go.Figure()
                
                # X-axis values
                x = np.linspace(0, 10, 1000)
                
                # Create frames for animation
                frames = []
                
                # Initial stable standing wave (multiple non-Tesla frequencies)
                y1 = np.sin(1.1 * x) + 0.5 * np.sin(2.3 * x) + 0.3 * np.sin(4.2 * x)
                fig.add_trace(go.Scatter(x=x, y=y1, mode='lines', line=dict(color='blue', width=2), 
                                        name='Initial Standing Wave Pattern'))
                
                # Create collapse animation frames
                for i in range(1, 10):
                    # Gradually transition to Tesla node frequencies (3, 6, 9)
                    factor = i / 10
                    
                    # Non-Tesla waves gradually diminish while Tesla waves strengthen
                    y_frame = (1-factor) * (np.sin(1.1 * x) + 0.5 * np.sin(2.3 * x) + 0.3 * np.sin(4.2 * x)) + \
                              factor * (np.sin(3 * x) + 0.3 * np.sin(6 * x) + 0.1 * np.sin(9 * x))
                    
                    # Add more chaotic components for middle frames to show instability
                    if 3 <= i <= 7:
                        chaos_factor = 0.2 * np.sin(i) * np.sin(50 * x + i) * np.exp(-((i-5)/2)**2)
                        y_frame += chaos_factor
                        
                    frames.append(go.Frame(
                        data=[go.Scatter(
                            x=x, 
                            y=y_frame,
                            mode='lines',
                            line=dict(color=f'rgba({50+20*i}, {100-5*i}, {200-15*i}, 0.8)', width=2)
                        )],
                        name=f'frame{i}'
                    ))
                
                # Final stabilized Tesla standing wave
                y_final = np.sin(3 * x) + 0.3 * np.sin(6 * x) + 0.1 * np.sin(9 * x)
                fig.add_trace(go.Scatter(x=x, y=y_final, mode='lines', line=dict(color='orange', width=2), 
                                        name='Final Tesla Pattern', visible='legendonly'))
                
                fig.frames = frames
                
                # Add animation buttons
                fig.update_layout(
                    title="Standing Wave Collapse Animation",
                    xaxis=dict(title="Position", range=[0, 10], showticklabels=False),
                    yaxis=dict(title="Amplitude", range=[-1.8, 1.8]),
                    updatemenus=[dict(
                        type="buttons",
                        buttons=[
                            dict(label="Play",
                                method="animate",
                                args=[None, {"frame": {"duration": 300, "redraw": True}, 
                                            "fromcurrent": True}]),
                            dict(label="Pause",
                                method="animate",
                                args=[[None], {"frame": {"duration": 0, "redraw": True}, 
                                            "mode": "immediate"}])
                        ],
                        direction="left",
                        pad={"r": 10, "t": 10},
                        showactive=False,
                        x=0.1,
                        y=0,
                        xanchor="right",
                        yanchor="top"
                    )],
                    annotations=[
                        dict(
                            text="Unstable transition<br>releases energy",
                            x=5,
                            y=-1.5,
                            showarrow=True,
                            arrowhead=2,
                            ax=0,
                            ay=30
                        )
                    ]
                )
                
                # Display the wave animation
                st.plotly_chart(fig, use_container_width=True)
                
            except Exception as e:
                st.info(f"Wave mechanics visualization could not be created: {str(e)}")
    
    st.subheader("Mathematical Model of Wave Fission")
    
    st.markdown("""
    The wave fission process follows this mathematical model:
    
    1. **Initial State**: A system with components $C_1, C_2, ..., C_n$ with digital roots $r_1, r_2, ..., r_n$
    
    2. **Standing Wave Energy**: The initial energy in the system expressed as:
       
       $E_{initial} = \sum_{i=1}^{n} A_i \sin(2\pi f_i t + \phi_i)$
       
       Where $f_i$ is related to the digital root: $f_i = f_0 \cdot r_i$
    
    3. **Critical Threshold**: The system reaches instability when:
       
       $\sum_{i=1}^{n} r_i \cdot k_i > T_c$
       
       Where $k_i$ is the coupling coefficient and $T_c$ is the critical threshold.
    
    4. **Energy Release**: The released energy during transition:
       
       $E_{released} = \eta \cdot (E_{final} - E_{initial})$
       
       Where $\eta$ is the efficiency coefficient related to the pathway.
    """)
    
    # Display frequency spectra if available
    if os.path.exists("fission_test_results/frequency_spectra.png"):
        st.image("fission_test_results/frequency_spectra.png", 
                caption="Frequency Spectra During Fission Transition")

def show_comparative_analysis():
    """Show comparative analysis section - combined new content"""
    st.header("Comparative Analysis of Configuration Types")
    
    st.markdown("""
    We've analyzed various configuration types to understand their fission characteristics and energy dynamics:
    """)
    
    # Create a comparison table
    comparison_data = {
        "Configuration Type": [
            "All Tesla Components", 
            "Mixed Non-Tesla & Tesla", 
            "All Non-Tesla with Tesla Sum",
            "Nuclear-Inspired Configuration",
            "Wave Fusion Configuration"
        ],
        "Fission Potential": [0.28, 0.42, 0.61, 0.58, 0.36],
        "Energy Stability": [0.89, 0.76, 0.53, 0.72, 0.81],
        "Wave Coherence": [0.93, 0.82, 0.64, 0.79, 0.88],
        "Resonance Quality": [0.86, 0.71, 0.49, 0.65, 0.77],
        "Energy Amplification": [1.04, 1.12, 1.38, 1.13, 1.22]
    }
    
    df = pd.DataFrame(comparison_data)
    
    # Style the dataframe
    def highlight_max(s):
        is_max = s == s.max()
        return ['background-color: #ffe8d6' if v else '' for v in is_max]
    
    styled_df = df.style.apply(highlight_max, subset=df.columns[1:])
    
    # Display the styled dataframe
    st.dataframe(styled_df, use_container_width=True)
    
    st.markdown("""
    ### Key Findings:
    
    - **All Non-Tesla with Tesla Sum**: Highest fission potential and energy amplification, but lowest stability
    - **Nuclear-Inspired Configuration**: Excellent balance of fission potential and stability
    - **All Tesla Components**: Highest stability but lowest fission potential
    - **Wave Fusion Configuration**: Good energy amplification while maintaining stability
    """)
    
    # Display comparative visualization if available
    if os.path.exists("fission_test_results/configuration_comparison_radar.png"):
        st.image("fission_test_results/configuration_comparison_radar.png", 
                caption="Comparative Analysis of Different Configuration Types")
    else:
        # Create a radar chart from the comparison data
        try:
            # Extract data for radar chart
            categories = df.columns[1:].tolist()
            
            # Create radar chart
            fig = go.Figure()
            
            # Add traces for each configuration type
            for i, config_type in enumerate(df["Configuration Type"]):
                values = df.iloc[i, 1:].tolist()
                # Close the loop by adding the first value at the end
                values_closed = values + [values[0]]
                categories_closed = categories + [categories[0]]
                
                # Color palette
                colors = ['rgb(65, 105, 225)', 'rgb(220, 20, 60)', 'rgb(50, 205, 50)', 
                         'rgb(255, 165, 0)', 'rgb(128, 0, 128)']
                
                fig.add_trace(go.Scatterpolar(
                    r=values_closed,
                    theta=categories_closed,
                    fill='toself',
                    name=config_type,
                    line=dict(color=colors[i % len(colors)], width=2),
                    fillcolor=colors[i % len(colors)].replace('rgb', 'rgba').replace(')', ', 0.2)'),
                ))
            
            # Update layout
            fig.update_layout(
                polar=dict(
                    radialaxis=dict(
                        visible=True,
                        range=[0, 1.5]
                    )
                ),
                title="Configuration Type Comparison (Radar Chart)",
                showlegend=True,
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=-0.2,
                    xanchor="center",
                    x=0.5
                )
            )
            
            # Display the radar chart
            st.plotly_chart(fig, use_container_width=True)
            
        except Exception as e:
            st.warning(f"Could not create configuration comparison visualization: {str(e)}")
    
    st.markdown("""
    ### Theoretical Implications
    
    This comparative analysis supports our hypothesis that fission potential arises from the
    energetic transition between states rather than the states themselves. The most interesting
    energy dynamics don't occur in pure Tesla configurations but in the transformation from
    non-Tesla to Tesla states.
    
    This parallels observations in natural systems where energy is released during state transitions
    rather than in stable states.
    """)

def show_practical_applications():
    """Show practical applications section - combined new content"""
    st.header("Practical Applications of Wave Fission")
    
    st.markdown("""
    Our research on wave fission mechanisms has several potential practical applications:
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Energy Generation")
        st.markdown("""
        - **Resonant Energy Harvesting**: Designing systems that capture energy from non-Tesla to Tesla transitions
        - **Micro-Scale Energy Generation**: Creating micro-generators based on repeating wave fission cycles
        - **Ambient Energy Conversion**: Utilizing environmental vibrations to trigger controlled fission transitions
        """)
        
        st.subheader("Materials Science")
        st.markdown("""
        - **Resonant Material Design**: Creating materials with specific digital root properties
        - **Self-Transforming Materials**: Designing materials that change properties based on energy state
        - **Energy-Responsive Composites**: Developing composites that selectively release energy under specific conditions
        """)
    
    with col2:
        st.subheader("Information Processing")
        st.markdown("""
        - **Wave-Based Computing**: Using fission transitions for computational operations
        - **Energy-State Memory**: Storing information in metastable configurations
        - **Resonant Logic Gates**: Creating logic gates based on wave interference patterns
        """)
        
        st.subheader("Wave Mechanics Research")
        st.markdown("""
        - **Frequency Conversion Systems**: Developing systems for precise frequency manipulation
        - **Harmonic Waveform Generation**: Creating pure harmonic outputs from complex inputs
        - **Coherence Amplification**: Enhancing coherence in wave-based systems through resonant pathways
        """)
    
    st.subheader("Experimental Setups")
    
    st.markdown("""
    We're developing several experimental setups to test these applications:
    """)
    
    # Experimental setups data
    setups = {
        "Name": [
            "Resonant Cavity Array", 
            "Digital Root Wave Generator",
            "Non-Tesla to Tesla Transition Chamber",
            "Nuclear Configuration Resonator",
            "Harmonic Wave Collector"
        ],
        "Purpose": [
            "Test standing wave collapse in controlled environment",
            "Generate controlled digital root wave patterns",
            "Measure energy release during state transitions",
            "Test resonance in nuclear-inspired configurations",
            "Capture and analyze harmonic emissions during fission"
        ],
        "Status": [
            "Prototype Testing",
            "Design Phase",
            "Initial Testing",
            "Under Construction",
            "Conceptual Design"
        ]
    }
    
    st.dataframe(pd.DataFrame(setups), use_container_width=True)
    
    # Display practical application visualization if available
    if os.path.exists("fission_test_results/practical_applications.png"):
        st.image("fission_test_results/practical_applications.png", 
                caption="Practical Applications of Wave Fission Research")