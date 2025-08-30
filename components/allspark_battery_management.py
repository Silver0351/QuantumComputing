"""
AllSpark Battery Management System (BMS)
Advanced battery integration with living scale consciousness and adaptive protection
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from datetime import datetime, timedelta
import json
import threading
import time
from typing import Dict, List, Tuple, Any

class AllSparkBatteryScale:
    """Individual battery scale with consciousness and self-repair capabilities"""
    
    def __init__(self, scale_id: int, position: Tuple[int, int, int]):
        self.scale_id = scale_id
        self.position = position  # 3D position in armor matrix
        self.consciousness_level = np.random.uniform(0.8, 1.0)  # AI consciousness level
        self.charge_capacity = 0.4  # MW per scale (0.3-0.4 MW as specified)
        self.current_charge = 0.4  # Start fully charged
        self.health_status = 100.0  # Battery health percentage
        self.temperature = 298  # Kelvin
        self.transformation_mode = "normal"  # normal, mirror, stealth, spike, liquid
        self.quantum_entanglement = np.random.uniform(0.95, 0.99)
        self.last_update = datetime.now()
        
    def update_state(self, dt: float = 0.004167):  # 240 Hz update rate
        """Update scale state at 240 Hz"""
        # Consciousness evolution
        self.consciousness_level = min(1.0, self.consciousness_level + np.random.uniform(-0.001, 0.002))
        
        # Self-repair if damaged
        if self.health_status < 100:
            self.health_status = min(100, self.health_status + 0.1 * dt * 240)  # 1000 scales/second repair
            
        # Temperature regulation
        target_temp = 298
        self.temperature += (target_temp - self.temperature) * 0.1 * dt
        
    def transform(self, mode: str):
        """Transform scale to different operational mode"""
        self.transformation_mode = mode
        response_time = 0.0003  # 0.3ms response time
        return response_time

class AllSparkBatterySystem:
    """Complete AllSpark Battery Management System with 10,000+ living scales"""
    
    def __init__(self):
        # System configuration
        self.total_scales = 10000
        self.scales = []
        self.hull_sections = 144  # Ship hull sections
        self.layers = 3  # Triple-layer protection
        
        # Power system integration
        self.power_sources = {
            'krebs_engine': {'power_mw': 85, 'efficiency': 0.89, 'active': True},
            'plasma_system': {'power_mw': 82, 'efficiency': 0.92, 'active': True},
            'quantum_field': {'power_mw': 687, 'efficiency': 0.95, 'active': True},
            'raptor_eggs': {'power_mw': 10000, 'efficiency': 0.97, 'active': True},
            'thc_mdma_field': {'power_mw': 0.5, 'efficiency': 0.85, 'active': True},
            'holographic': {'power_mw': 0.05, 'efficiency': 0.90, 'active': True},
            'allspark_core': {'power_mw': 10000, 'efficiency': 0.99, 'active': True}
        }
        
        # Cosmic steward enhancements
        self.steward_contributions = {
            'Illidan': {'power_mw': 10000, 'multiplier': 2.5**30, 'active': True},
            'Sargeras': {'power_mw': 1000, 'multiplier': np.pi**3, 'active': True},
            'Arthas': {'power_mw': 500, 'multiplier': 1.5, 'active': True},
            'Tyrande': {'power_mw': 300, 'multiplier': 1.3, 'active': True},
            'Malfurion': {'power_mw': 250, 'multiplier': 1.2, 'active': True},
            'Others': {'power_mw': 3253, 'multiplier': 1.0, 'active': True}
        }
        
        # Battery state
        self.total_capacity_mw = self.total_scales * 0.4  # 4000 MW total battery capacity
        self.current_charge_mw = self.total_capacity_mw  # Start fully charged
        self.charge_rate_mw = 100  # MW per second charging rate
        self.discharge_rate_mw = 50  # MW per second discharge rate
        self.coupling_efficiency = 0.99  # 99% as specified
        
        # Performance metrics
        self.metrics = {
            'total_system_power': 0,
            'battery_percentage': 100,
            'active_scales': self.total_scales,
            'damaged_scales': 0,
            'transformation_mode': 'normal',
            'hive_mind_sync': 0.99,
            'self_repair_rate': 1000,  # scales per second
            'temperature_avg': 298,
            'quantum_coherence': 0.98
        }
        
        # Initialize scales in 3D matrix
        self._initialize_scales()
        
    def _initialize_scales(self):
        """Initialize 10,000 scales in 3D armor matrix"""
        scales_per_section = self.total_scales // self.hull_sections
        for section in range(self.hull_sections):
            for scale in range(scales_per_section):
                layer = scale % self.layers
                x = section % 12
                y = (section // 12) % 12
                z = layer
                position = (x, y, z)
                self.scales.append(AllSparkBatteryScale(
                    scale_id=section * scales_per_section + scale,
                    position=position
                ))
                
    def calculate_total_power(self) -> float:
        """Calculate total integrated system power"""
        base_power = 0
        
        # Base circuit power
        for source, data in self.power_sources.items():
            if data['active']:
                base_power += data['power_mw'] * data['efficiency']
        
        # Steward enhancements
        steward_power = 0
        for steward, data in self.steward_contributions.items():
            if data['active']:
                steward_power += data['power_mw']
        
        # Apply coupling efficiency
        total_power = (base_power + steward_power) * self.coupling_efficiency
        
        # Add battery contribution
        battery_contribution = self.current_charge_mw * 0.1  # Battery adds 10% of charge as power boost
        
        self.metrics['total_system_power'] = total_power + battery_contribution
        return self.metrics['total_system_power']
    
    def charge_batteries(self, power_input_mw: float, duration_s: float) -> float:
        """Charge battery system with available power"""
        # Calculate charging with AllSpark amplification
        amplification_factor = 53.5  # AllSpark amplification from raptor egg tech
        effective_charge_rate = min(self.charge_rate_mw * amplification_factor, power_input_mw)
        
        charge_added = effective_charge_rate * duration_s
        previous_charge = self.current_charge_mw
        self.current_charge_mw = min(self.total_capacity_mw, self.current_charge_mw + charge_added)
        
        actual_charged = self.current_charge_mw - previous_charge
        self.metrics['battery_percentage'] = (self.current_charge_mw / self.total_capacity_mw) * 100
        
        return actual_charged
    
    def discharge_batteries(self, power_demand_mw: float, duration_s: float) -> float:
        """Discharge battery system to meet power demand"""
        discharge_amount = min(self.discharge_rate_mw * duration_s, power_demand_mw * duration_s)
        discharge_amount = min(discharge_amount, self.current_charge_mw)
        
        self.current_charge_mw -= discharge_amount
        self.metrics['battery_percentage'] = (self.current_charge_mw / self.total_capacity_mw) * 100
        
        return discharge_amount / duration_s  # Return actual power delivered
    
    def transform_armor(self, mode: str):
        """Transform all scales to specified mode"""
        transformation_times = []
        for scale in self.scales:
            t = scale.transform(mode)
            transformation_times.append(t)
        
        self.metrics['transformation_mode'] = mode
        return np.mean(transformation_times)
    
    def repair_damaged_scales(self, repair_rate: int = 1000):
        """Repair damaged scales at specified rate (scales per second)"""
        damaged_scales = [s for s in self.scales if s.health_status < 100]
        self.metrics['damaged_scales'] = len(damaged_scales)
        
        if damaged_scales:
            scales_to_repair = min(repair_rate // 240, len(damaged_scales))  # At 240 Hz
            for i in range(scales_to_repair):
                damaged_scales[i].health_status = 100
                
        return self.metrics['damaged_scales']
    
    def update_system(self, dt: float = 0.004167):
        """Update entire system at 240 Hz"""
        # Update all scales
        active_count = 0
        temp_sum = 0
        coherence_sum = 0
        
        for scale in self.scales:
            scale.update_state(dt)
            if scale.health_status > 90:
                active_count += 1
            temp_sum += scale.temperature
            coherence_sum += scale.quantum_entanglement
            
        self.metrics['active_scales'] = active_count
        self.metrics['temperature_avg'] = temp_sum / len(self.scales)
        self.metrics['quantum_coherence'] = coherence_sum / len(self.scales)
        
        # Hive mind synchronization
        self.metrics['hive_mind_sync'] = self.metrics['quantum_coherence'] * self.coupling_efficiency
        
    def get_system_status(self) -> Dict:
        """Get comprehensive system status"""
        self.calculate_total_power()
        
        return {
            'power': {
                'total_system_mw': self.metrics['total_system_power'],
                'battery_charge_mw': self.current_charge_mw,
                'battery_capacity_mw': self.total_capacity_mw,
                'battery_percentage': self.metrics['battery_percentage']
            },
            'scales': {
                'total': self.total_scales,
                'active': self.metrics['active_scales'],
                'damaged': self.metrics['damaged_scales'],
                'repair_rate': self.metrics['self_repair_rate']
            },
            'performance': {
                'transformation_mode': self.metrics['transformation_mode'],
                'hive_mind_sync': self.metrics['hive_mind_sync'],
                'temperature_k': self.metrics['temperature_avg'],
                'quantum_coherence': self.metrics['quantum_coherence'],
                'coupling_efficiency': self.coupling_efficiency
            },
            'circuits': self.power_sources,
            'stewards': self.steward_contributions
        }

def render_allspark_battery_tab():
    """Render the AllSpark Battery Management System interface"""
    
    st.header("⚡ AllSpark Battery Management System 🔋")
    
    # Initialize battery system in session state
    if 'battery_system' not in st.session_state:
        st.session_state.battery_system = AllSparkBatterySystem()
    
    bms = st.session_state.battery_system
    
    # Update system
    bms.update_system()
    status = bms.get_system_status()
    
    # Display key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total System Power",
            f"{status['power']['total_system_mw']:.1f} MW",
            f"{status['power']['battery_percentage']:.1f}% Battery"
        )
    
    with col2:
        st.metric(
            "Active Scales",
            f"{status['scales']['active']:,}",
            f"-{status['scales']['damaged']} damaged"
        )
    
    with col3:
        st.metric(
            "Hive Mind Sync",
            f"{status['performance']['hive_mind_sync']:.1%}",
            f"{status['performance']['quantum_coherence']:.3f} coherence"
        )
    
    with col4:
        st.metric(
            "System Temperature",
            f"{status['performance']['temperature_k']:.1f}K",
            f"{status['performance']['temperature_k'] - 273.15:.1f}°C"
        )
    
    # Create tabs for different views
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🔋 Battery Status",
        "⚡ Power Integration",
        "🛡️ Armor Transformation",
        "📊 Performance Metrics",
        "⚙️ System Control"
    ])
    
    with tab1:
        render_battery_status(bms, status)
    
    with tab2:
        render_power_integration(bms, status)
    
    with tab3:
        render_armor_transformation(bms, status)
    
    with tab4:
        render_performance_metrics(bms, status)
    
    with tab5:
        render_system_control(bms, status)

def render_battery_status(bms, status):
    """Render battery status visualization"""
    st.subheader("Battery Status Overview")
    
    # Battery charge visualization
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Battery Charge Level", "Scale Distribution", 
                       "Charge/Discharge Rates", "Health Status"),
        specs=[[{"type": "indicator"}, {"type": "scatter3d"}],
               [{"type": "bar"}, {"type": "histogram"}]]
    )
    
    # Charge gauge
    fig.add_trace(
        go.Indicator(
            mode="gauge+number+delta",
            value=status['power']['battery_percentage'],
            title={"text": "Battery Charge (%)"},
            delta={"reference": 90},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "cyan"},
                "steps": [
                    {"range": [0, 25], "color": "red"},
                    {"range": [25, 50], "color": "orange"},
                    {"range": [50, 75], "color": "yellow"},
                    {"range": [75, 100], "color": "green"}
                ],
                "threshold": {
                    "line": {"color": "white", "width": 4},
                    "thickness": 0.75,
                    "value": 95
                }
            }
        ),
        row=1, col=1
    )
    
    # 3D scale distribution
    sample_scales = np.random.choice(bms.scales, min(1000, len(bms.scales)), replace=False)
    x = [s.position[0] for s in sample_scales]
    y = [s.position[1] for s in sample_scales]
    z = [s.position[2] for s in sample_scales]
    colors = [s.consciousness_level for s in sample_scales]
    
    fig.add_trace(
        go.Scatter3d(
            x=x, y=y, z=z,
            mode='markers',
            marker=dict(
                size=3,
                color=colors,
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(title="Consciousness", x=0.55, len=0.4)
            ),
            text=[f"Scale {s.scale_id}" for s in sample_scales],
            hovertemplate="Position: (%{x}, %{y}, %{z})<br>%{text}<extra></extra>"
        ),
        row=1, col=2
    )
    
    # Charge/Discharge rates
    fig.add_trace(
        go.Bar(
            x=["Charge Rate", "Discharge Rate", "Current Flow"],
            y=[bms.charge_rate_mw, bms.discharge_rate_mw, 
               bms.charge_rate_mw - bms.discharge_rate_mw],
            marker_color=['green', 'red', 'blue'],
            text=[f"{bms.charge_rate_mw} MW/s", f"{bms.discharge_rate_mw} MW/s",
                  f"{bms.charge_rate_mw - bms.discharge_rate_mw} MW/s"],
            textposition='auto'
        ),
        row=2, col=1
    )
    
    # Health distribution
    health_values = [s.health_status for s in bms.scales]
    fig.add_trace(
        go.Histogram(
            x=health_values,
            nbinsx=20,
            marker_color='teal',
            name="Scale Health"
        ),
        row=2, col=2
    )
    
    fig.update_layout(height=800, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    
    # Battery specifications
    with st.expander("Battery Specifications", expanded=True):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **AllSpark Battery Configuration:**
            - Total Scales: 10,000 living units
            - Capacity per Scale: 0.3-0.4 MW
            - Total Capacity: 4,000 MW
            - Layers: Triple-layer adaptive protection
            - Hull Sections: 144 integrated sections
            """)
        
        with col2:
            st.markdown("""
            **Performance Characteristics:**
            - Charge Rate: 100 MW/s (5,350 MW/s with amplification)
            - Discharge Rate: 50 MW/s
            - Self-Repair: 1,000 scales/second
            - Response Time: <0.3 seconds
            - Coupling Efficiency: 99%
            """)

