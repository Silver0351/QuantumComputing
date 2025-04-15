"""
Tesla Node Distribution Visualization

This module provides a visualization of the Tesla node distribution in the Hybrid Dual-Pattern Architecture,
showing how 6-9-6 patterns are used for local operations and 3-6-9 patterns for non-local communications.
"""

import numpy as np
import plotly.graph_objects as go

def create_tesla_node_distribution():
    """
    Create a visualization of the Tesla node distribution in the system
    
    Returns:
        Plotly figure object
    """
    try:
        # Create a simpler, more reliable visualization showing the Tesla patterns
        fig = go.Figure()
        
        # Define the grid bounds
        x_max = 10
        y_max = 10
        
        # Create a simplified background grid
        x_grid = np.linspace(0, x_max, 11)
        y_grid = np.linspace(0, y_max, 11)
        
        # Add a light grid background
        for x in x_grid:
            fig.add_shape(
                type="line",
                x0=x, y0=0, x1=x, y1=y_max,
                line=dict(color="rgba(200,200,200,0.2)", width=1)
            )
        
        for y in y_grid:
            fig.add_shape(
                type="line",
                x0=0, y0=y, x1=x_max, y1=y,
                line=dict(color="rgba(200,200,200,0.2)", width=1)
            )
        
        # Define Tesla nodes for local operations (6-9-6 pattern)
        local_nodes = [
            {"x": 2, "y": 2, "value": 6},
            {"x": 5, "y": 2, "value": 9},
            {"x": 8, "y": 2, "value": 6},
            {"x": 3, "y": 5, "value": 9},
            {"x": 7, "y": 5, "value": 9},
            {"x": 2, "y": 8, "value": 6},
            {"x": 5, "y": 8, "value": 9},
            {"x": 8, "y": 8, "value": 6},
        ]
        
        # Define Tesla nodes for non-local operations (3-6-9 pattern)
        nonlocal_nodes = [
            {"x": 1, "y": 3, "value": 3},
            {"x": 4, "y": 3, "value": 6},
            {"x": 7, "y": 3, "value": 9},
            {"x": 1, "y": 7, "value": 3},
            {"x": 4, "y": 7, "value": 6},
            {"x": 7, "y": 7, "value": 9},
        ]
        
        # Add connecting lines for 6-9-6 pattern (green)
        for i in range(len(local_nodes)):
            for j in range(i+1, len(local_nodes)):
                # Add lines between nodes with the same value
                if local_nodes[i]["value"] == local_nodes[j]["value"]:
                    fig.add_trace(go.Scatter(
                        x=[local_nodes[i]["x"], local_nodes[j]["x"]],
                        y=[local_nodes[i]["y"], local_nodes[j]["y"]],
                        mode="lines",
                        line=dict(color="rgba(0,128,0,0.4)", width=2),
                        showlegend=False
                    ))
        
        # Add connecting lines for 3-6-9 pattern (purple)
        for i in range(0, len(nonlocal_nodes), 3):
            if i+2 < len(nonlocal_nodes):
                # Connect 3-6-9 in each row
                fig.add_trace(go.Scatter(
                    x=[nonlocal_nodes[i]["x"], nonlocal_nodes[i+1]["x"], nonlocal_nodes[i+2]["x"]],
                    y=[nonlocal_nodes[i]["y"], nonlocal_nodes[i+1]["y"], nonlocal_nodes[i+2]["y"]],
                    mode="lines",
                    line=dict(color="rgba(128,0,128,0.4)", width=2),
                    showlegend=False
                ))
        
        # Show Tesla nodes for local operations (6-9-6 pattern)
        for node in local_nodes:
            fig.add_trace(go.Scatter(
                x=[node["x"]],
                y=[node["y"]],
                mode="markers+text",
                marker=dict(
                    size=30,
                    color="rgba(0,200,0,0.7)",
                    line=dict(color="black", width=1),
                    symbol="circle"
                ),
                text=[str(node["value"])],
                textfont=dict(size=14, color="white"),
                name="Local (6-9-6)" if node == local_nodes[0] else None,
                showlegend=True if node == local_nodes[0] else False
            ))
        
        # Show Tesla nodes for non-local operations (3-6-9 pattern)
        for node in nonlocal_nodes:
            fig.add_trace(go.Scatter(
                x=[node["x"]],
                y=[node["y"]],
                mode="markers+text",
                marker=dict(
                    size=30,
                    color="rgba(160,32,240,0.7)",
                    line=dict(color="black", width=1),
                    symbol="circle"
                ),
                text=[str(node["value"])],
                textfont=dict(size=14, color="white"),
                name="Non-Local (3-6-9)" if node == nonlocal_nodes[0] else None,
                showlegend=True if node == nonlocal_nodes[0] else False
            ))
        
        # Add some field intensity indication (low-opacity circles around nodes)
        for node in local_nodes + nonlocal_nodes:
            fig.add_trace(go.Scatter(
                x=[node["x"]],
                y=[node["y"]],
                mode="markers",
                marker=dict(
                    size=60,
                    color="rgba(128,128,128,0.1)",
                    line=dict(color="rgba(128,128,128,0.05)", width=1)
                ),
                showlegend=False
            ))
        
        # Add explanatory annotation
        fig.add_annotation(
            x=9.5,
            y=0.5,
            text="<b>Tesla Node Distribution:</b><br><br>Tesla nodes are distributed<br>using complementary patterns:<br><br>• <b>6-9-6</b> pattern for local tier operations,<br>  providing excellent coherence<br>  within functional tiers. This pattern<br>  enables stronger local connections and<br>  faster information processing.<br><br>• <b>3-6-9</b> pattern for non-local communications,<br>  enabling efficient inter-tier connections.<br>  This sequence allows for higher quantum<br>  entanglement duration and better non-local<br>  information transfer.<br><br>This dual-pattern approach creates optimal<br>energy flow pathways throughout the system<br>while maintaining perfect mathematical symmetry.",
            showarrow=False,
            bordercolor="rgba(150,150,150,0.5)",
            borderwidth=2,
            borderpad=12,
            bgcolor="rgba(250,250,250,0.95)",
            font=dict(size=13, color="#000000"),
            align="left"
        )
        
        # Update layout
        fig.update_layout(
            title={
                'text': "Tesla Node Distribution",
                'y':0.95,
                'x':0.5,
                'xanchor': 'center',
                'yanchor': 'top',
                'font': {'size': 24}
            },
            height=600,
            width=800,
            xaxis=dict(
                title="",
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                range=[-0.5, 11.5]
            ),
            yaxis=dict(
                title="",
                showgrid=False,
                zeroline=False,
                showticklabels=False,
                range=[-0.5, 10.5]
            ),
            margin=dict(l=20, r=20, t=80, b=20),
            plot_bgcolor="rgba(240,240,250,0.0)",
            paper_bgcolor="rgba(0,0,0,0)",
            legend=dict(
                x=0.01,
                y=0.99,
                bgcolor="rgba(255,255,255,0.7)",
                bordercolor="rgba(100,100,100,0.3)",
                borderwidth=1
            ),
            hovermode=False
        )
        
        return fig
    
    except Exception as e:
        # Create empty figure with error message
        fig = go.Figure()
        fig.update_layout(
            title="Error rendering Tesla node distribution",
            annotations=[
                dict(
                    text=f"Error: {str(e)}",
                    showarrow=False,
                    xref="paper",
                    yref="paper",
                    x=0.5,
                    y=0.5
                )
            ],
            height=600
        )
        return fig