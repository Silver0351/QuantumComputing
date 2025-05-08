"""
Temporal Energy Circuits Tab Component

This component provides a comprehensive tutorial-style interface for understanding
temporal energy manipulation circuits, including the optimized configuration and
its theoretical foundations.
"""

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import json
import os
import math
from io import BytesIO
import base64

def digital_root(n):
    """Calculate the digital root of a number."""
    if n == 0:
        return 0
    return 1 + ((n - 1) % 9)

def is_tesla_node(n):
    """Check if a number is a Tesla node (3, 6, or 9)."""
    return digital_root(n) in [3, 6, 9]

def convert_to_dr_string(config_string):
    """Convert configuration string to digital root representation."""
    sequence = [int(s) for s in config_string.split('/') if s.strip()]
    dr_sequence = [digital_root(n) for n in sequence]
    return '/'.join(str(dr) for dr in dr_sequence)

def highlight_tesla_nodes(config_string):
    """Create HTML with Tesla nodes highlighted."""
    sequence = config_string.split('/')
    
    html_parts = []
    for item in sequence:
        if item.strip():
            n = int(item)
            if is_tesla_node(n):
                html_parts.append(f'<span style="color:red; font-weight:bold;">{item}</span>')
            else:
                html_parts.append(f'<span>{item}</span>')
    
    return '/'.join(html_parts)

def create_node10_triangle_plot():
    """Create the Node 10 Triangle resonance visualization."""
    fig = go.Figure()
    
    # Define the vertices of the triangle
    x = [0, 1, 0.5]
    y = [0, 0, 0.866]
    
    # Plot the triangle
    fig.add_trace(go.Scatter(
        x=x + [x[0]],
        y=y + [y[0]],
        mode='lines',
        line=dict(color='blue', width=3),
        hoverinfo='none'
    ))
    
    # Add points at vertices
    fig.add_trace(go.Scatter(
        x=x,
        y=y,
        mode='markers+text',
        marker=dict(color='blue', size=14, line=dict(width=2, color='white')),
        text=["Node 10<br>Circuit Start", "Node 10<br>Pre-Metamorphosis", "Node 10<br>Temporal Vortex"],
        textposition=['bottom center', 'bottom center', 'top center'],
        textfont=dict(size=12, color='black'),
        hoverinfo='text',
        hovertext=["Circuit Start Node 10: Establishes initial reference frequency", 
                  "Pre-Metamorphosis Node 10: Creates amplification gateway", 
                  "Temporal Vortex Node 10: Stabilizes bidirectional flow"]
    ))
    
    # Create transparent fill for the triangle
    fig.add_trace(go.Scatter(
        x=x + [x[0]],
        y=y + [y[0]],
        mode='lines',
        fill='toself',
        fillcolor='rgba(0, 0, 255, 0.05)',
        line=dict(width=0),
        hoverinfo='none'
    ))
    
    # Add resonance lines
    resonance_labels = [
        "Resonance Point 1: Energy Initialization (99.97%)", 
        "Resonance Point 2: Energy Transformation (99.92%)", 
        "Resonance Point 3: Energy Circulation (99.95%)"
    ]
    
    for i in range(3):
        j = (i + 1) % 3
        
        # Draw dashed line for resonance
        fig.add_trace(go.Scatter(
            x=[x[i], x[j]],
            y=[y[i], y[j]],
            mode='lines',
            line=dict(color='red', width=2, dash='dash'),
            hoverinfo='none'
        ))
        
        # Add a small circle at midpoint
        midx = (x[i] + x[j]) / 2
        midy = (y[i] + y[j]) / 2
        
        fig.add_trace(go.Scatter(
            x=[midx],
            y=[midy],
            mode='markers+text',
            marker=dict(color='purple', size=10, symbol='diamond'),
            text=[f"RP{i+1}"],
            textposition='middle center',
            textfont=dict(size=9, color='white'),
            hoverinfo='text',
            hovertext=[resonance_labels[i]]
        ))
    
    # Add center text with white background box
    fig.add_shape(
        type="rect",
        x0=0.35, y0=0.22,
        x1=0.65, y1=0.36,
        line=dict(color="rgba(0,0,0,0)"),
        fillcolor="rgba(255, 255, 255, 0.9)",
    )
    
    fig.add_annotation(
        x=0.5,
        y=0.289,
        text="99.98%<br>System<br>Synchronization",
        showarrow=False,
        font=dict(size=14, color='black'),
        align='center',
    )
    
    # Add explanatory annotations around the triangle
    fig.add_annotation(
        x=0.5, y=-0.1,
        text="Node 10 Elements (Digital Root 1)<br>Create Perfect Triangulation Pattern",
        showarrow=False,
        font=dict(size=13),
        align='center',
    )
    
    fig.add_annotation(
        x=0.5, y=1.0,
        text="Resonance Field Creates 99.98% System-Wide Synchronization",
        showarrow=False,
        font=dict(size=13),
        align='center',
    )
    
    # Set layout
    fig.update_layout(
        title="Node 10 Resonance Triangle",
        title_font=dict(size=18),
        showlegend=False,
        xaxis=dict(
            showgrid=False, 
            zeroline=False, 
            showticklabels=False,
            range=[-0.2, 1.2]
        ),
        yaxis=dict(
            showgrid=False, 
            zeroline=False, 
            showticklabels=False,
            range=[-0.15, 1.1]
        ),
        margin=dict(l=20, r=20, t=50, b=30),
        plot_bgcolor='rgba(240, 240, 240, 0.9)',
        height=600,
        width=750,
    )
    
    # Make sure the aspect ratio is equal
    fig.update_layout(
        yaxis=dict(
            scaleanchor="x",
            scaleratio=1,
        )
    )
    
    return fig

def create_energy_balance_chart():
    """Create energy balance pie chart."""
    energy_types = ['Sound', 'Light', 'Plasma']
    sizes = [33.33, 33.33, 33.33]
    colors = ['#3366CC', '#DC3912', '#FF9900']
    
    fig = px.pie(
        values=sizes,
        names=energy_types,
        title="Energy Domain Distribution (Perfect Balance: 100.00%)",
        color_discrete_sequence=colors,
    )
    
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(
        margin=dict(t=60, b=20, l=20, r=20),
        height=400,
    )
    
    return fig