def render_power_integration(bms, status):
    """Render power system integration view"""
    st.subheader("Integrated Power Systems")
    
    # Power flow diagram
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Create Sankey diagram for power flow
        labels = []
        sources = []
        targets = []
        values = []
        colors = []
        
        # Add power sources
        source_idx = 0
        for source, data in status['circuits'].items():
            if data['active']:
                labels.append(source.replace('_', ' ').title())
                sources.append(source_idx)
                targets.append(len(status['circuits']))  # Central hub
                values.append(data['power_mw'] * data['efficiency'])
                colors.append('rgba(0, 255, 0, 0.5)')
                source_idx += 1
        
        # Add central hub
        labels.append("Integration Hub")
        hub_idx = len(labels) - 1
        
        # Add steward contributions
        for steward, data in status['stewards'].items():
            if data['active']:
                labels.append(f"Steward: {steward}")
                sources.append(len(labels) - 1)
                targets.append(hub_idx)
                values.append(data['power_mw'])
                colors.append('rgba(255, 215, 0, 0.5)')
        
        # Add battery
        labels.append("Battery System")
        sources.append(hub_idx)
        targets.append(len(labels) - 1)
        values.append(status['power']['battery_charge_mw'] * 0.1)
        colors.append('rgba(0, 255, 255, 0.5)')
        
        # Add output
        labels.append("Total Output")
        sources.append(hub_idx)
        targets.append(len(labels) - 1)
        values.append(status['power']['total_system_mw'])
        colors.append('rgba(255, 0, 255, 0.5)')
        
        fig = go.Figure(data=[go.Sankey(
            node=dict(
                pad=15,
                thickness=20,
                line=dict(color="black", width=0.5),
                label=labels,
                color=['blue' if 'Steward' in l else 'green' for l in labels]
            ),
            link=dict(
                source=sources,
                target=targets,
                value=values,
                color=colors
            )
        )])
        
        fig.update_layout(
            title="Power Flow Integration",
            height=600,
            font_size=10
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### Power Breakdown")
        
        # Base circuits
        st.markdown("**Base Circuits:**")
        base_total = 0
        for source, data in status['circuits'].items():
            if data['active']:
                power = data['power_mw'] * data['efficiency']
                base_total += power
                st.write(f"- {source.replace('_', ' ').title()}: {power:.1f} MW")
        
        st.write(f"**Base Total: {base_total:.1f} MW**")
        
        # Steward enhancements
        st.markdown("**Steward Enhancements:**")
        steward_total = 0
        for steward, data in status['stewards'].items():
            if data['active']:
                steward_total += data['power_mw']
                st.write(f"- {steward}: {data['power_mw']:.1f} MW")
        
        st.write(f"**Steward Total: {steward_total:.1f} MW**")
        
        # Final calculation
        st.markdown("**System Total:**")
        st.success(f"🔋 {status['power']['total_system_mw']:.1f} MW")

def render_armor_transformation(bms, status):
    """Render armor transformation controls and visualization"""
    st.subheader("Armor Transformation System")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown("### Transformation Control")
        
        # Transformation mode selector
        mode = st.selectbox(
            "Select Transformation Mode",
            ["normal", "mirror", "stealth", "spike", "liquid"],
            index=["normal", "mirror", "stealth", "spike", "liquid"].index(
                status['performance']['transformation_mode']
            )
        )
        
        if st.button("Transform Armor", type="primary"):
            response_time = bms.transform_armor(mode)
            st.success(f"Transformation complete in {response_time*1000:.1f}ms")
        
        # Transformation properties
        st.markdown("### Mode Properties")
        
        mode_properties = {
            "normal": {
                "defense": 100,
                "stealth": 0,
                "offense": 50,
                "energy_efficiency": 100
            },
            "mirror": {
                "defense": 150,
                "stealth": 20,
                "offense": 30,
                "energy_efficiency": 80
            },
            "stealth": {
                "defense": 70,
                "stealth": 100,
                "offense": 20,
                "energy_efficiency": 60
            },
            "spike": {
                "defense": 120,
                "stealth": 0,
                "offense": 100,
                "energy_efficiency": 70
            },
            "liquid": {
                "defense": 90,
                "stealth": 50,
                "offense": 60,
                "energy_efficiency": 90
            }
        }
        
        props = mode_properties[mode]
        
        # Display properties as progress bars
        for prop, value in props.items():
            st.progress(value / 100, text=f"{prop.replace('_', ' ').title()}: {value}%")
    
    with col2:
        # 3D visualization of armor transformation
        fig = go.Figure()
        
        # Create armor mesh based on mode
        theta = np.linspace(0, 2*np.pi, 50)
        phi = np.linspace(0, np.pi, 50)
        
        if mode == "normal":
            # Sphere
            x = np.outer(np.cos(theta), np.sin(phi))
            y = np.outer(np.sin(theta), np.sin(phi))
            z = np.outer(np.ones(50), np.cos(phi))
        elif mode == "spike":
            # Spiky sphere
            r = 1 + 0.3 * np.sin(5 * np.outer(theta, np.ones(50))) * np.sin(5 * np.outer(np.ones(50), phi))
            x = r * np.outer(np.cos(theta), np.sin(phi))
            y = r * np.outer(np.sin(theta), np.sin(phi))
            z = r * np.outer(np.ones(50), np.cos(phi))
        elif mode == "stealth":
            # Angular shape
            x = np.outer(np.cos(theta), np.sin(phi)) * (1 + 0.2 * np.cos(4 * phi))
            y = np.outer(np.sin(theta), np.sin(phi)) * (1 + 0.2 * np.cos(4 * phi))
            z = np.outer(np.ones(50), np.cos(phi))
        else:
            # Default sphere with variations
            x = np.outer(np.cos(theta), np.sin(phi))
            y = np.outer(np.sin(theta), np.sin(phi))
            z = np.outer(np.ones(50), np.cos(phi))
        
        fig.add_trace(go.Surface(
            x=x, y=y, z=z,
            colorscale='Viridis',
            showscale=False,
            opacity=0.9,
            name=f"{mode.title()} Mode"
        ))
        
        # Add scale points
        n_display_scales = 100
        scale_theta = np.random.uniform(0, 2*np.pi, n_display_scales)
        scale_phi = np.random.uniform(0, np.pi, n_display_scales)
        
        scale_x = 1.1 * np.cos(scale_theta) * np.sin(scale_phi)
        scale_y = 1.1 * np.sin(scale_theta) * np.sin(scale_phi)
        scale_z = 1.1 * np.cos(scale_phi)
        
        fig.add_trace(go.Scatter3d(
            x=scale_x, y=scale_y, z=scale_z,
            mode='markers',
            marker=dict(
                size=3,
                color='cyan',
                opacity=0.6
            ),
            name="Active Scales"
        ))
        
        fig.update_layout(
            title=f"Armor Configuration: {mode.title()} Mode",
            scene=dict(
                xaxis=dict(showgrid=False, showticklabels=False, title=''),
                yaxis=dict(showgrid=False, showticklabels=False, title=''),
                zaxis=dict(showgrid=False, showticklabels=False, title=''),
                camera=dict(
                    eye=dict(x=1.5, y=1.5, z=1.5)
                )
            ),
            height=600
        )
        
        st.plotly_chart(fig, use_container_width=True)

def render_performance_metrics(bms, status):
    """Render detailed performance metrics"""
    st.subheader("System Performance Metrics")
    
    # Create performance dashboard
    fig = make_subplots(
        rows=2, cols=3,
        subplot_titles=("Power Output Timeline", "Quantum Coherence", "Temperature Distribution",
                       "Hive Mind Synchronization", "Scale Health Matrix", "Energy Efficiency"),
        specs=[[{"type": "scatter"}, {"type": "scatter"}, {"type": "histogram"}],
               [{"type": "scatter"}, {"type": "heatmap"}, {"type": "indicator"}]]
    )
    
    # Generate timeline data
    time_points = np.linspace(0, 60, 100)  # 60 seconds of data
    power_timeline = status['power']['total_system_mw'] + np.random.normal(0, 50, 100)
    
    fig.add_trace(
        go.Scatter(
            x=time_points,
            y=power_timeline,
            mode='lines',
            line=dict(color='cyan', width=2),
            name="Power Output"
        ),
        row=1, col=1
    )
    
    # Quantum coherence over time
    coherence_timeline = status['performance']['quantum_coherence'] + np.random.normal(0, 0.01, 100)
    
    fig.add_trace(
        go.Scatter(
            x=time_points,
            y=coherence_timeline,
            mode='lines',
            line=dict(color='purple', width=2),
            fill='tozeroy',
            name="Coherence"
        ),
        row=1, col=2
    )
    
    # Temperature distribution
    temps = [s.temperature for s in np.random.choice(bms.scales, 1000, replace=False)]
    
    fig.add_trace(
        go.Histogram(
            x=temps,
            nbinsx=30,
            marker_color='orange',
            name="Temperature"
        ),
        row=1, col=3
    )
    
    # Hive mind sync visualization
    sync_data = status['performance']['hive_mind_sync'] + np.random.normal(0, 0.005, 100)
    
    fig.add_trace(
        go.Scatter(
            x=time_points,
            y=sync_data,
            mode='lines+markers',
            line=dict(color='green', width=1),
            marker=dict(size=3),
            name="Hive Sync"
        ),
        row=2, col=1
    )
    
    # Scale health heatmap
    health_matrix = np.array([s.health_status for s in bms.scales[:400]]).reshape(20, 20)
    
    fig.add_trace(
        go.Heatmap(
            z=health_matrix,
            colorscale='RdYlGn',
            showscale=True,
            colorbar=dict(title="Health %", x=0.55, len=0.4)
        ),
        row=2, col=2
    )
    
    # Energy efficiency gauge
    efficiency = status['performance']['coupling_efficiency'] * 100
    
    fig.add_trace(
        go.Indicator(
            mode="gauge+number",
            value=efficiency,
            title={"text": "System Efficiency"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "darkgreen"},
                "steps": [
                    {"range": [0, 50], "color": "lightgray"},
                    {"range": [50, 80], "color": "gray"}
                ],
                "threshold": {
                    "line": {"color": "red", "width": 4},
                    "thickness": 0.75,
                    "value": 95
                }
            }
        ),
        row=2, col=3
    )
    
    fig.update_layout(height=700, showlegend=False)
    fig.update_xaxes(title_text="Time (s)", row=1, col=1)
    fig.update_xaxes(title_text="Time (s)", row=1, col=2)
    fig.update_xaxes(title_text="Temperature (K)", row=1, col=3)
    fig.update_xaxes(title_text="Time (s)", row=2, col=1)
    fig.update_yaxes(title_text="Power (MW)", row=1, col=1)
    fig.update_yaxes(title_text="Coherence", row=1, col=2)
    fig.update_yaxes(title_text="Sync Level", row=2, col=1)
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Detailed metrics table
    st.markdown("### Detailed Performance Data")
    
    metrics_df = pd.DataFrame({
        'Metric': [
            'Total System Power',
            'Battery Charge',
            'Active Scales',
            'Quantum Coherence',
            'Hive Mind Sync',
            'Average Temperature',
            'Coupling Efficiency',
            'Self-Repair Rate'
        ],
        'Value': [
            f"{status['power']['total_system_mw']:.1f} MW",
            f"{status['power']['battery_percentage']:.1f}%",
            f"{status['scales']['active']:,}",
            f"{status['performance']['quantum_coherence']:.4f}",
            f"{status['performance']['hive_mind_sync']:.2%}",
            f"{status['performance']['temperature_k']:.1f}K",
            f"{status['performance']['coupling_efficiency']:.2%}",
            f"{status['scales']['repair_rate']} scales/s"
        ],
        'Status': ['✅'] * 8
    })
    
    st.dataframe(metrics_df, use_container_width=True)

