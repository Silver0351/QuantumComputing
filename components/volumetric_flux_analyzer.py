"""
Volumetric Flux Analyzer Component

This component provides visualization and analysis of volumetric flux in state space tensors.
It helps users understand how gradient transitions flow through the state space and
allows for interactive exploration of flux pathways.
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import io
from PIL import Image
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from vortex_logarithmic_string_propagation import (
    generate_state_space_tensor,
    generate_logarithmic_gravity_anchor,
    analyze_volumetric_flux,
    visualize_volumetric_flux,
    digital_root
)

def render_flux_analyzer_interface():
    """Render the volumetric flux analyzer interface in Streamlit."""
    st.header("Volumetric Flux Analysis")
    
    st.write("""
    Analyze volumetric flux in state space tensors to determine trajectory and velocity patterns. 
    This helps refine logarithmic string propagation by identifying the proper flux paths for 
    gradient transitions.
    
    The string propagates as flux through the environment but translates as a straight line equation 
    relative to its environment.
    """)
    
    with st.expander("📚 About Volumetric Flux Analysis", expanded=False):
        st.markdown("""
        **Volumetric Flux Analysis** identifies natural flow patterns (trajectories and velocities) 
        in state space tensors, helping logarithmic strings follow proper gradient transition paths.
        
        Key components:
        - **Flux Vectors**: Direction and magnitude of flow at each point
        - **Tesla Node Flux**: Special attention to flux through nodes with digital roots 3, 6, or 9
        - **Primary Pathways**: Most significant flow channels through the state space
        - **Curl & Divergence**: Rotational and expansive/contractive forces in the gradient field
        
        The volumetric flux approach enhances:
        - Precision of gradient transitions
        - Alignment of string propagation with natural flux paths
        - Preservation of Tesla nodes (3,6,9) during transformation
        """)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Generate Tensor for Analysis")
        
        # Tensor generation options
        tensor_size = st.slider("Tensor Size", min_value=8, max_value=32, value=16, step=4)
        tesla_emphasis = st.checkbox("Emphasize Tesla Nodes (3,6,9)", value=True)
        use_anchors = st.checkbox("Use Logarithmic Gravity Anchors", value=True)
        
        # Advanced anchor options
        if use_anchors:
            st.markdown("##### Anchor Configuration")
            num_anchors = st.slider("Number of Anchors", min_value=1, max_value=5, value=3)
            custom_anchors = []
            
            # Always include primary Tesla anchor
            tesla_strength = st.slider("Tesla Anchor Strength", min_value=0.5, max_value=3.0, value=1.5, step=0.1)
            custom_anchors.append({
                'coordinates': (9, 6, 3),
                'strength': tesla_strength
            })
            
            # Additional anchors
            if num_anchors > 1:
                for i in range(1, num_anchors):
                    st.markdown(f"##### Anchor {i+1}")
                    x = st.slider(f"X coordinate (Anchor {i+1})", 
                                 min_value=0, max_value=tensor_size-1, 
                                 value=int(tensor_size * (0.3 + 0.4 * (i % 2))), key=f"x_{i}")
                    y = st.slider(f"Y coordinate (Anchor {i+1})", 
                                 min_value=0, max_value=tensor_size-1, 
                                 value=int(tensor_size * (0.7 - 0.4 * (i % 2))), key=f"y_{i}")
                    z = st.slider(f"Z coordinate (Anchor {i+1})", 
                                 min_value=0, max_value=tensor_size-1, 
                                 value=int(tensor_size * 0.5), key=f"z_{i}")
                    strength = st.slider(f"Strength (Anchor {i+1})", 
                                       min_value=0.1, max_value=2.0, value=1.0, step=0.1, key=f"s_{i}")
                    
                    custom_anchors.append({
                        'coordinates': (x, y, z),
                        'strength': strength
                    })
        
        # Generate button
        if st.button("Generate Tensor & Analyze Flux"):
            with st.spinner("Generating tensor and analyzing flux..."):
                # Create logarithmic anchors if requested
                logarithmic_anchors = None
                if use_anchors:
                    logarithmic_anchors = []
                    for anchor_config in custom_anchors:
                        anchor = generate_logarithmic_gravity_anchor(
                            coordinates=anchor_config['coordinates'],
                            tensor_size=tensor_size,
                            strength=anchor_config['strength']
                        )
                        logarithmic_anchors.append(anchor)
                
                # Generate tensor
                tensor = generate_state_space_tensor(
                    size=tensor_size,
                    tesla_emphasis=tesla_emphasis,
                    logarithmic_anchors=logarithmic_anchors
                )
                
                # Analyze flux
                flux_data = analyze_volumetric_flux(tensor)
                
                # Create visualization
                fig = visualize_volumetric_flux(tensor, flux_data)
                
                # Save to BytesIO
                buf = io.BytesIO()
                fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
                buf.seek(0)
                img = Image.open(buf)
                
                # Store in session state for display
                st.session_state.tensor = tensor
                st.session_state.flux_data = flux_data
                st.session_state.flux_visualization = img
                
                # Calculate some metrics
                st.session_state.tesla_points = flux_data['tesla_flux_points']
                st.session_state.primary_paths = flux_data['primary_paths']
                st.session_state.mean_flux = np.mean(flux_data['flux_magnitude'])
    
    with col2:
        st.subheader("Flux Analysis Results")
        
        if 'flux_visualization' in st.session_state:
            st.image(st.session_state.flux_visualization, 
                   caption="Volumetric Flux Visualization",
                   use_column_width=True)
            
            # Display metrics
            st.markdown("##### Flux Analysis Metrics")
            st.write(f"**Mean Flux Magnitude:** {st.session_state.mean_flux:.4f}")
            st.write(f"**Tesla Flux Points:** {len(st.session_state.tesla_points)}")
            st.write(f"**Primary Flux Pathways:** {len(st.session_state.primary_paths)}")
            
            # Show top Tesla flux points
            if st.session_state.tesla_points:
                st.markdown("##### Top Tesla Flux Points")
                tesla_data = []
                for i, tp in enumerate(st.session_state.tesla_points[:5]):  # Show top 5
                    x, y, z, magnitude = tp
                    tesla_data.append({
                        "Rank": i+1,
                        "X": x, "Y": y, "Z": z,
                        "Digital Root": digital_root(x+y+z),
                        "Flux Magnitude": f"{magnitude:.4f}"
                    })
                
                st.table(pd.DataFrame(tesla_data))
            
            # Show primary path information
            if st.session_state.primary_paths:
                st.markdown("##### Primary Flux Pathways")
                for i, path in enumerate(st.session_state.primary_paths[:3]):  # Show top 3
                    st.write(f"**Path {i+1}:** {len(path)} points, starting at {path[0]}")
        else:
            st.info("Generate a tensor and analyze its flux to see results here.")
    
    # Advanced visualization options if analysis has been run
    if 'flux_data' in st.session_state:
        st.subheader("Detailed Flux Analysis")
        
        # Create tabs for different visualization aspects
        tab1, tab2, tab3 = st.tabs(["Flux Magnitude", "Vector Field", "Path Analysis"])
        
        with tab1:
            st.markdown("##### Flux Magnitude Analysis")
            slider_value = st.slider(
                "Select slice to view", 
                min_value=0, 
                max_value=tensor_size-1, 
                value=tensor_size//2, 
                key="slice_selector"
            )
            
            # Create a figure for the selected slice
            fig, ax = plt.subplots(figsize=(8, 6))
            im = ax.imshow(
                st.session_state.flux_data['flux_magnitude'][slider_value, :, :], 
                cmap='plasma'
            )
            plt.colorbar(im, ax=ax, label='Flux magnitude')
            ax.set_title(f'Flux Magnitude (X={slider_value})')
            ax.set_xlabel('Y')
            ax.set_ylabel('Z')
            
            buf = io.BytesIO()
            fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
            buf.seek(0)
            st.image(buf)
            plt.close(fig)
        
        with tab2:
            st.markdown("##### Vector Field Visualization")
            slider_value2 = st.slider(
                "Select slice to view", 
                min_value=0, 
                max_value=tensor_size-1, 
                value=tensor_size//2, 
                key="vector_slice_selector"
            )
            
            # Create vector field visualization
            step = max(1, tensor_size // 10)  # Downsample for clarity
            Y, Z = np.meshgrid(
                np.arange(0, tensor_size, step), 
                np.arange(0, tensor_size, step)
            )
            
            # Get vector components for the selected slice
            U = st.session_state.flux_data['flux_vectors'][slider_value2, ::step, ::step, 1]  # Y component
            V = st.session_state.flux_data['flux_vectors'][slider_value2, ::step, ::step, 2]  # Z component
            
            # Normalize for better visualization
            magnitudes = np.sqrt(U**2 + V**2)
            max_mag = np.max(magnitudes) if np.max(magnitudes) > 0 else 1
            U = U / max_mag
            V = V / max_mag
            
            # Create vector field plot
            fig, ax = plt.subplots(figsize=(8, 6))
            ax.quiver(Y, Z, U, V, magnitudes, cmap='coolwarm')
            ax.set_title(f'Flux Vector Field (X={slider_value2})')
            ax.set_xlabel('Y')
            ax.set_ylabel('Z')
            
            buf = io.BytesIO()
            fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
            buf.seek(0)
            st.image(buf)
            plt.close(fig)
        
        with tab3:
            st.markdown("##### Flux Pathway Analysis")
            
            # Let user select which path to visualize
            path_index = st.selectbox(
                "Select flux pathway to visualize",
                range(len(st.session_state.primary_paths)),
                format_func=lambda i: f"Path {i+1} ({len(st.session_state.primary_paths[i])} points)"
            )
            
            selected_path = st.session_state.primary_paths[path_index]
            path_array = np.array(selected_path)
            
            # Create 3D plot of selected path
            fig = go.Figure(data=[
                go.Scatter3d(
                    x=path_array[:, 0],
                    y=path_array[:, 1],
                    z=path_array[:, 2],
                    mode='lines+markers',
                    line=dict(width=4, color='blue'),
                    marker=dict(
                        size=5,
                        color=np.arange(len(path_array)),
                        colorscale='Viridis',
                        colorbar=dict(title="Point Sequence"),
                    ),
                    name="Flux Pathway"
                )
            ])
            
            # Add Tesla points for reference
            if st.session_state.tesla_points:
                tp_coords = np.array([(tp[0], tp[1], tp[2]) for tp in st.session_state.tesla_points])
                tp_mags = np.array([tp[3] for tp in st.session_state.tesla_points])
                
                fig.add_trace(go.Scatter3d(
                    x=tp_coords[:, 0],
                    y=tp_coords[:, 1],
                    z=tp_coords[:, 2],
                    mode='markers',
                    marker=dict(
                        size=10,
                        color=tp_mags,
                        colorscale='Reds',
                        symbol='diamond',
                        colorbar=dict(title="Tesla Flux"),
                    ),
                    name="Tesla Flux Points"
                ))
            
            # Add path start and end points for clarity
            fig.add_trace(go.Scatter3d(
                x=[path_array[0, 0]],
                y=[path_array[0, 1]],
                z=[path_array[0, 2]],
                mode='markers',
                marker=dict(size=12, color='green', symbol='circle'),
                name="Start Point"
            ))
            
            fig.add_trace(go.Scatter3d(
                x=[path_array[-1, 0]],
                y=[path_array[-1, 1]],
                z=[path_array[-1, 2]],
                mode='markers',
                marker=dict(size=12, color='red', symbol='circle'),
                name="End Point"
            ))
            
            # Configure the layout
            fig.update_layout(
                title=f"Flux Pathway {path_index+1}",
                width=700,
                height=600,
                scene=dict(
                    xaxis_title='X',
                    yaxis_title='Y',
                    zaxis_title='Z',
                    aspectmode='cube',
                ),
                margin=dict(l=0, r=0, b=0, t=30),
            )
            
            st.plotly_chart(fig)
            
            # Display path details
            st.markdown("##### Path Details")
            
            # Calculate total path length
            total_length = 0
            for i in range(len(path_array) - 1):
                p1 = path_array[i]
                p2 = path_array[i+1]
                segment_length = np.sqrt(np.sum((p2 - p1)**2))
                total_length += segment_length
            
            st.write(f"**Total Path Length:** {total_length:.2f} units")
            
            # Check if this path connects Tesla nodes
            tesla_coords = {(tp[0], tp[1], tp[2]) for tp in st.session_state.tesla_points}
            start_is_tesla = tuple(path_array[0]) in tesla_coords
            end_is_tesla = tuple(path_array[-1]) in tesla_coords
            
            st.write(f"**Starts at Tesla Node:** {'✓' if start_is_tesla else '✗'}")
            st.write(f"**Ends at Tesla Node:** {'✓' if end_is_tesla else '✗'}")
            
            # Path coordinates table
            st.write("**Path Coordinates:**")
            path_df = pd.DataFrame(path_array, columns=['X', 'Y', 'Z'])
            path_df['Point'] = range(1, len(path_array) + 1)
            path_df['Digital Root'] = path_df.apply(lambda row: digital_root(row['X'] + row['Y'] + row['Z']), axis=1)
            path_df = path_df[['Point', 'X', 'Y', 'Z', 'Digital Root']]
            st.dataframe(path_df)

if __name__ == "__main__":
    st.set_page_config(page_title="Volumetric Flux Analyzer", layout="wide")
    render_flux_analyzer_interface()