#!/usr/bin/env python3
"""
Run Volumetric Flux Analysis

This script runs a volumetric flux analysis on state space tensors to determine
trajectory and velocity patterns. It helps refine logarithmic string propagation
by identifying the proper flux paths for gradient transitions.

The flux analysis identifies:
- Directional flux vectors at each point in the tensor
- Flux magnitude throughout the state space
- Primary flux pathways through the space (especially from Tesla nodes)
- Tesla points with significant flux (important transformation points)

The visualization shows:
- Tensor and flux magnitude mid-slices
- Flux vector field in 2D
- 3D visualization of primary flux pathways through the space
"""

import os
import numpy as np
import matplotlib.pyplot as plt
from vortex_logarithmic_string_propagation import (
    generate_state_space_tensor,
    generate_logarithmic_gravity_anchor,
    analyze_volumetric_flux,
    visualize_volumetric_flux
)

def run_flux_analysis(tensor_size=16, with_anchors=True):
    """
    Run a volumetric flux analysis with optional logarithmic quantum gravity anchors.
    
    Args:
        tensor_size: Size of the tensor (default: 16)
        with_anchors: Whether to include logarithmic quantum gravity anchors
        
    Returns:
        tensor: The generated tensor
        flux_data: Results from flux analysis
    """
    print(f"Generating state space tensor of size {tensor_size}...")
    
    # Create logarithmic quantum gravity anchors if requested
    logarithmic_anchors = None
    if with_anchors:
        print("Creating logarithmic quantum gravity anchors...")
        logarithmic_anchors = []
        
        # Create a perfect Tesla anchor (all digital roots 3,6,9)
        tesla_anchor = generate_logarithmic_gravity_anchor(
            coordinates=(9, 6, 3),  # Perfect Tesla coordinates
            tensor_size=tensor_size,
            strength=1.5  # Strong influence
        )
        logarithmic_anchors.append(tesla_anchor)
        
        # Create secondary anchors
        anchor2 = generate_logarithmic_gravity_anchor(
            coordinates=(int(tensor_size*0.7), int(tensor_size*0.3), int(tensor_size*0.5)),
            tensor_size=tensor_size,
            strength=1.0
        )
        logarithmic_anchors.append(anchor2)
        
        # Create a third anchor for triangulation in state space
        anchor3 = generate_logarithmic_gravity_anchor(
            coordinates=(int(tensor_size*0.25), int(tensor_size*0.75), int(tensor_size*0.25)),
            tensor_size=tensor_size,
            strength=1.0
        )
        logarithmic_anchors.append(anchor3)
    
    # Generate the tensor with Tesla node emphasis
    tensor = generate_state_space_tensor(
        size=tensor_size,
        tesla_emphasis=True,
        logarithmic_anchors=logarithmic_anchors
    )
    
    # Run volumetric flux analysis
    print("Analyzing volumetric flux patterns...")
    flux_data = analyze_volumetric_flux(tensor)
    
    # Visualize the flux
    print("Creating flux visualization...")
    os.makedirs('flux_analysis_results', exist_ok=True)
    fig = visualize_volumetric_flux(
        tensor,
        flux_data,
        save_path=os.path.join('flux_analysis_results', f'flux_analysis_size{tensor_size}.png')
    )
    
    # Extract some key metrics
    tesla_flux_points = flux_data['tesla_flux_points']
    primary_paths = flux_data['primary_paths']
    
    print(f"Analysis complete with {len(tesla_flux_points)} significant Tesla flux points identified.")
    print(f"Traced {len(primary_paths)} primary flux pathways through the state space.")
    
    # Calculate mean flux magnitude
    mean_flux = np.mean(flux_data['flux_magnitude'])
    print(f"Mean flux magnitude: {mean_flux:.4f}")
    
    # Get tesla nodes with highest flux
    if tesla_flux_points:
        top_tesla = tesla_flux_points[0]
        print(f"Highest flux Tesla node at coordinates ({top_tesla[0]}, {top_tesla[1]}, {top_tesla[2]}) with magnitude {top_tesla[3]:.4f}")
    
    return tensor, flux_data

if __name__ == "__main__":
    # Run for different tensor sizes to see how scale affects flux patterns
    sizes = [16, 24, 32]
    for size in sizes:
        run_flux_analysis(tensor_size=size)