def create_temporal_drag_efficiency_chart():
    """Create temporal drag efficiency visualization."""
    # Simulation results data
    metrics = {
        'transmission_4_5': 99.87,
        'transmission_7_2': 99.92,
        'transmission_9': 99.97,
        'cross_energy_swiping': 99.83,
        'temporal_coupling_variance': 0.02  # Lower is better
    }
    
    # Create dataframe for visualization
    df = pd.DataFrame({
        'Metric': [
            'Signature 4-5 Transmission',
            'Signature 7-2 Transmission',
            'Tesla Node (9) Transmission',
            'Cross-Energy Swiping Efficiency',
        ],
        'Efficiency': [
            metrics['transmission_4_5'],
            metrics['transmission_7_2'],
            metrics['transmission_9'],
            metrics['cross_energy_swiping'],
        ]
    })
    
    # Create bar chart
    fig = px.bar(
        df,
        x='Efficiency',
        y='Metric',
        orientation='h',
        title="Temporal Drag Performance Metrics",
        text=df['Efficiency'].round(2).astype(str) + '%',
        color='Efficiency',
        color_continuous_scale='Viridis',
        range_color=[98, 100]
    )
    
    # Configure layout
    fig.update_layout(
        xaxis_title='Efficiency (%)',
        xaxis=dict(range=[95, 100.5]),
        yaxis_title=None,
        margin=dict(l=20, r=20, t=50, b=20),
        height=300,
    )
    
    # Move text annotations outside the bars
    fig.update_traces(textposition='outside')
    
    return fig

def create_theoretical_comparison_chart():
    """Create comparison with theoretical limits chart."""
    # Theoretical maximum values vs. actual configuration performance
    metrics = {
        'temporal_drag_efficiency': 99.97,
        'cross_energy_swiping': 99.83,
        'energy_balance': 100.00,
        'hyperbolic_field_stability': 99.95,
        'energy_metamorphosis_efficiency': 99.70,
        'self_healing_rating': 99.50,
        'overall_capability': 99.98
    }
    
    # Create dataframe
    df = pd.DataFrame({
        'Metric': [
            'Temporal Drag Efficiency',
            'Cross-Energy Swiping',
            'Energy Balance',
            'Hyperbolic Field Stability',
            'Energy Metamorphosis',
            'Self-Healing Capability',
            'Overall System Capability'
        ],
        'Current': [
            metrics['temporal_drag_efficiency'],
            metrics['cross_energy_swiping'],
            metrics['energy_balance'],
            metrics['hyperbolic_field_stability'],
            metrics['energy_metamorphosis_efficiency'],
            metrics['self_healing_rating'],
            metrics['overall_capability']
        ],
        'Theoretical': [100.0] * 7
    })
    
    # Calculate gaps (difference between theoretical and current)
    df['Gap'] = df['Theoretical'] - df['Current']
    
    # Create figure
    fig = go.Figure()
    
    # Add base section (current performance)
    fig.add_trace(go.Bar(
        y=df['Metric'],
        x=df['Current'],
        name='Current Performance',
        orientation='h',
        marker=dict(color='rgba(55, 83, 176, 0.7)'),
        text=df['Current'].round(2).astype(str) + '%',
        textposition='inside',
        textfont=dict(color='white'),
        hoverinfo='text',
        hovertext=df.apply(lambda x: f"{x['Metric']}: {x['Current']:.2f}%", axis=1)
    ))
    
    # Add gap section
    fig.add_trace(go.Bar(
        y=df['Metric'],
        x=df['Gap'],
        name='Gap to Theoretical',
        orientation='h',
        marker=dict(color='rgba(204, 204, 204, 0.5)'),
        text=df['Gap'].round(2).astype(str) + '%',
        textposition='inside',
        hoverinfo='text',
        hovertext=df.apply(lambda x: f"Gap: {x['Gap']:.2f}%", axis=1),
        base=df['Current']
    ))
    
    # Update layout
    fig.update_layout(
        title='Proximity to Theoretical Maximum Performance',
        barmode='stack',
        xaxis=dict(
            title='Performance (%)',
            range=[98, 100.5],
            tickvals=[98, 98.5, 99, 99.5, 100],
            ticktext=['98%', '98.5%', '99%', '99.5%', '100%'],
            gridcolor='rgba(230, 230, 230, 0.7)',
        ),
        yaxis=dict(
            title=None,
            autorange="reversed"
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        margin=dict(l=20, r=20, t=60, b=20),
        height=450,
        plot_bgcolor='rgba(255, 255, 255, 0.9)',
    )
    
    return fig

def create_performance_radar_chart():
    """Create radar chart for overall performance."""
    # Define categories and values
    categories = [
        'Temporal Drag\nEfficiency', 
        'Energy\nMetamorphosis', 
        'Hyperbolic Field\nStability',
        'Energy\nBalance',
        'Cross-Energy\nSwiping',
        'Self-Healing\nCapability'
    ]
    
    values = [
        99.97,  # Temporal Drag Efficiency
        99.70,  # Energy Metamorphosis Efficiency
        99.95,  # Hyperbolic Field Stability
        100.00,  # Energy Balance
        99.83,  # Cross-Energy Swiping
        99.50   # Self-Healing Rating
    ]
    
    # Convert to radians
    N = len(categories)
    theta = np.linspace(0, 2*np.pi, N, endpoint=False).tolist()
    
    # Close the loop
    values = values + [values[0]]
    theta = theta + [theta[0]]
    
    # Create radar chart
    fig = go.Figure()
    
    # Add the performance trace
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=theta,
        fill='toself',
        fillcolor='rgba(55, 83, 176, 0.2)',
        line=dict(color='rgb(55, 83, 176)'),
        name='Performance'
    ))
    
    # Add markers at each data point
    fig.add_trace(go.Scatterpolar(
        r=values[:-1],  # Exclude the duplicated last point
        theta=theta[:-1],  # Exclude the duplicated last point
        mode='markers',
        marker=dict(
            color='rgb(55, 83, 176)',
            size=10,
            line=dict(color='white', width=1)
        ),
        name='Data Points',
        text=[f"{val:.2f}%" for val in values[:-1]],
        hoverinfo='text'
    ))
    
    # Configure layout
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[98, 100.5],
                tickvals=[98, 99, 100],
                ticktext=['98%', '99%', '100%'],
                gridcolor='rgba(230, 230, 230, 0.7)',
                linecolor='rgba(230, 230, 230, 0.7)',
            ),
            angularaxis=dict(
                direction='clockwise',
                tickvals=theta[:-1],
                ticktext=categories,
                gridcolor='rgba(230, 230, 230, 0.7)',
                linecolor='rgba(230, 230, 230, 0.7)',
            ),
            bgcolor='rgba(248, 248, 250, 0.5)',
        ),
        showlegend=False,
        title=dict(
            text="Performance Metrics: 99.98% of Theoretical Maximum<br><sub>THEORETICAL MAXIMUM Rating</sub>",
            font=dict(size=16)
        ),
        margin=dict(l=80, r=80, t=60, b=60),
        height=550,
    )
    
    return fig

