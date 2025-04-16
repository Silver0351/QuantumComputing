"""
Temporal-Spatial Synchronizer

This component implements Phase 3 of the DR9 Fractal Integration framework, enabling
synchronization between temporal sequences (based on 240Hz frequency) and the 9³ spatial
structure through mathematical mapping and Tesla alignment.

Key features:
1. Advanced temporal-spatial mapping with harmonic alignment
2. Chunk-based sequence optimization 
3. Temporal coherence maximization
4. Integration with Enhanced Tesla Router
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from collections import defaultdict
import time
import os
import json

from components.dr9_mathematics import dr9_calculator
from components.temporal_spatial_mapper import TemporalSpatialMapper
from components.enhanced_tesla_router import EnhancedTeslaRouter, TESLA_VALUES

class TemporalSpatialSynchronizer:
    """
    Implementation of the Temporal-Spatial Synchronizer for Phase 3 of the
    DR9 Fractal Integration framework.
    """
    
    def __init__(self, router=None):
        """
        Initialize the Temporal-Spatial Synchronizer.
        
        Args:
            router: An instance of EnhancedTeslaRouter, or None to create a new one
        """
        self.router = router if router is not None else EnhancedTeslaRouter()
        self.mapper = self.router.temporal_mapper
        
        # Constants for the temporal-spatial system
        self.NODE_COUNT = 729  # 9³
        self.BASE_FREQUENCY = 240  # Hz
        self.CHUNK_SIZE = 72  # time steps
        
        # Initialize tracking for synchronization state
        self.current_temporal_sequence = []
        self.active_spatial_nodes = set()
        self.synchronization_metrics = {
            'temporal_tesla_percentage': 0,
            'spatial_tesla_percentage': 0,
            'coherence': 0,
            'efficiency': 0
        }
    
    def generate_optimal_temporal_sequence(self, length, alignment_strength=1.0, chunk_alignment_strength=0.5):
        """
        Generate an optimal temporal sequence with enhanced Tesla alignment.
        
        Args:
            length: Length of the sequence to generate
            alignment_strength: Strength of Tesla alignment (0.0-1.0)
            chunk_alignment_strength: Strength of chunk boundary alignment (0.0-1.0)
            
        Returns:
            List of optimal temporal indices
        """
        # Base sequence generation using mapper
        base_sequence = self.mapper.find_optimal_temporal_sequence(
            length, 
            prefer_tesla=(alignment_strength > 0.5), 
            prefer_chunks=(chunk_alignment_strength > 0.5)
        )
        
        # Apply additional optimization if alignment strength is high
        if alignment_strength > 0.7:
            # Replace some values with better Tesla-aligned alternatives
            for i in range(len(base_sequence)):
                # Check if this position is not already optimally aligned
                current_idx = base_sequence[i]
                current_value = current_idx + 1  # 1-indexed value
                current_dr = dr9_calculator.digital_root(current_value)
                
                # If not a Tesla value, try to find a better alternative
                if current_dr not in TESLA_VALUES:
                    # Try values within a small range
                    best_idx = current_idx
                    best_score = self._calculate_alignment_score(current_idx, current_dr)
                    
                    # Search within a small window
                    for offset in range(-3, 4):
                        if offset == 0:
                            continue
                            
                        candidate_idx = current_idx + offset
                        if 0 <= candidate_idx < self.NODE_COUNT:
                            candidate_value = candidate_idx + 1
                            candidate_dr = dr9_calculator.digital_root(candidate_value)
                            
                            # Score based on Tesla alignment, chunk alignment, and minimal offset
                            score = self._calculate_alignment_score(
                                candidate_idx, 
                                candidate_dr, 
                                offset, 
                                alignment_strength, 
                                chunk_alignment_strength
                            )
                            
                            if score > best_score:
                                best_idx = candidate_idx
                                best_score = score
                    
                    # Replace with better alternative if found
                    if best_idx != current_idx:
                        base_sequence[i] = best_idx
        
        self.current_temporal_sequence = base_sequence
        return base_sequence
    
    def _calculate_alignment_score(self, idx, dr, offset=0, tesla_weight=1.0, chunk_weight=0.5):
        """
        Calculate alignment score for a temporal index.
        
        Args:
            idx: Temporal index
            dr: Digital root of the value
            offset: Offset from original position
            tesla_weight: Weight for Tesla alignment
            chunk_weight: Weight for chunk boundary alignment
            
        Returns:
            Alignment score (higher is better)
        """
        # Base score for Tesla alignment
        tesla_score = 0
        if dr == 9:
            tesla_score = 1.0
        elif dr in [3, 6]:
            tesla_score = 0.7
        
        # Score for chunk boundary alignment
        chunk_score = 0
        if idx % self.CHUNK_SIZE == 0:  # At chunk boundary
            chunk_score = 1.0
        elif idx % (self.CHUNK_SIZE / 3) == 0:  # At sub-chunk boundary
            chunk_score = 0.5
        
        # Penalty for large offsets
        offset_penalty = 1.0 / (1.0 + abs(offset))
        
        # Combined score with weights
        return (tesla_score * tesla_weight) + (chunk_score * chunk_weight) + (offset_penalty * 0.3)
    
    def map_temporal_to_spatial_pathway(self, temporal_sequence):
        """
        Map a temporal sequence to a pathway through the spatial structure.
        
        Args:
            temporal_sequence: List of temporal indices
            
        Returns:
            List of spatial coordinates (nodes)
        """
        spatial_pathway = []
        
        for idx in temporal_sequence:
            coords = self.mapper.temporal_to_spatial(idx)
            spatial_pathway.append(coords)
        
        # Ensure the spatial pathway is efficient
        optimized_pathway = self._optimize_spatial_pathway(spatial_pathway)
        
        self.active_spatial_nodes = set(optimized_pathway)
        return optimized_pathway
    
    def _optimize_spatial_pathway(self, initial_pathway):
        """
        Optimize a spatial pathway to be more efficient while maintaining
        the key points specified in the initial pathway.
        
        Args:
            initial_pathway: Initial list of spatial coordinates
            
        Returns:
            Optimized list of spatial coordinates
        """
        # If pathway is short, no optimization needed
        if len(initial_pathway) <= 3:
            return initial_pathway
        
        # Extract key nodes (first, last, and every third point)
        key_nodes = [initial_pathway[0]]
        for i in range(1, len(initial_pathway) - 1):
            if i % 3 == 0:
                key_nodes.append(initial_pathway[i])
        key_nodes.append(initial_pathway[-1])
        
        # Reconstruct an optimized pathway between key nodes
        optimized_pathway = [key_nodes[0]]
        
        for i in range(1, len(key_nodes)):
            start_node = key_nodes[i-1]
            end_node = key_nodes[i]
            
            # Find optimal path between these key nodes
            segment_path, _, _ = self.router._find_optimal_pathway(start_node, end_node)
            
            # Add the segment (excluding the start node to avoid duplication)
            optimized_pathway.extend(segment_path[1:])
        
        return optimized_pathway
    
    def calculate_temporal_spatial_coherence(self, temporal_sequence=None, spatial_pathway=None):
        """
        Calculate the coherence between temporal sequence and spatial pathway.
        
        Args:
            temporal_sequence: List of temporal indices, or None to use current sequence
            spatial_pathway: List of spatial coordinates, or None to map from temporal sequence
            
        Returns:
            Dictionary of coherence metrics
        """
        if temporal_sequence is None:
            temporal_sequence = self.current_temporal_sequence
        
        if spatial_pathway is None:
            spatial_pathway = self.map_temporal_to_spatial_pathway(temporal_sequence)
        
        # Analyze temporal sequence
        temporal_metrics = self.mapper.analyze_sequence_dr9_alignment(temporal_sequence)
        
        # Analyze spatial pathway
        total_resistance = 0
        tesla_nodes = 0
        dr9_nodes = 0
        
        for coords in spatial_pathway:
            node_value = self.router.tesla_router.get_node_value(coords)
            node_dr = dr9_calculator.digital_root(node_value)
            
            # Calculate resistance contribution
            if node_dr == 9:
                resistance = 0.1
                dr9_nodes += 1
                tesla_nodes += 1
            elif node_dr in [3, 6]:
                resistance = 0.3
                tesla_nodes += 1
            else:
                resistance = 1.0
            
            total_resistance += resistance
        
        # Calculate spatial percentages
        path_length = len(spatial_pathway)
        spatial_tesla_percentage = (tesla_nodes / path_length) * 100 if path_length > 0 else 0
        spatial_dr9_percentage = (dr9_nodes / path_length) * 100 if path_length > 0 else 0
        avg_resistance = total_resistance / path_length if path_length > 0 else 1.0
        
        # Calculate coherence score
        # Higher when both temporal and spatial have high Tesla alignment
        temporal_tesla_percentage = temporal_metrics['tesla_percentage']
        coherence_score = (temporal_tesla_percentage * spatial_tesla_percentage) / 100
        
        # Efficiency based on resistance
        efficiency_score = 100 * (1 - avg_resistance)
        
        # Store metrics
        self.synchronization_metrics = {
            'temporal_tesla_percentage': temporal_tesla_percentage,
            'temporal_dr9_percentage': temporal_metrics['dr9_percentage'],
            'temporal_chunk_alignment': temporal_metrics['chunk_boundary_percentage'],
            'spatial_tesla_percentage': spatial_tesla_percentage,
            'spatial_dr9_percentage': spatial_dr9_percentage,
            'spatial_avg_resistance': avg_resistance,
            'coherence': coherence_score,
            'efficiency': efficiency_score
        }
        
        return self.synchronization_metrics
    
    def optimize_for_maximum_coherence(self, sequence_length, iterations=5):
        """
        Iteratively optimize for maximum temporal-spatial coherence.
        
        Args:
            sequence_length: Length of temporal sequence to generate
            iterations: Number of optimization iterations
            
        Returns:
            Dictionary with optimized sequence, pathway, and metrics
        """
        best_sequence = None
        best_pathway = None
        best_metrics = None
        best_coherence = 0
        
        for i in range(iterations):
            # Vary the alignment strengths to explore different options
            tesla_strength = 0.5 + (i / (2 * iterations))
            chunk_strength = 0.3 + (i / (3 * iterations))
            
            # Generate and evaluate sequence
            sequence = self.generate_optimal_temporal_sequence(
                sequence_length, 
                alignment_strength=tesla_strength,
                chunk_alignment_strength=chunk_strength
            )
            
            pathway = self.map_temporal_to_spatial_pathway(sequence)
            metrics = self.calculate_temporal_spatial_coherence(sequence, pathway)
            
            # Track the best result
            if metrics['coherence'] > best_coherence:
                best_sequence = sequence
                best_pathway = pathway
                best_metrics = metrics
                best_coherence = metrics['coherence']
        
        # Set the best result as current
        self.current_temporal_sequence = best_sequence
        self.active_spatial_nodes = set(best_pathway)
        self.synchronization_metrics = best_metrics
        
        return {
            'sequence': best_sequence,
            'pathway': best_pathway,
            'metrics': best_metrics
        }
    
    def analyze_240hz_temporal_structure(self):
        """
        Analyze the 240Hz temporal structure and its relationship to the 9³ spatial structure.
        
        Returns:
            Dictionary of analysis results
        """
        # Analyze the frequency structure
        base_period = 1.0 / self.BASE_FREQUENCY  # Period in seconds
        samples_per_period = 1  # One complete cycle every 240 time steps
        
        # Analyze how cycles align with chunk boundaries
        chunks_per_cycle = self.CHUNK_SIZE / samples_per_period  # 72/1 = 72
        cycles_per_full_space = self.NODE_COUNT / samples_per_period  # 729/1 = 729
        
        # Analyze how the 240Hz frequency relates to DR patterns
        frequency_dr = dr9_calculator.digital_root(self.BASE_FREQUENCY)
        chunk_dr = dr9_calculator.digital_root(self.CHUNK_SIZE)
        space_dr = dr9_calculator.digital_root(self.NODE_COUNT)
        
        # Scan for resonance points (where temporal indices map to Tesla spatial nodes)
        tesla_resonance_points = []
        dr9_resonance_points = []
        
        # Sample evenly throughout the space
        sample_indices = np.linspace(0, self.NODE_COUNT - 1, 50).astype(int)
        
        for idx in sample_indices:
            coords = self.mapper.temporal_to_spatial(idx)
            node_value = self.router.tesla_router.get_node_value(coords)
            node_dr = dr9_calculator.digital_root(node_value)
            
            if node_dr in TESLA_VALUES:
                tesla_resonance_points.append({
                    'temporal_index': idx,
                    'spatial_coords': coords,
                    'value': node_value,
                    'digital_root': node_dr
                })
                
                if node_dr == 9:
                    dr9_resonance_points.append({
                        'temporal_index': idx,
                        'spatial_coords': coords,
                        'value': node_value,
                        'digital_root': node_dr
                    })
        
        # Calculate resonance percentages
        tesla_resonance_percentage = (len(tesla_resonance_points) / len(sample_indices)) * 100
        dr9_resonance_percentage = (len(dr9_resonance_points) / len(sample_indices)) * 100
        
        return {
            'base_frequency': self.BASE_FREQUENCY,
            'base_frequency_dr': frequency_dr,
            'period': base_period,
            'chunk_size': self.CHUNK_SIZE,
            'chunk_dr': chunk_dr,
            'chunks_per_cycle': chunks_per_cycle,
            'node_count': self.NODE_COUNT,
            'space_dr': space_dr,
            'cycles_per_full_space': cycles_per_full_space,
            'tesla_resonance_percentage': tesla_resonance_percentage,
            'dr9_resonance_percentage': dr9_resonance_percentage,
            'tesla_resonance_points': tesla_resonance_points[:5],  # Return just a few examples
            'dr9_resonance_points': dr9_resonance_points[:5]
        }
    
    def run_benchmark(self, sequence_lengths=[12, 24, 36, 48], iterations=3):
        """
        Run benchmarks to evaluate the performance of the temporal-spatial synchronization.
        
        Args:
            sequence_lengths: List of sequence lengths to test
            iterations: Number of iterations for each length
            
        Returns:
            Dictionary of benchmark results
        """
        results = {}
        
        for length in sequence_lengths:
            length_results = []
            
            for _ in range(iterations):
                start_time = time.time()
                
                # Run the complete optimization pipeline
                optimization_result = self.optimize_for_maximum_coherence(length, iterations=3)
                
                execution_time = time.time() - start_time
                
                length_results.append({
                    'temporal_tesla_percentage': optimization_result['metrics']['temporal_tesla_percentage'],
                    'spatial_tesla_percentage': optimization_result['metrics']['spatial_tesla_percentage'],
                    'coherence': optimization_result['metrics']['coherence'],
                    'efficiency': optimization_result['metrics']['efficiency'],
                    'execution_time': execution_time
                })
            
            # Calculate averages
            avg_temporal_tesla = sum(r['temporal_tesla_percentage'] for r in length_results) / len(length_results)
            avg_spatial_tesla = sum(r['spatial_tesla_percentage'] for r in length_results) / len(length_results)
            avg_coherence = sum(r['coherence'] for r in length_results) / len(length_results)
            avg_efficiency = sum(r['efficiency'] for r in length_results) / len(length_results)
            avg_execution_time = sum(r['execution_time'] for r in length_results) / len(length_results)
            
            results[length] = {
                'avg_temporal_tesla_percentage': avg_temporal_tesla,
                'avg_spatial_tesla_percentage': avg_spatial_tesla,
                'avg_coherence': avg_coherence,
                'avg_efficiency': avg_efficiency,
                'avg_execution_time': avg_execution_time,
                'iterations': iterations
            }
        
        return results
    
    def save_visualization(self, optimization_result, save_path="visualization_results/temporal_spatial_sync.png"):
        """
        Create and save a visualization of temporal-spatial synchronization.
        
        Args:
            optimization_result: Result from optimize_for_maximum_coherence
            save_path: Path to save the visualization
            
        Returns:
            Path to saved visualization
        """
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        
        # Extract data
        sequence = optimization_result['sequence']
        pathway = optimization_result['pathway']
        metrics = optimization_result['metrics']
        
        # Create a figure with two subplots
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
        
        # Plot 1: Temporal Sequence
        x = np.arange(len(sequence))
        y = sequence
        colors = [
            'red' if dr9_calculator.digital_root(idx+1) == 9 else
            'orange' if dr9_calculator.digital_root(idx+1) in [3, 6] else
            'blue'
            for idx in sequence
        ]
        
        ax1.scatter(x, y, c=colors, s=80)
        ax1.plot(x, y, 'k--', alpha=0.3)
        ax1.set_title('Temporal Sequence', fontsize=14)
        ax1.set_xlabel('Position in Sequence', fontsize=12)
        ax1.set_ylabel('Temporal Index', fontsize=12)
        ax1.grid(True, alpha=0.3)
        
        # Add chunk boundaries as vertical lines
        for i in range(0, max(sequence), self.CHUNK_SIZE):
            ax1.axhline(y=i, color='gray', linestyle=':', alpha=0.5)
        
        # Plot 2: Spatial Pathway in 3D
        ax2 = fig.add_subplot(1, 2, 2, projection='3d')
        
        # Extract coordinates
        xs = [coord[0] for coord in pathway]
        ys = [coord[1] for coord in pathway]
        zs = [coord[2] for coord in pathway]
        
        # Color points by their digital root
        colors = []
        for coords in pathway:
            node_value = self.router.tesla_router.get_node_value(coords)
            node_dr = dr9_calculator.digital_root(node_value)
            
            if node_dr == 9:
                colors.append('red')
            elif node_dr in [3, 6]:
                colors.append('orange')
            else:
                colors.append('blue')
        
        # Plot the pathway
        ax2.scatter(xs, ys, zs, c=colors, s=50)
        ax2.plot(xs, ys, zs, 'k--', alpha=0.3)
        
        # Highlight start and end points
        ax2.scatter([xs[0]], [ys[0]], [zs[0]], c='green', s=100, marker='^')
        ax2.scatter([xs[-1]], [ys[-1]], [zs[-1]], c='purple', s=100, marker='s')
        
        ax2.set_title('Spatial Pathway', fontsize=14)
        ax2.set_xlabel('X', fontsize=12)
        ax2.set_ylabel('Y', fontsize=12)
        ax2.set_zlabel('Z', fontsize=12)
        
        # Add metrics as text
        plt.figtext(0.5, 0.01, f"Coherence: {metrics['coherence']:.2f}%, Efficiency: {metrics['efficiency']:.2f}%", 
                   ha='center', fontsize=12, bbox=dict(facecolor='lightgray', alpha=0.5))
        
        plt.figtext(0.25, 0.05, 
                  f"Temporal Tesla: {metrics['temporal_tesla_percentage']:.1f}%\n"
                  f"Temporal DR9: {metrics['temporal_dr9_percentage']:.1f}%", 
                  ha='center', fontsize=10)
        
        plt.figtext(0.75, 0.05, 
                  f"Spatial Tesla: {metrics['spatial_tesla_percentage']:.1f}%\n"
                  f"Spatial DR9: {metrics['spatial_dr9_percentage']:.1f}%", 
                  ha='center', fontsize=10)
        
        plt.tight_layout(rect=[0, 0.07, 1, 1])
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close(fig)
        
        return save_path