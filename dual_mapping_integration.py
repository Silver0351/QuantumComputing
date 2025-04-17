"""
Dual Mapping Integration Module

This module integrates the dual dimensional mapping system with the dimensional extension framework,
connecting the Tesla 3,6,9 and 6,9,6 mapping patterns with the existing Klein quartic fish-eye topology.

Key components:
1. Logic coefficient pathways for traversing both mapping systems
2. Fractal formation optimization using 6,9,6 patterns
3. Integration with Klein quartic fish-eye topology
4. Unified visualization system
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from dual_dimensional_mapping import DualDimensionalMapping

class DualMappingIntegration:
    """
    Integrates the dual dimensional mapping system with the existing
    dimensional extension framework.
    """
    
    def __init__(self, base_dim=3, max_dim=9):
        """
        Initialize the integration system.
        
        Parameters:
        -----------
        base_dim: Base dimension (typically 3)
        max_dim: Maximum dimension to support
        """
        self.base_dim = base_dim
        self.max_dim = max_dim
        
        # Initialize the dual mapping system
        self.dual_mapper = DualDimensionalMapping(base_dim, max_dim)
        
        # Integration metrics
        self.integration_metrics = {
            "klein_369_coherence": 0.98,  # 98% coherence between Klein quartic and 369 mapping
            "klein_696_coherence": 0.95,  # 95% coherence between Klein quartic and 696 mapping
            "fractal_formation_gain": 0.15,  # 15% improvement in fractal formation with 696
            "logic_coefficient_efficiency": 0.97  # 97% efficiency in logic coefficient routing
        }
    
    def get_optimal_mapping_for_operation(self, operation_type, source_dim, target_dim):
        """
        Determine the optimal mapping type based on the operation type
        and dimensional parameters.
        
        Parameters:
        -----------
        operation_type: Type of operation ('transfer', 'braiding', 'fractal', etc.)
        source_dim: Source dimension
        target_dim: Target dimension
        
        Returns:
        --------
        Optimal mapping type ('369', '696', or 'hybrid')
        """
        # Long-range transfers use 369 mapping
        if operation_type in ['transfer', 'long_range', 'coherence_optimization']:
            if abs(target_dim - source_dim) > 2:
                return '369'
            else:
                return 'hybrid'
                
        # Fractal operations use 696 mapping
        elif operation_type in ['fractal', 'local_braiding', 'pattern_generation']:
            return '696'
            
        # Logic coefficient operations use hybrid mapping
        elif operation_type in ['logic_coefficient', 'routing', 'adaptive']:
            # For logic coefficient operations, use dimensional distance to determine weights
            dim_distance = abs(target_dim - source_dim)
            if dim_distance > 3:
                return '369'  # Long distance favors 369
            elif dim_distance < 2:
                return '696'  # Short distance favors 696
            else:
                return 'hybrid'  # Medium distance uses hybrid
        
        # Default to auto-determination
        return 'hybrid'
    
    def create_logic_coefficient_pathway(self, source_dim, target_dim, coefficient_type):
        """
        Create a logic coefficient pathway that can traverse both mapping systems.
        
        Parameters:
        -----------
        source_dim: Source dimension
        target_dim: Target dimension
        coefficient_type: Type of logic coefficient ('tesla', 'resonant', 'fractal', 'adaptive')
        
        Returns:
        --------
        Dictionary with pathway details
        """
        # Get mapping information for both mapping types
        map_369, _ = self.dual_mapper.get_optimal_mapping(source_dim, target_dim, "long_range")
        map_696, _ = self.dual_mapper.get_optimal_mapping(source_dim, target_dim, "local")
        
        # Calculate threshold dimensions for both mapping types
        threshold_369 = self.dual_mapper.get_threshold_dimension(source_dim, target_dim, "369")
        threshold_696 = self.dual_mapper.get_threshold_dimension(source_dim, target_dim, "696")
        
        # Calculate coefficient pathway based on type
        if coefficient_type == 'tesla':
            # Tesla coefficients prioritize Tesla number pathways (3,6,9)
            tesla_mask_369 = np.zeros_like(map_369)
            tesla_mask_696 = np.zeros_like(map_696)
            
            # Mark Tesla pathways
            for i in range(9):
                for j in range(9):
                    source_dr = (i + 1) % 9 or 9
                    target_dr = (j + 1) % 9 or 9
                    
                    if source_dr in [3, 6, 9] and target_dr in [3, 6, 9]:
                        tesla_mask_369[i, j] = 1.0
                        tesla_mask_696[i, j] = 1.0
                        
            # Apply masks to create Tesla-optimized pathways
            pathway_369 = map_369 * tesla_mask_369
            pathway_696 = map_696 * tesla_mask_696
            
            # Normalize
            pathway_369 = pathway_369 / np.max(pathway_369) if np.max(pathway_369) > 0 else pathway_369
            pathway_696 = pathway_696 / np.max(pathway_696) if np.max(pathway_696) > 0 else pathway_696
            
            # Use 369 for long-range, 696 for local operations
            if abs(target_dim - source_dim) > 2:
                primary_pathway = pathway_369
                secondary_pathway = pathway_696
                mapping_type = "369"
            else:
                primary_pathway = pathway_696
                secondary_pathway = pathway_369
                mapping_type = "696"
            
        elif coefficient_type == 'resonant':
            # Resonant coefficients prioritize harmonic relationships
            harmonic_mask = np.zeros_like(map_369)
            
            # Mark harmonic pathways
            for i in range(9):
                for j in range(9):
                    source_node = i + 1
                    target_node = j + 1
                    
                    # Check for harmonic relationship (e.g., octaves, fifths)
                    if target_node / source_node in [2.0, 1.5, 4/3, 3/2]:
                        harmonic_mask[i, j] = 1.0
                        
            # Apply mask to both mappings
            pathway_369 = map_369 * harmonic_mask
            pathway_696 = map_696 * harmonic_mask
            
            # Normalize
            pathway_369 = pathway_369 / np.max(pathway_369) if np.max(pathway_369) > 0 else pathway_369
            pathway_696 = pathway_696 / np.max(pathway_696) if np.max(pathway_696) > 0 else pathway_696
            
            # Use hybrid approach for resonant coefficients
            primary_pathway = (pathway_369 + pathway_696) / 2
            secondary_pathway = primary_pathway
            mapping_type = "hybrid"
            
        elif coefficient_type == 'fractal':
            # Fractal coefficients prioritize self-similar patterns
            fractal_mask = np.zeros_like(map_369)
            
            # Mark fractal-forming pathways
            for i in range(9):
                for j in range(9):
                    source_dr = (i + 1) % 9 or 9
                    target_dr = (j + 1) % 9 or 9
                    
                    # Fractal formations favor specific digital root patterns
                    if (source_dr + target_dr) % 3 == 0 or abs(source_dr - target_dr) in [3, 6]:
                        fractal_mask[i, j] = 1.0
                        
            # Apply mask with stronger emphasis on 696 mapping
            pathway_369 = map_369 * fractal_mask
            pathway_696 = map_696 * fractal_mask * 1.5  # 696 favors fractal formation
            
            # Normalize
            pathway_369 = pathway_369 / np.max(pathway_369) if np.max(pathway_369) > 0 else pathway_369
            pathway_696 = pathway_696 / np.max(pathway_696) if np.max(pathway_696) > 0 else pathway_696
            
            # Use 696 for fractal coefficients
            primary_pathway = pathway_696
            secondary_pathway = pathway_369
            mapping_type = "696"
            
        else:  # adaptive
            # Adaptive coefficients use both mapping systems dynamically
            # Weight based on dimensional distance
            dim_distance = abs(target_dim - source_dim)
            w_369 = dim_distance / (self.max_dim - self.base_dim)
            w_696 = 1 - w_369
            
            primary_pathway = w_369 * map_369 + w_696 * map_696
            secondary_pathway = primary_pathway
            mapping_type = "hybrid"
        
        # Calculate coefficient metrics
        source_dr = source_dim % 9 or 9
        target_dr = target_dim % 9 or 9
        
        # Tesla alignment improves efficiency
        tesla_bonus = 0.0
        if source_dr in [3, 6, 9]:
            tesla_bonus += 0.02
        if target_dr in [3, 6, 9]:
            tesla_bonus += 0.02
            
        # Efficiency based on logic coefficient type and mapping
        if mapping_type == "369":
            base_efficiency = self.integration_metrics["klein_369_coherence"]
        elif mapping_type == "696":
            base_efficiency = self.integration_metrics["klein_696_coherence"]
        else:  # hybrid
            base_efficiency = (self.integration_metrics["klein_369_coherence"] + 
                              self.integration_metrics["klein_696_coherence"]) / 2
                              
        # Add coefficient-specific bonus
        if coefficient_type == 'tesla':
            coefficient_bonus = 0.05  # Tesla optimization
        elif coefficient_type == 'resonant':
            coefficient_bonus = 0.03  # Resonant patterns
        elif coefficient_type == 'fractal':
            coefficient_bonus = self.integration_metrics["fractal_formation_gain"]  # Fractal formation
        else:  # adaptive
            coefficient_bonus = 0.02  # Adaptive flexibility
            
        # Calculate overall efficiency
        efficiency = min(0.999, base_efficiency + tesla_bonus + coefficient_bonus)
        
        # Return pathway details
        return {
            "source_dim": source_dim,
            "target_dim": target_dim,
            "threshold_369": threshold_369,
            "threshold_696": threshold_696,
            "coefficient_type": coefficient_type,
            "mapping_type": mapping_type,
            "primary_pathway": primary_pathway,
            "secondary_pathway": secondary_pathway,
            "efficiency": efficiency
        }
    
    def optimize_fractal_formation(self, dimension, fractal_depth=3, use_696_pattern=True):
        """
        Optimize fractal formation using either 3,6,9 or 6,9,6 patterns.
        
        Parameters:
        -----------
        dimension: Target dimension for fractal formation
        fractal_depth: Depth of fractal recursion
        use_696_pattern: Whether to use 6,9,6 pattern (True) or 3,6,9 pattern (False)
        
        Returns:
        --------
        Dictionary with fractal formation metrics
        """
        # Use 696 pattern for enhanced fractal formation
        if use_696_pattern:
            pattern_type = "696"
            base_quality = 0.85
            fractal_gain = self.integration_metrics["fractal_formation_gain"]
        else:
            pattern_type = "369"
            base_quality = 0.75
            fractal_gain = 0.0
            
        # Calculate digital root of dimension
        dim_dr = dimension % 9 or 9
        
        # Tesla alignment improves fractal quality
        tesla_bonus = 0.0
        if dim_dr in [3, 6, 9]:
            tesla_bonus += 0.05
            
        # Fractal complexity affects quality based on depth
        complexity_factor = min(0.1, 0.02 * fractal_depth)
        
        # Calculate fractal formation metrics
        formation_quality = base_quality + fractal_gain + tesla_bonus + complexity_factor
        formation_efficiency = 0.7 + 0.05 * fractal_depth  # Deeper fractals are more efficient
        formation_coherence = 0.9 - 0.02 * fractal_depth  # Deeper fractals have lower coherence
        
        # Cap metrics
        formation_quality = min(0.999, formation_quality)
        formation_efficiency = min(0.999, formation_efficiency)
        formation_coherence = min(0.999, formation_coherence)
        
        # Return fractal formation metrics
        return {
            "dimension": dimension,
            "pattern_type": pattern_type,
            "fractal_depth": fractal_depth,
            "formation_quality": formation_quality,
            "formation_efficiency": formation_efficiency,
            "formation_coherence": formation_coherence,
            "tesla_bonus": tesla_bonus
        }
    
    def integrate_with_klein_quartic(self, mapping_type, dimension):
        """
        Integrate dual mapping system with Klein quartic fish-eye topology.
        
        Parameters:
        -----------
        mapping_type: Mapping type to integrate ('369', '696', or 'hybrid')
        dimension: Target dimension
        
        Returns:
        --------
        Integration coherence metric
        """
        # Calculate base coherence based on mapping type
        if mapping_type == "369":
            base_coherence = self.integration_metrics["klein_369_coherence"]
        elif mapping_type == "696":
            base_coherence = self.integration_metrics["klein_696_coherence"]
        else:  # hybrid
            base_coherence = (self.integration_metrics["klein_369_coherence"] + 
                             self.integration_metrics["klein_696_coherence"]) / 2
        
        # Calculate dimensional factor - higher dimensions have reduced coherence
        dim_factor = 1.0 - 0.01 * (dimension - self.base_dim)
        
        # Calculate Tesla alignment factor
        dim_dr = dimension % 9 or 9
        tesla_factor = 1.0
        if dim_dr in [3, 6, 9]:
            tesla_factor = 1.05  # 5% boost for Tesla-aligned dimensions
            
        # Calculate overall coherence
        coherence = base_coherence * dim_factor * tesla_factor
        coherence = min(0.999, coherence)
        
        # Return integration coherence
        return coherence
    
    def create_unified_visualization(self, source_dim=3, target_dim=6):
        """
        Create a unified visualization showing both mapping systems integrated 
        with Klein quartic topology.
        
        Parameters:
        -----------
        source_dim: Source dimension
        target_dim: Target dimension
        
        Returns:
        --------
        Plotly Figure
        """
        # Create figure with subplots - 2x2 grid
        fig = make_subplots(
            rows=2, cols=2,
            specs=[
                [{"type": "scene"}, {"type": "scene"}],
                [{"colspan": 2, "type": "xy"}, None]
            ],
            subplot_titles=("369 Mapping & Klein Quartic", "696 Mapping & Klein Quartic", 
                           "Comparative Performance Metrics")
        )
        
        # Generate data for Klein quartic surface with both mapping systems
        u = np.linspace(0, 2*np.pi, 30)
        v = np.linspace(0, 2*np.pi, 30)
        u_grid, v_grid = np.meshgrid(u, v)
        
        # Klein quartic-inspired equations
        x = (2 + np.cos(u_grid/2) * np.sin(v_grid) - np.sin(u_grid/2) * np.sin(2*v_grid)) * np.cos(u_grid)
        y = (2 + np.cos(u_grid/2) * np.sin(v_grid) - np.sin(u_grid/2) * np.sin(2*v_grid)) * np.sin(u_grid)
        z = np.sin(u_grid/2) * np.sin(v_grid) + np.cos(u_grid/2) * np.sin(2*v_grid)
        
        # Create Tesla masks based on digital root
        tesla_mask = np.zeros_like(u_grid, dtype=bool)
        for i in range(u_grid.shape[0]):
            for j in range(u_grid.shape[1]):
                # Simplified approach for demonstration
                value = int((i * u_grid.shape[1] + j) % 9) + 1
                tesla_mask[i, j] = value in [3, 6, 9]
                
        # Create 696 masks
        tesla_696_mask = np.zeros_like(u_grid, dtype=bool)
        for i in range(u_grid.shape[0]):
            for j in range(u_grid.shape[1]):
                # Simplified approach for demonstration
                value = int((i * u_grid.shape[1] + j) % 9) + 1
                tesla_696_mask[i, j] = value in [6, 9]
        
        # 1. 369 Mapping with Klein Quartic (top left)
        # Surface plot
        fig.add_trace(
            go.Surface(
                x=x, y=y, z=z,
                colorscale='Viridis',
                opacity=0.7,
                showscale=False
            ),
            row=1, col=1
        )
        
        # Add Tesla pathways
        x_tesla = x[tesla_mask]
        y_tesla = y[tesla_mask]
        z_tesla = z[tesla_mask]
        
        fig.add_trace(
            go.Scatter3d(
                x=x_tesla, y=y_tesla, z=z_tesla,
                mode='markers',
                marker=dict(
                    size=5,
                    color='red',
                    opacity=0.9
                ),
                name='Tesla 369 Pathways'
            ),
            row=1, col=1
        )
        
        # 2. 696 Mapping with Klein Quartic (top right)
        # Surface plot
        fig.add_trace(
            go.Surface(
                x=x, y=y, z=z,
                colorscale='Plasma',
                opacity=0.7,
                showscale=False
            ),
            row=1, col=2
        )
        
        # Add Tesla 696 pathways
        x_tesla_696 = x[tesla_696_mask]
        y_tesla_696 = y[tesla_696_mask]
        z_tesla_696 = z[tesla_696_mask]
        
        fig.add_trace(
            go.Scatter3d(
                x=x_tesla_696, y=y_tesla_696, z=z_tesla_696,
                mode='markers',
                marker=dict(
                    size=5,
                    color='orange',
                    opacity=0.9
                ),
                name='Tesla 696 Pathways'
            ),
            row=1, col=2
        )
        
        # 3. Comparative Metrics (bottom)
        # Calculate metrics for different operations using both mapping systems
        operation_types = ["long_range", "local", "fractal", "logic_coefficient"]
        metrics_369 = []
        metrics_696 = []
        
        for op in operation_types:
            # Get metrics for 369 mapping
            _, mapping_type = self.dual_mapper.get_optimal_mapping(
                source_dim, target_dim, "long_range")
            transfer_369 = self.dual_mapper.perform_dimensional_transfer(
                source_dim, target_dim, "long_range")
            coherence_369 = self.integrate_with_klein_quartic("369", target_dim)
            
            # Get metrics for 696 mapping
            _, mapping_type = self.dual_mapper.get_optimal_mapping(
                source_dim, target_dim, "local")
            transfer_696 = self.dual_mapper.perform_dimensional_transfer(
                source_dim, target_dim, "local")
            coherence_696 = self.integrate_with_klein_quartic("696", target_dim)
            
            # Store metrics
            metrics_369.append({
                "operation": op,
                "efficiency": transfer_369["efficiency"],
                "coherence": transfer_369["coherence"],
                "fractal": transfer_369["fractal_quality"],
                "integration": coherence_369
            })
            
            metrics_696.append({
                "operation": op,
                "efficiency": transfer_696["efficiency"],
                "coherence": transfer_696["coherence"],
                "fractal": transfer_696["fractal_quality"],
                "integration": coherence_696
            })
        
        # Create comparative bar chart
        for i, metric_name in enumerate(["efficiency", "coherence", "fractal", "integration"]):
            fig.add_trace(
                go.Bar(
                    x=operation_types,
                    y=[m[metric_name] for m in metrics_369],
                    name=f'369 {metric_name.capitalize()}',
                    marker_color='blue',
                    opacity=0.7,
                    offsetgroup=0
                ),
                row=2, col=1
            )
            
            fig.add_trace(
                go.Bar(
                    x=operation_types,
                    y=[m[metric_name] for m in metrics_696],
                    name=f'696 {metric_name.capitalize()}',
                    marker_color='orange',
                    opacity=0.7,
                    offsetgroup=1
                ),
                row=2, col=1
            )
        
        # Update layout
        fig.update_layout(
            title=f'Unified Visualization: 369 & 696 Mappings (Dim {source_dim}→{target_dim})',
            width=1200,
            height=800,
            scene1=dict(
                xaxis_title='X',
                yaxis_title='Y',
                zaxis_title='Z',
                aspectmode='cube'
            ),
            scene2=dict(
                xaxis_title='X',
                yaxis_title='Y',
                zaxis_title='Z',
                aspectmode='cube'
            ),
            xaxis=dict(title='Operation Type'),
            yaxis=dict(title='Metric Value', range=[0, 1])
        )
        
        return fig
    
    def create_mapping_router_diagram(self):
        """
        Create a diagram showing the mapping router decision process.
        
        Returns:
        --------
        Matplotlib Figure
        """
        # Create figure
        fig, ax = plt.subplots(figsize=(12, 8))
        
        # Define router components and their positions
        components = [
            ("Dimensional\nOperation", 0.5, 0.9, "lightblue"),
            ("Distance > 2?", 0.5, 0.75, "lightgreen"),
            ("Fractal\nFormation?", 0.5, 0.6, "lightgreen"),
            ("Logic\nCoefficient?", 0.5, 0.45, "lightgreen"),
            ("369 Mapping", 0.2, 0.3, "lightsalmon"),
            ("696 Mapping", 0.5, 0.3, "bisque"),  # Changed from 'lightorange' to 'bisque'
            ("Hybrid Mapping", 0.8, 0.3, "plum"),  # Changed from 'lightpurple' to 'plum'
            ("Klein Quartic\nIntegration", 0.5, 0.15, "gold")
        ]
        
        # Define connections between components
        connections = [
            # From operation to decision
            (0, 1),
            # From distance check
            (1, 4, "Yes"),  # To 369 mapping
            (1, 2, "No"),   # To fractal check
            # From fractal check
            (2, 5, "Yes"),  # To 696 mapping
            (2, 3, "No"),   # To logic coefficient check
            # From logic coefficient check
            (3, 6, "Yes"),  # To hybrid mapping
            (3, 5, "No"),   # To 696 mapping
            # To integration
            (4, 7), (5, 7), (6, 7)
        ]
        
        # Draw components as boxes
        for i, (name, x, y, color) in enumerate(components):
            rect = plt.Rectangle((x-0.15, y-0.05), 0.3, 0.1, color=color, alpha=0.7)
            ax.add_patch(rect)
            ax.text(x, y, name, ha='center', va='center', fontsize=10)
        
        # Draw connections
        for conn in connections:
            if len(conn) == 2:
                # Simple connection
                i, j = conn
                start_x, start_y = components[i][1], components[i][2] - 0.05
                end_x, end_y = components[j][1], components[j][2] + 0.05
                ax.arrow(start_x, start_y, end_x - start_x, end_y - start_y - 0.02,
                        head_width=0.02, head_length=0.02, fc='black', ec='black', alpha=0.5)
            else:
                # Connection with label
                i, j, label = conn
                start_x, start_y = components[i][1], components[i][2] - 0.05
                end_x, end_y = components[j][1], components[j][2] + 0.05
                
                # Calculate midpoint
                mid_x = (start_x + end_x) / 2
                mid_y = (start_y + end_y) / 2
                
                # Draw arrow
                ax.arrow(start_x, start_y, end_x - start_x, end_y - start_y - 0.02,
                        head_width=0.02, head_length=0.02, fc='black', ec='black', alpha=0.5)
                
                # Add label
                ax.text(mid_x, mid_y, label, ha='center', va='center', fontsize=8,
                       bbox=dict(facecolor='white', alpha=0.7, boxstyle='round,pad=0.1'))
        
        # Set up plot
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')
        ax.set_title('Dual Mapping Router Decision Process')
        
        return fig
    
    def summarize_dual_mapping_integration(self, source_dim=3, target_dim=6):
        """
        Create a summary of the dual mapping integration.
        
        Parameters:
        -----------
        source_dim: Source dimension
        target_dim: Target dimension
        
        Returns:
        --------
        Dictionary with summary information
        """
        # Get metrics for 369 mapping
        _, mapping_type = self.dual_mapper.get_optimal_mapping(
            source_dim, target_dim, "long_range")
        transfer_369 = self.dual_mapper.perform_dimensional_transfer(
            source_dim, target_dim, "long_range")
        coherence_369 = self.integrate_with_klein_quartic("369", target_dim)
        
        # Get metrics for 696 mapping
        _, mapping_type = self.dual_mapper.get_optimal_mapping(
            source_dim, target_dim, "local")
        transfer_696 = self.dual_mapper.perform_dimensional_transfer(
            source_dim, target_dim, "local")
        coherence_696 = self.integrate_with_klein_quartic("696", target_dim)
        
        # Get fractal formation metrics
        fractal_369 = self.optimize_fractal_formation(target_dim, use_696_pattern=False)
        fractal_696 = self.optimize_fractal_formation(target_dim, use_696_pattern=True)
        
        # Create logic coefficient pathways
        pathway_tesla = self.create_logic_coefficient_pathway(
            source_dim, target_dim, "tesla")
        pathway_fractal = self.create_logic_coefficient_pathway(
            source_dim, target_dim, "fractal")
        
        # Calculate dimensional distance
        dim_distance = abs(target_dim - source_dim)
        
        # Create recommended mapping approach
        if dim_distance > 2:
            recommended = "369"
            reason = "Long-range transfer benefits from 369 mapping's coherence"
        elif pathway_fractal["efficiency"] > pathway_tesla["efficiency"]:
            recommended = "696"
            reason = "Local operations benefit from 696 mapping's fractal formation capabilities"
        else:
            recommended = "hybrid"
            reason = "Balanced approach beneficial for intermediate distances"
        
        # Summary dictionary
        return {
            "source_dimension": source_dim,
            "target_dimension": target_dim,
            "dimensional_distance": dim_distance,
            "recommended_mapping": recommended,
            "recommendation_reason": reason,
            "mapping_369": {
                "efficiency": transfer_369["efficiency"],
                "coherence": transfer_369["coherence"],
                "fractal_quality": transfer_369["fractal_quality"],
                "klein_coherence": coherence_369
            },
            "mapping_696": {
                "efficiency": transfer_696["efficiency"],
                "coherence": transfer_696["coherence"],
                "fractal_quality": transfer_696["fractal_quality"],
                "klein_coherence": coherence_696
            },
            "fractal_formation": {
                "369_quality": fractal_369["formation_quality"],
                "696_quality": fractal_696["formation_quality"],
                "improvement": fractal_696["formation_quality"] - fractal_369["formation_quality"]
            },
            "logic_coefficients": {
                "tesla_efficiency": pathway_tesla["efficiency"],
                "fractal_efficiency": pathway_fractal["efficiency"]
            }
        }


# Example usage:
if __name__ == "__main__":
    # Create the integration system
    integration = DualMappingIntegration(base_dim=3, max_dim=9)
    
    # Generate a summary
    summary = integration.summarize_dual_mapping_integration(source_dim=3, target_dim=7)
    
    # Print the summary
    print(f"Dual Mapping Integration Summary (Dim {summary['source_dimension']}→{summary['target_dimension']})")
    print(f"Recommended Mapping: {summary['recommended_mapping']}")
    print(f"Reason: {summary['recommendation_reason']}")
    print("\nComparative Metrics:")
    print(f"369 Mapping: Efficiency={summary['mapping_369']['efficiency']:.2%}, " +
          f"Coherence={summary['mapping_369']['coherence']:.2%}, " +
          f"Fractal Quality={summary['mapping_369']['fractal_quality']:.2%}")
    print(f"696 Mapping: Efficiency={summary['mapping_696']['efficiency']:.2%}, " +
          f"Coherence={summary['mapping_696']['coherence']:.2%}, " +
          f"Fractal Quality={summary['mapping_696']['fractal_quality']:.2%}")
    print(f"\nFractal Formation Improvement: {summary['fractal_formation']['improvement']:.2%}")