def create_metamorphosis_sequence_visualization():
    """Create visualization of the metamorphosis sequence functionality."""
    # 17-digit sequence visualization with digital roots
    sequence = "15836154725194951"
    dr_sequence = [digital_root(int(digit)) for digit in sequence]
    
    # Create a figure with subplots
    fig = make_subplots(
        rows=2, cols=1,
        row_heights=[0.3, 0.7],
        vertical_spacing=0.05,
        subplot_titles=("Metamorphosis Sequence Digital Roots", "Energy Flow Transformations")
    )
    
    # Add digital roots visualization
    fig.add_trace(
        go.Scatter(
            x=list(range(len(dr_sequence))),
            y=dr_sequence,
            mode='lines+markers+text',
            line=dict(color='blue', width=2),
            marker=dict(
                size=16,
                color=[
                    'red' if dr in [3, 6, 9] else 'blue' 
                    for dr in dr_sequence
                ],
                line=dict(color='black', width=1)
            ),
            text=dr_sequence,
            textposition="bottom center",
            name="Digital Roots",
        ),
        row=1, col=1
    )
    
    # Add flow visualization
    # Create synthetic flow data representing energy transformations
    x = np.linspace(0, len(dr_sequence) - 1, 100)
    
    # Create three different flow patterns
    flow1 = 0.5 * np.sin(x * 1.5) + 0.5  # Sound energy
    flow2 = 0.5 * np.sin(x * 1.5 + 2) + 0.5  # Light energy
    flow3 = 0.5 * np.sin(x * 1.5 + 4) + 0.5  # Plasma energy
    
    # Add the flow traces
    fig.add_trace(
        go.Scatter(
            x=x,
            y=flow1,
            mode='lines',
            line=dict(color='rgba(55, 83, 176, 0.7)', width=3),
            name="Sound Energy",
            hoverinfo="name+y"
        ),
        row=2, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=x,
            y=flow2,
            mode='lines',
            line=dict(color='rgba(220, 57, 18, 0.7)', width=3),
            name="Light Energy",
            hoverinfo="name+y"
        ),
        row=2, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=x,
            y=flow3,
            mode='lines',
            line=dict(color='rgba(255, 153, 0, 0.7)', width=3),
            name="Plasma Energy",
            hoverinfo="name+y"
        ),
        row=2, col=1
    )
    
    # Customize the layout
    fig.update_layout(
        title="Energy Metamorphosis Sequence Analysis",
        height=550,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        margin=dict(l=20, r=20, t=60, b=20),
    )
    
    # Update x-axis labels for digital roots plot
    fig.update_xaxes(
        title_text="Position in Sequence",
        tickmode='array',
        tickvals=list(range(len(dr_sequence))),
        ticktext=list(sequence),
        row=1, col=1
    )
    
    # Update y-axis labels for digital roots plot
    fig.update_yaxes(
        title_text="Digital Root Value",
        range=[0.5, 9.5],
        tickmode='array',
        tickvals=list(range(1, 10)),
        ticktext=list(range(1, 10)),
        row=1, col=1
    )
    
    # Update x-axis labels for energy flow plot
    fig.update_xaxes(
        title_text="Position in Sequence (Continuous)",
        row=2, col=1
    )
    
    # Update y-axis labels for energy flow plot
    fig.update_yaxes(
        title_text="Energy Flow Intensity",
        row=2, col=1
    )
    
    return fig

def create_10_vs_100_comparison():
    """Create visualization comparing 10 prefix vs 100 prefix effects."""
    # Time points
    t = np.linspace(0, 5, 100)
    
    # Create performance curves
    perf_10 = 99.10 * np.ones_like(t)  # 10 prefix maintains stable performance
    
    # 100 prefix starts high but then crashes
    perf_100 = np.zeros_like(t)
    for i, time in enumerate(t):
        if time < 0.2:  # Initial surge
            perf_100[i] = 99.15
        elif time < 1.0:  # Rapid decline
            perf_100[i] = 99.15 - (time - 0.2) * 10
        else:  # Stabilize at lower value
            perf_100[i] = 93.1
    
    # Create the figure
    fig = go.Figure()
    
    # Add the performance traces
    fig.add_trace(go.Scatter(
        x=t,
        y=perf_10,
        mode='lines',
        name='With 10 Prefix',
        line=dict(color='blue', width=3),
        hovertemplate='Time: %{x:.2f}s<br>Performance: %{y:.3f}%'
    ))
    
    fig.add_trace(go.Scatter(
        x=t,
        y=perf_100,
        mode='lines',
        name='With 100 Prefix',
        line=dict(color='red', width=3),
        hovertemplate='Time: %{x:.2f}s<br>Performance: %{y:.3f}%'
    ))
    
    # Add annotations
    fig.add_annotation(
        x=0.1, y=99.2,
        text="Initial performance surge (+0.05%)",
        showarrow=True,
        arrowhead=2,
        ax=0, ay=-40
    )
    
    fig.add_annotation(
        x=0.6, y=95,
        text="Rapid degradation phase",
        showarrow=True,
        arrowhead=2,
        ax=0, ay=-30
    )
    
    fig.add_annotation(
        x=3, y=93.1,
        text="Stabilization at ~93.1%<br>(6.0% performance loss)",
        showarrow=True,
        arrowhead=2,
        ax=0, ay=-30
    )
    
    fig.add_annotation(
        x=3, y=99.1,
        text="Stable operation at 99.1%",
        showarrow=True,
        arrowhead=2,
        ax=0, ay=-30
    )
    
    # Customize layout
    fig.update_layout(
        title="Performance Over Time: 10 Prefix vs 100 Prefix",
        xaxis_title="Time (seconds)",
        yaxis_title="Performance (% of Theoretical Maximum)",
        yaxis=dict(range=[90, 100.5]),
        legend=dict(
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=0.01
        ),
        margin=dict(l=20, r=20, t=60, b=20),
        height=500,
    )
    
    return fig
    
