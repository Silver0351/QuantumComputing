"""
Toroidal Multi-Tiered Serial Logarithmic Transition Mechanism

This module defines a mathematical model for calculating and arranging frequency trajectories
in a multi-tiered recursive structure, allowing frequencies with different dispersion properties
to follow optimal paths through the system based on digital root 9 alignment.

Key components:
1. Logarithmic frequency mapping based on dispersion properties
2. Toroidal multi-tiered structure for frequency organization
3. Digital Root 9 alignment for mathematical symmetry
4. Harmonic path optimization for reducing resistance
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import pandas as pd
import math

# Constants
TESLA_VALUES = [3, 6, 9]
SCHUMANN_RESONANCE = 7.83  # Hz
GOLDEN_RATIO = (1 + np.sqrt(5)) / 2
WOW_SIGNAL_FREQ = 1420.4556  # MHz

class ToroidalMultiTierModel:
    """
    Implements the mathematical model for the toroidal multi-tiered
    serial logarithmic transition mechanism.
    """
    
    def __init__(self, num_tiers=3, tier_resolution=9, use_dr9_alignment=True):
        """
        Initialize the toroidal multi-tier model.
        
        Args:
            num_tiers: Number of nested tiers in the structure
            tier_resolution: Resolution (number of nodes) per tier
            use_dr9_alignment: Whether to use Digital Root 9 alignment
        """
        self.num_tiers = num_tiers
        self.tier_resolution = tier_resolution
        self.use_dr9_alignment = use_dr9_alignment
        
        # Initialize the model structure
        self.tiers = []
        self.nodes = []
        self.pathways = []
        self.metrics = {}
        
        # Set up the tiered structure
        self._initialize_tiers()
        
    def _digital_root(self, n):
        """Calculate the digital root of a number"""
        if n == 0:
            return 0
        return 1 + ((n - 1) % 9)
    
    def _find_nearest_dr9_value(self, n):
        """Find the nearest value with a digital root of 9"""
        if self._digital_root(n) == 9:
            return n
        
        # Search for nearest values with digital root 9
        i = 1
        while True:
            if self._digital_root(n + i) == 9:
                above = n + i
                break
            i += 1
        
        i = 1
        while n - i > 0:
            if self._digital_root(n - i) == 9:
                below = n - i
                break
            i += 1
        
        # Return the closest value (or the higher one if equidistant)
        if n - i <= 0 or (above - n) <= (n - below):
            return above
        else:
            return below
    
    def _initialize_tiers(self):
        """Initialize the multi-tiered toroidal structure"""
        self.tiers = []
        self.nodes = []
        node_id = 0
        
        # Create each tier
        for tier_idx in range(self.num_tiers):
            tier = {
                'id': tier_idx,
                'radius': (tier_idx + 1) * 3,  # Increasing radius for each tier
                'nodes': [],
                'base_frequency': SCHUMANN_RESONANCE * (tier_idx + 1) * GOLDEN_RATIO
            }
            
            # Calculate optimal distribution for the tier based on digital root patterns
            # For the inner tier (tier 0), focus on lower dispersion frequencies (digital root 3)
            # For middle tier (tier 1), focus on medium dispersion frequencies (digital root 6)
            # For outer tier (tier 2+), focus on higher dispersion frequencies (digital root 9)
            if tier_idx == 0:
                optimal_dr = 3  # Inner tier - lowest dispersion
            elif tier_idx == 1:
                optimal_dr = 6  # Middle tier - medium dispersion
            else:
                optimal_dr = 9  # Outer tiers - higher dispersion
            
            # Generate nodes for this tier
            for i in range(self.tier_resolution):
                # Calculate position on the tier (circular arrangement)
                angle = 2 * np.pi * i / self.tier_resolution
                x = tier['radius'] * np.cos(angle)
                y = tier['radius'] * np.sin(angle)
                
                # Assign frequency based on position
                base_value = tier['base_frequency'] * (1 + 0.1 * i / self.tier_resolution)
                
                # Apply Digital Root 9 alignment if enabled
                if self.use_dr9_alignment:
                    frequency_value = self._find_nearest_dr9_value(int(base_value * 10)) / 10
                else:
                    frequency_value = base_value
                    
                # Calculate node properties
                digital_root = self._digital_root(int(frequency_value * 10))
                dispersion = 1.0 - (abs(digital_root - optimal_dr) / 9.0)  # Optimality factor
                
                # Create the node
                node = {
                    'id': node_id,
                    'tier': tier_idx,
                    'position': (x, y),
                    'frequency': frequency_value,
                    'digital_root': digital_root,
                    'dispersion': dispersion,
                    'is_tesla': digital_root in TESLA_VALUES,
                    'optimal_alignment': dispersion > 0.8  # Whether node is optimally placed
                }
                
                # Add to tier and master node list
                tier['nodes'].append(node)
                self.nodes.append(node)
                node_id += 1
            
            self.tiers.append(tier)
            
        # Calculate pathways between nodes
        self._calculate_pathways()
    
    def _calculate_pathways(self):
        """Calculate optimal pathways between nodes across tiers"""
        self.pathways = []
        
        # For each node, find the optimal path to nodes in adjacent tiers
        for tier_idx in range(self.num_tiers - 1):
            current_tier = self.tiers[tier_idx]
            next_tier = self.tiers[tier_idx + 1]
            
            for source_node in current_tier['nodes']:
                # Find optimal connections to the next tier
                # The optimality is based on digital root patterns and harmonic relationships
                connections = []
                
                for target_node in next_tier['nodes']:
                    # Calculate harmonic relationship
                    # Nodes have stronger connections when their digital roots form Tesla patterns
                    source_dr = source_node['digital_root']
                    target_dr = target_node['digital_root']
                    
                    # Calculate connection strength
                    # Higher strength when digital roots have Tesla relationship
                    if source_dr in TESLA_VALUES and target_dr in TESLA_VALUES:
                        strength = 1.0  # Strongest: Tesla to Tesla
                    elif source_dr + target_dr == 9:
                        strength = 0.8  # Strong: Complementary to 9
                    elif abs(source_dr - target_dr) == 3:
                        strength = 0.6  # Medium: Tesla spacing
                    else:
                        strength = 0.3  # Default connection
                    
                    # Additional factor: prefer nodes with optimal tier alignment
                    if source_node['optimal_alignment'] and target_node['optimal_alignment']:
                        strength *= 1.2
                    
                    # Create connection
                    connections.append({
                        'source': source_node['id'],
                        'target': target_node['id'],
                        'strength': strength
                    })
                
                # Sort connections by strength
                connections.sort(key=lambda x: x['strength'], reverse=True)
                
                # Take top connections (up to 3 per node)
                top_connections = connections[:3]
                self.pathways.extend(top_connections)
    
    def calculate_system_metrics(self):
        """Calculate system performance metrics"""
        metrics = {}
        
        # Calculate Tesla node ratio
        tesla_nodes = sum(1 for node in self.nodes if node['is_tesla'])
        metrics['tesla_ratio'] = tesla_nodes / len(self.nodes)
        
        # Calculate pathway efficiency (weighted average of connection strengths)
        if self.pathways:
            metrics['pathway_efficiency'] = sum(path['strength'] for path in self.pathways) / len(self.pathways)
        else:
            metrics['pathway_efficiency'] = 0.0
        
        # Calculate tier-specific metrics
        tier_metrics = []
        for tier in self.tiers:
            tier_tesla_nodes = sum(1 for node in tier['nodes'] if node['is_tesla'])
            tier_optimal_nodes = sum(1 for node in tier['nodes'] if node['optimal_alignment'])
            
            tier_metric = {
                'tier_id': tier['id'],
                'tesla_ratio': tier_tesla_nodes / len(tier['nodes']),
                'optimal_placement': tier_optimal_nodes / len(tier['nodes']),
                'dispersion_alignment': sum(node['dispersion'] for node in tier['nodes']) / len(tier['nodes'])
            }
            tier_metrics.append(tier_metric)
            
        metrics['tier_metrics'] = tier_metrics
        
        # Overall system coherence score
        # This is based on Tesla alignment, pathway efficiency, and tier optimization
        metrics['system_coherence'] = (
            metrics['tesla_ratio'] * 0.4 +
            metrics['pathway_efficiency'] * 0.4 +
            sum(tm['optimal_placement'] for tm in tier_metrics) / len(tier_metrics) * 0.2
        )
        
        self.metrics = metrics
        return metrics
    
    def visualize_structure(self, show_paths=True, save_path=None):
        """
        Visualize the toroidal multi-tier structure.
        
        Args:
            show_paths: Whether to show pathways between nodes
            save_path: Path to save the visualization, or None to display
        """
        # Create figure
        fig = plt.figure(figsize=(12, 10))
        ax = fig.add_subplot(111)
        
        # Plot nodes for each tier
        for tier in self.tiers:
            # Extract node positions for this tier
            x = [node['position'][0] for node in tier['nodes']]
            y = [node['position'][1] for node in tier['nodes']]
            
            # Color nodes based on digital root
            colors = []
            for node in tier['nodes']:
                if node['digital_root'] == 3:
                    colors.append('blue')
                elif node['digital_root'] == 6:
                    colors.append('green')
                elif node['digital_root'] == 9:
                    colors.append('red')
                else:
                    colors.append('gray')
            
            # Plot tier nodes
            ax.scatter(x, y, c=colors, s=100, alpha=0.8, 
                      edgecolors='black', linewidths=1)
            
            # Add tier circle
            circle = plt.Circle((0, 0), tier['radius'], 
                               fill=False, linestyle='--', 
                               color='gray', alpha=0.5)
            ax.add_patch(circle)
        
        # Plot pathways if requested
        if show_paths and self.pathways:
            for path in self.pathways:
                source_node = next(node for node in self.nodes if node['id'] == path['source'])
                target_node = next(node for node in self.nodes if node['id'] == path['target'])
                
                # Get positions
                x = [source_node['position'][0], target_node['position'][0]]
                y = [source_node['position'][1], target_node['position'][1]]
                
                # Set line width based on connection strength
                lw = path['strength'] * 2
                
                # Plot connection
                ax.plot(x, y, 'gray', alpha=0.5 * path['strength'], linewidth=lw)
        
        # Set equal aspect and limits
        max_radius = self.tiers[-1]['radius'] + 2
        ax.set_xlim(-max_radius, max_radius)
        ax.set_ylim(-max_radius, max_radius)
        ax.set_aspect('equal')
        
        # Set title and labels
        alignment_status = "Enabled" if self.use_dr9_alignment else "Disabled"
        plt.title(f"Toroidal Multi-Tier Structure (Digital Root 9 Alignment: {alignment_status})")
        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        
        # Add legend for node colors
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], marker='o', color='w', markerfacecolor='blue', markersize=10, label='Digital Root 3'),
            Line2D([0], [0], marker='o', color='w', markerfacecolor='green', markersize=10, label='Digital Root 6'),
            Line2D([0], [0], marker='o', color='w', markerfacecolor='red', markersize=10, label='Digital Root 9'),
            Line2D([0], [0], marker='o', color='w', markerfacecolor='gray', markersize=10, label='Other')
        ]
        ax.legend(handles=legend_elements, loc='upper right')
        
        # Save or show
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        else:
            plt.show()
        
        plt.close()

    def generate_3d_visualization(self, time_steps=10, save_path=None):
        """
        Generate a 3D visualization of the toroidal structure over time.
        
        Args:
            time_steps: Number of time steps to visualize
            save_path: Path to save the visualization, or None to display
        """
        # Create 3D figure
        fig = plt.figure(figsize=(12, 10))
        ax = fig.add_subplot(111, projection='3d')
        
        # For each tier, create a toroidal surface
        for tier_idx, tier in enumerate(self.tiers):
            # Toroid parameters
            R = tier['radius']  # Major radius (distance from center to center of tube)
            r = 0.5  # Minor radius (tube thickness)
            
            # Create toroid mesh
            theta = np.linspace(0, 2*np.pi, 50)
            phi = np.linspace(0, 2*np.pi, 25)
            theta, phi = np.meshgrid(theta, phi)
            
            # Toroid surface
            x = (R + r*np.cos(phi)) * np.cos(theta)
            y = (R + r*np.cos(phi)) * np.sin(theta)
            z = r * np.sin(phi)
            
            # Color based on tier
            if tier_idx == 0:
                color = 'blue'  # Inner tier
            elif tier_idx == 1:
                color = 'green'  # Middle tier
            else:
                color = 'red'  # Outer tier
            
            # Plot toroid surface with transparency
            ax.plot_surface(x, y, z, color=color, alpha=0.1, shade=True)
            
            # Plot nodes on the toroid
            for node in tier['nodes']:
                x, y = node['position']
                # Calculate z based on time (for animation)
                # We're placing nodes on the surface of the toroid
                z = r * np.sin(2*np.pi * node['id'] / len(tier['nodes']))
                
                # Node color based on digital root
                if node['digital_root'] == 3:
                    node_color = 'blue'
                elif node['digital_root'] == 6:
                    node_color = 'green'
                elif node['digital_root'] == 9:
                    node_color = 'red'
                else:
                    node_color = 'gray'
                
                # Plot node
                ax.scatter([x], [y], [z], color=node_color, s=50)
        
        # Set equal aspect ratio
        ax.set_box_aspect([1,1,1])
        
        # Set title and labels
        alignment_status = "Enabled" if self.use_dr9_alignment else "Disabled"
        ax.set_title(f"3D Toroidal Multi-Tier Structure (DR9 Alignment: {alignment_status})")
        ax.set_xlabel("X Position")
        ax.set_ylabel("Y Position")
        ax.set_zlabel("Z Position")
        
        # Add legend
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], marker='o', color='w', markerfacecolor='blue', markersize=10, label='Inner Tier / DR3'),
            Line2D([0], [0], marker='o', color='w', markerfacecolor='green', markersize=10, label='Middle Tier / DR6'),
            Line2D([0], [0], marker='o', color='w', markerfacecolor='red', markersize=10, label='Outer Tier / DR9')
        ]
        ax.legend(handles=legend_elements, loc='upper right')
        
        # Save or show
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        else:
            plt.tight_layout()
            plt.show()
        
        plt.close()
        
    def simulate_frequency_propagation(self, num_steps=20):
        """
        Simulate how frequencies propagate through the multi-tier structure.
        
        Args:
            num_steps: Number of time steps to simulate
            
        Returns:
            Dictionary containing simulation results
        """
        # Initialize simulation data structures
        sim_results = {
            'time_steps': list(range(num_steps)),
            'tier_metrics': {tier['id']: [] for tier in self.tiers},
            'system_coherence': [],
            'energy_flow': [],
            'pathway_efficiency': []
        }
        
        # Initial state
        for tier in self.tiers:
            tier['energy'] = 1.0  # Start with unit energy
        
        # Run simulation steps
        for step in range(num_steps):
            # Calculate energy flow between tiers
            energy_flow = 0.0
            
            # For each pathway, calculate energy transfer
            for path in self.pathways:
                source_node = next(node for node in self.nodes if node['id'] == path['source'])
                target_node = next(node for node in self.nodes if node['id'] == path['target'])
                
                source_tier = self.tiers[source_node['tier']]
                target_tier = self.tiers[target_node['tier']]
                
                # Energy transfer is based on connection strength and tier energy
                transfer = path['strength'] * 0.1 * source_tier['energy']
                
                # Update tier energy levels
                source_tier['energy'] -= transfer
                target_tier['energy'] += transfer
                
                # Track total energy flow
                energy_flow += transfer
            
            # Collect metrics for this time step
            system_metrics = self.calculate_system_metrics()
            sim_results['system_coherence'].append(system_metrics['system_coherence'])
            sim_results['energy_flow'].append(energy_flow)
            sim_results['pathway_efficiency'].append(system_metrics['pathway_efficiency'])
            
            # Track tier-specific metrics
            for tier_idx, tier in enumerate(self.tiers):
                tier_metric = {
                    'energy': tier['energy'],
                    'coherence': system_metrics['tier_metrics'][tier_idx]['tesla_ratio']
                }
                sim_results['tier_metrics'][tier_idx].append(tier_metric)
        
        return sim_results


def run_comparison_simulation():
    """
    Run a comparison simulation with and without Digital Root 9 alignment.
    
    Returns:
        Dictionary containing comparison results
    """
    # Run simulation with DR9 alignment
    model_dr9 = ToroidalMultiTierModel(num_tiers=3, tier_resolution=9, use_dr9_alignment=True)
    dr9_metrics = model_dr9.calculate_system_metrics()
    dr9_simulation = model_dr9.simulate_frequency_propagation(num_steps=20)
    
    # Run simulation without DR9 alignment
    model_base = ToroidalMultiTierModel(num_tiers=3, tier_resolution=9, use_dr9_alignment=False)
    base_metrics = model_base.calculate_system_metrics()
    base_simulation = model_base.simulate_frequency_propagation(num_steps=20)
    
    # Calculate improvement percentages
    improvements = {
        'tesla_ratio': (dr9_metrics['tesla_ratio'] / max(0.001, base_metrics['tesla_ratio']) - 1) * 100,
        'pathway_efficiency': (dr9_metrics['pathway_efficiency'] / max(0.001, base_metrics['pathway_efficiency']) - 1) * 100,
        'system_coherence': (dr9_metrics['system_coherence'] / max(0.001, base_metrics['system_coherence']) - 1) * 100,
        'energy_flow': (max(dr9_simulation['energy_flow']) / max(0.001, max(base_simulation['energy_flow'])) - 1) * 100
    }
    
    # Compare tier-specific improvements
    tier_improvements = []
    for tier_idx in range(len(model_dr9.tiers)):
        dr9_tier = dr9_metrics['tier_metrics'][tier_idx]
        base_tier = base_metrics['tier_metrics'][tier_idx]
        
        tier_impr = {
            'tier_id': tier_idx,
            'tesla_ratio': (dr9_tier['tesla_ratio'] / max(0.001, base_tier['tesla_ratio']) - 1) * 100,
            'optimal_placement': (dr9_tier['optimal_placement'] / max(0.001, base_tier['optimal_placement']) - 1) * 100,
            'dispersion_alignment': (dr9_tier['dispersion_alignment'] / max(0.001, base_tier['dispersion_alignment']) - 1) * 100
        }
        tier_improvements.append(tier_impr)
    
    return {
        'dr9_metrics': dr9_metrics,
        'base_metrics': base_metrics,
        'dr9_simulation': dr9_simulation,
        'base_simulation': base_simulation,
        'improvements': improvements,
        'tier_improvements': tier_improvements
    }


if __name__ == "__main__":
    # Run a test simulation
    model = ToroidalMultiTierModel(num_tiers=3, tier_resolution=9, use_dr9_alignment=True)
    metrics = model.calculate_system_metrics()
    print("System Metrics:", metrics)
    
    # Visualize the structure
    model.visualize_structure(show_paths=True)
    
    # Compare with and without DR9 alignment
    comparison = run_comparison_simulation()
    print("Improvements with DR9 Alignment:")
    for key, value in comparison['improvements'].items():
        print(f"  {key}: {value:.1f}%")