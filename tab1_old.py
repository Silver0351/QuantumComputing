    with framework_tabs[0]:
        st.header("System Overview and Key Metrics")
        
        col1, col2 = st.columns([3, 2])
        
        with col1:
            # Create main concept diagram
            # Create a hierarchical visualization of the fractal logarithm pattern system
            # Using a multi-level sunburst diagram to show the hierarchical structure
            
            # Define the hierarchy levels
            hierarchy = [
                {
                    "name": "Fractal Logarithm Core",
                    "parent": "",
                    "value": 100,
                    "description": "Central pattern generation system"
                }
            ]
            
            # Level 1: Primary Systems
            primary_systems = [
                {"name": "Template Pattern System", "value": 85, "description": "Pattern library and matching"},
                {"name": "Flux Control System", "value": 90, "description": "Energy flow management"},
                {"name": "Dimensional Gateway", "value": 75, "description": "Cross-dimensional interfaces"},
                {"name": "Temporal Mandala", "value": 80, "description": "Time-sequence management"}
            ]
            
            for system in primary_systems:
                hierarchy.append({
                    "name": system["name"],
                    "parent": "Fractal Logarithm Core",
                    "value": system["value"],
                    "description": system["description"]
                })
            
            # Level 2: Subsystems
            subsystems = [
                {"name": "Pattern Recognition", "parent": "Template Pattern System", "value": 70, "description": "Identifies patterns"},
                {"name": "Pattern Generation", "parent": "Template Pattern System", "value": 75, "description": "Creates new patterns"},
                {"name": "Pattern Adaptation", "parent": "Template Pattern System", "value": 65, "description": "Evolves patterns"},
                
                {"name": "Channel Formation", "parent": "Flux Control System", "value": 80, "description": "Creates energy pathways"},
                {"name": "Resonance Tuning", "parent": "Flux Control System", "value": 85, "description": "Optimizes frequencies"},
                {"name": "Flux Stabilization", "parent": "Flux Control System", "value": 75, "description": "Maintains stability"},
                
                {"name": "Dimension Mapping", "parent": "Dimensional Gateway", "value": 60, "description": "Maps dimensional spaces"},
                {"name": "Transition Control", "parent": "Dimensional Gateway", "value": 65, "description": "Manages transitions"},
                {"name": "Boundary Integrity", "parent": "Dimensional Gateway", "value": 70, "description": "Maintains boundaries"},
                
                {"name": "Temporal Sequencing", "parent": "Temporal Mandala", "value": 75, "description": "Orders time slices"},
                {"name": "Evolution Tracking", "parent": "Temporal Mandala", "value": 70, "description": "Tracks changes"},
                {"name": "Predictive Modeling", "parent": "Temporal Mandala", "value": 65, "description": "Forecasts futures"}
            ]
            
            for subsystem in subsystems:
                hierarchy.append({
                    "name": subsystem["name"],
                    "parent": subsystem["parent"],
                    "value": subsystem["value"],
                    "description": subsystem["description"]
                })
            
            # Create dataframe for hierarchy
            hierarchy_df = pd.DataFrame(hierarchy)
            
            # Create figure
            sunburst_fig = px.sunburst(
                hierarchy_df,
                names='name',
                parents='parent',
                values='value',
                hover_data=['description'],
                color_discrete_sequence=px.colors.qualitative.Bold,
                branchvalues="total"
            )
            
            # Update layout
            sunburst_fig.update_layout(
                title="Fractal Logarithm Pattern System Hierarchy",
                height=400,
                margin=dict(l=0, r=0, b=0, t=30)
            )
            
            # Display the figure
            st.plotly_chart(sunburst_fig, use_container_width=True)
            
        with col2:
            st.subheader("Key Performance Metrics")
            
            # Display key metrics
            st.markdown("### Tesla Pattern Comparison")
            st.markdown("**Standard (3,6,9) vs Symmetric (6,9,6)**")
            
            # Core metric improvements
            improvements = metrics["improvements"]
            
            st.metric(
                "Tesla Alignment", 
                f"{metrics['harmonic_origin_approach']['tesla_369_alignment']:.1f}%", 
                f"↑ {improvements['tesla_alignment_improvement']:.1f}%",
                help="Degree of alignment with Tesla numbers (3,6,9) throughout the system"
            )
            
            st.metric(
                "Channel Formation", 
                f"{metrics['harmonic_origin_approach']['energy_channel_formation']:.1f}%", 
                f"↑ {improvements['channel_formation_improvement']:.1f}%",
                help="Efficiency of energy channel formation and stability"
            )
            
            st.metric(
                "Flow Efficiency", 
                f"{metrics['harmonic_origin_approach']['harmonic_flow_efficiency']:.1f}%", 
                f"↑ {improvements['flow_efficiency_improvement']:.1f}%",
                help="Energy and information flow efficiency through channels"
            )
            
            st.metric(
                "System Coherence", 
                f"{metrics['harmonic_origin_approach']['system_coherence']:.1f}%", 
                f"↑ {improvements['coherence_improvement']:.1f}%",
                help="Overall system coherence and stability"
            )
            
            st.metric(
                "Tesla Density", 
                f"{metrics['harmonic_origin_approach']['channel_stats']['avg_tesla_density']:.2f}", 
                f"↑ {improvements['tesla_density_improvement']:.1f}%",
                help="Density of Tesla numbers (3,6,9) in formed channels"
            )
        
        st.markdown("---")
        
        # System foundation explanation
        st.subheader("Theoretical Foundation")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            ### Fractal Logarithmic Pattern Principles
            
            The Harmonic Pattern Logarithmic Adaptive Framework is built on five key principles:
            
            1. **Tesla Number Alignment** - Leveraging the special properties of 3, 6, and 9 
               to create resonant energy pathways with enhanced flux capacity
            
            2. **Logarithmic Adaptation** - Using logarithmic scaling to create self-organizing 
               patterns that naturally minimize energy expenditure
            
            3. **Fractal Self-Similarity** - Creating coherent patterns that repeat across scales, 
               enabling simplified management of complex systems
            
            4. **Dimensional Transitions** - Applying Hohmann transfer orbit principles to mathematical 
               transitions between dimensional states
            
            5. **Toroidal Flux Integration** - Organizing energy and information flows in toroidal 
               patterns with dynamic self-adjustment mechanisms
            """)
        
        with col2:
            # Create a frequency response comparison chart
            freq_fig = go.Figure()
            
            # Add traces for standard and harmonic approaches
            freq_fig.add_trace(go.Scatter(
                x=metrics["frequencies"],
                y=metrics["standard_response"],
                mode='lines',
                name='Standard (3,6,9)',
                line=dict(color='rgba(100, 100, 255, 0.8)', width=2)
            ))
            
            freq_fig.add_trace(go.Scatter(
                x=metrics["frequencies"],
                y=metrics["harmonic_response"],
                mode='lines',
                name='Harmonic (6,9,6)',
                line=dict(color='rgba(255, 100, 100, 0.8)', width=2)
            ))
            
            # Add markers for Tesla frequencies
            tesla_freqs = [3, 6, 9]
            tesla_standard = [metrics["standard_response"][np.abs(metrics["frequencies"] - freq).argmin()] for freq in tesla_freqs]
            tesla_harmonic = [metrics["harmonic_response"][np.abs(metrics["frequencies"] - freq).argmin()] for freq in tesla_freqs]
            
            freq_fig.add_trace(go.Scatter(
                x=tesla_freqs,
                y=tesla_standard,
                mode='markers',
                name='Tesla Points (Standard)',
                marker=dict(color='rgba(100, 100, 255, 0.9)', size=10, symbol='circle')
            ))
            
            freq_fig.add_trace(go.Scatter(
                x=tesla_freqs,
                y=tesla_harmonic,
                mode='markers',
                name='Tesla Points (Harmonic)',
                marker=dict(color='rgba(255, 100, 100, 0.9)', size=10, symbol='circle')
            ))
            
            # Update layout
            freq_fig.update_layout(
                title="Frequency Response Comparison",
                xaxis_title="Frequency",
                yaxis_title="Response Amplitude",
                height=300,
                margin=dict(l=0, r=0, b=0, t=30)
            )
            
            st.plotly_chart(freq_fig, use_container_width=True)
            
            st.markdown("""
            The frequency response chart shows how the Harmonic (6,9,6) pattern creates 
            stronger resonant peaks at Tesla frequencies (3, 6, and 9), enhancing system 
            response at these critical points. This enables more efficient energy channeling 
            and information transfer.
            """)
    
    # Tab 2: Pattern Analysis