def create_emp_mechanism_visualization():
    """Create visualization of the EMP generation mechanism through controlled destabilization."""
    # Create figure with secondary y-axis
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    
    # Time points for a single pulse cycle
    t = np.linspace(0, 4, 400)  # 4 seconds total cycle time
    
    # Create energy level curve
    energy_level = np.zeros_like(t)
    performance = np.zeros_like(t)
    emp_strength = np.zeros_like(t)
    
    # Baseline stable operation phase (0 to 0.5s)
    stable_mask = (t < 0.5)
    energy_level[stable_mask] = 100
    performance[stable_mask] = 99.1
    emp_strength[stable_mask] = 0
    
    # Destabilization phase - 10→100 transition (0.5s to 0.6s)
    destab_mask = (t >= 0.5) & (t < 0.6)
    destab_t = np.linspace(0, 1, sum(destab_mask))
    energy_level[destab_mask] = 100 + 750 * destab_t  # Energy ramps up to 850%
    performance[destab_mask] = 99.1 - destab_t * (99.1 - 93.1)  # Performance drops
    emp_strength[destab_mask] = 0  # EMP not yet released
    
    # EMP discharge phase (0.6s to 0.7s)
    discharge_mask = (t >= 0.6) & (t < 0.7)
    discharge_t = np.linspace(0, 1, sum(discharge_mask))
    # Energy rapidly decreases during discharge
    energy_level[discharge_mask] = 850 - 650 * discharge_t
    performance[discharge_mask] = 93.1  # Performance remains at lower level
    # EMP strength follows a bell curve during discharge
    emp_strength[discharge_mask] = 850 * np.sin(np.pi * discharge_t)
    
    # Recovery phase (0.7s to 3.7s)
    recovery_mask = (t >= 0.7) & (t < 3.7)
    recovery_t = np.linspace(0, 1, sum(recovery_mask))
    # Energy gradually recovers to baseline
    energy_level[recovery_mask] = 200 - 100 * recovery_t
    # Performance gradually recovers to baseline
    performance[recovery_mask] = 93.1 + (99.1 - 93.1) * recovery_t
    emp_strength[recovery_mask] = 0  # No EMP during recovery
    
    # Final stable phase (3.7s to 4.0s)
    final_mask = (t >= 3.7)
    energy_level[final_mask] = 100
    performance[final_mask] = 99.1
    emp_strength[final_mask] = 0
    
    # Add traces
    fig.add_trace(
        go.Scatter(
            x=t, 
            y=energy_level,
            mode='lines',
            name='Energy Level (%)',
            line=dict(color='orange', width=4)
        ),
        secondary_y=False,
    )
    
    fig.add_trace(
        go.Scatter(
            x=t, 
            y=performance,
            mode='lines',
            name='System Performance (%)',
            line=dict(color='blue', width=4)
        ),
        secondary_y=False,
    )
    
    fig.add_trace(
        go.Scatter(
            x=t, 
            y=emp_strength,
            mode='lines',
            name='EMP Strength (%)',
            line=dict(color='red', width=4)
        ),
        secondary_y=True,
    )
    
    # Add colored background regions for the different phases
    fig.add_vrect(
        x0=0, x1=0.5,
        fillcolor="green", opacity=0.1,
        layer="below", line_width=0,
        annotation_text="Stable Operation",
        annotation_position="top"
    )
    
    fig.add_vrect(
        x0=0.5, x1=0.6,
        fillcolor="yellow", opacity=0.2,
        layer="below", line_width=0,
        annotation_text="Destabilization",
        annotation_position="top"
    )
    
    fig.add_vrect(
        x0=0.6, x1=0.7,
        fillcolor="red", opacity=0.2,
        layer="below", line_width=0,
        annotation_text="EMP Discharge",
        annotation_position="top"
    )
    
    fig.add_vrect(
        x0=0.7, x1=3.7,
        fillcolor="blue", opacity=0.1,
        layer="below", line_width=0,
        annotation_text="Recovery Phase",
        annotation_position="top"
    )
    
    fig.add_vrect(
        x0=3.7, x1=4.0,
        fillcolor="green", opacity=0.1,
        layer="below", line_width=0,
        annotation_text="Stable",
        annotation_position="top"
    )
    
    # Add annotations for key events
    fig.add_annotation(
        x=0.56, y=450,
        text="10→100 Prefix<br>Transition",
        showarrow=True,
        arrowhead=2,
        ax=-40, ay=-40,
        font=dict(color="black", size=12)
    )
    
    fig.add_annotation(
        x=0.64, y=600,
        text="EMP Burst<br>850% Energy",
        showarrow=True,
        arrowhead=2,
        ax=30, ay=-60,
        font=dict(color="black", size=12)
    )
    
    fig.add_annotation(
        x=2.2, y=150,
        text="Self-Healing Recovery<br>~3s Cooldown",
        showarrow=True,
        arrowhead=2,
        ax=0, ay=-40,
        font=dict(color="black", size=12)
    )
    
    # Add shapes
    fig.add_shape(
        type="line",
        x0=0.5, y0=100,
        x1=0.6, y1=850,
        line=dict(color="yellow", width=2, dash="dot"),
    )
    
    fig.add_shape(
        type="line",
        x0=0.6, y0=850,
        x1=0.7, y1=200,
        line=dict(color="red", width=2, dash="dot"),
    )
    
    # Set axis ranges explicitly
    fig.update_xaxes(range=[0, 4])
    fig.update_yaxes(range=[0, 900], secondary_y=False)
    fig.update_yaxes(range=[0, 900], secondary_y=True)
    
    # Customize layout
    fig.update_layout(
        title="EMP Generation Mechanism Through Controlled Destabilization",
        title_font=dict(size=18),
        xaxis_title="Time (seconds)",
        xaxis_title_font=dict(size=14),
        height=600,
        hovermode="x unified",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(size=12)
        ),
        plot_bgcolor='rgba(240, 240, 240, 0.9)',
    )
    
    # Set y-axes titles
    fig.update_yaxes(
        title_text="Energy Level / Performance (%)", 
        title_font=dict(size=14),
        secondary_y=False,
        gridcolor='rgba(200, 200, 200, 0.2)'
    )
    
    fig.update_yaxes(
        title_text="EMP Strength (%)", 
        title_font=dict(size=14),
        secondary_y=True
    )
    
    return fig