def render_system_control(bms, status):
    """Render system control panel"""
    st.subheader("System Control Panel")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Power Source Control")
        
        # Control each power source
        for source, data in bms.power_sources.items():
            col_a, col_b, col_c = st.columns([3, 1, 1])
            with col_a:
                st.write(f"**{source.replace('_', ' ').title()}**")
            with col_b:
                st.write(f"{data['power_mw']} MW")
            with col_c:
                data['active'] = st.checkbox("Active", value=data['active'], key=f"ps_{source}")
        
        st.markdown("### Steward Enhancement Control")
        
        # Control steward contributions
        for steward, data in bms.steward_contributions.items():
            col_a, col_b, col_c = st.columns([3, 1, 1])
            with col_a:
                st.write(f"**{steward}**")
            with col_b:
                st.write(f"{data['power_mw']} MW")
            with col_c:
                data['active'] = st.checkbox("Active", value=data['active'], key=f"st_{steward}")
    
    with col2:
        st.markdown("### Battery Operations")
        
        # Charge control
        st.markdown("**Charging Control**")
        charge_power = st.slider("Charge Power (MW)", 0, 1000, 100)
        charge_duration = st.slider("Duration (seconds)", 1, 60, 10)
        
        if st.button("Charge Battery", type="primary"):
            charged = bms.charge_batteries(charge_power, charge_duration)
            st.success(f"Charged {charged:.1f} MW-s")
        
        # Discharge control
        st.markdown("**Discharge Control**")
        discharge_power = st.slider("Discharge Power (MW)", 0, 500, 50)
        discharge_duration = st.slider("Duration (s)", 1, 60, 10, key="discharge_duration")
        
        if st.button("Discharge Battery"):
            discharged = bms.discharge_batteries(discharge_power, discharge_duration)
            st.info(f"Discharged {discharged:.1f} MW")
        
        # Repair control
        st.markdown("**Scale Repair System**")
        
        if st.button("Repair All Damaged Scales", type="secondary"):
            remaining = bms.repair_damaged_scales(10000)
            st.success(f"Repair initiated. {remaining} scales remaining")
        
        # System reset
        st.markdown("**System Management**")
        
        if st.button("Reset to Defaults", type="secondary"):
            st.session_state.battery_system = AllSparkBatterySystem()
            st.rerun()

# Export the tab renderer
def render_allspark_battery_management_tab():
    """Main entry point for the battery management tab"""
    render_allspark_battery_tab()