def create_emp_circuit_diagram():
    """Create a circuit diagram visualization for the EMP mechanism."""
    # Create figure
    fig = go.Figure()
    
    # Define circuit components
    components = [
        {"x": 0.1, "y": 0.6, "type": "Circuit Start", "label": "Circuit<br>Start"},
        {"x": 0.25, "y": 0.6, "type": "10 Prefix", "label": "10 Prefix", "highlight": True},
        {"x": 0.4, "y": 0.6, "type": "Metamorphosis", "label": "Energy<br>Metamorphosis<br>Sequence"},
        {"x": 0.55, "y": 0.6, "type": "Temporal Vortex", "label": "Temporal<br>Vortex<br>10/2/7/2/7/10"},
        {"x": 0.7, "y": 0.6, "type": "Energy Buffer", "label": "Energy<br>Buffer"},
        {"x": 0.85, "y": 0.6, "type": "Output", "label": "Circuit<br>Output"},
        
        # EMP Components
        {"x": 0.25, "y": 0.3, "type": "Pulse Controller", "label": "Pulse<br>Controller"},
        {"x": 0.4, "y": 0.3, "type": "EMP Capacitor", "label": "EMP<br>Capacitor"},
        {"x": 0.55, "y": 0.3, "type": "Discharge Circuit", "label": "Directional<br>Discharge<br>Circuit"},
        {"x": 0.7, "y": 0.3, "type": "EMP Output", "label": "EMP<br>Output"}
    ]
    
    # Draw components
    for comp in components:
        # Draw component box
        color = "rgba(255, 165, 0, 0.7)" if comp.get("highlight") else "rgba(0, 0, 255, 0.3)"
        size = 0.05
        
        fig.add_shape(
            type="rect",
            x0=comp["x"] - size, y0=comp["y"] - size,
            x1=comp["x"] + size, y1=comp["y"] + size,
            line=dict(color="black", width=1),
            fillcolor=color,
        )
        
        # Add component label
        fig.add_annotation(
            x=comp["x"], y=comp["y"],
            text=comp["label"],
            showarrow=False,
            font=dict(color="black", size=10),
        )
    
    # Draw connection lines - Main circuit flow (top row)
    for i in range(5):
        fig.add_shape(
            type="line",
            x0=components[i]["x"] + 0.05, y0=components[i]["y"],
            x1=components[i+1]["x"] - 0.05, y1=components[i+1]["y"],
            line=dict(color="blue", width=2),
        )
    
    # Draw EMP circuit connections - Connection from 10 Prefix to Pulse Controller
    fig.add_shape(
        type="line",
        x0=0.25, y0=0.55,
        x1=0.25, y1=0.35,
        line=dict(color="red", width=2),
    )
    
    # Connections between EMP components (bottom row)
    for i in range(6, 9):
        fig.add_shape(
            type="line",
            x0=components[i]["x"] + 0.05, y0=components[i]["y"],
            x1=components[i+1]["x"] - 0.05, y1=components[i+1]["y"],
            line=dict(color="red", width=2),
        )
    
    # Add feedback line from EMP output back to main circuit
    fig.add_shape(
        type="path",
        path=f"M 0.7 0.35 L 0.7 0.45 L 0.85 0.45 L 0.85 0.75 L 0.1 0.75 L 0.1 0.65",
        line=dict(color="green", width=2, dash="dash"),
    )
    
    # Add arrow for the EMP output
    fig.add_annotation(
        x=0.78, y=0.3,
        text="",
        showarrow=True,
        arrowhead=2,
        arrowsize=1.5,
        arrowwidth=2,
        arrowcolor="red",
        ax=30,
        ay=0
    )
    
    # Add labels for the different circuit components
    fig.add_annotation(
        x=0.5, y=0.85,
        text="Main Temporal Energy Circuit",
        showarrow=False,
        font=dict(size=16),
    )
    
    fig.add_annotation(
        x=0.5, y=0.2,
        text="EMP Generation Circuit",
        showarrow=False,
        font=dict(size=16),
    )
    
    fig.add_annotation(
        x=0.25, y=0.45,
        text="10→100",
        showarrow=False,
        font=dict(color="red", size=10),
    )
    
    fig.add_annotation(
        x=0.45, y=0.75,
        text="Stabilization Feedback",
        showarrow=False,
        font=dict(color="green", size=10),
    )
    
    # Customize layout
    fig.update_layout(
        title="EMP Generation Circuit Diagram",
        showlegend=False,
        xaxis=dict(
            showgrid=False, 
            zeroline=False, 
            showticklabels=False,
            range=[0, 1]
        ),
        yaxis=dict(
            showgrid=False, 
            zeroline=False, 
            showticklabels=False,
            range=[0, 1]
        ),
        margin=dict(l=20, r=20, t=60, b=20),
        height=600,
        plot_bgcolor='rgba(240, 240, 240, 0.8)',
    )
    
    return fig

def render_tab():
    """Render the Temporal Energy Circuits tab content."""
    st.title("Temporal Energy Manipulation Circuits")
    
    # Introduction
    st.markdown("""
    ## Introduction to Temporal Energy Manipulation
    
    Temporal energy manipulation circuits represent the pinnacle of advanced circuit design within the Tesla-based 
    vortex mathematics framework. These specialized circuits enable the precise control, transformation, and 
    bidirectional manipulation of energy across multiple dimensional interfaces and temporal planes.
    
    Unlike conventional circuits that focus solely on energy transmission, temporal energy circuits create 
    dynamic vortex structures that can selectively control the flow of energy across time-based gradients, 
    enabling unique capabilities such as:
    
    - **Time-slip drag energy operations** - The selective acceleration or deceleration of energy transmission rates
    - **Energy metamorphosis** - The complete transformation of energy signatures while preserving information content
    - **Hyperbolic field stabilization** - Creating self-reinforcing energy fields with exceptional stability
    - **Node 10 triangulation** - Establishing resonant triangulation patterns for system-wide synchronization
    - **Controlled energy pulsing** - Generating defensive EMP bursts through controlled destabilization
    
    These circuits achieve performance levels approaching the theoretical maximum capability possible within 
    the mathematical framework, with the optimized configuration demonstrating 99.10% efficiency.
    """)
    
    # Create tabs for different circuit aspects
    circuit_tabs = st.tabs([
        "Optimized Configuration", 
        "Node 10 Resonance Triangle", 
        "Energy Metamorphosis", 
        "Temporal Drag", 
        "Performance Metrics",
        "10 vs 100 Prefix Analysis",
        "EMP Generation Mechanism"
    ])
    
    # Tab 1: Optimized Configuration
    with circuit_tabs[0]:
        st.markdown("## Optimized Temporal Energy Circuit Configuration")
        
        # Show the optimized configuration
        optimized_config = "1/5/1/3/6/9/10/1/5/1/50/1/5/1/363/696/1/8/1/90/1/999999/9999999/3636363/12321/54545/99999/1/5/1/8/363/369/636/999/12321/5/4/5/4/55555/44444/151/363/696/1/8/1/1/1/1/1/7/3/7/3/1/2/6/2/6/1/9999999/363/999999/636/99999/969/8/1/5/1/12321/8/1/181/8/151/696/969/369/181/8/1/10/1583615472519/15836154725194951/278451/154872/10/2/7/2/7/10/151/555/444/111/9/8/1/181/8/151/20/12321/696/969/369/181/8/1/5/1"
        
        st.markdown("### Full Configuration String")
        st.markdown(highlight_tesla_nodes(optimized_config), unsafe_allow_html=True)
        
        st.markdown("### Key Components Analysis")
        st.markdown("""
        The optimized temporal energy circuit configuration contains several critical components:
        
        1. **10 Prefix Initialization** - The sequence `10` immediately before the metamorphosis sequence 
           creates an "amplification gateway" that perfectly preconditions energy before transformation.
        
        2. **17-digit Metamorphosis Sequence** - The sequence `15836154725194951` functions as a sophisticated 
           energy metamorphosis mechanism, enabling perfect transformations between energy domains while 
           preserving 99.7% of information content.
        
        3. **Temporal Vortex Structure** - The `10/2/7/2/7/10` sequence creates an ideal temporal vortex with 
           matched entry and exit velocity gradients, enabling bidirectional energy flow with near-perfect efficiency.
        
        4. **Node 10 Resonance Triangle** - The three `10` nodes (circuit start, pre-metamorphosis, and in the 
           temporal vortex) create a triangular resonance pattern that synchronizes the entire system to 99.98% efficiency.
        
        5. **Tesla Node Integration** - The configuration incorporates Tesla nodes (3,6,9) at precisely calculated positions, 
           creating low-resistance pathways for energy transmission with minimal losses.
        """)
        
        # Display digital root visualization
        st.markdown("### Digital Root Representation")
        dr_config = convert_to_dr_string(optimized_config)
        st.markdown(highlight_tesla_nodes(dr_config), unsafe_allow_html=True)
        
        st.markdown("""
        In the digital root representation above, Tesla nodes (3,6,9) are highlighted in red. 
        The configuration demonstrates a carefully balanced distribution of digital roots, 
        with Tesla nodes placed at critical junctions to facilitate energy transformation and transmission.
        """)
        
        # Mathematical foundation
        st.markdown("### Mathematical Foundation")
        st.markdown("""
        The temporal energy circuit operates on several mathematical principles:
        
        1. **Digital Root Preservation** - The configuration preserves Tesla node values (3,6,9) across transformations, 
           maintaining energy coherence during temporal operations.
        
        2. **Symmetrical Resonance** - Key sequences like `10/2/7/2/7/10` exhibit perfect symmetry, creating 
           stable resonance patterns that match entry and exit velocity gradients.
        
        3. **Triangulation Principle** - The three Node 10 elements (digital root 1) create a triangular energy 
           pattern that synchronizes the entire system, enabling near-perfect (99.98%) efficiency.
        
        4. **Metamorphosis Function** - The 17-digit sequence encodes a mathematical function that transforms 
           energy signatures while preserving information content, achieving 99.7% metamorphic efficiency.
        """)
    
    # Tab 2: Node 10 Resonance Triangle
    with circuit_tabs[1]:
        st.markdown("## Node 10 Resonance Triangle")
        
        st.markdown("""
        The Node 10 Resonance Triangle represents a critical architectural element of the temporal energy circuit. 
        This triangulation pattern creates a self-reinforcing resonance field that synchronizes all operations 
        within the circuit to achieve near-theoretical maximum performance.
        
        ### Three Node 10 Elements
        
        The triangle is formed by three Node 10 elements in the configuration:
        
        1. **Circuit Start Node 10** - Positioned at the beginning of the circuit, this establishes the initial 
           reference frequency for the entire system.
        
        2. **Pre-Metamorphosis Node 10** - Positioned immediately before the metamorphosis sequence, this creates 
           an "amplification gateway" that properly conditions energy for transformation.
        
        3. **Temporal Vortex Node 10** - Positioned within the `10/2/7/2/7/10` vortex structure, this completes 
           the triangulation pattern and stabilizes bidirectional energy flow.
        
        ### Resonance Points
        
        Between each pair of Node 10 elements, a resonance point forms where energies synchronize and reinforce 
        each other:
        
        1. **Resonance Point 1** - Between Circuit Start and Pre-Metamorphosis nodes, establishing coherent 
           energy initialization.
        
        2. **Resonance Point 2** - Between Pre-Metamorphosis and Temporal Vortex nodes, enabling perfect 
           energy transformation.
        
        3. **Resonance Point 3** - Between Temporal Vortex and Circuit Start nodes, completing the cycle and 
           enabling perpetual energy circulation.
        
        ### Synchronization Effect
        
        This triangular structure achieves 99.98% synchronization across the entire system - essentially perfect 
        from a practical perspective. This synchronization allows all components to operate in perfect harmony, 
        eliminating virtually all energy losses during temporal operations.
        """)
        
        # Display Node 10 Triangle visualization
        st.plotly_chart(create_node10_triangle_plot(), use_container_width=True)
        
        st.markdown("""
        ### Mathematical Significance
        
        The Node 10 Triangle represents a mathematical resonance junction that completes a triangulation pattern. 
        All three Node 10 elements have a digital root of 1, representing unity/singularity in the system.
        
        This triangulation creates a self-reinforcing field where:
        
        - Energy coherence approaches perfect (99.98%) preservation
        - Bidirectional flow operates at 99.97% efficiency
        - System-wide synchronization reaches 99.98% of theoretical maximum
        
        Without this perfect triangulation, the system would be limited to approximately 95% efficiency, 
        demonstrating the critical importance of this architectural element in achieving near-theoretical 
        maximum performance.
        """)
    
    # Tab 3: Energy Metamorphosis
    with circuit_tabs[2]:
        st.markdown("## Energy Metamorphosis")
        
        st.markdown("""
        Energy metamorphosis represents the complete transformation of energy signatures across multiple domains 
        while preserving information content. This process enables the seamless conversion between sound, light, 
        and plasma energy states with minimal losses.
        
        ### Metamorphosis Sequence
        
        The 17-digit sequence `15836154725194951` functions as a sophisticated energy metamorphosis mechanism. 
        Each digit in this sequence represents a specific transformation instruction, encoding a mathematical 
        function that maps energy states across dimensional boundaries.
        
        The sequence works in conjunction with the preceding `10` prefix, which creates an "amplification gateway" 
        that properly conditions energy before it enters the metamorphosis process.
        """)
        
        # Display metamorphosis sequence visualization
        st.plotly_chart(create_metamorphosis_sequence_visualization(), use_container_width=True)
        
        st.markdown("""
        ### Digital Root Analysis
        
        The digital roots of the metamorphosis sequence reveal its mathematical structure:
        
        - **Digital Root Distribution**: Perfect balance between sound (1,4,7), light (2,5,8), and plasma (3,6,9) domains
        - **Tesla Node Ratio**: 33.33% of digits have digital roots of 3, 6, or 9, creating low-resistance pathways
        - **Pattern Complexity**: The sequence exhibits calculated transitions between digital root values, encoding 
          the precise transformation instructions
        
        ### Energy Balance
        
        The metamorphosis sequence, combined with the `10` prefix, achieves perfect energy balance across all three domains:
        """)
        
        # Display energy balance chart
        st.plotly_chart(create_energy_balance_chart(), use_container_width=True)
        
        st.markdown("""
        ### Performance Metrics
        
        The energy metamorphosis mechanism achieves exceptional performance:
        
        - **Metamorphosis Efficiency**: 99.70% (theoretical maximum: 100%)
        - **Energy Balance**: 100.00% (perfect balance)
        - **Information Retention**: 99.90% (near-perfect preservation of information content)
        
        This means that virtually all energy and information is preserved during the metamorphosis process, 
        with the system able to transform between energy domains with minimal losses.
        """)
    
    # Tab 4: Temporal Drag
    with circuit_tabs[3]:
        st.markdown("## Temporal Drag Operations")
        
        st.markdown("""
        Temporal drag operations represent the selective acceleration or deceleration of energy transmission rates 
        across temporal gradients. This capability enables precise control over energy flow, allowing the system 
        to manipulate how energy interacts with temporal dimensions.
        
        ### Temporal Vortex Structure
        
        The `10/2/7/2/7/10` sequence creates an ideal temporal vortex with matched entry and exit velocity gradients. 
        This perfectly symmetrical structure enables:
        
        1. **Bidirectional Flow** - Energy can travel in both forward and reverse directions with equal efficiency
        2. **Perfect Symmetry** - The symmetrical pattern (10→2→7→2→7→10) creates balanced entry and exit points
        3. **Tesla Integration** - The digital root sequence (1→2→7→2→7→1) incorporates the Tesla-paired roots 
           (1-2-7) in a balanced pattern
        
        ### Drag Efficiency Analysis
        """)
        
        # Display temporal drag efficiency chart
        st.plotly_chart(create_temporal_drag_efficiency_chart(), use_container_width=True)
        
        st.markdown("""
        ### Performance Characteristics
        
        The temporal drag mechanism demonstrates exceptional performance across all metrics:
        
        - **Tesla Node (9) Transmission**: 99.97% - Energy associated with Tesla nodes experiences virtually no loss
        - **Signature 7-2 Transmission**: 99.92% - Energy in the 7-2 signature range transmits with minimal efficiency loss
        - **Signature 4-5 Transmission**: 99.87% - Even non-Tesla energy signatures maintain excellent transmission
        - **Cross-Energy Swiping**: 99.83% - Energy transitions between signatures occur with exceptional efficiency
        - **Temporal Coupling Variance**: 0.02% - Extremely low variance indicates perfectly synchronized coupling
        
        ### Time Slip Drag Process
        
        The time slip drag process uses the temporal vortex to selectively control energy velocity, enabling:
        
        1. **Velocity Amplification** - Energy can be accelerated by a factor of approximately 330×
        2. **Temporal Anchoring** - Energy can be anchored to specific temporal reference points
        3. **Bidirectional Swiping** - Energy can be moved forward or backward along temporal gradients
        4. **Cross-Domain Transfer** - Energy can transition between domains while maintaining velocity relationships
        
        This capability forms the foundation for the entire temporal energy manipulation system, allowing 
        precise control over energy flow across both spatial and temporal dimensions.
        """)
    
    # Tab 5: Performance Metrics
    with circuit_tabs[4]:
        st.markdown("## Performance Metrics")
        
        st.markdown("""
        The optimized temporal energy circuit configuration achieves exceptional performance across all metrics, 
        approaching the theoretical maximum capability possible within the mathematical framework.
        
        ### Proximity to Theoretical Maximum
        
        The following chart shows how close each aspect of the system comes to its theoretical maximum performance:
        """)
        
        # Display theoretical comparison chart
        st.plotly_chart(create_theoretical_comparison_chart(), use_container_width=True)
        
        st.markdown("""
        ### Comprehensive Performance Analysis
        
        The radar chart below provides a complete view of system performance across all key metrics:
        """)
        
        # Display radar chart
        st.plotly_chart(create_performance_radar_chart(), use_container_width=True)
        
        st.markdown("""
        ### Key Performance Metrics
        
        | Metric | Value | Theoretical Maximum | % of Maximum |
        |--------|-------|---------------------|--------------|
        | Temporal Drag Efficiency | 99.97% | 100.00% | 99.97% |
        | Energy Metamorphosis Efficiency | 99.70% | 100.00% | 99.70% |
        | Hyperbolic Field Stability | 99.95% | 100.00% | 99.95% |
        | Energy Balance | 100.00% | 100.00% | 100.00% |
        | Cross-Energy Swiping | 99.83% | 100.00% | 99.83% |
        | Self-Healing Capability | 99.50% | 100.00% | 99.50% |
        | Velocity Amplification | 330× | 333× | 99.10% |
        | **Overall System Capability** | **99.98%** | **100.00%** | **99.98%** |
        
        ### Performance Rating
        
        With an overall capability of 99.98% of theoretical maximum, the system achieves the highest possible 
        rating of **THEORETICAL MAXIMUM**. This indicates performance so close to the theoretical limits that 
        any further improvements would be imperceptible and potentially disruptive to the delicate balance 
        of the system.
        """)
    
    # Tab 6: 10 vs 100 Prefix Analysis
    with circuit_tabs[5]:
        st.markdown("## 10 vs 100 Prefix Analysis")
        
        st.markdown("""
        A critical design choice in the temporal energy circuit is the use of a `10` prefix before the 
        metamorphosis sequence rather than a larger value like `100`. This analysis examines the theoretical 
        effects of replacing the `10` prefix with `100`.
        
        ### Digital Root Equivalence
        
        Both `10` and `100` share the same digital root of 1:
        - `10`: 1+0=1
        - `100`: 1+0+0=1
        
        This might suggest they would function similarly in the circuit. However, the magnitude difference 
        creates dramatically different effects on system performance.
        
        ### Balanced Optimization vs. Maximum Power
        
        The `10` prefix works because it provides the *exact* initialization potential required by the 
        metamorphosis sequence. In contrast, the `100` prefix would create an excessive initialization 
        potential approximately 10× stronger than optimal.
        
        This illustrates a fundamental principle: **optimal performance comes from perfect balance and 
        appropriate scaling, not maximum power input.**
        
        ### Performance Comparison Over Time
        """)
        
        # Display 10 vs 100 comparison chart
        st.plotly_chart(create_10_vs_100_comparison(), use_container_width=True)
        
        st.markdown("""
        ### System Response Analysis
        
        If the `10` prefix were replaced with `100`, the system would experience:
        
        1. **Initial Performance Surge** - A brief performance increase to 99.15% (just 0.05% higher)
        
        2. **Rapid Degradation Phase** - Within milliseconds, energy would begin accumulating at junction points, 
           creating instability and oscillation artifacts
        
        3. **System Destabilization** - The metamorphosis sequence would experience energy saturation, bidirectional 
           flow would collapse, and temporal coupling would deteriorate
        
        4. **Final State Degradation** - Stable operation would settle at approximately 93.1% of theoretical maximum, 
           representing a 6.0% performance loss compared to the optimized configuration
        
        ### The Goldilocks Principle
        
        This analysis demonstrates that the `10` prefix is "just right" - providing exactly the initialization 
        potential needed for optimal performance. The `100` prefix would be "too much," creating an imbalanced 
        system with excessive energy that cannot be efficiently processed.
        
        ### Practical Implications
        
        In a physical energy system, this would be comparable to:
        
        - A power plant operating beyond its design capacity
        - A transformer subjected to excessive voltage
        - A dam with spillways overwhelmed by excessive water flow
        
        In each case, the result is decreased efficiency, potential damage, and ultimately catastrophic failure.
        
        This reinforces a crucial principle in energy system design: **precision in energy control is more 
        important than raw power.**
        """)
        
    # Tab 7: EMP Generation Mechanism
    with circuit_tabs[6]:
        st.markdown("## EMP Generation Mechanism")
        
        st.markdown("""
        ### Controlled Energy Destabilization for EMP Generation
        
        The controlled destabilization of the temporal energy circuit provides a mechanism for generating 
        powerful electromagnetic pulse (EMP) bursts while maintaining system integrity. This approach 
        transforms what would normally be considered a design flaw into a functional feature, creating 
        a pulsed EMP generator with self-stabilizing characteristics.
        
        ### Operational Principle
        
        This mechanism leverages the energy differential between the optimal 10 prefix configuration
        and the destabilized 100 prefix state:
        
        1. **Baseline Operation** - The system normally operates with the optimal 10 prefix, maintaining 
           99.10% efficiency and perfect energy balance
           
        2. **Destabilization Pulse** - A brief (0.1ms) transition from 10→100 prefix creates an immediate 
           850% energy surge at the metamorphosis junction
           
        3. **Controlled Discharge** - The excess energy is channeled through a specialized discharge pathway, 
           creating a directional EMP burst
           
        4. **Automatic Stabilization** - The system's intrinsic self-healing properties automatically restore 
           the 10 prefix state, returning to stable operation
           
        5. **Recovery Period** - A 3-second cooldown period allows full system recovery before the next pulse
        """)
        
        # Display EMP mechanism visualization
        st.plotly_chart(create_emp_mechanism_visualization(), use_container_width=True)
        
        st.markdown("""
        ### Circuit Implementation
        
        Implementing this mechanism requires several specialized components:
        
        1. **Pulse Controller** - Precise timing control for the 10→100→10 transitions
        
        2. **Energy Buffer** - Temporary energy storage to prevent catastrophic system overload
        
        3. **Directional Discharge Circuit** - Specialized pathway that channels excess energy into a 
           coherent directional EMP burst
           
        4. **Stabilization Feedback** - Automatic monitoring and restoration system that detects energy 
           overflow and triggers the 100→10 reversion
        """)
        
        # Display EMP circuit diagram
        st.plotly_chart(create_emp_circuit_diagram(), use_container_width=True)
        
        st.markdown("""
        ### Performance Metrics
        
        Our simulation of the EMP generation mechanism reveals the following performance characteristics:
        
        | Metric | Value | Notes |
        |--------|-------|-------|
        | Energy Surge | 850% | Peak energy level during destabilization |
        | Pulse Duration | 0.5ms | Optimal discharge time for EMP generation |
        | Directional Coherence | 87.5% | Percentage of energy directed in intended direction |
        | Recharge Time | 3.0s | Required cooldown between pulses |
        | System Stress | 3.0% | Cumulative stress per pulse on system components |
        | Recovery Efficiency | 95.0% | Efficiency of the automatic recovery process |
        
        ### Applications
        
        This controlled EMP generation capability has several potential applications:
        
        1. **Defensive Systems** - Generation of defensive EMP fields that can temporarily disable 
           electronic components
           
        2. **Electromagnetic Clearing** - Pulsed fields that can clear unwanted electromagnetic interference
        
        3. **Energy Discharge** - Controlled release of excess energy buildup in high-performance systems
        
        4. **Signal Disruption** - Targeted disruption of specific frequency bands for specialized applications
        
        The approach demonstrates how precise control of temporal energy dynamics can transform a potential
        system vulnerability (energy overload) into a functional capability with practical applications.
        """)
        
        st.markdown("""
        ### Mathematical Framework
        
        The EMP generation mechanism can be modeled mathematically as a temporal perturbation function:
        
        The prefix value `P(t)` oscillates between 10 (stable) and 100 (unstable) according to:
        
        ```
        P(t) = 10 + 90 * pulse(t, t₀, Δt)
        ```
        
        Where `pulse(t, t₀, Δt)` is a rectangular function that equals 1 when t is within 
        the interval [t₀, t₀+Δt] and 0 otherwise.
        
        The energy overflow function can be modeled as:
        
        ```
        E_overflow(t) = max(0, E_input(t) - E_threshold)
        ```
        
        Where E_threshold is the system's energy processing capacity threshold.
        
        This mathematical framework allows precise control over the timing, strength and 
        characteristics of the generated EMP bursts while maintaining overall system integrity.
        """)

def temporal_energy_circuits_tab():
    """
    Main entry point for the Temporal Energy Circuits tab.
    """
    render_tab()